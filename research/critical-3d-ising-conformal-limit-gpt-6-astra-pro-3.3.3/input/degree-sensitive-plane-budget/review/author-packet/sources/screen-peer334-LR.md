# Complete plane linear prediction and an exact nonlinear response budget

2026-10-08 UTC, batch 16. Author: plane16. **Author v1 candidate; a complete nonauthor review is required.** This new own-unit manuscript retains the prescribed three-dimensional critical free state, the already fixed SQ radii, the actual natural plane calibration and the original Gaussian/erasure observation laws. It does not prove complete-record trace sufficiency.

There are two results. First, the optimal linear predictor using every original plane coordinate has the same exact energy for the Gaussian and rational-erasure records; this entire linear energy, not merely a chosen finite set of test predictors, converges on the same previously chosen bulk-law subsequence. The complete nonlinear energies also have this same first-order small-strength slope. Second, at every finite Gaussian strength the excess over the complete linear energy is exactly an integral of a squared posterior covariance response, with the correct time-dependent signed target and the original output probability. This supplies a concrete sufficient budget for PC28. Its required scale-uniform smallness is not proved.

The spatial and channel inputs are the own-unit QT main, [QT complete review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-sq-plane-trace-and-profile-height.md), PC main and [PC complete review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-plane-channel-trace-recovery-batch15.md), all fully read. The reflection identity in §6 is an adopted result of peer PD, whose main and complete review were also fully read. The late JD main and complete review were fully read before freezing this text; §7 distinguishes its covariance-deletion drift from the target-specific response integral proved here. Exact source bytes and scopes are recorded in the accompanying batch-16 plane ledger.

## 1. One target and its actual complete observations

Use PC1–PC8 without renormalizing any finite observation restriction:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 V_R=E_\mu\Big(\sum_xw_R(x)\sigma_x\Big)^2,
 \quad V_R\asymp R^3\lambda_R,\quad
 cR^{3/2}\le\lambda_R\le CR^2.
 \tag{LR1}
\]
The plane is \(P=\{0\}\times\mathbb Z^2\). Let \(\zeta\) be either a fixed nonzero nonnegative smooth compact plane profile or \(\zeta(z)=e^{-|z|^2/2}\), and put
\[
 \lambda_R^\zeta=
 \|\sqrt{\zeta_R}\,G^{\rm pl}\sqrt{\zeta_R}\|,\qquad
 q_i=\zeta(i_\parallel/R)/\lambda_R^\zeta,\qquad
 I_R=\{i\in P:q_i>0\},\qquad
 \mathsf K_R=(\sqrt{q_i}G(i-j)\sqrt{q_j})_{i,j\in I_R}.
 \tag{LR2}
\]
Thus \(0\le\mathsf K_R\), \(\|\mathsf K_R\|=1\), and
\(\sum_iq_i<\infty\) at every fixed \(R\). The full Gaussian profile observes the complete plane. A compact profile observes only its stated patch.

Fix a nonnegative \(f\in C_c^\infty(\{x_1>0\})\), with support at positive distance from the plane, and the centered macroscopic target
\[
 Z_R=\Phi_R(f)=\sum_xc_{R,x}\sigma_x,\qquad
 c_{R,x}=f(x/R)/\sqrt{V_R}.
 \tag{LR3}
\]
It has uniformly bounded moments and \(c_{R,x}\le C_fw_R(x)/\sqrt{V_R}\). At every fixed \(R\) its lattice support is finite. Define its original covariance vector and its squared norm by
\[
 v_R(i)=\sqrt{q_i}\,E_\mu[Z_R\sigma_i],
 \qquad a_R=\|v_R\|_{\ell^2}^2.
 \tag{LR4}
\]
The Gaussian source-potential bound used in QT36 gives
\(E[Z_R\sigma_i]\le C_f\lambda_R/\sqrt{V_R}\). Together with
\(\sum_iq_i\asymp R^3/\lambda_R\), this proves \(a_R\le C_f\). No shrinking plane profile is substituted.

At strength \(\alpha>0\), retain the complete records
\[
 Y_i^G=\sqrt{\alpha q_i}\sigma_i+N_i,\qquad
 Y^E=((B_i,B_i\sigma_i))_{i\in I_R},\qquad
 P(B_i=1)=\pi_i=\frac{\alpha q_i}{1+\alpha q_i}.
 \tag{LR5}
\]
All noises and flags are independent of the spins and of one another; the erasure record contains all failure flags. Write
\(P_C(R,\alpha)=\|E[Z_R\mid Y^C]\|_2^2\), \(C=G,E\).
At strength zero both energies are zero.

## 2. The complete linear predictor, including the actual erasure normalization

For Gaussian observations set \(U^G_i=Y_i^G\). For erasures set
\[
 U^E_i=\frac{\sqrt{\alpha q_i}}{\pi_i}B_i\sigma_i.
 \tag{LR6}
\]
Under either original experiment these coordinates are centered and satisfy the exact identities
\[
 \operatorname{Cov}(U^C)=I+\alpha\mathsf K_R,\qquad
 \operatorname{Cov}(Z_R,U^C)=\sqrt\alpha\,v_R.
 \tag{LR7}
\]
For erasures the diagonal calculation is
\(E(U_i^E)^2=\alpha q_i/\pi_i=1+\alpha q_i\); for distinct sites independence of the flags gives the stated covariance. The centered flags \(B_i-\pi_i\) are orthogonal to \(Z_R\) and to every \(U_j^E\), by global spin-flip symmetry. They cannot improve a linear predictor. Their possible nonlinear contribution remains in \(P_E\).

Although a complete Gaussian noise sequence is not an \(\ell^2\) vector, every \(\ell^2\) coefficient sequence defines a convergent \(L^2\) linear functional of \(U^C\), because LR7 is a bounded covariance operator. All such functionals are limits of finite-coordinate ones. The same interpretation applies to erasures: the success set is almost surely finite, while its rescaled coordinates can still have infinite total expected square norm. No false assertion about an \(\ell^2\)-valued record is needed.

Minimizing the quadratic prediction error over this entire closed linear space gives
\[
 \boxed{\quad
 L_R(\alpha)=\alpha\langle v_R,
               (I+\alpha\mathsf K_R)^{-1}v_R\rangle .
 \quad}
 \tag{LR8}
\]
This is the same energy for both original channels, including every coordinate. The optimizing coefficient of \(U^C\) is
\(\sqrt\alpha(I+\alpha\mathsf K_R)^{-1}v_R\).
The inverse is bounded at every finite nonnegative strength since \(\mathsf K_R\ge0\). Finite restrictions converge to this formula by Hilbert-space projection, or directly by compression of the bounded positive operator and convergence of \(v_R\).

For this nonnegative target, the actual conditional half-jump at a revealed site \(i\), in every channel hybrid, is at most
\(\sum_xc_{R,x}G(x-i)=E[Z_R\sigma_i]\). This is precisely QT36's inherited ordered-coupling and DSS mechanism, before its coarse uniform envelope is applied. A binary erasure gain is at most \(\alpha q_i\) times the square of this half-jump. A Gaussian gain obeys the same bound from the scalar inequality \(M(s,m)\le s\). Summing orthogonal reveal increments proves
\[
 L_R(\alpha)\le P_C(R,\alpha)\le
       \min\{\alpha a_R,\operatorname{Var}Z_R\},
       \qquad C=G,E.
 \tag{LR9}
\]
It follows, without a small-strength restriction, that
\[
 \begin{split}
 0\le N_C(R,\alpha)&:=P_C(R,\alpha)-L_R(\alpha)\\
 &\le \alpha^2\langle v_R,
       \mathsf K_R(I+\alpha\mathsf K_R)^{-1}v_R\rangle
 \le \frac{\alpha^2}{1+\alpha}a_R .
 \end{split}
 \tag{LR10}
\]
For the final inequality use \(0\le k\le1\) and
\(k/(1+\alpha k)\le1/(1+\alpha)\). This is useful at small strength. Its upper bound does not become small at large strength. The exact linear identities hold for arbitrary centered square-integrable targets; the upper bound \(\alpha a_R\) in LR9 uses the stated nonnegative spin coefficients and is not asserted for an arbitrary signed target with its signed covariance vector.

## 3. Convergence of the whole linear energy on the same bulk-law subsequence

Retain one already chosen SQ subsequence on which \(\Phi_R\Rightarrow\Phi\). QT gives its same joint trace \(T\) and its continuous off-diagonal covariance representative \(K\); PC gives the compact positive operator
\[
 A_\zeta=\sqrt\zeta\,K^{\rm pl}\sqrt\zeta,\qquad
 \tau_R=\frac{R^4\lambda_R^\zeta}{V_R}\longrightarrow
 \tau=\|A_\zeta\|>0,\qquad
 \mathsf B=A_\zeta/\tau,\quad\|\mathsf B\|=1.
 \tag{LR11}
\]
There is no new choice of scales. Let \(U_R:\ell^2\to L^2(\mathbb R^2)\) be PC's cell isometry,
\((U_Ru)(z)=Ru_i\) on the cell indexed by \(i_\parallel\). Zero rows are included outside \(I_R\). PC10–PC11 prove
\[
 U_R\mathsf K_RU_R^*\longrightarrow\mathsf B
       \quad\hbox{in operator norm}.
 \tag{LR12}
\]

The remaining vector convergence is not implied by operator convergence alone, so verify it explicitly. Put
\[
 \psi_f(z)=\int_{\mathbb R^3} f(x)K(x-(0,z))\,dx,\qquad
 \psi_R(i_\parallel/R)=\frac{R^3}{V_R}
          \sum_x f(x/R)G(x-i),\qquad
 v(z)=\tau^{-1/2}\sqrt{\zeta(z)}\,\psi_f(z).
 \tag{LR13}
\]
The fixed positive distance of \(\operatorname{supp} f\) from the plane removes the covariance diagonal from this integral. QT's local uniform off-diagonal convergence of \(R^6G/V_R\), followed by the ordinary three-dimensional Riemann sum, proves \(\psi_R\to\psi_f\) uniformly on every compact plane set. The same Gaussian source-potential bound used after LR4 gives
\(\sup_{R,i}|\psi_R(i/R)|\le C_f R^3\lambda_R/V_R\le C_f\).
The limit has the same bound. At cell points the exact algebra is
\[
 U_Rv_R=\tau_R^{-1/2}\sqrt{\zeta_R}\,\psi_R .
 \tag{LR14}
\]
The right side denotes the corresponding step functions. Local convergence, the positive limit of \(\tau_R\), and the integrable compact or Gaussian profile show
\[
 U_Rv_R\longrightarrow v\quad\hbox{in }L^2(\mathbb R^2),
       \qquad a_R\longrightarrow a:=\|v\|_2^2.
 \tag{LR15}
\]
For the Gaussian case the tail domination follows from the uniform potential bound and the Gaussian tail of the step profile, uniformly in \(R\). Thus no uncontrolled plane tail is hidden in LR15.

Resolvent continuity for bounded nonnegative operators now gives, at each fixed strength,
\[
 \boxed{\quad
 L_R(\alpha)\longrightarrow
 L(\alpha):=\alpha\langle v,(I+\alpha\mathsf B)^{-1}v\rangle .
 \quad}
 \tag{LR16}
\]
The convergence is uniform on every fixed compact interval of nonnegative strengths. Indeed the resolvent identity bounds the operator difference by
\(\alpha\|U_R\mathsf K_RU_R^*-\mathsf B\|\), and both resolvents have norm at most one. On the range of \(U_R\) the ambient resolvent is exactly the embedded lattice resolvent; on its orthogonal complement the inserted vector is zero. This avoids identifying a cell subspace with the whole continuum space.

Combining LR10 and LR15 yields the complete-record first-order conclusion for both channels:
\[
 \lim_{\alpha\downarrow0}\limsup_R
 \left|\,\frac{P_C(R,\alpha)}{\alpha}-a\,\right|=0,
       \qquad C=G,E.
 \tag{LR17}
\]
This is a scale limit followed by a small-strength limit. It is not convergence of \(P_C(R,\alpha)\) at any fixed positive strength, and it gives no large-strength recovery.

The increasing limit \(L(\infty)=\lim_{\alpha\to\infty}L(\alpha)\) has an exact trace interpretation. For an initial dense family of \(u\in L^2\), define
\(\Xi(u)=\tau^{-1/2}T(\sqrt\zeta\,u)\).
Its covariance is \(\langle u,\mathsf B u\rangle\), so it extends in \(L^2\) to all \(u\). Its closed linear span is precisely that generated by \(T(g)\), \(g\in C_c^\infty(\Omega)\), where \(\Omega=\{\zeta>0\}\): each such \(g\) is obtained by \(u=\sqrt\tau\,g/\sqrt\zeta\), and the reverse inclusion follows by density and the bounded covariance operator. Also
\(\operatorname{Cov}(\Phi(f),\Xi(u))=\langle v,u\rangle\).

In an eigenbasis of \(\mathsf B\), covariance Cauchy–Schwarz implies that \(v\) has zero component in its kernel and
\(\sum_{\beta_j>0}|v_j|^2/\beta_j\le\operatorname{Var}\Phi(f)\).
Consequently
\[
 L(\infty)=\sum_{\beta_j>0}\frac{|v_j|^2}{\beta_j}
 =\|\operatorname{Proj}_{\overline{\mathrm{span}}\{T(g)\}}
                 \Phi(f)\|_2^2
 \le P_T:=\|E[\Phi(f)\mid\mathcal T_\Omega]\|_2^2 .
 \tag{LR18}
\]
The formula does not assume a spectral gap. If the chosen bulk limit is Gaussian, its target and trace are jointly Gaussian, and the final inequality is equality. Without Gaussianity the nonlinear trace projection can have additional energy.

## 4. Finite original Gaussian outputs: the exact remaining response integral

The following identity does not require the SQ assumptions, positivity of the target coefficients, or an Ising prior. We prove it for the finite zero-field Ising experiment needed here. Let \(H\) be a fixed finite free graph, \(I\) a finite observation set, \(Q=\operatorname{diag}(q_i)\), and
\[
 \xi=\sqrt Q\,\sigma_I,\qquad
 Z=\sum_xc_x\sigma_x,\qquad
 \mathsf K=\operatorname{Cov}(\xi),\qquad
 v=\operatorname{Cov}(Z,\xi).
 \tag{LR19}
\]
The signal and target are centered and bounded. Keep a terminal strength \(t>0\) fixed and put \(r_t=(I+t\mathsf K)^{-1}v\). Observe the time-consistent original channel
\[
 O_s=s\xi+B_s,\qquad 0\le s\le t,\qquad
 \mathcal F_s=\sigma(O_u:0\le u\le s).
 \tag{LR20}
\]
The endpoint \(O_s\) is sufficient for the signal under this constant-drift experiment. Its spin posterior is the actual Ising tilt with field \(h_s=\sqrt Q\,O_s\): the term
\(-s\|\xi\|^2/2\) is a spin-independent constant because \(\|\xi\|^2=\sum_iq_i\). Write \(m_A(s)=E[A\mid\mathcal F_s]\), and define the original innovation
\(W_s=O_s-\int_0^s m_\xi(u)\,du\).
For a finite prior, direct Itô differentiation of normalized Bayes weights proves
\[
 dm_A(s)=\operatorname{Cov}_{h_s}(A,\xi)\cdot dW_s ,
 \tag{LR21}
\]
where \(W\) is standard Brownian motion in the observation filtration. For clarity, the Brownian assertion follows from the innovation's zero conditional drift and quadratic covariation \(d[W_i,W_j]_s=\delta_{ij}\,ds\); it is the usual finite-dimensional martingale characterization. Bounded finite signals justify the Bayes derivatives and stochastic integrals on every bounded time interval. No alternative/deleted signal is used.

Since \(\operatorname{Cov}(O_t)=t(I+t\mathsf K)\) and \(\operatorname{Cov}(Z,O_t)=tv\), the best full linear predictor is
\(\ell_t=r_t\cdot O_t\), with energy \(t\langle v,r_t\rangle\).
Its residual conditional expectation has the exact Doob martingale
\[
 M_s=E[Z-\ell_t\mid\mathcal F_s]
     =m_Z(s)-r_t\cdot\big[O_s+(t-s)m_\xi(s)\big].
 \tag{LR22}
\]
Here \(E[O_t\mid\mathcal F_s]=O_s+(t-s)m_\xi(s)\). In particular \(M_0=0\) and \(M_t=m_Z(t)-\ell_t\).

Define the deterministic, time-dependent corrected target
\[
 Z_{s,t}=Z-(t-s)r_t\cdot\xi .
 \tag{LR23}
\]
Differentiating LR22 using LR21, the drift from \(dO_s\) cancels the derivative of the factor \(t-s\). Therefore
\[
 dM_s=\big[\operatorname{Cov}_{h_s}(Z_{s,t},\xi)-r_t\big]\cdot dW_s .
 \tag{LR24}
\]
The corrected spin coefficients are \(c_x-(t-s)\sqrt{q_x}\,r_t(x)\) on \(I\), and \(c_x\) elsewhere. Even when the original \(c\) is nonnegative, these coefficients need not be. The constant vector \(r_t\) and this correction cannot be omitted or replaced by an unsigned source envelope without changing the budget.

Orthogonality of the complete linear projection gives
\(E[m_Z(t)-\ell_t]^2=\|m_Z(t)\|_2^2-t\langle v,r_t\rangle\).
Itô isometry in LR24 thus proves the all-strength identity
\[
 \boxed{\quad
 P_G(t;Z)-t\langle v,(I+t\mathsf K)^{-1}v\rangle
   =\int_0^t E_{\rm original\ output}
       \left\|\operatorname{Cov}_{h_s}
          \big(Z-(t-s)r_t\cdot\xi,\xi\big)-r_t\right\|^2\,ds .
 \quad}
 \tag{LR25}
\]
It includes zero observation rates and singular \(\mathsf K\), since the inverse is \(I+t\mathsf K\). It requires no restriction \(t<1/2\), no current-component normalization and no likelihood-square escort. Every covariance inside the integral is at the actual real field generated by the original observation, and every expectation has its true original output weight.

As an algebraic check, for a centered jointly Gaussian prior the posterior covariance is deterministic:
\(\operatorname{Cov}(\xi,Z\mid O_s)=(I+s\mathsf K)^{-1}v\) in column convention, and
\(\operatorname{Cov}(\xi\mid O_s)=\mathsf K(I+s\mathsf K)^{-1}\).
Using \(v=(I+t\mathsf K)r_t\), the vector in LR24 is then zero for every \(s\), agreeing with equality of nonlinear and linear Gaussian prediction. This check is not an assumption that any Ising scaling limit is Gaussian.

## 5. Passage to the complete plane and the unpaid PC28 condition

The finite identity has a precise safe interpretation at the actual critical scale. At each fixed \(R,t\), keep the finite target support and a finite \(I\subset I_R\), use finite free outer graphs containing them, and keep the rates from LR2 fixed. Take the prescribed free outer-volume limit first. Finite joint spin atoms converge; the fixed finite Gaussian kernels then give convergence of the bounded-target posterior energy, the covariance vector and the linear energy. Thus the limit of the entire nonnegative integral in LR25 exists and equals the difference of these two actual infinite-state finite-record energies.

Then exhaust \(I_R\). Conditional projections give \(P_G(R,t;I)\uparrow P_G(R,t)\). The closed linear spaces give \(L_R(t;I)\uparrow L_R(t)\). Therefore their difference has the limit
\[
 N_G(R,t)=P_G(R,t)-L_R(t)
 =\lim_{I\uparrow I_R}\ \lim_{H\uparrow\mathbb Z^3}^{\rm free}
       \int_0^t E_{H,\rm original\ output}
       \left\|\operatorname{Cov}_{h_s}^{H}
       \big(Z_R-(t-s)r_{H,I,t}\cdot\xi_I,\xi_I\big)
                     -r_{H,I,t}\right\|^2ds .
 \tag{LR26}
\]
Here \(r_{H,I,t}=(I+t\operatorname{Cov}_H\xi_I)^{-1}
\operatorname{Cov}_H(Z_R,\xi_I)\). This ordered limit of complete nonnegative integrals is the definition supplied by the proved identity. Neither the difference nor its integrand is asserted monotone in \(I\). We have not interchanged a critical limit with a time derivative or claimed convergence of the integrands. After LR26 has been defined in the actual complete experiment, \(R\) may change on its already fixed sequence.

Combining LR16 and LR26, the missing complete Gaussian upper bound PC28 is equivalent, for this target and chosen bulk law, to
\[
 \lim_{t\to\infty}\limsup_R N_G(R,t)
       \ \le\ P_T-L(\infty).
 \tag{LR27?}
\]
Indeed at every fixed \(t\), the limsup of the energy is \(L(t)+\limsup_R N_G(R,t)\). The limit in LR27? exists: \(\limsup_R P_G(R,t)\) is nondecreasing and bounded in \(t\), while \(L(t)\) has the finite limit LR18. The known finite-trace lower bound from PC already gives the reverse tail inequality, but not the upper bound. No monotonicity of \(N_G(R,t)\) itself is used.

Under a Gaussian candidate bulk law, \(P_T=L(\infty)\); a sufficient and in this formulation exact remaining condition is
\[
 \lim_{t\to\infty}\limsup_R N_G(R,t)=0.
 \tag{LR28?}
\]
A stronger convenient condition would be \(N_G(R,t)\to0\) for every fixed \(t>0\). Neither condition is proved by LR10, which only supplies the common initial slope. Once PC28 were established for Gaussian records, its all-strength right comparison in PC13,
\(P_E(R,\nu t)\le P_G(R,t)\), would also establish PC28 for the original erasure records after the same ordered limits. This conditional implication preserves their actual rational probabilities.

For a non-Gaussian bulk law the allowance \(P_T-L(\infty)\) in LR27? is essential: genuine nonlinear information can already be present in the limiting trace. Setting that allowance to zero without justification would impose a stronger property than PC28.

## 6. The full-plane hard energy has a limit for these half-space targets

For this section only, use the full Gaussian profile. Peer PD's actual infinite-plane conditional product theorem, after its own critical-continuity argument controlling the outside before the limit, gives
\[
 P_H(R)=E_\mu[Z_R\,\theta Z_R],
 \qquad \theta(x_1,x_\parallel)=(-x_1,x_\parallel).
 \tag{LR29}
\]
This is an adopted separating-plane statement in the original critical free state, not a general interchange of an infinite boundary conditioning and a thermodynamic limit. A compact observed patch is not enough for LR29.

The joint bulk convergence and uniform moments of the fixed smears pass the right side to
\[
 H:=E[\Phi(f)\Phi(f\circ\theta)].
 \quad\hbox{Consequently}\quad
 \mathfrak X=H-P_T
   =E\,\operatorname{Cov}
      \big(\Phi(f),\Phi(f\circ\theta)\mid\mathcal T\big)\ge0 .
 \tag{LR30}
\]
To justify the second equality, the limiting bulk law is reflection invariant and its trace is fixed by reflection, so the two conditional means given \(\mathcal T\) agree. Nonnegativity is also the already proved PC24 projection inequality after LR29; no pointwise conditional covariance sign is claimed here. For this class of fixed half-space linear targets, the limsup in PC23 can therefore be replaced by an actual limit. The remaining question is the vanishing of the displayed averaged conditional covariance, not an oscillation of \(P_H(R)\).

Even a proof of LR27? alone would identify the common large-strength soft/hard gap with \(\mathfrak X\); it would not make that gap zero. Conversely a deletion-screen zero-mean tail together with PC28 would force \(\mathfrak X=0\). The needed screen mean is still open in the freshly read PD/PS/DV line. Concentration of its vacancy covariance and a response upper bound do not prove its mean tends to zero.

## 7. Relation to the actual peer field-response budgets, and failed shortcuts

The late 3.3.2 [JD main](https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/posterior-covariance-deletion-drift.md) and [complete JD review](https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-posterior-covariance-deletion-drift.md) were fetched by their exact blobs and fully read. JD6–JD11 differentiate the original-output expectation of a current-component-weighted covariance-deletion Hilbert–Schmidt square. They retain the alternative mean's innovation drift, the component's true partition-ratio likelihood and the mixed likelihood/covariance quadratic variation. Their initial derivative is nonpositive; their uniform positive-time estimate JD13 remains unproved.

LR21 uses the same standard normalized finite Bayes innovation identity, also explicitly derived in JD, and that overlap is credited. The different object in LR25 is the error of a fixed target's optimal complete linear predictor. Its time-dependent correction removes exactly that linear projection, leaving one original posterior covariance vector in a nonnegative integral. There is no deleted graph, source-pair law, partition-ratio component weight or Hilbert–Schmidt covariance difference in LR25. Thus the formula is not a replacement for JD's current budget and does not claim JD13 from its initial contraction. The core martingale derivation was communicated to the coordinator before the late JD intake; the frozen text incorporates that intake and its precise boundary.

The earlier fully read EH main and complete escort/obstruction review show why replacing an actual tilted covariance by its zero-field value is not automatic. DSS bounds the relevant covariances in the ways stated by those sources; it does not put the full conditional covariance operator below the original operator in Loewner order. In particular compactness of \(\mathsf K_R\) and its limit does not by itself bound every conditional high-mode response in LR26. No such conditional operator domination is used in LR12–LR16.

The separate [MD theorem](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-local-information-decoupling-batch16.md) proves that the whole original output becomes independent of a sufficiently small deterministic set of microscopic spins, and removes the logarithm from the SQ square-row bound used in DV. This does not pay LR26: its target is a macroscopic sum, its covariance vector ranges over the entire growing plane, its target correction is signed and strength dependent, and it requires response at positive times. A small change of each fixed local marginal cannot be summed over that experiment without an additional uniform budget.

These distinctions leave several tempting shortcuts invalid: the finite-test weak limit does not imply complete-record posterior convergence; linear covariance convergence does not imply nonlinear prediction convergence; a nonpositive initial derivative of a different budget does not control the interval \(0<s<t\); an unsigned thermal response does not yield a normalized positive connected four-point amplitude; and taking \(t\to\infty\) at fixed \(R\) reverses the order needed in LR27? and PC28.

## Source and verification boundary

QT, PC and their complete reviews supply the already adopted SQ envelope, trace, operator norm limit, DSS half-jump and original-channel comparison. The finite-test replacement PR main and complete review were read as background; its artificial smoothing is not inserted anywhere in LR5 or LR25. Peer PD, PS, CL, EH and all their named complete reviews were fully read; PD's true infinite hard-plane identity is the only new peer theorem used in §6. DV main and complete review were fully read late and are used in the companion MD's credited improved corollary, not as a premise for LR25. JD and its complete review were fully read and reconstructed as described in §7. NT main was screened in full without reading its companion review, and none of its new native-thermal conclusions is an input here.

The fresh algebraic proofs here are LR6–LR10, the full vector/resolvent limit LR13–LR18, and the residual-martingale identity LR22–LR28?. No numerical evidence is claimed. The zero-rate and Gaussian-prior calculations are algebraic checks, not critical-model tests. The finite outer-volume and complete-record limits are recorded separately from any scale or strength limit. Only new own-unit files and scratch provenance were written. All unanswered conditions retain question marks, and the original non-Gaussian conformal-limit objective remains open.
