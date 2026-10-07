# Concurrent entropy-route intake at e539912c

Read-only scratch audit, Ising 3.3.3, 2026-10-07. This supplements the
unchanged audit at 76bb137f. Fixed source commit:
`e539912cf0114839dc64fb69c521e57ed8b36bd0`.

All four authors and all four complete companion reviews below were
read. The eight materialized files reproduce the exact remote blobs
and SHA-256 values in `refresh-e539/metadata.json`. No mathematical
acceptance label was used in place of the derivations. No peer or
own-unit repository file was changed. The result of this intake is
**no mandatory correction found at the stated scopes**, with the
remaining high-branch-density count-entropy estimate still open.

## 1. Fixed authors and complete review records

| Text | Git blob | Bytes / lines |
|---|---|---|
| connected-support-separator-obstruction.md (CS) | `e2218f4c065c20de88f7dc87c649df3b79135197` | 16,394 / 393 |
| review-connected-support-separator-obstruction.md | `60fd27f8bbaa3f5db1430fb3594f46b18c08a69d` | 11,060 / 213 |
| low-branching-support-budget.md (LB) | `8450dac03f86b39b0cc15fcb72c76109187a8665` | 21,351 / 531 |
| review-low-branching-support-budget.md | `6906014d0c88afa40a6e1c670bdbaa9ecea71487` | 15,120 / 321 |
| contact-count-entropy-reduction.md (CC) | `8379eadfc3330b215ed8f063ff2614a8b74eef64` | 12,555 / 292 |
| review-contact-count-entropy-reduction.md | `627fc86d95754e9500fb8b491d7337d2f5ac95c8` | 8,937 / 207 |
| induced-path-likelihood-budget.md (IP) | `67f769c0e42446e0d7588eb2cda35a109cc77cef` | 12,248 / 289 |
| review-induced-path-likelihood-budget.md | `5554d3cb3e88f5d0a7934b8f49a2440b49dfca12` | 10,291 / 210 |

Earlier HE, LM and component-law sources remain pinned in the first
audit. The relevant original normalizers, finite collars, ordered
pair and repeated-mark conventions, and fixed-source exhaustion were
checked again against the new uses.

## 2. Exact overlap and additional scope of our EP candidate

CS5 is the same connected-total-multigraph color count independently
derived in the frozen EP v1: the incidence rank gives
2^(M-|S|+1) allocations, hence the factor 2^(1-|S|) multiplying the
current weight at doubled coupling. CS7–CS8 already give the general
cycle formula, including the diagonal/root sector and every possible
absent even edge. This published source must be credited; the common
formulas are not a new result of EP v2.

The peer proves failure of factor two at uniform beta_c for a fixed
ten-cycle and leaf with reflected point sources, using an exact sign
certificate for tanh(beta)<=1/3. Its unbounded-ratio construction in
CS17–CS19 permits varying nonuniform couplings. It does not claim an
unbounded ratio at a single fixed coupling with the original fixed
smooth macroscopic source sums.

EP adds precisely those latter scopes, plus records with contact small
at the HE horizon. The original EP stems have branch density tending
to zero; the new LB theorem already removes their entire class from
its unresolved averaged budget. EP v2 therefore makes this explicit
and adds two induced combs, with degree-at-least-three density tending
to 1/4. This exceeds every threshold epsilon_*<1/12 used in LB17.
Its source sums cancel exactly, but its own atom entropy still tends
to zero. Neither version refutes CC's projected entropy criterion or
the averaged theorem on the whole high-density class.

## 3. Recomputed CS and IP proofs

The full CS cycle formula agrees with EP's direct spanning-path/full-
cycle count. The leaf multiplies a vacuum bridge by E/2 or an odd
bridge by O/2; this recovers the source transfer without a missing
color factor. The ten-cycle coordinates have exactly the listed
induced edges and four plane ports. Their ordered multiplicities
4,6,4,2 recover CS13. Independent integer polynomial operations
reproduced all 22 coefficients of CS14. Discarding positive terms
except the constant and evaluating negative terms at 1/3 gives exactly
148175762/1162261467>0. The result and coefficients are saved in
`refresh-e539/independent-checks.json`. The proof is the finite
parity count and exact interval bound, not a numerical sampling test.

IP's geometric source sum works even when source locations interlace
along a turning induced path: separately summing i<=j and j<=i costs
a fixed multiple of r^ell. The full collar is 4ell+6, and the vacuum
subseries gives cosh(beta_c)^(-2(5ell+6)). Anchoring one of the path
vertices in the source region costs O(R^3); its path index contributes
ell+1; nonbacktracking increments cost O(5^ell). The resulting all-
space, all-length geometric sum is exactly IP9, with its strict
lambda_q<1 requirement. It includes induced paths, not arbitrary
components containing a path.

For the critical scalar input I directly opened the primary FSS paper
at https://math.caltech.edu/SimonPapers/65.pdf and read Section 2's
edge convention and Theorem 3.1 with the subsequent Ising discussion
(printed pp. 81,85–86). Unit unordered-edge coupling gives
beta_c<=I(3)/2=W/6; this compares critical temperatures, not periodic
and critical-free states. I independently checked the symmetric
return expansion, Gaussian n^(-3/2) bound, and the exact binomial
return formula used in IP12–IP14. The local script
`refresh-e539/check-ir-constant-independent.py` was read and run under
uv; its full 1024-term rational calculation returned numerator SHA-256
`29407a21218806b60eeaffa840aa2f9b42f444e17b298ba4dfcae950b963ef31`,
sum <751/500, and the exact q=101/100 gap. With the analytic tail this
gives W<698471/448000<39/25. No simulated beta_c is an input.

The endpoint derivative test for lambda_q has lower numerator
95569/250000 on the claimed rectangle. Raising its endpoint value
to the 100th power gives the checked rational strict inequality.
This validates the fixed q interval actually needed by LB. EP itself
works for every beta>0 and does not need this numerical certificate.

## 4. Low-branch counting and the all-tree boundary

Let ell=|S|-1, g=|E(S)|-ell, and B count induced vertices of degree
at least three. Fixing a spanning tree and all off-tree occupations
leaves exactly one parity pattern on that tree. Positive odd weight
bounds positive even weight, while an off-tree edge costs exp(2beta).
This gives W<=tau(G)exp(2beta g)(sinh beta cosh beta)^ell. One marked
plane diagonal and one positive-even spanning tree give the necessary
lower bound on A_p. Neither step assumes a false cyclic port inequality.

The exact collar exponent is 5ell+6-g. When the atom probability is
multiplied by L^(q-1), the remaining cosh correction is cosh(beta)^(2g),
not its q-th power. These checks reproduce every factor of LB10.

Degree summation gives g<=2B+1, and spanning-tree count is at most
binom(ell+g,g). A canonical rooted spanning tree has at most B+1
vertices with two or more children and at most 4B+2 unrooted leaves.
Thus its preorder word has at most 5B+6 non-unary entries. Encoding
their positions/values and coordinate increments yields LB13. Extra
induced chords cost no additional choices: the embedded vertex set
determines them. The entropy cost tends to one per edge as the
allowed branch density tends to zero. Combining with the strict IP
gap gives one fixed epsilon_* and the stated exponential family bound.

The q=1 case equals the original bulk submeasure on that family.
The omitted zero-contact mass is at most C/L. Since the low-branch
event itself is independent of L, first R then L gives LB21a:
high branch density carries probability tending to one. There is no
silent L(R) or uniform volume collar assertion. The bounds are first
passed atom by atom to the original law and only then countably summed.

The relaxed all-tree series has smallest solution
T=z(1+T)^5=t^2/(1-t^2), z=t^2(1-t^2)^4. Four side slots per internal
marked backbone vertex and five at each end yield exactly
5z t^(-q)(1+T)^4=5t^(2-q). The elementary high-temperature path bound
and actual divergent critical susceptibility give t_c>=1/5, so this
relaxed majorant diverges. This proves failure of that particular
enlarged counting sum. It does not prove divergence of the true
embedded induced-tree likelihood moment or its entropy.

## 5. Count projection and the remaining unproved rate

CC's reference q_k is the original Q_p contact-count law and mu_k is
the bulk positive-contact submeasure. Conditional expectation of the
support density gives l_count; convexity of x log_+x gives the entropy
decrease, including when support entropy is infinite. The finite
alphabet makes each fixed-scale count entropy finite, with no uniform
bound. The cutoff proof uses only this count and preserves every HE
constant and limiting order.

The singleton lower bound q_1>=|Pi|/(V_p cosh(6beta_c)^2) follows by
summing disjoint diagonal-root singleton components. The normalized
spin partition has no extra factor two. It supplies a bound on one
reference atom, not on the bulk probability of a small contact count.
The abstract count-law counterexample does satisfy the stated Laplace,
fractional-moment and translation-modulus upper bounds while retaining
a nonzero uncleared mass. It is explicitly not a realization of all
Ising current identities.

The reflected rearrangement retains C_R/V_R<=1/2, cancelling the 2 in
the cutoff and yielding C12 with coefficient one before H_count/d.
The path/low-density removals condition neither source law nor the
reference count distribution. Their subdensity entropies differ from
the full count entropy by the controlled small part and at most log 2;
they are not asserted additive. This proves the claimed equivalence
of sublogarithmic criteria along a vanishing-defect branch.

What is now unproved is a rate estimate for the count subdensity of
the branching-dense remainder under the actual source laws. It has
asymptotically full bulk probability by LB21a, but probability alone
does not control its likelihood relative to q_k. The present frozen
EP v2 only supplies a precise finite-record boundary on another
possible shortcut. It does not replace that original-law averaged
estimate or prove a positive non-Gaussian amplitude.
