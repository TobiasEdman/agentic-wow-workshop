# Rover track

A simulated Waveshare UGV Rover PT for the workshop's robotics backlog: a
ROS 2 Jazzy workspace with a robot description, a driver, bring-up
launches and a Gazebo Harmonic simulation.

## Where it comes from

These packages come from RISE's `robotics-stack` project, a private
repository, at commit `89fbc18`. They were exported as files only: the
history is not included. Changes made before publishing here:

- **Worlds.** The source's four floor-plan worlds are left out. In their
  place there is one cut-out of a real office floor and two synthetic
  worlds (below).
- **Protocol.** The driver's description of the rover's JSON protocol no
  longer names Waveshare's host software as its source. The driver speaks
  the ESP32 sub-controller's wire format itself.
- **Wording.** Launch-file comments and `ugv_sim`'s package description
  say their structure *follows* Clearpath's simulator, rather than
  mirroring it.
- **Setup and CI.** The setup guide and the CI workflow are adapted to this
  repository.

## Worlds

| World | Size | Spawn at | What it is |
|---|---|---|---|
| `empty.sdf` | open ground | x=0, y=0 | The default |
| `floor6_west_cutout.sdf` | 29 × 16.5 m | x=7, y=9 | A cut-out of a real office floor. Two office rows, a room block and open floor between them |
| `corridor_loop.sdf` | 20 × 12 m | x=3, y=1 | Synthetic: a corridor loop around a block, 1.85 m between the wall faces |
| `rooms.sdf` | 24 × 10 m | x=2, y=5 | Synthetic: a corridor with rooms and 0.75 m door openings on both sides |

**The cut-out, simulated against real.** The cut-out is the stretch of x
14–43 m and y 41–57.5 m in the source plan, shifted so that (14, 41) is
the origin. A point (x, y) in the world is (x + 14, y + 41) in the source
plan. Mark the spawn point on the real floor, drive the same commands in
simulation and on the rover, and compare the odometry and `/scan`. The walls
are the plan's, not a survey. A 5 cm curb along the edges, below the
LiDAR's scan plane, keeps the simulated rover inside; the real floor has
no such curb.

## Running it

See [`docs/sim-setup.md`](docs/sim-setup.md). Run the workspace from this
folder (`robots/rover`). CI, in
[`.github/workflows/rover-sim.yml`](../../.github/workflows/rover-sim.yml),
runs the packages' own tests (`colcon test`) and, in every world, a
headless drive and LiDAR smoke test. In the walled worlds the LiDAR must
see walls near the spawn point.

A simulator result is not hardware validation.

## Hardware

Motion code under `robots/` is a flagged path in the process card
([`AGENTS.md`](../../AGENTS.md)). It runs on the real rover only after a
teammate's approval on the exact commit, with an emergency stop at hand.

The hardware launches (`hardware.launch.py`, `lidar.launch.py`,
`camera.launch.py`) are kept for reference. They and some comments refer
to material that is private and not in this repository: the rover's
bring-up checklist (`docs/hardware/bringup.md`), its source pins
(`ugv.repos`), its on-board environment (`deploy/rover-env`), its scripts
(`scripts/rover`). Task numbers ("task 0049") in the change logs, tests and
comments are the source repository's, not this one's.

## Licence

Apache-2.0, like the rest of this repository. See [`NOTICE`](../../NOTICE).
