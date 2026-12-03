import unittest, copy, json
from pathlib import Path
from main import validate
SAMPLE=json.loads(Path(__file__).with_name('sample.json').read_text())
class LabTests(unittest.TestCase):
    def test_dedup(self): self.assertEqual(len(validate(SAMPLE)),2)
    def test_priority(self): self.assertEqual(validate(SAMPLE)[0]['priority'],'P1')
    def test_empty(self): self.assertEqual(validate({'events':[]}),[])
    def test_invalid_severity(self):
        data=copy.deepcopy(SAMPLE); data['events'][0]['severity']='unknown'
        with self.assertRaises(ValueError): validate(data)
    def test_invalid_impact(self):
        data=copy.deepcopy(SAMPLE); data['events'][0]['service_impact']='false'
        with self.assertRaises(ValueError): validate(data)
if __name__=="__main__": unittest.main()
