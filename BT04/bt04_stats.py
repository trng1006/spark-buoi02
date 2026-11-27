"""Bài tập 4: Thống kê mô tả trên RDD số và đối chiếu với rdd.stats() và Python thuần."""
import math
import statistics
from pyspark.sql import SparkSession


def main():
    data = [3, 8, 1, 9, 4, 7, 10, 6]
    spark = SparkSession.builder.appName("BT04-DescriptiveStats").getOrCreate()
    sc = spark.sparkContext

    rdd = sc.parallelize(data)

    # Tính từng chỉ số bằng RDD API
    total = rdd.sum()
    min_val = rdd.min()
    max_val = rdd.max()
    mean_val = rdd.mean()
    stdev_val = rdd.stdev()  # population stdev (chia N)
    above_mean = rdd.filter(lambda x: x > mean_val).count()

    # Tính bằng rdd.stats() (StatCounter)
    st = rdd.stats()

    # Đối chiếu bằng Python thuần
    py_sum = sum(data)
    py_min = min(data)
    py_max = max(data)
    py_mean = statistics.mean(data)
    py_pstdev = statistics.pstdev(data)
    py_above = sum(1 for x in data if x > py_mean)

    print("=== BANG SO SANH KET QUA ===")
    print(f"{'Chi so':<22} | {'PySpark RDD':<14} | {'rdd.stats()':<14} | {'Python thuan':<14}")
    print("-" * 72)
    print(f"{'Tong (sum)':<22} | {total:<14} | {'N/A':<14} | {py_sum:<14}")
    print(f"{'Nho nhat (min)':<22} | {min_val:<14} | {st.min():<14} | {py_min:<14}")
    print(f"{'Lon nhat (max)':<22} | {max_val:<14} | {st.max():<14} | {py_max:<14}")
    print(f"{'Trung binh (mean)':<22} | {mean_val:<14.6f} | {st.mean():<14.6f} | {py_mean:<14.6f}")
    print(f"{'Do lech chuan (pstdev)':<22} | {stdev_val:<14.6f} | {st.stdev():<14.6f} | {py_pstdev:<14.6f}")
    print(f"{'So phan tu > TB':<22} | {above_mean:<14} | {'N/A':<14} | {py_above:<14}")

    assert math.isclose(stdev_val, py_pstdev, rel_tol=1e-9)
    spark.stop()


if __name__ == "__main__":
    main()
