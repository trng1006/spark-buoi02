"""Bài tập 22 (Phần 2): Tính min, max, avg trong 1 lần duyệt bằng aggregateByKey và đối chiếu DataFrame."""
import sys
from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main():
    inp = sys.argv[1] if len(sys.argv) > 1 else "file:///home/ubuntu/data/temperature.csv"
    spark = SparkSession.builder.appName("BT22-SinglePassStats").getOrCreate()
    sc = spark.sparkContext

    # 1. RDD aggregateByKey: accumulator = (min_temp, max_temp, sum_temp, count)
    rdd_raw = sc.textFile(inp)
    header = rdd_raw.first()
    pairs = (
        rdd_raw.filter(lambda line: line != header and "," in line)
        .map(lambda line: line.split(","))
        .map(lambda cols: (cols[0], float(cols[1])))
    )

    zero_val = (float("inf"), float("-inf"), 0.0, 0)

    def seq_op(acc, val):
        return (min(acc[0], val), max(acc[1], val), acc[2] + val, acc[3] + 1)

    def comb_op(a, b):
        return (min(a[0], b[0]), max(a[1], b[1]), a[2] + b[2], a[3] + b[3])

    rdd_stats = (
        pairs.aggregateByKey(zero_val, seq_op, comb_op)
        .mapValues(lambda acc: (acc[3], round(acc[0], 2), round(acc[1], 2), round(acc[2] / acc[3], 4)))
        .sortByKey()
        .collect()
    )

    # 2. DataFrame groupBy().agg()
    df = spark.read.csv(inp, header=True, inferSchema=True)
    df_stats = (
        df.groupBy("city")
        .agg(
            F.count("*").alias("cnt"),
            F.round(F.min("temperature"), 2).alias("min_t"),
            F.round(F.max("temperature"), 2).alias("max_t"),
            F.round(F.avg("temperature"), 4).alias("avg_t"),
        )
        .orderBy("city")
        .collect()
    )

    print(f"{'Thanh pho':<12} | {'RDD (cnt, min, max, avg)':<32} | {'DataFrame (cnt, min, max, avg)'}")
    print("-" * 85)
    for (city, r_vals), row in zip(rdd_stats, df_stats):
        d_vals = (row["cnt"], row["min_t"], row["max_t"], row["avg_t"])
        assert city == row["city"] and r_vals == d_vals
        print(f"{city:<12} | {str(r_vals):<32} | {str(d_vals)}")

    spark.stop()


if __name__ == "__main__":
    main()
