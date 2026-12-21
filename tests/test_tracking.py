
"""Tests for the hand tracking engine."""

import pytest

from types import SimpleNamespace
from src.config import TrackingConfig
from src.tracking import TrackingEngine, TrackingError
from src.tracking import calculate_palm_center
from src.tracking import calculate_palm_dimensions
from src.tracking import calculate_palm_dimensions_pixels


def test_tracking_engine_initialization():
    """Verify that MediaPipe initializes successfully."""

    engine = TrackingEngine(TrackingConfig())

    engine.open()

    assert engine.is_open

    engine.release()

    assert not engine.is_open


def test_tracking_engine_missing_model():
    """Verify that a missing model raises TrackingError."""

    config = TrackingConfig(
        model_path="models/nonexistent.task"
    )

    engine = TrackingEngine(config)

    with pytest.raises(TrackingError):
        engine.open()

    assert not engine.is_open


def test_tracking_engine_context_manager():
    """Verify automatic initialization and cleanup."""

    engine = TrackingEngine(TrackingConfig())

    with engine as tracker:
        assert tracker.is_open

    assert not engine.is_open

def test_calculate_palm_center():
    """Verify palm centre calculation."""

    landmarks = [
        SimpleNamespace(x=0.5, y=0.5)
        for _ in range(21)
    ]

    center = calculate_palm_center(landmarks)

    assert center == (0.5, 0.5)


def test_calculate_palm_center_uses_correct_landmarks():
    """Verify only the five palm landmarks are used."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[0] = SimpleNamespace(x=0.2, y=0.2)
    landmarks[5] = SimpleNamespace(x=0.4, y=0.4)
    landmarks[9] = SimpleNamespace(x=0.6, y=0.6)
    landmarks[13] = SimpleNamespace(x=0.8, y=0.8)
    landmarks[17] = SimpleNamespace(x=1.0, y=1.0)

    center = calculate_palm_center(landmarks)

    assert center == pytest.approx((0.6, 0.6))


def test_calculate_palm_center_rejects_insufficient_landmarks():
    """Verify invalid landmark input is rejected."""

    landmarks = [
        SimpleNamespace(x=0.5, y=0.5)
        for _ in range(10)
    ]

    with pytest.raises(ValueError):
        calculate_palm_center(landmarks)


def test_calculate_palm_dimensions():
    """Verify palm width and length calculations."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    # Wrist
    landmarks[0] = SimpleNamespace(x=0.5, y=0.8)

    # Middle finger MCP
    landmarks[9] = SimpleNamespace(x=0.5, y=0.4)

    # Index finger MCP
    landmarks[5] = SimpleNamespace(x=0.3, y=0.5)

    # Little finger MCP
    landmarks[17] = SimpleNamespace(x=0.7, y=0.5)

    width, length = calculate_palm_dimensions(landmarks)

    assert width == pytest.approx(0.4)
    assert length == pytest.approx(0.4)


def test_calculate_palm_dimensions_uses_correct_landmarks():
    """Verify only the required four landmarks are used."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[0] = SimpleNamespace(x=0.1, y=0.1)
    landmarks[9] = SimpleNamespace(x=0.1, y=0.5)
    landmarks[5] = SimpleNamespace(x=0.2, y=0.3)
    landmarks[17] = SimpleNamespace(x=0.6, y=0.3)

    width, length = calculate_palm_dimensions(landmarks)

    assert width == pytest.approx(0.4)
    assert length == pytest.approx(0.4)


def test_calculate_palm_dimensions_rejects_insufficient_landmarks():
    """Verify invalid landmark input is rejected."""

    landmarks = [
        SimpleNamespace(x=0.5, y=0.5)
        for _ in range(10)
    ]

    with pytest.raises(ValueError):
        calculate_palm_dimensions(landmarks)


def test_calculate_palm_dimensions_pixels():
    """Verify palm dimensions are calculated in pixels."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[0] = SimpleNamespace(x=0.5, y=0.8)
    landmarks[5] = SimpleNamespace(x=0.3, y=0.5)
    landmarks[9] = SimpleNamespace(x=0.5, y=0.4)
    landmarks[17] = SimpleNamespace(x=0.7, y=0.5)

    width, length = calculate_palm_dimensions_pixels(
        landmarks, 1280, 720
    )

    assert width == pytest.approx(512.0)
    assert length == pytest.approx(288.0)


def test_calculate_palm_dimensions_pixels_rejects_insufficient_landmarks():
    """Verify insufficient landmarks are rejected."""

    landmarks = [
        SimpleNamespace(x=0.5, y=0.5)
        for _ in range(10)
    ]

    with pytest.raises(ValueError):
        calculate_palm_dimensions_pixels(
            landmarks, 1280, 720
        )

