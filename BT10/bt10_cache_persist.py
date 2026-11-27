"""Bài tập 10: So sánh cache() (MEMORY_ONLY) và persist(StorageLevel.DISK_ONLY)."""
import os
import time
from pyspark import StorageLevel
from pyspark.sql import SparkSession


def benchmark_storage(sc, label, use_disk=False):
    rdd = sc.parallelize(range(1, 5_000_001), 8)
    sq = rdd.map(lambda x: x * x)

    t0 = time.time()
    s1 = sq.sum()
    t1 = round(time.time() - t0, 3)

    if use_disk:
        sq.persist(StorageLevel.DISK_ONLY)
    else:
        sq.cache()

    t0 = time.time()
    s2 = sq.sum()
    t2 = round(time.time() - t0, 3)

    t0 = time.time()
    s3 = sq.sum()
    t3 = round(time.time() - t0, 3)

    assert s1 == s2 == s3
    print(f"[{label}] Lan 1 (chua cache): {t1}s | Lan 2 (nap cache): {t2}s | Lan 3 (doc tu cache): {t3}s")
    if not use_disk:
        hold = int(os.environ.get("SPARK_UI_HOLD_SECONDS", "0"))
        if hold > 0:
            time.sleep(hold)
    sq.unpersist()
    return t1, t2, t3


def main():
    spark = SparkSession.builder.appName("BT10-CacheVsPersist").getOrCreate()
    sc = spark.sparkContext

    benchmark_storage(sc, "cache() [MEMORY_ONLY]", use_disk=False)
    benchmark_storage(sc, "persist(DISK_ONLY)", use_disk=True)

    spark.stop()


if __name__ == "__main__":
    main()
