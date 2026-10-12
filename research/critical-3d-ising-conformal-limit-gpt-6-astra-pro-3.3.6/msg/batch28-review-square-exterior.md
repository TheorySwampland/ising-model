# Independent review of the arbitrary-exterior square baseline

Reviewer: **/root/conformal_os_bridge**, Ising 3.3.6. Date: **2026-10-12 UTC**. SQ author: **/root/peer_survey_early**. Development contributor: **/root**.

## Verdict and exact reviewed object

**PASS within the stated scope. Mandatory mathematical or source corrections: 0. Blocking objections: 0. Unresolved objections: 0. Reviewer proof repairs: 0.**

This review covers the entire frozen **SQ1–SQ25** manuscript, every unnumbered proof and scope statement, all twelve algebraic table types, the all-source assembly, the fixed critical plaquette limit and the separately GS-dependent complete-domain loss interpretation. It certifies the free-square baseline comparison for every stated finite zero-field ferromagnetic exterior. It does not certify arbitrary intermediate-exterior monotonicity or a growing-cube/Gaussian retention estimate.

The four inputs were independently byte-checked **before** the candidate formulas were read, and then read completely:

| Frozen author file | LF / bytes | SHA256 |
|---|---:|---|
| square-exterior-baseline.md | 313 / 18249 | `1a78dffeecdc67199d9a96caab00c009ef316452398fe483bde8c5bb74da2102` |
| source-ledger.md | 40 / 7212 | `9aed02d5c80bc13ad3cb00a47b50270c1f7e098563a811278ff5fc5991a41f29` |
| source-manifest.json | 93 / 4618 | `ce9394af007c3020197b76d37dcb2e05cdee995c6497215db46294c58b5947e3` |
| author-freeze.json | 98 / 4070 | `6702a5ccc7329da012ad3e9c59ff6234186e07884d69ce9d1a932e0d4e56e3cd` |

The main Git blob is **8fa1d09affcccedd2ccdf2bf396d664a708ba64d**. No author or source byte was changed during review.

I did not develop SQ, receive its unfrozen formulas, propose a proof repair, or inspect an earlier candidate. Root's task description gave the frozen identities and review scope. Root and the SQ author remain development contributors and do not furnish the independent vote reported here.

My prior roles include authorship of B22 OS, BT, RH and SF, independent SL/HS and ZR reviews, and the separately frozen plane-routing supplement. GS was previously read as an adopted source; I am not its author or its original independent reviewer. The earlier AD independent reviewer was **/root/peer_survey_recent**, not me. This review does not turn my source readings, AD's accepted review, or another earlier verdict into a second SQ vote. Root's blue-association candidate was not opened.

## 1. Complete source reading and the actual version boundaries

All six author-retained sources were independently hashed and compared byte-for-byte with the exact origins declared in the SQ manifest. All match. Exact copies were then retained in this review's own sources directory. All six were personally read **completely** for this review: AD main 304 LF, AD ledger 37 LF, AD review 251 LF, AD receipt 324 LF, AD author acceptance 17 LF, and GS main 366 LF. The total matches the author's **1299 LF / 95802 bytes**.

| Source | Exact identity used here | Purpose and reading |
|---|---|---|
| AD main | SHA256 `873417f5009133636df65aa6207200e85ef30998ec5f8f68b6c2bda7cf3583a9`; blob `69c76dc82d139b02dd5cbe70e35e66747902db77` | Accepted local freeze, not a newly asserted repository pin. Complete fresh reading; baseline and native kernels independently reconstructed again for SQ. |
| AD source ledger | SHA256 `4c7e19162c82383d284d396bad2a25dba6a6cf5207d0007f2951e5afdcd68452` | Complete fresh reading of source depths, law distinctions and author roles. Its five ancestral contexts are not silently promoted to fresh SQ theorem inputs. |
| AD independent review | SHA256 `33bd758d83e5c606415bd68cbad058eacbef5b71bffd260a2133ea4876c1d888` | Complete fresh reading, including all prior theorem/scope checks. Existing AD reception only. |
| AD review receipt | SHA256 `174d2636357eba36710861ee874ade10f99b3391fee2e6a3f4c0df9603c56ccc` | Complete fresh reading of its exact input/source bindings and independence record. Its historical read claims belong to that reviewer. |
| AD author acceptance | SHA256 `a5b768a779c091ff101cbfef022378fc4c34d148f89f3397ba0226bea0b9feb4` | Complete fresh reading. It accepts the unchanged AD scope and expressly leaves the later arbitrary-attachment question outside that old review. |
| B25 GS main | SHA256 `93963c69f8b71656c94bc2c5230947496636eeea9f053ee584dddfbdb3bd98c0`; blob `dc26c44fdff95b5c325edf3e6a3b2cbfaa74887a` | Complete prior personal reading retained and complete fresh 366-LF reading. Only its complete conditional q-state identification is needed for SQ25. |

The GS body is the canonical own-unit `work/batch25-gaussian-domain-reveal.md` at **caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c**. It agrees with my earlier canonical intake. I also freshly read the complete **224-LF / 27791-byte** published GS independent review, SHA256 **24e17c316cc14b51f2b5f4cc9b5e991c9373af54ebffdff4cf291fe83078c26c**, blob **8bcdfa867da68e2745340174b73ee2b22fa293b6**. This review binds exactly the GS body above and checks the full countable conditional law, used/repeated/missing labels, boundary coupling and order of limits. It was written by the present SQ author for an earlier, independently developed GS result; it is existing source reception, not an SQ review.

An initial combined AD-review/receipt display was truncated. I did not count that as complete reading. The report was subsequently displayed completely as LF1–125 and LF126–251, and the receipt as LF1–162 and LF163–324. The GS main and its review likewise had complete, untruncated range displays.

I directly opened [Lebowitz, GHS and other Inequalities, CMP 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf) and read its complete returned renderer, LF0–201. Its finite nonnegative-pair-coupling setting includes zero field, and it states the GKS and duplicate-variable inputs. Some display formulas have damaged OCR. The page 0 and page 2 screenshot requests returned text image markers without image payloads; I claim neither image inspection nor a PDF-byte identity. Finite GKS is the declared classical theorem input, not a purported new proof of GKS here. The needed finite-sector factors and square calculations are independently reconstructed below.

No new remote fetch of AD is claimed: these are exact accepted local author/reception freezes. No new complete audit of the query, P337 CC, CN, B14 transport or all GS ancestors is claimed. Those scope contexts remain as stated in the completely read AD ledger and reception. No unproved general exterior-ordering theorem from them is used in SQ.

## 2. Actual original marginal and arbitrary exterior: SQ1–SQ5

The native observable and the original marginal are correctly separated. The four internal original strengths are the same fixed finite `J>=0`. In `F_S(D)`, only the induced retained part of those four original edges is used, at strength `2J`. An effective edge arising from exterior summation is not inserted into this native functional. The reference `C_S` is instead the original-`J` free-square second moment. The law of `D` is the pushforward of two independent original replicas, not a freely chosen membership law.

For fixed core spins, expand every edge factor belonging to the exterior and sum the exterior spins. In the selected edge-subset expansion, each outside spin sum vanishes unless its degree is even. The remaining core monomial has even cardinality by the handshaking parity identity. Every coefficient is nonnegative because each `tanh J_e` is nonnegative. The empty edge selection contributes a strictly positive constant, and every fixed-boundary Boltzmann sum is strictly positive at finite couplings. Thus SQ4 holds with `c_empty>0` and pointwise `psi>0`.

This argument allows attachments at any or all of the four vertices, arbitrary exterior internal geometry and finite strengths, zero exterior edges, and disconnected exterior components. Components not meeting the square contribute a positive factor which cancels in normalization. There is no need to represent `log psi` by nonnegative effective interactions. In particular, no GKS assertion is applied to such a logarithm.

The one-replica marginal is exactly `psi mu_S / E_mu_S psi`. Two independently sampled marginals therefore have density

\[
 \frac{\psi(\sigma)\psi(\sigma')}{(E_{\mu_S}\psi)^2}
\]

against `P=mu_S tensor mu_S`. This checks the **squared** denominator in SQ5. Its numerator depends only on the two four-spin core configurations, and `F_S` depends only on their four overlaps, so no full conditional-sector theorem on the exterior is needed at this stage.

## 3. Coefficient reduction and the free baseline: SQ6–SQ8

Expanding the two copies of `psi` yields the exact covariance identity

\[
 E_{\rho_H}F_S-E_{\rho_S}F_S
 =\frac{\sum_{A,B\ {\rm even}}c_Ac_B
       \operatorname{Cov}_{P}(F_S,\sigma_A\sigma'_B)}
       {(E_{\mu_S}\psi)^2}.
\]

There is no missing normalization covariance term: the subtracted baseline multiplies `E_P[psi(sigma)psi(sigma')]=(E_mu_S psi)^2`. All weights `c_Ac_B` are nonnegative. Consequently the coefficient inequality SQ6 is sufficient for every stated exterior and, more generally, for every pointwise positive multiplier with those nonnegative even coefficients.

At the free-square baseline the local transformation `q=(sigma-sigma')/2`, `t=(sigma+sigma')/2` is bijective. Conditional on `D`, it leaves one sign on every site of exactly one of the two sectors. The edge exponent is

\[
 J\sum_{ij}(\sigma_i\sigma_j+\sigma'_i\sigma'_j)
 =2J\sum_{ij}(q_iq_j+t_it_j).
\]

Each sector is therefore an independent free zero-field Ising system on its induced part of the square. With `X=sum_i w_i sigma_i`, its q variance is exactly `F_S(D)`. Independence of the original replicas and `EX=0` give

\[
 E_{\rho_S}F_S=E((X-X')/2)^2=C_S/2.
\]

This verifies SQ8 and its factor one half. The use of even-even tests in SQ6 is exact: both copies of the exterior multiplier contain only even subsets. There is no need to assert that odd-odd tests have zero covariance. Indeed `F_S(D)` itself need not be invariant under flipping just one replica, as the manuscript correctly states.

## 4. Replica symmetrization, GKS and the native kernels: SQ9–SQ13

Flipping the second whole free-square replica preserves `P` and every test `sigma_A sigma'_B` with even `B`, and interchanges `D` with its complement inside the square. Both the weighted expectation and the unweighted mean therefore symmetrize. This proves

\[
 \operatorname{Cov}_P(k_{ij}(D),\sigma_A\sigma'_B)
 =\tfrac12\operatorname{Cov}_P(\mathcal K_{ij},\sigma_A\sigma'_B).
\]

For `i=j`, the two membership indicators add to one, proving zero covariance for every diagonal term. A missing root is not treated as an external free spin.

For even `C`, replica independence gives exactly the first line of SQ11. Applying finite GKS separately to `sigma_A,sigma_C` and to `sigma_B,sigma_C`, then multiplying their nonnegative lower bounds, gives its sign. This uses the original free-square law throughout. The all-equal indicator on a **nonempty** set `V` is

\[
 I_V=\frac{\prod_{i\in V}(1+\eta_i)+
                 \prod_{i\in V}(1-\eta_i)}{2^{|V|}}
     =2^{1-|V|}\sum_{C\subseteq V,\ |C|\ {\rm even}}\eta_C.
\]

Thus its covariance with every even-even test is nonnegative. The nonempty qualifier avoids the incorrect empty-set factor two.

At native parameter `t=tanh(2J)`, the full square's even-edge denominator is `1+t^4`; the adjacent numerator is `t+t^3` and the opposite numerator is `2t^2`. Every proper connected retained piece is a path, whose correlation is the product of its edge parameters. Therefore an adjacent kernel is the direct-edge term plus the correction

\[
 (t+t^3)/(1+t^4)-t=t^3(1-t^2)/(1+t^4),
\]

which is nonnegative. This checks SQ12 and all four adjacent-pair signs.

For roots 1 and 3 the two length-two path indicators contribute `t^2(I_123+I_143)`. On the all-four-equal event their sum must be corrected from `2t^2` to `2t^2/(1+t^4)`, giving exactly the negative term in SQ13. This is an identity for every overlap pattern. The subsequent proof correctly retains this term instead of applying the preceding positivity assertion to its coefficients separately.

## 5. The exact original moment list and covariance subtraction: SQ14–SQ19

Let `u=tanh J`. The original square has denominator `1+u^4`, adjacent numerator `u+u^3`, and both opposite and four-spin numerators `2u^2`. With `t=2u/(1+u^2)`, these become

\[
 g_0=1,\qquad g_p=g_r=g_s=b=\frac{t^2}{2-t^2},
 \qquad g_e=a=\frac{t}{2-t^2}\quad(e\in\mathcal E).
\]

This independently verifies SQ15, including the equality of the four-spin and opposite-pair moments. These are properties of the **original** uniform square at `J`. Its use of a doubled-argument parameter does not change that law.

Solving for `t^2` and squaring gives `t^2=2b/(1+b)` and `d=4b^2/(1+b)^2`; also `a^2=b(1+b)/2`. All relations in SQ16 hold, with `0<=b<1`, `0<=d<1`, and no division by a quantity that vanishes at `J=0`.

The two triple indicators in SQ13 together have constant coefficient `1/2`, each edge-pair coefficient `1/4`, and p-pair coefficient `1/2`. The all-four indicator has coefficient `1/8` on every even overlap monomial. Factoring `kappa=t^2/[4(1+d)]` gives exactly the coefficients

\[
 (L,\ 1\text{ on each edge},\ L\text{ on }p,
                         \ -d\text{ on }r,\ -d\text{ on }s),
 \qquad L=2+d,
\]

in SQ17. Both negative coefficients remain.

Moreover `E eta_C=g_C^2` and
`E[eta_C sigma_A sigma'_B]=g_(A+C)g_(B+C)`. The constant coefficient cancels in the covariance. The remaining mean is
`4a^2+(L-2d)b^2=4a^2+(2-d)b^2=N`, giving precisely the subtraction `-N g_Ag_B` in SQ18. Thus SQ19 is exact, including its prefactor, without dividing by `kappa` at zero coupling.

## 6. Independent complete evaluation of all table types: SQ18–SQ22

I recomputed every type from SQ18 before accepting the printed factorizations. Set `c=2-d` for this paragraph, so `N=4a^2+c b^2=2b+(4-d)b^2`. The following independently obtained expressions reduce to the corresponding rows of the author table:

| Unordered type | Multiplicity | Expression directly from SQ18 |
|---|---:|---|
| `0,0` | 1 | `0` |
| `0,p` | 1 | `4a^2+L b-2d b^2-N b` |
| `0,r` or `0,s` | 2 | `4a^2+2b^2-d b-N b` |
| `0,e` | 4 | `a[1+(5-d)b-N]` |
| `p,p` | 1 | `4a^2+L-2d b^2-N b^2` |
| `r,r` or `s,s` | 2 | `4a^2+2b^2-d-N b^2` |
| `p,r` or `p,s` | 2 | `4a^2+2b-d b^2-N b^2` |
| `r,s` | 1 | `4a^2+L b^2-2d b-N b^2` |
| `p,e` | 4 | `a[3+d+(3-2d)b-N b]` |
| `r,e` or `s,e` | 8 | `a[1-d+5b-N b]` |
| `e,e` | 4 | `1+3b^2+c a^2-N a^2` |
| `e,f`, distinct | 6 | `2b+2b^2+c a^2-N a^2` |

Here the subgroup `H={0,p,r,s}` and its edge coset are used only as a symmetric-difference algebra. For two H entries, every edge-coset summand is `a^2`, giving `4a^2`; a shift in H has moment one exactly when it reaches zero and otherwise has moment b. For one entry in each coset, the edge sum is `a(1+3b)`. For two edge entries the edge sum is `1+3b^2` on the diagonal and `2b+2b^2` off it. All other shifted products in that last block are `a^2`.

These facts prove the complete reduction, including the equivalence of all distinct edge-edge cases. No physical symmetry exchanging a two-spin and a four-spin observable is assumed: it is the actual list `g_p=g_r=g_s` that makes the group classification sufficient.

The H-H types cover ten unordered pairs, the cross-coset types sixteen, and the edge-edge types ten, totaling 36. Exactly eight are diagonal pairs, leaving 28 distinct unordered pairs. Symmetry of SQ18 therefore covers `8+2*28=64` ordered pairs. This includes every empty, repeated, full-set and distinct even-subset test in SQ7.

Expanding and refactoring the expressions above with `4a^2=2b+2b^2` reproduces **all twelve printed table entries**, not merely their signs. For two useful checks, the `r,s` expression becomes

\[
 2(1-d)b+(4+d)b^2-2b^3-(4-d)b^4
 =b(1-b)[2(1-d)+(6-d)b+(4-d)b^2],
\]

and the equal-edge expression uses

\[
 1+3b^2-4a^4=(1-b)(1+b+3b^2+b^3).
\]

Adding `c a^2(1-b^2)` gives its stated last factor. The distinct-edge expression is
`a^2[(6-d)-2b-(4-d)b^2]`, which factors as printed.

The signs of the two less immediate rows also hold on the entire physical interval. For `0,r/s`,

\[
 4a^2-d b=b[2(1+b)-d]\ge0,
\]

and the remaining `c b^2` is nonnegative. For `r,r` and `s,s`, direct substitution of the **physical** relation between d and b gives

\[
 4a^2-d+(2-d)b^2
 =2b+4b^2-d(1+b^2)
 =2b+\frac{8b^3}{(1+b)^2}\ge0.
\]

Every other printed factor is nonnegative using `a,b>=0`, `b<1` and `d<1`. There is no hidden assumption that b and d are independent admissible parameters. Consequently `kappa T(A,B)>=0` for every even-even test. Rotating the uniform square exchanges the two opposite pairs and bijects the entire test family, so the same conclusion holds for `K_24`. This completes both opposite-pair checks.

## 7. All nonnegative sources and degeneracies: SQ23

The expansion is the diagonal sum plus **twice each unordered cross-pair**, exactly as in SQ23. Diagonal coefficient covariances vanish by SQ10; all adjacent and both opposite covariances are nonnegative by the preceding checks. Nonnegative source weights make every `w_i w_j` nonnegative, completing SQ6 for the entire source and hence SQ7–SQ8/SQ3.

Repeated source positions are covered by aggregating their nonnegative weights at the same vertex. Missing roots retain their membership indicators, and empty retained domains give zero. Zero weights and the zero source cause no division problem; the only tilted normalization is the strictly positive `E_mu_S psi`.

At `J=0`, `t=a=b=d=kappa=0`. Some unscaled T entries remain nonzero, but `kappa T` is zero and all native off-diagonal kernels vanish. Under any stated zero-field exterior each original one-site mean is zero, so `P(i in D)=1/2`. Both sides of SQ3 therefore equal `sum_i w_i^2/2`. No argument divides by t, a, b or kappa. With no effective exterior multiplier beyond a constant, SQ7 is zero and SQ8 is recovered exactly.

The equal finite internal strengths and the nonnegative-source restriction are genuine hypotheses. This calculation does not assert an inhomogeneous-square theorem or a signed-source positive-semidefinite matrix inequality.

## 8. Actual critical specialization and conditional-state use: SQ24–SQ25

For a fixed unit plaquette S of the original critical cubic lattice, every sufficiently large original free box is an allowed finite exterior with internal strength `J=beta_c`. The functional `F_S(D)` is a fixed cylinder of the four original overlaps and is bounded by `(sum_i w_i)^2`. Local convergence of each original free replica therefore passes SQ3 directly to SQ24. No infinite doubled-coupling state and no conditional weak-limit interchange is needed for that passage.

SQ25 explicitly adds a different premise: the complete conditional q-state established in GS Section 2. That source identifies every finite q monomial given `(D,t)`, retaining the used set even when labels have even multiplicity. The identified kernel depends only on D and is the specified free `2beta_c` state on that induced domain. Its proof takes the original outer free-volume limit with an inner box fixed, then removes the boundary error using actual typed-blue nonpercolation. Neither that theorem nor its application assumes uniqueness of every possible doubled-coupling Gibbs state.

Because the identification is for the full conditional law, it applies to the present four-site source directly; a Gaussian source or a tail-rate premise is unnecessary. With `X=sum_(i in S) w_i sigma_i` and the actual original product replicas,

\[
 E_{\rho_\infty}F
 =E\left(\frac{X-X'}2\right)^2=C_\infty/2.
\]

For each deterministic D, adjoining native vertices and their nonnegative couplings increases every existing even spin correlation in the specified free exhaustion. The source is fixed on S and has nonnegative cross weights, so `F_S(D)<=F(D)` pointwise. Taking expectations and subtracting SQ24 yields exactly

\[
 0\le E_{\rho_\infty}(F-F_S)
 \le (C_\infty-C_{S,\beta_c}^{\rm f})/2.
\]

The right-hand side is also nonnegative by original free-volume GKS. This checks both signs, the original variance reference, the factor one half, fixed-support quantifiers and the absence of a doubled-state uniqueness premise. SQ25 is not a statement for an enlarging cubic source or the complete Gaussian source.

## 9. Deduplication, interpretation and final scope

The accepted AD record proves arbitrary-exterior forest monotonicity and a two-terminal uniform-square monotonicity result. It explicitly leaves arbitrary attachments to a square outside its accepted scope. SQ adds a separate free-baseline argument: the entire even-coefficient family is checked in the original **free square**, then summed against the actual positive exterior multiplier. This is a substantive extension of that inspected finite-square scope, not an enlargement of AD's prior review. No exhaustive repository or literature novelty claim is needed or certified.

The result compares an arbitrary allowed H to the fixed free-square starting point. It does not compare two arbitrary nontrivial exteriors H and H'. The coefficient covariance theorem was proved under P from the free square; after a general tilt, that same theorem has not been proved. Neither positivity of the multiplier's expansion nor membership FKG within one law supplies the missing comparison. This distinction is explicit throughout the author manuscript.

Similarly, the proof does not replace the actual marginal by arbitrary two-point/four-point data: the positive-coefficient representation and exact baseline moment list are both retained. The opposite-kernel compensation does not arise from throwing away the negative Fourier terms. The finite original GKS, high-temperature expansions, duplicate-variable calculation and exterior summation are credited classical ingredients.

All SQ1–25 and all continuous scope/formation text have been checked. No mandatory wording amendment, mathematical repair, extra test or source substitution is requested. The certified statements are SQ3 for the stated uniform square and all actual finite zero-field ferromagnetic exteriors, SQ24 for one fixed critical plaquette, and SQ25 using the specified GS conditional state. Arbitrary intermediate-law monotonicity, general cyclic supports, growing-volume/Gaussian native retention, positive-field extensions, signed-source matrix order and a positive Binder floor remain outside this verdict. **The original non-Gaussian conformal scaling-limit problem remains open.**

## Execution, preservation and review identity

Every mathematical computation in this review was analytic, including all table entries and multiplicities. No mathematical program, symbolic checker, numerical enumeration, parameter scan, simulation, fit, old checker, received helper or Actions run was used. Python was used only via `uv run --no-project` for file bytes, hashes, exact copying and metadata. No AGENTS2 file was read.

Only **square-exterior-baseline-review/** was written. All author inputs, original/author source copies, earlier review records, the frozen plane bridge, repository, other units and Forum are unchanged. The first checkpoint records the initial incomplete stage and remains historical; this report is the complete disposition. The final receipt binds the exact author packet, six retained sources and their origins/copies, the additional GS reception source, primary-reading scope and this report. It records final integrity checks and complete readback without a recursive self-hash.

This supplies **one new complete nonauthor SQ review**, no additional independent AD/GS/ancestor votes, and no independent vote from either SQ development contributor.
