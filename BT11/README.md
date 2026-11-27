# Bài tập 11. Dữ liệu cục bộ trên cụm nhiều máy

## 1. Yêu cầu
- Đặt `students.csv` chỉ trên máy master rồi chạy Ví dụ 2 trên cụm; ghi nhận lỗi.
- Khắc phục bằng 2 cách: (a) `scp` tới cùng đường dẫn trên mọi worker; (b) dùng thư mục chia sẻ (NFS) hoặc HDFS.
- Trả lời: *Vì sao lỗi xảy ra dù driver đọc được tệp? Ưu nhược điểm từng cách khắc phục?*

## 2. Cách làm
- Chạy kịch bản [commands_bt11.sh](commands_bt11.sh) (xóa `students.csv` trên worker để tái hiện lỗi, sau đó `scp` lại và chạy thành công).

## 3. Kết quả
- **Thông báo lỗi khi tệp chỉ có trên master:**
  ```text
  org.apache.spark.SparkException: Job aborted due to stage failure: ... 
  org.apache.spark.SparkFileNotFoundException: File file:/home/ubuntu/data/students.csv does not exist (executor 1 at 172.18.0.3)
  ```
- **Khắc phục cách (a):** `for h in spark-worker1 spark-worker2; do scp ~/data/students.csv $h:~/data/students.csv; done` → chạy thành công.
- **Khắc phục cách (b):** Mount thư mục chung bằng NFS (`/mnt/spark-data`) trên cả 3 máy hoặc đưa lên HDFS (`hdfs://spark-master:9000/data/students.csv`).

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao lỗi xảy ra dù driver thấy tệp:** Khi thực thi task đọc dữ liệu phân tán, các **Executor trên Worker** tự mở `file:///...` từ đĩa cục bộ của chính máy Worker đó; không có tệp nên ném `FileNotFoundException`.
- **So sánh:** `scp` đơn giản nhưng phải nhân bản dữ liệu thủ công; **NFS** dùng chung 1 bản nhưng nghẽn tại máy chủ NFS và không có *data locality*; **HDFS** phân tán khối dữ liệu, chịu lỗi tốt và hỗ trợ *data locality* nhưng cài đặt phức tạp hơn.
