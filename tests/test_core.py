import unittest,tempfile
from pathlib import Path
from types import SimpleNamespace as NS
from document_processor import chunk_pages,Chunk
from database import History
from rag_engine import answer_question
class Tests(unittest.TestCase):
    def test_chunks(self):
        c=chunk_pages(['a b c d e','f g'],3,1)
        self.assertEqual([(x.page,x.text) for x in c],[(1,'a b c'),(1,'c d e'),(2,'f g')])
    def test_overlap(self):
        with self.assertRaises(ValueError): chunk_pages(['a'],2,2)
    def test_history(self):
        with tempfile.TemporaryDirectory() as d:
            h=History(str(Path(d)/'h.db')); h.add('a','q',{'answer':'x'}); self.assertEqual(h.list('a')[0]['answer'],'x'); self.assertEqual(h.list('b'),[]); h.clear('a'); self.assertEqual(h.list('a'),[])
    def test_citations(self):
        def create(**kw): return NS(choices=[NS(message=NS(content='Fact [S1]'))],usage=NS(total_tokens=10))
        client=NS(chat=NS(completions=NS(create=create)))
        r=answer_question(client,'mock','q',[(Chunk(4,'Fact'),.8)])
        self.assertEqual(r['sources'][0]['page'],4); self.assertFalse(r['citation_warning'])
    def test_invalid_citation(self):
        client=NS(chat=NS(completions=NS(create=lambda **kw:NS(choices=[NS(message=NS(content='Fact [S9]'))]))))
        self.assertTrue(answer_question(client,'mock','q',[(Chunk(1,'Fact'),.8)])['citation_warning'])
