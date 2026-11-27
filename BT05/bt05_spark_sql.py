"""Bài tập 5: Truy vấn Spark SQL và DataFrame API trên dữ liệu students.csv."""
import sys
from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else "file:///home/ubuntu/data/students.csv"

    spark = SparkSession.builder.appName("BT05-SparkSQL-Students").getOrCreate()
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    df.printSchema()
    df.createOrReplaceTempView("students")

    print("=== (a) Sinh vien co score >= 8.5 (Spark SQL) ===")
    spark.sql("""
        SELECT id, name, major, score
        FROM students
        WHERE score >= 8.5
        ORDER BY score DESC, id ASC
    """).show(truncate=False)

    print("=== (b) So sinh vien va diem trung binh theo nganh (Spark SQL) ===")
    spark.sql("""
        SELECT major, COUNT(*) AS so_sv, ROUND(AVG(score), 2) AS diem_tb
        FROM students
        GROUP BY major
        ORDER BY diem_tb DESC
    """).show(truncate=False)

    print("=== (c) Sinh vien co diem cao nhat moi nganh (Spark SQL - Window RANK) ===")
    spark.sql("""
        SELECT id, name, major, score
        FROM (
            SELECT *,
                   RANK() OVER (PARTITION BY major ORDER BY score DESC) AS rnk
            FROM students
        ) t
        WHERE rnk = 1
        ORDER BY score DESC, major ASC
    """).show(truncate=False)

    print("=== (b) Tuong duong bang DataFrame API ===")
    (
        df.groupBy("major")
        .agg(F.count("*").alias("so_sv"), F.round(F.avg("score"), 2).alias("diem_tb"))
        .orderBy(F.desc("diem_tb"))
        .show(truncate=False)
    )

    spark.stop()


if __name__ == "__main__":
    main()
