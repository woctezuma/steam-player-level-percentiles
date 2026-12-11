import os
from typing import Any

from src.json_utils import load_json

DATA_FOLDER = "data/"
ACCESS_TOKEN_FNAME = f"{DATA_FOLDER}access_token.json"
PERCENTILE_FNAME = f"{DATA_FOLDER}player_level_percentiles.json"
TRIMMED_PERCENTILE_FNAME = f"{DATA_FOLDER}trimmed_player_level_percentiles.json"
ENV_ACCESS_TOKEN = "STEAM_ACCESS_TOKEN"


def load_access_token(fname: str = ACCESS_TOKEN_FNAME) -> str:
    """Load the Steam API access token from an environment variable or a JSON file.

    The environment variable takes precedence over the file.

    Args:
        fname: Path to the JSON file containing the access token.

    Returns:
        The Steam API access token.

    Raises:
        ValueError: If the token is not found in the environment or the file.
    """
    token = os.environ.get(ENV_ACCESS_TOKEN)
    if token:
        return token

    data: dict[str, Any] = load_json(fname)
    if "access_token" not in data:
        raise ValueError(
            f"Access token not found. Set the {ENV_ACCESS_TOKEN} environment variable "
            f"or provide it in {fname}."
        )
    return data["access_token"]
