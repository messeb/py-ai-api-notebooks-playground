"""Checks that need no API key and never reach a provider."""

import re
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

from ai_playground import load_catalog
from ai_playground.env import KEYS, REPO_ROOT

NOTEBOOKS = sorted((REPO_ROOT / "notebooks").rglob("*.ipynb"))
MODEL_ID = re.compile(
    r"""["']((?:claude|gpt|gemini|mistral|voxtral|grok|jev|lyria|text-embedding|omni-moderation)-[\w.-]+)["']"""
)
CLIENT = re.compile(r"\b(?:Anthropic|OpenAI|AsyncOpenAI|Mistral|XAI|TypeSafeClient|genai\.Client)\(")
LINK = re.compile(r"\]\((\.[^)#]+)")

UNREACHABLE = "http://127.0.0.1:9"
EXPECTED_ERRORS = {
    # What each library raises when it cannot connect
    "APIConnectionError",
    "ConnectError",
    "ConnectionRefusedError",
    "RealtimeTranscriptionException",
    "TypeSafeAPIConnectionError",
    "_InactiveRpcError",
    # A later cell uses the result of a failed one. ruff and ty report real typos.
    "NameError",
    "FileNotFoundError",
}

pytestmark = pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.stem)


def code_cells(path: Path) -> list[str]:
    return [cell.source for cell in nbformat.read(path, as_version=4).cells if cell.cell_type == "code"]


def test_models_are_in_the_catalog_and_not_retiring(path: Path):
    catalog = load_catalog()
    for model_id in MODEL_ID.findall("\n".join(code_cells(path))):
        assert model_id in catalog, f"add {model_id} to models.toml"
        assert not catalog[model_id].retires, f"{model_id} is shut down on {catalog[model_id].retires}"


def test_cells_that_create_a_client_name_their_key(path: Path):
    for source in code_cells(path):
        if CLIENT.search(source):
            assert source.startswith("# requires: "), source


def test_notebook_has_no_outputs(path: Path):
    for cell in nbformat.read(path, as_version=4).cells:
        assert not cell.get("outputs"), "run: uv run pre-commit run --all-files"


def test_relative_links_exist(path: Path):
    for cell in nbformat.read(path, as_version=4).cells:
        for target in LINK.findall(cell.source if cell.cell_type == "markdown" else ""):
            assert (path.parent / target).exists(), target


def test_notebook_runs_without_keys(path: Path, monkeypatch, tmp_path):
    for name in KEYS:
        monkeypatch.setenv(name, "")  # set but empty, so a local .env cannot fill it in
    monkeypatch.setenv("ANTHROPIC_CONFIG_DIR", str(tmp_path))
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=120, resources={"metadata": {"path": str(path.parent)}}).execute()


def test_requests_can_be_built(path: Path, monkeypatch, tmp_path):
    """Run the API cells with dummy keys and a dead proxy: requests are validated, nothing is sent."""
    for name in KEYS:
        monkeypatch.setenv(name, "1")
    monkeypatch.setenv("ANTHROPIC_CONFIG_DIR", str(tmp_path))
    for name in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "GRPC_PROXY"):
        monkeypatch.setenv(name, UNREACHABLE)
        monkeypatch.setenv(name.lower(), UNREACHABLE)
    for name in ("NO_PROXY", "no_proxy", "GOOGLE_API_KEY"):
        monkeypatch.delenv(name, raising=False)

    notebook = nbformat.read(path, as_version=4)
    resources = {"metadata": {"path": str(path.parent)}}
    NotebookClient(notebook, timeout=120, allow_errors=True, resources=resources).execute()

    errors = [
        output
        for cell in notebook.cells
        for output in cell.get("outputs", [])
        if output.output_type == "error"
    ]
    assert errors, "no cell called an API"
    assert not [f"{e.ename}: {e.evalue}" for e in errors if e.ename not in EXPECTED_ERRORS]
