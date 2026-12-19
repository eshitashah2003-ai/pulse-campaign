import sqlite3, json, os
from contextlib import closing

url = os.getenv('DATABASE_URL')
if os.getenv('RENDER') and not url:
    raise RuntimeError('Set DATABASE_URL for persistent Render storage.')

def query(sql, params=()):
    if url:
        import psycopg
        with psycopg.connect(url, connect_timeout=10) as db:
            cur = db.execute(sql.replace('?', '%s'), params)
            return cur.fetchall() if cur.description else None
    with closing(sqlite3.connect(os.getenv('DB_PATH','pulse.db'))) as db, db:
        cur = db.execute(sql, params)
        return cur.fetchall() if cur.description else cur.lastrowid

pk = "BIGSERIAL" if url else "INTEGER"
query(f"""CREATE TABLE IF NOT EXISTS campaigns(
id {pk} PRIMARY KEY, created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
payload TEXT NOT NULL, archived INTEGER DEFAULT 0)""")

def save(plan):
    if url:
        return query('INSERT INTO campaigns(payload) VALUES (?) RETURNING id',(json.dumps(plan),))[0][0]
    return query('INSERT INTO campaigns(payload) VALUES (?)',(json.dumps(plan),))

def records(key=None):
    rows = query('SELECT * FROM campaigns '+('WHERE id=?' if key else 'ORDER BY id DESC'),
                 (key,) if key else ())
    return [dict(id=i,created=str(t),archived=bool(a),**json.loads(p)) for i,t,p,a in rows]
