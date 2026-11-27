"""Bài tập 6 (Ví dụ 1): Ứng dụng WordCount nhận tham số đầu vào/ra, hỗ trợ tiếng Việt Unicode."""
import os
import sys
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, lower, col


def main():
    if len(sys.argv) != 3:
        print("Cach dung: wc_app.py <thu_muc_vao> <thu_muc_ra>", file=sys.stderr)
        sys.exit(1)

    inp, out = sys.argv[1], sys.argv[2]
    spark = SparkSession.builder.appName("WordCountApp").getOrCreate()
    df = spark.read.text(inp)

    # [^\p{L}\p{N}]+ giữ nguyên các từ tiếng Việt có dấu (Unicode letters & digits)
    wc = (
        df.select(explode(split(lower(col("value")), r"[^\p{L}\p{N}]+")).alias("word"))
        .filter(col("word") != "")
        .groupBy("word")
        .count()
        .orderBy(col("count").desc(), col("word").asc())
    )
    wc.show(10, truncate=False)
    wc.write.mode("overwrite").csv(out, header=True)
    hold = int(os.environ.get("SPARK_UI_HOLD_SECONDS", "0"))
    if hold > 0:
        time.sleep(hold)
    spark.stop()


if __name__ == "__main__":
    main()
