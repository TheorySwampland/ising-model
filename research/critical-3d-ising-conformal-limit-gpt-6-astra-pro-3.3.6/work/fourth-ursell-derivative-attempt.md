# Fourth-Ursell thermal derivative: what follows directly and what remains

Unit: Ising 3.3.6. Finite-scope attempt following the [CJN source audit](../msg/cjn-ursell-source-note.md). Author/developer: query. Independent review: root, PASS for MA1–11 and the stated scope; see [review](../msg/fourth-ursell-derivative-attempt-review.md). No claim of a general derivative-sign proof or counterexample.

The [thermal source decomposition](source-cumulant-thermal-decomposition.md) would benefit from
\[
D_XU_4(i,j,k,l)\le0,\qquad
X=\sum_xw_x\sigma_x,\quad w_x\ge0.
\tag{MA1}
\]
This note checks the repeated-observation cases directly and records the exact additional inequality needed by the standard current representation for four distinct observations. It also isolates why restricting the disputed combinatorial induction to its generated constraints requires a new invariant, not merely a change of wording.

## Repeated observations require only GKS

Work on a finite graph at zero field with nonnegative pair couplings. Write \(G_{xy}=\langle\sigma_x\sigma_y\rangle\). The tilt by \(\exp(\lambda X^2)\) adds
\[
J_{xy}(\lambda)=J_{xy}+2\lambda w_xw_y,\qquad x<y,
\tag{MA2}
\]
and an irrelevant diagonal constant. It remains ferromagnetic for \(\lambda\ge0\).

The identities \(\sigma_x^2=1\) and the definition of the fourth Ursell function give the complete repeated-label list:
\[
\begin{array}{c|c}
\text{formal multiplicities}&-U_4\\ \hline
4&2\\
31:\ (a,a,a,b)&2G_{ab}\\
22:\ (a,a,b,b)&2G_{ab}^2\\
211:\ (a,a,b,c)&2G_{ab}G_{ac}.
\end{array}
\tag{MA3}
\]
For every bond \(xy\), GKS gives
\[
\partial_{J_{xy}}G_{ab}
=\operatorname{Cov}(\sigma_a\sigma_b,\sigma_x\sigma_y)\ge0.
\tag{MA4}
\]
All factors in (MA3) are nonnegative. The product rule therefore proves that every entry in its right column is nondecreasing under every nonnegative coupling direction, including (MA2). Thus (MA1) holds for every observation list with a repeated physical site, independently of CJN monotonicity. In the all-equal case the derivative is zero.

These are identities for formal derivative positions, so coincidences between source sites \(x,y\) and observation sites cause no additional exception. The remaining derivative-sign problem is specifically the case of four pairwise distinct observation sites.

## The current identity gives an exact missing comparison

For four distinct sites \(a,b,c,d\), choose the pairing \(ab\mid cd\). Let
\[
Z_\varnothing=\sum_{\partial n=\varnothing}w_J(n),\qquad
w_J(n)=\prod_e\frac{J_e^{n(e)}}{n(e)!}.
\tag{MA5}
\]
Let \(\mathcal A\) be the event that all four marked sites belong to one component of the union of two currents. Define the unnormalized quantity
\[
N(J)=
\sum_{\substack{\partial n_1=\{a,b\}\\
                \partial n_2=\{c,d\}}}
w_J(n_1)w_J(n_2)\,\mathbf1_{\mathcal A(n_1+n_2)}.
\tag{MA6}
\]
The standard four-point switching identity is
\[
-U_4(a,b,c,d)=\frac{2N(J)}{Z_\varnothing(J)^2}.
\tag{MA7}
\]
Here the denominator is the vacuum-current partition function; it is not the product of the two sourced partition functions. Equivalently, when those partitions are nonzero, the right side is
\(2G_{ab}G_{cd}\mathbb P^{ab,cd}(\mathcal A)\).
This is the already-used four-point identity in the thermal manuscript; see Aizenman–Duminil-Copin, [arXiv:1912.07973](https://arxiv.org/abs/1912.07973), the random-current four-point formula.

Ordinary differentiation of (MA7), using
\(\partial_{J_e}Z_\varnothing=Z_\varnothing G_e\), gives
\[
\partial_{J_e}(-U_4)
=\frac{2}{Z_\varnothing^2}
\left(\partial_{J_e}N-2G_eN\right).
\tag{MA8}
\]
For \(J_e>0\) and \(N>0\), define the two-current law conditioned on \(\mathcal A\) directly by the summands of (MA6), normalized by \(N\). Then
\[
\frac{\partial_{J_e}N}{N}
=\frac{\mathbb E_J^{ab,cd}
[n_1(e)+n_2(e)\mid\mathcal A]}{J_e}.
\tag{MA9}
\]
Consequently the desired bondwise derivative sign is equivalent to
\[
\mathbb E_J^{ab,cd}
[n_1(e)+n_2(e)\mid\mathcal A]\ \ge\ 2J_eG_e.
\tag{MA10}
\]
The right side is the mean total occupancy of edge \(e\) in two independent vacuum currents. Thus the missing step is a comparison between a sourced, connected conditional law and a vacuum law.

For the actual rank-one direction, the needed comparison is weaker than all the separate bond inequalities:
\[
D_X(-U_4)=\frac{2}{Z_\varnothing^2}
\sum_{x<y}2w_xw_y
\left(\partial_{J_{xy}}N-2G_{xy}N\right)\ge0.
\tag{MA11}
\]
This formula remains meaningful at zero couplings by differentiating the convergent finite-volume current series, without using the score in (MA9). If \(N=0\), its nonnegative right-neighborhood values imply that the right directional derivative of \(N\) is nonnegative. The conditioning in (MA9) is simply omitted in that case.

The nonnegativity of every current summand gives \(\partial_{J_e}N\ge0\), but it does not pay the subtraction \(2G_eN\). Likewise, GKS proves the increase of \(G_{ab}G_{cd}\), without determining the change of the separately normalized connection probability. The known positivity of \(-U_4\) is not a derivative inequality. This attempt has not proved (MA10) or the weighted inequality (MA11), and does not invoke unproved FKG or stochastic monotonicity for the sourced current law.

## A restricted-class repair needs a preserved property

The [audited counterexample](../msg/cjn-ursell-source-note.md) disproves the arbitrary-constraint proposition as written. It does not establish that the original unrestricted coefficient has the wrong sign.

In the initial different-color split of an unrestricted graph, the first constraint joins two edges incident at a vertex outside the two distinguished endpoints. The counterexample's two displayed constraints instead meet at the distinguished vertex \(u\). Thus that example alone is not a certificate that the same bad constrained instance is reached by every proposed reduction from unrestricted input.

However, the simple property “each constraint pair shares a nondistinguished vertex” is not stable under the available contractions. Suppose a current constrained pair is
\(\{xu,xb\}\), with \(x\) nondistinguished. Contracting the allowable same-color pair \(xu,xv\) replaces it by \(uv\). The transported constraint is \(\{uv,xb\}\), involving the distinguished edge and losing its original common vertex. A successful restricted-class repair must control these transported constraints, choose and justify a different elimination order, or compensate such branches globally. This syntactic observation alone neither proves a reachable sign counterexample nor rules out such a repair.

No additional graph scan was performed. The only enumeration in this audit remains the two predetermined graphs and their constrained versions. No full derivative-sign repair is supplied by this note.

## Scope and next usable target

The repeated-observation part is proved. For four distinct observations, the exact target is the normalized current comparison (MA11); proving a mere unnormalized increase would be insufficient. The competing route is a valid invariant for the actual combinatorial reduction. Neither route has been completed here.

All derivations are finite-volume and require no critical exponent or spatial decay ansatz. The repeated-label inequalities also pass to fixed-window, fixed nonnegative summable-source critical limits through their finite moment formulas. No differentiability assertion for an infinite-volume Gibbs state under arbitrary bulk perturbations is needed or made.

The source audit found a prior public version of the same auxiliary counterexample in Borgnia–Chung–Shapiro, [arXiv:2609.25348v1, Appendix A](https://arxiv.org/html/2609.25348v1). This note uses that prior only to delimit the status of the derivative sign; it does not import any other theorem from that preprint.

Review metadata: the complete nonparticipant review by root passed without mathematical revisions. Its object was the mathematical freeze 867f183bd4fc12c00bf16bcde27d5c1140ab2d124759dc019211cf64ede607d7. This final update changes only the header and this review paragraph; the proof and open comparison remain unchanged. The [review record](../msg/fourth-ursell-derivative-attempt-review.md) binds the final canonical version.
