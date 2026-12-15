# Rise of Doom — Visual Design Specification

## 1. Introduction

This document defines the visual appearance, artistic direction, rendering behaviour, asset requirements and transformation effects of the Rise of Doom augmented reality application.

The project combines Doctor Strange-inspired mystical geometry with Doctor Doom-inspired character transformation.

All visual effects shall be rendered over the user's real-time webcam feed.

## 2. Core Visual Design Principles

- Maintain a consistent mystic green magical theme.
- Use Doctor Strange-inspired circular magical disc geometry.
- Create a recognizable Doctor Doom upper-body appearance.
- Attach visual assets dynamically to the user's tracked body.
- Maintain visual alignment throughout head and body movements.
- Ensure transformation progression responds directly to hand movement.
- Preserve the original camera environment.
- Create smooth, cinematic and responsive visual transitions.
- Balance visual realism with real-time rendering performance.

## 3. Colour Palette

| Colour | Hex Code | Application |
|---|---|---|
| Mystic Green | #00FF88 | Primary magical energy |
| Emerald Green | #00B85C | Magical glow and energy trails |
| Luminous Mint | #B8FFDA | Rune highlights and bright sparks |
| Deep Forest Green | #123D2A | Doctor Doom hood and cloak |
| Metallic Silver | #B8C2CC | Mask and metallic armour |
| Dark Gunmetal | #424B54 | Armour shadows and mechanical details |
| Dark Charcoal | #18211E | Mask recesses and shadowed regions |

The colour palette represents initial design values and may be refined during implementation.

Orange magical effects shall not be used.

## 4. Visual Experience

### 4.1 Normal Mode

- Display the original webcam feed.
- Preserve the user's natural appearance.
- Preserve the original background.
- Do not display magical discs or armour.
- Do not display landmark markers during normal operation.
- Provide optional debugging overlays for development.

### 4.2 Magic Mode

- Summon mystic green magical discs around both palms.
- Display intricate circular mystical symbols.
- Animate multiple independently rotating disc layers.
- Add green glow, sparks and energy particles.
- Maintain continuous alignment with both hands.
- Respond to wrist movement and changes in hand separation.

### 4.3 Transformation Preparation

- Intensify magical energy when both hands meet near the forehead.
- Display mystical energy between the hands.
- Generate a green energy burst when hands separate.
- Establish a visible transformation boundary near the head.

### 4.4 Progressive Transformation

- Reveal Doctor Doom's appearance progressively from head to chest.
- Control transformation progress through downward hand movement.
- Display green energy along the active transformation boundary.
- Preserve the user's original appearance in unrevealed regions.
- Maintain alignment of all revealed armour during movement.

### 4.5 Doctor Doom Mode

- Display the complete metallic mask, green hood, cloak and upper-body armour.
- Continuously track the user's head and upper body.
- Summon mystic green magical discs when palms open.
- Support rotation, tilting and expansion of magical discs.
- Optionally increase magical glow and particle intensity.

### 4.6 Reverse Transformation

- Recognize sustained crossed-arm gesture.
- Surround armour with mystic green energy.
- Dissolve magical discs.
- Progressively dissolve armour, cloak, mask and hood.
- Restore the original webcam appearance.
- Remove residual magical effects.

## 5. Magical Disc Design

### 5.1 Visual Geometry

The magical discs shall be inspired by Doctor Strange's circular magical shields.

Each disc shall contain:

- Multiple concentric circles.
- Intricate mystical runes.
- Geometric symbols.
- Rotating polygonal patterns.
- Thin luminous outlines.
- Circular energy boundaries.
- Green sparks and particles.
- Inner and outer glow.
- Transparent regions through which the camera feed remains visible.

### 5.2 Disc Layers

Each magical disc shall consist of independently renderable visual layers.

| Layer | Description |
|---|---|
| L1 — Ambient Glow | Soft green illumination surrounding the disc. |
| L2 — Outer Boundary | Bright circular energy outline. |
| L3 — Outer Rune Ring | Circular arrangement of mystical symbols. |
| L4 — Geometric Layer | Rotating polygons and geometric patterns. |
| L5 — Inner Rune Ring | Smaller mystical symbols and circles. |
| L6 — Central Symbol | Central magical energy structure. |
| L7 — Particle Layer | Animated sparks and energy trails. |

Independent layers allow different rotation speeds, orientations, opacity values and animation behaviours.

### 5.3 Disc Attachment

- Each disc shall be associated with its corresponding tracked hand.
- Disc position shall be calculated using palm landmarks.
- Disc size shall adapt to apparent hand dimensions.
- Disc orientation shall respond to estimated palm orientation.
- Disc placement shall update continuously across webcam frames.
- Disc movement shall be smoothed to reduce jitter.

The discs shall move with the user's hands rather than remain at fixed screen coordinates.

### 5.4 Disc Animation

- Rune layers may rotate clockwise and counterclockwise.
- Different layers may use different rotation speeds.
- Wrist rotation shall influence overall disc orientation.
- Palm orientation shall influence apparent disc tilt.
- Moving both hands apart shall increase disc size within configured limits.
- Magical glow and particle intensity may respond to gesture activity.
- Appearance and disappearance shall use smooth animated transitions.

### 5.5 Pre-Transformation and Post-Transformation Appearance

Both modes shall use:

- Doctor Strange-inspired disc geometry.
- Mystic green magical energy.
- Circular runes.
- Layered rotating patterns.
- Hand-controlled movement and orientation.

Post-transformation discs may optionally include:

- Deeper emerald tones.
- Stronger glow.
- Increased particle density.
- More intense energy trails.

The underlying visual design shall remain consistent.

## 6. Doctor Doom Character Design

### 6.1 Transformation Coverage

The transformation shall cover:

- Head.
- Face.
- Neck region where necessary.
- Shoulders.
- Upper torso.
- Chest.

The user's lower body shall remain unchanged.

Hands and arms shall remain available for gesture recognition and magical disc manipulation.

### 6.2 Metallic Face Mask

The face mask shall contain:

- Metallic silver surface.
- Distinct Doctor Doom-inspired facial geometry.
- Eye openings.
- Angular metallic cheek regions.
- Defined nose structure.
- Mechanical mouth details.
- Metallic highlights and shadows.
- Dark recessed regions.

The mask shall be aligned dynamically with facial landmarks.

Where feasible, the user's actual eyes shall remain visible through the mask openings.

### 6.3 Green Hood

The hood shall contain:

- Dark emerald or forest green fabric.
- A shape surrounding the user's head.
- Fabric folds and shaded regions.
- Appropriate face opening.
- Natural-looking integration with the metallic mask.
- Connection to the shoulder and cloak regions.

The hood shall follow the user's head movement and orientation.

### 6.4 Shoulder Armour

The shoulder armour shall contain:

- Metallic shoulder plates.
- Angular protective structures.
- Metallic surface details.
- Highlights and shadows.

Left and right shoulder armour shall be aligned with their corresponding tracked shoulder regions.

### 6.5 Chest Armour

The chest armour shall contain:

- Metallic chest plates.
- Mechanical detailing.
- Segmented armour structures.
- Metallic highlights.
- Shaded recesses.
- Appropriate integration with shoulder armour and cloak.

Chest armour shall be aligned with the user's tracked upper torso.

### 6.6 Green Cloak

The cloak shall contain:

- Dark green fabric.
- Shoulder draping.
- Fabric folds.
- Appropriate integration with the hood.
- Visible upper-body cloak regions.

The cloak shall follow the user's shoulder position and upper-body movement.

## 7. Dynamic Armour Attachment

### 7.1 Fundamental Requirement

The Doctor Doom mask, hood, shoulder armour, chest armour and cloak shall behave as wearable augmented reality assets attached to the user's actual head and body.

The visual assets shall not be displayed as static images at fixed screen positions.

All armour components shall be updated continuously according to tracked landmarks.

### 7.2 Facial Landmark Attachment

Facial landmarks shall provide reference points for:

- Head position.
- Facial dimensions.
- Eye positions.
- Forehead position.
- Nose position.
- Chin position.
- Head rotation.
- Head tilt.
- Estimated facial orientation.

These reference points shall control mask and hood placement.

### 7.3 Body Landmark Attachment

Upper-body landmarks shall provide reference points for:

- Left shoulder.
- Right shoulder.
- Shoulder midpoint.
- Neck region estimation.
- Shoulder width.
- Upper-body orientation.
- Estimated chest position.
- Torso dimensions.

These reference points shall control the shoulder armour, chest armour and cloak.

### 7.4 Dynamic Asset Transformation

Each visual asset shall support:

- Translation based on tracked position.
- Scaling based on apparent body dimensions.
- Rotation based on head or body tilt.
- Perspective adjustment based on estimated orientation.
- Alpha blending with the original camera frame.

These transformations shall be recalculated during normal frame processing.

### 7.5 Expected Movement Behaviour

| User Movement | Expected Visual Behaviour |
|---|---|
| Move head left or right | Mask and hood follow the head. |
| Tilt head | Mask and hood rotate accordingly. |
| Turn face | Facial assets adjust to estimated orientation. |
| Move closer to camera | Visual assets increase in size. |
| Move away from camera | Visual assets decrease in size. |
| Tilt shoulders | Shoulder armour and cloak adjust. |
| Move upper body sideways | Upper-body armour follows the user. |
| Pause during transformation | Revealed armour remains attached to the user. |
| Move after full transformation | All armour components continue following the user. |
| Move hands in front of face | Hands appear in front of armour where occlusion handling permits. |

### 7.6 Continuous Tracking

Armour tracking shall remain active:

- Before transformation.
- During partial transformation.
- During paused transformation.
- After transformation completion.
- During reverse transformation.

Transformation completion shall not terminate landmark tracking.

The complete Doctor Doom appearance shall remain attached to the user's movements until reverse transformation is completed.

## 8. Progressive Transformation Design

### 8.1 Transformation Direction

The transformation shall progress from the forehead towards the chest.

The reveal shall follow the user's downward hand movement rather than a predetermined animation duration.

### 8.2 Transformation Progress

Transformation progress shall be represented by a normalized value between 0 and 1.

| Progress | Approximate Appearance |
|---|---|
| 0% | Original appearance with transformation energy. |
| 25% | Initial hood and upper mask reveal. |
| 50% | Face mask and hood substantially revealed. |
| 75% | Shoulder armour and cloak substantially revealed. |
| 100% | Complete Doctor Doom upper-body appearance. |

These percentages represent illustrative visual stages rather than rigid asset boundaries.

### 8.3 Progressive Reveal Mask

A dynamic reveal mask shall determine which armour pixels are visible.

The reveal mask shall:

- Progress according to hand position.
- Reveal armour from top to bottom.
- Preserve original camera pixels in unrevealed regions.
- Maintain a smooth transformation boundary.
- Remain consistent with tracked head and body positions.
- Move with the user rather than remain fixed in camera coordinates.
- Preserve previously revealed regions when downward movement stops.

### 8.4 Transformation Boundary Effects

The active transformation boundary may contain:

- Bright mystic green energy.
- Animated glowing edges.
- Green sparks.
- Moving particles.
- Energy trails.
- Metallic materialization effects.
- Localized green illumination.

### 8.5 Transformation Pause and Resume

If the user stops moving their hands downward:

- Transformation progress shall remain unchanged.
- Revealed armour shall remain visible.
- Unrevealed regions shall retain the original camera appearance.
- Armour tracking shall continue.
- Ambient magical animations may continue.

When downward hand movement resumes, armour reveal shall continue from the maintained progress value.

### 8.6 Transformation Completion

When the user reaches chest level and spreads both arms:

- Transformation progress shall reach 100%.
- Remaining armour shall become visible.
- A final mystic green energy burst shall be displayed.
- The application shall enter Doctor Doom mode.
- All armour assets shall continue following the user's movements.

## 9. Reverse Transformation Design

Reverse transformation shall be initiated by the sustained crossed-arm gesture.

The proposed visual sequence is:

1. Detect valid crossed-arm gesture.
2. Intensify mystic green energy around the body.
3. Dissolve active magical discs.
4. Begin progressive armour dissolution.
5. Reveal the original chest and shoulder regions.
6. Dissolve cloak and hood.
7. Dissolve metallic mask.
8. Fade remaining sparks and energy.
9. Restore the original camera feed.

Armour shall remain aligned with the user while dissolution is in progress.

The exact dissolution direction and animation duration shall be refined during implementation.

## 10. Rendering and Compositing

### 10.1 Frame Rendering Pipeline

For each webcam frame:

1. Capture original video frame.
2. Detect hand, face and body landmarks.
3. Process and smooth landmark positions.
4. Recognize gestures.
5. Update application state.
6. Calculate transformation progress.
7. Update armour position, scale and orientation.
8. Apply the progressive reveal or dissolution mask.
9. Composite armour onto the camera frame.
10. Apply foreground occlusion masks where available.
11. Calculate magical disc positions and orientations.
12. Render magical discs.
13. Render glow, sparks and energy effects.
14. Render optional debugging information.
15. Display final augmented reality frame.

### 10.2 Proposed Rendering Order

| Order | Layer |
|---|---|
| 1 | Original webcam frame |
| 2 | Localized background magical glow |
| 3 | Tracked cloak and hood regions |
| 4 | Tracked chest and shoulder armour |
| 5 | Tracked metallic face mask |
| 6 | Transformation boundary effects |
| 7 | Foreground hand and arm occlusion masks |
| 8 | Palm-anchored magical discs |
| 9 | Foreground sparks and energy particles |
| 10 | Optional debugging overlays |

The rendering order is conceptual. Individual assets may require different occlusion masks or rendering order to achieve natural visual layering.

### 10.3 Alpha Blending

Transparent visual assets shall be composited with the original webcam frame using alpha blending.

Output pixel:

C_output = α × C_overlay + (1 − α) × C_background

Where:

- C_overlay represents the visual asset pixel.
- C_background represents the original camera pixel or previously composited pixel.
- α represents overlay opacity between 0 and 1.

### 10.4 Occlusion Handling

Where technically feasible:

- Hands moving in front of the face shall appear above the mask.
- Arms moving in front of the chest shall appear above the chest armour.
- Magical discs shall appear appropriately positioned relative to palms.
- Overlapping armour components shall maintain a natural rendering order.

Accurate occlusion handling may require additional hand or body segmentation techniques.

## 11. Particle and Glow Effects

### 11.1 Particle Properties

Each particle may contain:

- Position.
- Velocity.
- Direction.
- Colour.
- Size.
- Opacity.
- Lifetime.
- Acceleration.

### 11.2 Particle Sources

Particles may originate from:

- Magical disc boundaries.
- Palm centres.
- Transformation boundary.
- Armour materialization regions.
- Armour dissolution regions.

### 11.3 Glow Effects

Glow effects shall provide:

- Bright magical energy centres.
- Soft outer illumination.
- Green energy halos.
- Glowing transformation boundaries.
- Optional localized green lighting on the user's face and body.

### 11.4 Performance Constraints

Particle counts, glow intensity and rendering resolution shall be configurable to maintain acceptable real-time performance.

## 12. Asset Organization

Proposed asset directory:

    assets/
    ├── magic_discs/
    │   ├── outer_ring.png
    │   ├── outer_runes.png
    │   ├── geometric_layer.png
    │   ├── inner_runes.png
    │   └── central_symbol.png
    ├── doom/
    │   ├── mask/
    │   ├── hood/
    │   ├── shoulder_armour/
    │   ├── chest_armour/
    │   └── cloak/
    ├── textures/
    │   ├── metallic/
    │   └── fabric/
    ├── particles/
    └── sounds/

The file names and subdirectories represent planned assets. Actual asset creation will take place during the corresponding implementation phases.

### 12.1 Asset Requirements

Visual assets should:

- Support transparency where required.
- Have sufficient resolution for webcam rendering.
- Support scaling and rotation.
- Contain clearly defined visual boundaries.
- Be organized into reusable layers.
- Avoid unnecessary file sizes.
- Maintain consistent colour and artistic direction.

### 12.2 Asset Usage Rights

The project shall prioritize original or appropriately licensed visual and audio assets.

Asset usage rights and attribution requirements shall be verified before public distribution.

## 13. Proposed Implementation Strategy

### Stage 1 — Initial 2D Rendering

- Create transparent magical disc assets.
- Implement animated 2D overlays.
- Attach discs to palm landmarks.
- Attach armour assets to face and body landmarks.
- Implement scaling, translation and rotation.
- Implement progressive reveal masking.

### Stage 2 — Enhanced 2.5D Rendering

- Implement perspective transformations.
- Improve head orientation estimation.
- Improve armour alignment during movement.
- Add layered depth effects.
- Improve foreground occlusion.
- Introduce dynamic glow and particle effects.

### Stage 3 — Optional Advanced 3D Rendering

Subject to hardware feasibility:

- Introduce 3D mask and armour models.
- Implement head pose-based 3D model orientation.
- Implement depth-aware rendering.
- Implement metallic lighting and reflections.
- Implement GPU-accelerated shaders.
- Improve realism during large head and body rotations.

The transition to advanced rendering shall depend on measured performance and visual quality.

## 14. Visual Acceptance Criteria

The visual implementation will be considered successful when:

- The initial webcam appearance remains unmodified.
- Magical discs resemble Doctor Strange-inspired mystical geometry.
- All magical effects use mystic green.
- Magical discs follow the user's palms.
- Disc rotation, tilting and expansion appear responsive.
- Doctor Doom's metallic mask aligns with the user's face.
- The green hood follows head movement.
- Shoulder armour and cloak follow shoulder movement.
- Chest armour follows upper-body movement.
- Armour scales when the user changes distance from the camera.
- Transformation progresses visibly from head to chest.
- Revealed armour remains attached during paused transformation.
- Completed armour continues following the user's movements.
- Original appearance remains visible in unrevealed regions.
- Transformation completion produces a coherent Doctor Doom appearance.
- Magical discs remain available after transformation.
- Reverse transformation restores the original camera appearance.
- Visual transitions remain smooth and responsive.
- Visual effects maintain acceptable real-time performance.

## 15. Technical Limitations

- Initial 2D and 2.5D rendering may not accurately reproduce extreme head rotation.
- Accurate hand-over-face and arm-over-body occlusion may require additional segmentation.
- Complex fabric simulation is outside the initial project scope.
- Photorealistic metallic reflections may require GPU-based 3D rendering.
- Visual quality depends on landmark accuracy, camera quality and lighting conditions.
- The target frame rate of 24–30 FPS is subject to benchmarking.
- The final rendering approach shall be selected based on visual fidelity and hardware performance.

## 16. Document Information

- Project: Rise of Doom
- Document: Visual Design Specification
- Version: 1.0
- Author: Jeevana Srinivasan
- Date: 15 December 2026
- Development Phase: Phase 1 — Project Initialization
- Status: Initial visual design specification

All proposed visual effects, colour values, rendering techniques and asset designs are subject to refinement during implementation and testing.