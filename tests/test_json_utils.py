import json
import os
import tempfile
from decimal import Decimal

from src.json_utils import load_json, load_json_failsafe, save_json


def test_save_and_load_json():
    data = {"key": "value", "number": 42}
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        fname = f.name
    try:
        save_json(data, fname)
        loaded = load_json(fname)
        assert loaded == data
    finally:
        os.unlink(fname)


def test_load_json_with_decimal_parser():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        f.write('{"number": 0.12345678901234567890}')
        fname = f.name
    try:
        loaded = load_json(fname, parse_float=Decimal)
        assert loaded == {"number": Decimal("0.12345678901234567890")}
    finally:
        os.unlink(fname)


def test_load_json_failsafe_missing_file():
    result = load_json_failsafe("/nonexistent/path/file.json")
    assert result == {}


def test_load_json_failsafe_existing_file():
    data = {"a": 1}
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        fname = f.name
    try:
        result = load_json_failsafe(fname)
        assert result == data
    finally:
        os.unlink(fname)
