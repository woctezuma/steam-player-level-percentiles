import argparse
import logging
from decimal import Decimal

from src.data_utils import load_json, TRIMMED_PERCENTILE_FNAME, load_access_token
from src.download_utils import download_player_level_percentiles
from src.math_utils import compute_denominators_from_dict

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def main(force_update: bool = False) -> int:
    """Query player level percentiles and compute the LCM of denominators."""
    if force_update:
        player_level_range = [int(i) for i in load_json(TRIMMED_PERCENTILE_FNAME)]
        player_level_range += list(range(27000, 30000, 50))

        try:
            download_player_level_percentiles(
                player_level_range=player_level_range,
                access_token=load_access_token(),
            )
        except (RuntimeError, ValueError) as e:
            logger.error("%s", e)
            return 1

    d = load_json(TRIMMED_PERCENTILE_FNAME, parse_float=Decimal)
    n = compute_denominators_from_dict(d, max_input_value=100)

    logger.info("Least Common Multiple: %d", n)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Compute the LCM of cached Steam player level percentile denominators."
    )
    parser.add_argument(
        "--force-update",
        action="store_true",
        help="Download fresh percentiles before computing the LCM",
    )
    arguments = parser.parse_args()
    raise SystemExit(main(force_update=arguments.force_update))
