# Conditional white noise given FK geometry

Written 2026-09-29. Under a hypothetical white covariance tangent, the spin field has a stronger conditional limit: after revealing the whole FK geometry, every fixed finite collection of bulk smears still converges to Gaussian white noise, in probability over that geometry. In particular, FK geometry itself asymptotically predicts no bounded continuous function of these smears. This upgrades the marked-cluster criterion in [the boundary-prediction note](fk-boundary-prediction.md) to bounded Lipschitz functions of the field. It does not prove that the marked-cluster criterion holds.

The separate [reflected-current screen theorem](reflected-current-screen.md#white-sequence-consequence) now proves conditional white-law concentration along a hypothetical white tangent, given the entire cube exterior, for fixed compactly supported bulk probes a positive macroscopic distance inside the cube. Reflection and current screening supply this spin-conditioning result; the theorem below concerns conditioning on FK geometry. Neither result proves concentration under their joint conditioning or vanishing of the marked FK boundary mass. Absolute flux contraction and white-endpoint exclusion remain open.

## Setting and statement

Use the exact critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with its Edwards–Sokal coupling \((\omega,\sigma)\). Critical magnetization continuity implies that all FK clusters are finite almost surely; conditional on \(\omega\), their signs \(\varepsilon_C\) are independent and fair. Write

\[
b_N=(N^3\chi_N)^{-1/2},
\qquad
X_N(f)=b_N\sum_x f(x/N)\sigma_x,
\qquad
m_{N,C}(f)=b_N\sum_{x\in C}f(x/N).
\tag{1}
\]

All limits below are along a sequence \(N\to\infty\) whose normalized covariance measures satisfy

\[
\nu_N=\chi_N^{-1}\sum_xG(x)\delta_{x/N}
\longrightarrow\delta_0
\quad\text{locally weakly}.
\tag{2}
\]

This is the white covariance hypothesis in [the contact criterion](contact-white-noise-criterion.md). No prior identification of the limiting field law is needed in this note.

For compact smooth real tests, set

\[
Q_N(f,g)=\sum_Cm_{N,C}(f)m_{N,C}(g),
\qquad
R_N(h)=\sum_Cm_{N,C}(h)^4\quad(h\geq0).
\tag{3}
\]

Then

\[
\mathbb E R_N(h)\longrightarrow0,
\qquad
Q_N(f,g)\longrightarrow\int f(x)g(x)\,dx
\quad\text{in }L^2(\phi).
\tag{4}
\]

Consequently, for any fixed tests \(f_1,\ldots,f_k\), the conditional law

\[
\mathcal L\bigl((X_N(f_1),\ldots,X_N(f_k))\mid\omega\bigr)
\]

converges weakly in probability to the centered Gaussian law with covariance matrix \((\int f_if_j)_{i,j}\). This is a statement about finite collections of smears, not an asserted conditional strong-\(\mathcal S'\) limit.

## Disjoint cell approximation

We need covariance convergence for a compact smooth test multiplied by an indicator of a half-open cube. This extension follows from a uniform lattice \(L^2\) bound, so no discontinuous test is silently treated as smooth.

If \(g\) is supported in a fixed compact set \(K\), choose \(R\) with \(K-K\subset[-R,R]^3\). Discrete convolution and Young's inequality give

\[
\operatorname{Var}X_N(g)
\leq\frac{\chi_{\lceil RN\rceil}}{\chi_N}\,
N^{-3}\sum_x|g(x/N)|^2.
\tag{5}
\]

For fixed \(R>0\), (2) makes the susceptibility ratio bounded. A smooth approximation to a bounded piecewise-continuous compact test converges in continuum \(L^2\); for each fixed approximation, the corresponding lattice squared-error sum is a Riemann sum and has the same limit. Applying (5), first taking \(N\to\infty\) and then removing the approximation, extends the covariance limit to these tests. Cauchy–Schwarz handles mixed covariances. In particular, a finite disjoint cube partition \(K=\bigsqcup_iK_i\), with deterministic assignment of boundary points, gives for \(h_i=h\mathbf1_{K_i}\)

\[
\operatorname{Var}X_N(h_i)\longrightarrow\int h_i^2,
\qquad
\operatorname{Cov}(X_N(h_i),X_N(h_j))\longrightarrow0
\quad(i\ne j).
\tag{6}
\]

The lattice pairing inequalities apply directly to these finitely supported nonnegative weights.

## Vanishing fourth cluster mass

Fix a compact smooth \(h\geq0\), and abbreviate

\[
a_C=m_{N,C}(h),\quad
a_{C,i}=m_{N,C}(h_i),\quad
Q_N=\sum_Ca_C^2,
\quad
D_N=\sum_C\left(a_C^2-\sum_i a_{C,i}^2\right).
\tag{7}
\]

The disjoint partition ensures \(a_C=\sum_i a_{C,i}\). All these masses are nonnegative, so \(0\leq D_N\leq Q_N\). Conditional sign averaging gives \(\mathbb E Q_N=\operatorname{Var}X_N(h)\), and (6) gives

\[
\mathbb E D_N
=\operatorname{Var}X_N(h)-\sum_i\operatorname{Var}X_N(h_i)
\longrightarrow0.
\tag{8}
\]

Conditional Jensen and the Ising sixth-moment pairing bound give the uniform estimate

\[
\mathbb E Q_N^3
\leq\mathbb E X_N(h)^6
\leq15\bigl(\operatorname{Var}X_N(h)\bigr)^3
\leq C_h.
\tag{9}
\]

For any nonnegative numbers \(a_i\) with \(a=\sum_i a_i\),

\[
a^4-\sum_i a_i^4
\leq3a^2\left(a^2-\sum_i a_i^2\right).
\tag{10}
\]

For \(a>0\), this is the union bound applied to four independent labels with probabilities \(a_i/a\): if the four labels are not all equal, one of the last three differs from the first. The case \(a=0\) is immediate. Summing (10) over clusters yields

\[
R_N(h)\leq\sum_iR_N(h_i)+3Q_ND_N.
\tag{11}
\]

The last product tends to zero in expectation. Indeed, for \(L>0\),

\[
\mathbb E[Q_ND_N]
\leq L\mathbb E D_N
+\mathbb E[Q_N^2\mathbf1_{\{Q_N>L\}}]
\leq L\mathbb E D_N+C_h/L.
\tag{12}
\]

First take the limit in \(N\), then \(L\to\infty\).

Conditional sign averaging also gives
\(\sum_Ca_{C,i}^4\leq\mathbb E[X_N(h_i)^4\mid\omega]\).
Consequently, Wick domination, (6), and (11) imply

\[
\limsup_N\mathbb E R_N(h)
\leq3\sum_i\left(\int_{K_i}h^2\right)^2.
\tag{13}
\]

Choose cells of side at most \(r\). The right side is at most
\(3\|h\|_\infty^2r^3\int h^2\), which tends to zero with \(r\). This proves the first conclusion in (4), with the order of limits explicit: the finite partition is fixed before \(N\to\infty\).

In particular,

\[
\phi\left(\max_Cm_{N,C}(h)>\epsilon\right)
\leq\epsilon^{-4}\mathbb E R_N(h)\longrightarrow0.
\tag{14}
\]

No individual FK cluster carries a nonvanishing amount of normalized mass in a fixed compact bulk test. This controls its mass, not its diameter or whether it reaches a distant boundary.

## Conditional covariance and law

For a nonnegative \(h\), the exact fourth moment of a sum of independent fair cluster signs is

\[
\mathbb E[X_N(h)^4\mid\omega]
=3Q_N(h,h)^2-2R_N(h).
\tag{15}
\]

Since \(\mathbb E Q_N(h,h)=\operatorname{Var}X_N(h)\), the Ising fourth-moment bound implies

\[
0\leq\operatorname{Var}_{\phi}Q_N(h,h)
\leq\frac23\mathbb E R_N(h)\longrightarrow0.
\tag{16}
\]

Its expectation tends to \(\int h^2\), giving the second conclusion in (4) for nonnegative equal tests. For signed \(f\), choose a nonnegative compact smooth \(h\geq|f|\) and use

\[
Q_N(f,f)
=\tfrac12 Q_N(h+f,h+f)
+\tfrac12 Q_N(h-f,h-f)-Q_N(h,h).
\tag{17}
\]

Polarization then proves (4) for every pair \(f,g\).

For a finite vector of tests, choose such an envelope \(h\geq\sum_i|f_i|\). Conditional on \(\omega\), its characteristic function is a finite product of cosines. For a fixed coefficient vector \(t\), put \(f_t=\sum_i t_if_i\). On the event that all \(|m_{N,C}(f_t)|\) are sufficiently small,

\[
\log\mathbb E[e^{iX_N(f_t)}\mid\omega]
=-\tfrac12Q_N(f_t,f_t)
+O\left(\sum_Cm_{N,C}(f_t)^4\right).
\tag{18}
\]

The exceptional event has probability tending to zero by (14), and the error tends to zero in probability by (4) for the envelope. Together with the covariance convergence, this proves conditional characteristic-function convergence. Conditional second moments give tightness, and the usual subsequence argument for probability convergence upgrades this to weak convergence of the conditional laws in probability. Equivalently, one may apply the ordinary triangular-array Rademacher central limit theorem along an almost surely convergent further subsequence of every given subsequence.

Thus, for every bounded continuous \(H:\mathbb R^k\to\mathbb R\),

\[
Z_N(\omega):=
\mathbb E[H(X_N(f_1),\ldots,X_N(f_k))\mid\omega]
\longrightarrow
\mathbb E H(W(f_1),\ldots,W(f_k))
\quad\text{in }L^2(\phi),
\tag{19}
\]

where \(W\) is unit Gaussian white noise. Boundedness of \(H\) turns convergence in probability into \(L^2\) convergence. Equations (15)–(18) also show why prior Gaussian moment convergence was unnecessary.

There is also independence from every bounded observable of the FK geometry, even one that changes with \(N\). If \(\Sigma_{ij}=\int f_if_j\), then for every fixed \(t\in\mathbb R^k\),

\[
\sup_{\substack{Z_N\text{ measurable with respect to }\omega\\
\|Z_N\|_\infty\leq1}}
\left|
\mathbb E\left[Z_N\left(e^{it\cdot X_N}-e^{-t^\mathsf T\Sigma t/2}\right)\right]
\right|\longrightarrow0.
\tag{19a}
\]

Indeed, conditioning on \(\omega\) bounds the supremum by the \(L^1\) norm of the conditional characteristic-function error, which tends to zero by boundedness and convergence in probability. The same statement holds with a bounded continuous \(H(X_N)\) and its Gaussian expectation, using (19).

## A nonlinear boundary inequality

The following inequality holds before taking any limit. Let \(X=(X_1,\ldots,X_k)\) be finite spin sums in any zero-field free Edwards–Sokal system, let \(B\) be an observed vertex set, and let \(H\) be Lipschitz with constant \(L\) for the Euclidean norm. Put

\[
A_i=\mathbb E_\phi
\sum_{C:\,C\cap B\ne\varnothing}m_C(f_i)^2,
\qquad
Z(\omega)=\mathbb E[H(X)\mid\omega].
\]

Then

\[
\sqrt{\operatorname{Var}(\mathbb E[H(X)\mid\sigma_B])}
\leq L\sqrt{\sum_i A_i}
+\sqrt{\operatorname{Var}_{\phi}Z}.
\tag{20}
\]

To prove this, fix \(\omega\), and let \(U(\varepsilon)\) be the expectation of \(H(X)\) over the unmarked signs when the marked signs are \(\varepsilon\). Its average over the marked signs is \(Z(\omega)\). Compare two independent marked-sign vectors \(\varepsilon,\varepsilon'\), coupling their unmarked signs identically. The Lipschitz bound and the independent-replica formula for variance give

\[
\begin{aligned}
\operatorname{Var}_{\varepsilon}(U\mid\omega)
&=\tfrac12\mathbb E_{\varepsilon,\varepsilon'}
\bigl[(U(\varepsilon)-U(\varepsilon'))^2\mid\omega\bigr]\\
&\leq L^2\sum_i\sum_{C:\,C\cap B\ne\varnothing}m_C(f_i)^2.
\end{aligned}
\]

Here the mean squared Euclidean difference of the two marked contributions is twice the displayed sum. Observing \(\sigma_B\) fixes exactly these marked signs. Averaging over \(\omega\) therefore gives

\[
\left\|\mathbb E[H(X)\mid\omega,\sigma_B]-Z(\omega)\right\|_2^2
\leq L^2\sum_i A_i.
\tag{21}
\]

Project (21) onto \(\sigma_B\), center both sides, and use the \(L^2\) triangle inequality to obtain (20). The critical infinite-volume version follows from the same finite-cluster coloring argument.

Now let all tests be supported in a fixed compact subset of a cube \(D_N/N\), and let \(B_N=\partial_{\rm ext}D_N\) be its prescribed external vertex boundary. If

\[
\sum_i\mathbb E_\phi
\sum_{C:\,C\cap B_N\ne\varnothing}m_{N,C}(f_i)^2
\longrightarrow0,
\tag{22}
\]

then (19)–(20) prove, for every bounded Lipschitz \(H\),

\[
\mathbb E[H(X_N(f_1),\ldots,X_N(f_k))\mid\sigma_{D_N^c}]
\longrightarrow
\mathbb E H(W(f_1),\ldots,W(f_k))
\quad\text{in }L^2.
\tag{23}
\]

Here the nearest-neighbor spatial Markov property replaces conditioning on the full exterior by conditioning on \(\sigma_{B_N}\). The boundary is fixed; no estimate for independent random observation sets is used. For signed tests, a common nonnegative envelope can dominate the marked energies in (22).

The separation into information from the FK geometry and information from revealed cluster signs is consistent with Galicza–Pete [Section 6.3, equation (6.10) and Theorem 6.3](https://arxiv.org/html/2406.09232v2#S6.SS3). The exact primary source is [archived](../input/arxiv/2406.09232v2/source/SR2.revised.tex). The quantitative Lipschitz comparison (20) and the conditional-white argument above are proved here directly.

## Remaining boundary estimate

The new conclusion is that the geometry term in (20) vanishes under white covariance collapse. The color term still requires (22), or the mass-weighted radius criterion in [the earlier note](fk-boundary-prediction.md#closed-boundary-and-white-tangent). Equation (14) does not control that sum: many clusters with individually small masses can carry a nonvanishing total squared mass and all attach to the boundary. No one-arm estimate, thickness estimate, or contradiction with the critical finite-size criterion is obtained from this argument.

## Review

An independent reviewer read the complete note and the earlier boundary-prediction note. The written audit passed the indicator approximation, fourth-cluster-mass estimate, covariance-only concentration argument, signed polarization, conditional central limit theorem, stable independence, and the fixed-boundary scope. A separate reread passed the sharpened independent-replica proof of (20)–(21). The root agent independently checked the core derivations and then read and passed the complete final note, including the sharp replica bound and stable independence.
