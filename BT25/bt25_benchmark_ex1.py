"""Script hỗ trợ đo thời gian chạy Ví dụ 1 (3 lần) để điền bảng so sánh Bài tập 25."""
import subprocess
import sys
import time


def main():
    master = sys.argv[1] if len(sys.argv) > 1 else "spark://spark-master:7077"
    app = sys.argv[2] if len(sys.argv) > 2 else "../BT06/wc_app.py"
    inp = sys.argv[3] if len(sys.argv) > 3 else "file:///home/ubuntu/data/text_50mb"
    out = sys.argv[4] if len(sys.argv) > 4 else "file:///home/ubuntu/data/bt25_out"

    times = []
    for i in range(1, 4):
        cmd = [
            "spark-submit", "--master", master,
            "--executor-memory", "1g", "--total-executor-cores", "2",
            app, inp, f"{out}_{i}"
        ]
        t0 = time.perf_counter()
        subprocess.run(cmd, check=True)
        dt = time.perf_counter() - t0
        times.append(dt)
        print(f"Lan {i}: {dt:.3f} giay")

    print(f"Trung binh 3 lan ({master}): {sum(times)/3:.3f} giay")


if __name__ == "__main__":
    main()
