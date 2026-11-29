# HỒI QUY CHÍNH XÁC TRÊN SỐ HỮU TỈ
Dự án bài tập lớn của(Ng Duy, Hữu Phước, Phúc Thiện)

## Hồi Quy Chính Xác Trên Số Hữu Tỉ (Exact Regression over the Rationals)

Hồi quy bình phương tối thiểu tính **chính xác tuyệt đối** bằng số hữu tỉ (`fractions.Fraction`):
không dùng số thực dấu phẩy động, không làm tròn, cùng dữ liệu luôn cho cùng kết quả.
Chỉ dùng thư viện chuẩn Python 3, không cần cài thêm gói hay API nào.

Least-squares regression computed exactly with rational numbers. It uses no floating point,
so the same input always produces the same output. It needs only the Python 3 standard library.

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
