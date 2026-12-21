from decimal import Decimal
from typing import Any, Dict, List, Union

Percentage = Union[int, float, Decimal]


def get_decimals_from_percentage(
    p: Percentage, decimal_separator: str = "."
) -> List[str]:
    """Split a percentage value into integer and decimal parts.

    Args:
        p: The percentage value.
        decimal_separator: The decimal separator character.

    Returns:
        A list containing the integer part and decimal part as strings.
    """
    return str(p).split(decimal_separator)


def is_useful_percentage(p: Percentage, min_num_decimals: int) -> bool:
    """Check if a percentage has enough decimal places to be useful for analysis.

    Args:
        p: The percentage value.
        min_num_decimals: Minimum number of decimal places required.

    Returns:
        True if the percentage has at least min_num_decimals decimal places.
    """
    p_list = get_decimals_from_percentage(p)

    try:
        p_decimals = p_list[1]
    except IndexError:
        p_decimals = ""

    return len(p_decimals) >= min_num_decimals


def build_dict_from_achievements(
    achievements: List[Dict[str, Any]], min_num_decimals: int = 14
) -> Dict[str, Percentage]:
    """Build a dictionary of achievement names to percentages, filtering by decimal precision.

    Args:
        achievements: List of achievement dictionaries with 'name' and 'percent' keys.
        min_num_decimals: Minimum number of decimal places for a percentage to be included.

    Returns:
        Dictionary mapping achievement names to their unlock percentages.
    """
    d = {
        e["name"]: e["percent"]
        for e in achievements
        if is_useful_percentage(e["percent"], min_num_decimals)
    }
    return d
