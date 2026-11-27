# Bài tập 20. Truy vấn SQL trên dữ liệu bán hàng

## 1. Yêu cầu
- Dùng tệp `sales.csv`, viết bằng Spark SQL: doanh thu theo danh mục; sản phẩm doanh thu cao nhất mỗi danh mục; tỷ trọng doanh thu (`%`) từng sản phẩm. Lưu kết quả dạng Parquet.

## 2. Cách làm
- Dữ liệu: [../data/sales.csv](../data/sales.csv).
- Mã nguồn: [bt20_sales_sql.py](bt20_sales_sql.py).
- Lệnh chạy:
  ```bash
  spark-submit --master "local[*]" bt20_sales_sql.py file:///home/$USER/data/sales.csv file:///tmp/bt20_parquet
  ```

## 3. Kết quả
Tổng doanh thu toàn bộ: `283,240,000` VNĐ.

### (1) Doanh thu theo danh mục
| Danh mục | Doanh thu (VNĐ) |
|---|---:|
| Dien tu | `202,500,000` |
| Gia dung | `54,900,000` |
| Thoi trang | `20,500,000` |
| Sach | `5,340,000` |

### (2) Sản phẩm doanh thu cao nhất mỗi danh mục
| Danh mục | Sản phẩm | Doanh thu (VNĐ) |
|---|---|---:|
| Dien tu | Dien thoai iPhone 15 | `110,000,000` |
| Gia dung | Robot hut bui | `25,500,000` |
| Thoi trang | Giay the thao | `9,800,000` |
| Sach | Giao trinh Big Data | `2,700,000` |

### (3) Tỷ trọng doanh thu (%)
| Sản phẩm | Danh mục | Doanh thu (VNĐ) | Tỷ trọng (%) |
|---|---|---:|---:|
| Dien thoai iPhone 15 | Dien tu | `110,000,000` | `38.84%` |
| Laptop Dell XPS | Dien tu | `75,000,000` | `26.48%` |
| Robot hut bui | Gia dung | `25,500,000` | `9.0%` |
| Tai nghe Sony | Dien tu | `17,500,000` | `6.18%` |
| May loc khong khi | Gia dung | `16,800,000` | `5.93%` |
| Noi chien khong dau | Gia dung | `12,600,000` | `4.45%` |
| Giay the thao | Thoi trang | `9,800,000` | `3.46%` |
| Ao khoac gio | Thoi trang | `5,500,000` | `1.94%` |
| Balo laptop | Thoi trang | `5,200,000` | `1.84%` |
| Giao trinh Big Data | Sach | `2,700,000` | `0.95%` |
| Thuc hanh Spark SQL | Sach | `2,640,000` | `0.93%` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Kết hợp CTE + hàm cửa sổ `RANK() OVER (PARTITION BY category ...)` và `SUM(doanh_thu) OVER ()` giúp tính gọn cả top sản phẩm theo nhóm lẫn tỷ trọng toàn bảng chỉ trong một câu Spark SQL và xuất ra Parquet lưu trữ tối ưu.
