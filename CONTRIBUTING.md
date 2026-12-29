# Contributing

By taking part you agree to the [Code of Conduct](./CODE_OF_CONDUCT.md). Report vulnerabilities as described in
[SECURITY.md](./SECURITY.md), not in an issue.

## Set up

```bash
uv sync
```

```bash
uv run pre-commit install
```

## Check your change

```bash
uv run ruff check . && uv run ruff format --check . && uv run ty check && uv run pytest
```

None of this needs an API key or calls an API.

## Add or change a notebook

1. The first code cell is `from ai_playground import setup; setup()` on two lines.
2. A cell that needs a key starts with `# requires: OPENAI_API_KEY`. List several names with commas. Add `ALLOW_EXPENSIVE` for
   video and other costly calls.
3. Use the provider's own Python library. If the library does not support a feature, describe it instead of writing raw HTTP.
4. Show the API call in the notebook. Only file handling, prices and key checks belong in `src/ai_playground`.
5. Say when to use the feature, what it costs and what can go wrong.
6. Do not commit outputs. The pre-commit hook removes them.

## Update a model or price

1. Change `src/ai_playground/models.toml` and the check date at the top.
2. Set `retires = "YYYY-MM-DD"` when a shutdown is announced. The tests then fail for each notebook that still uses the model.
3. Note conflicts between sources in `docs/models.md`.

## Update the libraries

```bash
uv lock --upgrade && uv sync && uv run ty check
```

`ty` reports calls that no longer match the new library version.

## Open a pull request

1. For a new notebook or provider, open an issue first.
2. Create a branch from `main` and keep the change to one topic.
3. Add an entry under `[Unreleased]` in `CHANGELOG.md` if a user notices the change.
4. Open the pull request against `main`. CI must pass.
