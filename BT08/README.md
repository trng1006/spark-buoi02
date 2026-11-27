# Bài tập 8. Đếm phần tử chia hết bằng PySpark

## 1. Yêu cầu
- Tạo RDD từ `range(1, 101)`. Đếm số phần tử chia hết cho 3, cho 5 và cho cả 3 và 5.
- Kiểm tra lại bằng vòng lặp Python và bằng công thức đếm bội số.

## 2. Cách làm
- Chạy [bt08_divisible.py](bt08_divisible.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt08_divisible.py
  ```

## 3. Kết quả
| Điều kiện | PySpark RDD | Vòng lặp Python | Công thức $\lfloor 100 / k \rfloor$ |
|---|---:|---:|---:|
| Chia hết cho 3 | `33` | `33` | `33` |
| Chia hết cho 5 | `20` | `20` | `20` |
| Chia hết cho cả 3 và 5 (`15`) | `6` | `6` | `6` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Cả 3 phương pháp (PySpark RDD, vòng lặp Python thuần, công thức toán học $\lfloor 100/k \rfloor$) cho kết quả khớp tuyệt đối: `33`, `20`, `6`.
