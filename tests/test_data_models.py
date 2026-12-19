"""Unit tests for shared data structures."""

import numpy as np

from src.data_models import FrameData


def test_frame_dimensions():

    image = np.zeros(
        (720, 1280, 3),
        dtype=np.uint8
    )

    frame = FrameData(
        frame_id=1,
        timestamp_ns=1_000_000_000,
        image=image
    )

    assert frame.width == 1280
    assert frame.height == 720


def test_timestamp_conversion():

    image = np.zeros(
        (10, 10, 3),
        dtype=np.uint8
    )

    frame = FrameData(
        frame_id=1,
        timestamp_ns=1_234_567_890,
        image=image
    )

    assert frame.timestamp_ms == 1234
