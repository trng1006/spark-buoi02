"""Bài tập 14: Phân tích tệp nhật ký truy cập web access.log bằng RDD."""
import sys
from pyspark.sql import SparkSession


def parse_line(line: str):
    parts = line.strip().split()
    if len(parts) < 5:
        return None
    ip, ts, method, path, status = parts[0], parts[1], parts[2], parts[3], int(parts[4])
    return (ip, ts, method, path, status)


def main():
    log_path = sys.argv[1] if len(sys.argv) > 1 else "file:///home/ubuntu/data/access.log"
    spark = SparkSession.builder.appName("BT14-WebLogAnalysis").getOrCreate()
    sc = spark.sparkContext

    parsed = sc.textFile(log_path).map(parse_line).filter(lambda x: x is not None).cache()
    total = parsed.count()

    # (a) Đếm số yêu cầu theo mã trạng thái
    by_status = parsed.map(lambda x: (x[4], 1)).reduceByKey(lambda a, b: a + b).sortByKey().collect()

    # (b) Tìm 5 địa chỉ IP gửi nhiều yêu cầu nhất
    top5_ips = (
        parsed.map(lambda x: (x[0], 1))
        .reduceByKey(lambda a, b: a + b)
        .takeOrdered(5, key=lambda kv: (-kv[1], kv[0]))
    )

    # (c) Tỷ lệ phần trăm yêu cầu có mã 4xx hoặc 5xx
    err_count = parsed.filter(lambda x: 400 <= x[4] <= 599).count()
    err_pct = (err_count * 100.0 / total) if total else 0.0

    print(f"Tong so dong log hop le: {total}")
    print("(a) So yeu cau theo ma trang thai:", by_status)
    print("(b) Top 5 IP gui nhieu yeu cau nhat:", top5_ips)
    print(f"(c) So yeu cau 4xx/5xx: {err_count}/{total} ({err_pct:.2f}%)")

    parsed.unpersist()
    spark.stop()


if __name__ == "__main__":
    main()
