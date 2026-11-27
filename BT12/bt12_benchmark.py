"""Bài tập 12: Đo thời gian cộng 10 triệu số theo master và số phân vùng (chạy 3 lần lấy trung bình)."""
import time
from pyspark.sql import SparkSession


def run_case(master_url: str, partitions: int, repeats: int = 3):
    spark = (
        SparkSession.builder.appName(f"BT12-{master_url}-p{partitions}")
        .master(master_url)
        .getOrCreate()
    )
    sc = spark.sparkContext
    sc.setLogLevel("ERROR")

    # Warm-up nhẹ để loại bỏ chi phí JIT/khởi tạo lần đầu nếu cần, hoặc đo trực tiếp từng lần:
    times = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        res = sc.parallelize(range(1, 10_000_001), partitions).sum()
        elapsed = time.perf_counter() - t0
        assert res == 50_000_005_000_000
        times.append(elapsed)

    spark.stop()
    avg_t = sum(times) / len(times)
    return times, avg_t


def main():
    masters = ["local[1]", "local[2]", "local[*]", "spark://spark-master:7077"]
    part_list = [1, 2, 4, 8]

    print(f"{'Master':<28} | {'Parts':>5} | {'Lan 1':>7} | {'Lan 2':>7} | {'Lan 3':>7} | {'TB (s)':>8}")
    print("-" * 78)
    for m in masters:
        for p in part_list:
            try:
                times, avg_t = run_case(m, p, repeats=3)
                print(
                    f"{m:<28} | {p:>5} | {times[0]:>7.3f} | {times[1]:>7.3f} | {times[2]:>7.3f} | {avg_t:>8.3f}"
                )
            except Exception as exc:
                print(f"{m:<28} | {p:>5} | LOI: {exc}")


if __name__ == "__main__":
    main()
