# Sparse observations of the actual reflected-square source likelihood

**Ising 3.3.7, batch 036, 2026-10-12 UTC. Contributors: root and audit_response. Author v1.** This is a complete author candidate awaiting a new noncontributor review. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. The original source law and the information to be bounded

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the prescribed zero-field, unit nearest-neighbor free state on \(\mathbb Z^3\). Each unordered physical edge is counted once. Write
\[
 H=\{x_1>0\},\quad P=\{x_1=0\},\quad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\quad
 \mathcal B=\sigma(\sigma_i:i\in P),\quad\pi=\mu|_{\mathcal B}.
 \tag{SSL1}
\]
Fix a nonzero deterministic \(w\in\ell^1(H;[0,\infty))\). Define the bounded sources and their original second moments by
\[
 U=\sum_{x\in H}w_x\sigma_x,\qquad
 Q=\frac{U-\theta U}{2},\qquad S=\frac{U+\theta U}{2},\qquad
 z=E_\mu Q^2,\qquad V_+=E_\mu S^2.
 \tag{SSL2}
\]
The notation \(V_+\) is deliberate: PSB1 uses V for \(E U^2\), which is a different quantity. Here \(E Q=E S=0\). Moreover \(0<z\le V_+<\infty\). To see strict positivity without a limiting hypothesis, choose x with \(w_x>0\). Given its full complement, Q is a constant plus \(w_x\sigma_x/2\); the one-site DLR variance is at least \(\nu=\operatorname{sech}^2(6\beta_c)\). Thus \(z\ge\nu w_x^2/4>0\). Finally \(V_+-z=E(U\theta U)\ge0\), by nonnegative two-point functions and absolute summability.

The actual full-spin source tilt and its plane likelihood are
\[
 d\mu_w=\frac{Q^2}{z}\,d\mu,\qquad
 R_{\rm full}:=\frac{d(\mu_w|_{\mathcal B})}{d\pi}
 =\frac{E(Q^2\mid\mathcal B)}{z}
 =\frac{v_w}{2z},\qquad v_w=\operatorname{Var}(U\mid\mathcal B).
 \tag{SSL3}
\]
The last equality is the inherited original full-plane conditional-iid theorem IF1–3, used in PSB2–3 and FCS. It follows by expanding the square and using the equal conditional means and independence of U and its reflection. For l1 w, uniform source truncation transfers that finite-source identity, including conditional second moments. The finite-observation estimates below use the actual \(Q^2/z\) tilt directly; they do not assume that this tilted spin measure is ferromagnetic.

For a plane site i put
\[
 G(x,i)=E_\mu\sigma_x\sigma_i,\qquad
 b_i=\sum_{x\in H}w_xG(x,i)=E(S\sigma_i),\qquad
 \tau_i=
 \begin{cases}
 b_i^2\log(e\sqrt{V_+}/b_i),&b_i>0,\\
 0,&b_i=0.
 \end{cases}
 \tag{SSL4}
\]
Reflection gives the displayed equality for b_i. Positivity and Cauchy–Schwarz give \(0\le b_i\le\sqrt{V_+}\), so the logarithm is at least one. The zero convention agrees with the limit. For finite \(A\subset P\), write \(\tau_A=\sum_{i\in A}\tau_i\).

The main finite-set bound is
\[
 \boxed{\quad
 \operatorname{Var}_\mu E(Q^2\mid\sigma_A)\le25V_+\tau_A,\qquad
 \chi^2(\mu_w|_{\sigma_A}\,\|\,\mu|_{\sigma_A})
 \le\frac{25V_+\tau_A}{z^2}.
 \quad}
 \tag{SSL5}
\]
There is also a real MGF and every-fixed-Lp budget. A deterministic adaptive query tree has the variance bound with \(\tau_A\) replaced by its **original-law expected cumulative cost**. A second, whole-record clipping argument improves the variance budget to \(16V_+\mathfrak c\log(eV_+/\mathfrak c)\) when \(0<\mathfrak c=E_\mu\sum_{j\le T}b_{i_j}^2\le V_+\). The zero-cost case is zero. Expected and pathwise budgets have different exponential consequences. A countable-complement version bounds the loss from a finite window to the complete plane, using \(\sum_{i\notin A}b_i^2\). No H2 or Gaussian hypothesis is needed through §8; under H2, the resulting sufficient expected-query condition is \(a^{2\Delta}E_\mu T_a\to0\).

## 2. Reflection-centered conditional exponential bounds

The finite external inputs are Ding–Song–Sun [Theorem 1.1 and Corollary 1.3](https://arxiv.org/html/2107.09243v3). On a finite graph with nonnegative pair couplings, the theorem compares arbitrary signed common fields g and nonnegative increments h, permitting infinite pins when \(\min(|g_v|,h_v)<\infty\). The corollary and finite ferromagnetic association imply, for every compatible signed field including fixed pins,
\[
 0\le\operatorname{Cov}_{\mu_\Lambda^g}(\sigma_x,\sigma_y)
 \le G_\Lambda(x,y).
 \tag{SSL6}
\]
These inputs apply at \(\beta_c\). They do not assert monotonicity in the scalar size of an arbitrary signed field. The following integration is the already used signed-source DSS template of WC28, with reflection retaining its centered starting point after plane observations.

First take finite w and a symmetric finite free box \(\Lambda=\theta\Lambda\) containing its source, a fixed finite plane set B and a pattern \(\eta\in\{-1,1\}^B\). Add the finite signed field tQ while imposing this pattern. If \(q_x\) denotes Q's numerical coefficient, the absolute-coefficient source is exactly S. Therefore SSL6 gives
\[
 \operatorname{Var}_{\Lambda,B=\eta,tQ}(Q)
 \le\sum_{x,y}|q_xq_y|G_\Lambda(x,y)
 =E_{\mu_\Lambda}S^2=:V_{+,\Lambda}.
 \tag{SSL7}
\]
Both the nonnegative lower covariance bound and the upper bound enter this absolute-coefficient estimate. It is not an arbitrary signed-source Loewner comparison.

Reflection fixes every plane spin and the conditioning event, whereas \(Q\circ\theta=-Q\). At t=0 the conditional mean of Q is thus zero. For
\(L_\Lambda(t)=\log E_{\mu_\Lambda}(e^{tQ}\mid\sigma_B=\eta)\),
finite differentiation and integration yield
\[
 L_\Lambda(0)=L_\Lambda'(0)=0,\quad
 L_\Lambda''(t)\le V_{+,\Lambda},\quad
 L_\Lambda(t)=t^2\int_0^1(1-u)L_\Lambda''(ut)\,du
 \le t^2V_{+,\Lambda}/2.
 \tag{SSL8}
\]
The same bound holds for negative t. SSL7 at t=0 also bounds the conditional second moment by \(V_{+,\Lambda}\).

Here are the complete passages to the original state. Every finite pattern has probability at least \(\epsilon^{|B|}\), with \(\epsilon=(1+e^{12\beta_c})^{-1}\): the full-complement one-site probability has this lower bound, which survives conditioning on a smaller previous record and multiplication along the pattern. Fix w, B, eta and t first. Numerators for the conditional second moment and MGF are bounded cylinder expectations; their positive denominators and \(V_{+,\Lambda}\) converge in free exhaustion. Next, for l1 w, truncate the upper source on increasing finite sets and always reflect the same truncation. Both Q and S then converge uniformly over spins, so their conditional second moments and fixed-t exponentials converge under every fixed finite pattern. Their original second moments converge as well. Consequently, for **every** such pattern,
\[
 \boxed{\quad
 E(Q\mid\sigma_B=\eta)=0,\qquad
 0\le s(B,\eta):=E(Q^2\mid\sigma_B=\eta)\le V_+,\qquad
 E(e^{tQ}\mid\sigma_B=\eta)\le e^{t^2V_+/2}.
 \quad}
 \tag{SSL9}
\]
Each pattern has a canonical conditional ratio, so there is no exceptional finite-history version to choose. No arbitrary infinite signed-field Gibbs law or growing-pattern/volume interchange occurs. For a fixed source, exhausting the plane and using bounded conditional-expectation convergence also gives \(0\le E(Q^2\mid\mathcal B)\le V_+\) almost surely. This interval is sufficient below; the prior PSB interval has its own, different normalization.

## 3. One additional pin: monotone coupling and a clipped square

Keep finite w and a symmetric finite free box for the moment. Compare the original measures conditioned on \((\sigma_B=\eta,\sigma_i=+1)\) and \((\sigma_B=\eta,\sigma_i=-1)\), where \(i\in P\setminus B\). There is a coordinatewise ordered coupling \(\sigma^+\ge\sigma^-\).

A finite construction pays this assertion even with mixed common pins. On the unfixed coordinates, update the same site with the same uniform number in both heat-bath chains. The conditional plus probability is increasing in every neighboring spin and in the changed boundary spin because all pair couplings are nonnegative; the other pinned values are identical in the two chains. Starting from ordered extremes preserves order. Each marginal chain is finite, irreducible and aperiodic, since all remaining one-site probabilities are strictly between zero and one, and has the desired conditional Gibbs measure as its stationary law. A convergent subsequence of joint laws consequently gives the claimed ordered coupling. This is a probability construction in the proof, not a simulated chain.

The full DSS theorem, with the common mixed pins as g and the single new pin as h, gives the same source of influence as SPI6–8:
\[
 0\le E\sigma_x^+-E\sigma_x^-\le2G_\Lambda(x,i).
 \tag{SSL10}
\]
The sites carrying infinite values in g and h are disjoint; the comparison uses the same zero-field free graph. In the ordered coupling,
\[
 E|Q(\sigma^+)-Q(\sigma^-)|
 \le\frac12\sum_{x\in H}w_x
       [E(\sigma_x^+-\sigma_x^-)+E(\sigma_{\theta x}^+-\sigma_{\theta x}^-)]
 \le2b_{i,\Lambda}.
 \tag{SSL11}
\]
The two coupled measures here are conditioned original Gibbs laws. The quadratic source tilt is used only when taking the likelihood later.

For L>0, let \(\varphi_L(q)=\min(q^2,L^2)\). It is globally \(2L\)-Lipschitz. SSL9 and the exponential Markov inequality give, under either conditional law,
\[
 P(|Q|>r)\le2e^{-r^2/(2V_{+,\Lambda})},\qquad
 E[Q^2-\varphi_L(Q)]
 =\int_{L^2}^{\infty}P(Q^2>u)\,du
 \le4V_{+,\Lambda}e^{-L^2/(2V_{+,\Lambda})}.
 \tag{SSL12}
\]
The two tails and SSL11 imply
\[
 |E(Q^2\mid B=\eta,i=+)-E(Q^2\mid B=\eta,i=-)|
 \le4Lb_{i,\Lambda}+8V_{+,\Lambda}e^{-L^2/(2V_{+,\Lambda})}.
\]
For fixed finite source, pattern and L, first pass only these bounded-spin expectations to free volume using the positive pattern denominators. Then pass paired l1 truncations as in §2. This proves, in the original state,
\[
 |d_i s(B,\eta)|\le4Lb_i+8V_+e^{-L^2/(2V_+)}
 \qquad(L>0).
 \tag{SSL13}
\]
The proof requires no infinite coupling or connectivity-event limit.

When \(b_i>0\), choose \(L=\sqrt{2V_+\log(e\sqrt{V_+}/b_i)}\). The first term in SSL13 is \(4\sqrt2\,b_i\sqrt{V_+}\sqrt{\log(e\sqrt{V_+}/b_i)}\); the second is \((8/e)b_i\sqrt{V_+}\). Since the logarithm is at least one, \(4\sqrt2<6\) and \(8/e<4\) give
\[
 \boxed{\quad
 |d_i s(B,\eta)|\le
 \omega_i:=10b_i\sqrt{V_+}\sqrt{\log(e\sqrt{V_+}/b_i)}
 =10\sqrt{V_+\tau_i}.
 \quad}
 \tag{SSL14}
\]
If \(b_i=0\), let L tend to infinity in SSL13 to obtain \(d_i s=0\), and set \(\omega_i=0\). Thus the bound holds under every previous finite plane pattern, with a cost depending only on the original source and site.

For later use, the scalar function \(x^2\log(e\sqrt V/x)\), with value zero at x=0, is increasing on \([0,\sqrt V]\):
\[
 \frac{d}{dx}\{x^2\log(e\sqrt V/x)\}
 =x[2\log(e\sqrt V/x)-1]\ge x
 \quad(0<x\le\sqrt V).
 \tag{SSL15}
\]
In particular \(0\le\tau_i\le V_+\). The clipping estimate is a sufficient cost; no optimality of its logarithm is asserted.

## 4. Deterministic observations and the actual source divergences

Order a deterministic finite \(A=\{i_1,\ldots,i_n\}\). Put
\[
 \mathcal F_j=\sigma(\sigma_{i_1},\ldots,\sigma_{i_j}),\qquad
 s_j=E(Q^2\mid\mathcal F_j),\qquad
 p_j=E(\sigma_{i_j}\mid\mathcal F_{j-1}).
 \tag{SSL16}
\]
Here \(s_0=z\), \(0\le s_j\le V_+\), and the process is an exact martingale of a raw second moment. Reflection makes the corresponding conditional Q mean zero at every history; there is no conditional-variance drift to subtract. Binary conditioning gives
\[
 s_j-s_{j-1}=\frac{d_j}{2}(\sigma_{i_j}-p_j),\qquad
 E[(s_j-s_{j-1})^2\mid\mathcal F_{j-1}]
 =\frac{(1-p_j^2)d_j^2}{4}\le25V_+\tau_{i_j}.
 \tag{SSL17}
\]
Orthogonality proves the variance part of SSL5. Empty A has \(s_A=z\) and cost zero.

The conditional interval length of an increment is \(|d_j|\le\omega_{i_j}\). A centered variable in an interval of length omega has log MGF at most \(t^2\omega^2/8\): every exponential tilt has variance at most \(\omega^2/4\), and twice integrating the second derivative proves the bound for all real t. Conditional iteration therefore gives, with \(C_A=25V_+\tau_A\),
\[
 E e^{t(s_A-z)}\le e^{t^2C_A/2},\qquad
 P(|s_A-z|>r)\le2e^{-r^2/(2C_A)},\qquad
 E|s_A-z|^p\le p\,2^{p/2}\Gamma(p/2)C_A^{p/2}.
 \tag{SSL18}
\]
The last two formulas apply when \(C_A>0\), with \(1\le p<\infty\); zero cost gives equality to zero. The sharper second moment remains SSL5. These are all fixed p, not constants uniform in p.

Let \(\rho_A\) and \(\rho_{w,A}\) be the laws of the observed record under \(\mu\) and \(\mu_w\). Testing bounded record functions proves exactly
\[
 r_A:=\frac{d\rho_{w,A}}{d\rho_A}=\frac{s_A}{z}
 =E_\pi(R_{\rm full}\mid\mathcal F_A),\qquad
 0\le r_A\le K_w:=V_+/z,\qquad E_{\rho_A}r_A=1.
 \tag{SSL19}
\]
This is the PSB18 finite-record likelihood identity applied to its actual source. In particular \(s_A=E(v_w/2\mid\mathcal F_A)\); it is not \(\operatorname{Var}(U\mid\mathcal F_A)\).

Direct integration gives
\[
 \begin{split}
 \chi_A^2&:=\chi^2(\rho_{w,A}\|\rho_A)
       =E_{\rho_A}(r_A-1)^2\le\frac{25V_+\tau_A}{z^2},\\
 d_A&:=\|\rho_{w,A}-\rho_A\|_{\rm TV}
       =\tfrac12E_{\rho_A}|r_A-1|
       \le\frac{5\sqrt{V_+\tau_A}}{2z},\\
 D(\rho_{w,A}\|\rho_A)&=E_{\rho_A}[r_A\log r_A]\le\chi_A^2.
 \end{split}
 \tag{SSL20}
\]
The entropy inequality follows from \(\log r\le r-1\), with \(0\log0=0\), and normalization. The TV identity also equals the supremum difference over all measurable record observables \(0\le W\le1\), by taking the positive and negative parts of \(r_A-1\).

In the original physical response normalization,
\[
 B_W=-\operatorname{Cov}_\pi(v_w,W)
     =2z[E_\mu W-E_{\mu_w}W],\qquad
 \boxed{\ |B_W|\le5\sqrt{V_+\tau_A}\ }\quad
 (0\le W\le1,\ W\text{ measurable from }\sigma_A).
 \tag{SSL21}
\]
This is an absolute bound on the genuine source response. No sign for every bounded W or membership in the positive even-polynomial cone is assumed. The likelihood optimization and divergence identities are prior Bayes facts, already explicit in PSB; the new estimate pays their finite-record cost.

## 5. Finite deterministic adaptive query trees

A deterministic query tree chooses either to stop or to query a new site of P from its previous finite record of chosen sites and observed signs. The tree, including all location rules, is fixed before the spins. Repeated queries can be removed because their answers are already known. First assume depth at most n; the resulting tree and the union of possible queried sites are finite.

Each reachable history is exactly the event fixing its queried spins to the recorded pattern. Indeed those answers reproduce its earlier deterministic choices inductively; the choices impose no further spin condition. Such an event has positive probability by finite energy and is invariant under reflection, which fixes the entire plane. Thus SSL9 and SSL14 apply to every live node. Include the locations, signs and stopping symbol in the filtration; after stopping pad the record with the same symbol.

Let T be the number of queries and define
\[
 s_j=E(Q^2\mid\mathcal F_j),\qquad
 \Gamma_j=\sum_{k\le j}\mathbf1_{\{k\le T\}}\tau_{i_k}.
 \tag{SSL22}
\]
The cost for the next site is predictable. On a live history the increment is SSL17 with that site's cost; after stopping it is zero. Consequently
\[
 \boxed{\quad
 \operatorname{Var}_\mu(s_T)\le25V_+E_\mu\Gamma_T.
 \quad}
 \tag{SSL23}
\]
The expectation in this budget is under the **original** law, equivalently its original plane/record marginal. It is not a source-tilted expectation. The factor 25 follows from the square of SSL14 divided by four at each node, not a sum of full-complement conditional variances.

There is a separate pathwise statement. For every real t, the conditional bounded-range estimate makes
\[
 Z_j=\exp\{t(s_j-z)-\tfrac12t^2(25V_+)\Gamma_j\}
 \quad\text{a positive supermartingale with }E Z_j\le1.
 \tag{SSL24}
\]
If \(\Gamma_T\le B\) on every possible path (or almost surely) for a deterministic constant B, then
\[
 E e^{t(s_T-z)}\le e^{t^2(25V_+B)/2}.
 \tag{SSL25}
\]
The same tail and fixed-moment formulas as SSL18 hold with \(C=25V_+B\). A depth-N tree permits \(B=N\sup_{i\in P}\tau_i\le NV_+\), although a smaller path budget may be available. An expected cost alone cannot replace B in this exponential argument.

Write \(\rho_T,\rho_{w,T}\) for the original and tilted terminal-record laws. The exact same bounded-function test as SSL19 yields
\[
 r_T=\frac{d\rho_{w,T}}{d\rho_T}=\frac{s_T}{z}.
 \tag{SSL26}
\]
Therefore SSL20–21 hold with \(\tau_A\) replaced by \(E_\mu\Gamma_T\), using SSL23. The pointwise interval \(0\le r_T\le K_w\) also survives. These statements cover every bounded terminal decoder; no predetermined geometric set is required.

## 6. Almost surely finite stopping and an integrable expected budget

Now permit a deterministic binary query tree with no fixed depth bound. For the per-site logarithmic budget require
\[
 \mu(T<\infty)=1,\qquad
 E_\mu\Gamma_T<\infty,\qquad
 \Gamma_T=\sum_{j=1}^{T}\tau_{i_j}.
 \tag{SSL27}
\]
Every finite history remains a finite pin event; there are countably many finite histories and terminal leaves. At stage n stop the record at \(T\wedge n\), and let \(s_n=E(Q^2\mid\mathcal F_n)\) as above. On a terminal leaf reached at m, \(s_n=s_T\) for every \(n\ge m\), where \(s_T\) is that leaf's conditional second moment. The bound \(0\le s_n,s_T\le V_+\) gives bounded convergence in every finite Lp, in particular L². Thus \(E s_T=z\) and
\[
 \operatorname{Var}(s_T)=\lim_{n\to\infty}\operatorname{Var}(s_n)
 \le25V_+\lim_{n\to\infty}E_\mu\Gamma_{T\wedge n}
 =25V_+E_\mu\Gamma_T.
 \tag{SSL28}
\]
The last equality is monotone convergence of the nonnegative costs. No unproved optional interchange or uniform geometric mixing enters.

The terminal record is a countable-valued random variable. For each terminal leaf C, \(s_T=\mu(Q^2\mathbf1_C)/\mu(C)\). Summing these identities against a bounded function of the record proves that s_T is its true conditional second moment. Since \(\mu_w\ll\mu\), the tree also stops \(\mu_w\)-almost surely, and
\[
 \frac{d\rho_{w,T}}{d\rho_T}=\frac{s_T}{z},\qquad
 0\le r_T\le K_w,\qquad
 \chi_T^2\le\frac{25V_+E_\mu\Gamma_T}{z^2},\quad
 d_T\le\frac{5\sqrt{V_+E_\mu\Gamma_T}}{2z}.
 \tag{SSL29}
\]
Forward entropy and the absolute response bound follow exactly as before. The conditions in SSL27 are about the actual original law. The stronger condition \(E_\mu T<\infty\) is sufficient for both, since \(0\le\tau_i\le V_+\); it is not necessary for the cost-based theorem. The next section instead assumes integrability of the smaller square-attachment cost and proves its own bound.

For clarity about moments obtained from an expected budget alone, set
\[
 \alpha=\frac{25V_+E_\mu\Gamma_T}{z^2},\qquad
 M_w=\max\{1,K_w-1\}.
\]
Then the exact mean-one likelihood and its interval give
\[
 E_{\rho_T}|r_T-1|^p\le
 \begin{cases}
 \alpha^{p/2},&1\le p\le2,\\
 M_w^{p-2}\alpha,&2<p<\infty.
 \end{cases}
 \tag{SSL30}
\]
This is L² contraction followed by bounded interpolation; the same two formulas hold with any valid upper bound for \(\chi_T^2\) in place of alpha. They do not give the same square-root expected-budget norm for every p>2. If the whole stopped path has a deterministic cost bound B, SSL25 additionally passes from \(T\wedge n\) by bounded convergence and does give the stronger all-fixed-p budget. Otherwise that Gaussian-shaped MGF estimate has not been proved.

Neither \(s_T-z\) nor \(r_T-1\) is generally symmetric in law. Reflection centers Q, not its centered square. The even-series/cosh identity used for the odd predictor in SPI17 is not applied here.

## 7. Whole-record clipping: a smaller expected budget

There is a useful improvement over optimizing the clipping level separately at every site. Let the record be a deterministic finite set, a finite-depth deterministic tree, or an almost surely finite deterministic stopping tree. In the last case assume only the following cost condition for this section:
\[
 \mu(T<\infty)=1,\qquad
 B_T=\sum_{j\le T}b_{i_j}^2,\qquad
 \mathfrak c_T=E_\mu B_T<\infty .
 \tag{SSL31}
\]
A fixed set is the special case \(B_T=\sum_{i\in A}b_i^2\). Integrability of the per-site logarithmic cost in SSL27 is not needed here. Finite original expected query count is sufficient for SSL31, since \(b_i^2\le V_+\). The terminal likelihood and its interval are still SSL26/29: their proofs require only almost sure finite stopping, not the previous integrability assumption.

Fix a single L>0 for the whole record, and write
\[
 \begin{split}
 s_T&=s_{L,T}+h_{L,T},\\
 s_{L,T}&=E(\varphi_L(Q)\mid\mathcal F_T),\\
 h_{L,T}&=E(Q^2-\varphi_L(Q)\mid\mathcal F_T)
       \in[0,\epsilon_L],\qquad
 \epsilon_L=4V_+e^{-L^2/(2V_+)} .
 \end{split}
 \tag{SSL32}
\]
The residual bound holds at every terminal leaf by SSL9/12, since the leaf is one finite pin pattern. It also holds at every finite prefix. Reflection centers Q under these patterns, which is the reason the same subGaussian tail budget is available throughout the tree.

The coupling in §3, before adding the square's tails, gives a clipped conditional-mean jump at site i of at most \(4Lb_i\). Apply the exact binary martingale identity to the bounded random variable \(\varphi_L(Q)\). For finite depth the variance of its terminal conditional expectation is at most one fourth the expected sum of these squared jumps. For unbounded stopping, pass from \(T\wedge n\) by bounded convergence of the clipped conditional expectations and monotone convergence of the costs. Thus
\[
 \operatorname{Var}(s_{L,T})\le4L^2\mathfrak c_T,\qquad
 \|s_T-z\|_2
 \le2L\sqrt{\mathfrak c_T}+\frac{\epsilon_L}{2}.
 \tag{SSL33}
\]
The second term follows because a variable in \([0,\epsilon_L]\) has variance at most \(\epsilon_L^2/4\), and the centered sum in SSL32 obeys the L² triangle inequality. No independence between the clipped part and the residual is used.

If \(0<\mathfrak c_T\le V_+\), choose
\(L^2=V_+\log(eV_+/\mathfrak c_T)\). The second term in SSL33 is then \(2\sqrt{V_+\mathfrak c_T/e}\), while the first is \(2\sqrt{V_+\mathfrak c_T\log(eV_+/\mathfrak c_T)}\). Since the logarithm is at least one,
\[
 \boxed{\quad
 \operatorname{Var}(s_T)
 \le16V_+\mathfrak c_T\log(eV_+/\mathfrak c_T).
 \quad}
 \tag{SSL34}
\]
When \(\mathfrak c_T=0\), SSL33 followed by \(L\to\infty\) proves \(s_T=z\) almost surely. SSL33 remains valid for all finite \(\mathfrak c_T\); the optimized expression SSL34 is asserted only in its stated interval. In particular no logarithm with an inappropriate negative value is used for a large budget.

Put \(J_T=V_+\mathfrak c_T\log(eV_+/\mathfrak c_T)\) in that interval, with value zero at zero. The actual likelihood identities give the improved bounds
\[
 \chi_T^2\le\frac{16J_T}{z^2},\qquad
 d_T\le\frac{2\sqrt{J_T}}{z},\qquad
 D(\rho_{w,T}\|\rho_T)\le\chi_T^2,\qquad
 \sup_{0\le W\le1}|B_W|\le4\sqrt{J_T}.
 \tag{SSL35}
\]
Every W here is measurable from the terminal record. The Lp interpolation SSL30 applies with \(16J_T/z^2\). If both expected costs are finite, the variance is also bounded by the minimum of SSL28 and SSL34, and by the elementary bound \(z(V_+-z)\) from \(0\le s_T\le V_+\), \(E s_T=z\). These inequalities keep the two costs distinct.

A genuine exponential estimate requires a pathwise budget. Suppose \(B_T\le\bar c\) almost surely for a deterministic \(0<\bar c\le V_+\). The clipped martingale has subGaussian proxy \(4L^2\bar c\), by conditional bounded ranges. The centered residual \(h_{L,T}-E h_{L,T}\), without any independence assumption, has proxy \(\epsilon_L^2/4\). Cauchy–Schwarz at parameters 2t therefore gives
\[
 E e^{t(s_T-z)}
 \le\exp\left\{\frac{t^2}{2}
         \left(8L^2\bar c+\frac{\epsilon_L^2}{2}\right)\right\}.
 \tag{SSL36}
\]
For an unbounded tree this follows first for \(T\wedge n\), then by bounded convergence. Taking \(L^2=V_+\log(eV_+/\bar c)\), and using \(8+8/e\le16\), yields
\[
 \boxed{\quad
 E e^{t(s_T-z)}
 \le\exp\left\{\frac{t^2}{2}\,
         16V_+\bar c\log(eV_+/\bar c)\right\}
 \quad(t\in\mathbb R).
 \quad}
 \tag{SSL37}
\]
Zero pathwise budget gives \(s_T=z\). The tails and every-fixed-Lp bound of SSL18 hold with this proxy; divide by z for the centered likelihood. A larger \(\bar c\) still permits the unoptimized SSL36. An expected value \(\mathfrak c_T\) cannot be substituted for \(\bar c\) in this MGF assertion.

This optimization improves the mesh condition because
\[
 x\longmapsto x\log(eV/x)\ \text{is increasing on }[0,V],
 \qquad
 x\log(eV/x)\longrightarrow0\quad(x\downarrow0).
 \tag{SSL38}
\]
For \(0<x<V\) the derivative is \(\log(V/x)\ge0\); the zero endpoint follows by the elementary limit \(x\log(1/x)\to0\). Optimizing once at the total square-attachment cost avoids a separate mesh logarithm for each observed site.

## 8. A finite window and its countable plane complement

There is a different use of the same argument: approximating the complete tilted plane law, without stopping the reveal after finitely many queries. Fix a finite deterministic \(A\subset P\), and assume
\[
 c_{\rm out}=\sum_{i\in P\setminus A}b_i^2<\infty,\qquad
 s_P=E(Q^2\mid\mathcal B),\qquad
 s_A=E(Q^2\mid\sigma_A).
 \tag{SSL39}
\]
No assertion of this summability is made for an arbitrary source without a further input. Under H2 it is paid below.

Enumerate \(P\setminus A\) without repetitions. After observing A, reveal the first n sites in that enumeration. At every finite stage and every initial A-pattern, the clipped conditional martingale has jump range at most \(4Lb_i\), so its conditional variance and MGF have proxies bounded by \(4L^2\sum_{i\notin A}b_i^2\). Its bounded martingale limit is \(E(\varphi_L(Q)\mid\mathcal B)\), because these finite sigma-fields generate the full plane. There are only finitely many A-patterns, all positive. Therefore this passage can be made in each conditional probability space, giving a simultaneous almost-sure version for the fixed A and source.

For the same enumeration, every conditional expectation of \(Q^2-\varphi_L(Q)\) lies in \([0,\epsilon_L]\). Bounded martingale convergence proves
\[
 h_P:=E(Q^2-\varphi_L(Q)\mid\mathcal B)\in[0,\epsilon_L],
 \qquad
 h_A:=E(Q^2-\varphi_L(Q)\mid\sigma_A)
     =E(h_P\mid\sigma_A).
\]
Conditionally on A, \(h_P-h_A\) has mean zero, interval length \(\epsilon_L\), and L² norm at most \(\epsilon_L/2\). Hence the proofs of SSL33 and SSL36 apply to \(s_P-s_A\), now conditionally on A, with \(c_{\rm out}\) as a deterministic pathwise budget. In particular, if \(0<c_{\rm out}\le V_+\), and
\(J_{\rm out}=V_+c_{\rm out}\log(eV_+/c_{\rm out})\),
\[
 \boxed{\quad
 E[(s_P-s_A)^2\mid\sigma_A]\le16J_{\rm out},\qquad
 E[e^{t(s_P-s_A)}\mid\sigma_A]\le e^{t^2(16J_{\rm out})/2}.
 \quad}
 \tag{SSL40}
\]
Zero cost gives equality \(s_P=s_A\); larger finite cost permits the unoptimized analogues of SSL33/36. No assertion of almost sure finite stopping is used here. The limit is an ordinary countable conditional-expectation limit, not an infinite signed-field construction or an interchange with the scaling mesh.

Write \(\pi_w=\mu_w|_{\mathcal B}\), \(R_P=s_P/z\) and \(R_A=s_A/z\). Define a probability measure on the whole plane by
\[
 \widehat\pi_{w,A}(d\sigma_P)=R_A(\sigma_A)\,\pi(d\sigma_P).
 \tag{SSL41}
\]
Its A-marginal is the true source A-marginal; conditionally on A its outside law is the original conditional plane law. Such a conditional law exists on the countable spin product space and, for finite A, is also given explicitly by the positive cylinder ratios. This is a precise reconstruction from the source window law and the original outside kernel; it is not a change in either of the two physical laws being compared.

Because both measures have the displayed densities with respect to the original plane law,
\[
 \|\pi_w-\widehat\pi_{w,A}\|_{\rm TV}
 =\tfrac12E_\pi|R_P-R_A|
 \le\frac{2\sqrt{J_{\rm out}}}{z}.
 \tag{SSL42}
\]
All-fixed-Lp bounds for \(R_P-R_A\) follow from SSL40/18. The associated exact information loss is
\[
 \begin{split}
 &\chi^2(\pi_w\|\pi)
 -\chi^2(\mu_w|_{\sigma_A}\,\|\,\mu|_{\sigma_A})\\
 &\hspace{1cm}=E_\pi[(R_P-R_A)^2]
 =\frac{\|s_P-s_A\|_2^2}{z^2}
 \le\frac{16J_{\rm out}}{z^2}.
 \end{split}
 \tag{SSL43}
\]
To verify the equality, use \(R_A=E(R_P\mid\sigma_A)\): the difference \(R_P-R_A\) is orthogonal to \(R_A-1\). These chi-square divergences use the original law as reference. SSL43 is not a claim about \(\chi^2(\pi_w\|\widehat\pi_{w,A})\), which has a different denominator. Triangle inequality also gives \(0\le d_{\rm full}-d_A\le\|\pi_w-\widehat\pi_{w,A}\|_{\rm TV}\), since \(d_A=\|\widehat\pi_{w,A}-\pi\|_{\rm TV}\) and conditional expectation contracts L1.

## 9. H2 consequences: sparse records and a growing reconstruction window

For the scaling statements assume the original H2 with fixed \(c>0\), \(1/2<\Delta<1\), and all positive real meshes:
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 E[\Phi_a(f)\Phi_a(g)]\longrightarrow
 \mathcal Q(f,g)=\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv
 \quad(f,g\in C_c^\infty(\mathbb R^3;\mathbb R)).
 \tag{SSL44}
\]
Fix a nonzero nonnegative \(f\in C_c^\infty(H)\), with positive distance from P, and use \(w_{a,x}=ca^{3-\Delta}f(ax)\). It is a nonzero finite source for every sufficiently small real a. All source-dependent quantities above receive the index a. H2 gives
\[
 z_a\longrightarrow z_*=\tfrac12[\mathcal Q(f,f)-\mathcal Q(f,\theta f)]>0,\qquad
 V_{+,a}\longrightarrow V_*=\tfrac12[\mathcal Q(f,f)+\mathcal Q(f,\theta f)]>0.
 \tag{SSL45}
\]
Indeed \(|u-v|<|u-\theta v|\) for \(u,v\in H\). The difference of the two kernels is strictly positive on a positive-measure subset where f is positive. The bulk diagonal is integrable since \(2\Delta<3\), and the reflected term is separated. This proves positivity and finiteness without G. In particular \(z_a,V_{+,a}\) stay between positive constants, and \(K_{w_a}=V_{+,a}/z_a\) stays bounded.

The already proved BS7–8/16 and WC23–26 yield, uniformly over all plane i and sufficiently small real a,
\[
 b_{i,a}\le C_fa^\Delta(1+|ai|)^{-2\Delta}
 \le C_fa^\Delta.
 \tag{SSL46}
\]
These are inherited fixed-c, all-real-mesh estimates. They are not obtained by putting a plane source into a bulk test envelope.

### 9.1 Deterministic sets and finite-depth adaptive trees

Let the deterministic observation set have at most \(N_a\) sites, or let the deterministic query tree have depth at most \(N_a\), with all choices fixed before the spins. The sites and rules may vary arbitrarily with a. Define
\[
 \eta_a=N_a a^{2\Delta},\qquad
 \Psi(\eta)=
 \begin{cases}
 \eta\log(e/\eta),&0<\eta\le1,\\
 0,&\eta=0.
 \end{cases}
 \tag{SSL47}
\]
The pathwise square-attachment cost is at most \(C_f^2\eta_a\). Choose a fixed \(\eta_0>0\) small enough that this upper bound is below a uniform lower bound on \(V_{+,a}\) whenever \(\eta_a\le\eta_0\). SSL38 and bounded \(V_{+,a}\) then imply
\(V_{+,a}\bar c_a\log(eV_{+,a}/\bar c_a)\le C'_f\Psi(\eta_a)\).
This monotonicity step is necessary: an individual b_i has no positive lower bound that could otherwise control its logarithm.

For \(\eta_a\le\eta_0\), SSL35/37 give
\[
 \begin{split}
 \chi_a^2,\ D(\rho_{w,a}\|\rho_a)&\le C_f\Psi(\eta_a),\\
 d_a,\ \sup_{0\le W\le1}|B_W|&\le C_f\sqrt{\Psi(\eta_a)},\\
 \|r_a-1\|_p&\le C_{f,p}\sqrt{\Psi(\eta_a)}
       \quad(1\le p<\infty),\\
 E_{\rho_a}e^{t(r_a-1)}&\le
       \exp\{C_f t^2\Psi(\eta_a)\}\quad(t\in\mathbb R).
 \end{split}
 \tag{SSL48}
\]
The supremum covers all terminal-record-measurable bounded tests, including nonlinear and mesh-dependent ones. Thus \(N_a a^{2\Delta}\to0\) suffices for indistinguishability of the original and actual source record laws. No extra \(\log(1/a)\) factor is required in that sufficient condition.

### 9.2 Almost surely finite trees with only an expected-query budget

Suppose instead that at each mesh the deterministic tree stops \(\mu\)-almost surely and \(E_\mu T_a<\infty\). Set
\[
 \eta_a=a^{2\Delta}E_\mu T_a .
 \tag{SSL49}
\]
SSL46 bounds the original-law expected square cost by \(C_f^2\eta_a\). For sufficiently small \(\eta_a\), the expected-budget result SSL35 therefore proves
\[
 \chi_a^2,\ D(\rho_{w,a}\|\rho_a)\le C_f\Psi(\eta_a),\qquad
 d_a,\ \sup_{0\le W\le1}|B_W|\le C_f\sqrt{\Psi(\eta_a)},
 \tag{SSL50}
\]
and the likelihood's uniform interval gives
\[
 \|r_a-1\|_p\le
 \begin{cases}
 C_{f,p}\sqrt{\Psi(\eta_a)},&1\le p\le2,\\
 C_{f,p}\Psi(\eta_a)^{1/p},&2<p<\infty.
 \end{cases}
 \tag{SSL51}
\]
Consequently \(a^{2\Delta}E_\mu T_a\to0\) suffices for every stated divergence, response and fixed-Lp quantity to vanish. The expectation is under the original law. An MGF with expected count substituted into SSL48 is not asserted.

Conversely, if these record laws had \(\liminf_{a\downarrow0}d_a\ge\delta>0\), then necessarily
\[
 \liminf_{a\downarrow0}a^{2\Delta}E_\mu T_a
 \ge c(f,\delta)>0.
 \tag{SSL52}
\]
For proof, choose \(0<\eta_\delta\le\eta_0\) with \(C_f\sqrt{\Psi(\eta_\delta)}<\delta/4\). The increasing function \(\Psi\) and SSL50 exclude \(\eta_a\le\eta_\delta\) at all sufficiently small meshes, because then \(d_a<\delta/4\), whereas the assumed lower limit gives \(d_a\ge\delta/2\). A positive bounded-response floor has the same necessary cost by SSL21's exact normalization and the two-sided bounds on \(z_a\). This is a necessary observation budget; it does not prove such a floor or its attainability.

The per-site weighted estimate remains separately available. SSL15 and SSL46 imply
\[
 \sup_i\tau_{i,a}\le C_fa^{2\Delta}\log(e/a).
 \tag{SSL53}
\]
Indeed replace each b_i by \(C_fa^\Delta\le\sqrt{V_{+,a}}\) for small a inside the increasing function of SSL15, then use an upper bound on \(V_{+,a}\). The original sums of actual \(\tau_i\), and their true pathwise MGF, can be compared with the new total-cost estimate when the queried geometry is known. SSL53 is not used to weaken the sufficient condition in SSL48/50.

### 9.3 A polynomially growing physical window reconstructs the full source plane law

For \(R\ge1\), let \(A_{a,R}=\{i\in P:|ai|\le R\}\), a finite deterministic set. SSL46 pays the complement summability by a two-dimensional count:
\[
 c_{{\rm out},a,R}
 \le C_f a^{2\Delta}\!
      \sum_{|ai|>R}(1+|ai|)^{-4\Delta}
 \le C'_f a^{2\Delta-2}R^{2-4\Delta}.
 \tag{SSL54}
\]
For completeness, take dyadic annuli \(2^kR<|ai|\le2^{k+1}R\), k≥0, and \(0<a\le1\). The number of lattice plane points in such an annulus is at most a constant times \(a^{-2}(2^kR)^2\), by enclosing it in a square. On it the kernel is at most \((2^kR)^{-4\Delta}\). Summing the resulting geometric series \(2^{k(2-4\Delta)}\) is legitimate exactly because \(\Delta>1/2\). This proves SSL54 for every real R≥1 and a≤1, including the boundary convention at |ai|=R.

Choose a fixed exponent
\[
 r>\frac{1-\Delta}{2\Delta-1},\qquad
 R_a=a^{-r},\qquad
 \gamma=2\Delta-2+r(4\Delta-2)>0,\qquad
 A_a=A_{a,R_a}.
 \tag{SSL55}
\]
Then \(c_{{\rm out},a,R_a}\le C_fa^\gamma\), so SSL40–43, with the same monotonicity used above, prove
\[
 \begin{split}
 E_\pi[(R_{{\rm full},a}-R_{A_a,a})^2]
 &=\chi^2(\pi_{w_a}\|\pi)
   -\chi^2(\mu_{w_a}|_{\sigma_{A_a}}\,\|\,\mu|_{\sigma_{A_a}})
 \le C_{f,r}a^\gamma\log(e/a),\\
 \|\pi_{w_a}-R_{A_a,a}\pi\|_{\rm TV}
 &\le C_{f,r}a^{\gamma/2}\sqrt{\log(e/a)},\\
 \|R_{{\rm full},a}-R_{A_a,a}\|_p
 &\le C_{f,r,p}a^{\gamma/2}\sqrt{\log(e/a)}
       \quad(1\le p<\infty).
 \end{split}
 \tag{SSL56}
\]
For the Lp line use the conditional MGF in SSL40 and the fixed-p tail integration in SSL18, then divide by \(z_a\). This supplies a quantitative all-real-mesh window beyond the prior fixed-source martingale convergence. It uses the true source window marginal with the original conditional outside law. It does not imply recovery from a fixed macroscopic radius, recovery of nonlinear information from a continuum trace, or a nonzero full-plane response.

All scaling assertions are pointwise applications at each real mesh with uniform constants. They require no simultaneous probability-one event over an uncountable set of meshes. Within the countable-plane argument a is fixed until the entire conditional-expectation passage is completed; only the proved numerical bound is then applied as a tends to zero.

## 10. Prior ownership and scope of this continuation

PSB3 and PSB18–20 already identify the actual \(Q^2/z\) source's plane and finite-window likelihoods, their conditional-expectation martingales and fixed-source convergence. WC28 already obtains signed-source exponential bounds by integrating DSS covariance control. SPI6–18 give the genuine single-spin hard-pin influence, binary reveal identity and bounded-range proof. DR's adaptive bookkeeping concerns a different physical-fold membership record. These predecessors keep their original attribution. The physical full-plane conditional-iid result used to identify \(v_w/(2z)\) is the original IF theorem, not an independence assertion about the source-tilted state.

The present continuation combines those established inputs with the reflection-centered quadratic source, the one-pin clipped-square estimate SSL13–14, and explicit costs for its actual likelihood in deterministic and stopped adaptive records. Optimizing a single clipping level at the total expected square-attachment cost yields SSL34; the countable-complement version yields SSL40–43 and the quantitative growing window SSL56. Root proposed the original quadratic-likelihood route, its adaptive extension, the whole-record optimization and the complement/reconstruction interface; audit_response independently hand-checked and wrote their complete formation proofs. No new noncontributor review is recorded in this candidate.

The no-H2 formulas and H2 consequences are separated. Standard DSS, monotone coupling, conditional expectation, martingale orthogonality and likelihood identities are not claimed as new general methods. The bounded actual overlap read covered PSB1–275, WC's adopted source-field/MGF and relevant noisy-observation passages, DR's finite/adaptive membership reveals, and the complete newly accepted SPI object. These reads did not supply this same clipped-square likelihood cost, optimized stopped original-law budget and quantitative whole-plane reconstruction bound. This describes the read objects, not a repository-wide or historical priority search. Peer intake titles and reports are not used to prove absence of related results or as unexamined premises. Exact source read scopes and identities are in the handoff.

The theorem concerns a fixed nonnegative upper source at a time and deterministic query rules using actual plane spins. No external random seed is required or claimed. The tilt is the original physical \(Q^2/z\) law, not an independent current/replica prior, a chosen source-conditioned random domain or an artificially resampled physical plane. The two likelihood costs are sufficient bounds, with no asserted optimal logarithmic rate or matching discrimination-attainability result.

The source means in SPI034 and the quadratic likelihood here answer different questions. Nonzero mean prediction at SPI's observation count is not a lower bound for this likelihood's distinguishability. This manuscript gives no complete-plane response floor, Gaussian contradiction, H2 proof, pure-power normalization theorem, full real-mesh field construction, all Schwartz mixed-moment limit, non-Gaussianity, full OS/clustering or full Möbius/special-conformal covariance. The original target remains OPEN. All mathematics here is by hand; no mathematical program, simulation, CAS or sampling run was used.
