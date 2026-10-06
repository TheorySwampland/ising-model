"""Exact rectangular-avoidance kernel, checked against full four-current sums.

Run: uv run --offline python checks/check_separator_avoidance_kernel.py --output <path>
The geometry and current-table implementation is in the companion checker.
"""
from __future__ import annotations
from collections import defaultdict
from itertools import product
from pathlib import Path
from fractions import Fraction as Q
import argparse
import hashlib
import json
import check_separator_contact_signature as base

require=base.require


def partition(v,e,mask,ports):
    return base.signature(v,e,mask,0,ports).red


def four_records(vertices,edges,ports,local):
    table=base.current_table(vertices,edges)
    cut=sum(1 << x for x in ports)
    choices=[(b,m,w) for b,arr in table.items() for m,w in enumerate(arr)
             if w and (b & ~cut == 0 if local else b == 0)]
    records=defaultdict(int)
    count=0
    for rows in product(choices,repeat=4):
        parity=tuple(row[0] for row in rows)
        masks=tuple(row[1] for row in rows)
        weight=1
        for row in rows:
            weight*=row[2]
        sig=base.signature(vertices,edges,masks[0]|masks[2],masks[1]|masks[3],ports)
        phys=partition(vertices,edges,masks[0]|masks[1],ports)
        records[(parity,phys,sig.red,sig.blue,sig.incidence)]+=weight
        count+=1
    return records,count


def transform(records):
    out=defaultdict(lambda:defaultdict(int))
    for (parity,phys,red,blue,incidence),mass in records.items():
        kernel=out[(parity,phys,red,blue)]
        for u in range(1 << len(red)):
            for v in range(1 << len(blue)):
                if not any((u >> a & 1) and (v >> b & 1) for a,b in incidence):
                    kernel[u,v]+=mass
    # Include zero values, so equality checks compare the entire array.
    for (_,_,red,blue),matrix in out.items():
        for u in range(1 << len(red)):
            for v in range(1 << len(blue)):
                matrix.setdefault((u,v),0)
    return {key:dict(value) for key,value in out.items()}


def join(left,right,ports):
    d=base.DSU(ports)
    for part in (left,right):
        for cell in part:
            for x in cell[1:]:
                d.join(cell[0],x)
    cells=defaultdict(list)
    for x in ports:
        cells[d.find(x)].append(x)
    result=tuple(sorted(tuple(c) for c in cells.values()))
    index={x:i for i,c in enumerate(result) for x in c}
    return result,tuple(index[c[0]] for c in left),tuple(index[c[0]] for c in right)


def pullback(query,mapping):
    return sum(1 << i for i,j in enumerate(mapping) if query >> j & 1)


def sew_kernel(left,right,ports):
    out=defaultdict(lambda:defaultdict(int))
    combinations=0
    for (el,pl,rl,bl),kl in left.items():
        for (er,pr,rr,br),kr in right.items():
            if el != er:
                continue
            pp,_,_=join(pl,pr,ports)
            rp,rlmap,rrmap=join(rl,rr,ports)
            bp,blmap,brmap=join(bl,br,ports)
            matrix=out[((0,0,0,0),pp,rp,bp)]
            for u in range(1 << len(rp)):
                ul,ur=pullback(u,rlmap),pullback(u,rrmap)
                for v in range(1 << len(bp)):
                    vl,vr=pullback(v,blmap),pullback(v,brmap)
                    matrix[u,v]+=kl[ul,vl]*kr[ur,vr]
            combinations+=1
    return {key:dict(value) for key,value in out.items()},combinations


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    vertices=(0,1,2,3)
    edges=((0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,2,1))
    ports=(0,2)
    left_edges=edges[:2]
    right_edges=edges[2:]
    l,lc=four_records((0,1,2),left_edges,ports,True)
    r,rc=four_records((0,2,3),right_edges,ports,True)
    full,fc=four_records(vertices,edges,ports,False)
    kl,kr,kfull=map(transform,(l,r,full))
    sewn,comb=sew_kernel(kl,kr,ports)
    require(sewn == kfull,'every source-normalized avoidance tensor entry')
    normal=sum(mat[0,0] for mat in kfull.values())
    z=sum(base.current_table(vertices,edges)[0])
    require(normal == z**4,'full vacuum four-current partition')
    physical=avoidance=0
    for (_,pi_p,pi_r,pi_b),mat in kfull.items():
        if any(0 in cell and 2 in cell for cell in pi_p):
            physical+=mat[0,0]
        i=next(i for i,c in enumerate(pi_r) if 0 in c)
        j=next(j for j,c in enumerate(pi_b) if 2 in c)
        avoidance+=mat[1 << i,1 << j]
    q=Q(physical,normal)
    eta=1-Q(avoidance,normal)
    table=base.current_table(vertices,edges)
    require(q == Q(sum(table[(1 << 0)^(1 << 2)]),z)**2,'root physical marginal')
    # Wrong local empty-sector-only sewing loses positive raw mass.
    empty={key:value for key,value in kl.items() if key[0] == (0,0,0,0)}
    wrong,_=sew_kernel(empty,{key:value for key,value in kr.items() if key[0] == (0,0,0,0)},ports)
    wrong_mass=sum(v[0,0] for v in wrong.values())
    require(wrong_mass < normal,'induced boundary source sectors indispensable')
    result={'unit':'Ising 3.3.1','model':'unequal square, two opposite ports',
            'left_four_current_support_tuples':lc,'right_four_current_support_tuples':rc,
            'global_four_current_support_tuples':fc,
            'left_signature_types':len(l),'right_signature_types':len(r),'global_signature_types':len(full),
            'matched_base_partition_pairs':comb,'avoidance_array_entries':sum(len(v) for v in sewn.values()),
            'exact_full_tensor_equality':True,'physical_probability':str(q),'augmented_probability':str(eta),
            'empty_sector_mass_fraction':str(Q(wrong_mass,normal)),
            'scope':'Complete finite kernel equality in one fixture. General composition is the written proof.',
            'companion_sha256':hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest(),
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':
    main()
