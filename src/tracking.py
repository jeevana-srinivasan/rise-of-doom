"""Hand tracking implementation for Rise of Doom."""

import cv2
import mediapipe as mp
import math

from pathlib import Path

from src.config import TrackingConfig
from src.data_models import FrameData


class TrackingError(RuntimeError):
    """Raised when the tracking engine cannot operate correctly."""

    pass

PALM_LANDMARK_INDICES = (0, 5, 9, 13, 17)


def calculate_palm_center(hand_landmarks) -> tuple[float, float]:
    """Calculate the estimated palm centre using five landmarks."""

    if len(hand_landmarks) <= max(PALM_LANDMARK_INDICES):
        raise ValueError("Insufficient hand landmarks.")

    center_x = sum(
        hand_landmarks[i].x for i in PALM_LANDMARK_INDICES
    ) / len(PALM_LANDMARK_INDICES)

    center_y = sum(
        hand_landmarks[i].y for i in PALM_LANDMARK_INDICES
    ) / len(PALM_LANDMARK_INDICES)

    return center_x, center_y


def calculate_palm_dimensions(hand_landmarks) -> tuple[float, float]:
    """Estimate palm width and length using hand landmarks."""

    required_indices = (0, 5, 9, 17)

    if len(hand_landmarks) <= max(required_indices):
        raise ValueError("Insufficient hand landmarks.")

    # Extract required landmark coordinates.
    wrist = hand_landmarks[0]
    index_mcp = hand_landmarks[5]
    middle_mcp = hand_landmarks[9]
    little_mcp = hand_landmarks[17]

    # Estimate palm width.
    palm_width = math.hypot(
        little_mcp.x - index_mcp.x,
        little_mcp.y - index_mcp.y
    )

    # Estimate palm length.
    palm_length = math.hypot(
        middle_mcp.x - wrist.x,
        middle_mcp.y - wrist.y
    )

    return palm_width, palm_length


def calculate_palm_dimensions_pixels(
    hand_landmarks,
    frame_width: int,
    frame_height: int
) -> tuple[float, float]:
    """Calculate palm width and length in image pixels."""

    required_indices = (0, 5, 9, 17)

    if len(hand_landmarks) <= max(required_indices):
        raise ValueError("Insufficient hand landmarks.")

    wrist = hand_landmarks[0]
    index_mcp = hand_landmarks[5]
    middle_mcp = hand_landmarks[9]
    little_mcp = hand_landmarks[17]

    # Convert normalized coordinates into pixel coordinates.
    wrist_x, wrist_y = wrist.x * frame_width, wrist.y * frame_height
    index_x, index_y = index_mcp.x * frame_width, index_mcp.y * frame_height
    middle_x, middle_y = middle_mcp.x * frame_width, middle_mcp.y * frame_height
    little_x, little_y = little_mcp.x * frame_width, little_mcp.y * frame_height

    palm_width = math.hypot(
        little_x - index_x,
        little_y - index_y
    )

    palm_length = math.hypot(
        middle_x - wrist_x,
        middle_y - wrist_y
    )

    return palm_width, palm_length


def calculate_palm_orientation(hand_landmarks, frame_width: int = 1, frame_height: int = 1) -> float:
    """Calculate the 2D palm orientation angle in degrees."""

    # Landmarks 5 and 17 are required.
    if len(hand_landmarks) <= 17:
        raise ValueError("Insufficient hand landmarks.")

    index_mcp = hand_landmarks[5]
    little_mcp = hand_landmarks[17]

    # Calculate the difference between the two landmark positions.
    delta_x = (little_mcp.x - index_mcp.x) * frame_width
    delta_y = (little_mcp.y - index_mcp.y) * frame_height

    # An angle cannot be calculated if both points overlap.
    if math.isclose(delta_x, 0.0, rel_tol=0.0, abs_tol=1e-9) and \
       math.isclose(delta_y, 0.0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError(
            "Palm orientation cannot be calculated from identical landmarks."
        )

    # Calculate angle in radians and convert it to degrees.
    angle_radians = math.atan2(delta_y, delta_x)
    angle_degrees = math.degrees(angle_radians)

    return angle_degrees


def get_hand_label(handedness) -> str:
    """Return the most confident left/right hand classification."""

    if not handedness:
        return "Unknown"

    best_classification = max(
        handedness,
        key=lambda classification: classification.score
    )

    return best_classification.category_name



class TrackingEngine:
    """Manages MediaPipe hand landmark detection."""

    def __init__(self, config: TrackingConfig):
        self.config = config
        self._landmarker = None
        self._last_timestamp_ms = -1

    def open(self) -> None:
        """Initialize the MediaPipe hand landmarker."""

        if self._landmarker is not None:
            return

        model_path = Path(self.config.model_path)

        if not model_path.is_file():
            raise TrackingError(
                f"Hand landmarker model not found: {model_path}"
            )

        try:
            options = mp.tasks.vision.HandLandmarkerOptions(
                base_options=mp.tasks.BaseOptions(
                    model_asset_path=str(model_path)
                ),
                running_mode=mp.tasks.vision.RunningMode.VIDEO,
                num_hands=self.config.num_hands,
                min_hand_detection_confidence=(
                    self.config.min_hand_detection_confidence
                ),
                min_hand_presence_confidence=(
                    self.config.min_hand_presence_confidence
                ),
                min_tracking_confidence=(
                    self.config.min_tracking_confidence
                )
            )

            self._landmarker = (
                mp.tasks.vision.HandLandmarker.create_from_options(
                    options
                )
            )

        except Exception as error:
            raise TrackingError(
                f"Failed to initialize hand tracking: {error}"
            ) from error

    @property
    def is_open(self) -> bool:
        """Check whether the tracking engine is initialized."""

        return self._landmarker is not None

    
    def process(self, frame_data: FrameData):
        """Detect hand landmarks in a captured camera frame."""

        if not self.is_open:
            raise TrackingError(
                "Tracking engine is not initialized."
            )

        # Convert nanoseconds to milliseconds.
        timestamp_ms = frame_data.timestamp_ns // 1_000_000

        # Ensure timestamps are strictly increasing.
        timestamp_ms = max(
            timestamp_ms,
            self._last_timestamp_ms + 1
        )

        self._last_timestamp_ms = timestamp_ms

        # Convert OpenCV BGR image to RGB.
        rgb_frame = cv2.cvtColor(
            frame_data.image,
            cv2.COLOR_BGR2RGB
        )

        # Wrap the image in MediaPipe's image format.
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        try:
            result = self._landmarker.detect_for_video(
                mp_image,
                timestamp_ms
            )

        except Exception as error:
            raise TrackingError(
                f"Hand tracking failed: {error}"
            ) from error

        return result

    def draw_landmarks(self, frame, result) -> None:
        """Draw detected hand landmarks and connections on a frame."""

        height, width = frame.shape[:2]

        connections = (
            mp.tasks.vision.HandLandmarksConnections.HAND_CONNECTIONS
        )

        for hand_index, hand_landmarks in enumerate(result.hand_landmarks):
            # Get the handedness classification for this detected hand.
            if hand_index < len(result.handedness):
                hand_label = get_hand_label(result.handedness[hand_index])
            else:
                hand_label = "Unknown"
            # Convert normalized landmark coordinates to pixel coordinates.
            points = []
            for landmark in hand_landmarks:
                x = int(landmark.x * width)
                y = int(landmark.y * height)
                points.append((x, y))

            # Draw connections between landmarks.
            for connection in connections:
                start = points[connection.start]
                end = points[connection.end]

                cv2.line(
                    frame, start, end,
                    (0, 255, 0), 2, cv2.LINE_AA
                )

            # Draw individual landmark points.
            for point in points:
                cv2.circle(
                    frame, point, 4,
                    (0, 255, 255), -1, cv2.LINE_AA
                )

            # Calculate the estimated palm centre.
            center_x, center_y = calculate_palm_center(hand_landmarks)

            # Convert normalized coordinates to pixel coordinates.
            palm_center = (
                int(center_x * width),
                int(center_y * height)
            )

            # Draw the palm centre.
            cv2.circle(
                frame,
                palm_center,
                8,
                (255, 0, 255),
                -1,
                cv2.LINE_AA
            )

            # Calculate palm dimensions in pixels.
            palm_width, palm_length = calculate_palm_dimensions_pixels(
                hand_landmarks,
                width,
                height
            )

            # Calculate the palm's image-space orientation.
            palm_angle = calculate_palm_orientation(
                hand_landmarks,
                width,
                height
            )

            # Draw the line used to estimate palm orientation.
            cv2.line(
                frame,
                points[5],
                points[17],
                (255, 0, 255),
                3,
                cv2.LINE_AA
            )

            # Display palm dimensions.
            cv2.putText(
                frame,
                f"W: {palm_width:.1f}px  L: {palm_length:.1f}px",
                (palm_center[0] + 15, palm_center[1] - 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 0, 255),
                2,
                cv2.LINE_AA
            )

            # Display palm orientation.
            cv2.putText(
                frame,
                f"Angle: {palm_angle:.1f} deg",
                (palm_center[0] + 15, palm_center[1] + 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 0, 255),
                2,
                cv2.LINE_AA
            )

            # Display the detected hand identity.
            cv2.putText(
                frame,
                f"Hand: {hand_label}",
                (palm_center[0] + 15, palm_center[1] + 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 0, 255),
                2,
                cv2.LINE_AA
            )


    def release(self) -> None:
        """Release MediaPipe resources."""

        if self._landmarker is not None:
            self._landmarker.close()
            self._landmarker = None

        self._last_timestamp_ms = -1

    def __enter__(self):
        """Initialize tracking when entering a context."""

        self.open()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Release tracking resources when leaving a context."""

        self.release()
