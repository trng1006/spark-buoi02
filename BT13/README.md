# Bài tập 13. So sánh `reduceByKey` và `groupByKey`

## 1. Yêu cầu
- Sinh 1 triệu cặp `(khóa, giá trị)` với khóa ngẫu nhiên trong 100 giá trị.
- Tính tổng theo khóa bằng `reduceByKey` và `groupByKey().mapValues(sum)`, so sánh thời gian và lượng Shuffle Write trên Spark UI.

## 2. Cách làm
- Chạy [bt13_reduce_vs_group.py](bt13_reduce_vs_group.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt13_reduce_vs_group.py
  ```

## 3. Kết quả
| Phương pháp | Thời gian chạy (s) | Lượng Shuffle Write (Spark UI `:4040`) | Tiêu thụ RAM |
|---|---:|---:|---|
| `reduceByKey(lambda a, b: a + b)` | *(điền số đo)* | Tối đa `100 × 8 = 800` cặp (vài KB) | Thấp |
| `groupByKey().mapValues(sum)` | *(điền số đo)* | Toàn bộ `1.000.000` cặp | Cao |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- `reduceByKey` thực hiện **map-side combine** (cộng gộp cục bộ theo khóa ngay trong từng phân vùng trước khi shuffle qua mạng), giúp giảm mạnh Shuffle Write.
- `groupByKey().mapValues(sum)` đẩy toàn bộ 1 triệu cặp qua mạng rồi mới gom danh sách giá trị ở reducer để tính tổng, nên chậm hơn, tốn băng thông mạng/đĩa shuffle và dễ gây tràn RAM.
