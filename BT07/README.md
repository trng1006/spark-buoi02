# Bài tập 7. Tìm hiểu phân vùng (partition)

## 1. Yêu cầu
- Tạo RDD bằng `sc.parallelize(range(100), 4)`, xem `getNumPartitions()` và `glom().map(len).collect()`.
- Lặp lại với `3` và `7` phân vùng; thử `repartition(2)` và `coalesce(2)`.
- Trả lời: *Spark chia dữ liệu thế nào khi không chia hết? `repartition` và `coalesce` khác nhau ra sao?*

## 2. Cách làm
- Chạy [bt07_partitions.py](bt07_partitions.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt07_partitions.py
  ```

## 3. Kết quả
- `parallelize(range(100), 4)`: `numPartitions=4`, kích thước `[25, 25, 25, 25]`.
- `parallelize(range(100), 3)`: `numPartitions=3`, kích thước `[33, 33, 34]`.
- `parallelize(range(100), 7)`: `numPartitions=7`, kích thước `[14, 14, 14, 14, 14, 15, 15]`.
- `repartition(2)` và `coalesce(2)`: đều ra `2` phân vùng (kích thước xấp xỉ `[50, 50]`).

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Chia khi không chia hết:** `ParallelCollectionRDD` chia chỉ số `[floor(i*N/P), floor((i+1)*N/P))`, nên kích thước các phân vùng chênh nhau tối đa 1 phần tử.
- **`repartition` vs `coalesce`:** `repartition(n)` luôn thực hiện **full shuffle** qua mạng (tăng/giảm đều được và phân bổ đều); `coalesce(n)` mặc định (`shuffle=False`) gộp các phân vùng ngay trên cùng node để giảm số phân vùng mà **không shuffle**, nhanh hơn nhưng không tăng được số phân vùng và có thể lệch kích thước.
