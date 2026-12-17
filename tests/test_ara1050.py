import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ara1050 import DEMO,PAGE_HTML,monitor,grafico_svg
class T(unittest.TestCase):
    def test_demo(self):
        d=monitor(DEMO); self.assertEqual(d["totalKg"],2600); self.assertEqual(d["recyclingRate"],66.9); self.assertEqual(d["landfillRate"],26.2)
        self.assertTrue(any("mixed" in a for a in d["alerts"]))
    def test_validation(self):
        with self.assertRaises(ValueError): monitor({"entries":[]})
        with self.assertRaises(ValueError): monitor({"entries":[{"type":"x","kg":10,"recycledKg":8,"landfillKg":5}]})
    def test_grafico(self): self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("organic",grafico_svg())
    def test_trilingual(self):
        for s in ['"en":','"pt":','"es":',"data-lang","localStorage","ara1050-lang"]: self.assertIn(s,PAGE_HTML)
        for k in ['"title":','"hero":','"alerts":','"recycled":']: self.assertEqual(PAGE_HTML.count(k),3,k)
        root=os.path.join(os.path.dirname(__file__),"..")
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            with open(os.path.join(root,f),encoding="utf-8") as fh: b=fh.read()
            self.assertIn("README.pt-BR.md",b); self.assertIn("README.es.md",b)
if __name__=="__main__": unittest.main()
