"""Exact finite-spin/native-parity calibration for batch 16.

Run with uv run --offline python <this file>. Fractions only; no occupation
cutoff. The optional --output sets a new result destination explicitly.
This is an author calibration, not an independent review or critical test.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
import itertools
import json
from pathlib import Path


def frac(x):
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def prod(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def moment(rows, total, values):
    return F(sum(w * values(s, x) for s, x, w in rows), total)


def posterior(rows, b):
    n = len(b)
    total = sum(w for _, _, w in rows)
    m = [moment(rows, total, lambda s, x, i=i: s[i]) for i in range(n)]
    mx = moment(rows, total, lambda s, x: x)
    xx = moment(rows, total, lambda s, x: x*x)
    ss = [[moment(rows, total, lambda s, x, i=i, j=j: s[i]*s[j]) for j in range(n)] for i in range(n)]
    xs = [moment(rows, total, lambda s, x, i=i: x*s[i]) for i in range(n)]
    xss = [[moment(rows, total, lambda s, x, i=i, j=j: x*s[i]*s[j]) for j in range(n)] for i in range(n)]
    c = [xs[i] - mx*m[i] for i in range(n)]
    cov = [[ss[i][j] - m[i]*m[j] for j in range(n)] for i in range(n)]
    third = [[xss[i][j] - mx*ss[i][j] - m[i]*xs[j] - m[j]*xs[i] + 2*mx*m[i]*m[j] for j in range(n)] for i in range(n)]
    return {"total": total, "m": m, "mx": mx, "varx": xx-mx*mx, "ss": ss, "xs": xs, "xss": xss, "c": c, "cov": cov, "third": third}


def jet_mul(a, b):
    return [sum(a[k]*b[d-k] for k in range(d+1)) for d in range(3)]


def jet_div(a, b):
    out = []
    for d in range(3):
        out.append((a[d] - sum(b[k]*out[d-k] for k in range(1,d+1)))/b[0])
    return out


def tilt_generator(p, q):
    """Direct order-two likelihood jets of exp(z sigma_j), no cumulant formula."""
    n = len(q)
    result = F(0)
    for j in range(n):
        den = [F(1), p["m"][j], F(1,2)]
        mx = jet_div([p["mx"], p["xs"][j], p["mx"]/2], den)
        energy = [F(0),F(0),F(0)]
        for i in range(n):
            mi = jet_div([p["m"][i], p["ss"][i][j], p["m"][i]/2], den)
            xmi = jet_div([p["xs"][i], p["xss"][i][j], p["xs"][i]/2], den)
            mm = jet_mul(mx, mi)
            cov = [xmi[k]-mm[k] for k in range(3)]
            squared = jet_mul(cov,cov)
            energy = [energy[k]+q[i]*squared[k] for k in range(3)]
        result += q[j]*(energy[2]+p["m"][j]*energy[1])
    return result


def native_masks(n, edges, b, g, variance):
    """Integrate the one-current even counts exactly, retaining its odd graph.

    e^(2J_e)=r_e, so odd-parity HT weight is tanh J_e=(r_e-1)/(r_e+1).
    The endpoint/parity joint normalizer is Z_even * Var(X), with ordered
    physical repeated roots preserved. No vacuum current is sampled.
    """
    records=[]
    z0=F(0)
    for occupied in range(1 << len(edges)):
        parity=0
        weight=F(1)
        adj=[[] for _ in range(n)]
        for e,(i,j,r) in enumerate(edges):
            if occupied >> e & 1:
                parity ^= (1<<i) | (1<<j)
                weight *= F(r-1,r+1)
                adj[i].append(j); adj[j].append(i)
        if parity == 0:
            z0 += weight
        labels=[i for i in range(n) if parity>>i&1]
        pairs=[(i,i) for i in range(n)] if not labels else ([tuple(labels),tuple(reversed(labels))] if len(labels)==2 else [])
        for a,z in pairs:
            if not b[a]*b[z]:
                continue
            reached={a}; frontier=[a]
            while frontier:
                for j in adj[frontier.pop()]:
                    if j not in reached:
                        reached.add(j); frontier.append(j)
            assert z in reached
            records.append((sum(1<<i for i in reached),a,z,b[a]*b[z]*weight))
    masks=defaultdict(F)
    endpoints=defaultdict(F)
    repeated=F(0)
    for mask,a,z,w in records:
        mass=w/(z0*variance)
        masks[mask]+=mass; endpoints[a,z]+=mass
        if a==z: repeated+=mass
    assert sum(masks.values())==1
    for a in range(n):
        for z in range(n):
            assert endpoints[a,z] == b[a]*b[z]*g[a][z]/variance
    assert repeated == sum(x*x for x in b)/variance
    return masks, len(records), repeated


FIXTURES=[
    ("single",1,[],[1]),
    ("edge",2,[(0,1,3)],[1,2]),
    ("edge_zero_source",2,[(0,1,5)],[1,0]),
    ("chain3",3,[(0,1,3),(1,2,7)],[1,2,1]),
    ("triangle3",3,[(0,1,3),(1,2,2),(0,2,5)],[1,1,2]),
    ("square4",4,[(0,1,3),(1,2,3),(2,3,3),(3,0,3)],[1,2,1,2]),
    ("star4",4,[(0,1,19),(0,2,3),(0,3,3)],[1,1,0,1]),
    ("chain5",5,[(0,1,3),(1,2,5),(2,3,2),(3,4,7)],[1,0,2,1,1]),
    ("two_components",4,[(0,1,3),(2,3,5)],[1,2,1,0]),
    ("ladder6",6,[(0,1,3),(1,2,3),(3,4,3),(4,5,3),(0,3,3),(1,4,3),(2,5,3)],[1,1,1,1,1,1]),
]


def run():
    out=[]
    counts={"graphs":0,"sources_calibrations":0,"hard_sets":0,"pin_atoms":0,"jet_generator_equalities":0,"entrywise_covariance_checks":0,"native_parity_records":0,"singleton_tensor_checks":0}
    for name,n,edges,b in FIXTURES:
        rows=[]
        for s in itertools.product((-1,1),repeat=n):
            x=sum(bi*si for bi,si in zip(b,s))
            weight=prod(r for i,j,r in edges if s[i]==s[j])
            rows.append((s,x,weight))
        p0=posterior(rows,b); z=p0["total"]
        variance=p0["varx"]; fs=p0["c"]; g=p0["cov"]
        assert p0["mx"]==0 and all(x==0 for x in p0["m"])
        fourth=moment(rows,z,lambda s,x:x**4)
        delta=(3*variance**2-fourth)/(2*variance**2)
        theta=2*delta-delta**2
        masks, parity_count, repeated=native_masks(n,edges,b,g,variance)
        counts["graphs"]+=1; counts["native_parity_records"]+=parity_count
        wanted=range(1<<n) if n<=5 else sorted(set(masks)|{0,(1<<n)-1,0b101010,0b010101}|{1<<i for i in range(n)})
        post={}
        for mask in wanted:
            groups=defaultdict(list)
            for row in rows:
                s=row[0]; atom=tuple(s[i] for i in range(n) if mask>>i&1)
                groups[atom].append(row)
            post[mask]=[posterior(group,b) for group in groups.values()]
        for calibration in (1,2):
            lam=max(fs)*calibration; rho=max(fs)/lam; q=[F(bi)/lam for bi in b]
            a0=sum(q[i]*fs[i]**2 for i in range(n))
            base_cubic=sum(q[i]*q[j]*fs[i]*fs[j]*g[i][j] for i in range(n) for j in range(n))
            assert tilt_generator(p0,q)==-2*base_cubic
            counts["jet_generator_equalities"]+=1
            per_set={}
            for mask,atoms in post.items():
                def avg(fun): return sum(F(p["total"],z)*fun(p) for p in atoms)
                j0=avg(lambda p:p["mx"]**2)
                d=[fs[i]-avg(lambda p,i=i:p["c"][i]) for i in range(n)]
                assert sum(b[i]*d[i] for i in range(n))==j0
                i0=sum(q[i]*fs[i]*d[i] for i in range(n))
                a_h=avg(lambda p:sum(q[i]*p["c"][i]**2 for i in range(n)))
                first=a_h-a0
                bh=avg(lambda p:sum(q[i]*q[j]*p["c"][i]*p["c"][j]*p["cov"][i][j] for i in range(n) for j in range(n)))
                tensor=avg(lambda p:sum(q[i]*q[j]*p["third"][i][j]**2 for i in range(n) for j in range(n)))
                second=tensor+2*(base_cubic-bh)
                assert -2*i0<=first<=-i0<=0 and i0<=rho*j0
                assert (first<0)==(j0>0)
                assert 0<=base_cubic-bh<=3*rho*rho*j0
                assert tensor<=second<=tensor+6*rho*rho*j0
                for p in atoms:
                    assert sum(b[i]*p["c"][i] for i in range(n))==p["varx"]
                    assert all(0<=p["c"][i]<=fs[i] for i in range(n))
                    for i in range(n):
                        for j in range(n):
                            assert 0<=p["cov"][i][j]<=g[i][j]*(1-p["m"][i]**2)
                            counts["entrywise_covariance_checks"]+=1
                    jet=tilt_generator(p,q)
                    tensor_p=sum(q[i]*q[j]*p["third"][i][j]**2 for i in range(n) for j in range(n))
                    cubic_p=sum(q[i]*q[j]*p["c"][i]*p["c"][j]*p["cov"][i][j] for i in range(n) for j in range(n))
                    assert jet==tensor_p-2*cubic_p
                    counts["jet_generator_equalities"]+=1
                    if mask and mask&(mask-1)==0:
                        sidx=mask.bit_length()-1; sign=p["m"][sidx]
                        for i in range(n):
                            for j in range(n):
                                raw4=moment(rows,z,lambda s,x,i=i,j=j,sidx=sidx:x*s[i]*s[j]*s[sidx])
                                k4=raw4-fs[i]*g[j][sidx]-fs[j]*g[i][sidx]-fs[sidx]*g[i][j]
                                assert p["third"][i][j]==sign*(k4+2*fs[sidx]*g[i][sidx]*g[j][sidx])
                                counts["singleton_tensor_checks"]+=1
                counts["hard_sets"]+=1; counts["pin_atoms"]+=len(atoms)
                per_set[mask]=(j0,first,second,tensor,i0,base_cubic-bh)
            native=[sum(mass*per_set[mask][k] for mask,mass in masks.items()) for k in range(6)]
            assert native[0]<=theta*variance
            counts["sources_calibrations"]+=1
            out.append({"graph":name,"n":n,"edges_odds":edges,"source":b,"lambda":frac(lam),"rho":frac(rho),"V":frac(variance),"A0":frac(a0),"delta":frac(delta),"native_sets":len(masks),"repeated_endpoint_mass":frac(repeated),"native_J0":frac(native[0]),"native_J1":frac(native[1]),"native_J2":frac(native[2]),"native_conditional_third_energy":frac(native[3]),"native_I0":frac(native[4]),"native_cubic_loss":frac(native[5])})
    return {"status":"PASS","scope":"Exact finite zero-field ferromagnets, genuine one-sourced-current marked odd-component law, actual likelihood jets at zero; not a critical simulation or positive-time numerical proof.","arithmetic":"fractions.Fraction, finite spin atoms and complete parity subsets (all even current counts integrated analytically)","counts":counts,"fixtures":out}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("batch16_native_gain_exact_result.json"))
    args=parser.parse_args()
    result=run()
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":result["status"],"counts":result["counts"],"output":str(args.output)},ensure_ascii=False))
