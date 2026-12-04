import sqlite3,json
from pathlib import Path
class History:
    def __init__(self,path='data/history.db'):
        self.path=path
        Path(path).parent.mkdir(parents=True,exist_ok=True)
        with sqlite3.connect(path) as c:
            c.execute('CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, document TEXT, question TEXT, result TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP)')
    def add(self,document,question,result):
        with sqlite3.connect(self.path) as c: c.execute('INSERT INTO history(document,question,result) VALUES(?,?,?)',(document,question,json.dumps(result)))
    def list(self,document):
        with sqlite3.connect(self.path) as c: rows=c.execute('SELECT question,result,created FROM history WHERE document=? ORDER BY id',(document,)).fetchall()
        return [{'question':q,**json.loads(r),'created':t} for q,r,t in rows]
    def clear(self,document):
        with sqlite3.connect(self.path) as c: c.execute('DELETE FROM history WHERE document=?',(document,))
