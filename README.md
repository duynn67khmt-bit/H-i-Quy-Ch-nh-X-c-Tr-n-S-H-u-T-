# HỒI QUY CHÍNH XÁC TRÊN SỐ HỮU TỈ
Dự án bài tập lớn của (Ng Duy, Hữu Phước, Phúc Thiện)

## Hồi Quy Chính Xác Trên Số Hữu Tỉ (Exact Regression over the Rationals)

Hồi quy bình phương tối thiểu tính **chính xác tuyệt đối** bằng số hữu tỉ (`fractions.Fraction`):
không dùng số thực dấu phẩy động, không làm tròn, cùng dữ liệu luôn cho cùng kết quả.
Chỉ dùng thư viện chuẩn Python 3, không cần cài thêm gói hay API nào.

Least-squares regression computed exactly with rational numbers. It uses no floating point,
so the same input always produces the same output. It needs only the Python 3 standard library.

## Cấu trúc dự án (khung để nhóm code)

Thư mục `hoi_quy_chinh_xac/` là **khung đặt sẵn tên file**, cả nhóm sẽ tự code từng file. Các file đánh ✅ và `du_lieu/NGUON.md` đã có nội dung; các file còn lại **đang rỗng (0 byte)**.

Trong các file ✅, `doi_chieu_chuan_hoa.py` chạy được ngay bằng Python. `z3/toi_uu.smt2` và `lean/ToiUu.lean` đã có nội dung nhưng **chưa chạy thử** (cần cài Z3, và dựng project Lean có Mathlib).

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
├─ doi_chieu_chuan_hoa.py  ✅
├─ kiem_rang_buoc.py    không if, chỉ stdlib
├─ kiem_tra.py          4 điểm, cars khớp R
├─ du_lieu/
│  ├─ NGUON.md          nguồn, ngày tải
│  ├─ vi_du_4_diem.csv
│  ├─ cars.csv          ✅
│  ├─ winequality-red.csv
│  └─ co2_mm_mlo.csv
├─ z3/
│  └─ toi_uu.smt2       ✅ chưa chạy
└─ lean/                project Mathlib
   └─ ToiUu.lean        ✅ chưa chạy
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
| `doi_chieu_chuan_hoa.py` | ✅ đã có, chạy được | |
| `kiem_rang_buoc.py` | rỗng, chờ code | |
| `kiem_tra.py` | rỗng, chờ code | |
| `du_lieu/NGUON.md` | đã có mục `cars.csv`, thêm dòng khi tải bộ mới | |
| `du_lieu/vi_du_4_diem.csv` | rỗng, chờ code | |
| `du_lieu/cars.csv` | ✅ đã có (bản gốc từ Rdatasets, có cột `rownames`) | |
| `du_lieu/winequality-red.csv` | rỗng, chờ code | |
| `du_lieu/co2_mm_mlo.csv` | rỗng, chờ code | |
| `z3/toi_uu.smt2` | ✅ đã có, chưa chạy thử | |
| `lean/ToiUu.lean` | ✅ đã có, chưa chạy thử | |


### Quy ước chung
- Không dùng `if` / `elif` / `else` (theo cây trên, `kiem_rang_buoc.py` dùng để kiểm tra).
- Không dùng dict / bảng băm (hash map).
- Chỉ dùng thư viện chuẩn Python, không gọi API.
- Cùng dữ liệu luôn cho cùng kết quả.

Lưu ý về `lean/`: hiện mới có `ToiUu.lean`, **chưa** có `lakefile`, `lean-toolchain` hay Mathlib (project Lean cần được dựng riêng).

## Bản tham khảo đã có: `rational_regression/`

Bản cài đặt này đã có sẵn trong repo (kèm test), nằm ngoài khung ở trên.

### Phương pháp / Method
Giải hệ phương trình chuẩn `(XᵀX)·β = Xᵀy` bằng khử Gauss–Jordan trên `Fraction`.
Nếu `XᵀX` suy biến (ví dụ có cột trùng lặp / tỉ lệ), chương trình báo `SingularMatrixError`.

### Sử dụng / Usage
CSV có dòng tiêu đề. Mặc định **cột cuối là y**, mọi cột còn lại là x. Dùng `--x` và `--y` để chọn cột theo tên; cột không được chọn (như `rownames`) bị bỏ qua. Giá trị có thể là số nguyên, thập phân (`0.1` = đúng 1/10) hoặc phân số (`3/4`).

```bash
# Hồi quy tuyến tính (mọi cột trừ cột cuối là biến x1, x2, ...)
python3 -m rational_regression examples/sample.csv --mode linear

# Hồi quy đa thức bậc 2 theo cột x đầu tiên
python3 -m rational_regression examples/sample.csv --mode poly --degree 2

# Chọn cột theo tên: bộ cars có cột rownames ở đầu, phải bỏ qua
python3 -m rational_regression hoi_quy_chinh_xac/du_lieu/cars.csv --x speed --y dist
# -> y = -301042/17125 + 26937/6850*speed  (≈ -17.579095 + 3.932409*speed, khớp lm(dist ~ speed) của R)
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
