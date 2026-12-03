"""Máy chấm: chấm từng file trong hoi_quy_chinh_xac/ theo đặc tả trong README.

Chạy từ bất kỳ đâu:  python3 cong_cu/cham.py

Kết quả mỗi dòng:
  chưa code  file còn rỗng (0 byte), không tính lỗi
  đạt        đúng quy tắc chung và đúng đặc tả
  lỗi        sai quy tắc hoặc sai đặc tả (cột ghi chú cho biết chỗ sai)
  bỏ qua     máy này chưa cài Z3 nên chưa chấm được phần Z3 (CI có cài sẵn)
Thoát với mã 1 nếu có ít nhất một dòng "lỗi".

Viết theo đúng quy ước của dự án: không if/elif/else, không dict/set, chỉ thư viện chuẩn.
"""

import ast
import contextlib
import glob
import importlib
import io
import os
import re
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as F

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KHUNG = os.path.join(GOC, "hoi_quy_chinh_xac")
sys.path.insert(0, KHUNG)

T = unittest.TestCase()
T.longMessage = False
T.maxDiff = 300

# Module nội bộ được phép import: mọi file .py trong repo và gói rational_regression.
NOI_BO = ["rational_regression"] + [
    os.path.basename(p)[:-3] for p in glob.glob(os.path.join(GOC, "**", "*.py"), recursive=True)
]

# ------------------------------------------------------------------ quy tắc chung
LOAI_CAM = [
    (ast.If, "if/elif/else"),
    (ast.IfExp, "if một dòng"),
    (ast.Match, "match"),
    (ast.Dict, "dict"),
    (ast.DictComp, "dict comprehension"),
    (ast.Set, "set"),
    (ast.SetComp, "set comprehension"),
]
HAM_CAM = ["dict", "set", "frozenset", "hash"]


def vi_pham(duong_dan):
    """Danh sách vi phạm quy tắc chung trong một file .py (rỗng nếu sạch)."""
    with open(duong_dan, encoding="utf-8") as f:
        nut = list(ast.walk(ast.parse(f.read())))
    loai = lambda kieu: list(filter(lambda n: isinstance(n, kieu), nut))
    goi_cam = filter(lambda n: isinstance(n.func, ast.Name) and n.func.id in HAM_CAM, loai(ast.Call))
    ten_import = [a.name.split(".")[0] for n in loai(ast.Import) for a in n.names]
    ten_import += [n.module.split(".")[0] for n in filter(lambda n: n.level == 0, loai(ast.ImportFrom))]
    ngoai = filter(lambda t: t not in sys.stdlib_module_names and t not in NOI_BO, ten_import)
    return (
        [f"dòng {n.lineno}: {mo_ta}" for kieu, mo_ta in LOAI_CAM for n in loai(kieu)]
        + [f"dòng {i.lineno}: if trong comprehension" for c in loai(ast.comprehension) for i in c.ifs]
        + [f"dòng {n.lineno}: gọi {n.func.id}()" for n in goi_cam]
        + [f"import ngoài thư viện chuẩn: {t}" for t in ngoai]
    )


def kiem_quy_tac(duong_dan):
    loi = vi_pham(duong_dan)
    T.assertFalse(loi, "quy tắc: " + "; ".join(loi))


# ------------------------------------------------------------------ công cụ chung
class ThieuZ3(Exception):
    """Máy này chưa cài Z3."""


def z3(van_ban):
    """Chạy Z3 trên một đoạn SMT-LIB, trả về các từ Z3 in ra."""
    with tempfile.TemporaryDirectory() as tm:
        tep = ghi(tm, "kiem.smt2", van_ban)
        try:
            kq = subprocess.run(["z3", tep], capture_output=True, text=True, timeout=300)
        except FileNotFoundError as e:
            raise ThieuZ3() from e
    return kq.stdout.split()


def ghi(thu_muc, ten, noi_dung):
    duong_dan = os.path.join(thu_muc, ten)
    with open(duong_dan, "w", encoding="utf-8") as f:
        f.write(noi_dung)
    return duong_dan


def doc_tep(ten):
    with open(os.path.join(KHUNG, ten), encoding="utf-8") as f:
        return f.read()


def nap(ten):
    """Nạp module `ten` trong hoi_quy_chinh_xac/ (bỏ bản đã nạp trước đó)."""
    sys.modules.pop(ten, None)
    return importlib.import_module(ten)


def chay(ten):
    """Chạy `python3 ten` trong hoi_quy_chinh_xac/, phải thoát với mã 0."""
    kq = subprocess.run([sys.executable, ten], cwd=KHUNG, capture_output=True, text=True, timeout=300)
    T.assertEqual(kq.returncode, 0, f"thoát với mã {kq.returncode}: {' '.join(kq.stderr.split()[-40:])}")


def bo_chu_thich_lean(van_ban):
    """Bỏ chú thích Lean (/- ... -/ và -- ...) để chữ trong chú thích không bị tính."""
    return re.sub(r"--[^\n]*", "", re.sub(r"/-.*?-/", "", van_ban, flags=re.S))


def kiem_lean(van_ban):
    ma_lean = bo_chu_thich_lean(van_ban)
    T.assertRegex(ma_lean, r"\btheorem\b", "thiếu theorem")
    T.assertNotRegex(ma_lean, r"\bsorry\b", "còn sorry")
    T.assertNotRegex(ma_lean, r"\bnative_decide\b", "không được dùng native_decide")


# ------------------------------------------------------------------ đặc tả từng file
BON_DIEM = [[F(0), F(1)], [F(1), F(2)], [F(2), F(2)], [F(3), F(4)]]
NGHIEM = [F(9, 10), F(9, 10)]


def cham_giai_he():
    giai = nap("giai_he").giai
    T.assertEqual(list(giai([[F(4), F(6)], [F(6), F(14)]], [F(9), F(18)])), NGHIEM,
                  "hệ [[4,6],[6,14]]·w = [9,18] phải ra [9/10, 9/10]")
    T.assertEqual(list(giai([[F(0), F(1)], [F(1), F(0)]], [F(2), F(3)])), [F(3), F(2)],
                  "phần tử chéo bằng 0 thì phải đổi hàng")
    A = [[F(2), F(1), F(-1)], [F(-3), F(-1), F(2)], [F(-2), F(1), F(2)]]
    T.assertEqual(list(giai(A, [F(8), F(-11), F(-3)])), [F(2), F(3), F(-1)], "hệ 3x3 phải ra [2, 3, -1]")
    with T.assertRaises(ZeroDivisionError, msg="ma trận suy biến phải ném ZeroDivisionError"):
        giai([[F(1), F(2)], [F(2), F(4)]], [F(3), F(6)])


def cham_hoi_quy():
    hoi_quy = nap("hoi_quy").hoi_quy
    T.assertEqual(list(hoi_quy(BON_DIEM)), NGHIEM, "4 điểm phải ra [9/10, 9/10]")
    hang = [[F(a), F(b), 1 + 2 * F(a) - 3 * F(b)] for a, b in [(0, 0), (1, 0), (0, 1), (2, 3), (5, 1)]]
    T.assertEqual(list(hoi_quy(hang)), [F(1), F(2), F(-3)], "dữ liệu y = 1 + 2·x1 - 3·x2 phải ra [1, 2, -3]")


def cham_nhap_du_lieu():
    doc = nap("nhap_du_lieu").doc
    with tempfile.TemporaryDirectory() as tm:
        hang = [list(h) for h in doc(ghi(tm, "thu.csv", "x,y\n0.1,1/3\n2,-3\n"))]
    T.assertEqual(hang, [[F(1, 10), F(1, 3)], [F(2), F(-3)]],
                  "CSV 'x,y / 0.1,1/3 / 2,-3' phải ra [[1/10, 1/3], [2, -3]] (bỏ dòng tiêu đề)")
    T.assertTrue(all(isinstance(v, F) for h in hang for v in h), "mọi giá trị phải là Fraction")


def cham_chung_chi():
    kiem_chung = nap("chung_chi").kiem_chung
    T.assertIs(kiem_chung(BON_DIEM, NGHIEM), True, "nghiệm đúng [9/10, 9/10] phải trả True")
    T.assertIs(kiem_chung(BON_DIEM, [F(9, 10) + F(1, 1000), F(9, 10)]), False, "nghiệm lệch 1/1000 phải trả False")


def cham_sinh_smt2():
    sinh = nap("sinh_smt2").sinh_smt2
    dung = sinh(BON_DIEM, NGHIEM)
    T.assertIn("(check-sat)", dung, "thiếu (check-sat)")
    T.assertEqual(z3(dung)[:1], ["unsat"], "với nghiệm đúng, Z3 phải trả unsat")
    T.assertEqual(z3(sinh(BON_DIEM, [F(1), F(1)]))[:1], ["sat"], "với w = [1, 1] (sai), Z3 phải trả sat")


def cham_sinh_lean():
    kiem_lean(nap("sinh_lean").sinh_lean(BON_DIEM, NGHIEM))


def cham_kiem_rang_buoc():
    kiem = nap("kiem_rang_buoc").kiem_tra_tep
    mau = [
        ("co_if.py", "x = 1\nif x:\n    x = 2\n", True),
        ("co_dict.py", "d = {'a': 1}\n", True),
        ("sach.py", "x = [1, 2]\nprint(sum(x))\n", False),
    ]
    with tempfile.TemporaryDirectory() as tm:
        bat_duoc = [len(kiem(ghi(tm, ten, noi_dung))) > 0 for ten, noi_dung, _ in mau]
    T.assertEqual(bat_duoc, [co for _, _, co in mau], "phải bắt được if và dict, và trả rỗng với file sạch")


DAC_TA = [
    ("giai_he.py", cham_giai_he),
    ("hoi_quy.py", cham_hoi_quy),
    ("nhap_du_lieu.py", cham_nhap_du_lieu),
    ("main.py", lambda: chay("main.py")),
    ("chung_chi.py", cham_chung_chi),
    ("sinh_smt2.py", cham_sinh_smt2),
    ("sinh_lean.py", cham_sinh_lean),
    ("doi_chieu_float.py", lambda: chay("doi_chieu_float.py")),
    ("doi_chieu_chuan_hoa.py", lambda: chay("doi_chieu_chuan_hoa.py")),
    ("kiem_rang_buoc.py", cham_kiem_rang_buoc),
    ("kiem_tra.py", lambda: chay("kiem_tra.py")),
    ("z3/toi_uu.smt2", lambda: T.assertEqual(z3(doc_tep("z3/toi_uu.smt2"))[:1], ["unsat"], "Z3 phải trả unsat")),
    ("lean/ToiUu.lean", lambda: kiem_lean(doc_tep("lean/ToiUu.lean"))),
]


# ------------------------------------------------------------------ kiểm chung cho cả repo
def cham_khoa():
    kq = subprocess.run([sys.executable, os.path.join(GOC, "cong_cu", "khoa.py"), "kiem"],
                        cwd=GOC, capture_output=True, text=True, timeout=300)
    T.assertEqual(kq.returncode, 0, " ".join(kq.stdout.split())[:300])


def cham_test_tham_khao():
    kq = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                        cwd=GOC, capture_output=True, text=True, timeout=300)
    T.assertEqual(kq.returncode, 0, (kq.stderr.strip().splitlines() or [""])[-1])


def cham_quy_tac_ngoai_khung():
    tep = sorted(t for thu_muc in ["cong_cu", "tests", "rational_regression"]
                 for t in glob.glob(os.path.join(GOC, thu_muc, "*.py")))
    loi = [f"{os.path.relpath(t, GOC)} {v}" for t in tep for v in vi_pham(t)]
    T.assertFalse(loi, "; ".join(loi))


def cham_z3_tren_may():
    T.assertEqual(z3("(assert false)\n(check-sat)\n")[:1], ["unsat"], "Z3 trả sai với bài toán vô nghiệm")
    T.assertEqual(z3("(declare-const a Int)\n(assert (> a 1))\n(check-sat)\n")[:1], ["sat"],
                  "Z3 trả sai với bài toán có nghiệm")


CHUNG = [
    ("Khoá file (khoa/khoa.sha256)", cham_khoa),
    ("Test bản tham khảo (tests/)", cham_test_tham_khao),
    ("Quy tắc: cong_cu/, tests/, rational_regression/", cham_quy_tac_ngoai_khung),
    ("Z3 trên máy chấm", cham_z3_tren_may),
]


# ------------------------------------------------------------------ chạy
def tom_tat(e):
    return " ".join([f"{type(e).__name__}: {e}", str(e)][isinstance(e, AssertionError)].split())[:300]


def thu(kiem):
    """Chạy một phần kiểm, trả về (kết quả, ghi chú)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            kiem()
        return ("đạt", "")
    except ThieuZ3:
        return ("bỏ qua", "máy này chưa cài Z3; CI có Z3 nên vẫn chấm")
    except (Exception, SystemExit) as e:
        return ("lỗi", tom_tat(e))


def chua_code(ten, kiem):
    return ("chưa code", "")


def lam_cham(ten, kiem):
    duong_dan = os.path.join(KHUNG, ten)
    quy_tac = [kiem_quy_tac, lambda p: None][not ten.endswith(".py")]
    return thu(lambda: (quy_tac(duong_dan), kiem()))


def cham_file(ten, kiem):
    try:
        rong = os.path.getsize(os.path.join(KHUNG, ten)) == 0
    except OSError:
        return ("lỗi", "không tìm thấy file")
    return [lam_cham, chua_code][rong](ten, kiem)


def main():
    dong = [(ten, *thu(kiem)) for ten, kiem in CHUNG]
    dong += [(f"hoi_quy_chinh_xac/{ten}", *cham_file(ten, kiem)) for ten, kiem in DAC_TA]
    rong = max(len(d[0]) for d in dong)
    print("\n".join(f"{ten.ljust(rong)}  {kq.ljust(9)}  {ghi_chu}" for ten, kq, ghi_chu in dong))
    tong = ", ".join(f"{sum(d[1] == kq for d in dong)} {kq}" for kq in ["đạt", "chưa code", "bỏ qua", "lỗi"])
    print(f"\nTổng: {tong}")
    with open(os.environ.get("GITHUB_STEP_SUMMARY", os.devnull), "a", encoding="utf-8") as f:
        f.write("| Hạng mục | Kết quả | Ghi chú |\n|---|---|---|\n")
        f.write("".join(f"| `{ten}` | {kq} | {ghi_chu.replace('|', '/')} |\n" for ten, kq, ghi_chu in dong))
        f.write(f"\n**Tổng:** {tong}\n")
    return int(any(d[1] == "lỗi" for d in dong))


sys.exit(main())
