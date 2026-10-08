"""Exact posthoc-eta divergence calibration, no critical simulation."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


def root_component(n, mask, root):
    left = right = root
    while left > 0 and mask >> (left-1) & 1:
        left -= 1
    while right < n and mask >> right & 1:
        right += 1
    return set(range(left,right+1))


def kernel_minus_one(n, mask, eta, p):
    left = root_component(n, mask, 0)
    right = root_component(n, mask, n)
    if left & right:
        return None
    cross = [(i,i+1) for i in range(n) if i in left and i+1 in right]
    if not cross:
        return F(0)
    assert len(cross) == 1
    d = n-cross[0][1]
    return eta ** d * (1-eta)*p/(1-p)


def main():
    s = F(1)
    h = F(1)
    scores = {1:s}
    harmonics = {1:h}
    term_checks = 0
    for d in range(1,256):
        q = F(d**d,(d+1)**(d+1))
        assert F(1,3*(d+1)) <= q <= F(1,d+1)
        assert q == (1-F(d,d+1))*F(d,d+1)**d
        s += q
        h += F(1,d+1)
        scores[d+1] = s
        harmonics[d+1] = h
        term_checks += 1
    lengths = list(range(2,65))+[96,128,256]
    bounds = []
    for n in lengths:
        sn, hn = scores[n], harmonics[n]
        assert (hn+2)/3 <= sn <= hn
        bounds.append({
            "n":n,
            "S_exact":str(sn) if n <= 8 else None,
            "S_numerator_bits":sn.numerator.bit_length(),
            "S_denominator_bits":sn.denominator.bit_length(),
            "S_display_float":float(sn),
            "H_display_float":float(hn),
            "verified_exact":"(H_n+2)/3 <= S_n <= H_n",
        })
    support_states = 0
    rows = []
    for p in (F(1,5),F(1,3),F(2,3)):
        for n in range(2,11):
            r = F(0)
            fixed = {eta:F(0) for eta in (F(0),F(1,4),F(1,2),F(3,4))}
            posthoc = F(0)
            interior = {eps:F(0) for eps in (F(1,4),F(1,16),F(1,64))}
            contacting = 0
            for mask in range(1 << n):
                opened = mask.bit_count()
                mass = p**opened*(1-p)**(n-opened)
                support_states += 1
                if opened == n:
                    assert root_component(n,mask,0) == set(range(n+1))
                    r += mass
                    continue
                for eta in fixed:
                    val = kernel_minus_one(n,mask,eta,p)
                    assert val is not None
                    fixed[eta] += mass*val
                k = root_component(n,mask,0)
                l = root_component(n,mask,n)
                cross = [i for i in range(n) if i in k and i+1 in l]
                assert bool(cross) == (opened == n-1)
                if not cross:
                    continue
                contacting += 1
                d = n-cross[0]-1
                eta = F(d,d+1)
                posthoc += mass*kernel_minus_one(n,mask,eta,p)
                for eps in interior:
                    use = eps if d == 0 else eta
                    assert 0 < use < 1
                    interior[eps] += mass*kernel_minus_one(n,mask,use,p)
            assert r == p**n
            assert contacting == n
            for eta,val in fixed.items():
                assert val == r*(1-eta**n)
            assert posthoc == r*scores[n]
            for eps,val in interior.items():
                assert val == r*(scores[n]-eps)
            rows.append({
                "p":str(p),"n":n,"r":str(r),
                "posthoc_ratio":str(posthoc/r),
                "fixed_eta_verified":len(fixed),
                "interior_epsilon_verified":len(interior),
                "contacting_records":contacting,
            })
    assert support_states == 6132
    assert len(lengths) == 66
    script = Path(__file__).resolve()
    result = {
        "status":"PASS",
        "claim":"AG29--AG31 finite identities; asymptotic coefficient is proved analytically.",
        "source_law":"Legal empty-parity repeated-root path current fiber with exact Bernoulli support.",
        "scope":"No original infinite critical Gaussian-mixture assertion and no current-count cutoff.",
        "support_states":support_states,
        "full_support_models":len(rows),
        "optimized_term_checks":term_checks,
        "harmonic_bound_lengths":len(lengths),
        "full_support_rows":rows,
        "harmonic_rows":bounds,
        "arithmetic":"All assertions Fraction exact; floats are display only.",
        "script_sha256":hashlib.sha256(script.read_bytes()).hexdigest(),
    }
    dest = script.with_name("batch15-accepted-depth-path-check.json")
    dest.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({k:result[k] for k in
                      ("status","support_states","full_support_models","optimized_term_checks",
                       "harmonic_bound_lengths","script_sha256")},indent=2))


if __name__ == "__main__":
    main()
