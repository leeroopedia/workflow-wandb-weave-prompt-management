"""EasyPrompt creation and usage.

EasyPrompt provides a fluent builder API for constructing prompts.
It supports appending messages by role prefix (e.g. "system: You are..."),
binding template variables, setting model configuration, and defining
parameter requirements with validation.

Example:
    >>> prompt = create_easy_prompt(
    ...     "system: You are a helpful assistant.",
    ...     "What is {topic}?",
    ...     name="qa-prompt",
    ...     model="gpt-4o",
    ... )
"""

import logging
from typing import Any

import weave

logger = logging.getLogger(__name__)


def create_easy_prompt(
    *messages: str | dict,
    name: str | None = None,
    model: str | None = None,
    temperature: float | None = None,
    max_tokens: int | None = None,
    **config_kwargs: Any,
) -> weave.EasyPrompt:
    """Create an EasyPrompt using the builder pattern.

    Messages can be plain strings (defaulting to 'user' role) or prefixed
    with a role (e.g. "system: You are helpful"). Dict messages are passed
    through as-is.

    Args:
        *messages: Message strings or dicts to include in the prompt.
        name: Optional name for the prompt.
        model: Optional model identifier (e.g. "gpt-4o-mini").
        temperature: Optional sampling temperature.
        max_tokens: Optional max output tokens.
        **config_kwargs: Additional model configuration parameters.

    Returns:
        An EasyPrompt instance ready for binding, formatting, or publishing.

    Example:
        >>> prompt = create_easy_prompt(
        ...     "system: You are an expert translator.",
        ...     "Translate to {language}: {text}",
        ...     name="translator",
        ...     model="gpt-4o-mini",
        ...     temperature=0.3,
        ... )
        >>> prompt.bind(language="French", text="Hello world")
        >>> list(prompt)  # Returns formatted messages
    """
    content_list = list(messages) if messages else None
    prompt = weave.EasyPrompt(content_list, name=name)

    config: dict[str, Any] = {}
    if model:
        config["model"] = model
    if temperature is not None:
        config["temperature"] = temperature
    if max_tokens is not None:
        config["max_tokens"] = max_tokens
    config.update(config_kwargs)

    if config:
        prompt.configure(config)

    logger.info(
        "Created EasyPrompt%s with %d message(s)",
        f" '{name}'" if name else "",
        len(prompt.data),
    )
    return prompt
