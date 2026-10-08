"""Independent finite original-source current parity/support calibration.
All integer counts are summed analytically. No author checker is imported.
"""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from pathlib import Path
import json

def subsets(mask):
    a=mask
    while True:
        yield a
        if a==0: break
        a=(a-1)&mask

def run_model(name,edges,tanh):
    n=4; allv=(1<<n)-1; alle=(1<<len(edges))-1
    w=[F(1),F(2),F(3),F(4)]
    p=[t*t for t in tanh]
    def boundary(mask):
        d=0
        for e,(a,b) in enumerate(edges):
            if mask>>e&1: d^=(1<<a)|(1<<b)
        return d
    def raw(mask):
        z=F(1)
        for e,t in enumerate(tanh):
            if mask>>e&1: z*=t
        return z
    def comp(mask,x):
        c=1<<x
        while True:
            nxt=c
            for e,(a,b) in enumerate(edges):
                if mask>>e&1 and (c>>a&1 or c>>b&1): nxt|=(1<<a)|(1<<b)
            if nxt==c: return c
            c=nxt
    def internal(c):
        return sum(1<<e for e,(a,b) in enumerate(edges) if c>>a&1 and c>>b&1)
    def cut(c,d):
        return [e for e,(a,b) in enumerate(edges) if (c>>a&1 and d>>b&1) or (c>>b&1 and d>>a&1)]
    rawweights={o:raw(o) for o in range(alle+1)}
    parity_by_boundary=defaultdict(list)
    for o in rawweights: parity_by_boundary[boundary(o)].append(o)
    Z=sum(rawweights[o] for o in parity_by_boundary[0])
    D={x:sum(w[a]*rawweights[o] for a in range(n) for o in parity_by_boundary[(1<<x)^(1<<a)]) for x in range(n)}
    V=sum(w[x]*D[x] for x in range(n))
    nu={x:w[x]*D[x]/V for x in range(n)}
    joint={x:[(a,o,w[a]*rawweights[o]/D[x]) for a in range(n) for o in parity_by_boundary[(1<<x)^(1<<a)]] for x in range(n)}
    vac=[(o,rawweights[o]/Z) for o in parity_by_boundary[0]]
    assert sum(nu.values())==1
    for x in range(n): assert sum(z for a,o,z in joint[x])==1
    supports={}
    for O in range(alle+1):
        free=alle^O; states=[]
        for occ in subsets(free):
            prob=F(1)
            for e,pe in enumerate(p):
                if free>>e&1: prob*=pe if occ>>e&1 else 1-pe
            states.append((O|occ,prob))
        assert sum(z for _,z in states)==1
        supports[O]=states
    Q={}
    for x in range(n):
        q=defaultdict(F)
        for a,os,ma in joint[x]:
            for ov,mv in vac:
                for support,ms in supports[os|ov]:
                    K=comp(support,x); ie=internal(K)
                    key=(a,K,os&ie,ov&ie,support&ie)
                    q[key]+=ma*mv*ms
        assert sum(q.values())==1
        Q[x]=q
    Zsquare={}
    for c in range(1<<n):
        ie=internal(c)
        ze=sum(rawweights[o] for o in subsets(ie) if boundary(o)==0)
        z2=ze*ze
        for e,pe in enumerate(p):
            if ie>>e&1: z2/=1-pe
        Zsquare[c]=z2
    eta_values=[F(0),F(1,3),F(1,2),F(2,3)]
    rs=F(0); r_etas={eta:F(0) for eta in eta_values}
    exponent={eta:F(0) for eta in eta_values}
    record_checks=0; physical_support_states=0; auxiliary_states=0
    repeated_partner_accept_mass=F(0)
    for x,y in product(range(n),repeat=2):
        physical=defaultdict(F); connection=F(0)
        reta={eta:F(0) for eta in eta_values}; expint={eta:F(0) for eta in eta_values}
        total=F(0)
        for a,o1,ma in joint[x]:
            for b,o2,mb in joint[y]:
                O=o1|o2
                for support,ms in supports[O]:
                    mass=ma*mb*ms; total+=mass; physical_support_states+=1
                    K=comp(support,x); L=comp(support,y)
                    connected=bool(K&L)
                    if connected: connection+=mass
                    else:
                        ik=internal(K); il=internal(L)
                        key=((a,K,o1&ik,o2&ik,support&ik),
                             (b,L,o2&il,o1&il,support&il))
                        physical[key]+=mass
                        if a==x or b==y: repeated_partner_accept_mass+=nu[x]*nu[y]*mass
                    optional=support&~O
                    for eta in eta_values:
                        for keep in subsets(optional):
                            prob=F(1)
                            for e in range(len(edges)):
                                if optional>>e&1: prob*=eta if keep>>e&1 else 1-eta
                            if not prob: continue
                            auxiliary_states+=1
                            base=O|keep
                            if comp(base,x)&(1<<y): reta[eta]+=mass*prob
                            if not connected:
                                C=comp(base,y)
                                assert C&~L==0
                                eY=F(1)
                                for e in cut(K,C): eY*=(1-eta*p[e])/(1-p[e])
                                expint[eta]+=mass*prob*(eY-1)
        assert total==1
        independent=defaultdict(F)
        for qk,pk in Q[x].items():
            for ql,pl in Q[y].items():
                K=qk[1]; L=ql[1]
                if K&L: continue
                W2=Zsquare[allv]*Zsquare[allv^(K|L)]/(Zsquare[allv^K]*Zsquare[allv^L])
                assert W2>=1
                independent[(qk,ql)]+=pk*pl*W2
        assert dict(physical)==dict(independent),(name,x,y)
        record_checks+=len(physical)
        assert sum(physical.values())==1-connection
        if x==y: assert connection==1 and not physical
        rs+=nu[x]*nu[y]*connection
        for eta in eta_values:
            assert expint[eta]==connection-reta[eta],(name,x,y,eta)
            r_etas[eta]+=nu[x]*nu[y]*reta[eta]
            exponent[eta]+=nu[x]*nu[y]*expint[eta]
    for eta in eta_values: assert exponent[eta]==rs-r_etas[eta]
    return {'model':name,'vertices':n,'edges':edges,'tanh_J':[str(t) for t in tanh],
            'w':[str(a) for a in w],'root_law':'nu tensor nu with nu_x=w_x F_x/Var(M_w)',
            'root_pairs':16,'physical_marks_parities_support_states':physical_support_states,
            'auxiliary_base_label_states':auxiliary_states,'accepted_internal_record_equalities':record_checks,
            'r':str(rs),'accepted_repeated_partner_mass':str(repeated_partner_accept_mass),
            'eta_checks':[{'eta':str(eta),'r_eta':str(r_etas[eta]),'integral_expY_minus1':str(exponent[eta])} for eta in eta_values]}

models=[run_model('uniform_free_square',[(0,1),(1,2),(2,3),(3,0)],[F(1,5)]*4),
        run_model('nonuniform_free_square',[(0,1),(1,2),(2,3),(3,0)],[F(1,5),F(1,4),F(1,3),F(2,5)]),
        run_model('nonuniform_free_path',[(0,1),(1,2),(2,3)],[F(1,5),F(1,4),F(1,3)])]
out={'status':'PASS','arithmetic':'Exact Fraction after analytic cosh/sinh summation of all integer current counts.',
     'scope':'Independent finite original-source mixture including partners, both legal parity fields, complete union support, actual nonconnection, W^2 internal-record color swap, and auxiliary posterior thinning.',
     'models':models,'author_script_run':False,
     'limits':['Finite free 4-vertex nearest-neighbor squares/path only, with stated noncritical rational tanh couplings.',
               'No full infinite-volume Gaussian source or critical 3D simulation.',
               'Counts are analytically integrated, not individually enumerated or truncated.',
               'Does not numerically test logarithmic NR15-23 bounds; their convexity and optimization are audited analytically.']}
p=Path(__file__).with_suffix(".json")
p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','models':len(models),
                  'internal_record_equalities':sum(x['accepted_internal_record_equalities'] for x in models),
                  'root_eta_identities':len(models)*16*4,
                  'physical_support_states':sum(x['physical_marks_parities_support_states'] for x in models),
                  'base_label_states':sum(x['auxiliary_base_label_states'] for x in models)}))
