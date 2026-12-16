import unittest,json
from openpyxl import load_workbook
from audit import corpus,scenario
class Audit(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.full=corpus()
 def test_full_volume(self):self.assertEqual(sum(r[-1] for w in self.full for r in w),6000000)
 def test_baseline(self):
  self.assertEqual(scenario(self.full[-1]),[[1,114,24975182,294336,14982],[2,114,24975182,294336,12226],[3,114,24975182,294336,9084],[4,114,24975182,294336,6406],[5,114,24975182,294336,3563]])
 def test_approval(self):self.assertEqual(scenario(self.full[-1],delay=2)[0],[1,0,0,0,19944])
 def test_combined(self):
  r=scenario(self.full[-1],dept=0,rate=1700,cap=16000000,reserve=2000000)
  self.assertEqual(sum(x[3] for x in r),273304)
  self.assertTrue(all(x[2]<=14000000 for x in r))
 def test_excel(self):
  s=load_workbook('Discount-Window.xlsx',data_only=True)['Model']; self.assertEqual([s[f'{x}67'].value for x in 'KLM'],[570,124875910,1471680])
  r=load_workbook('Discount-Window.xlsx')['Model'];self.assertTrue(all(r[f'M{i}'].data_type=='f' for i in range(5,65)))
 def test_nonpositive(self):self.assertEqual(sum(x[1] for x in scenario(self.full[-1],cap=1,reserve=2)),0)
if __name__=='__main__':unittest.main()
