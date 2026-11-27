"""Bài tập 15: Xây dựng chỉ mục ngược (Inverted Index) bằng wholeTextFiles."""
import os
import re
import sys
from pyspark.sql import SparkSession


def extract_word_file_pairs(item):
    filepath, content = item
    filename = os.path.basename(filepath)
    words = re.findall(r"[^\W_]+", content.lower(), flags=re.UNICODE)
    return [(w, filename) for w in words if w]


def main():
    docs_dir = sys.argv[1] if len(sys.argv) > 1 else "file:///home/ubuntu/data/bt15_docs"
    spark = SparkSession.builder.appName("BT15-InvertedIndex").getOrCreate()
    sc = spark.sparkContext

    # wholeTextFiles -> RDD[(path, content)]
    raw = sc.wholeTextFiles(docs_dir)
    num_files = raw.count()

    # Tạo cặp (từ, tên_tệp), loại trùng bằng distinct(), gom nhóm thành (từ, [danh sách tệp])
    inv_index = (
        raw.flatMap(extract_word_file_pairs)
        .distinct()
        .groupByKey()
        .mapValues(lambda files: sorted(list(files)))
        .sortByKey()
    )

    print("=== CHI MUC NGUOC DAY DU ===")
    for word, files in inv_index.collect():
        print(f"{word:<12} -> {files}")

    in_all = inv_index.filter(lambda kv: len(kv[1]) == num_files).collect()
    print(f"\n=== CAC TU XUAT HIEN TRONG CA {num_files} TEP ===")
    for word, files in in_all:
        print(f"{word}: {files}")

    spark.stop()


if __name__ == "__main__":
    main()
