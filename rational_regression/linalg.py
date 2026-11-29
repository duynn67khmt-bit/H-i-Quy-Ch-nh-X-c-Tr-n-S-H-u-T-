"""Exact linear algebra over the rational numbers (fractions.Fraction).

All operations are exact and deterministic: no floating point is used.
"""

from fractions import Fraction


class SingularMatrixError(ValueError):
    """Raised when a linear system has no unique solution."""


def to_fraction(value):
    """Convert int, Fraction or text such as "3/4", "0.1", "-2" to an exact Fraction.

    Text is parsed by Fraction(str), so "0.1" becomes exactly 1/10.
    """
    return Fraction(str(value).strip())


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def matmul(left, right):
    columns = transpose(right)
    return [[sum((a * b for a, b in zip(row, col)), Fraction(0)) for col in columns] for row in left]


def matvec(matrix, vector):
    return [sum((a * b for a, b in zip(row, vector)), Fraction(0)) for row in matrix]


def _find_pivot(aug, k):
    """Return the first row index >= k with a non-zero entry in column k."""
    candidates = list(filter(lambda r: aug[r][k] != 0, range(k, len(aug))))
    try:
        return candidates[0]
    except IndexError:
        raise SingularMatrixError(
            f"matrix is singular (column {k} has no non-zero pivot); "
            "the regression has no unique solution"
        ) from None


def solve(matrix, rhs):
    """Solve matrix * x = rhs exactly with Gauss-Jordan elimination."""
    n = len(matrix)
    aug = [[Fraction(v) for v in row] + [Fraction(b)] for row, b in zip(matrix, rhs)]
    for k in range(n):
        p = _find_pivot(aug, k)
        aug[k], aug[p] = aug[p], aug[k]
        pivot = aug[k][k]
        aug[k] = [v / pivot for v in aug[k]]
        for r in filter(lambda i: i != k, range(n)):
            factor = aug[r][k]
            aug[r] = [a - factor * b for a, b in zip(aug[r], aug[k])]
    return [row[n] for row in aug]
