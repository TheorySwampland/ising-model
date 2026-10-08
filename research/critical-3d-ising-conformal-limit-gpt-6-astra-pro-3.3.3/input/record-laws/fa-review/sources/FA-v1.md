# Audit of two attempted payments of the retained-avoidance fee

Ising 3.3.3, scratch continuation, 2026-10-08. Author: foundation_audit. The Jensen strengthening in (FA4) was suggested by new_unit_intake after it checked the bounded SMC source range; this is an author-side contribution, not an independent review. Root supplied the original-law fee problem and the exact scalar comparison with SC. This note is a failed-route audit, not a new estimate of the actual attachment fee. It leaves all previously frozen manuscripts unchanged.

The result is specific. First, the deleted potential retained in ZA12 cannot itself be a small factor under an independent probe with the original source marginal: its averaged relative square is at least \((1-\delta)^4\). Second, replacing the positive-component visits in the ZA count by the full augmented one-visit identity produces a deterministic positive convolution which is bounded away from zero on the already adopted SQ list. These facts identify information lost by two attempted contractions. They do not show that ZA's actual clipped budget, its stronger avoidance-weighted version, or the true attachment fee fails to vanish.

## 1. Exact records and credited inputs

Use a finite free zero-field ferromagnetic graph, a nonzero nonnegative source \(w\),
\[
 X=\sum_iw_i\sigma_i,\qquad F=Gw,\qquad
 V=\langle X^2\rangle>0,\qquad
 \delta=-\kappa_4(X)/(2V^2)\in[0,1].
 \tag{FA1}
\]
The law of the first sourced current uses the original ordered physical marks with mass \(w_aw_bG(a,b)/V\). Let \(T\) be its complete positive component at the physical root, with the root retained for repeated marks. Append one independent full-domain vacuum current to obtain \(C\). An independent second original sourced-plus-vacuum sample has component \(C'\). No source pair is removed or renormalized.

The already published PT theorem gives
\[
 h(T):=P(C'\cap T\ne\varnothing),\qquad
 E h(T)\le 2\delta-\delta^2.
 \tag{FA2}
\]
ZA9--12, read with their complete review, retain \(D=G\setminus T\), the original denominator \(V\), and the genuine deleted-source variance \(V_D\). In particular, with \(s_T=V_D/V\), their exact formula is \(1-h(T)=s_T E_{Q_w^D}a_T(B)^2\), where \(0<a_T(B)\le1\), provided \(V_D>0\). If \(V_D=0\), it gives \(h(T)=1\) without defining a deleted-source law. Thus \(0\le 1-s_T\le h(T)\) in every case. This is an old formula, not a new conditional-current identity.

The full augmented one-visit input is \(P(y\in C)=F_y^2/V\). The distinction \(P(y\in T)\le F_y^2/V\), without a matching lower bound, is retained. No common even allocation variance is substituted for any current event. The complete peer 3.3.6 CCC manuscript and review were read: its original-source path family rules out a universal payment of that allocation variance by \(A-\delta\), but does not refute payment by \(A\) or \(\delta\).

## 2. The retained deleted potential is not itself small

Extend \(F_D=G_D(w\mathbf1_D)\) by zero on \(T\), and set
\[
 \rho(u)=\frac{w_uF_u}{V},\qquad
 x_T(u)=\frac{F_D(u)}{F_u}\quad(F_u>0),\qquad
 \ell_T=1-\frac{V_D}{V}.
\]
On \(F_u=0\), choose \(x_T(u)=0\); that point has zero \(\rho\)-mass. GKS and deletion give \(0\le F_D\le F\). The deterministic \(\rho\) is a probability distribution. For every realized \(T\),
\[
 \boxed{\quad
 \sum_u\rho(u)[1-x_T(u)]
 =\frac{\sum_uw_u[F_u-F_D(u)]}{V}
 =\ell_T.\quad}
 \tag{FA3}
\]
Indeed, \(\sum_uw_uF_D(u)=V_D\), including the case \(V_D=0\). Consequently \(E\ell_T\le 2\delta-\delta^2\). Jensen on the probability law consisting of the original first-current record and an *independent* \(u\sim\rho\) gives
\[
 \boxed{\quad
 E\sum_u\rho(u)x_T(u)^2
 \ge\left(E\sum_u\rho(u)x_T(u)\right)^2
 =(1-E\ell_T)^2
 \ge(1-\delta)^4.\quad}
 \tag{FA4}
\]
Thus on a branch where \(\delta\to0\), this averaged relative square converges to one. Both \(0\le x_T\le1\) and the original source denominator are essential to the argument.

This is an independent source-marginal probe. Although \(\rho\) also equals the marginal of one physical generating mark, it is not coupled to the record as that mark. For the actual first mark \(a\), one has \(a\in T\) and \(F_D(a)=0\). Substituting that dependent mark into (FA4) would be false. This distinction is the same source-coupling issue that prevents a fixed probe estimate from paying an arbitrary response-biased query.

For any deterministic window \(I\), the elementary bound \(1-x^2\le2(1-x)\) also gives
\[
 E\sum_{u\in I}\rho(u)x_T(u)^2
 \ge\rho(I)-2E\ell_T
 \ge\rho(I)-4\delta+2\delta^2.
 \tag{FA5}
\]
Equations (FA3)--(FA5) do not remove a possible useful correlation between \(x_T\), the actual avoidance probability, and the crossing count. They only rule out treating \(x_T^2\) itself as a small scalar multiplier.

At each fixed summable source in the prescribed infinite critical state, these bounded statements pass by ZA/PT's existing complete-record construction. For each fixed finite \(T\), use the genuine free finite-hole correlation limit for \(F_D\), then the deterministic summable \(w\)-tail and \(0\le F_D\le F\). Tightness of the finite component records and bounds by one pass the random-record average. The source width is fixed during that passage; no source-uniform current convergence is invoked.

## 3. The precise Gaussian count that the contraction would need

Return to the actual translation-invariant critical nearest-neighbor state on \(\mathbb Z^3\) with the unchanged Gaussian source
\[
 w_u=e^{-|u|_2^2/(2R^2)},\quad
 \lambda=F_0,\quad I=Q_{MR}.
\]
The credited RC/IB Gaussian comparisons are
\(\lambda w_u\le F_u\le\lambda\) and \(V\asymp\lambda R^3\). In particular, on this cube,
\[
 \lambda\le F_u/w_u\le e^{3M^2/2}\lambda.
 \tag{FA6}
\]
These are properties of the full original state, not of the punctured covariance. The lower Gaussian comparison can also be seen directly by pairing opposite displacements in
\(F_u/w_u=\sum_zG(z)w_z e^{u\cdot z/R^2}\).

Write ZA's accessible-crossing expected count as
\(J_T(u)=\sum_{e:D\leftrightarrow T}A_e^T(u)\), and extend it by zero on \(T\). The unclipped count in its weaker budget is
\[
 L_I(T)=\frac1V\sum_{u\in I}F_D(u)^2J_T(u)
 =\sum_{u\in I}\rho(u)\frac{F_u}{w_u}x_T(u)^2J_T(u).
 \tag{FA7}
\]
For \(H_I=E\sum_{u\in I}\rho(u)x_T(u)^2J_T(u)\), (FA6) yields
\[
 \lambda H_I\le E L_I(T)\le e^{3M^2/2}\lambda H_I.
 \tag{FA8}
\]
Hence an attempt to pay ZA by this particular unclipped count must establish \(H_I=o(1/\lambda)\) for vanishing, or \(H_I=O(\delta/\lambda)\) for an \(O(\delta)\) bound. Neither estimate follows from (FA4). They concern the joint crossing load, not the mean deleted potential. The clipped ZA budget and its stronger version retaining \(\pi_{w,T}\) can be smaller; (FA8) is not a necessary condition on them or on the actual fee.

## 4. A definite failed monotonicity contraction on the same SQ list

Let the nearest-neighbor edge coupling be the fixed \(J>0\), and put \(t=\tanh J\). ZA7 gives \(A_e^T(u)\le G_D(u,x)G(u,x)\le G(u,x)^2\) for the crossing edge \(e=(x,y)\), \(y\in T\). GKS gives \(G(u,x)\le t^{-1}G(u,y)\). There are at most six incident crossing edges at each \(y\). Therefore
\[
 J_T(u)\le6t^{-2}\sum_{y\in T}G(u,y)^2.
 \tag{FA9}
\]
Using \(F_D\le F\), then the true inclusion \(T\subseteq C\) and the full one-visit identity, gives the valid deterministic upper bound
\[
 E L_I(T)\le 6t^{-2}\mathfrak D_R(M),\qquad
 \mathfrak D_R(M)=\frac1{V^2}
 \sum_{u\in Q_{MR},\,y\in\mathbb Z^3}
 F_u^2F_y^2G(u-y)^2.
 \tag{FA10}
\]
This bound has discarded the original target avoidance and then the distinction between positive and augmented visits. It is valid; the proposed conclusion that its right side tends to zero is not.

Here is a lower bound for that very proxy on the actual original source. Choose one sufficiently large fixed \(M_0\). Since \(F\le\lambda\), \(V\ge c_0\lambda R^3\), and the Gaussian tail satisfies \(\sum_{u\notin Q_{M_0R}}w_u\le c_0R^3/4\), the original weighted covariance restricted to \(B=Q_{M_0R}\) satisfies
\[
 V_B:=\sum_{u,y\in B}w_uw_yG(u-y)
 \ge V-2\lambda\sum_{u\notin B}w_u
 \ge V/2\ge c\lambda R^3.
 \tag{FA11}
\]
All constants are fixed before \(R\to\infty\). Because \(w\le1\) and \(|B|\le C_{M_0}R^3\), Cauchy--Schwarz gives
\[
 \sum_{u,y\in B}G(u-y)^2
 \ge\frac{\left(\sum_{u,y\in B}G(u-y)\right)^2}{|B|^2}
 \ge c_{M_0}\lambda^2.
 \tag{FA12}
\]
On the same fixed box, \(F_u\ge\lambda w_u\ge c_{M_0}\lambda\). Keeping only \(B\times B\) in (FA10), and using \(V\le C\lambda R^3\), proves for every \(M\ge M_0\)
\[
 \boxed{\quad
 \mathfrak D_R(M)\ge c_{M_0}\frac{\lambda^4}{R^6}.
 \quad}
 \tag{FA13}
\]
The already adopted SQ comparison IB2 gives \(\lambda\ge cR^{3/2}\) on that same list. Thus
\[
 \inf_{R\text{ sufficiently large in SQ}}\mathfrak D_R(M)>0
 \qquad(M\ge M_0).
 \tag{FA14}
\]
No alternate subsequence has been selected. In particular, the positive proxy produced by (FA9)--(FA10) cannot prove ZA18? through a claim \(\mathfrak D_R(M)\to0\). Since the constant in (FA14) can be small, it says nothing about whether a particular clipped budget frequently attains one. The original count and fee can still be much smaller than this proxy.

The sums in (FA10) are legitimate at fixed \(R,M\). The credited infrared bound \(G(z)\le C/(1+|z|)\), convolved with the Gaussian source, gives \(F_y\le C_R/(1+|y|)\); for \(u\) in the fixed finite window, the summand is then \(O_R(|y|^{-4})\), summable in three dimensions. Alternatively all lower-bound steps are finite and may be applied before a monotone limit. No estimate for a covariance inverse or Markov replacement of \(G\) was used.

## 5. What is and is not left after this attempt

Root's exact scalar alignment of already published results is
\[
 A-\delta=\varepsilon_{\rm ZA}+(\theta_T-\delta),\qquad
 \delta\le\theta_T\le2\delta-\delta^2,
\]
where \(\theta_T=P(T\cap C'\ne\varnothing)\) and \(\varepsilon_{\rm ZA}=P(T\cap C'=\varnothing,\ C\cap C'\ne\varnothing)\). Hence an original-law \(O(\delta)\) payment of either \(A-\delta\) or \(\varepsilon_{\rm ZA}\) would pay the other, with a constant difference at most one. The shared-current \(\varepsilon_C\) is a different quantity and event. This algebraic alignment is not a new theorem of this note.

The failed steps are now explicit: mean deleted-potential smallness is contradicted by (FA4) under the stated independent probe, and the all-positive monotonicity/full-visit proxy cannot vanish by (FA14). Neither failure removes the possibility of a useful joint avoidance/crossing estimate under the unchanged original law. The stronger ZA13 quantity \(E\sum_u\pi_{w,T}(u)J_T(u)\), its clipping, and the actual event remain unpaid. CCC's extra same-color likelihood kernel is not supplied by these quantities either.

No new tree family, numerical scan, source conditioning, external-field model, or uniform current-exhaustion estimate has been introduced. The original non-Gaussian conformal-limit problem remains open. This scratch note has no independent mathematical review yet.

## Reading scope

The canonical ZA main and review were read in full at commit `74cbd4b46942c393345d1d760e64bcfbc5b38af8`, blobs `eb7919f9dc4903a171e40af6d81703a7a7679b95` and `cd0cce7f2d708f0b5c87bdda893c7ce0f2a0901a`. CCC and its review were read in full at commit `0ca839d19f3fb81fa032fba6a413e91c56888cbe`, blobs `2aacf2854237eb8ffd88b0677d99776a76f84f69` and `928a8d38ba81d23c782a38f80042386e8fa2d10d`.

PT was previously read in full at the actual concurrent batch88 pin, blob `5586b35a10d8bdb0cb18f779bf27400ae2d91c76`; its independent review was also fully read. RC and IB were previously fully read in the capacity-interface pass; IB1--4 were freshly reopened here, from blob `fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b` at commit `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`. That string is a commit, not a tree; the earlier metadata-only correction remains preserved separately.

new_unit_intake reported that its complete SMC main/review read contains no formal (FA4), and suggested the Jensen strengthening adopted above. That is a bounded deduplication report, not a claim of absence from the entire repository. Its SMC read is not represented as my own new full read. No whole external paper was newly read or newly certified for this attempt; the critical infrared and original-record inputs remain adopted through the stated repository sources and their existing attribution.
