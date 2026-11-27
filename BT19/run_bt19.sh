#!/usr/bin/env bash
# Bài tập 19: Kiểm thử cấp phát tài nguyên khi spark-submit

echo "=== Cau hinh (a): 512m memory, 2 total cores ==="
spark-submit --master spark://spark-master:7077 \
    --executor-memory 512m --total-executor-cores 2 \
    ../BT06/wc_app.py "file:///home/$USER/data/text" "file:///home/$USER/data/bt19_out_a"

echo "=== Cau hinh (b): 1g memory, 4 total cores ==="
spark-submit --master spark://spark-master:7077 \
    --executor-memory 1g --total-executor-cores 4 \
    ../BT06/wc_app.py "file:///home/$USER/data/text" "file:///home/$USER/data/bt19_out_b"

echo "=== Thu nghiem (c): yeu cau --executor-memory 4g > SPARK_WORKER_MEMORY (2g) ==="
echo "Luu y: lenh nay se treo o trang thai WAITING; nhan Ctrl+C sau khi chup anh giao dien :8080"
spark-submit --master spark://spark-master:7077 \
    --executor-memory 4g --total-executor-cores 2 \
    ../BT06/wc_app.py "file:///home/$USER/data/text" "file:///home/$USER/data/bt19_out_c"
