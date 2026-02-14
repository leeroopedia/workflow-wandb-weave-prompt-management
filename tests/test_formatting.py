"""Tests for template variable extraction and validation utilities."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils.formatting import extract_template_variables, validate_variables


def test_extract_simple_variables():
    result = extract_template_variables("Hello {name}, welcome to {place}!")
    assert result == ["name", "place"]


def test_extract_duplicate_variables():
    result = extract_template_variables("{x} + {y} = {x}")
    assert result == ["x", "y"]


def test_extract_no_variables():
    result = extract_template_variables("No variables here")
    assert result == []


def test_extract_format_specifiers():
    result = extract_template_variables("{value:.2f} and {count:03d}")
    assert result == ["value", "count"]


def test_validate_all_present():
    missing = validate_variables(
        "Hello {name}, age {age}",
        {"name": "Alice", "age": 30},
    )
    assert missing == []


def test_validate_missing_variable():
    missing = validate_variables(
        "Hello {name}, age {age}",
        {"name": "Alice"},
    )
    assert missing == ["age"]


def test_validate_extra_variables_ignored():
    missing = validate_variables(
        "Hello {name}",
        {"name": "Alice", "extra": "value"},
    )
    assert missing == []
