import logging
import time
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
        access_token: Steam API access token.
        player_level: The Steam player level to query.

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

    if response is not None:
        return response.json()["response"]["player_level_percentile"]
    return None


def query_achievement_percentages(app_id: int) -> Optional[List[Dict[str, Any]]]:
    """Query the Steam API for global achievement unlock percentages for an app.

    Args:
        app_id: The Steam AppID.

    Returns:
        List of achievement dictionaries, or None if the request failed.
    """
    api_url = f"{API_BASE_URL}{ACHIEVEMENT_ENDPOINT}"
    params = {"gameid": app_id}
    response = _request_with_retry(api_url, params)

    if response is not None:
        return response.json()["achievementpercentages"]["achievements"]
    return None
