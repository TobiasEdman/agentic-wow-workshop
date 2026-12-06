"""Tests for scan_check.py, the sim LiDAR wall check. Run without ROS."""
import contextlib
import io
import math
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import scan_check  # noqa: E402

INF = math.inf
RANGE_MIN, RANGE_MAX = 0.10, 12.0  # the simulated LD19's limits


def scan(*returns, size=720):
    """A scan of ``size`` rays: the given returns first, the rest no hit."""
    ranges = list(returns) + [INF] * (size - len(returns))
    return SimpleNamespace(ranges=ranges, range_min=RANGE_MIN, range_max=RANGE_MAX)


def check(s, near=1.5, count=10, ignore_below=0.3):
    return scan_check.check(s.ranges, s.range_min, s.range_max, near, count, ignore_below)


class Check(unittest.TestCase):
    def test_walls_within_near_pass(self):
        code, message = check(scan(*[0.93] * 40))
        self.assertEqual(code, scan_check.PASS, message)
        self.assertIn('40 returns', message)

    def test_an_empty_world_fails_when_walls_are_required(self):
        code, message = check(scan())
        self.assertEqual(code, scan_check.NO_WALLS, message)
        self.assertIn('0 returns', message)
        self.assertIn('nearest valid return inf m', message)

    def test_an_empty_world_passes_when_only_a_scan_is_required(self):
        code, message = check(scan(), near=None)
        self.assertEqual(code, scan_check.PASS, message)
        self.assertIn('scan arrived', message)

    def test_exactly_count_passes_one_fewer_fails(self):
        self.assertEqual(check(scan(*[1.0] * 10))[0], scan_check.PASS)
        self.assertEqual(check(scan(*[1.0] * 9))[0], scan_check.NO_WALLS)

    def test_returns_beyond_near_do_not_count(self):
        code, message = check(scan(*[1.6] * 100), near=1.5)
        self.assertEqual(code, scan_check.NO_WALLS, message)
        self.assertIn('nearest valid return 1.600 m', message)

    def test_the_rovers_own_body_does_not_count(self):
        # Self-hits under --ignore-below must not pass for walls.
        code, message = check(scan(*[0.15] * 100))
        self.assertEqual(code, scan_check.NO_WALLS, message)

    def test_returns_outside_the_sensor_limits_do_not_count(self):
        below_min = [0.05] * 50          # under range_min
        bad = [math.nan, -INF, -1.0] * 20
        code, message = check(scan(*below_min, *bad), ignore_below=0.0)
        self.assertEqual(code, scan_check.NO_WALLS, message)

    def test_near_above_range_max_is_capped(self):
        code, message = check(scan(*[12.5] * 100), near=20.0)
        self.assertEqual(code, scan_check.NO_WALLS, message)
        self.assertIn('0.3-12 m', message)

    def test_no_ranges_fails(self):
        code, message = check(SimpleNamespace(ranges=[], range_min=RANGE_MIN,
                                              range_max=RANGE_MAX), near=None)
        self.assertEqual(code, scan_check.NO_WALLS, message)


class Main(unittest.TestCase):
    def run_main(self, argv, result):
        calls = []

        def reader(topic, wait):
            calls.append((topic, wait))
            return result

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = scan_check.main(argv, reader=reader)
        return code, out.getvalue(), calls

    def test_no_scan_is_exit_3_and_annotated(self):
        code, out, calls = self.run_main(['--wait', '5', '--near', '1.5', '--annotate'], None)
        self.assertEqual(code, scan_check.NO_SCAN)
        self.assertEqual(calls, [('/scan', 5.0)])
        self.assertIn('::error::LiDAR check failed: no LaserScan on /scan within 5 s', out)

    def test_walls_seen_pass_without_annotation(self):
        code, out, _ = self.run_main(['--near', '1.5', '--annotate'], scan(*[1.0] * 30))
        self.assertEqual(code, scan_check.PASS, out)
        self.assertNotIn('::error::', out)

    def test_no_walls_is_exit_1(self):
        code, out, _ = self.run_main(['--near', '1.5', '--annotate'], scan())
        self.assertEqual(code, scan_check.NO_WALLS, out)
        self.assertIn('::error::', out)

    def test_usage_errors_exit_2_before_reading(self):
        for argv in (['--wait', '-1'], ['--wait', 'nan'], ['--near', 'inf'],
                     ['--near', '0.2'], ['--near', '0.3'], ['--count', '0'],
                     ['--ignore-below', '-0.1']):
            with self.subTest(argv=argv):
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as raised:
                        scan_check.main(argv, reader=lambda *a: self.fail('read a scan'))
                self.assertEqual(raised.exception.code, 2)


if __name__ == '__main__':
    unittest.main()
