"""Đối chiếu dữ liệu thô và dữ liệu đã chuẩn hóa, giữa số hữu tỉ chính xác và float.

Thí nghiệm có kiểm soát: dữ liệu sinh từ đa thức hệ số nguyên trên x = 0..19,
nên biết trước đáp án đúng và đo được sai số. (Dữ liệu thật nằm trong du_lieu/.)

Chuẩn hóa: t = (x - 19/2) / (19/2), đưa x về đoạn [-1, 1]. Đây là phép hữu tỉ,
nên bản chính xác vẫn nằm trọn trong ℚ và đổi ngược về hệ số theo x được.

Chạy: python3 doi_chieu_chuan_hoa.py
"""

from fractions import Fraction as F
from math import comb


def giai(M):
    """Khử Gauss-Jordan trên ma trận mở rộng M; dùng được cho cả Fraction lẫn float."""
    n = len(M)
    M = [r[:] for r in M]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]
        for r in [*range(c), *range(c + 1, n)]:
            f = M[r][c]
            M[r] = [v - f * w for v, w in zip(M[r], M[c])]
    return [row[-1] for row in M]


def khop(ts, ys, d):
    """Khớp đa thức bậc d bằng phương trình chuẩn (XᵀX)w = Xᵀy."""
    A = [[t ** j for j in range(d + 1)] for t in ts]
    At = list(zip(*A))
    G = [[sum(a * b for a, b in zip(r, c)) for c in At] for r in At]
    h = [sum(a * v for a, v in zip(r, ys)) for r in At]
    return giai([g + [v] for g, v in zip(G, h)])


def doi_ve_x(c, m, s):
    """Đổi hệ số theo t = (x - m)/s về hệ số theo x."""
    d = len(c) - 1
    return [sum(c[k] * comb(k, j) * (-m) ** (k - j) / s ** k for k in range(j, d + 1)) for j in range(d + 1)]


xs = list(range(20))
m, s = F(19, 2), F(19, 2)
print("bậc | chính xác, thô: đúng? | chuẩn hóa == thô? | float thô: sai hệ số | float chuẩn hóa: sai hệ số, sai dự đoán")
for d in (2, 4, 6, 8, 9):
    that = [(-1) ** j * (j + 1) for j in range(d + 1)]
    ys = [sum(c * x ** j for j, c in enumerate(that)) for x in xs]
    ymax = max(map(abs, ys))
    cx_tho = khop([F(x) for x in xs], [F(v) for v in ys], d)
    cx_ch = doi_ve_x(khop([(F(x) - m) / s for x in xs], [F(v) for v in ys], d), m, s)
    fl_tho = khop([float(x) for x in xs], [float(v) for v in ys], d)
    ct = khop([(x - 9.5) / 9.5 for x in xs], [float(v) for v in ys], d)
    fl_ch = doi_ve_x(ct, 9.5, 9.5)
    sai = lambda w: max(abs(float(a) - t) / abs(t) for a, t in zip(w, that))
    du = max(abs(sum(a * ((x - 9.5) / 9.5) ** j for j, a in enumerate(ct)) - v) for x, v in zip(xs, ys)) / ymax
    print(d, "|", cx_tho == [F(t) for t in that], "|", cx_ch == cx_tho,
          "| %.1e | %.1e, %.1e" % (sai(fl_tho), sai(fl_ch), du))
