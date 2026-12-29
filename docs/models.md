# Models, prices and sources

All model IDs and prices live in [`models.toml`](../src/ai_playground/models.toml). The
[model overview notebook](../notebooks/00_model_overview.ipynb) shows them as tables.

**Checked on 2026-12-29.** Prices change often. Check the provider page before you plan a budget.

## Sources

| Provider | Models | Prices |
|---|---|---|
| Anthropic | [Models](https://platform.claude.com/docs/en/about-claude/models/overview) | [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| OpenAI | [Models](https://developers.openai.com/api/docs/models) | [Pricing](https://developers.openai.com/api/docs/pricing) |
| Google | [Models](https://ai.google.dev/gemini-api/docs/models) | [Pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| Mistral | [Models](https://docs.mistral.ai/models) | [Pricing](https://docs.mistral.ai/inference/pricing) |
| xAI | [Models](https://docs.x.ai/developers/models) | [Pricing](https://docs.x.ai/developers/pricing) |
| TypeSafe (Jev) | [Models](https://docs.typesafe.ai/models) | [Pricing](https://typesafe.ai/pricing) |

The prices were collected through web search results for these pages, not from a direct download of each page.

## Where sources disagree

| Model | Conflict | Value used |
|---|---|---|
| `grok-voice-latest` | $0.05 or $0.08 per minute | both, as a range |
| `gemini-4-neon` | $1.50 input on Vertex AI, $3.00 on the Gemini API | $3.00 |
| `gpt-6.3-astra` | The model page shows the higher long-context rates | the standard rate |
| `voxtral-mini-latest` | The alias may still serve Transcribe 2 | the Transcribe 3 price |

Promotions that end on 2026-12-31 are not used: `gemini-3.8-flash`, `gemini-3.8-flash-tts` and `jev-latest` are half price
until then.

## What was verified

| Check | Covers |
|---|---|
| Type check against the installed libraries | Every notebook |
| Run without keys | Every notebook, with the API cells skipped |
| Run with dummy keys and no network | Every request that does not depend on an earlier answer is built and validated by the library |
| A few calls while the repo was built | Google only: text, tools, decisions, one image, speech, transcription, embeddings, search, Gemini Live. These calls came before the final notebooks. |
| Never called | Anthropic, OpenAI, Mistral, xAI, TypeSafe, and Google video and music |

Google behaviour seen in those calls:

- `gemini-decision-2` and `gemini-3.8-flash-tts` returned 404 with the library's default API version and worked with `v1beta`.
- `gemini-embedding-2` returned one combined vector for a list of strings.
- `gemini-4-argon` returned 404 because it is closed to new users.

## Shutdown dates

The first version of this repo used several OpenAI models that are retired or about to be. From the
[OpenAI deprecations page](https://developers.openai.com/api/docs/deprecations):

| Model | Shutdown | Use instead |
|---|---|---|
| `gpt-4`, `gpt-3.5-turbo`, `gpt-4.1-nano`, `o1`, `o3-mini`, `o4-mini` | 2026-10-23 | `gpt-6-luna` or `gpt-6.2-sol` |
| `o3`, `gpt-5` | 2026-12-11 | `gpt-6.2-sol` |
| `gpt-4o`, `gpt-4.1` | 2027-01-14 | `gpt-6.1-terra` or `gpt-6.2-sol` |
| `tts-1`, `gpt-4o-mini-tts` | 2027-01-06 | `gpt-realtime-2.1-mini` |
| Sora and the Videos API | 2026-09-24 | another provider |

The replacements in the last column are suggestions by task and price, except for the speech models, where OpenAI names the
successor.
