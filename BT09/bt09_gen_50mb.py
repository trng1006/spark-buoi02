"""Tạo dữ liệu văn bản khoảng 50 MB để chạy Ví dụ 1 (WordCount) và quan sát Spark UI."""
import os
import sys


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/data/text_50mb")
    os.makedirs(out_dir, exist_ok=True)
    sample_block = (
        "Apache Spark xu ly du lieu lon nhanh va hieu qua tren cum Ubuntu Standalone\n"
        "Hadoop va Spark la hai cong cu pho bien trong he sinh thai du lieu lon\n"
        "Spark SQL ho tro DataFrame API toi uu hoa truy van voi Catalyst\n"
        "Phan vung du lieu va bo nho dem cache giup tang toc do xu ly lap lai\n"
    ) * 500

    # Tạo 4 tệp ~12.5 MB mỗi tệp -> tổng ~50 MB
    block_bytes = sample_block.encode("utf-8")
    target_per_file = 12_500_000
    repeats = max(1, target_per_file // len(block_bytes))
    for i in range(1, 5):
        p = os.path.join(out_dir, f"part_{i}.txt")
        with open(p, "wb") as f:
            for _ in range(repeats):
                f.write(block_bytes)
        print(f"Created {p}: {os.path.getsize(p) / (1024*1024):.2f} MB")


if __name__ == "__main__":
    main()
