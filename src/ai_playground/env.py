"""Load API keys and skip notebook cells whose key is missing.

A cell states what it needs in its first line:

    # requires: OPENAI_API_KEY

If a listed variable is unset, the cell prints a short notice instead of running. That keeps every
notebook runnable from top to bottom with any subset of keys, including none (as in CI).
"""

import os
import re
from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]

KEYS = {
    "ANTHROPIC_API_KEY": "https://platform.claude.com/settings/keys",
    "OPENAI_API_KEY": "https://platform.openai.com/api-keys",
    "GEMINI_API_KEY": "https://aistudio.google.com/apikey",
    "MISTRAL_API_KEY": "https://console.mistral.ai/api-keys",
    "XAI_API_KEY": "https://console.x.ai",
    "TYPESAFE_API_KEY": "https://typesafe.ai",
    "ALLOW_EXPENSIVE": "set to 1 in .env to allow video and music generation",
}

_REQUIRES = re.compile(r"^#\s*requires:\s*(.+)$")


def is_available(name: str) -> bool:
    """Return whether a variable is set. Claude also accepts a sign-in made with ``ant auth login``."""
    if os.environ.get(name):
        return True
    if name != "ANTHROPIC_API_KEY":
        return False
    config = Path(os.environ.get("ANTHROPIC_CONFIG_DIR", Path.home() / ".config" / "anthropic"))
    return any((config / "credentials").glob("*.json"))


def missing_requirements(first_line: str) -> list[str]:
    """Return the variables named in a ``# requires:`` line that are not set."""
    match = _REQUIRES.match(first_line.strip())
    if not match:
        return []
    names = [name.strip() for name in match.group(1).split(",")]
    return [name for name in names if not is_available(name)]


def skip_unmet_cells(lines: list[str]) -> list[str]:
    """IPython input transformer: replace a cell with a notice when a requirement is missing."""
    missing = missing_requirements(lines[0]) if lines else []
    if not missing:
        return lines
    return [f"print({'Skipped: set ' + ', '.join(missing) + ' in .env to run this cell.'!r})\n"]


def setup() -> None:
    """Load ``.env``, enable ``# requires:`` lines and show which keys are available."""
    from IPython.core.getipython import get_ipython

    load_dotenv(REPO_ROOT / ".env")
    shell = get_ipython()
    if shell is not None:
        transformers = shell.input_transformers_cleanup
        # Compare by name so that re-running the cell after a module reload does not stack hooks.
        transformers[:] = [t for t in transformers if getattr(t, "__name__", "") != "skip_unmet_cells"]
        transformers.append(skip_unmet_cells)

    for name, hint in KEYS.items():
        available = is_available(name)
        print("✅" if available else "--", f"{name:<18}", "" if available else hint)
