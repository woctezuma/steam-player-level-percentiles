import logging
import time
from typing import Dict, List, Optional

from src.data_utils import load_access_token, PERCENTILE_FNAME, TRIMMED_PERCENTILE_FNAME
from src.json_utils import load_json_failsafe, save_json
from src.query_utils import query_player_level_percentile, get_params
from src.utils import remove_duplicate_values_from_dict

logger = logging.getLogger(__name__)

REQUEST_DELAY_SECONDS = 0.5


def download_player_level_percentiles(
    start_level: int = 1,
    stop_level: int = 1000,
    step_level: int = 1,
    verbosity_delta: int = 100,
    player_level_range: Optional[List[int]] = None,
    access_token: Optional[str] = None,
    request_delay: float = REQUEST_DELAY_SECONDS,
) -> Dict[str, float]:
    """Download player level percentiles from the Steam API for a range of levels.

    Results are cached to JSON files and merged with any previously downloaded data.

    Args:
        start_level: First level to query (used if player_level_range is None).
        stop_level: Last level to query (used if player_level_range is None).
        step_level: Step between levels (used if player_level_range is None).
        verbosity_delta: Log progress every this many levels.
        player_level_range: Explicit list of levels to query. Overrides start/stop/step.
        access_token: Steam API access token. Loaded from file/env if None.
        request_delay: Delay in seconds between API requests to avoid rate limiting.

    Returns:
        Dictionary mapping player level (as string) to percentile.

    Raises:
        RuntimeError: If one or more requested player levels could not be fetched.
    """
    if player_level_range is None:
        player_level_range = list(range(start_level, stop_level + 1, step_level))

    if access_token is None:
        access_token = load_access_token()

    d: Dict[str, float] = load_json_failsafe(PERCENTILE_FNAME)
    failed_levels: List[int] = []

    for i, player_level in enumerate(player_level_range, start=1):
        player_level_str = str(player_level)

        if player_level_str not in d:
            if i % verbosity_delta == 0:
                logger.info("Querying player_level=%d", player_level)

            player_level_percentile = query_player_level_percentile(
                get_params(access_token=access_token, player_level=player_level),
            )

            if player_level_percentile is not None:
                d[player_level_str] = player_level_percentile
                if request_delay > 0:
                    time.sleep(request_delay)
            else:
                failed_levels.append(player_level)

    save_json(d, PERCENTILE_FNAME)
    save_json(remove_duplicate_values_from_dict(d), TRIMMED_PERCENTILE_FNAME)

    if failed_levels:
        raise RuntimeError(
            f"Failed to fetch {len(failed_levels)} of {len(player_level_range)} "
            "requested player levels"
        )

    return d
