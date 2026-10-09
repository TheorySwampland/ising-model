# Complete nonauthor review of the critical magnetic path obstruction

Unit **Ising 3.3.8**, batch 11. Reviewer **flow11**.
Composition author **root / Lacia**. Date 2026-10-09 UTC.

**Verdict: PASS for MP1–MP12 and Theorem MP-A in their stated fixed-source,
nonnegative-amplitude, exact whole-marginal and microscopic-reference scope.**
No mandatory mathematical correction is required. The new finite ghost
comparison and its composition with the previously reviewed PF path bound
were independently reconstructed. The infinite entropy conclusion applies
also to nonconstant amplitude loops, but does not imply mutual singularity
or an obstruction to the original static field limit.

## 1. Accepted object and independence

The complete 257-LF main
[magnetic-path-obstruction-batch-11.md](../work/magnetic-path-obstruction-batch-11.md)
was read, including its source and post-freeze attribution record. The
accepted object is:

- 10,931 bytes / 257 LF;
- SHA256 `57c30decb385112790af013feee827be4c3d7bc53f3dcd3851f2e719a8259e6c`;
- Git blob `c78470044f5ec6d124bd9d24197ae434f3316cc3`.

The reviewer is the author of the separate PF manuscript. PF was frozen
before this composition existed, and root's complete nonauthor review of
PF preceded the composition. This reviewer did not propose the ghost
comparison or supply the bubble/path composition before receiving the MP
review assignment. Receiving the author's post-freeze summary of that
candidate does not constitute contribution to its proof. This report is a
nonauthor review of the new MP argument, **not an extra independent review
vote for PF**. The prior theorem and the new composition have distinct
authorship and acceptance records.

The frozen PF main and author log remain at their original identities:

| PF antecedent | Exact object |
| --- | --- |
| [physical-flow-batch-11.md](../work/physical-flow-batch-11.md) | 24,924 B / 626 LF; SHA256 `ea904b57f712d8916dc7f0c9404b2ef20c94410c2cb9e3d72a6ce07e4f2c0852`; blob `a59334016e0236c11d68ebf1c42d5d956d9dadc4`. |
| [flow-attempts-batch-11.md](flow-attempts-batch-11.md) | 19,821 B / 346 LF; SHA256 `b72c577e81869178d355e859979ab42842136f30edb3e726edd034ad6caf8d62`; blob `7edadd10063cc8d135570b8d3a93920487ae6188`. |
| [Root's complete PF review](review-physical-flow-batch-11.md) | 12,334 B / 225 LF; SHA256 `91fc90ab9603f7d79d7f7338f3993acd42528b9474f746ffc574e7133e33a46f`; blob `c607727c88ebf39e19d47e59de7c7dda005119ca`. |

The reviewer had completely read and authored the first two objects before
their freeze. The complete 225-LF root review was freshly read for this MP
audit. Its accepted infinite reference, finite linear potentials and
convex-conjugate conventions are the PF antecedent; no new proof vote is
assigned to them here. The complete original rules, ENTRY.md and both input
files were read earlier in this branch. AGENTS2.md was not read.

## 2. Primary bubble statement and actual source scope

[Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
dated 10 January 2025, was opened directly. Relevant complete reading covers
rendered lines 40–108, 110–141 and 215–254: the model/free-state convention,
Theorem 1.2's statement, Theorem 1.3's displayed derivation, and Theorem 1.8's proof plus
Remark 1.9. The d=3 unit nearest-neighbor Ising specialization and critical
sharpness parameter match MP. The full reflected-current antecedent proof
and the φ⁴ extension were not newly read or re-proved.

For a(n)=G(n e₁), Cauchy–Schwarz and the stated MMS shell comparison give

\[
 \chi_{4n}+n\sum_{k=0}^{4n}(k+2)a(k)
 \le Cn^{3/2}\sqrt{B_{4n}}.
\]

Theorem 1.3 therefore gives a(n)≥c n⁻³/² B_{4n}⁻¹/². If the bubble
were finite, summing n²a(n)² would diverge harmonically, contrary to the
same shell comparison. The quantitative statement is B_{16n}²≥c log n.
Thus MP2 supplies only B_R≥c√log R. No exponent assumption, peer Hardy
improvement or positive scale-independent fourth-defect bound is imported.

## 3. Finite ghost representation and its positive association

All fields in MP3 are dimensionless in the density e^{S_h}; consequently
the correct ghost parameter is p_x=1−exp(−2h_x), without another factor
of β_c. The ordinary edge parameter is 1−exp(−2β_c). Both conventions
match the stated finite Ising Hamiltonian and the PF one-site law.

On the enlarged finite graph, fixing the ghost spin to +1 gives weight
2 to each other connected component and weight 1 to the ghost component.
There is exactly one component containing the ghost, including when it is
isolated. Hence the cluster weight is 2^{k(ω)−1}, a constant factor 1/2
times the usual q=2 cluster weight on that enlarged graph. In particular,
fixing this one spin introduces no exceptional failure of the cluster
lattice condition. The number of components satisfies
k(ω∪η)+k(ω∩η)≥k(ω)+k(η); the product edge factors cancel in this
comparison. The finite FKG inequality therefore applies. Ghost edges
with h_x=0 are simply fixed closed and cause no difficulty.

Conditional coloring gives E_hσ_x=P(C_x). If x,y belong to the same
non-ghost cluster, their conditional product is one. If both belong to
the ghost cluster, it is also one. Every other case has conditional
product zero. These cases are disjoint and exhaustive, proving MP4.
Subtracting the product of the two means gives

\[
 \operatorname{Cov}_{\mu_{\Lambda,h}}(\sigma_x,\sigma_y)
 =\phi_h(x\leftrightarrow y,C_x^c)
   +\operatorname{Cov}_{\phi_h}(1_{C_x},1_{C_y}).
\]

Both C_x and C_y are increasing edge events, so the second term is
nonnegative. This is the reason one can retain the unmagnetized cluster
connection term. A mere bounded-density comparison of the signed
two-copy covariance integrand would not supply this lower bound.

## 4. Closing all ghost edges and passing to the actual tilt

For an edge with parameter p, conditioning on every other edge gives
opening probability p when its endpoints are already connected, and
p/(2−p) when they are not. The latter follows because opening merges
two components and removes a factor 2. Either value is at most p.
Conditioning on only a specified subset of other edges preserves that
upper bound by averaging. Successively requiring all finitely many ghost
edges to be closed therefore gives

\[
 \phi_h(E)\ge\prod_{x\in\Lambda}(1-p_x)
             =\exp\big(-2\sum_{x\in\Lambda}h_x\big).
\]

Conditioning on E leaves an isolated ghost. The remaining cluster factor
is exactly 2 to every ordinary cluster; the closed ghost-edge factors
are constants. Thus the conditional ordinary edge law is exactly the
zero-field **free** FK law in the same finite box. Moreover
{x↔y,E} lies inside {x↔y,C_x^c}. Multiplying the conditional connection
probability by the lower bound for φ_h(E) proves MP6, including its
coefficient exp(−2Σh_x).

For the infinite-volume passage, let h_Λ be the restriction of the fixed
summable field, and test with any fixed local bounded F_0. Fix a finite
source set K contained in Λ. Uniformly over configurations,

\[
 |e^{S_{h_\Lambda}}-e^{S_{h_K}}|
 \le e^{\|h\|_1}\,\|h1_{K^c}\|_1.
\]

This bounds the numerator and denominator truncation errors independently
of Λ. For fixed K the integrands are cylinder functions, so their free-box
expectations converge to those under the prescribed μ₀. The normalizing
denominators are bounded away from zero by exp(−||h||₁). Sending first
Λ and then K to the whole lattice proves convergence of each tilted local
expectation to E₀[F_0 e^{S_h}]/E₀e^{S_h}.

Apply this to σ_x, σ_y and σ_xσ_y. The free zero-field two-point function
also converges, and Σ_Λh tends to ||h||₁. MP3 follows. This argument does
not define an infinite ghost event with an unverified conditional law;
the whole FK calculation is finite, and the passage is to the actual
bounded-density tilt already prescribed in PF. The nonnegative field
assumption is used essentially in the representation and is retained.

## 5. Differentiating one fixed positive amplitude

For h_s=θ_sf, the map s↦h_s is C² in ℓ¹, exactly as required by PF.
The bounded random variable S_f permits differentiation of the true
tilt. Absolute convergence of the covariance sum then gives

\[
 \dot M_x(s)=\dot\theta_s\sum_z f_z
               \operatorname{Cov}_{\mu_{h_s}}(\sigma_x,\sigma_z).
\]

Because f is nonnegative and not identically zero, some fixed y has
f_y>0. MP3 makes every term in this sum nonnegative before the common
factor θ̇ is applied. Thus even when θ̇ is negative, taking its absolute
value introduces no cancellation and gives exactly MP9. The bound
|Ṁ_x|≤2F sup|θ̇| is valid uniformly in x and s; a sharper constant is
unnecessary. On the finite protocol interval θ is bounded and the
comparison factor exp(−2θ_sF) has a strictly positive minimum.

The tilted one-site conditional variance satisfies \(0<\bar v_x\le1\). Its
positivity is legitimate for every coordinate, since the finite local
field is bounded by 6β_c+sup_s||h_s||∞. No critical mixing theorem or
uniform susceptibility comparison under the new field is needed here.

## 6. Finite-coordinate entropy tests and the divergent limit

The precise PF convention is the rate-one resampling attempt clock, with
actual flip rate (1−σ_x m_x)/2. Its linear-potential penalty is
\(\bar v_x\sinh^2u_x\). The conjugate cost used by MP is

\[
 \mathfrak c_v(d)
 =\tfrac12\{d\operatorname{arsinh}(d/v)-\sqrt{v^2+d^2}+v\}.
\]

The already reviewed PF15 gives
\(\mathfrak c_v(d)\ge d^2/[4(v+|d|)]\). This also follows directly by
integrating its second derivative 1/(2√(v²+d²)) from zero. With v≤1
and |d|≤D₀, it is at least d²/[4(1+D₀)]. No small-velocity assumption
and no bound on controlled jump-rate ratios is introduced.

For each finite cube y+Λ_R, PF's optimizing coefficients
\(u_x(s)=\tfrac12\operatorname{arsinh}(\dot M_x(s)/\bar v_x(s))\) form an admissible C¹ potential
with one fixed finite support. Thus its entropy inequality already gives
the first MP10 bound at that finite R. This formulation avoids any
assumption that the full spatial squared-velocity sum is finite before
it is tested. Inserting MP9 and the uniform time lower factor gives

\[
 H(\mathbf P\mid\mathbf Q^h)
 \ge\frac{f_y^2e^{-4F\max\theta}}{4(1+D_0)}
       B_R\int_0^T|\dot\theta_s|^2\,ds.
\]

All factors outside B_R are strictly positive for the fixed protocol.
Indeed a nonconstant C² function has a nonzero continuous derivative
somewhere, hence a strictly positive squared-derivative integral. The
same reasoning applies when θ_T=θ_0. Taking R to infinity now proves
MP8 from the primary bubble divergence, or directly from the stated
√log R finite-witness lower bound.

The same law P appears on the left for every R. PF entropy duality
applies to arbitrary laws on the shared coordinatewise càdlàg path
space with the entire prescribed marginal path; it needs neither a
Markov realization nor a controlled-rate density. If P is not absolutely
continuous relative to the reference, the entropy is already infinite;
if it is, the finite tests still force the same conclusion. No assertion
that P must be singular is made. No such law or finite-entropy realization
is constructed by this lower-bound argument.

## 7. Static equivalence, limits and the signed-source boundary

For every summable h, both S_h and the logarithm of its normalizer lie
between −||h||₁ and ||h||₁. This proves the two density bounds in MP11,
mutual absolute continuity of each one-time marginal with μ₀, and finite
static entropy. Along a fixed source line, p″(θ)=Var_θ(S_f)≤F² because
S_f lies in [−F,F]. The two directed endpoint entropies are the two
Bregman remainders of p; their integral weights each have total mass
(θ_T−θ_0)²/2. This proves both MP12 bounds for either endpoint order.

The microscopic path statement is therefore consistent with equivalent
one-time laws and even identical initial and final laws. Infinite relative
entropy also allows absolute continuity with a nonintegrable logarithmic
density ratio; mutual singularity does not follow from MP8 alone.

The order of limits is indispensable. For each fixed f and θ, the
coefficient in MP10 is positive and R can grow arbitrarily. For the
Gaussian f=g_{L,c}/A_c(L), each fixed L>0 and real center gives a
nonzero positive ℓ¹ source, so this theorem applies. But F=B_L grows
with L and the exponential factor can become very small. Replacing the
independent witness radius by R≈L does not produce a uniform physical
scale lower bound. The separate PF susceptibility bound retains its
different finite-scale use. Finite-support positive sources are equally
covered, because the critical response is summed over all x.

For a variance-normalized width path, its coefficient derivative has
positive and negative parts. Although a particular magnetic field on
that path may be nonnegative, the sum representing Ṁ_x then permits
cancellation. The one-site f_yG(x−y) lower bound in MP9 cannot be retained
by this argument. MP does not claim a signed-width infinite-cost theorem,
a dynamic exponent, a conclusion for a different reference clock, or a
conclusion for a coarser macroscopic observation.

## 8. Attribution, verification and final boundary

The primary critical bubble statement, the existing PF variational bound,
and root's new finite ghost/path composition have been kept separate.
geometry11's pointer to the primary theorem and stronger peer metadata
is source navigation, not another independent proof of MP. The stronger
3.3.3 Hardy manuscript and its review were not read or adopted for this
audit. No unread peer claim is necessary for the accepted conclusion.
The original PF record correctly said that its own frozen derivation had
not adopted critical bubble divergence; that historical statement remains
unchanged after this separately attributed composition.

**New mathematical programs: zero. Old checker reruns: zero.** The audit
used analytic reconstruction, direct reading of the versioned primary
source and byte/LF/SHA256/Git-blob metadata inspection with uv run python.
Only this new review was written for the MP audit. The MP main, PF main,
PF author record, all other units and repository rules were left unchanged.

The accepted theorem excludes finite whole-path entropy for this exact
nonconstant nonnegative magnetic amplitude protocol against the specified
local reference dynamics. It neither proves nor disproves a fixed pure
power, full-sequence strong S′ law, all Schwartz mixed moments,
non-Gaussianity, scalar OS and clustering, smooth separated kernels or
finite-image Möbius covariance of the original critical scaling limit.
The complete original problem remains open.
