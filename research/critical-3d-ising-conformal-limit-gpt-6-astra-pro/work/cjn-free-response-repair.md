# Revalidated current Hessian and response bounds without Ursell coupling monotonicity

Reassessment date: 2026-10-04. Baseline: `1840897ac3b1bbfa3254aeeddf0844a6f51a7b25`. This is a reconstruction and dependency repair of the predecessor's [current Hessian proof](../../critical-3d-ising-conformal-limit/work/current-hessian-bound.md) and [adaptive dilution theorem](../../critical-3d-ising-conformal-limit/work/thermal-stability.md), not a newly discovered general correlation inequality. It repairs the finite conclusion of [sparse-bond-response.md](sparse-bond-response.md) with its original constant 16. It does **not** establish monotonicity of a fourth cumulant under weakening or deletion.

The [source record](../input/sources/reassessment-2026-10-04.json) separates three assertions: the refuted CJN constrained auxiliary inequality (43), the unrefuted but currently proof-gapped coupling-monotonicity assertion (7), and the independent alternating Ursell signs (6). The new [checker](../checks/check_cjn_free_repair.py) does not assume the coupling-monotonicity assertion. Current claim status is governed by [research-plan.json](../input/research-plan.json), not by historical source-status language in preserved notes.

## 1. Finite current identities

Work on a finite graph with distinct-endpoint edges, free boundary, zero field and finite nonnegative pair couplings. Set

\[
 w_K(n)=\prod_e K_e^{n_e}/n_e!,\qquad
 Z^A=\sum_{\partial n=A}w_K(n),\qquad Z=Z^\varnothing,
 \qquad G(x,y)=Z^{xy}/Z.
\]

Source labels mean symmetric differences, so `xx` is empty. A vertex is connected to itself even when isolated. Correlations on an induced complement are recomputed with free boundary and set to zero if a marked endpoint is absent. All finite current multiplicities are summed, never truncated.

The finite switching lemma, for a function of the summed current, is

\[
 \sum_{\partial n=A\triangle rs,\,\partial m=\varnothing}
 w(n)w(m)F(n+m)\mathbf1_{r\leftrightarrow s}
 =\sum_{\partial n=A,\,\partial m=rs}w(n)w(m)F(n+m).       \tag{1}
\]

For e={a,b}, subtraction of the connected switched contribution gives

\[
 Z^2\partial_eG(x,y)
 =\sum_{\partial n=xy\triangle ab,\,\partial m=\varnothing}
 w(n)w(m)\mathbf1_{x\not\leftrightarrow y}.              \tag{2}
\]

For f={c,d} at K_f>0, let C_x be the component of x in n+m. The marked-edge occupation identity is

\[
 {1\over Z^2}\sum_{\partial n=xa,\,\partial m=\varnothing}
 w(n)w(m){n_f+m_f\over K_f}\mathbf1_{c,d\in C_x}
 =G(x,c)G(a,d)+G(x,d)G(a,c).                             \tag{3}
\]

Here all marked labels may coincide except c!=d. To prove (3), remove a single f-unit from n or m using n_f w(n)/K_f=w(n-1_f). In the first case the reduced sources are xa triangle cd,empty and reinstating f puts both its endpoints in C_x precisely on {x connected c} union {x connected d}. In the second case the cd-source current forces its endpoints to connect; switching cd gives the intersection of those two events on the same reduced source sum. The union indicator plus intersection indicator equals the sum of the two single indicators. Switching xc and xd separately gives the two products on the right. At K_f=0 use the continuous finite-spin derivative extension of the expression after removing the unit.

These are standard finite switching facts. The use here is compatible with the finite Appendix A identities of Aizenman--Duminil-Copin, arXiv:1912.07973v4, not an application of their four-dimensional scaling-limit theorem.

## 2. Differentiate a component identity, not an inequality

Let T_{x,a}(S) be the total weight of internal current pairs on S with sources xa,empty whose root component is all of S. Set R=V_graph minus S and A_S=T_{x,a}(S)Z_R^2/Z^2. Root decomposition gives

\[
 \sum_{S\supset\{x,a\}} A_S=G(x,a).
\]

In (2), the x-component contains exactly one occurrence of the two edge labels a,b. Orient e so a is in that component. This gives the exact expansion

\[
 \partial_eG(x,y)=\sum_{(a,b)\in\operatorname{or}(e)}
 \sum_{x,a\in S;\,y,b\notin S} A_S G_R(y,b).             \tag{4}
\]

If x=y both sides vanish; conflicting inclusion conditions give zero terms. This convention handles repeated labels rather than silently treating all four sites as distinct.

Differentiate one term W_S=A_S G_R(y,b) with respect to f={c,d}.

* If f lies inside S, its derivative is `(derivative of T) Z_R^2 G_R(y,b)/Z^2 - 2G(c,d)W_S`. Discard only the second, nonpositive term. The first is a nonnegative current sum. Bound G_R(y,b) by G(y,b), drop the exclusions on S, and apply (3). Summing this case is at most G(y,b)[G(x,c)G(a,d)+G(x,d)G(a,c)].
* If f lies inside R, the derivative is A_S partial_f G_R(y,b)+2[G_R(c,d)-G(c,d)]W_S. GKS makes the last term nonpositive. Lebowitz bounds the first by A_S[G_R(y,c)G_R(b,d)+G_R(y,d)G_R(b,c)]. Use GKS and the root-decomposition identity to obtain G(x,a)[G(y,c)G(b,d)+G(y,d)G(b,c)].
* If f crosses between S and R, every numerator in this fixed component term is independent of K_f. Its derivative is just -2G(c,d)W_S<=0.

Consequently

\[
 \partial_f\partial_eG(x,y)\le
 \sum_{(a,b)\in\operatorname{or}(e)}\sum_{(c,d)\in\operatorname{or}(f)}
 [G(x,a)G(b,c)G(d,y)+G(x,c)G(d,a)G(b,y)].                 \tag{5}
\]

There are eight formally labelled chain terms. The finite proof extends to zero couplings by continuity. No monotonicity of a connected four-point function, derivative of a comparison inequality, or arbitrary-field statement is used.

For a fixed nonnegative source M=sum_x w_x sigma_x, put V=E M^2 and F_i=E(M sigma_i). Contracting (5) with w_xw_y gives, for e={i,j}, f={k,l},

\[
 \boxed{\partial_f\partial_e V\le2P_{ef},\qquad
 P_{ef}=F_iF_kG_{jl}+F_iF_lG_{jk}+F_jF_kG_{il}+F_jF_lG_{ik}.} \tag{6}
\]

The same-edge identity is sharper:

\[
 \boxed{\partial_e^2V=-2G_{ij}Q_e\le0,\qquad
 Q_e=\partial_e V=\operatorname{Cov}(M^2,\sigma_i\sigma_j).} \tag{7}
\]

It follows directly from (sigma_i sigma_j)^2=1 and GKS. At a weaker coupling vector K'<=K, all nonnegative G and F factors in (6) are bounded by the original ones. This is two-point GKS, not fourth-cumulant monotonicity.

## 3. The preserved sparse-bond conclusion has the same constant

Keep the original source, vertices and couplings. Let D contain the selected edge endpoints, 0<=a_e<=K_e, k=max_i sum_{e incident i}a_e,

\[
 C=(G_{ij}^2)_{D\times D},\quad B=\|C\|_{op},\quad A=\sum_{i\in D}F_i^4,
 \quad D_4=3V^2-E M^4.
\]

The sourced-plus-sourceless root-component probability q(S), with the original same-source endpoint mixture, obeys the finite switching consequences

\[
 Vq(i\in S)=F_i^2,\quad Vq(i,j\in S)\le2G_{ij}F_iF_j,
 \quad E_q(V-V^S)=D_4/(2V).                              \tag{8}
\]

Here V^S is the source variance in the actual induced complement, not a source truncation in the original law. Let eta_e indicate incidence with S and independently select edges with Bernoulli probabilities p_e. Write K_e(theta)=K_e-(1-theta)a_e eta_e xi_e. Fully isolating S removes at least as many bonds and retains independent source spins there, so

\[
 V-V^S\ge V_1-V_0+\sum_{i\in S}w_i^2.
\]

The exact integral identity V_1-V_0=V_1'-int_0^1 theta V_theta'' dtheta, followed by (6)-(7), bounds the loss from below by

\[
 \sum_e a_e\eta_e\xi_e Q_e
 -\sum_{e\ne f}a_ea_f\eta_e\eta_f\xi_e\xi_f P_{ef}.       \tag{9}
\]

The latter sum is ordered. The factor two in (6) cancels int theta=1/2; the diagonal Hessian is discarded before averaging, so it introduces no order-p cost. With R_{ef}=sum_{x in e,y in f}F_xG_{xy}F_y, (8) and endpoint union bounds give

\[
 \boxed{D_4\ge 2\sum_iw_i^2F_i^2
  +2\sum_e p_ea_e\max(F_i^2,F_j^2)Q_e
  -4\sum_{e\ne f}p_ep_fa_ea_fP_{ef}R_{ef}.}              \tag{10}
\]

For clarity the unchanged compression is recorded. Write r_i=F_i^2, d_i=sum_{e incident i}a_e, and A_a for the symmetric amplitude adjacency matrix. Four-term Cauchy--Schwarz and endpoint summation give

\[
 \sum_{e,f}a_ea_fR_{ef}^2\le4(dr)^TC(dr)\le4k^2BA,
\]
\[
 \sum_{e,f}a_ea_fP_{ef}^2\le4(A_ar)^TC(A_ar)\le4k^2BA.
\]

C is a covariance matrix of independent-replica overlaps and ||A_a||<=k. Hence sum_{e!=f}a_ea_fP_{ef}R_{ef}<=4k^2BA. At p_e=p this proves

\[
 \boxed{D_4\ge2\sum_iw_i^2F_i^2+2p\mathcal E-16p^2k^2BA,
 \quad\mathcal E=\sum_e a_e\max(F_i^2,F_j^2)Q_e,
 \quad 0\le p\le1.}                                    \tag{11}
\]

The old certificate, endpoint optimizer and multi-affine deterministic rounding therefore survive. Only the old CJN-based proof of its Hessian lemma is replaced. No volume-dependent Taylor remainder appears. The constant 16 is not newly optimized and was already obtainable from the predecessor's current argument. Empty profiles and zero endpoint potentials cause no division problem in (10)-(11).

## 4. A stronger inherited instantaneous rate, without a source-potential floor

The predecessor already improved a common selector to a clipped source-dependent selector. The argument is repeated to make this reusable rather than restarting the recent window sequence.

Take nonnegative rate weights beta_e on positive-coupling selected edges, and define

\[
 R=\sum_e\beta_eQ_e,\quad\lambda=\max_e\beta_e/K_e,
 \quad S_{ef}=\sum_{i\in e,j\in f}G_{ij},\quad
 \mathcal Q=\sum_{e,f}\beta_e\beta_f S_{ef}^2.
\]

If all rates vanish, R=0. Otherwise lambda>0. Let F_e=max_{i in e}F_i and use the unnormalized component measure Vq. Its incidence moments are at least F_e^2 and at most 2F_eF_fS_{ef}. Choose amplitude beta_e/lambda and selector p_e=min(1,s/F_e^2) for an arbitrary s>0; set p_e=1 when F_e=0, in which case Q_e=0. Use (6)<=2F_eF_f S_{ef}. The same integral proof gives

\[
 D_4\ge{2\over\lambda}\sum_e\beta_eQ_e\min(F_e^2,s)
          -{4s^2\mathcal Q\over\lambda^2}.
\]

Where F_e^2<s, the linear-term loss obeys Q_e(s-F_e^2)<=2F_e^2(s-F_e^2)<=s^2/2. Thus

\[
 D_4\ge {2sR\over\lambda}
 -{s^2\over\lambda^2}[\lambda\sum_e\beta_e+4\mathcal Q].
\]

The parameter s has no upper restriction because the probabilities were clipped. Optimizing it proves

\[
 \boxed{R^2\le D_4\left[\lambda\sum_e\beta_e+4\mathcal Q\right].} \tag{12}
\]

This is the predecessor's adaptive theorem with its original constant, now checked independently. For bounded selected degree d, beta_e<=beta_*, and K_e>=k_0, its denominator is bounded by a constant times beta_*^2 |D| max_i sum_j G_{ij}^2. Indeed S_{ef}^2<=4sum_{i in e,j in f}G_{ij}^2 and each vertex belongs to at most d selected edges. It is a square-root-in-D4 instantaneous thermal-rate bound, not a theorem identifying any nonzero critical response.

Along a weakening path the valid integrand in (12) contains D_4(K(t)). Replacing it by D_4(K(0)) is exactly the separate monotonicity step still missing. The repaired Hessian does not supply that replacement. The same caution applies to many-deletion budgets, signed sandwiches and the recent original-defect thermal windows. Their exact definitions and algebra remain preserved as conditional implications.

## 5. Reproduction and scope

The checker independently reproduces the CJN auxiliary witness using all 3^7 assignments, with constrained counts (1,0) and unconstrained counts (1,3). The implied violation concerns Proposition 2 (43), not Theorem 1. It also directly enumerates seven spin models with cyclic, disconnected, heterogeneous and zero-source regions; checks all indexed Hessians including repeated labels; and computes (3) from a separate double-current support/parity enumeration.

For that last calculation, a total current edge is grouped into zero, positive even, and odd multiplicity. At t=tanh K its summed weights are (1,2t^2/(1-t^2),2t/(1-t^2)); the marked total-count weights are (0,4t/(1-t^2),2(1+t^2)/(1-t^2)). Component factors implement the exact labeled-current splitting. No current cutoff or floating spectral test is used. The report records 409 occupation identities, 1,803 indexed Hessian checks, 100 source Hessians, 35 sparse and 13 adaptive certificates. Rational upper bounds for the bubble norm and rate/coupling ratios weaken certificates only in the safe direction.

These computations corroborate the all-finite-graph component proof; they do not prove the general inequalities by enumeration, establish CJN monotonicity, certify all historical scripts, or produce a positive critical fourth defect. There was no independent-agent or proof-assistant verification. The separate [reassessment](reassessment-2026-10-04.md) explains the route change, the thermal-scale diagnostic, and why repairing this dependency is substantive progress but not completion of the original target.
