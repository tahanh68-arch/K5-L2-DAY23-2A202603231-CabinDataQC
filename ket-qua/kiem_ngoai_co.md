# Kiểm mẫu ngoài các cờ

Mẫu cố định từ bản checker 76 cờ, seed 23. Tổng 15 đơn vị: 6 ảnh OMS không có bất kỳ cờ OMS, 3 frame DMS ngoài các khoảng cờ (loại clip có cờ cấp clip), 6 dòng hồ sơ không có cờ theo file/người/phiếu (3 real và 3 synth).

Nhóm đã xác nhận xem đủ 15 mẫu, kết luận hop_le cho cả 15 và không phát hiện lỗi trong phạm vi kiểm. Kết quả lưu tại kiem_ngoai_co.csv. DMS kiểm cấp frame, không gọi cả clip là sạch. Không dùng 0 lỗi trên mẫu này thành recall 100% toàn lô.

## N-001 — oms: 1 toan_anh

Người phụ trách: Thạch Trung Đức.

![N-001](ngoai-co/N-001_oms.png)

## N-002 — oms: 4 toan_anh

Người phụ trách: Thạch Trung Đức.

![N-002](ngoai-co/N-002_oms.png)

## N-003 — oms: 14 toan_anh

Người phụ trách: Thạch Trung Đức.

![N-003](ngoai-co/N-003_oms.png)

## N-004 — oms: 24 toan_anh

Người phụ trách: Thạch Trung Đức.

![N-004](ngoai-co/N-004_oms.png)

## N-005 — oms: 32 toan_anh

Người phụ trách: Thạch Trung Đức.

![N-005](ngoai-co/N-005_oms.png)

## N-006 — oms: 40 toan_anh

Người phụ trách: Thạch Trung Đức.

![N-006](ngoai-co/N-006_oms.png)

## N-007 — dms: cab_1004 66

Người phụ trách: Đinh Quang Thắng.

![N-007](ngoai-co/N-007_dms.png)

## N-008 — dms: cab_1005 98

Người phụ trách: Đinh Quang Thắng.

![N-008](ngoai-co/N-008_dms.png)

## N-009 — dms: cab_1006 196

Người phụ trách: Đinh Quang Thắng.

![N-009](ngoai-co/N-009_dms.png)

## N-010 — hoso: cab_1008.mp4 file+ghi_chu+consent_id+split

Người phụ trách: Đinh Tuấn Thành.

lo/CAB-B01/hoso/manifest.csv: file=cab_1008.mp4; person_id=P041; source=real; consent_id=C041; liên kết nguoi_tham_gia.csv/phieu_dong_y.csv/chia_tap.csv

## N-011 — hoso: cab_2127.mp4 file+ghi_chu+consent_id+split

Người phụ trách: Đinh Tuấn Thành.

lo/CAB-B01/hoso/manifest.csv: file=cab_2127.mp4; person_id=P007; source=real; consent_id=C007; liên kết nguoi_tham_gia.csv/phieu_dong_y.csv/chia_tap.csv

## N-012 — hoso: cab_2254.mp4 file+ghi_chu+consent_id+split

Người phụ trách: Đinh Tuấn Thành.

lo/CAB-B01/hoso/manifest.csv: file=cab_2254.mp4; person_id=P044; source=real; consent_id=C044; liên kết nguoi_tham_gia.csv/phieu_dong_y.csv/chia_tap.csv

## N-013 — hoso: syn_0005.png file+ghi_chu+consent_id+split

Người phụ trách: Đinh Tuấn Thành.

lo/CAB-B01/hoso/manifest.csv: file=syn_0005.png; person_id=SYN-0005; source=synth; consent_id=(trống); liên kết nguoi_tham_gia.csv/phieu_dong_y.csv/chia_tap.csv

## N-014 — hoso: syn_0033.png file+ghi_chu+consent_id+split

Người phụ trách: Đinh Tuấn Thành.

lo/CAB-B01/hoso/manifest.csv: file=syn_0033.png; person_id=SYN-0033; source=synth; consent_id=(trống); liên kết nguoi_tham_gia.csv/phieu_dong_y.csv/chia_tap.csv

## N-015 — hoso: syn_0043.png file+ghi_chu+consent_id+split

Người phụ trách: Đinh Tuấn Thành.

lo/CAB-B01/hoso/manifest.csv: file=syn_0043.png; person_id=SYN-0043; source=synth; consent_id=(trống); liên kết nguoi_tham_gia.csv/phieu_dong_y.csv/chia_tap.csv


## Số liệu kiểm tay đã được nhóm xác nhận

| Đơn vị | Số mẫu đã kiểm | Số mẫu phát hiện lỗi |
|---|---:|---:|
| Ảnh OMS | 6 | 0 |
| Frame DMS | 3 | 0 |
| Dòng manifest | 6 | 0 |

Tổng 15 đơn vị kiểm, không phát hiện lỗi trên mẫu. Đây không phải phép đo recall hoặc chứng nhận toàn bộ CAB-B01 sạch; mẫu DMS chỉ áp dụng từng frame được nêu, không áp dụng cả clip.
