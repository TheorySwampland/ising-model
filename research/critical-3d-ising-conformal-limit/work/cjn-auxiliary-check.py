"""Check the constrained k=2 counterexample to CJN Proposition 2 (43).

The graph and restrictions are from Borgnia--Chung--Shapiro,
arXiv:2609.25348v1, Appendix A. This checks the auxiliary partition sum,
not the Ursell monotonicity theorem or an Ising scaling-limit claim.
"""

from itertools import product


EDGE = (
    ("u", "j2"), ("u", "j3"), ("v", "j4"),
    ("u", "a"), ("a", "v"), ("u", "b"), ("b", "v"),
)
MARK = frozenset(("u", "j2", "j3", "j4"))
PAIR = frozenset(("u", "v"))
RESTRICTION = ((3, 0), (5, 1))


def boundary(indices):
    odd = set()
    for i in indices:
        odd.symmetric_difference_update(EDGE[i])
    return frozenset(odd)


def connected(indices):
    reached = {"u"}
    while True:
        old = reached.copy()
        for i in indices:
            x, y = EDGE[i]
            if x in reached or y in reached:
                reached.update((x, y))
        if reached == old:
            return "v" in reached


def admissible():
    for assignment in product(range(3), repeat=len(EDGE)):
        classes = tuple(tuple(i for i, c in enumerate(assignment) if c == j)
                        for j in range(3))
        odd = tuple(boundary(c) for c in classes)
        if odd == (MARK ^ PAIR, frozenset(), frozenset()):
            if not connected(classes[0] + classes[1]):
                yield 1, assignment, classes
        if len(odd[0]) == 2 and odd[0] <= MARK:
            if odd[1] == ((MARK - odd[0]) ^ PAIR) and not odd[2]:
                if not connected(classes[1] + classes[2]):
                    yield 2, assignment, classes


def main():
    assert boundary(range(len(EDGE))) == MARK ^ PAIR
    # The underlying graph contains uv with current multiplicity zero.
    assert all(frozenset(EDGE[i]) != PAIR and EDGE[i][0] != EDGE[i][1]
               for pair in RESTRICTION for i in pair)
    full = list(admissible())
    restricted = [a for a in full
                  if all(a[1][i] != a[1][j] for i, j in RESTRICTION)]
    assert [sum(n == k for n, _, _ in full) for k in (1, 2)] == [1, 3]
    assert [sum(n == k for n, _, _ in restricted) for k in (1, 2)] == [1, 0]
    assert sum(1 if n == 1 else -1 for n, _, _ in full) == -2
    assert sum(1 if n == 1 else -1 for n, _, _ in restricted) == 1
    assert restricted[0][2] == ((0, 1, 2), (), (3, 4, 5, 6))
    print("Checked all 3^7 edge assignments.")
    print("Unconstrained: n=1 count 1, n=2 count 3, R=-2.")
    print("Constrained: n=1 count 1, n=2 count 0, R=1.")
    print("Required constrained sign at k=2 is -R>=0; actual value is -1.")


if __name__ == "__main__":
    main()
