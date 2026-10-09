"""One exact square-with-leaf fixture: full currents, spins and original NS law."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import json

N=5
EDGES=((0,1),(1,2),(2,3),(3,0),(0,4))
E=len(EDGES); FULL=(1<<E)-1; T=F(3,5)
W=(F(1),F(2),F(3,2),F(1,3),F(4,5))
ES=tuple((1<<a)^(1<<b) for a,b in EDGES)
EVEN=tuple(a for a in range(1<<N) if a.bit_count()%2==0)

def boundary(mask):
 s=0
 for e in range(E):
  if mask>>e&1:s^=ES[e]
 return s

def components(mask):
 unseen=(1<<N)-1; out=[]
 while unseen:
  seed=unseen&-unseen; c=seed
  while True:
   z=c
   for e,(a,b) in enumerate(EDGES):
    if mask>>e&1 and c&ES[e]:z|=ES[e]
   if z==c:break
   c=z
  out.append(c);unseen&=~c
 return tuple(out)

@lru_cache(None)
def partition(mask):
 z=[F(0) for _ in range(1<<N)]
 for bits in range(1<<E):
  if bits&~mask==0:z[boundary(bits)]+=T**bits.bit_count()
 return tuple(z)

def g(mask,s):
 z=partition(mask);return z[s]/z[0]

@lru_cache(None)
def variance(mask):
 return sum(W[a]*W[b]*g(mask,(1<<a)^(1<<b)) for a in range(N) for b in range(N))

spin_z=F(0);spin_g=[F(0) for _ in range(1<<N)];v=F(0);four=F(0)
for spins in product((-1,1),repeat=N):
 weight=F(2)**sum(spins[a]*spins[b] for a,b in EDGES)
 x=sum(w*s for w,s in zip(W,spins));spin_z+=weight;v+=weight*x*x;four+=weight*x**4
 for a in EVEN:
  value=1
  for i in range(N):
   if a>>i&1:value*=spins[i]
  spin_g[a]+=weight*value
spin_g=[x/spin_z for x in spin_g];v/=spin_z;four/=spin_z
assert v==variance(FULL)
for a in EVEN:assert spin_g[a]==g(FULL,a)
delta=(3*v*v-four)/(2*v*v);c=3-2*delta

# Each edge sums all integer counts into five (parity1,parity2,support) classes.
# exp(J)=2: 16 times their weights are 16,9,15,15,9.
classes=((0,0,0,16),(0,0,1,9),(0,1,1,15),(1,0,1,15),(1,1,1,9))
mass={d:0 for d in EVEN}; feasible={(d,a):0 for d in EVEN for a in EVEN}
accepted=0
for states in product(range(5),repeat=E):
 s1=s2=support=0;weight=1
 for e,k in enumerate(states):
  p1,p2,on,wt=classes[k];weight*=wt
  if p1:s1^=ES[e]
  if p2:s2^=ES[e]
  if on:support|=1<<e
 if s2:continue
 accepted+=1;mass[s1]+=weight;comps=components(support)
 for a in EVEN:
  if all((a&cc).bit_count()%2==0 for cc in comps):feasible[s1,a]+=weight
m0=mass[0]
for d in EVEN:
 assert F(mass[d],m0)==spin_g[d]
 for a in EVEN:assert F(feasible[d,a],m0)==spin_g[a]*spin_g[a^d]
minor_cases=0
for a,b,cc in product(EVEN,repeat=3):
 d=b^cc
 determinant=spin_g[a]*spin_g[a^d]-spin_g[a^b]*spin_g[a^cc]
 vacuum=spin_g[d]-spin_g[b]*spin_g[cc]
 assert determinant==F(feasible[d,a]-feasible[d,a^b],m0)
 assert vacuum==F(mass[d]-feasible[d,b],m0)
 assert abs(determinant)<=vacuum
 minor_cases+=1

@lru_cache(None)
def local(mask,s,e):
 minus=mask^(1<<e);u,ve=EDGES[e]
 comp=next(cc for cc in components(mask) if cc>>u&1)
 if not any((cc>>u&1) and (cc>>ve&1) for cc in components(minus)):return None
 gamma=g(minus,ES[e]);source=g(mask,s&comp)
 aa=g(minus,s);bb=g(minus,s^ES[e]);p=T*bb/(aa+T*bb)
 weighted=F(0);cases=0;nontrivial_outside_paid=0
 for x,y in product(range(N),repeat=2):
  xy=(1<<x)^(1<<y);ap=g(minus,s^xy);bp=g(minus,s^xy^ES[e])
  if ap+T*bp==0:continue
  r=(ap+T*bp)/(aa+T*bb);q=T*bp/(ap+T*bp)
  drop=g(mask,xy)-g(minus,xy)
  cost=source*source*r*abs(q-p)
  assert cost<=drop/(1+T*gamma)
  weighted+=W[x]*W[y]*cost;cases+=1
  if s&comp not in (0,ES[e]) and cost:nontrivial_outside_paid+=1
 return weighted,cases,nontrivial_outside_paid

joint_mass=F(0);mean_loss=F(0);raw_account=F(0);atoms=0;prefix_checks=0;new_sector_terms=0
z0=partition(FULL)[0]
for a,b in product(range(N),repeat=2):
 initial=(1<<a)^(1<<b)
 for bits1 in range(1<<E):
  if boundary(bits1)!=initial:continue
  for bits2 in range(1<<E):
   if boundary(bits2):continue
   probability=W[a]*W[b]/v*T**(bits1.bit_count()+bits2.bit_count())/(z0*z0)
   joint_mass+=probability;atoms+=1;mask=FULL;s1=initial;s2=0;score=F(0)
   while s1 or s2:
    charges=s1|s2;origin=(charges&-charges).bit_length()-1
    edge=next(e for e,ends in enumerate(EDGES) if mask>>e&1 and origin in ends)
    loc=local(mask,s1,edge)
    if loc is not None:
     score+=loc[0];prefix_checks+=loc[1];new_sector_terms+=loc[2]
    if bits1>>edge&1:s1^=ES[edge]
    if bits2>>edge&1:s2^=ES[edge]
    mask^=1<<edge
   mean_loss+=probability*(1-variance(mask)/v)
   raw_account+=probability*score/v
assert joint_mass==1
assert mean_loss<=delta
assert raw_account<=mean_loss
assert new_sector_terms>0

def rat(x):return f'{x.numerator}/{x.denominator}'
report={'status':'PASS','fixture':'one square plus pendant leaf; all exp(J)=2; five positive nonuniform source weights',
 'vertices':N,'edges':[list(e) for e in EDGES],'source_weights':[rat(x) for x in W],
 'spin_states':2**N,'compressed_double_current_states':5**E,'accepted_second_vacuum_states':accepted,
 'all_even_source_switching_identities':len(EVEN)**2,'absolute_minor_cases':minor_cases,
 'original_ordered_source_parity_atoms':atoms,'NS_target_local_checks_with_multiplicity':prefix_checks,
 'nonzero_terms_outside_empty_or_queried_edge_source_classes':new_sector_terms,
 'V':rat(v),'delta':rat(delta),'c':rat(c),'l':rat(mean_loss),
 'Q_mean_source_squared_weighted_local_TV':rat(raw_account/c),'l_over_c':rat(mean_loss/c),
 'math_scope':'One fixed exact finite fixture. Current counts summed analytically, no truncation. Direct spins check source correlations; full original source mixture and unchanged NS policy check actual weighted cost. No asymptotic/critical-frequency inference and no parameter scan.'}
out=Path(__file__).with_name('source-weighted-payment-checks.json')
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
