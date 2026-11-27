# Bài tập 10. Bộ nhớ đệm (`cache` và `persist`)

## 1. Yêu cầu
- Chạy Ví dụ 3 (`range(1, 5_000_001), 8`), ghi lại thời gian 3 lần tính tổng.
- Lặp lại với `persist(StorageLevel.DISK_ONLY)` thay cho `cache()`.
- Trả lời: *Vì sao lần tính đầu tiên sau khi gọi `cache()` không nhanh hơn? Khi nào nên dùng `cache()`?*

## 2. Cách làm
- Chạy [bt10_cache_persist.py](bt10_cache_persist.py):
  ```bash
  spark-submit --master spark://spark-master:7077 bt10_cache_persist.py
  ```

## 3. Kết quả
| Chế độ lưu đệm | Lần 1 (chưa cache) | Lần 2 (nạp cache) | Lần 3 (đọc từ cache) |
|---|---:|---:|---:|
| `cache()` (`MEMORY_ONLY`) | *(điền số đo s)* | *(điền số đo s)* | *(điền số đo s)* |
| `persist(StorageLevel.DISK_ONLY)` | *(điền số đo s)* | *(điền số đo s)* | *(điền số đo s)* |

> Chụp tab **Storage** trên `:4040` thấy `Fraction Cached = 100%` lưu thành `bt10_1.png`.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- **Vì sao Lần 2 (sau `cache()`) không nhanh hơn:** `cache()` là *lazy*; ở lần action đầu tiên sau khi gọi `cache()`, Spark vẫn phải tính toàn bộ DAG từ đầu đồng thời tốn thêm chi phí tuần tự hóa/ghi dữ liệu vào RAM hoặc đĩa. Từ Lần 3 trở đi mới đọc trực tiếp từ bộ nhớ đệm nên nhanh hơn rõ rệt.
- **Khi nào nên dùng `cache()`:** Khi RDD/DataFrame tốn nhiều công tính hoặc đọc I/O và được tái sử dụng nhiều lần qua nhiều action (thuật toán lặp ML, nhiều truy vấn liên tiếp trên cùng dữ liệu đã làm sạch).
