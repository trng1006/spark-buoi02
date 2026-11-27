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
| `local[1]` | 1 / 2 / 4 / 8 | ... | ... | ... | ... |
| `local[2]` | 1 / 2 / 4 / 8 | ... | ... | ... | ... |
| `local[*]` | 1 / 2 / 4 / 8 | ... | ... | ... | ... |
| `spark://spark-master:7077` | 1 / 2 / 4 / 8 | ... | ... | ... | ... |

> *(Điền bảng số liệu đầy đủ từ `bt12_output.txt` sau khi chạy trên GitHub Actions / Codespaces.)*

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao cụm chậm hơn `local[*]` ở bài toán nhỏ:** Với 10 triệu số nguyên, tính toán thực tế chỉ mất vài trăm mili-giây. Khi chạy trên cụm Standalone, Spark tốn thêm chi phí cấp phát executor, serialize dữ liệu gửi qua mạng TCP tới worker, lập lịch RPC và thu kết quả về — phần *overhead* mạng này lớn hơn lợi ích song song trên bài toán nhỏ.
