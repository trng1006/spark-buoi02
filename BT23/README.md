# Bài tập 23. Kế hoạch thực thi và Catalyst

## 1. Yêu cầu
- Với truy vấn ở Bài tập 16 (lọc theo ngành rồi tính trung bình), dùng `explain(True)` trên dữ liệu CSV và Parquet.
- Tìm trong kế hoạch vật lý các mục `PushedFilters` và `ReadSchema`.
- Trả lời: *Vì sao Parquet được hưởng lợi từ predicate pushdown và column pruning nhiều hơn CSV?*

## 2. Cách làm
- Chạy [bt23_catalyst_explain.py](bt23_catalyst_explain.py):
  ```bash
  spark-submit --master "local[*]" bt23_catalyst_explain.py
  ```

## 3. Kết quả
- Trong `== Physical Plan ==` của Parquet:
  - **`ReadSchema: struct<major:string,score:double>`** (loại bỏ cột `id`)
  - **`PushedFilters: [IsNotNull(major), EqualTo(major,AI)]`**
- *(Lưu kết quả `explain(True)` đầy đủ từ `bt23_output.txt` khi chạy trên cụm.)*

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Column Pruning:** CSV lưu theo dòng nên vẫn phải đọc cả dòng và tách dấu phẩy mới bỏ cột `id`; Parquet lưu theo cột nên chỉ đọc đúng byte của 2 cột `major` và `score`.
- **Predicate Pushdown:** Mỗi Row Group của Parquet có metadata `min/max/dictionary`, cho phép bỏ qua nguyên khối dữ liệu không chứa `'AI'` ngay từ tầng đọc tệp; CSV không có metadata nên phải parse toàn bộ tệp.
