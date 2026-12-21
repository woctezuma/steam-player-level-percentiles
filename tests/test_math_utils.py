from decimal import Decimal

from src.math_utils import (
    compute_denominator,
    compute_denominators_from_dict,
    lcm_list,
    lcm_pair,
)


def test_lcm_pair():
    assert lcm_pair(4, 6) == 12
    assert lcm_pair(7, 3) == 21
    assert lcm_pair(0, 5) == 0
    assert lcm_pair(12, 18) == 36


def test_lcm_list():
    assert lcm_list([2, 3, 4]) == 12
    assert lcm_list([5, 10, 15]) == 30
    assert lcm_list([1]) == 1
    assert lcm_list([]) == 1


def test_compute_denominator():
    assert compute_denominator(0.5) == 2
    assert compute_denominator(0.25) == 4
    assert compute_denominator(0.1) == 10
    assert compute_denominator(15.719864845275879) == 10**15
    assert compute_denominator(Decimal("0.12345678901234567")) == 10**17


def test_compute_denominators_from_dict():
    d = {"1": 15.719864845275879, "2": 84.28013515472412}
    result = compute_denominators_from_dict(d, max_input_value=100)
    assert result == 10**15


def test_compute_denominators_from_decimal_dict():
    d = {"1": Decimal("12.5"), "2": Decimal("0.25")}
    assert compute_denominators_from_dict(d, max_input_value=100) == 4
