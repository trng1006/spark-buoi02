#!/usr/bin/env bash
# Bước 1: Tạo tình huống lỗi - đặt students.csv CHỈ trên master, xóa trên worker
mkdir -p ~/data
cp ../data/students.csv ~/data/students.csv
for h in spark-worker1 spark-worker2; do
    ssh "$h" "rm -f ~/data/students.csv"
done

# Chạy BT05 trên cụm -> sẽ báo lỗi Path does not exist / FileNotFoundException trên worker
spark-submit --master spark://spark-master:7077 ../BT05/bt05_spark_sql.py "file:///home/$USER/data/students.csv"

# Bước 2 (Cách a): Khắc phục bằng scp sang cùng đường dẫn trên mọi worker
for h in spark-worker1 spark-worker2; do
    ssh "$h" "mkdir -p ~/data"
    scp ~/data/students.csv "$h:~/data/students.csv"
done

# Chạy lại -> thành công
spark-submit --master spark://spark-master:7077 ../BT05/bt05_spark_sql.py "file:///home/$USER/data/students.csv"
