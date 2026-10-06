# Independent adoption audit: finite cubes and complete Taylor local density

Research date: 2026-10-06. Ising 3.3.2, batch 14, source branch. The peer documents below were read at the fixed repository commit `9996b6f663059cc14f1e9d1d6adf0dee2839449c`. Every peer unit remains read only and has equal research status. This audit checks the mathematical hypotheses and proofs; it does not adopt a conclusion because of its author or unit. No canonical file or remote repository path was changed by this branch.

## 1. Decision and adopted scope

The finite site-plane cap reflection, critical finite-cube correlation lower bound, exterior polynomial bridge, finite-defect odd response lower bound, and fixed-odd-source local density theorem pass independent reconstruction in their stated zero-field nearest-neighbor ferromagnetic setting. The new own manuscript `full-taylor-polynomial-density.md` uses these results, but does **not** sum an unspecified family of fixed-source constants. Its complete Taylor partial-pairing calculation is separately proved and keeps the original full source normalizer.

The fixed-source peer conclusion is

\[
\|dq_{u,P;R}/d\pi_{u,R}\|_\infty\le C_kR^{20k+17},
\qquad |P|=k\text{ odd},
\]

with the source-distance assumptions in the peer theorem. Here `k` is fixed; no uniform bound on `C_k` is silently included. The current restriction is the entire collection of integer counts on the finite internal edge set. The result is not a density theorem for whole infinite currents or for full source geometry.

The finite free boundary-flux differential equation also passes the algebraic checks below. Its remainder has an entrywise sign, and its actual weighted operator scale remains between order `R` and order `R²`. It supplies no small centered response or scale-integrable first moment. It is audited here as an alternative research route, not used to prove the new density theorem.

The original fixed pure-power, full-sequence, non-Gaussian conformal-limit problem remains open.

## 2. Exact peer source record

All seven files were fetched through the repository connector at the pinned commit, saved under `batch14-source-*`, and read in their entirety, including every proof and qualification. The API Git blob was independently reproduced from the raw local bytes. A serializer initially appended one extra terminal newline; it was removed only after verifying that removal of exactly that byte reproduced the API blob. No source content was otherwise changed. The complete byte-level record is `batch14-source-remote-copy.json`.

| Peer work file | Bytes | Git blob |
|---|---:|---|
| finite-cube-reflection-polynomial-density.md | 27506 | 08c2cbf173a99bbccb694732d1fc05f3263b3185 |
| review-finite-cube-reflection-polynomial-density.md | 26697 | f07dec79f9218e337363986d0840648258cda2a6 |
| radius-cost-local-source-density.md | 19886 | f8353024ce6de28b683d16422696dc0a975d862f |
| free-boundary-flux-differential-operator.md | 15918 | 5468eba6e3e891968c39c3e03ba18eac1efd4ca0 |
| source-normalized-return-flux.md | 19440 | 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7 |
| local-odd-cluster-source-channel.md | 31843 | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 |
| boundary-parity-source-martingale.md | 25050 | 9e490b0739ab81c9761d60d259597fdbc3e36411 |

Each repository path is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/` followed by the displayed filename. The SHA-256 values, complete URLs, read scopes, and own-source fingerprints are in `batch14-source-input.json`; that metadata is not a substitute for the proof checks recorded here.

## 3. The cap reflection really has the required finite-graph hypotheses

Use reflection in a lattice site plane. The strict right cap is mapped into the available left graph, reflected paired edges have equal couplings, and there is no direct edge between the two strict sides. Unmatched left edges and their currents are retained as fixed extra data. These conditions hold for the nested finite cubes used by the peer proof. The argument does not assert reflection positivity for an arbitrary asymmetric finite domain or for a bond plane.

The relevant two-point comparison has exactly one strict-right source `x`; the other source `a` lies on the plane or in the available left part. Fix every folded paired-edge total `N_e` and every extra-left current. Label the `N_e` strands. Summing which labels belong to each color reproduces the binomial factor because

\[
\frac{J_e^{n_e}}{n_e!}\frac{J_e^{N_e-n_e}}{(N_e-n_e)!}
=\frac{J_e^{N_e}}{N_e!}\binom{N_e}{n_e}.
\]

Thus every allowed color assignment in this fiber has the same common weight after labels are introduced. In the right-color graph the component containing the unique strict-right source must hit the fixed plane. Choose, deterministically from the folded total, a path from `x` to its first plane hit, and use a deterministic labeled strand on each traversed edge. Switching the chosen strand colors toggles the source pair `{x,θx}` and changes no plane parity. The folded totals, extra currents, selected path, and labels remain unchanged, so the map is an involution and preserves the weight exactly. If `a=θx`, the target source set is empty; if `a` lies on the selected path, the internal two-edge toggles still cancel. These endpoint cases do not introduce an exception or a factor. If the starting partition is zero, the raw partition inequality is immediate without division.

Repeated admissible site-plane folds move all but one coordinates toward zero, with odd coordinates stopped at one. A bounded two-edge GKS correction costs `t²`, where `t=tanh βc`. The resulting finite-cube boundary comparison is

\[
\max_{x\in\partial\Lambda_r}G^{\Lambda_r}(0,x)
\le t^{-2}G^{\Lambda_r}(0,re_1).
\]

The involution uses only the stated fiber and domain containment. The primary ADCTW appendix uses a symmetric domain; the peer proof supplies the missing finite-cap argument explicitly rather than dropping that primary hypothesis.

## 4. Native Simon–Lieb, critical flux, and the cube lower bound

The source-normalized return-flux document was independently read through its stopped-backbone construction and both switches. Its finite-current trail is edge-simple, and may revisit a vertex. A stopped trail has raw weight

\[
P_\delta\,Z_\varnothing(H)/Z_\varnothing(\Gamma).
\]

Deleting unused edges increases the appropriate trail weight by GKS; in the tested-even derivative case the remaining sign is `t−G≤0`. The first-exit calculation sums prefixes ending at the exterior endpoint of the exiting edge. Summing such prefixes is bounded by the native `t` times the inside two-point function, by attaching a single leaf. Splitting a trail at an arbitrarily revisited inside endpoint would not give the required factorization and is not used.

For multiple sources the first/last-hit switching calculation retains the original residual source set. After exposing the first current, the second current still lives on the full ambient graph. The second switch uses only their common available edges, with its outside current held fixed. The disjoint last-hit contributions sum to at most one; replacing that inequality by equality is unnecessary. Source collisions use symmetric difference throughout. This yields the native Simon–Lieb coefficient `tanh β`, without changing a source denominator or substituting a boundary source law.

Define the finite-set native flux at criticality by

\[
\phi_{\beta_c}(S)=t\sum_{\substack{x\in S,y\notin S\\x\sim y}}G^S(0,x).
\]

If this were smaller than one for a set containing the origin, iterating the native Simon–Lieb inequality across translates of that fixed set would make the full two-point tail decrease exponentially. The full-space critical lower bound `c/|x|²` rules this out, so the flux is at least one. No sharp-length convention from a source using `β` instead of `tanh β` is substituted into this statement.

There are `6(2r+1)²` outgoing edges from `Λ_r`. Combining the flux lower bound with the preceding boundary comparison gives

\[
1\le t\,6(2r+1)^2 t^{-2}G^{\Lambda_r}(0,re_1),
\qquad
G^{\Lambda_r}(0,re_1)\ge\frac{t}{6(2r+1)^2}.
\]

All statements here are finite-volume free-boundary statements. The critical full-space input is used only to establish the criterion by contradiction; a full-space lower bound is not itself inserted as a finite-cube lower bound.

## 5. Exterior domain and response normalization

The defect graph `H_W` deletes exactly the internal edges of `W=Λ_R`; it keeps every crossing edge. An inner boundary vertex can therefore first move outward by one retained edge. Thick cubes of side parameter `2R+2`, aligned along at most eight axis connections to an exterior hub, stay outside the removed internal graph and inside the stated ambient enlargement. Applying the free-cube bound along these chains, then GKS at shared endpoints, gives for two inner boundary vertices

\[
G^{H_W}(v,b)\ge\kappa_R,
\qquad
\kappa_R=\frac{t^{18}}{6^{16}(4R+5)^{32}}\ge cR^{-32}.
\]

The two initial crossing edges and all sixteen cube connections are retained in this constant. The construction is first made inside finite ambient graphs containing the entire chain; only then is the ambient graph exhausted. This avoids an unsupported claim about free correlations in a thin one-dimensional path.

Let

\[
F_W=\exp\{-\beta_c\sum_{e\in E(W)}\sigma_{e^-}\sigma_{e^+}\},
\quad a_W=\langle F_W\rangle,
\quad g_A^{H_W}=\langle F_W\sigma_A\rangle/a_W.
\]

The odd response

\[
\lambda_{H_W}(T)=\lim_{p\to\infty}
g^{H_W}_{T\cup\{p\}}/G(0,p)
\]

is constructed using the already defined bulk fixed-support odd functional applied to `F_Wσ_T`. Its numerator is a defect-state expectation, and its denominator is the original full-space two-point function. No IIC existence theorem is invoked on an inhomogeneous graph.

Reverse Simon–Lieb applies with the exterior domain as the separating set and escaping source `p` as root. If `b` is the inside endpoint and `c` the outside endpoint of a cut edge, adjoining just the leaf `b` gives

\[
tG^{\Gamma\setminus W}(c,p)\le G^{H_\Gamma}(b,p),
\quad
G^\Gamma(0,p)\le\sum_{\rm cut}G^\Gamma(0,b)G^{H_\Gamma}(b,p).
\]

This is the correct orientation and coefficient. First exhaust the ambient graph with `W,p` fixed. Dividing by `G(0,p)` and letting `p` escape then gives

\[
1\le\sum_{\rm cut}G(0,b)c_{H_W}(b),
\quad c_{H_W}(b)=\lambda_{H_W}(\{b\}).
\]

The full-space `C/|b|` upper bound makes the coefficient sum at most `CR`. Thus one boundary response is at least `c/R`; transfer through the exterior bridge gives every boundary response at least `cR^{-1}κ_R`. Pairing the remaining members of an odd boundary set by GKS yields

\[
\lambda_{H_W}(U)\ge cR^{-1}\kappa_R^{(|U|+1)/2},
\quad
\lambda_{H_W}(T)\ge g^{H_W}_{T\setminus U}\lambda_{H_W}(U).
\]

The latter inequality preserves the entire residual boundary moment. This preservation is the essential input for the new all-order Taylor sum.

The new lower-density extension retains the pointwise-before-escape version of the same argument:

\[
G^{H_W}(v,p)\ge
\frac{\kappa_R}{\sum_{\rm cut}G(0,b)}G(0,p)
\quad(v\in\partial W,\ p\notin W).
\]

Boundary-to-exterior comparisons here are made through the retained leaf edge; a bridge assertion for two boundary vertices is not silently extended to an outside endpoint.

## 6. Fixed-source density, exact kernels, and source cardinality

For a fixed odd exterior source set `P` of size `k`, partially pair only those `k` ports in the correlation `g^H_{P△T}`. A term with `j` cross pairs to the boundary has `j` odd, and contains the unexpanded `g^H_{T\setminus U}`. Its number is bounded by

\[
\binom kj(k-j-1)!!(|T|)_j.
\]

The first two-point factor at each cross pair costs at most `CR²G(0,p)` by the appropriately oriented source-normalized comparison. Shared-root GKS supplies the product of `G(0,p)` factors in the original full-space source correlation. The exterior response product inequality cancels the residual boundary moment before any cardinality estimate. Since `|T|≤24R²+2`, the largest resulting power at `j≤k` is `R^{20k+17}`. The combinatorial constants remain `C_k` with fixed `k`; there is no all-`k` theorem at this point.

The exact boundary laws before quotient are

\[
q_{u,P;R}(T)=
\frac{Z^W_{\{u\}\triangle T}a_Wg_{P\triangle T}^{H_W}}
{g_{\{u\}\triangle P}},
\quad
\pi_{u,R}(T)=Z^W_{\{u\}\triangle T}a_W\lambda_{H_W}(T).
\]

At fixed `T` both internal current laws use the same normalized kernel `μ^W_{\{u\}△T}`. Its parity recovers `T`, so these kernels have disjoint supports. The boundary quotient is therefore the exact Radon–Nikodym derivative on the full internal integer-count space; TV and chi-square on that space equal those of the boundary law. The normalizer `a_W` cancels only in this quotient. Independent vacuum color can be adjoined where the underlying law actually keeps it independent.

The local density lower bound on a near-cut event in the peer proof concerns a positive-probability event. It is not a lower bound for a norm without the event mass. The source-cardinality cost, actual root denominator, and domain remain visible in every step adopted here.

## 7. Complete Taylor application and its genuinely new content

The full own `full-taylor-local-current-limit.md` was read to fix the law: an ordered odd list has weight

\[
\frac{z^m\prod_i f_N(p_i)g_{\{u\}\triangle P}}{m!H_{N,u}(z)},
\quad H_{N,u}(z)=\langle\sigma_u\sinh(zf_N\cdot\sigma)\rangle.
\]

Every occurrence survives until its spin source is reduced modulo two. For the far event, `g=f_N1_{(u+Λ_d)^c}`, and the exact local density is

\[
\frac{\langle\sigma_T\sinh(zg\cdot\sigma)\rangle_{H_W}}
{H_{N,u}(z)\lambda_{H_W}(T)}.
\]

The numerator changes with the far restriction; the denominator does not. The far mass is its full-state analog divided by the same `H_{N,u}(z)`.

Partial pairing at fixed boundary subset `U` has `j=|U|` cross pairs and `q=(m−j)/2` internal Taylor pairs. Counting the ordered occurrences gives exactly `m!/(2^q q!)`. After multiplication by `z^m/m!`, the sum over `q` is `exp(z²v_g^H/2)`. Repeated physical labels cause no gap: if the chosen occurrence shares its site with another remaining occurrence, their pair contribution `G(p,p)=1` equals the original moment, and all other terms are positive. Otherwise the ordinary rooted current recurrence applies. This proves the complete series inequality in the manuscript, before estimating `|T|` or `m`.

With `L_N=sup G*f_N`, `v_g^H≤1`, the source and response lower bounds give

\[
K\le C e^{z^2/2}R s_R\kappa_R^{-1}
\frac{L_N}{\ell_N(u)}
\exp(zL_Ns_R\kappa_R^{-1/2}).
\]

Here `s_R=24R²+2`. The native Gaussian bounds imply `K≤C_{A,Z}R^{35}exp(CZR^{18}sqrt(χ_N/N³))` for `|u|∞≤AN`. At `R≤bN^{1/36}`, this is `C_{A,Z,b}R^{35}`. This is a complete-source theorem, with no source-order cutoff and no use of a uniform bound on the old `C_k`.

For the lower side, rooted pairing at a single escaping source gives

\[
\lambda_H(T)\le\sum_{v\in T}c_H(v)g^H_{T\setminus\{v\}}
\le\sum_{v\in T}g^H_{T\setminus\{v\}}.
\]

The bound `c_H(v)≤1` uses domain monotonicity followed by the fixed-root ratio `G(v,p)/G(u,p)→1`, with `v` fixed during that limit. Keeping the positive linear Taylor term and applying GKS separately for each `v` supplies the maximum residual moment, at least its average. The factor `1/|T|` is essential. Using the pointwise reverse-flux comparison gives the lower density `c_ZR^{-35}(Gg)(u)/ℓ_N(u)`.

The near-list mass is bounded with its original normalizer. At `d=R≤bN^{1/36}` this mass vanishes uniformly, and far conditioning or replacing the near marginal by the same mass of IIC gives two-sided density `cR^{-35}≤L≤CR^{35}`. Both entropy orientations are at most `35log R+C`. The actual unconditioned law is strictly singular relative to the IIC on this window at every finite positive `N,z`: the one-label list `(u)` has positive mass and produces even root parity, whereas the rooted IIC has odd root parity. This is why no unconditioned chi-square theorem is asserted.

The new theorem preserves the old fixed-window local-IIC limit as prior work. Its lower density, the entire-source partial-pairing sum, the explicit growing-radius likelihood cost, and the exact interfaces for chi-square and the centered boundary score are the new deductions.

## 8. Odd-source mixing and centered boundary score checks

The local odd-source channel proof was read completely. Its restricted exterior switch preserves both inner current colors and their sum. The pair-mixture comparison keeps the actual even-source spectator and an inverse multiplicity in `[1/k,1]`; neither the spectator nor its denominator is replaced by a vacuum law. For the supported fixed source set it yields

\[
\operatorname{TV}\le
C_\kappa L^2\binom{k}{2}(d-L)^{-\kappa}
+C_\kappa kR^2\binom{k-1}{2}(d-R)^{-\kappa}
+k\mathfrak c_R(L)+\eta_R(d).
\]

Root's final display check identified two omitted addition signs between the first three terms of this audit display. Both signs are restored; the underlying theorem, proof and estimates are unchanged.

The explicit constants have only the stated model and `κ` dependence; the remaining moduli are the actual single-pair ones. Fixed-current free exhaustion precedes escaping source limits. The proof needs only qualitative three-dimensional IIC input and its local construction. It does not need, or prove, one-endedness of that IIC.

The complete odd Taylor law has uniform bounded moments of the list length on `0<z≤Z`, by its exact factorial pairing bound. Therefore the fixed-source comparison can be averaged over the far subprobability. Placing the missing mass on the target IIC contributes no extra near error to this repaired comparison. If `F=dq_far/dπ`, `EπF=p`, and `F≤K`, then

\[
\chi^2(\widetilde q\Vert\pi)=E_\pi(F-p)^2
\le K\operatorname{TV}(\widetilde q,\pi).
\]

Indeed the positive and negative centered parts have equal integral equal to this TV, and their pointwise upper magnitudes sum to `K`. The density estimate does not make the resulting growing-window TV moduli small. The additional rate condition in the manuscript is stated as unproved.

The boundary-parity martingale proof was also read in full. The score is the ratio of two finite internal source partitions minus one. It is bounded between `t−1` and `t^{-1}−1`, has IIC mean zero, and has second moment at most `(t^{-1}−t)d_{u,w}(W)`. The exterior includes crossing edges. Its TV representation is attained by the finite crossing-parity likelihood event, so it does not interchange a local weak limit with a supremum over infinite exterior events. The reverse-annular martingale has orthogonal increments, but finite quadratic energy gives no first-order spatial cancellation by itself.

Conditioning the far source on its boundary parity gives exactly the same score kernel. Thus the full rooted magnetization ratio minus one is `〈H_W,F−p〉π` plus the actual near-list remainder. At the explicit small power radius, `N` times that near remainder tends to zero by the strict `χ_N/N^{4/3}→∞` input. Neither the signed pairing at order `1/N` nor a sufficiently fast decay of its Cauchy–Schwarz budget follows from the audited results.

## 9. Free-boundary flux differential operator: exact but no closure

Write the finite free correlation matrix as `C_β` and the nearest-neighbor adjacency matrix as `A`. Differentiating a two-point function in `β`, separating the two Wick cross contractions from the fourth cumulant, gives

\[
C'_\beta=C_\beta A C_\beta-\mathcal R_\beta,
\qquad
(\mathcal R_\beta)_{ab}=-\sum_{\{x,y\}}U_4(a,b,x,y)\ge0.
\]

The adjacency sum is oriented, so its two contributions are already the two cross contractions; no additional factor two is allowed. The remainder is entrywise nonnegative. A positive-semidefinite remainder is not asserted or used. For `φ_β=t C_βd`, differentiation yields

\[
\phi'_\beta=(t'/t)\phi_\beta+C_\beta A\phi_\beta-t\mathcal R_\beta d.
\]

The variation-of-constants formula has an entrywise positive propagator and retains its inhomogeneous remainder. The fixed-weight operator-norm estimate is valid. A weight that varies with `β` produces the additional logarithmic weight derivative; a pointwise Perron eigenvector cannot be treated as a constant weight over an interval.

For the Coulomb majorant the relevant Perron scale is order `R²`, and changing to a positive weight cannot reduce its spectral radius. For the actual critical free matrix, summing critical finite-cube flux bounds over nested shells supplies an order-`R` lower bound. The GKS comparison `CA≥3tC` transfers it to the stated operator; the full-space infrared bound supplies the order-`R²` upper bound. Thus this audited differential identity currently has no scale-decaying boundary gain. Its negative cumulant term is precisely retained, not estimated by an unavailable spectral cancellation theorem.

## 10. Primary and own-source read scopes

The primary source checks were made on the indicated versions and portions:

* [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2): critical free nearest-neighbor convention, the full-space bounds (1.6)–(1.7), the definition of sharp length and its `β` prefactor, and the nearby proof discussion. Only the prescribed full-space bounds are used above. The native `tanh β` finite-set criterion has its independent Simon–Lieb derivation.
* [ADCTW, 2018 author PDF](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf): Appendix A on PDF indices 47–49, including the full proof of (A.4)–(A.6). The finite-cap extension is audited as a separate finite-current argument with explicit unmatched-edge fibers.
* [Panis v1](https://arxiv.org/html/2406.15243v1): Theorem 2.4, Theorem 3.1 and its local construction proof, and all of Section 5. The already recorded repairs to a good-event complement, FK domination sign, endpoint box, and regular-scale selection order were checked against the older own review. These are retained version corrections, not new discoveries. The three-dimensional result used here is qualitative; the higher-dimensional quantitative subsection is not imported.

The own `full-taylor-local-current-limit.md` and `review-susceptibility-growth-adoption.md` were read completely. The Gaussian portion of `positive-tilt-source-multiplicity.md`, lines 358–462 including (PT26)–(PT29a), and `positive-tilt-radial-response.md`, lines 30–180, were read to check the exact source scale, variance and root convolution estimates. The older primary-version record in `review-local-source-and-annular-comparison.md`, lines 375–410, was read. Their pinned Git blobs and SHA-256 values are recorded separately. The full `full-source-gaussian-center.md` was additionally read for the parent investigator's surplus-source companion, not required for the odd-density theorem.

The primary results are not claimed to have been newly proved here in their entire generality. The complete peer proofs and their dependencies have been inspected; their specific finite-current and analytic steps needed for this application have been reconstructed above. Full external critical-state existence theory is retained from the existing source audit.

## 11. Verification and remaining first moment

All new calculations are analytical. No mathematical executable, finite-current cutoff, or old checker was run. File serialization and fingerprint scripts only verified source identity. Infinite-volume arguments keep a fixed finite graph and finite source first, pass the fixed defect through free exhaustion, remove the positive Gaussian spatial truncation with its unchanged normalization, and sum the absolutely controlled Taylor series before varying `N,R,d`.

The final odd-density manuscript is frozen at 29769 bytes, SHA-256 `c6f15e69ce5b1f6c8fc27b29f92fce7526007f81877889f415c3a912cbb8aa00`, Git blob `b628692f78ca15aa7b67753495a3cf01c1c6665f`. The first upper derivation and the lower addendum remain separate historical records. Root independently checked the first full derivation, its factorials and raw normalizer, then the reverse Simon–Lieb orientation. The independent amplitude review read the complete consolidated theorem and identified a notation omission: the mixing constants in (B3), (B5), and (B12) must retain dependence on `κ`. Those displays now use `C_{Z,κ}`, with a transparent revision note. The density constants and mathematical bounds are otherwise unchanged. The full independent review's own result and final fingerprint are recorded separately.

The next obstruction is a signed first moment under the actual complete surplus source, or equivalently an adequately centered local boundary response that survives the macroscopic transport. Polynomial local likelihood controls neither that sign nor its logarithmic scale primitive. The source branch supplied the parent investigator with the exact marked `r−1` coefficientwise majorant for a direct surplus-law application, while preserving its original `W_f` denominator. That companion requires its own complete proof and review and is not silently part of this frozen theorem.
