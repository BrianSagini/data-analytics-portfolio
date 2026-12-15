import pandas as pd
import pytest

from shared.validation import validate_dataframe


def test_missing_required_columns_reported():
    df = pd.DataFrame({"a": [1, 2]})
    report = validate_dataframe(df, required_columns=["a", "b"])
    assert not report.is_valid
    assert "missing required columns" in report.errors[0]


def test_missing_columns_referenced_by_rules_reported():
    df = pd.DataFrame({"a": [1, 2]})
    report = validate_dataframe(df, required_columns=["a"], not_null_columns=["b"])
    assert not report.is_valid
    assert "missing columns referenced by validation rules" in report.errors[0]


def test_not_null_check_flags_nulls():
    df = pd.DataFrame({"a": [1, None, 3]})
    report = validate_dataframe(df, required_columns=["a"], not_null_columns=["a"])
    assert report.valid_rows == 2
    assert 1 in report.invalid_row_indices


def test_numeric_range_check():
    df = pd.DataFrame({"temp": [-100, 20, 150]})
    report = validate_dataframe(df, required_columns=["temp"], numeric_ranges={"temp": (-60, 60)})
    assert report.valid_rows == 1
    assert report.invalid_row_indices == {0, 2}


def test_numeric_range_rejects_non_numeric_values_without_mutating_source():
    df = pd.DataFrame({"amount": ["10", "not-a-number", "30"]})
    original = df.copy(deep=True)
    report = validate_dataframe(df, required_columns=["amount"], numeric_ranges={"amount": (0, 40)})
    assert report.invalid_row_indices == {1}
    pd.testing.assert_frame_equal(df, original)


def test_allowed_values_check():
    df = pd.DataFrame({"status": ["ok", "bad", "ok"]})
    report = validate_dataframe(df, required_columns=["status"], allowed_values={"status": {"ok"}})
    assert report.invalid_row_indices == {1}


def test_raise_if_invalid_respects_threshold():
    df = pd.DataFrame({"a": [1, None]})
    report = validate_dataframe(df, required_columns=["a"], not_null_columns=["a"])
    report.raise_if_invalid(max_invalid_ratio=0.5)
    with pytest.raises(ValueError, match="of rows invalid"):
        report.raise_if_invalid(max_invalid_ratio=0.1)


@pytest.mark.parametrize("threshold", [-0.01, 1.01])
def test_raise_if_invalid_rejects_invalid_threshold(threshold):
    report = validate_dataframe(pd.DataFrame({"a": [1]}), required_columns=["a"])
    with pytest.raises(ValueError, match="between 0.0 and 1.0"):
        report.raise_if_invalid(max_invalid_ratio=threshold)


def test_empty_dataframe_is_valid_when_schema_is_present():
    df = pd.DataFrame({"a": pd.Series(dtype="float64")})
    report = validate_dataframe(df, required_columns=["a"], not_null_columns=["a"])
    assert report.is_valid
    assert report.total_rows == 0
    assert report.valid_rows == 0
