import csv, random as r, sqlite3, json, datetime as dt
from pathlib import Path
r.seed(19)
rows=[]
for y,n in [(2024,8000),(2025,10400)]:
 for i in range(n):
  m=r.choices(range(1,13),[7,6,8,7,8,7,7,8,9,10,14,12])[0]
  day=dt.date(y,m,r.randint(1,28 if m==2 else 30))
  cat,price,cost,rate=r.choices([('Electronics',245,193,.06),('Fashion',87,44,.16),('Home',115,66,.05),('Beauty',53,24,.03)],[28,32,23,17])[0]
  city=r.choices(['Baku','Ganja','Sumgayit','Lankaran'],[56,18,16,10])[0]
  channel=r.choices(['Direct','Paid social','Search'],[41,30,29] if y==2024 else [31,46,23])[0]
  qty=r.choice([1,1,1,2,3])
  promo=channel=='Paid social' and y==2025
  disc=r.choice([15,20,25]) if promo else r.choice([0,0,5,10])
  ret=int(r.random()<rate+(.06 if promo else 0))
  net=round(price*qty*(100-disc)/100,2)*(1-ret)
  expense=(24 if promo else 14 if channel=='Paid social' else 8 if channel=='Search' else 0)+5+ret*7
  rows.append([len(rows)+1,str(day),city,cat,channel,qty,price,disc,ret,net,cost*qty*(1-ret),expense,round(net-cost*qty*(1-ret)-expense,2)])
cols='OrderID OrderDate City Category Channel Units Price DiscountPct Returned NetSales COGS Expenses Contribution'.split()
with open('Orders.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(cols);w.writerows(rows)
db=sqlite3.connect(':memory:')
db.execute('create table Orders ('+','.join(cols)+')')
db.executemany('insert into Orders values ('+','.join('?'*len(cols))+')',rows)
db.executescript(Path('analysis.sql').read_text())
for rec in db.execute('select * from results'): print(rec)
assert db.execute('select count(*) from violations').fetchone()[0]==0
Path('Caspian.html').write_text(Path('template.txt').read_text().replace('DATA_HERE',json.dumps(rows,separators=(',',':'))))
