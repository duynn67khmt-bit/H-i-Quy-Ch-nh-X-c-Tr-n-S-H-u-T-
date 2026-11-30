# Nguồn dữ liệu

File trong thư mục này giữ **nguyên như lúc tải về**, không sửa tay. Cột thừa thì bỏ qua lúc đọc bằng cách chọn cột, ví dụ:

```bash
python3 -m rational_regression hoi_quy_chinh_xac/du_lieu/cars.csv --x speed --y dist
```

| File | Nguồn | Ngày lấy | Mô tả |
|---|---|---|---|
| `cars.csv` | Rdatasets, bản CSV của bộ `cars` trong R: https://github.com/vincentarelbundock/Rdatasets/blob/master/csv/datasets/cars.csv | 2026-12-01 | 50 dòng đo từ những năm 1920 (Ezekiel, 1930). `speed`: tốc độ (mph), `dist`: quãng đường phanh (ft). Cột đầu `rownames` chỉ là số thứ tự, không dùng làm biến. |

Khi thêm bộ dữ liệu mới, ghi thêm một dòng: tên file, đường dẫn tải, ngày tải, ý nghĩa các cột, và cách đánh dấu ô thiếu (nếu có).
