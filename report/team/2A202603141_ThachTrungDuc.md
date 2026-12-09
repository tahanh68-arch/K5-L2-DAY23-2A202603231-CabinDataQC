# Báo cáo cá nhân · Day 23 — Thạch Trung Đức

- MSSV: 2A202603141
- Nhóm: 2A202603231, L2

## Phần việc và bằng chứng

Phụ trách: OMS TODO-6/7; toàn bộ 12 cờ OMS mức cao. Phần mã đã được triển khai tại [src/qc_duc.py](../../src/qc_duc.py); kiểm thử riêng tại [tests/test_duc.py](../../tests/test_duc.py). Phạm vi này được đối chiếu theo xác nhận kiểm chung của nhóm, không phải tuyên bố đã kiểm mọi mục trong toàn lô.

Lô luyện sau tích hợp: 40 cờ, precision bắt buộc 86,7%, recall 100%; 24 test pass. Không dùng kết quả này thay cho điểm CAB-B01 không có đáp án. Chưa làm phần cộng điểm.

Kiểm chéo phần Đinh Quang Thắng. Các issue được giao: I-001, I-002, I-003, I-004, I-005, I-006, I-007, I-008, I-009, I-010, I-011, I-012 trong [issue_list.csv](../../ket-qua/issue_list.csv). Nhóm đã cùng xem lại và xác nhận các issue là lỗi thật. Các quyết định đã cập nhật thành loi_that, có bằng chứng và việc cần xử lý; nhóm chốt Rework. Chưa sửa dữ liệu đầu vào của bài.

## Điều rút ra

Cờ của máy không tự là lỗi. Ví dụ thiếu mặt nạ dây có thể bắt nguồn từ seat sai hoặc belt bị đoán; EAR thấp có thể do nhãn mắt hoặc điểm mặt. Nhóm đã đối chiếu ảnh/video, bảng và guideline trên mẫu được giao; kế hoạch sửa ghi đúng đối tượng và vị trí trong issue_list.csv. Ô 5 tự đánh giá cần thành viên điền và nộp riêng LMS.
