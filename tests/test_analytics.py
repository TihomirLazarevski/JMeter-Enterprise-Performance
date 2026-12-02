import unittest
from analytics import summarize,gates
class Tests(unittest.TestCase):
 def test_percentiles(self):
  rows=[dict(elapsed=str(i),timeStamp='1000',success='true') for i in range(1,101)]
  self.assertEqual(summarize(rows)['p95_ms'],95)
 def test_empty(self):
  with self.assertRaises(ValueError): summarize([])
 def test_gate(self): self.assertFalse(gates(dict(p95_ms=300,p99_ms=400,error_pct=0))['p95'])
 def test_error(self): self.assertEqual(summarize([dict(elapsed='10',timeStamp='1',success='false')])['error_pct'],100)
