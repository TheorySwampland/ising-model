"""Exact three-port ordering calibration on one fixed zero-field ferro graph.

Only the new pointwise ordering/increment question is checked. This is not a
retest of the universal BC theorem and does not refute the averaged conjecture.
Run: uv run python check/multiport_order_calibration.py
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


NAMES = ['X', 'Y', 'U', 'V', 'W']
# v_e=exp(2J_e)>1. Each physical edge weight, after removing the common
# constant exp(-J_e), is v_e on agreeing endpoints and 1 on disagreeing ones.
EDGES = [(0, 1, 3), (0, 2, 4), (0, 3, 2), (0, 4, 3),
         (1, 2, 4), (1, 3, 4), (1, 4, 6)]


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def main():
    rows = {b: {'z': 0, 'sx': 0, 'sy': 0, 'sxy': 0}
            for b in product([-1, 1], repeat=3)}
    for spin in product([-1, 1], repeat=5):
        weight = 1
        for i, j, v in EDGES:
            if spin[i] == spin[j]:
                weight *= v
        row = rows[spin[2:]]
        row['z'] += weight
        row['sx'] += weight * spin[0]
        row['sy'] += weight * spin[1]
        row['sxy'] += weight * spin[0] * spin[1]
    z = sum(row['z'] for row in rows.values())
    assert z == 18306
    for row in rows.values():
        row['nu'] = F(row['z'], z)
        row['mx'] = F(row['sx'], row['z'])
        row['my'] = F(row['sy'], row['z'])
        row['h'] = F(row['sxy'], row['z'])
        row['y'] = row['mx'] * row['my']
    a, b = rows[(1, -1, -1)], rows[(1, 1, -1)]
    assert (a['mx'], a['my'], a['h'], a['y']) == (
        F(-13, 25), F(-19, 25), F(3, 5), F(247, 625))
    assert (b['mx'], b['my'], b['h'], b['y']) == (
        F(55, 89), F(55, 89), F(57, 89), F(3025, 7921))
    dh, dy = b['h'] - a['h'], b['y'] - a['y']
    assert dh == F(18, 445) and dy == F(-65862, 4950625)
    assert dh > 0 > dy
    excess = abs(dh) - abs(dy)
    assert excess == F(134388, 4950625) > 0
    c = sum(row['nu'] * row['h'] for row in rows.values())
    r = sum(row['nu'] * row['y'] for row in rows.values())
    q = sum(row['nu'] * (row['h'] - c)**2 for row in rows.values())
    vy = sum(row['nu'] * (row['y'] - r)**2 for row in rows.values())
    # This exact negative sign prevents mistaking the local obstruction for
    # an averaged-variance counterexample under the original boundary law.
    assert q - vy == F(-70678970184160247271870464,
                       3000117649821545918682609375) < 0
    result = {
        'status': 'PASS: local ordering and unit-increment contraction fail; averaged variance conjecture not refuted',
        'vertices': NAMES, 'D': ['X', 'Y'], 'B': ['U', 'V', 'W'], 'O': [],
        'coupling_convention': 'J_e=(1/2)log(v_e), all v_e>1',
        'edges': [[NAMES[i], NAMES[j], v] for i, j, v in EDGES],
        'partition_after_common_factor_removal': z,
        'actual_boundary_rows': rows,
        'witness': {'tau': [1, -1, -1], 'tau_prime': [1, 1, -1],
                    'delta_H': dh, 'delta_Y': dy,
                    'absolute_increment_excess': excess},
        'actual_nu_aggregate': {'C': c, 'R': r, 'Q': q, 'var_Y': vy,
                                'Q_minus_var_Y': q - vy},
        'enumerated_spin_configurations': 32,
        'boundary_configurations': 8,
        'assertions': 7,
    }
    output = Path(__file__).with_name('multiport_order_calibration_result.json')
    output.write_text(json.dumps(encode(result), indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'assertions': 7,
                      'result': str(output)}))


if __name__ == '__main__':
    main()
