# Slow even modes and the remaining energy curvature

Written 2026-10-12 from batch baseline `370ae505`. The complete [entry](../ENTRY.md) was reread. This note continues the actual energy construction in [collective-composite-response.md](collective-composite-response.md). It does not repeat the growing-time filter or obtain tightness of that energy.

There are two new deductions. First, on \(A_c>0\), the actual critical Ising state contains even observables with nonzero limiting variance, spectrum in the same shrinking heat-bath interval, and vanishing projection onto any prescribed finite noisy bulk record. They are also asymptotically determined by an exterior record despite the new free-surface susceptibility bound. Thus the available spectral, observation, and cavity estimates do not by themselves bound the native energy's remaining mass. No overlap of these observables with that energy is asserted.

Second, the fourth response of the preceding local even insertion has an exact decomposition into one weighted curvature and a nonnegative remainder. The corresponding noisy regression formula retains its full correction term. It supplies a concrete unresolved sign, not a positive shape response.

## Conditional face concentration

Assume \(A_c>0\), and use the actual critical free-half-space susceptibility from [deletion-weighted-response.md](deletion-weighted-response.md#passage-to-the-free-half-space-and-potential-square):

\[
\chi_\partial(L)
=\sum_{|z|_\infty\le L}
G_H^{\mathrm f}((0,0),(0,z))=o(L).
\tag{1}
\]

Let \(D_N\) be a cube of side \(O(N)\), and let \(A_N\) be one of its faces. Condition an actual cooled law \(Q_\theta\), \(0\le\theta\le1\), on all spins outside \(D_N\). Its conditional interior law is a finite ferromagnet with couplings at most \(\beta_c\) and arbitrary signed boundary fields. No exterior distribution is replaced.

[Ding–Song–Sun, Corollary 1.3](https://arxiv.org/html/2107.09243#S1.Thmcor1) bounds its centered spin covariance, at every additional signed external field, by the zero-field covariance with the same couplings. GKS and free-domain monotonicity then bound the face covariance by the critical free-half-space kernel. The entries of each centered covariance are nonnegative by FKG. Consequently, for a real coefficient vector \(c\) supported on \(A_N\), and for every imposed exterior configuration \(\zeta\),

\[
\frac{d^2}{dt^2}
\log E_\theta^\zeta e^{t\sum_{s\in A_N}c_s\sigma_s}
\le |c|^{\mathsf T}C_{A_N}^{\mathrm f}|c|
\le\chi_\partial(CN)\|c\|_2^2.
\tag{2}
\]

The absolute coefficients in the middle expression are essential for signed tests. Integrating the Hessian bound from zero, with the actual conditional normalizer, gives

\[
\boxed{
E_\theta^\zeta
\exp\left\{t\left(\sum_sc_s\sigma_s
-E_\theta^\zeta\sum_sc_s\sigma_s\right)\right\}
\le\exp\left\{\frac{t^2}{2}
\chi_\partial(CN)\|c\|_2^2\right\}.}
\tag{3}
\]

This holds for every real \(t\), every boundary configuration, and every displayed cooling parameter. In particular, a classical face source with \(\|c\|_2^2=O(N^{-1})\) has a conditional variance proxy

\[
\rho_N=C_h\frac{\chi_\partial(CN)}N=o(1).
\tag{4}
\]

The conclusion concerns fluctuations about a random conditional mean. It does not bound that mean's variance under the original exterior law.

## An unobserved slow mode in the actual critical state

Return to \(Q_0=\mu\). Fix any finite vector of real compact smooth bulk probes

\[
Y_N=\left(N^{-5/2}\sum_x f_j(x/N)\sigma_x\right)_{j=1}^d,
\qquad
Z_N=Y_N+G_\Sigma,
\quad \Sigma\succ0,
\tag{5}
\]

where the Gaussian vector is independent. Multiplying a component by a deterministic factor with a finite limit is allowed. This includes the original variance-one source, since its critical variance divided by \(N^5\) tends to a positive constant.

Choose a bounded open patch in the plane \(x_1=0\), lying in the interior of one face of a fixed macroscopic cube \(D\). There is a nonzero real \(h\in C_c^\infty\) supported in this patch such that

\[
\operatorname{Cov}\bigl(T(h),\mathsf G_{A_c}(f_j)\bigr)=0
\quad(1\le j\le d).
\tag{6}
\]

These are finitely many linear constraints on an infinite-dimensional test space. The planar Coulomb covariance is strictly positive on every nonzero test, since its Fourier density is \(2\pi A_c/|k|\). Thus

\[
v:=\operatorname{Var}T(h)
=A_c\iint\frac{h(z)h(w)}{|z-w|}\,dz\,dw>0.
\tag{7}
\]

Set

\[
H_N=N^{-3/2}\sum_{z\in\mathbb Z^2}h(z/N)\sigma_{(0,z)},
\qquad F_N=H_N^2-E_\mu H_N^2.
\tag{8}
\]

The adopted [joint plane and bulk trace theorem](auxiliary-boundary-scaling.md#the-trace-input-and-its-auxiliary-version) gives convergence of \((H_N,Y_N)\), with every mixed moment, to \((H,Y)\), where \(H\sim N(0,v)\) is independent of \(Y\). In particular,

\[
\operatorname{Var}_\mu F_N\longrightarrow2v^2.
\tag{9}
\]

Let \(K_0\) be the actual critical heat-bath operator. For every sequence

\[
\lambda_N\downarrow0,\qquad N\lambda_N\longrightarrow\infty,
\qquad
R_N=\mathbf1_{\{K_0<\lambda_N\}}F_N,
\tag{10}
\]

the following statements hold in the unchanged critical law:

\[
\boxed{
\begin{aligned}
\|R_N-F_N\|_2&\le C(N\lambda_N)^{-1/2}\longrightarrow0,\\
\operatorname{Var}_\mu R_N&\longrightarrow2v^2>0,\\
\|E_\mu[R_N\mid Z_N]\|_2&\longrightarrow0.
\end{aligned}}
\tag{11}
\]

The observable \(R_N\) is centered and even. Its spectral measure is supported in \([0,\lambda_N)\). In particular (10) includes the cutoff \(2(\log N)N^{-1/12}\) used for the native energy in the preceding note.

### Dirichlet cost

Write \(H_N=Y_{N,s}+c_{N,s}\sigma_s\), with \(Y_{N,s}\) omitting site \(s\). Direct conditional variance gives

\[
\operatorname{Var}_s(H_N^2)
=4c_{N,s}^2Y_{N,s}^2\operatorname{Var}_s(\sigma_s).
\tag{12}
\]

The plane covariance bound gives \(E H_N^2\le C_h\), hence \(E Y_{N,s}^2\le C_h\), while \(\sum_sc_{N,s}^2=O_h(N^{-1})\). Therefore

\[
\mathcal D_0(F_N)\le C_h/N.
\tag{13}
\]

The spectral theorem gives the first line of (11), and (9) gives its second line. The generator and its spectral projections commute with global spin flip and preserve constants, proving the stated parity and centering.

### The actual Gaussian observation denominator

The third line of (11) holds at every fixed positive noise covariance; there is no \(\varepsilon>1\) restriction. Here is a direct proof retaining the true density.

For fixed \(M\), put \(\psi_M(t)=\min(t^2,M^2)\) and

\[
\xi_{N,M}=\psi_M(H_N)-E\psi_M(H_N),
\quad
n_{N,M}(z)=E[\xi_{N,M}\phi_\Sigma(z-Y_N)],
\quad
p_N(z)=E[\phi_\Sigma(z-Y_N)].
\tag{14}
\]

Joint convergence and limiting independence give \(n_{N,M}(z)\to0\) and \(p_N(z)\to p(z)>0\) pointwise. Moreover \(|n_{N,M}|\le2M^2p_N\) and \(p_N\le\|\phi_\Sigma\|_\infty\). Dominated convergence thus applies to \(n_{N,M}^2/p_N\) on compact observation sets. Outside a ball,

\[
\int_{|z|>L}\frac{n_{N,M}(z)^2}{p_N(z)}\,dz
\le4M^4P(|Z_N|>L).
\tag{15}
\]

The observation laws are uniformly tight. It follows that \(\|E[\xi_{N,M}\mid Z_N]\|_2\to0\) for each fixed \(M\). The positive-envelope Ising moment bound supplies uniformly bounded eighth moments of \(H_N\), so

\[
\sup_N\|F_N-\xi_{N,M}\|_2\le C_hM^{-2}.
\tag{16}
\]

Conditional-expectation contraction, followed by \(M\to\infty\), proves \(\|E[F_N\mid Z_N]\|_2\to0\). A further contraction and the first line of (11) prove the last line. Weak convergence alone has not been used to pass an unbounded conditional expectation.

### What the exterior retains

Take a lattice cube \(D_N\) approximating \(ND\), with the support of \(H_N\) on its face, and put

\[
\mathscr O_N=\sigma(\sigma_x:x\notin D_N),
\qquad m_N=E[H_N\mid\mathscr O_N].
\tag{17}
\]

Equations (3)–(4), now in the original critical law, imply

\[
E[e^{t(H_N-m_N)}\mid\mathscr O_N]
\le e^{t^2\rho_N/2},
\quad
E[(H_N-m_N)^2\mid\mathscr O_N]\le\rho_N,
\quad
E[(H_N-m_N)^4\mid\mathscr O_N]\le C\rho_N^2.
\tag{18}
\]

Using \(E m_N^2\le E H_N^2\le C\) and the conditional second moment in the cross term of \(H_N^2-m_N^2=2m_N(H_N-m_N)+(H_N-m_N)^2\) gives

\[
\left\|F_N-(m_N^2-E m_N^2)\right\|_2
\le C_h\sqrt{\rho_N}.
\]

Consequently

\[
\boxed{
\left\|R_N-(m_N^2-E m_N^2)\right\|_2
\le C_h\left[\sqrt{\rho_N}+(N\lambda_N)^{-1/2}\right]
\longrightarrow0.}
\tag{19}
\]

The exterior predictor is even and retains the nonzero limiting variance in (9). Vanishing conditional face noise is therefore compatible with a nondegenerate slow even mode under the actual exterior law. The uniform bound (3) strengthens the ordinary trace prediction statement; prediction from an adjacent plane was already compatible with the inherited trace theorem.

### Diverging mass with vanishing positive spectral moments

This obstruction can retain the positive spectral-moment information as well. Let \(\eta_N=\|E[R_N\mid Z_N]\|_2\), and let \(\delta_N\) be the right side of (19). Choose a deterministic \(a_N\to\infty\), sufficiently slowly that

\[
a_N\le N^{1/4},\qquad a_N\eta_N\to0,
\qquad a_N\delta_N\to0.
\tag{20}
\]

For example, the minimum of \(N^{1/4}\), \(\eta_N^{-1/2}\), and \(\delta_N^{-1/2}\) works, omitting a term whose denominator is zero. Set \(U_N=a_NR_N\). Its spectral measure then satisfies

\[
\boxed{
\begin{gathered}
\operatorname{Var}_\mu U_N\longrightarrow\infty,
\qquad \|E[U_N\mid Z_N]\|_2\longrightarrow0,\\
P(|U_N|\le M)\longrightarrow0\quad\text{for each fixed }M<\infty,\\
\operatorname{supp}\nu_{U_N}\subset[0,\lambda_N),
\qquad
\int\lambda\,d\nu_{U_N}\le C a_N^2/N\longrightarrow0,\\
\int\lambda^2\,d\nu_{U_N}
\le\lambda_N\int\lambda\,d\nu_{U_N}\longrightarrow0.
\end{gathered}}
\tag{21}
\]

The probability assertion follows from \(R_N\Longrightarrow H^2-v\), whose law has no atom at zero, and \(a_N\to\infty\). The observable remains \(o_{L^2}(1)\) from the exterior-measurable even observable \(a_N(m_N^2-E m_N^2)\). Thus even vanishing first and second positive spectral moments, vanishing noisy projection, and vanishing cavity approximation error do not imply tightness of arbitrary actual-law observables. Equation (21) is not asserted for \(E_B\), and is not a counterexample to tightness of the specific slow energy insertion.

## A boundary-field comparison that fails for energy

The spin covariance input in (2) cannot simply be used for bond energy covariance. An actual lattice dimer already shows the distinction. Take adjacent sites in the interior of the cooled region, let \(k=(1-\theta)\beta_c>0\), and condition their five other neighbors to have sums \(+1\) and \(-1\). These two prescriptions are compatible, and their finite spin pattern has positive probability in the actual law. The conditional dimer has interaction \(k\sigma\tau\) and fields \(+k,-k\), so

\[
E_{+k,-k}[\sigma\tau]
=\tanh\left(k-\frac12\log\cosh(2k)\right)
\in(0,\tanh k).
\tag{22}
\]

Its bond-energy variance is therefore strictly larger than its zero-field counterpart:

\[
\operatorname{Var}_{+k,-k}(\sigma\tau)
>1-\tanh^2k
=\operatorname{Var}_{0,0}(\sigma\tau).
\tag{23}
\]

This is a conditional configuration of the original lattice model, not a substitute spin law for the research target. It rules out only the proposed extension of free-boundary covariance domination from spins to bond energies. It supplies no obstruction to a different valid energy estimate.

## The local even insertion's fourth-response curvature

Fix a scale and \(0\le\theta\le\theta_0\) in the preceding note, and abbreviate expectations under \(Q_\theta\). For \(\alpha=(y,i)\), let \(L_\alpha=\mathcal N(y)\setminus\{i\}\). Write the already constructed conditional influence as

\[
M_\alpha=c_{\alpha,\varnothing}
+\sum_{\substack{P\subset L_\alpha\\|P|=2}}c_{\alpha,P}\sigma_P
+\sum_{\substack{C\subset L_\alpha\\|C|=4}}c_{\alpha,C}\sigma_C,
\qquad T_\theta=-\sum_\alpha M_\alpha.
\tag{24}
\]

The previously proved boundary-uniform signs are

\[
c_{\alpha,C}>0,\qquad
r_{\alpha,P}:=-c_{\alpha,P}
-\sum_{\substack{C\supset P\\|C|=4}}
c_{\alpha,C}E\sigma_{C\setminus P}\ge d_*/2.
\tag{25}
\]

All coefficients in (24)–(25) are held fixed in what follows. Use the exact finite-source quadratic tilt

\[
dQ_{\theta,t}=\frac{e^{tX^2/2}}{\mathscr Z_\theta(t)}\,dQ_\theta,
\qquad \mathscr Z_\theta(t)=E_\theta e^{tX^2/2}.
\tag{26}
\]

At fixed \(N\), this normalizer is finite for every real \(t\). For \(t\ge0\), the tilt adds nonnegative pair interactions and retains the actual exterior and original source coefficients. Let

\[
W_C(t)=\sum_{\{P,Q\}\in\mathcal P_2(C)}
E_{\theta,t}\sigma_P\,E_{\theta,t}\sigma_Q
-E_{\theta,t}\sigma_C,
\tag{27}
\]

where there are three pair partitions of a quartet. Put

\[
b=E X^2,\qquad \Delta=3b^2-E X^4,
\qquad A_P=\operatorname{Cov}(\sigma_P,X^2),
\]

\[
C_P=\left.\frac d{ds}
\left[3(E_s^P X^2)^2-E_s^P X^4\right]\right|_{s=0},
\qquad
dQ_s^P=\frac{e^{s\sigma_P}}{E e^{s\sigma_P}}\,dQ_\theta.
\tag{28}
\]

GKS and the inherited ordered Wick comparison give \(A_P\ge0\), \(C_P\ge0\), and \(W_C'(0)\ge0\). They do not give a sign for \(W_C''(0)\).

The fixed-base local Wick polynomial

\[
V_C=\sigma_C
-\sum_{\substack{P\subset C\\|P|=2}}
(E\sigma_{C\setminus P})\sigma_P
+\sum_{\{P,Q\}\in\mathcal P_2(C)}(E\sigma_P)(E\sigma_Q)
\tag{29}
\]

gives the exact centered regrouping

\[
T_\theta-E T_\theta
=\sum_{\alpha,P}r_{\alpha,P}(\sigma_P-E\sigma_P)
-\sum_{\alpha,C}c_{\alpha,C}(V_C-E V_C).
\tag{30}
\]

For any fixed observable \(F\), differentiation of the normalized tilt in (26) gives

\[
\operatorname{Cov}(F,X^2)=2(E_tF)'_{t=0},
\qquad
\operatorname{Cov}(F,X^4-6bX^2)
=4(E_tF)''_{t=0}-8b(E_tF)'_{t=0}.
\tag{31}
\]

Applying this to (29), with its coefficients fixed, yields

\[
\operatorname{Cov}(V_C,X^2)=-2W_C'(0),
\]

\[
\operatorname{Cov}(V_C,X^4-6bX^2)
=2\sum_{\{P,Q\}\in\mathcal P_2(C)}A_PA_Q
-4W_C''(0)+8bW_C'(0).
\tag{32}
\]

Define

\[
C_T=\operatorname{Cov}(T_\theta,X^2)
=\sum_{\alpha,P}r_{\alpha,P}A_P
+2\sum_{\alpha,C}c_{\alpha,C}W_C'(0),
\qquad
\mathcal K_T=\sum_{\alpha,C}c_{\alpha,C}W_C''(0),
\]

\[
\mathcal B_T=\sum_{\alpha,P}r_{\alpha,P}C_P
+\sum_{\alpha,C}c_{\alpha,C}
\left[2\sum_{\{P,Q\}\in\mathcal P_2(C)}A_PA_Q
+8bW_C'(0)\right].
\tag{33}
\]

Equations (28)–(32) prove

\[
\boxed{
\operatorname{Cov}(T_\theta,X^4-6bX^2)
=4\mathcal K_T-\mathcal B_T,
\qquad
\mathcal B_T\ge
2d_*\sum_{y\in Y_B}
\sum_{\substack{P\subset\mathcal N(y)\\|P|=2}}C_P\ge0.}
\tag{34}
\]

The factor four counting the possible excluded neighbors gives the last bound. Every displayed summand in \(\mathcal B_T\) is nonnegative. Thus positive fourth response requires positive weighted curvature of the actual local raw Wick remainder. The strict coefficient \(d_*\) has not supplied that curvature.

### Exact noisy regression cost

Return to \(Z=X+\varepsilon G\), \(\varepsilon>0\), and set

\[
v=b+\varepsilon^2,\qquad L=2v^2-\Delta,
\qquad \rho=\frac{\kappa_6(X)-8v\Delta}{L},
\]

\[
H_4^\perp(Z)=Z^4-6vZ^2+3v^2+\Delta-\rho(Z^2-v).
\tag{35}
\]

This is the residual of \(Z^4\) after its exact projection onto constants and \(Z^2\). The regression algebra is the one already recorded in [source-visible-response.md](source-visible-response.md); its application to (34) is the new step. For

\[
m_T(Z)=E[T_\theta-E T_\theta\mid Z],
\qquad m_T^\perp=m_T-\frac{C_T}{L}(Z^2-v),
\]

one has the exact actual-law identity

\[
E[m_T^\perp H_4^\perp]
=4\mathcal K_T-\mathcal B_T-\rho C_T.
\tag{36}
\]

The true Gaussian-smoothed law has positive density, so \(J=E(H_4^\perp)^2>0\). Orthogonal projection and the inherited Ising moment bound give \(J\le E Z^8\le105v^4\). Hence

\[
\boxed{
\|m_T^\perp\|_{L^2(Q_\theta^Z)}
\ge\frac{|4\mathcal K_T-\mathcal B_T-\rho C_T|}
{\sqrt{105}\,v^2}.}
\tag{37}
\]

In particular, through the actual crossover,

\[
\int_0^{\theta_N^*}\|m_T^\perp\|_2\,d\theta
\ge\frac{\displaystyle\int_0^{\theta_N^*}
|4\mathcal K_T-\mathcal B_T-\rho C_T|\,d\theta}
{\sqrt{105}(1+\varepsilon^2)^2}.
\tag{38}
\]

Changing to \(s=\theta/\theta_N^*\) gives the same statement for the insertion \(\theta_N^*T_\theta\). For \(\varepsilon>1\), scalar Lee–Yang gives \(0\le\kappa_6(X)\le10b\Delta\), so \(\rho\le0\) and \(|\rho|\le4(1+\varepsilon^2)\Delta/\varepsilon^4\). The correction in (38) nevertheless cannot presently be discarded: the preceding positive lower bound for \(\int C_T\,d\theta\) is not an upper bound controlling its product with the vanishing deficit.

## Remaining energy requirement

The uniform conditional estimate (3) controls centered spin fluctuations. The actual-law construction (11), and its amplified form (21), show why such control leaves a slow exterior predictor and does not bound the full variance of an observed insertion. The dimer calculation prevents a direct extension of the spin comparison to conditional bond energy.

For the particular native energy, the unresolved quantity remains

\[
(\theta_N^*)^2\int_{[0,\lambda_N)}e^{-2s_N\lambda}
\,d\nu_{E_B-E_\theta E_B,\theta}(\lambda).
\]

No upper bound for this expression, and no estimate of the energy's overlap with the modes in (11), is obtained here. The local insertion offers the separate exact target \(4\mathcal K_T-\mathcal B_T-\rho C_T\); no positive integrated lower bound is proved. The quadratic tilt in (26) has its correct normalizer, but \(T_\theta\) is not substituted for \(E_B\) in a Gibbs exponential.

The inherited inputs are the classical and plane Gaussian limit, its uniform moment bound, the actual free-surface theorem, the DSS spin covariance inequality, the ordered Wick comparison, and the strict local coefficient. The conditional sub-Gaussian cavity estimate, actual invisible slow-mode construction, amplified spectral obstruction, and local curvature decomposition were developed in this batch. The original non-Gaussian conformal-limit target remains unresolved.
