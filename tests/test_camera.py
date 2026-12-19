"""Unit tests for the Rise of Doom camera engine."""

from unittest.mock import MagicMock

import cv2
import numpy as np
import pytest

from src.camera import CameraEngine, CameraError
from src.config import CameraConfig
from src.data_models import FrameData


@pytest.fixture
def mock_capture(monkeypatch):
    """Provide a simulated OpenCV camera."""

    capture = MagicMock()

    capture.isOpened.return_value = True

    # Create a synthetic 720p colour frame.
    frame = np.zeros(
        (720, 1280, 3),
        dtype=np.uint8
    )

    capture.read.return_value = (True, frame)
    capture.set.return_value = True

    # Replace the real VideoCapture constructor.
    monkeypatch.setattr(
        "src.camera.cv2.VideoCapture",
        lambda *args, **kwargs: capture
    )

    return capture


def test_camera_initialization(mock_capture):
    """Verify successful camera initialization."""

    camera = CameraEngine(CameraConfig())

    try:
        camera.open()

        assert camera.is_open is True

        mock_capture.set.assert_any_call(
            cv2.CAP_PROP_FRAME_WIDTH, 1280
        )

        mock_capture.set.assert_any_call(
            cv2.CAP_PROP_FRAME_HEIGHT, 720
        )

        mock_capture.set.assert_any_call(
            cv2.CAP_PROP_FPS, 30
        )

    finally:
        camera.release()


def test_camera_initialization_failure(mock_capture):
    """Verify handling of an unavailable camera."""

    mock_capture.isOpened.return_value = False

    camera = CameraEngine(CameraConfig())

    with pytest.raises(CameraError):
        camera.open()

    assert camera.is_open is False

    mock_capture.release.assert_called_once()


def test_successful_frame_capture(mock_capture):
    """Verify the captured FrameData structure."""

    with CameraEngine(CameraConfig()) as camera:

        frame = camera.read()

        assert isinstance(frame, FrameData)
        assert frame.frame_id == 1
        assert frame.width == 1280
        assert frame.height == 720
        assert frame.image.shape == (720, 1280, 3)
        assert frame.timestamp_ns > 0


def test_sequential_frame_ids(mock_capture):
    """Verify that frame IDs increase sequentially."""

    with CameraEngine(CameraConfig()) as camera:

        first = camera.read()
        second = camera.read()
        third = camera.read()

        assert first.frame_id == 1
        assert second.frame_id == 2
        assert third.frame_id == 3

        assert first.timestamp_ns <= second.timestamp_ns
        assert second.timestamp_ns <= third.timestamp_ns


def test_read_before_initialization():
    """Verify that reading an unopened camera fails."""

    camera = CameraEngine(CameraConfig())

    with pytest.raises(CameraError):
        camera.read()


def test_temporary_capture_failure(mock_capture):
    """Verify recovery from a temporary capture failure."""

    valid_frame = np.zeros(
        (720, 1280, 3),
        dtype=np.uint8
    )

    mock_capture.read.side_effect = [
        (False, None),
        (True, valid_frame)
    ]

    with CameraEngine(CameraConfig()) as camera:

        failed_frame = camera.read()
        recovered_frame = camera.read()

        assert failed_frame is None
        assert isinstance(recovered_frame, FrameData)
        assert recovered_frame.frame_id == 1


def test_consecutive_capture_failures(mock_capture):
    """Verify that repeated failures raise CameraError."""

    mock_capture.read.return_value = (False, None)

    config = CameraConfig(
        max_consecutive_failures=5
    )

    with CameraEngine(config) as camera:

        for _ in range(4):
            assert camera.read() is None

        with pytest.raises(CameraError):
            camera.read()


def test_frame_mirroring(mock_capture):
    """Verify horizontal frame flipping."""

    original = np.zeros(
        (2, 3, 3),
        dtype=np.uint8
    )

    original[:, 0] = (0, 0, 255)

    mock_capture.read.return_value = (True, original)

    with CameraEngine(CameraConfig(mirror=True)) as camera:

        frame = camera.read()

        expected = original[:, ::-1]

        assert np.array_equal(frame.image, expected)


def test_mirroring_disabled(mock_capture):
    """Verify that mirroring can be disabled."""

    original = np.zeros(
        (2, 3, 3),
        dtype=np.uint8
    )

    original[:, 0] = (0, 0, 255)

    mock_capture.read.return_value = (True, original)

    with CameraEngine(CameraConfig(mirror=False)) as camera:

        frame = camera.read()

        assert np.array_equal(frame.image, original)


def test_camera_resource_cleanup(mock_capture):
    """Verify that the camera is released after use."""

    with CameraEngine(CameraConfig()) as camera:
        assert camera.is_open is True

    mock_capture.release.assert_called_once()

    assert camera.is_open is False


def test_cleanup_after_exception(mock_capture):
    """Verify resource cleanup when an exception occurs."""

    camera = CameraEngine(CameraConfig())

    with pytest.raises(RuntimeError):
        with camera:
            raise RuntimeError("Simulated processing error")

    mock_capture.release.assert_called_once()

    assert camera.is_open is False
