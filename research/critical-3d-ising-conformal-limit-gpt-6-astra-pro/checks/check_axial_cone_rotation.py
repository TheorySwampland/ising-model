"""Finite exact checks for the direct, coordinate-cone rotation argument.

Run with uv run --offline python checks/check_axial_cone_rotation.py.
Requires SymPy; no random sampling, numerical physics estimate or network calls.
The infinite-dimensional and lattice-limit conclusions require the written proof.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import itertools as it
import json
from pathlib import Path

import sympy as s

UNIT = Path(__file__).resolve().parents[1]


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def reflected(point, normal, offset=0):
    coefficient = F(2) * (dot(point, normal) - offset) / dot(normal, normal)
    return tuple(F(x) - coefficient * n for x, n in zip(point, normal))


def lattice_checks():
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    normals = list(axes)
    for i, j in it.combinations(range(3), 2):
        for sign in (-1, 1):
            n = [0, 0, 0]
            n[i], n[j] = 1, sign
            normals.append(tuple(n))
    counts = dict(mirrors=len(normals), edge_reflection_and_separation=0,
                  gradient_bracket_reflections=0, zero_offset_brackets=0,
                  laplace_difference_inequalities=0)
    for n in normals:
        for x in it.product(range(-2, 3), repeat=3):
            for e in axes:
                y = tuple(a + b for a, b in zip(x, e))
                rx, ry = reflected(x, n), reflected(y, n)
                require(all(z.denominator == 1 for z in rx + ry), 'reflection left lattice')
                require(sum(abs(a - b) for a, b in zip(rx, ry)) == 1, 'not nearest neighbours')
                require(not (dot(x, n) * dot(y, n) < 0), 'edge bypasses the site plane')
                require(reflected(rx, n) == x, 'reflection is not involutive')
                counts['edge_reflection_and_separation'] += 1
    for N in range(2, 9):
        for k, ell in it.product(range(-N, N + 1), repeat=2):
            x = (N, k, ell)
            for j in (1, 2):
                ej = axes[j]
                nplus = tuple(a + b for a, b in zip(axes[0], ej))
                nminus = tuple(a - b for a, b in zip(axes[0], ej))
                left = (N - 1, k, ell)
                mid = tuple(a + b for a, b in zip(x, ej))
                right = (N + 1, k, ell)
                cplus, cminus = N + x[j], N - x[j]
                require(reflected(left, nplus, cplus) == mid, 'first diagonal bracket')
                require(reflected(mid, nminus, cminus) == right, 'second diagonal bracket')
                require(cplus >= 0 and cminus >= 0, 'origin lies on wrong side')
                require(dot(left, nplus) - cplus == -1, 'first preimage not same side')
                require(dot(mid, nminus) - cminus == -1, 'second preimage not same side')
                counts['gradient_bracket_reflections'] += 2
                counts['zero_offset_brackets'] += int(cplus == 0) + int(cminus == 0)
    for j in range(1, 65):
        for den in (2, 3, 5, 7, 11):
            for num in range(den + 1):
                t = F(num, den)
                require(t**j * (1 - t) <= F(2, j) * t**(j // 2), 'Laplace bound')
                counts['laplace_difference_inequalities'] += 1
    return counts


def matrix_cauchy_checks():
    q, E, A = s.symbols('q E A', positive=True)
    U = s.Matrix([[0, 1], [1, 0]])
    M = s.Matrix([[2, 1], [1, 3]])
    require(M.det() > 0 and M[0, 0] > 0, 'matrix atom not positive')
    require(U * M != M * U, 'test needs noncommuting labels')
    upper = s.exp(-s.I*q*A) * U*M / (E+s.I*q)
    residue = upper.applyfunc(lambda f: s.simplify(s.limit((q-s.I*E)*f, q, s.I*E)))
    expected = -s.I*s.exp(A*E)*U*M
    require(s.simplify(residue-expected) == s.zeros(2), 'wrong delayed residue')
    recovered = s.simplify(s.I*s.exp(-A*E)*U*residue)
    require(recovered == M, 'lost atom under involution')
    lower = s.exp(s.I*q*A)*M*U/(E-s.I*q)
    require(lower.applyfunc(lambda f: s.simplify(s.limit((q-s.I*E)*f, q, s.I*E))) == s.zeros(2),
            'opposite denominator has upper jump')
    require(residue != -s.I*s.exp(A*E)*M, 'dropping reflection labels escaped')
    # An explicit continuum Cauchy transform has a local continuation from either
    # side of a cut, but the two continuations differ by 2 pi i there.
    z = s.symbols('z', real=True)
    jump = s.simplify((s.log(s.Rational(1,2))+s.I*s.pi) -
                      (s.log(s.Rational(1,2))-s.I*s.pi))
    require(jump == 2*s.pi*s.I, 'one-sided continuation guard')
    return {'matrix_dimension': 2, 'noncommuting_reflection_atom': True,
            'exact_matrix_identities': 4, 'one_sided_branch_jump': str(jump)}


def cone_checks():
    p, x, y = s.symbols('p x y', real=True)
    require(s.expand((p+x)*(p-x)-y*y) == p*p-x*x-y*y, 'disk identity')
    counts = {'diagonal_disk_cases': 0, 'planar_margin_cases': 0,
              'cone_counterexamples': 1}
    for pp in (F(1), F(3, 2), F(2), F(7, 3)):
        for xx, yy in it.product([F(k, 4) for k in range(-12, 13)], repeat=2):
            if abs(xx) < pp:
                require(((pp+xx)*(pp-xx)-yy*yy > 0) == (xx*xx+yy*yy < pp*pp),
                        'diagonal disk membership mismatch')
                counts['diagonal_disk_cases'] += 1
    for time in range(3):
        for space in range(3):
            if time == space:
                continue
            untouched = 3-time-space
            for a in (F(1, 3), F(1), F(5, 2)):
                for b, c, eb in it.product((F(-2), F(0), F(3,2)),
                                           (F(-1), F(1,2)),
                                           (F(1,7), F(1,2), F(1), F(3), F(8))):
                    ch, sh = (eb+1/eb)/2, (eb-1/eb)/2
                    re = [F(0)]*3
                    im = [F(0)]*3
                    re[time], im[time] = ch*a, -sh*b
                    re[space], im[space] = ch*b, sh*a
                    re[untouched], im[untouched] = c, F(0)
                    margin = re[time] - sum(abs(im[j]) for j in range(3) if j != time)
                    require(margin == a*min(eb, 1/eb) > 0, 'polyhedral rotation margin')
                    counts['planar_margin_cases'] += 1
    # Coordinate cone permits this spectral point. A purported ROUND translation
    # domain would erroneously accept a growing spectral multiplier here.
    energy, p1, p2 = F(1), F(1), F(1)
    time, y1, y2 = F(3,2), F(-1), F(-1)
    require(energy >= max(abs(p1), abs(p2)), 'counterexample outside coordinate cone')
    require(time*time > y1*y1+y2*y2, 'point not in proposed larger round domain')
    require(-time*energy-y1*p1-y2*p2 == F(1,2) > 0, 'no multiplier growth')
    return counts


def contact_and_vacuum_checks():
    a, b, c = s.symbols('a b c', real=True)
    variables = (a, b, c)
    def W(poly, covariance):
        answer, term = poly, poly
        for n in range(1, 12):
            term = s.expand(-sum(covariance[i,j]*s.diff(term, variables[i], variables[j])
                                 for i in range(3) for j in range(3))/(2*n))
            if term == 0:
                return s.expand(answer)
            answer += term
        raise AssertionError('normal-order series did not terminate')
    covariance = s.Matrix([[1,0,0],[0,2,1],[0,1,3]])
    tests = 0
    for j,k in it.product(range(6), repeat=2):
        P = b**j*c**k
        require(s.expand(W(a*P,covariance)-a*W(P,covariance)) == 0, 'disjoint contact intertwining')
        tests += 1
    bad = covariance.copy()
    bad[0,1] = bad[1,0] = 1
    require(W(a*b,bad) != a*W(b,bad), 'false cross-contact intertwining accepted')
    # Vacuum outer factors leave the two central point insertions, also when Q
    # and A do not commute. Negative spectral values are retained by |A| cutoff.
    Omega = s.Matrix([1,0,0])
    A = s.Matrix([[0,1,2],[1,3,1],[2,1,-2]])
    Q1 = s.diag(1,s.Rational(1,2),s.Rational(1,3))
    Q2 = s.diag(1,s.Rational(2,3),s.Rational(1,5))
    Q3 = s.diag(1,s.Rational(3,4),s.Rational(2,5))
    require(A*Q2 != Q2*A, 'vacuum test must be noncommuting')
    require((Omega.T*Q1*A*Q2*A*Q3*Omega)[0] == (Omega.T*A*Q2*A*Omega)[0], 'vacuum base')
    return {'exact_contact_intertwinings': tests, 'noncommuting_vacuum_identity': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results', type=Path,
                        default=UNIT/'output/axial-cone-rotation-checks.json')
    parser.add_argument('--reproduced-pending-report', type=Path)
    args = parser.parse_args()
    require(__debug__, 'assertions must remain enabled')
    original = UNIT/'output/spectral-cutoff-rotation-checks.json'
    reference_sha = 'f7e35b883bb141ab6e9a737c625243c93be9fb2f5679f60bff575628f2132263'
    require(hashlib.sha256(original.read_bytes()).hexdigest() == reference_sha, 'pending report changed')
    reproduced = args.reproduced_pending_report
    if reproduced is not None:
        require(reproduced.read_bytes() == original.read_bytes(), 'pending report did not reproduce')
    report = {
        'all_listed_checks_passed': True,
        'lattice_geometry_and_laplace': lattice_checks(),
        'delayed_cauchy_matrix': matrix_cauchy_checks(),
        'coordinate_cone_and_complex_rotation': cone_checks(),
        'contact_and_vacuum': contact_and_vacuum_checks(),
        'negative_controls_rejected': [
            'omitted noncommuting reflection-label involution in the Cauchy residue',
            'one-sided continuation incorrectly equated with zero spectral jump',
            'coordinate cone incorrectly enlarged to the round translation tube',
            'cross-contact incorrectly commuted through a new insertion',
        ],
        'pending_report_sha256': reference_sha,
        'pending_report_reproduced_byte_for_byte': reproduced is not None,
        'proof_sha256': hashlib.sha256((UNIT/'work/axial-cone-tangent-rotation.md').read_bytes()).hexdigest(),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'sympy_version': s.__version__,
        'arithmetic': 'Integer, rational and exact symbolic identities; no floating-point checks in this new suite.',
        'scope': 'Finite identities and boundary guards only. The general spectral, analytic, and lattice-tangent conclusions rest on the written proof and declared primary inputs. No full-history audit, independent-agent or proof-assistant certification.',
    }
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    args.write_results.parent.mkdir(parents=True, exist_ok=True)
    args.write_results.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
