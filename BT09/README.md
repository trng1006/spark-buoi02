# Bài tập 9. Quan sát job, stage và task trên Spark UI

## 1. Yêu cầu
- Chạy Ví dụ 1 (`wc_app.py`) với dữ liệu khoảng 50 MB.
- Trên Spark UI (`:4040`), ghi lại số job, số stage của mỗi job, số task của mỗi stage và lượng dữ liệu Shuffle Read/Write.
- Trả lời: *Vì sao `groupBy` làm phát sinh một stage mới? Số task của stage đầu tiên phụ thuộc vào yếu tố nào?*

## 2. Cách làm
- Sinh ~50 MB dữ liệu bằng [bt09_gen_50mb.py](bt09_gen_50mb.py) (`4` tệp × ~12.5 MB), `scp` sang 2 worker rồi chạy `wc_app.py` với `spark-submit`.
- Mở `http://spark-master:4040` (tab Jobs, Stages) để ghi nhận số liệu và chụp `bt09_1.png`, `bt09_2.png`.

## 3. Kết quả
| Thành phần trên Spark UI (`:4040`) | Mô tả trong `wc_app.py` | Giá trị ghi nhận thực tế |
|---|---|---|
| Số Job | 2 job chính (`show(10)` và `write.csv(...)`) | *(điền từ UI / `bt09_output.txt`)* |
| Stage đọc + partial aggregate | Đọc `text_50mb`, `split/explode`, đếm cục bộ → **Shuffle Write** | *(số task, Shuffle Write)* |
| Stage `groupBy().count()` + `orderBy` | **Shuffle Read** → tổng hợp cuối & sắp xếp | *(số task, Shuffle Read)* |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao `groupBy` sinh stage mới:** `groupBy` là *wide transformation*; các bản ghi cùng khóa nằm ở nhiều partition khác nhau nên Spark bắt buộc phải **Shuffle** qua mạng. Ranh giới Stage luôn được cắt tại mỗi phép Shuffle.
- **Số task của stage đầu tiên phụ thuộc vào:** số partition đầu vào khi đọc tệp (số lượng tệp, kích thước từng tệp và cấu hình `spark.sql.files.maxPartitionBytes` mặc định `128 MB`).
