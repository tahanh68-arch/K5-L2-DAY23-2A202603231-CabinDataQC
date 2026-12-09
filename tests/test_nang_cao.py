"""Positive/negative controls for all four bonus groups; no answer-file lookup."""
from pathlib import Path
import copy,sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from qc_nang_cao import danh_tinh_nang_cao,mar_kich_ban,oms_nang_cao,bai3_vi_tri

def p(x,y,**changes):return dict(x=str(x),y=str(y),outside='0',occluded='0',scope='',**changes)
def person(pid,box,seat='S1',age='adult',belt='unknown'):
    return dict(id=pid,category_id=1,bbox=box,attributes={'seat':seat,'age':age,'belt':belt})
def chair(pid,box,seat):return dict(id=pid,category_id=2,bbox=box,attributes={'seat':seat})
def oms(anns,poses):return {'anh':{1:anns},'ten_lop':{1:'person',2:'child_seat'},'pose':poses,'vung_ghe':{'S1':[50,0,99,99],'S2':[0,0,49,99]}}
def frame(i,**change):
    r=dict(frame=str(i),mouth='closed',eye='open',head='front',gaze='road',face_x1='0',face_y1='0',face_x2='100',face_y2='100');r.update(change);return r
def mouth(ratio):
    return [dict(p(x,y),point_id=str(i),skeleton='moitrong',group='G') for i,x,y in [(42,10,50),(46,30,50),(44,20,50-ratio*10),(48,20,50+ratio*10)]]

class BonusTest(unittest.TestCase):
    def call(self,fn,L):
        out=[];fn(L,lambda *a:out.append(a));return out
    def test_identity_variants_and_controls(self):
        samples=[('tran.thi.binh_take.mp4','danh_tinh_ten_nang_cao'),('c.mp4','danh_tinh_bien_so'),('d.mp4','danh_tinh_gps_nang_cao')]
        L={'manifest':[{'file':samples[0][0],'ghi_chu':''},{'file':'c.mp4','ghi_chu':'30A-512.34'},{'file':'d.mp4','ghi_chu':'lat=21.1234; lon=105.1234'},{'file':'safe.mp4','ghi_chu':'GPS tắt; không lưu tọa độ'}]}
        out=self.call(danh_tinh_nang_cao,L)
        self.assertEqual({(r[1],r[3]) for r in out},set(samples))
    def test_identity_no_duplicate_basic_flag_and_invalid_coordinate(self):
        L={'manifest':[{'file':'Le_Thi_Hoa_take.mp4','ghi_chu':'21.1234,105.1234'},{'file':'a.mp4','ghi_chu':'lat=95.1234; lon=185.1234'}]}
        self.assertFalse(self.call(danh_tinh_nang_cao,L))
    def test_mar_minimum_and_occluded_control(self):
        for n in (9,10):
            L={'frames':{'c':[frame(i) for i in range(n)]},'diem':{('c',i):mouth(.8) for i in range(n)},'manifest':[],'kich_ban':{},'events':{}}
            self.assertEqual(any(r[3]=='mar_vs_nhan' for r in self.call(mar_kich_ban,L)),n==10)
            for r in L['frames']['c']:r['mouth']='yawn'
            self.assertFalse(self.call(mar_kich_ban,L))
            for r in L['frames']['c']:r['mouth']='occluded'
            self.assertFalse(self.call(mar_kich_ban,L))
    def test_scenario_count_and_no_expected_metadata(self):
        L={'frames':{'c':[]},'diem':{},'manifest':[{'file':'c.mp4','scenario':'S'}],'kich_ban':{'S':{'su_kien_ky_vong':'yawn=2;phone=1'}},'events':{'c':[{'event':'yawn'},{'event':'phone'}]}}
        out=self.call(mar_kich_ban,L);self.assertEqual(len(out),1);self.assertEqual(out[0][2],'')
        L['events']['c'].append({'event':'yawn'});self.assertFalse(self.call(mar_kich_ban,L))
        L['kich_ban']['S']['su_kien_ky_vong']='';L['events']['c']=[];self.assertFalse(self.call(mar_kich_ban,L))
    def test_belt_and_visible_hips(self):
        L=oms([person(1,[0,0,40,90],seat='S1',belt='fastened')],{1:{6:dict(p(10,20),occluded='1'),7:dict(p(30,20),occluded='1'),12:p(10,60),13:p(30,60)}})
        self.assertEqual({r[3] for r in self.call(oms_nang_cao,L)},{'belt_khong_can_cu','seat_theo_hong'})
        L['anh'][1][0]['attributes'].update(seat='S2',belt='unknown')
        self.assertFalse(self.call(oms_nang_cao,L))
    def test_child_seat_link_and_empty_seat_candidate(self):
        child=person(1,[5,5,20,40],seat='S1',age='child');seat=chair(2,[0,0,40,60],'S2')
        L=oms([child,seat],{})
        self.assertEqual({r[3] for r in self.call(oms_nang_cao,L)},{'ghe_tre_lech'})
        child['attributes']['seat']='S2';self.assertFalse(self.call(oms_nang_cao,L))
        L['anh'][1]=[seat];out=self.call(oms_nang_cao,L)
        self.assertEqual(out[0][3:5],('ghe_tre_khong_tre','thap'))
    def test_no_hip_inference_from_occluded_points(self):
        L=oms([person(1,[0,0,40,90])],{1:{12:dict(p(10,60),occluded='1'),13:p(30,60)}})
        self.assertFalse(self.call(oms_nang_cao,L))
    def test_landmark_jump_compensates_face_translation(self):
        rows=[dict(p(10,10),point_id='0',skeleton='longmaytrai',group='G'),dict(p(20,10),point_id='1',skeleton='longmaytrai',group='G')]
        L={'frames':{'c':[frame(0),frame(1,face_x1='100',face_x2='200')]},'diem':{('c',0):rows,('c',1):[dict(r,x=str(float(r['x'])+100)) for r in rows]}}
        self.assertFalse(self.call(bai3_vi_tri,L))
        for r in L['diem'][('c',1)]:r['y']='35'
        self.assertEqual({r[3] for r in self.call(bai3_vi_tri,L)},{'nhay_diem'})
    def test_outside_points_and_frame_gaps_not_geometry_errors(self):
        L={'frames':{'c':[frame(0),frame(2)]},'diem':{('c',0):[dict(p(300,300),point_id='0',skeleton='longmaytrai',group='G',outside='1')],('c',2):[]}}
        self.assertFalse(self.call(bai3_vi_tri,L))
        L['diem'][('c',0)][0]['outside']='0'
        self.assertEqual({r[3] for r in self.call(bai3_vi_tri,L)},{'diem_ngoai_hop'})
    def test_swapped_left_right_ids_not_physical_jump(self):
        pts=[dict(p(x,20),point_id=str(i),skeleton=sk,group='G') for i,x,sk in [(14,20,'mattrai'),(15,22,'mattrai'),(22,70,'matphai'),(23,72,'matphai')]]
        swapped=[dict(row,x=str(float(row['x'])+(50 if row['skeleton']=='mattrai' else -50))) for row in pts]
        L={'frames':{'c':[frame(i) for i in range(3)]},'diem':{('c',0):pts,('c',1):swapped,('c',2):pts}}
        self.assertFalse(self.call(bai3_vi_tri,L))
    def test_vertical_order_is_low_review_not_definite_error(self):
        pts=[dict(p(x,y),point_id=str(i),skeleton=s,group='G') for i,x,y,s in [(14,20,70,'mattrai'),(22,70,70,'matphai'),(10,45,45,'songmui'),(30,45,80,'moingoai')]]
        L={'frames':{'c':[frame(0)]},'diem':{('c',0):pts}}
        flags=self.call(bai3_vi_tri,L)
        self.assertEqual([(r[3],r[4]) for r in flags],[('thu_tu_doc','thap')])

if __name__=='__main__':unittest.main()
