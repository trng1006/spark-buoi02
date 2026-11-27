#!/usr/bin/env bash
# Chuẩn bị ít nhất 3 tệp văn bản và đồng bộ sang 2 worker
mkdir -p ~/data/text ~/apps
cp ../data/text/*.txt ~/data/text/
cp wc_app.py ~/apps/

for h in spark-worker1 spark-worker2; do
    ssh "$h" "mkdir -p ~/data"
    scp -r ~/data/text "$h:~/data/"
done

# Gửi ứng dụng lên cụm
spark-submit --master spark://spark-master:7077 \
    --executor-memory 1g --total-executor-cores 2 \
    ~/apps/wc_app.py "file:///home/$USER/data/text" "file:///home/$USER/data/wc_out"

# Kiểm tra thư mục kết quả trên cả 3 máy
echo "=== Master ===" && ls -la ~/data/wc_out 2>/dev/null || echo "Khong co tren master"
echo "=== Worker 1 ===" && ssh spark-worker1 "ls -la ~/data/wc_out" 2>/dev/null
echo "=== Worker 2 ===" && ssh spark-worker2 "ls -la ~/data/wc_out" 2>/dev/null
