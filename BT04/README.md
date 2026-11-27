# Bài tập 4. Thống kê mô tả trên RDD số

## 1. Yêu cầu
- Cho dãy điểm kiểm tra `[3, 8, 1, 9, 4, 7, 10, 6]`.
- Dùng PySpark tính tổng, min, max, trung bình, `stdev()` và số phần tử lớn hơn trung bình; so sánh với `rdd.stats()` và Python thuần (`statistics.pstdev`).

## 2. Cách làm
- Chạy mã nguồn [bt04_stats.py](bt04_stats.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt04_stats.py
  ```

## 3. Kết quả
| Chỉ số | PySpark RDD (`sum/min/max/mean/stdev`) | `rdd.stats()` | Python thuần (`statistics`) |
|---|---|---|---|
| Tổng (`sum`) | `48` | *(count=8, mean=6)* | `48` |
| Nhỏ nhất (`min`) | `1` | `1.0` | `1` |
| Lớn nhất (`max`) | `10` | `10.0` | `10` |
| Trung bình (`mean`) | `6.0` | `6.0` | `6` |
| Độ lệch chuẩn (`pstdev`) | `2.915476` | `2.915476` | `2.915476` |
| Số phần tử > trung bình | `4` (`[8, 9, 7, 10]`) | — | `4` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Cả 3 cách tính cho kết quả trùng khớp hoàn toàn.
- Lưu ý: `rdd.stdev()` và `rdd.stats().stdev()` tính độ lệch chuẩn tổng thể (chia $N = 8$), tương ứng với `statistics.pstdev()` trong Python thuần chứ không phải `statistics.stdev()` (chia $N - 1$).
