# Bài tập 25. So sánh hai cách triển khai

## 1. Yêu cầu
- Viết báo cáo ngắn (~2 trang) so sánh cụm Docker trên Windows (Buổi 01) và cụm Standalone trên Ubuntu (Buổi 02) theo 6 tiêu chí: công sức cài đặt, chia sẻ dữ liệu, quản lý tài nguyên, thời gian chạy Ví dụ 1 (đo 3 lần), khả năng mở rộng, tình huống phù hợp.

## 2. Cách làm
- Script đo 3 lần Ví dụ 1: [bt25_benchmark_ex1.py](bt25_benchmark_ex1.py).
- Báo cáo chi tiết (~2 trang): [bao_cao_so_sanh.md](bao_cao_so_sanh.md).

## 3. Kết quả
- Bảng đối chiếu 6 tiêu chí đã trình bày đầy đủ trong [bao_cao_so_sanh.md](bao_cao_so_sanh.md).
- Phần thời gian chạy 3 lần Ví dụ 1 sẽ được điền số liệu thật từ `bt25_output.txt` sau khi chạy trên cả 2 môi trường.

## 4. Nhận xét ngắn & Trả lời câu hỏi
- Docker vượt trội về tốc độ thiết lập, tính đồng nhất môi trường và chia sẻ dữ liệu qua volume mount cho học tập/phát triển cá nhân; cụm Standalone trên nhiều máy Ubuntu vượt trội về mở rộng tài nguyên phần cứng thực (scale-out) và mô phỏng chính xác hạ tầng phân tán thực tế.
