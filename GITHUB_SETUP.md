# Hướng dẫn chạy cụm Spark 3 máy Ubuntu trên GitHub (Codespaces & GitHub Actions)

Thư mục này đã được cấu hình sẵn để chạy trên **cả GitHub Codespaces** (tương tác, mở được Spark UI trên trình duyệt để chụp ảnh) và **GitHub Actions** (chạy tự động toàn bộ bài tập và tải kết quả về).

---

## Bước 1: Đưa thư mục `Buoi02` lên GitHub
Tạo một repository mới trên GitHub (ví dụ `spark-buoi02`), sau đó mở PowerShell/Git Bash tại `D:\Nguyen\Buoi02` và đẩy toàn bộ nội dung thư mục này lên root của repo:

```bash
cd D:\Nguyen\Buoi02
git init
git add .
git commit -m "Setup Spark Standalone Buoi 02 (BT01-BT25)"
git branch -M main
git remote add origin https://github.com/<tai-khoan-cua-ban>/spark-buoi02.git
git push -u origin main
```

---

## Bước 2A: Chạy tương tác bằng GitHub Codespaces (khuyên dùng để chụp ảnh Spark UI)
1. Trên trang GitHub của repo vừa đẩy lên, bấm **Code → Codespaces → Create codespace on main**.
2. Chờ Codespace khởi tạo xong (đã cài sẵn Docker Compose).
3. Trong terminal của Codespaces, khởi động cụm 3 máy ảo Ubuntu (`spark-master`, `spark-worker1`, `spark-worker2`):
   ```bash
   docker compose -f cluster-ubuntu/docker-compose.yml up -d --build
   ```
4. Chạy tự động toàn bộ các bài tập hoặc vào máy master thao tác từng bài:
   - **Chạy tự động hết các bài trên cụm:**
     ```bash
     docker exec -u ubuntu spark-master bash /workspace/cluster-ubuntu/run_all_spark_tests.sh
     ```
     *(Kết quả từng bài được lưu tại `results_cluster/btXX_output.txt`)*.
   - **Vào máy `spark-master` để tự gõ lệnh và chụp ảnh:**
     ```bash
     docker exec -it -u ubuntu spark-master bash
     start-all.sh
     jps
     ssh spark-worker1 jps
     ssh spark-worker2 jps
     ```
5. **Mở Spark UI để chụp ảnh (`BT02`, `BT09`, `BT10`, `BT13`, `BT19`, `BT21`):**
   - Trong VS Code của Codespaces, mở tab **PORTS** ở khung dưới cùng.
   - Bấm biểu tượng quả địa cầu ở cổng **`8080` (Spark Master UI)**, **`4040` (Spark Driver App UI)** hoặc **`8888` (Jupyter cho BT18)**.
6. **Chạy riêng Bài tập 21 (mở rộng lên 3 worker, mỗi worker 1 core – 1 GB):**
   ```bash
   WORKER_CORES=1 WORKER_MEMORY=1g docker compose -f cluster-ubuntu/docker-compose.yml --profile 3workers up -d --force-recreate
   docker exec -u ubuntu spark-master bash -lc 'printf "spark-worker1\nspark-worker2\nspark-worker3\n" > /opt/spark/conf/workers && /opt/spark/sbin/stop-all.sh && /opt/spark/sbin/start-all.sh'
   ```

---

## Bước 2B: Chạy tự động bằng GitHub Actions (không cần mở Codespaces)
1. Sau khi `git push` lên GitHub, vào tab **Actions** trên repo.
2. Chọn workflow **Spark Standalone Buoi 02 Lab** → bấm **Run workflow** (hoặc nó tự chạy mỗi khi bạn `push`).
3. Khi workflow chạy xong (khoảng 3–6 phút), kéo xuống mục **Artifacts** và tải tệp **`spark-buoi02-results`** về máy — bên trong chứa đầy đủ log kết quả thật (`bt01_output.txt` .. `bt25_output.txt`) chạy trên cụm Spark 3 node Ubuntu thật.
