# Complete nonlinear response controlled by the Binder defect alone

2026-10-08 UTC, research batch 13. Author: root. This is a new combination of the independently reviewed [complete posterior strength window](posterior-strength-window.md) and [same-SQ native Binder floor](native-capacity-progress.md). The general native capacity method is credited to the upstream sources in the latter paper. It changes neither the source nor the scale sequence. A separate non-author review of this combination is required before adoption; the original conformal-limit problem is unsolved.

## 1. Exact experiments and claim

In the prescribed infinite critical free Ising state on \(\mathbb Z^3\), use the retained integer SB/SQ radii \(R\), and set

\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
\quad W_R=\sum_xw_R(x),
\]
\[
F_R=Gw_R,\quad\lambda_R=F_R(0),\quad V_R=EX_R^2,
\quad\delta_R=-\frac{\kappa_4(X_R)}{2V_R^2},\quad L_R=1+\log R.
\tag{BF1}
\]

For \(s_i=\alpha w_R(i)/\lambda_R\), the Gaussian record consists of every coordinate \(Y_i=\sqrt{s_i}\sigma_i+Z_i\), with independent standard Gaussian noise. The erasure record consists of every independent flag \(\xi_i\) of success probability \(\pi_i=s_i/(1+s_i)\), together with the spin when the flag is one. Let

\[
\Delta_G=P_G-q_G,\qquad \Delta_E=P_E-Q_{1,E}.
\tag{BF2}
\]

Here \(P_G\) and \(P_E\) are squared \(L^2\) norms of the complete conditional mean of \(X_R\). The Gaussian benchmark \(q_G\) is its projection energy on the full closed linear span of the Gaussian coordinates. The erasure benchmark \(Q_{1,E}\) allows arbitrary coefficients depending on the full mask, with linear dependence on the revealed spins. These are precisely the benchmarks of PC/PT/SW. Both gaps are nonnegative and are complete nonlinear prediction gains, not fixed-degree truncations.

**Theorem BF.** There are constants \(C,R_0\), depending only on the retained source and SQ constants, such that for every retained \(R\ge R_0\) and **every** strength in the nonempty interval

\[
\boxed{\qquad
\sqrt{L_R}\,R^{-2/3}\le\alpha\le R^{-1/6}/L_R,
\qquad}
\tag{BF3}
\]

one has

\[
\boxed{\qquad
0\le\frac{\Delta_G}{\alpha^3V_R}\le C\delta_R^{2/3},
\qquad
0\le\frac{\Delta_E}{\alpha^3V_R}\le C\delta_R^{2/3}.
\qquad}
\tag{BF4}
\]

The constants and the threshold are uniform over the whole displayed interval and independent of the value of \(\delta_R\). In particular the deterministic schedule

\[
\alpha_R^*=R^{-1/3}L_R^{-1/2}
\tag{BF5}
\]

lies in this interval for all sufficiently large selected radii. No strength is chosen using an unknown Binder defect.

## 2. Proof of the new combination

The reviewed SW theorem states that, for a fixed sufficiently small \(a>0\) and all \(0<\alpha\le a/(3\sqrt{L_R})\),

\[
\frac{\Delta_G}{\alpha^3V_R}
\le C\{\delta_R^{2/3}+\alpha^2L_R^2\},
\]
\[
\frac{\Delta_E}{\alpha^3V_R}
\le C\left\{\delta_R^{2/3}+\alpha^2L_R^2+
\frac{\sqrt{L_R}}{\alpha R}\right\}.
\tag{BF6}
\]

For large \(R\), the upper endpoint in BF3 is smaller than \(a/(3\sqrt{L_R})\), since their ratio is \((3/a)R^{-1/6}/\sqrt{L_R}\to0\). Its lower endpoint does not exceed its upper endpoint, because their ratio is \(L_R^{3/2}R^{-1/2}\to0\). Every allowed strength therefore satisfies the hypotheses of BF6.

The same-SQ native theorem proves, for the very same source,

\[
\delta_R\ge c\chi_R^{1/3}/R\ge c'R^{-1/2},
\quad\hbox{and hence}\quad R^{-1/3}\le C\delta_R^{2/3}.
\tag{BF7}
\]

The upper and lower endpoints in BF3 separately give

\[
\alpha^2L_R^2\le R^{-1/3},\qquad
\frac{\sqrt{L_R}}{\alpha R}\le R^{-1/3}.
\]

Substitution in BF6 and then BF7 proves BF4. All inequalities hold on one fixed eventual tail of the original sequence. There is no intersection with a Gaussianizing, regular-variation, planar, or separately selected sequence.

To check BF5 explicitly, its ratio to the lower endpoint is \(R^{1/3}/L_R\to\infty\), and the upper endpoint divided by it is \(R^{1/6}/\sqrt{L_R}\to\infty\). At that schedule the two errors in BF6 are both \(L_RR^{-2/3}\), which are even \(o(\delta_R^{2/3})\) by BF7. The proof of the full uniform interval does not need this smaller-error fact.

The finite-volume and countable-observation limits have already been taken, at each fixed \(R,\alpha\), in the two input theorems. The native theorem passes finite-box second and fourth moments; the posterior theorem passes densities, conditional means, and closed linear projections. No infinite current-event limit or exchange of the source-scale and outer-volume limits is added by this algebraic combination.

## 3. Consequences and limitations

On any strength schedule in BF3, a vanishing Binder defect forces the complete normalized Gaussian and erasure gains to vanish. Conversely, if one of those gains is bounded below by \(g>0\) along an eventual tail of this same sequence, then

\[
\delta_R\ge(g/C)^{3/2}
\tag{BF8}
\]

there. A positive limsup gain gives only a positive Binder limsup, with the corresponding quantifier. Such an independent positive gain is not proved here.

The result closes the full posterior **upper** reduction within BF3. It does not establish a positive fourth amplitude, equality of the two posterior laws, sufficiency of a smoothed record, fixed positive-strength decay, or an all-real-scale theorem. The known polynomial floor in BF7 still permits \(\delta_R\to0\).

There is also a separate fixed-degree consequence. For every fixed \(m\ge2\), every fixed \(0<\gamma<2/3\), and all sufficiently small positive strengths, [OP14](fixed-odd-positive-source-audit.md) and BF7 give

\[
0\le\frac{\mathcal Q_{\le2m-1}-\mathcal Q_{\le1}}
{\alpha^3V_R}\le C_{m,\gamma}\delta_R^\gamma.
\tag{BF9}
\]

Indeed \(R^{-1}\le C\delta_R^2\le C\delta_R^\gamma\). The previously reviewed cubic/quintic cases retain exponent \(2/3\). Their all-small-strength range is larger than BF3, while their constants are not uniform in degree. BF4 is obtained from the amplified Gaussian tail and complete channel comparison, not by summing BF9. The pure higher-order Ursell sign input of OP is not needed for BF4.

Original fixed pure-power normalization, full-mesh field convergence with all Schwartz moments, a non-Gaussian limiting law, the OS properties and complete Möbius covariance remain separate unresolved parts of [the original problem](../input/problem.md).
