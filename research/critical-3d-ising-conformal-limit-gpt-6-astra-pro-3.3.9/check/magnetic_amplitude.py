from fractions import Fraction as Q
from itertools import product, combinations

def model(n,edges,b):
    rows=[]
    for s in product((-1,1),repeat=n):
        p=Q(1)
        for u,v,t in edges:p*=1+t*s[u]*s[v]
        for i,x in enumerate(b):p*=1+x*s[i]
        rows.append((s,p))
    z=sum(p for s,p in rows)
    return lambda fun:sum(p*fun(s) for s,p in rows)/z

def det(a):
    if not a:return Q(1)
    return sum((-1)**j*a[0][j]*det([[r[k] for k in range(len(a)) if k!=j] for r in a[1:]]) for j in range(len(a)))

def psd(a):
    n=len(a)
    return all(det([[a[i][j] for j in ids] for i in ids])>=0 for k in range(1,n+1) for ids in combinations(range(n),k))

for name,n,edges,w,b in [
 ('dimer',2,[(0,1,Q(1,2))],[Q(1),Q(2)],[Q(1,3),Q(1,5)]),
 ('path',4,[(0,1,Q(1,3)),(1,2,Q(2,5)),(2,3,Q(1,4))],[Q(1),Q(0),Q(0),Q(2)],[Q(1,5),Q(0),Q(1,7),Q(1,3)]),
 ('square',4,[(0,1,Q(1,3)),(1,2,Q(2,5)),(2,3,Q(1,4)),(3,0,Q(1,2))],[Q(1),Q(0),Q(2),Q(0)],[Q(1,5),Q(0),Q(1,7),Q(1,3)])]:
    E=model(n,edges,[Q(0)]*n);Eh=model(n,edges,b)
    M=lambda s:sum(x*y for x,y in zip(w,s))
    V=E(lambda s:M(s)**2);F=[E(lambda s,i=i:M(s)*s[i]) for i in range(n)]
    D=[[2*F[i]*F[j]+V*E(lambda s,i=i,j=j:s[i]*s[j])-E(lambda s,i=i,j=j:M(s)**2*s[i]*s[j]) for j in range(n)] for i in range(n)]
    ratios=[]
    for i,j,t in edges:
        assert D[i][j]>=2*t*t*F[i]*F[j]
        cov=E(lambda s,i=i,j=j:M(s)**2*s[i]*s[j])-V*E(lambda s,i=i,j=j:s[i]*s[j])
        assert 0<=cov<=2*(1-t*t)*F[i]*F[j]
        ratios.append(str(D[i][j]/(2*F[i]*F[j])))
    mean=[Eh(lambda s,i=i:s[i]) for i in range(n)]
    C=[[Eh(lambda s,i=i,j=j:s[i]*s[j])-mean[i]*mean[j] for j in range(n)] for i in range(n)]
    Delta=[[E(lambda s,i=i,j=j:s[i]*s[j])-C[i][j] for j in range(n)] for i in range(n)]
    if name!='square':
        assert psd(D) and psd(Delta)
        for o in range(n):
            H=[[-(Eh(lambda s,i=i,j=j,o=o:s[o]*s[i]*s[j])-mean[o]*Eh(lambda s,i=i,j=j:s[i]*s[j])-mean[i]*Eh(lambda s,j=j,o=o:s[o]*s[j])-mean[j]*Eh(lambda s,i=i,o=o:s[o]*s[i])+2*mean[o]*mean[i]*mean[j]) for j in range(n)] for i in range(n)]
            assert psd(H)
    q=[Q(1),Q(-1)] if n==2 else [Q(1),Q(0),Q(-1),Q(0)]
    qDq=sum(q[i]*D[i][j]*q[j] for i in range(n) for j in range(n))
    print(name,{'V':str(V),'edge_prob_ratios':ratios,'signed_D4':str(qDq),'tree_PSD_checked':name!='square'})
print('one_spin_kappa6_at_mean_half',str((1-Q(1,4))*(16-120*Q(1,4)+120*Q(1,16))))
