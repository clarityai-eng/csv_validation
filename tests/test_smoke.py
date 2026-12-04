"""Smoke tests for the built csv_validation wheel.

They check that the compiled extension loads and behaves correctly from Python.
The detailed validation logic is covered by the Rust tests (`cargo test`).
"""

from pathlib import Path

import pytest

from csv_validation import CSVValidator

DATA = Path(__file__).resolve().parent.parent / "test"

UNIQUE_KEY_DEFINITION = """
unique: First Column
columns:
  - name: First Column
  - name: Second Column
"""


def test_from_file_validates_csv():
    validator = CSVValidator.from_file(str(DATA / "test_validations.yml"))
    assert validator.validate(str(DATA / "test_file.csv")) is True


def test_validates_gzipped_csv():
    validator = CSVValidator.from_file(str(DATA / "test_validations.yml"))
    assert validator.validate(str(DATA / "test_file.csv.gz")) is True


def test_unique_key_without_duplicates():
    validator = CSVValidator.from_string(UNIQUE_KEY_DEFINITION)
    assert validator.validate(str(DATA / "empty_values.csv")) is True


def test_unique_key_with_duplicates():
    validator = CSVValidator.from_string(UNIQUE_KEY_DEFINITION)
    assert validator.validate(str(DATA / "duplicated_unique_keys.csv")) is False


def test_invalid_definition_raises():
    with pytest.raises(RuntimeError):
        CSVValidator.from_string("columns: 5")


def test_missing_file_raises():
    validator = CSVValidator.from_file(str(DATA / "test_validations.yml"))
    with pytest.raises(Exception):
        validator.validate(str(DATA / "does_not_exist.csv"))
