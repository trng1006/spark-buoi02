# Bài tập 16. So sánh CSV và Parquet

## 1. Yêu cầu
- Chạy Ví dụ 4 với 2 triệu và 10 triệu dòng.
- Ghi lại dung lượng thư mục CSV/Parquet và thời gian đọc + tính điểm trung bình theo ngành với mỗi định dạng (chạy 3 lần, lấy trung bình).

## 2. Cách làm
- Chạy [bt16_csv_parquet.py](bt16_csv_parquet.py) ở chế độ `local[*]`:
  ```bash
  spark-submit --master "local[*]" bt16_csv_parquet.py
  ```

## 3. Kết quả
| Quy mô | Dung lượng CSV (MB) | Dung lượng Parquet (MB) | Thời gian TB CSV (s) | Thời gian TB Parquet (s) |
|---|---:|---:|---:|---:|
| 2 triệu dòng | `29.06 MB` | `9.43 MB` (~3.1× nhỏ hơn) | `3.249 s` (`[4.268, 3.047, 2.431]`) | **`0.565 s`** (`[0.791, 0.511, 0.394]`, nhanh hơn ~5.8×) |
| 10 triệu dòng | `149.56 MB` | `47.12 MB` (~3.2× nhỏ hơn) | `8.894 s` (`[8.922, 9.101, 8.659]`) | **`0.493 s`** (`[0.510, 0.509, 0.460]`, nhanh hơn ~18×) |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Parquet nhỏ hơn CSV nhiều lần nhờ lưu trữ theo cột (*columnar*), nén Snappy và Dictionary Encoding (cột `major` chỉ có 3 giá trị).
- Parquet đọc nhanh hơn hẳn CSV vì có sẵn schema (không cần `inferSchema`), kết hợp *column pruning* (bỏ cột `id`) và *predicate pushdown*.
