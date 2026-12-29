import pytest

from ai_playground import cost_usd, data_url, load_catalog, read_pcm, write_wav
from ai_playground.env import missing_requirements, skip_unmet_cells


@pytest.fixture(autouse=True)
def no_keys(monkeypatch, tmp_path):
    for name in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("ANTHROPIC_CONFIG_DIR", str(tmp_path / "anthropic"))


def test_cost_separates_cached_input():
    # gpt-6-luna: 0.10 input, 0.01 cached, 0.50 output per 1M tokens
    assert cost_usd("gpt-6-luna", 1_000_000) == pytest.approx(0.10)
    assert cost_usd("gpt-6-luna", 1_000_000, 1_000_000, cached_tokens=1_000_000) == pytest.approx(0.51)


def test_cost_rejects_models_without_token_price():
    with pytest.raises(ValueError, match="no token price"):
        cost_usd("mistral-ocr-latest", 10)
    with pytest.raises(ValueError, match="cannot exceed"):
        cost_usd("gpt-6-luna", 10, cached_tokens=11)


def test_every_model_has_a_price():
    for model in load_catalog().values():
        assert model.input is not None or model.price_note, model.id


def test_cell_runs_without_requirements():
    lines = ["import os\n"]
    assert skip_unmet_cells(lines) is lines
    assert skip_unmet_cells([]) == []


def test_cell_is_skipped_until_every_variable_is_set(monkeypatch):
    lines = ["# requires: OPENAI_API_KEY, ANTHROPIC_API_KEY\n", "raise RuntimeError\n"]
    monkeypatch.setenv("OPENAI_API_KEY", "x")
    assert missing_requirements(lines[0]) == ["ANTHROPIC_API_KEY"]
    assert "ANTHROPIC_API_KEY" in skip_unmet_cells(lines)[0]
    monkeypatch.setenv("ANTHROPIC_API_KEY", "x")
    assert skip_unmet_cells(lines) is lines


def test_claude_sign_in_counts_as_key(tmp_path):
    credentials = tmp_path / "anthropic" / "credentials"
    credentials.mkdir(parents=True)
    (credentials / "default.json").write_text("{}")
    assert missing_requirements("# requires: ANTHROPIC_API_KEY") == []


def test_wav_round_trip_and_format_check(tmp_path):
    pcm = b"\x01\x00" * 100
    path = write_wav(tmp_path / "a.wav", pcm)
    assert read_pcm(path) == pcm
    with pytest.raises(ValueError, match="16000"):
        read_pcm(path, rate=16_000)


def test_data_url_has_the_mime_type(tmp_path):
    path = tmp_path / "a.png"
    path.write_bytes(b"x")
    assert data_url(path) == "data:image/png;base64,eA=="
