"""Command line:
    python -m rational_regression data.csv [--mode linear|poly] [--degree N] [--x COL ...] [--y COL]

CSV format: a header row, then numeric rows.
  --y  name of the y column (default: the LAST column).
  --x  names of the feature columns (default: every column except y).
  linear: one feature per x column.
  poly:   the FIRST x column is x.
Columns that are not selected (for example "rownames") are ignored.
Values may be integers, decimals ("0.1") or fractions ("3/4").
"""

import argparse
import csv

from .regression import (
    fit_linear,
    fit_polynomial,
    format_model,
    predict,
    predict_polynomial,
    r_squared,
    sse,
)


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    return rows[0], rows[1:]


def column_index(parser, header, name):
    try:
        return header.index(name)
    except ValueError:
        parser.error(f"unknown column {name!r}; columns are: {', '.join(header)}")


def run_linear(features, names, y, degree):
    beta = fit_linear(features, y)
    y_hat = [predict(beta, row) for row in features]
    return beta, names, y_hat


def run_poly(features, names, y, degree):
    xs = [row[0] for row in features]
    beta = fit_polynomial(xs, y, degree)
    y_hat = [predict_polynomial(beta, x) for x in xs]
    return beta, [f"{names[0]}^{p}" for p in range(1, degree + 1)], y_hat


# Two parallel lists instead of a dict (project rule: no hash maps).
MODE_NAMES = ["linear", "poly"]
MODE_RUNS = [run_linear, run_poly]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Exact least-squares regression over the rationals.")
    parser.add_argument("csv", help="input CSV file with a header row")
    parser.add_argument("--mode", choices=MODE_NAMES, default="linear")
    parser.add_argument("--degree", type=int, default=1, help="polynomial degree (poly mode)")
    parser.add_argument("--y", help="name of the y column (default: last column)")
    parser.add_argument("--x", nargs="+", help="names of the x columns (default: every column except y)")
    args = parser.parse_args(argv)

    header, data = read_csv(args.csv)
    y_col = column_index(parser, header, args.y or header[-1])
    x_names = args.x or [*header[:y_col], *header[y_col + 1:]]
    x_cols = [column_index(parser, header, name) for name in x_names]
    features = [[row[c] for c in x_cols] for row in data]
    y = [row[y_col] for row in data]

    run = MODE_RUNS[MODE_NAMES.index(args.mode)]
    beta, names, y_hat = run(features, x_names, y, args.degree)

    print(format_model(beta, names))
    print("coefficients:")
    for name, b in zip(["intercept"] + list(names), beta):
        print(f"  {name} = {b}")
    print(f"SSE = {sse(y, y_hat)}")
    print(f"R^2 = {r_squared(y, y_hat)}")
