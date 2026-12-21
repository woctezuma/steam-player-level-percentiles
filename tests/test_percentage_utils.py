from decimal import Decimal

from src.percentage_utils import (
    build_dict_from_achievements,
    get_decimals_from_percentage,
    is_useful_percentage,
)


def test_get_decimals_from_percentage():
    assert get_decimals_from_percentage(15.719864845275879) == [
        "15",
        "719864845275879",
    ]
    assert get_decimals_from_percentage(50.0) == ["50", "0"]
    assert get_decimals_from_percentage(100) == ["100"]


def test_is_useful_percentage():
    assert is_useful_percentage(15.719864845275879, 14) is True
    assert is_useful_percentage(15.719864845275879, 16) is False
    assert is_useful_percentage(50.0, 14) is False
    assert is_useful_percentage(100, 1) is False


def test_build_dict_from_achievements():
    achievements = [
        {"name": "ACH_1", "percent": 15.719864845275879},
        {"name": "ACH_2", "percent": 50.0},
        {"name": "ACH_3", "percent": 84.28013515472412},
    ]
    d = build_dict_from_achievements(achievements, min_num_decimals=14)
    assert "ACH_1" in d
    assert "ACH_2" not in d
    assert "ACH_3" in d
    assert d["ACH_1"] == 15.719864845275879


def test_build_dict_from_achievements_preserves_decimal_precision():
    percent = Decimal("15.719864845275879000")
    achievements = [{"name": "ACH_1", "percent": percent}]
    d = build_dict_from_achievements(achievements, min_num_decimals=18)
    assert d == {"ACH_1": percent}
