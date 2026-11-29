import os
import sys
import unittest
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rational_regression import (  # noqa: E402
    SingularMatrixError,
    fit_linear,
    fit_polynomial,
    format_model,
    predict,
    predict_polynomial,
    r_squared,
    solve,
    sse,
    to_fraction,
)


class TestExactRegression(unittest.TestCase):
    def test_exact_line_recovered(self):
        xs = [0, 1, 2, 3, F(1, 2)]
        y = [2 * x + F(1, 3) for x in xs]
        beta = fit_linear([[x] for x in xs], y)
        self.assertEqual(beta, [F(1, 3), F(2)])
        y_hat = [predict(beta, [x]) for x in xs]
        self.assertEqual(sse(y, y_hat), 0)
        self.assertEqual(r_squared(y, y_hat), 1)

    def test_noisy_data_hand_computed(self):
        # x = 0..3, y = 1,3,2,5 -> slope = intercept = 11/10, SSE = 27/10, R^2 = 121/175
        xs, y = [0, 1, 2, 3], [1, 3, 2, 5]
        beta = fit_linear([[x] for x in xs], y)
        self.assertEqual(beta, [F(11, 10), F(11, 10)])
        y_hat = [predict(beta, [x]) for x in xs]
        self.assertEqual(sse(y, y_hat), F(27, 10))
        self.assertEqual(r_squared(y, y_hat), F(121, 175))

    def test_multiple_features(self):
        rows = [[1, 0], [0, 1], [1, 1], [2, 3], [5, -1]]
        y = [F(1, 2) + 3 * a - F(7, 4) * b for a, b in rows]
        self.assertEqual(fit_linear(rows, y), [F(1, 2), F(3), F(-7, 4)])

    def test_polynomial_degree_two(self):
        xs = [-2, -1, 0, 1, 2, 3]
        y = [F(3, 5) * x * x - x + 4 for x in xs]
        beta = fit_polynomial(xs, y, 2)
        self.assertEqual(beta, [F(4), F(-1), F(3, 5)])
        self.assertEqual(predict_polynomial(beta, 10), F(54))

    def test_singular_design_raises(self):
        rows = [[1, 2], [2, 4], [3, 6]]  # second column = 2 * first
        with self.assertRaises(SingularMatrixError):
            fit_linear(rows, [1, 2, 3])

    def test_solve_needs_row_swap(self):
        self.assertEqual(solve([[0, 1], [1, 0]], [5, 7]), [F(7), F(5)])

    def test_decimal_and_fraction_text_are_exact(self):
        self.assertEqual(to_fraction("0.1"), F(1, 10))
        self.assertEqual(to_fraction(" -3/4 "), F(-3, 4))
        self.assertEqual(to_fraction("1e-3"), F(1, 1000))

    def test_constant_y_r_squared_undefined(self):
        with self.assertRaises(ValueError):
            r_squared([2, 2, 2], [2, 2, 2])

    def test_format_model(self):
        self.assertEqual(format_model([F(1, 3), F(-5, 2)], ["x"]), "y = 1/3 - 5/2*x")

    def test_deterministic(self):
        xs, y = ["0.1", "0.2", "0.3", "0.7"], ["1/3", "2/7", "0.5", "1"]
        first = fit_polynomial(xs, y, 2)
        second = fit_polynomial(xs, y, 2)
        self.assertEqual(first, second)
