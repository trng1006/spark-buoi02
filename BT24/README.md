# Bài tập 24. Script quản lý cụm

## 1. Yêu cầu
- Viết script bash `cluster.sh` với các lệnh `start`, `stop`, `status`: `start/stop` gọi `start-all.sh`/`stop-all.sh`; `status` dùng `ssh` chạy `jps` trên từng máy và dùng `curl -s -o /dev/null -w "%{http_code}"` kiểm tra cổng `8080`, in bảng trạng thái `OK`/`LỖI`.

## 2. Cách làm
- Tạo và cấp quyền thực thi cho [cluster.sh](cluster.sh) (đã lưu chuẩn dòng `LF`):
  ```bash
  chmod +x cluster.sh
  ./cluster.sh start
  ./cluster.sh status
  ./cluster.sh stop
  ./cluster.sh status
  ```

## 3. Kết quả
- Khi cụm đang chạy: `Master` báo `OK (Master)`, các `Worker` báo `OK (Worker)`, Web UI `:8080` báo `OK (HTTP 200)`.
- Khi cụm dừng: các tiến trình và HTTP trả về `LOI` (`HTTP 000`). Chụp ảnh 3 lệnh lưu thành `bt24_1.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Script đọc danh sách worker trực tiếp từ `$SPARK_HOME/conf/workers` và kiểm tra đồng thời cả tiến trình JVM (`jps`) lẫn HTTP Web UI `:8080`, giúp kiểm tra sức khỏe toàn cụm chỉ bằng một lệnh duy nhất.
