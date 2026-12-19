import sqlite3, json, os
from contextlib import closing

def query(sql, params=()):
    with closing(sqlite3.connect(os.getenv('DB_PATH','pulse.db'))) as db, db:
        cur = db.execute(sql, params)
        return cur.fetchall() if cur.description else cur.lastrowid

query("""CREATE TABLE IF NOT EXISTS campaigns(
id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP,
payload TEXT NOT NULL, archived INTEGER DEFAULT 0)""")

def save(plan):
    return query('INSERT INTO campaigns(payload) VALUES (?)',(json.dumps(plan),))

def records(key=None):
    rows = query('SELECT * FROM campaigns '+('WHERE id=?' if key else 'ORDER BY id DESC'),
                 (key,) if key else ())
    return [dict(id=i,created=t,archived=bool(a),**json.loads(p)) for i,t,p,a in rows]
