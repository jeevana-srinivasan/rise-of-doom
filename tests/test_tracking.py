
"""Tests for the hand tracking engine."""

import pytest
import math

from types import SimpleNamespace
from src.config import TrackingConfig
from src.tracking import TrackingEngine, TrackingError
from src.tracking import calculate_palm_center
from src.tracking import calculate_palm_dimensions
from src.tracking import calculate_palm_dimensions_pixels
from src.tracking import calculate_palm_orientation
from src.tracking import get_hand_label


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


def test_calculate_palm_orientation_horizontal():
    """Verify horizontal palm orientation is zero degrees."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[5] = SimpleNamespace(x=0.2, y=0.5)
    landmarks[17] = SimpleNamespace(x=0.6, y=0.5)

    angle = calculate_palm_orientation(landmarks)

    assert angle == pytest.approx(0.0)


def test_calculate_palm_orientation_positive_angle():
    """Verify downward tilt produces a positive angle."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[5] = SimpleNamespace(x=0.2, y=0.2)
    landmarks[17] = SimpleNamespace(x=0.6, y=0.6)

    angle = calculate_palm_orientation(landmarks)

    assert angle == pytest.approx(45.0)


def test_calculate_palm_orientation_negative_angle():
    """Verify upward tilt produces a negative angle."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[5] = SimpleNamespace(x=0.2, y=0.6)
    landmarks[17] = SimpleNamespace(x=0.6, y=0.2)

    angle = calculate_palm_orientation(landmarks)

    assert angle == pytest.approx(-45.0)


def test_calculate_palm_orientation_vertical():
    """Verify vertical palm orientation produces 90 degrees."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[5] = SimpleNamespace(x=0.5, y=0.2)
    landmarks[17] = SimpleNamespace(x=0.5, y=0.6)

    angle = calculate_palm_orientation(landmarks)

    assert angle == pytest.approx(90.0)


def test_calculate_palm_orientation_rejects_insufficient_landmarks():
    """Verify insufficient landmarks are rejected."""

    landmarks = [
        SimpleNamespace(x=0.5, y=0.5)
        for _ in range(10)
    ]

    with pytest.raises(ValueError):
        calculate_palm_orientation(landmarks)


def test_calculate_palm_orientation_rejects_identical_points():
    """Verify overlapping landmarks do not produce an orientation."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[5] = SimpleNamespace(x=0.5, y=0.5)
    landmarks[17] = SimpleNamespace(x=0.5, y=0.5)

    with pytest.raises(ValueError):
        calculate_palm_orientation(landmarks)

def test_calculate_palm_orientation_accounts_for_frame_dimensions():
    """Verify orientation uses actual image pixel dimensions."""

    landmarks = [
        SimpleNamespace(x=0.0, y=0.0)
        for _ in range(21)
    ]

    landmarks[5] = SimpleNamespace(x=0.2, y=0.2)
    landmarks[17] = SimpleNamespace(x=0.6, y=0.6)

    angle = calculate_palm_orientation(
        landmarks,
        frame_width=1280,
        frame_height=720
    )

    expected_angle = math.degrees(
        math.atan2(288, 512)
    )

    assert angle == pytest.approx(expected_angle)


def test_get_hand_label_returns_left():
    """Verify left-hand classification."""

    classifications = [
        SimpleNamespace(category_name="Left", score=0.95)
    ]

    assert get_hand_label(classifications) == "Left"


def test_get_hand_label_returns_right():
    """Verify right-hand classification."""

    classifications = [
        SimpleNamespace(category_name="Right", score=0.92)
    ]

    assert get_hand_label(classifications) == "Right"


def test_get_hand_label_selects_highest_confidence():
    """Verify the classification with the highest score is selected."""

    classifications = [
        SimpleNamespace(category_name="Left", score=0.30),
        SimpleNamespace(category_name="Right", score=0.90)
    ]

    assert get_hand_label(classifications) == "Right"


def test_get_hand_label_returns_unknown_when_empty():
    """Verify empty classifications are handled safely."""

    assert get_hand_label([]) == "Unknown"


