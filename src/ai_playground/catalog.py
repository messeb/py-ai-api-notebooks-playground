"""Read the model catalog (``models.toml``) and estimate request costs from it."""

import tomllib
from dataclasses import dataclass
from functools import cache
from pathlib import Path


@dataclass(frozen=True)
class Model:
    """One model. Token prices are USD per million tokens, ``None`` when billed another way or unknown."""

    id: str
    provider: str
    kind: str
    use_for: str
    input: float | None = None
    cached: float | None = None
    output: float | None = None
    price_note: str = ""
    retires: str = ""


@cache
def load_catalog() -> dict[str, Model]:
    """Return all models by ID."""
    raw = tomllib.loads(Path(__file__).with_name("models.toml").read_text(encoding="utf-8"))
    models = [Model(**entry) for entry in raw["model"]]
    catalog = {model.id: model for model in models}
    if len(catalog) != len(models):
        raise ValueError("models.toml contains a duplicate model ID")
    return catalog


def cost_usd(model_id: str, input_tokens: int, output_tokens: int = 0, cached_tokens: int = 0) -> float:
    """Estimate the cost of one request at standard rates.

    ``input_tokens`` is the total including ``cached_tokens``. ``output_tokens`` must include reasoning
    tokens, which every provider bills as output. Cache writes, long-context surcharges and tool fees
    are not covered.
    """
    model = load_catalog()[model_id]
    if model.input is None or (output_tokens and model.output is None):
        raise ValueError(f"{model_id} has no token price in the catalog: {model.price_note or 'unknown'}")
    if cached_tokens > input_tokens:
        raise ValueError("cached_tokens is part of input_tokens and cannot exceed it")
    cached_rate = model.input if model.cached is None else model.cached
    total = (input_tokens - cached_tokens) * model.input + cached_tokens * cached_rate
    total += output_tokens * (model.output or 0)
    return total / 1_000_000
