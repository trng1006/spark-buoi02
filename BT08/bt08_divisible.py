"""Bài tập 8: Đếm phần tử chia hết cho 3, cho 5 và cho cả 3 và 5 bằng PySpark và đối chiếu Python."""
from pyspark.sql import SparkSession


def main():
    spark = SparkSession.builder.appName("BT08-DivisibleCount").getOrCreate()
    sc = spark.sparkContext

    rdd = sc.parallelize(range(1, 101))

    c3_rdd = rdd.filter(lambda x: x % 3 == 0).count()
    c5_rdd = rdd.filter(lambda x: x % 5 == 0).count()
    c15_rdd = rdd.filter(lambda x: x % 3 == 0 and x % 5 == 0).count()

    # Kiểm tra lại bằng vòng lặp Python
    nums = range(1, 101)
    c3_loop = sum(1 for x in nums if x % 3 == 0)
    c5_loop = sum(1 for x in nums if x % 5 == 0)
    c15_loop = sum(1 for x in nums if x % 3 == 0 and x % 5 == 0)

    # Kiểm tra lại bằng công thức đếm bội số: floor(N / k)
    n = 100
    c3_formula = n // 3
    c5_formula = n // 5
    c15_formula = n // 15

    print("=== DOI CHIEU KET QUA (1..100) ===")
    print(f"Chia het cho 3      -> PySpark={c3_rdd}, Loop={c3_loop}, Cong thuc={c3_formula}")
    print(f"Chia het cho 5      -> PySpark={c5_rdd}, Loop={c5_loop}, Cong thuc={c5_formula}")
    print(f"Chia het cho 3 va 5 -> PySpark={c15_rdd}, Loop={c15_loop}, Cong thuc={c15_formula}")

    assert c3_rdd == c3_loop == c3_formula
    assert c5_rdd == c5_loop == c5_formula
    assert c15_rdd == c15_loop == c15_formula
    spark.stop()


if __name__ == "__main__":
    main()
