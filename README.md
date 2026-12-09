# Luyện thi Trạng Nguyên Tiếng Việt – Lớp 2

Web luyện thi kiểu Azota: làm bài → nộp → chấm điểm → xem đáp án và lời giải từng câu.

- **Thi Hương** (kì thi chính): 5 đề (chủ yếu khó), mỗi đề 30 câu bám sát cấu trúc đề gốc "Ôn luyện vòng thi Hương – Bài tổng hợp" (cùng dạng, cùng thứ tự câu), nội dung tự soạn.
- **Luyện đề**: Chuyên đề Chính tả (tập trung âm đầu tr/ch, s/x, d/gi/r, l/n, c/k, g/gh, ng/ngh), Sắp xếp trật tự, Từ và câu, Tự nhiên – Xã hội & Văn hóa, mỗi chủ đề 5 đề (Bộ đề 3, đề khác bộ 1 và bộ 2).
- Mỗi đề có 30 câu, làm trong 30 phút, mỗi câu 10 điểm. Đề 1–4 khó, đề 5 trung bình.

## Mở web
Bấm đúp vào `Mo web Trang Nguyen.command`, hoặc chạy:

    python3 -m http.server 8770

rồi mở http://localhost:8770 (mở thẳng file index.html cũng được).

## Sửa / thêm câu hỏi
1. Sửa nội dung trong `tools/banks.py`. Cách sinh từng dạng câu nằm trong `tools/gen.py`.
2. Chạy `python3 tools/gen.py` để tạo lại `data/exams.js`.
3. Tăng số `?v=` của `exams.js` trong `index.html` để trình duyệt tải bản mới.

Bài đang làm và điểm cao nhất được lưu trong trình duyệt (localStorage).
