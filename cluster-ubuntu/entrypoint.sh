#!/usr/bin/env bash
set -e

# Cau hinh gioi han Worker neu duoc truyen qua bien moi truong
if [ -n "${SPARK_WORKER_CORES:-}" ]; then
    sed -i '/^SPARK_WORKER_CORES=/d' /opt/spark/conf/spark-env.sh
    echo "SPARK_WORKER_CORES=${SPARK_WORKER_CORES}" >> /opt/spark/conf/spark-env.sh
fi
if [ -n "${SPARK_WORKER_MEMORY:-}" ]; then
    sed -i '/^SPARK_WORKER_MEMORY=/d' /opt/spark/conf/spark-env.sh
    echo "SPARK_WORKER_MEMORY=${SPARK_WORKER_MEMORY}" >> /opt/spark/conf/spark-env.sh
fi

# Dam bao sshd chay de master co the goi start-all.sh / stop-all.sh / jps
/usr/sbin/sshd

# Giu container song vo thoi han de thao tac qua docker exec / ssh
exec sleep infinity
