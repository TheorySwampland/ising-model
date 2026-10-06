# One-window boundedness is equivalent to ordered boundary-ratio decay

Research date: 2026-10-06. Read-only repository baseline: `f5b22bdba1d5a2ce91498bf57f5db5750379d160`. Original obligations addressed: the spatial approximation premise used in O2/O3. No original obligation is completed.

The active target in [the fixed-dilation obstruction](fixed-dilation-boundary-obstruction.md) is the ordered limit of the original-temperature plus-boundary source mean divided by the original infinite-free standard deviation. This note identifies an equivalent, single-scale-family estimate. Boundedness at ONE fixed dilation suffices; convergence to zero at that fixed dilation is neither assumed nor recovered. The proof uses the three-dimensional sliding-scale susceptibility bound, not a critical exponent or regular variation.

The resulting missing estimate is a boundary-to-bulk comparison, equivalently tightness of the normalized PLUS-boundary source law in one finite-dilation window. In particular, it already implies a polynomial upper bound on the critical plus-boundary magnetization. Thus it cannot be treated as a harmless interchange of limits. The theorem is an equivalence and quantitative reduction for the prescribed model; it does not establish its equivalent conditions.

## 1. Native quantities and the one external scale estimate

Throughout, use the specified infinite-volume free nearest-neighbor Ising state on Z^3, at its actual critical inverse temperature beta_c, zero magnetic field and unit interaction. Set

\[
 \Lambda_r=[-r,r]^3\cap\mathbb Z^3,\qquad
 G(x)=\langle\sigma_0\sigma_x\rangle^f_{\beta_c},\qquad
 \chi_r=\sum_{x\in\Lambda_r}G(x),\qquad
 m_r=\langle\sigma_0\rangle^+_{\Lambda_r,\beta_c}.
 \tag{1}
\]

The plus measure fixes all exterior spins to plus, retaining the original internal couplings. In particular m_r is not a doubled-temperature magnetization. For all integers R >= r >= 1, the sliding-scale infrared bound gives a finite constant K >= 1, fixed once and for all, such that

\[
 \chi_R\le K(R/r)^2\chi_r.\tag{2}
\]

The primary input is Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, (5.23)--(5.24). Its stated scope is d > 2 and beta <= beta_c, hence includes this state. Absorb C(3)/beta_c into K. No four-dimensional scaling theorem from that paper is imported. Nonnegativity of G, its covariance positive semidefiniteness, translation invariance, and monotonicity of plus magnetization under domain enlargement are the other inputs; the elementary comparisons used below are proved explicitly.

Let w_N be any nonzero nonnegative source supported on Lambda_N, and write

\[
 M_N=\sum_x w_{N,x}\sigma_x,\quad W_N=\sum_xw_{N,x},\quad
 v_N=\langle M_N^2\rangle^f_{\beta_c},\quad
 b_{N,L}=\frac{\langle M_N\rangle^+_{\Lambda_{LN},\beta_c}}{\sqrt{v_N}}
 \quad(L\in\mathbb Z,\ L\ge2).
 \tag{3}
\]

The denominator never changes to a plus-connected variance or a free-buffer variance. For the converse direction require a diffuse-volume source family: fixed A,kappa > 0 with

\[
 0\le w_{N,x}\le A,\qquad W_N\ge\kappa N^3
 \tag{4}
\]

for all sufficiently large N. A fixed nonzero nonnegative smooth compactly supported source f(x/N) in (-1,1)^3 satisfies (4). The forward estimates require only nonnegativity and support, not (4).

Define the dimensionless boundary-to-bulk ratio

\[
 H_r=\frac{r^3m_r^2}{\chi_r},\qquad H_* =\limsup_{r\to\infty}H_r.
 \tag{5}
\]

Calling H_r a boundary-to-bulk ratio does not assume a hyperscaling law.

## 2. A source-uniform covariance lower bound

**Lemma 1.** Every nonnegative source supported on Lambda_N obeys

\[
 \boxed{v_N\ge
 \frac{W_N^2\chi_N^2}{|\Lambda_{2N}|\chi_{4N}}
 \ge\frac{W_N^2\chi_N}{2000K N^3}.}
 \tag{6}
\]

For a source also bounded by A,

\[
 \boxed{v_N\le A W_N\chi_{2N}.}\tag{7}
\]

**Proof.** Let T_N=sum_{y in Lambda_(2N)} sigma_y in the SAME infinite-volume state. Since x+Lambda_N is contained in Lambda_(2N) for every source vertex x, translation invariance and nonnegative weights/correlations give

\[
 \langle M_NT_N\rangle
 =\sum_xw_{N,x}\sum_{y\in\Lambda_{2N}}G(y-x)
 \ge W_N\chi_N.
\]

Every difference of two vertices in Lambda_(2N) belongs to Lambda_(4N), hence

\[
 \langle T_N^2\rangle\le |\Lambda_{2N}|\chi_{4N}.
\]

Covariance Cauchy--Schwarz, with both variables of mean zero, proves the first bound in (6). Now |Lambda_(2N)|=(4N+1)^3 <= 125N^3 and (2) gives chi_(4N) <= 16K chi_N. This proves the second bound. Finally, sum G(y-x) over source differences in Lambda_(2N), use w_y <= A and sum w_x to prove (7). Diagonal terms are included. No pointwise power-law estimate or lower correlation bound is used. The numerical constant 2000 is deliberately unoptimized. QED.

## 3. Boundary sandwiches and finite-scale estimates

For every x in Lambda_N,

\[
 x+\Lambda_{(L-1)N}\subset\Lambda_{LN}
 \subset x+\Lambda_{(L+1)N}.
\]

Increasing the plus-boundary domain can only decrease the mean at an interior vertex: condition on the newly added spins, then compare their values with the all-plus boundary using ferromagnetic monotonicity. Translation invariance of the Hamiltonian therefore gives

\[
 W_Nm_{(L+1)N}
 \le\langle M_N\rangle^+_{\Lambda_{LN}}
 \le W_Nm_{(L-1)N}.
 \tag{8}
\]

Combining the upper bound in (8) with (6), and applying (2) with R=(L-1)N, gives the source-uniform estimate

\[
 \boxed{b_{N,L}^2
 \le 2000K\frac{N^3m_{(L-1)N}^2}{\chi_N}
 \le\frac{2000K^2}{L-1}H_{(L-1)N}.}
 \tag{9}
\]

For a diffuse source (4), the lower bound in (8) and (7) give

\[
 b_{N,L}^2\ge\frac{\kappa}{A}
 \frac{N^3m_{(L+1)N}^2}{\chi_{2N}}.
\]

Since chi_(2N) <= chi_((L+1)N), it follows that

\[
 \boxed{H_{(L+1)N}\le\frac A\kappa(L+1)^3b_{N,L}^2.}
 \tag{10}
\]

The estimates use no distributional convergence and hold at the native critical coupling. Unlike (9), the uniform form (10) requires (4).

## 4. Equivalence with all quantifiers retained

**Theorem 2.** For ANY fixed source family satisfying (4), the following conditions are equivalent:

* (A) For at least one fixed integer L_0 >= 2, limsup_(N->infinity) b_(N,L_0) is finite.
* (T) For at least one fixed integer L_0 >= 2, the one-dimensional laws of M_N/sqrt(v_N) under the finite plus measure on Lambda_(L_0 N) form a tight family as N tends to infinity.
* (B) H_* is finite.
* (C) lim_(L->infinity) limsup_(N->infinity) b_(N,L) = 0, with L tending through integers.

Moreover, under these conditions,

\[
 \boxed{\limsup_{N\to\infty}b_{N,L}^2
 \le\frac{2000K^2H_*}{L-1}\quad(L\ge2).}
 \tag{11}
\]

This upper bound applies to EVERY nonzero nonnegative family supported on Lambda_N, whether diffuse or sparse. Thus verifying (A) for one diffuse family gives a source-uniform conclusion; it is not necessary to verify (A) separately for every test shape.

**Proof.** If (B) holds, take limsup in (9). This proves (11), and then (C). Monotonicity of the plus domain makes the outer limit well-defined, possibly extended-valued before imposing (B). Condition (C) implies (A) by choosing one sufficiently large finite integer L_0.

For (A) implies (B), put k=L_0+1. Formula (10) controls H_(kN). For an arbitrary sufficiently large integer r set N=floor(r/k). Monotonicity of m and chi gives

\[
 H_r\le\left(\frac r{kN}\right)^3H_{kN}
 \le(1+1/N)^3H_{kN}.
 \tag{12}
\]

Here N tends to infinity with r. Taking limsup and using (10) shows

\[
 H_*\le\frac A\kappa(L_0+1)^3
           \limsup_{N\to\infty}b_{N,L_0}^2<\infty.
 \tag{13}
\]

This is the passage from a fixed arithmetic subsequence of radii to all radii; no interchange of the source and window limits is made. The same argument proves source independence as asserted.

It remains to check (T), which uses one additional finite input: GHS covariance decrease in nonnegative fields. The plus boundary produces only nonnegative fields on the finite buffer. Integrating the GHS third-cumulant inequality from zero field, and contracting with the nonnegative source, gives

\[
 \operatorname{Var}^+_{\Lambda_{L_0N}}(M_N)
 \le v^f_{N,L_0}\le v_N.\tag{13a}
\]

The second inequality is ordinary coupling/domain GKS in zero field. Thus the normalized plus variable X_N has variance at most one and mean b_(N,L_0). Bounded means imply tightness by Chebyshev. Conversely, along any sequence with b_(N,L_0) tending to infinity, for any fixed R and b_(N,L_0) > R,

\[
 \mathbb P^+_{\Lambda_{L_0N}}(X_N\le R)
 \le (b_{N,L_0}-R)^{-2}\longrightarrow0.\tag{13b}
\]

Such a sequence cannot belong to a tight family. This proves (A) equivalent to (T). This use of GHS is the positive-field covariance input already reconstructed in the preceding capture note; it is independent of the disputed zero-field cumulant *coupling* monotonicity. QED.

An exact dichotomy follows. Either H_* < infinity, in which case every nonnegative supported source family has the ordered decay (11), or H_* = infinity, in which case every diffuse family has limsup_N b_(N,L) = infinity at EVERY fixed finite L. The theorem does not decide which alternative the critical model realizes. The second alternative would only invalidate this boundary-smallness route, not the original CFT target or actual fragment capture.

The earlier fixed-dilation obstruction remains consistent: a positive limsup at every fixed L can coexist with boundedness there and decay as L tends to infinity. Its disproved condition was b_(N,L) -> 0 along the full N sequence at a fixed L. Neither (A) nor (11) asserts that condition.

## 5. Conditional application to actual capture

The already derived [boundary-normalized capture theorem](boundary-normalized-variance-capture.md) states epsilon_(N,L) <= Phi(b_(N,L)), where epsilon is omitted colored-fragment variance divided by v_N and Phi(b)=O(b sqrt(1+log(1/b))) near zero. It also gives the coordinate-certificate remainder O(b[1+log(1/b)]^(3/2)). These are inherited deductions, with their proof scope and selected-free infinite-state passage retained; they are not reproved by the scale algebra here.

Consequently, IF the equivalent conditions of Theorem 2 hold, then

\[
 \limsup_N\varepsilon_{N,L}
 =O\!\left(\frac{\sqrt{\log(eL)}}{\sqrt L}\right),\qquad
 \limsup_N(\delta_N-c_{N,L})
 =O\!\left(\frac{[\log(eL)]^{3/2}}{\sqrt L}\right).
 \tag{14}
\]

Constants may depend on K and H_*, but not on the source shape in the forward conclusion. The preceding free-buffer SPIN variance comparison v_N-v^f_(N,L) <= <M_N>_plus^2 further gives

\[
 \limsup_N\frac{v_N-v^f_{N,L}}{v_N}=O(L^{-1}).\tag{15}
\]

These are approximation estimates. They do not give a positive lower bound on delta_N, or prove the existence/uniqueness of the prescribed fixed-power limiting field. All O1--O5 remain open.

## 6. Why the remaining premise is substantive

Putting r=1 in (2) gives chi_R <= K chi_1 R^2. Thus bounded H_R implies

\[
 \boxed{m_R\le C R^{-1/2}.}\tag{16}
\]

This is a polynomial upper bound on the original-temperature plus-boundary magnetization. Under the Edwards--Sokal identification it is a wired FK one-arm upper bound, up to the harmless boundary-layer convention. The exact plus convention used here remains (1).

The inspected primary paper van Engelenburg--Garban--Panis--Severo, arXiv:2510.23423v1, states after Theorem 1.12 that a polynomial three-dimensional one-arm upper bound, including the finite wired version, is still missing in that work. This is a scope check, not a claim of exhaustive literature coverage or a proof that (16) is false. Its high-dimensional results must not be applied in d=3.

In particular, critical plus magnetization tending to zero at a fixed site does not establish (B); nor do susceptibility-normalized FREE-field tightness, bounded CENTERED plus fluctuations, or the free-state CFT target alone. Condition (T) concerns the UNCENTERED plus variable normalized by the original free variance. The plus mean is a separate boundary observable. No asserted implication from the free-state CFT target to (B) is used.

The useful next mathematical target of this route is now explicit:

\[
 \sup_{r\ge r_0}\frac{r^3m_r^2}{\chi_r}<\infty.\tag{17}
\]

A proof of boundedness at one dilation is enough to establish (17), but has not been obtained. Further finite recoloring checks or tighter constants in Phi do not supply (17). Actual colored capture without plus domination, and direct native odd-component meeting, remain genuinely different ways to avoid this premise.

## 7. Check scope and provenance

The companion checker separately tests finite Ising covariance Cauchy--Schwarz/row bounds and plus-domain order using exact rational Gibbs sums. It also checks the integer inclusions and the rational scale-algebra constants. Synthetic scale profiles are quantifier and dimension guards, not sampled critical correlations. No finite check estimates beta_c, m_R or H_* for growing cubic boxes.

The all-scale conclusion rests on the written proof and Theorem 5.6 in its d=3 range. No CJN coupling-monotonicity assertion, new proof of GHS, independent-agent review, or proof-assistant certification is claimed. Comparison to the three read-only units is recorded in the accompanying source record; no literature-priority claim is made.
