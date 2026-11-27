#!/usr/bin/env bash
# Chay ben trong container spark-master (user ubuntu) de dong bo du lieu va chay kiem thu toan bo bai tap
set -euo pipefail

export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(which java)")")")"
export SPARK_HOME=/opt/spark
export PATH="$PATH:$JAVA_HOME/bin:$SPARK_HOME/bin:$SPARK_HOME/sbin"
export PYSPARK_PYTHON=python3

OUT_DIR="/workspace/results_cluster"
mkdir -p "$OUT_DIR" ~/data ~/apps

echo "=== 1. Khoi dong cum Spark Standalone qua SSH (start-all.sh) ==="
"$SPARK_HOME/sbin/stop-all.sh" >/dev/null 2>&1 || true
"$SPARK_HOME/sbin/start-all.sh"
sleep 5

echo "=== BT01: Kiem tra java, SPARK_HOME, spark-submit, jps tren 3 may ===" | tee "$OUT_DIR/bt01_output.txt"
{
    java -version 2>&1
    echo "SPARK_HOME=$SPARK_HOME"
    spark-submit --version 2>&1
    echo "--- Master jps ---"
    jps
    echo "--- Worker1 jps ---"
    ssh spark-worker1 jps
    echo "--- Worker2 jps ---"
    ssh spark-worker2 jps
} | tee -a "$OUT_DIR/bt01_output.txt"

echo "=== BT02: Thong tin cum tu Master JSON API (:8080/json/) ===" | tee "$OUT_DIR/bt02_output.txt"
curl -s http://spark-master:8080/json/ | python3 -m json.tool | tee -a "$OUT_DIR/bt02_output.txt"

echo "=== BT24: Kiem tra script cluster.sh status ===" | tee "$OUT_DIR/bt24_output.txt"
bash /workspace/BT24/cluster.sh status | tee -a "$OUT_DIR/bt24_output.txt"

echo "=== Dong bo du lieu sang /home/ubuntu/data tren ca 3 may ==="
cp -r /workspace/data/* ~/data/
mkdir -p ~/data/bt15_docs
cp /workspace/BT15/docs/*.txt ~/data/bt15_docs/
cp /workspace/BT18/stopwords_vi.txt ~/data/
for h in spark-worker1 spark-worker2; do
    ssh "$h" "mkdir -p ~/data"
    scp -r ~/data/* "$h:~/data/"
done

echo "=== BT03: Transformation vs Action ==="
spark-submit --master spark://spark-master:7077 /workspace/BT03/bt03_lineage.py | tee "$OUT_DIR/bt03_output.txt"

echo "=== BT04: Thong ke mo ta ==="
spark-submit --master spark://spark-master:7077 /workspace/BT04/bt04_stats.py | tee "$OUT_DIR/bt04_output.txt"

echo "=== BT05: Spark SQL & DataFrame API ==="
spark-submit --master spark://spark-master:7077 /workspace/BT05/bt05_spark_sql.py "file:///home/ubuntu/data/students.csv" | tee "$OUT_DIR/bt05_output.txt"

echo "=== BT06: WordCount tren cum ==="
spark-submit --master spark://spark-master:7077 --executor-memory 1g --total-executor-cores 2 \
    /workspace/BT06/wc_app.py "file:///home/ubuntu/data/text" "file:///home/ubuntu/data/wc_out" | tee "$OUT_DIR/bt06_output.txt"
{
    echo "--- ls wc_out tren worker1 ---"
    ssh spark-worker1 "ls -la ~/data/wc_out" || true
    echo "--- ls wc_out tren worker2 ---"
    ssh spark-worker2 "ls -la ~/data/wc_out" || true
} >> "$OUT_DIR/bt06_output.txt"

echo "=== BT07: Phan vung ==="
spark-submit --master spark://spark-master:7077 /workspace/BT07/bt07_partitions.py | tee "$OUT_DIR/bt07_output.txt"

echo "=== BT08: Dem phan tu chia het ==="
spark-submit --master spark://spark-master:7077 /workspace/BT08/bt08_divisible.py | tee "$OUT_DIR/bt08_output.txt"

echo "=== BT09: WordCount voi du lieu ~50 MB ==="
python3 /workspace/BT09/bt09_gen_50mb.py ~/data/text_50mb
for h in spark-worker1 spark-worker2; do
    ssh "$h" "mkdir -p ~/data/text_50mb"
    scp -r ~/data/text_50mb/* "$h:~/data/text_50mb/"
done
spark-submit --master spark://spark-master:7077 --executor-memory 1g --total-executor-cores 2 \
    /workspace/BT06/wc_app.py "file:///home/ubuntu/data/text_50mb" "file:///home/ubuntu/data/wc_50mb_out" | tee "$OUT_DIR/bt09_output.txt"

echo "=== BT10: Cache vs Persist DISK_ONLY ==="
spark-submit --master spark://spark-master:7077 /workspace/BT10/bt10_cache_persist.py | tee "$OUT_DIR/bt10_output.txt"

echo "=== BT12: Benchmark luong va phan vung ==="
python3 /workspace/BT12/bt12_benchmark.py | tee "$OUT_DIR/bt12_output.txt"

echo "=== BT13: reduceByKey vs groupByKey ==="
spark-submit --master spark://spark-master:7077 /workspace/BT13/bt13_reduce_vs_group.py | tee "$OUT_DIR/bt13_output.txt"

echo "=== BT14: Phan tich access.log ==="
spark-submit --master spark://spark-master:7077 /workspace/BT14/bt14_log_analysis.py "file:///home/ubuntu/data/access.log" | tee "$OUT_DIR/bt14_output.txt"

echo "=== BT15: Chi muc nguoc ==="
spark-submit --master spark://spark-master:7077 /workspace/BT15/bt15_inverted_index.py "file:///home/ubuntu/data/bt15_docs" | tee "$OUT_DIR/bt15_output.txt"

echo "=== BT16: So sanh CSV vs Parquet (local[*]) ==="
spark-submit --master "local[*]" /workspace/BT16/bt16_csv_parquet.py | tee "$OUT_DIR/bt16_output.txt"

echo "=== BT17: Join vs leftOuterJoin ==="
spark-submit --master spark://spark-master:7077 /workspace/BT17/bt17_rdd_join.py | tee "$OUT_DIR/bt17_output.txt"

echo "=== BT18: Chay Notebook tieng Viet ==="
jupyter nbconvert --to notebook --execute /workspace/BT18/bt18_vietnamese_wordcount.ipynb \
    --output-dir "$OUT_DIR" --output bt18_executed.ipynb | tee "$OUT_DIR/bt18_output.txt"

echo "=== BT19: Cap phat tai nguyen (a, b, va thu nghiem WAITING) ==="
{
    echo "--- (a) 512m, 2 cores ---"
    spark-submit --master spark://spark-master:7077 --executor-memory 512m --total-executor-cores 2 \
        /workspace/BT06/wc_app.py "file:///home/ubuntu/data/text" "file:///home/ubuntu/data/bt19_out_a"
    echo "--- (b) 1g, 4 cores ---"
    spark-submit --master spark://spark-master:7077 --executor-memory 1g --total-executor-cores 4 \
        /workspace/BT06/wc_app.py "file:///home/ubuntu/data/text" "file:///home/ubuntu/data/bt19_out_b"
    echo "--- (c) 4g > SPARK_WORKER_MEMORY (timeout 25s) ---"
    timeout 25s spark-submit --master spark://spark-master:7077 --executor-memory 4g --total-executor-cores 2 \
        /workspace/BT06/wc_app.py "file:///home/ubuntu/data/text" "file:///home/ubuntu/data/bt19_out_c" || true
} | tee "$OUT_DIR/bt19_output.txt"

echo "=== BT20: Truy van SQL ban hang ==="
spark-submit --master "local[*]" /workspace/BT20/bt20_sales_sql.py "file:///home/ubuntu/data/sales.csv" "file:///tmp/bt20_parquet" | tee "$OUT_DIR/bt20_output.txt"

echo "=== BT22: Thong ke nhiet do 100.000 dong ==="
spark-submit --master spark://spark-master:7077 /workspace/BT22/bt22_temp_stats.py "file:///home/ubuntu/data/temperature.csv" | tee "$OUT_DIR/bt22_output.txt"

echo "=== BT23: Ke hoach thuc thi Catalyst (explain) ==="
spark-submit --master "local[*]" /workspace/BT23/bt23_catalyst_explain.py | tee "$OUT_DIR/bt23_output.txt"

echo "=== BT25: Do 3 lan Vi du 1 tren cum ==="
python3 /workspace/BT25/bt25_benchmark_ex1.py spark://spark-master:7077 /workspace/BT06/wc_app.py "file:///home/ubuntu/data/text" "file:///home/ubuntu/data/bt25_out" | tee "$OUT_DIR/bt25_output.txt"

echo "HOAN TAT! Ket qua duoc luu tai: $OUT_DIR"
