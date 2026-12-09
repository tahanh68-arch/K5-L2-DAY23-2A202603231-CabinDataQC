"""Các biên và đối chứng OMS; phụ trách Đức."""
from pathlib import Path
import sys,unittest,copy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from qc_duc import kiem_mat_na,kiem_pose

def point(x,y,**kw):return dict(x=str(x),y=str(y),occluded='0',outside='0',scope='',**kw)
def person():return dict(id=1,image_id=1,category_id=1,attributes={'seat':'S1','belt':'fastened'})
def belt(pid,x=0,part='diagonal'):
    return dict(id=pid,image_id=1,category_id=2,attributes={'seat':'S1','part':part},segmentation=[[x,0,x+9,0,x+9,9,x,9]])
def lot(anns,pose=None):return {'ten_lop':{1:'person',2:'seatbelt'},'anh':{1:anns},'pose':pose or {},'coco':{'images':[{'id':1,'width':100,'height':100}]}}

class OmsTest(unittest.TestCase):
    def call(self,fn,L):
        out=[];fn(L,lambda *a:out.append(a));return out
    def test_lap_is_not_diagonal(self):
        flags=self.call(kiem_mat_na,lot([person(),belt(2,part='lap')]))
        self.assertEqual({x[3] for x in flags},{'thieu_mat_na'})
    def test_visible_wrist_only(self):
        for state in ['visible','occluded','outside']:
            p=point(5,5)
            if state!='visible':p[state]='1'
            flags=self.call(kiem_mat_na,lot([person(),belt(2)],{1:{10:p}}))
            self.assertEqual(any(x[3]=='mat_na_phu_tay' for x in flags),state=='visible')
    def test_overlap_strictly_more_than_thirty_percent(self):
        for shift in [7,6]:
            flags=self.call(kiem_mat_na,lot([belt(2),belt(3,shift)]))
            self.assertEqual(any(x[3]=='mat_na_trung' for x in flags),shift==6)
    def test_crossed_wrists_not_left_right_error(self):
        pts={i:point(i,1) for i in range(1,18)}
        for r,l in [(6,7),(12,13)]:pts[r]['x']='70';pts[l]['x']='30'
        pts[10]['x']='5';pts[11]['x']='90'
        self.assertFalse(self.call(kiem_pose,lot([person()],{1:pts})))
        pts[6]['x']='20'
        self.assertEqual({x[3] for x in self.call(kiem_pose,lot([person()],{1:pts}))},{'pose_dao_lr'})
    def test_five_visible_requires_scope_with_head(self):
        pts={i:point(i,1) for i in range(1,18)}
        for i,p in pts.items():p['outside']='0' if i<=5 else '1'
        self.assertEqual({x[3] for x in self.call(kiem_pose,lot([person()],{1:pts}))},{'pose_thieu_scope'})
        pts[1]['scope']='UNCERTAIN_SCOPE'
        self.assertFalse(self.call(kiem_pose,lot([person()],{1:pts})))
    def test_missing_and_conflicting_pose_states(self):
        self.assertEqual({x[3] for x in self.call(kiem_pose,lot([person()]))},{'thieu_pose'})
        p=dict(point(1,1),occluded='1',outside='1')
        self.assertEqual({x[3] for x in self.call(kiem_pose,lot([person()],{1:{1:p}}))},{'pose_occ_out'})

if __name__=='__main__':unittest.main()
