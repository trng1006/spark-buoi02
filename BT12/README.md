# Bài tập 12. Ảnh hưởng của số luồng và số phân vùng

## 1. Yêu cầu
- Đo thời gian cộng 10 triệu số với `master` là `local[1]`, `local[2]`, `local[*]`, `spark://spark-master:7077` và số phân vùng `1, 2, 4, 8`. Mỗi cấu hình chạy 3 lần, lấy trung bình và lập bảng.
- Trả lời: *Vì sao chạy trên cụm có thể chậm hơn `local[*]` với bài toán nhỏ?*

## 2. Cách làm
- Chạy [bt12_benchmark.py](bt12_benchmark.py) trên `spark-master`:
  ```bash
  python3 bt12_benchmark.py
  ```

## 3. Kết quả
| Master | Số phân vùng | Lần 1 (s) | Lần 2 (s) | Lần 3 (s) | Trung bình (s) |
|---|---:|---:|---:|---:|---:|
| `local[1]` | 1 | 1.254 | 0.158 | 0.150 | 0.521 |
| `local[1]` | 2 | 0.637 | 0.162 | 0.158 | 0.319 |
| `local[1]` | 4 | 0.755 | 0.336 | 0.347 | 0.479 |
| `local[1]` | 8 | 0.974 | 0.539 | 0.546 | 0.686 |
| `local[2]` | 1 | 0.593 | 0.130 | 0.144 | 0.289 |
| `local[2]` | 2 | 0.619 | 0.140 | 0.154 | 0.304 |
| `local[2]` | 4 | 0.593 | 0.166 | 0.189 | 0.316 |
| `local[2]` | 8 | 0.699 | 0.282 | 0.286 | 0.422 |
| `local[*]` | 1 | 0.583 | 0.116 | 0.121 | 0.273 |
| `local[*]` | 2 | 0.536 | 0.085 | 0.085 | **0.236** |
| `local[*]` | 4 | 0.589 | 0.090 | 0.078 | 0.252 |
| `local[*]` | 8 | 0.603 | 0.166 | 0.203 | 0.324 |
| `spark://spark-master:7077` | 1 | 4.900 | 0.145 | 0.955 | 2.000 |
| `spark://spark-master:7077` | 2 | 4.965 | 0.953 | 0.139 | 2.019 |
| `spark://spark-master:7077` | 4 | 5.448 | 0.155 | 0.164 | 1.922 |
| `spark://spark-master:7077` | 8 | 5.269 | 0.259 | 0.255 | 1.927 |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao cụm chậm hơn `local[*]` ở bài toán nhỏ:** Với 10 triệu số nguyên, tính toán thực tế chỉ mất vài trăm mili-giây. Khi chạy trên cụm Standalone, Spark tốn thêm chi phí cấp phát executor, serialize dữ liệu gửi qua mạng TCP tới worker, lập lịch RPC và thu kết quả về — phần *overhead* mạng này lớn hơn lợi ích song song trên bài toán nhỏ.
