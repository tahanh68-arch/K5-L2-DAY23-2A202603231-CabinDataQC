# Nhóm Day 23 · Cabin Data QC

- Tên nhóm: 2A202603231
- Level/lớp: L2
- URL fork public: https://github.com/tahanh68-arch/K5-L2-DAY23-2A202603231-CabinDataQC
- Thành viên Day 23: Đinh Tuấn Thành, Thạch Trung Đức, Đinh Quang Thắng.
- Mã và test đã triển khai theo người phụ trách dưới đây; nhóm xác nhận đã cùng xem lại 24 cờ, chốt 24 lỗi thật và quyết định Rework.

| MSSV | Họ và tên | Phần việc | Người kiểm chéo |
| --- | --- | --- | --- |
| 2A202603231 | Đinh Tuấn Thành | Hồ sơ TODO-1/2: phiếu đồng ý, chia tập, ma trận phủ; setup, tích hợp script, tổng hợp Ô 4 và soát bài nộp | Đinh Quang Thắng |
| 2A202603141 | Thạch Trung Đức | OMS TODO-6/7: mặt nạ dây, pose và scope; đối chiếu toàn bộ cờ OMS mức cao, ghi issue và bằng chứng | Đinh Tuấn Thành |
| 2A202603152 | Đinh Quang Thắng | DMS TODO-3/4/5: sự kiện–frame, EAR theo clip, cấu trúc 50 điểm mặt; đối chiếu cờ DMS, ghi issue và bằng chứng | Thạch Trung Đức |

## Tài khoản GitHub

- Thành: `tahanh68-arch`.
- Đức: `ThachDuc123`.
- Thắng: `quangthang311`.

## Kiểm chéo và bàn giao

Thắng kiểm Thành → Thành kiểm Đức → Đức kiểm Thắng. Mỗi người có báo cáo cá nhân trong `report/team/`; chỉ ghi hoạt động đã thực hiện và có bằng chứng. Khi có report, nhóm kiểm ít nhất 20 cờ, gồm toàn bộ cờ OMS mức cao và mẫu DMS/hồ sơ. Giữ nguyên dữ liệu đầu vào CAB-L01/CAB-B01.

| Việc | Người phụ trách | Bằng chứng |
| --- | --- | --- |
| Setup và tích hợp script | Thành; Đức và Thắng bàn giao phần được phân công | src/qc_thanh.py, qc_thang.py, qc_duc.py; tests/test_thanh.py, test_thang.py, test_duc.py; 35 test pass |
| Đối chiếu cờ DMS, OMS và hồ sơ | Thắng: DMS; Đức: OMS; Thành: hồ sơ | ket-qua/report_CAB-B01.csv: 76 cờ; issue_list.csv: 24 cờ đã xác nhận lỗi thật, có bằng chứng và việc cần xử lý |
| Tổng hợp Ô 4 và quyết định lô | Thành tổng hợp; Đức và Thắng cung cấp kết quả kiểm | report/team/group_report.md: Ô 4 đã có số liệu máy, quyết định Rework theo xác nhận của nhóm |
| Soát fork và hồ sơ nộp | Thành chủ trì; cả nhóm kiểm chéo | Đã kiểm 24 cờ, đủ 12 OMS cao; tích hợp các phần lên main; mỗi người nộp Ô 5 riêng |

`ket-qua/prompt_ai.md` là sản phẩm bắt buộc của Day 23. Ô 5 tự chấm của từng thành viên giữ trong `local/`, nộp riêng qua LMS, không đưa lên Git.

## Tệp phần việc

| Người | Mã nguồn | Kiểm thử | Báo cáo cá nhân |
|---|---|---|---|
| Thành | src/qc_thanh.py; tích hợp src/kiem_cabin.py | tests/test_thanh.py | report/team/2A202603231_DinhTuanThanh.md |
| Đức | src/qc_duc.py | tests/test_duc.py | report/team/2A202603141_ThachTrungDuc.md |
| Thắng | src/qc_thang.py | tests/test_thang.py | report/team/2A202603152_DinhQuangThang.md |

Report chung do đúng script hiện tại sinh ra. Không sửa dữ liệu đầu vào hoặc report thủ công để khớp đáp án. Tên trong bảng là trách nhiệm phần việc; mỗi người tự dùng tài khoản Git của mình khi commit, không đặt author của thành viên khác.

## Bổ sung quy tắc nâng cao và mẫu ngoài cờ

Thành: danh tính; Thắng: MAR/kịch bản và vị trí landmark; Đức: OMS nâng cao. Mã chung src/qc_nang_cao.py, tests/test_nang_cao.py. Đã có 35 test pass và 20 cờ nâng cao bổ sung; 15 mẫu ngoài cờ được nhóm xác nhận hợp lệ, không phát hiện lỗi trên mẫu. Xem ket-qua/quy_tac_nang_cao.md và ket-qua/kiem_ngoai_co.csv.
