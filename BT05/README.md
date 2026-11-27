# Bài tập 5. Truy vấn Spark SQL trên dữ liệu sinh viên

## 1. Yêu cầu
- Từ `students.csv`, tạo bảng tạm `students` và viết 3 câu SQL: (a) sinh viên có `score >= 8.5`; (b) số sinh viên và điểm trung bình theo ngành; (c) sinh viên có điểm cao nhất mỗi ngành (dùng `RANK() OVER (PARTITION BY major ORDER BY score DESC)`).
- Viết lại câu (b) bằng DataFrame API.

## 2. Cách làm
- Dữ liệu: [../data/students.csv](../data/students.csv) (đã đồng bộ sang các worker).
- Mã nguồn: [bt05_spark_sql.py](bt05_spark_sql.py).
- Lệnh chạy:
  ```bash
  spark-submit --master spark://spark-master:7077 bt05_spark_sql.py file:///home/$USER/data/students.csv
  ```

## 3. Kết quả
### (a) Sinh viên có `score >= 8.5` (9 sinh viên)
| id | name | major | score |
|---|---|---|---:|
| SV009 | Hoang Thi Nga | AI | 9.5 |
| SV005 | Vo Thi Hoa | KHDL | 9.3 |
| SV002 | Tran Thi Binh | CNTT | 9.1 |
| SV014 | Mai Thi Trang | ATTT | 9.0 |
| SV010 | Ngo Tuan Phong | AI | 8.9 |
| SV007 | Bui Thi Lan | KHDL | 8.8 |
| SV001 | Nguyen Van An | CNTT | 8.7 |
| SV013 | Truong Gia Bao | ATTT | 8.6 |
| SV004 | Pham Minh Dung | CNTT | 8.5 |

### (b) Số sinh viên và điểm TB theo ngành (SQL & DataFrame API cho kết quả giống nhau)
| major | so_sv | diem_tb |
|---|---:|---:|
| AI | 4 | 8.68 |
| KHDL | 4 | 8.47 |
| CNTT | 4 | 8.43 |
| ATTT | 3 | 8.27 |

### (c) Sinh viên có điểm cao nhất mỗi ngành
| id | name | major | score |
|---|---|---|---:|
| SV009 | Hoang Thi Nga | AI | 9.5 |
| SV005 | Vo Thi Hoa | KHDL | 9.3 |
| SV002 | Tran Thi Binh | CNTT | 9.1 |
| SV014 | Mai Thi Trang | ATTT | 9.0 |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Spark SQL và DataFrame API đều biên dịch qua bộ tối ưu Catalyst và cho kết quả giống hệt nhau. Hàm cửa sổ `RANK() OVER (PARTITION BY major ORDER BY score DESC)` giúp xử lý đúng cả trường hợp nhiều sinh viên đồng điểm cao nhất trong một ngành.
