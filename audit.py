from collections import defaultdict
import argparse,json
import numpy as np
SEED=17012
# Cohorts share identical face and terms. Day means business day within approval decision week.
FACE=[45000,85000,125000,225000]
TERMS=[(100,21),(175,31),(225,41)] # basis points; days otherwise unpaid
def corpus():
 weekly=[]
 for week in range(60):
  rng=np.random.default_rng(SEED+week)
  dept=rng.integers(0,4,100000); face=rng.integers(0,4,100000)
  window=rng.integers(1,6,100000); terms=rng.integers(0,3,100000)
  ready=rng.integers(0,7,100000)
  # Periodic congestion for department 0 and quarter-end, not repeated random streams.
  ready=np.minimum(8,ready+((dept==0)&(week%4==3))+(week%13==12))
  code=((((dept*4+face)*5+window-1)*3+terms)*9+ready)
  counts=np.bincount(code,minlength=2160)
  assert counts.sum()==100000
  groups=[]
  for k in np.flatnonzero(counts):
   i=int(k); a=i%9;i//=9;t=i%3;i//=3;w=i%5+1;i//=5;f=i%4;g=i//4
   groups.append([g,FACE[f],w,*TERMS[t],a,int(counts[k])])
  assert sum(g[1]*g[-1] for g in groups)==int(np.take(FACE,face).sum())
  weekly.append(groups)
 return weekly
def scenario(rows,dept=-1,rate=1000,delay=0,cap=25000000,reserve=0):
 out=[]
 for w in range(1,6):
  hold=0; avail=max(0,cap-reserve); n=spent=net=0;candidates=[]
  for d,f,win,bps,term,a,q in rows:
   if (dept!=-1 and d!=dept) or win!=w:continue
   if a+delay>win:hold+=q;continue
   disc=f*bps//10000; cash=f-disc
   cost=cash*rate*term//3650000; margin=disc-cost
   if margin>0:candidates.append((margin,cash,q))
  for margin,cash,q in sorted(candidates,reverse=True):
   x=min(q,avail//cash);avail-=x*cash;n+=x;spent+=x*cash;net+=x*margin
  out.append([w,n,spent,net,hold])
 return out
def main():
 w=corpus(); print('Facts',sum(row[-1] for group in w for row in group))
 for args in ({},{'delay':2},{'dept':0,'rate':1700,'cap':16000000,'reserve':2000000}):
  print(args,scenario(w[59],**args))
 with open('data.js','w') as f:f.write('window.cohorts='+json.dumps(w[48:],separators=(',',':'))+';')
 with open('subset.json','w') as f:json.dump(w[59],f,separators=(',',':'))
if __name__=='__main__':main()
