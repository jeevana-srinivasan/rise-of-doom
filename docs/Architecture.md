# Rise of Doom — Software Architecture Document

## 1. Introduction

### 1.1 Purpose

This document defines the software architecture, application components, module responsibilities, data flow, state management, rendering pipeline and implementation strategy of the Rise of Doom augmented reality application.

### 1.2 Architectural Objectives

- Support real-time webcam processing.
- Enable simultaneous hand, face and body landmark tracking.
- Separate gesture recognition from visual rendering.
- Support reliable sequential gesture recognition.
- Maintain centralized application state management.
- Enable progressive gesture-controlled Doctor Doom transformation.
- Dynamically attach visual assets to the user's tracked head and body.
- Support continuous armour alignment during movement.
- Maintain modular, reusable and testable software components.
- Achieve acceptable real-time performance on the development laptop.
- Support entirely local execution.

### 1.3 Architecture Style

The application shall follow a modular, layered architecture combined with a continuous real-time frame-processing pipeline.

The initial implementation shall execute as a local Python application.

Advanced concurrency and GPU acceleration shall be introduced only if required by measured performance.

## 2. System Context

### 2.1 External Inputs

- Integrated laptop webcam.
- User hand gestures.
- User head movements.
- User upper-body movements.
- Application configuration.
- Pretrained computer vision models.
- Visual and audio assets.

### 2.2 System Outputs

- Real-time augmented reality video.
- Mystic green magical discs.
- Dynamically tracked Doctor Doom armour.
- Progressive transformation effects.
- Reverse transformation effects.
- Optional debugging information.
- Optional performance statistics.

### 2.3 External Dependencies

| Dependency | Responsibility |
|---|---|
| OpenCV | Webcam capture, frame processing and image compositing |
| MediaPipe Tasks | Hand, face and pose landmark detection |
| NumPy | Mathematical computations and image array operations |
| Pillow | Visual asset creation and manipulation |
| Pytest | Automated testing |
| ModernGL (Optional) | GPU-accelerated rendering |
| Blender (Optional) | Advanced character asset creation |

## 3. High-Level Architecture

    Laptop Webcam
          |
          v
    Camera Engine
          |
          v
    Frame Preprocessing
          |
          v
    Computer Vision Tracking
    +-------------------------+
    | Hand Tracker            |
    | Face Tracker            |
    | Pose Tracker            |
    +-------------------------+
          |
          v
    Landmark Processing
    +-------------------------+
    | Geometry                |
    | Normalization           |
    | Smoothing               |
    | Movement Estimation     |
    +-------------------------+
          |
          v
    Gesture Recognition Engine
          |
          v
    Application State Machine
          |
          v
    Visual Effects Engine
    +-------------------------+
    | Mystic Green Discs      |
    | Doctor Doom Armour      |
    | Transformation Effects  |
    | Reverse Transformation  |
    | Particle Effects        |
    | Glow Effects            |
    +-------------------------+
          |
          v
    Rendering and Compositing
          |
          v
    Real-Time AR Output

The original camera frame and current tracking information shall also be supplied directly to the rendering and visual effects components where required.

## 4. Architectural Layers

### 4.1 Input Layer

Responsibilities:

- Initialize the webcam.
- Configure capture resolution.
- Capture continuous video frames.
- Assign timestamps to frames.
- Mirror the camera feed where configured.
- Handle capture failures.
- Release camera resources upon termination.

Primary module: camera.py

### 4.2 Computer Vision Layer

Responsibilities:

- Detect both hands.
- Detect facial landmarks.
- Detect upper-body pose landmarks.
- Provide landmark coordinates and available confidence information.
- Maintain consistent tracking results across frames.

Primary modules:

- hand_tracker.py
- face_tracker.py
- pose_tracker.py

### 4.3 Landmark Processing Layer

Responsibilities:

- Convert normalized coordinates into appropriate image coordinates.
- Calculate palm centres.
- Calculate facial dimensions.
- Estimate shoulder width.
- Estimate chest position.
- Estimate head and palm orientation.
- Calculate distances and vector angles.
- Normalize geometric measurements.
- Smooth landmark positions.
- Estimate movement direction and velocity.

Primary modules:

- utils/geometry.py
- utils/smoothing.py

### 4.4 Gesture Recognition Layer

Responsibilities:

- Interpret processed landmarks.
- Recognize individual gestures.
- Recognize sequential movements.
- Maintain gesture history.
- Validate gesture confidence.
- Validate gesture duration.
- Apply debouncing and cooldown mechanisms.
- Generate gesture events.

Primary module: gesture_engine.py

### 4.5 Application Control Layer

Responsibilities:

- Maintain current application state.
- Validate gesture events.
- Determine valid state transitions.
- Maintain transformation progress.
- Control visual effect activation.
- Handle interrupted transformations.
- Handle temporary tracking loss.
- Reset application state after reverse transformation.

Primary module: state_machine.py

### 4.6 Visual Effects Layer

Responsibilities:

- Generate and animate mystic green magical discs.
- Dynamically align Doctor Doom armour.
- Generate progressive armour reveal masks.
- Generate reverse transformation effects.
- Generate particles, sparks and energy trails.
- Generate glow effects.

Primary modules:

- effects/magic_discs.py
- effects/doom_armour.py
- effects/transformation.py
- effects/reverse_transformation.py
- effects/particles.py
- effects/glow.py

### 4.7 Rendering Layer

Responsibilities:

- Receive original camera frames.
- Receive visual effect instructions.
- Receive current tracking information.
- Apply geometric transformations to visual assets.
- Composite transparent visual layers.
- Handle rendering order.
- Apply occlusion masks where available.
- Render optional debugging information.
- Produce the final augmented reality frame.

Primary modules:

- renderer.py
- utils/image_utils.py

### 4.8 Output Layer

Responsibilities:

- Display the final processed frame.
- Support optional fullscreen display.
- Display optional FPS information.
- Handle application exit controls.
- Support optional recording in future versions.

Primary modules:

- main.py
- renderer.py

## 5. Proposed Project Directory Structure

    rise-of-doom/
    |
    |-- src/
    |   |-- __init__.py
    |   |-- main.py
    |   |-- config.py
    |   |-- camera.py
    |   |-- hand_tracker.py
    |   |-- face_tracker.py
    |   |-- pose_tracker.py
    |   |-- gesture_engine.py
    |   |-- state_machine.py
    |   |-- renderer.py
    |   |-- data_models.py
    |   |
    |   |-- effects/
    |   |   |-- __init__.py
    |   |   |-- magic_discs.py
    |   |   |-- doom_armour.py
    |   |   |-- transformation.py
    |   |   |-- reverse_transformation.py
    |   |   |-- particles.py
    |   |   |-- glow.py
    |   |
    |   |-- utils/
    |       |-- __init__.py
    |       |-- geometry.py
    |       |-- smoothing.py
    |       |-- image_utils.py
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
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

The directory structure represents the planned implementation. Individual Python modules shall be created incrementally during their corresponding development phases.

## 6. Module Specifications

### 6.1 main.py — Application Controller

Responsibilities:

- Initialize application components.
- Load configuration.
- Initialize camera engine.
- Initialize computer vision trackers.
- Initialize gesture recognition engine.
- Initialize application state machine.
- Initialize visual effects and renderer.
- Execute the main frame-processing loop.
- Coordinate data flow between modules.
- Handle application termination.
- Ensure allocated resources are released.

The application controller shall coordinate modules rather than contain their internal implementation logic.

### 6.2 config.py — Centralized Configuration

Responsibilities:

- Store camera configuration.
- Store model file locations.
- Store tracking confidence thresholds.
- Store gesture recognition thresholds.
- Store gesture hold durations.
- Store transformation parameters.
- Store magical disc appearance parameters.
- Store particle and glow parameters.
- Store performance-related settings.
- Enable or disable debugging features.

Centralized configuration shall allow parameter tuning without modifying core application logic.

### 6.3 camera.py — Camera Engine

Responsibilities:

- Initialize OpenCV VideoCapture.
- Configure camera resolution.
- Read webcam frames.
- Provide frame timestamps.
- Apply mirroring where configured.
- Report capture failures.
- Release webcam resources.

Input:

- Camera configuration.

Output:

- Captured video frame.
- Frame dimensions.
- Capture timestamp.
- Capture status.

### 6.4 hand_tracker.py — Hand Tracking

Responsibilities:

- Initialize MediaPipe Hand Landmarker.
- Detect up to two hands.
- Extract hand landmarks.
- Identify hand handedness.
- Provide landmark reliability information where available.
- Maintain hand tracking across frames.
- Handle missing hand detection results.

Input:

- Preprocessed camera frame.
- Frame timestamp.

Output:

- Detected hands.
- Hand landmark coordinates.
- Handedness information.
- Available detection confidence information.

The hand tracker shall not directly trigger application state transitions.

### 6.5 face_tracker.py — Face Tracking

Responsibilities:

- Initialize MediaPipe Face Landmarker.
- Detect facial landmarks.
- Provide facial reference points.
- Support estimation of head position and orientation.
- Support extraction of facial transformation information where available.
- Handle temporary face tracking loss.

Input:

- Preprocessed camera frame.
- Frame timestamp.

Output:

- Facial landmarks.
- Face tracking availability.
- Facial transformation information where supported.

Facial tracking information shall support dynamic mask and hood alignment.

### 6.6 pose_tracker.py — Body Tracking

Responsibilities:

- Initialize MediaPipe Pose Landmarker.
- Detect upper-body landmarks.
- Extract shoulder, elbow and wrist positions.
- Estimate relevant torso reference points.
- Provide landmark visibility information where available.
- Handle temporary pose tracking loss.

Input:

- Preprocessed camera frame.
- Frame timestamp.

Output:

- Pose landmarks.
- Landmark visibility information.
- Pose tracking availability.

Pose information shall support chest armour alignment, shoulder armour alignment and crossed-arm gesture recognition.

### 6.7 data_models.py — Shared Data Structures

Responsibilities:

- Define common data structures exchanged between modules.
- Maintain consistent coordinate conventions.
- Represent frame information.
- Represent tracking results.
- Represent processed landmarks.
- Represent gesture events.
- Represent application state snapshots.
- Represent rendering instructions.

Python dataclasses and enumerations may be used to provide structured interfaces.

This module shall minimize inconsistent dictionary formats and tightly coupled module dependencies.

### 6.8 gesture_engine.py — Gesture Recognition

Responsibilities:

- Receive processed landmark information.
- Calculate gesture-specific geometric features.
- Detect open palms.
- Detect wrist rotation.
- Detect hand separation.
- Detect hands coming together near the forehead.
- Detect subsequent hand separation.
- Detect downward transformation movement.
- Detect arms spreading at chest level.
- Detect sustained crossed-arm gestures.
- Maintain movement history.
- Apply temporal validation.
- Generate candidate gesture events.

Input:

- Processed hand landmarks.
- Processed facial landmarks.
- Processed pose landmarks.
- Previous gesture history.
- Frame timestamp.

Output:

- Recognized gesture events.
- Continuous gesture control values.
- Gesture reliability information.

The gesture engine shall report recognized movements without directly rendering visual effects.

### 6.9 state_machine.py — Application State Management

Responsibilities:

- Define application states.
- Maintain current state.
- Validate gesture events according to current state.
- Maintain transformation initiation history.
- Maintain transformation progress.
- Determine whether magical discs should be active.
- Determine whether armour should be visible.
- Trigger transformation and reverse transformation behaviour.
- Handle invalid gesture sequences.
- Handle tracking-loss recovery.
- Reset application state.

Input:

- Recognized gesture events.
- Continuous gesture control values.
- Tracking availability.
- Frame timestamp.

Output:

- Current application state.
- Transformation progress.
- Magical disc activation status.
- Armour visibility status.
- Reverse transformation progress.
- Visual effect control instructions.

### 6.10 renderer.py — Rendering and Compositing

Responsibilities:

- Receive original camera frames.
- Receive tracking results.
- Receive application state.
- Coordinate visual effect rendering.
- Apply appropriate rendering order.
- Composite visual assets.
- Apply transparency and occlusion handling.
- Produce final augmented reality frames.
- Render optional debugging overlays.

The renderer shall not independently determine application state transitions.

### 6.11 effects/magic_discs.py — Mystic Green Magical Discs

Responsibilities:

- Load or generate magical disc layers.
- Calculate disc placement using palm coordinates.
- Update disc position.
- Update disc scale.
- Update disc orientation.
- Animate independent rune layers.
- Apply appearance and disappearance animations.
- Generate disc-specific visual effects.
- Support different energy intensities.

Input:

- Palm positions.
- Palm orientation.
- Hand separation.
- Disc activation status.
- Animation time.
- Visual configuration.

Output:

- Renderable magical disc layers.
- Disc-related particle emission information.

All magical discs shall use Doctor Strange-inspired geometry and a mystic green colour palette.

### 6.12 effects/doom_armour.py — Doctor Doom Armour

Responsibilities:

- Load Doctor Doom visual assets.
- Dynamically align metallic mask with facial landmarks.
- Dynamically align green hood with head position.
- Align shoulder armour with shoulder landmarks.
- Align chest armour with upper-body reference points.
- Align cloak with body and shoulder orientation.
- Calculate asset translation, scale and rotation.
- Apply perspective adjustments where feasible.
- Maintain armour alignment during movement.

Input:

- Facial tracking results.
- Pose tracking results.
- Armour visibility information.
- Transformation progress.
- Visual assets.

Output:

- Dynamically aligned armour layers.
- Asset placement information.
- Armour visibility masks.

Armour placement shall be recalculated as tracking information changes.

The module shall not use fixed screen coordinates for character placement.

### 6.13 effects/transformation.py — Progressive Transformation

Responsibilities:

- Maintain visual representation of transformation progress.
- Generate progressive reveal masks.
- Reveal armour from head to chest.
- Preserve the user's original appearance in unrevealed regions.
- Generate transformation boundary effects.
- Preserve revealed armour during paused transformation.
- Support body-relative reveal coordinates.

Input:

- Transformation progress supplied by the state machine.
- Aligned armour layers.
- Head and body reference points.
- Frame dimensions.

Output:

- Partially revealed armour layers.
- Transformation boundary geometry.
- Transformation energy effects.

Transformation progress shall be controlled by user hand movement rather than a fixed-duration animation.

### 6.14 effects/reverse_transformation.py — Armour Dissolution

Responsibilities:

- Generate progressive armour dissolution masks.
- Animate removal of magical effects.
- Generate green dissolution energy.
- Restore the original camera appearance.
- Notify the application controller when the animation is complete.

Input:

- Current reverse transformation progress.
- Aligned armour layers.
- Animation timestamp.

Output:

- Dissolving armour layers.
- Dissolution particles.
- Animation completion information.

### 6.15 effects/particles.py — Particle System

Responsibilities:

- Create particles.
- Maintain particle properties.
- Update particle movement.
- Update particle lifetime.
- Remove expired particles.
- Generate sparks and energy trails.
- Generate transformation and dissolution particles.

Particle properties may include:

- Position.
- Velocity.
- Acceleration.
- Colour.
- Size.
- Opacity.
- Lifetime.

Particle movement shall be based on elapsed time rather than exclusively on frame count.

### 6.16 effects/glow.py — Glow Effects

Responsibilities:

- Generate green magical glow.
- Generate soft illumination around magical discs.
- Generate glowing transformation boundaries.
- Apply localized green lighting where feasible.
- Control effect intensity.
- Optimize glow rendering.

### 6.17 utils/geometry.py — Mathematical Utilities

Responsibilities:

- Euclidean distance calculation.
- Vector construction.
- Angle calculation.
- Coordinate normalization.
- Palm centre estimation.
- Body reference point estimation.
- Coordinate transformation.
- Rotation and perspective calculations.

### 6.18 utils/smoothing.py — Tracking Stabilization

Responsibilities:

- Reduce landmark jitter.
- Smooth position changes.
- Smooth orientation changes.
- Smooth scale changes.
- Maintain previous tracking values where appropriate.
- Balance visual stability and responsiveness.

### 6.19 utils/image_utils.py — Image Processing Utilities

Responsibilities:

- Alpha blending.
- Transparent image loading.
- Image resizing.
- Image rotation.
- Affine transformation.
- Perspective transformation.
- Mask application.
- Image compositing.
- Clipping overlays to frame boundaries.

## 7. Shared Data Structures

### 7.1 FrameData

Represents a captured webcam frame.

Proposed fields:

- frame_id
- timestamp
- image
- width
- height
- capture_success

### 7.2 TrackingResult

Represents computer vision results associated with a frame.

Proposed fields:

- frame_id
- timestamp
- hand_landmarks
- face_landmarks
- pose_landmarks
- hand_tracking_available
- face_tracking_available
- pose_tracking_available
- available_confidence_information

### 7.3 ProcessedLandmarks

Represents derived geometric features.

Proposed fields:

- left_palm_centre
- right_palm_centre
- left_palm_orientation
- right_palm_orientation
- forehead_position
- chest_position
- shoulder_midpoint
- shoulder_width
- head_orientation
- hand_separation
- hand_velocity

### 7.4 GestureEvent

Represents a recognized discrete gesture.

Proposed fields:

- gesture_type
- timestamp
- recognition_score
- gesture_duration
- associated_landmarks

### 7.5 GestureControls

Represents continuously updated gesture parameters.

Proposed fields:

- left_palm_orientation
- right_palm_orientation
- normalized_hand_separation
- normalized_hand_height
- downward_movement
- arm_extension

### 7.6 ApplicationState

Represents the current application control information.

Proposed fields:

- current_state
- magic_discs_active
- transformation_armed
- transformation_progress
- reverse_transformation_progress
- armour_visible
- tracking_available
- last_valid_gesture

### 7.7 RenderLayer

Represents a visual layer to be composited.

Proposed fields:

- image
- position
- transformation_matrix
- opacity
- visibility_mask
- rendering_order

These structures are conceptual interfaces and may be refined as implementation progresses.

## 8. Coordinate Systems

The application shall maintain consistent coordinate conventions throughout tracking, gesture recognition and rendering.

### 8.1 Normalized Landmark Coordinates

MediaPipe landmark positions may be represented using normalized coordinates relative to image dimensions.

Normalized coordinates shall be converted into the appropriate frame coordinates where required.

### 8.2 Image Coordinates

For image-based calculations:

- Origin shall be at the top-left corner.
- Positive x direction shall point right.
- Positive y direction shall point downward.
- Positions shall be expressed in pixel coordinates.

Conversion:

x_pixel = x_normalized × frame_width

y_pixel = y_normalized × frame_height

### 8.3 Body-Relative Coordinates

Body-relative coordinates shall be used for:

- Gesture normalization.
- Transformation progress.
- Armour alignment.
- Progressive reveal masking.
- Relative positioning of visual assets.

Body-relative coordinates allow visual effects to remain attached to the user when the user moves within the camera frame.

### 8.4 Asset-Local Coordinates

Each visual asset may have its own local coordinate system.

Examples:

- Mask centre.
- Hood reference points.
- Shoulder armour anchor points.
- Magical disc centre.

Asset-local coordinates shall be mapped onto tracked image or body-relative coordinates through geometric transformations.

### 8.5 Mirroring

Camera mirroring shall be applied consistently.

Tracking coordinates, gesture recognition, handedness interpretation and rendered visual assets shall use compatible coordinate conventions.

## 9. Application State Machine

### 9.1 Defined States

| State | Description |
|---|---|
| NORMAL | Original webcam appearance |
| MAGIC_MODE | Mystic green magical discs available |
| TRANSFORMATION_READY | Forehead preparation gesture detected |
| TRANSFORMING | Progressive Doctor Doom armour reveal |
| DOOM_MODE | Complete Doctor Doom appearance |
| REVERTING | Armour and magical effects dissolve |

### 9.2 State Transitions

| Current State | Event | Next State |
|---|---|---|
| NORMAL | Open both palms | MAGIC_MODE |
| MAGIC_MODE | Hands together near forehead | TRANSFORMATION_READY |
| TRANSFORMATION_READY | Hands separate near forehead | TRANSFORMATION_READY — armed |
| TRANSFORMATION_READY — armed | Downward hand movement | TRANSFORMING |
| TRANSFORMING | Continued downward movement | TRANSFORMING |
| TRANSFORMING | Movement pauses | TRANSFORMING |
| TRANSFORMING | Reach chest and spread arms | DOOM_MODE |
| DOOM_MODE | Open palms | DOOM_MODE |
| DOOM_MODE | Cross arms and hold | REVERTING |
| REVERTING | Dissolution completed | NORMAL |

The armed condition shall be represented by an internal flag rather than necessarily introducing an additional application state.

### 9.3 State Transition Diagram

    NORMAL
       |
       | Open both palms
       v
    MAGIC_MODE
       |
       | Hands together near forehead
       v
    TRANSFORMATION_READY
       |
       | Hands separate near forehead
       | Arm transformation sequence
       |
       | Begin downward movement
       v
    TRANSFORMING
       |
       | Reach chest and spread arms
       v
    DOOM_MODE
       |
       | Cross arms and hold
       v
    REVERTING
       |
       | Dissolution completed
       v
    NORMAL

### 9.4 State Invariants

- NORMAL shall not display Doctor Doom armour.
- MAGIC_MODE shall not display completed Doctor Doom armour.
- TRANSFORMING shall require successful transformation initiation.
- Transformation progress shall remain between 0 and 1.
- Transformation progress shall not decrease unintentionally.
- DOOM_MODE shall maintain complete armour visibility when tracking is available.
- REVERTING shall prevent new transformation initiation.
- NORMAL shall clear residual transformation state and gesture history.

### 9.5 Invalid State Transitions

Invalid or out-of-order gestures shall not trigger application state changes.

Examples:

- Downward hand movement without transformation initiation.
- Arms spreading before sufficient transformation progress.
- Transformation initiation while already in DOOM_MODE.
- Repeated reverse transformation events while in REVERTING.

## 10. Real-Time Frame Processing Pipeline

### 10.1 Application Initialization

1. Load configuration.
2. Initialize camera engine.
3. Load pretrained computer vision models.
4. Initialize hand tracker.
5. Initialize face tracker.
6. Initialize pose tracker.
7. Initialize gesture recognition engine.
8. Initialize application state machine.
9. Load required visual assets.
10. Initialize renderer and visual effects.
11. Set application state to NORMAL.
12. Start frame-processing loop.

### 10.2 Per-Frame Processing

For each captured webcam frame:

1. Capture frame and timestamp.
2. Validate capture success.
3. Apply configured mirroring.
4. Convert frame into the required computer vision input format.
5. Detect hand landmarks.
6. Detect facial landmarks.
7. Detect pose landmarks.
8. Combine tracking results.
9. Process and smooth landmark coordinates.
10. Calculate geometric features.
11. Recognize gestures.
12. Validate gesture reliability.
13. Update application state.
14. Update transformation progress.
15. Calculate magical disc positioning.
16. Calculate Doctor Doom armour positioning.
17. Apply transformation or dissolution masks.
18. Update particle and glow effects.
19. Composite visual layers onto the original frame.
20. Display final augmented reality frame.
21. Calculate performance statistics.
22. Process application exit controls.
23. Continue to the next frame.

### 10.3 Conceptual Main Loop

    Initialize application components

    Set application state to NORMAL

    While application is running:

        Capture webcam frame

        If frame capture fails:
            Handle capture failure
            Continue or terminate appropriately

        Preprocess frame

        Detect hand, face and body landmarks

        Process and smooth tracking results

        Recognize gestures

        Update application state

        Update transformation progress

        Calculate visual effect parameters

        Align armour to current head and body

        Apply transformation visibility masks

        Render magical discs and particles

        Composite final augmented reality frame

        Display final frame

        Check exit condition

    Release camera and model resources

    Close application windows

This pseudocode represents the intended architecture rather than completed implementation.

## 11. Dynamic Doctor Doom Armour Architecture

### 11.1 Design Principle

Doctor Doom's mask, hood, cloak and armour shall be attached to the user's tracked head and upper body.

The armour shall behave as wearable augmented reality rather than a stationary image overlay.

### 11.2 Head Attachment Pipeline

    Facial Landmarks
          |
          v
    Head Position and Orientation
          |
          v
    Face Dimensions
          |
          v
    Mask and Hood Transformation
          |
          v
    Dynamically Aligned Head Assets

The mask and hood shall respond to:

- Head translation.
- Head tilt.
- Changes in apparent head size.
- Moderate head rotation.
- Changes in camera distance.

### 11.3 Body Attachment Pipeline

    Pose Landmarks
          |
          v
    Shoulder and Torso Reference Points
          |
          v
    Upper-Body Position and Orientation
          |
          v
    Armour and Cloak Transformation
          |
          v
    Dynamically Aligned Body Assets

Body assets shall respond to:

- Shoulder movement.
- Upper-body translation.
- Shoulder tilt.
- Changes in apparent torso dimensions.
- Changes in distance from the camera.

### 11.4 Continuous Armour Updates

For every applicable frame:

1. Obtain current tracking information.
2. Calculate head and body reference points.
3. Calculate visual asset transformations.
4. Update armour positioning.
5. Apply current transformation visibility mask.
6. Composite armour with the original frame.

This process shall continue during:

- Transformation preparation.
- Partial transformation.
- Paused transformation.
- Completed transformation.
- Reverse transformation.

### 11.5 Geometric Asset Transformations

Visual assets may be transformed using:

- Translation.
- Scaling.
- Rotation.
- Affine transformations.
- Perspective transformations.

More advanced head-pose estimation and 3D rendering may be introduced if necessary.

### 11.6 Occlusion Handling

The renderer shall attempt to preserve natural foreground relationships.

Examples:

- Hands appearing in front of the metallic mask.
- Arms appearing in front of chest armour.
- Magical discs remaining appropriately positioned relative to hands.

Initial implementation may use approximate landmark-based masks.

Advanced segmentation or depth-aware rendering may be introduced based on visual quality and performance.

## 12. Progressive Transformation Architecture

### 12.1 Transformation Progress

Let:

- y_hand represent the average vertical position of both palms.
- y_forehead represent the forehead reference position.
- y_chest represent the chest reference position.

Initial normalized progress calculation:

p_raw = (y_hand − y_forehead) / (y_chest − y_forehead)

Bounded progress:

p_candidate = clamp(p_raw, 0, 1)

Validated progress:

p_current = max(p_previous, p_candidate)

Progress shall only be updated when:

- Transformation initiation has been completed.
- Required tracking results are available.
- The forehead-to-chest reference distance is valid.
- Intentional downward hand movement has been detected.

The initial vertical-coordinate calculation may be refined using a body-relative transformation axis to improve robustness during head and body movement.

### 12.2 Body-Relative Reveal

Transformation visibility shall be represented independently of absolute screen position.

The reveal boundary shall be mapped onto current head and upper-body coordinates.

This ensures that previously revealed armour remains attached to the user when the user moves.

### 12.3 Transformation Pause

When downward movement stops:

- Maintain current transformation progress.
- Continue tracking head and body.
- Continue aligning visible armour.
- Continue appropriate ambient magical animation.
- Do not reveal additional armour.

### 12.4 Transformation Completion

When a valid completion gesture is detected:

- Set transformation progress to 1.
- Reveal all armour components.
- Trigger final magical energy burst.
- Transition to DOOM_MODE.
- Continue dynamic armour tracking.

## 13. Magical Disc Rendering Architecture

For each active magical disc:

1. Obtain corresponding palm landmarks.
2. Calculate palm centre.
3. Estimate palm orientation.
4. Determine base disc size.
5. Apply hand separation-based expansion.
6. Update independent rune rotation angles.
7. Calculate disc geometric transformation.
8. Generate or transform magical layers.
9. Generate green glow and particle effects.
10. Composite disc into the final frame.

The disc renderer shall use the same underlying implementation before and after Doctor Doom transformation.

Visual configuration may adjust energy intensity according to application state.

## 14. Rendering and Compositing Architecture

### 14.1 Rendering Inputs

- Original webcam frame.
- Current tracking results.
- Processed landmarks.
- Current application state.
- Transformation progress.
- Magical disc layers.
- Armour layers.
- Visibility masks.
- Particle layers.
- Glow layers.

### 14.2 Proposed Rendering Order

1. Original webcam frame.
2. Background and localized magical glow.
3. Tracked cloak and hood.
4. Tracked shoulder and chest armour.
5. Tracked metallic face mask.
6. Transformation or dissolution effects.
7. Foreground hand and arm occlusion masks.
8. Mystic green magical discs.
9. Foreground energy particles.
10. Optional debugging information.

Rendering order may be adjusted for individual assets to maintain appropriate visual relationships.

### 14.3 Alpha Compositing

Transparent assets shall be composited using alpha blending.

C_output = α × C_overlay + (1 − α) × C_background

Where:

- α represents opacity.
- C_overlay represents the visual asset.
- C_background represents the current background image.

### 14.4 Rendering Output

The rendering engine shall produce a complete image frame suitable for display through OpenCV or an alternative rendering backend.

## 15. Timing and Animation

### 15.1 Frame Timestamps

Frame timestamps shall be obtained using a monotonic time source where appropriate.

Timestamps shall support:

- Gesture duration calculation.
- Gesture sequence timeouts.
- MediaPipe video processing requirements.
- Particle animation.
- FPS calculation.
- Frame processing latency measurement.

### 15.2 Delta Time

Animation updates shall use elapsed time between frames.

Δt = current_timestamp − previous_timestamp

For example:

new_angle = previous_angle + angular_velocity × Δt

Using elapsed time allows animation speed to remain more consistent when frame rate fluctuates.

### 15.3 Transformation Timing

Progressive suit-up shall remain controlled by hand position.

Time-based animation shall be used for:

- Disc rotation.
- Glow animation.
- Particle movement.
- Energy bursts.
- Appearance and disappearance transitions.
- Reverse transformation.

## 16. Error Handling and Recovery

### 16.1 Camera Initialization Failure

- Report meaningful error information.
- Avoid entering an invalid processing loop.
- Release any initialized resources.
- Terminate gracefully.

### 16.2 Camera Frame Capture Failure

- Detect unsuccessful frame capture.
- Avoid processing invalid image data.
- Attempt limited recovery where appropriate.
- Terminate gracefully if recovery is unsuccessful.

### 16.3 Missing Model Files

- Detect missing required model files before inference.
- Report the missing model.
- Provide appropriate setup instructions.
- Avoid undefined tracker behaviour.

### 16.4 Missing Visual Assets

- Detect required missing assets.
- Report the relevant asset path.
- Prevent invalid rendering operations.
- Use optional development placeholders where appropriate.

### 16.5 Temporary Hand Tracking Loss

- Suppress gestures that require missing hand landmarks.
- Pause transformation progression.
- Fade or temporarily maintain appropriate magical effects.
- Resume normal operation when tracking recovers.

### 16.6 Temporary Face or Body Tracking Loss

- Prevent invalid armour alignment calculations.
- Temporarily maintain the last reliable placement for a bounded duration where appropriate.
- Fade affected visual assets if tracking remains unavailable.
- Recalculate placement when tracking recovers.

### 16.7 Invalid Gesture Sequence

- Ignore invalid events.
- Apply configured sequence timeouts.
- Reset incomplete transformation preparation when necessary.
- Preserve valid application state.

### 16.8 Application Termination

- Stop frame processing.
- Release camera resources.
- Close computer vision model resources.
- Release rendering resources where applicable.
- Close display windows.

Resource cleanup shall be performed even if an exception occurs.

## 17. Performance Architecture

### 17.1 Initial Processing Strategy

The initial application shall use a straightforward sequential frame-processing loop.

Computer vision and image processing shall primarily execute on the CPU.

This approach provides predictable behaviour and simplifies debugging.

### 17.2 Optimization Strategy

If performance is insufficient:

- Reduce computer vision input resolution.
- Preserve appropriate output resolution.
- Avoid unnecessary image copies.
- Cache reusable visual assets.
- Optimize alpha compositing regions.
- Limit particle counts.
- Optimize glow calculations.
- Reuse reliable landmark results for bounded intervals where appropriate.
- Adjust tracker execution frequency.
- Evaluate GPU-accelerated rendering.

### 17.3 Optional Concurrency

Subject to profiling results, future implementations may introduce:

- Dedicated camera capture thread.
- Asynchronous landmark detection.
- Separate inference and rendering stages.
- Bounded frame queues.
- Latest-frame processing.

Unbounded frame queues shall be avoided because they can increase latency and produce outdated visual effects.

Concurrent tracking results shall retain frame identifiers and timestamps to prevent inconsistent frame alignment.

### 17.4 Performance Metrics

The following metrics shall be measured:

- Webcam capture FPS.
- Application output FPS.
- Average frame processing time.
- Tracking inference time.
- Rendering time.
- Gesture response latency.
- CPU utilization.
- RAM utilization.
- GPU utilization where applicable.

The initial target is 24–30 FPS, subject to actual hardware benchmarking.

## 18. Privacy and Local Execution

- Camera frames shall be processed locally.
- Normal application operation shall not require external inference services.
- Webcam frames shall not be transmitted to remote servers.
- Video recording shall require explicit user initiation.
- Downloaded models and visual assets shall be stored locally.
- Required models and dependencies shall be installed before offline operation.

## 19. Testing Architecture

### 19.1 Unit Testing

Proposed unit tests:

- Distance calculations.
- Vector and angle calculations.
- Coordinate conversion.
- Landmark normalization.
- Smoothing algorithms.
- Gesture threshold validation.
- Gesture sequence validation.
- State transitions.
- Transformation progress calculation.
- Reveal mask generation.

### 19.2 Integration Testing

Proposed integration tests:

- Camera and tracking integration.
- Tracking and gesture recognition integration.
- Gesture recognition and state machine integration.
- State machine and rendering integration.
- Armour attachment during movement.
- Magical disc alignment.
- Progressive transformation rendering.
- Reverse transformation rendering.

### 19.3 Manual Testing

Manual webcam-based testing shall include:

- Different lighting conditions.
- Different user positions.
- Head movement.
- Shoulder movement.
- Changes in camera distance.
- Hand overlap.
- Hand-over-face occlusion.
- Invalid gesture sequences.
- Paused transformations.
- Tracking loss.
- Repeated transformation cycles.

### 19.4 Test Independence

Where practical, gesture recognition and state management shall be tested using synthetic landmark coordinates rather than requiring a live webcam.

This allows deterministic automated testing of critical application logic.

## 20. Deployment Architecture

### 20.1 Development Environment

- Operating system: Windows 11, 64-bit.
- Python: 3.13.7.
- IDE: Visual Studio Code.
- Environment isolation: Python venv.
- Version control: Git.
- Repository hosting: GitHub.

### 20.2 Development Hardware

| Component | Specification |
|---|---|
| CPU | Intel Core i5-1135G7 |
| Physical cores | 4 |
| Logical processors | 8 |
| RAM | Approximately 19.8 GB reported |
| GPU | Intel Iris Xe integrated graphics |
| Webcam | Integrated Camera |

### 20.3 Verified Dependency Versions

| Dependency | Version |
|---|---|
| OpenCV Contrib Python | 5.1.0.95 |
| MediaPipe | 1.4.0 |
| NumPy | 2.5.5 |
| Pillow | 13.0.0 |
| Pytest | 9.2.0 |

Dependency installation, package imports, MediaPipe Tasks API import and dependency consistency have been verified.

Actual webcam capture, model inference and rendering performance remain to be tested.

### 20.4 Model Management

Pretrained computer vision model files shall be stored in models/.

Model binaries shall be excluded from Git.

Setup documentation and download scripts shall be provided during computer vision implementation.

### 20.5 Dependency Management

Exact Python dependency versions shall be recorded in requirements.txt.

The development environment shall remain isolated using .venv.

## 21. Architectural Decisions

| Decision | Rationale |
|---|---|
| Local execution | Reduces network dependency and preserves webcam privacy. |
| Python | Enables rapid computer vision and image-processing development. |
| MediaPipe Tasks | Provides pretrained landmark detection capabilities. |
| OpenCV | Supports camera capture and initial rendering operations. |
| Modular architecture | Improves maintainability, testing and extensibility. |
| Centralized state machine | Prevents inconsistent gesture-driven application behaviour. |
| Shared data structures | Defines predictable module interfaces. |
| Sequential processing initially | Simplifies implementation and debugging. |
| Body-relative transformation | Keeps revealed armour attached to the user. |
| Continuous landmark tracking | Maintains armour alignment throughout the experience. |
| 2D/2.5D rendering initially | Reduces computational complexity. |
| Optional GPU acceleration | Allows future performance and visual improvements. |
| Time-based animation | Maintains consistent animation speed across frame rates. |
| Pinned dependencies | Improves environment reproducibility. |

## 22. Technical Risks and Limitations

- Simultaneous hand, face and pose inference may reduce frame rate.
- Facial landmark tracking may become unreliable during severe occlusion.
- Extreme head rotation may require actual 3D character models.
- Accurate hand-over-armour occlusion may require segmentation.
- Landmark noise may introduce visual jitter.
- Incorrect gesture thresholds may cause false activation.
- Maintaining alignment between separate armour components may be challenging.
- CPU-based rendering may limit particle and glow complexity.
- Integrated GPU capabilities require practical benchmarking.
- Actual performance cannot be guaranteed before implementation.

Mitigation strategies include:

- Incremental implementation.
- Landmark smoothing.
- Confidence validation.
- Gesture debouncing.
- State-machine restrictions.
- Body-relative coordinate calculations.
- Configurable rendering complexity.
- Performance profiling.
- Optional advanced rendering techniques.

## 23. Future Architectural Extensions

Possible future extensions include:

- GPU-accelerated visual effects.
- Fully rendered 3D Doctor Doom mask and armour.
- Depth-aware rendering.
- Advanced foreground segmentation.
- Realistic metallic shaders.
- Dynamic green lighting.
- Audio effects.
- Video recording.
- Virtual camera output.
- Configurable character transformations.
- Additional gesture-controlled magical effects.

These extensions are outside the initial minimum viable product unless required to achieve acceptable visual quality.

## 24. Document Information

- Project: Rise of Doom
- Document: Software Architecture Document
- Version: 1.0
- Author: Jeevana Srinivasan
- Date: 15 December 2026
- Development Phase: Phase 1 — Project Initialization
- Status: Initial proposed architecture

The architecture represents the planned system design. Module interfaces, algorithms, rendering techniques and performance strategies shall be refined during incremental implementation.