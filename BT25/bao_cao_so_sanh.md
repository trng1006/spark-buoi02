# Bài tập 25. Báo cáo so sánh hai cách triển khai cụm Spark

## 1. Giới thiệu
Báo cáo này so sánh hai mô hình triển khai cụm **Apache Spark Standalone 3.5.3** (1 Master – 2 Worker) đã thực hành trong hai buổi học:
1. **Cụm Docker trên Windows / một máy (Buổi 01):** chạy nhiều container (`spark-master`, `spark-worker1`, `spark-worker2`) trên cùng một máy chủ vật lý thông qua `docker compose`.
2. **Cụm Standalone cài trực tiếp trên 3 máy Ubuntu (Buổi 02):** cài OpenJDK 11 và Spark trực tiếp trên 3 máy ảo/máy thật riêng biệt giao tiếp qua mạng LAN, `/etc/hosts` và SSH không mật khẩu.

---

## 2. Bảng tổng hợp so sánh theo 6 tiêu chí

| Tiêu chí | Cụm Docker trên Windows (Buổi 01) | Cụm Standalone trên Ubuntu 3 máy (Buổi 02) |
|---|---|---|
| **1. Công sức cài đặt** | **Thấp.** Chỉ cần cài Docker Desktop / Docker Compose và chạy `docker compose up -d`; ảnh `apache/spark:3.5.3` đã đóng gói sẵn Java, Spark, Python. | **Cao hơn.** Phải cài đặt trên cả 3 máy: OpenJDK 11, giải nén Spark, khai báo `JAVA_HOME`/`SPARK_HOME`, sửa `/etc/hosts`, cấu hình SSH không mật khẩu, đồng bộ phiên bản Python. |
| **2. Cách chia sẻ dữ liệu giữa các node** | **Rất thuận tiện.** Dùng Docker bind mount chung (ví dụ `- ./data:/data`) ánh xạ cùng một thư mục host vào tất cả container -> mọi worker thấy ngay dữ liệu không cần copy lại. | **Phức tạp hơn.** Đường dẫn cục bộ `file://` chỉ nằm riêng trên từng máy nên phải dùng `scp` đồng bộ thủ công sang mọi worker, hoặc phải dựng thêm **NFS** / **HDFS**. |
| **3. Quản lý tài nguyên** | Giới hạn tập trung trong `docker-compose.yml` (cả mức container CPU/RAM lẫn `SPARK_WORKER_*`), nhưng các container vẫn chia sẻ chung CPU/RAM của một máy vật lý duy nhất. | Mỗi node có hệ điều hành, CPU, RAM thật/ảo tách biệt; cấu hình qua `SPARK_WORKER_CORES` và `SPARK_WORKER_MEMORY` trong `spark-env.sh`; cấp phát cho từng job qua `--executor-memory`, `--total-executor-cores`. |
| **4. Thời gian chạy Ví dụ 1 (3 lần)** | Lần 1: `___` s, Lần 2: `___` s, Lần 3: `___` s → TB: `___` s *(cần điền số đo thật từ `bt25_benchmark_ex1.py`)* | Lần 1: `___` s, Lần 2: `___` s, Lần 3: `___` s → TB: `___` s *(cần điền số đo thật từ `bt25_benchmark_ex1.py`)* |
| **5. Khả năng mở rộng** | **Hạn chế theo phần cứng 1 máy** (scale-up). Thêm nhiều worker container trên cùng máy chỉ chia nhỏ tài nguyên sẵn có chứ không tăng tổng năng lực phần cứng thật. | **Mở rộng ngang tốt (scale-out).** Có thể bổ sung máy vật lý/ảo mới (`spark-worker3`, `spark-worker4`...) để cộng thêm CPU, RAM và băng thông đĩa thực tế. |
| **6. Tình huống phù hợp** | Học tập cá nhân, phát triển mã nguồn tại chỗ (local dev), kiểm thử nhanh CI/CD trên laptop. | Giảng dạy hạ tầng phân tán, thử nghiệm hiệu năng mạng/node thật, cụm xử lý nội bộ quy mô vừa trước khi chuyển lên YARN/Kubernetes. |

---

## 3. Phân tích chi tiết và kết luận
1. **Về mặt triển khai và chia sẻ dữ liệu:** Docker giúp loại bỏ hầu hết lỗi môi trường (như lệch phiên bản Python *Python in worker has different version* hay lỗi `127.0.1.1` trong `/etc/hosts`), đồng thời giải quyết bài toán chia sẻ tệp qua Docker volume mount. Ngược lại, cài đặt trực tiếp trên 3 máy Ubuntu giúp người học hiểu rõ bản chất vận hành mạng, cơ chế SSH của `start-all.sh` và lý do tại sao hệ thống phân tán thực thụ cần một tầng lưu trữ dùng chung như HDFS.
2. **Về hiệu năng và tài nguyên:** Với dữ liệu vừa và nhỏ nằm gọn trên một máy, cụm Docker có lợi thế truyền thông qua bridge nội bộ trong cùng nhân hệ điều hành (tránh độ trễ mạng vật lý/ảo giữa các VM). Tuy nhiên, khi dữ liệu và tải tính toán vượt quá RAM/CPU của một máy đơn lẻ, cụm nhiều máy Ubuntu mới phát huy sức mạnh cộng gộp tài nguyên từ nhiều nút độc lập.
3. **Khuyến nghị sử dụng:** Dùng **Docker Compose** trong giai đoạn lập trình, kiểm tra logic DataFrame/Spark SQL nhanh; dùng **cụm nhiều máy Ubuntu** (kết hợp HDFS ở Buổi 03) khi cần đánh giá hiệu năng phân tán thực tế, đo shuffle qua mạng và mở rộng tài nguyên.
