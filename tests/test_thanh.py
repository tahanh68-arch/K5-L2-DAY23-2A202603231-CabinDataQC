"""Kiểm thử phần hồ sơ; phụ trách Thành."""
from pathlib import Path
import sys,unittest,copy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from qc_thanh import CAC_MUC,ly_do_phieu,kiem_danh_tinh,kiem_chia_tap_ma_tran

def ai_cases():
    row={'source':'real','file':'p001.mp4','person_id':'P001','consent_id':'C001'}
    p={**dict.fromkeys(CAC_MUC,'1'),'person_id':'P001','nguoi_tick':'nguoi_tham_gia','trang_thai':'hieu_luc'}
    return [
        ('sai_thieu',dict(row,consent_id=''),{'C001':p},'thieu_phieu'),
        ('sai_khong_ton_tai',dict(row,consent_id='C999'),{'C001':p},'phieu_khong_ton_tai'),
        ('sai_nguoi',row,{'C001':dict(p,person_id='P002')},'phieu_sai_nguoi'),
        ('sai_da_rut',row,{'C001':dict(p,trang_thai='da_rut')},'phieu_khong_hop_le'),
        ('sai_thieu_tick',row,{'C001':dict(p,lien_he='0')},'phieu_khong_hop_le'),
        ('dung_real',row,{'C001':p},None),
        ('dung_synth',dict(row,source='synth',consent_id=''),{},None),
        ('dung_synthetic',dict(row,source='synthetic',consent_id=''),{},None),
        ('dung_nguoi_khac',dict(row,person_id='P002'),{'C001':dict(p,person_id='P002')},None),
        ('dung_phieu_khac',dict(row,consent_id='C002'),{'C002':p},None),
    ]

class HoSoTest(unittest.TestCase):
    def test_ai_five_invalid_five_valid(self):
        for name,row,forms,expected in ai_cases():
            with self.subTest(name=name):self.assertEqual(ly_do_phieu(row,forms),expected)
    def test_prechecked_and_missing_tick_are_invalid(self):
        _,r,forms,_=ai_cases()[5]
        for change in [{'nguoi_tick':'nhan_vien'},{'don_vi':''}]:
            self.assertEqual(ly_do_phieu(r,{'C001':dict(forms['C001'],**change)}),'phieu_khong_hop_le')
    def test_identity_and_gps_off_control(self):
        rows=[{'file':'Le_Thi_Hoa_dms02.mp4','ghi_chu':''},{'file':'cab_1.mp4','ghi_chu':'GPS tắt; không lưu vị trí'},{'file':'cab_2.mp4','ghi_chu':'GPS 21.1234, 105.1234'}]
        flags=[];kiem_danh_tinh({'manifest':rows},lambda *a:flags.append(a))
        self.assertEqual({(x[1],x[3]) for x in flags},{('Le_Thi_Hoa_dms02.mp4','danh_tinh_ten'),('cab_2.mp4','danh_tinh_gps')})
    def test_split_and_coverage_count_metadata_not_media(self):
        L={'manifest':[{'file':'a.mp4','source':'real','person_id':'P','light':'ngay'},{'file':'b.mp4','source':'real','person_id':'P','light':'ngay'},{'file':'syn.png','source':'synth','person_id':'S','light':'ngay'}],
           'chia_tap':{'a.mp4':'train','b.mp4':'test','syn.png':'test'},'nguoi':{'P':{'phu_kien':'kinh'}},'muc_tieu':{'hang':['kinh'],'cot':['ngay'],'muc_tieu_moi_o':2}}
        flags=[];kiem_chia_tap_ma_tran(L,lambda *a:flags.append(a))
        self.assertEqual({x[3] for x in flags},{'synth_trong_test','ro_ri_nguoi'})
        L['muc_tieu']['muc_tieu_moi_o']=3;flags=[];kiem_chia_tap_ma_tran(L,lambda *a:flags.append(a))
        self.assertEqual(sum(x[3]=='o_thieu' for x in flags),1)

if __name__=='__main__':unittest.main()
