# Rise of Doom

> Summon mystic energy. Embrace the armour. Become Doom.

![Python](https://img.shields.io/badge/Python-3.13.7-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Landmark%20Tracking-009688)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D4)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Execution](https://img.shields.io/badge/Execution-Local-2E8B57)

## Overview

**Rise of Doom** is a real-time, gesture-controlled augmented reality
application inspired by Doctor Strange and Doctor Doom.

Using only a laptop webcam, the application aims to allow the user to
summon mystic green magical discs, manipulate magical energy through
hand gestures, progressively transform into Doctor Doom, and return
to their original appearance.

The project combines computer vision, hand gesture recognition,
facial landmark detection, human pose estimation, geometric
transformations and real-time visual effects.

Unlike conventional static image overlays, the Doctor Doom mask,
hood, cloak and armour are designed to remain dynamically attached
to the user's tracked head and upper body throughout the experience.

All video processing is designed to take place locally, without
requiring cloud-based inference or additional physical hardware.

## Project Status

> **Phase 3 — Computer Vision and Landmark Tracking: In progress**

Rise of Doom currently supports:

- Real-time webcam capture at 1280 × 720 resolution.
- Mirrored video output.
- Real-time MediaPipe hand tracking.
- Simultaneous detection of up to two hands.
- Extraction and visualization of hand landmarks.
- Left/right hand identification.
- Palm centre and apparent dimension estimation.
- 2D palm orientation estimation.
- Real-time FPS measurement.
- Camera failure handling and graceful resource cleanup.

### Verified Results

| Metric | Result |
|---|---|
| Frame Resolution | 1280 × 720 |
| Camera Reported FPS | 30 FPS |
| Integrated Application FPS | 23.82 FPS |
| Tracking Tests | 22/22 passed |
| Complete Automated Tests | 16/16 passed |
| Camera Backend | Microsoft Media Foundation |

Face tracking, pose tracking, gesture recognition, magical discs and Doctor Doom transformation effects remain under development.

### Verified Results

| Metric | Result |
|---|---|
| Average Application FPS | 28.68 FPS |
| Frame Resolution | 1280 × 720 |
| Automated Tests | 38/38 passed |
| Camera Backend | Microsoft Media Foundation |

The next development milestone is real-time hand, face and
upper-body landmark tracking.

Magical discs and Doctor Doom transformation effects remain
planned features.

## The Experience

### 1. Normal Mode

The application starts with an unmodified webcam feed, displaying
the user's natural appearance.

### 2. Mystic Magic

Opening both palms summons Doctor Strange-style magical discs
rendered in mystic green.

The discs contain animated circular runes, concentric rings,
geometric patterns, glow and energy particles.

Wrist movement controls their rotation and orientation, while
moving both hands apart expands the magical energy.

### 3. Transformation Initiation

The user brings both hands together near the forehead and then
separates them to initiate the transformation sequence.

Mystic green energy intensifies around the hands.

### 4. Rise of Doom

Moving both hands downward from forehead to chest progressively
reveals Doctor Doom's appearance:

- Dark emerald green hood.
- Metallic silver face mask.
- Green cloak.
- Metallic shoulder armour.
- Metallic chest armour.

The transformation follows actual hand movement rather than a
predetermined animation timer.

Pausing hand movement pauses the transformation.

Previously revealed armour remains attached to the user even
when the user moves during the transformation.

### 5. Doctor Doom Mode

Spreading both arms at chest level completes the transformation.

The mask, hood, cloak and armour continue following the user's
head and body movements.

Opening the palms summons mystic green magical discs while
retaining the complete Doctor Doom appearance.

### 6. Reverse Transformation

Crossing both arms over the chest and holding the gesture
initiates armour dissolution.

Mystic green energy effects accompany the disappearance of the
armour, restoring the user's original appearance.

The entire experience can then be repeated.

## Gesture Controls

| Gesture | Action |
|---|---|
| Open both palms | Summon mystic green magical discs |
| Rotate wrists | Rotate and tilt magical discs |
| Move hands apart | Expand magical discs |
| Bring hands together near forehead | Prepare transformation |
| Separate hands near forehead | Arm transformation sequence |
| Move hands from forehead to chest | Progressively reveal Doom armour |
| Pause downward movement | Pause transformation |
| Resume downward movement | Continue transformation |
| Spread arms at chest level | Complete transformation |
| Open palms in Doom mode | Summon mystic green magical discs |
| Cross arms and hold | Reverse transformation |

## Core Features

The following features define the planned application.

### Real-Time Computer Vision

- Simultaneous two-hand tracking.
- Facial landmark detection.
- Upper-body pose estimation.
- Palm orientation and wrist rotation estimation.
- Landmark normalization and smoothing.
- Temporal gesture recognition.

### Mystic Green Magical Discs

- Doctor Strange-inspired circular geometry.
- Intricate mystical runes.
- Independently rotating disc layers.
- Hand-anchored rendering.
- Wrist-controlled rotation and tilting.
- Gesture-controlled expansion.
- Green glow, sparks and particles.

### Wearable Doctor Doom Armour

- Dynamically tracked metallic face mask.
- Head-aligned green hood.
- Shoulder-aligned metallic armour.
- Upper-body chest armour and cloak.
- Dynamic translation, scaling and rotation.
- Perspective adjustment.
- Continuous alignment during user movement.

### Progressive Transformation

- Sequential gesture-based activation.
- Hand-position-controlled transformation progress.
- Body-relative reveal masking.
- Transformation pause and resume.
- Continuous armour tracking during partial transformation.
- Mystic green materialization effects.

### Reverse Transformation

- Sustained crossed-arm gesture detection.
- Progressive armour dissolution.
- Restoration of original webcam appearance.
- Application state reset.
- Repeatable transformation cycles.

## System Architecture

```mermaid
flowchart TD
    A[Laptop Webcam] --> B[Camera Engine]
    B --> C[Frame Preprocessing]

    C --> D[Hand Tracking]
    C --> E[Face Tracking]
    C --> F[Pose Tracking]

    D --> G[Landmark Processing]
    E --> G
    F --> G

    G --> H[Gesture Recognition Engine]
    H --> I[Application State Machine]

    I --> J[Visual Effects Engine]
    G --> J

    J --> K[Mystic Green Magical Discs]
    J --> L[Dynamic Doom Armour]
    J --> M[Progressive Transformation]
    J --> N[Reverse Transformation]
    J --> O[Particles and Glow]

    K --> P[Rendering and Compositing]
    L --> P
    M --> P
    N --> P
    O --> P

    B --> P

    P --> Q[Real-Time AR Output]
```

The application follows a modular, layered architecture that
separates computer vision, gesture recognition, state management
and visual rendering.

Detailed architecture:
[Software Architecture](docs/Architecture.md)

## Application State Machine

```mermaid
stateDiagram-v2
    [*] --> NORMAL

    NORMAL --> MAGIC_MODE: Open palms

    MAGIC_MODE --> TRANSFORMATION_READY: Hands together near forehead

    TRANSFORMATION_READY --> TRANSFORMATION_READY: Separate hands and arm sequence

    TRANSFORMATION_READY --> MAGIC_MODE: Preparation timeout

    TRANSFORMATION_READY --> TRANSFORMING: Armed and downward movement

    TRANSFORMING --> TRANSFORMING: Move or pause hands

    TRANSFORMING --> DOOM_MODE: Reach chest and spread arms

    DOOM_MODE --> DOOM_MODE: Manipulate mystic green discs

    DOOM_MODE --> REVERTING: Cross arms and hold

    REVERTING --> NORMAL: Dissolution completed
```

The centralized state machine is designed to prevent invalid
gesture sequences and unintended transformations.

## Technical Approach

### Landmark-Based Gesture Recognition

Hand, face and body landmarks provide geometric reference points
for recognizing gestures.

Distances, vector angles, relative positions and movement history
are used to interpret intentional user movements.

Gesture thresholds are normalized using facial and upper-body
dimensions to improve consistency across different camera distances.

### Dynamic Armour Attachment

Character assets are continuously aligned with tracked facial
and body landmarks.

Each asset is positioned using geometric transformations such as:

- Translation.
- Scaling.
- Rotation.
- Affine transformation.
- Perspective transformation.

Transformation visibility and armour placement are maintained
independently.

This allows the armour to remain attached to the user even
during a partially completed transformation.

### Hand-Controlled Transformation

Transformation progress is initially calculated using the
relative vertical position of both hands between the forehead
and chest.

```text
p_raw = (y_hand - y_forehead) / (y_chest - y_forehead)

p_candidate = clamp(p_raw, 0, 1)

p_current = max(p_previous, p_candidate)
```

Progress is updated only when the transformation sequence is
valid, reliable landmarks are available and intentional downward
movement is detected.

The calculation may be refined using a body-relative axis to
improve robustness during user movement.

### Alpha Compositing

Transparent visual assets are blended with the original
webcam frame.

```text
C_output = alpha * C_overlay + (1 - alpha) * C_background
```

Dynamic reveal masks control which portions of the armour
are visible during transformation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenCV | Webcam capture, image processing and rendering |
| MediaPipe Tasks | Hand, face and pose landmark detection |
| NumPy | Mathematical and geometric computations |
| Pillow | Image manipulation and transparent assets |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Repository hosting and documentation |
| VS Code | Local development environment |

### Verified Dependency Versions

| Dependency | Version |
|---|---|
| Python | 3.13.7 |
| OpenCV Contrib Python | 5.1.0.95 |
| MediaPipe | 1.4.0 |
| NumPy | 2.5.5 |
| Pillow | 13.0.0 |
| Pytest | 9.2.0 |

Complete dependency versions are recorded in
[requirements.txt](requirements.txt).

## Repository Structure

```text
rise-of-doom/
├── src/
│   ├── __init__.py
│   ├── effects/
│   │   └── __init__.py
│   └── utils/
│       └── __init__.py
├── assets/
│   ├── magic_discs/
│   ├── doom/
│   ├── textures/
│   ├── particles/
│   └── sounds/
├── models/
├── tests/
├── scripts/
├── demo/
├── docs/
│   ├── Requirements.md
│   ├── GestureControls.md
│   ├── VisualDesign.md
│   ├── Architecture.md
│   ├── Roadmap.md
│   └── DevelopmentLog.md
├── requirements.txt
├── .gitignore
└── README.md
```

Application modules will be introduced incrementally throughout
development.

The proposed complete module structure is documented in
[Architecture.md](docs/Architecture.md).

## Getting Started

### Prerequisites

- Windows 11, 64-bit (initial development platform).
- Python 3.13.7.
- Git.
- Integrated or external webcam.
- Visual Studio Code (recommended).

### 1. Clone the repository

```powershell
git clone https://github.com/jeevana-srinivasan/rise-of-doom.git
cd rise-of-doom
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Verify dependency installation

```powershell
python -m pip check
```

Expected output:

```text
No broken requirements found.
```

Verify the main package imports:

```powershell
python -c "import cv2, mediapipe, numpy, PIL, pytest; print('Dependencies verified')"
```

Verify MediaPipe Tasks:

```powershell
python -c "from mediapipe.tasks.python import vision; print('MediaPipe Tasks API: OK')"
```

### Running the Application

After installing the required dependencies and activating
the virtual environment, execute:

```powershell
python -m src.main
```

The application opens a live, mirrored webcam feed with
optional real-time FPS information.

#### Controls

| Key | Action |
|---|---|
| Q | Exit application |
| Esc | Exit application |

Camera and display preferences can be modified in
`src/config.py`.

### Running Automated Tests

```powershell
python -m pytest tests/ -v
```

Current results: **38 tests passed**.

Camera dependencies are mocked during automated testing,
so a physical webcam is not required to run the unit tests.

## Development Roadmap

| Phase | Description | Status |
|---|---|---|
| 0 | System Assessment | Preliminary assessment completed |
| 1 | Project Initialization | Completed |
| 2 | Camera Engine | Completed |
| 3 | Computer Vision and Landmark Tracking | In progress |
| 4 | Gesture Recognition Engine | Pending |
| 5 | Mystic Green Magical Discs | Pending |
| 6 | Application State Machine | Pending |
| 7 | Dynamic Doctor Doom Armour | Pending |
| 8 | Progressive Transformation | Pending |
| 9 | Doom Powers and Reverse Transformation | Pending |
| 10 | Testing and Performance Optimization | Pending |
| 11 | Final Polish and Documentation | Pending |

Detailed development plan:
[Development Roadmap](docs/Roadmap.md)

Chronological implementation history:
[Development Log](docs/DevelopmentLog.md)

## Development Environment

| Component | Specification |
|---|---|
| Operating System | Windows 11, 64-bit |
| Processor | Intel Core i5-1135G7 |
| CPU Cores | 4 physical, 8 logical |
| RAM | Approximately 19.8 GB |
| GPU | Intel Iris Xe Graphics |
| Webcam | Integrated Camera |
| Python | 3.13.7 |

### Performance Objectives

| Parameter | Target |
|---|---|
| Camera Resolution | 1280 × 720 |
| Application Frame Rate | 24–30 FPS |
| Computer Vision Inference | CPU initially |
| Initial Rendering | 2D/2.5D tracked assets |
| Advanced Rendering | Optional GPU acceleration |

These values are preliminary development targets, not measured
application benchmarks.

Actual performance results will be documented during implementation.

## Testing Strategy

The planned testing strategy includes:

- Unit testing of geometric calculations.
- Gesture recognition tests using synthetic landmarks.
- State-machine transition tests.
- Transformation progress tests.
- Image compositing and masking tests.
- Manual webcam integration tests.
- Tracking-loss and recovery tests.
- Repeated transformation cycle tests.
- Performance profiling and benchmarking.

Pytest has been installed and verified.

Application test cases will be introduced alongside implementation.

## Technical Documentation

| Document | Description |
|---|---|
| [Requirements](docs/Requirements.md) | Functional and non-functional requirements |
| [Gesture Controls](docs/GestureControls.md) | Gesture definitions and recognition logic |
| [Visual Design](docs/VisualDesign.md) | Mystic green visual theme and character design |
| [Architecture](docs/Architecture.md) | System architecture and module responsibilities |
| [Roadmap](docs/Roadmap.md) | Development phases and progress tracking |
| [Development Log](docs/DevelopmentLog.md) | Implementation history and technical decisions |
| [Testing](docs/TestScenarios.md) | Test scenarios and verification results |
| [Performance](docs/Performance.md) | Baseline benchmarks and performance evaluation |

## Privacy

Rise of Doom is designed as a locally executed augmented
reality application.

- Webcam processing takes place locally.
- No cloud-based inference is required.
- No transmission of camera frames is intended during normal operation.
- Video recording will require explicit user initiation.
- Offline execution is intended after initial setup.

These privacy requirements will be validated as the application
is implemented.

## Known Limitations

- Application functionality is currently under development.
- Actual webcam and inference performance remain unverified.
- Initial rendering will use 2D/2.5D visual assets.
- Extreme head rotation may require advanced 3D rendering.
- Accurate hand and body occlusion may require additional segmentation.
- Visual quality depends on lighting, tracking accuracy and asset quality.
- The transformation is restricted to the head and upper body.
- Advanced visual effects depend on measured hardware capabilities.

## Future Enhancements

- Fully rendered 3D Doctor Doom armour.
- GPU-accelerated magical effects.
- Advanced depth-aware rendering.
- Realistic metallic reflections.
- Dynamic green lighting.
- Advanced particle simulations.
- Magical sound effects.
- Cinematic video recording.
- Virtual camera integration.
- Configurable visual quality settings.

## Acknowledgements

This project is inspired by the visual styles of Doctor Strange
and Doctor Doom from Marvel.

Rise of Doom is an independent, non-commercial, fan-inspired
educational project and is not affiliated with or endorsed by Marvel.

Character names and associated intellectual property belong to
their respective rights holders.

The project will prioritize original or appropriately licensed
visual and audio assets. Asset sources and attribution will be
documented as they are introduced.

## License

A source-code license has not yet been selected.

Third-party models, libraries and visual assets remain subject
to their respective licenses and usage conditions.

## Author

**Jeevana Srinivasan**

M.Tech Computer Science and Engineering  
International Institute of Information Technology Bangalore

GitHub: [jeevana-srinivasan](https://github.com/jeevana-srinivasan)

---

*Rise of Doom — An exploration of computer vision, augmented reality,
gesture recognition and real-time visual effects.*
