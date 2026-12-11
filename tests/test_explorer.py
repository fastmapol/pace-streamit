import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'explorer'))
import pandas as pd
import numpy as np
from data import discover,load,screen,compact
from metrics import stats,station_stats,time_groups,temporal
from plots import map_fig,scatter,series
class ExplorerTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'test.csv'
        pd.DataFrame(dict(station=['A','A','B'],latitude=[0,0,5],longitude=[179,-179,0],time=['2026-08-01T00:00:00Z','2026-08-02T12:00:00Z','2026-08-02T10:00:00Z'],reference=[.1,.2,.3],satellite=[.2,.1,.5],surface=['land','land','ocean'],valid_pixel_fraction=[.3,.8,1],source_csv=['private']*3)).to_csv(self.path,index=False)
        self.d=load(self.path)
    def test_discover(self):
        named=self.path.with_name("mapol_harp2_v5_aeronet_box21_dt180m_test01_202608_aot550.csv")
        named.write_bytes(self.path.read_bytes())
        self.path.with_name("notes.txt").touch()
        self.assertEqual(discover(self.path.parent),sorted([named,self.path]))
    def test_compact(self):
        out=self.path.with_name('compact.csv');compact(self.path,out); self.assertNotIn('source_csv',pd.read_csv(out));self.assertEqual(len(load(out)),3)
    def test_screen(self):
        q=screen(self.d,['land','ocean'],[pd.Timestamp('2026-08-01').date(),pd.Timestamp('2026-08-02').date()],50); self.assertEqual(len(q),2)
    def test_stats(self):
        s=stats(self.d);self.assertAlmostEqual(s['bias'],.2/3);self.assertAlmostEqual(s['rmsd'],np.sqrt(.06/3)); self.assertAlmostEqual(abs(station_stats(self.d).iloc[0].longitude),180)
    def test_temporal(self):
        t=temporal(time_groups(self.d,'Daily'));self.assertEqual(t.n.tolist(),[1,2]); self.assertEqual(len(temporal(time_groups(self.d,'Monthly'))),1)
    def test_plots(self):
        g=station_stats(self.d);self.assertEqual(len(map_fig(g,'bias','A',['B'],(-1,1)).data),3);self.assertEqual(len(scatter(self.d,'A',['0']).data),4);self.assertEqual(len(series(self.d,'time',[('reference','AERONET','blue')],'Series').data),1)
if __name__=='__main__': unittest.main()
