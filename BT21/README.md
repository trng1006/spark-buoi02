# Bài tập 21. Mở rộng cụm lên 3 worker

## 1. Yêu cầu
- Thêm `spark-worker3` (hoặc container thứ 3), mỗi worker giới hạn `1 core` và `1 GB` bộ nhớ qua `SPARK_WORKER_CORES` và `SPARK_WORKER_MEMORY`.
- Kiểm tra trên giao diện Master tổng tài nguyên là `3 core` và `3 GB`; chạy lại Bài tập 12 với cụm mới.

## 2. Cách làm
- Cấu hình Ubuntu: [workers](workers) và [spark-env.sh](spark-env.sh).
- Cấu hình Docker: [docker-compose.yml](docker-compose.yml) (hoặc dùng `WORKER_CORES=1 WORKER_MEMORY=1g docker compose -f ../cluster-ubuntu/docker-compose.yml --profile 3workers up -d --force-recreate`).
- Khởi động lại cụm và chạy `python3 ../BT12/bt12_benchmark.py`.

## 3. Kết quả
| Thông số cụm 3 Worker | Kỳ vọng trên `:8080` | Giá trị thực tế |
|---|---|---|
| Alive Workers | `3` | *(điền từ UI)* |
| Tổng Core / RAM | `3 Total Cores` / `3.0 GiB` | *(điền từ UI)* |

> Chụp ảnh giao diện Master (`bt21_1.png`) và ghi bảng thời gian chạy lại Bài tập 12.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Việc mở rộng ngang sang 3 worker với `1 core, 1g` mỗi node giữ tổng tài nguyên nhỏ hơn cụm cũ (4 cores, 4 GB) nhưng phân bố tác vụ trên 3 máy riêng biệt; đối với bài toán nhỏ 10 triệu số nguyên của BT12, chi phí truyền thông 3 node vẫn rõ rệt hơn chạy `local[*]`.
