import itertools
import json


def boundary(edges, colors, color):
    out = set()
    for edge, k in zip(edges, colors):
        if k == color:
            for u in edge:
                if u in out:
                    out.remove(u)
                else:
                    out.add(u)
    return out


def connected(edges, colors, allowed):
    seen = {'u'}
    changed = True
    while changed:
        changed = False
        for (u,v), color in zip(edges, colors):
            if color in allowed and ((u in seen) != (v in seen)):
                seen.update((u,v))
                changed = True
    return 'v' in seen


def evaluate(edges, restrictions):
    labels = {'u','j2','j3','j4'}
    target = {'u','v'}
    values = []
    partitions = [[labels]]
    for other in ('j2','j3','j4'):
        pair = {'u',other}
        partitions.append([pair, labels-pair])
    for blocks in partitions:
        n = len(blocks)
        for selected in blocks:
            ordinary = [b for b in blocks if b != selected]
            need = ordinary + [selected ^ target] + [set()] * (3-n)
            for colors in itertools.product(range(3), repeat=len(edges)):
                if any(colors[a] == colors[b] for a,b in restrictions):
                    continue
                if [boundary(edges,colors,c) for c in range(3)] != need:
                    continue
                if connected(edges,colors,{n-1,n}):
                    continue
                values.append({'n':n, 'Q': sorted(selected), 'colors': colors, 'sign': 1 if n == 1 else -1})
    return {'R': sum(x['sign'] for x in values), 'records': values}


original = [('u','v'),('u','v'),('u','j2'),('u','j3'),('v','j4')]
subdivided = [('u','a'),('a','v'),('u','b'),('b','v'),('u','j2'),('u','j3'),('v','j4')]
for label, edges, restriction in (
    ('paper_remark_3',original,[(0,2),(1,3)]),
    ('subdivided',subdivided,[(0,4),(2,5)]),
    ('subdivided_no_restriction',subdivided,[]),
    ('H2_sector_a', [('u','j2'),('u','j3'),('v','j4')], [(0,2)]),
):
    result = evaluate(edges,restriction)
    print(json.dumps({'case':label,'edges':edges,'restrictions':restriction,**result}))
