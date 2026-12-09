# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động CAB-B01

Nhóm: 2A202603231 · L2 · Người phụ trách tổng hợp: Đinh Tuấn Thành · Ngày: 09/12/2026.
Thạch Trung Đức phụ trách OMS; Đinh Quang Thắng phụ trách DMS. Guideline: src/cabin_chuan.py, TODO trong src/kiem_cabin.py và docs/ma-quy-tac.md.

## 1. Máy quét gì

| Phần | Số mục đầu vào | Số cờ | Mức cao |
|---|---|---:|---:|
| hoso | 354 dòng manifest; 56 phiếu; 110 người; 15 ô ma trận | 27 | 24 |
| dms | 8 clip; 2.880 frame; 11 sự kiện; 143.695 dòng điểm mặt | 17 | 15 |
| oms | 40 ảnh; 264 annotation COCO; 1.632 dòng pose | 12 | 12 |

Đã hoàn thành TODO-1…7 trong ba mô-đun theo [TEAM.md](../../TEAM.md). Giữ nguyên toàn bộ dữ liệu đầu vào. Bỏ checker thiếu phiếu cơ bản; kiểm nguồn real/synth, phiếu đủ 6 mục, chia tập, ma trận; sự kiện–frame hai chiều, EAR theo clip; cấu trúc landmark; mặt nạ dây và pose.

Lô luyện CAB-L01: trước 30 cờ, precision 26,7%, recall 30,8%; sau 40 cờ, 26 lỗi bắt buộc trúng riêng biệt/26, 10 cờ trùng, 4 cờ không khớp đáp án. Precision bắt buộc **86,7%**, recall **100%**, mức **40/40 phần script trên lô luyện**. Chưa có gold CAB-B01; không công bố precision/recall hoặc điểm của lô chấm. Chưa triển khai 4 nhóm quy tắc cộng điểm. 24 test thành công, gồm thử AI 5 sai/5 đúng.

Chạy lại:

```text
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/kiem_cabin.py luyen/CAB-L01 --out local/report_luyen.csv
python src/cham_report.py local/report_luyen.csv luyen/dap_an_CAB-L01.csv
python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
```

## 2. Người xem gì

Nhóm đã cùng xem lại và xác nhận **24/24 cờ là lỗi thật**: toàn bộ **12 OMS mức cao**, 6 DMS và 6 hồ sơ, theo [issue_list.csv](../../ket-qua/issue_list.csv). Đức phụ trách I-001–I-012; Thắng phụ trách I-013–I-018; Thành phụ trách I-019–I-024. Kiểm chéo: Thắng kiểm Thành → Thành kiểm Đức → Đức kiểm Thắng. Các dòng có vị trí, bằng chứng, điều khoản và kế hoạch xử lý cụ thể.

Có 18 ảnh có vẽ nhãn cho DMS/OMS trong ket-qua/issue/; với hồ sơ dùng tên bảng, khóa dòng và cột. Nhóm xác nhận đã kiểm bằng chứng, không suy xác nhận chỉ từ việc tạo ảnh hoặc script phát cờ. Kết quả trên mẫu đã kiểm: **24 cờ lỗi thật, 0 cờ hợp lệ**, tỷ lệ xác nhận lỗi trong mẫu 24/24 = **100%**. Mẫu được chọn có chủ đích, không dùng số này làm precision/recall của toàn bộ CAB-B01. 32 cờ còn lại chưa có xác nhận kiểm tay trong hồ sơ này.

Một lỗi gốc có thể sinh nhiều cờ: I-017 và I-018 cùng liên quan sự kiện yawn của cab_1001. Vì vậy 24 cờ đã xác nhận không được diễn giải là 24 lỗi gốc độc lập. Chưa có thống kê mẫu ngoài cờ; không ước lượng tỷ lệ lỗi lọt hoặc tuyên bố đã kiểm toàn bộ lô.

## 3. Rủi ro đã biết

- Không phát hiện chắc chắn box lỏng, đối tượng thiếu hẳn hoặc phiếu ngoài đời không đúng chỉ bằng metadata.
- EAR bỏ qua điểm occluded/outside, thiếu tọa độ hoặc không đo được; không có baseline mắt mở sẽ không đánh giá clip đó.
- Lô luyện còn 4 cờ không khớp đáp án. Một số cờ thiếu mặt nạ là hậu quả của seat/belt sai; sự kiện đảo đầu/cuối có thể kéo theo cờ thiếu sự kiện. Không xóa các cờ chỉ để tăng điểm; người kiểm chọn đúng vị trí cần sửa.
- Pose loader starter lưu theo person_ann_id/point nên điểm trùng có thể bị ghi đè; TODO-7 hiện không kiểm điểm pose trùng hoặc đầy đủ 17 ID ngoài các yêu cầu nêu trong đề.
- Chưa triển khai quy tắc cộng điểm: MAR/kịch bản, OMS theo hông, vị trí landmark và danh tính nâng cao.

## 4. Quyết định lô: Rework

**Nhóm chốt Rework — sửa lô trước bàn giao.** Căn cứ 24 cờ lỗi thật được nhóm xác nhận: OMS có lỗi seat/age/belt, mặt nạ và pose (I-001–I-012); DMS có lỗi sự kiện và landmark (I-013–I-018); hồ sơ có tên nhận dạng, phiếu đã rút/sai người, chia tập và thiếu độ phủ (I-019–I-024). Không bàn giao lô như một bản đã đạt Release.

Ưu tiên cách ly các dữ liệu liên quan phiếu đã rút C021/P021 và sai liên kết người (I-020/I-024); xử lý tên nhận dạng và rò rỉ train/test (I-019/I-021/I-022). Đức xử lý kế hoạch sửa OMS, Thắng xử lý DMS, Thành xử lý hồ sơ và tổng hợp. Chi tiết từng việc nằm trong cột viec_can_lam của issue_list.csv. Cờ thiếu mặt nạ có thể cần sửa seat/belt trước, không mặc định luôn phải vẽ thêm dây.

Sau khi sửa **bản dữ liệu làm việc riêng**, cần chạy lại QC và kiểm lại cùng mẫu, bổ sung hồ sơ/thu thập còn thiếu trước khi xét bàn giao. **Giữ nguyên đầu vào lo/ và luyen/ trong repo theo SUBMISSION.md**; báo cáo này ghi kết quả QC và kế hoạch Rework, không khẳng định 24 lỗi đã được sửa xong.

Phần kiểm cờ đã đủ yêu cầu tối thiểu 20 và toàn bộ OMS mức cao. Phiếu Ô 5 của từng thành viên giữ trong local/ và nộp riêng qua LMS, không đưa lên Git. Bản nộp được tích hợp từ phần của ba thành viên lên nhánh main.
