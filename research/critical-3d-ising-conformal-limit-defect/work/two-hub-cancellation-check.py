"""Targeted exact test of 2 H_zw >= sum_pairings F_ij F_kl."""

from functools import cache
from itertools import combinations
from math import prod
from fractions import Fraction
from pathlib import Path
import json


def inspect(edges, hub_pairs=None):
    n, full = 6, 63

    @cache
    def induced(mask):
        return tuple(e for e in edges if mask >> e[0] & mask >> e[1] & 1)

    @cache
    def z(mask, source):
        if source.bit_count() % 2:
            return 0
        vertices = [v for v in range(n) if mask >> v & 1]
        ee = induced(mask)
        total = 0
        for pattern in range(1 << len(vertices)):
            minus = sum(1 << v for j, v in enumerate(vertices) if pattern >> j & 1)
            weight = prod(q*q if ((minus >> u) ^ (minus >> v)) & 1 else p*p for u,v,p,q in ee)
            total += (-1 if (minus & source).bit_count() % 2 else 1) * weight
        shift = len(ee) - len(vertices)
        return total << shift if shift >= 0 else total // (1 << -shift)

    @cache
    def cut(left, right):
        return prod((2*p*q)**2 for u,v,p,q in edges if ((left >> u & 1) and (right >> v & 1)) or ((right >> u & 1) and (left >> v & 1)))

    @cache
    def pair_hub(i, j, hub):
        pair = (1 << i) | (1 << j)
        single = 1 << hub
        triple = pair | single
        # Under currents with sources ij and empty, i and j already connect.
        # Subtract the sole disconnected partition ij | hub.
        value = z(triple, pair) * z(triple, 0) - z(pair, pair) * z(pair, 0) * cut(pair, single)
        assert value >= 0
        return value

    z0 = z(full, 0)
    minimum = None
    for hub_z, hub_w in (hub_pairs if hub_pairs is not None else combinations(range(n), 2)):
        source = [v for v in range(n) if v not in (hub_z, hub_w)]
        h_num = 0
        for i, j in combinations(source, 2):
            k, ell = [v for v in source if v not in (i, j)]
            left = (1 << i) | (1 << j) | (1 << hub_z)
            right = full ^ left
            h_num += pair_hub(i,j,hub_z) * pair_hub(k,ell,hub_w) * cut(left, right)
        hub_pair = (1 << hub_z) | (1 << hub_w)

        def f_num(i, j):
            pair = (1 << i) | (1 << j)
            value = z(full, pair ^ hub_pair) * z0 - z(full, pair) * z(full, hub_pair)
            assert value >= 0
            return value

        ff_num = 0
        for mate in range(1, 4):
            i,j = source[0], source[mate]
            k,ell = [v for v in source if v not in (i,j)]
            ff_num += f_num(i,j) * f_num(k,ell)
        lhs, rhs = 2 * h_num * z0*z0, ff_num
        if rhs:
            ratio = Fraction(lhs, rhs)
            result = dict(edges=edges, source=source, hubs=[hub_z,hub_w], H_scaled_numerator=h_num, Z_empty_scaled=z0, FF_scaled_numerator=ff_num, comparison_lhs=lhs, comparison_rhs=rhs, difference=lhs-rhs, ratio=str(ratio))
            if minimum is None or ratio < minimum[0]:
                minimum = (ratio, result)
            if lhs < rhs:
                return False, minimum
    return True, minimum


def main():
    # a,b,c,d,z,w = 0,1,2,3,4,5, with all exp(J)=3/2.
    # This is the six-distinct tree used in the symbolic obstruction note.
    pairs = ((0,5),(1,5),(1,4),(2,4),(1,3))
    edges = tuple((*sorted((u,v)),3,2) for u,v in pairs)
    passed, result = inspect(edges, hub_pairs=((4,5),))
    assert not passed
    witness = result[1]
    assert witness["H_scaled_numerator"] == 0
    tangent = Fraction(5,13)
    ff_exact = Fraction(witness["FF_scaled_numerator"], witness["Z_empty_scaled"] ** 4)
    assert ff_exact == 2 * tangent**5 * (1-tangent**2)**2
    report = dict(status="COUNTEREXAMPLE", model="six_distinct_source_path_tree", models_checked=1, inequalities_checked=1, witness=witness, F_product_sum_exact=str(ff_exact), symbolic_F_product_sum="2 t^5 (1-t^2)^2, t=5/13", scope="A fixed exact finite-model verification of the symbolic obstruction; no scan or critical infinite-volume conclusion.")
    Path(__file__).with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    main()
