# Bài tập 6. Gửi ứng dụng bằng `spark-submit`

## 1. Yêu cầu
- Chạy Ví dụ 1 (`wc_app.py`) trên cụm với thư mục đầu vào gồm ít nhất 3 tệp văn bản.
- Kiểm tra thư mục kết quả trên từng máy (`ls` thư mục `wc_out`).
- Trả lời: *Vì sao các tệp `part-*` có thể nằm rải rác trên nhiều máy khi ghi vào đường dẫn cục bộ? Làm thế nào để gom kết quả về một chỗ?*

## 2. Cách làm
- Chuẩn bị 3 tệp ([../data/text/a.txt](../data/text/a.txt), `b.txt`, `c.txt`), chép sang 2 worker rồi chạy [run_bt06.sh](run_bt06.sh) gọi [wc_app.py](wc_app.py):
  ```bash
  spark-submit --master spark://spark-master:7077 --executor-memory 1g --total-executor-cores 2 ~/apps/wc_app.py file:///home/$USER/data/text file:///home/$USER/data/wc_out
  ```

## 3. Kết quả
- Top từ nhiều nhất trên 3 tệp mẫu: `spark` (5), `dữ` (4), `liệu` (4), `lớn` (4), `xử` (2), `lý` (2), `và` (2), ...
- Kiểm tra `ls -la ~/data/wc_out` cho thấy các tệp `part-00000*.csv`, `part-00001*.csv` nằm trên đĩa cục bộ của các Worker chạy executor (chụp ảnh lưu `bt06_1.png`, `bt06_2.png`).

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao `part-*` nằm rải rác:** Mỗi Executor chạy task trên Worker nào sẽ ghi partition kết quả xuống đường dẫn cục bộ `file://` của chính Worker đó.
- **Cách gom về một chỗ:** Ghi ra hệ thống tệp dùng chung như **HDFS** (`hdfs://...`) hoặc **NFS**; với kết quả nhỏ có thể dùng `coalesce(1)` (rồi `scp` về) hoặc `collect()`/`toPandas()` về Driver để ghi thành một tệp.
