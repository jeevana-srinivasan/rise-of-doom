# Rise of Doom — Software Requirements Specification

## 1. Introduction

### 1.1 Project Overview

Rise of Doom is a real-time, gesture-controlled augmented reality application inspired by Doctor Strange and Doctor Doom.

The application uses computer vision, hand gesture recognition, facial landmark detection, human pose estimation and visual effects to create an interactive magical transformation experience through a laptop webcam.

The user summons Doctor Strange-style mystic green magical discs, performs a progressive upper-body transformation into Doctor Doom, manipulates magical energy and returns to their original appearance using predefined gestures.

### 1.2 Project Objective

Develop an interactive, locally executable augmented reality application that combines real-time computer vision with gesture-controlled visual effects and progressive character transformation.

### 1.3 Project Scope

The application includes:

- Real-time webcam capture.
- Hand, face and upper-body landmark tracking.
- Gesture recognition.
- Doctor Strange-style mystic green magical discs.
- Gesture-controlled disc rotation, tilting and expansion.
- Progressive Doctor Doom transformation.
- Upper-body armour tracking and rendering.
- Reverse transformation.
- Application state management.
- Real-time visual effects and rendering.
- Local execution without cloud-based processing.

The transformation is restricted to the head, face, shoulders and chest.

## 2. Functional Requirements

### 2.1 Camera Engine

| ID | Requirement |
|---|---|
| FR-01 | The application shall initialize the laptop webcam. |
| FR-02 | The application shall continuously capture and display video frames. |
| FR-03 | The application shall display an unmodified camera feed at startup, with optional mirroring. |
| FR-04 | The application shall support configurable camera resolution. |
| FR-05 | The application shall provide optional FPS and debugging information. |
| FR-06 | The application shall release camera resources upon termination. |

### 2.2 Computer Vision Tracking

| ID | Requirement |
|---|---|
| FR-07 | The application shall detect both hands simultaneously. |
| FR-08 | The application shall identify hand landmarks and palm positions. |
| FR-09 | The application shall estimate palm orientation and wrist rotation. |
| FR-10 | The application shall detect facial landmarks. |
| FR-11 | The application shall identify forehead, eyes, nose and chin positions. |
| FR-12 | The application shall estimate head orientation. |
| FR-13 | The application shall detect shoulders, elbows and wrists. |
| FR-14 | The application shall estimate the upper-body and chest regions. |
| FR-15 | The application shall track changes in hand, face and body positions across frames. |

### 2.3 Gesture Recognition

| ID | Requirement |
|---|---|
| FR-16 | The application shall recognize open palms. |
| FR-17 | The application shall recognize wrist rotation. |
| FR-18 | The application shall detect changes in distance between both hands. |
| FR-19 | The application shall detect both hands coming together near the forehead. |
| FR-20 | The application shall detect subsequent separation of both hands near the forehead. |
| FR-21 | The application shall detect downward hand movement from forehead to chest. |
| FR-22 | The application shall detect both arms spreading at chest level. |
| FR-23 | The application shall detect crossed arms in an X formation. |
| FR-24 | The application shall support gesture hold-duration detection. |
| FR-25 | The application shall recognize valid sequential gestures. |

### 2.4 Mystic Green Magical Discs

| ID | Requirement |
|---|---|
| FR-26 | The application shall summon magical discs when the user opens both palms in an appropriate state. |
| FR-27 | Magical discs shall use Doctor Strange-inspired circular geometry. |
| FR-28 | All magical discs shall use a mystic green colour palette. |
| FR-29 | Magical discs shall contain concentric circles, geometric symbols and animated runes. |
| FR-30 | Magical discs shall follow the user's palm positions. |
| FR-31 | Magical disc orientation shall respond to wrist movement. |
| FR-32 | Magical discs shall expand as the user moves both hands apart. |
| FR-33 | Magical discs shall support independently rotating visual layers. |
| FR-34 | Magical discs shall include green glow, sparks and particle effects. |
| FR-35 | Magical discs shall support smooth appearance and disappearance effects. |

### 2.5 Transformation Initiation

| ID | Requirement |
|---|---|
| FR-36 | The application shall detect hands coming together near the forehead while in magic mode. |
| FR-37 | The application shall detect subsequent separation of the hands. |
| FR-38 | The application shall initiate transformation after recognizing the valid gesture sequence. |
| FR-39 | The application shall display mystic green energy effects during transformation initiation. |

### 2.6 Progressive Doctor Doom Transformation

| ID | Requirement |
|---|---|
| FR-40 | The application shall calculate transformation progress from the vertical movement of both hands. |
| FR-41 | Transformation progress shall range from 0% to 100%. |
| FR-42 | The application shall progressively reveal Doctor Doom's green hood. |
| FR-43 | The application shall progressively reveal Doctor Doom's metallic face mask. |
| FR-44 | The application shall progressively reveal shoulder armour, chest armour and cloak. |
| FR-45 | Transformation progression shall be controlled by hand movement rather than a fixed-duration animation. |
| FR-46 | Transformation shall pause when downward hand movement stops. |
| FR-47 | Transformation shall resume when downward hand movement continues. |
| FR-48 | Armour shall remain aligned with the user's head and upper body. |
| FR-49 | Mystic green energy effects shall accompany the transformation. |
| FR-50 | The application shall complete transformation when both hands reach chest level and the arms spread apart. |
| FR-51 | The transformation shall remain restricted to the upper body. |

### 2.7 Doctor Doom Mode

| ID | Requirement |
|---|---|
| FR-52 | The application shall maintain the completed Doctor Doom appearance. |
| FR-53 | The application shall continuously update armour alignment according to head and body movements. |
| FR-54 | The application shall summon mystic green magical discs when the user opens both palms. |
| FR-55 | The user shall be able to rotate, tilt and expand magical discs in Doom mode. |
| FR-56 | The application shall support simultaneous armour and magical disc rendering. |

### 2.8 Reverse Transformation

| ID | Requirement |
|---|---|
| FR-57 | The application shall recognize a sustained crossed-arm gesture in Doom mode. |
| FR-58 | The application shall initiate reverse transformation after recognizing the gesture. |
| FR-59 | The application shall dissolve magical discs and associated energy effects. |
| FR-60 | The application shall progressively dissolve the mask, hood, cloak and armour. |
| FR-61 | The application shall restore the user's original appearance. |
| FR-62 | The application shall reset transformation progress and gesture history. |
| FR-63 | The application shall support repeated transformation cycles without restarting. |

### 2.9 Application State Management

| ID | Requirement |
|---|---|
| FR-64 | The application shall maintain a centralized state machine. |
| FR-65 | The application shall restrict gestures according to the current state. |
| FR-66 | The application shall prevent invalid state transitions. |
| FR-67 | The application shall handle interrupted gesture sequences. |
| FR-68 | The application shall support recovery from temporary tracking loss. |
| FR-69 | The application shall reset all relevant visual effects when returning to normal mode. |

## 3. Non-Functional Requirements

### 3.1 Performance

| ID | Requirement |
|---|---|
| NFR-01 | The application should target 24–30 frames per second on the development laptop. |
| NFR-02 | The application should minimize gesture recognition and rendering latency. |
| NFR-03 | Visual effects should update smoothly during hand and body movements. |
| NFR-04 | The application should optimize CPU, GPU and memory utilization. |
| NFR-05 | Rendering complexity should be adjustable according to hardware capabilities. |

### 3.2 Reliability

| ID | Requirement |
|---|---|
| NFR-06 | The application shall handle webcam initialization failures gracefully. |
| NFR-07 | The application shall handle temporary hand, face and body tracking failures. |
| NFR-08 | The application shall minimize accidental gesture activation. |
| NFR-09 | The application shall handle invalid gesture sequences safely. |
| NFR-10 | Temporary tracking loss shall not cause uncontrolled transformation progression. |
| NFR-11 | The application shall release allocated resources upon termination. |

### 3.3 Usability

| ID | Requirement |
|---|---|
| NFR-12 | The application shall provide intuitive gesture controls. |
| NFR-13 | Normal transformation interactions shall not require keyboard or mouse input. |
| NFR-14 | The application shall not require additional physical hardware. |
| NFR-15 | The application should provide clear visual feedback for recognized gestures. |
| NFR-16 | Application setup and execution instructions shall be documented. |

### 3.4 Maintainability

| ID | Requirement |
|---|---|
| NFR-17 | The application shall follow a modular software architecture. |
| NFR-18 | Tracking, gesture recognition, state management and rendering shall be separated into independent modules. |
| NFR-19 | Configuration parameters shall be centrally managed where practical. |
| NFR-20 | Source code shall follow consistent naming conventions. |
| NFR-21 | Important modules and implementation decisions shall be documented. |
| NFR-22 | Python dependency versions shall be recorded in requirements.txt. |
| NFR-23 | The project shall use Git for version control. |
| NFR-24 | The project shall include automated tests for critical application logic. |

### 3.5 Privacy

| ID | Requirement |
|---|---|
| NFR-25 | Webcam frames shall be processed locally. |
| NFR-26 | Normal application operation shall not transmit webcam frames to external services. |
| NFR-27 | Video recordings shall not be stored without explicit user initiation. |
| NFR-28 | The application shall support offline execution after required dependencies, models and assets are installed. |

### 3.6 Compatibility

| ID | Requirement |
|---|---|
| NFR-29 | The initial application shall support Windows 11, 64-bit. |
| NFR-30 | The initial implementation shall support Python 3.13.7. |
| NFR-31 | The application shall support the integrated laptop webcam. |
| NFR-32 | The minimum viable product shall not depend on a dedicated GPU. |

## 4. Constraints

- Development shall take place locally using Visual Studio Code.
- The initial implementation shall use OpenCV and MediaPipe Tasks for computer vision.
- Initial rendering shall use lightweight 2D or 2.5D visual overlays.
- Full 3D rendering is optional and subject to hardware feasibility.
- Real-time generative AI video transformation is outside the initial project scope.
- Transformation shall be restricted to the head, face, shoulders and chest.
- All magical discs and transformation energy shall use mystic green.
- Orange magical effects shall not be included.
- Downloaded model binaries and generated video recordings shall be excluded from Git.
- Visual and audio asset usage rights shall be verified before public distribution.

## 5. Assumptions

- The user is positioned within the webcam's field of view.
- The user's head, shoulders, chest and hands are sufficiently visible.
- Lighting conditions are adequate for computer vision tracking.
- The user performs gestures in the specified sequence.
- The webcam remains available during normal execution.
- Required dependencies, model files and visual assets are installed before application execution.

## 6. Out-of-Scope Features

The following features are excluded from the minimum viable product:

- Full-body Doctor Doom transformation.
- Multi-user simultaneous transformation.
- Mobile application support.
- Cloud-based video processing.
- Real-time generative AI video transformation.
- Virtual reality headset integration.
- Wearable motion sensors.
- Photorealistic full-body 3D armour simulation.

These features may be considered in future versions.

## 7. Acceptance Criteria

The minimum viable product will be considered complete when:

- The application starts with a normal webcam feed.
- Opening both palms summons Doctor Strange-style mystic green magical discs.
- Magical discs follow hand movements and respond to wrist rotation.
- Moving both hands apart expands the magical discs.
- Bringing hands together and separating them near the forehead initiates transformation.
- Moving hands downward progressively reveals Doctor Doom's upper-body armour.
- Transformation progress follows the user's hand movement.
- The mask and armour follow the user's head and upper-body movements.
- Spreading arms at chest level completes transformation.
- Mystic green magical discs remain available in Doom mode.
- Crossing both arms and holding the gesture restores the original appearance.
- The entire transformation cycle can be repeated without restarting.
- The application runs locally on the development laptop.
- Source code, setup instructions and technical documentation are available in the GitHub repository.

## 8. Requirement Traceability

Each functional and non-functional requirement will be mapped to its corresponding implementation module and test scenario as development progresses.

Requirement implementation and validation status will be maintained throughout the project.

## 9. Document Information

- Project: Rise of Doom
- Document: Software Requirements Specification
- Version: 1.0
- Author: Jeevana Srinivasan
- Date: 15 December 2026
- Development Phase: Phase 1 — Project Initialization
- Status: Initial requirements specification

All performance targets and advanced visual effects are subject to validation during implementation.