from src.utils import remove_duplicate_values_from_dict


def test_remove_duplicate_values_from_empty_dict():
    assert remove_duplicate_values_from_dict({}) == {}


def test_remove_duplicate_values_from_dict():
    d = {"1": 10.0, "2": 10.0, "3": 20.0, "4": 20.0, "5": 30.0}
    result = remove_duplicate_values_from_dict(d)
    assert result == {"1": 10.0, "3": 20.0, "5": 30.0}


def test_remove_duplicate_values_with_threshold():
    d = {"1": 10.0, "2": 150.0, "3": 20.0}
    result = remove_duplicate_values_from_dict(d, threshold=100)
    assert result == {"1": 10.0, "3": 20.0}


def test_remove_duplicate_values_no_threshold():
    d = {"1": 10.0, "2": 150.0, "3": 20.0}
    result = remove_duplicate_values_from_dict(d, threshold=None)
    assert "2" in result
