"""Shared data structures for the Rise of Doom application."""

from dataclasses import dataclass

import numpy as np


@dataclass
class FrameData:
    """Represents a successfully captured webcam frame."""

    frame_id: int
    timestamp_ns: int
    image: np.ndarray

    @property
    def width(self) -> int:
        """Return the actual frame width in pixels."""
        return int(self.image.shape[1])

    @property
    def height(self) -> int:
        """Return the actual frame height in pixels."""
        return int(self.image.shape[0])

    @property
    def timestamp_ms(self) -> int:
        """Return the frame timestamp in milliseconds."""
        return self.timestamp_ns // 1_000_000
