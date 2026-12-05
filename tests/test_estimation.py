import pytest

from video_token_optimizer import estimate_cost


def test_estimate_cost_uses_supplied_assumptions():
    result = estimate_cost(10, 200, 3.0)
    assert result.estimated_tokens == 2000
    assert result.estimated_cost == pytest.approx(0.006)
    assert result.currency == "USD"


def test_estimate_cost_rejects_negative_values():
    with pytest.raises(ValueError):
        estimate_cost(-1, 100, 1.0)
