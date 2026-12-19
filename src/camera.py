"""Webcam initialization and frame capture for Rise of Doom."""

import time

import cv2

from src.config import CameraConfig
from src.data_models import FrameData


class CameraError(RuntimeError):
    """Raised when the camera cannot operate correctly."""

    pass


class CameraEngine:
    """Manages webcam capture and camera resources."""

    def __init__(self, config: CameraConfig):
        self.config = config
        self._capture = None
        self._frame_id = 0
        self._consecutive_failures = 0

    def open(self) -> None:
        """Initialize the webcam and configure capture settings."""

        if self.is_open:
            return

        capture = cv2.VideoCapture(self.config.device_index)

        try:
            if not capture.isOpened():
                raise CameraError(
                    f"Unable to open camera "
                    f"{self.config.device_index}"
                )

            capture.set(
                cv2.CAP_PROP_FRAME_WIDTH,
                self.config.width
            )

            capture.set(
                cv2.CAP_PROP_FRAME_HEIGHT,
                self.config.height
            )

            capture.set(
                cv2.CAP_PROP_FPS,
                self.config.target_fps
            )

        except Exception:
            capture.release()
            raise

        self._capture = capture
        self._frame_id = 0
        self._consecutive_failures = 0

    @property
    def is_open(self) -> bool:
        """Check whether the webcam is available."""

        return (
            self._capture is not None
            and self._capture.isOpened()
        )

    def read(self) -> FrameData | None:
        """Capture and return the next valid webcam frame."""

        if not self.is_open:
            raise CameraError("Camera is not initialized.")

        success, frame = self._capture.read()

        timestamp_ns = time.monotonic_ns()

        if not success or frame is None or frame.size == 0:
            self._consecutive_failures += 1

            if (
                self._consecutive_failures
                >= self.config.max_consecutive_failures
            ):
                raise CameraError(
                    "Maximum consecutive frame capture "
                    "failures reached."
                )

            return None

        self._consecutive_failures = 0

        if self.config.mirror:
            frame = cv2.flip(frame, 1)

        self._frame_id += 1

        return FrameData(
            frame_id=self._frame_id,
            timestamp_ns=timestamp_ns,
            image=frame
        )

    def get_camera_info(self) -> dict:
        """Return camera settings reported by the backend."""

        if not self.is_open:
            raise CameraError("Camera is not initialized.")

        return {
            "device_index": self.config.device_index,
            "width": int(
                self._capture.get(cv2.CAP_PROP_FRAME_WIDTH)
            ),
            "height": int(
                self._capture.get(cv2.CAP_PROP_FRAME_HEIGHT)
            ),
            "reported_fps": self._capture.get(
                cv2.CAP_PROP_FPS
            ),
            "backend": self._capture.getBackendName()
        }

    def release(self) -> None:
        """Release the webcam resource."""

        if self._capture is not None:
            self._capture.release()
            self._capture = None

    def __enter__(self):
        """Initialize the camera when entering a context."""

        self.open()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Release the camera when leaving a context."""

        self.release()
