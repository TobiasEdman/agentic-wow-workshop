"""Check that the simulated LiDAR sees the walls around the rover.

The ros2-sim smoke runs it once the simulation is up, before the drive:

    scan_check.py --wait 30 --near 1.5 --annotate

It takes one sensor_msgs/LaserScan from /scan. Without --near it only
requires that a scan with ranges arrives: the empty world has nothing to
see. With --near it also requires at least --count returns from --ignore-below to
--near metres, so a walled world that loads without its walls fails even
though the bridge still publishes. Returns closer than --ignore-below are
not counted, so the rover's own body cannot pass for a wall. The workflow
sets --near per world from the distance between the spawn point and the
nearest wall.

Only the subscription needs ROS: the check itself is plain Python, tested by
test_scan_check.py without ROS.

Exit codes: 0 pass; 1 a scan with no ranges, or too few returns near the
rover; 2 usage error; 3 no scan within --wait.
"""
from __future__ import annotations

import argparse
import math
import sys
import time
from collections.abc import Sequence

PASS = 0
NO_WALLS = 1
NO_SCAN = 3


def nearest(ranges: Sequence[float], low: float, high: float) -> float:
    """The nearest finite return from low to high, or inf when there is none."""
    valid = [r for r in ranges if math.isfinite(r) and low <= r <= high]
    return min(valid, default=math.inf)


def count_near(ranges: Sequence[float], range_min: float, range_max: float,
               ignore_below: float, near: float) -> int:
    """Returns from max(range_min, ignore_below) to min(near, range_max)."""
    low, high = max(range_min, ignore_below), min(near, range_max)
    return sum(1 for r in ranges if math.isfinite(r) and low <= r <= high)


def check(ranges: Sequence[float], range_min: float, range_max: float,
          near: float | None, count: int, ignore_below: float) -> tuple[int, str]:
    """Classify one scan as (exit code, message)."""
    if not ranges:
        return NO_WALLS, "scan has no ranges"
    low = max(range_min, ignore_below)
    closest = nearest(ranges, low, range_max)
    summary = f"{len(ranges)} ranges, nearest return from {low:g} m: {closest:.3f} m"
    if near is None:
        return PASS, f"scan arrived: {summary}"
    found = count_near(ranges, range_min, range_max, ignore_below, near)
    span = f"{low:g}-{min(near, range_max):g} m"
    if found >= count:
        return PASS, f"LiDAR sees walls: {found} returns in {span} ({summary})"
    return NO_WALLS, (f"LiDAR sees no walls: {found} returns in {span}, "
                      f"need {count} ({summary})")


def wait_for_scan(topic: str, wait: float):
    """The first LaserScan on ``topic`` within ``wait`` seconds, or None."""
    import rclpy
    from rclpy.qos import qos_profile_sensor_data
    from sensor_msgs.msg import LaserScan

    rclpy.init()
    try:
        node = rclpy.create_node("scan_check")
        scans = []
        node.create_subscription(LaserScan, topic, scans.append, qos_profile_sensor_data)
        deadline = time.monotonic() + wait
        while not scans and time.monotonic() < deadline:
            rclpy.spin_once(node, timeout_sec=0.25)
        node.destroy_node()
        return scans[0] if scans else None
    finally:
        rclpy.shutdown()


def main(argv: list[str] | None = None, reader=wait_for_scan) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--topic", default="/scan", help="LaserScan topic (default /scan)")
    parser.add_argument("--wait", type=float, default=30.0,
                        help="seconds to wait for a scan (default 30)")
    parser.add_argument("--near", type=float, default=None,
                        help="require --count returns within this many metres "
                             "(default: only require a scan)")
    parser.add_argument("--count", type=int, default=10,
                        help="returns required within --near (default 10)")
    parser.add_argument("--ignore-below", type=float, default=0.3,
                        help="returns closer than this, in m, are the rover's own "
                             "body and do not count (default 0.3)")
    parser.add_argument("--annotate", action="store_true",
                        help="print a GitHub ::error:: line on failure")
    args = parser.parse_args(argv)
    if not (math.isfinite(args.wait) and args.wait >= 0):
        parser.error("--wait must be finite and >= 0")
    if not (math.isfinite(args.ignore_below) and args.ignore_below >= 0):
        parser.error("--ignore-below must be finite and >= 0")
    if args.near is not None and not (math.isfinite(args.near) and args.near > args.ignore_below):
        parser.error("--near must be finite and above --ignore-below")
    if args.count < 1:
        parser.error("--count must be >= 1")

    scan = reader(args.topic, args.wait)
    if scan is None:
        code, message = NO_SCAN, f"no LaserScan on {args.topic} within {args.wait:g} s"
    else:
        code, message = check(list(scan.ranges), scan.range_min, scan.range_max,
                              args.near, args.count, args.ignore_below)
    print(message, flush=True)
    if code != PASS and args.annotate:
        print(f"::error::LiDAR check failed: {message}", flush=True)
    return code


if __name__ == "__main__":
    sys.exit(main())
