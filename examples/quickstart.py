#!/usr/bin/env python3
"""Quickstart example: full prompt management lifecycle in one script.

This example walks through all four steps of the Prompt Management workflow:
1. Define a prompt
2. Publish it to Weave
3. Retrieve and format it
4. Iterate with a new version

Prerequisites:
    - pip install weave openai
    - A Weights & Biases account (https://wandb.ai)
    - Run `wandb login` or set WANDB_API_KEY

Usage:
    python examples/quickstart.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import weave

from src.prompts.string_prompt import create_string_prompt
from src.prompts.messages_prompt import create_messages_prompt
from src.versioning.publish import publish_prompt
from src.versioning.retrieve import retrieve_prompt


def main() -> None:
    # Initialize Weave — connects to W&B and enables prompt tracking
    print("=" * 60)
    print("Weave Prompt Management — Quickstart")
    print("=" * 60)

    weave.init("prompt-management-demo")

    # ── Step 1: Define Prompts ──────────────────────────────────
    print("\n[Step 1] Defining prompts...")

    # A simple string prompt with template variables
    summarizer = create_string_prompt(
        content="Summarize the following {genre} text in {style} style:\n\n{text}",
        name="summarizer",
    )
    print(f"  Created StringPrompt: {summarizer.name}")

    # A chat-format messages prompt
    assistant = create_messages_prompt(
        messages=[
            {"role": "system", "content": "You are a helpful {domain} tutor."},
            {"role": "user", "content": "{question}"},
        ],
        name="tutor",
    )
    print(f"  Created MessagesPrompt: {assistant.name}")

    # ── Step 2: Publish Prompts ─────────────────────────────────
    print("\n[Step 2] Publishing prompts to Weave...")

    summarizer_ref = publish_prompt(summarizer, name="summarizer")
    print(f"  Published summarizer → {summarizer_ref}")

    tutor_ref = publish_prompt(assistant, name="tutor")
    print(f"  Published tutor → {tutor_ref}")

    # ── Step 3: Retrieve and Format ─────────────────────────────
    print("\n[Step 3] Retrieving and formatting prompts...")

    retrieved_summarizer = retrieve_prompt("summarizer")
    formatted = retrieved_summarizer.format(
        genre="scientific",
        style="concise",
        text="Photosynthesis is the process by which plants convert sunlight...",
    )
    print(f"  Formatted StringPrompt:\n    {formatted}")

    retrieved_tutor = retrieve_prompt("tutor")
    messages = retrieved_tutor.format(
        domain="Python programming",
        question="What is a list comprehension?",
    )
    print(f"  Formatted MessagesPrompt:")
    for msg in messages:
        print(f"    [{msg['role']}] {msg['content']}")

    # ── Step 4: Iterate and Version ─────────────────────────────
    print("\n[Step 4] Creating a new version of the summarizer...")

    summarizer_v2 = create_string_prompt(
        content=(
            "You are an expert summarizer. "
            "Summarize the following {genre} text in {style} style. "
            "Keep the summary under {max_words} words:\n\n{text}"
        ),
        name="summarizer",
    )
    v2_ref = publish_prompt(summarizer_v2, name="summarizer")
    print(f"  Published summarizer v2 → {v2_ref}")

    # Retrieve the latest version
    latest = retrieve_prompt("summarizer")
    formatted_v2 = latest.format(
        genre="technical",
        style="bullet-point",
        max_words="100",
        text="Machine learning is a subset of artificial intelligence...",
    )
    print(f"  Formatted v2:\n    {formatted_v2}")

    # ── Cleanup ─────────────────────────────────────────────────
    weave.finish()
    print("\nDone! Check the Weave UI to see your prompt versions.")


if __name__ == "__main__":
    main()
