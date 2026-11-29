"""Hồi Quy Chính Xác Trên Số Hữu Tỉ — exact regression over the rational numbers."""

from .linalg import SingularMatrixError, matmul, matvec, solve, to_fraction, transpose
from .regression import (
    design_matrix,
    fit_linear,
    fit_polynomial,
    format_model,
    predict,
    predict_polynomial,
    r_squared,
    sse,
)

__all__ = [
    "SingularMatrixError",
    "design_matrix",
    "fit_linear",
    "fit_polynomial",
    "format_model",
    "matmul",
    "matvec",
    "predict",
    "predict_polynomial",
    "r_squared",
    "solve",
    "sse",
    "to_fraction",
    "transpose",
]
