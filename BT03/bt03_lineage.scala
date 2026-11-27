// Bài tập 3: Phân biệt transformation và action (chạy trong spark-shell)
val rdd1 = spark.sparkContext.parallelize(1 to 100)
val rdd2 = rdd1.map(_ * 3)
val rdd3 = rdd2.filter(_ % 2 == 0)

println("=== Lineage (toDebugString) ===")
println(rdd3.toDebugString)

println("=== Ket qua count() ===")
println(rdd3.count())
