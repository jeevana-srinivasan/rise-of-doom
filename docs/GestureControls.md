# Rise of Doom — Gesture Control Specification

## 1. Introduction

This document defines the hand and body gestures used to control the Rise of Doom augmented reality application.

Gestures are recognized using hand landmarks, facial landmarks, upper-body pose landmarks, geometric calculations and movement history.

All magical effects use Doctor Strange-inspired circular disc geometry with a mystic green colour palette.

## 2. Gesture Recognition Architecture

The gesture recognition system consists of the following stages:

1. Capture webcam frame.
2. Detect hand, face and body landmarks.
3. Extract relevant landmark coordinates.
4. Normalize coordinates according to body dimensions.
5. Calculate distances, angles and movement directions.
6. Identify candidate gestures.
7. Validate gesture confidence and duration.
8. Validate gesture against the current application state.
9. Generate gesture event.
10. Execute corresponding visual effect or state transition.

## 3. Application States

| State | Description |
|---|---|
| NORMAL | Original webcam appearance without magical effects. |
| MAGIC_MODE | Mystic green magical discs are available. |
| TRANSFORMATION_READY | Transformation initiation gesture has been detected. |
| TRANSFORMING | Doctor Doom armour is progressively revealed. |
| DOOM_MODE | Complete Doctor Doom upper-body appearance. |
| REVERTING | Armour and magical effects are progressively dissolved. |

## 4. Gesture Summary

| ID | Gesture | Associated Action |
|---|---|---|
| G-01 | Open both palms | Summon mystic green magical discs. |
| G-02 | Rotate wrists | Rotate and tilt magical discs. |
| G-03 | Move hands apart | Expand magical discs. |
| G-04 | Bring hands together near forehead | Prepare transformation. |
| G-05 | Separate hands near forehead | Activate transformation sequence. |
| G-06 | Move hands from forehead to chest | Progressively reveal Doom armour. |
| G-07 | Pause downward hand movement | Pause transformation progression. |
| G-08 | Resume downward movement | Continue transformation progression. |
| G-09 | Spread arms at chest level | Complete Doctor Doom transformation. |
| G-10 | Open palms in Doom mode | Summon mystic green magical discs while retaining armour. |
| G-11 | Cross arms and hold | Reverse transformation and restore normal appearance. |

## 5. Detailed Gesture Specifications

### G-01 — Summon Mystic Green Magical Discs

**Description:** The user opens both palms towards the camera.

**Valid State:** NORMAL, MAGIC_MODE

**Required Landmarks:**
- Wrist.
- Finger joints.
- Fingertips.
- Palm reference points.

**Recognition Conditions:**
- Both hands are detected.
- Fingers are sufficiently extended.
- Palms are oriented approximately towards the camera.
- Gesture remains stable for a configurable minimum duration.

**Action:**
- Summon Doctor Strange-style mystic green magical discs.
- Anchor each disc to its corresponding palm.
- Activate rotating runes, green glow and particle effects.

**State Transition:** NORMAL → MAGIC_MODE

If already in MAGIC_MODE, the gesture activates or maintains disc visibility without changing the application state.

**Requirements:** FR-16, FR-26 to FR-30, FR-33 to FR-35.

### G-02 — Rotate and Tilt Magical Discs

**Description:** The user rotates or tilts their wrists.

**Valid State:** MAGIC_MODE, DOOM_MODE

**Required Landmarks:**
- Wrist.
- Index finger base.
- Middle finger base.
- Little finger base.

**Recognition Conditions:**
- Corresponding hand is detected.
- Magical disc is active.
- Change in palm orientation is detected.

**Action:**
- Rotate disc according to wrist rotation.
- Tilt disc according to estimated palm orientation.
- Maintain disc alignment with the palm.
- Apply smoothing to minimize visual jitter.

**State Transition:** None.

**Requirements:** FR-09, FR-17, FR-31, FR-55.

### G-03 — Expand Magical Discs

**Description:** The user moves both hands apart.

**Valid State:** MAGIC_MODE, DOOM_MODE

**Required Landmarks:**
- Left palm centre.
- Right palm centre.
- Shoulder landmarks.

**Recognition Conditions:**
- Both hands are detected.
- Magical discs are active.
- Distance between palm centres increases.
- Movement does not satisfy a higher-priority transformation gesture.

**Action:**
- Increase magical disc size.
- Increase magical energy intensity where appropriate.
- Maintain disc alignment with both palms.

Disc expansion shall be bounded by configurable minimum and maximum scale values.

**State Transition:** None.

**Requirements:** FR-18, FR-32, FR-55.

### G-04 — Prepare Transformation

**Description:** The user brings both hands together near the forehead.

**Valid State:** MAGIC_MODE

**Required Landmarks:**
- Left palm centre.
- Right palm centre.
- Forehead reference point.
- Facial dimensions.

**Recognition Conditions:**
- Both hands are detected.
- Forehead position is available.
- Both hands are positioned within the forehead region.
- Distance between palm centres falls below a configurable threshold.
- Gesture remains stable for a minimum duration.

**Action:**
- Intensify mystic green magical energy.
- Prepare transformation sequence.
- Temporarily prioritize transformation gestures over ordinary disc manipulation.

**State Transition:** MAGIC_MODE → TRANSFORMATION_READY

**Requirements:** FR-19, FR-25, FR-36.

### G-05 — Activate Transformation Sequence

**Description:** After bringing both hands together near the forehead, the user separates them.

**Valid State:** TRANSFORMATION_READY

**Required Landmarks:**
- Left palm centre.
- Right palm centre.
- Forehead reference point.

**Recognition Conditions:**
- G-04 has already been recognized.
- Both hands remain near forehead level.
- Distance between palm centres increases beyond the configured separation threshold.
- Movement occurs within the permitted gesture sequence duration.

**Action:**
- Generate mystic green energy burst.
- Arm the progressive transformation engine.
- Initialize transformation progress to 0%.
- Await downward hand movement.

**State Transition:** Remain in TRANSFORMATION_READY until downward movement begins.

**Requirements:** FR-20, FR-25, FR-37 to FR-39.

### G-06 — Progressive Doctor Doom Transformation

**Description:** The user moves both hands downward from forehead level towards chest level.

**Valid State:** TRANSFORMATION_READY, TRANSFORMING

**Precondition:** The hand separation gesture G-05 has been successfully recognized.

**Required Landmarks:**
- Left palm centre.
- Right palm centre.
- Forehead reference point.
- Left shoulder.
- Right shoulder.
- Estimated chest reference point.

**Recognition Conditions:**
- Both hands are detected.
- Transformation initiation sequence is complete.
- Average vertical position of both hands moves downward.
- Hand movement remains within the defined transformation region.

**Action:**
- Calculate normalized transformation progress.
- Progressively reveal green hood.
- Progressively reveal metallic face mask.
- Progressively reveal shoulder armour.
- Progressively reveal green cloak and chest armour.
- Generate mystic green energy along the reveal boundary.
- Maintain alignment of visual assets with facial and body landmarks.

**State Transition:** TRANSFORMATION_READY → TRANSFORMING

Subsequent downward movement maintains the TRANSFORMING state.

**Proposed Transformation Progress Calculation:**

Let:

- y_hand = average vertical coordinate of both palm centres.
- y_forehead = vertical coordinate of forehead reference point.
- y_chest = estimated vertical coordinate of chest reference point.

Raw progress:

p = (y_hand − y_forehead) / (y_chest − y_forehead)

Bounded progress:

p = clamp(p, 0, 1)

Transformation percentage:

Progress = p × 100

The implementation shall prevent unintended backward progression and validate landmark availability before calculating progress.

**Requirements:** FR-21, FR-40 to FR-49, FR-51.

### G-07 — Pause Transformation

**Description:** The user stops moving both hands downward during transformation.

**Valid State:** TRANSFORMING

**Recognition Conditions:**
- Transformation is currently active.
- Downward movement falls below a configurable movement threshold.
- No transformation completion gesture has been recognized.

**Action:**
- Maintain current transformation progress.
- Preserve already revealed armour.
- Continue updating armour alignment according to head and body movements.
- Maintain appropriate magical effects.

**State Transition:** None.

**Requirements:** FR-45, FR-46, FR-48.

### G-08 — Resume Transformation

**Description:** The user resumes moving both hands downward.

**Valid State:** TRANSFORMING

**Recognition Conditions:**
- Transformation was previously paused.
- Both hands are detected.
- Downward hand movement resumes.

**Action:**
- Continue progressive armour reveal.
- Update transformation progress.
- Restore active transformation energy effects.

**State Transition:** None.

**Requirements:** FR-45, FR-47.

### G-09 — Complete Doctor Doom Transformation

**Description:** The user reaches chest level and spreads both arms apart.

**Valid State:** TRANSFORMING

**Required Landmarks:**
- Both wrists.
- Both palm centres.
- Both elbows.
- Both shoulders.
- Estimated chest reference point.

**Recognition Conditions:**
- Both hands have reached the chest region.
- Transformation progress is sufficiently close to completion.
- Distance between both hands increases.
- Arms extend outward relative to shoulder width.

**Action:**
- Set transformation progress to 100%.
- Reveal any remaining armour.
- Generate final mystic green energy burst.
- Maintain complete Doctor Doom appearance.

**State Transition:** TRANSFORMING → DOOM_MODE

**Requirements:** FR-22, FR-50, FR-52, FR-53.

### G-10 — Summon Doom Magical Discs

**Description:** The user opens both palms after completing Doctor Doom transformation.

**Valid State:** DOOM_MODE

**Recognition Conditions:**
- Complete Doctor Doom transformation is active.
- Both hands are detected.
- Fingers are sufficiently extended.
- Palms are oriented approximately towards the camera.

**Action:**
- Summon Doctor Strange-style mystic green magical discs.
- Preserve complete Doctor Doom armour.
- Enable disc rotation, tilting and expansion.
- Optionally increase glow, particle intensity and emerald energy tones.

**State Transition:** None.

**Requirements:** FR-54 to FR-56.

### G-11 — Reverse Doctor Doom Transformation

**Description:** The user crosses both arms in an X formation across the chest and holds the gesture.

**Valid State:** DOOM_MODE

**Required Landmarks:**
- Left wrist.
- Right wrist.
- Left elbow.
- Right elbow.
- Left shoulder.
- Right shoulder.

**Recognition Conditions:**
- Both arms are detected through pose tracking.
- Arms cross over the chest region.
- Wrist and elbow positions indicate an X-shaped formation.
- Gesture remains stable for a configurable minimum duration.

**Action:**
- Deactivate magical discs.
- Initiate mystic green dissolution effects.
- Progressively dissolve metallic armour.
- Dissolve green cloak and hood.
- Dissolve metallic face mask.
- Restore original webcam appearance.
- Reset transformation progress.
- Clear gesture history and active visual effects.

**State Transitions:**

DOOM_MODE → REVERTING → NORMAL

The transition from REVERTING to NORMAL occurs after the dissolution animation completes.

**Requirements:** FR-23, FR-24, FR-57 to FR-63.

## 6. Complete Gesture Sequence

1. Begin with normal webcam appearance.
2. Open both palms.
3. Mystic green magical discs appear.
4. Rotate wrists to manipulate disc orientation.
5. Move hands apart to expand magical energy.
6. Raise both hands towards the forehead.
7. Bring both hands together.
8. Separate both hands near the forehead.
9. Move both hands downward towards the chest.
10. Progressively transform into Doctor Doom.
11. Spread both arms at chest level.
12. Complete Doctor Doom transformation.
13. Open palms to summon mystic green magical discs.
14. Manipulate magical energy.
15. Cross both arms over the chest.
16. Hold the crossed-arm gesture.
17. Doctor Doom appearance dissolves.
18. Return to normal webcam appearance.

The complete sequence can be repeated without restarting the application.

## 7. Gesture Recognition Techniques

### 7.1 Distance Calculation

Euclidean distance shall be used to measure separation between landmark positions.

For two-dimensional coordinates:

d = √((x₂ − x₁)² + (y₂ − y₁)²)

Applications:
- Distance between both palms.
- Distance between palms and forehead.
- Distance between wrists.
- Shoulder width estimation.
- Arm spreading detection.

### 7.2 Vector and Angle Calculations

Vectors constructed from landmark coordinates shall be used to estimate:

- Finger extension.
- Palm orientation.
- Wrist rotation.
- Forearm orientation.
- Arm crossing.

### 7.3 Landmark Normalization

Gesture thresholds shall be normalized using appropriate facial or upper-body dimensions rather than relying exclusively on fixed pixel distances.

This allows gesture recognition to remain more consistent when the user moves closer to or farther away from the camera.

### 7.4 Temporal Gesture Recognition

Previous landmark positions and gesture events shall be maintained to recognize movements over time.

Applications:
- Hands moving together.
- Hands separating.
- Downward transformation movement.
- Wrist rotation.
- Sustained crossed-arm gesture.

### 7.5 Landmark Smoothing

Landmark smoothing shall reduce fluctuations caused by noisy detection results.

This is necessary for:
- Stable magical disc placement.
- Smooth disc rotation.
- Accurate armour alignment.
- Smooth transformation progression.

## 8. Gesture Reliability

### 8.1 Confidence Thresholds

Gestures shall only be accepted when the required landmarks are sufficiently reliable.

### 8.2 Debouncing

A candidate gesture must remain valid for a minimum configurable duration before generating a discrete activation event.

Continuous controls, such as disc rotation, shall be updated smoothly instead of requiring a new activation event for every frame.

### 8.3 Cooldown Periods

Discrete activation events may use configurable cooldown periods to prevent repeated unintended activation.

### 8.4 Gesture Priority

When multiple gestures are detected simultaneously, gesture priority shall depend on the current application state.

Proposed priority:

1. Reverse transformation gesture.
2. Transformation completion gesture.
3. Progressive transformation movement.
4. Transformation initiation sequence.
5. Magical disc activation.
6. Ordinary disc manipulation.

Only gestures valid in the current application state shall be considered.

### 8.5 Invalid Gesture Sequences

The application shall ignore invalid or out-of-order gestures.

Examples:
- Moving hands downward without transformation initiation.
- Spreading arms before reaching the required transformation progress.
- Attempting transformation initiation while already in Doom mode.

### 8.6 Tracking Loss

If required landmarks become temporarily unavailable:

- Transformation progression shall pause.
- Invalid gesture events shall not be generated.
- Visual effects may temporarily fade or retain their last reliable position.
- Tracking shall resume when reliable landmarks become available.
- Prolonged tracking loss shall trigger an appropriate recovery mechanism.

## 9. Configurable Gesture Parameters

The following values shall be configurable:

| Parameter | Purpose |
|---|---|
| Hand detection confidence | Minimum reliability of hand detection. |
| Face detection confidence | Minimum reliability of face detection. |
| Pose detection confidence | Minimum reliability of body detection. |
| Palm activation duration | Prevent accidental magical disc activation. |
| Forehead region threshold | Define the valid transformation initiation region. |
| Hand proximity threshold | Detect hands coming together. |
| Hand separation threshold | Detect hands separating. |
| Gesture sequence timeout | Limit incomplete transformation initiation sequences. |
| Downward movement threshold | Distinguish intentional movement from tracking noise. |
| Chest region threshold | Identify transformation completion region. |
| Minimum transformation progress | Validate completion gesture. |
| Arm spread threshold | Detect outward arm extension. |
| Cross-arm hold duration | Prevent accidental reverse transformation. |
| Gesture cooldown | Prevent repeated activation. |
| Tracking loss timeout | Determine when recovery is required. |
| Landmark smoothing factor | Control tracking stability and responsiveness. |
| Minimum disc scale | Limit disc contraction. |
| Maximum disc scale | Limit disc expansion. |

Exact numerical thresholds shall be determined experimentally during gesture recognition implementation and testing.

## 10. Gesture Acceptance Criteria

- All predefined gestures are recognized under suitable lighting conditions.
- Magical discs appear only after valid activation.
- Disc manipulation responds smoothly to hand movement.
- Transformation requires the correct sequential gestures.
- Transformation progression follows downward hand movement.
- Pausing hand movement preserves transformation progress.
- Temporary tracking loss does not cause unintended state changes.
- Doctor Doom transformation completes only after a valid completion gesture.
- Crossed arms reliably initiate reverse transformation.
- Invalid gestures do not cause unintended transformations.
- Multiple transformation cycles can be performed without restarting the application.

## 11. Document Information

- Project: Rise of Doom
- Document: Gesture Control Specification
- Version: 1.0
- Author: Jeevana Srinivasan
- Date: 15 December 2026
- Development Phase: Phase 1 — Project Initialization
- Status: Initial gesture specification

Gesture recognition algorithms, thresholds and reliability parameters are subject to experimental validation during implementation.