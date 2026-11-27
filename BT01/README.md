# Bài tập 1. Kiểm tra cài đặt Spark trên Ubuntu

## 1. Yêu cầu
- Trên từng máy (`spark-master`, `spark-worker1`, `spark-worker2`), chạy `java -version`, `echo $SPARK_HOME`, `spark-submit --version`.
- Sau khi khởi động cụm (`start-all.sh`), chạy `jps` trên cả 3 máy và xác định máy chạy `Master`, máy chạy `Worker`.

## 2. Cách làm
- Chạy kịch bản [commands.sh](commands.sh) trên từng node (hoặc từ `spark-master` qua SSH):
  ```bash
  start-all.sh
  jps
  ssh spark-worker1 $JAVA_HOME/bin/jps
  ssh spark-worker2 $JAVA_HOME/bin/jps
  ```

## 3. Kết quả
| Máy (Hostname) | IP dự kiến | `$SPARK_HOME` | Tiến trình JVM (`jps`) | Vai trò |
|---|---|---|---|---|
| `spark-master` | `172.18.0.x` (Docker) | `/opt/spark` | `48 Master`, `188 Jps` | Điều phối cụm (Master) |
| `spark-worker1` | `172.18.0.3` | `/opt/spark` | `56 Worker`, `135 Jps` | Nút tính toán (Worker 1) |
| `spark-worker2` | `172.18.0.2` | `/opt/spark` | `55 Worker`, `134 Jps` | Nút tính toán (Worker 2) |

> Chụp ảnh terminal cả 3 máy khi chạy trên cụm lưu thành `bt01_1.png`, `bt01_2.png`, `bt01_3.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Cụm khởi động thành công khi trên `spark-master` có đúng tiến trình `Master` và trên mỗi máy worker có đúng tiến trình `Worker`, đồng thời `spark-submit --version` hiển thị Apache Spark 3.5.3 trên cả 3 máy.
