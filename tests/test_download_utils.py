import os
import tempfile
from unittest.mock import patch

import pytest

from src.download_utils import download_player_level_percentiles
from src.json_utils import load_json


def test_failed_download_with_empty_cache_saves_empty_files_and_raises():
    with tempfile.TemporaryDirectory() as folder:
        percentile_fname = os.path.join(folder, "percentiles.json")
        trimmed_fname = os.path.join(folder, "trimmed.json")

        with (
            patch("src.download_utils.PERCENTILE_FNAME", percentile_fname),
            patch("src.download_utils.TRIMMED_PERCENTILE_FNAME", trimmed_fname),
            patch(
                "src.download_utils.query_player_level_percentile",
                return_value=None,
            ),
            pytest.raises(RuntimeError, match="Failed to fetch 1 of 1"),
        ):
            download_player_level_percentiles(
                player_level_range=[1],
                access_token="test-token",
                request_delay=0,
            )

        assert load_json(percentile_fname) == {}
        assert load_json(trimmed_fname) == {}
