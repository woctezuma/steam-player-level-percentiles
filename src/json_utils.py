import json
from typing import Any, Callable, Dict, Optional


def load_json(
    fname: str, parse_float: Optional[Callable[[str], Any]] = None
) -> Any:
    """Load and return JSON data from a file.

    Args:
        fname: Path to the JSON file.
        parse_float: Optional callback used to parse JSON floating-point values.

    Returns:
        The parsed JSON data.
    """
    kwargs: Dict[str, Any] = {}
    if parse_float is not None:
        kwargs["parse_float"] = parse_float

    with open(fname, encoding="utf8") as file:
        return json.load(file, **kwargs)


def load_json_failsafe(fname: str) -> Dict[str, Any]:
    """Load JSON data from a file, returning an empty dict if the file doesn't exist.

    Args:
        fname: Path to the JSON file.

    Returns:
        The parsed JSON data, or an empty dict if the file is not found.
    """
    try:
        data = load_json(fname)
    except FileNotFoundError:
        data = {}
    return data


def save_json(data: Any, fname: str, indent: int = 4) -> None:
    """Save data to a JSON file with the specified indentation.

    Args:
        data: The data to serialize as JSON.
        fname: Path to the output file.
        indent: Number of spaces for indentation in the output file.
    """
    with open(fname, "w", encoding="utf8") as file:
        json.dump(data, file, indent=indent)
