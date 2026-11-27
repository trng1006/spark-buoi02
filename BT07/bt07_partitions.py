"""Bài tập 7: Tìm hiểu phân vùng (partition), repartition và coalesce."""
from pyspark.sql import SparkSession


def inspect(label, rdd):
    print(f"{label}: numPartitions={rdd.getNumPartitions()}, sizes={rdd.glom().map(len).collect()}")


def main():
    spark = SparkSession.builder.appName("BT07-Partitions").getOrCreate()
    sc = spark.sparkContext

    for p in [4, 3, 7]:
        rdd = sc.parallelize(range(100), p)
        inspect(f"parallelize(100, {p})", rdd)

    rdd4 = sc.parallelize(range(100), 4)
    inspect("goc (4 partitions)", rdd4)
    inspect("repartition(2)", rdd4.repartition(2))
    inspect("coalesce(2)", rdd4.coalesce(2))
    inspect("repartition(6)", rdd4.repartition(6))
    inspect("coalesce(6) [khong tang duoc neu shuffle=False]", rdd4.coalesce(6))

    spark.stop()


if __name__ == "__main__":
    main()
