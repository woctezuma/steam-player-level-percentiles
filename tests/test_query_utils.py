from decimal import Decimal
from unittest.mock import Mock, patch

from src.query_utils import (
    _request_with_retry,
    query_achievement_percentages,
    query_player_level_percentile,
)


@patch("src.query_utils.time.sleep")
@patch("src.query_utils.requests.get")
def test_request_does_not_retry_permanent_errors(mock_get, mock_sleep):
    mock_get.return_value = Mock(ok=False, status_code=403)

    result = _request_with_retry("https://example.com", {}, max_retries=3)

    assert result is None
    assert mock_get.call_count == 1
    mock_sleep.assert_not_called()


@patch("src.query_utils.time.sleep")
@patch("src.query_utils.requests.get")
def test_request_retries_transient_errors(mock_get, mock_sleep):
    failure = Mock(ok=False, status_code=503)
    success = Mock(ok=True, status_code=200)
    mock_get.side_effect = [failure, success]

    result = _request_with_retry("https://example.com", {}, max_retries=3)

    assert result is success
    assert mock_get.call_count == 2
    mock_sleep.assert_called_once_with(2)


@patch("src.query_utils._request_with_retry")
def test_player_level_query_handles_missing_fields(mock_request):
    response = Mock()
    response.json.return_value = {"response": {}}
    mock_request.return_value = response

    assert query_player_level_percentile({}) is None


@patch("src.query_utils._request_with_retry")
def test_player_level_query_handles_invalid_json(mock_request):
    response = Mock()
    response.json.side_effect = ValueError("invalid JSON")
    mock_request.return_value = response

    assert query_player_level_percentile({}) is None


@patch("src.query_utils._request_with_retry")
def test_achievement_query_preserves_decimal_percentages(mock_request):
    percent = Decimal("15.719864845275879000")
    response = Mock()
    response.json.return_value = {
        "achievementpercentages": {
            "achievements": [{"name": "ACH_1", "percent": percent}]
        }
    }
    mock_request.return_value = response

    result = query_achievement_percentages(app_id=1)

    assert result == [{"name": "ACH_1", "percent": percent}]
    response.json.assert_called_once_with(parse_float=Decimal)


@patch("src.query_utils._request_with_retry")
def test_achievement_query_rejects_invalid_percentages(mock_request):
    response = Mock()
    response.json.return_value = {
        "achievementpercentages": {
            "achievements": [{"name": "ACH_1", "percent": "unknown"}]
        }
    }
    mock_request.return_value = response

    assert query_achievement_percentages(app_id=1) is None
