# Rise of Doom — Development Roadmap

## 1. Project Vision

Build a real-time, gesture-controlled augmented reality application that allows the user to summon Doctor Strange-style mystic green magical discs, progressively transform into Doctor Doom and return to their original appearance using natural hand and body gestures.

The mask, hood, cloak and armour shall remain dynamically attached to the user's tracked head and body throughout the transformation experience.

## 2. Project Status

- Current phase: Phase 1 — Project Initialization
- Development status: In progress
- Start date: 15 December 2026
- Estimated development duration: 10–14 working days
- Estimated development effort: 35–50 hours
- Target performance: 24–30 FPS
- Repository: https://github.com/jeevana-srinivasan/rise-of-doom

Timeline and performance estimates are preliminary and subject to implementation complexity and hardware benchmarking.

## 3. Development Phases

### Phase 0 — System Assessment

**Status: Completed — preliminary assessment**

- [x] Identify operating system.
- [x] Identify CPU specifications.
- [x] Identify GPU specifications.
- [x] Verify available RAM.
- [x] Verify available storage.
- [x] Verify Python installation.
- [x] Verify Git installation.
- [x] Verify VS Code installation.
- [x] Detect integrated webcam.
- [x] Assess preliminary hardware feasibility.
- [x] Select initial technology stack.
- [x] Verify Python dependency compatibility.

Deferred to Phase 2:

- [ ] Verify actual webcam capture.
- [ ] Measure supported capture resolution.
- [ ] Measure baseline webcam FPS.

Deferred to later implementation phases:

- [ ] Benchmark GPU rendering capabilities.
- [ ] Evaluate simultaneous computer vision inference performance.

**Outcome:** Development laptop identified as suitable for initial computer vision and 2D/2.5D rendering implementation.

### Phase 1 — Project Initialization

**Status: Completed**

- [x] Create GitHub repository.
- [x] Clone repository locally.
- [x] Create Python virtual environment.
- [x] Install required dependencies.
- [x] Verify dependency imports.
- [x] Verify MediaPipe Tasks API availability.
- [x] Verify absence of dependency conflicts.
- [x] Establish modular project directory structure.
- [x] Initialize Python packages.
- [x] Preserve empty directories using placeholders.
- [x] Generate requirements.txt.
- [x] Configure project-specific .gitignore rules.
- [x] Verify Git exclusion rules.
- [x] Prepare software requirements specification.
- [x] Prepare gesture control specification.
- [x] Prepare visual design specification.
- [x] Prepare software architecture document.
- [x] Verify VS Code interpreter selection.
- [x] Finalize development roadmap.
- [x] Prepare development log.
- [x] Prepare professional README.md.
- [x] Perform final repository verification.
- [x] Commit project initialization.
- [x] Push changes to GitHub.

**Deliverable:** Reproducible development environment, modular repository structure and complete initial project documentation.

### Phase 2 — Camera Engine

**Status: Completed**

**Objective:** Build a reliable real-time webcam application.

- [x] Implement centralized camera configuration.
- [x] Implement OpenCV webcam initialization.
- [x] Implement continuous frame capture.
- [x] Configure camera resolution.
- [x] Implement mirrored camera output.
- [x] Assign timestamps to frames.
- [x] Implement FPS measurement.
- [x] Implement optional debugging information.
- [x] Implement camera failure handling.
- [x] Implement graceful application shutdown.
- [x] Measure baseline webcam performance.
- [x] Test camera functionality.
- [x] Document implementation and results.
- [x] Update README.
- [x] Commit and push changes.

**Expected modules:**

- src/main.py
- src/config.py
- src/camera.py
- src/data_models.py

**Deliverable:** Functional webcam application displaying the user's normal appearance.

### Phase 3 — Computer Vision and Landmark Tracking

**Status: In progress**

**Objective:** Track both hands, face and upper body in real time.

#### Model Management

- [x] Identify required MediaPipe Tasks models.
- [x] Download hand landmark model.
- [ ] Download face landmark model.
- [ ] Download pose landmark model.
- [ ] Verify model file integrity and compatibility.
- [ ] Create reproducible model download script.
- [ ] Document model setup and attribution.

#### Hand Tracking

- [x] Initialize MediaPipe Hand Landmarker.
- [x] Detect both hands simultaneously.
- [x] Extract hand landmarks.
- [x] Identify left and right hands.
- [x] Estimate palm centres.
- [x] Estimate palm dimensions.
- [ ] Estimate wrist rotation.
- [x] Estimate palm orientation.
- [ ] Track hand movement across frames.

#### Face Tracking

- [ ] Initialize MediaPipe Face Landmarker.
- [ ] Extract facial landmarks.
- [ ] Identify forehead, eyes, nose and chin.
- [ ] Estimate facial dimensions.
- [ ] Estimate head position.
- [ ] Estimate head orientation.
- [ ] Identify mask and hood attachment reference points.

#### Body Tracking

- [ ] Initialize MediaPipe Pose Landmarker.
- [ ] Extract upper-body landmarks.
- [ ] Detect shoulders, elbows and wrists.
- [ ] Calculate shoulder width.
- [ ] Estimate chest reference position.
- [ ] Estimate upper-body orientation.
- [ ] Identify armour attachment reference points.

#### Tracking Integration

- [ ] Establish consistent coordinate conventions.
- [ ] Implement landmark normalization.
- [ ] Implement landmark smoothing.
- [ ] Handle missing tracking results.
- [x] Implement optional landmark visualization.
- [ ] Test simultaneous hand, face and pose tracking.
- [ ] Measure tracking inference performance.
- [x] Document implementation and results.
- [ ] Update README.
- [ ] Commit and push changes.

**Expected modules:**

- src/hand_tracker.py
- src/face_tracker.py
- src/pose_tracker.py
- src/data_models.py
- src/utils/geometry.py
- src/utils/smoothing.py

**Deliverable:** Real-time computer vision foundation capable of tracking the user's hands, face and upper body.

### Phase 4 — Gesture Recognition Engine

**Status: Pending**

**Objective:** Convert tracked landmarks and movement history into meaningful gestures.

- [ ] Detect open palms.
- [ ] Detect finger extension.
- [ ] Detect wrist rotation.
- [ ] Detect palm orientation.
- [ ] Detect changes in hand separation.
- [ ] Detect hands near forehead.
- [ ] Detect hands coming together.
- [ ] Detect subsequent hand separation.
- [ ] Detect downward hand movement.
- [ ] Detect hands reaching chest level.
- [ ] Detect arms spreading.
- [ ] Detect crossed arms.
- [ ] Implement gesture duration measurement.
- [ ] Implement gesture history.
- [ ] Implement gesture sequence recognition.
- [ ] Implement gesture debouncing.
- [ ] Implement gesture cooldowns where appropriate.
- [ ] Normalize thresholds according to body dimensions.
- [ ] Handle temporary tracking loss.
- [ ] Implement gesture debugging information.
- [ ] Test each gesture independently.
- [ ] Add automated gesture tests.
- [ ] Document experimentally selected thresholds.
- [ ] Update README.
- [ ] Commit and push changes.

**Expected modules:**

- src/gesture_engine.py
- src/utils/geometry.py
- tests/test_gestures.py

**Deliverable:** Reliable gesture recognition engine supporting all finalized user gestures.

### Phase 5 — Mystic Green Magical Discs

**Status: Pending**

**Objective:** Create interactive Doctor Strange-style magical discs using a mystic green colour palette.

#### Visual Assets

- [ ] Design concentric magical circles.
- [ ] Design mystical runes.
- [ ] Design geometric magical patterns.
- [ ] Create independently rotating disc layers.
- [ ] Create transparent visual assets.
- [ ] Establish mystic green colour palette.
- [ ] Verify asset usage rights.

#### Rendering

- [ ] Implement transparent image compositing.
- [ ] Implement alpha blending.
- [ ] Anchor discs to palm centres.
- [ ] Scale discs according to hand dimensions.
- [ ] Implement open-palm activation.
- [ ] Implement automatic rune rotation.
- [ ] Implement wrist-controlled orientation.
- [ ] Implement palm-controlled perspective tilting.
- [ ] Implement hand-separation-based expansion.
- [ ] Implement disc appearance and disappearance.
- [ ] Maintain disc alignment during hand movements.

#### Visual Effects

- [ ] Implement green glow.
- [ ] Implement sparks.
- [ ] Implement particle movement.
- [ ] Implement energy trails.
- [ ] Implement configurable effect intensity.
- [ ] Optimize rendering performance.
- [ ] Test disc responsiveness.
- [ ] Capture demonstration screenshots.
- [ ] Document implementation and results.
- [ ] Update README.
- [ ] Commit and push changes.

**Expected modules:**

- src/effects/magic_discs.py
- src/effects/glow.py
- src/effects/particles.py
- src/utils/image_utils.py
- src/renderer.py

**Deliverable:** Interactive mystic green magical discs that follow the user's palms and respond to gestures.

### Phase 6 — Application State Machine

**Status: Pending**

**Objective:** Establish centralized control of the complete transformation experience.

#### Application States

- [ ] NORMAL
- [ ] MAGIC_MODE
- [ ] TRANSFORMATION_READY
- [ ] TRANSFORMING
- [ ] DOOM_MODE
- [ ] REVERTING

#### State Management

- [ ] Define valid state transitions.
- [ ] Define state-specific gestures.
- [ ] Implement transformation arming.
- [ ] Implement gesture sequence validation.
- [ ] Maintain transformation progress.
- [ ] Maintain magical disc activation state.
- [ ] Maintain armour visibility state.
- [ ] Implement gesture priorities.
- [ ] Prevent invalid state transitions.
- [ ] Implement preparation timeouts.
- [ ] Handle interrupted gestures.
- [ ] Handle tracking loss.
- [ ] Implement reset behaviour.
- [ ] Integrate gesture recognition and rendering.
- [ ] Test valid transitions.
- [ ] Test invalid transitions.
- [ ] Add automated state-machine tests.
- [ ] Document implementation and results.
- [ ] Update README.
- [ ] Commit and push changes.

**Expected modules:**

- src/state_machine.py
- src/data_models.py
- tests/test_state_machine.py

**Deliverable:** Reliable state machine controlling gesture-driven application behaviour.

### Phase 7 — Dynamic Doctor Doom Armour

**Status: Pending**

**Objective:** Create a recognizable Doctor Doom appearance that remains attached to the user's actual head and body.

#### Character Assets

- [ ] Create metallic face mask.
- [ ] Create metallic eye openings.
- [ ] Create dark green hood.
- [ ] Create green cloak.
- [ ] Create left shoulder armour.
- [ ] Create right shoulder armour.
- [ ] Create metallic chest armour.
- [ ] Create metallic and fabric textures.
- [ ] Organize independently renderable layers.
- [ ] Verify asset usage rights.

#### Head Attachment

- [ ] Define mask reference points.
- [ ] Define hood reference points.
- [ ] Align mask to facial landmarks.
- [ ] Align hood to tracked head position.
- [ ] Implement dynamic translation.
- [ ] Implement dynamic scaling.
- [ ] Implement head tilt-based rotation.
- [ ] Implement moderate perspective adjustment.
- [ ] Maintain alignment during head movement.

#### Body Attachment

- [ ] Align shoulder armour to tracked shoulders.
- [ ] Align chest armour to upper-body landmarks.
- [ ] Align cloak to shoulder and torso positions.
- [ ] Implement dynamic scaling.
- [ ] Implement torso orientation adjustments.
- [ ] Maintain armour alignment during body movement.
- [ ] Handle changes in camera distance.

#### Visual Integration

- [ ] Define armour rendering order.
- [ ] Implement transparency and compositing.
- [ ] Implement landmark smoothing.
- [ ] Investigate foreground hand and arm occlusion.
- [ ] Test head movement.
- [ ] Test shoulder movement.
- [ ] Test body translation.
- [ ] Test movement towards and away from camera.
- [ ] Evaluate visual realism.
- [ ] Evaluate whether advanced 3D rendering is necessary.
- [ ] Document implementation and limitations.
- [ ] Update README.
- [ ] Commit and push changes.

**Expected modules:**

- src/effects/doom_armour.py
- src/utils/image_utils.py
- src/utils/geometry.py
- src/renderer.py

**Deliverable:** Wearable Doctor Doom augmented reality appearance that continuously follows the user's head and upper body.

### Phase 8 — Progressive Doctor Doom Transformation

**Status: Pending**

**Objective:** Enable hand-controlled transformation from normal appearance into Doctor Doom.

#### Transformation Initiation

- [ ] Detect hands coming together near forehead.
- [ ] Detect subsequent hand separation.
- [ ] Arm transformation sequence.
- [ ] Intensify mystic green energy.
- [ ] Generate transformation initiation burst.
- [ ] Detect intentional downward hand movement.

#### Transformation Progress

- [ ] Define forehead-to-chest transformation region.
- [ ] Implement normalized transformation progress.
- [ ] Validate required landmark availability.
- [ ] Prevent unintended backward progression.
- [ ] Implement body-relative transformation coordinates.
- [ ] Implement dynamic reveal masks.
- [ ] Progressively reveal green hood.
- [ ] Progressively reveal metallic face mask.
- [ ] Progressively reveal shoulder armour.
- [ ] Progressively reveal chest armour and cloak.
- [ ] Preserve original appearance in unrevealed regions.
- [ ] Maintain alignment of partially revealed armour.
- [ ] Implement transformation pause.
- [ ] Implement transformation resume.
- [ ] Handle temporary tracking loss.

#### Transformation Effects

- [ ] Implement glowing transformation boundary.
- [ ] Implement mystic green energy trails.
- [ ] Implement materialization particles.
- [ ] Implement smooth reveal transitions.
- [ ] Optimize transformation rendering.

#### Completion

- [ ] Detect hands reaching chest level.
- [ ] Detect arms spreading.
- [ ] Complete armour reveal.
- [ ] Generate final green energy burst.
- [ ] Transition to DOOM_MODE.
- [ ] Continue dynamic armour attachment.
- [ ] Test complete transformation sequence.
- [ ] Add transformation progress tests.
- [ ] Capture demonstration footage.
- [ ] Document implementation and results.
- [ ] Update README.
- [ ] Commit and push changes.

**Expected modules:**

- src/effects/transformation.py
- src/effects/doom_armour.py
- src/state_machine.py
- tests/test_transformation.py

**Deliverable:** Progressive Doctor Doom transformation controlled directly by the user's downward hand movement.

### Phase 9 — Doom Powers and Reverse Transformation

**Status: Pending**

**Objective:** Complete the full interactive transformation cycle.

#### Doom Powers

- [ ] Reuse mystic green magical disc rendering engine.
- [ ] Enable open-palm activation in DOOM_MODE.
- [ ] Enable wrist-controlled disc rotation.
- [ ] Enable palm-controlled disc tilting.
- [ ] Enable hand-separation-based expansion.
- [ ] Maintain complete armour visibility.
- [ ] Support simultaneous magical disc and armour rendering.
- [ ] Evaluate optional stronger emerald glow and particles.

#### Reverse Transformation

- [ ] Detect crossed arms at chest level.
- [ ] Validate sustained crossed-arm gesture.
- [ ] Transition to REVERTING.
- [ ] Dissolve magical discs.
- [ ] Implement armour dissolution masks.
- [ ] Generate mystic green dissolution particles.
- [ ] Maintain armour alignment during dissolution.
- [ ] Restore original camera appearance.
- [ ] Clear residual magical effects.
- [ ] Reset transformation progress.
- [ ] Reset gesture history.
- [ ] Return to NORMAL.
- [ ] Test repeated transformation cycles.
- [ ] Document implementation and results.
- [ ] Update README.
- [ ] Commit and push changes.

**Expected modules:**

- src/effects/reverse_transformation.py
- src/effects/magic_discs.py
- src/effects/particles.py
- src/state_machine.py

**Deliverable:** Complete experience from normal appearance to Doctor Doom and back to normal appearance.

### Phase 10 — Testing and Performance Optimization

**Status: Pending**

**Objective:** Improve reliability, responsiveness and visual quality.

#### Functional Testing

- [ ] Test camera initialization.
- [ ] Test hand tracking.
- [ ] Test face tracking.
- [ ] Test pose tracking.
- [ ] Test magical disc activation.
- [ ] Test disc rotation and tilting.
- [ ] Test disc expansion.
- [ ] Test transformation initiation.
- [ ] Test progressive transformation.
- [ ] Test transformation pause and resume.
- [ ] Test body-relative armour attachment.
- [ ] Test transformation completion.
- [ ] Test Doom-mode magical powers.
- [ ] Test reverse transformation.
- [ ] Test repeated transformation cycles.

#### Edge Case Testing

- [ ] Test different lighting conditions.
- [ ] Test different camera distances.
- [ ] Test rapid hand movement.
- [ ] Test overlapping hands.
- [ ] Test hands covering face.
- [ ] Test partial body visibility.
- [ ] Test head rotation.
- [ ] Test shoulder movement.
- [ ] Test temporary landmark loss.
- [ ] Test interrupted transformation.
- [ ] Test invalid gesture sequences.
- [ ] Test accidental gesture activation.
- [ ] Test prolonged application execution.

#### Performance Optimization

- [ ] Measure baseline webcam FPS.
- [ ] Measure final application FPS.
- [ ] Measure average frame processing latency.
- [ ] Measure hand tracking inference time.
- [ ] Measure face tracking inference time.
- [ ] Measure pose tracking inference time.
- [ ] Measure rendering time.
- [ ] Monitor CPU utilization.
- [ ] Monitor RAM utilization.
- [ ] Identify performance bottlenecks.
- [ ] Optimize image copies and transformations.
- [ ] Optimize alpha compositing.
- [ ] Optimize particle rendering.
- [ ] Cache reusable visual assets.
- [ ] Tune tracking resolution and frequency.
- [ ] Evaluate optional concurrency.
- [ ] Evaluate optional GPU acceleration.
- [ ] Reduce tracking jitter.
- [ ] Improve visual responsiveness.

#### Documentation

- [ ] Complete test scenario documentation.
- [ ] Record automated test results.
- [ ] Record manual test results.
- [ ] Prepare performance benchmark documentation.
- [ ] Document known limitations.
- [ ] Update README.
- [ ] Commit and push changes.

**Deliverable:** Tested and optimized application with documented performance and known limitations.

### Phase 11 — Final Polish and Documentation

**Status: Pending**

**Objective:** Prepare Rise of Doom as a complete portfolio project.

#### Visual Polish

- [ ] Refine magical disc geometry.
- [ ] Refine mystic green glow.
- [ ] Improve armour textures.
- [ ] Improve mask and hood alignment.
- [ ] Refine transformation effects.
- [ ] Refine dissolution effects.
- [ ] Improve particle animations.
- [ ] Add optional sound effects.
- [ ] Ensure debugging overlays are disabled in final mode.

#### Repository Documentation

- [ ] Finalize README.md.
- [ ] Document installation instructions.
- [ ] Document model download instructions.
- [ ] Document application execution.
- [ ] Document gesture controls.
- [ ] Finalize architecture documentation.
- [ ] Finalize visual design documentation.
- [ ] Update requirement traceability.
- [ ] Finalize testing documentation.
- [ ] Finalize performance documentation.
- [ ] Update development log.
- [ ] Update development roadmap.
- [ ] Document asset sources and licensing.
- [ ] Document known limitations.
- [ ] Document future enhancements.
- [ ] Verify reproducible project setup.

#### Project Showcase

- [ ] Capture final screenshots.
- [ ] Record complete transformation demonstration.
- [ ] Prepare demonstration GIF or video link.
- [ ] Add demonstration media to README.
- [ ] Review public repository contents.
- [ ] Remove unnecessary development files.
- [ ] Create final release tag.
- [ ] Push final changes to GitHub.
- [ ] Prepare LinkedIn project showcase.

**Deliverable:** Complete portfolio-ready Rise of Doom application with source code, technical documentation, testing results and a cinematic demonstration.

---

## 4. Proposed Development Schedule

| Day | Phase | Primary Milestone |
|---|---|---|
| 1 | Phase 0–1 | System assessment and project initialization |
| 2 | Phase 2–3 | Camera engine and initial tracking |
| 3 | Phase 3 | Complete computer vision tracking |
| 4 | Phase 4 | Gesture recognition |
| 5–6 | Phase 5 | Mystic green magical discs |
| 7 | Phase 6 | Application state machine |
| 7–8 | Phase 7 | Dynamically tracked Doctor Doom armour |
| 9–10 | Phase 8 | Progressive transformation |
| 11 | Phase 9 | Doom powers and reverse transformation |
| 12 | Phase 10 | Testing and optimization |
| 13–14 | Phase 11 | Final documentation and showcase |

The schedule is an initial planning estimate rather than a fixed deadline.

## 5. Major Milestones

| Milestone | Completion Criteria | Status |
|---|---|---|
| M1 — Project Foundation | Environment, repository and initial documentation completed | Completed |
| M2 — Camera Engine | Functional real-time webcam application | Completed |
| M3 — Computer Vision | Reliable hand, face and body tracking | Pending |
| M4 — Gesture Recognition | All required gestures recognized | Pending |
| M5 — Mystic Magic | Gesture-controlled mystic green magical discs | Pending |
| M6 — Dynamic Armour | Doctor Doom armour follows user movements | Pending |
| M7 — Transformation | Progressive head-to-chest armour reveal | Pending |
| M8 — Complete Experience | Full transformation and reverse transformation cycle | Pending |
| M9 — Optimization | Tested application with performance benchmarks | Pending |
| M10 — Portfolio Release | Complete GitHub repository and demonstration | Pending |

## 6. Minimum Viable Product

The minimum viable product must include:

- [ ] Real-time webcam feed.
- [ ] Two-hand landmark tracking.
- [ ] Facial landmark tracking.
- [ ] Upper-body pose estimation.
- [ ] Doctor Strange-style mystic green magical discs.
- [ ] Disc rotation, tilting and expansion.
- [ ] Sequential transformation initiation.
- [ ] Progressive forehead-to-chest transformation.
- [ ] Body-relative armour reveal.
- [ ] Dynamically tracked metallic face mask.
- [ ] Dynamically tracked green hood.
- [ ] Dynamically tracked shoulder and chest armour.
- [ ] Dynamically tracked green cloak.
- [ ] Transformation pause and resume.
- [ ] Transformation completion gesture.
- [ ] Mystic green magical discs in Doom mode.
- [ ] Cross-arm reverse transformation.
- [ ] Repeated transformation cycles.
- [ ] Local execution after setup.
- [ ] Modular source code.
- [ ] Reproducible dependency installation.
- [ ] Technical documentation.
- [ ] Functional testing.
- [ ] Performance evaluation.

## 7. Optional Enhancements

The following enhancements shall be considered after achieving the minimum viable product:

- [ ] Fully rendered 3D Doctor Doom armour.
- [ ] GPU-accelerated rendering.
- [ ] Shader-based magical discs.
- [ ] Advanced depth-aware occlusion.
- [ ] Realistic metallic reflections.
- [ ] Dynamic green lighting on the user's face and surroundings.
- [ ] Advanced fabric and cloak simulation.
- [ ] Energy distortion effects.
- [ ] Advanced particle simulations.
- [ ] Cinematic colour grading.
- [ ] Magical sound effects.
- [ ] Video recording and export.
- [ ] Virtual camera integration.
- [ ] Configurable visual quality settings.

Optional enhancements shall not delay completion of the core transformation experience.

## 8. Git Commit Strategy

Each development phase shall be committed after implementation, verification and documentation.

| Phase | Proposed Commit Message |
|---|---|
| Phase 1 | Initialize project structure, dependencies and technical documentation |
| Phase 2 | Implement real-time webcam capture engine |
| Phase 3 | Integrate hand, face and pose landmark tracking |
| Phase 4 | Implement gesture recognition engine |
| Phase 5 | Implement mystic green magical disc effects |
| Phase 6 | Implement application state machine |
| Phase 7 | Add dynamically tracked Doctor Doom armour |
| Phase 8 | Implement progressive gesture-controlled transformation |
| Phase 9 | Implement Doom powers and reverse transformation |
| Phase 10 | Add tests and optimize real-time performance |
| Phase 11 | Finalize documentation and project demonstration |

Additional smaller commits may be created for individual features, bug fixes and documentation updates.

## 9. Documentation Maintenance

| Document | Purpose |
|---|---|
| README.md | Public project overview, installation, usage and demonstration |
| docs/Requirements.md | Functional and non-functional requirements |
| docs/GestureControls.md | Gesture definitions and recognition specifications |
| docs/VisualDesign.md | Artistic direction and visual rendering specifications |
| docs/Architecture.md | Software architecture and module responsibilities |
| docs/Roadmap.md | Development phases and progress tracking |
| docs/DevelopmentLog.md | Chronological implementation history and decisions |
| docs/TestScenarios.md | Functional, integration and edge-case testing |
| docs/Performance.md | Performance measurements and optimization results |

Documentation shall be updated throughout development.

Planned features shall not be represented as implemented features until they have been verified.

## 10. Phase Completion Criteria

A development phase shall be considered complete when:

1. Required functionality has been implemented.
2. Relevant functionality has been executed and verified.
3. Appropriate test scenarios have been evaluated.
4. Important implementation decisions have been documented.
5. Known limitations have been recorded.
6. Relevant documentation has been updated.
7. Development log has been updated.
8. Roadmap progress has been updated.
9. Changes have been committed to Git.
10. Changes have been pushed to GitHub.

## 11. Learning and Development Workflow

For each implementation phase:

1. Understand the objective.
2. Learn the underlying technical concepts.
3. Understand why each technique is required.
4. Design the module.
5. Implement the functionality incrementally.
6. Execute and verify the implementation.
7. Analyze the output.
8. Test normal and edge-case scenarios.
9. Fix identified issues.
10. Document technical decisions.
11. Review what was implemented and how it works.
12. Commit and push changes.
13. Proceed to the next development phase.

## 12. Technical Risks

| Risk | Proposed Mitigation |
|---|---|
| Low frame rate | Profiling, reduced inference resolution and rendering optimization |
| Landmark jitter | Coordinate smoothing and confidence validation |
| Accidental gesture activation | Debouncing, gesture history and state-machine restrictions |
| Hand tracking loss | Pause transformation and suppress invalid gesture events |
| Armour misalignment | Continuous landmark-based geometric transformations |
| Extreme head rotation | Evaluate enhanced pose estimation or 3D rendering |
| Incorrect foreground layering | Landmark-based masking and optional segmentation |
| High rendering complexity | Configurable particles, glow and visual quality |
| Incompatible model files | Model verification and reproducible download scripts |
| Poor environment reproducibility | Isolated virtual environment and pinned dependencies |
| Visual asset licensing | Original or appropriately licensed assets with attribution |
| Development timeline exceeding estimates | Prioritize minimum viable product |

## 13. Final Success Criteria

Rise of Doom shall be considered successful when:

- The application starts with a normal webcam feed.
- Opening both palms summons Doctor Strange-style mystic green magical discs.
- Magical discs move, rotate, tilt and expand in response to gestures.
- Bringing both hands together and separating them near the forehead prepares transformation.
- Moving both hands downward progressively reveals Doctor Doom's appearance.
- The transformation follows actual hand movement rather than a fixed-duration animation.
- The mask, hood, cloak and armour remain attached to the user's movements.
- Partially revealed armour remains attached during paused transformation.
- Spreading both arms at chest level completes transformation.
- The user can summon mystic green magical discs while transformed.
- Crossing both arms restores the original appearance.
- The experience can be repeated without restarting the application.
- The application runs locally on the development laptop.
- Performance and limitations are documented.
- Source code and technical documentation are available on GitHub.
- A complete demonstration showcases the interactive transformation.

## 14. Document Information

- Project: Rise of Doom
- Document: Development Roadmap
- Version: 1.0
- Author: Jeevana Srinivasan
- Date: 15 December 2026
- Current Phase: Phase 1 — Project Initialization
- Status: Active development roadmap

This document shall be updated after every development phase to reflect actual implementation progress, verified results and revised technical decisions.