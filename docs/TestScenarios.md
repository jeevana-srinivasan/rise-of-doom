# Rise of Doom — Testing Documentation

## 1. Introduction

This document records the testing strategy, test scenarios, expected results and actual verification results of the Rise of Doom application.

Testing shall be performed incrementally throughout development.

## 2. Testing Strategy

The project uses:

- Unit testing.
- Integration testing.
- Manual functional testing.
- Negative path testing.
- Regression testing.
- Performance benchmarking.

Pytest is used as the automated testing framework.

Python's unittest.mock module and Pytest's monkeypatch fixture are used to simulate hardware dependencies where appropriate.

## 3. Phase 2 — Camera Engine Testing

### 3.1 Testing Environment

| Component | Specification |
|---|---|
| Operating System | Windows 11, 64-bit |
| Python | 3.13.7 |
| Pytest | 9.2.0 |
| OpenCV Runtime | 5.1.0 |
| Camera | Integrated Webcam |
| Camera Backend | Microsoft Media Foundation (MSMF) |

### 3.2 Automated Camera Engine Tests

| Test ID | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| CAM-01 | Successful camera initialization | Camera opens with requested settings | Passed |
| CAM-02 | Camera initialization failure | CameraError raised and resource released | Passed |
| CAM-03 | Successful frame capture | Valid FrameData returned | Passed |
| CAM-04 | Sequential frame capture | Frame IDs and timestamps remain ordered | Passed |
| CAM-05 | Read before initialization | CameraError raised | Passed |
| CAM-06 | Temporary capture failure | Subsequent capture recovers | Passed |
| CAM-07 | Consecutive capture failures | CameraError raised after configured limit | Passed |
| CAM-08 | Mirroring enabled | Frame horizontally flipped | Passed |
| CAM-09 | Mirroring disabled | Original frame preserved | Passed |
| CAM-10 | Normal context termination | Camera resource released | Passed |
| CAM-11 | Exception during processing | Camera resource released | Passed |

### 3.3 Frame Data Tests

| Test ID | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| DATA-01 | Frame dimension calculation | Correct width and height returned | Passed |
| DATA-02 | Timestamp conversion | Nanoseconds correctly converted to milliseconds | Passed |

### 3.4 FPS Calculation Tests

| Test ID | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| FPS-01 | Insufficient timestamps | FPS returned as zero | Passed |
| FPS-02 | Valid frame timestamps | Correct FPS calculated | Passed |
| FPS-03 | Zero elapsed time | Division-by-zero avoided | Passed |

### 3.5 Manual Integration Testing

| Test ID | Test Scenario | Actual Result | Status |
|---|---|---|---|
| INT-01 | Initialize physical webcam | Camera initialized successfully | Passed |
| INT-02 | Verify camera resolution | 1280 × 720 | Passed |
| INT-03 | Verify camera backend | MSMF | Passed |
| INT-04 | Capture consecutive frames | 10 successful frames | Passed |
| INT-05 | Execute continuous camera application | 986 frames processed | Passed |
| INT-06 | Measure baseline frame rate | 28.68 FPS | Passed |
| INT-07 | Exit using keyboard control | Normal termination | Passed |
| INT-08 | Release physical camera after capture | Camera release confirmed | Passed |
| INT-09 | Close application using window close button | Not independently verified | Pending |
| INT-10 | Visually verify live mirroring | Requires explicit visual confirmation | Pending |

### 3.6 Automated Test Execution

Command:

    python -m pytest tests/ -v

Results:

| Metric | Value |
|---|---|
| Total Tests | 16 |
| Passed | 16 |
| Failed | 0 |
| Execution Time | 0.56 seconds |
| Test Pass Rate | 100% |

### 3.7 Test Files

- tests/test_camera.py
- tests/test_data_models.py
- tests/test_main.py

### 3.8 Mocking Strategy

Physical camera interaction is replaced with a simulated OpenCV VideoCapture object in automated camera tests.

Synthetic NumPy images are used to verify:

- Frame processing.
- Image dimensions.
- Frame mirroring.
- Sequential frame identifiers.
- Capture failure handling.
- Resource cleanup.

The simulated camera enables deterministic testing without requiring access to physical webcam hardware.

Actual webcam functionality is evaluated separately through integration testing.

## 4. Regression Testing

All existing automated tests shall be rerun after major implementation changes.

Future development phases shall introduce additional tests for:

- Hand landmark processing.
- Face landmark processing.
- Pose landmark processing.
- Gesture recognition.
- Gesture sequence validation.
- Application state transitions.
- Image compositing.
- Dynamic armour attachment.
- Progressive transformation.
- Reverse transformation.

## 5. Testing Limitations

The current automated tests verify isolated camera engine behaviour and utility functions.

They do not establish:

- Complete application code coverage.
- Reliability across every camera model.
- Computer vision inference performance.
- Gesture recognition accuracy.
- Visual rendering accuracy.
- Long-duration application stability.

These aspects shall be evaluated during subsequent implementation phases.

## 6. Current Testing Status

Phase 2 automated tests: Passed.

Physical webcam capture: Verified.

Baseline performance: Target achieved.


## Hand Tracking — Initial Integration Tests

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| HT-01 | Initialize tracking engine | Model loads successfully | Successful | Pass |
| HT-02 | Detect one hand | 21 landmarks detected | Verified | Pass |
| HT-03 | Detect two hands | Both hands detected | Verified | Pass |
| HT-04 | Move hand horizontally | Landmarks follow movement | Verified | Pass |
| HT-05 | Rotate wrist | Landmark positions respond | Verified | Pass |
| HT-06 | Change hand orientation | Landmark visualization updates | Verified | Pass |
| HT-07 | Exit application | Resources released | Successful | Pass |

Note: Manual visual verification was used for these
initial integration tests.
