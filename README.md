# Weave Prompt Management

> Create, version, and retrieve managed prompts for reproducible LLM application development using Weights & Biases Weave.

## Overview

### What is this?

A workflow for managing LLM prompt templates with built-in version control. It wraps Weave's prompt classes (`StringPrompt`, `MessagesPrompt`, `EasyPrompt`) with a clean project structure so you can define prompts, publish them as versioned artifacts, retrieve specific versions, and iterate on prompt designs — all with full traceability.

### Why use this?

Prompt engineering is iterative. Without a system for managing prompts, teams end up with prompt strings scattered across codebases, no history of what changed, and no way to reproduce earlier results. This workflow gives you:

- **Version control for prompts** — every publish creates an immutable snapshot with a unique reference
- **Template variables** — define prompts once with `{placeholders}`, fill them at runtime
- **Reproducibility** — pin a specific prompt version in production while iterating in development
- **Team sharing** — published prompts are accessible by anyone with project access

### When to use this?

Use this workflow when you need to:

- Iterate on prompt designs while tracking what changed between versions
- Share prompts across team members or services
- Compare prompt versions in evaluations to measure impact
- Maintain a library of reusable prompt templates
- Pin prompt versions in production for reproducibility

**Example use cases:**

- A/B testing different system prompts across model evaluations
- Building a shared prompt library for a team of ML engineers
- Deploying prompts as versioned artifacts alongside model code
- Tracking prompt evolution alongside model performance metrics

---

## Quick Start

### Prerequisites

- Python 3.10+
- A [Weights & Biases](https://wandb.ai) account
- (Optional) An OpenAI API key for LLM integration examples

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-wandb-weave-prompt-management.git
cd workflow-wandb-weave-prompt-management
pip install -r requirements.txt
```

### Authentication

```bash
# Log in to Weights & Biases (one-time setup)
wandb login
```

### Basic Usage

```bash
# Create and publish an example prompt
python scripts/create_prompt.py --project my-team/my-project --type string

# Retrieve and format a published prompt
python scripts/use_prompt.py --project my-team/my-project --name summarizer \
    --vars '{"style": "concise", "text": "Some text to summarize..."}'

# Run the full lifecycle quickstart
python examples/quickstart.py
```

---

## Project Structure

```
workflow-wandb-weave-prompt-management/
├── README.md
├── requirements.txt
├── config/
│   └── default.yaml              # Default configuration
├── src/
│   ├── __init__.py
│   ├── prompts/                   # Prompt definition (Step 1)
│   │   ├── __init__.py
│   │   ├── string_prompt.py       # StringPrompt — simple template strings
│   │   ├── messages_prompt.py     # MessagesPrompt — chat-format message lists
│   │   └── easy_prompt.py         # EasyPrompt — builder pattern with config
│   ├── versioning/                # Publish & retrieve (Steps 2–4)
│   │   ├── __init__.py
│   │   ├── publish.py             # Publish prompts to Weave
│   │   └── retrieve.py            # Retrieve prompts by name or URI
│   └── utils/                     # Shared utilities
│       ├── __init__.py
│       └── formatting.py          # Template variable extraction/validation
├── scripts/                       # CLI entry points
│   ├── create_prompt.py           # Create & publish prompts
│   ├── use_prompt.py              # Retrieve, format & optionally call LLM
│   └── iterate_prompt.py          # Modify & re-publish prompt versions
├── examples/                      # End-to-end examples
│   ├── quickstart.py              # Full lifecycle walkthrough
│   └── messages_with_openai.py    # Chat prompt → OpenAI integration
└── tests/
    └── test_formatting.py         # Unit tests for utilities
```

**Why this structure?** Prompt management spans three concerns — defining prompts, versioning them, and using them. The `src/` directory separates these into `prompts/`, `versioning/`, and `utils/`. The `scripts/` directory provides CLI entry points for each workflow step, while `examples/` shows complete end-to-end usage patterns.

---

## Configuration

### `config/default.yaml`

| Parameter | Description | Default |
|-----------|-------------|---------|
| `weave_project` | W&B project identifier | `"prompt-management"` |
| `model.name` | Default LLM model for EasyPrompt | `"gpt-4o-mini"` |
| `model.temperature` | Sampling temperature | `0.7` |
| `model.max_tokens` | Maximum output tokens | `1024` |
| `log_level` | Logging verbosity | `"INFO"` |

### Environment Variables

| Variable | Description |
|----------|-------------|
| `WANDB_API_KEY` | W&B authentication (alternative to `wandb login`) |
| `OPENAI_API_KEY` | Required only for examples that call OpenAI |

---

## Detailed Usage

### Step 1: Define a Prompt

Three prompt types are available, each suited to different use cases:

**StringPrompt** — A single template string with `{variable}` placeholders:

```python
from src.prompts.string_prompt import create_string_prompt

prompt = create_string_prompt(
    content="Summarize this {genre} text in {style} style:\n\n{text}",
    name="summarizer",
)
formatted = prompt.format(genre="scientific", style="concise", text="...")
# Returns: "Summarize this scientific text in concise style:\n\n..."
```

**MessagesPrompt** — Chat-format messages with roles:

```python
from src.prompts.messages_prompt import create_messages_prompt

prompt = create_messages_prompt(
    messages=[
        {"role": "system", "content": "You are a {domain} expert."},
        {"role": "user", "content": "{question}"},
    ],
    name="expert-qa",
)
messages = prompt.format(domain="Python", question="What are decorators?")
# Returns: [{"role": "system", "content": "You are a Python expert."}, ...]
```

**EasyPrompt** — Builder pattern with model configuration:

```python
from src.prompts.easy_prompt import create_easy_prompt

prompt = create_easy_prompt(
    "system: You are a code reviewer.",
    "Review this {language} code:\n{code}",
    name="reviewer",
    model="gpt-4o",
    temperature=0.3,
)
```

### Step 2: Publish to Weave

```python
import weave
from src.versioning.publish import publish_prompt

weave.init("my-team/my-project")

ref = publish_prompt(prompt, name="summarizer")
# Logs: Published to https://wandb.ai/.../objects/summarizer/...
```

### Step 3: Retrieve and Format

```python
from src.versioning.retrieve import retrieve_prompt

# Latest version
prompt = retrieve_prompt("summarizer")

# Specific version
prompt = retrieve_prompt("summarizer:v2")

# Format with variables
output = prompt.format(genre="technical", style="bullet-point", text="...")
```

### Step 4: Iterate and Version

```bash
# Modify and re-publish via CLI
python scripts/iterate_prompt.py \
    --project my-team/my-project \
    --name summarizer \
    --new-content "New improved template: {text}"
```

Or programmatically:

```python
# Create a new version with updated content
updated = create_string_prompt(
    content="Improved: summarize {text} in {style} with max {max_words} words",
    name="summarizer",
)
publish_prompt(updated, name="summarizer")  # Creates v2 automatically
```

Previous versions remain accessible via their digest:

```python
v1 = retrieve_prompt("summarizer:abc123")  # Specific version
latest = retrieve_prompt("summarizer")      # Always latest
```

---

## Development

### Running Tests

```bash
pytest tests/
```

### Code Style

The project uses type hints throughout. Run type checking with:

```bash
pip install mypy
mypy src/
```

---

## References

- [Weave Documentation](https://wandb.me/weave) — Official Weave docs
- [Weave GitHub Repository](https://github.com/wandb/weave) — Source implementation
- [Weights & Biases](https://wandb.ai) — Platform for ML experiment tracking

---

## License

MIT
