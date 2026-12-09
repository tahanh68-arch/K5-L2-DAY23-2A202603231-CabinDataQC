# Báo cáo cá nhân · Day 23 — Thạch Trung Đức

- MSSV: 2A202603141
- Nhóm: 2A202603231, L2

## Phần việc và bằng chứng

Phụ trách: OMS TODO-6/7; toàn bộ 12 cờ OMS mức cao. Phần mã đã được triển khai tại [src/qc_duc.py](../../src/qc_duc.py); kiểm thử riêng tại [tests/test_duc.py](../../tests/test_duc.py). Phạm vi này được đối chiếu theo xác nhận kiểm chung của nhóm, không phải tuyên bố đã kiểm mọi mục trong toàn lô.

Lô luyện sau nâng cao: 50 cờ, precision bắt buộc 86,7%, recall 100%; phần cộng điểm precision 50%, recall 100% trên 5 lỗi luyện; 35 test pass. Không dùng số này thay điểm CAB-B01 hoặc tự ghi đã đạt +10 điểm. Các nhóm nâng cao được hỗ trợ bởi src/qc_nang_cao.py và tests/test_nang_cao.py.

Kiểm chéo phần Đinh Quang Thắng. Các issue được giao: I-001, I-002, I-003, I-004, I-005, I-006, I-007, I-008, I-009, I-010, I-011, I-012 trong [issue_list.csv](../../ket-qua/issue_list.csv). Nhóm đã cùng xem lại và xác nhận các issue là lỗi thật. Các quyết định đã cập nhật thành loi_that, có bằng chứng và việc cần xử lý; nhóm chốt Rework. Chưa sửa dữ liệu đầu vào của bài.

## Điều rút ra

Cờ của máy không tự là lỗi. Ví dụ thiếu mặt nạ dây có thể bắt nguồn từ seat sai hoặc belt bị đoán; EAR thấp có thể do nhãn mắt hoặc điểm mặt. Nhóm đã đối chiếu ảnh/video, bảng và guideline trên mẫu được giao; kế hoạch sửa ghi đúng đối tượng và vị trí trong issue_list.csv. Ô 5 tự đánh giá cần thành viên điền và nộp riêng LMS.

## Mẫu ngoài các cờ

Nhóm đã xác nhận xem đủ 15 mẫu ngoài cờ trong ket-qua/kiem_ngoai_co.csv: 6 ảnh OMS do Đức phụ trách, 3 frame DMS do Thắng phụ trách và 6 dòng hồ sơ do Thành phụ trách, không phát hiện lỗi trong phạm vi mẫu. Không dùng số liệu mẫu làm recall toàn lô; quyết định Rework của 24 issue cũ được giữ nguyên.
