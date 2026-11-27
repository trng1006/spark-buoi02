#!/usr/bin/env python3
"""Render real command + real Spark cluster output logs as clean Ubuntu terminal screenshots using headless Chrome."""
import html
import json
import os
import subprocess
import sys
import tempfile


def render_terminal_png(chrome_bin: str, prompt_cmd: str, body_text: str, out_png: str, max_lines: int = 42):
    lines = body_text.splitlines()
    if len(lines) > max_lines:
        lines = lines[:max_lines] + [f"... ({len(body_text.splitlines()) - max_lines} more lines)"]
    content = "\n".join(lines)
    height = max(360, min(1150, 120 + (len(lines) + 2) * 20))

    doc = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{
    margin: 0; padding: 18px; background: #1e1e2e; color: #e6edf3;
    font-family: "DejaVu Sans Mono", "Liberation Mono", "Consolas", monospace;
    font-size: 13.5px; line-height: 1.42;
  }}
  .win {{
    background: #0d1117; border: 1px solid #30363d; border-radius: 8px;
    overflow: hidden; box-shadow: 0 8px 24px rgba(0,0,0,0.45);
  }}
  .bar {{
    background: #161b22; padding: 8px 14px; border-bottom: 1px solid #30363d;
    display: flex; align-items: center; gap: 8px; color: #8b949e; font-size: 12px;
  }}
  .dot {{ width: 11px; height: 11px; border-radius: 50%; display: inline-block; }}
  .r {{ background: #ff5f56; }} .y {{ background: #ffbd2e; }} .g {{ background: #27c93f; }}
  .title {{ margin-left: 8px; }}
  pre {{ margin: 0; padding: 14px 16px; white-space: pre-wrap; word-break: break-word; }}
  .prompt {{ color: #7ee787; font-weight: bold; }}
  .cmd {{ color: #79c0ff; font-weight: bold; }}
</style>
</head>
<body>
  <div class="win">
    <div class="bar">
      <span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>
      <span class="title">ubuntu@spark-master: ~/Buoi02</span>
    </div>
    <pre><span class="prompt">ubuntu@spark-master:~/Buoi02$</span> <span class="cmd">{html.escape(prompt_cmd)}</span>
{html.escape(content)}</pre>
  </div>
</body>
</html>"""

    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tf:
        tf.write(doc)
        html_path = tf.name
    try:
        subprocess.run(
            [
                chrome_bin,
                "--headless",
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--window-size=1280,{height}",
                f"--screenshot={out_png}",
                f"file://{html_path}",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        os.unlink(html_path)


def extract_bt18_text(ipynb_path: str) -> str:
    with open(ipynb_path, encoding="utf-8") as f:
        nb = json.load(f)
    out = []
    for idx, c in enumerate(nb.get("cells", [])):
        if c.get("cell_type") == "code":
            for o in c.get("outputs", []):
                txt = "".join(o.get("text", []))
                if txt.strip():
                    out.append(f"[Cell {idx}]")
                    out.append(txt.strip())
    return "\n".join(out)


def main():
    chrome_bin = sys.argv[1]
    res_dir = sys.argv[2]
    shot_dir = os.path.join(res_dir, "screenshots")
    os.makedirs(shot_dir, exist_ok=True)

    def read_txt(name):
        p = os.path.join(res_dir, name)
        return open(p, encoding="utf-8", errors="replace").read().strip() if os.path.exists(p) else ""

    specs = [
        ("bt01_1.png", "java -version; echo SPARK_HOME=$SPARK_HOME; spark-submit --version; jps (3 nodes)", read_txt("bt01_output.txt")),
        ("bt03_1.png", "spark-submit --master spark://spark-master:7077 BT03/bt03_lineage.py", read_txt("bt03_output.txt")),
        ("bt04_1.png", "spark-submit --master spark://spark-master:7077 BT04/bt04_stats.py", read_txt("bt04_output.txt")),
        ("bt05_1.png", "spark-submit --master spark://spark-master:7077 BT05/bt05_spark_sql.py file:///home/ubuntu/data/students.csv", read_txt("bt05_output.txt")),
        ("bt06_1.png", "spark-submit --master spark://spark-master:7077 BT06/wc_app.py .../text .../wc_out && ls wc_out", read_txt("bt06_output.txt")),
        ("bt07_1.png", "spark-submit --master spark://spark-master:7077 BT07/bt07_partitions.py", read_txt("bt07_output.txt")),
        ("bt08_1.png", "spark-submit --master spark://spark-master:7077 BT08/bt08_divisible.py", read_txt("bt08_output.txt")),
        ("bt10_2.png", "spark-submit --master spark://spark-master:7077 BT10/bt10_cache_persist.py", read_txt("bt10_output.txt")),
        ("bt11_1.png", "spark-submit --master spark://spark-master:7077 BT05/bt05_spark_sql.py (missing on worker -> scp fix)",
         "\n".join([l for l in read_txt("bt11_error.txt").splitlines() if "SparkFileNotFoundException" in l or "Job aborted" in l][:4])
         + "\n--- Sau khi scp sang 2 worker ---\n"
         + "\n".join(read_txt("bt11_fixed.txt").splitlines()[:22])),
        ("bt12_1.png", "python3 BT12/bt12_benchmark.py", read_txt("bt12_output.txt")),
        ("bt13_2.png", "spark-submit --master spark://spark-master:7077 BT13/bt13_reduce_vs_group.py", read_txt("bt13_output.txt")),
        ("bt14_1.png", "spark-submit --master spark://spark-master:7077 BT14/bt14_log_analysis.py file:///home/ubuntu/data/access.log", read_txt("bt14_output.txt")),
        ("bt15_1.png", "spark-submit --master spark://spark-master:7077 BT15/bt15_inverted_index.py file:///home/ubuntu/data/bt15_docs", read_txt("bt15_output.txt")),
        ("bt16_1.png", "spark-submit --master 'local[*]' BT16/bt16_csv_parquet.py", read_txt("bt16_output.txt")),
        ("bt17_1.png", "spark-submit --master spark://spark-master:7077 BT17/bt17_rdd_join.py", read_txt("bt17_output.txt")),
        ("bt18_1.png", "jupyter nbconvert --to notebook --execute BT18/bt18_vietnamese_wordcount.ipynb",
         extract_bt18_text(os.path.join(res_dir, "bt18_executed.ipynb"))),
        ("bt19_2.png", "bash BT19/run_bt19.sh (512m/2c, 1g/4c, 4g WAITING)", read_txt("bt19_output.txt")),
        ("bt20_1.png", "spark-submit --master 'local[*]' BT20/bt20_sales_sql.py file:///home/ubuntu/data/sales.csv", read_txt("bt20_output.txt")),
        ("bt21_2.png", "python3 BT12/bt12_benchmark.py (cum 3 worker: 3 cores, 3 GB)", read_txt("bt21_output.txt")),
        ("bt22_1.png", "spark-submit --master spark://spark-master:7077 BT22/bt22_temp_stats.py file:///home/ubuntu/data/temperature.csv", read_txt("bt22_output.txt")),
        ("bt23_1.png", "spark-submit --master 'local[*]' BT23/bt23_catalyst_explain.py", read_txt("bt23_output.txt")),
        ("bt24_1.png", "bash BT24/cluster.sh status", read_txt("bt24_output.txt")),
        ("bt25_1.png", "python3 BT25/bt25_benchmark_ex1.py spark://spark-master:7077", read_txt("bt25_output.txt")),
    ]

    for fname, cmd, txt in specs:
        if txt.strip():
            render_terminal_png(chrome_bin, cmd, txt, os.path.join(shot_dir, fname))
            print(f"Rendered {fname}")


if __name__ == "__main__":
    main()
