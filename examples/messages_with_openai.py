#!/usr/bin/env python3
"""Example: Use a MessagesPrompt with the OpenAI API.

Shows how to define a chat-format prompt, publish it, retrieve it,
format it with variables, and pass the result to OpenAI.

Prerequisites:
    - pip install weave openai
    - Set OPENAI_API_KEY environment variable
    - Set WANDB_API_KEY or run `wandb login`

Usage:
    python examples/messages_with_openai.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import weave
from openai import OpenAI

from src.prompts.messages_prompt import create_messages_prompt
from src.versioning.publish import publish_prompt
from src.versioning.retrieve import retrieve_prompt


def main() -> None:
    weave.init("prompt-management-demo")

    # Define a chat prompt with template variables
    prompt = create_messages_prompt(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a {persona}. Respond in a {tone} tone. "
                    "Keep answers under 3 sentences."
                ),
            },
            {
                "role": "user",
                "content": "{user_input}",
            },
        ],
        name="persona-chat",
    )

    # Publish to Weave for versioning
    publish_prompt(prompt, name="persona-chat")

    # Retrieve (could be in a different script or service)
    retrieved = retrieve_prompt("persona-chat")

    # Format with specific values
    messages = retrieved.format(
        persona="friendly science teacher",
        tone="enthusiastic",
        user_input="Why is the sky blue?",
    )

    print("Formatted messages:")
    for msg in messages:
        print(f"  [{msg['role']}] {msg['content']}")

    # Pass to OpenAI
    print("\nCalling OpenAI...")
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
    )

    print(f"\nAssistant: {response.choices[0].message.content}")

    weave.finish()


if __name__ == "__main__":
    main()
