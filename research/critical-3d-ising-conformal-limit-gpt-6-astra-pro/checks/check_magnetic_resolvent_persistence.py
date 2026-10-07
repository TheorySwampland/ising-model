"""Exact fourth-defect persistence checks; all inequalities use rational arithmetic.

Run: uv run --offline python checks/check_magnetic_resolvent_persistence.py --output <path>
Current multiplicities are summed completely. Critical applications are analytic.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import importlib.util
from itertools import product
from pathlib import Path
import json

BASELINE = '874d79e46dae54191e2227a9a500a8901da04b24'
PRIOR_HASH = '06573c7289da801781303aeacc376d2a4041e2d2ba57f1e66765a98e781098ac'
ORACLE_HASH = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def load_prior():
    base = Path(__file__).parent
    for name, digest in [('check_replica_deletion_iteration.py', PRIOR_HASH),
                         ('check_separator_contact_signature.py', ORACLE_HASH)]:
        require(hashlib.sha256((base/name).read_bytes()).hexdigest() == digest,
                'unchanged dependency before import: '+name)
    spec = importlib.util.spec_from_file_location('persistence_replica_prior', base/'check_replica_deletion_iteration.py')
    require(spec is not None and spec.loader is not None, 'prior import')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@lru_cache(None)
def parity_moments(n, edges, weights, remain):
    """Independent high-temperature source-XOR recursion, through degree eight."""
    vertices = [i for i in range(n) if remain >> i & 1]
    active = [(i,j,F(a*a-b*b,a*a+b*b)) for i,j,a,b in edges
              if remain >> i & 1 and remain >> j & 1]
    raw = defaultdict(F)
    for chosen in product((0,1), repeat=len(active)):
        boundary, mass = 0, F(1)
        for take,(i,j,t) in zip(chosen,active):
            if take:
                boundary ^= (1 << i) ^ (1 << j)
                mass *= t
        raw[boundary] += mass
    z = raw[0]
    require(z > 0, 'positive high-temperature partition')
    poly = {0:F(1)}; out = []
    for degree in range(9):
        out.append(sum((p*raw.get(a,F(0))/z for a,p in poly.items()),F(0)))
        nxt = defaultdict(F)
        for mask,mass in poly.items():
            for i in vertices:
                if weights[i]:
                    nxt[mask ^ (1 << i)] += mass*weights[i]
        poly = dict(nxt)
    return tuple(out)


def cumulant_data(m, remain):
    moments = parity_moments(m.n,m.edges,m.w,remain)
    for k in (0,2,4,6,8):
        require(moments[k] == m.moment(remain,k), 'independent parity/spin moment')
    v,mu4,mu6,mu8 = (moments[k] for k in (2,4,6,8))
    d = 3*v*v-mu4
    t = mu6-15*mu4*v+30*v**3
    eighth = mu8-28*mu6*v-35*mu4**2+420*mu4*v*v-630*v**4
    if v:
        require(d > 0 and t > 0, 'nonzero finite positive-source defect')
        require(3*t*v >= 10*d*d, 'Lee-Yang lower sixth power-sum bound')
        require(3*t*t <= 100*d**3, 'Lee-Yang upper sixth power-sum bound')
    else:
        require(d == t == eighth == 0, 'source extinction')
    return v,d,t,eighth


def above_profile(value, z):
    """Check value >= (1-sqrt(z))_+^2 without radical or float evaluation."""
    require(value >= 0 and z >= 0, 'profile domains')
    if z >= 1:
        return True
    a = 1+z-value
    return a <= 0 or a*a <= 4*z


def persistence(v,d,t,va,da):
    require(0 <= va <= v and da >= 0, 'weakening variance and defect signs')
    z = 3*t*(v-va)/(10*d*d)
    require(above_profile(da/d,z), 'optimized deterministic persistence')
    require(5*max(F(0),d-da)**2 <= 6*t*(v-va), 'one-sided square consequence')
    return z


@lru_cache(None)
def magnetic_mean(m, remain, q):
    tilted = []
    for spin,p in m.spins(remain).items():
        mag=m.magnetization(spin)
        require(mag.denominator == 1, 'integer source for rational exp-field fixture')
        tilted.append((mag,p*F(q)**int(mag)))
    z = sum((p for _,p in tilted),F(0))
    return sum((p*mag for mag,p in tilted),F(0))/z


def finite_model(prior, oracle, spec, with_current=True):
    m = prior.Model(oracle,*spec)
    data = {a:cumulant_data(m,a) for a in range(m.full+1)}
    counts = defaultdict(int)
    v,d,t,_ = data[m.full]; delta = d/(2*v*v); examples = []
    for remain,(va,da,ta,ka) in data.items():
        counts['induced_spin_parity_moment_equalities'] += 5
        z = persistence(v,d,t,va,da)
        counts['deterministic_vertex_weakenings'] += 1
        for q in (F(3,2),F(2)):
            require(magnetic_mean(m,remain,q) <= magnetic_mean(m,m.full,q),
                    'GKS magnetic derivative ordering')
            counts['magnetic_order_checks'] += 1
        if 0 < z < 1 and da < d and len(examples) < 2:
            examples.append({'remaining':remain,'V_loss':str(v-va),'D_ratio':str(da/d),'z':str(z)})
    # Source reduction and bond weakening are tested independently of vertex removal.
    weaker_sources = [tuple(max(F(0),x-1) for x in m.w),
                      tuple(x if i%2 else F(0) for i,x in enumerate(m.w))]
    for j,w in enumerate(weaker_sources):
        mm=prior.Model(oracle,m.name+'-source-'+str(j),m.n,m.edges,w)
        va,da,_,_=cumulant_data(mm,mm.full); persistence(v,d,t,va,da)
        for q in (F(3,2),F(2)):
            require(magnetic_mean(mm,mm.full,q) <= magnetic_mean(m,m.full,q),
                    'GKS ordering with changed coefficients and fields')
            counts['magnetic_order_checks'] += 1
        counts['source_weakenings'] += 1
    for j,(a,b,p,q) in enumerate(m.edges):
        for newratio in (F(1), (F(p,q)+1)/2):
            ee=list(m.edges);ee[j]=(a,b,newratio.numerator,newratio.denominator)
            mm=prior.Model(oracle,m.name+'-edge',m.n,ee,m.w)
            va,da,_,_=cumulant_data(mm,mm.full); persistence(v,d,t,va,da)
            counts['edge_weakenings'] += 1
    if not with_current:
        return {'name':m.name,'vertices':m.n,'current_scope':'not run on this graph',
                'delta':str(delta),'counts':dict(counts),'nontrivial_examples':examples}
    annealed=[]
    for remain,(va,da,ta,ka) in data.items():
        if not va:
            continue
        law=m.clusters(remain)
        ell={s:1-data[remain^s][0]/va for s in law}
        loss=sum((p*ell[s] for s,p in law.items()),F(0))
        loss2=sum((p*ell[s]**2 for s,p in law.items()),F(0))
        loss3=sum((p*ell[s]**3 for s,p in law.items()),F(0))
        ed=sum((p*data[remain^s][1] for s,p in law.items()),F(0))
        et=sum((p*data[remain^s][2] for s,p in law.items()),F(0))
        eld=sum((p*ell[s]*data[remain^s][1] for s,p in law.items()),F(0))
        require(loss == da/(2*va*va), 'original switched loss normalization')
        require(ed == da+6*va*va*loss2-ta/(2*va), 'sixth deletion balance')
        require(et+30*va*eld-60*va**3*loss3 == ta+15*da*da/va+ka/(2*va),
                'next-coefficient eighth balance')
        zbar=3*ta/(20*da*va)
        require(above_profile(ed/da,zbar), 'annealed Jensen persistence')
        require(ed <= 4*da-ta/(2*va), 'retained sixth subtraction in upper bound')
        require(ed <= da*(4-F(10,3)*loss), 'improved scalar upper envelope')
        for s in law:
            persistence(va,da,ta,data[remain^s][0],data[remain^s][1])
            counts['current_record_persistence'] += 1
        for root_fraction in (F(0),F(1,2),F(3,4)):
            prob=sum((p for s,p in law.items() if data[remain^s][1] <= root_fraction**2*da),F(0))
            require(prob <= min(F(1),zbar/(1-root_fraction)**2), 'actual rare-defect-destruction bound')
            counts['one_step_destruction_bounds'] += 1
        counts['sixth_eighth_and_annealed_checks'] += 1
        if remain == m.full:
            annealed.append({'ED_over_D':str(ed/da),'Jensen_parameter':str(zbar),
                             'eighth_identity':True,'current_records':len(law)})
    # Track the EVER-hit event: D_j itself is not assumed monotone.
    histories={(m.full,(False,False)):F(1)}; levels=(F(1,2),F(3,4)); it=[]
    for step in range(m.n+2):
        hit=[sum((p for (_,flag),p in histories.items() if flag[i]),F(0)) for i in range(2)]
        meanloss=sum((p*(1-data[a][0]/v) for (a,_),p in histories.items()),F(0))
        b=F(2,3)*(4**step-1)*delta
        require(meanloss <= min(F(1),b), 'unchanged previous variance horizon')
        for i,q in enumerate(levels):
            budget=F(4**step-1)*t/(10*d*v*(1-q)**2)
            require(hit[i] <= min(F(1),budget), 'ever-hit defect-destruction budget')
            counts['sequential_ever_hit_bounds'] += 1
        it.append({'step':step,'mean_loss':str(meanloss),'ever_hit_half_squared':str(hit[0])})
        nxt=defaultdict(F)
        for (a,flags),p in histories.items():
            for s,q in m.clusters(a).items():
                child=a^s
                flags2=tuple(flags[i] or data[child][1] <= levels[i]**2*d for i in range(2))
                nxt[(child,flags2)]+=p*q
        histories=dict(nxt)
        require(sum(histories.values(),F(0)) == 1, 'actual deletion history probability')
    return {'name':m.name,'vertices':m.n,'delta':str(delta),'counts':dict(counts),
            'nontrivial_examples':examples,'annealed':annealed,'iteration':it}


def scalar_checks():
    count=0
    for roots in ((F(1,7),),(F(1,9),F(2,9)),(F(1,30),F(1,3),F(2,5)),(F(1,100),)*8):
        for gaussian in (F(0),F(1,3)):
            v=2*(gaussian+sum(roots,F(0)));d=12*sum((r*r for r in roots),F(0))
            t6=240*sum((r**3 for r in roots),F(0))
            for t in (F(1,10),F(1),F(3)):
                exact=2*gaussian*t+sum((2*r*t/(1+r*t*t) for r in roots),F(0))
                require(v*t-d*t**3/6 <= exact <= v*t-d*t**3/(6*(1+t6*t*t/(20*d))),
                        'paired-product resolvent Jensen sandwich')
                count+=1
    for q in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
        for x in (F(1,10),F(1,3),F(1),F(4)):
            difference=(1-q)**2-(1/(1+x)-q*q/x)
            require(difference == ((1-q)*x-q)**2/(x*(1+x)), 'optimizing-square identity')
            count+=1
    return {'rational_identities':count,'scope':'Finite paired products are algebra tests, not asserted Ising laws.'}


def sharp_family():
    out=[]
    for k in (2,3,5,10,30,100):
        v=F(k*k*(k+1));d=F(2*k**3*(k+1));t=F(16*(k**6+k**3))
        va=F(k**3);da=2*va;delta=d/(2*v*v);ell=1-va/v;prob=F(1,k+1)
        require(delta == F(1,k*(k+1)) and ell == prob and da/d == prob,
                'independent heavy-source exact formulas')
        persistence(v,d,t,va,da)
        require(ell*ell/delta == F(k,k+1), 'sharp square-root loss and probability order')
        out.append({'k':k,'spins':k**3+1,'delta':str(delta),'heavy_deletion_probability':str(prob),
                    'remaining_D_ratio':str(da/d),'squared_probability_over_delta':str(prob*prob/delta)})
    return out


def moment_relaxation():
    out=[]
    for n in (4,16,64,256):
        v=F(1);d=F(2,n);t=F(16,n*n);eighth=F(-272,n**3)
        loss=F(1,n);ed=(1-loss)*F(8,n);et=(1-loss)*F(256,n*n)
        require(loss == d/2, 'artificial first loss')
        require(ed == d+6*loss-t/2, 'artificial exact sixth balance')
        discrepancy=et-60*loss-(t+15*d*d+eighth/2)
        require(discrepancy == -F(60*(n-1)*(n-2),n**3) and discrepancy < 0,
                'eighth identity rejects artificial dynamics')
        out.append({'n':n,'ED_over_D':str(ed/d),'eighth_balance_residual':str(discrepancy)})
    survival=F(1)
    for m in range(1,8):
        survival*=1-F(1,4**m)
        require(1-survival >= F(1,4), 'moment-only extinction at logarithmic horizon')
    return {'state_check':out,'scope':'NOT actual deletion: source weights reset on survival.',
            'eighth_identity_rejects_relaxation':True}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();prior=load_prior();oracle=prior.load_oracle()
    specs=[('single',1,[],[1]),('independent-unequal',4,[],[1,2,1,0]),
           ('edge',2,[(0,1,2,1)],[1,1]),
           ('unequal-path',4,[(0,1,2,1),(1,2,3,2),(2,3,3,1)],[1,0,2,1]),
           ('hidden-square',4,[(0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,3,1)],[1,0,2,1]),
           ('five-cycle',5,[(0,1,2,1),(1,2,2,1),(2,3,3,2),(3,4,2,1),(4,0,3,2)],[1,1,0,1,2]),
           ('K4',4,[(i,j,2,1) for i in range(4) for j in range(i+1,4)],[1,1,1,1]),
           ('zero-edge',4,[(0,1,1,1),(1,2,3,2),(2,3,2,1)],[1,0,1,2])]
    result=[finite_model(prior,oracle,spec) for spec in specs]
    cube=[(i,i^(1<<k),2,1) for i in range(8) for k in range(3) if not i>>k&1]
    result.append(finite_model(prior,oracle,('full-cube',8,cube,[1]*8),False))
    totals=defaultdict(int)
    for item in result:
        for k,n in item['counts'].items():totals[k]+=n
    report={'unit':'Ising 3.3.1','baseline':BASELINE,
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'dependency_sha256':{'replica':PRIOR_HASH,'current':ORACLE_HASH},
            'models':result,'totals':dict(totals),'scalar_algebra':scalar_checks(),
            'heavy_source_calibration':sharp_family(),'moment_only_countercheck':moment_relaxation(),
            'scope':'Exact finite checks. The critical microscopic-hole result is analytic, not simulated.',
            'negative_control':['No deterministic upper D monotonicity is assumed.',
              'The sequential ever-hit flag is not replaced by the final defect.',
              'Artificial resets are not current deletion and fail the eighth identity.',
              'The full cube is spin/parity verification only, not raw-current enumeration.']}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(totals),sort_keys=True))


if __name__=='__main__':
    main()
