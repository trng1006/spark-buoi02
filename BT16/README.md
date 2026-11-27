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
| 2 triệu dòng | *(điền số đo)* | *(điền số đo)* | *(điền TB 3 lần)* | *(điền TB 3 lần)* |
| 10 triệu dòng | *(điền số đo)* | *(điền số đo)* | *(điền TB 3 lần)* | *(điền số đo)* |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Parquet nhỏ hơn CSV nhiều lần nhờ lưu trữ theo cột (*columnar*), nén Snappy và Dictionary Encoding (cột `major` chỉ có 3 giá trị).
- Parquet đọc nhanh hơn hẳn CSV vì có sẵn schema (không cần `inferSchema`), kết hợp *column pruning* (bỏ cột `id`) và *predicate pushdown*.
