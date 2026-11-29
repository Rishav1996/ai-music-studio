# Single-Sheet Origami Shape Lexicon & Crease-Continuity Matrix

Every shape in `origami-story-director` is folded from **ONE continuous topological square paper sheet** parametrized cleanly over:
$$(u, v) \in [-1, 1]^2$$
All shapes share this persistent fiber map so visible crease scars from Shape `i-1` remain etched on the surface of Shape `i`.

---

## 1. Twelve Recognizable Narrative Origami Shapes

| # | Shape Name | Story & Emotion Themes | Lyric / Idiom Trigger Words | Typical Fold (`transition_beats`) | $(u, v)$ Topology & Silhouette Signature |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Sealed Envelope** | Hidden truth, secret, drawer, waiting, withholding | `secret`, `drawer`, `locked`, `hide`, `whole truth`, `pages wait`, `unmarked` | `1.5–2.0b` | Central rectangular pocket (`|u|, |v| < 0.52`); 4 triangular flaps folded inward toward `(0, 0)` with top pointed seal overlapping; stark X-seam on floor. |
| **2** | **Open Two-Page Book** | Learning, study, discovery, open mind, reading | `learn`, `read`, `book`, `pages`, `way to`, `write`, `story` | `1.5–2.0b` | Deep valley crease along vertical spine (`u = 0`); symmetrically arched left/right pages (`u < 0`, `u > 0`); clean horizontal page profile. |
| **3** | **Tilting Balance Scale (+ Light-Split)** | Weighing doubt vs. proof, bias, evidence, fairness, breakthrough | `weight`, `shift`, `scale`, `balance`, `break through`, `odds`, `compare` | `2.0b` | Tall center pyramidal fulcrum (`|u| < 0.18`); narrow horizontal balance beam across `|v| < 0.25`; outer cupped pans (`|u| > 0.56`). Supports **compound split**: right pan tips on weight; center fulcrum cracks open bright floor beam on breakthrough. |
| **4** | **Parting Chapel Doors** | Revelation, entry, doubt knocking, threshold, courage | `door`, `knock`, `break through`, `open`, `enter`, `threshold`, `stone` | `1.5–2.0b` | Tall left/right hinged wing panels (`u < 0`, `u > 0`) standing near vertical and swinging apart along `(u = 0)`, projecting a crisp wedge shadow on the stone floor. |
| **5** | **Converging Twin Peaks (Prior → Posterior)** | Old belief meeting new evidence, transformation, contrast | `old`, `belief`, `prior`, `posterior`, `meets`, `new`, `rise`, `grow`, `before` | `2.0b` | Accordion-creased continuous mountain ridge with two sharp asymmetric triangular peaks (`u ≈ -0.44` compressing lower, `u ≈ +0.36` rising high). |
| **6** | **Glowing Paper Lantern** | Illumination out of shadow, inner clarity, candlelight, warmth | `glow`, `shadow`, `light`, `candle`, `spark`, `lantern`, `shine`, `bright` | `1.5b` | Sheet wrapped cylindrically (`theta = u * pi * 0.94`) with horizontal zigzag bellows pleats along `v`, radiating warm monochrome inner paper luminance (`u_glow_boost`). |
| **7** | **Four-Point Compass Star** | Updating mental model, direction, certainty, re-orientation | `update`, `think`, `know`, `mind`, `direction`, `north`, `true`, `clarity` | `1.5–2.0b` | High central star apex (`(0,0)`) with 4 razor-sharp cardinal needle points along `(±u, 0)` and `(0, ±v)`, and 4 diagonal valleys pulled sharply inward. |
| **8** | **Soaring Origami Bird / Crane** | Liberation, transcendence, future legacy, melodic drop | `update`, `fly`, `soar`, `free`, `future`, `drop`, `sky`, `wing`, `rise` | `2.0b` | Bird-base fold derived directly from the 4 Compass points: `+v` tapers to elongated neck & bent beak, `-v` flares to swept tail, `±u` spread wide as faceted flapping wings hovering above the floor. |
| **9** | **Origami Paper Boat** | Journey across uncertainty, navigation, risk, drifting | `sail`, `sea`, `wave`, `drift`, `cross`, `journey`, `storm`, `float` | `2.0b` | Symmetrical diamond hull fold rising cleanly along `(v = 0)` with pointed bow/stern and sharp triangular central sail peaking above the gunwales. |
| **10** | **Folded Hourglass / Sundial** | Passage of time, waiting decades, legacy, urgency | `time`, `late`, `wait`, `years`, `tomorrow`, `hour`, `memory`, `clock` | `1.5–2.0b` | Conical top & bottom chambers pinched tightly through a wasp-waist bottleneck at `v = 0`, casting a sharp triangular gnomon shadow. |
| **11** | **Folded Crown / Spire** | Triumph, validation, monument, victory, theorem proved | `prove`, `theorem`, `crown`, `triumph`, `great`, `first`, `law`, `win` | `2.0b` | Alternating high-frequency vertical accordion pleats locked radially into an ascending 5-peak architectural crown/spire. |
| **12** | **Unfurling Scroll** | Declaration, mathematical proof, written record, history | `write`, `line`, `equation`, `publish`, `record`, `law`, `rule`, `name` | `1.5b` | Rolled cylindrical spiral along bottom edge (`v < -0.45`) with taut architectural parchment rising diagonally along the upper half. |

---

## 2. Single-Sheet Crease-Continuity Transition Matrix

Never hard-cut or linearly lerp raw `pos_A → pos_B` across empty space. Route transitions through a clean **Mid-Sheet Hinge Waypoint** where existing creases on Object `A` physically unfold/refold into Object `B`:

| From (`A`) → To (`B`) | Active Origami Operation | Anchored Region (Unbroken Ground) | Causal Visual Mechanism |
| :--- | :--- | :--- | :--- |
| **Sealed Envelope → Open Book** | `unseal_flap_180` | Center pocket rectangle (`|u|, |v| < 0.45`) | Top wax-flap snaps open `180°` along `v = +0.45`; left/right flaps flatten symmetrically outward around the central vertical spine `u = 0`. |
| **Open Book → Balance Scale (+ Light-Split)** | `spine_lift_fulcrum` | Central spine (`|u| < 0.16`) & bottom ground contact | Book spine rises sharply into a pyramid fulcrum apex while top/bottom rims tuck inward to narrow the left/right pages into hanging weighing pans. |
| **Balance Scale → Parting Chapel Doors** | `fulcrum_vertical_split` | Center fulcrum base & outer upright wing edges | Balance beam rotates upright `90°` into tall panels and splits cleanly along `u = 0` so both wings swing open onto the stone floor. |
| **Balance Scale → Twin Peaks** | `pan_to_ridge_pleat` | Center base ridge & left/right mass centers | Scale beam settles smoothly onto the floor while the cupped weighing pans fold sharply upward into two opposing Prior & Posterior mountain ridges (`u < 0` vs `u > 0`). |
| **Parting Doors → Twin Peaks** | `wing_accordion_collapse` | Lower rear edge (`v = -1`) & left/right anchors | Upright door wings hinge downward `70°` and fold into dual ascending diagonal slopes. |
| **Twin Peaks → Glowing Paper Lantern** | `peak_cylindrical_wrap` | Central axis `(u = 0)` & horizontal valley creases | Mountain peaks curl smoothly backward around the vertical axis (`theta = u * pi * 0.94`) while horizontal folds accordion-pleat into glowing bellows ribs. |
| **Glowing Lantern → Compass Star** | `radial_bellows_flare` | Center apex `(0, 0)` & horizontal/vertical ribs | Wrapped lantern cylinder uncurls rapidly (`1.5–2b`) while diagonal valleys cinch tight inward, snapping out 4 long crisp cardinal compass needles (`±u, ±v`). |
| **Compass Star → Soaring Origami Bird** | `bird_base_diagonal_snap` | Core diamond (`|u| + |v| < 0.9`) & 4 cardinal tips | Exact traditional Origami Bird-Base continuation: `+v` cardinal point folds narrow into neck + bent beak, `-v` tilts upward as tail fan, `±u` cardinal points unfold broad as swept wings lifting off the floor (`y += 0.85`). |
| **Any Shape → Unfurling Scroll / Book** | `radial_flatten_curl` | Bottom border (`v = -1`) or center spine (`u = 0`) | Active pleats relax sequentially outward into a taut arched sheet before curling cleanly along the scroll cylinder. |

---

## 3. Physical Lyric-to-Paper Interaction Taxonomy

Every lyric phrase triggers a physical impulse on the paper mesh (rather than drifting disconnected in empty air):
1. **`crease_unseal_pull`:** Spoken phrase tugs vertically on top flap crease (`+v`) until seal releases.
2. **`weight_drop_impact`:** Key noun (`WEIGHT`, `DOUBT`, `TRUTH`) drops physically onto one side/pan, driving damped spring beam tilt and recoil shake.
3. **`threshold_split_beam`:** Breakthrough words widen the center crevice (`|u| < 0.15`), increasing key-light floor shaft glow proportionally.
4. **`prior_posterior_compression`:** Paired contrast words compress left slope height (`u < 0`) while boosting right evidence peak height (`u > 0`).
5. **`bellows_lantern_breath`:** Peak vocal energy pulses lantern bellows radius and monochrome core glow (`u_glow_boost`).
6. **`compass_beat_lock`:** Imperative words snap compass yaw `45°` per beat into cardinal lock.
7. **`wingbeat_resonance`:** Vocal chops and sub-bass drop beats drive sinusoidal wing camber and dihedral flaps during 720° bullet-time orbit.
