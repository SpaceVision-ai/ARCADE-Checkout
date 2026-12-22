# Unitree G1 + Dex3-1 retargeting

The G1 data is **whole-body**: legs, waist, arms and the two three-finger Dex3-1 hands of a Unitree G1
(29 body joints) are solved together, with the pelvis free to move. The robot stands where the shopper
stood, **on a 0.05 m step in front of the counter** ([The step](#the-step)), keeps both feet in
place, and **holds its trunk the way the shopper does**: the torso tilt and the pelvis heading follow
the shopper's trunk ([Posture](#posture)). The product keeps the path it took in the human data, and
each hand is moved onto a grasp planned on the product for every interval in which the shopper holds
it. The motion is slowed where the robot's joint speed and torque limits require it.

The solver that produced these trajectories is not part of this repository. This page describes the
method and how the data was checked. The code here reads, checks and exports the released data
(`arcade_retarget.export_lerobot`, `arcade_retarget.g1_dex3`, `tests/test_g1_sample.py`).

## Inputs

From the ARCADE-Checkout-Human 1.1.0 release, the same human data as the FFW-SH5 and UR10e datasets
(`g1_dex3_ik.json -> release`), per episode:

* **Product:** pose trajectory, measured size and shape (box or cylinder), and mesh.
* **Shopper:** the holding intervals of each hand, and per frame the wrist, the thumb, index and
  middle fingertips, the shoulders, elbows and hips.
* **Counter:** the counter top (`z = 0` of the counter frame), its footprint and its near edge. The
  floor is assumed to be 0.80 m below the counter top.
* **Robot:** Unitree `g1_29dof_with_hand_rev_1_0` ([retarget/unitree_g1_dex3](../retarget/unitree_g1_dex3/README.md)).

Every episode that passes the check of the human data is retargeted and released: 111 episodes.

## The step

The G1 is about 1.3 m tall, and the counter top is 0.80 m above the floor: the counter top is at the
robot's waist (its pelvis is about 0.76 m up), and the shopper's hands work at the height of the
robot's chest and head. The data puts the robot on a low step, 0.05 m high, in front of the counter.

* The step height was chosen once for the whole dataset; it is not tuned per episode.
* It is recorded in the data: `g1_dex3_ik.json -> stand` and `meta/arcade.json -> stand` hold the
  `height` and the footprint of the step (`x0, x1, y0, y1`, counter frame).
* Robot world: floor `z = 0`, top of the step `z = 0.05`, counter top `z = 0.80`. The feet are on
  the step, and the pelvis pose in the LeRobot state is in this frame.
* The step is part of the data, not of the robot description. A simulation or a robot cell that
  replays the trajectories needs a step of this height, or a counter 0.05 m lower.

Release 1.1.0 used a 0.35 m step. It kept the arms low (upper arm 39° from hanging in the median),
but from that height the robot had to fold its legs and trunk over the counter to reach the products:
on that step its trunk is tilted about 35° in the median, and the waist often rests against its joint limits. That is
not a posture a humanoid should work in, and the check of 1.1.0 did not test posture.

## Posture

The trunk follows the shopper: the tilt of the torso and the heading of the pelvis are tasks of the
whole-body solution, taken from the shopper's trunk in the same frame. In this release
the robot's trunk is tilted 4° from upright in the median (the shopper's: 6°).

The price is paid by the arms. An upright robot of this height reaches the shopper's hand positions
with raised arms: the upper arm is 69° from hanging in the median, against the shopper's 24°, and
above horizontal in 20 % of the steps. We take a raised arm to be the more natural way for a short
humanoid to work at this counter than a folded body, and do not count it as a defect.

The posture is checked ([Robot-side check](#robot-side-check)), and it is not solved everywhere:
52 of the 111 episodes still fail `joint_limit_dwell`, a joint resting against its limit for more than
2 s. A knee is such a joint in 37 of them (the legs stand almost straight), a wrist in 29 and an ankle
in 21. These episodes are released and labelled, like every episode that fails a rule.

## Steps

1. **Grasp plan.** For each hold, the Dex3-1 hand alone (wrist pose and 7 finger joints) closes on
   the product's box or cylinder in opposition: the thumb, index and middle fingertips on the surface,
   the index and middle fingers across the product from the thumb, finger pads facing the surface, and
   no hand point inside the product or below the counter top. The grasp is planned near the human
   grasp: the shopper gives the grasp centre, the side of the thumb and the wrist direction. Further
   candidates move the grasp toward the product's centre, because a three-finger pinch near one end
   of a long box twists out.
2. **Grasp choice.** The candidates are ranked with a short simulated carry: the hand is moved
   along the product's path with the product free, and candidates that keep it rank first. The
   trajectory uses the best-ranked candidate whose motion passes the robot-side check. In a
   hand-over the two grasps are chosen together and kept apart. This ranking is a planning step;
   its outcome is not released as a validation result.
3. **Holds.** A hand's hold runs from its grasp to its release. In a hand-over the two holds
   overlap: the receiving hand's hold starts when the human hand first touches the product.
4. **Product path.** The product follows the human product path. While a hand holds it, the path
   is lightly smoothed, and the change fades in and out at the ends of the hold, so the pick-up and
   set-down poses stay as in the human data. Outside holds the path is unchanged.
5. **Whole-body IK** (free-floating G1). The tasks are:
   * during a hold, the fingertips, the wrist and points on the hand follow the planned grasp as it
     moves with the product;
   * on the approach, the hand comes in from a stand-off outside the product;
   * outside holds, the fingertips follow the shopper's (smoothed);
   * both feet stay where they are, on the step;
   * the centre of mass stays inside the support area of the two soles;
   * the torso tilt and the pelvis heading follow the shopper's trunk ([Posture](#posture)), plus a
     weak task toward a rest posture.

   Joints keep their URDF position limits, and joint speeds are capped.
6. **Clearances.** The forearms and hands are kept away from each other and from the torso, pelvis
   and legs. The arms (the upper arm beyond 5 cm from the shoulder joint, the forearm and the hand)
   are kept outside the convex hulls of the torso, waist and pelvis, measured as a signed distance so
   that an arm that has gone in is pushed back out; the robot is kept out of the counter; the hands are kept out of the product outside
   their own holds; the pelvis, torso and knees stay behind the near edge of the counter
   (`g1_dex3_ik.json -> counter_edge`).
7. **Hand-over timing.** Shoppers pass the product while it is still moving. Around the second
   hand's grasp the timeline is slowed.
8. **Hardware limits.** The limits are those of the robot description and of the manufacturer's
   motor and hand specifications; where two sources disagree, the smaller value is used (for example
   35 N·m for the waist roll and pitch and the ankles, and 0.49 / 0.86 N·m for the Dex3-1 finger
   joints). Where the shopper's timing would take a joint over its speed or over its peak torque
   (whole-body inverse dynamics with the ground forces at the soles and the weight of the held
   product), or would move the balance point out of the soles, the timeline is slowed there, up to 8
   times; the path stays the same and only the time grows. Over the dataset the robot takes 2.3 times
   as many steps as the source frames it covers. Each hold's grasp, and how hard the fingers close on
   it, is chosen at the Dex3-1 finger torques with an estimated product mass (0.53 kg for the 500 ml
   bottles, 0.10 to 0.18 kg for the boxes) and a friction coefficient of 0.5; the hand that takes the
   product in a hand-over may come from below, palm up. Masses and friction are assumptions, not
   measurements.

## Robot-side check

Every released episode is labelled by an automatic check in three groups of rules: contact and
grasp, the robot's hardware limits, and posture. An episode fails a rule when its condition holds for
3 steps in a row (2 for `arm_body_penetration`, `joint_limit`, `joint_speed_spec`, `joint_torque` and
`self_collision`; the posture rules have their own durations; all contact checks use the robot
meshes); a shorter excursion is recorded in the per-episode extremes but does not fail the episode.
Rules about the path (contact, penetration, the product in the hand) count the steps before the
slow-down, so slowing an episode down does not make it fail; rules about speed, torque, balance and
grip force count the released steps. The ids of the rules an episode fails are recorded with it
(`g1_dex3_obj.json -> check`, `check_failed` in the LeRobot episodes metadata).

Contact and grasp:

| rule id | check | fails when |
|---|---|---|
| `not_gripping` | grip | the shopper holds the product but the robot hand does not grip it: the thumb and a finger are not both within 25 mm of the surface, on sides at least 120° apart, with the product between them |
| `no_contact` | contact | the shopper's fingertips touch the product but the robot's do not |
| `hand_in_product`, `hand_in_product_before_grasp`, `hand_in_product_after_release` | hand in product | a hand more than 5 mm inside the product while holding, while approaching or while retreating |
| `counter` | counter | a robot link more than 10 mm inside the counter |
| `hand_contact` | hands | the forearm and hand meshes of the two arms within 4 mm of each other |
| `arm_body_contact` | arm–body | a forearm or hand mesh within 4 mm of the torso, pelvis or legs |
| `arm_body_penetration` | arm–body | an arm mesh (upper arm, forearm or hand) more than 5 mm inside the convex hull of the torso, waist or pelvis, 2 steps in a row |
| `joint_speed` | speed | a joint over the solver's speed cap: 3.0 rad/s for leg, waist and arm joints, 5.0 rad/s for hand joints |
| `balance` | balance | the centre of mass outside the support polygon of the feet |
| `foot_slide` | feet | a stance foot slides more than 5 mm in a step, or over the whole episode a foot moves more than 10 mm from its place |

Hardware limits:

| rule id | check | fails when |
|---|---|---|
| `joint_limit` | range | a joint more than 0.5° beyond its URDF range |
| `joint_speed_spec` | speed | a joint faster than its motor allows |
| `joint_torque` | torque | a joint over its peak torque: whole-body inverse dynamics with the ground forces at the corners of the soles and the weight and acceleration of the held product |
| `ground_force` | balance | no ground forces at the soles can carry the motion: the balance point leaves the soles, or the floor would need a friction coefficient above 0.5 |
| `foot_moves` | feet | a foot more than 5 mm from where it stood or tilted more than 2° |
| `self_collision` | self-collision | the robot's collision meshes intersect: arm (beyond the upper arm) and trunk, arm and arm, arm and leg, leg and leg |
| `grip_force` | grip | the Dex3-1 fingers cannot press hard enough to hold the product's weight and acceleration by friction |
| `product_moves_in_hand` | in-hand motion | the held product turns more than 60°/s or moves more than 100 mm/s against the palm: the hand would have to re-grip while carrying |

Posture, against the shopper's own body in the same frame:

| rule id | check | fails when |
|---|---|---|
| `joint_limit_dwell` | joint limits | a leg, waist or arm joint stays within 2° of its limit for more than 2 s (a limit the joint rests at in its rest posture does not count) |
| `trunk_lean` | trunk | the trunk leans more than 15° further than the shopper's for more than 0.5 s |
| `trunk_twist` | trunk | the shoulders are turned against the hips more than 30° further than the shopper's for more than 0.5 s |
| `arm_flip` | arms | an arm joint turns at least 60° more than the shopper's own arm and hand within 0.25 s while the wrist moves no more than 5 cm |

`g1_dex3_obj.json -> check` also holds per-episode extremes of these measurements
([FORMAT.md](FORMAT.md#unitree-g1--dex3-1)).

Result on the 111 released episodes:

| | episodes |
|---|---|
| released | 111 |
| pass the check | 47 |
| fail the check (the `rejected` split) | 64 |
| fail `joint_limit_dwell` | 52 |
| fail `product_moves_in_hand` | 35 |
| fail `hand_in_product` | 13 |
| fail `self_collision` | 10 |
| fail `not_gripping` | 6 |
| fail `joint_torque` | 5 |
| fail `ground_force` | 5 |
| fail `hand_in_product_after_release` | 2 |
| fail `counter` | 2 |
| fail `foot_slide` | 1 |
| fail `hand_in_product_before_grasp` | 1 |
| fail `no_contact` | 1 |

An episode can fail several rules, so the rule counts add up to more than 64. By group: 64 episodes
pass every contact, grasp and hardware rule, 59 pass every posture rule, and 47 pass both.

What still fails, and why:

* **Joints resting against a limit** (`joint_limit_dwell`, 52 episodes): mostly the knees of the
  almost straight legs, then wrists and ankles ([Posture](#posture)).
* **The product moving in the hand** (`product_moves_in_hand`, 35 episodes, 28 of them episodes in
  which both hands handle the product): the product keeps the human path, and around a hand-over the
  shopper turns it inside the hand faster than a three-finger hand can follow without re-gripping.

## Figures

| | released (111 episodes) | passing (47 episodes) |
|---|---|---|
| task kinds: `pass` / `both_hands` / `one_hand` | 54 / 14 / 43 | 17 / 3 / 27 |
| output steps at 20 fps | 28,840 | 9,167 |

* **Language tasks:** 12 (11 among the passing episodes), from the robot's own holds.
* **Steps per episode:** 128 / 245 / 568 (min / median / max).
* **Episode span:** each episode covers the human episode's core window only (the segmented
  handling, without the lead-in and tail context), slowed where the hardware limits require it.
* **Splits of the passing episodes:** train 33, val 5, test 7, with 2 boundary episodes in none
  of them.
* **Size:** raw outputs 9 MB, LeRobot 15 MB (v3.0) / 20 MB (v2.1).

Not included: contact forces, and walking (the robot never steps). The product follows the human
product path, not the robot hands. In a hand-over, two position-controlled hands hold one rigid
product; a real hand-over needs force control, which the IK does not model. The trajectories are
kinematic references within the hardware limits above: no physics validation is part of this release,
and they were not executed on a robot.
