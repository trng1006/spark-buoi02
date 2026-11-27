"""Bài tập 13: So sánh reduceByKey và groupByKey().mapValues(sum) trên 1 triệu cặp (k, v)."""
import os
import random
import time
from pyspark.sql import SparkSession


def main():
    spark = SparkSession.builder.appName("BT13-ReduceByKeyVsGroupByKey").getOrCreate()
    sc = spark.sparkContext

    # Sinh 1 triệu cặp (khóa ngẫu nhiên trong 0..99, giá trị ngẫu nhiên 1..100)
    def gen_partition(idx, iterator):
        rng = random.Random(42 + idx)
        for _ in iterator:
            yield (rng.randint(0, 99), rng.randint(1, 100))

    pairs = sc.parallelize(range(1_000_000), 8).mapPartitionsWithIndex(gen_partition).cache()
    pairs.count()  # Nạp trước vào cache để so sánh công bằng hai phép tổng hợp

    t0 = time.perf_counter()
    res_reduce = sorted(pairs.reduceByKey(lambda a, b: a + b).collect())
    t_reduce = time.perf_counter() - t0

    t0 = time.perf_counter()
    res_group = sorted(pairs.groupByKey().mapValues(sum).collect())
    t_group = time.perf_counter() - t0

    assert res_reduce == res_group
    print(f"So khoa duy nhat: {len(res_reduce)}")
    print(f"Thoi gian reduceByKey         : {t_reduce:.4f} giay")
    print(f"Thoi gian groupByKey+mapValues: {t_group:.4f} giay")
    print("Kiem tra Shuffle Write cua hai job tren Spark UI (:4040 -> Stages).")
    hold = int(os.environ.get("SPARK_UI_HOLD_SECONDS", "0"))
    if hold > 0:
        time.sleep(hold)

    pairs.unpersist()
    spark.stop()


if __name__ == "__main__":
    main()
