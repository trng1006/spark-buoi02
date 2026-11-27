# Bài tập 14. Phân tích tệp nhật ký truy cập web

## 1. Yêu cầu
- Tạo tệp `access.log` tối thiểu 30 dòng.
- Dùng RDD để: (a) đếm số yêu cầu theo mã trạng thái; (b) tìm 5 địa chỉ IP gửi nhiều nhất; (c) tính tỷ lệ `%` yêu cầu có mã `4xx` hoặc `5xx`. Gửi lên cụm bằng `spark-submit`.

## 2. Cách làm
- Tệp dữ liệu (60 dòng): [access.log](access.log).
- Mã nguồn: [bt14_log_analysis.py](bt14_log_analysis.py).
- Lệnh chạy:
  ```bash
  spark-submit --master spark://spark-master:7077 bt14_log_analysis.py file:///home/$USER/data/access.log
  ```

## 3. Kết quả
### (a) Số yêu cầu theo mã HTTP
| Mã HTTP | Số yêu cầu |
|---|---:|
| `200` | `14` |
| `201` | `2` |
| `301` | `6` |
| `400` | `4` |
| `401` | `4` |
| `403` | `6` |
| `404` | `14` |
| `500` | `4` |
| `502` | `6` |

### (b) Top 5 IP gửi nhiều nhất
| Địa chỉ IP | Số yêu cầu |
|---|---:|
| `10.0.0.5` | `15` |
| `172.16.0.14` | `9` |
| `192.168.1.21` | `8` |
| `192.168.1.50` | `7` |
| `10.0.0.12` | `6` |

### (c) Tỷ lệ lỗi `4xx` / `5xx`
- Số yêu cầu lỗi: **38 / 60** = **63.33%**.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Các phép `map` → `reduceByKey` và `takeOrdered(5, ...)` xử lý hiệu quả trên RDD log văn bản mà không cần `collect()` toàn bộ log về Driver.
