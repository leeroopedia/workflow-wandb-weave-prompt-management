"""Utilities for working with prompt template variables."""

import re


RE_PLACEHOLDER = re.compile(r"\{(\w+)(:[^}]+)?\}")


def extract_template_variables(text: str) -> list[str]:
    """Extract unique template variable names from a format string.

    Args:
        text: A string containing {variable} placeholders.

    Returns:
        List of unique variable names in order of first appearance.

    Example:
        >>> extract_template_variables("Hello {name}, welcome to {place}!")
        ['name', 'place']
        >>> extract_template_variables("{x} + {y} = {x}")
        ['x', 'y']
    """
    matches = re.findall(RE_PLACEHOLDER, text)
    seen: set[str] = set()
    unique: list[str] = []
    for name, _ in matches:
        if name not in seen:
            seen.add(name)
            unique.append(name)
    return unique


def validate_variables(
    template: str,
    provided: dict[str, object],
) -> list[str]:
    """Check which template variables are missing from provided values.

    Args:
        template: A string containing {variable} placeholders.
        provided: Dictionary of variable names to values.

    Returns:
        List of variable names that appear in the template but are
        not present in provided. Empty list means all variables are covered.

    Example:
        >>> validate_variables("Hello {name}, you are {age}", {"name": "Alice"})
        ['age']
    """
    required = extract_template_variables(template)
    return [var for var in required if var not in provided]
