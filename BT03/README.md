# Bài tập 3. Phân biệt transformation và action

## 1. Yêu cầu
- Với đoạn lệnh Scala (`parallelize(1 to 100)` → `map(_ * 3)` → `filter(_ % 2 == 0)` → `println(rdd3.count())`), chỉ ra dòng nào kích hoạt tính toán trên cụm, dòng nào chỉ ghi nhận kế hoạch thực thi.
- Dùng `rdd3.toDebugString` để xem lineage và ghi lại kết quả.

## 2. Cách làm
- Chạy trên `spark-shell` với [bt03_lineage.scala](bt03_lineage.scala) hoặc bằng PySpark với [bt03_lineage.py](bt03_lineage.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt03_lineage.py
  ```

## 3. Kết quả
- **Phân loại từng dòng lệnh:**
  - `val rdd1 = spark.sparkContext.parallelize(1 to 100)`: Khởi tạo RDD gốc (chưa tính toán).
  - `val rdd2 = rdd1.map(_ * 3)`: **Transformation** (lazy, chỉ ghi nhận vào DAG).
  - `val rdd3 = rdd2.filter(_ % 2 == 0)`: **Transformation** (lazy, chỉ ghi nhận vào DAG).
  - `println(rdd3.count())`: **Action** (kích hoạt job tính toán trên cụm, trả về `50`).
- **Kết quả `rdd3.toDebugString` (Scala):**
  ```text
  (4) MapPartitionsRDD[2] at filter at <console>:25 []
   |  MapPartitionsRDD[1] at map at <console>:23 []
   |  ParallelCollectionRDD[0] at parallelize at <console>:23 []
  ```

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Chuỗi `parallelize -> map -> filter` chỉ gồm các phép biến đổi hẹp (*narrow dependency*), không có ranh giới `ShuffledRDD`, nên Spark gộp tất cả vào **1 Stage** duy nhất (pipelining) và chỉ thực sự chạy khi gặp action `count()`.
