from itertools import product, combinations
from fractions import Fraction as F

# Four-cycle with two leaves at vertex 3; tanh J=3/5, cosh J=5/4.
# Edge states 0, positive even, odd have weights 4,1,3 up to 4^-|E|.
edges = [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4), (3, 5)]
weights = [4, 1, 3]
states = {}
for q in product(range(3), repeat=len(edges)):
    src = set()
    w = 1
    for (x, y), s in zip(edges, q):
        w *= weights[s]
        if s == 2:
            src.symmetric_difference_update((x, y))
    states.setdefault(frozenset(src), []).append((q, w))

def connected(q, r, u, v, omit=-1):
    seen, todo = {u}, [u]
    while todo:
        x = todo.pop()
        for k, (a, b) in enumerate(edges):
            if k == omit or not (q[k] or r[k]):
                continue
            y = b if x == a else a if x == b else None
            if y is not None and y not in seen:
                seen.add(y)
                todo.append(y)
    return v in seen

def probability(a, b, c, d):
    left = states[frozenset((a, b))]
    right = states[frozenset((c, d))]
    den = sum(w for _, w in left) * sum(w for _, w in right)
    num = sum(w * v for q, w in left for r, v in right
              if connected(q, r, b, c))
    return F(num, den)

checks = budget_checks = competing_checks = positive_competing_checks = 0
for four in combinations(range(6), 4):
    for partner in four[1:]:
        a = four[0]
        other = [x for x in four if x not in (a, partner)]
        pairs = [(a, partner), tuple(other)]
        for selected in range(2):
            (x, b), (c, d) = pairs[selected], pairs[1-selected]
            for x, b in [(x, b), (b, x)]:
                left = states[frozenset((x, b))]
                right = states[frozenset((c, d))]
                den = sum(w for _, w in left) * sum(w for _, w in right)
                p = probability(x, b, c, d)
                relevant = [(k, v if u == x else u) for k, (u, v) in enumerate(edges)
                            if x in (u, v) and (v if u == x else u) not in (b, c, d)]
                for q, w in left:
                    for r, v in right:
                        hits = [k for k, _ in relevant
                                if q[k] == 2 and r[k] == 0
                                and connected(q, r, b, c)
                                and not connected(q, r, b, c, k)]
                        assert len(hits) <= 1
                        budget_checks += 1
                        if len(relevant) >= 2:
                            competing_checks += 1
                            positive_competing_checks += bool(hits)
                for e, y in relevant:
                    mean = weighted = loss = F(0)
                    for q, w in left:
                        for r, v in right:
                            prob = F(w * v, den)
                            occ_over_J = [F(0), F(3), F(5, 3)][q[e]]
                            event = connected(q, r, b, c)
                            mean += prob * occ_over_J
                            weighted += prob * occ_over_J * event
                            if (q[e] == 2 and r[e] == 0 and event
                                    and not connected(q, r, b, c, e)):
                                loss += prob * F(4, 3)
                    shifted = probability(y, b, c, d)
                    assert mean * shifted == weighted - loss
                    assert mean * (shifted - p) == weighted - mean * p - loss
                    checks += 1
assert competing_checks > 0 and positive_competing_checks > 0
print(f"PASS: {checks} exact rational source-transport checks; "
      f"{budget_checks} pivotal-budget configurations; "
      f"{competing_checks} configurations with multiple admissible edges "
      f"({positive_competing_checks} with a candidate pivotal loss)")
