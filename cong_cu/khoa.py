"""Khoá file bằng mã băm SHA-256.

    python3 cong_cu/khoa.py khoa <file hoặc thư mục> ...   khoá (hoặc khoá lại sau khi cố ý sửa)
    python3 cong_cu/khoa.py mo   <file hoặc thư mục> ...   mở khoá
    python3 cong_cu/khoa.py kiem                            kiểm tra mọi file đã khoá

Danh sách file đã khoá nằm ở khoa/khoa.sha256, mỗi dòng "<mã SHA-256>  <đường dẫn>".
Đây là danh sách văn bản, không phải dict. Mã được tính sau khi đổi CRLF thành LF,
nên máy Windows và Linux cho cùng kết quả. File đã khoá mà bị sửa hoặc bị xoá thì
`kiem` báo lỗi và CI chuyển đỏ.

Viết theo đúng quy ước của dự án: không if/elif/else, không dict/set, chỉ thư viện chuẩn.
"""

import hashlib
import os
import sys

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DANH_SACH = os.path.join(GOC, "khoa", "khoa.sha256")


def ma(duong_dan):
    """Mã SHA-256 của file (đường dẫn tính từ gốc repo), hoặc 'khong-ton-tai'."""
    try:
        with open(os.path.join(GOC, duong_dan), "rb") as f:
            return hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()
    except OSError:
        return "khong-ton-tai"


def doc_danh_sach():
    with open(DANH_SACH, encoding="utf-8") as f:
        return [(d[:64], d[66:]) for d in filter(None, f.read().splitlines())]


def ghi_danh_sach(muc):
    with open(DANH_SACH, "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(f"{m}  {p}\n" for m, p in sorted(muc, key=lambda x: x[1])))


def tuong_doi(duong_dan):
    return os.path.relpath(os.path.abspath(duong_dan), GOC).replace(os.sep, "/")


def hop_le(duong_dan):
    """Khi khoá cả thư mục: bỏ file ẩn (.DS_Store ...) và file biên dịch (__pycache__, .pyc)."""
    ten = os.path.basename(duong_dan)
    return not (ten.startswith(".") or ten.endswith(".pyc") or "__pycache__" in duong_dan.split("/"))


def mo_rong(duong_dan):
    """File -> chính nó; thư mục -> mọi file bên trong (trừ file ẩn và file biên dịch)."""
    tep = [tuong_doi(duong_dan)] * os.path.isfile(duong_dan)
    trong = [tuong_doi(os.path.join(g, t)) for g, _, ds in os.walk(duong_dan) for t in ds]
    return tep + list(filter(hop_le, trong))


def khoa(cac_duong_dan):
    muc_tieu = sorted(p for d in cac_duong_dan for p in mo_rong(d))
    giu = list(filter(lambda e: e[1] not in muc_tieu, doc_danh_sach()))
    ghi_danh_sach(giu + [(ma(p), p) for p in muc_tieu])
    print("\n".join(f"đã khoá: {p}" for p in muc_tieu) or "không có file nào để khoá")
    return 0


def mo(cac_duong_dan):
    muc_tieu = [tuong_doi(d) for d in cac_duong_dan]
    bo = lambda e: e[1] in muc_tieu or any(e[1].startswith(t + "/") for t in muc_tieu)
    ds = doc_danh_sach()
    ghi_danh_sach(list(filter(lambda e: not bo(e), ds)))
    print("\n".join(f"đã mở khoá: {p}" for _, p in filter(bo, ds)) or "không có file nào đang khoá ở đó")
    return 0


def kiem(_):
    ds = doc_danh_sach()
    sai = list(filter(lambda e: ma(e[1]) != e[0], ds))
    print("\n".join(f"ĐÃ BỊ SỬA HOẶC XOÁ: {p}" for _, p in sai) or f"{len(ds)} file đã khoá đều nguyên vẹn")
    return int(len(sai) > 0)


TEN_LENH = ["khoa", "mo", "kiem"]
LENH = [khoa, mo, kiem]

try:
    chon = LENH[TEN_LENH.index(sys.argv[1])]
except (IndexError, ValueError):
    print(__doc__)
    sys.exit(2)
sys.exit(chon(sys.argv[2:]))
