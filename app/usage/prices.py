"""
Section 15: what a model call costs. Prices are per MILLION tokens, in USD.

    cost = input_tokens × input + cached_tokens × cached + output_tokens × output   (÷ 1M)

Prices change: check https://platform.claude.com/docs/en/about-claude/pricing
and override any of them in .env
without touching the code:

    MODEL_PRICES={"claude-haiku-5-5": [0.10, 0.01, 0.50]}       # input, cached input, output

Cached input: Claude can reuse a prompt PREFIX it has just seen, at a discount, when the
request asks for it (cache_control). DocuMind doesn't ask yet, so cached tokens stay 0.
Embeddings are missing on purpose: they run on this computer and cost nothing.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Price:
    input: float  # per 1M input tokens
    cached: float  # per 1M input tokens read from Claude's prompt cache
    output: float  # per 1M output tokens

    def cost(self, input_tokens: int, output_tokens: int, cached_tokens: int = 0) -> float:
        fresh = max(input_tokens - cached_tokens, 0)
        return (fresh * self.input + cached_tokens * self.cached
                + output_tokens * self.output) / 1_000_000


# Checked December 2026. A dated model name ("claude-haiku-5-5-20261007") matches its prefix.
PRICES: dict[str, Price] = {
    "claude-haiku-5-5": Price(0.10, 0.01, 0.50),  # prompts up to 100,000 tokens
    "claude-sonnet-5-6": Price(2.00, 0.10, 10.00),
    "claude-opus-5-6": Price(4.00, 0.20, 20.00),
}


def price_table(overrides: dict[str, list[float]] | None = None) -> dict[str, Price]:
    """The built-in prices, with MODEL_PRICES from the settings on top."""
    table = dict(PRICES)
    for model, (inp, cached, out) in (overrides or {}).items():
        table[model] = Price(inp, cached, out)
    return table


def price_of(model: str, table: dict[str, Price] | None = None) -> Price | None:
    """The price of `model`: an exact match, else the LONGEST matching prefix
    ("claude-haiku-5-5-20261007" → claude-haiku-5-5, not claude-sonnet-5-6). None: unknown model."""
    table = table or PRICES
    if model in table:
        return table[model]
    matches = [name for name in table if model.startswith(name)]
    return table[max(matches, key=len)] if matches else None
