# Changelog

## 1.1.2

Processed 2026-12-22. Only ARCADE-Checkout-G1 changes; it is retargeted again from the same
ARCADE-Checkout-Human 1.1.0 release. ARCADE-Checkout-FFW-SH5 stays at 1.1.1 and ARCADE-Checkout-UR10e at
1.1.0. The LeRobot data format is unchanged; the robot-side check of the G1 has twelve new rules, and the
G1 sample holds other episodes.

* **A low step and the shopper's trunk.** In 1.1.0 the G1 stood on a 0.35 m step and folded its legs and
  trunk over the counter to reach the products, a posture the check
  did not test. It now stands on a 0.05 m step (`stand`), and its torso tilt and pelvis heading follow the
  shopper's trunk: 4° from upright in the median, the shopper's 6°. The arms pay for it: the upper arm is
  69° from hanging in the median (39° before, the shopper's 24°). We take raised arms to be more natural
  for a short humanoid at this counter than a folded body.
* **Within the robot's hardware limits.** The timeline is slowed where the shopper's timing would take a
  joint over its motor speed or peak torque (whole-body inverse dynamics with the ground forces and the
  held product) or the balance point out of the soles; the path stays the same and only the time grows
  (2.3 times as many steps as source frames over the dataset). Each grasp, and how hard the fingers
  close, is chosen at the Dex3-1 finger torques with an estimated product mass; the hand that takes the
  product in a hand-over may come from below, palm up.
* **Twelve new check rules** ([rules](docs/RETARGETING_G1.md#robot-side-check)). Hardware limits:
  `joint_limit`, `joint_speed_spec`, `joint_torque`, `ground_force`, `foot_moves`, `self_collision`,
  `grip_force`, `product_moves_in_hand`. Posture, against the shopper's own body: `joint_limit_dwell`,
  `trunk_lean`, `trunk_twist`, `arm_flip`. `check` in `g1_dex3_obj.json` gains four per-episode extremes
  for the posture rules.
* **What still fails.** 64 episodes pass every contact, grasp and hardware rule and 59 every posture
  rule; 47 pass both. In 52 episodes a joint rests against its limit for more than 2 s
  (`joint_limit_dwell`: a knee in 37 of them, a wrist in 29, an ankle in 21). In 35 episodes the product
  turns in the hand faster than a three-finger hand can follow (`product_moves_in_hand`), 28 of them
  episodes in which both hands handle the product. All of them are released with their labels.
* **Sample and video.** The three episodes of the human sample all fail the new G1 check, so the G1
  sample now holds two passing episodes from the full release, `J06456_left` (a hand-over) and
  `J06705_right`, and `J03826_left`, which fails (`joint_limit_dwell`, `product_moves_in_hand`). The G1
  video shows `J06456_left` and `J06705_right`; the robot panel of the renderer is centred higher, on the
  hands.
* **Still kinematic.** No contact forces, and not executed on a robot.
* The G1 sample, the release summary, the check figure and the G1 videos are rebuilt.

| ARCADE-Checkout-G1 | 1.1.0 | 1.1.2 |
|---|---|---|
| step height | 0.35 m | 0.05 m |
| episodes released | 111 | 111 |
| pass the robot-side check | 95 (contact and grasp rules only) | 47 |
| failed rules | `not_gripping` 7, `hand_in_product` 5, `hand_contact` 4, `no_contact` 3, `counter` 1, `hand_in_product_before_grasp` 1 | `joint_limit_dwell` 52, `product_moves_in_hand` 35, `hand_in_product` 13, `self_collision` 10, `not_gripping` 6, `joint_torque` 5, `ground_force` 5, `hand_in_product_after_release` 2, `counter` 2, `foot_slide` 1, `hand_in_product_before_grasp` 1, `no_contact` 1 |
| steps (passing) | 14,107 (12,310) | 28,840 (9,167) |
| steps per episode, min / median / max | 60 / 124 / 234 | 128 / 245 / 568 |
| splits train / val / test / boundary | 71 / 10 / 11 / 3 | 33 / 5 / 7 / 2 |

37 episodes now pass the check on all three robots (69 before, when the G1 check had no hardware or posture
rules). The 1.1.0 data stays available as the `v1.1.0` revision of the Hugging Face dataset.

## 1.1.1

Processed 2026-12-13. Only ARCADE-Checkout-FFW-SH5 changes; it is retargeted again from the same
ARCADE-Checkout-Human 1.1.0 release. ARCADE-Checkout-UR10e and ARCADE-Checkout-G1 stay at 1.1.0. The LeRobot
data format and the sample episodes are unchanged; the robot-side check has four new rules. All three FFW-SH5
sample episodes now pass the check, so their LeRobot order is `J00601_right`, `J02562_right`, `J03826_left`.

* **Within the robot's hardware limits.** The motion is a kinematic reference that keeps the arm joint
  speeds within the actuators' no-load speeds, the arm joint torques (gravity plus the inertial torque of
  the motion) within their peak torques, the mobile base's speed, acceleration and jerk within the
  swerve-drive controller's limits, and the steering rate within its actuator's speed. Where the shopper
  moves faster than that, the timeline is slowed; what still exceeds a limit is slowed further without
  solving the motion again, so the path stays the same and only the time grows. The base follows a smoothed
  path and departs from it only where an arm cannot otherwise reach.
* **Four new check rules.** `arm_speed`, `base_acceleration` and `steering_rate` check the released motion
  against these limits; `joint_torque` labels an episode in which the re-timing could not meet them: none in
  this release ([rules](docs/RETARGETING_FFW_SH5.md#robot-side-check)). Rules that measure how long a defect
  lasts count it in the steps before the final slow-down, so slowing an episode down does not make it fail.
  The FFW-SH5 video at the top of the READMEs now shows `J04034_left`, a passing hand-over from the full
  releases.
* **Posture closer to the shopper's.** The arm joints are kept off their limits instead of resting
  against them, the elbows follow the direction of the shopper's elbows while a hand holds, and the base
  turns with the shopper's shoulder line (smoothed on the recording's timeline, so slowing an episode down
  does not change it) instead of turning to extend an arm's reach. The two hands are kept apart by a
  constraint that now stays on even where another constraint cannot be met.
* **Hands lifted straight up over the counter.** A hand that would go below the counter top or below a
  surface the product rests on is lifted straight up, with its orientation and horizontal position
  unchanged and the lift faded in and out, instead of being pushed sideways; the held product stays on the
  human path at the pick and the release.
* **A gentler approach to the grasp.** Just before a grasp, the fingers that would touch the product early
  open only as far as needed to stay off its surface, and the hand slows down in the last few centimetres;
  like the other slow-downs, this stretches the time without changing the path.
* **Fingers against each other while holding.** The grasp solution for each hold is checked against every
  pair of finger links, including links that come into contact only after the fingers close; before, only the
  pairs close at the start were checked.
* **Grasps that also clear the surface at the pick.** Among the possible grasps, the one that keeps the hand
  above the surface the product rests on is preferred at the pick as well as at the release.
* **Releases that follow the shopper's last sideways push.** When the shopper slides the product into place
  before letting go, the product follows that path as the fingers open, instead of dropping straight down.
* **Still kinematic.** No contact forces, and not executed on a robot. Physical validation is a separate
  stage, in a physics simulation with a learned controller; the episodes that pass it will be published in
  a later release.
* The sample, the release summary, the check figure and the FFW-SH5 videos are rebuilt.

| ARCADE-Checkout-FFW-SH5 | 1.1.0 | 1.1.1 |
|---|---|---|
| episodes released | 111 | 111 |
| pass the robot-side check | 84 | 102 |
| failed rules | `product_path` 9, `hand_overlap` 7, `finger_self_collision` 5, `idle_hand` 5, `arm_branch` 2, `touch_after_release` 2, `finger_speed` 1, `grasp_contact` 1 | `product_path` 5, `hand_overlap` 2, `touch_after_release` 2, `grasp_contact` 1, `idle_hand` 1, `arm_branch` 1 |
| steps (passing) | 26,303 (19,411) | 35,650 (32,448) |
| steps per episode, min / median / max | 142 / 227 / 420 | 207 / 300 / 521 |
| splits train / val / test / boundary | 66 / 10 / 8 / 0 | 77 / 11 / 11 / 3 |

69 episodes now pass the check on all three robots (57 in 1.1.0). The 1.1.0 data stays available as the
`v1.1.0` revision of the Hugging Face dataset.

## 1.1.0

Processed 2026-11-25 (FFW-SH5: 2026-12-02; UR10e: 2026-12-01). All three robot datasets are rebuilt from ARCADE-Checkout-Human 1.1.0.

**License.** The code (the `arcade-human` and `arcade-retarget` packages, scripts and tests) is now under Apache-2.0 (`LICENSE`); the data stays under CC BY-NC 4.0 (`LICENSE-DATA`). In 1.0.0 both were under CC BY-NC 4.0.

**Upgrading from 1.0.0.** Code and pipelines written for 1.0.0 need these changes:

| what changed | 1.0.0 | 1.1.0 | what to do |
|---|---|---|---|
| episodes in the LeRobot datasets | only passing episodes | every episode, passing ones first | select the passing episodes (`episodes=` in `LeRobotDataset`, or `meta/info.json -> splits`); without it the rejected episodes are loaded too |
| last two values of `observation.environment_state` | `left_carrying`, `right_carrying` (FFW-SH5: the hand the product is attached to) | `left_holding`, `right_holding` (every robot: the hand, arm or gripper holds the product; both 1 during a hand-over) | rename; the meaning changed on FFW-SH5 |
| UR10e `finger_joint` | | the value of the 2F-140 model the retargeting used | to drive the URDF built by `fetch_robot.sh`, convert with `arcade_retarget.ur10e_2f140.urdf_finger_joint` (at the same value its pads are 12 to 16 mm closer) |
| product ids | product-specific ids | `bottle_a`, `bottle_b`, `bottle_c`, `box_flat`, `box_long` | use the new ids |
| G1 `physics_all_held` | per episode | removed | physics replay results come later, for all three robots together |
| FFW-SH5 method document | `docs/RETARGETING.md` | `docs/RETARGETING_FFW_SH5.md` | the old path points to the new one |

The 1.0.0 data stays available: the git tag `v1.0.0` here and the `v1.0.0` revision of each
Hugging Face dataset (`revision="v1.0.0"`).

* **One human reconstruction for all robots.** In 1.0.0 the UR10e and G1 data had been computed
  from an earlier human reconstruction and intersected with the human release afterwards; 1.1.0
  builds all three robots from the same human release: the same episodes, hand and product poses,
  holding labels and counter. The raw outputs record it (`PREFIX_ik.json -> release`).
* **Every episode is released, with its check.** 1.0.0 released only the episodes that passed the
  robot-side check. 1.1.0 releases every human episode that passes the human quality check and
  labels each one with the result of the robot-side check (`check_passed`, `check_failed`):

  | dataset | 1.0.0 | 1.1.0 released | 1.1.0 passing |
  |---|---|---|---|
  | ARCADE-Checkout-FFW-SH5 | 94 episodes | 111 episodes, 26,303 steps | 84 episodes, 19,411 steps |
  | ARCADE-Checkout-UR10e | 45 episodes | 110 episodes, 96,420 steps | 85 episodes, 72,425 steps |
  | ARCADE-Checkout-G1 | 80 episodes | 111 episodes, 14,107 steps | 95 episodes, 12,310 steps |

  57 episodes pass the check on all three robots. One human episode (`J06112_left`) has no UR10e
  trajectory: for one of its holds the grasp planner found no grasp that either arm can reach.
* **UR10e: an arm against itself, and the two grippers.** The retargeting keeps the wrist and
  gripper clear of the same arm's forearm and upper arm (where another arm configuration reaches the
  grasp, and with a clearance kept along the free motion), and the robot-side check has a rule for it
  (`arm_self_contact`: 7 of the 110 episodes). The clearance between the two grippers is enforced
  within every step of the free motion, not only from one step to the next, with a 20 mm clearance:
  `gripper_contact` fails 1 episode.
* **UR10e: joint ranges and smooth arm separation.** Every joint stays inside its position range in
  the URDF (new check rule `joint_limit`), and the pass that keeps the two arms apart keeps each step
  close to the previous one within the joint velocity limits, so it adds no jitter. A product the
  shopper already holds at the start of an episode starts in the gripper.
* **G1: arms out of the trunk.** The upper arm could swing into the chest: the clearance and the
  check covered only the forearm and hand and measured point-to-point distances, so an arm that had
  gone in was not seen. The retargeting now keeps the upper arm (beyond 5 cm from the shoulder joint),
  the forearm and the hand outside the convex hulls of the torso, waist and pelvis, measured as a
  signed distance, and the check has a rule for it (`arm_body_penetration`): before, 101 of the 111 episodes had the upper arm more than 5 mm inside the trunk (up to 67 mm); now 3 episodes, at most 10 mm for one or two steps, none long enough to fail the rule. 95 episodes pass: where the product is held close to the body the arm cannot reach it without entering the trunk, and 7 episodes fail `not_gripping`.
* **FFW-SH5: product path where it is picked up and put down.** The released product path rides in
  the robot hand. Between grasp and release it follows what the robot can reach; at the grasp and at
  the release it has to match the human (rule `product_path`, now checked on the first and last 15
  steps of each carry, a carry being a run of `obj_carrier`): 9 episodes fail it.
* **FFW-SH5: the product follows the human, the robot re-grips like the human.** The product's target
  pose stays the human product path, and the robot hand re-grips where and when the shopper does (fingers
  open a little, the hand moves to the new grasp, the fingers close), also during a hand-over while
  the other hand still holds the product. The hand that takes over a hand-over holds from the
  shopper's first touch instead of only after the other hand lets go: over the 58 hand-overs, the
  share of steps between first touch and take-over in which the taking-over hand is more than 15 mm
  from the product surface is 0 % in the median hand-over and 33 % at the 90th percentile.
* **`left_holding` / `right_holding`.** The last two values of `observation.environment_state` are
  renamed from `left_carrying` / `right_carrying` and have one meaning on every robot: 1 while that
  robot hand, arm or gripper holds the product, both 1 during a hand-over. In 1.0.0 the FFW-SH5
  flags marked the one hand the product was attached to. `meta/modality.json`: the state key is
  `holding` (was `carrying`).
* **Episode metadata and splits.** `meta/episodes.jsonl` (v2.1) and the episodes table (v3.0) gain
  `check_passed` and `check_failed`. The passing episodes come first (in time order), then the
  rejected ones. `meta/info.json -> splits` has `train`, `val` and `test` over the passing episodes
  (the time blocks of the human data, boundary episodes in none of them) and `rejected`;
  `meta/splits.json` lists them, with `boundary` and `rejected`.
* **Raw outputs.**
  * `PREFIX_obj.npz` has `obj_holding` `(n, 2)` for every robot.
  * `PREFIX_obj.json`, per episode: `holding` (the runs in which a hand or arm holds the product)
    and `check {passed, failed}`. FFW-SH5 also has `carrying` (per hand, from its grasp to its release; a
    hand that takes over a hand-over from the shopper's first touch, so the two hands overlap) and
    `obj_carrier` in the npz (the one hand the product is attached to at each step).
  * `PREFIX_ik.json`: `release`, `counter`, `args` reduced to `fps` (UR10e: also the joint velocity
    and acceleration limits; G1: also `stance`), and `episodes` as a list of ids. The `barriers` entry and the list of
    run settings are gone.
  * Run logs are no longer shipped.
* **Counter.** One footprint for the human data and every robot: `x ∈ [-0.551, 0.057]`,
  `y ∈ [-0.840, 0.541]` (m, counter frame), in `PREFIX_ik.json -> counter` and
  `meta/arcade.json -> counter`.
* **FFW-SH5.** During a hold the fingers are solved onto the product surface (thumb opposite the
  fingers), starting from the human finger pose, instead of only following the human fingertips.
  While the product is carried the hand keeps that grasp until the shopper re-grips, so the product
  does not move inside the robot hand. At a release the fingers peel off and the hand lifts away before retreating; a
  hand-over release does not stop the rest of the scene. The timeline is slowed where the arm
  cannot follow, and the clock stops for a few steps right after the last release. The elbows stay bent by at least 25°, so an arm no longer swings far out when it
  returns home after the last release. New check rule `grasp_contact`: no grasp was found in which thumb and fingers
  reach the product surface without going into it.
* **Unitree G1.** The robot stands on a 0.35 m step in front of the counter (`PREFIX_ik.json ->
  stand`, `meta/arcade.json -> stand`). The G1 is about 1.3 m tall: without the step the counter top
  is at its waist and it works with raised arms. Robot world: floor `z = 0`, step top `z = 0.35`,
  counter top `z = 0.80`. During a hand-over the holds of the two hands overlap.
* **Two UR10e.** The data covers all the episodes, not only those in which the shopper uses both
  hands: in 65 of the 110 episodes both arms handle the product and in 45 one arm does everything.
  The motion is re-timed toward joint velocity limits (120 / 120 / 180 / 180 / 180 / 180 deg/s) and
  joint acceleration limits (150 / 150 / 250 / 300 / 300 / 300 deg/s²), recorded in
  `PREFIX_ik.json -> args`; the acceleration values are exceeded at 2.9 % of the steps.
* **2F-140 opening.** A released `finger_joint` value belongs to the 2F-140 model the retargeting used,
  not to the URDF built by `fetch_robot.sh`: at the same value that URDF's pads are 12 to 16 mm closer.
  `arcade_retarget.ur10e_2f140.urdf_finger_joint` converts through the opening, the config gains the URDF's
  own table (`urdf_finger_joint`, `urdf_pad_gap_m`), and the preview renderer draws the gripper at the
  opening the data means (the UR10e clips are re-rendered). The unused config entries `rest_q` and
  `pad_centre_along_m` are removed.
* **No physics replay results.** The `physics_all_held` flag that the G1 data had in 1.0.0 is
  removed: physics replay results will be published for all three robots together in a later
  release.
* **Products de-identified.** Public product ids (`bottle_a`, `bottle_b`, `bottle_c`, `box_flat`,
  `box_long`) and de-identified mesh textures, as in ARCADE-Checkout-Human 1.1.0.
* **Samples.** `samples/` has the same three episodes for every robot (`J00601_right`,
  `J02562_right`, `J03826_left`), including episodes that fail the robot-side check.
* **The solver is not part of this repository.** The FFW-SH5 retargeting solver and its input
  adapter, part of the package in 1.0.0, are removed: for all three robots the repository reads,
  checks, exports and renders the released data. The retargeting solvers are what we use to
  retarget recordings to other robots ([work with us](../README.md#work-with-us)), so they are kept
  out of the public repository, the same way for all three robots. Re-running a solver is therefore
  no longer the way to reproduce the figures: the check results ship with the data (`check_passed`,
  `check_failed`) and `../docs/release_summary.json` lists the figures of the released data. How the data was produced and checked is described
  in `docs/RETARGETING_FFW_SH5.md` (renamed from `docs/RETARGETING.md`),
  `docs/RETARGETING_UR10E.md` and `docs/RETARGETING_G1.md`. The `solver` package extra is removed:
  the tests recompute the released poses from the released joints with the forward kinematics in
  `arcade_retarget.urdf_fk`, which needs numpy only.

## 1.0.0

First public release of the robot datasets: the checkout episodes of the recording session on three robots.

* **ARCADE-Checkout-FFW-SH5:** 94 episodes on the ROBOTIS AI Worker FFW-SH5 (18,119 steps,
  11 tasks).
* **ARCADE-Checkout-UR10e:** 45 episodes on two UR10e arms with Robotiq 2F-140 grippers
  (42,087 steps, 10 tasks).
* **ARCADE-Checkout-G1:** 80 episodes on the Unitree G1 humanoid with Dex3-1 hands (10,505 steps,
  12 tasks), each with `physics_all_held` from a MuJoCo replay of its grasps.
* LeRobot codebase v3.0 and v2.1, state only, plus the raw retargeting outputs.
* Package `arcade-retarget`: LeRobot exporter, renderer, robot models and checks.
  `retarget/*/fetch_robot.sh` fetches each robot description from its maker's repository at a
  fixed commit.
