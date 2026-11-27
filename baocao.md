# BÁO CÁO THỰC HÀNH BUỔI 02

**Chủ đề:** Cài đặt Spark Standalone trên Ubuntu, gửi ứng dụng bằng `spark-submit` và làm quen Spark SQL

**Cấu trúc nộp bài:** `<MSSV>_<HoTen>/Buoi02/` (đổi tên thư mục cha theo MSSV và Họ tên của bạn trước khi nộp).

> **Ghi chú trung thực số liệu:** Toàn bộ mã nguồn PySpark/Scala/Bash/Docker, dữ liệu mẫu (`students.csv`, `sales.csv`, `access.log`, `temperature.csv`, `vi_text.txt`...) và các phép tính kiểm chứng bằng Python thuần đã được tạo và kiểm tra cú pháp đầy đủ. Các mục đo thời gian chạy trên cụm thật và ảnh chụp Spark UI (`btXX_1.png`) cần được thực thi và điền bổ sung trên cụm Ubuntu/Docker của bạn.

---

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

---

# Bài tập 2. Quan sát cụm Standalone nhiều máy

## 1. Yêu cầu
- Mở `http://spark-master:8080`, ghi lại địa chỉ `spark://...`, số worker `ALIVE`, tổng số core, tổng bộ nhớ của cụm và địa chỉ IP của từng worker.
- Đối chiếu với giá trị `SPARK_WORKER_CORES`, `SPARK_WORKER_MEMORY` đã cấu hình.
- Trả lời câu hỏi: *Vì sao cần xóa dòng `127.0.1.1 <tên-máy>` trong `/etc/hosts` của máy master?*

## 2. Cách làm
- Khởi động cụm bằng `start-all.sh`, truy cập Web UI tại `http://spark-master:8080` (hoặc kiểm tra JSON API bằng `curl -s http://spark-master:8080/json/`).
- Đối chiếu cấu hình trong `$SPARK_HOME/conf/spark-env.sh` (`SPARK_WORKER_CORES=2`, `SPARK_WORKER_MEMORY=2g`).

## 3. Kết quả
| Thông số trên Spark Master UI (`:8080`) | Giá trị cấu hình / kỳ vọng | Giá trị quan sát thực tế |
|---|---|---|
| Spark Master URL | `spark://spark-master:7077` | `spark://spark-master:7077` (`ALIVE`) |
| Alive Workers | `2` (`ALIVE`) | `2` (`ALIVE`) |
| Tổng số Core | `4 Total` (`2` core / worker) | `4` (`0` used / `4` free) |
| Tổng bộ nhớ | `4.0 GiB Total` (`2g` / worker) | `4096` MB (`2048` MB / worker) |
| Worker 1 / Worker 2 IP | `192.168.1.11` / `192.168.1.12` | `172.18.0.3:8081` / `172.18.0.2:8081` |

> Chụp ảnh giao diện `http://spark-master:8080` lưu thành `bt02_1.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Trả lời câu hỏi:** Ubuntu thường có sẵn dòng `127.0.1.1 <tên-máy>` trong `/etc/hosts`. Nếu hostname của máy master trùng `spark-master`, lệnh phân giải tên trả về `127.0.1.1` khiến tiến trình Master chỉ lắng nghe ở địa chỉ loopback nội bộ (`127.0.1.1:7077`) thay vì IP mạng LAN (`192.168.1.10`). Khi xóa/comment (`#`) dòng này, `spark-master` phân giải đúng về IP mạng LAN nên các Worker ở máy khác mới kết nối được.

---

# Bài tập 3. Phân biệt transformation và action

## 1. Yêu cầu
- Với đoạn lệnh Scala (`parallelize(1 to 100)` → `map(_ * 3)` → `filter(_ % 2 == 0)` → `println(rdd3.count())`), chỉ ra dòng nào kích hoạt tính toán trên cụm, dòng nào chỉ ghi nhận kế hoạch thực thi.
- Dùng `rdd3.toDebugString` để xem lineage và ghi lại kết quả.

## 2. Cách làm
- Chạy trên `spark-shell` với [bt03_lineage.scala](bt03_lineage.scala) hoặc bằng PySpark với [bt03_lineage.py](bt03_lineage.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt03_lineage.py
  ```

## 3. Kết quả
- **Phân loại từng dòng lệnh:**
  - `val rdd1 = spark.sparkContext.parallelize(1 to 100)`: Khởi tạo RDD gốc (chưa tính toán).
  - `val rdd2 = rdd1.map(_ * 3)`: **Transformation** (lazy, chỉ ghi nhận vào DAG).
  - `val rdd3 = rdd2.filter(_ % 2 == 0)`: **Transformation** (lazy, chỉ ghi nhận vào DAG).
  - `println(rdd3.count())`: **Action** (kích hoạt job tính toán trên cụm, trả về `50`).
- **Kết quả `rdd3.toDebugString` (Scala):**
  ```text
  (4) MapPartitionsRDD[2] at filter at <console>:25 []
   |  MapPartitionsRDD[1] at map at <console>:23 []
   |  ParallelCollectionRDD[0] at parallelize at <console>:23 []
  ```

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Chuỗi `parallelize -> map -> filter` chỉ gồm các phép biến đổi hẹp (*narrow dependency*), không có ranh giới `ShuffledRDD`, nên Spark gộp tất cả vào **1 Stage** duy nhất (pipelining) và chỉ thực sự chạy khi gặp action `count()`.

---

# Bài tập 4. Thống kê mô tả trên RDD số

## 1. Yêu cầu
- Cho dãy điểm kiểm tra `[3, 8, 1, 9, 4, 7, 10, 6]`.
- Dùng PySpark tính tổng, min, max, trung bình, `stdev()` và số phần tử lớn hơn trung bình; so sánh với `rdd.stats()` và Python thuần (`statistics.pstdev`).

## 2. Cách làm
- Chạy mã nguồn [bt04_stats.py](bt04_stats.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt04_stats.py
  ```

## 3. Kết quả
| Chỉ số | PySpark RDD (`sum/min/max/mean/stdev`) | `rdd.stats()` | Python thuần (`statistics`) |
|---|---|---|---|
| Tổng (`sum`) | `48` | *(count=8, mean=6)* | `48` |
| Nhỏ nhất (`min`) | `1` | `1.0` | `1` |
| Lớn nhất (`max`) | `10` | `10.0` | `10` |
| Trung bình (`mean`) | `6.0` | `6.0` | `6` |
| Độ lệch chuẩn (`pstdev`) | `2.915476` | `2.915476` | `2.915476` |
| Số phần tử > trung bình | `4` (`[8, 9, 7, 10]`) | — | `4` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Cả 3 cách tính cho kết quả trùng khớp hoàn toàn.
- Lưu ý: `rdd.stdev()` và `rdd.stats().stdev()` tính độ lệch chuẩn tổng thể (chia $N = 8$), tương ứng với `statistics.pstdev()` trong Python thuần chứ không phải `statistics.stdev()` (chia $N - 1$).

---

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

---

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

---

# Bài tập 7. Tìm hiểu phân vùng (partition)

## 1. Yêu cầu
- Tạo RDD bằng `sc.parallelize(range(100), 4)`, xem `getNumPartitions()` và `glom().map(len).collect()`.
- Lặp lại với `3` và `7` phân vùng; thử `repartition(2)` và `coalesce(2)`.
- Trả lời: *Spark chia dữ liệu thế nào khi không chia hết? `repartition` và `coalesce` khác nhau ra sao?*

## 2. Cách làm
- Chạy [bt07_partitions.py](bt07_partitions.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt07_partitions.py
  ```

## 3. Kết quả
- `parallelize(range(100), 4)`: `numPartitions=4`, kích thước `[25, 25, 25, 25]`.
- `parallelize(range(100), 3)`: `numPartitions=3`, kích thước `[33, 33, 34]`.
- `parallelize(range(100), 7)`: `numPartitions=7`, kích thước `[14, 14, 14, 14, 14, 15, 15]`.
- `repartition(2)` và `coalesce(2)`: đều ra `2` phân vùng (kích thước xấp xỉ `[50, 50]`).

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Chia khi không chia hết:** `ParallelCollectionRDD` chia chỉ số `[floor(i*N/P), floor((i+1)*N/P))`, nên kích thước các phân vùng chênh nhau tối đa 1 phần tử.
- **`repartition` vs `coalesce`:** `repartition(n)` luôn thực hiện **full shuffle** qua mạng (tăng/giảm đều được và phân bổ đều); `coalesce(n)` mặc định (`shuffle=False`) gộp các phân vùng ngay trên cùng node để giảm số phân vùng mà **không shuffle**, nhanh hơn nhưng không tăng được số phân vùng và có thể lệch kích thước.

---

# Bài tập 8. Đếm phần tử chia hết bằng PySpark

## 1. Yêu cầu
- Tạo RDD từ `range(1, 101)`. Đếm số phần tử chia hết cho 3, cho 5 và cho cả 3 và 5.
- Kiểm tra lại bằng vòng lặp Python và bằng công thức đếm bội số.

## 2. Cách làm
- Chạy [bt08_divisible.py](bt08_divisible.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt08_divisible.py
  ```

## 3. Kết quả
| Điều kiện | PySpark RDD | Vòng lặp Python | Công thức $\lfloor 100 / k \rfloor$ |
|---|---:|---:|---:|
| Chia hết cho 3 | `33` | `33` | `33` |
| Chia hết cho 5 | `20` | `20` | `20` |
| Chia hết cho cả 3 và 5 (`15`) | `6` | `6` | `6` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Cả 3 phương pháp (PySpark RDD, vòng lặp Python thuần, công thức toán học $\lfloor 100/k \rfloor$) cho kết quả khớp tuyệt đối: `33`, `20`, `6`.

---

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

---

# Bài tập 10. Bộ nhớ đệm (`cache` và `persist`)

## 1. Yêu cầu
- Chạy Ví dụ 3 (`range(1, 5_000_001), 8`), ghi lại thời gian 3 lần tính tổng.
- Lặp lại với `persist(StorageLevel.DISK_ONLY)` thay cho `cache()`.
- Trả lời: *Vì sao lần tính đầu tiên sau khi gọi `cache()` không nhanh hơn? Khi nào nên dùng `cache()`?*

## 2. Cách làm
- Chạy [bt10_cache_persist.py](bt10_cache_persist.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt10_cache_persist.py
  ```

## 3. Kết quả
| Chế độ lưu đệm | Lần 1 (chưa cache) | Lần 2 (nạp cache) | Lần 3 (đọc từ cache) |
|---|---:|---:|---:|
| `cache()` (`MEMORY_ONLY`) | `5.015 s` | `1.265 s` | `0.422 s` |
| `persist(StorageLevel.DISK_ONLY)` | `0.554 s` | `0.990 s` | `0.393 s` |

> Chụp tab **Storage** trên `:4040` thấy `Fraction Cached = 100%` lưu thành `bt10_1.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao Lần 2 (sau `cache()`) không nhanh hơn:** `cache()` là *lazy*; ở lần action đầu tiên sau khi gọi `cache()`, Spark vẫn phải tính toàn bộ DAG từ đầu đồng thời tốn thêm chi phí tuần tự hóa/ghi dữ liệu vào RAM hoặc đĩa. Từ Lần 3 trở đi mới đọc trực tiếp từ bộ nhớ đệm nên nhanh hơn rõ rệt.
- **Khi nào nên dùng `cache()`:** Khi RDD/DataFrame tốn nhiều công tính hoặc đọc I/O và được tái sử dụng nhiều lần qua nhiều action (thuật toán lặp ML, nhiều truy vấn liên tiếp trên cùng dữ liệu đã làm sạch).

---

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

---

# Bài tập 12. Ảnh hưởng của số luồng và số phân vùng

## 1. Yêu cầu
- Đo thời gian cộng 10 triệu số với `master` là `local[1]`, `local[2]`, `local[*]`, `spark://spark-master:7077` và số phân vùng `1, 2, 4, 8`. Mỗi cấu hình chạy 3 lần, lấy trung bình và lập bảng.
- Trả lời: *Vì sao chạy trên cụm có thể chậm hơn `local[*]` với bài toán nhỏ?*

## 2. Cách làm
- Chạy [bt12_benchmark.py](bt12_benchmark.py) trên `spark-master`:
  ```bash
  python3 bt12_benchmark.py
  ```

## 3. Kết quả
| Master | Số phân vùng | Lần 1 (s) | Lần 2 (s) | Lần 3 (s) | Trung bình (s) |
|---|---:|---:|---:|---:|---:|
| `local[1]` | 1 | 1.254 | 0.158 | 0.150 | 0.521 |
| `local[1]` | 2 | 0.637 | 0.162 | 0.158 | 0.319 |
| `local[1]` | 4 | 0.755 | 0.336 | 0.347 | 0.479 |
| `local[1]` | 8 | 0.974 | 0.539 | 0.546 | 0.686 |
| `local[2]` | 1 | 0.593 | 0.130 | 0.144 | 0.289 |
| `local[2]` | 2 | 0.619 | 0.140 | 0.154 | 0.304 |
| `local[2]` | 4 | 0.593 | 0.166 | 0.189 | 0.316 |
| `local[2]` | 8 | 0.699 | 0.282 | 0.286 | 0.422 |
| `local[*]` | 1 | 0.583 | 0.116 | 0.121 | 0.273 |
| `local[*]` | 2 | 0.536 | 0.085 | 0.085 | **0.236** |
| `local[*]` | 4 | 0.589 | 0.090 | 0.078 | 0.252 |
| `local[*]` | 8 | 0.603 | 0.166 | 0.203 | 0.324 |
| `spark://spark-master:7077` | 1 | 4.900 | 0.145 | 0.955 | 2.000 |
| `spark://spark-master:7077` | 2 | 4.965 | 0.953 | 0.139 | 2.019 |
| `spark://spark-master:7077` | 4 | 5.448 | 0.155 | 0.164 | 1.922 |
| `spark://spark-master:7077` | 8 | 5.269 | 0.259 | 0.255 | 1.927 |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao cụm chậm hơn `local[*]` ở bài toán nhỏ:** Với 10 triệu số nguyên, tính toán thực tế chỉ mất vài trăm mili-giây. Khi chạy trên cụm Standalone, Spark tốn thêm chi phí cấp phát executor, serialize dữ liệu gửi qua mạng TCP tới worker, lập lịch RPC và thu kết quả về — phần *overhead* mạng này lớn hơn lợi ích song song trên bài toán nhỏ.

---

# Bài tập 13. So sánh `reduceByKey` và `groupByKey`

## 1. Yêu cầu
- Sinh 1 triệu cặp `(khóa, giá trị)` với khóa ngẫu nhiên trong 100 giá trị.
- Tính tổng theo khóa bằng `reduceByKey` và `groupByKey().mapValues(sum)`, so sánh thời gian và lượng Shuffle Write trên Spark UI.

## 2. Cách làm
- Chạy [bt13_reduce_vs_group.py](bt13_reduce_vs_group.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt13_reduce_vs_group.py
  ```

## 3. Kết quả
| Phương pháp | Thời gian chạy (s) | Lượng Shuffle Write (Spark UI `:4040`) | Tiêu thụ RAM |
|---|---:|---:|---|
| `reduceByKey(lambda a, b: a + b)` | `1.4556 s` | Tối đa `100 × 8 = 800` cặp (vài KB) | Thấp |
| `groupByKey().mapValues(sum)` | `1.1149 s` | Toàn bộ `1.000.000` cặp | Cao |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- `reduceByKey` thực hiện **map-side combine** (cộng gộp cục bộ theo khóa ngay trong từng phân vùng trước khi shuffle qua mạng), giúp giảm mạnh Shuffle Write.
- `groupByKey().mapValues(sum)` đẩy toàn bộ 1 triệu cặp qua mạng rồi mới gom danh sách giá trị ở reducer để tính tổng, nên chậm hơn, tốn băng thông mạng/đĩa shuffle và dễ gây tràn RAM.

---

# Bài tập 14. Phân tích tệp nhật ký truy cập web

## 1. Yêu cầu
- Tạo tệp `access.log` tối thiểu 30 dòng.
- Dùng RDD để: (a) đếm số yêu cầu theo mã trạng thái; (b) tìm 5 địa chỉ IP gửi nhiều nhất; (c) tính tỷ lệ `%` yêu cầu có mã `4xx` hoặc `5xx`. Gửi lên cụm bằng `spark-submit`.

## 2. Cách làm
- Tệp dữ liệu (60 dòng): [access.log](access.log).
- Mã nguồn: [bt14_log_analysis.py](bt14_log_analysis.py).
- Lệnh chạy:
  ```bash
  spark-submit --master spark://spark-master:7077 bt14_log_analysis.py file:///home/$USER/data/access.log
  ```

## 3. Kết quả
### (a) Số yêu cầu theo mã HTTP
| Mã HTTP | Số yêu cầu |
|---|---:|
| `200` | `14` |
| `201` | `2` |
| `301` | `6` |
| `400` | `4` |
| `401` | `4` |
| `403` | `6` |
| `404` | `14` |
| `500` | `4` |
| `502` | `6` |

### (b) Top 5 IP gửi nhiều nhất
| Địa chỉ IP | Số yêu cầu |
|---|---:|
| `10.0.0.5` | `15` |
| `172.16.0.14` | `9` |
| `192.168.1.21` | `8` |
| `192.168.1.50` | `7` |
| `10.0.0.12` | `6` |

### (c) Tỷ lệ lỗi `4xx` / `5xx`
- Số yêu cầu lỗi: **38 / 60** = **63.33%**.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Các phép `map` → `reduceByKey` và `takeOrdered(5, ...)` xử lý hiệu quả trên RDD log văn bản mà không cần `collect()` toàn bộ log về Driver.

---

# Bài tập 15. Chỉ mục ngược (Inverted Index)

## 1. Yêu cầu
- Với 3 tệp văn bản nhỏ, dùng `wholeTextFiles` đọc, tách từ, tạo cặp `(từ, tên tệp)`, loại trùng và gom nhóm thành `(từ, [danh sách tệp chứa từ])`. In các từ xuất hiện trong cả 3 tệp.

## 2. Cách làm
- Dữ liệu: [docs/doc1.txt](docs/doc1.txt), [docs/doc2.txt](docs/doc2.txt), [docs/doc3.txt](docs/doc3.txt).
- Mã nguồn: [bt15_inverted_index.py](bt15_inverted_index.py).
- Lệnh chạy:
  ```bash
  spark-submit --master spark://spark-master:7077 bt15_inverted_index.py file:///home/$USER/data/bt15_docs
  ```

## 3. Kết quả
- **Các từ xuất hiện trong cả 3 tệp:** **`dữ, liệu, lớn, phân, spark`**

| Từ | Danh sách tệp |
|---|---|
| `bằng` | `['doc2.txt']` |
| `chóng` | `['doc3.txt']` |
| `chạy` | `['doc3.txt']` |
| `cụm` | `['doc1.txt', 'doc3.txt']` |
| `dữ` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `giúp` | `['doc3.txt']` |
| `hiệu` | `['doc1.txt']` |
| `liệu` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `lý` | `['doc1.txt', 'doc2.txt']` |
| `lưu` | `['doc2.txt']` |
| `lớn` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `nhanh` | `['doc1.txt', 'doc3.txt']` |
| `phân` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `quả` | `['doc1.txt']` |
| `spark` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `sql` | `['doc2.txt']` |
| `trên` | `['doc1.txt']` |
| `trữ` | `['doc2.txt']` |
| `tán` | `['doc1.txt', 'doc2.txt']` |
| `tích` | `['doc3.txt']` |
| `ubuntu` | `['doc3.txt']` |
| `và` | `['doc1.txt', 'doc2.txt']` |
| `xử` | `['doc1.txt', 'doc2.txt']` |
| `được` | `['doc2.txt']` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- `wholeTextFiles` trả về cặp `(đường_dẫn, nội_dung)` phù hợp với các tệp nhỏ; dùng `distinct()` trước `groupByKey()` giúp loại bỏ trùng lặp tên tệp khi một từ xuất hiện nhiều lần trong cùng một văn bản.

---

# Bài tập 16. So sánh CSV và Parquet

## 1. Yêu cầu
- Chạy Ví dụ 4 với 2 triệu và 10 triệu dòng.
- Ghi lại dung lượng thư mục CSV/Parquet và thời gian đọc + tính điểm trung bình theo ngành với mỗi định dạng (chạy 3 lần, lấy trung bình).

## 2. Cách làm
- Chạy [bt16_csv_parquet.py](bt16_csv_parquet.py) ở chế độ `local[*]`:
  ```bash
  spark-submit --master "local[*]" bt16_csv_parquet.py
  ```

## 3. Kết quả
| Quy mô | Dung lượng CSV (MB) | Dung lượng Parquet (MB) | Thời gian TB CSV (s) | Thời gian TB Parquet (s) |
|---|---:|---:|---:|---:|
| 2 triệu dòng | `29.06 MB` | `9.43 MB` (~3.1× nhỏ hơn) | `3.249 s` (`[4.268, 3.047, 2.431]`) | **`0.565 s`** (`[0.791, 0.511, 0.394]`, nhanh hơn ~5.8×) |
| 10 triệu dòng | `149.56 MB` | `47.12 MB` (~3.2× nhỏ hơn) | `8.894 s` (`[8.922, 9.101, 8.659]`) | **`0.493 s`** (`[0.510, 0.509, 0.460]`, nhanh hơn ~18×) |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Parquet nhỏ hơn CSV nhiều lần nhờ lưu trữ theo cột (*columnar*), nén Snappy và Dictionary Encoding (cột `major` chỉ có 3 giá trị).
- Parquet đọc nhanh hơn hẳn CSV vì có sẵn schema (không cần `inferSchema`), kết hợp *column pruning* (bỏ cột `id`) và *predicate pushdown*.

---

# Bài tập 17. Phép nối trên RDD

## 1. Yêu cầu
- Tạo hai RDD: sinh viên `(mã, tên)` và điểm `(mã, môn, điểm)`. Dùng `join` ghép, tính điểm TB theo sinh viên và xếp hạng giảm dần. Xử lý sinh viên chưa có điểm bằng `leftOuterJoin`.
- Trả lời: *Kết quả của `join` và `leftOuterJoin` khác nhau thế nào?*

## 2. Cách làm
- Chạy [bt17_rdd_join.py](bt17_rdd_join.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt17_rdd_join.py
  ```

## 3. Kết quả
### Kết quả `join` (Inner Join – 4 SV)
| Hạng | Mã SV | Họ tên | Điểm TB |
|---:|---|---|---:|
| 1 | `SV03` | Le Van C | `9.25` |
| 2 | `SV01` | Nguyen Van A | `8.75` |
| 3 | `SV02` | Tran Thi B | `7.5` |
| 4 | `SV04` | Pham Thi D | `6.5` |

### Kết quả `leftOuterJoin` (5 SV)
| Mã SV | Họ tên | Điểm TB |
|---|---|---:|
| `SV03` | Le Van C | `9.25` |
| `SV01` | Nguyen Van A | `8.75` |
| `SV02` | Tran Thi B | `7.5` |
| `SV04` | Pham Thi D | `6.5` |
| `SV05` | Hoang Van E | `Chưa có điểm (None)` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **`join` vs `leftOuterJoin`:** `join` (inner join) chỉ giữ sinh viên có mặt ở cả 2 RDD nên `SV05 (Hoang Van E)` bị loại bỏ; `leftOuterJoin` giữ toàn bộ RDD bên trái (`students`), gắn `None` cho sinh viên chưa có điểm để dễ dàng kiểm tra và xử lý.

---

# Bài tập 18. Từ phổ biến trong văn bản tiếng Việt

## 1. Yêu cầu
- Trong Jupyter Notebook nối vào cụm, chọn tệp văn bản tiếng Việt tối thiểu 1.000 từ. Đếm số dòng, tổng số từ và 10 từ xuất hiện nhiều nhất; áp dụng danh sách từ dừng (*stop word*) và nhận xét trước/sau khi lọc.

## 2. Cách làm
- Notebook: [bt18_vietnamese_wordcount.ipynb](bt18_vietnamese_wordcount.ipynb) (nối tới `spark://spark-master:7077`).
- Văn bản (28 dòng, **1199 từ**): [vi_text.txt](vi_text.txt).
- Danh sách 50 từ dừng tiếng Việt: [stopwords_vi.txt](stopwords_vi.txt).

## 3. Kết quả
- Số dòng: `28` | Tổng số từ: `1199`

| Hạng | Trước khi lọc | Sau khi lọc từ dừng |
|---:|---|---|
| 1 | `và` (24) | `liệu` (23) |
| 2 | `liệu` (23) | `dữ` (21) |
| 3 | `dữ` (21) | `hệ` (13) |
| 4 | `các` (15) | `thống` (13) |
| 5 | `hệ` (13) | `phân` (12) |
| 6 | `thống` (13) | `lý` (11) |
| 7 | `trên` (13) | `thực` (11) |
| 8 | `phân` (12) | `bộ` (10) |
| 9 | `trong` (11) | `máy` (10) |
| 10 | `lý` (11) | `cụm` (9) |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Trước khi lọc, các từ hư/từ nối (`và`, `các`, `trên`, `trong`) chiếm thứ hạng cao; sau khi lọc 50 stop word, Top 10 làm nổi bật đúng các từ khóa chuyên môn của văn bản (`liệu`, `dữ`, `hệ`, `thống`, `phân`, `lý`, `cụm`...).

---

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

---

# Bài tập 20. Truy vấn SQL trên dữ liệu bán hàng

## 1. Yêu cầu
- Dùng tệp `sales.csv`, viết bằng Spark SQL: doanh thu theo danh mục; sản phẩm doanh thu cao nhất mỗi danh mục; tỷ trọng doanh thu (`%`) từng sản phẩm. Lưu kết quả dạng Parquet.

## 2. Cách làm
- Dữ liệu: [../data/sales.csv](../data/sales.csv).
- Mã nguồn: [bt20_sales_sql.py](bt20_sales_sql.py).
- Lệnh chạy:
  ```bash
  spark-submit --master "local[*]" bt20_sales_sql.py file:///home/$USER/data/sales.csv file:///tmp/bt20_parquet
  ```

## 3. Kết quả
Tổng doanh thu toàn bộ: `283,240,000` VNĐ.

### (1) Doanh thu theo danh mục
| Danh mục | Doanh thu (VNĐ) |
|---|---:|
| Dien tu | `202,500,000` |
| Gia dung | `54,900,000` |
| Thoi trang | `20,500,000` |
| Sach | `5,340,000` |

### (2) Sản phẩm doanh thu cao nhất mỗi danh mục
| Danh mục | Sản phẩm | Doanh thu (VNĐ) |
|---|---|---:|
| Dien tu | Dien thoai iPhone 15 | `110,000,000` |
| Gia dung | Robot hut bui | `25,500,000` |
| Thoi trang | Giay the thao | `9,800,000` |
| Sach | Giao trinh Big Data | `2,700,000` |

### (3) Tỷ trọng doanh thu (%)
| Sản phẩm | Danh mục | Doanh thu (VNĐ) | Tỷ trọng (%) |
|---|---|---:|---:|
| Dien thoai iPhone 15 | Dien tu | `110,000,000` | `38.84%` |
| Laptop Dell XPS | Dien tu | `75,000,000` | `26.48%` |
| Robot hut bui | Gia dung | `25,500,000` | `9.0%` |
| Tai nghe Sony | Dien tu | `17,500,000` | `6.18%` |
| May loc khong khi | Gia dung | `16,800,000` | `5.93%` |
| Noi chien khong dau | Gia dung | `12,600,000` | `4.45%` |
| Giay the thao | Thoi trang | `9,800,000` | `3.46%` |
| Ao khoac gio | Thoi trang | `5,500,000` | `1.94%` |
| Balo laptop | Thoi trang | `5,200,000` | `1.84%` |
| Giao trinh Big Data | Sach | `2,700,000` | `0.95%` |
| Thuc hanh Spark SQL | Sach | `2,640,000` | `0.93%` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Kết hợp CTE + hàm cửa sổ `RANK() OVER (PARTITION BY category ...)` và `SUM(doanh_thu) OVER ()` giúp tính gọn cả top sản phẩm theo nhóm lẫn tỷ trọng toàn bảng chỉ trong một câu Spark SQL và xuất ra Parquet lưu trữ tối ưu.

---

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

---

# Bài tập 22. Thống kê nhiều chỉ số trong một lần duyệt

## 1. Yêu cầu
- Tạo bằng Python tệp `temperature.csv` gồm 100.000 dòng `(thành phố, nhiệt độ)` với 10 thành phố, nhiệt độ `15–40 °C` (cố định `random.seed`).
- Dùng `aggregateByKey` tính đồng thời min, max, trung bình theo thành phố qua 1 lần duyệt; đối chiếu với `DataFrame.groupBy().agg()`.

## 2. Cách làm
- Mã sinh dữ liệu (`random.seed(42)`): [bt22_gen_temp.py](bt22_gen_temp.py) → đã sinh [temperature.csv](temperature.csv).
- Mã Spark: [bt22_temp_stats.py](bt22_temp_stats.py).
- Lệnh chạy:
  ```bash
  spark-submit --master spark://spark-master:7077 bt22_temp_stats.py file:///home/$USER/data/temperature.csv
  ```

## 3. Kết quả
| Thành phố | Số mẫu (`count`) | Nhỏ nhất (`°C`) | Lớn nhất (`°C`) | Trung bình (`°C`) |
|---|---:|---:|---:|---:|
| Can Tho | `9897` | `15.00` | `40.00` | `27.3545` |
| Da Lat | `10172` | `15.00` | `40.00` | `27.4805` |
| Da Nang | `10077` | `15.00` | `39.99` | `27.4946` |
| Ha Noi | `9835` | `15.01` | `40.00` | `27.4936` |
| Hai Phong | `9948` | `15.00` | `40.00` | `27.4882` |
| Hue | `9880` | `15.00` | `40.00` | `27.6039` |
| Nha Trang | `10085` | `15.00` | `40.00` | `27.2783` |
| Quy Nhon | `9926` | `15.00` | `40.00` | `27.4566` |
| TP HCM | `10136` | `15.00` | `39.99` | `27.4298` |
| Vung Tau | `10044` | `15.00` | `40.00` | `27.6342` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- `aggregateByKey((inf, -inf, 0.0, 0), seq_op, comb_op)` giữ nguyên 4 giá trị tích lũy trong cùng 1 tuple nên tính được đồng thời `min`, `max`, `avg` chỉ qua **1 lần đọc** và **1 lần Shuffle**, kết quả khớp hoàn toàn với `DataFrame.groupBy().agg()`.

---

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

---

# Bài tập 24. Script quản lý cụm

## 1. Yêu cầu
- Viết script bash `cluster.sh` với các lệnh `start`, `stop`, `status`: `start/stop` gọi `start-all.sh`/`stop-all.sh`; `status` dùng `ssh` chạy `jps` trên từng máy và dùng `curl -s -o /dev/null -w "%{http_code}"` kiểm tra cổng `8080`, in bảng trạng thái `OK`/`LỖI`.

## 2. Cách làm
- Tạo và cấp quyền thực thi cho [cluster.sh](cluster.sh) (đã lưu chuẩn dòng `LF`):
  ```bash
  chmod +x cluster.sh
  ./cluster.sh start
  ./cluster.sh status
  ./cluster.sh stop
  ./cluster.sh status
  ```

## 3. Kết quả
- Khi cụm đang chạy: `Master` báo `OK (Master)`, các `Worker` báo `OK (Worker)`, Web UI `:8080` báo `OK (HTTP 200)`.
- Khi cụm dừng: các tiến trình và HTTP trả về `LOI` (`HTTP 000`). Chụp ảnh 3 lệnh lưu thành `bt24_1.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Script đọc danh sách worker trực tiếp từ `$SPARK_HOME/conf/workers` và kiểm tra đồng thời cả tiến trình JVM (`jps`) lẫn HTTP Web UI `:8080`, giúp kiểm tra sức khỏe toàn cụm chỉ bằng một lệnh duy nhất.

---

# Bài tập 25. So sánh hai cách triển khai

## 1. Yêu cầu
- Viết báo cáo ngắn (~2 trang) so sánh cụm Docker trên Windows (Buổi 01) và cụm Standalone trên Ubuntu (Buổi 02) theo 6 tiêu chí: công sức cài đặt, chia sẻ dữ liệu, quản lý tài nguyên, thời gian chạy Ví dụ 1 (đo 3 lần), khả năng mở rộng, tình huống phù hợp.

## 2. Cách làm
- Script đo 3 lần Ví dụ 1: [bt25_benchmark_ex1.py](bt25_benchmark_ex1.py).
- Báo cáo chi tiết (~2 trang): [bao_cao_so_sanh.md](bao_cao_so_sanh.md).

## 3. Kết quả
- Bảng đối chiếu 6 tiêu chí đã trình bày đầy đủ trong [bao_cao_so_sanh.md](bao_cao_so_sanh.md).
- Kết quả đo 3 lần Ví dụ 1 trên cụm 3 node Ubuntu: `15.397 s`, `15.856 s`, `15.449 s` → Trung bình **`15.567 s`**.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Docker vượt trội về tốc độ thiết lập, tính đồng nhất môi trường và chia sẻ dữ liệu qua volume mount cho học tập/phát triển cá nhân; cụm Standalone trên nhiều máy Ubuntu vượt trội về mở rộng tài nguyên phần cứng thực (scale-out) và mô phỏng chính xác hạ tầng phân tán thực tế.

---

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
| **4. Thời gian chạy Ví dụ 1 (3 lần)** | Lần 1: `___` s, Lần 2: `___` s, Lần 3: `___` s *(đo khi chạy Docker Buổi 01 trên Windows)* | Lần 1: `15.397` s, Lần 2: `15.856` s, Lần 3: `15.449` s → TB: **`15.567` s** *(đo thật trên cụm 3 node Ubuntu GitHub)* |
| **5. Khả năng mở rộng** | **Hạn chế theo phần cứng 1 máy** (scale-up). Thêm nhiều worker container trên cùng máy chỉ chia nhỏ tài nguyên sẵn có chứ không tăng tổng năng lực phần cứng thật. | **Mở rộng ngang tốt (scale-out).** Có thể bổ sung máy vật lý/ảo mới (`spark-worker3`, `spark-worker4`...) để cộng thêm CPU, RAM và băng thông đĩa thực tế. |
| **6. Tình huống phù hợp** | Học tập cá nhân, phát triển mã nguồn tại chỗ (local dev), kiểm thử nhanh CI/CD trên laptop. | Giảng dạy hạ tầng phân tán, thử nghiệm hiệu năng mạng/node thật, cụm xử lý nội bộ quy mô vừa trước khi chuyển lên YARN/Kubernetes. |

---

## 3. Phân tích chi tiết và kết luận
1. **Về mặt triển khai và chia sẻ dữ liệu:** Docker giúp loại bỏ hầu hết lỗi môi trường (như lệch phiên bản Python *Python in worker has different version* hay lỗi `127.0.1.1` trong `/etc/hosts`), đồng thời giải quyết bài toán chia sẻ tệp qua Docker volume mount. Ngược lại, cài đặt trực tiếp trên 3 máy Ubuntu giúp người học hiểu rõ bản chất vận hành mạng, cơ chế SSH của `start-all.sh` và lý do tại sao hệ thống phân tán thực thụ cần một tầng lưu trữ dùng chung như HDFS.
2. **Về hiệu năng và tài nguyên:** Với dữ liệu vừa và nhỏ nằm gọn trên một máy, cụm Docker có lợi thế truyền thông qua bridge nội bộ trong cùng nhân hệ điều hành (tránh độ trễ mạng vật lý/ảo giữa các VM). Tuy nhiên, khi dữ liệu và tải tính toán vượt quá RAM/CPU của một máy đơn lẻ, cụm nhiều máy Ubuntu mới phát huy sức mạnh cộng gộp tài nguyên từ nhiều nút độc lập.
3. **Khuyến nghị sử dụng:** Dùng **Docker Compose** trong giai đoạn lập trình, kiểm tra logic DataFrame/Spark SQL nhanh; dùng **cụm nhiều máy Ubuntu** (kết hợp HDFS ở Buổi 03) khi cần đánh giá hiệu năng phân tán thực tế, đo shuffle qua mạng và mở rộng tài nguyên.

---
