import math
from functools import reduce
from typing import Dict, List


def lcm_pair(a: int, b: int) -> int:
    """Compute the least common multiple of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The least common multiple of a and b.
    """
    return abs(a * b) // math.gcd(a, b)


def lcm_list(l: List[int]) -> int:
    """Compute the least common multiple of a list of integers.

    Args:
        l: List of integers.

    Returns:
        The least common multiple of all integers in the list, or 1 for an empty list.
    """
    return reduce(lcm_pair, l, 1)


def compute_denominator(x: float) -> int:
    """Compute the denominator of a float's exact rational representation.

    Args:
        x: The float value.

    Returns:
        The denominator in the fraction representation of x.
    """
    return x.as_integer_ratio()[1]


def compute_denominators_from_dict(d: Dict[str, float], max_input_value: int = 100) -> int:
    """Compute the LCM of denominators for all values (and their complements) in a dict.

    Args:
        d: Dictionary mapping keys to float values.
        max_input_value: The maximum possible input value (e.g., 100 for percentages).

    Returns:
        The least common multiple of all denominators.
    """
    l: List[int] = []
    for p in d.values():
        q = max_input_value - p
        l.extend((compute_denominator(p), compute_denominator(q)))
    return lcm_list(l)
