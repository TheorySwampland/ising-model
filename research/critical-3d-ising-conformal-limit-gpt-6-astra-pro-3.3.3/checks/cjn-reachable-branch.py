from itertools import product
from math import factorial
from pathlib import Path
import json,hashlib

def partitions(xs):
 if not xs:
  yield [];return
 x,*rest=xs
 for p in partitions(rest):
  yield [(x,)]+p
  for i in range(len(p)):yield p[:i]+[(x,)+p[i]]+p[i+1:]

def count(edges,restrictions):
 A={0,1,2,3};u=0;v=4;rows=[]
 for P in partitions(sorted(A)):
  if any(len(x)%2 for x in P):continue
  p=len(P)
  for qi,Q in enumerate(P):
   blocks=sorted([set(B) for j,B in enumerate(P) if j!=qi],key=lambda x:sorted(x))
   targets=blocks+[set(Q)^{u,v}]+[set() for _ in range(3-p)]
   for colors in product(range(3),repeat=len(edges)):
    if any(colors[i]==colors[j] for i,j in restrictions):continue
    src=[set(),set(),set()]
    for (a,b),c in zip(edges,colors):src[c]^={a};src[c]^={b}
    if src!=targets:continue
    seen={u}
    while True:
     z=set(seen)
     for (a,b),c in zip(edges,colors):
      if c in(p-1,p):
       if a in seen:z.add(b)
       if b in seen:z.add(a)
     if z==seen:break
     seen=z
    if v in seen:continue
    rows.append(dict(Q=sorted(Q),p=p,colors=colors,weight=(-1)**(p-1)*factorial(p-1)))
 return dict(R=sum(x['weight'] for x in rows),partitions=rows)
E=[(1,2),(3,4),(3,1),(1,0),(0,2),(2,3)]
F=[(0,2),(0,3),(0,4),(0,5)]
res={'edges':E,'restrictions':F,'prefixes':[count(E,F[:i]) for i in range(5)]}
assert [r['R'] for r in res['prefixes']]==[-12,-5,-1,0,1]
assert [len(r['partitions']) for r in res['prefixes']]==[18,9,3,2,1]
assert res['prefixes'][-1]['partitions'][0]['colors']==(0,0,2,2,2,2)
p=Path(__file__).with_name('cjn-reachable-branch-results.json');p.write_text(json.dumps(res,indent=2)+'\n')
print([(r['R'],len(r['partitions'])) for r in res['prefixes']])
for p in [Path(__file__),p]:
 b=p.read_bytes();print(p.name,len(b),b.count(b'\n'),hashlib.sha256(b).hexdigest())
