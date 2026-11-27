# Bài tập 18. Từ phổ biến trong văn bản tiếng Việt

## 1. Yêu cầu
- Trong Jupyter Notebook nối vào cụm, chọn tệp văn bản tiếng Việt tối thiểu 1.000 từ. Đếm số dòng, tổng số từ và 10 từ xuất hiện nhiều nhất; áp dụng danh sách từ dừng (*stop word*) và nhận xét trước/sau khi lọc.

## 2. Cách làm
- Notebook: [bt18_vietnamese_wordcount.ipynb](bt18_vietnamese_wordcount.ipynb) (nối tới `spark://spark-master:7077`).
- Văn bản (28 dòng, **1199 từ**): [vi_text.txt](vi_text.txt).
- Danh sách 50 từ dừng tiếng Việt: [stopwords_vi.txt](stopwords_vi.txt).

## 3. Kết quả
- Số dòng: `28` | Tổng số từ: `1199`

| Hạng | Trước khi lọc | Sau khi lọc từ dừng |
|---:|---|---|
| 1 | `và` (24) | `liệu` (23) |
| 2 | `liệu` (23) | `dữ` (21) |
| 3 | `dữ` (21) | `hệ` (13) |
| 4 | `các` (15) | `thống` (13) |
| 5 | `hệ` (13) | `phân` (12) |
| 6 | `thống` (13) | `lý` (11) |
| 7 | `trên` (13) | `thực` (11) |
| 8 | `phân` (12) | `bộ` (10) |
| 9 | `trong` (11) | `máy` (10) |
| 10 | `lý` (11) | `cụm` (9) |

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Trước khi lọc, các từ hư/từ nối (`và`, `các`, `trên`, `trong`) chiếm thứ hạng cao; sau khi lọc 50 stop word, Top 10 làm nổi bật đúng các từ khóa chuyên môn của văn bản (`liệu`, `dữ`, `hệ`, `thống`, `phân`, `lý`, `cụm`...).
