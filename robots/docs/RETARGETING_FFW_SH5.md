# FFW-SH5 retargeting

This page describes how the released FFW-SH5 trajectories were produced and checked. **The solver that
produced them is not part of this repository**; the repository reads, checks, exports and renders the
released files.

## Inputs

From the ARCADE-Checkout-Human 1.1.0 release, per episode (the raw outputs record the release in
`PREFIX_ik.json -> release`). The UR10e and G1 data are made from the same release, so all three
robots share the episodes, the hand and product poses, the holding labels and the counter.

* **Shopper motion:** shoulders, elbows and both hands (21 landmarks each).
* **Product:** pose trajectory, measured size and mesh. The mesh is turned into a
  signed distance field for clearance checks.
* **Holding intervals per hand:** `interaction/*/holding`, from the hand's grasp to its release.
  During a hand-over both hands hold.
* **Carrying intervals per hand:** `interaction/*/carrying`, the hand the product moves with, one
  at a time.
* **Counter footprint:** shared by all episodes, a box around every resting product position of the
  recording session (`PREFIX_ik.json -> counter`).

Every episode that passes the check of the human data is retargeted and released: 111 episodes.

From the robot description ([`retarget/robotis_ffw_sh5`](../retarget/robotis_ffw_sh5/README.md)):

* the FFW-SH5 URDF;
* the collision meshes of the HX5-D20 hand links.

## Steps

1. **Window.** The robot follows the shopper only inside one window shared by both hands, from
   shortly before the first grasp to shortly after the last release.
   Outside it, the arms and fingers stay at a home pose.
2. **Hand retargeting.** For every frame in the window, the robot hand frame and its 20 finger
   joints are fitted to the human hand by least squares:
   * fingertip positions first, then phalanx and palm directions;
   * within the HX5-D20 joint limits;
   * without finger self-collision;
   * with frame-to-frame continuity.
3. **Grasp.** For every hold, the fingers are solved onto the product surface, with the thumb
   opposite the fingers, starting from the human finger pose, instead of only following the human
   fingertips. A hold for which no grasp is found in which thumb and fingers reach the product
   surface without going into it fails the rule `grasp_contact`. Just before the grasp, the fingers
   that would touch the product early open only as far as needed to stay 6 mm off its surface, and
   close onto the grasp after it.
4. **Carry.** The robot hand follows the human product path: the retargeting does not change the
   product's target pose to suit the robot. In the released data the product is attached to the robot
   hand, so where the arm cannot follow exactly it deviates from the human path (rule `product_path`). The hand keeps its grasp
   while the shopper's grip on the product stays the same. Where the shopper re-grips (the hand's
   pose relative to the product changes by more than 30° or 4 cm, smoothed over 9 frames, for 6
   frames or more), the robot re-grips there too: over the preceding 8 frames the fingers open a
   little, the hand moves to the grasp solved at the new grip and the fingers close again. During
   a hand-over both hands hold the product, and at each step it is attached to one of them
   (`obj_carrier`). The hand that takes over starts holding when the shopper's hand
   first touches the product. A re-grip during a hand-over keeps the shopper's timing, while the
   other hand still holds the product; only where the new grasp would press more than 5 mm into the
   other hand is it moved to the nearest frame before the other hand lets go at which it does not,
   and if there is none the hand keeps its grasp. It is never postponed until after the other hand has let go, so
   the loosened hand is never the only one on the product.
5. **Release.** At a release the fingers peel off the product and the hand lifts away before it
   retreats.
6. **Clearance.** Before the first grasp and after the last release only the wrist path is
   shifted, with the hand shape unchanged, so the hand mesh clears the product and the counter.
   The shift fades out just before the grasp; from the first grasp to the last release only a lift
   over the counter edge remains, where needed. A hand that would still go below the counter top or
   below the top of a surface the product rests on is lifted straight up, with its orientation and
   horizontal position unchanged and the lift faded in and out over a few steps, so a held product
   is not pushed sideways off its path.
   It is stored as `<hand>__avoid`. These are the
   [phases](../../README.md#what-happens-in-an-episode) 0, 1 and 3 of each hand.
7. **Idle hand.** A hand that is not holding and is not about to grasp moves toward a rest
   pose beside the body when it comes close to the working hand or arm
   (`<hand>__yield`).
8. **Whole-body differential IK.** Variables: the planar swerve base and both 7-DoF arms; the lift
   stays fixed. The hands follow their targets while the elbows follow the shopper's, within the
   joint position and velocity limits, and the arms keep clear of the torso, the counter edge and
   each other. The elbows stay bent by at least 25° (`arm_*_joint4` ≤ −25°): an elbow that
   straightens or bends backwards makes the arm swing far out when it returns home. The posture
   stays close to the shopper's: a cost that grows over the last 10° before each arm joint's limit
   keeps the arms from resting against their limits, the elbows follow the direction of the
   shopper's elbows more closely while a hand holds, and the base turns with the shopper's shoulder
   line (smoothed over 0.5 s of the recording) instead of turning to extend an arm's reach. The two
   hands are kept apart by a constraint that stays on even where another constraint cannot be met.
   The base follows a smoothed path; it departs from it toward the path that following the shopper's
   hands would give only where an arm cannot otherwise reach its target.
9. **Re-timing.** The motion stays within the robot's hardware limits: the arm joint speeds within
   the actuators' no-load speeds, the arm joint torques (gravity plus the inertial torque of the
   motion) within the actuators' peak torques, the mobile base's speed, acceleration and jerk within
   the swerve-drive controller's limits, and each swerve module's steering rate within its
   actuator's speed. Where the shopper moves faster than that, the timeline is slowed and solved
   again, within a slow-down budget per episode; what still exceeds a limit after that is slowed
   further on the final motion without solving it again, so the path stays the same and only the
   time grows. In the same way the hand slows to at most 0.1 m/s in the last 3 cm before it
   touches the product at a grasp. An episode whose limits cannot be met is kept and fails the rule
   `joint_torque`. This produces the `tmap` time map.
10. **Home transitions.** Between home and the edge of the window the arms move in a smooth
    joint-space transition that stays clear of the counter, the product and the other hand. The
    base follows slowly and returns to its start pose after the window.
11. **Head.** The head aims the ZED camera at the working hand.
12. **Product.** The product is moved onto the output steps. While carried it is attached to the
    robot hand (`obj_carrier` says which one). After a release it settles onto its nearest
    stable face.

The trajectories are a kinematic reference that respects the robot's hardware limits (steps 8 and
9). They are still kinematic: contact forces are not modelled, and they were not executed on a
robot. Whether the grasps hold under contact, friction and the actuator limits is tested in a
separate stage, a physics simulation with a learned controller; the episodes that pass it will be
published in a later release. What a kinematic retargeting does and does not determine about a
five-finger grasp: [Hands and grippers](../README.md#hands-and-grippers).

## Robot-side check

Every released episode is labelled by an automatic check of the robot motion, computed with the
robot's collision meshes and the product mesh. No episode is left out: an episode fails the check
when any of these hold, and the ids of the rules it fails are recorded with it
(`PREFIX_obj.json -> episodes[<episode_id>] -> check`, `check_failed` in the LeRobot episodes
metadata).

| rule id | check | condition |
|---|---|---|
| `finger_self_collision` | finger self-collision | fingers of one hand interpenetrate by more than 3 mm for 3 or more consecutive steps |
| `finger_speed` | finger speed | a finger joint changes by more than 25° in one step |
| `touch_before_grasp` | touch before the grasp | a hand is more than 5 mm inside the product for 3+ steps up to 6 frames before the episode's first grasp (phase 0) |
| `touch_after_release` | touch after the release | a hand is more than 5 mm inside the product for 3+ steps from 3 frames after its last release |
| `counter` | counter | a hand or wrist is more than 10 mm below the counter top for 3+ steps |
| `hand_overlap` | hand overlap | the two hands overlap by more than 5 mm for 3+ steps |
| `idle_hand` | idle hand | the hand that never holds the product comes within 3 mm of the working hand or arm for 3+ steps |
| `arm_branch` | arm branch | an arm joint turns by more than 90° while the wrist barely moves |
| `arm_speed` | arm joint speed | an arm joint moves faster than its actuator's no-load speed for 2 or more consecutive steps (J1–J3 3.37 rad/s, J4–J6 6.00 rad/s, J7 3.42 rad/s, from the manufacturer's actuator specifications) |
| `base_acceleration` | mobile base acceleration | the base acceleration, smoothed over 0.25 s, exceeds 0.5 m/s² (or 1.5 rad/s² in yaw) for 5 or more consecutive steps (the swerve-drive controller's limits) |
| `steering_rate` | steering rate | a swerve module's steering angle changes faster than its actuator's no-load speed (11.7 rad/s) for 2 or more consecutive steps |
| `product_in_hand` | product in hand | the carried product is more than 30 mm from the robot hand mesh while it moves, for 3+ steps |
| `product_path` | product path | right after a grasp or right before a release (the first and last 15 steps of each carry) the product in the robot hand is more than 30 mm from the human product path for 5+ steps |
| `grasp_contact` | grasp contact | no grasp was found in which thumb and fingers reach the product surface without going into it |
| `joint_torque` | joint torque and speed limits | the re-timing (step 9), which keeps the arm joint speeds, the arm joint torques (gravity plus the motion's inertial torque, within the actuators' peak torques) and the base motion within the limits above, could not meet them within its slow-down budget |

Result on the 111 released episodes:

| | episodes |
|---|---|
| released | 111 |
| pass the check | 102 |
| fail the check (the `rejected` split) | 9 |
| fail `joint_torque` | 0 |
| fail `product_path` | 5 |
| fail `hand_overlap` | 2 |
| fail `touch_after_release` | 2 |
| fail `grasp_contact` | 1 |
| fail `idle_hand` | 1 |
| fail `arm_branch` | 1 |
| fail `product_in_hand` | 0 |

No episode fails the other rules. An episode can fail several rules, so the rule counts add up to
more than 9. The time splits of the passing episodes are train 77, val 11 and test 11; 3 fall on a
block boundary and are in no split.

## Figures

| | released (111 episodes) | passing (102 episodes) |
|---|---|---|
| output steps at 20 fps | 35,650 | 32,448 |
| language tasks | 12 | 12 |

* **Steps per episode:** 207 / 300 / 521 (min / median / max).
* **Speed:** re-timed to stay within the joint speed, torque, base and steering limits (step 9);
  `source_frame` maps every step to its human frame.
* **Product:** the released product path rides in the robot hand, so between grasp and release it
  follows what the robot can reach. Where the robot picks the product up and puts it down it has to
  match the human: a passing episode has no run of 5 or more steps, within the first or last 15
  steps of a carry, in which the product is more than 30 mm from the human product path (rule
  `product_path`). The per-episode deviations are in `PREFIX_obj.json -> track`.
* **Size:** raw outputs 15 MB, LeRobot 17 MB (v3.0) / 22 MB (v2.1).
