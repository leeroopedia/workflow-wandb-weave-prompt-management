#!/usr/bin/env python3
"""Create and publish a prompt to Weave.

Demonstrates Step 1 (Define Prompt) and Step 2 (Publish Prompt) of the
Prompt Management workflow.

Usage:
    python scripts/create_prompt.py --project my-team/my-project --type string
    python scripts/create_prompt.py --project my-team/my-project --type messages
    python scripts/create_prompt.py --help
"""

import argparse
import logging
import sys
from pathlib import Path

# Allow imports from project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import weave

from src.prompts.string_prompt import create_string_prompt
from src.prompts.messages_prompt import create_messages_prompt
from src.prompts.easy_prompt import create_easy_prompt
from src.versioning.publish import publish_prompt

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def create_example_string_prompt() -> weave.StringPrompt:
    """Create an example StringPrompt for text summarization."""
    return create_string_prompt(
        content=(
            "You are an expert summarizer. Summarize the following text "
            "in {style} style:\n\n{text}"
        ),
        name="summarizer",
    )


def create_example_messages_prompt() -> weave.MessagesPrompt:
    """Create an example MessagesPrompt for a Q&A assistant."""
    return create_messages_prompt(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a knowledgeable {domain} assistant. "
                    "Answer questions clearly and concisely."
                ),
            },
            {
                "role": "user",
                "content": "{question}",
            },
        ],
        name="qa-assistant",
    )


def create_example_easy_prompt() -> weave.EasyPrompt:
    """Create an example EasyPrompt for code review."""
    return create_easy_prompt(
        "system: You are a senior software engineer performing code review.",
        "Review the following {language} code and provide feedback:\n\n```\n{code}\n```",
        name="code-reviewer",
        model="gpt-4o",
        temperature=0.3,
    )


PROMPT_FACTORIES = {
    "string": create_example_string_prompt,
    "messages": create_example_messages_prompt,
    "easy": create_example_easy_prompt,
}


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--project",
        required=True,
        help="Weave project name (e.g. 'my-team/my-project')",
    )
    parser.add_argument(
        "--type",
        choices=list(PROMPT_FACTORIES.keys()),
        default="string",
        help="Type of example prompt to create (default: string)",
    )
    parser.add_argument(
        "--publish",
        action="store_true",
        default=True,
        help="Publish the prompt to Weave (default: True)",
    )
    parser.add_argument(
        "--no-publish",
        action="store_false",
        dest="publish",
        help="Create the prompt locally without publishing",
    )
    args = parser.parse_args()

    logger.info("Initializing Weave project '%s'...", args.project)
    weave.init(args.project)

    logger.info("Creating %s prompt...", args.type)
    prompt = PROMPT_FACTORIES[args.type]()

    if args.publish:
        ref = publish_prompt(prompt)
        logger.info("Prompt published successfully: %s", ref)
    else:
        logger.info("Prompt created locally (not published)")
        logger.info("Prompt: %s", prompt)

    weave.finish()
    logger.info("Done.")


if __name__ == "__main__":
    main()
