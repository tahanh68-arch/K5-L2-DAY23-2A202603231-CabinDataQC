"""Phần OMS — người phụ trách: Thạch Trung Đức, 2A202603141."""
from itertools import combinations
import numpy as np
from PIL import Image, ImageDraw
from cabin_chuan import MOC_DAU, NGUONG_POSE_VISIBLE


def co_toa_do(p):
    return p.get('x','') != '' and p.get('y','') != '' and p.get('outside') == '0'


def visible(p):
    return co_toa_do(p) and p.get('occluded') == '0'


def raster_mask(annotation, size):
    """Union các polygon, tính diện tích theo pixel; không đọc ảnh gốc."""
    im = Image.new('1', size)
    d = ImageDraw.Draw(im)
    for poly in annotation.get('segmentation', []):
        if len(poly) >= 6 and len(poly) % 2 == 0:
            d.polygon(list(zip(poly[::2],poly[1::2])), fill=1)
    return np.asarray(im, dtype=bool)


def kiem_mat_na(L, emit):
    info = {im['id']:im for im in L['coco']['images']}
    for img, anns in L['anh'].items():
        people = [a for a in anns if L['ten_lop'][a['category_id']] == 'person']
        belts = [a for a in anns if L['ten_lop'][a['category_id']] == 'seatbelt']
        size = (info[img]['width'],info[img]['height'])
        masks = {a['id']:raster_mask(a,size) for a in belts}
        diagonals = [a for a in belts if a.get('attributes',{}).get('part') == 'diagonal' and masks[a['id']].any()]
        for person in people:
            at = person.get('attributes',{})
            if at.get('belt') == 'fastened' and not any(a.get('attributes',{}).get('seat') == at.get('seat') for a in diagonals):
                emit('oms',img,f'ann={person["id"]}','thieu_mat_na','cao','Bài 2','belt=fastened nhưng không có mặt nạ diagonal hợp lệ cùng ghế')
        for belt in diagonals:
            mask = masks[belt['id']]
            for person in people:
                pts = L['pose'].get(person['id'],{})
                covered = []
                for pid in (10,11):
                    p = pts.get(pid,{})
                    if visible(p):
                        x,y = round(float(p['x'])),round(float(p['y']))
                        if 0 <= x < size[0] and 0 <= y < size[1] and mask[y,x]:
                            covered.append(pid)
                if covered:
                    emit('oms',img,f'ann={belt["id"]};{person["id"]}','mat_na_phu_tay','cao','Bài 2',f'Pixel cổ tay visible {covered} nằm trong mặt nạ diagonal; kiểm phần tay che dây')
        for a,b in combinations(belts,2):
            ma,mb = masks[a['id']],masks[b['id']]
            small = min(int(ma.sum()),int(mb.sum()))
            overlap = int((ma & mb).sum())
            if small and overlap > .30*small:
                emit('oms',img,f'ann={a["id"]};{b["id"]}','mat_na_trung','cao','Bài 2',f'Hai mặt nạ trùng {overlap/small:.1%} diện tích mặt nạ nhỏ hơn')


def kiem_pose(L, emit):
    for img, anns in L['anh'].items():
        for a in anns:
            if L['ten_lop'][a['category_id']] != 'person':
                continue
            pts = L['pose'].get(a['id'],{})
            loc = f'ann={a["id"]}'
            if not pts:
                emit('oms',img,loc,'thieu_pose','cao','Bài 4','Person không có skeleton; cần kiểm scope và bổ sung/giải trình')
                continue
            if any(p['occluded'] == p['outside'] == '1' for p in pts.values()):
                emit('oms',img,loc,'pose_occ_out','cao','Bài 4','Điểm đồng thời Occluded và Outside')
            nvis = sum(visible(p) for p in pts.values())
            head = any(co_toa_do(pts.get(pid,{})) for pid in MOC_DAU)
            uncertain = any(p.get('scope') == 'UNCERTAIN_SCOPE' for p in pts.values())
            if nvis < NGUONG_POSE_VISIBLE and head and not uncertain:
                emit('oms',img,loc,'pose_thieu_scope','cao','Bài 4',f'Còn mốc đầu nhưng chỉ {nvis}/17 visible; thiếu UNCERTAIN_SCOPE')
            for right,left in [(6,7),(12,13)]:
                r,l = pts.get(right,{}),pts.get(left,{})
                if co_toa_do(r) and co_toa_do(l) and float(l['x']) >= float(r['x']):
                    emit('oms',img,loc,'pose_dao_lr','cao','Bài 4',f'Cặp {right}/{left} đảo theo ảnh; không kiểm cổ tay vì khoanh tay hợp lệ')
                    break
