<div align="center">

# ARCADE-Checkout

**Real checkout work by people, captured with no teleoperation and nothing to wear,<br>
reconstructed in 3D and retargeted to the robot you use.**

Already on three: a dexterous humanoid, two industrial arms and a whole-body humanoid, as LeRobot datasets.<br>
3D hands, body and product 6-DoF, and every grasp, release and hand-over between the two hands, labelled to the frame.

[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE) [![Data: CC BY-NC 4.0](https://img.shields.io/badge/data-CC%20BY--NC%204.0-lightgrey.svg)](LICENSE-DATA) [![release 1.1.2](https://img.shields.io/badge/release-1.1.2-green.svg)](docs/DATASETS.md) [![python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](https://www.python.org/) [![LeRobot v3.0 and v2.1](https://img.shields.io/badge/LeRobot-v3.0%20%C2%B7%20v2.1-orange.svg)](https://github.com/huggingface/lerobot)

**[① Try the free sample](https://huggingface.co/SpaceVision-AI)** &nbsp;→&nbsp; **② Check it your way** &nbsp;→&nbsp; **[③ License the full dataset: 30+ products and growing](#from-free-sample-to-licensed-dataset)**

<img src="robots/docs/media/human_vs_robot.webp" width="100%" alt="A recorded shopper passes a box from the left hand to the right hand; the same episode retargeted to the FFW-SH5 robot">

<sub>Left: a recorded shopper picks up a box with the left hand and passes it to the right hand, as 3D body,
hands and product pose. Right: the same episode on the ROBOTIS FFW-SH5 humanoid, from the released joint trajectories.</sub>

</div>

## In 30 seconds

| 114 | 3 | 30+ | 10+ | 4,600+ |
|:---:|:---:|:---:|:---:|:---:|
| episodes in the free sample,<br>111 pass the quality check | robots, built from<br>the same human release | products in the licensed<br>dataset (5 in the sample) | people in the licensed<br>dataset (1 in the sample) | episodes in the licensed<br>dataset, growing ([license it](#from-free-sample-to-licensed-dataset)) |

| | |
|---|---|
| **What it is** | People handling products at a self-checkout counter, reconstructed in 3D: body, both hands (21 landmarks each), the product's 6-DoF pose, and every grasp, release and hand-over, to the frame.<br>Filmed by four fixed cameras, with nothing to wear. |
| **What is different** | • **The real task** at its real pace, not a teleoperated stand-in<br>• **Natural two-handed motion**: half of the episodes pass the product between hands<br>• **One human recording, many robots**: the same episodes are already retargeted to three very different robots, and to yours on order<br>• **Every episode carries an automatic check**: nothing is hidden |
| **What you can do today** | Load the robot data with the stock LeRobot tools in one line ([Hugging Face](https://huggingface.co/SpaceVision-AI), gated, CC BY-NC 4.0), or look at the samples in this repository |
| **What we do for you** | Record your products at your counter, and retarget the demonstrations to your robot: you do not have to rebuild our robot setup ([work with us](#work-with-us)) |

## Why it is useful

### 1 · Real checkout handling, captured without teleoperation

- **Teleoperation does not scale**, and ordinary human video has no 3D and no robot actions.
- **Here a person does the checkout work itself**: picks a product up, turns it over, passes it from one hand to the other and puts it down, one product after another.
- **Nothing to wear**: no headset, gloves or markers.
- **Natural timing**: reach, grasp and release keep their natural timing, and both hands are used the way people use them.

### 2 · One human recording, many robots

- **Each recording is reconstructed once**, then retargeted.
- **Three robots that share almost nothing**, all built from the same human release:
  - **ROBOTIS FFW-SH5**: a mobile humanoid with 20-joint dexterous hands
  - **UR10e + Robotiq 2F-140**: two fixed industrial arms with parallel grippers
  - **Unitree G1**: a whole-body humanoid with three-finger hands, holding its trunk the way the shopper does
- **37 episodes pass the check on all three robots.**
- **Adding a robot means another retargeting**, not another recording.
- **Every robot step keeps the session frame** of the human frame it came from.

<table>
<tr>
<td width="50%"><img src="robots/docs/media/ur10e_human_vs_robot.webp" width="100%" alt="The recorded shopper and the same episode on two UR10e arms with Robotiq 2F-140 grippers"></td>
<td width="50%"><img src="robots/docs/media/g1_human_vs_robot.webp" width="100%" alt="The recorded shopper and the same episode on the Unitree G1 humanoid with Dex3-1 hands"></td>
</tr>
<tr>
<td><sub>The same recordings on two UR10e arms with Robotiq 2F-140 grippers (<a href="robots/docs/RETARGETING_UR10E.md">how</a>)</sub></td>
<td><sub>and on the Unitree G1 with Dex3-1 hands, its trunk following the shopper's (<a href="robots/docs/RETARGETING_G1.md">how</a>)</sub></td>
</tr>
</table>

> **Unitree G1, rebuilt in 1.1.2.** In release 1.1.0 the G1 stood on a 0.35 m step and folded its legs and trunk over the counter. It now stands on a 0.05 m step and its trunk follows the shopper's; the price is raised arms. The check now covers the robot's hardware limits and its posture, which the 1.1.0 check did not: 47 of 111 episodes pass. Not solved yet: in 52 episodes a joint (mostly a knee) rests against its limit for more than 2 s, and in 35 the product turns in the hand faster than the hand can follow, mostly in hand-overs ([details](robots/docs/RETARGETING_G1.md#robot-side-check)).

### 3 · Checked, honest data

- **Every episode is released with the result of an automatic check**, for the human data and for each robot (`check_passed`, `check_failed` with the rules it fails).
- **Training splits use the passing episodes**; the others stay in the files so you can see what fails and why.

### What you get

| | |
|---|---|
| **per frame** | 3D body (23 joints), 21 landmarks per hand, wrist pose, product 6-DoF and its agreement with the camera masks |
| **per episode** | grasp, release and hand-over events; per-hand holding and carrying intervals; a language task; the check result |
| **per release** | product meshes, time splits without leakage, LeRobot v3.0 and v2.1, raw outputs |

## From free sample to licensed dataset

**This release is a free sample of a much larger dataset that you can license today.**
Check the sample with your own tools. If it fits your work, write to us: before you decide, we send the licensed data's product list,
its counts and check results, and preview episodes from it.

| ① Try the free sample | ② Check it your way | ③ License the full dataset |
|---|---|---|
| 114 episodes on [Hugging Face](https://huggingface.co/SpaceVision-AI) and in this repository, free for non-commercial research | same layout, same checks and same robots as the licensed data: load it with LeRobot, replay it, read every check result | **30+ products, 10+ people, 4,600+ episodes, and growing**; **research license from $2,000**, RGB video and camera calibration included; volume and format agreed with you: **[contact us](mailto:contact@space-vision.ai?subject=ARCADE-Checkout%20license)** |

| | free sample (release 1.1.2) | **licensed dataset** |
|---|---|---|
| **recordings** | 1 session | **360+ recordings** |
| **people** | 1 shopper | **10+ people** |
| **products** | 5 | **30+**, more added over time |
| **episodes** | 114 (111 pass the quality check) | **4,600+**, each with its automatic check |
| **robots** | FFW-SH5, two UR10e + 2F-140, G1 + Dex3-1 | the same three, or **your robot**, retargeted per order |
| **license** | CC BY-NC 4.0, gated access | **research license from $2,000**: the recordings processed so far, as they are today (3D hands, body, product 6-DoF and frame-level labels, and the robot trajectories computed so far, each episode with its check) |
| **RGB video and camera calibration** | not released | **included for research use** (RGB de-identified) |
| **use** | non-commercial research | use in your publications and release models trained on it (citing ARCADE-Checkout); the data and labels derived from it may not be redistributed |
| **other licenses** | — | **consortium license**: shared among the members of a research consortium for the project period · **company evaluation license**: time-limited internal evaluation, credited toward a commercial license |
| **quoted separately** | — | commercial use, custom datasets (your products, site, robot or volume), and our reconstruction and retargeting models |
| **before you buy** | everything in this repository | product list, counts and check results of the licensed data, and preview episodes, on request |

- **A dataset that keeps growing**: new sessions and products keep being added. The research license covers the recordings processed when you license; later additions are agreed with you.
- **Volume and format agreed with you**: which products, which robots, LeRobot v3.0 or v2.1, raw outputs, RGB video and camera calibration.
- **Your products, your counter, your robot**: we also record and retarget to order.

## Your robot, not ours

- **Robots differ** in reach, hands, mounting and base, so a dataset made for one robot is hard to use on another.
- **You do not have to match our setup: we adapt the data to yours.**
- **The three robots in this release show the range**, each retargeted from the same human recordings, with its own robot-side check:

| robot | adapted as |
|---|---|
| FFW-SH5 | a mobile base with a fixed lift and elbow limits |
| two UR10e | two fixed arms re-timed toward their joint limits |
| G1 | a humanoid that keeps its feet in place and holds its trunk like the shopper, slowed to its joint limits |

**To get the demonstrations on your robot:**

| you send us | you receive |
|---|---|
| • its description (URDF)<br>• how it stands at the counter (mount, base, counter height) | • the same episodes as joint trajectories for your robot<br>• in LeRobot format, each with its check |

## Get the data

| you want to … | how |
|---|---|
| **use the data for non-commercial research** | request access on [Hugging Face](https://huggingface.co/SpaceVision-AI) (gated access, [CC BY-NC 4.0](LICENSE-DATA)) |
| **license the full dataset** (30+ products, 10+ people, growing, from $2,000), evaluate it for a product, get data for your own site or robot, or you are not sure your use is non-commercial | write to [contact@space-vision.ai](mailto:contact@space-vision.ai?subject=ARCADE-Checkout) with:<br>• your company<br>• your robot (and whether you have its URDF)<br>• what you want to use the data for<br>([work with us](#work-with-us)) |

| | this release (public) | licensed data |
|---|---|---|
| **recording** | one session in our lab, 5 products<br>one shopper: a SpaceVision AI employee who consented to being recorded and to the release; no images of the person are released | the [licensed dataset](#from-free-sample-to-licensed-dataset): 30+ products, 10+ people, 360+ recordings, growing; recorded to order: more people, more products and sessions, your site or counter |
| **size** | 114 episodes, 7.5 min of unique session time (the episodes overlap in time) | 4,600+ episodes, growing; volume and format agreed with you |
| **robots** | FFW-SH5, dual UR10e + Robotiq 2F-140, G1 + Dex3-1 | these, or your robot |
| **license** | CC BY-NC 4.0, gated access | research license from $2,000 (RGB video and camera calibration included, use in publications); commercial use quoted separately |

### Who it is for

- **Robot foundation-model and policy teams**: human and robot trajectories of the same episodes, linked step by step through `source_frame`.
- **Humanoid, dexterous-hand and cobot makers**: the same human motion on robots like yours.
- **Simulation and synthetic-data teams**: real motion and product meshes to seed synthetic data.
- **Research labs**: frame-level grasp, release and hand-over labels.

---

<sub>**Reference** · [Repository](#what-is-in-this-repository) · [Start here](#start-here) · [Full datasets](#get-the-full-datasets) · [Episodes](#what-happens-in-an-episode) · [Checks](#every-episode-is-released-with-its-check) · [What you can use](#what-you-can-use-today) · [Key figures](#key-figures) · [Method](#how-the-data-is-made) · [License](#citation-and-license) · [Work with us](#work-with-us)</sub>

## What is in this repository

```
ARCADE-Checkout/
├── docs/                 datasheets, glossary
├── human/                human data: reader, validator, renderers (pip package arcade-human)
│   ├── samples/          4 episodes in the release format, with their product masks
│   └── docs/             format, coordinate frames, method
├── robots/               robot data: LeRobot exporter, robot description fetchers, renderer (pip package arcade-retarget)
│   ├── samples/          3 episodes per robot: LeRobot v3.0 and v2.1, raw outputs
│   ├── retarget/         one folder per robot: fetches its description from the maker's repository
│   │   ├── robotis_ffw_sh5/
│   │   ├── universal_robots_ur10e_robotiq_2f140/
│   │   └── unitree_g1_dex3/
│   └── docs/             formats, retargeting methods
└── data/                 the full datasets, once downloaded from Hugging Face (not in git)
```

<sub>Every path in this file is relative to the repository root.</sub>

## Start here

**Every dataset ships a small sample in the exact release format** (4 human episodes; 3 episodes on
every robot), so one clone is enough:

```bash
git clone https://github.com/SpaceVision-AI/ARCADE-Checkout.git && cd ARCADE-Checkout
pip install -e ./human -e ./robots      # both packages; LeRobot users need neither
```

| you want to … | first step | time |
|---|---|---|
| **train or evaluate a robot policy** | [robots → Load the sample with LeRobot](robots/README.md#load-the-sample-with-lerobot) (the call is below) | 5 min |
| **study human hand–object motion**, or retarget it to your own robot | [human → Try it on the sample](human/README.md#try-it-on-the-sample): `arcade-human info human/samples/arcade_human_sample` | 2 min |
| **check the exact fields** | [human data format](human/docs/FORMAT.md) · [robot data format](robots/docs/FORMAT.md) | 10 min |
| **decide whether ARCADE fits your project** | [datasheets](docs/DATASETS.md), then the tables below | 5 min |

**Train or evaluate a robot policy, first step:**

```python
LeRobotDataset("local/arcade_ffw_sh5", root="robots/samples/lerobot_ffw_sh5_v3.0", episodes=[0])   # the passing sample episode
```

The same call loads the passing episode of the other robot samples: `root="robots/samples/lerobot_ur10e_2f140_v3.0"` for the dual UR10e,
`root="robots/samples/lerobot_g1_dex3_v3.0"` for the G1.

## Get the full datasets

- **Where**: [SpaceVision AI on Hugging Face](https://huggingface.co/SpaceVision-AI), with gated access.
- **Access**: request access on a dataset's page, then log in once with `hf auth login` (`pip install huggingface_hub`).
- **Download into `data/`** at the repository root. Git ignores it, and the examples in this repository use these paths.
- **Version**: the Hugging Face datasets are at 1.1.0 (Human, UR10e), 1.1.1 (FFW-SH5) and 1.1.2 (G1). The version of a download is in
  `meta/info.json -> release_version` (human) and `meta/arcade.json -> retarget.version` (robots: the human release they were built from).

| dataset | on Hugging Face | download into | contents |
|---|---|---|---|
| **human** | [ARCADE-Checkout-Human](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-Human) | `data/ARCADE-Checkout-Human` | `data/`, `meta/`, `objects/` (40 MB); `segmentation/`: the masks for every episode, one zip per episode (430 MB) |
| **ROBOTIS FFW-SH5** | [ARCADE-Checkout-FFW-SH5](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-FFW-SH5) | `data/ARCADE-Checkout-FFW-SH5` | LeRobot v3.0 (`data/`, `meta/`) and the raw outputs (`raw/`) |
| **Dual UR10e + Robotiq 2F-140** | [ARCADE-Checkout-UR10e](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-UR10e) | `data/ARCADE-Checkout-UR10e` | the same layout |
| **Unitree G1 + Dex3-1** | [ARCADE-Checkout-G1](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-G1) | `data/ARCADE-Checkout-G1` | the same layout |

```bash
hf download SpaceVision-AI/ARCADE-Checkout-Human --repo-type dataset --local-dir data/ARCADE-Checkout-Human \
    --exclude "segmentation/*"                    # leave out --exclude to get the masks too
hf download SpaceVision-AI/ARCADE-Checkout-G1 --repo-type dataset --local-dir data/ARCADE-Checkout-G1   # likewise FFW-SH5, UR10e

arcade-human info data/ARCADE-Checkout-Human
```

**Straight from the Hub.** LeRobot can also load a robot dataset straight from the Hub, without `data/`. LeRobot 0.3.x gets
the v2.1 copy of the same dataset:

```python
from lerobot.datasets.lerobot_dataset import LeRobotDataset, LeRobotDatasetMetadata
meta = LeRobotDatasetMetadata("SpaceVision-AI/ARCADE-Checkout-G1")
a, b = map(int, meta.info["splits"]["train"].split(":"))       # the train split: passing episodes only
ds = LeRobotDataset("SpaceVision-AI/ARCADE-Checkout-G1", episodes=list(range(a, b)))
```

> [!IMPORTANT]
> Without `episodes=`, LeRobot loads every episode, the rejected ones included.

## What happens in an episode

**An episode is one product handled at the counter**, from its first grasp until both hands have
released it, with some context before and after. The human data labels it per hand:

* **`grasp` and `release` events**: the instants a hand takes and lets go of the product.
* **Holding interval** (`holding`): from the hand's grasp to its release, so during a hand-over
  both hands hold.
* **Carrying interval** (`carrying`), a rule per hand: the frames in which the reconstructed product is tied
  to that hand (`object/state` 1 = left, 2 = right).
  * It runs from the contact instant fitted near its grasp or hand-over to the one near its release or hand-over.
  * In a hand-over the product passes from the giving hand's interval to the receiving hand's at one frame.
  * In a both-hands hold both hands hold while the product stays tied to one of them.

### Four phases per hand

- **From the holding intervals each hand is, at every frame, in one of four phases.**
- **The episode's first grasp** is the start of its first holding interval inside `core_window` (the segmented action).
  In a few episodes the lead-in context starts while a hand still holds the product from a neighbouring
  handling, and that hold is not the episode's grasp.
- **The last column applies to the FFW-SH5 data only**: it is the robot that follows the shopper's hands frame by frame.

| phase (per hand) | when | what the hand does | FFW-SH5 only |
|---|---|---|---|
| **0. before the grasp** | until 6 frames before the episode's first grasp | moves toward the product | the robot leaves its home pose; where needed, its wrist path is shifted so the hand clears the product and the counter |
| **1. just before the grasp** | the last 6 frames before the episode's first grasp | arrives at the product | the fingers that would touch the product early open just enough to stay off it, and the hand slows down in the last few centimetres |
| **2. hold** | the hand's holding interval | holds the product, from its grasp to its release. During a hand-over both hands are in this phase | the fingers are on the product surface, thumb opposite the fingers; the product is attached to the robot hand that carries it, and that hand keeps its grasp until the shopper re-grips, when the robot re-grips too |
| **3. after** | after the episode's first grasp, outside the hand's holding interval | does not hold: it waits for a hand-over, has passed the product on, or has put it down | at a release the fingers peel off and the hand lifts away before it retreats; after the last release the robot returns to its home pose |

- **The robot data uses the same phases.** The last two values of `observation.environment_state` are
  `left_holding` and `right_holding`: 1 while that robot hand, arm or gripper holds the
  product, and both 1 during a hand-over. The meaning is the same on all three robots.
- **Every step traces back to the human data**: `source_frame` gives the session frame of every step.

### Example

A hand-over in the samples (`J03826_left`, a bottle passed from the left hand to the right hand), from
`interaction/<hand>/holding` in the human sample and from `left_holding`, `right_holding` and
`source_frame` in the FFW-SH5 sample ([code](robots/README.md#load-the-sample-with-lerobot)):

| hand | human frames (168) | FFW-SH5 steps (429) |
|---|---|---|
| left (picks up, passes) | 0: 0–37 · 1: 38–43 · 2: 44–113 · 3: 114–167 | 0: 0–137 · 1: 138–153 · 2: 154–310 · 3: 311–428 |
| right (takes over, puts down) | 0: 0–37 · 1: 38–43 · 3: 44–58 · 2: 59–127 · 3: 128–167 | 0: 0–137 · 1: 138–153 · 3: 154–198 · 2: 199–338 · 3: 339–428 |

- **Both hands hold during the hand-over**: human frames 59–113, robot steps 199–310.
- **Which of the two hands the product moves with** is the carrying interval (human `interaction/<hand>/carrying`; FFW-SH5 raw
  outputs `obj_carrier`).
- **Whether the product changes hands is a property of the episode**, not a phase: `task_kind` and the language task record it.
- **The holds are the robot's own**: on the UR10e arms and the G1 a grasp is planned per hold, and the raw outputs keep each hold
  as a run of steps (`PREFIX_obj.json -> holding`).

### How the three robots differ

All three robot datasets come from the same human episodes, but the robots do not follow the shopper in the same way:

| robot | hands | how it follows the shopper | timing |
|---|---|---|---|
| **FFW-SH5** | 20-joint five-finger hands | the hands follow the shopper's hand pose and finger shape frame by frame, with the fingers solved onto the product while holding; the product is attached to the robot hand while carried | re-timed to stay within the joint speed, torque, base and steering limits |
| **Two UR10e** | parallel-jaw grippers | nothing follows the shopper frame by frame: a grasp is planned per hold on the product and the arm tracks the product | re-timed toward joint velocity and acceleration limits, which makes it the slowest of the three |
| **G1** | three-finger hands | the approach follows the shopper's fingertips, and a grasp is planned per hold near the human grasp; the product keeps the human path, lightly smoothed while held | slowed to stay within the joint speed and torque limits and around hand-over grabs, with its feet fixed on a 0.05 m step and its trunk following the shopper's |

The full comparison, and what a kinematic retargeting does and does not determine about a grasp: [robots → Hands and grippers](robots/README.md#hands-and-grippers).

## Every episode is released, with its check

**We show our rejects: no episode is removed for failing a check.** An automatic check labels each episode
instead of removing it.

- **Human data: every segmented episode is in it**, from the first 7.5 minutes of the session (the last 1.5 minutes
  are not released: the cameras lost synchronisation there).
- **Robot data**: the human episodes that pass their check are retargeted to each robot.
- **Check fields**: `check_passed` (true or false) and `check_failed` (the ids of the rules the episode fails)
  are in the episode metadata of all four datasets.
- **Human quality check**: physical plausibility of the product and the hands, and
  agreement of the posed product with the camera masks ([human/docs/METHOD.md](human/docs/METHOD.md#quality-check)).
- **Robot-side checks**: each robot has its own robot-side check of the retargeted motion
  ([FFW-SH5](robots/docs/RETARGETING_FFW_SH5.md#robot-side-check) ·
  [UR10e](robots/docs/RETARGETING_UR10E.md#robot-side-check) ·
  [G1](robots/docs/RETARGETING_G1.md#robot-side-check)).
- **Splits**: `train`, `val` and `test` use only the passing episodes, as contiguous blocks in time; a
  passing episode that straddles two blocks is listed as `boundary` and belongs to none of them.
- **Rejected split**: the failing episodes are listed in the `rejected` split: they are in the files, but in none of
  the training splits. In the LeRobot datasets the passing episodes come first, then the rejected ones.

| dataset | episodes released | pass the check | rejected |
|---|---|---|---|
| ARCADE-Checkout-Human | 114 | 111 (quality check) | 3 |
| ARCADE-Checkout-FFW-SH5 | 111 | 102 (robot-side check) | 9 |
| ARCADE-Checkout-UR10e | 110 | 85 (robot-side check) | 25 |
| ARCADE-Checkout-G1 | 111 | 47 (robot-side check) | 64 |

- **37 episodes pass the check on all three robots.**
- **The UR10e data has 110 episodes** because one of the 111 passing human episodes has no UR10e trajectory
  (`J06112_left`: for one of its holds the grasp planner found no grasp that either arm can reach).
- **The samples show both cases**: the human sample includes one episode that fails the quality check (`J06564_right`),
  `J00601_right` is rejected by the UR10e robot-side check, and `J03826_left` by the UR10e and G1 checks.

![Episodes failing each rule, per dataset](docs/media/check_summary.png)

<sub>Episodes failing each rule of the quality check (human) and of the robot-side checks; an episode can fail several rules.
Rule definitions: [human](human/docs/METHOD.md#quality-check) · [FFW-SH5](robots/docs/RETARGETING_FFW_SH5.md#robot-side-check) · [UR10e](robots/docs/RETARGETING_UR10E.md#robot-side-check) · [G1](robots/docs/RETARGETING_G1.md#robot-side-check).</sub>

## What you can use today

| | human data (`human/`) | robot data (`robots/`) |
|---|---|---|
| **In the repository now** | 4 episodes in the release format (3 pass the quality check, 1 fails it and is kept as an example) with their product masks, and the code | 3 episodes per robot in LeRobot v3.0 and v2.1 plus the raw outputs (the same 3 on FFW-SH5 and UR10e; the G1 sample holds two passing episodes of its own and one of them), and the code |
| **Full dataset** | release 1.1.0: 114 episodes (111 pass the quality check), 40 MB without the masks; masks for every episode are in the Hugging Face release.<br>On [Hugging Face](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-Human) (gated access) | release 1.1.1, LeRobot v3.0:<br>• FFW-SH5 111 episodes (102 pass the robot-side check), 17 MB<br>• dual UR10e + Robotiq 2F-140 110 episodes (85 pass), 13 MB<br>• Unitree G1 + Dex3-1 111 episodes (47 pass), 15 MB (release 1.1.2)<br>On Hugging Face, gated access: [ARCADE-Checkout-FFW-SH5](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-FFW-SH5), [ARCADE-Checkout-UR10e](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-UR10e), [ARCADE-Checkout-G1](https://huggingface.co/datasets/SpaceVision-AI/ARCADE-Checkout-G1) |
| **Format** | HDF5 · JSON · OBJ · PNG | LeRobot (parquet), state only |
| **Good for** | • grasp and hand-over timing<br>• bimanual coordination<br>• product pose tracking<br>• retargeting to robot hands | • prototyping and evaluating state-based policies for a mobile bimanual humanoid, a whole-body humanoid with three-finger hands, or two arms with parallel grippers<br>• retargeting research |
| **Not suitable for** | • measuring accuracy against a reference (there is no motion-capture ground truth; the mask agreement is self-consistency)<br>• in-hand rotation of the carried product (its pose is constrained by the hand)<br>• conclusions across people or sites from this sample alone (one shopper, one session, 5 products; the licensed dataset has 10+ people) | • running on hardware without physical validation (the trajectories are kinematic and were not executed on a robot; the FFW-SH5 motion stays within the robot's joint speed, torque, base and steering limits, and physical validation is a separate stage whose passing episodes come in a later release)<br>• contact-rich control (no contact forces) |
| **Not included** | • RGB video and the camera calibration (intrinsics, extrinsics) are not released. Both are part of the research license (RGB de-identified, only for recordings whose participants consented to sharing)<br>• Product mass and friction were not measured<br>• There are no scan events | • contact forces<br>• the solvers that produced the trajectories |

## Key figures

| | figure | what it means |
|---|---|---|
| **Human: demonstrations** | 114 episodes of one product each, 7.5 min of unique session time<br>111 pass the quality check, 5.0 to 13.2 s each | one person handling 5 products: enough to prototype and compare methods, too small to train a general policy on its own |
| **Human: behaviours** | of the 111 passing episodes: 55 hand-to-hand passes, 12 both-hands holds, 43 one-hand, 1 picked up twice | half of the episodes contain a pass from one hand to the other |
| **Human: labels** | 424 grasp/release events<br>per-hand holding and carrying intervals<br>segmentation masks in 3 camera views | event times and holding intervals agree within one frame (410 of 412 in the passing episodes), so either can be used for timing |
| **Human: 3D quality** | product pose vs. camera masks, passing episodes:<br>IoU median 0.90 while held and 0.80 while resting<br>97.7 % of frames with masks reach IoU ≥ 0.5 | the posed product mesh lines up with the masks it was fitted to. This is self-consistency, not accuracy against an independent reference; `object/mask_iou` marks the frames where it fails |
| **Robot: FFW-SH5** | ROBOTIS AI Worker FFW-SH5 (2 × 7-DoF arms, 2 × 20-joint hands, head, lift, swerve base)<br>**111** episodes released, **102** pass the robot-side check<br>35,650 steps at 20 fps (32,448 in the passing episodes)<br>12 language tasks | the hands follow the shopper's hands and the fingers are solved onto the product while holding. Where the shopper moves faster than the robot's joint speed, torque, base and steering limits allow, the robot is slowed down |
| **Robot: two UR10e** | two Universal Robots UR10e arms with Robotiq 2F-140 grippers on fixed bases<br>**110** episodes released, **85** pass the robot-side check<br>in 65 of the 110 episodes both arms handle the product, in 45 one arm does everything<br>96,420 steps at 20 fps (72,425 in the passing episodes)<br>11 language tasks | planned around grasps and re-timed toward joint velocity and acceleration limits: the slowest of the three |
| **Robot: G1** | Unitree G1 humanoid (29 body joints, free-floating pelvis) with Dex3-1 three-finger hands, standing on a 0.05 m step in front of the counter<br>**111** episodes released, **47** pass the robot-side check<br>28,840 steps at 20 fps (9,167 in the passing episodes)<br>12 language tasks | whole-body, feet in place, the trunk following the shopper's; slowed where the joint speed and torque limits require it. The check covers contact, the hardware limits and posture: 52 episodes fail on a joint resting against its limit, 35 on the product turning in the hand |

![Six episodes, five products](human/docs/media/episodes_grid.webp)

## How the data is made

**Checkout behaviour in, robot datasets out.** The motion data in this repository comes from one automatic
pipeline:

1. **Record**: fixed cameras record a person.
2. **Reconstruct**: the pipeline reconstructs hands, body and products in 3D, and labels every grasp and release.
3. **Retarget**: it retargets the motion to each robot.
4. **Check**: it checks every episode on the way.

```mermaid
flowchart LR
  A["4 synchronised cameras<br/>at a checkout counter"] --> B["3D hands + body<br/>product 6-DoF · events"]
  B --> C["Retargeting<br/>FFW-SH5: hand fit + IK<br/>Dual UR10e: grasp planning + IK<br/>G1: grasp planning + whole-body IK"]
  C --> D["LeRobot dataset<br/>state · action · task"]
```

- **No wearables, no teleoperation, no manual keyframing.**
- **What is set by hand is the scene**: the product meshes (prepared once per product), where each robot stands and
  the height of the counter.
- **Designed to be set up at another site**, with other products or for another robot ([work with us](#work-with-us)).
- **Human motion and product poses are reconstructed automatically** from calibrated multi-view video.
- **One human reconstruction feeds all three robots**: the ARCADE-Checkout-Human release. The same episodes, the same
  hand and product poses, the same holding labels and the same counter. Each robot's raw outputs record the human
  release they were built from (`PREFIX_ik.json -> release`).
- **The robot data is derived from it kinematically**: no teleoperation and no learned model.
- **The solvers that produced it are not part of this repository**, which reads, checks, exports and renders the
  released data.

**Details:** [human/docs/METHOD.md](human/docs/METHOD.md) ·
[robots/docs/RETARGETING_FFW_SH5.md](robots/docs/RETARGETING_FFW_SH5.md) (FFW-SH5) ·
[robots/docs/RETARGETING_UR10E.md](robots/docs/RETARGETING_UR10E.md) (UR10e) ·
[robots/docs/RETARGETING_G1.md](robots/docs/RETARGETING_G1.md) (G1).

## Citation and license

* **Copyright 2026 SpaceVision AI.** Cite via [`CITATION.cff`](CITATION.cff) (GitHub's "Cite this repository"); when you
  share or adapt the data, attribute it as "ARCADE-Checkout, SpaceVision AI, CC BY-NC 4.0" with a link to this repository.
* **Code** (the `arcade-human` and `arcade-retarget` packages, scripts and tests): [Apache-2.0](LICENSE).
* **Data** (the samples in this repository, the product meshes, the figures and videos, and the full datasets):
  [CC BY-NC 4.0](LICENSE-DATA) (Creative Commons Attribution-NonCommercial 4.0). You may use, share and adapt
  the data for non-commercial purposes, with attribution. For commercial use, or if you are not sure your use is
  non-commercial, [write to us](#work-with-us).
* **Full datasets** on Hugging Face ([SpaceVision AI on Hugging Face](https://huggingface.co/SpaceVision-AI)): under the same license.
* **What the license covers**: our measurements and annotations.
* **The product mesh textures are de-identified**: brand names, logos, codes and readable text are replaced by colour fields and
  unreadable glyphs, so the textures do not match the real packaging. Geometry, UVs and dimensions are unchanged.
* **Robot meshes** in the robot images and videos stay under their makers' licenses
  ([THIRD_PARTY_LICENSES.md](robots/THIRD_PARTY_LICENSES.md#robot-images-and-videos)).

## Acknowledgements

The robot data is built on robot models published by their makers and the ROS community:

* [ROBOTIS AI Worker](https://github.com/ROBOTIS-GIT/ai_worker) (FFW-SH5): Apache-2.0 license
* [Universal Robots ROS2 Description](https://github.com/UniversalRobots/Universal_Robots_ROS2_Description) (UR10e): BSD-3-Clause license
* [ROS-Industrial Robotiq](https://github.com/ros-industrial-attic/robotiq) (2F-140 gripper, used for rendering and forward kinematics; the released gripper values belong to the 2F-140 model the retargeting used, see [the UR10e notes](robots/retarget/universal_robots_ur10e_robotiq_2f140/README.md#gripper)): BSD-2-Clause license
* [Unitree ROS](https://github.com/unitreerobotics/unitree_ros) (G1 with Dex3-1 hands): BSD-3-Clause license

## Work with us

ARCADE-Checkout shows what our data pipeline produces. If you need more than this dataset, talk to us:

| you want to … | what we offer |
|---|---|
| **license the full dataset** | this repository and the Hugging Face release are a free sample for non-commercial use; the [licensed dataset](#from-free-sample-to-licensed-dataset) has 30+ products, 10+ people and 4,600+ episodes, keeps growing, starts from $2,000, and comes in the volume and format you agree with us; custom datasets are quoted separately |
| **get data for your own site, products or tasks** | we record with fixed cameras, with nothing for people to wear, and deliver the same kind of data you see here: 3D hands, body and product 6-DoF with frame-level grasp, release and hand-over labels, every episode with its check |
| **see the demonstrations on your robot** | the same recordings retargeted to your arm, gripper, dexterous hand or humanoid, in LeRobot format, every episode with its check. This repository shows it for three robots with very different hands |
| **build something together** | research and development partnerships on human-to-robot data: capture, reconstruction, retargeting and evaluation |

**Write to [contact@space-vision.ai](mailto:contact@space-vision.ai).**

## Contact

* **Licensing the full dataset, custom datasets, partnerships**: [contact@space-vision.ai](mailto:contact@space-vision.ai?subject=ARCADE-Checkout%20license)
* **Non-commercial use**: request access on [Hugging Face](https://huggingface.co/SpaceVision-AI)
* **Questions about the data or the code**: open an [issue](https://github.com/SpaceVision-AI/ARCADE-Checkout/issues)

<sub>ARCADE stands for Activity Recognition in Commercial Areas with Detailed Events.</sub>

---

<sub>Overview · [human](human) (human data) · [robots](robots) (robot data) · [glossary](docs/GLOSSARY.md)</sub>
