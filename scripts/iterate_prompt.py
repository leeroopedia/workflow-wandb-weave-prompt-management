#!/usr/bin/env python3
"""Iterate on a prompt by creating new versions.

Demonstrates Step 4 (Iterate and Version) of the Prompt Management workflow.
Retrieves an existing prompt, modifies it, and publishes a new version
under the same name, creating a version history.

Usage:
    python scripts/iterate_prompt.py --project my-team/my-project --name summarizer
    python scripts/iterate_prompt.py --help
"""

import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import weave

from src.prompts.string_prompt import create_string_prompt
from src.prompts.messages_prompt import create_messages_prompt
from src.versioning.publish import publish_prompt
from src.versioning.retrieve import retrieve_prompt

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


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
        "--name",
        required=True,
        help="Prompt name to iterate on",
    )
    parser.add_argument(
        "--new-content",
        help="New content for StringPrompt (replaces existing content)",
    )
    parser.add_argument(
        "--append-instruction",
        help="Append an instruction to the system message of a MessagesPrompt",
    )
    args = parser.parse_args()

    logger.info("Initializing Weave project '%s'...", args.project)
    weave.init(args.project)

    logger.info("Retrieving current version of '%s'...", args.name)
    prompt = retrieve_prompt(args.name)
    logger.info("Current prompt type: %s", type(prompt).__name__)

    if args.new_content:
        logger.info("Creating new StringPrompt version with updated content...")
        new_prompt = create_string_prompt(args.new_content, name=args.name)
        ref = publish_prompt(new_prompt, name=args.name)
        logger.info("New version published: %s", ref)

    elif args.append_instruction:
        if hasattr(prompt, "messages"):
            logger.info("Appending instruction to system message...")
            messages = list(prompt.messages)
            for msg in messages:
                if msg.get("role") == "system":
                    msg["content"] += f" {args.append_instruction}"
                    break
            else:
                messages.insert(
                    0,
                    {"role": "system", "content": args.append_instruction},
                )
            new_prompt = create_messages_prompt(messages, name=args.name)
            ref = publish_prompt(new_prompt, name=args.name)
            logger.info("New version published: %s", ref)
        else:
            logger.error("--append-instruction requires a MessagesPrompt")
            sys.exit(1)

    else:
        logger.info(
            "No modifications specified. Use --new-content or --append-instruction "
            "to create a new version."
        )
        logger.info("Current prompt: %s", prompt)

    weave.finish()
    logger.info("Done.")


if __name__ == "__main__":
    main()
