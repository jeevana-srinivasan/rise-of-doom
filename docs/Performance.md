# Rise of Doom — Performance Evaluation

## 1. Objective

This document records performance measurements, benchmarking results, identified bottlenecks and optimization decisions throughout the development of Rise of Doom.

The application targets responsive real-time computer vision and augmented reality rendering on the available development laptop.

## 2. Development Hardware

| Component | Specification |
|---|---|
| Operating System | Windows 11, 64-bit |
| Processor | Intel Core i5-1135G7 |
| Physical CPU Cores | 4 |
| Logical Processors | 8 |
| RAM | Approximately 19.8 GB |
| GPU | Intel Iris Xe Integrated Graphics |
| Camera | Integrated Webcam |
| Camera Backend | MSMF |

## 3. Performance Targets

| Metric | Target |
|---|---|
| Requested Camera Resolution | 1280 × 720 |
| Application Frame Rate | 24–30 FPS |
| Initial Computer Vision Inference | CPU |
| Initial Rendering | 2D/2.5D |
| Execution | Local |

The performance targets shall be evaluated after each major implementation milestone.

## 4. Phase 2 — Camera Engine Baseline

### 4.1 Benchmark Configuration

- Webcam capture using OpenCV.
- Microsoft Media Foundation camera backend.
- Frame resolution of 1280 × 720.
- Horizontal frame mirroring enabled.
- FPS overlay enabled.
- Sequential frame-processing loop.
- Rolling FPS measurement window of 60 timestamps.
- No computer vision inference.
- No magical disc rendering.
- No armour rendering.

### 4.2 Benchmark Execution

Command:

    python -m src.main

The application was executed continuously and terminated using its keyboard exit control.

### 4.3 Measured Results

| Metric | Result |
|---|---|
| Actual Frame Resolution | 1280 × 720 |
| Camera-Reported FPS | 30.0 |
| Total Frames | 986 |
| Measured Capture Duration | 34.35 seconds |
| Average Application FPS | 28.68 |
| Average Frame Interval | Approximately 34.87 ms |
| Application Termination | Successful |

### 4.4 FPS Calculation

Average FPS is calculated using:

    FPS = (Number of frames - 1) / Elapsed time

The measured session contains 986 frames and 985 frame intervals.

    FPS = 985 / 34.35

    FPS ≈ 28.68

The average frame interval is:

    Average interval = 1000 / FPS

    Average interval ≈ 34.87 milliseconds

### 4.5 Baseline Assessment

The camera engine achieved the preliminary target of 24–30 FPS.

The measured FPS includes webcam capture, frame mirroring, FPS overlay, display operations and application loop overhead.

This measurement provides the comparison baseline for subsequent computer vision and visual effects implementation.

### 4.6 Measurement Limitations

- The benchmark represents one approximately 34-second session.
- CPU and memory utilization were not measured.
- Individual capture and rendering durations were not measured separately.
- Computer vision inference was not active.
- Camera-reported FPS represents backend-reported information rather than measured application throughput.
- Performance may vary with lighting, background applications, camera configuration and system load.

## 5. Performance Comparison

| Phase | Configuration | Resolution | Average FPS | Status |
|---|---|---|---|---|
| 2 | Camera engine and live display | 1280 × 720 | 28.68 | Measured |
| 3 | Camera and hand tracking | TBD | TBD | Pending |
| 3 | Camera and face tracking | TBD | TBD | Pending |
| 3 | Camera and pose tracking | TBD | TBD | Pending |
| 3 | Combined landmark tracking | TBD | TBD | Pending |
| 4 | Tracking and gesture recognition | TBD | TBD | Pending |
| 5 | Mystic green magical discs | TBD | TBD | Pending |
| 7 | Dynamic armour rendering | TBD | TBD | Pending |
| 8 | Progressive transformation | TBD | TBD | Pending |
| 9 | Complete transformation experience | TBD | TBD | Pending |
| 10 | Optimized application | TBD | TBD | Pending |

## 6. Frame Processing Time Budget

| Target FPS | Available Time per Frame |
|---|---|
| 15 | 66.67 ms |
| 24 | 41.67 ms |
| 30 | 33.33 ms |
| 60 | 16.67 ms |

Future optimization shall focus on maintaining responsive frame processing while minimizing unnecessary computational overhead.

## 7. Planned Performance Metrics

Subsequent phases shall evaluate:

- Average FPS.
- Frame interval variation.
- Camera capture latency.
- Hand tracking inference time.
- Face tracking inference time.
- Pose tracking inference time.
- Gesture processing time.
- Rendering and compositing time.
- CPU utilization.
- RAM utilization.
- GPU utilization where applicable.

## 8. Planned Optimization Techniques

- Reduce computer vision input resolution where appropriate.
- Avoid unnecessary image copies.
- Cache reusable visual assets.
- Optimize alpha blending.
- Restrict rendering operations to relevant image regions.
- Adjust tracking frequency where appropriate.
- Limit particle system complexity.
- Evaluate asynchronous processing if sequential processing is insufficient.
- Evaluate GPU acceleration based on practical benchmarks.

## 9. Current Performance Status

The Phase 2 camera-engine baseline is recorded as 28.68 FPS at 1280 × 720 resolution.

The complete application's performance remains subject to evaluation during computer vision and rendering implementation.


## Initial Hand Tracking Benchmark

Date: 21 December 2026

### Hardware and Camera Configuration

- Camera resolution: 1280 × 720
- Camera reported FPS: 30
- Backend: MSMF

### Application Performance

- Total frames: 1346
- Capture duration: 51.68 seconds
- Average FPS: 26.03

### Observations

The integrated webcam and hand tracking pipeline
operated at approximately 26 FPS during manual testing.

This is within the project's preliminary target
of 24–30 FPS.

### Limitations

- This measurement represents overall application FPS,
  not isolated MediaPipe inference latency.
- Face and pose tracking have not been integrated.
- Performance under simultaneous hand, face and pose
  inference remains untested.
- Further benchmarking is required.
