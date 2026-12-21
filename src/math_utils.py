import math
from decimal import Decimal
from fractions import Fraction
from functools import reduce
from typing import List, Mapping, Union

Numeric = Union[int, float, str, Decimal]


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


def _to_decimal(x: Numeric) -> Decimal:
    return x if isinstance(x, Decimal) else Decimal(str(x))


def compute_denominator(x: Numeric) -> int:
    """Compute the denominator of a number's decimal representation.

    Args:
        x: The numeric value.

    Returns:
        The denominator in the decimal fraction representation of x.
    """
    return Fraction(_to_decimal(x)).denominator


def compute_denominators_from_dict(
    d: Mapping[str, Numeric], max_input_value: int = 100
) -> int:
    """Compute the LCM of denominators for all values (and their complements) in a dict.

    Args:
        d: Dictionary mapping keys to numeric values.
        max_input_value: The maximum possible input value (e.g., 100 for percentages).

    Returns:
        The least common multiple of all denominators.
    """
    l: List[int] = []
    for p in d.values():
        p_fraction = Fraction(_to_decimal(p))
        q = Fraction(max_input_value) - p_fraction
        l.extend((p_fraction.denominator, q.denominator))
    return lcm_list(l)
