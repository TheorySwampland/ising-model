# A fixed-dilation obstruction for the proposed boundary-ratio criterion

Research date: 2026-10-06. Read live main: `3590abccbb2d56257a9107d7e3798f7faed37f21`. Original obligations investigated: O2 and O3. Only the existing pro unit is writable. All earlier proof bodies, the predecessor and the original target are preserved.

The preceding [boundary-normalized capture theorem](boundary-normalized-variance-capture.md) proves a useful SUFFICIENT approximation criterion, but leaves its fixed-dilation application open. This note shows that the proposed full-sequence fixed-dilation smallness of that criterion is FALSE in the specified critical three-dimensional model. This does not refute the capture theorem, colored variance capture itself, or the CFT conjecture. It rules out one overstrong intermediate target, using only ordinary boundary comparison, MMS, and critical bubble divergence. No anomalous exponent, regular variation, scaling-limit hypothesis, or disputed cumulant monotonicity is assumed.

The project already established the susceptibility growth/selection consequence of bubble divergence in [cubic-spatial-threshold.md](cubic-spatial-threshold.md), Section 5. It is reconstructed below and explicitly credited. The new project deduction is its combination with a separated-domain boundary product bound at the ORIGINAL source variance. No literature-priority claim is made for either elementary comparison or scale selection.

## 1. The precise native statement

Let G(x)=<sigma_0 sigma_x>^f_(beta_c) in the specified infinite-volume FREE nearest-neighbor zero-field Ising state on Z^3, with unit couplings. Write Lambda_n=[-n,n]^3 intersect Z^3,

\[
 g(r)=G(r e_1),\qquad \chi_r=\sum_{x\in\Lambda_r}G(x),\quad r\in\mathbb Z_{\ge0}.
 \tag{1}
\]

Consider ANY family of nonnegative sources supported on Lambda_N for which fixed A,kappa>0 satisfy

\[
 0\le w_{N,x}\le A,\qquad W_N:=\sum_x w_{N,x}\ge\kappa N^3
 \tag{2}
\]

for all sufficiently large integers N. In particular w_(N,x)=f(x/N), with a fixed nonzero nonnegative f in C_c^infinity((-1,1)^3), satisfies (2): take A=||f||_infinity and kappa=(1/2) integral f, after increasing the initial N by the ordinary Riemann-sum limit. No source is required to be supported at every site. Positive scalar rescaling leaves the following ratio unchanged.

For an integer L>=2 put

\[
 M_N=\sum_xw_{N,x}\sigma_x,\qquad v_N=\langle M_N^2\rangle_{\beta_c}^{f},\qquad
 b_{N,L}=\frac{\langle M_N\rangle_{\Lambda_{LN},\beta_c}^{+}}{\sqrt{v_N}}.
 \tag{3}
\]

The numerator fixes all spins OUTSIDE Lambda_(LN) to plus, leaving original couplings inside. It is at beta_c, not 2 beta_c. The denominator is the ORIGINAL infinite-free-state variance, not a connected plus variance or a newly normalized finite-box variance.

**Theorem 1 (quantitative limsup obstruction).** For every fixed 0<a<3/2 and integer L>=2,

\[
 \boxed{\limsup_{N\to\infty} b_{N,L}^{\,2}
 \ge \frac{\kappa(1-2^{-a})}
 {27 A\,2^a\,[16(L+1)]^{3-a}}>0.}
 \tag{4}
\]

In fact the same lower bound holds on an unbounded subsequence constructed in Section 4. The choice of subsequence may depend on a and L. No liminf, all-large-N lower bound, effective location of these scales, or uniform a-up-to-3/2 limit is asserted.

Consequently b_(N,L)->0 along the full N sequence is impossible for EVERY fixed finite L. The same is true for any buffer family containing the source and contained in Lambda_(LN) for one fixed L, because shrinking a plus-boundary domain only increases the numerator. Noninteger bounded dilations are covered by increasing L to an integer. Replacing v_N by the smaller free-buffer variance cannot repair this particular criterion.

Taking a=1 gives the convenient explicit version limsup b_(N,L)^2 >= kappa/[27648 A (L+1)^2]. Taking a=7/5 gives a lower bound proportional to (L+1)^(-8/5) for b^2. The exponent for b can approach 3/4 from ABOVE; the endpoint a=3/2 is not licensed by the input.

## 2. A boundary product bound with its independence condition

Here is the needed finite-domain comparison, separately from all scale considerations. Let U,V be disjoint finite sets in a nearest-neighbor graph, with NO interaction edge between them. In a finite free zero-field ferromagnet, or in the specified infinite free state, x in U and y in V obey

\[
 0\le\langle\sigma_x\sigma_y\rangle
 \le m_U^+(x)m_V^+(y).
 \tag{5}
\]

Conditional on every spin outside U union V, the two interiors are independent, since their Hamiltonian has no cross term. Their conditional means are bounded in absolute value by their respective all-plus-boundary magnetizations: ferromagnetic single-site conditional probabilities are monotone in the boundary spins, and spin-flip symmetry gives the opposite all-minus bound. Multiplying the conditional means and averaging proves the upper bound in (5). Nonnegative correlations follow separately from GKS. Alternatively prove this inside arbitrary larger finite free boxes and pass the finite marginals to the specified infinite state. There is no assumption of unconditioned independence between the regions.

Let m_R^+(0) denote the center magnetization in Lambda_R with original-temperature plus boundary. Use two translated radius-R cubes centered at 0 and (2R+2)e_1. Their nearest facing vertices are at distance TWO, so no nearest-neighbor edge joins them. Translation invariance and (5) give

\[
 \boxed{g(2R+2)\le [m_R^+(0)]^2.}                         \tag{6}
\]

The gap between boxes is necessary. Two adjacent singleton sets on an edge of tangent 1/2 give correlation 1/2 but the product of their single-site plus magnetizations is 1/4. That configuration does not satisfy (5)'s no-cross-edge assumption.

For any x in Lambda_N, the buffer Lambda_(LN) is contained in x+Lambda_((L+1)N). Enlarging a plus-boundary domain decreases the interior mean: condition on the added spins and compare their boundary values with all plus. Therefore

\[
 \langle M_N\rangle_{\Lambda_{LN}}^+
 \ge W_N m_{(L+1)N}^+(0).
 \tag{7}
\]

For the denominator, nonnegative weights and translation invariance give directly

\[
 v_N=\sum_{x,y}w_{N,x}w_{N,y}G(y-x)
 \le A W_N\chi_{2N}.
 \tag{8}
\]

All source differences lie in Lambda_(2N), including the diagonal. There is no continuum covariance approximation here. Equations (2),(6)--(8) yield the central all-scale bound

\[
 \boxed{b_{N,L}^2\ge\frac{\kappa}{A}
 \frac{N^3 g(2(L+1)N+2)}{\chi_{2N}}.}                     \tag{9}
\]

Without the lower mass assumption use W_N/A in place of kappa N^3. The diffuse-volume mass condition matters; a fixed single-spin source has b->0 when its buffer grows and is not a counterexample to (4).

## 3. The exact critical input and inherited scale selection

MMS for this nearest-neighbor critical free state says that g is nonincreasing and

\[
 g(|x|_1)\le G(x)\le g(|x|_\infty).
 \tag{10}
\]

A primary location is Aizenman--Duminil-Copin, arXiv:1912.07973v4, Proposition 5.1. These finite/infinite correlation comparisons hold in dimension three; that paper's four-dimensional limiting theorem is NOT used. Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.8 proves

\[
 \sum_{x\in\mathbb Z^3}G(x)^2=\infty.
 \tag{11}
\]

Its hypothesis is the critical nearest-neighbor model at hand. The conclusion is divergence, not a specified critical exponent or an estimate of a one-arm exponent. Its footnote 1 also records the precise consequences (10).

For completeness, (10)--(11) imply, for EVERY 0<a<3/2,

\[
 \sup_{r\ge1}\frac{\chi_r}{r^a}=\infty.                   \tag{12}
\]

If chi_r<=C r^a, the cube of radius floor(r/3) has at least (r/3)^3 vertices for r>=3. Each has correlation at least g(r), by (10). Hence g(r)<=27 chi_r/r^3. On a maximum-norm shell of radius r, (10) would give G(x)<=C' r^(a-3). The exact number of sites is 24r^2+2, so the bubble would be bounded by a constant times sum_(r>=1) r^(2a-4), finite precisely when a<3/2. This contradicts (11). The endpoint a=3/2 would give a harmonic bound and is excluded.

The project already used (12) and the nonstrict growth conclusion limsup log chi_r/log r>=3/2. Neither is newly established in this batch. Here the following simple record selector suffices: choose unbounded m at successive record values of chi_m/m^a. Then

\[
 \chi_r\le(r/m)^a\chi_m\quad(1\le r\le m).
 \tag{13}
\]

Existence follows from (12). No upper infrared estimate, fitted exponent, numerical search for actual critical records, or log-periodicity assumption is needed.

## 4. Convert record mass into the boundary lower bound

For a record m>=2, (13) at floor(m/2) and (10) give

\[
 (1-2^{-a})\chi_m
 \le\chi_m-\chi_{\lfloor m/2\rfloor}
 \le(2m+1)^3 g(\lfloor m/2\rfloor)
 \le27m^3g(\lfloor m/2\rfloor).
 \tag{14}
\]

Fix L and let K=8(L+1). For each sufficiently large record m set N=floor(m/K). For m>=2K,

\[
 \frac{m}{2K}\le N\le\frac mK,\qquad
 2(L+1)N+2\le\lfloor m/2\rfloor,\qquad 2N\le m.
 \tag{15}
\]

These floor inequalities follow from 2(L+1)N<=m/4 and m>=2K>=48. Thus g at the numerator radius in (9) is at least g(floor(m/2)), whereas (13) gives chi_(2N)<=(2N/m)^a chi_m. Combining (9),(14) and (15) proves

\[
 b_{N,L}^2
 \ge\frac{\kappa(1-2^{-a})}{27A\,2^a}(N/m)^{3-a}
 \ge\frac{\kappa(1-2^{-a})}{27A\,2^a(2K)^{3-a}}.
 \tag{16}
\]

Since records m tend to infinity, these N tend to infinity; repeated values can be discarded. This proves Theorem 1 with its full quantifiers. There is no exchange of a selected-scale conclusion with an all-scale assertion.

An additional all-scale diagnostic is useful. Let s=2(L+1)N+2. The shell between Lambda_s and Lambda_(2s) has at most 125s^3 vertices, each bounded by g(s), while chi_(2N)<=chi_s. Thus (9) also gives

\[
 \boxed{b_{N,L}^2\ge\frac{\kappa}{125A}(N/s)^3
             \left(\frac{\chi_{2s}}{\chi_s}-1\right).}   \tag{17}
\]

This relates boundary smallness to actual susceptibility growth, not to an assumed exponent.

### Independent qualitative quantifier check

Suppose b_(N,L)->0 for fixed L. For any large integer r choose N=floor((r-2)/(2(L+1))). Then the radius in (9) is at most r, 2N<=r, and r/N stays bounded. By monotonicity,

\[
 0\le\frac{r^3g(r)}{\chi_r}
 \le(r/N)^3\frac{N^3g(2(L+1)N+2)}{\chi_{2N}}\longrightarrow0.
\]

Consequently (chi_(2r)-chi_r)/chi_r->0, by the same shell estimate. In particular for every theta>0, chi_(2r)<=2^theta chi_r for all sufficiently large r. Iterating over dyadic radii and using monotonicity gives chi_r<=C_theta r^theta for all r. Choosing theta=1 contradicts (12) with a=1. This is a separate qualitative verification of the contradiction, not an independent-agent review or a stronger liminf bound.

## 5. What is corrected, and what is not

The preceding capture theorem remains valid byte-for-byte: b->0 is a sufficient hypothesis for colored variance capture, reconstructed field transport, and the stated moment estimates. The present theorem changes the pending research goal, not that implication. In particular:

* For each fixed source N, critical zero plus magnetization still gives b_(N,L)->0 as L->infinity. This is compatible with (4).
* No fixed finite L makes b_(N,L)->0 on the FULL growth sequence. A uniformly bounded-dilation buffer family cannot do so either.
* A selected subsequence with b_(N,L)->0 is NOT ruled out; (4) is a limsup lower bound only.
* It is NOT shown that epsilon_(N,L) fails to tend to zero. Small boundary mean is sufficient, not necessary for actual colored-fragment capture. Even a single source next to an exterior neighbor can have epsilon=0 but b>0.
* No positive lower bound on delta_N, no failure of the CFT target, and no statement of random-domain Gibbs uniqueness follows.

The standard better-posed boundary sufficient target is the ORDERED limit

\[
 \lim_{L\to\infty}\limsup_{N\to\infty}b_{N,L}=0.
 \tag{18}
\]

It is NOT proved here. It is compatible with the explicit lower bound (4), which decays with L. If (18) is proved, the preceding finite capture bound gives the analogous ordered limit for epsilon and a diagonal sequence of buffers with vanishing reconstructed-field errors. This is a conditional application only. The already known statement for fixed sources does not give (18): the elementary numbers N/(N+L) tend to zero for each fixed N as L grows, but have limsup_N equal to one at each L. Those numbers are a quantifier guard, not Ising observables.

A positive geometric defect mechanism remains independent of (18), and the direct native two-sourced-current route remains the challenger. The next active boundary work should estimate (18), or prove actual fragment capture without using b-smallness; it should not try to prove the false full-sequence fixed-dilation b-smallness. Further recoloring variants without such a spatial estimate do not close O2 or O3. All O1--O5 remain open.

## 6. Evidence scope and dependencies

The checker independently enumerates integer Gibbs weights at rational edge tangents, verifies separated-domain correlation products by summing arbitrary exterior boundary configurations, tests nested plus-domain order and positive-source variance row bounds, and records the adjacent-domain and signed-source guards. Integer lattice and floor calculations check every geometric constant. A synthetic radial sequence is used only to test exact record-selector algebra; it is explicitly NOT an Ising correlation or a sampled critical sequence. The critical unbounded sequence and limsup statement are proved in Sections 3--4 using the named analytic inputs, not by finite enumeration.

Primary inputs, restricted to what is used:

* M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi4 models*, arXiv:1912.07973v4, Proposition 5.1, https://arxiv.org/html/1912.07973v4 : ONLY MMS for the nearest-neighbor model, including dimension three, not the four-dimensional scaling theorem.
* H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, arXiv:2404.05700v2, Theorem 1.8 and footnote 1, https://arxiv.org/html/2404.05700v2 : critical bubble divergence and precise MMS conventions; no assumption that eta exists.
* M. Aizenman, H. Duminil-Copin and V. Sidoravicius, arXiv:1311.1937v3, https://arxiv.org/html/1311.1937v3 : only the established fixed-source boundary limit mentioned in Section 5, NOT needed for (4).

Boundary comparison and conditional independence are reconstructed in Section 2 from finite ferromagnetic conditional probabilities. Internal input [cubic-spatial-threshold.md](cubic-spatial-threshold.md), Section 5, supplies the explicitly inherited growth/selector context. No CJN cumulant monotonicity, high-dimensional one-arm estimate, independent-agent review, formal certificate of the infinite theorem, or full-history verification is claimed.
