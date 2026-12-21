"""Main application entry point for Rise of Doom."""

import time
from collections import deque

import cv2

from src.camera import CameraEngine, CameraError
from src.tracking import TrackingEngine, TrackingError
from src.config import CONFIG


def calculate_fps(timestamps: deque) -> float:
    """Calculate FPS using a rolling window of timestamps."""

    if len(timestamps) < 2:
        return 0.0

    elapsed = (
        timestamps[-1] - timestamps[0]
    ) / 1_000_000_000

    if elapsed <= 0:
        return 0.0

    return (len(timestamps) - 1) / elapsed


def draw_fps(frame, fps: float) -> None:
    """Display the current FPS on the video frame."""

    cv2.putText(
        frame,
        f"FPS: {fps:.1f}",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2,
        cv2.LINE_AA
    )


def main() -> int:
    """Initialize and run the Rise of Doom application."""

    window_name = CONFIG.display.window_name

    timestamps = deque(maxlen=60)

    total_frames = 0
    first_frame_timestamp = None
    last_frame_timestamp = None

    exit_code = 0

    print("=" * 45)
    print("          RISE OF DOOM")
    print("=" * 45)

    try:
        with CameraEngine(CONFIG.camera) as camera:

            camera_info = camera.get_camera_info()

            print("\nCamera initialized successfully.")

            for key, value in camera_info.items():
                print(f"{key}: {value}")

            with TrackingEngine(CONFIG.tracking) as tracker:

                print("\nHand tracking initialized successfully.")

                cv2.namedWindow(
                    window_name,
                    cv2.WINDOW_NORMAL
                )

                cv2.resizeWindow(
                    window_name,
                    CONFIG.camera.width,
                    CONFIG.camera.height
                )

                if CONFIG.display.fullscreen:
                    cv2.setWindowProperty(
                        window_name,
                        cv2.WND_PROP_FULLSCREEN,
                        cv2.WINDOW_FULLSCREEN
                    )

                print("\nApplication started.")
                print("Press Q or Esc to exit.\n")

                while True:

                    frame_data = camera.read()

                    if frame_data is not None:

                        frame = frame_data.image

                        # Calculate FPS.
                        current_time = time.monotonic_ns()

                        timestamps.append(current_time)

                        if first_frame_timestamp is None:
                            first_frame_timestamp = current_time

                        last_frame_timestamp = current_time

                        total_frames += 1

                        fps = calculate_fps(timestamps)

                        # Detect hands using MediaPipe.
                        result = tracker.process(frame_data)

                        # Draw detected hand landmarks.
                        tracker.draw_landmarks(frame, result)

                        # Display FPS.
                        if CONFIG.display.show_fps:
                            draw_fps(frame, fps)

                        # Display processed webcam frame.
                        cv2.imshow(window_name, frame)

                    key = cv2.waitKey(1) & 0xFF

                    if key in (ord("q"), ord("Q"), 27):
                        print("Exit requested.")
                        break

                    if total_frames > 0:
                        try:
                            visible = cv2.getWindowProperty(
                                window_name,
                                cv2.WND_PROP_VISIBLE
                            )
                        except cv2.error:
                            break

                        if visible < 1:
                            print("Display window closed.")
                            break

    except CameraError as error:
        print(f"\nCamera error: {error}")
        exit_code = 1

    except TrackingError as error:
        print(f"\nTracking error: {error}")
        exit_code = 1

    except cv2.error as error:
        print(f"\nOpenCV error: {error}")
        exit_code = 1

    except KeyboardInterrupt:
        print("\nApplication interrupted by user.")

    finally:
        cv2.destroyAllWindows()

        print("\n" + "=" * 45)
        print("       SESSION STATISTICS")
        print("=" * 45)

        print(f"Total frames: {total_frames}")

        if (
            total_frames > 1
            and first_frame_timestamp is not None
            and last_frame_timestamp is not None
        ):
            duration = (
                last_frame_timestamp
                - first_frame_timestamp
            ) / 1_000_000_000

            if duration > 0:
                average_fps = (
                    total_frames - 1
                ) / duration

                print(
                    f"Capture duration: "
                    f"{duration:.2f} seconds"
                )

                print(
                    f"Average FPS: {average_fps:.2f}"
                )

        print("Application resources released.")
        print("Rise of Doom terminated.")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
