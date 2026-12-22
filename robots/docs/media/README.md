# Media

Rendered from released files with `arcade_retarget.render` (`render` extra, ffmpeg, and the robot
descriptions from `retarget/robotis_ffw_sh5/fetch_robot.sh`,
`retarget/universal_robots_ur10e_robotiq_2f140/fetch_robot.sh` and `retarget/unitree_g1_dex3/fetch_robot.sh`).

The UR10e videos can be reproduced from the samples in this repository: the human sample and the UR10e
sample contain the episodes shown (`J02562_right`, `J03826_left`); for them `RELEASE` =
`../human/samples/arcade_human_sample`. The FFW-SH5 videos show `J04034_left` and `J02562_right`, and the
G1 videos `J06456_left` and `J06705_right`, all passing episodes from the full releases (the two G1 episodes are also in the G1 sample): `RELEASE` is the
full ARCADE-Checkout-Human release, `FFW_RAW` the `raw/ffw_sh5` prefix of the full ARCADE-Checkout-FFW-SH5
release and `G1_RAW` the `raw/g1_dex3` prefix of the full ARCADE-Checkout-G1 release. Run the commands from `robots/`.

| file | command |
|---|---|
| `human_vs_robot.webp` | `python -m arcade_retarget.render --release RELEASE --retarget FFW_RAW --episodes J04034_left --out hvr.mp4 --webp human_vs_robot.webp` |
| `human_vs_robot.mp4` | `python -m arcade_retarget.render --release RELEASE --retarget FFW_RAW --episodes J04034_left,J02562_right --out human_vs_robot.mp4` |
| `ur10e_human_vs_robot.webp` | `python -m arcade_retarget.render --release RELEASE --retarget samples/ur10e_2f140_sample/ur10e_2f140 --episodes J02562_right --stride 2 --out hvr.mp4 --webp ur10e_human_vs_robot.webp` |
| `ur10e_human_vs_robot.mp4` | `python -m arcade_retarget.render --release RELEASE --retarget samples/ur10e_2f140_sample/ur10e_2f140 --episodes J02562_right,J03826_left --stride 2 --out ur10e_human_vs_robot.mp4` |
| `g1_human_vs_robot.webp` | `python -m arcade_retarget.render --release RELEASE --retarget G1_RAW --episodes J06456_left --out hvr.mp4 --webp g1_human_vs_robot.webp` |
| `g1_human_vs_robot.mp4` | `python -m arcade_retarget.render --release RELEASE --retarget G1_RAW --episodes J06456_left,J06705_right --out g1_human_vs_robot.mp4` |

The full ARCADE-Checkout-Human release and the full raw outputs of a robot work the same way, for
any episode they both contain. `--stride 2` shows every second step of the UR10e data (2× speed).
The second episode of the UR10e video, `J03826_left`, does not pass the UR10e robot-side check
(`arm_self_contact`); it is shown as released. Both FFW-SH5 episodes and both G1 episodes pass their robot-side checks.
