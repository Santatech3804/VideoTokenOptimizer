import pytest

from video_token_optimizer import uniform_sample_indices


def test_uniform_sampling_returns_expected_indices():
    assert uniform_sample_indices(10, 3) == [0, 3, 6, 9]


def test_sampling_empty_video():
    assert uniform_sample_indices(0, 2) == []


@pytest.mark.parametrize(
    ("frame_count", "interval"),
    [(-1, 2), (10, 0), (10, -1)],
)
def test_sampling_rejects_invalid_inputs(frame_count, interval):
    with pytest.raises(ValueError):
        uniform_sample_indices(frame_count, interval)
