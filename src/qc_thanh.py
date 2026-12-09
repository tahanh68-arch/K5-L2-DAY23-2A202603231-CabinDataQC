"""Phần hồ sơ — người phụ trách: Đinh Tuấn Thành, 2A202603231.

Chỉ đọc các bảng metadata; cờ là câu hỏi QC, không tự sửa dữ liệu.
"""
from collections import Counter, defaultdict
import re

CAC_MUC = ('muc_dich', 'du_lieu', 'thoi_han', 'rut_lai', 'lien_he', 'don_vi')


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


def kiem_danh_tinh(L, emit):
    name = re.compile(r'(?<![A-Za-z])[A-Z][a-z]+_[A-Z][a-z]+(?:_[A-Z][a-z]+)*(?![A-Za-z])')
    coords = re.compile(r'(?<![\d.])([+-]?\d{1,2}\.\d{3,})\s*[,;]\s*([+-]?\d{1,3}\.\d{3,})(?![\d.])')
    for r in L['manifest']:
        for column in ('file', 'ghi_chu'):
            value = r.get(column, '')
            if name.search(value):
                emit('hoso', r['file'], column, 'danh_tinh_ten', 'cao', 'Ô 2', 'Tên có thể nhận dạng; cần kiểm và giả danh hóa')
            if any(-90 <= float(m[1]) <= 90 and -180 <= float(m[2]) <= 180 for m in coords.finditer(value)):
                emit('hoso', r['file'], column, 'danh_tinh_gps', 'cao', 'Ô 2', 'Có cặp tọa độ; kiểm metadata vị trí')


def kiem_phieu(L, emit):
    for r in L['manifest']:
        reason = ly_do_phieu(r, L['phieu'])
        if reason:
            emit('hoso', r['file'], 'consent_id', reason, 'cao', 'Ô 2',
                 f"Phiếu {r.get('consent_id') or '(trống)'} của {r.get('person_id')}: cần kiểm liên kết, 6 mục tick, người tick và trạng thái")


def kiem_chia_tap_ma_tran(L, emit):
    splits = defaultdict(set)
    coverage = Counter()
    for r in L['manifest']:
        split = L['chia_tap'].get(r['file'])
        if r.get('source') in {'synth', 'synthetic'} and split == 'test':
            emit('hoso', r['file'], 'split', 'synth_trong_test', 'cao', 'Ô 3', 'Synthetic nằm ở test; cần kiểm lại chia tập')
        pid = r.get('person_id')
        if pid and r.get('source') == 'real' and split:
            splits[pid].add(split)
        if r.get('source') == 'real' and r['file'].lower().endswith('.mp4'):
            person = L['nguoi'].get(pid, {})
            coverage[(person.get('phu_kien'), r.get('light'))] += 1
    for pid, ss in sorted(splits.items()):
        if {'train', 'test'} <= ss:
            emit('hoso', pid, 'split', 'ro_ri_nguoi', 'cao', 'Ô 3', 'Cùng người có dữ liệu ở train và test')
    goal = L['muc_tieu']['muc_tieu_moi_o']
    for accessory in L['muc_tieu']['hang']:
        for light in L['muc_tieu']['cot']:
            count = coverage[(accessory, light)]
            if count < goal:
                emit('hoso', 'ma_tran', f'{accessory}|{light}', 'o_thieu', 'tb', 'Ô 1',
                     f'{count} clip thật < mục tiêu {goal}; thiếu {goal-count}')
