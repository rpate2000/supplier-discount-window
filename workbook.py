import json
import xlsxwriter
from audit import FACE,TERMS,scenario
data=json.load(open('subset.json'))
w=xlsxwriter.Workbook('Discount-Window.xlsx')
m=w.add_worksheet('Model'); raw=w.add_worksheet('Week 60 evidence')
header=w.add_format({'bold':True,'bg_color':'#F9D86A','text_wrap':True}); m.set_column('A:M',15)
m.write_row('A1',['Department (-1 all)','APR bp','Delay days','Cap cents/day','Reserve cents/day'],header)
m.write_row('A2',[-1,1000,0,25000000,0]); m.set_row(0,30)
raw.write_row('A1',['Department','Face cents','Cutoff day','Discount bp','Days early','Approval day','Invoices'],header)
for i,row in enumerate(data,1):raw.write_row(i,0,row)
m.write_row('A4',['Day','Face cents','Discount bp','Days early','Positive cost basis','Unit gain cents','Eligible invoices','Priority key'],header);m.set_row(3,28)
a=5; end=len(data)+1
for day in range(1,6):
 for f in FACE:
  for bps,term in TERMS:
   m.write_row('A'+str(a),[day,f,bps,term])
   cash=f-f*bps//10000; gain=f*bps//10000-cash*1000*term//3650000
   eligible=sum(r[-1] for r in data if r[1:5]==[f,day,bps,term] and r[5]<=day)
   rawp="'Week 60 evidence'!"
   ranges=[f"{rawp}${c}$2:${c}${end}" for c in "ABCDEFG"]
   m.write_formula(f'E{a}',f'=B{a}-INT(B{a}*C{a}/10000)',None,cash)
   m.write_formula(f'F{a}',f'=B{a}-E{a}-INT(E{a}*$B$2*D{a}/3650000)',None,gain)
   filters=f'{ranges[1]},B{a},{ranges[2]},A{a},{ranges[3]},C{a},{ranges[4]},D{a},{ranges[5]},"<="&(A{a}-$C$2)'
   m.write_formula(f'G{a}',f'=IF($A$2=-1,SUMIFS({ranges[6]},{filters}),SUMIFS({ranges[6]},{filters},{ranges[0]},$A$2))',None,eligible)
   m.write_formula(f'H{a}',f'=F{a}*100000000000+E{a}*100+ROW()',None,gain*100000000000+cash*100+a);a+=1
m.write_row('J4',['Source row','Funded','Spent cents','Net cents'],header)
for day in range(5):
 start=5+day*12;end=start+11; av=25000000
 ranked=[]
 for rr in range(start,end+1):
  f=FACE[(rr-start)//3]; bps,term=TERMS[(rr-start)%3]
  disc=f*bps//10000;cash=f-disc;gain=disc-cash*1000*term//3650000
  q=sum(r[-1] for r in data if r[1:5]==[f,day+1,bps,term] and r[5]<=day+1)
  ranked.append((gain,cash,rr,q))
 for i,(gain,cash,rr,q) in enumerate(sorted(ranked,reverse=True),start):
  x=min(q,av//cash) if gain>0 else 0;av-=x*cash
  m.write_formula(f'J{i}',f'=MATCH(LARGE($H${start}:$H${end},ROW()-{start-1}),$H${start}:$H${end},0)+{start-1}',None,rr)
  prior='0' if i==start else f'SUM(L{start}:L{i-1})'
  m.write_formula(f'K{i}',f'=IF(INDEX(F:F,J{i})<=0,0,MIN(INDEX(G:G,J{i}),INT(MAX(0,$D$2-$E$2-{prior})/INDEX(E:E,J{i}))))',None,x)
  m.write_formula(f'L{i}',f'=K{i}*INDEX(E:E,J{i})',None,x*cash)
  m.write_formula(f'M{i}',f'=K{i}*INDEX(F:F,J{i})',None,x*gain)
m.write_row('J67',['Totals']); base=scenario(data)
for col,pos in [('K',1),('L',2),('M',3)]:m.write_formula(f'{col}67',f'=SUM({col}5:{col}64)',None,sum(r[pos] for r in base))
m.freeze_panes(4,0)
w.close()
