# AI API notebooks playground

[![CI](https://github.com/messeb/py-ai-api-notebooks-playground/actions/workflows/ci.yml/badge.svg)](https://github.com/messeb/py-ai-api-notebooks-playground/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![LinkedIn: messingfeld](https://img.shields.io/badge/LinkedIn-messingfeld-0A66C2?logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0yMC40NDcgMjAuNDUyaC0zLjU1NHYtNS41NjljMC0xLjMyOC0uMDI3LTMuMDM3LTEuODUyLTMuMDM3LTEuODUzIDAtMi4xMzYgMS40NDUtMi4xMzYgMi45Mzl2NS42NjdIOS4zNTFWOWgzLjQxNHYxLjU2MWguMDQ2Yy40NzctLjkgMS42MzctMS44NSAzLjM3LTEuODUgMy42MDEgMCA0LjI2NyAyLjM3IDQuMjY3IDUuNDU1djYuMjg2ek01LjMzNyA3LjQzM2EyLjA2MiAyLjA2MiAwIDEgMSAwLTQuMTI1IDIuMDYyIDIuMDYyIDAgMCAxIDAgNC4xMjV6TTcuMTE5IDIwLjQ1MkgzLjU1NVY5aDMuNTY0djExLjQ1MnpNMjIuMjI1IDBIMS43NzFDLjc5MiAwIDAgLjc3NCAwIDEuNzI5djIwLjU0MkMwIDIzLjIyNy43OTIgMjQgMS43NzEgMjRoMjAuNDUxQzIzLjIgMjQgMjQgMjMuMjI3IDI0IDIyLjI3MVYxLjcyOUMyNCAuNzc0IDIzLjIgMCAyMi4yMjIgMGguMDAzeiIvPjwvc3ZnPg==)](https://www.linkedin.com/in/messingfeld/)

<p align="center">
  <a href="https://platform.claude.com/docs/en/about-claude/models/overview"><img src="https://img.shields.io/badge/Claude-Opus_5.6-D97757?logo=claude&logoColor=white" alt="Claude Opus 5.6"></a>
  <a href="https://developers.openai.com/api/docs/models"><img src="https://img.shields.io/badge/OpenAI-GPT--6.2_Sol-412991?logo=openai&logoColor=white" alt="OpenAI GPT-6.2 Sol"></a>
  <a href="https://ai.google.dev/gemini-api/docs/models"><img src="https://img.shields.io/badge/Gemini-4_Hydrogen-4285F4?logo=googlegemini&logoColor=white" alt="Gemini 4 Hydrogen"></a>
  <a href="https://docs.mistral.ai/models"><img src="https://img.shields.io/badge/Mistral-Large_4-FA520F?logo=mistralai&logoColor=white" alt="Mistral Large 4"></a>
  <a href="https://docs.x.ai/developers/models"><img src="https://img.shields.io/badge/Grok-4.7-111111?logo=x&logoColor=white" alt="Grok 4.7"></a>
  <a href="https://docs.typesafe.ai/models"><img src="https://img.shields.io/badge/TypeSafe-Jev-0F766E" alt="TypeSafe Jev"></a>
</p>

<p align="center"><sub>Main model per provider. All models and prices are in the <a href="./docs/models.md">model catalog</a>.</sub></p>

Runnable Python notebooks for the cloud models of **Anthropic, OpenAI, Google, Mistral and xAI**: which model to use for
what, how to call it with the provider's own Python library, and what it costs. Jev by TypeSafe is included for
classification.

You need no API key to start. Cells without a key are skipped, so every notebook runs from top to bottom.

## Quickstart

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python and all libraries.

```bash
uv sync
```

```bash
uv run jupyter lab notebooks/00_model_overview.ipynb
```

To call the real APIs, copy `.env.example` to `.env` and add the keys you have. These calls are billed.

```bash
cp .env.example .env
```

For Claude you can sign in instead of creating a key:

```bash
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
```

## Notebooks

**Start with the [model overview](./notebooks/00_model_overview.ipynb):** capabilities, prices and a recommendation per use case.

| Use case | Shows | Providers |
|---|---|---|
| [01 Classification and decisions](./notebooks/use_cases/01_classification_and_decisions.ipynb) | Jev, Gemini Decision 2, OpenAI Decisions, small LLMs, moderation, thresholds, evaluation | all + Jev |
| [02 Structured extraction](./notebooks/use_cases/02_structured_extraction.ipynb) | Free text to Pydantic models, business checks | all |
| [03 Tools and agents](./notebooks/use_cases/03_tools_and_agents.ipynb) | The same agent loop five times, limits enforced in code | all |
| [04 Documents and OCR](./notebooks/use_cases/04_documents_and_ocr.ipynb) | Mistral OCR, Claude citations, typed invoices | all |
| [05 Image generation](./notebooks/use_cases/05_image_generation.ipynb) | Nano Banana 3, GPT Image 2.6, Grok Imagine, editing | all |
| [06 Speech](./notebooks/use_cases/06_speech.ipynb) | Transcription, speech output, word error rate | OpenAI, Google, Mistral |
| [07 Voice agents](./notebooks/use_cases/07_voice_agents.ipynb) | GPT-Live, Gemini Live, Mistral, a cascade with Claude | OpenAI, Google, Mistral, Anthropic |
| [08 Video and music](./notebooks/use_cases/08_video_and_music.ipynb) | Omni, Grok Imagine Video, Lyria | Google, xAI |
| [09 Embeddings and RAG](./notebooks/use_cases/09_embeddings_and_rag.ipynb) | Search by meaning, answers with sources | OpenAI, Google, Mistral, Anthropic |
| [10 Web search](./notebooks/use_cases/10_web_search.ipynb) | Current answers with links | all |
| [11 Cost optimization](./notebooks/use_cases/11_cost_optimization.ipynb) | Caching, batch, effort, routing | OpenAI, Google, Anthropic |

| Provider | Basics: first call, streaming, images, typed output |
|---|---|
| Anthropic | [Messages API](./notebooks/providers/anthropic_messages.ipynb) |
| OpenAI | [Responses API](./notebooks/providers/openai_responses.ipynb), [Chat Completions with cost control](./notebooks/providers/openai_chat_completions.ipynb) |
| Google | [Interactions API](./notebooks/providers/google_interactions.ipynb) |
| Mistral | [Chat and conversations](./notebooks/providers/mistral_chat.ipynb) |
| xAI | [Grok](./notebooks/providers/xai_grok.ipynb) |

## Repository

```text
notebooks/          the notebooks, stored without outputs
src/ai_playground/  small helpers and models.toml, the single source for model IDs and prices
data/               synthetic sample files
docs/               price sources, shutdown dates, best practices
tests/              checks that need no API key
```

- [Best practices](./docs/best-practices.md): a checklist for production use
- [Models and sources](./docs/models.md): where the prices come from, what was verified, which models shut down
- [Contributing](./CONTRIBUTING.md): how to add a notebook or update a model
- [Changelog](./CHANGELOG.md): what changed
- [Support](./SUPPORT.md) and [security policy](./SECURITY.md): where to ask and how to report a vulnerability

## What is tested

CI needs no keys and never reaches a provider. For every notebook it

- type-checks the calls against the installed provider libraries,
- runs it without keys, so all API cells are skipped,
- runs it with dummy keys and a dead proxy, so the libraries build and validate each request but cannot send it.

Request shapes are therefore checked, model answers are not. See [what was verified](./docs/models.md#what-was-verified).

## License

[MIT](./LICENSE)
