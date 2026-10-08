"""One predetermined finite certificate for CJN Proposition 2(43).

This checks its published H_{2,1} example and the separately proposed
edge-subdivision counterexample. It is not a graph-family search.
Only k=2 is implemented, with exactly the partition conventions of Sec. 3.1.
"""
from itertools import product
from collections import defaultdict
from pathlib import Path
import json

SOURCES = frozenset(("u", "a", "b", "d"))
FLIP = frozenset(("u", "v"))

def boundary(edges, colors, color):
    odd = set()
    for (x,y), label in zip(edges, colors):
        if label == color:
            odd.symmetric_difference_update((x,y))
    return frozenset(odd)

def connected(edges, colors, retained):
    adj = defaultdict(set)
    for (x,y), color in zip(edges, colors):
        if color in retained:
            adj[x].add(y)
            adj[y].add(x)
    seen = {"u"}
    pending = ["u"]
    while pending:
        for y in adj[pending.pop()]:
            if y not in seen:
                seen.add(y)
                pending.append(y)
    return "v" in seen

def partitions(edges, separation=()):
    result = []
    for colors in product(range(3), repeat=len(edges)):
        if any(colors[a] == colors[b] for a,b in separation):
            continue
        bd = tuple(boundary(edges, colors, k) for k in range(3))
        if (bd[0] == SOURCES ^ FLIP and not bd[1] and not bd[2]
                and not connected(edges,colors,{0,1})):
            result.append({"n":1,"coefficient":1,"colors":colors})
        A = bd[0]
        if (len(A)==2 and A.issubset(SOURCES)
                and bd[1] == (SOURCES-A)^FLIP and not bd[2]
                and not connected(edges,colors,{1,2})):
            result.append({"n":2,"coefficient":-1,"colors":colors})
    return result

def stats(edges,separation=()):
    p=partitions(edges,separation)
    return {"n1":sum(x["n"]==1 for x in p),
            "n2":sum(x["n"]==2 for x in p),
            "R":sum(x["coefficient"] for x in p),
            "partitions":p}

# Edge order: the three argument edges, then the two parallel edges.
original=[("u","a"),("u","b"),("d","v"),("u","v"),("u","v")]
subdivided=[("u","a"),("u","b"),("d","v"),
            ("u","z1"),("z1","v"),("u","z2"),("z2","v")]
old_restrictions=[(3,0),(4,1)]
new_restrictions=[(3,0),(5,1)]
data={
    "original_unrestricted":stats(original),
    "original_restricted":stats(original,old_restrictions),
    "subdivided_unrestricted":stats(subdivided),
    "subdivided_restricted":stats(subdivided,new_restrictions),
}
assert data["original_unrestricted"]["R"] == -2
assert data["subdivided_unrestricted"]["R"] == -2
assert data["original_restricted"]["R"] == 1
assert data["subdivided_restricted"]["R"] == 1
assert data["subdivided_restricted"]["n1"] == 1
assert data["subdivided_restricted"]["n2"] == 0
# Every allowed subdivision partition is constant on each path, and
# contraction is a bijection of the complete unrestricted partition lists.
old_set={(x["n"],tuple(x["colors"])) for x in data["original_unrestricted"]["partitions"]}
new_set=set()
for part in data["subdivided_unrestricted"]["partitions"]:
    c=part["colors"]
    assert c[3]==c[4] and c[5]==c[6]
    new_set.add((part["n"],tuple(c[:3])+(c[3],c[5])))
assert old_set==new_set
data["scope"]="CJN Proposition 2(43) restricted statement only; no counterexample to unrestricted Proposition 1 or Theorem 1 is asserted."
out=Path(__file__).with_suffix(".json")
out.write_text(json.dumps(data,indent=2)+"\n")
print(json.dumps({k:{q:v[q] for q in ("n1","n2","R")} for k,v in data.items() if isinstance(v,dict)},indent=2))
