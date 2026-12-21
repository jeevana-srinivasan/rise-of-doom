
"""Tests for the hand tracking engine."""

import pytest

from src.config import TrackingConfig
from src.tracking import TrackingEngine, TrackingError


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
