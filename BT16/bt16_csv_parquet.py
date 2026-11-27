"""Bài tập 16: So sánh dung lượng và tốc độ đọc CSV vs Parquet với 2 triệu và 10 triệu dòng."""
import os
import shutil
import time
from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def dir_size_mb(path: str) -> float:
    total = 0
    for root, _, files in os.walk(path):
        for fn in files:
            total += os.path.getsize(os.path.join(root, fn))
    return total / (1024 * 1024)


def run_benchmark(spark, n_rows: int, base_tmp: str = "/tmp/bt16"):
    csv_path = os.path.join(base_tmp, f"csv_{n_rows}")
    pq_path = os.path.join(base_tmp, f"parquet_{n_rows}")
    shutil.rmtree(csv_path, ignore_errors=True)
    shutil.rmtree(pq_path, ignore_errors=True)

    df = (
        spark.range(0, n_rows)
        .withColumn(
            "major",
            F.element_at(
                F.array(F.lit("IT"), F.lit("Data"), F.lit("AI")),
                (F.col("id") % 3 + 1).cast("int"),
            ),
        )
        .withColumn("score", F.round(F.rand(seed=42) * 10, 1))
    )

    df.write.mode("overwrite").csv(f"file://{csv_path}", header=True)
    df.write.mode("overwrite").parquet(f"file://{pq_path}")

    csv_mb = dir_size_mb(csv_path)
    pq_mb = dir_size_mb(pq_path)

    csv_times, pq_times = [], []
    for _ in range(3):
        t0 = time.perf_counter()
        (
            spark.read.csv(f"file://{csv_path}", header=True, inferSchema=True)
            .filter("major = 'AI'")
            .groupBy("major")
            .avg("score")
            .collect()
        )
        csv_times.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        (
            spark.read.parquet(f"file://{pq_path}")
            .filter("major = 'AI'")
            .groupBy("major")
            .avg("score")
            .collect()
        )
        pq_times.append(time.perf_counter() - t0)

    print(f"=== QUY MO {n_rows:,} DONG ===")
    print(f"Dung luong CSV    : {csv_mb:.2f} MB | Thoi gian TB (3 lan): {sum(csv_times)/3:.3f}s ({[round(x,3) for x in csv_times]})")
    print(f"Dung luong Parquet: {pq_mb:.2f} MB | Thoi gian TB (3 lan): {sum(pq_times)/3:.3f}s ({[round(x,3) for x in pq_times]})")


def main():
    # Theo Ví dụ 4 trong tài liệu: chạy local[*] trên máy master
    spark = SparkSession.builder.appName("BT16-CSVvsParquet").master("local[*]").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    for n in [2_000_000, 10_000_000]:
        run_benchmark(spark, n)
    spark.stop()


if __name__ == "__main__":
    main()
