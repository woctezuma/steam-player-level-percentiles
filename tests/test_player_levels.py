import os
from decimal import Decimal
from unittest.mock import call, patch

from player_levels import main
from src.data_utils import TRIMMED_PERCENTILE_FNAME


def test_default_data_file_is_absolute():
    assert os.path.isabs(TRIMMED_PERCENTILE_FNAME)


def test_force_update_downloads_and_loads_decimal_values():
    with (
        patch("player_levels.load_json") as mock_load_json,
        patch("player_levels.load_access_token", return_value="test-token"),
        patch("player_levels.download_player_level_percentiles") as mock_download,
        patch(
            "player_levels.compute_denominators_from_dict", return_value=10
        ) as mock_compute,
    ):
        mock_load_json.side_effect = [
            {"1": 0.1},
            {"1": Decimal("0.1")},
        ]

        assert main(force_update=True) == 0

        mock_download.assert_called_once()
        assert mock_load_json.call_args_list[1] == call(
            TRIMMED_PERCENTILE_FNAME, parse_float=Decimal
        )
        mock_compute.assert_called_once_with(
            {"1": Decimal("0.1")}, max_input_value=100
        )


def test_force_update_returns_one_when_download_fails():
    with (
        patch("player_levels.load_json", return_value={"1": 0.1}),
        patch("player_levels.load_access_token", return_value="test-token"),
        patch(
            "player_levels.download_player_level_percentiles",
            side_effect=RuntimeError("download failed"),
        ),
    ):
        assert main(force_update=True) == 1
