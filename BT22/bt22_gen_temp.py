"""Bài tập 22 (Phần 1): Sinh tệp temperature.csv gồm 100.000 dòng với 10 thành phố."""
import csv
import os
import random
import sys


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "temperature.csv"
    random.seed(42)
    cities = [
        "Ha Noi", "TP HCM", "Da Nang", "Can Tho", "Hai Phong",
        "Hue", "Nha Trang", "Da Lat", "Vung Tau", "Quy Nhon"
    ]
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["city", "temperature"])
        for _ in range(100_000):
            writer.writerow([random.choice(cities), round(random.uniform(15.0, 40.0), 2)])
    print(f"Da sinh 100.000 dong tai {out_path}")


if __name__ == "__main__":
    main()
