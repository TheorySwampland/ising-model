# Polynomial sparse physical profile transport on the complete plane

Research date: 2026-10-08. Reflected finite-source affinity gives a quadratic spatial budget without the exponential cost of counting previously changed pairs. Its square-root likelihood limit proves mutual absolute continuity under that budget. A squared Hellinger tail estimate then controls both relative entropies and transports actual finite-row susceptibility moments between polynomially spaced, fixed-strength profiles.

For heights growing as \(j^s\), both relative entropies have cost \(O(D^{-2})\) when \(s>3/2\), and every prescribed susceptibility moment of order \(r\ge1\) transports when \(s>r+1\). Much denser than geometrically spaced profiles can support all fixed susceptibility moment orders. Near-linear profiles already give transport in probability. These conclusions concern every physical spin in the plane; the homogeneous row endpoint remains open.

The earlier [symmetric sparse likelihood theorem](symmetric-sparse-plane-likelihood.md) supplies stronger finite-order likelihood moments under a stronger spacing condition. The present proof establishes different, weaker likelihood integrability under substantially weaker spatial hypotheses. It does not infer a Rényi order above one from a logarithmic moment.

## Physical profile and quadratic budget

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\), and
\[
e_z=\{(0,0,z),(1,0,z)\},\qquad
X_z=\sigma_{(0,0,z)}\sigma_{(1,0,z)}.
\tag{1}
\]
Let \(\kappa^0\) be any deterministic zero-field nearest-neighbor coupling field with \(|\kappa^0_e|\le\beta\), invariant under \(z\mapsto-z\). Let \(a_1<a_2<\cdots\) be positive integers. At each reflected pair \(e_{a_j},e_{-a_j}\), add the same increment \(\delta_j\), with both final couplings still in \([-\beta,\beta]\). Thus \(|\delta_j|\le2\beta\), and the final field \(\kappa^\infty\) is again reflected and critically dominated.

Use the canonical Gibbs states and their complete physical plane restrictions:
\[
\mathscr P=\sigma\{\sigma_{x,y,0}:(x,y)\in\mathbb Z^2\},\qquad
P=\mu_{\kappa^0}|_{\mathscr P},\qquad
Q=\mu_{\kappa^\infty}|_{\mathscr P}.
\tag{2}
\]
Define, for integers \(n\ge0\),
\[
q_n=2K^2\sum_{i,j>n}
\frac{|\delta_i\delta_j|}{(a_i+a_j)^2},
\qquad c=8\beta,\qquad t_0=\log4,\qquad t_n=t_0+cn.
\tag{3}
\]
Every summand is nonnegative. In particular, \(q_0<\infty\) implies \(q_n\to0\). The conventions for affinity and Hellinger distance are
\[
\operatorname{Aff}(M,L)=\int\sqrt{dM\,dL},\qquad
H^2(M,L)=2[1-\operatorname{Aff}(M,L)],\qquad
D_{1/2}(M\Vert L)=-2\log\operatorname{Aff}(M,L).
\tag{4}
\]
These quantities are defined using any common dominating measure.

**Physical profile theorem.** If \(q_0<\infty\), then \(P\sim Q\), with \(H^2(P,Q)\le q_0\). Both actual finite-profile approximations admit the squared Hellinger tail bound proved below. If in addition \(\sum_{n\ge0}q_n<\infty\), then
\[
\boxed{\quad
D(Q\Vert P),\ D(P\Vert Q)
\le (9+4\log4)q_0+4c\sum_{n\ge0}q_n.
\quad}
\tag{5}
\]
There is no assertion of absolute continuity between the complete infinite Gibbs states.

## Reflected finite-source affinity

First use a finite index set \(I\) in any reflected critically dominated baseline. Work in a symmetric finite free box containing all changed rungs, and set
\[
A_+=\sum_{j\in I}\delta_jX_{a_j},\qquad
A_-=\sum_{j\in I}\delta_jX_{-a_j},\qquad
Z(s,t)=\mu\exp(sA_++tA_-),\quad 0\le s,t\le1.
\tag{6}
\]
Let \(P_s\) observe the entire central plane after the symmetric change \(s(A_++A_-)\), and put \(u_s=\mu(e^{sA_+}\mid\mathscr P_{\rm fin})\). Conditioning on the entire finite plane separates the two halves. Reflection fixes that conditioning pointwise. Consequently
\[
\frac{dP_s}{dP_0}=\frac{u_s^2}{Z(s,s)},\qquad
P_0(u_su_t)=Z(s,t),\qquad
\operatorname{Aff}(P_s,P_t)=
\frac{Z(s,t)}{\sqrt{Z(s,s)Z(t,t)}}.
\tag{7}
\]
No normalization of the individual \(u_s\) is needed. Reflection also gives \(Z(s,t)=Z(t,s)\). For \(s\le t\), writing \(f=\log Z\) therefore yields the exact rectangle identity
\[
\begin{aligned}
D_{1/2}(P_s\Vert P_t)
&=f(s,s)+f(t,t)-f(s,t)-f(t,s)\\
&=\int_s^t\int_s^t
\operatorname{Cov}_{u,v}(A_+,A_-)\,du\,dv.
\end{aligned}
\tag{8}
\]

Every actual coupling in the rectangle remains between its two admissible endpoint values, independently on the two sides. The increments may have different signs. The [signed energy product theorem](signed-energy-product.md) bounds each cross covariance by the two critical crossing products. Both crossing distances for \(e_{a_i},e_{-a_j}\) are at least \(a_i+a_j\). Hence
\[
\left|\operatorname{Cov}_{u,v}(A_+,A_-)\right|
\le q_I,\qquad
q_I:=2K^2\sum_{i,j\in I}
\frac{|\delta_i\delta_j|}{(a_i+a_j)^2}.
\tag{9}
\]
The affinity itself supplies nonnegativity of (8); no sign for every intervening covariance is assumed. Thus
\[
0\le D_{1/2}(P_s\Vert P_t)\le q_I(t-s)^2,\qquad
H^2(P_s,P_t)
\le2[1-e^{-q_I(t-s)^2/2}]
\le q_I(t-s)^2.
\tag{10}
\]
The same conclusion holds with \(s,t\) exchanged.

To pass (10) to the canonical complete plane, first restrict the finite-box laws to any fixed finite set of observed physical spins. Restriction increases affinity. Local canonical convergence passes their finitely many probabilities, and then an exhaustion of the plane passes affinity to its full observed value. This last step follows from the conditional-density martingale theorem under a common dominating measure. Equivalently, the finite physical source has a positive bounded canonical Gibbs density, identified by the DLR equations and uniqueness; its projected densities give the same martingale passage. Only (10), not an infinite-volume conditional factorization in (7), is used afterward. These arguments are uniform in the reflected critically dominated baseline, including a baseline with infinitely many previously changed rungs.

## Both actual square-root likelihood limits

Let \(\kappa^{(n)}\) change only the first \(n\) reflected pairs, and put
\[
P_n=\mu_{\kappa^{(n)}}|_{\mathscr P},\qquad
R_n=\frac{dP_n}{dP},\qquad R_0=1.
\tag{11}
\]
Each finite source is bounded. For \(m<n\), apply (10) in the actual background \(\kappa^{(m)}\), with the finite index set \(I=\{m+1,\ldots,n\}\). Hellinger distance has the same value under any common dominating measure, so
\[
\|\sqrt{R_n}-\sqrt{R_m}\|_{L^2(P)}^2
=H^2(P_n,P_m)
\le q_{\{m+1,\ldots,n\}}\le q_m.
\tag{12}
\]
If \(q_0<\infty\), the roots are Cauchy in \(L^2(P)\). Their limit \(v\) is nonnegative and has \(\|v\|_2=1\). Set \(R=v^2\). Cauchy--Schwarz gives \(\|R_n-R\|_1\le2\|\sqrt{R_n}-v\|_2\), so this is a mean-one density limit in \(L^1(P)\).

The actual coupling fields stabilize locally to \(\kappa^\infty\). The accepted [canonical local stability theorem](thermodynamic-limit.md) identifies the limiting finite-spin probabilities with \(\mu_{\kappa^\infty}\). Cylinder events then identify the complete plane law:
\[
Q=R\,P,\qquad
H^2(Q,P_n)=\|\sqrt R-\sqrt{R_n}\|_{L^2(P)}^2\le q_n.
\tag{13}
\]

For the reverse direction, start from the actual final state \(\mu_{\kappa^\infty}\) and restore the first \(n\) pairs, retaining the final profile on every remaining pair. Call its plane law \(\widehat P_n\), with \(\widehat P_0=Q\), and set \(S_n=d\widehat P_n/dQ\). Each background remains reflected and critically dominated. The reverse increments have the same absolute values, so (12) applies with the same \(q_n\). The reverse fields stabilize locally to \(\kappa^0\). Their mean-one limit consequently satisfies
\[
P=S\,Q,\qquad
H^2(P,\widehat P_n)
=\|\sqrt S-\sqrt{S_n}\|_{L^2(Q)}^2\le q_n.
\tag{14}
\]
This proves mutual absolute continuity. Only after both actual limiting measures have been identified does \(S=1/R\) hold in the appropriate measures. No limiting positive lower bound for the forward densities is presumed.

## Event modulus and log-likelihood tail

The finite paired source has oscillation at most \(4\sum_{j\le n}|\delta_j|\le cn\). Its normalized full density, and therefore its observed density, obey the same range bound. For both constructions,
\[
e^{-cn}\le R_n\le e^{cn},\qquad
e^{-cn}\le S_n\le e^{cn}.
\tag{15}
\]
For every complete-plane event \(A\), the pointwise inequality
\(R\le2R_n+2(\sqrt R-\sqrt{R_n})^2\), together with (13), gives
\[
\boxed{\quad
Q(A)\le2e^{cn}P(A)+2q_n,\qquad
P(A)\le2e^{cn}Q(A)+2q_n,\qquad n\ge0.
\quad}
\tag{16}
\]
The second inequality uses the reverse construction and its own reference measure.

There is a stronger tail statement than a total-variation estimate alone supplies. On \(\{R>4e^{cn}\}\), (15) implies
\(\sqrt R-\sqrt{R_n}\ge\sqrt R/2\). Therefore
\[
\boxed{\quad
Q(\log R>t_n)\le4q_n,\qquad
P(\log S>t_n)\le4q_n.
\quad}
\tag{17}
\]
It is the squared Hellinger tail, not its square root, that appears in (16)--(17).

## Both entropy directions and logarithmic moments

Let \(h(x)=x\log x-x+1\), with \(h(0)=1\). The elementary inequalities
\[
0\le h(x)\le(x-1)^2\le9(\sqrt x-1)^2
\quad(0\le x\le4),\qquad
h(x)\le x\log x\quad(x>4)
\tag{18}
\]
separate the small likelihood fluctuation from its upper tail. Since \(PR=1\), relative entropy equals \(Ph(R)\), with its extended nonnegative interpretation. Equations (13), (17), and the tail integral give
\[
\begin{aligned}
D(Q\Vert P)
&\le9q_0+Q[\log R\,\mathbf1_{\{\log R>t_0\}}]\\
&\le(9+4t_0)q_0+
\int_{t_0}^{\infty}Q(\log R>t)\,dt\\
&\le(9+4t_0)q_0+4c\sum_{n\ge0}q_n.
\end{aligned}
\tag{19}
\]
Apply the identical calculation to \(S\) under \(Q\) to obtain (5) in the other direction. The sufficient entropy budget has a direct physical expression: Tonelli gives
\[
\sum_{n\ge0}q_n
=2K^2\sum_{i,j\ge1}
\frac{\min(i,j)|\delta_i\delta_j|}{(a_i+a_j)^2}.
\tag{20}
\]
Thus the result is a rank-weighted quadratic spatial bound, not an assumption about an unknown density.

For every fixed real \(k\ge2\), the same argument supplies moments of the positive part of the log likelihood. On \(1\le x\le4\), use
\(x(\log x)^k\le2^{k+2}(\sqrt x-1)^2\). Integration on the intervals \([t_n,t_{n+1}]\) then gives
\[
\begin{aligned}
Q(\log_+R)^k,\quad P(\log_+S)^k
&\le [2^{k+2}+4t_0^k]q_0
+4\sum_{n\ge0}(t_{n+1}^k-t_n^k)q_n,\\
\sum_{n\ge0}(t_{n+1}^k-t_n^k)q_n
&=2K^2\sum_{i,j\ge1}
\frac{[t_{\min(i,j)}^k-t_0^k]|\delta_i\delta_j|}
{(a_i+a_j)^2}.
\end{aligned}
\tag{21}
\]
Both formulas allow an infinite right side. When the displayed quadratic budget is finite, they give finite logarithmic moments in the defining numerator measure. They do not give a positive power moment of \(R\) above one under \(P\).

## Polynomial spacing

For a fixed real \(s>1\), choose the strictly increasing integer heights
\[
a_j=D\lceil j^s\rceil,\qquad D\in\mathbb Z_{\ge1},\qquad
\eta=2s-2,\qquad
A_s=16\beta^2K^2(1+\eta^{-1}).
\tag{22}
\]
Group an ordered pair of indices according to its larger index. For every \(n\ge0\),
\[
\begin{aligned}
q_n
&\le8\beta^2K^2D^{-2}
\sum_{j>n}\frac{2(j-n)-1}{j^{2s}}\\
&\le16\beta^2K^2D^{-2}\sum_{j>n}j^{-1-\eta}\\
&\le A_sD^{-2}(n+1)^{-\eta}.
\end{aligned}
\tag{23}
\]
For the last step, bound the sum by its first term plus the integral starting at \(n+1\). This works also at \(n=0\).

All \(s>1\) therefore give mutual complete-plane absolute continuity. When \(s>3/2\), so \(\eta>1\), (5) gives the explicit two-direction entropy bound
\[
\boxed{\quad
D(Q\Vert P),\ D(P\Vert Q)
\le\frac{A_s}{D^2}
\left[9+4\log4+4c\zeta(\eta)\right].
\quad}
\tag{24}
\]
Similarly (21) has cost \(O_{\beta,K,s,k}(D^{-2})\) when \(\eta>k\). Every finite truncation satisfies the same bounds. These are sufficient spacing conditions for the proved budgets; their failure is not asserted to imply singularity or infinite entropy of the actual plane laws.

## Actual fixed-strength susceptibility transport

Keep both physical profiles fixed as \(N\to\infty\). For integers \(N\ge1\), define in the original baseline
\[
B_N=2\beta\sum_{z=-N}^{N}X_z,\qquad
U_N^0=\operatorname{Var}_{\mu_{\kappa^0}}(B_N\mid\mathscr P),\qquad
V_N^0=\operatorname{Var}_{\mu_{\kappa^0}}B_N,\qquad
F_N=\left|\frac{U_N^0}{V_N^0}-1\right|.
\tag{25}
\]
Every source is finite. The accepted [higher-moment plane theorem](plane-susceptibility-higher-moment.md), together with the profile-uniform linear lower bound for \(V_N^0\), gives a model constant \(A>0\) such that
\[
\|F_N\|_{L^p(P)}
\le A p^2\varepsilon_N^{1/p},
\qquad p\ge2,\qquad
\varepsilon_N=\frac{[1+\log(2N)]^3}{N}\longrightarrow0.
\tag{26}
\]
This accepted input applies to every original reflected critically dominated background.

Already \(q_0<\infty\) is enough for actual opposite-law convergence in probability. In (16), keep \(n\) fixed and use (26) to send \(P(F_N>\tau)\) to zero for every \(\tau>0\); then send \(n\to\infty\). Thus
\[
\frac{U_N^0}{V_N^0}\longrightarrow1
\quad\text{in }Q\text{-probability}.
\tag{27}
\]
Using the final background's own susceptibility \(U_N^\infty,V_N^\infty\) and the reverse part of (16) proves the corresponding convergence in \(P\)-probability. The two susceptibilities are not identified with one another.

For polynomial spacing, the same event modulus transports unbounded moments with an explicit rate. Write \(\varepsilon=\varepsilon_N\), \(L=\log(1/\varepsilon)\), and take \(N\) large enough that \(0<\varepsilon<1\). From (26) and Markov,
\[
\begin{aligned}
P(F_N>x)&\le16A^2\varepsilon x^{-2}
&& (x>0),\\
P(F_N>x)&\le\varepsilon e^{-\lambda\sqrt x}
&& (x\ge T),\\
\lambda&=\frac{2}{e\sqrt A},\qquad
T=4e^2A.
\end{aligned}
\tag{28}
\]
For the second line choose the admissible real order
\(p=\sqrt{x}/(e\sqrt A)\ge2\), so \(Ap^2/x=e^{-2}\).

If \(P(A_*)\le e^{-v}\), \(v>0\), choose \(n=\lfloor v/(2c)\rfloor\) in (16). Since \(n+1\ge v/(2c)\), (23) proves the full-plane event estimate
\[
Q(A_*)\le2e^{-v/2}
+2A_s(2c)^\eta D^{-2}v^{-\eta}.
\tag{29}
\]
It also holds in the reverse direction with the correct reference law.

Apply (29) with \(v=L+\lambda\sqrt x\) to the second line of (28). For \(x\ge T\),
\[
Q(F_N>x)
\le2\varepsilon^{1/2}e^{-\lambda\sqrt x/2}
+2A_s(2c)^\eta D^{-2}
(L+\lambda\sqrt x)^{-\eta}.
\tag{30}
\]
For every fixed real \(r\ge1\), the polynomial term has an integrable \(r\)-th tail exactly under the sufficient condition \(\eta>2r\). Its full integral is
\[
\int_0^\infty r x^{r-1}
(L+\lambda\sqrt x)^{-\eta}\,dx
=2r\lambda^{-2r}L^{2r-\eta}
\operatorname B(2r,\eta-2r),
\qquad \eta>2r.
\tag{31}
\]
Here \(\operatorname B\) is the usual positive beta integral.

For completeness, the small-\(x\) contribution also vanishes. On \(0<x\le\varepsilon^{1/4}\), its layer-cake integral is at most \(\varepsilon^{r/4}\). On \(\varepsilon^{1/4}<x\le T\), the first line of (28) gives \(P(F_N>x)\le16A^2\varepsilon^{1/2}\). For all sufficiently large \(N\), (29) therefore bounds the probability uniformly on that interval by
\(C[\varepsilon^{1/4}+D^{-2}L^{-\eta}]\). The integral over this bounded interval has the same order, with a constant depending also on \(r,A\).

Combining this with (30)--(31) proves, whenever \(s>r+1\),
\[
\boxed{\quad
Q\left|\frac{U_N^0}{V_N^0}-1\right|^r
\le C_{\beta,K,s,r}
\left[
\varepsilon_N^{1/4}
+D^{-2}\{\log(1/\varepsilon_N)\}^{\,2r+2-2s}
\right]\longrightarrow0.
\quad}
\tag{32}
\]
This is the \(r\)-th absolute moment. The \(L^r(Q)\) norm is its \(r\)-th root. The proof applies without shrinking any \(\delta_j\), including infinitely many unit-strength flips.

The reverse statement follows by repeating (25)--(32) with \(U_N^\infty,V_N^\infty\) computed in the fixed final state, using its matching-law moment estimate and the reverse event modulus. Its expectation is under \(P\). All constants remain uniform in the admissible reflected backgrounds and increments.

## Denser profile and scope

A fixed profile can support every fixed susceptibility moment without geometric spacing. For example, use
\[
a_j=D\left[j+\left\lceil
\exp\{[\log(j+1)]^2\}\right\rceil\right].
\tag{33}
\]
These heights are strictly increasing integers. For every real \(s>1\), completing the square gives
\(\exp\{[\log(j+1)]^2\}\ge e^{-s^2/4}(j+1)^s\).
Thus the proof of (23) applies for every \(s\), with a constant depending on \(s\). Equation (32) then gives transport in every fixed \(L^r\), in both directions, for this same pair of fixed profiles. More precisely, any prescribed negative power of \(\log(1/\varepsilon_N)\) can replace the displayed logarithmic term by choosing a sufficiently large comparison exponent \(s\); the constant may depend on that power. Both relative entropies and all fixed positive-part log-likelihood moments of order \(k\ge2\) in (21) have cost \(O(D^{-2})\). The height sequence is subexponential in its index. No all-order positive likelihood moment is asserted for it.

Near-linear spacing already satisfies the weaker absolute-continuity hypothesis. For
\[
a_j=D\left\lceil j(1+\log j)^\gamma\right\rceil,
\qquad \gamma>\tfrac12,
\tag{34}
\]
the maximum-index grouping used in (23) bounds \(q_0\) by a constant times
\(D^{-2}\sum_{j\ge1}[j(1+\log j)^{2\gamma}]^{-1}<\infty\).
Consequently the actual complete-plane laws are equivalent, with \(H^2(P,Q)=O(D^{-2})\), and both normalized susceptibilities transport in probability by (27). The entropy and unbounded-moment conclusions are not promoted to this weaker spacing condition.

The hypotheses are actual spatial coupling budgets. The full homogeneous unit-strength mask has divergent \(q_0\), so it is not covered. Neither mutual absolute continuity nor finite logarithmic density moments are substituted for a Rényi bound above one. The fixed-strength homogeneous susceptibility endpoint, its logarithmic entropy target, nonsymmetric profile extensions, and the bulk conformal limit remain unresolved.

## Review status

The new argument combines whole-profile finite-box affinity, both actual square-root likelihood limits, the squared Hellinger event and log-tail estimates, the explicit quadratic entropy budget, and polynomial-spacing susceptibility transport. The signed energy comparison, canonical local stability, and matching higher-moment susceptibility theorem are used at their accepted interfaces. The author-side collaborators and research lead contributed to checking this development; those contributions are not counted as an independent review. The [nonparticipating independent actual-file review](../msg/polynomial-sparse-plane-transport-review.md) and [development-participating technical review](../msg/polynomial-sparse-plane-transport-second-review.md) both pass all 34 equations and both denser-profile examples. This canonical note preserves the [reviewed message source](../msg/polynomial-sparse-plane-transport.md), including all 34 equations and their complete proof.
