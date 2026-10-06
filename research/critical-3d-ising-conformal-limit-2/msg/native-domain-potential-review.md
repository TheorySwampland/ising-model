# Review of native deleted-domain potential

Date: 2026-10-06. Author: Lacia, independent native-crossing review. The complete [native deleted-domain potential theorem](native-domain-potential.md), equations (1)–(20), passes this bounded analytic review. The boundary-edge calculation and finite quantile argument were reconstructed before reading the draft. The conditional native-record factorization, common-domain switching identity, native second-moment estimate, and adopted localization statement were then checked in their linked dependencies. No mathematical correction is required.

The result concerns the actual deleted-domain kernel under the original source law. It gives a localized potential quantile under the stated power and small-defect hypotheses; it does not prove attachment, intersection, or a positive fourth-defect lower bound from that quantile.

## Boundary-edge calculation

Fix the complete native record, with vertex set \(S\), and put \(D=H\setminus S\). The first current on \(D\) is sourceless, its crossing counts are independent even Poisson counts, and the second current is sourceless on all of \(H\). These are distinct domains. For \(u,x\in D\), switching only within \(D\) gives

\[
P(u\leftrightarrow x\text{ inside }D\mid r)
=G_D(u,x)G_H(u,x).
\]

Let \(e=(x,y)\), with \(y\in S\), and write \(H_0=H\setminus e\), \(t=\tanh K_e\), \(s=\operatorname{sech}K_e\). The simultaneous zero-count contribution is exactly

\[
s\,\frac{Z_{\rm cur}(H_0)}{Z_{\rm cur}(H)}
 G_D(u,x)G_{H_0}(u,x)
=\frac{s^2}{1+tG_{H_0}(x,y)}
 G_D(u,x)G_{H_0}(u,x).
\]

The first factor \(s\) comes from the independently even first-current count. The second zero count changes the second current's graph to \(H_0\), while leaving \(D\) unchanged. Replacing this factor by an unconditional independent opening probability would be incorrect.

With \(a_0=G_{H_0}(u,x)\), \(b_0=G_{H_0}(u,y)\), and \(g_0=G_{H_0}(x,y)\), subtraction leaves

\[
G_D(u,x)\frac{a_0+tb_0-(1-t^2)a_0}{1+tg_0}
=tG_D(u,x)G_H(u,y).
\]

This verifies the exact edge identity, including its coefficient, \(u=x\), zero coupling, singleton native components, and repeated source marks. No independence of the second-current edge from its interior component is assumed.

## Potential and original source average

A connection from \(u\in D\) to \(S\) has a first crossing edge whose outside endpoint is reachable from \(u\) within \(D\). Conversely, every accessible open crossing edge supplies such a connection. The union bound therefore has the stated direction:

\[
P(u\in\mathcal A\mid r)\le J_u(S).
\]

GKS gives \(G_H(u,x)\ge G_H(u,y)G_H(x,y)\), while edge monotonicity gives \(G_H(x,y)\ge t_e\). Thus \(J_u\le A_u\) with the actual factor \(G_D(u,x)\) retained. The oriented crossing edges are counted once; the equivalent boundary charge is \(d_S(x)\), at most six on the cubic lattice.

The padding \(J_u=A_u=0\) on \(S\) is necessary. The native component is contained in its augmentation, so after averaging one obtains

\[
\frac{F_u^2}{V}-Q_w(u\in S)
\le E_{Q_w}J_u(S)\le E_{Q_w}A_u(S).
\]

The endpoint normalizer remains the original \(V\); no deleted-domain source law or additional source reweighting enters. The left side is nonnegative by the actual coupling.

## Finite quantile

Write \(Z=|\mathcal A\cap I|\), \(T=EZ\), \(R=EZ^2\), and \(Q_I=E[Z\mid r]\). The pointwise conditional estimate is

\[
Q_I\le L_I+J_I,
\qquad E Q_I^2\le R.
\]

Splitting at \(L_I+J_I>T/2\), then applying Cauchy–Schwarz on that event, yields its probability at least \(T^2/(4R)\). Removing a localization failure of probability \(\epsilon\), and removing \(L_I>T/4\) by Markov's inequality, gives exactly

\[
Q_w(\mathcal L,J_I>T/4)
\ge\frac{T^2}{4R}-\epsilon-\frac{4\ell_I}{T}.
\]

For the localized mean, the same conditional inequality and
\(E[Z1_{\mathcal L^c}]\le\sqrt{R\epsilon}\) give
\(E[1_{\mathcal L}J_I]\ge T-\ell_I-\sqrt{R\epsilon}\).
Both constants and threshold directions are correct. No second moment of \(J_I\) is needed. The augmented two-visit estimate supplies the stated finite upper bound for \(R\), including coincident query vertices.

## Critical specialization and exhaustion

For fixed \(N,L\), the localized native vertex set has finitely many possibilities. Each potential uses finitely many crossing edges and roots. Free monotone convergence of \(G_{H\setminus S}\) and \(G_H\) is therefore uniform over those possibilities. Complete-record total-variation convergence passes the localized expectations and probability bounds. At limiting thresholds, using a non-strict inequality or a smaller threshold is sufficient.

The explicit upper bound for \(R\) may be substituted before taking this limit. Its convergence requires only finitely many spin correlations; no separate convergence theorem for an augmented nonlocal second moment is needed. Increasing \(L\) afterwards passes unlocalized nonnegative potential means by monotone convergence, because the native component is finite almost surely. The localization error is controlled uniformly in \(N\), but the outer-volume limit itself keeps \(N,L\) fixed.

Under the two-sided power hypothesis,

\[
T_N\asymp\chi_N=N^{3-p},\qquad R_N\le C\chi_N^2.
\]

The existing native intersection bound gives

\[
\ell_I^4\le C\delta_N N^3\chi_N^2B_N.
\]

For \(1<p<3/2\), the scale on the right apart from \(\delta_N\) is exactly \(\chi_N^4\), so \(\ell_I/\chi_N\le C\delta_N^{1/4}\). At \(p=3/2\), it is \(\chi_N^4\log(2+N)\). Hence the stronger endpoint requirement \(\delta_N\log(2+N)\to0\) is necessary for this particular deduction; Gaussian fourth-moment convergence alone does not supply it.

The order of constant selection is valid: the ratio \(T_N^2/R_N\) first supplies a uniform probability constant, a fixed large \(L\) makes the escape error smaller, and the small-defect assumption subsequently removes the native mass contribution. Without that removal, the localized mass/potential alternative remains valid throughout \(1<p\le3/2\).

## Review boundary

Large \(J_I\) means a large conditional expected count of accessible open boundary edges, summed over roots. Its count can overcount the same attachment. The argument does not reverse the union bound, replace \(G_D\) by \(G_H\), or infer a per-root or per-history lower estimate.

No capacity identification or pruning assertion is part of this reviewed theorem. In particular, no capacity defined by a pointwise positive-potential constraint is replaced by an inverse quadratic-energy formula. No simulation, finite scan, or blanket source audit was used. The original critical non-Gaussian and conformal goals remain unresolved.
