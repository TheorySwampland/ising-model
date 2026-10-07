"""Independent finite calibration of RY. Numerical checks are not proof."""
import itertools,json,hashlib
from pathlib import Path
import numpy as np

def cube(n):return np.array(list(itertools.product((-1.,1.),repeat=n)))
def model(mu):
 n=(len(mu).bit_length()-1);x=cube(n);m=len(mu);sets=[S for d in range(n+1) for S in itertools.combinations(range(n),d)];deg=np.array([len(S) for S in sets]);F=np.array([np.prod(x[:,S],1) if S else np.ones(m) for S in sets]).T;Q,_=np.linalg.qr(np.sqrt(mu)[:,None]*F);P=[Q[:,deg==d]@Q[:,deg==d].T for d in range(n+1)];U=[Q[:,deg==d] for d in range(n+1)];C=[];B=[];Hs=[];condvars=[]
 for v in range(n):
  M=np.diag(x[:,v]);C.append(sum((P[d]@M@P[d-1] for d in range(1,n+1)),np.zeros((m,m))));B.append(sum((P[d]@M@P[d] for d in range(n+1)),np.zeros((m,m))));Iv=np.eye(m)
  for j in range(m):
   k=j^(1<<(n-v-1))
   if j>k:continue
   pp=mu[[j,k]];e=np.sqrt(pp/pp.sum());Iv[np.ix_([j,k],[j,k])]-=np.outer(e,e);condvars.append(float(4*pp.prod()/pp.sum()**2))
  Hs.append(Iv)
 H=sum(Hs,np.zeros((m,m)));K=[[C[u].T@C[v]-C[v]@C[u].T for v in range(n)] for u in range(n)];N=sum((cv@cv.T for cv in C),np.zeros((m,m)));Ls=[]
 for d in range(n):
  V=U[d];z=V.shape[1];blocks=np.block([[np.zeros((z,z)) if u==v else V.T@K[u][v]@V for v in range(n)] for u in range(n)]);Ls.append(max(0.,float(np.linalg.eigvalsh(blocks)[-1])))
 return dict(n=n,x=x,P=P,U=U,C=C,B=B,K=K,Hs=Hs,H=H,N=N,L=Ls,c=min(condvars) if condvars else 1.,gap=float(np.linalg.eigvalsh(H)[1]) if n else 1.)

def norms(a):return float(np.linalg.norm(a,2)) if a.size else 0.
records=[];rng=np.random.default_rng(90917);maxalg=maxdual=maxcoerc=0.;minharm=minpower=minreorder=1.
for trial in range(4):
 n=4;x=cube(n);z=rng.normal(size=2**n)*.4+sum(.07*(v+1)*x[:,v] for v in range(n));mu=np.exp(z-z.max());mu/=mu.sum();members=[]
 for spec in itertools.product((0,-1,1),repeat=n):
  mask=np.ones(2**n,bool);keep=[]
  for v,s in enumerate(spec):
   if s:mask&=x[:,v]==s
   else:keep.append(v)
  if not keep:continue
  p=mu[mask];p/=p.sum();a=model(p);dag=1/p;dag/=dag.sum();b=model(dag);J=np.diag(np.prod(a['x'],1));size=len(p);I=np.eye(size)
  for v in range(a['n']):
   maxalg=max(maxalg,norms(a['C'][v]@a['C'][v]),norms(a['C'][v].T@a['C'][v]+a['C'][v]@a['C'][v].T+a['B'][v]@a['B'][v]-I))
   maxdual=max(maxdual,norms(J@a['C'][v]@J-b['C'][v].T),norms(J@a['Hs'][v]@J-(I-b['Hs'][v])))
  for d in range(a['n']+1):maxdual=max(maxdual,norms(J@a['P'][d]@J-b['P'][a['n']-d]))
  for u in range(a['n']):
   for v in range(a['n']):
    maxalg=max(maxalg,norms(a['K'][u][v]-a['K'][v][u]+a['B'][u]@a['B'][v]-a['B'][v]@a['B'][u]))
  acc=0.
  for d in range(1,a['n']+1):
   acc+=1+a['L'][d-1];hi=float(np.linalg.eigvalsh(a['U'][d].T@a['N']@a['U'][d])[-1]);minreorder=min(minreorder,acc-hi)
  members.append(a)
 c0=min(a['c'] for a in members);g0=min(a['gap'] for a in members);L=[max((a['L'][r] for a in members if len(a['L'])>r),default=0.) for r in range(n)];d=np.cumsum(np.array(L)+1)/c0;lh=g0*np.cumsum(1/d);lp=[];p=1.
 for di in d:p*=di/(di-.5);lp.append(g0*(p-1))
 mh=mp=1.
 for a in members:
  for weights,is_harm in ((lh,True),(lp,False)):
   W=sum((weights[r-1]*a['P'][r] for r in range(1,a['n']+1)),np.zeros_like(a['H']));lo=float(np.linalg.eigvalsh(a['H']-W)[0]);
   if is_harm:mh=min(mh,lo)
   else:mp=min(mp,lo)
 minharm=min(minharm,mh);minpower=min(minpower,mp);records.append(dict(model=trial,members=len(members),c0=c0,g0=g0,L=L,d=d.tolist(),harmonic_weights=lh.tolist(),power_weights=lp,harmonic_min_eigen=mh,power_min_eigen=mp))
result=dict(models=records,max_algebra_error=maxalg,max_reciprocal_error=maxdual,min_reordering_margin=minreorder,min_harmonic_margin=minharm,min_power_margin=minpower,scope='Finite floating point calibration only; L/c0/g0 computed over every nonempty partial pinning of each four-spin law. No actual all-layer estimate is inferred.')
Path(__file__).with_name('reordering-reciprocal-calibration.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='models'},indent=2))
