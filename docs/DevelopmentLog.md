# Rise of Doom — Development Log

## 1. Project Information

| Parameter | Details |
|---|---|
| Project Name | Rise of Doom |
| Developer | Jeevana Srinivasan |
| Project Type | Computer Vision and Augmented Reality |
| Development Start Date | 15 December 2026 |
| Development Environment | Windows 11 and Visual Studio Code |
| Programming Language | Python |
| Repository | https://github.com/jeevana-srinivasan/rise-of-doom |
| Current Phase | Phase 1 — Project Initialization |

## 2. Purpose

This document maintains a chronological record of project development, implementation milestones, technical decisions, environment configurations, verification results and known limitations.

The development log shall be updated after every major implementation phase.

---

# Development Entry 001

**Date:** 15 December 2026

**Phase:** Phase 0 — System Assessment

**Status:** Preliminary assessment completed

## 3. System Assessment

### 3.1 Objective

Evaluate the development laptop's hardware and software capabilities to determine the feasibility of real-time computer vision, gesture recognition and augmented reality rendering.

### 3.2 Hardware Configuration

| Component | Specification |
|---|---|
| Operating System | Microsoft Windows 11 Home Single Language |
| OS Version | 10.0.22631 |
| Architecture | 64-bit |
| Processor | 11th Gen Intel Core i5-1135G7 |
| Nominal CPU Frequency | 2.40 GHz |
| Physical CPU Cores | 4 |
| Logical Processors | 8 |
| RAM | 19.8 GB reported by operating system |
| GPU | Intel Iris Xe Graphics |
| GPU Type | Integrated Graphics |
| GPU Driver Version | 31.0.101.5522 |
| Available Storage | 178.1 GB |
| Webcam | Integrated Camera |
| Webcam Device Status | OK |

### 3.3 Software Configuration

| Software | Version |
|---|---|
| Python | 3.13.7 |
| pip — Before environment setup | 25.2 |
| Git | 2.41.0.windows.3 |
| Visual Studio Code | 1.141.1 |
| Terminal | Windows PowerShell |

### 3.4 Hardware Feasibility Assessment

The development system is considered suitable for initial implementation of:

- Real-time webcam capture.
- Hand landmark detection.
- Facial landmark detection.
- Upper-body pose estimation.
- Gesture recognition.
- Animated magical disc rendering.
- Alpha compositing.
- Tracked 2D and 2.5D character assets.
- Progressive transformation effects.
- Particle and glow effects.

The Intel Iris Xe integrated GPU may support advanced GPU-based rendering through suitable graphics APIs.

However, GPU rendering capabilities and actual application performance have not yet been benchmarked.

### 3.5 Initial Performance Targets

| Parameter | Target |
|---|---|
| Camera Resolution | 1280 × 720 |
| Application Frame Rate | 24–30 FPS |
| Computer Vision Processing | CPU initially |
| Initial Rendering | 2D/2.5D overlays |
| Advanced Rendering | Optional GPU acceleration |
| Execution | Entirely local |

These values represent development targets rather than measured results.

### 3.6 Technical Decisions

- Use native Windows instead of Google Colab or an Ubuntu virtual machine.
- Use the integrated laptop webcam.
- Retain the existing Python 3.13.7 installation.
- Begin with CPU-based computer vision and lightweight rendering.
- Consider advanced GPU rendering only after performance evaluation.
- Restrict transformation coverage to the head, face, shoulders and chest.
- Avoid real-time generative AI video transformation in the initial implementation.

### 3.7 Pending Verification

- Actual webcam frame capture.
- Supported webcam resolution.
- Baseline webcam frame rate.
- Simultaneous hand, face and pose inference performance.
- Rendering performance.
- GPU acceleration feasibility.

Actual webcam verification and baseline benchmarking shall be performed during Phase 2.

---

# Development Entry 002

**Date:** 15 December 2026

**Phase:** Phase 1 — GitHub Repository Initialization

**Status:** Completed

## 4. Repository Initialization

### 4.1 Objective

Establish a version-controlled project repository to maintain source code, documentation, configuration files and development history.

### 4.2 Repository Configuration

| Parameter | Value |
|---|---|
| Repository Name | rise-of-doom |
| GitHub Owner | jeevana-srinivasan |
| Remote Name | origin |
| Default Branch | main |
| Initial Commit | 8686260 |
| Initial Commit Message | Initial commit |

### 4.3 Repository URL

https://github.com/jeevana-srinivasan/rise-of-doom

### 4.4 Operations Performed

- Created the GitHub repository.
- Initialized the repository with README.md.
- Included the standard Python .gitignore template.
- Cloned the remote repository onto the development laptop.
- Navigated into the local repository.
- Verified the active branch.
- Verified remote repository configuration.
- Verified initial commit history.
- Verified synchronization between local and remote repositories.

### 4.5 Git Commands Executed

    git clone https://github.com/jeevana-srinivasan/rise-of-doom.git

    cd rise-of-doom

    git status

    git remote -v

    git branch

    git log --oneline

### 4.6 Verification Results

| Verification | Result |
|---|---|
| Repository cloning | Successful |
| Active branch | main |
| Remote configuration | Verified |
| Local and remote synchronization | Up to date |
| Initial working tree | Clean |
| README.md | Present |
| .gitignore | Present |
| Git metadata directory | Present |

### 4.7 Outcome

A functional local Git repository connected to GitHub was established successfully.

Subsequent implementation and documentation changes shall be maintained through meaningful Git commits.

---

# Development Entry 003

**Date:** 15 December 2026

**Phase:** Phase 1 — Python Virtual Environment and Dependencies

**Status:** Completed

## 5. Python Environment Initialization

### 5.1 Objective

Create an isolated Python environment and install all initial dependencies required for computer vision, image processing, mathematical operations and automated testing.

### 5.2 Virtual Environment Creation

The built-in Python venv module was used to create a project-specific virtual environment.

Command:

    python -m venv .venv

Activation:

    .\.venv\Scripts\Activate.ps1

PowerShell execution policy was configured at the process level to permit virtual environment activation.

### 5.3 Dependency Installation

The pip package manager was upgraded inside the virtual environment.

    python -m pip install --upgrade pip

Initial project dependencies were installed:

    python -m pip install mediapipe numpy pillow pytest

MediaPipe automatically installed OpenCV Contrib as a dependency.

A separate opencv-python installation was therefore unnecessary.

### 5.4 Verified Dependency Versions

| Dependency | Version | Purpose |
|---|---|---|
| Python | 3.13.7 | Application programming language |
| pip | 26.3.1 | Python package management |
| MediaPipe | 1.4.0 | Hand, face and pose landmark detection |
| OpenCV Contrib Python | 5.1.0.95 | Webcam capture and image processing |
| OpenCV Runtime | 5.1.0 | Computer vision and rendering operations |
| NumPy | 2.5.5 | Mathematical computations and arrays |
| Pillow | 13.0.0 | Image processing and visual assets |
| Pytest | 9.2.0 | Automated testing |

### 5.5 Dependency Verification

All required Python packages were imported successfully.

The MediaPipe Tasks API was also verified using:

    python -c "from mediapipe.tasks.python import vision; print('MediaPipe Tasks API: OK')"

Output:

    MediaPipe Tasks API: OK

Dependency consistency was verified using:

    python -m pip check

Output:

    No broken requirements found.

### 5.6 Environment Verification Summary

| Verification | Result |
|---|---|
| Virtual environment creation | Successful |
| Virtual environment activation | Successful |
| Package installation | Successful |
| OpenCV import | Passed |
| MediaPipe import | Passed |
| NumPy import | Passed |
| Pillow import | Passed |
| Pytest import | Passed |
| MediaPipe Tasks API import | Passed |
| Dependency consistency | Passed |
| Python 3.13.7 import compatibility | Verified for installed packages |

Model loading, webcam capture and actual inference remain to be tested.

### 5.7 Technical Decisions

- Use Python 3.13.7 for the initial implementation.
- Use MediaPipe Tasks rather than relying on the legacy MediaPipe Solutions API.
- Retain opencv-contrib-python as the installed OpenCV distribution.
- Avoid installing multiple OpenCV distributions sharing the cv2 namespace.
- Maintain all project dependencies inside .venv.
- Introduce optional rendering dependencies only when required.

### 5.8 Outcome

An isolated Python environment containing the required initial dependencies was established successfully.

---

# Development Entry 004

**Date:** 15 December 2026

**Phase:** Phase 1 — Project Directory Structure

**Status:** Completed

## 6. Modular Repository Structure

### 6.1 Objective

Establish a maintainable project structure that separates application code, visual effects, utility functions, assets, pretrained models, tests and documentation.

### 6.2 Directory Structure Created

    rise-of-doom/
    |
    |-- src/
    |   |-- __init__.py
    |   |-- effects/
    |   |   |-- __init__.py
    |   |-- utils/
    |       |-- __init__.py
    |
    |-- assets/
    |   |-- magic_discs/
    |   |-- doom/
    |   |-- textures/
    |   |-- particles/
    |   |-- sounds/
    |
    |-- models/
    |-- tests/
    |-- docs/
    |-- demo/
    |-- scripts/
    |
    |-- .gitignore
    |-- requirements.txt
    |-- README.md

Local development directories additionally include:

- .git/
- .venv/

### 6.3 Directory Responsibilities

| Directory | Responsibility |
|---|---|
| src/ | Core application source code |
| src/effects/ | Magical discs, armour and visual effects |
| src/utils/ | Reusable mathematical and image-processing utilities |
| assets/ | Character assets, textures and visual resources |
| models/ | Pretrained computer vision models |
| tests/ | Automated application tests |
| docs/ | Technical project documentation |
| demo/ | Project screenshots and demonstration media |
| scripts/ | Setup scripts and development utilities |

### 6.4 Python Package Initialization

The following package initialization files were created:

- src/__init__.py
- src/effects/__init__.py
- src/utils/__init__.py

These files establish regular Python packages and support modular imports.

### 6.5 Git Placeholder Files

Empty project directories were preserved using .gitkeep placeholder files.

Git tracks files rather than empty directories. Placeholder files allow the initial directory structure to be represented in the repository before implementation begins.

### 6.6 Technical Decisions

- Use a modular source-code structure.
- Separate tracking, gesture recognition, state management and rendering.
- Store visual assets independently of application code.
- Store pretrained computer vision models in a dedicated directory.
- Maintain automated tests separately from implementation modules.
- Create actual Python modules incrementally during their relevant development phases.
- Avoid unnecessary placeholder Python implementation files.

### 6.7 Outcome

The initial modular project structure was created successfully.

---

# Development Entry 005

**Date:** 15 December 2026

**Phase:** Phase 1 — Dependency and Git Configuration

**Status:** Completed

## 7. Dependency Reproducibility

### 7.1 Objective

Record the installed dependency versions and exclude unnecessary local development files from version control.

### 7.2 Dependency Version Pinning

The requirements.txt file was generated using:

    python -m pip freeze | Set-Content -Encoding ascii requirements.txt

The file records the installed application dependencies and their associated transitive dependencies.

This allows another developer to attempt to reproduce the environment using:

    python -m pip install -r requirements.txt

### 7.3 Main Pinned Dependencies

    mediapipe==1.4.0
    numpy==2.5.5
    opencv-contrib-python==5.1.0.95
    pillow==13.0.0
    pytest==9.2.0

The complete dependency list is maintained in requirements.txt.

### 7.4 Git Exclusion Configuration

The original Python .gitignore template was extended with project-specific rules.

Excluded files and directories include:

- Python virtual environment.
- Python-generated cache files.
- Downloaded MediaPipe model binaries.
- Downloaded TFLite model binaries.
- Downloaded ONNX model binaries.
- Generated video recordings.
- Runtime log files.
- Local VS Code settings.
- Operating system-generated files.

### 7.5 Git Exclusion Verification

The following command was executed:

    git check-ignore .venv/Scripts/python.exe models/hand_landmarker.task demo/recording.mp4

Output:

    .venv/Scripts/python.exe
    models/hand_landmarker.task
    demo/recording.mp4

### 7.6 Verification Results

| Verification | Result |
|---|---|
| requirements.txt generated | Passed |
| Dependency versions recorded | Passed |
| Virtual environment excluded | Passed |
| Model binaries excluded | Passed |
| Generated recordings excluded | Passed |
| Project directories recognized by Git | Passed |

### 7.7 Technical Decisions

- Pin exact installed dependency versions.
- Do not commit the local virtual environment.
- Do not commit downloaded model binaries.
- Provide model download instructions during tracking implementation.
- Exclude large generated video files from ordinary Git tracking.
- Maintain reproducible installation documentation.
- Keep local IDE configuration separate from project source code.

### 7.8 Outcome

Dependency management and Git exclusion rules were configured and verified successfully.

---

# Development Entry 006

**Date:** 15 December 2026

**Phase:** Phase 1 — Requirements and Design Documentation

**Status:** Initial specifications prepared

## 8. Software Engineering Documentation

### 8.1 Objective

Formally define project requirements, gesture behaviour, visual appearance, architectural responsibilities and development milestones before implementing the application.

### 8.2 Requirements Documentation

File: docs/Requirements.md

Defined:

- 69 functional requirements.
- 32 non-functional requirements.
- Project scope.
- Technical constraints.
- Performance objectives.
- Privacy requirements.
- Reliability requirements.
- Acceptance criteria.
- Requirement traceability strategy.

### 8.3 Gesture Control Documentation

File: docs/GestureControls.md

Defined:

- 11 gesture specifications.
- Gesture activation conditions.
- Valid application states.
- Landmark requirements.
- Gesture normalization.
- Gesture debouncing.
- Gesture sequence recognition.
- Gesture priorities.
- Tracking-loss behaviour.
- Transformation progress calculation.
- Gesture acceptance criteria.

### 8.4 Visual Design Documentation

File: docs/VisualDesign.md

Defined:

- Mystic green magical colour palette.
- Doctor Strange-inspired magical disc geometry.
- Independently rotating magical layers.
- Doctor Doom metallic mask.
- Green hood and cloak.
- Metallic shoulder and chest armour.
- Dynamic armour attachment.
- Body-relative reveal masking.
- Progressive transformation effects.
- Reverse transformation effects.
- Rendering order.
- Transparency and compositing.
- Glow and particle effects.
- Visual acceptance criteria.

### 8.5 Architecture Documentation

File: docs/Architecture.md

Defined:

- Modular layered architecture.
- Real-time frame-processing pipeline.
- Camera engine.
- Computer vision tracking modules.
- Shared data structures.
- Gesture recognition engine.
- Centralized application state machine.
- Visual effects engine.
- Rendering and compositing pipeline.
- Coordinate systems.
- Dynamic armour alignment.
- Timing and animation.
- Error handling and recovery.
- Testing architecture.
- Performance optimization strategy.

### 8.6 Development Roadmap

File: docs/Roadmap.md

Defined:

- Development phases from Phase 0 to Phase 11.
- Implementation objectives.
- Development task checklists.
- Expected module responsibilities.
- Project milestones.
- Minimum viable product.
- Optional enhancements.
- Git commit strategy.
- Documentation maintenance strategy.
- Project success criteria.

### 8.7 Finalized Gesture Controls

| Gesture | Action |
|---|---|
| Open both palms | Summon mystic green magical discs |
| Rotate wrists | Rotate and tilt magical discs |
| Move hands apart | Expand magical discs |
| Bring hands together near forehead | Prepare transformation |
| Separate hands near forehead | Arm transformation sequence |
| Move hands from forehead to chest | Progressively reveal Doctor Doom armour |
| Pause downward movement | Pause transformation |
| Resume downward movement | Continue transformation |
| Spread arms at chest level | Complete transformation |
| Open palms in Doom mode | Summon mystic green magical discs |
| Cross arms and hold | Reverse transformation |

### 8.8 Finalized Application States

- NORMAL
- MAGIC_MODE
- TRANSFORMATION_READY
- TRANSFORMING
- DOOM_MODE
- REVERTING

### 8.9 Important Design Decisions

#### Consistent Mystic Green Theme

All magical discs shall retain Doctor Strange-inspired geometry while using a mystic green colour palette.

Orange magical effects are excluded.

Post-transformation magical effects may optionally use deeper emerald tones and stronger particle effects.

#### Wearable Augmented Reality

Doctor Doom's mask, hood, cloak and armour shall be dynamically attached to the user's tracked head and body.

Visual assets shall respond to:

- Head movement.
- Head tilt.
- Moderate head rotation.
- Shoulder movement.
- Upper-body movement.
- Changes in distance from the camera.

The armour shall not remain fixed at screen coordinates.

#### Hand-Controlled Transformation

Transformation progress shall be controlled by the user's downward hand movement from forehead to chest.

The transformation shall pause when downward movement stops and resume when movement continues.

#### Body-Relative Reveal Masking

Transformation progress and armour placement shall be represented independently.

Transformation progress determines the visible portion of the armour.

Landmark tracking determines the current position and orientation of that armour.

This allows partially revealed armour to remain attached to the user during movement.

#### Initial Rendering Strategy

The initial implementation shall use 2D and 2.5D tracked visual assets.

Advanced 3D rendering shall be considered if necessary for visual realism and supported by measured hardware performance.

#### Centralized State Management

A finite state machine shall validate gesture sequences and manage application behaviour.

This shall prevent invalid or accidental transformations.

#### Time-Based Visual Animation

Magical disc rotation, particle movement and dissolution animations shall use elapsed time where appropriate.

Progressive suit-up shall remain controlled by hand position.

### 8.10 Outcome

The initial requirements, gesture specifications, visual design, software architecture and development roadmap were prepared.

These documents represent planned functionality and shall be refined as implementation progresses.

---

## 9. Phase 1 Verification Summary

| Component | Status |
|---|---|
| Hardware specifications | Verified |
| Development tools | Verified |
| GitHub repository | Initialized |
| Local repository | Cloned |
| Remote repository configuration | Verified |
| Python virtual environment | Created and activated |
| Initial dependencies | Installed |
| Dependency imports | Passed |
| MediaPipe Tasks API | Import verified |
| Dependency consistency | Passed |
| Modular directory structure | Created |
| Python packages | Initialized |
| Git placeholder files | Created |
| requirements.txt | Generated |
| Project-specific .gitignore | Configured |
| Git exclusion rules | Verified |
| Requirements specification | Prepared |
| Gesture specification | Prepared |
| Visual design specification | Prepared |
| Software architecture | Prepared |
| Development roadmap | Prepared |
| Development log | Prepared |
| VS Code interpreter selection | Verification pending |
| Professional README | Pending |
| Final repository verification | Pending |
| Phase 1 development commit | Pending |
| GitHub push | Pending |

## 10. Current Implementation Status

No application functionality has been implemented yet.

The completed work establishes the development environment, version control, dependency configuration, project organization and software design foundation.

The following components remain pending:

- Camera engine.
- Pretrained model setup.
- Hand tracking.
- Face tracking.
- Body tracking.
- Gesture recognition engine.
- Magical disc rendering.
- State machine implementation.
- Doctor Doom visual assets.
- Dynamic armour attachment.
- Progressive transformation.
- Reverse transformation.
- Automated application tests.
- Performance benchmarks.
- Final demonstration.

## 11. Known Technical Risks

| Risk | Planned Mitigation |
|---|---|
| Insufficient real-time frame rate | Performance profiling and configurable rendering complexity |
| Landmark instability | Smoothing and confidence validation |
| Accidental gesture recognition | Debouncing and state-machine validation |
| Armour misalignment | Continuous landmark-based geometric transformations |
| Severe face occlusion | Tracking-loss handling and optional segmentation |
| Extreme head rotation | Enhanced perspective mapping or optional 3D rendering |
| Limited integrated GPU performance | Begin with lightweight rendering |
| Model compatibility issues | Verify model loading and inference before integration |
| Visual asset licensing | Use original or appropriately licensed assets |
| Environment reproduction issues | Maintain pinned dependencies and setup documentation |

## 12. Pending Phase 1 Tasks

- [ ] Confirm VS Code interpreter configuration.
- [ ] Prepare professional README.md.
- [ ] Verify all documentation files.
- [ ] Review repository contents.
- [ ] Verify excluded files are not staged.
- [ ] Update roadmap progress.
- [ ] Create Phase 1 development commit.
- [ ] Push Phase 1 changes to GitHub.
- [ ] Verify remote repository synchronization.

## 13. Next Development Phase

Phase 2 — Camera Engine

Planned activities:

- Implement centralized camera configuration.
- Implement webcam initialization.
- Implement continuous frame capture.
- Implement mirrored camera output.
- Introduce frame timestamps.
- Implement FPS calculation.
- Implement graceful resource cleanup.
- Handle camera initialization and capture failures.
- Verify actual webcam resolution.
- Measure baseline camera performance.
- Document implementation and results.
- Update README and roadmap.
- Commit and push the completed camera engine.

## 14. Development Log Maintenance

Every subsequent development entry shall include:

- Date.
- Development phase.
- Objective.
- Concepts and techniques introduced.
- Implementation performed.
- Files created or modified.
- Technical decisions.
- Verification results.
- Performance measurements where applicable.
- Known limitations.
- Git commit information.
- Next development steps.

Implementation results shall be distinguished from planned functionality and unverified assumptions.

## 15. Document Information

- Project: Rise of Doom
- Document: Development Log
- Version: 1.0
- Author: Jeevana Srinivasan
- Created: 15 December 2026
- Last Updated: 15 December 2026
- Current Phase: Phase 1 — Project Initialization
- Status: Active development log

This document shall be updated throughout the project.

---

# Development Entry 007

**Date:** 15 December 2026

**Phase:** Phase 1 — Final Project Verification

**Status:** Local initialization completed; GitHub publication pending

## Work Completed

- Established the local development environment.
- Installed and verified Python dependencies.
- Established the modular project directory structure.
- Configured dependency version pinning.
- Configured Git exclusion rules.
- Prepared the software requirements specification.
- Prepared the gesture control specification.
- Prepared the visual design specification.
- Prepared the software architecture document.
- Prepared the development roadmap.
- Prepared the development log.
- Created the professional project README.

## Final Verification

- Python virtual environment: Passed.
- Dependency imports: Passed.
- Dependency consistency: Passed.
- MediaPipe Tasks API import: Passed.
- Python package structure: Passed.
- Documentation file verification: Passed.
- Git exclusion rules: Passed.

## Outcome

The development foundation for Rise of Doom has been established.

The project is ready to proceed to incremental application
implementation, beginning with the real-time camera engine.

## Pending Implementation

- Webcam capture and baseline FPS measurement.
- Computer vision model setup and inference.
- Gesture recognition.
- Mystic green magical disc rendering.
- Dynamic Doctor Doom armour attachment.
- Progressive and reverse transformation.
- Application testing and performance optimization.

## Next Phase

Phase 2 — Camera Engine.

---

# Development Entry 008

**Phase:** Phase 2 — Camera Engine

**Status:** Implementation and testing completed; GitHub publication pending.

## Objective

Implement a reliable real-time webcam capture and display system that establishes the foundation for subsequent computer vision and augmented reality features.

## Files Created

- src/config.py
- src/data_models.py
- src/camera.py
- src/main.py
- tests/test_camera.py
- tests/test_data_models.py
- tests/test_main.py
- docs/TestScenarios.md
- docs/Performance.md

## Implementation Completed

### Centralized Configuration

Implemented configuration dataclasses to manage camera resolution, target frame rate, device selection, mirroring, capture failure limits and display settings.

Configuration objects were defined as frozen dataclasses to prevent accidental modification during normal execution.

### Frame Data Model

Introduced FrameData to encapsulate:

- Sequential frame identifier.
- Monotonic frame timestamp.
- NumPy image array.
- Actual frame dimensions.
- Timestamp conversion.

Frame dimensions are calculated from the image array to prevent inconsistent metadata.

### Camera Engine

Implemented webcam initialization and continuous frame capture using OpenCV VideoCapture.

The camera engine supports:

- Configurable camera device selection.
- Resolution and FPS configuration.
- Horizontal frame mirroring.
- Sequential frame identifiers.
- Monotonic timestamps.
- Camera information retrieval.
- Temporary capture failure handling.
- Consecutive capture failure detection.
- Custom CameraError exceptions.
- Context-manager-based resource management.

The camera backend was automatically selected as Microsoft Media Foundation (MSMF).

### Application Controller

Implemented the main application entry point.

The application supports:

- Continuous camera frame processing.
- Real-time OpenCV display.
- Rolling FPS calculation.
- Optional FPS overlay.
- Configurable display settings.
- Keyboard exit controls.
- Window closure handling.
- Camera and display resource cleanup.

The application is executed using:

    python -m src.main

### Automated Testing

Introduced Pytest-based unit testing using synthetic NumPy images and mocked camera dependencies.

Tests verify:

- Camera initialization.
- Initialization failure.
- Frame capture.
- Sequential frame identifiers.
- Temporary capture failure recovery.
- Consecutive failure handling.
- Frame mirroring.
- Camera resource cleanup.
- Frame dimension calculation.
- Timestamp conversion.
- FPS calculation.

Automated testing does not require physical webcam activation.

## Verification Results

| Metric | Result |
|---|---|
| Camera Initialization | Successful |
| Camera Backend | MSMF |
| Actual Resolution | 1280 × 720 |
| Camera-Reported FPS | 30.0 |
| Frames Processed | 986 |
| Capture Duration | 34.35 seconds |
| Average Application FPS | 28.68 |
| Automated Tests | 16 |
| Automated Tests Passed | 16 |
| Automated Tests Failed | 0 |
| Test Execution Time | 0.56 seconds |
| Keyboard Exit | Successful |

## Architectural Decisions

- Use OpenCV for webcam capture and initial rendering.
- Allow OpenCV to select the camera backend automatically.
- Maintain a sequential processing loop initially.
- Use monotonic timestamps for elapsed-time calculations.
- Calculate FPS using a rolling window of 60 timestamps.
- Permit up to four consecutive unsuccessful frame reads before raising an error on the fifth.
- Use context managers for deterministic camera resource cleanup.
- Separate configuration, data representation, camera capture and application control into independent modules.
- Use mocking to test camera behaviour independently of physical hardware.

## Performance Assessment

The camera engine achieved an average frame rate of 28.68 FPS at 1280 × 720 resolution.

This satisfies the preliminary performance target of 24–30 FPS for the camera-only application.

The measurement shall be used as the baseline for later landmark tracking and augmented reality rendering benchmarks.

## Known Limitations

- Computer vision models have not yet been integrated.
- Gesture recognition is not implemented.
- Magical effects and armour rendering are not implemented.
- CPU and memory usage have not yet been profiled.
- Long-duration stability and alternative webcam compatibility remain unverified.
- Sustained performance with multiple computer vision models remains unknown.

## Outcome

Rise of Doom now contains a functional real-time camera application with modular architecture, configurable capture settings, FPS measurement, resource management and automated testing.

## Next Phase

Phase 3 — Computer Vision and Landmark Tracking.

The next phase shall introduce pretrained MediaPipe models for hand, face and body tracking and evaluate their individual and combined performance.


## 21 December 2026 — Phase 3: Initial Hand Tracking Integration

### Objective
Integrate MediaPipe Hand Landmarker into the existing
webcam application and verify real-time hand landmark
detection and visualization.

### Implementation

1. Implemented MediaPipe HandLandmarker initialization
   using the existing TrackingConfig.
2. Configured video-mode inference.
3. Implemented timestamp handling for successive frames.
4. Converted captured BGR frames into RGB format.
5. Implemented hand landmark extraction.
6. Implemented landmark coordinate conversion from
   normalized coordinates to pixel coordinates.
7. Implemented visualization of 21 hand landmarks
   and their connections.
8. Integrated TrackingEngine into the main webcam loop.
9. Implemented tracking resource initialization and cleanup
   using context managers.

### Testing

- Application initialization: Successful.
- One-hand detection: Successful.
- Two-hand detection: Successful.
- Wrist rotation: Landmark movement observed.
- Horizontal hand movement: Landmark tracking verified.
- Hand movement and orientation changes: Verified visually.
- Application shutdown: Successful.

### Performance Results

- Camera resolution: 1280 × 720
- Reported camera FPS: 30
- Total processed frames: 1346
- Capture duration: 51.68 seconds
- Average application FPS: 26.03

The measured FPS represents the integrated application
loop, including hand tracking and frame display.

### Observations

Real-time hand landmark detection and visualization
are operational.

The application successfully detects one or two hands
and displays their landmark connections during movement.

A MediaPipe NORM_RECT warning was observed during
execution. Further investigation is pending.

### Remaining Work

- Left/right hand identification.
- Palm geometry and orientation estimation.
- Landmark smoothing.
- Tracking-loss handling.
- Face and upper-body tracking.
- Combined tracking performance evaluation.

### Outcome

Initial real-time hand tracking successfully integrated
into the Rise of Doom webcam application.


# Development Entry 009

**Date:** 21 December 2026

**Phase:** Phase 3 — Computer Vision and Landmark Tracking

**Status:** Initial hand tracking and palm geometry implementation verified.

## Objective

Extend hand tracking to estimate palm position, dimensions and 2D orientation, providing geometric information for future gesture recognition and magical disc control.

## Implementation

### Palm Centre Estimation

- Implemented `calculate_palm_center()`.
- Estimated the palm centre using landmarks 0, 5, 9, 13 and 17.
- Visualized the estimated centre on the webcam feed.

### Palm Dimension Estimation

- Implemented `calculate_palm_dimensions()`.
- Estimated palm width using landmarks 5 and 17.
- Estimated palm length using landmarks 0 and 9.
- Implemented `calculate_palm_dimensions_pixels()` to calculate apparent dimensions in image pixels.
- Displayed palm width and length in the webcam feed.

### Palm Orientation Estimation

- Implemented `calculate_palm_orientation()`.
- Used landmarks 5 and 17 to estimate the palm's 2D image-space orientation.
- Calculated the angle using `math.atan2()`.
- Converted the result from radians to degrees.
- Accounted for the actual frame width and height when calculating image-space orientation.
- Added validation for insufficient and overlapping landmarks.
- Visualized the orientation line and numerical angle.

## Automated Testing

Added tests covering:

- Horizontal orientation.
- Positive orientation.
- Negative orientation.
- Vertical orientation.
- Insufficient landmarks.
- Identical landmark positions.
- Frame-dimension-aware orientation calculation.

Existing tracking tests and the complete project test suite passed.

## Webcam Verification

- Camera resolution: 1280 × 720
- Camera-reported FPS: 30
- Total processed frames: 1909
- Capture duration: 80.11 seconds
- Average application FPS: 23.82

Manual observations:

- Palm angle changed during wrist rotation.
- Angle remained approximately stable while the hand was stationary.
- Orientation was verified with both hands.
- Palm dimensions and orientation were visible in the webcam feed.
- Application exited successfully and released resources.

## Technical Decisions

- Use MCP landmarks 5 and 17 as the palm orientation reference.
- Use image-space coordinates for visualization.
- Keep palm orientation as a 2D measurement rather than treating it as complete 3D orientation.
- Retain the existing CPU-based MediaPipe inference pipeline.

## Known Limitations

- Palm orientation represents rotation in the camera image plane, not full 3D palm orientation.
- Apparent palm dimensions depend on camera distance and perspective.
- Average integrated application performance was 23.82 FPS, slightly below the preliminary 24 FPS lower target.
- A MediaPipe NORM_RECT warning remains under investigation.
- Landmark smoothing and tracking-loss handling are not yet implemented.

## Outcome

Palm centre, apparent dimensions and 2D orientation estimation are implemented and visually verified.

These measurements establish the geometric foundation for future wrist-controlled magical disc rotation, tilting and scaling.

## Next Development Tasks

- Left/right hand identification.
- Landmark smoothing.
- Tracking-loss handling.
- Face tracking.
- Upper-body tracking.
- Combined tracking performance evaluation.

# Development Entry 010

**Date:** 21 December 2026

**Phase:** Phase 3 — Computer Vision and Landmark Tracking

**Feature:** Left and Right Hand Identification

**Status:** Implementation and initial webcam verification completed

## Objective

Identify whether each detected hand is the left or right hand using MediaPipe's handedness classification.

## Implementation

- Implemented `get_hand_label()` to extract the hand classification.
- Selected the classification with the highest confidence score.
- Added an `Unknown` fallback for empty classification results.
- Integrated handedness with the corresponding detected hand using its index in the tracking result.
- Displayed the hand label alongside the existing landmark and palm information.

## Automated Testing

Added tests covering:

- Left-hand classification.
- Right-hand classification.
- Highest-confidence classification selection.
- Empty classification handling.

All automated tests passed.

## Webcam Verification

- Verified handedness labels using the live webcam feed.
- Observed the displayed labels with the mirrored camera configuration.
- Retained the existing `mirror=True` configuration without modifying the camera pipeline.

## Outcome

Left/right hand classification is integrated into the hand-tracking visualization.

The classification information can be used by future gesture recognition logic to distinguish between the user's two hands.

