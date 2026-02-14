"""MessagesPrompt creation and usage.

MessagesPrompt represents chat-format prompts as a list of message
dictionaries, each with a 'role' (system/user/assistant) and 'content' field.
Template variables use Python str.format() syntax within message content.

Example:
    >>> prompt = create_messages_prompt([
    ...     {"role": "system", "content": "You are a {role} assistant."},
    ...     {"role": "user", "content": "{question}"},
    ... ])
    >>> messages = prompt.format(role="helpful", question="What is Python?")
"""

import logging
from typing import Any

import weave

logger = logging.getLogger(__name__)

VALID_ROLES = {"system", "user", "assistant", "tool", "function"}


def create_messages_prompt(
    messages: list[dict[str, Any]],
    name: str | None = None,
) -> weave.MessagesPrompt:
    """Create a MessagesPrompt from a list of message dictionaries.

    Args:
        messages: List of dicts with 'role' and 'content' keys.
            Content strings may contain {variable} placeholders.
        name: Optional name for the prompt (used when publishing).

    Returns:
        A MessagesPrompt instance ready for formatting or publishing.

    Raises:
        ValueError: If messages list is empty or messages lack required keys.

    Example:
        >>> prompt = create_messages_prompt(
        ...     messages=[
        ...         {"role": "system", "content": "You are a coding assistant."},
        ...         {"role": "user", "content": "Explain {concept} in Python."},
        ...     ],
        ...     name="code-explainer",
        ... )
        >>> formatted = prompt.format(concept="list comprehensions")
        >>> formatted[1]["content"]
        'Explain list comprehensions in Python.'
    """
    if not messages:
        raise ValueError("Messages list must not be empty")

    for i, msg in enumerate(messages):
        if "role" not in msg or "content" not in msg:
            raise ValueError(
                f"Message at index {i} must have 'role' and 'content' keys, "
                f"got keys: {list(msg.keys())}"
            )
        if msg["role"] not in VALID_ROLES:
            logger.warning(
                "Message at index %d has non-standard role '%s'. "
                "Standard roles: %s",
                i,
                msg["role"],
                ", ".join(sorted(VALID_ROLES)),
            )

    prompt = weave.MessagesPrompt(messages)
    if name:
        prompt.name = name

    logger.info(
        "Created MessagesPrompt%s with %d message(s)",
        f" '{name}'" if name else "",
        len(messages),
    )
    return prompt
