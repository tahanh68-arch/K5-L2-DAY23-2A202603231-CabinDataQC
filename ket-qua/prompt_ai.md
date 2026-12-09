# Quy tắc AI — kiểm phiếu đồng ý (phần Thành)

## Đặc tả prompt 4 phần để tái tạo quy tắc

1. **Dữ liệu vào:** manifest gồm file, source, person_id, consent_id; bảng phiếu ánh xạ consent_id sang person_id, 6 cột tick, nguoi_tick, trang_thai. Chỉ metadata giả danh hóa, không cung cấp ảnh/video.
2. **Guideline:** chỉ source=real cần phiếu. Phiếu tồn tại, đúng người, đủ muc_dich/du_lieu/thoi_han/rut_lai/lien_he/don_vi=1, nguoi_tick=nguoi_tham_gia, trang_thai=hieu_luc. Nguồn synth/synthetic không bị cờ thiếu phiếu.
3. **Đầu ra:** hàm ly_do_phieu trả None nếu hợp lệ, hoặc thieu_phieu/phieu_khong_ton_tai/phieu_sai_nguoi/phieu_khong_hop_le. Wrapper phát cờ hoso, doi_tuong=file, vi_tri=consent_id, đúng 7 cột report.
4. **Ràng buộc:** hàm predicate dưới 15 dòng, chỉ Python chuẩn, không đọc ảnh/video hoặc đáp án; thử 5 sai và 5 đúng. Đây là đặc tả tái sử dụng cho phần hỗ trợ AI; không phải bản chép nguyên văn mọi trao đổi của nhóm.

## Mã được kiểm thử

```python
def ly_do_phieu(row, phieu):
    """Quy tắc AI thử 5 ca sai/5 ca đúng; synthetic không cần phiếu."""
    if row.get('source') != 'real': return None
    cid = row.get('consent_id', '').strip()
    if not cid: return 'thieu_phieu'
    p = phieu.get(cid)
    if p is None: return 'phieu_khong_ton_tai'
    if p.get('person_id') != row.get('person_id'): return 'phieu_sai_nguoi'
    valid = all(p.get(k) == '1' for k in CAC_MUC)
    valid = valid and p.get('nguoi_tick') == 'nguoi_tham_gia' and p.get('trang_thai') == 'hieu_luc'
    return None if valid else 'phieu_khong_hop_le'
```

CAC_MUC gồm đúng 6 cột tick đã liệt kê. Mã tích hợp ở src/qc_thanh.py; fixture ở tests/test_thanh.py::ai_cases.

## Thử trước khi tin

| Ca | Kỳ vọng | Thực tế |
|---|---|---|
| sai_thieu | thieu_phieu | thieu_phieu |
| sai_khong_ton_tai | phieu_khong_ton_tai | phieu_khong_ton_tai |
| sai_nguoi | phieu_sai_nguoi | phieu_sai_nguoi |
| sai_da_rut | phieu_khong_hop_le | phieu_khong_hop_le |
| sai_thieu_tick | phieu_khong_hop_le | phieu_khong_hop_le |
| dung_real | không cờ | không cờ |
| dung_synth | không cờ | không cờ |
| dung_synthetic | không cờ | không cờ |
| dung_nguoi_khac | không cờ | không cờ |
| dung_phieu_khac | không cờ | không cờ |

Kết quả: 5 ca sai sinh đúng 5 cờ; 5 ca đúng sinh 0 cờ. Chạy lại bằng `python -m unittest discover -s tests -p test_thanh.py -v`.

## Sửa và giới hạn

Đã bỏ lời gọi checker thiếu phiếu cơ bản để synthetic không bị báo sai. Khi tích hợp phát hiện bộ lab dùng source=synth; bổ sung nhận dạng synth ở kiểm chia tập. Quy tắc tên được sửa để bắt chuỗi tên đứng trước hậu tố _dms. Không suy phiếu đã được người thật ký chỉ từ metadata; cờ vẫn cần đối chiếu bảng/hồ sơ và quyết định của người xử lý.
