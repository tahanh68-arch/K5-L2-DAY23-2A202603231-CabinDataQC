"""Các biên và đối chứng DMS; phụ trách Thắng."""
from pathlib import Path
import sys,unittest,copy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from qc_thang import kiem_su_kien,kiem_ear,kiem_diem_mat
from cabin_chuan import SKELETON

def frame(i,**kw):return dict(frame=str(i),eye='open',mouth='closed',head='front',gaze='road',**kw)
def eye_points(ratio):
    pts=[]
    for offset in (14,22):
        for k,(x,y) in {0:(0,0),4:(10,0),1:(2,-5*ratio),7:(2,5*ratio),3:(8,-5*ratio),5:(8,5*ratio)}.items():
            pts.append(dict(point_id=str(offset+k),x=str(x),y=str(y),outside='0',occluded='0'))
    return pts

class DmsTest(unittest.TestCase):
    def call(self,fn,L):
        out=[];fn(L,lambda *a:out.append(a));return out
    def test_closed_duration_boundary(self):
        for n in [15,16]:
            rows=[dict(frame(i),eye='closed') for i in range(n)]
            out=self.call(kiem_su_kien,{'frames':{'c':rows},'events':{}})
            self.assertEqual(any(x[3]=='frame_thieu_su_kien' for x in out),n==16)
    def test_half_event_coverage_is_sufficient(self):
        rows=[dict(frame(i),mouth='yawn') for i in range(30)]
        e={'start':'0','end':'14','event':'yawn','row':'1'}
        out=self.call(kiem_su_kien,{'frames':{'c':rows},'events':{'c':[e]}})
        self.assertFalse(any(x[3]=='frame_thieu_su_kien' for x in out))
    def test_invalid_and_overlapping_events(self):
        rows=[dict(frame(i),eye='closed') for i in range(40)];rows[5]['gaze']='bad'
        events=[{'start':'0','end':'20','event':'eyes_closed','row':'1'},{'start':'15','end':'39','event':'eyes_closed','row':'2'}]
        out=self.call(kiem_su_kien,{'frames':{'c':rows},'events':{'c':events}})
        self.assertEqual({x[3] for x in out},{'chong_lan','gia_tri_khong_hop_le'})
    def test_ear_relative_baseline_and_five_frame_minimum(self):
        for low_n in [0,4,5]:
            rows=[frame(i) for i in range(30)]
            L={'frames':{'glasses':rows},'diem':{('glasses',i):eye_points(.03 if 10<=i<10+low_n else .18) for i in range(30)}}
            out=self.call(kiem_ear,L)
            self.assertEqual(bool(out),low_n==5)
    def test_missing_frames_do_not_form_contiguous_ear_run(self):
        ids=[0,1,2,4,5,6]+list(range(20,40));rows=[frame(i) for i in ids]
        L={'frames':{'c':rows},'diem':{('c',i):eye_points(.03 if i<10 else .3) for i in ids}}
        self.assertFalse(self.call(kiem_ear,L))
    def test_duplicate_ids_are_per_group_and_valid_outside_is_not_error(self):
        pts=[]
        for group in ['1','2']:
            for sk,ids in SKELETON.items():
                for pid in ids:pts.append(dict(group=group,skeleton=sk,point_id=str(pid),x=str(10 if sk.endswith('trai') else 30),y='1',occluded='0',outside='1' if sk.startswith('moi') else '0'))
        L={'frames':{'c':[frame(0)]},'diem':{('c',0):pts}}
        self.assertFalse(self.call(kiem_diem_mat,L))
        pts.append(copy.deepcopy(pts[0]));pts[1]['occluded']=pts[1]['outside']='1'
        self.assertEqual({x[3] for x in self.call(kiem_diem_mat,L)},{'trung_point_id','occ_va_out'})

if __name__=='__main__':unittest.main()
