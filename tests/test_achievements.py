from argparse import Namespace
from unittest.mock import patch

from achievements import main


def test_main_returns_one_when_achievement_query_fails():
    args = Namespace(app_id=1, min_num_decimals=14)

    with patch("achievements.query_achievement_percentages", return_value=None):
        assert main(args) == 1
