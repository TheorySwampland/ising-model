"""Exact regression for a connected, bounded-degree Ising calibration family.

Run: uv run --offline python checks/check_tree_chain_excess.py
No critical simulation, Gaussian quadrature, or finite test used as a CLT proof.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from itertools import combinations, product
import json
from math import comb, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
T = Q(7, 8)
VSTAR = T*T/(2*T*T-1)
BSTAR = VSTAR + 2*T/(1-T)
RHO = (1+T)/(1-T)
ROWDEF = 4*T*T/((1-T)**2*(1-T*T))
CORRECTION = BSTAR*ROWDEF
SPAN_SUM = 1+12*T*(1+T)/(1-T)**3+2*T/(1-T)
CUMULANT_BOUND = 2*VSTAR*VSTAR*SPAN_SUM
SPECTRAL_FLOOR = (1/(2*T*T)-Q(1,2))/BSTAR
COUNTS = Counter()


def require(ok, what):
    if not ok:
        raise AssertionError(what)


def moments(h, degree=6):
    """Root-plus leaf sum, divided by (2t)^h; exact branching recursion."""
    mu = [Q(1)] * (degree + 1)
    for _ in range(h):
        mu = [sum(Q(comb(r, j)) * T ** (j % 2 + (r-j) % 2)
                  * mu[j] * mu[r-j] for j in range(r+1)) / (2*T)**r
              for r in range(degree+1)]
    return mu


def chain_moments(h, k, degree=4):
    mu = moments(h, degree)
    old = [[Q(int(r == 0 and parity == 0)) for r in range(degree+1)]
           for parity in range(2)]
    for _ in range(k):
        new = [[Q(0)]*(degree+1) for _ in range(2)]
        for parity in range(2):
            for r in range(degree+1):
                new[parity][r] = sum(Q(comb(r,j))*mu[j]*T**((parity+j)%2)
                                     *old[(parity+j)%2][r-j] for j in range(r+1))
        old = new
    return old[0]


def graph(h, k):
    edges = [(j, j+1) for j in range(k-1)]
    groups = []
    count = k
    for root in range(k):
        level = [root]
        for _ in range(h):
            nxt = []
            for parent in level:
                for _ in range(2):
                    edges.append((parent,count)); nxt.append(count); count += 1
            level = nxt
        groups.append(level)
    leaves = [x for group in groups for x in group]
    return count, edges, groups, leaves


class LeafLaw:
    def __init__(self, h, k):
        self.h, self.k = h, k
        n, edges, groups, leaves = graph(h,k)
        self.n, self.edges, self.leaves = n, edges, leaves
        self.m = len(leaves)
        positions = {x:i for i,x in enumerate(leaves)}
        self.groups = [[positions[x] for x in group] for group in groups]
        degree = Counter(x for edge in edges for x in edge)
        require(max(degree.values(), default=0) <= 4 and len(edges) == n-1, 'tree degree/connectivity')
        adj = [[] for _ in range(n)]
        for a,b in edges:
            adj[a].append(b); adj[b].append(a)
        parent = [-1]*n; order = [0]; parent[0]=0
        for a in order:
            for b in adj[a]:
                if parent[b] == -1:
                    parent[b]=a; order.append(b)
        require(len(order)==n, 'connected')
        self.parent,self.order = parent,order
        self.raw = {}
        self.spins = list(product((-1,1),repeat=self.m))
        # Independent full Gibbs enumeration, not the tree parity formula.
        atoms = Counter()
        for s in product((-1,1),repeat=n):
            weight = prod(8+7*s[a]*s[b] for a,b in edges)
            atoms[tuple(s[x] for x in leaves)] += weight
        self.z=sum(atoms.values()); self.weights=[atoms[s] for s in self.spins]
        require(self.z == 2*16**(n-1), 'tree partition normalization')
        for mask in range(1 << self.m):
            value=Q(sum(p*prod(s[i] for i in range(self.m) if mask>>i&1)
                        for s,p in zip(self.spins,self.weights)),self.z)
            require(value==self.tree_moment(mask),'Gibbs/tree independent moment check')
            self.raw[mask]=value
            COUNTS['independent_gibbs_leaf_moments']+=1
        self.G=[[self.moment(i,j) for j in range(self.m)] for i in range(self.m)]
        self.F=[sum(row) for row in self.G]
        self.V=sum(self.F)
        a=(2*T)**h; lam=(2*T*T)**h; v=moments(h)[2]
        b=v+2*sum((1-Q(d,k))*T**d for d in range(1,k))
        require(self.V==k*a*a*b,'total variance formula')
        for j, group in enumerate(self.groups):
            row=lam*(v+sum(T**abs(j-l) for l in range(k) if l!=j))
            require(all(self.F[i]==row for i in group),'leaf covariance row')
        xs=[sum(s)/a for s in self.spins]
        cm=chain_moments(h,k)
        for r in range(5):
            require(Q(sum(p*x**r for p,x in zip(self.weights,xs)),self.z)==cm[r],
                    'independent marked-chain moment')
            COUNTS['marked_chain_moments']+=1
        self.b,self.a,self.lam=b,a,lam
        COUNTS['finite_models']+=1

    def tree_moment(self, mask):
        if mask.bit_count()%2: return Q(0)
        parity=[0]*self.n
        for i,x in enumerate(self.leaves): parity[x]=(mask>>i)&1
        exponent=0
        for x in reversed(self.order[1:]):
            exponent+=parity[x]; parity[self.parent[x]]^=parity[x]
        return T**exponent

    def moment(self,*indices):
        mask=0
        for i in indices: mask ^= 1<<i
        return self.raw[mask]

    def minus_fourth(self,i,a,b,c):
        return (self.G[i][a]*self.G[b][c]+self.G[i][b]*self.G[a][c]
                +self.G[i][c]*self.G[a][b]-self.moment(i,a,b,c))


def solve(a,b):
    n=len(b); c=[list(row)+[v] for row,v in zip(a,b)]
    for i in range(n):
        pivot=next(j for j in range(i,n) if c[j][i])
        c[i],c[pivot]=c[pivot],c[i]
        p=c[i][i]; c[i]=[x/p for x in c[i]]
        for j in range(n):
            if j!=i:
                p=c[j][i]; c[j]=[x-p*y for x,y in zip(c[j],c[i])]
    out=[row[-1] for row in c]
    require(all(sum(row[j]*out[j] for j in range(n))==v for row,v in zip(a,b)), 'normal equations')
    return out


def channel_check(law,r):
    m=law.m; q=r*r; h,k=law.h,law.k; n=2**h
    G,F,V=law.G,law.F,law.V
    R=[[(1-q)*int(i==j)+q*G[i][j] for j in range(m)] for i in range(m)]
    u=[1-q+q*f for f in F]
    lin=solve(R,[r*f for f in F])
    alpha=q*V/m; c=1-q+alpha
    L3=sum(law.minus_fourth(i,a,b,d) for group in law.groups
           for a,b,d in product(group,repeat=3) if len({a,b,d})==3 for i in range(m))
    mu=moments(h); v=mu[2]; Dh=3*v*v-mu[4]
    local_dist=law.a**4*Dh-6*n*(law.lam*v)**2+4*n*law.lam*v
    require(L3>=k*local_dist>=0,'local/global contact-corrected defects')
    Aj=n*(1-q)+q*law.a**2*v
    out_total=Q(0); N=Q(0); Nu=Q(0); cross=Q(0); Hvar=Q(0)
    for y in law.spins:
        # Weights proportional to the complete actual binary record probability.
        ws=[p*prod(r.denominator+r.numerator*s[i]*y[i] for i in range(m))
            for p,s in zip(law.weights,law.spins)]
        z=sum(ws); py=Q(z,law.z*(2*r.denominator)**m)
        post=Q(sum(p*sum(s) for p,s in zip(ws,law.spins)),z)
        postu=sum(Q(p,z)*sum(u[i]*s[i] for i in range(m)) for p,s in zip(ws,law.spins))
        ell=sum(lin[i]*y[i] for i in range(m)); ellu=r*sum(F[i]*y[i] for i in range(m))
        H=sum(sum(y[i] for i in group)**3-3*Aj*sum(y[i] for i in group) for group in law.groups)
        N+=py*(post-ell)**2; Nu+=py*(postu-ellu)**2
        cross+=py*(postu-ellu)*H; Hvar+=py*H*H; out_total+=py
        COUNTS['complete_binary_records']+=1
    require(out_total==1,'record normalization')
    require(cross==-r**3*(1-q)*L3,'sum of local cubic witness identities')
    require(Nu*Hvar>=q**3*(1-q)**2*L3**2,'full-record Cauchy certificate')
    require(Hvar<=18*RHO*k*n**3*(1+alpha)**3,'correlated local score variance')
    diff=[x-c for x in u]
    diffvar=sum(diff[i]*G[i][j]*diff[j] for i in range(m) for j in range(m))
    require(diffvar<=CORRECTION*alpha**2*V/k,'asymptotically scalar correction')
    # Triangle inequality without square roots, tested via the exact covariance cross term.
    require((Nu+c*c*N-diffvar)**2<=4*c*c*Nu*N or Nu+c*c*N<=diffvar,
            'projection contraction triangle')
    COUNTS['finite_channel_witnesses']+=1
    return {'depth':h,'blocks':k,'vertices':law.n,'leaves':m,'q':str(q),
            'normalized_nonlinear_excess':str(N/V),'cubic_covariance':str(cross)}


def large_recursions():
    for h in list(range(33))+[64,128,256]:
        mu=moments(h); v=mu[2]; e=3*v-mu[3]; d=3*v*v-mu[4]
        require(v==VSTAR+(1-VSTAR)/(2*T*T)**h,'closed second moment')
        require(1<=v<=VSTAR and e>=2 and d>=2,'uniform branch bounds')
        if h>=4:
            require(d-6*v*v/Q(2**h)+4*v/(2*T)**(2*h)>=1,'retained local defect')
        if h:
            old=moments(h-1); eo=3*old[2]-old[3]; do=3*old[2]**2-old[4]
            require(e==eo/(4*T*T)+Q(3,2),'third response recursion')
            require(d==do/(8*T**4)+eo/(2*T*T)+Q(3,4),'fourth defect recursion')
        COUNTS['exact_depth_recursions']+=1
    for h in [1,2,7,12,24]:
        v=moments(h)[2]
        for k in [1,2,3,8,16,64]:
            mm=chain_moments(h,k); d=3*mm[2]**2-mm[4]
            b=v+2*sum((1-Q(j,k))*T**j for j in range(1,k))
            require(mm[2]==k*b and 0<=d<=CUMULANT_BOUND*k,'uniform global cumulant bound')
            sj=[sum(T**abs(i-j) for j in range(k) if i!=j) for i in range(k)]
            sb=sum(sj)/k
            require(sum((s-sb)**2 for s in sj)<=ROWDEF,'boundary row defect')
            require(b<=BSTAR,'source susceptibility constant')
            # Compression to normalized block-constant leaf vectors is lambda*((v-1)I+Toeplitz).
            require((v-1)/b>=SPECTRAL_FLOOR,'k-mode spectral lower bound')
            COUNTS['exact_chain_length_checks']+=1
    r=2*T**4
    row_bound=1+Q(1,2)*r/(r-1)+2*T*T/(1-T*T)
    require(r>1 and 2*r==(2*T*T)**2, 'bubble/HS exponent identity')
    return str(row_bound)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    examples=[]
    for h,k in [(0,1),(0,3),(1,1),(1,2),(1,3),(2,1),(2,2)]:
        law=LeafLaw(h,k)
        for r in (Q(1,3),Q(1,2)):
            item=channel_check(law,r)
            if h==2 and k==2: examples.append(item)
    B=large_recursions()
    note=ROOT/'work/mesoscopic-nonlinearity-obstruction.md'
    result={'all_listed_checks_passed':True,'arithmetic':'Exact integers and rational probabilities; no floating root, eigenvalue, or Gaussian integration.',
            'counts':dict(sorted(COUNTS.items())), 'examples':examples,
            'squared_correlation_row_upper_coefficient':B,
            'parameters':{'edge_tanh':str(T),'v_star':str(VSTAR),'b_star':str(BSTAR),'rho':str(RHO),'spectral_floor':str(SPECTRAL_FLOOR)},
            'asymptotic_lower_formula':'alpha^3 / (270*(525/34)^4*(1+alpha)^5)',
            'guards':['The graph is a connected homogeneous tree of maximum degree four, NOT the cubic critical lattice.',
                      'The susceptibility is V divided by the number of observed leaves, NOT chi_N of Z^3.',
                      'Bounded-degree/weak-channel Gaussian aggregation does not imply vanishing complete nonlinear prediction.',
                      'Squared Hilbert-Schmidt norm of G/chi is comparable to k, while the bubble/chi ratio vanishes; no contradiction to the prior HS theorem.'],
            'proof_sha256':hashlib.sha256(note.read_bytes()).hexdigest() if note.exists() else None,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'Finite identities and recurrences only. Uniform CLT and all-size lower bounds use the written proof; no critical theorem, independent-agent or formal certification.'}
    text=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(text)
    else: print(text,end='')

if __name__=='__main__': main()
