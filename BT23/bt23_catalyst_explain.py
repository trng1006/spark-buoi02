"""Bài tập 23: Phân tích kế hoạch thực thi Catalyst (explain(True)) trên CSV và Parquet."""
import os
from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main():
    spark = SparkSession.builder.appName("BT23-CatalystExplain").master("local[*]").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")

    csv_path = "file:///tmp/bt16/csv_2000000"
    pq_path = "file:///tmp/bt16/parquet_2000000"

    # Nếu chưa có dữ liệu BT16 trong /tmp/bt16 thì tự tạo nhanh 500.000 dòng để chạy explain(True)
    if not os.path.exists("/tmp/bt16/parquet_2000000"):
        csv_path = "file:///tmp/bt23_csv"
        pq_path = "file:///tmp/bt23_parquet"
        df = (
            spark.range(0, 500_000)
            .withColumn(
                "major",
                F.element_at(
                    F.array(F.lit("IT"), F.lit("Data"), F.lit("AI")),
                    (F.col("id") % 3 + 1).cast("int"),
                ),
            )
            .withColumn("score", F.round(F.rand(seed=42) * 10, 1))
        )
        df.write.mode("overwrite").csv(csv_path, header=True)
        df.write.mode("overwrite").parquet(pq_path)

    print("==========================================")
    print("1. KE HOACH THUC THI TREN DU LIEU CSV")
    print("==========================================")
    q_csv = (
        spark.read.csv(csv_path, header=True, inferSchema=True)
        .filter("major = 'AI'")
        .groupBy("major")
        .avg("score")
    )
    q_csv.explain(True)

    print("==========================================")
    print("2. KE HOACH THUC THI TREN DU LIEU PARQUET")
    print("==========================================")
    q_pq = (
        spark.read.parquet(pq_path)
        .filter("major = 'AI'")
        .groupBy("major")
        .avg("score")
    )
    q_pq.explain(True)

    spark.stop()


if __name__ == "__main__":
    main()
