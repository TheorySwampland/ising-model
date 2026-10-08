"""Independent k=2 model: infer blocks from colors, never generate set partitions."""
from itertools import product
from pathlib import Path
import json

A = frozenset([0, 1, 2, 3])
UV = frozenset([0, 4])
seven = [(0,1),(0,2),(4,3),(0,5),(5,4),(0,6),(6,4)]

def calculate(edges, restrictions):
    result = []
    for colors in product(range(3), repeat=len(edges)):
        if any(colors[x] == colors[y] for x,y in restrictions):
            continue
        parity = [set(), set(), set()]
        for (x,y), color in zip(edges, colors):
            parity[color].symmetric_difference_update([x])
            parity[color].symmetric_difference_update([y])
        for p in (1,2):
            if p == 1:
                if parity != [set(A ^ UV), set(), set()]:
                    continue
                Q = A
            else:
                B = frozenset(parity[0])
                Q = frozenset(parity[1]) ^ UV
                if (not B or not Q or len(B)%2 or len(Q)%2
                        or B & Q or B | Q != A or parity[2]):
                    continue
            adj = {v: set() for v in range(7)}
            for (x,y), color in zip(edges, colors):
                if color in (p-1,p):
                    adj[x].add(y)
                    adj[y].add(x)
            todo = [0]
            reached = set()
            while todo:
                x = todo.pop()
                if x not in reached:
                    reached.add(x)
                    todo.extend(adj[x]-reached)
            if 4 in reached:
                continue
            result.append({"p":p, "Q":sorted(Q), "colors":colors, "weight":(-1)**(p-1)})
    return {"R":sum(t["weight"] for t in result), "count":len(result), "partitions":result}

cases = {
    "seven_unrestricted":calculate(seven, []),
    "seven_restricted":calculate(seven, [(3,0),(5,1)]),
    "nine_positive_distinguished_current":calculate(seven+[(0,4),(0,4)], [(3,0),(5,1)]),
    "H2_asymmetry":calculate(seven[:3], [(0,2)]),
}
assert cases["seven_unrestricted"]["R"] == -2
assert cases["seven_restricted"]["R"] == 1
assert cases["nine_positive_distinguished_current"]["R"] == 1
assert cases["seven_restricted"]["count"] == cases["nine_positive_distinguished_current"]["count"] == 1
parts = cases["H2_asymmetry"]["partitions"]
cases["Eq90"] = {
    "j2_in":sum(t["weight"] for t in parts if 1 in t["Q"] and 2 not in t["Q"]),
    "j3_in":sum(t["weight"] for t in parts if 2 in t["Q"] and 1 not in t["Q"]),
}
assert cases["Eq90"] == {"j2_in":0, "j3_in":-1}
destination = Path(__file__).with_name("cjn-direct-color-results.json")
destination.write_text(json.dumps(cases,indent=2)+"\n")
print(json.dumps({k:{"R":v["R"],"count":v["count"]} if "R" in v else v for k,v in cases.items()}))
