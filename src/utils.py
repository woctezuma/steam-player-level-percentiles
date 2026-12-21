from typing import Dict, Optional, TypeVar

T = TypeVar("T")


def remove_duplicate_values_from_dict(
    d: Dict[str, T], threshold: Optional[float] = 100
) -> Dict[str, T]:
    """Remove consecutive duplicate values from a dictionary, keeping only the first occurrence.

    Values above the threshold are skipped as inconsistent.

    Args:
        d: Dictionary with string keys.
        threshold: Maximum valid value. Values above this are skipped. Use None to disable.

    Returns:
        A new dictionary with duplicate consecutive values removed.
    """
    trimmed_d: Dict[str, T] = {}
    temp_value: Optional[T] = None

    sorted_keys = sorted(d.keys(), key=int)
    if not sorted_keys:
        return {}

    last_key = sorted_keys[-1]

    for k in sorted_keys:
        v = d[k]

        if threshold is not None and v > threshold:
            continue

        if temp_value is None or v != temp_value or k == last_key:
            trimmed_d[k] = v
            temp_value = v

    return trimmed_d
