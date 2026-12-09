"""Quy tắc cộng điểm Day23: Thành (hồ sơ), Thắng (DMS), Đức (OMS).

Chỉ đọc metadata/toạ độ. Mỗi cờ là câu hỏi, không tự sửa dữ liệu.
Ngưỡng công khai, không đọc đáp án hoặc dùng ID đặc biệt của lô chấm.
"""
from collections import Counter, defaultdict
from pathlib import Path
import math
import re
import statistics
import unicodedata
from cabin_chuan import SKELETON, mar
from qc_thang import doan_lien_tiep
from qc_duc import co_toa_do, visible
from qc_thanh import kiem_danh_tinh

# Calibrated once on CAB-L01 coordinates, not on CAB-B01/gold:
# closed median ~0.053; yawn range starts at ~0.612. Review talk/points too.
MAR_CAO = 0.60
MAR_MIN_FRAMES = 10
NHAY_THEO_RONG_MAT = 0.10
TI_LE_NAM_TRONG_GHE = 0.80


def bo_dau(value):
    return ''.join(c for c in unicodedata.normalize('NFD', value) if unicodedata.category(c) != 'Mn').replace('đ','d').replace('Đ','D')


def danh_tinh_nang_cao(L, emit):
    existing = set()
    kiem_danh_tinh(L, lambda part,obj,pos,rule,*args: existing.add((obj,pos,rule)))
    surnames = 'nguyen|tran|le|pham|hoang|huynh|phan|vu|vo|dang|bui|do|ho|ngo|duong|ly|dinh|thach'
    names = re.compile(r'(?<![a-z])(?:'+surnames+r')[._-][a-z]{2,}[._-][a-z]{2,}(?![a-z])')
    plates = re.compile(r'(?<![A-Z0-9])\d{2}[A-Z]{1,2}[- ]\d{3}[. -]?\d{2}(?![A-Z0-9])', re.I)
    keyed = re.compile(r'\b(?:lat|latitude)\s*[:=]\s*([+-]?\d{1,2}\.\d{3,})\s*[,; ]+\s*(?:lon|lng|longitude)\s*[:=]\s*([+-]?\d{1,3}\.\d{3,})', re.I)
    compass = re.compile(r'(?<![\d.])(\d{1,2}\.\d{3,})\s*[NS]\s*[,; ]+\s*(\d{1,3}\.\d{3,})\s*[EW]\b', re.I)
    for row in L['manifest']:
        for field in ('file','ghi_chu'):
            value = row.get(field,'')
            if names.search(bo_dau(value).lower()) and (row['file'],field,'danh_tinh_ten') not in existing:
                emit('hoso',row['file'],field,'danh_tinh_ten_nang_cao','cao','Ô 2','Mẫu họ và tên phân cách bằng dấu; kiểm nhận dạng và giả danh hóa')
            coords = list(keyed.finditer(value)) + list(compass.finditer(value))
            if (row['file'],field,'danh_tinh_gps') not in existing and any(abs(float(m[1]))<=90 and abs(float(m[2]))<=180 for m in coords):
                emit('hoso',row['file'],field,'danh_tinh_gps_nang_cao','cao','Ô 2','Tọa độ dạng lat/lon hoặc hướng N/S/E/W; không cờ riêng chữ GPS')
            if plates.search(value):
                emit('hoso',row['file'],field,'danh_tinh_bien_so','cao','Ô 2','Mẫu biển số trong metadata; đối chiếu trước khi giả danh hóa')


def diem_visible(rows):
    return {int(p['point_id']):(float(p['x']),float(p['y'])) for p in rows
            if p.get('x','') != '' and p.get('y','') != '' and p.get('outside')=='0' and p.get('occluded')=='0'}


def mar_kich_ban(L, emit):
    for clip, frames in L['frames'].items():
        high = []
        for r in frames:
            f=int(r['frame'])
            if r.get('mouth') in {'yawn','occluded'}:
                continue
            v=mar(diem_visible(L['diem'].get((clip,f),[])))
            if v is not None and v>=MAR_CAO:
                high.append(f)
        for a,b in doan_lien_tiep(high):
            if b-a+1>=MAR_MIN_FRAMES:
                emit('dms',clip,f'{a}-{b}','mar_vs_nhan','tb','DMS × Bài 3',f'MAR >= {MAR_CAO:g} ít nhất {MAR_MIN_FRAMES} frame nhưng mouth không phải yawn; phân biệt ngáp/nói/điểm sai')
        metadata=[r for r in L['manifest'] if Path(r['file']).stem==clip]
        scenarios={r.get('scenario') for r in metadata}
        if len(scenarios)!=1:
            continue
        spec=L['kich_ban'].get(next(iter(scenarios)),{}).get('su_kien_ky_vong','')
        expected={}
        for token in spec.split(';'):
            m=re.fullmatch(r'\s*(yawn|eyes_closed|phone)\s*=\s*(\d+)\s*',token)
            if m: expected[m[1]]=int(m[2])
        if not expected:
            continue
        actual=Counter(e['event'] for e in L['events'].get(clip,[]))
        difference={kind:{'expected':count,'actual':actual[kind]} for kind,count in expected.items() if count!=actual[kind]}
        if difference:
            emit('dms',clip,'','lech_kich_ban','tb','Ô 1 × DMS',f'Số sự kiện được ghi lệch kịch bản: {difference}; kịch bản không tự là nhãn đúng')


def ti_le_trong(a,b):
    """Intersection / area(a), COCO xywh; prevents disjoint seat matches."""
    ax,ay,aw,ah=map(float,a['bbox']);bx,by,bw,bh=map(float,b['bbox'])
    return max(0,min(ax+aw,bx+bw)-max(ax,bx))*max(0,min(ay+ah,by+bh)-max(ay,by))/(aw*ah) if aw>0 and ah>0 else 0.0


def oms_nang_cao(L, emit):
    for img,anns in L['anh'].items():
        people=[a for a in anns if L['ten_lop'][a['category_id']]=='person']
        seats=[a for a in anns if L['ten_lop'][a['category_id']]=='child_seat']
        children=[p for p in people if p.get('attributes',{}).get('age')=='child']
        for p in people:
            attrs=p.get('attributes',{});pts=L['pose'].get(p['id'],{});loc=f'ann={p["id"]}'
            if attrs.get('belt')=='fastened' and not all(visible(pts.get(i,{})) for i in (6,7)):
                emit('oms',img,loc,'belt_khong_can_cu','tb','Bài 1 × Bài 4','fastened nhưng chưa thấy đủ hai vai theo pose; cần xem dây trên ảnh, che chân vẫn có thể fastened hợp lệ')
            if all(visible(pts.get(i,{})) for i in (12,13)):
                x=sum(float(pts[i]['x']) for i in (12,13))/2;y=sum(float(pts[i]['y']) for i in (12,13))/2
                regions=[s for s,(x1,y1,x2,y2) in L['vung_ghe'].items() if x1<=x<=x2 and y1<=y<=y2]
                if len(regions)==1 and attrs.get('seat') and attrs['seat']!=regions[0]:
                    emit('oms',img,loc,'seat_theo_hong','tb','Bài 1 × Bài 4',f'Trung điểm hông visible ({x:.1f},{y:.1f}) thuộc {regions[0]}, nhãn seat={attrs["seat"]}; không suy ghế từ đầu')
        for seat in seats:
            sat=seat.get('attributes',{});contained=[]
            for p in children:
                if ti_le_trong(p,seat)>=TI_LE_NAM_TRONG_GHE:
                    contained.append(p)
                    if sat.get('seat') and p.get('attributes',{}).get('seat') and sat['seat']!=p['attributes']['seat']:
                        emit('oms',img,f'ann={seat["id"]};{p["id"]}','ghe_tre_lech','tb','Bài 1',f'Person child nằm ít nhất {TI_LE_NAM_TRONG_GHE:.0%} trong child_seat nhưng khác seat')
            present=contained or [p for p in children if p.get('attributes',{}).get('seat')==sat.get('seat') and ti_le_trong(p,seat)>0]
            if not present:
                emit('oms',img,f'ann={seat["id"]}','ghe_tre_khong_tre','thap','Bài 1','Child_seat không có nhãn trẻ tương ứng; ghế trống hợp lệ hoặc thiếu person, phải xem ảnh')


def usable(p):
    return p.get('x','')!='' and p.get('y','')!='' and p.get('outside')=='0'


def bai3_vi_tri(L, emit):
    findings=defaultdict(set)
    previous={}
    for clip,frames in L['frames'].items():
        for fr in sorted(frames,key=lambda r:int(r['frame'])):
            f=int(fr['frame']);x1,y1,x2,y2=(float(fr[k]) for k in ('face_x1','face_y1','face_x2','face_y2'))
            w=x2-x1
            if w<=0:continue
            groups=defaultdict(list)
            for p in L['diem'].get((clip,f),[]):groups[p['group']].append(p)
            for group,points in groups.items():
                pts={int(p['point_id']):p for p in points if usable(p)}
                if any(not (x1<=float(p['x'])<=x2 and y1<=float(p['y'])<=y2) for p in pts.values()):
                    findings[(clip,'diem_ngoai_hop')].add(f)
                inverted=set()
                for left,right in [('mattrai','matphai'),('longmaytrai','longmayphai')]:
                    xs=[[float(pts[i]['x']) for i in SKELETON[sk] if i in pts] for sk in (left,right)]
                    if all(xs) and statistics.mean(xs[0])>=statistics.mean(xs[1]):
                        inverted.update((left,right))
                for sk,ids in SKELETON.items():
                    current={i:((float(pts[i]['x'])-(x1+x2)/2)/w,(float(pts[i]['y'])-(y1+y2)/2)/w) for i in ids if i in pts and pts[i].get('occluded')=='0'}
                    key=(clip,group,sk);prior=previous.get(key)
                    if sk in inverted:
                        previous[key]=(f,{})
                        continue  # ID swap is already a structural flag, not physical motion.
                    if prior and prior[0]+1==f:
                        common=current.keys() & prior[1].keys()
                        if len(common)>=2:
                            dx=statistics.mean(current[i][0]-prior[1][i][0] for i in common)
                            dy=statistics.mean(current[i][1]-prior[1][i][1] for i in common)
                            if math.hypot(dx,dy)>NHAY_THEO_RONG_MAT:
                                findings[(clip,'nhay_diem')].add(f)
                    previous[key]=(f,current)
                bands=[[float(pts[i]['y']) for i in ids if i in pts] for ids in [list(range(14,30)),list(range(10,14)),list(range(30,42))]]
                if all(bands) and not (statistics.mean(bands[0])<statistics.mean(bands[1])<statistics.mean(bands[2])):
                    findings[(clip,'thu_tu_doc')].add(f)
    for (clip,rule),frames in sorted(findings.items()):
        for a,b in doan_lien_tiep(frames):
            level='thap' if rule=='thu_tu_doc' else 'tb'
            detail={'diem_ngoai_hop':'Điểm không Outside nằm ngoài hộp mặt; kiểm box và điểm',
                    'nhay_diem':'Tâm skeleton nhảy >10% bề rộng mặt giữa hai frame liền nhau, sau bù dịch/scale hộp mặt',
                    'thu_tu_doc':'Thứ tự trung bình y mắt < mũi < môi không thỏa; mặt ngửa có thể hợp lệ'}[rule]
            emit('dms',clip,f'{a}-{b}',rule,level,'Bài 3',detail)
