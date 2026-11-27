"""Bài tập 3: Minh họa Transformation, Action và Lineage (toDebugString) bằng PySpark."""
from pyspark.sql import SparkSession


def main():
    spark = SparkSession.builder.appName("BT03-TransformationVsAction").getOrCreate()
    sc = spark.sparkContext

    # 1. Tạo RDD gốc (chưa tính toán)
    rdd1 = sc.parallelize(range(1, 101))
    # 2. Transformation (lazy): nhân mỗi phần tử với 3
    rdd2 = rdd1.map(lambda x: x * 3)
    # 3. Transformation (lazy): lọc các số chẵn
    rdd3 = rdd2.filter(lambda x: x % 2 == 0)

    print("=== Lineage (toDebugString) ===")
    print(rdd3.toDebugString().decode("utf-8"))

    # 4. Action: kích hoạt thực thi DAG trên cụm
    total = rdd3.count()
    print(f"So phan tu chia het cho 2 sau khi nhan 3 (trong 1..100): {total}")
    spark.stop()


if __name__ == "__main__":
    main()
