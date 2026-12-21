"""Centralized configuration for the Rise of Doom application."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class CameraConfig:
    """Configuration settings for webcam capture."""

    device_index: int = 0
    width: int = 1280
    height: int = 720
    target_fps: int = 30
    mirror: bool = True
    max_consecutive_failures: int = 5


@dataclass(frozen=True)
class DisplayConfig:
    """Configuration settings for the application window."""

    window_name: str = "Rise of Doom"
    show_fps: bool = True
    fullscreen: bool = False

@dataclass(frozen=True)
class TrackingConfig:
    """Configuration settings for computer vision tracking."""

    model_path: str = "models/hand_landmarker.task"
    num_hands: int = 2
    min_hand_detection_confidence: float = 0.5
    min_hand_presence_confidence: float = 0.5
    min_tracking_confidence: float = 0.5


@dataclass(frozen=True)
class AppConfig:
    """Centralized application configuration."""

    camera: CameraConfig = field(default_factory=CameraConfig)
    display: DisplayConfig = field(default_factory=DisplayConfig)
    tracking: TrackingConfig = field(default_factory=TrackingConfig)


CONFIG = AppConfig()
