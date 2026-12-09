# Bốn nhóm quy tắc nâng cao

Mã: src/qc_nang_cao.py, bốn wrapper trong src/kiem_cabin.py. Phụ trách: Thành (danh tính), Thắng (MAR/kịch bản và landmark), Đức (OMS). Test: tests/test_nang_cao.py gồm 11 test có ca sai và đối chứng; toàn bộ bộ test hiện tại có 35 test pass. Xem doi_chung_nang_cao.csv cho 8 nhóm trường hợp minh họa. Đây là dữ liệu mẫu kiểm thử, không phải tuyên bố đã kiểm tay lô chấm.

## Quy tắc và giới hạn

- Danh tính: mẫu tên có họ phổ biến phân cách bằng dấu, biển số, tọa độ keyed lat/lon hoặc hướng N/S/E/W. Không cờ GPS tắt, tọa độ ngoài miền, không lặp cờ cơ bản cùng vị trí. Không phải bộ nhận dạng danh tính hoàn chỉnh.
- MAR: chỉ dùng điểm môi visible, không Outside. Ngưỡng MAR 0,60, ít nhất 10 frame liên tiếp, mouth không phải yawn/occluded. Hiệu chỉnh bằng tọa độ CAB-L01: mouth closed trung vị khoảng 0,053, yawn nhỏ nhất khoảng 0,612; không dùng CAB-B01/gold để chọn ngưỡng. Nói hoặc điểm sai vẫn có thể gây cờ, không tự sửa thành yawn. Kịch bản parse event=count theo từng clip, báo cấp clip nếu số bản ghi lệch; kịch bản không thay thế bằng chứng hình ảnh.
- OMS: chỉ suy ghế từ hai hông visible và một vùng ghế duy nhất. Child chiếm ít nhất 80% box của chính mình trong child_seat nhưng khác seat là cờ lệch; ghế không có nhãn trẻ chỉ là cờ mức thấp vì có thể trống hợp lệ. Fastened khi không thấy đủ hai vai là cờ review, không kết luận dây chưa cài.
- Landmark: điểm không Outside ngoài box; tâm skeleton nhảy >10% bề rộng mặt sau bù chuyển động/scale facebox qua frame liền nhau, cùng group và ít nhất hai ID chung. Không coi nhãn đảo L/R (đã có checker cấu trúc) là chuyển động vật lý. Thứ tự y mắt < mũi < môi chỉ mức thấp vì mặt ngửa có thể hợp lệ.

## Kết quả lô luyện

Phiên bản trước: 40 cờ. Sau thêm nâng cao: **50 cờ**, 31 lỗi trúng riêng biệt (26 bắt buộc + 5 cộng điểm), 10 cờ trùng, 9 cờ không được ghép. Phần bắt buộc giữ **precision 86,7%, recall 100% (26/26)**. Phần nâng cao **precision 50%, recall 100% (5/5)** theo đáp án CAB-L01. Không có lỗi trong đáp án luyện bị bỏ lọt, nhưng còn cờ nhầm/không khớp, gồm ca ghế trẻ trống hợp lệ. Không ngoại suy thành độ chính xác của CAB-B01 và không tự ghi đã được +10 điểm; Coach đánh giá bốn nhóm theo rubric.

## CAB-B01

Report mới có **76 cờ = 56 cờ bắt buộc cũ + 20 cờ nâng cao**. Cả 24 kết luận của nhóm trong issue_list.csv được giữ nguyên; 12 OMS mức cao vẫn được phủ đủ. Các cờ nâng cao thêm nằm ở co_nang_cao.csv, đang can_kiem, không được tự coi là lỗi thật. Quyết định Rework của nhóm vẫn dựa trên 24 cờ đã xác nhận.

Chạy lại:

```text
python -m unittest discover -s tests -v
python src/kiem_cabin.py luyen/CAB-L01 --out local/report_luyen_bonus.csv
python src/cham_report.py local/report_luyen_bonus.csv luyen/dap_an_CAB-L01.csv
python src/kiem_cabin.py lo/CAB-B01 --out local/report_tai_tao.csv
```

## Kiểm ngoài cờ bổ sung

Nhóm đã xem và xác nhận hợp lệ 15 mẫu ngoài toàn bộ 76 cờ, gồm 6 ảnh OMS, 3 frame DMS và 6 dòng manifest; phát hiện 0 lỗi trên từng nhóm mẫu. Danh sách, seed và quần thể ở kiem_ngoai_co.csv/chon_mau_ngoai_co.json. Không coi 0 lỗi trên mẫu là recall 100% toàn lô.
