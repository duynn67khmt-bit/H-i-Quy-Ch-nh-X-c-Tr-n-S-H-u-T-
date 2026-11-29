"""Exact least-squares regression over the rationals.

beta is the exact solution of the normal equations (X^T X) beta = X^T y.
"""

from fractions import Fraction

from .linalg import matvec, matmul, solve, to_fraction, transpose


def design_matrix(xs, degree):
    """Polynomial design matrix: each row is [1, x, x^2, ..., x^degree]."""
    return [[to_fraction(x) ** p for p in range(degree + 1)] for x in xs]


def _least_squares(X, y):
    y = [to_fraction(v) for v in y]
    Xt = transpose(X)
    return solve(matmul(Xt, X), matvec(Xt, y))


def fit_linear(rows, y):
    """Multiple linear regression with intercept.

    rows: list of feature rows [x1, x2, ...]. Returns [b0, b1, b2, ...].
    """
    X = [[Fraction(1)] + [to_fraction(v) for v in row] for row in rows]
    return _least_squares(X, y)


def fit_polynomial(xs, y, degree):
    """Polynomial regression y = b0 + b1 x + ... + bd x^d. Returns [b0, ..., bd]."""
    return _least_squares(design_matrix(xs, degree), y)


def predict(beta, features):
    """Evaluate b0 + sum(bi * fi) for one row of features (without the leading 1)."""
    terms = [Fraction(1)] + [to_fraction(v) for v in features]
    return sum((b * t for b, t in zip(beta, terms)), Fraction(0))


def predict_polynomial(beta, x):
    x = to_fraction(x)
    return sum((b * x ** p for p, b in enumerate(beta)), Fraction(0))


def sse(y, y_hat):
    """Sum of squared errors."""
    return sum(((to_fraction(a) - b) ** 2 for a, b in zip(y, y_hat)), Fraction(0))


def r_squared(y, y_hat):
    """Coefficient of determination 1 - SSE/SST, exact."""
    y = [to_fraction(v) for v in y]
    mean = sum(y, Fraction(0)) / len(y)
    sst = sum(((v - mean) ** 2 for v in y), Fraction(0))
    try:
        return 1 - sse(y, y_hat) / sst
    except ZeroDivisionError:
        raise ValueError("R^2 is undefined: all y values are equal (SST = 0)") from None


def format_model(beta, names):
    """Readable equation, e.g. 'y = 1/3 + 2*x1 - 5/2*x2'."""
    terms = [str(beta[0])] + [f"{b}*{name}" for b, name in zip(beta[1:], names)]
    return ("y = " + " + ".join(terms)).replace("+ -", "- ")
