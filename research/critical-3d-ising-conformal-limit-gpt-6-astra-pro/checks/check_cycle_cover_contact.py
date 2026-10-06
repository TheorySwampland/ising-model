"""Exact checks for common-source contact on a cycle via its periodic cover.

Run: uv run --offline python checks/check_cycle_cover_contact.py --output <path>
The pinned oracle supplies independent spin and untruncated current-class sums.
Finite checks are not certification of the periodic-limit argument or of 3D CFT.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path
import check_source_fan_lifting as base

BASE_SHA256 = 'e7fa77a12fdc325e2965eb54a20fea9c97ef31f737eea0c69755e2e254d3855c'
require = base.require
prod = base.prod


def source_law(model, w):
    model.currents()
    V = sum((p * sum(x*s for x,s in zip(w,sigma))**2 for sigma,p in model.spins()), F(0))
    fourth = sum((p * sum(x*s for x,s in zip(w,sigma))**4 for sigma,p in model.spins()), F(0))
    delta = (3*V*V-fourth)/(2*V*V)
    law = defaultdict(F)
    pairs = []
    for a,wa in enumerate(w):
        for b,wb in enumerate(w):
            bd = model.boundary((a,b))
            if not wa*wb or not model.zs.get(bd,0): continue
            pp = wa*wb*F(model.zs[bd],model.zs[0])/V
            pairs.append(((a,b),pp))
            for mask,p in model.rootlaw((a,b)).items(): law[mask] += pp*p
    require(sum(law.values()) == 1, 'source-averaged augmented normalization')
    theta = sum((p*q for a,p in law.items() for b,q in law.items() if a&b),F(0))
    physical = F(0)
    fixed = 0
    for (a,b),pa in pairs:
        for (c,d),pc in pairs:
            bd1,bd2=model.boundary((a,b)),model.boundary((c,d))
            ar=model.double_support(bd1,bd2)
            num=sum(z for mask,z in enumerate(ar) if z and model.component(mask,a)&(1<<c))
            physical += pa*pc*F(num,model.zs[bd1]*model.zs[bd2])
            fixed += 1
    require(physical == delta, 'independent source-current physical / spin defect')
    return V,fourth,delta,dict(law),theta,fixed


def path_weight(ts, lo, hi, square=False):
    n=len(ts)
    return prod(ts[e % n]**(2 if square else 1) for e in range(lo,hi))


def periodic_density(ts,w):
    n=len(ts); r=prod(ts)
    require(0 <= r < 1, 'finite couplings give a strict period contraction')
    a=[]; b=[]
    for i in range(n):
        a.append(sum((w[(i-j)%n]*path_weight(ts,i-j,i) for j in range(n)),F(0))/(1-r))
        b.append(sum((w[(i+1+j)%n]*path_weight(ts,i+1,i+1+j) for j in range(n)),F(0))/(1-r))
    potential=[a[i]+ts[i]*b[i] for i in range(n)]
    v=sum(w[i]*potential[i] for i in range(n))
    halfd=sum(w[i]*potential[i]**3 for i in range(n))
    halfd+=sum(ts[i]*(1-ts[i]**2)*a[i]*b[i]*(a[i]**2+b[i]**2) for i in range(n))
    relay=2*sum(ts[i]**2*(1-ts[i]**2)*a[i]**2*b[i]**2 for i in range(n))
    Delta=halfd/v**2
    J=(halfd+relay)/v**2
    require(J <= (1+max(ts))*Delta, 'periodic positive forest remainder')
    return r,v,2*halfd,Delta,J,potential


def add(p,q): return [p[i]+q[i] for i in range(5)]

def mul(p,q):
    return [sum((p[j]*q[i-j] for j in range(i+1)),F(0)) for i in range(5)]


def transfer_trace(ts,w):
    """Formal pressure via a 2x2 transfer product, not via ring cumulants."""
    one=[F(1),F(0),F(0),F(0),F(0)]; zero=[F(0)]*5
    P=[[one[:],zero[:]], [zero[:],one[:]]]
    factorial=(1,1,2,6,24)
    for t,wi in zip(ts,w):
        T=[]
        for spin in (-1,1):
            row=[]
            for nxt in (-1,1):
                row.append([F(1,2)*(1+t*spin*nxt)*(wi*spin)**j/factorial[j] for j in range(5)])
            T.append(row)
        P=[[add(mul(P[i][0],T[0][j]),mul(P[i][1],T[1][j])) for j in range(2)] for i in range(2)]
    tr=add(P[0][0],P[1][1]); r=prod(ts)
    require(tr[0] == 1+r and tr[1] == tr[3] == 0,'zero-field transfer eigenvalues / spin flip')
    l2=tr[2]/(1-r)
    l4=(tr[4]+tr[2]*l2-l2*l2)/(1-r)
    return tr,2*l2,-24*(l4-l2*l2/2)


def projected_interval_law(ts,lo,hi):
    """Independent left/right first-failure sums on Z; saturation sent to full."""
    n=len(ts); full=(1<<n)-1; span=hi-lo
    if span >= n-1: return {full:F(1)}
    law=defaultdict(F)
    for left in range(n-1-span):
        pl=path_weight(ts,lo-left,lo,True)*(1-ts[(lo-left-1)%n]**2)
        for right in range(n-1-span-left):
            pr=path_weight(ts,hi,hi+right,True)*(1-ts[(hi+right)%n]**2)
            mask=0
            for x in range(lo-left,hi+right+1): mask |= 1<<(x%n)
            law[mask]+=pl*pr
    require(full not in law, 'only unsaturated first-failure intervals enumerated')
    require(0 <= sum(law.values()) <= 1, 'interval first-failure disintegration')
    law[full]=1-sum(law.values())
    return {k:v for k,v in law.items() if v}


def ring_bond_law(model,lo,hi):
    n=model.n; forced=0
    for e in range(lo,hi): forced |= 1<<(e%n)
    optional=[e for e in range(n) if not forced>>e&1]
    law=defaultdict(F)
    for bits in itertools.product((0,1),repeat=len(optional)):
        mask=forced; p=F(1)
        for bit,e in zip(bits,optional):
            p*=model.ts[e]**2 if bit else 1-model.ts[e]**2
            if bit: mask|=1<<e
        if p: law[model.component(mask,lo % n)] += p
    return dict(law)


def good_current_law(model,w,V):
    """Raw classes: empty vacuum parity and no sourced full-loop parity."""
    n=model.n; size=1<<n; full=size-1
    first=defaultdict(lambda:[0]*size); vacuum=[0]*size
    for classes,bd,supp,mass in model.class_rows:
        odd=sum((1<<i) for i,c in enumerate(classes) if c==2)
        if odd != full: first[bd][supp]+=mass
        if odd==0: vacuum[supp]+=mass
    arrays={bd:base.or_convolution(tuple(ar),tuple(vacuum)) for bd,ar in first.items()}
    law=defaultdict(F)
    for a,wa in enumerate(w):
        for b,wb in enumerate(w):
            bd=model.boundary((a,b))
            if not wa*wb or bd not in arrays: continue
            for mask,mass in enumerate(arrays[bd]):
                if mass: law[model.component(mask,a)] += wa*wb*F(mass,model.zs[0]**2)/V
    return dict(law)


def cycle_check(name,rs,w):
    n=len(rs); w=tuple(map(F,w))
    model=base.Oracle(n,[(i,(i+1)%n,F(rs[i])) for i in range(n)])
    V,m4,delta,law,theta,fixed=source_law(model,w)
    r,v,d,Delta,J,potential=periodic_density(model.ts,w)
    tr,tv,td=transfer_trace(model.ts,w)
    require(v==tv and d==td,'independent transfer pressure versus forest cavity density')
    require(V==2*tr[2]/(1+r) and m4==24*tr[4]/(1+r),'transfer trace versus independent spin moments')
    alpha=(1-r)/(1+r)
    require(V==alpha*v,'ring/cover source variance factor')
    require(Delta==alpha*delta+6*r/(1-r*r),'positive fourth cumulant pressure correction')
    require(delta >= V/sum(w)**2,'pinned GHS source minorant')
    require(delta**2 >= 4*r/(1+r)**2,'loop product controlled by actual defect')
    rawshort=defaultdict(F); shortmass=F(0); arc_checks=0
    for a,wa in enumerate(w):
        for offset in range(-n+1,n):
            b=a+offset
            weight=wa*w[b%n]*path_weight(model.ts,min(a,b),max(a,b))
            if not weight: continue
            ip=projected_interval_law(model.ts,min(a,b),max(a,b))
            bp=ring_bond_law(model,min(a,b),max(a,b))
            require(ip==bp, 'cycle exploration equals projected interval VERTEX law')
            arc_checks+=1
            shortmass+=weight
            for mask,p in ip.items(): rawshort[mask]+=weight*p
    U=(1+r)*V-r*sum(x*x for x in w)
    require(shortmass==U and U<=v,'correct short-path mass and repeated diagonal')
    rawgood=good_current_law(model,w,V)
    predicted={mask:p/((1+r)**2*V) for mask,p in rawshort.items() if p}
    require(rawgood==predicted,'raw two-current good sector / arc projection identity')
    pgood=sum(rawgood.values())
    require(pgood==U/((1+r)**2*V) and pgood>=1/(1+r)**2,'good probability')
    projected={mask:p/v for mask,p in rawshort.items()}
    full=(1<<n)-1
    projected[full]=projected.get(full,F(0))+(v-U)/v
    require(sum(projected.values())==1,'all winding endpoints retained in projected cover')
    Lcontact=sum((p*q for a,p in projected.items() for b,q in projected.items() if a&b),F(0))
    require(Lcontact<=J,'projected intersection bounded by deck-translation contact sum')
    for mask,p in rawgood.items(): require(p==rawshort[mask]/v/(1-r*r),'exact comparison factor (1-r^2)^-1')
    upper=1-pgood**2+(1+max(model.ts))*Delta/(1-r*r)**2
    require(theta <= 1-pgood**2+Lcontact/(1-r*r)**2 <= upper,'retained-winding upper comparison')
    require(delta<=theta<=min(F(1),4*delta),'uniform common-source cyclic comparison')
    small=delta<=F(1,4)
    if small: require(theta<=(1+max(model.ts))*delta+5*delta**2,'quadratic loop correction at small defect')
    return {
        'name':name,'sites':n,'source':list(map(str,w)),'cycle_product':str(r),
        'variance':str(V),'defect':str(delta),'augmented_contact':str(theta),
        'cover_variance':str(v),'cover_defect_density':str(Delta),
        'deck_contact_sum_from_forest_density':str(J),'projected_cover_contact':str(Lcontact),
        'good_probability':str(pgood),'exact_cover_upper_bound':str(upper),
        'small_defect_branch':small,'arc_projection_checks':arc_checks,
        'good_vertex_records':len(rawgood),'physical_channels':fixed,
        'current_class_states':len(model.class_rows),
        'missing_pressure_correction':str(3*(1-alpha**2)*v*v),
        'missing_cover_density_factor':str(1/(1-r*r))
    }


def attached_check():
    rs=(F(3,2),F(2),F(5,4))
    edges=[(i,(i+1)%3,rs[i]) for i in range(3)]
    core=base.Oracle(3,edges)
    attached=base.Oracle(5,edges+[(0,3,F(3,2)),(3,4,F(2)),(4,0,F(5,4))])
    c=source_law(core,tuple(map(F,(1,2,1))))
    h=source_law(attached,tuple(map(F,(1,2,1,0,0))))
    require(c[:3]==h[:3] and c[4]==h[4],'one-point zero-source attachment preserves both contact experiments')
    return {'core_sites':3,'attached_sites':5,'variance':str(c[0]),'defect':str(c[2]),'contact':str(c[4])}


def guards():
    require(12*F(256,255)**3<13,'universal quadratic constant, rational check')
    require(17*F(289,1024)<5,'source-controlled winding coefficient, rational check')
    p=F(9,25)
    event=p*(1-p)**4
    require(event>0,'deck translate cannot be omitted')
    return {
        'omit_deck_translate_conditional_event_mass':str(event),
        'lift_intervals':[[-1,0],[3,3]],
        'same_lift_intersection':False,'projected_intersection':True,
        'statement':'Full internal edge/current record equality is not asserted by vertex projection.'
    }


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    require(hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest()==BASE_SHA256,'immutable prior oracle hash')
    fixtures=[
        ('triangle-common',[F(2)]*3,[1,1,1]),
        ('square-inhomogeneous',[F(3,2),F(2),F(5,4),F(4,3)],[1,F(1,3),2,0]),
        ('cycle-single-site',[F(2),F(3,2),F(5,4),F(2)],[0,1,0,0]),
        ('pentagon-small-defect',[F(101,100)]*5,[1]*5),
        ('hexagon-small-defect',[F(51,50)]*6,[1]*6),
        ('hexagon-positive-winding',[F(7)]*6,[1,0,2,1,0,F(1,2)]),
        ('broken-cycle',[F(2),F(1),F(3,2),F(5,4)],[1,2,1,0]),
    ]
    rows=[]
    for fixture in fixtures:
        rows.append(cycle_check(*fixture)); print('checked',fixture[0],flush=True)
    report={
        'unit':'Ising 3.3.1','scope':'Finite cycles, original common source; periodic proof self-review, not CFT certification',
        'model':rows,'one_point_attachment':attached_check(),'negative_control':guards(),
        'totals':{key:sum(row[key] for row in rows) for key in ('arc_projection_checks','good_vertex_records','physical_channels','current_class_states')},
        'immutable_oracle_sha256':BASE_SHA256,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report['totals']),flush=True)


if __name__=='__main__': main()
