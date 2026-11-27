# Bài tập 2. Quan sát cụm Standalone nhiều máy

## 1. Yêu cầu
- Mở `http://spark-master:8080`, ghi lại địa chỉ `spark://...`, số worker `ALIVE`, tổng số core, tổng bộ nhớ của cụm và địa chỉ IP của từng worker.
- Đối chiếu với giá trị `SPARK_WORKER_CORES`, `SPARK_WORKER_MEMORY` đã cấu hình.
- Trả lời câu hỏi: *Vì sao cần xóa dòng `127.0.1.1 <tên-máy>` trong `/etc/hosts` của máy master?*

## 2. Cách làm
- Khởi động cụm bằng `start-all.sh`, truy cập Web UI tại `http://spark-master:8080` (hoặc kiểm tra JSON API bằng `curl -s http://spark-master:8080/json/`).
- Đối chiếu cấu hình trong `$SPARK_HOME/conf/spark-env.sh` (`SPARK_WORKER_CORES=2`, `SPARK_WORKER_MEMORY=2g`).

## 3. Kết quả
| Thông số trên Spark Master UI (`:8080`) | Giá trị cấu hình / kỳ vọng | Giá trị quan sát thực tế |
|---|---|---|
| Spark Master URL | `spark://spark-master:7077` | `spark://spark-master:7077` (`ALIVE`) |
| Alive Workers | `2` (`ALIVE`) | `2` (`ALIVE`) |
| Tổng số Core | `4 Total` (`2` core / worker) | `4` (`0` used / `4` free) |
| Tổng bộ nhớ | `4.0 GiB Total` (`2g` / worker) | `4096` MB (`2048` MB / worker) |
| Worker 1 / Worker 2 IP | `192.168.1.11` / `192.168.1.12` | `172.18.0.3:8081` / `172.18.0.2:8081` |

> Chụp ảnh giao diện `http://spark-master:8080` lưu thành `bt02_1.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Trả lời câu hỏi:** Ubuntu thường có sẵn dòng `127.0.1.1 <tên-máy>` trong `/etc/hosts`. Nếu hostname của máy master trùng `spark-master`, lệnh phân giải tên trả về `127.0.1.1` khiến tiến trình Master chỉ lắng nghe ở địa chỉ loopback nội bộ (`127.0.1.1:7077`) thay vì IP mạng LAN (`192.168.1.10`). Khi xóa/comment (`#`) dòng này, `spark-master` phân giải đúng về IP mạng LAN nên các Worker ở máy khác mới kết nối được.
