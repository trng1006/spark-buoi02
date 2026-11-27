# Bài tập 15. Chỉ mục ngược (Inverted Index)

## 1. Yêu cầu
- Với 3 tệp văn bản nhỏ, dùng `wholeTextFiles` đọc, tách từ, tạo cặp `(từ, tên tệp)`, loại trùng và gom nhóm thành `(từ, [danh sách tệp chứa từ])`. In các từ xuất hiện trong cả 3 tệp.

## 2. Cách làm
- Dữ liệu: [docs/doc1.txt](docs/doc1.txt), [docs/doc2.txt](docs/doc2.txt), [docs/doc3.txt](docs/doc3.txt).
- Mã nguồn: [bt15_inverted_index.py](bt15_inverted_index.py).
- Lệnh chạy:
  ```bash
  spark-submit --master spark://spark-master:7077 bt15_inverted_index.py file:///home/$USER/data/bt15_docs
  ```

## 3. Kết quả
- **Các từ xuất hiện trong cả 3 tệp:** **`dữ, liệu, lớn, phân, spark`**

| Từ | Danh sách tệp |
|---|---|
| `bằng` | `['doc2.txt']` |
| `chóng` | `['doc3.txt']` |
| `chạy` | `['doc3.txt']` |
| `cụm` | `['doc1.txt', 'doc3.txt']` |
| `dữ` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `giúp` | `['doc3.txt']` |
| `hiệu` | `['doc1.txt']` |
| `liệu` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `lý` | `['doc1.txt', 'doc2.txt']` |
| `lưu` | `['doc2.txt']` |
| `lớn` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `nhanh` | `['doc1.txt', 'doc3.txt']` |
| `phân` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `quả` | `['doc1.txt']` |
| `spark` | `['doc1.txt', 'doc2.txt', 'doc3.txt']` |
| `sql` | `['doc2.txt']` |
| `trên` | `['doc1.txt']` |
| `trữ` | `['doc2.txt']` |
| `tán` | `['doc1.txt', 'doc2.txt']` |
| `tích` | `['doc3.txt']` |
| `ubuntu` | `['doc3.txt']` |
| `và` | `['doc1.txt', 'doc2.txt']` |
| `xử` | `['doc1.txt', 'doc2.txt']` |
| `được` | `['doc2.txt']` |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- `wholeTextFiles` trả về cặp `(đường_dẫn, nội_dung)` phù hợp với các tệp nhỏ; dùng `distinct()` trước `groupByKey()` giúp loại bỏ trùng lặp tên tệp khi một từ xuất hiện nhiều lần trong cùng một văn bản.
