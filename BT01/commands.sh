#!/usr/bin/env bash
# Bài tập 1: Kiểm tra cài đặt Spark trên từng máy (spark-master, spark-worker1, spark-worker2)

echo "=== KIỂM TRA TRÊN MÁY HIỆN TẠI: $(hostname) ==="
java -version
echo "SPARK_HOME=$SPARK_HOME"
spark-submit --version

# Sau khi khởi động cụm trên spark-master bằng:
# start-all.sh
# Chạy jps trên cả 3 máy:
echo "=== JPS TRÊN MASTER ==="
jps

echo "=== JPS TRÊN WORKER 1 ==="
ssh spark-worker1 "$JAVA_HOME/bin/jps"

echo "=== JPS TRÊN WORKER 2 ==="
ssh spark-worker2 "$JAVA_HOME/bin/jps"
