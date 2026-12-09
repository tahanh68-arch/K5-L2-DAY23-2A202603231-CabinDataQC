"""Phần DMS — người phụ trách: Đinh Quang Thắng, 2A202603152."""
from collections import Counter, defaultdict
import statistics
from cabin_chuan import GIA_TRI, SU_KIEN, SO_FRAME_TOI_THIEU, SKELETON, EAR_DIEM, ear_mat


def doan_lien_tiep(values):
    out = []
    for f in sorted(set(values)):
        if out and f == out[-1][1] + 1:
            out[-1][1] = f
        else:
            out.append([f, f])
    return out


def kiem_su_kien(L, emit):
    fields = {'eyes_closed': ('eye', 'closed'), 'yawn': ('mouth', 'yawn'), 'phone': ('gaze', 'phone')}
    for clip, frames in L['frames'].items():
        events = L['events'].get(clip, [])
        for field, allowed in GIA_TRI.items():
            bad = [int(r['frame']) for r in frames if r.get(field) not in allowed]
            for a, b in doan_lien_tiep(bad):
                emit('dms', clip, f'{a}-{b}', 'gia_tri_khong_hop_le', 'cao', 'DMS', f'Nhãn {field} ngoài tập giá trị')
        valid = []
        for e in events:
            a, b, kind = int(e['start']), int(e['end']), e['event']
            if kind not in SU_KIEN:
                emit('dms', clip, f'{min(a,b)}-{max(a,b)}', 'gia_tri_khong_hop_le', 'cao', 'DMS', f'Loại sự kiện không hợp lệ: {kind}')
                continue
            if b < a:
                continue  # checker khoảng sự kiện cơ bản đã báo
            valid.append((a, b, kind))
            window = [r for r in frames if a <= int(r['frame']) <= b]
            field, label = fields[kind]
            mismatch = (any(r.get('eye') == 'open' for r in window) if kind == 'eyes_closed'
                        else sum(r.get(field) == label for r in window) * 2 < b-a+1)
            if mismatch:
                emit('dms', clip, f'{a}-{b}', 'su_kien_vs_frame', 'cao', 'DMS', f'{kind} không khớp nhãn frame; dòng {e["row"]}')
        for kind, (field, value) in fields.items():
            for a, b in doan_lien_tiep(int(r['frame']) for r in frames if r.get(field) == value):
                if b-a+1 < SO_FRAME_TOI_THIEU[kind]:
                    continue
                covered = any(k == kind and max(0, min(b,t)-max(a,s)+1)*2 >= b-a+1 for s,t,k in valid)
                if not covered:
                    emit('dms', clip, f'{a}-{b}', 'frame_thieu_su_kien', 'cao', 'DMS', f'Đoạn {field}={value} chưa được sự kiện cùng loại phủ ít nhất một nửa')
        for i, (a,b,k) in enumerate(sorted(valid)):
            for s,t,other in sorted(valid)[i+1:]:
                if s > b:
                    break
                if other == k:
                    emit('dms', clip, f'{max(a,s)}-{min(b,t)}', 'chong_lan', 'cao', 'DMS', f'Hai sự kiện {k} chồng nhau')


def kiem_ear(L, emit):
    for clip, frames in L['frames'].items():
        flagged = set()
        for eye in EAR_DIEM:
            needed = set(EAR_DIEM[eye]['khoe']) | {p for pair in EAR_DIEM[eye]['cap'] for p in pair}
            values = {}
            for r in frames:
                f = int(r['frame'])
                pts = {int(p['point_id']): (float(p['x']),float(p['y'])) for p in L['diem'].get((clip,f), [])
                       if p['x'] != '' and p['y'] != '' and p['outside'] == '0' and p['occluded'] == '0'}
                if needed <= pts.keys():
                    v = ear_mat(pts, eye)
                    if v is not None and v > 0:
                        values[f] = v
            opened = [values[int(r['frame'])] for r in frames if r.get('eye') == 'open' and int(r['frame']) in values]
            if not opened:
                continue
            threshold = .45 * statistics.median(opened)
            low = [int(r['frame']) for r in frames if r.get('eye') == 'open' and int(r['frame']) in values and values[int(r['frame'])] < threshold]
            for a,b in doan_lien_tiep(low):
                if b-a+1 >= 5:
                    flagged.update(range(a,b+1))
        for a,b in doan_lien_tiep(flagged):
            emit('dms', clip, f'{a}-{b}', 'ear_vs_nhan', 'tb', 'DMS × Bài 3', 'eye=open nhưng EAR <45% trung vị lúc mở của cùng clip, ít nhất 5 frame; cần mở video phân biệt nhãn sai/điểm sai')


def kiem_diem_mat(L, emit):
    findings = defaultdict(set)
    keys = set(L['diem']) | {(clip,int(r['frame'])) for clip,rows in L['frames'].items() for r in rows}
    for clip, frame in sorted(keys):
        groups = defaultdict(list)
        for p in L['diem'].get((clip,frame), []):
            groups[p['group']].append(p)
        if not groups:
            findings[(clip,'thieu_skeleton')].add(frame)
        for group, pts in groups.items():
            ids = Counter(int(p['point_id']) for p in pts)
            if any(n > 1 for n in ids.values()):
                findings[(clip,'trung_point_id')].add(frame)
            if any(not any(p['skeleton'] == sk for p in pts) for sk in SKELETON):
                findings[(clip,'thieu_skeleton')].add(frame)
            if any(p['occluded'] == p['outside'] == '1' for p in pts):
                findings[(clip,'occ_va_out')].add(frame)
            for left,right in [('mattrai','matphai'),('longmaytrai','longmayphai')]:
                xs = [[float(p['x']) for p in pts if p['skeleton'] == sk and p['outside'] == '0' and p['x'] != ''] for sk in [left,right]]
                if all(xs) and statistics.mean(xs[0]) >= statistics.mean(xs[1]):
                    findings[(clip,'dao_trai_phai')].add(frame)
    for (clip,rule), frames in sorted(findings.items()):
        for a,b in doan_lien_tiep(frames):
            emit('dms', clip, f'{a}-{b}', rule, 'cao', 'Bài 3', f'{rule}: kiểm group, skeleton và Point ID theo ảnh')
