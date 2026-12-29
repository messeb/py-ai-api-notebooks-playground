# Best practices for LLM APIs

A checklist for the step from a notebook to production.

## Choose a model

- Write 50 to 200 test cases from real data first. Without them, every model choice is a guess.
- Start with a strong model to see if the task works at all, then move down until the tests fail.
- Compare cost per solved task, not price per token.
- Pin versions in production. An alias such as `-latest` can change your results overnight.
- Keep model IDs in one place and check the providers' shutdown pages every month.

## Keys and data

- Keep keys in `.env` locally and in a secret manager in production. Use one key per app and environment, with a spending limit.
- Never ship a key in a browser or mobile app. Use short-lived tokens for voice sessions.
- Know where data is processed, how long it is kept and whether it is used for training. This can differ per model and plan.
- Remove personal data the task does not need.

## Calls

- Set a timeout and an output limit. Let the library retry rate limits and server errors.
- Check why the model stopped before you use the text: limit reached, refusal, tool call.
- Use structured output instead of parsing text, then check the values in code.
- Stream when a person is waiting. Use the batch API when nobody is.

## Agents and tools

- Enforce permissions and limits in code, never in the prompt.
- Treat all text from websites, documents and tools as untrusted. It can contain instructions.
- Limit the number of steps, the cost and the runtime. Ask a person before money or data moves.

## Operate

- Log model, version, tokens, cached tokens, cost, duration and stop reason for each request.
- Run your test cases after every change to a prompt, model or library.
- Have a second provider or a fallback answer for outages.
- Tell users when they talk to an AI, and label generated media.
