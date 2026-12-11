# Created and owned by Shoukhin.
import unittest
from tool import pack
def c(i,n,s="a",score=1):return dict(id=i,source=s,tokens=n,score=score)
def run(*chunks,limit=100,reserved=20,cap=80):return pack(dict(context_limit=limit,reserved_tokens=reserved,per_source_cap=cap,chunks=list(chunks)))
class Tests(unittest.TestCase):
    def test_priority(self):self.assertEqual(run(c("a",50,score=1),c("b",50,score=2))["selected"],["b"])
    def test_tie(self):self.assertEqual(run(c("b",40),c("a",40))["selected"],["a","b"])
    def test_exact(self):self.assertEqual(run(c("a",80))["remaining_tokens"],0)
    def test_source(self):
        r=run(c("a",30,score=3),c("b",30,score=2),c("c",30,"b"),cap=40)
        self.assertEqual(r["selected"],["a","c"]);self.assertEqual(r["excluded"][0]["reason"],"source_cap")
    def test_skip_large(self):self.assertEqual(run(c("a",81,score=10),c("b",10))["selected"],["b"])
    def test_reserved(self):self.assertEqual(run(c("a",1),reserved=100)["used_tokens"],0)
    def test_negative_score(self):self.assertEqual(run(c("a",1,score=-3))["selected"],["a"])
    def test_invalid(self):
        for items in ([c("a",0)],[c("a",True)],[c("a",1,score=True)],[c("a",1),c("a",2)]):
            with self.assertRaises(ValueError):run(*items)
        with self.assertRaises(ValueError):run(reserved=101)
