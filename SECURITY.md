# Security Policy

## Supported Versions

Only the current state of the `main` branch is supported.

## Reporting a Vulnerability

**Do not open a public GitHub issue for security vulnerabilities.**

Report via [GitHub Private Vulnerability Reporting](https://github.com/messeb/py-ai-api-notebooks-playground/security/advisories/new).

Include:

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

This is a playground maintained by one person, so there is no guaranteed response time.

Report problems in a provider's library or API to that provider.

## If You Leaked an API Key

Revoke it at the provider first. Deleting the commit is not enough, because the key stays readable in forks and caches.

## Security Best Practices

- Keep keys in `.env`, which Git ignores. Never write them into a notebook cell.
- Install the pre-commit hook. It removes notebook outputs, which can contain private data.
- Use a separate key with a spending limit for experiments.
