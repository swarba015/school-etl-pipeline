import pandas as pd
import pytest
from etl_pipeline import extract, transform, validate

def test_transform_lowercase_columns():
    df = pd.DataFrame({'Student_ID': [1], 'First_Name': ['John']})
    result = transform(df)
    assert list(result.columns) == ['student_id', 'first_name']

def test_validate_fails_on_empty():
    df = pd.DataFrame()
    with pytest.raises(AssertionError):
        validate(df, "test")

def test_validate_fails_on_nulls():
    df = pd.DataFrame({'student_id': [1, None], 'name': ['John', 'Sara']})
    with pytest.raises(AssertionError):
        validate(df, "test")

def test_validate_passes_clean_data():
    df = pd.DataFrame({'student_id': [1, 2], 'name': ['John', 'Sara']})
    validate(df, "test")  # should not raise