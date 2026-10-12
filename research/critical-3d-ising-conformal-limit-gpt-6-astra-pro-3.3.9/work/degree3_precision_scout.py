"""Target only the degree-three diagnostic of the base unit, equations 26-28.

The first strictly positive Q[0,y] outside the closed neighborhood is recomputed
on the original finite pair graph in exact rational arithmetic. No cube search.
"""
from fractions import Fraction
import json
from itertools import combinations
import random
import numpy as np
from amputated_tensor_scout import moments, solve_exact, cumulant_function


def main():
    rng = random.Random(3391621)
    core_values = [(1,20),(1,5),(1,2),(4,5),(19,20)]
    root_values = [(1,5),(1,2),(4,5)]
    count = 0
    maximum = 0.0
    for n, repetitions in [(7, 400), (8, 200)]:
        for run in range(repetitions):
            edges = [(0,i,*rng.choice(root_values)) for i in (1,2,3)]
            # The core's spanning path and root's three links ensure connectivity.
            for i,j in combinations(range(1,n),2):
                if j == i+1 or rng.random() < (0.3,0.6,1.0)[run % 3]:
                    edges.append((i,j,*rng.choice(core_values)))
            M = moments(n,edges)
            G = np.array([[M[(1<<i)^(1<<j)] for j in range(n)] for i in range(n)])
            e0 = np.array([1.0]+[0.0]*(n-1))
            row = np.linalg.solve(G,e0)
            count += 1
            maximum = max(maximum,float(row[4:].max()))
            threshold = 1e-8*max(1.0,float(np.abs(row).max()))
            if row[4:].max() <= threshold:
                continue
            exact_M = moments(n,edges,exact=True)
            exact_G = [[exact_M[(1<<i)^(1<<j)] for j in range(n)] for i in range(n)]
            exact_row = solve_exact(exact_G,[Fraction(1)]+[Fraction(0)]*(n-1))
            if not any(v>0 for v in exact_row[4:]):
                continue
            U = cumulant_function(exact_M)
            u4 = [U(tuple(sorted((x,1,2,3)))) for x in range(n)]
            tensor = [-v for v in solve_exact(exact_G,u4)]
            assert any(v<0 for v in tensor[4:])
            print(json.dumps({"status":"EXACT_COUNTEREXAMPLE","graphs":count,
                "n":n,"edges_tanh":edges,"Q_root":list(map(str,exact_row)),
                "minus_QU4":list(map(str,tensor))},indent=2))
            return
    print(json.dumps({"status":"NO_COUNTEREXAMPLE_FOUND","graphs":count,
        "maximum_nonneighbor_float":maximum,
        "warning":"Only a finite scout; no general sign conclusion."},indent=2))


if __name__ == "__main__":
    main()
