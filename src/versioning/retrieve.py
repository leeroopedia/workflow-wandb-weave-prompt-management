"""Retrieve published prompts from Weave by reference.

Prompts can be retrieved by short name (resolves to latest version),
name:version, or full URI.
"""

import logging
from typing import Any

import weave

logger = logging.getLogger(__name__)


def retrieve_prompt(location: str) -> Any:
    """Retrieve a published prompt from Weave.

    Args:
        location: One of:
            - Short name: "my-prompt" (resolves to latest version)
            - Name with version: "my-prompt:v3"
            - Name with digest: "my-prompt:abc123def"
            - Full URI: "weave:///entity/project/object/my-prompt:abc123"

    Returns:
        The deserialized prompt object (StringPrompt, MessagesPrompt,
        or EasyPrompt) with all its original content and metadata.

    Raises:
        ValueError: If weave.init() has not been called and a short-form
            location is used.
        TypeError: If the reference does not point to an object.

    Example:
        >>> prompt = retrieve_prompt("summarizer")
        >>> formatted = prompt.format(text="Some long article...")
    """
    logger.info("Retrieving prompt from '%s'...", location)

    ref = weave.ref(location)
    prompt = ref.get()

    prompt_name = getattr(prompt, "name", location)
    logger.info("Retrieved prompt '%s'", prompt_name)
    return prompt
