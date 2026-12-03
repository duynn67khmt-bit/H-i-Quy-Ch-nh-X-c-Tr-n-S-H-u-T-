# HỒI QUY CHÍNH XÁC TRÊN SỐ HỮU TỈ
Dự án bài tập lớn của (Ng Duy, Hữu Phước, Phúc Thiện)

## Hồi Quy Chính Xác Trên Số Hữu Tỉ (Exact Regression over the Rationals)

Hồi quy bình phương tối thiểu tính **chính xác tuyệt đối** bằng số hữu tỉ (`fractions.Fraction`):
không dùng số thực dấu phẩy động, không làm tròn, cùng dữ liệu luôn cho cùng kết quả.
Chỉ dùng thư viện chuẩn Python 3, không cần cài thêm gói hay API nào.

Least-squares regression computed exactly with rational numbers. It uses no floating point,
so the same input always produces the same output. It needs only the Python 3 standard library.

## Cấu trúc dự án

Thư mục `hoi_quy_chinh_xac/` là **khung đặt sẵn tên file**: mọi file bên trong hiện **đang rỗng (0 byte)**, cả nhóm sẽ tự code từng file. Chưa có file nào trong khung này chạy được.

```
hoi_quy_chinh_xac/
├─ giai_he.py           lõi
├─ hoi_quy.py           lõi
├─ nhap_du_lieu.py      CSV → Fraction
├─ main.py              chạy tất cả
├─ chung_chi.py         Xᵀe == 0, hạng đủ
├─ sinh_smt2.py         dữ liệu → .smt2
├─ sinh_lean.py         dữ liệu → .lean
├─ doi_chieu_float.py   chính xác vs float
├─ doi_chieu_chuan_hoa.py  thô vs chuẩn hóa
├─ kiem_rang_buoc.py    không if, chỉ stdlib
├─ kiem_tra.py          test riêng của nhóm
├─ du_lieu/             số liệu do thầy đưa (tạm thời chưa có file .csv)
│  └─ NGUON.md          nguồn, ngày tải
├─ z3/
│  └─ toi_uu.smt2
└─ lean/                project Mathlib
   └─ ToiUu.lean
```

### Trạng thái và phân công

| File (trong `hoi_quy_chinh_xac/`) | Trạng thái | Người code |
|---|---|---|
| `giai_he.py` | rỗng, chờ code | |
| `hoi_quy.py` | rỗng, chờ code | |
| `nhap_du_lieu.py` | rỗng, chờ code | |
| `main.py` | rỗng, chờ code | |
| `chung_chi.py` | rỗng, chờ code | |
| `sinh_smt2.py` | rỗng, chờ code | |
| `sinh_lean.py` | rỗng, chờ code | |
| `doi_chieu_float.py` | rỗng, chờ code | |
| `doi_chieu_chuan_hoa.py` | rỗng, chờ code | |
| `kiem_rang_buoc.py` | rỗng, chờ code | |
| `kiem_tra.py` | rỗng, chờ code | |
| `du_lieu/NGUON.md` | rỗng, chờ code | |
| `z3/toi_uu.smt2` | rỗng, chờ code | |
| `lean/ToiUu.lean` | rỗng, chờ code | |

Kết quả chấm thật của từng file: xem mục [Chấm tự động (CI)](#chấm-tự-động-ci).

### Quy ước chung
- Không dùng `if` / `elif` / `else`, kể cả `if` một dòng, `if` trong comprehension và `match` (theo cây trên, `kiem_rang_buoc.py` dùng để kiểm tra).
- Không dùng dict, set hay bảng băm (hash map) nào khác, kể cả gọi `dict()`, `set()`, `frozenset()`, `hash()`.
- Chỉ dùng thư viện chuẩn Python, không gọi API.
- Cùng dữ liệu luôn cho cùng kết quả.

CI kiểm tự động các quy tắc trên cho mọi file `.py`.

Lưu ý về `lean/`: hiện mới có `ToiUu.lean` rỗng, **chưa** có `lakefile`, `lean-toolchain` hay Mathlib (project Lean cần được dựng riêng).

## Chấm tự động (CI)

Mỗi lần push lên `main` hoặc mở/cập nhật pull request, GitHub Actions chạy `python3 cong_cu/cham.py` và hiện bảng kết quả ở trang Summary của lần chạy (tab **Actions**). Chạy trên máy cũng được: `python3 cong_cu/cham.py` (cần Python ≥ 3.10; Z3 không bắt buộc).

| Kết quả | Nghĩa |
|---|---|
| chưa code | file còn rỗng, không tính lỗi |
| đạt | đúng quy tắc chung và đúng đặc tả |
| lỗi | sai quy tắc hoặc sai đặc tả; cột ghi chú cho biết chỗ sai |
| bỏ qua | máy chưa cài Z3 nên chưa chấm phần Z3 (CI có cài sẵn) |

CI đỏ **không chặn merge**: đỏ thì sửa tới khi xanh.

Ngoài từng file, CI còn kiểm danh sách khoá file, test của bản tham khảo, và quy tắc chung cho `cong_cu/`, `tests/`, `rational_regression/`.

### Đặc tả từng file

Mọi file `.py` phải qua quy tắc chung trước, rồi mới kiểm đặc tả. Dữ liệu và kết quả đều là `Fraction`.

| File | Phải có | CI kiểm |
|---|---|---|
| `giai_he.py` | `giai(A, b)`: giải A·w = b, trả list `Fraction` | hệ [[4,6],[6,14]]·w = [9,18] ra [9/10, 9/10]; hệ cần đổi hàng; hệ 3×3 ra [2, 3, −1]; ma trận suy biến phải ném `ZeroDivisionError` |
| `hoi_quy.py` | `hoi_quy(rows)`: mỗi hàng là x₁ … xₖ, y (cột cuối là y); trả w = [hệ số chặn, w₁, …, wₖ] | 4 điểm (0,1), (1,2), (2,2), (3,4) ra [9/10, 9/10]; dữ liệu y = 1 + 2x₁ − 3x₂ ra [1, 2, −3] |
| `nhap_du_lieu.py` | `doc(tep)`: đọc CSV có dòng tiêu đề, trả các hàng `Fraction` | `0.1` ra đúng 1/10, `1/3` ra 1/3, mọi giá trị là `Fraction` |
| `main.py` | chạy được bằng `python3 main.py`, không cần tham số | thoát với mã 0 |
| `chung_chi.py` | `kiem_chung(rows, w)`: `True` khi Xᵀ(Xw − y) = 0 đúng tuyệt đối, ngược lại `False` | nghiệm đúng ra `True`; lệch 1/1000 ra `False` |
| `sinh_smt2.py` | `sinh_smt2(rows, w)`: trả văn bản SMT-LIB hỏi "có v ≠ w nào mà SSE(v) ≤ SSE(w) không" | có `(check-sat)`; Z3 trả `unsat` với nghiệm đúng, `sat` với w = [1, 1] |
| `sinh_lean.py` | `sinh_lean(rows, w)`: trả văn bản Lean 4 chứng minh w tối ưu | có `theorem`, không có `sorry` hay `native_decide` (ngoài chú thích) |
| `doi_chieu_float.py`, `doi_chieu_chuan_hoa.py`, `kiem_tra.py` | chạy được không cần tham số | thoát với mã 0 |
| `kiem_rang_buoc.py` | `kiem_tra_tep(duong_dan)`: trả danh sách vi phạm, rỗng nếu file sạch | bắt được `if` và dict trong file mẫu; file sạch trả rỗng |
| `z3/toi_uu.smt2` | bài toán Z3 cho ví dụ 4 điểm | Z3 trả `unsat` |
| `lean/ToiUu.lean` | chứng minh Lean cho ví dụ 4 điểm | có `theorem`, không có `sorry` hay `native_decide` (ngoài chú thích) |

`du_lieu/NGUON.md` không được chấm. CI **chưa biên dịch** file Lean vì cần Mathlib (vài GB), nên chỉ kiểm nội dung; muốn chắc chắn thì chạy Lean trên máy.

## Khoá file bằng mã băm (SHA-256)

Khi một file hay thư mục đã xong, khoá lại để không ai sửa nhầm:

```bash
python3 cong_cu/khoa.py khoa hoi_quy_chinh_xac/giai_he.py   # khoá (file hoặc cả thư mục)
python3 cong_cu/khoa.py kiem                                 # kiểm mọi file đã khoá
python3 cong_cu/khoa.py mo hoi_quy_chinh_xac/giai_he.py     # mở khoá
```

- Danh sách nằm ở `khoa/khoa.sha256`, mỗi dòng `<mã SHA-256>  <đường dẫn>`. Đây là danh sách văn bản, không phải dict, và đọc được bằng `sha256sum -c khoa/khoa.sha256`.
- File đã khoá mà bị sửa hoặc bị xoá thì CI đỏ. Muốn sửa thật: sửa xong, chạy lại lệnh `khoa` cho file đó trong cùng pull request và ghi lý do.
- Mã được tính sau khi đổi CRLF thành LF, nên máy Windows và Linux cho cùng kết quả.
- Đang khoá: `.github/workflows/cham.yml`, `cong_cu/`, `rational_regression/`, `tests/`, `examples/`, `LICENSE`.

## Bản tham khảo đã có: `rational_regression/`

Bản cài đặt này đã có sẵn trong repo (kèm test), nằm ngoài khung ở trên. Chỉ `cli.py` được sửa để bỏ dict, theo quy ước chung.

### Phương pháp / Method
Giải hệ phương trình chuẩn `(XᵀX)·β = Xᵀy` bằng khử Gauss–Jordan trên `Fraction`.
Nếu `XᵀX` suy biến (ví dụ có cột trùng lặp / tỉ lệ), chương trình báo `SingularMatrixError`.

### Sử dụng / Usage
CSV có dòng tiêu đề; **cột cuối là y**. Giá trị có thể là số nguyên, thập phân (`0.1` = đúng 1/10) hoặc phân số (`3/4`).

```bash
# Hồi quy tuyến tính (mọi cột trừ cột cuối là biến x1, x2, ...)
python3 -m rational_regression examples/sample.csv --mode linear

# Hồi quy đa thức bậc 2 theo cột đầu tiên
python3 -m rational_regression examples/sample.csv --mode poly --degree 2
```

Ví dụ kết quả / Example output:
```
y = 11/10 + 11/10*x
coefficients:
  intercept = 11/10
  x = 11/10
SSE = 27/10
R^2 = 121/175
```

### Dùng trong Python / Library use
```python
from rational_regression import fit_linear, fit_polynomial
fit_linear([[0], [1], [2]], ["1/3", "7/3", "13/3"])   # [Fraction(1, 3), Fraction(2, 1)]
fit_polynomial([0, 1, 2, 3], [4, 3, "22/5", "37/5"], 2)
```

### Kiểm thử / Tests
```bash
python3 -m unittest discover -s tests -v
```

## Giấy phép

Phát hành theo [giấy phép MIT](LICENSE). Copyright (c) 2026 Ng Duy, Hữu Phước, Phúc Thiện. Ai cũng được dùng, sao chép, sửa và phân phối, kể cả cho mục đích thương mại, miễn là giữ nguyên dòng bản quyền và nội dung giấy phép.
