from itertools import product
from math import factorial
from pathlib import Path
import json, hashlib

def partitions(xs):
 if not xs:
  yield []
  return
 x,*rest=xs
 for p in partitions(rest):
  yield [(x,)]+p
  for i in range(len(p)):
   yield p[:i]+[(x,)+p[i]]+p[i+1:]

def count(edges,restrictions,marked=(0,1,2,3),u=0,v=4):
 k=len(marked)//2; out=[]; total=0
 for P in partitions(list(marked)):
  if any(len(x)%2 for x in P): continue
  p=len(P)
  for qi,Q in enumerate(P):
   blocks=sorted([set(B) for j,B in enumerate(P) if j!=qi], key=lambda x:sorted(x))
   targets=blocks+[set(Q)^{u,v}]+[set() for _ in range(k+1-p)]
   for colors in product(range(k+1),repeat=len(edges)):
    if any(colors[a]==colors[b] for a,b in restrictions):continue
    src=[set() for _ in range(k+1)]
    for (a,b),c in zip(edges,colors): src[c]^={a};src[c]^={b}
    if src!=targets:continue
    reachable={u}
    while True:
     more=set(reachable)
     for (a,b),c in zip(edges,colors):
      if c in (p-1,p):
       if a in reachable:more.add(b)
       if b in reachable:more.add(a)
     if more==reachable:break
     reachable=more
    if v in reachable:continue
    weight=(-1)**(p-1)*factorial(p-1)
    total+=weight
    out.append(dict(P=[sorted(x) for x in P],Q=sorted(Q),colors=list(colors),weight=weight))
 return dict(R=total,signed_R=(-1)**(k-1)*total,partitions=out)
base=[(0,1),(0,2),(4,3),(0,4),(0,4)]
sub=[(0,1),(0,2),(4,3),(0,5),(5,4),(0,6),(6,4)]
h2=base[:3]
results={
 'conventions':{'marked':[0,1,2,3],'u':0,'v':4,'base_edges':base,'subdivision_edges':sub},
 'base_unrestricted':count(base,[]),
 'base_remark3':count(base,[(3,0),(4,1)]),
 'subdivision_unrestricted':count(sub,[]),
 'subdivision_admissible_restrictions':count(sub,[(3,0),(5,1)]),
 'H2_asymmetric_restriction':count(h2,[(0,2)])}
assert results['base_unrestricted']['R']==results['subdivision_unrestricted']['R']==-2
assert results['base_remark3']['R']==results['subdivision_admissible_restrictions']['R']==1
q=results['H2_asymmetric_restriction']['partitions']
results['Eq90_branch_sums']={
 'j2_in_Q_j3_out':sum(x['weight'] for x in q if 1 in x['Q'] and 2 not in x['Q']),
 'j3_in_Q_j2_out':sum(x['weight'] for x in q if 2 in x['Q'] and 1 not in x['Q'])}
p=Path(__file__).with_name('cjn-special-graph-results.json')
p.write_text(json.dumps(results,indent=2)+'\n')
for name,r in results.items():
 if isinstance(r,dict) and 'R' in r:print(name,r['R'],r['signed_R'],len(r['partitions']))
print('Eq90',results['Eq90_branch_sums'])
for p in [Path(__file__),p]:
 b=p.read_bytes();print(p.name,len(b),b.count(b'\n'),hashlib.sha256(b).hexdigest(),hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
