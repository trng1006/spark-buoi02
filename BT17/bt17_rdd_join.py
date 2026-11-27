"""Bài tập 17: Phép nối join và leftOuterJoin trên RDD."""
from pyspark.sql import SparkSession


def main():
    spark = SparkSession.builder.appName("BT17-RDDJoin").getOrCreate()
    sc = spark.sparkContext

    students = sc.parallelize([
        ("SV01", "Nguyen Van A"),
        ("SV02", "Tran Thi B"),
        ("SV03", "Le Van C"),
        ("SV04", "Pham Thi D"),
        ("SV05", "Hoang Van E"),  # Chưa có điểm
    ])

    grades = sc.parallelize([
        ("SV01", "BigData", 8.5),
        ("SV01", "SparkSQL", 9.0),
        ("SV02", "BigData", 7.0),
        ("SV02", "SparkSQL", 8.0),
        ("SV03", "BigData", 9.5),
        ("SV03", "SparkSQL", 9.0),
        ("SV04", "BigData", 6.5),
    ])

    # Chuyển grades về dạng (ma_sv, (diem, 1)) để tính tổng và số môn mỗi SV
    agg_grades = (
        grades.map(lambda x: (x[0], (x[2], 1)))
        .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))
        .mapValues(lambda sc_cnt: round(sc_cnt[0] / sc_cnt[1], 2))
    )

    # 1. Dùng join (inner join): chỉ giữ SV có điểm
    joined_inner = (
        students.join(agg_grades)
        .map(lambda kv: (kv[0], kv[1][0], kv[1][1]))  # (ma_sv, ten, dtb)
        .sortBy(lambda x: -x[2])
    )

    print("=== KET QUA JOIN (INNER JOIN) - XEP HANG GIAM DAN ===")
    for rank, row in enumerate(joined_inner.collect(), start=1):
        print(f"Hang {rank}: {row}")

    # 2. Dùng leftOuterJoin: giữ cả SV chưa có điểm
    joined_left = (
        students.leftOuterJoin(agg_grades)
        .map(lambda kv: (kv[0], kv[1][0], kv[1][1]))
        .sortBy(lambda x: (-1.0 if x[2] is None else x[2]), ascending=False)
    )

    print("\n=== KET QUA LEFTOUTERJOIN (XU LY SV CHUA CO DIEM) ===")
    for row in joined_left.collect():
        dtb_str = f"{row[2]:.2f}" if row[2] is not None else "Chua co diem"
        print(f"{row[0]} - {row[1]:<15} : {dtb_str}")

    spark.stop()


if __name__ == "__main__":
    main()
