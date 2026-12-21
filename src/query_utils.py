import logging
import time
from decimal import Decimal
from typing import Any, Dict, List, Optional

import requests

logger = logging.getLogger(__name__)

API_BASE_URL = "https://api.steampowered.com"
LEVEL_ENDPOINT = "/IPlayerService/GetSteamLevelDistribution/v1/"
API_VERSION = "v0002"
ACHIEVEMENT_ENDPOINT = (
    f"/ISteamUserStats/GetGlobalAchievementPercentagesForApp/{API_VERSION}/"
)

REQUEST_TIMEOUT = 30
MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 2


def get_params(access_token: str, player_level: int) -> Dict[str, Any]:
    """Build the query parameters for the player level percentile endpoint.

    Args:
        access_token: The Steam API access token.
        player_level: The Steam player level.

    Returns:
        Dictionary of query parameters.
    """
    return {"access_token": access_token, "player_level": player_level}


def _request_with_retry(
    url: str, params: Dict[str, Any], max_retries: int = MAX_RETRIES
) -> Optional[requests.Response]:
    """Send a GET request with retry logic for transient failures.

    Args:
        url: The API endpoint URL.
        params: Query parameters.
        max_retries: Maximum number of retry attempts.

    Returns:
        The response object if successful, None otherwise.
    """
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(url=url, params=params, timeout=REQUEST_TIMEOUT)
            if response.ok:
                return response
            if response.status_code != 429 and not 500 <= response.status_code < 600:
                logger.error(
                    "Request to %s failed with non-retryable status %d",
                    url,
                    response.status_code,
                )
                return None
            logger.warning(
                "Request to %s failed with status %d (attempt %d/%d)",
                url,
                response.status_code,
                attempt,
                max_retries,
            )
        except requests.RequestException as e:
            logger.warning(
                "Request to %s raised %s (attempt %d/%d)",
                url,
                type(e).__name__,
                attempt,
                max_retries,
            )
        if attempt < max_retries:
            time.sleep(RETRY_DELAY_SECONDS * attempt)
    return None


def query_player_level_percentile(params: Dict[str, Any]) -> Optional[float]:
    """Query the Steam API for the percentile of a given player level.

    Args:
        params: Query parameters including access_token and player_level.

    Returns:
        The player level percentile as a float, or None if the request failed.
    """
    api_url = f"{API_BASE_URL}{LEVEL_ENDPOINT}"
    response = _request_with_retry(api_url, params)

    if response is None:
        return None

    try:
        percentile = response.json()["response"]["player_level_percentile"]
        if isinstance(percentile, bool) or not isinstance(percentile, (int, float)):
            raise TypeError("player_level_percentile is not numeric")
        return float(percentile)
    except (KeyError, TypeError, ValueError) as e:
        logger.error("Invalid player level percentile response: %s", e)
        return None


def query_achievement_percentages(app_id: int) -> Optional[List[Dict[str, Any]]]:
    """Query the Steam API for global achievement unlock percentages for an app.

    Args:
        app_id: The Steam AppID.

    Returns:
        List of achievement dictionaries, or None if the request failed or was invalid.
    """
    api_url = f"{API_BASE_URL}{ACHIEVEMENT_ENDPOINT}"
    params = {"gameid": app_id}
    response = _request_with_retry(api_url, params)

    if response is None:
        return None

    try:
        data = response.json(parse_float=Decimal)
        achievements = data["achievementpercentages"]["achievements"]
        if not isinstance(achievements, list):
            raise TypeError("achievements is not a list")
        for achievement in achievements:
            if not isinstance(achievement, dict):
                raise TypeError("achievement is not an object")
            if not isinstance(achievement["name"], str):
                raise TypeError("achievement name is not a string")
            percent = achievement["percent"]
            if isinstance(percent, bool) or not isinstance(
                percent, (int, float, Decimal)
            ):
                raise TypeError("achievement percent is not numeric")
        return achievements
    except (KeyError, TypeError, ValueError) as e:
        logger.error("Invalid achievement percentage response: %s", e)
        return None
