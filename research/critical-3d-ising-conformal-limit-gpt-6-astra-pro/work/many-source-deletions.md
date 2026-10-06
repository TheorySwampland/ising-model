# Many sequential source deletions with a linear physical loss budget

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. Single-cluster deletion identities and earlier nonmonotone continuity estimates are not refuted. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`DELETION_LINEAR`).

Research date: 2026-10-03. The companion `ursell-monotonicity-domain-control.md` identifies and applies Camia--Jiang--Newman's published Ursell monotonicity theorem. Its essential consequence here is D_4(A)<=D_4(H) for every zero-field induced remainder, with the same surviving nonnegative source weights. That allows an arbitrary number of deletions, instead of compounding square-root continuity estimates.

## 1. Fixed normalization and the source law

Let H be a finite free zero-field ferromagnetic Ising graph, w>=0 nonzero, V=E_H M_w^2, D=D_4(H,w), and delta=D/(2V^2). For an induced remainder A write V_A and D_A for its actual source variance and unnormalized fourth defect, preserving w on A. Then 0<=V_A<=V and 0<=D_A<=D. The normalized D_A/(2V_A^2) need not be at most delta.

Use the same marked sourced-plus-sourceless component law q_A as in `sequential-source-packing.md`. Exact current component factorization and the source deletion identity are

\[
 q_A(S)=\frac{k_w(S)Z_{A\setminus S}^2}{V_A Z_A^2},\qquad
 E_{q_A}[V_A-V_{A\setminus S}]=\frac{D_A}{2V_A}.
 \tag{1}
\]

Z is the sourceless CURRENT partition sum and k_w(S) is the intrinsic connected source weight, independent of the ambient A containing S. Repeated endpoints retain their mark. At V_A=0, the subsequent process adds empty sets and no further source loss; an undefined normalized source law is never used. These finite identities are the previously checked switching/component input, not a new representation of bare sourced currents.

## 2. Exchangeable accepted packings of every order

For disjoint nonempty S_1,...,S_k put A_j=H minus the union of the first j sets, A_0=H, and define

\[
 \nu_k(dS_1\cdots dS_k)
 =\prod_{j=0}^{k-1}\left[\frac{V_{A_j}}V q_{A_j}(dS_{j+1})\right].
 \tag{2}
\]

For k=0 the empty tuple has mass one. A zero remaining variance gives zero continuation weight. Cancellation in (1) proves

\[
 \boxed{\nu_k(S_1,\ldots,S_k)
 =\frac{\prod_{j=1}^k k_w(S_j)\;Z_{A_k}^2}{V^k Z_H^2}.}
 \tag{3}
\]

Consequently this subprobability is exactly exchangeable. It is not independent source sampling conditioned on mutual avoidance, and not the unweighted sequential law considered below.

Let

\[
 p_k=\int\nu_k,\quad L_k=\int\nu_k\ell_k,
 \quad\ell_k=1-V_{A_k}/V.
\]

The one-step identities give the EXACT recurrences

\[
 p_{k+1}=p_k-L_k,
\]
\[
 \boxed{L_{k+1}
 =\int\nu_k\left[(1-\ell_k)\ell_k+\frac{D_{A_k}}{2V^2}\right].}
 \tag{4}
\]

In particular L_0=0, L_1=delta, p_0=p_1=1 and p_2=1-delta. Since D_(A_k)<=D, induction gives

\[
 \boxed{L_k\le k\delta,\qquad
 p_k\ge\max\{0,1-\tbinom{k}{2}\delta\}.}
 \tag{5}
\]

The sharper intermediate recursion is L_(k+1)<=L_k-integral nu_k ell_k^2+delta p_k. At k=2, (5) replaces the previous total-loss estimate 2delta+2sqrt(15)sqrt(delta) by 2delta. The constants k and binom(k,2) are asymptotically sharp in the class of all finite models: for n independent equal-weight spins, delta=1/n, p_k=(n)_k/n^k, and L_k=(k/n)p_k. At fixed k and n tending to infinity both ratios approach the displayed constants.

For p_k>0 put Pi_k=nu_k/p_k. Every one-coordinate marginal has total-variation distance at most 1-p_k from q_H. Proof: integrating all subsequent acceptance factors gives a first marginal bounded as a measure by q_H; it has mass p_k. Normalize and use the accepted/rejected mixture. Exchangeability handles every coordinate. Also

\[
 E_{\Pi_k}\ell_k\le\frac{k\delta}{p_k}.
 \tag{6}
\]

Thus k_N^2 delta_N->0 guarantees success probability tending to one and vanishing cumulative source loss for this ACCEPTANCE-WEIGHTED construction. Equations (3)--(6) are finite-graph statements without Gaussian or spatial assumptions.

## 3. The actual unweighted process lasts longer

Now successively draw S_(j+1) from q_(A_j) without any acceptance/rejection factor. This is a different probability law. Set A_(j+1)=A_j minus S_(j+1), V_j=V_(A_j), and stop changing A_j when V_j=0. Let l_j=1-V_j/V. All nonempty components are disjoint, and l_j is nondecreasing along each realization.

Conditional on the complete past F_j, write d_j=V_j-V_(j+1)>=0. The current identity (1) implies

\[
 \boxed{E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
 =D_{A_j}-E[d_j^2\mid\mathcal F_j]\le D.}
 \tag{7}
\]

When V_j=0 both sides before the final inequality vanish. Indeed V_j^2-V_(j+1)^2=2V_j d_j-d_j^2 and 2V_j E d_j=D_(A_j). Summing (7), and using 1-x<=1-x^2 for 0<=x<=1, proves

\[
 \boxed{E l_m\le E[1-(V_m/V)^2]\le\min\{1,2m\delta\}.}
 \tag{8}
\]

There is no stopping-denominator loss from small V_j. Markov applied to 1-(V_m/V)^2 also gives

\[
 \boxed{P\{\max_{j\le m}l_j\ge\varepsilon\}
 \le\min\{1,\frac{2m\delta}{2\varepsilon-\varepsilon^2}\},
 \qquad0<\varepsilon<1.}
 \tag{9}
\]

For an initial sequence delta_N->0, EVERY integer choice m_N with m_N delta_N->0 therefore has vanishing cumulative loss in mean and in probability. In particular m_N can tend to infinity at any subinverse-defect scale. This is stronger in step count than the k_N^2 delta_N condition for acceptance, but does not make the unweighted finite law exchangeable or independent. Exhaustion of the source has probability at most 2m delta by (7).

The existing positive-source FK coupling can now be applied ONCE to the whole random deleted union. Under its fixed positive plateau and envelope hypotheses h_N<=K|x-y|^(a-3), its source/current-independent construction gives

\[
 E\|\Psi_N-\Psi_N^{A_m}\|_{H^{-s}}^2
 \le C(2m\delta_N)^\eta,
 \quad\eta=(a+2s-3)/a,\quad(3-a)/2<s<3/2.
 \tag{10}
\]

The notation Psi_N^(A_m) means a FRESH free field on the remaining graph, padded by zero. Its original coupled partner is independent of the entire deletion history. The bound is useful when m delta is small; a fixed uniform bound can be used otherwise. For products of two conditionally independent replicas the analogous tested squared error is C_g(2m delta_N)^beta, beta=(2a-3)/a, for a>3/2. These are direct substitutions of (8) in the existing deterministic coupling estimates, not repeated multiplication of their constants. No Gaussian hypothesis is needed for (8)--(10).

## 4. Uniform fixed-test refresh after an arbitrary remainder

Here assume the spatial/source conditions used by `overlap-product-deletion-transport.md`: one fixed positive smooth source on a buffer around the observation set, source variance between two positive constants in ORIGINAL units, and a fixed 3/2<a<2 envelope including diagonal cells. Set

\[
 \beta=(2a-3)/a,\quad r=\beta/2>0.
\]

Fix a bounded real occupation test g, and use the original-graph transforms z(g), H^+(g), phi_H(g) from `sequential-occupation-and-contact.md`. For an arbitrary induced remainder A=H minus U, define phi_A(g) by drawing one q_A component. Put a=V_A/V, l=1-a; if a=0 use the empty component and phi_A=1.

The original-normalized source-square coupling and product estimate give

\[
 |aH_A^+(g)-H_H^+(g)|\le C_g l^r,
 \quad |H_H^+(g)-z_H(g)\phi_H(g)|\le C_g\delta^r.
 \tag{11}
\]

These previously proved inequalities keep normalization V fixed. For a>0, (1) and (2) of the companion give the exact subsequent mean loss

\[
 a E_{q_A}\ell_H(U\cup S)=al+D_A/(2V^2)\le l+\delta.
 \tag{12}
\]

The colored-component identity on A is H_A^+=E_(q_A)[exp(i mu_S(g)) z_(A minus S)(g)]. Using (12), deterministic product transport to the ORIGINAL graph, and Holder for the subprobability a q_A yields

\[
 |z_H(g)|\,|a\phi_A(g)-\phi_H(g)|
 \le C_g[l^r+(l+\delta)^r+\delta^r].
 \tag{13}
\]

For a=0 the left side is handled by l=1 and |z_H phi_H|<=1, after a harmless increase of C_g. Thus, whenever |z_H(g)|>=z_*>0,

\[
 \boxed{|\phi_A(g)-\phi_H(g)|\le C_{g,z_*}(l^r+\delta^r).}
 \tag{14}
\]

The difference between a phi_A and phi_A costs at most l<=l^r. There is NO division by V_A. Constants may depend on the fixed g, source and envelope, not on U or its construction. Neither (14) nor a bound below on z_H is asserted for an arbitrary family of mesh-dependent g.

Applying (14) to A_j in the unweighted process and (8) gives

\[
 E\left|E[e^{i\mu_{S_{j+1}}(g)}\mid\mathcal F_j]-\phi_H(g)\right|
 \le C_{g,z_*}[(2j\delta)^r+\delta^r].
 \tag{15}
\]

In the previously specified Gaussian candidate sequence, the fixed-test product characteristic functions tend to the strictly positive Fredholm determinant. Therefore the condition on z_H holds eventually for every fixed real g. The single-cluster occupation transform tends to the unique resolvent transform, or the source-weighted integrated-lifetime Brownian-bridge occupation transform in the Coulomb case. These limiting facts remain CONDITIONAL on the same Gaussian-tangent and moment assumptions.

## 5. A growing disjoint population, tested without claiming total variation independence

Let m_N->infinity and m_N delta_N->0 in that specified candidate sequence. For a fixed g, take martingale differences

\[
 D_j(g)=e^{i\mu_{S_j}(g)}-E[e^{i\mu_{S_j}(g)}\mid\mathcal F_{j-1}].
\]

Their cross inner products vanish, and E|D_j|^2<=1. Combining this with (15) proves

\[
 \boxed{E\left|\frac1m\sum_{j=1}^m e^{i\mu_{S_j}(g)}-\phi_H(g)\right|
 \le m^{-1/2}+C_{g,z_*}(m\delta)^r.}
 \tag{16}
\]

This is an empirical CHARACTERISTIC average for each fixed test, with a quantitative bound. Subtracting the identified limiting transform adds |phi_H(g)-phi_f(g)|; no rate for that separate continuum convergence is claimed. Formula (16) gives convergence in probability and L1 of these averages, for any fixed finite family of tests.

Moreover, for every FIXED p and deterministic indices 1<=j_1<...<j_p<=m_N, successive conditioning in (15) bounds the joint-transform error relative to the product of p original transforms by C_(g_1,...,g_p) p(m_N delta_N)^r. Thus those p stage occupations have the independent identified limiting laws. No geometric independence is assumed at finite N. Tightness, when passing from transforms to whole restricted measures for fixed p, follows from the conditional first occupation moment on {l_(m)<=1/2} and (9); on that event V_(A_j)>=V/2 and the original source-potential bound controls that moment.

Equations (15)--(16) do NOT say that the entire growing tuple is close in total variation to independent finite sampling. Such a claim conflicts with the documented two-cluster microscopic intersection obstruction. In particular the new estimates do not allow multiplying p with N or resolving the contact event with a singular varying test without further control.

There is no volume contradiction in packing m_N components: the elementary bound delta_N>=c chi_N/N^3 in the companion implies m_N chi_N/N^3->0 in the allowed regime. Nor does weak Brownian occupation refresh establish microscopic intersection continuity, an absorbing boundary condition or a nonzero original fourth-defect limit.

## 6. Immediate improvement of the preceding two-cluster factorization

In equation (8) of `sequential-occupation-and-contact.md`, replace b(delta)=2delta+2sqrt(15)sqrt(delta) by the proved L_2<=2delta. The fixed-test error becomes O(delta^(beta/2)) instead of O(delta^(beta/4)). This follows directly from that displayed source/background identity; it does not establish uniformity over finer and finer contact mollifiers. The improvement is subordinate to the newly explicit CJN input.

## 7. Verification and remaining obligation

`checks/check_monotone_source_packing.py` computes original and induced spin moments, exact K derivatives and repeated-label cumulants; independently sums every current multiplicity through zero/positive-even/odd edge classes; calculates intrinsic connected source weights in each subgraph; enumerates ordered accepted histories; and separately evolves the unweighted Markov chain on remainders. It checks exchangeability, all mass/loss recurrences, total-variation marginals, squared-variance drift and stopping probabilities. An independent-site family checks the sharp coefficients. All acceptance arithmetic is integer/Fraction.

The CJN theorem is a published primary dependency, not a theorem certified by these finite experiments or a claim of new Ursell monotonicity. The all-order consequences are derived explicitly above. The deleted-domain Gaussian comparison and growing-cluster statements still do not rule out transparent microscopic obstacles. A physical contact/absorption estimate, or another source of a strictly positive macroscopic defect, remains missing. Pure-power normalization, full spin-limit uniqueness and special conformal covariance remain separate goals.
