"""Simple provider-neutral cost estimation helpers."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CostEstimate:
    estimated_tokens: int
    estimated_cost: float
    currency: str = "USD"


def estimate_cost(
    frame_count: int,
    estimated_tokens_per_frame: int,
    price_per_million_tokens: float,
    currency: str = "USD",
) -> CostEstimate:
    """Estimate input cost using caller-supplied assumptions.

    This is a rough calculator, not a provider billing implementation.
    """
    if frame_count < 0:
        raise ValueError("frame_count must be non-negative")
    if estimated_tokens_per_frame < 0:
        raise ValueError("estimated_tokens_per_frame must be non-negative")
    if price_per_million_tokens < 0:
        raise ValueError("price_per_million_tokens must be non-negative")
    tokens = frame_count * estimated_tokens_per_frame
    cost = (tokens / 1_000_000) * price_per_million_tokens
    return CostEstimate(estimated_tokens=tokens, estimated_cost=cost, currency=currency)
