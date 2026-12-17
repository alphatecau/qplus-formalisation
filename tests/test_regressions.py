#!/usr/bin/env python3
"""Regression tests: the WS1-WS4 verified results must still hold.

Each workstream's own verification is executed exactly as shipped:
WS1 verification.py (55 checks), WS2 geometry_model.py (31 asserted
checks), WS3 test_quantum_walk.py (18 tests), WS4
test_evaluate_candidate.py (29 tests).
"""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_in(workdir: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *args], cwd=workdir,
        capture_output=True, text=True, timeout=600)


class WorkstreamRegressions(unittest.TestCase):
    def test_ws1_formalisation_55_checks(self):
        r = run_in(ROOT / "ws1-formalisation", "verification.py")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("55 checks, 0 failures", r.stdout)

    def test_ws2_geometry_31_checks(self):
        r = run_in(ROOT / "ws2-geometry", "geometry_model.py")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_ws3_quantum_walk_18_tests(self):
        r = run_in(ROOT / "ws3-quantum", "-m", "unittest", "test_quantum_walk")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("Ran 18 tests", r.stderr)

    def test_ws4_engineering_29_tests(self):
        r = run_in(ROOT / "ws4-engineering", "-m", "unittest",
                   "test_evaluate_candidate")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("Ran 29 tests", r.stderr)


if __name__ == "__main__":
    unittest.main()
