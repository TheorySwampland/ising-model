#!/usr/bin/env python3
"""Exact named finite structures, not a model/parameter scan.

Python standard library only. Polynomials are integer exponent dictionaries.
The cumulant is independently expanded from six formal positions. Repeated
physical marks are reduced only inside moments, never in matching counts.
"""
import json
from collections import Counter
from itertools import combinations


def clean(p):
    return Counter({k: v for k, v in p.items() if v})


def linear(*terms):
    p = Counter()
    for q, coefficient in terms:
        for exponent, value in q.items():
            p[exponent] += coefficient * value
    return clean(p)


def product(*terms):
    dimension = len(next(iter(terms[0])))
    p = Counter({(0,) * dimension: 1})
    for q in terms:
        new = Counter()
        for a, av in p.items():
            for b, bv in q.items():
                new[tuple(x + y for x, y in zip(a, b))] += av * bv
        p = new
    return clean(p)


def matchings(labels):
    if not labels:
        yield ()
        return
    for b in labels[1:]:
        rest = tuple(x for x in labels[1:] if x != b)
        for m in matchings(rest):
            yield ((labels[0], b),) + m


LABELS = tuple(range(6))
MATCHINGS = tuple(matchings(LABELS))
assert len(MATCHINGS) == 15 and len(set(MATCHINGS)) == 15


def cumulant_numerator(moment, partition):
    value = product(moment(LABELS), partition, partition)
    for edge in combinations(LABELS, 2):
        rest = tuple(i for i in LABELS if i not in edge)
        value = linear((value, 1), (product(moment(edge), moment(rest), partition), -1))
    for m in MATCHINGS:
        value = linear((value, 1), (product(*(moment(e) for e in m)), 2))
    return value


def avoid_numerator(moment, reference):
    eligible = tuple(m for m in MATCHINGS if not set(m).intersection(reference))
    assert len(eligible) == 8
    value = Counter()
    for m in eligible:
        value = linear((value, 1), (product(*(moment(e) for e in m)), 1))
    return value, eligible


def serialize(p):
    return [{'exponents': list(k), 'coefficient': v} for k, v in sorted(p.items())]


def tree_fixture(name, cuts, expected):
    dimension = len(cuts)
    one = Counter({(0,) * dimension: 1})

    def moment(labels):
        return Counter({tuple(sum(i in cut for i in labels) % 2 for cut in cuts): 1})

    value = cumulant_numerator(moment, one)
    assert value == Counter(expected)
    cases = []
    for m0 in MATCHINGS:
        avoid, eligible = avoid_numerator(moment, m0)
        if name == 'balanced_six_leaf_tree':
            # Each internal cut contains two formal labels: exponent 0 or 2.
            for m in eligible:
                e = next(iter(product(*(moment(edge) for edge in m))))
                assert all(x in (0, 2) for x in e)
            certificate = '8 weights each >= a^2 b^2 c^2; U6=16 a^2 b^2 c^2'
            counts = None
        else:
            counts = Counter()
            for m in eligible:
                e = next(iter(product(*(moment(edge) for edge in m))))
                assert e[0] in (0, 2) and e[2] in (0, 2) and e[1] in (1, 3)
                counts[e[1]] += 1
            assert counts[1] >= 2 and counts[3] <= 6 and sum(counts.values()) == 8
            certificate = 'D>=a^2*b*c^2*(2+6*b^2)=U6/2, by crossing counts and 0<=a,b,c<=1'
        cases.append({'reference': m0, 'avoid_numerator': serialize(avoid),
                      'middle_crossings': dict(counts) if counts else None,
                      'analytic_certificate': certificate})
    return {'name': name, 'variables': ['a', 'b', 'c'], 'cuts': [sorted(x) for x in cuts],
            'external_leaf_factor': 'suppressed; appears once in each term',
            'U6': serialize(value), 'matching_cases': cases}


def homogeneous_cycle_six():
    numerators = {x: Counter() for x in range(64)}
    for edge_mask in range(64):
        boundary = 0
        for i in range(6):
            if edge_mask >> i & 1:
                boundary ^= (1 << i) | (1 << ((i + 1) % 6))
        numerators[boundary][(edge_mask.bit_count(),)] += 1
    partition = numerators[0]

    def moment(labels):
        boundary = 0
        for i in labels:
            boundary ^= 1 << i
        return numerators[boundary]

    value = cumulant_numerator(moment, partition)
    m0 = ((0, 1), (2, 5), (3, 4))
    avoid, _ = avoid_numerator(moment, m0)
    difference = linear((avoid, 2), (value, -1))
    assert partition == Counter({(0,): 1, (6,): 1})
    assert value == Counter({(7,): 24, (9,): 80, (11,): 24})
    assert avoid == Counter({(5,): 8, (7,): 12, (9,): 24, (11,): 12, (13,): 8})
    assert difference == Counter({(5,): 16, (9,): -32, (13,): 16})
    return {'name': 'homogeneous_cycle_six', 'edge_subsets_enumerated': 64,
            'variable': 't=tanh(J), 0<=t<=1', 'reference': m0,
            'partition_polynomial': serialize(partition),
            'U6_times_partition_cubed': serialize(value),
            'D_times_partition_cubed': serialize(avoid),
            'twice_D_minus_U6_times_partition_cubed': serialize(difference),
            'analytic_certificate': '16*t^5*(1-t^4)^2 >= 0'}


def repeated_three_sites():
    physical = (0, 0, 1, 1, 2, 2)
    one = Counter({(0, 0, 0): 1})
    pair_exponents = {(0, 1): (1, 0, 0), (0, 2): (0, 1, 0), (1, 2): (0, 0, 1)}

    def moment(labels):
        odd = tuple(i for i in range(3) if sum(physical[j] == i for j in labels) % 2)
        assert len(odd) in (0, 2)
        return one if not odd else Counter({pair_exponents[odd]: 1})

    value = cumulant_numerator(moment, one)
    avoid, _ = avoid_numerator(moment, ((0, 1), (2, 3), (4, 5)))
    assert value == Counter({(1, 1, 1): 16})
    assert avoid == Counter({(1, 1, 1): 8})
    return {'name': 'six_formal_labels_on_three_doubled_sites',
            'physical_marks': physical, 'variables': ['G01', 'G02', 'G12'],
            'U6': serialize(value), 'D': serialize(avoid), 'sharp_constant_needed': 2}


def main():
    report = {
        'kind': 'exact finite algebra and structural certificates; not a general-graph proof',
        'bounded_scope': {'tree_skeleton_types': 2, 'tree_matching_cases': 30,
                          'cycle_graphs': 1, 'cycle_matching_cases': 1,
                          'cycle_edge_subsets': 64, 'repeated_label_patterns': 1,
                          'numeric_parameter_samples': 0},
        'fixtures': [
            tree_fixture('balanced_six_leaf_tree', ({0, 1}, {2, 3}, {4, 5}), {(2, 2, 2): 16}),
            tree_fixture('caterpillar_six_leaf_tree', ({0, 1}, {0, 1, 2}, {4, 5}),
                         {(2, 1, 2): 4, (2, 3, 2): 12}),
            homogeneous_cycle_six(), repeated_three_sites()
        ],
        'result': 'PASS for these exact identities and finite-structure certificates only'
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
