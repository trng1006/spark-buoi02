# Bài tập 19. Cấp phát tài nguyên khi gửi ứng dụng

## 1. Yêu cầu
- Gửi Ví dụ 1 lên cụm với 2 cấu hình: (a) `--executor-memory 512m --total-executor-cores 2`; (b) `--executor-memory 1g --total-executor-cores 4`.
- Thử yêu cầu `--executor-memory` lớn hơn `SPARK_WORKER_MEMORY`.
- Trả lời: *Điều gì xảy ra khi yêu cầu vượt quá khả năng của cụm?*

## 2. Cách làm
- Chạy kịch bản [run_bt19.sh](run_bt19.sh) và quan sát mục **Running Applications** trên `http://spark-master:8080`.

## 3. Kết quả
| Cấu hình | `--executor-memory` | `--total-executor-cores` | Số Executor / Core kỳ vọng | Trạng thái / Thời gian |
|---|---|---|---|---|
| (a) | `512m` | `2` | `2` executor / `2` core | `FINISHED` *(điền s)* |
| (b) | `1g` | `4` | `2` executor / `4` core | `FINISHED` *(điền s)* |
| (c) Vượt `2g` | `4g` | `2` | `0` executor / `0` core | **`WAITING` mãi** |

> Chụp ảnh giao diện Master (`:8080`) khi ứng dụng ở trạng thái `WAITING` lưu thành `bt19_1.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Khi yêu cầu `--executor-memory 4g` vượt quá `SPARK_WORKER_MEMORY=2g`, không có Worker nào đủ RAM cấp phát cho 1 Executor, nên ứng dụng bị treo ở trạng thái **`WAITING`** mãi trên Web UI và console báo `Initial job has not accepted any resources`.
