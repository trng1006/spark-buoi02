# Bài tập 17. Phép nối trên RDD

## 1. Yêu cầu
- Tạo hai RDD: sinh viên `(mã, tên)` và điểm `(mã, môn, điểm)`. Dùng `join` ghép, tính điểm TB theo sinh viên và xếp hạng giảm dần. Xử lý sinh viên chưa có điểm bằng `leftOuterJoin`.
- Trả lời: *Kết quả của `join` và `leftOuterJoin` khác nhau thế nào?*

## 2. Cách làm
- Chạy [bt17_rdd_join.py](bt17_rdd_join.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt17_rdd_join.py
  ```

## 3. Kết quả
### Kết quả `join` (Inner Join – 4 SV)
| Hạng | Mã SV | Họ tên | Điểm TB |
|---:|---|---|---:|
| 1 | `SV03` | Le Van C | `9.25` |
| 2 | `SV01` | Nguyen Van A | `8.75` |
| 3 | `SV02` | Tran Thi B | `7.5` |
| 4 | `SV04` | Pham Thi D | `6.5` |

### Kết quả `leftOuterJoin` (5 SV)
| Mã SV | Họ tên | Điểm TB |
|---|---|---:|
| `SV03` | Le Van C | `9.25` |
| `SV01` | Nguyen Van A | `8.75` |
| `SV02` | Tran Thi B | `7.5` |
| `SV04` | Pham Thi D | `6.5` |
| `SV05` | Hoang Van E | `Chưa có điểm (None)` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **`join` vs `leftOuterJoin`:** `join` (inner join) chỉ giữ sinh viên có mặt ở cả 2 RDD nên `SV05 (Hoang Van E)` bị loại bỏ; `leftOuterJoin` giữ toàn bộ RDD bên trái (`students`), gắn `None` cho sinh viên chưa có điểm để dễ dàng kiểm tra và xử lý.
