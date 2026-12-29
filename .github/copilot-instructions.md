# Copilot Instructions

## Project Overview

Runnable Jupyter notebooks that show how to call the cloud models of Anthropic, OpenAI, Google, Mistral and xAI with each
provider's own Python library, when to use which model, and what it costs.

## Tech Stack

- Python, managed with uv (`pyproject.toml`, `uv.lock`, `.python-version`)
- Jupyter notebooks in `notebooks/`, shared helpers in `src/ai_playground/`
- ruff for linting and formatting, ty for type checks, pytest with nbclient for running notebooks

## Conventions

- The first code cell of a notebook calls `setup()` from `ai_playground`.
- A cell that needs a key starts with `# requires: OPENAI_API_KEY`. Costly cells also list `ALLOW_EXPENSIVE`.
- Keep the API call visible in the notebook. Only file handling, prices and key checks belong in `src/ai_playground`.
- Use the provider's library, not raw HTTP.
- Model IDs and prices come from `src/ai_playground/models.toml`. Never invent one: check the provider pages in `docs/models.md`.
- Never commit notebook outputs or keys.

## Testing

```bash
uv run ruff check . && uv run ruff format --check . && uv run ty check && uv run pytest
```

The tests need no key and never reach a provider. They run each notebook twice: without keys, so API cells are skipped, and
with dummy keys and a dead proxy, so requests are built but not sent.
