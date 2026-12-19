#!/bin/sh
set -eu
unset DATABASE_URL RENDER
tmp=$(mktemp -d)
export ADMIN_KEY=demo PORT=3456 DB_PATH="$tmp/test.db"
python3 server.py &
pid=$!
trap 'kill "$pid"; rm -rf "$tmp"' EXIT
sleep 0.5
node check.mjs
python3 - <<'PY'
from storage import records
from engine import plan, GOALS
assert len(records())==2
for goal in GOALS:
    for n in [100,4999,5000,19999,20000,25001,100000000]:
        r=plan(dict(records()[0]['brief'],goal=goal,budget=n))
        assert sum(x[2] for x in r['channels'])==n
        assert sum(r['split'])==r['channels'][0][2]
print('Passed persistence and 21 budget cases')
PY
