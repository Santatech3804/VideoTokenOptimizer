"""Frame sampling utilities.

These functions operate on frame indices only; video decoding is planned separately.
"""


def uniform_sample_indices(frame_count: int, every_n_frames: int) -> list[int]:
    """Return zero-based frame indices sampled at a fixed interval.

    Args:
        frame_count: Total number of frames. Must be non-negative.
        every_n_frames: Positive sampling interval.

    Returns:
        Selected frame indices. The final frame is not forced into the result.
    """
    if frame_count < 0:
        raise ValueError("frame_count must be non-negative")
    if every_n_frames <= 0:
        raise ValueError("every_n_frames must be greater than zero")
    return list(range(0, frame_count, every_n_frames))
