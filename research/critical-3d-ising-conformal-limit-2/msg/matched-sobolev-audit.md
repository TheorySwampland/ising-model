# Covariance-matched Sobolev audit

Research date: 2026-10-06. Repository revision read: `aadb3911e8ebdccd48064d9be7d3e5bcee51b178`. The unit entry and both input documents were read in full. The predecessor [all-strength Gaussian posterior note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/all-strength-gaussian-posterior.md) and [covariance-matched reference note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/covariance-matched-observation-reference.md) were read without modification.

The useful addition is a finite, all-strength bound for the covariance-matched likelihood with a **Schatten-three** budget. The proof retains the exact quadratic covariance subtraction. This audit does not obtain a Schatten-four budget or a convergence anchor. The later [matched-Hessian theorem](wick-hessian-control.md) supplies the all-fixed-degree Gaussian-branch input for likelihood convergence, using the cubic estimate established here; its independent review is separate.

## Finite experiment

Let the input be a finite zero-field pair-ferromagnetic Ising law, possibly with hidden vertices, and let

\[
X=A\sigma,\qquad A=\operatorname{diag}(a_i),\quad a_i\ge0,
\qquad K=\operatorname{Cov}X,
\qquad \kappa=\|K\|_{\mathrm{op}},\qquad B_3=\operatorname{tr}K^3.
\]

All matrices in the proof are on the observed coordinates. Set

\[
Y_t=\sqrt t X+Z,\quad R_t=I+tK,\quad
P_t=\mathcal L(Y_t),\quad Q_t=N(0,R_t),
\quad m_t=E[X\mid Y_t],\quad D_t=\operatorname{Cov}(X\mid Y_t).
\]

The posterior is the original pair ferromagnet in real site fields, because \(\|A\sigma\|^2=\operatorname{tr}A^2\) is deterministic. Therefore the inherited DSS signed-field covariance inequality and association give

\[
0\le(D_t)_{ij}\le K_{ij},\qquad
0\preceq D_t\preceq\kappa I.
\tag{1}
\]

The entrywise comparison in (1) is not a Loewner comparison with \(K\).

## Exact cancellation

Define \(M_t=E[m_tm_t^{\mathsf T}]\). The innovation martingale for the sufficient statistic \(tX+W_t\) has differential \(dm_t=D_t\,dI_t\), whence

\[
M_t=\int_0^t E[D_u^2]\,du,
\qquad E D_t=K-M_t.
\tag{2}
\]

Every entry of \(D_u\) and \(K\) is nonnegative, so (1) implies

\[
E[D_u^2]\le_{\mathrm{entry}}K^2,
\qquad M_t\le_{\mathrm{entry}}tK^2.
\tag{3}
\]

Let \(B_t=K R_t^{-1}\). The full optimal linear predictor of \(X\) is \(\sqrt t K R_t^{-1}Y_t\). Orthogonal projection gives the exact positive-semidefinite nonlinear prediction deficit

\[
\Sigma_t
=E\big[(m_t-\sqrt t K R_t^{-1}Y_t)
(m_t-\sqrt t K R_t^{-1}Y_t)^{\mathsf T}\big]
=B_t-E D_t.
\tag{4}
\]

Write the whitened matched density and its score as

\[
h_t(z)=\frac{dP_t}{dQ_t}(R_t^{1/2}z),\qquad
s_t(z)=\nabla\log h_t(z)
=\sqrt t R_t^{1/2}m_t(R_t^{1/2}z)-tKz.
\tag{5}
\]

In particular its matched Fisher information is

\[
\begin{aligned}
J_t&=E_{h_t\gamma}|s_t|^2
=t\operatorname{tr}(R_t\Sigma_t)\\
&=t\operatorname{tr}(R_tM_t)-t^2\operatorname{tr}K^2
\le t^2\operatorname{tr}(R_tK^2)-t^2\operatorname{tr}K^2
=t^3 B_3.
\end{aligned}
\tag{6}
\]

The inequality uses the entrywise nonnegativity of \(R_t=I+tK\), not positivity of its inverse. Dropping the negative term in the second line would lose the cubic improvement.

The covariance-matched entropy \(\mathcal E(t)=H(P_t\mid Q_t)\) has the inherited exact derivative \(\mathcal E'(t)=\frac12\operatorname{tr}\Sigma_t\). Equations (2)–(3) also imply

\[
\operatorname{tr}\Sigma_t
\le\operatorname{tr}(B_t-K+tK^2)
=t^2\operatorname{tr}(K^3R_t^{-1})
\le t^2B_3.
\]

Consequently

\[
\boxed{J_t\le t^3B_3,\qquad
0\le\mathcal E(t)\le t^3B_3/6.}
\tag{7}
\]

No smallness condition on \(t\kappa\) is used. These estimates pass to a fixed finite observed marginal of the specified infinite-volume free state by fixed-support free-box exhaustion.

## Rényi and Sobolev consequence

It suffices to state the bound at \(t=1\), absorbing other strengths into \(A\). Put \(R=I+K\) and \(h=h_1\). The whitened Hessian is exactly

\[
\nabla^2\log h(z)=R^{1/2}D_1(R^{1/2}z)R^{1/2}-K.
\tag{8}
\]

From (1),

\[
-K\preceq\nabla^2\log h
\preceq\kappa I+(\kappa-1)K,
\qquad
\|\nabla^2\log h\|_{\mathrm{op}}
\le L:=\max\{\kappa,\kappa^2\}.
\tag{9}
\]

The predecessor proves the ordinary output LSI with constant \(e^\kappa\). Whitening contracts Euclidean distances because \(\|R^{-1/2}\|\le1\), so \(h\gamma\) also satisfies LSI with \(C=e^\kappa\). In the predecessor's Herbst and entropy-tilt argument one can therefore replace the old Fisher budget by (7), and the old score Lipschitz bound by (9). Explicit admissible choices are

\[
a=\frac{1}{8C(1+L^2)},\qquad
\lambda_0=\sqrt{a/C},\qquad
K_a=\sqrt2\,e^{2aB_3},\qquad
p=1+\lambda_0/8>1.
\]

They give

\[
E_{h\gamma}\exp(a|\nabla\log h|^2)\le K_a,
\]

\[
E_\gamma h^{1+\lambda}
\le\exp\left\{\lambda B_3/6
+(C/a)(\log K_a)\lambda^2\right\},
\qquad 0\le\lambda\le\lambda_0.
\tag{10}
\]

For a real input mark \(U\), put \(g_U=hE[U\mid Y_1]\), expressed in whitened coordinates. Conditional Cauchy–Schwarz gives

\[
\big|\nabla_z E[U\mid Y_1=R^{1/2}z]\big|^2
\le\kappa(1+\kappa)\operatorname{Var}(U\mid Y_1).
\tag{11}
\]

The same Hölder argument as in the predecessor now yields finite constants depending only on \(\kappa,B_3\) such that

\[
\boxed{
\|h\|_{W^{1,p}(\gamma)}\le C_{\kappa,B_3},\qquad
\|g_U\|_{W^{1,p}(\gamma)}
\le C_{\kappa,B_3}(E|U|^4)^{1/4}.}
\tag{12}
\]

All positive exponential moments required to start the finite-volume tilt argument exist: the matched log-density is a finite log-exponential sum minus a nonnegative quadratic form, up to a constant. The LSI and concentration steps concern the true whitened output law. No LSI for a replica tilt is assumed.

## Transfer from a matched anchor

For a symmetric positive contraction \(T\), denote its Gaussian Mehler operator by

\[
\mathcal P_Tf(z)=E f(Tz+(I-T^2)^{1/2}Z).
\]

Gaussian channel degradation gives the exact covariance-matched relation, for \(0<r<1\),

\[
h_{r^2}=\mathcal P_{T(r)}h_1,
\qquad
T(r)=r(I+K)^{1/2}(I+r^2K)^{-1/2}.
\tag{13}
\]

The eigenvalues satisfy \(r\le T(r)<I\). Hence \(S(r)=rT(r)^{-1}\) is also a positive contraction, commutes with \(T(r)\), and

\[
\mathcal P_{rI}h_1=\mathcal P_{S(r)}h_{r^2}.
\tag{14}
\]

Thus, for any sequence of these experiments with uniform \(\kappa,B_3\), embed the finite outputs in one common Gaussian reference space and select one common \(p>1\) from those uniform budgets. If a fixed matched anchor satisfies \(h_{n,r^2}\to1\) strongly in \(L^p(\gamma)\), contraction implies \(\mathcal P_{rI}h_{n,1}\to1\). The predecessor's backward-stability lemma and (12) then imply \(h_{n,1}\to1\) strongly in the same \(L^p\). The varying matrices \(K_n\) need not converge to make this unmarked argument work, because the anchor limit is the constant function. Marked limits require their own compatible anchor and identification.

This proves an all-strength continuation implication. It does not supply its small-strength anchor.

## Quartic gap

At zero output, \(D_1(0)=K\), and the Hessian in (8) is \(K^2\), whose squared Hilbert–Schmidt norm is \(\operatorname{tr}K^4\). This pointwise fact does not control its average under the true output law. At general output the exact Hessian contains \(D_1-K\), for which (1) supplies only an entrywise quadratic majorant.

More precisely, along the strength path the posterior covariance obeys

\[
dD_t=-D_t^2\,dt+\mathcal T_t\cdot dI_t,
\]

where \(\mathcal T_t\) is the posterior central third-cumulant tensor. Consequently

\[
\frac{d}{dt}E[D_t^2]
=-2E[D_t^3]+E[\mathcal T_t\star\mathcal T_t],
\tag{15}
\]

with \((\mathcal T\star\mathcal T)_{ij}=\sum_{k,l}\mathcal T_{ikl}\mathcal T_{jkl}\). Global inversion gives \(\mathcal T_0=0\), and therefore

\[
M_t=tK^2-t^2K^3+O_{\mu,m}(t^3).
\]

The second term cancels the cubic budget in (6) in the fixed-volume expansion, leaving the known fourth-order non-Gaussian coefficient. A uniform fourth-order bound requires control of the integrated remainder in (15), including signed-field posterior third cumulants. The existing DSS bound and the LSI argument as used here do not supply that control. The zero-field four-cumulant estimate \(\|\kappa_4(X)\|_{\mathrm{HS}}^2\le4\operatorname{tr}K^4\) only identifies and bounds the first coefficient.

An equivalent direct form of the missing covariance-fluctuation control is useful. Set \(F_t=K-D_t\), which is entrywise nonnegative but need not be positive semidefinite. Then

\[
M_t'=K^2-KM_t-M_tK+E[F_t^2],
\qquad
E\operatorname{tr}F_t^2
\le\operatorname{tr}(KM_t)
\le t\operatorname{tr}K^3.
\tag{16}
\]

The first inequality follows by squaring the scalar entrywise bounds \(0\le(F_t)_{ij}\le K_{ij}\) and using \(E F_t=M_t\). This estimate loses the extra factor of strength and covariance needed for a quartic closure. It is an identified gap in these inequalities, not a counterexample to such a closure for the exact Ising law.

For a plane covariance with local kernel \(|x-y|^{-2\Delta}\), a bounded cubic trace is compatible with \(\Delta<2/3\), whereas the quartic threshold reaches \(\Delta<3/4\). Thus (12) opens the smaller conditional plane range; it does not cover all of the proposed quartic range. No generic calibration is used to deny a stronger theorem for the exact Ising model.

## Review

An independent subagent rederived (4)–(8) and confirmed the cubic cancellation in (6). A separate pass by the same independent subagent checked the LSI pushforward, Hessian bound, Rényi constants, marked Hölder exponents, and Gaussian degradation identities in (9)–(14), finding no error. The proof of the inherited backward-stability lemma was read but was not redundantly reverified. No commit was made by this task.

### Combined-note review

The matched-Sobolev author separately reviewed [matched-reference.md](matched-reference.md), with emphasis on its exact coefficient (7)–(10), source remainder (11)–(12), and conditional fixed-degree bridge (13). The review found no substantive error or unsupported completion claim in those arguments.

* The Hermite generating identity for the whitened output gives (7)–(8) exactly. Finite matched Gaussian mixtures are in \(L^2\), because the integrated quadratic precision is \(2I-R^{-1}\succ0\).
* Multiplication by \(d\cdot z\) gives coefficient \(n\operatorname{Sym}(d\otimes T_{n-1})+d\mathbin{\lrcorner}T_{n+1}\), proving (9). In particular \(T_5^U=\kappa_6(U,W,W,W,W,W)+5\operatorname{Sym}(d\otimes T_4)\); the displayed subtraction gives the claimed \(C_5\), and the \(C_3\) formula follows directly.
* The true residual error splits as \(\mathcal R_U/\varepsilon+C\sqrt\varepsilon\). Posterior Jensen and the output LSI supply the uniform fourth moments. Choosing \(\varepsilon=\mathcal R_U^{2/3}\) proves the stated order \(\mathcal R_U^{1/3}\). This implication does not require the unmarked density to converge.
* A common \(p>1\), uniform marked \(W^{1,p}\), fixed hypercontractive smoothing into \(L^2\), and one additional OU smoothing do make the all-degree tail uniformly small. Every fixed strong tensor norm in (13) then kills the remaining finite-degree part. The inherited backward Sobolev lemma applies both to \(h_N-1\) and to \(g_N-\ell_N\). Uniform Gaussian moments of \(\ell_N\) justify the multiplication step in posterior convergence in reference probability; the Rényi bound transfers it to true probability, and fourth moments give mean-square convergence.

The review distinguishes \(g-\ell h\), used in the exact source remainder, from \(g-\ell\), used in the conditional Gaussian anchor. The bridge assumes every fixed strong tensor norm; bounds on the fourth and sixth degrees alone do not satisfy its hypothesis. The plane six-point geometry had its own independent review and was not redundantly rederived in this pass. The exact-repetition identity was algebraically consistent on inspection and is correctly restricted to repeated physical sites. No source-specific small remainder, all-degree plane theorem, or original critical-limit obligation is established by these conditional deductions.
