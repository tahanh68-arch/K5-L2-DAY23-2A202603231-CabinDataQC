# Báo cáo cá nhân · Day 23 — Đinh Tuấn Thành

- MSSV: 2A202603231
- Nhóm: 2A202603231, L2

## Phần việc và bằng chứng

Phụ trách: Hồ sơ TODO-1/2; tích hợp script, report, prompt AI và Ô 4. Phần mã đã được triển khai tại [src/qc_thanh.py](../../src/qc_thanh.py); kiểm thử riêng tại [tests/test_thanh.py](../../tests/test_thanh.py). Phạm vi này được đối chiếu theo xác nhận kiểm chung của nhóm, không phải tuyên bố đã kiểm mọi mục trong toàn lô.

Lô luyện sau tích hợp: 40 cờ, precision bắt buộc 86,7%, recall 100%; 24 test pass. Không dùng kết quả này thay cho điểm CAB-B01 không có đáp án. Chưa làm phần cộng điểm.

Kiểm chéo phần Thạch Trung Đức. Các issue được giao: I-019, I-020, I-021, I-022, I-023, I-024 trong [issue_list.csv](../../ket-qua/issue_list.csv). Nhóm đã cùng xem lại và xác nhận các issue là lỗi thật. Các quyết định đã cập nhật thành loi_that, có bằng chứng và việc cần xử lý; nhóm chốt Rework. Chưa sửa dữ liệu đầu vào của bài.

## Điều rút ra

Cờ của máy không tự là lỗi. Ví dụ thiếu mặt nạ dây có thể bắt nguồn từ seat sai hoặc belt bị đoán; EAR thấp có thể do nhãn mắt hoặc điểm mặt. Nhóm đã đối chiếu ảnh/video, bảng và guideline trên mẫu được giao; kế hoạch sửa ghi đúng đối tượng và vị trí trong issue_list.csv. Ô 5 tự đánh giá cần thành viên điền và nộp riêng LMS.
