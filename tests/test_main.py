"""Unit tests for application utility functions."""

from collections import deque

import pytest

from src.main import calculate_fps


def test_fps_with_insufficient_timestamps():

    assert calculate_fps(deque()) == 0.0
    assert calculate_fps(deque([100])) == 0.0


def test_fps_calculation():

    timestamps = deque([
        0,
        50_000_000,
        100_000_000
    ])

    assert calculate_fps(timestamps) == pytest.approx(20.0)


def test_fps_with_zero_elapsed_time():

    timestamps = deque([
        100,
        100
    ])

    assert calculate_fps(timestamps) == 0.0
