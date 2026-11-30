import contextlib
import io
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from rational_regression.cli import main  # noqa: E402

SAMPLE = os.path.join(ROOT, "examples", "sample.csv")
CARS = os.path.join(ROOT, "hoi_quy_chinh_xac", "du_lieu", "cars.csv")


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        main(list(argv))
    return out.getvalue().splitlines()


class TestCli(unittest.TestCase):
    def test_default_columns_unchanged(self):
        # Không truyền --x/--y: cột cuối là y, các cột còn lại là x (như trước khi sửa).
        lines = run(SAMPLE)
        self.assertEqual(lines[0], "y = 11/10 + 11/10*x")
        self.assertIn("SSE = 27/10", lines)

    def test_cars_select_columns_matches_r(self):
        # R: lm(dist ~ speed, data = cars) cho -17.579095 và 3.932409, R^2 = 0.6511.
        lines = run(CARS, "--x", "speed", "--y", "dist")
        self.assertEqual(lines[0], "y = -301042/17125 + 26937/6850*speed")
        self.assertIn("SSE = 194429048/17125", lines)
        self.assertIn("R^2 = 725601969/1114460065", lines)

    def test_cars_poly_uses_selected_column(self):
        lines = run(CARS, "--mode", "poly", "--degree", "1", "--x", "speed", "--y", "dist")
        self.assertEqual(lines[0], "y = -301042/17125 + 26937/6850*speed^1")

    def test_unknown_column_is_an_error(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                run(CARS, "--x", "toc_do", "--y", "dist")
