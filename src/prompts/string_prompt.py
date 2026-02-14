"""StringPrompt creation and usage.

StringPrompt is the simplest prompt type: a single template string with
named placeholders using Python's str.format() syntax (e.g. {variable}).

Example:
    >>> prompt = create_string_prompt("Summarize this text: {text}")
    >>> formatted = prompt.format(text="Hello world")
    >>> print(formatted)
    "Summarize this text: Hello world"
"""

import logging
from typing import Any

import weave

logger = logging.getLogger(__name__)


def create_string_prompt(content: str, name: str | None = None) -> weave.StringPrompt:
    """Create a StringPrompt with a template string.

    Args:
        content: Template string with {variable} placeholders.
        name: Optional name for the prompt (used when publishing).

    Returns:
        A StringPrompt instance ready for formatting or publishing.

    Raises:
        ValueError: If content is empty.

    Example:
        >>> prompt = create_string_prompt(
        ...     "Translate the following to {language}: {text}",
        ...     name="translator"
        ... )
        >>> prompt.format(language="French", text="Hello")
        'Translate the following to French: Hello'
    """
    if not content:
        raise ValueError("Prompt content must not be empty")

    prompt = weave.StringPrompt(content)
    if name:
        prompt.name = name

    logger.info("Created StringPrompt%s", f" '{name}'" if name else "")
    return prompt
