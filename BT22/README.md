# Bài tập 22. Thống kê nhiều chỉ số trong một lần duyệt

## 1. Yêu cầu
- Tạo bằng Python tệp `temperature.csv` gồm 100.000 dòng `(thành phố, nhiệt độ)` với 10 thành phố, nhiệt độ `15–40 °C` (cố định `random.seed`).
- Dùng `aggregateByKey` tính đồng thời min, max, trung bình theo thành phố qua 1 lần duyệt; đối chiếu với `DataFrame.groupBy().agg()`.

## 2. Cách làm
- Mã sinh dữ liệu (`random.seed(42)`): [bt22_gen_temp.py](bt22_gen_temp.py) → đã sinh [temperature.csv](temperature.csv).
- Mã Spark: [bt22_temp_stats.py](bt22_temp_stats.py).
- Lệnh chạy:
  ```bash
  spark-submit --master spark://spark-master:7077 bt22_temp_stats.py file:///home/$USER/data/temperature.csv
  ```

## 3. Kết quả
| Thành phố | Số mẫu (`count`) | Nhỏ nhất (`°C`) | Lớn nhất (`°C`) | Trung bình (`°C`) |
|---|---:|---:|---:|---:|
| Can Tho | `9897` | `15.00` | `40.00` | `27.3545` |
| Da Lat | `10172` | `15.00` | `40.00` | `27.4805` |
| Da Nang | `10077` | `15.00` | `39.99` | `27.4946` |
| Ha Noi | `9835` | `15.01` | `40.00` | `27.4936` |
| Hai Phong | `9948` | `15.00` | `40.00` | `27.4882` |
| Hue | `9880` | `15.00` | `40.00` | `27.6039` |
| Nha Trang | `10085` | `15.00` | `40.00` | `27.2783` |
| Quy Nhon | `9926` | `15.00` | `40.00` | `27.4566` |
| TP HCM | `10136` | `15.00` | `39.99` | `27.4298` |
| Vung Tau | `10044` | `15.00` | `40.00` | `27.6342` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- `aggregateByKey((inf, -inf, 0.0, 0), seq_op, comb_op)` giữ nguyên 4 giá trị tích lũy trong cùng 1 tuple nên tính được đồng thời `min`, `max`, `avg` chỉ qua **1 lần đọc** và **1 lần Shuffle**, kết quả khớp hoàn toàn với `DataFrame.groupBy().agg()`.
