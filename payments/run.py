"""Rebuild a fictional incident and check payment-level reporting. Python 3.10+."""
import csv,sqlite3,random
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
rng=random.Random(555)
db=sqlite3.connect(':memory:')
db.execute("""CREATE TABLE attempts(payment_id INTEGER, period TEXT, channel TEXT,
amount_minor INTEGER CHECK(amount_minor>0),attempt_no INTEGER, outcome TEXT,
PRIMARY KEY(payment_id,attempt_no))""")
for pid in range(1,12001):
    week='W1' if pid<=6000 else 'W2'
    channel='App' if pid%3 else 'Web'
    timeout=.11 if (channel,week)==('App','W2') else .02
    x=rng.random()
    result='decline' if x<.05 else 'timeout' if x<.05+timeout else 'approved'
    row=(pid,week,channel,rng.randint(100,30000))
    db.execute('insert into attempts values(?,?,?,?,?,?)',(*row,1,result))
    if result=='timeout' and rng.random()<.7:
        db.execute('insert into attempts values(?,?,?,?,?,?)',(*row,2,'approved' if rng.random()<.8 else 'timeout'))
db.executescript(Path('analysis.sql').read_text())
assert not db.execute("""select payment_id from attempts group by payment_id
having min(attempt_no)<>1 or max(attempt_no)<>count(*) or sum(outcome='approved')>1
or count(distinct amount_minor)>1 or count(distinct channel)>1 or count(distinct period)>1""").fetchall()
assert db.execute('select count(*) from journeys').fetchone()==(12000,)
assert db.execute("select sum(amount_minor) from attempts where outcome='approved'").fetchone()==db.execute('select sum(amount_minor*paid) from journeys').fetchone()
for table in ('attempts','metrics'):
    cur=db.execute('select * from '+table+' order by 1,2')
    with open(table+'.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow([c[0] for c in cur.description])
        out.writerows(cur)
