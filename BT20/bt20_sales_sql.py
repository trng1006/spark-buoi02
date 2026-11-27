"""Bài tập 20: Truy vấn Spark SQL trên dữ liệu bán hàng sales.csv và lưu kết quả Parquet."""
import sys
from pyspark.sql import SparkSession


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else "file:///home/ubuntu/data/sales.csv"
    out_base = sys.argv[2] if len(sys.argv) > 2 else "file:///tmp/bt20_parquet"

    spark = SparkSession.builder.appName("BT20-SalesSparkSQL").getOrCreate()
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    df.createOrReplaceTempView("sales")

    # 1. Doanh thu theo danh mục
    q1 = spark.sql("""
        SELECT category,
               SUM(quantity * unit_price) AS doanh_thu
        FROM sales
        GROUP BY category
        ORDER BY doanh_thu DESC
    """)
    print("=== 1. DOANH THU THEO DANH MUC ===")
    q1.show(truncate=False)

    # 2. Sản phẩm có doanh thu cao nhất mỗi danh mục
    q2 = spark.sql("""
        WITH prod_rev AS (
            SELECT category,
                   product,
                   SUM(quantity * unit_price) AS doanh_thu
            FROM sales
            GROUP BY category, product
        ),
        ranked AS (
            SELECT category, product, doanh_thu,
                   RANK() OVER (PARTITION BY category ORDER BY doanh_thu DESC) AS rnk
            FROM prod_rev
        )
        SELECT category, product, doanh_thu
        FROM ranked
        WHERE rnk = 1
        ORDER BY doanh_thu DESC
    """)
    print("=== 2. SAN PHAM DOANH THU CAO NHAT MOI DANH MUC ===")
    q2.show(truncate=False)

    # 3. Tỷ trọng doanh thu (%) của từng sản phẩm
    q3 = spark.sql("""
        WITH prod_rev AS (
            SELECT category,
                   product,
                   SUM(quantity * unit_price) AS doanh_thu
            FROM sales
            GROUP BY category, product
        )
        SELECT product,
               category,
               doanh_thu,
               ROUND(doanh_thu * 100.0 / SUM(doanh_thu) OVER (), 2) AS ty_trong_pct
        FROM prod_rev
        ORDER BY doanh_thu DESC
    """)
    print("=== 3. TY TRONG DOANH THU (%) CUA TUNG SAN PHAM ===")
    q3.show(truncate=False)

    # Lưu các bảng kết quả dưới dạng Parquet
    q1.write.mode("overwrite").parquet(f"{out_base}/category_revenue")
    q2.write.mode("overwrite").parquet(f"{out_base}/top_product_per_category")
    q3.write.mode("overwrite").parquet(f"{out_base}/product_share")
    print(f"Da luu ket qua Parquet tai: {out_base}")

    spark.stop()


if __name__ == "__main__":
    main()
