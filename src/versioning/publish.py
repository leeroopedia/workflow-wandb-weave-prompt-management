"""Publish prompts to Weave for versioning and sharing.

Each call to publish creates a new immutable version of the prompt.
If the content has not changed since the last publish, no new version
is created. Previous versions remain accessible by their digest.
"""

import logging
from typing import Any

import weave

logger = logging.getLogger(__name__)


def publish_prompt(
    prompt: Any,
    name: str | None = None,
) -> weave.ref:
    """Publish a prompt to Weave, creating a versioned snapshot.

    Args:
        prompt: A Weave prompt object (StringPrompt, MessagesPrompt,
            or EasyPrompt).
        name: Name to publish under. If omitted, uses the prompt's
            existing name or class name. Subsequent publishes with the
            same name create new versions in the same lineage.

    Returns:
        An ObjectRef pointing to the published prompt version.

    Raises:
        RuntimeError: If weave.init() has not been called.

    Example:
        >>> import weave
        >>> weave.init("my-team/my-project")
        >>> prompt = weave.StringPrompt("Summarize: {text}")
        >>> ref = publish_prompt(prompt, name="summarizer")
        >>> print(ref)  # weave:///my-team/my-project/object/summarizer:abc123
    """
    publish_name = name or getattr(prompt, "name", None)
    logger.info(
        "Publishing prompt%s...",
        f" '{publish_name}'" if publish_name else "",
    )

    ref = weave.publish(prompt, name=name)

    logger.info("Published prompt → %s", ref)
    return ref
