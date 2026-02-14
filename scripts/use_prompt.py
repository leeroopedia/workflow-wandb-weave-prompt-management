#!/usr/bin/env python3
"""Retrieve a published prompt and use it with an LLM.

Demonstrates Step 3 (Retrieve and Format) of the Prompt Management workflow.

Usage:
    python scripts/use_prompt.py --project my-team/my-project --name summarizer
    python scripts/use_prompt.py --project my-team/my-project --name qa-assistant
    python scripts/use_prompt.py --help
"""

import argparse
import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import weave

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
        help="Prompt name or URI to retrieve (e.g. 'summarizer' or 'summarizer:v2')",
    )
    parser.add_argument(
        "--vars",
        type=json.loads,
        default="{}",
        help='Template variables as JSON (e.g. \'{"text": "Hello", "style": "brief"}\')',
    )
    parser.add_argument(
        "--call-llm",
        action="store_true",
        help="Actually call the LLM with the formatted prompt (requires OPENAI_API_KEY)",
    )
    args = parser.parse_args()

    logger.info("Initializing Weave project '%s'...", args.project)
    weave.init(args.project)

    logger.info("Retrieving prompt '%s'...", args.name)
    prompt = retrieve_prompt(args.name)

    if args.vars:
        logger.info("Formatting prompt with variables: %s", args.vars)
        formatted = prompt.format(**args.vars)
    else:
        logger.info("No template variables provided, showing raw prompt")
        formatted = prompt.format() if hasattr(prompt, "format") else str(prompt)

    logger.info("Formatted prompt output:")
    print(json.dumps(formatted, indent=2) if isinstance(formatted, (list, dict)) else formatted)

    if args.call_llm:
        logger.info("Calling LLM with formatted prompt...")
        from openai import OpenAI

        client = OpenAI()
        messages = formatted if isinstance(formatted, list) else [{"role": "user", "content": formatted}]
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
        )
        print("\n--- LLM Response ---")
        print(response.choices[0].message.content)

    weave.finish()
    logger.info("Done.")


if __name__ == "__main__":
    main()
