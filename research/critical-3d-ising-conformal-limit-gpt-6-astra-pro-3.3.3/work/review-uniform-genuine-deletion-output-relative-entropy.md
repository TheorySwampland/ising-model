# Complete independent review of genuine-deletion output relative entropy

Adopted in Ising 3.3.3, batch 72. This is the one complete new independent nonauthor review of DO; its frozen 275-LF body is unchanged. Root and review_native_initial_cost are authors. The reviewer's older ID authorship and separate IHR/CT roles remain disclosed. [Exact frozen bodies and reversible adoption](../input/genuine-deletion-output-intake/frozen-manuscripts.json); [source audit](../input/genuine-deletion-output-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **current_six_degree_continuation**. Reviewed authors: **review_native_initial_cost**, with root's explicitly disclosed author-side contributions.

## RDO1. Verdict, exact version and independence

**PASS for DO1–DO28 in their stated finite-domain, fixed-scale, actual-current and same-SQ scopes. No mandatory mathematical correction was found.** The uniform genuine-free-deletion density budget, the physical-coordinate comparison of two actual outputs, and their averaged two-way relative-entropy consequence are proved by the submitted argument. The result does not bound the actual likelihood second moment or solve the original conformal-limit problem.

The reviewed main is the exact frozen v1 at logical path genuine-deletion-output-comparison/uniform-genuine-deletion-output-relative-entropy.md: **38,756 UTF-8 bytes, 489 LF, SHA256 e7cd5bac504dcdb51a3ded05628b5f8725e78aecfbe8d956c04e569a56d17fb5, Git blob 350c05e2e7992b55309039eebf542ad85f05e141**. Its 499-LF source ledger, 181-LF primary-reading scope and 269-LF author freeze were also read completely and independently fetched by their frozen blobs. The freeze records author freeze at 12:31:04 UTC; the parent reports completion of all four readbacks at 12:31:25 UTC. These are distinct events.

This reviewer did not participate in the new DO domain-transfer, output-transport or entropy proof before its freeze. Root and the DO writer are authors, not independent reviewers of this manuscript. This reviewer authored the older ID input and the separate new IHR/CT continuations; those roles are disclosed rather than treating an audit of an input as independent review of its author's own old proof. The already independently reviewed ID theorem is an explicit premise. The contemporaneous CT application of ID/NW to the same bounded covariance observable is not a premise of DO. Reviewing DO does not serve as a new independent review of ID, IHR or CT.

Every one of the fourteen repository source bodies listed in the companion ledger was freshly fetched at its exact immutable pin, checked against its Git blob and UTF-8 identity, and read completely during this DO review. Necessary official DSS and Lehec proof passages were independently reopened and read as specified in RDO14. Earlier PASS labels were not used in place of reconstructing the new deductions. No numerical test, script import, floating search or modification of an author/source artifact was performed.

## RDO2. Original parameters and the fourth-order domain transfer

The reference quantities throughout are those of DO1: the original full Gaussian weight \(w_i=\exp(-|i|_2^2/(2R^2))\), \(W=\sum w_i\), \(\lambda=(G*w)(0)\), \(V=G(w,w)\), \(D=-\kappa_4(X_w)=2V^2\delta\), and \(q_i=w_i/\lambda\). The stated comparisons \(V\asymp W\lambda\), \(G*w\le\lambda\), and the selected-scale covariance envelope belong to the existing original SQ. Their use does not create a new sequence or prove an all-real-scale envelope. The ordinary infrared bound is used only where explicitly indicated in NW's second alternative.

For a finite induced free domain \(H\), the actual signal is \(\zeta_i^H=\sigma_i\) on \(H\) and zero elsewhere. Embedding \(H\) in a finite \(K\), setting incident couplings and source coefficients outside \(H\) to zero, makes its fourth cumulant exactly the cumulant of the surviving source on this auxiliary graph. Isolated fair spins there have zero source coefficient. They do not become additional channel signals.

The finite CLK1–CLK16 proof uses two original Ising replicas and their exact normalized four-state clock representation; it allows every physical coincidence. Its fourth-deficit comparison allows increasing those zero couplings to the original couplings on \(K\). Entrywise \(-U_4\ge0\) then allows increasing the nonnegative source coefficients. Therefore
\[
 0\le D_H\le D_K,\qquad V_H\le V_K,\qquad 0\le G_H(i,j)\le G_K(i,j).
\]
At fixed \(R\), increase \(K\). Finite spin moments converge; the deterministic \(\ell^1\) tail of \(w\), together with \(|\sigma_i|\le1\), controls the second and fourth source moments. This gives DO3 with the original \(D,V,G\). No domain comparison for higher mixed cumulants, or for a covariance matrix in Loewner order, is involved.

The CLK comparison was checked through its original all-label finite proof, not extrapolated from a distinct-label formula. For the four-state real characters, lifting two angle fields to matched-parity eight-state fields expresses each product of character sums and differences as a sum of squares when the number of differences is even; inversion cancels it when that number is odd. Expanding the exponential with the nonnegative coefficients \(J_e+\kappa_e\) and \(J_e-\kappa_e\) therefore proves normalized character domination, with the mixed product of partition functions retained. The exact two-replica trigonometric identity is \(F_{+,L}=-U_L/2\), also for repeated labels. Taking \(J\ge\kappa\ge0\) proves the fourth-deficit comparison needed here. This is a four-state clock spin argument, not a deletion-clock process or an arbitrary-order current-phase assertion.

## RDO3. Absolute higher cumulants and the uniform tensor estimate

The needed finite FO assertion is an absolute common-positive-source statement. For \(Y=\sum a_i\sigma_i\), \(a_i\ge0\), \(v=EY^2\) and \(d=-\kappa_4(Y)\), its scalar Gaussian-spectator bound is
\[
 0\le(2r-1)!!v^r-EY^{2r}
 \le \binom{2r}{4}(2r-5)!!\,v^{r-2}d .
\]
Together with pointwise Wick domination, the moment-cumulant formula gives, for
\(T_r=\sum_{\boldsymbol i}\prod a_{i_j}|\kappa_{2r}(\boldsymbol\sigma_{\boldsymbol i})|\),
\[
 T_r\le (2r-1)!!v^r-EY^{2r}
 +\sum_{\substack{\pi\ {\rm even}\\
        \pi\ne{\rm one\ block},\,\pi\ne{\rm all\ pairs}}}
       \prod_{A\in\pi}T_{|A|/2}.
\]
Induction applies to every proper non-pair block. A product containing \(k\ge1\) such blocks is at most \(C_r v^{r-2k}d^k\), and \(d\le2v^2\) reduces it to \(C_rv^{r-2}d\). The finite partition count is absorbed at each fixed order. This reconstructs FO19–FO21 and its use in DO4, without assuming a sign for a mixed cumulant of order six or higher. For a nonempty finite full-support Ising law a nonzero positive source has positive variance; the zero-source case is treated directly.

Apply this with \(a=w\mathbf1_H\), then DO3. The result is exactly DO4 with the original \(V^{r-2}D\). In particular the \(r=2\) case is the fourth deficit itself. Ordered tuples, repeated sites, and indices outside \(H\) are all covered; the last type contributes zero.

The other half of the interpolation is not obtained by a scalar bound. FO's all-label pair-avoidance majorant gives a finite positive sum of fractional matching diagrams. In the squared diagrams every formal vertex has weighted degree two and a pair has weight at most \(2-2/(r+1)\). Replacing \(G_H\) by \(G\) is permitted termwise. Raising to \(1+1/(2r)\) gives pair weight at most \(2-1/(r+1)<2\). For a cluster of \(a\ge3\) formal vertices, its internal exponent is at most \(a(1+1/(2r))\), and
\[
 3(a-1)-\frac32a\left(1+\frac1{2r}\right)>0.
\]
The smallest endpoint margin is \(3/8\), at \(r=2,a=3\). These strict margins verify the discrete minimum-spanning-tree summability used in FO. Its lattice ball estimate keeps microscopic coincidence atoms, and its long-edge bin is unconstrained; there is no continuum-only replacement of the lattice sum.

With the original probability weights \(\varpi_i=w_i/W\), the normalized kernel
\(F=(W/\lambda)^r|\kappa_{2r}(\boldsymbol\zeta^H)|\)
therefore has \(\int F\le C_r\delta\) and \(\int F^{2+1/r}\le C_r\). Interpolating the squared integral uses the power
\((p-2)/(p-1)=1/(r+1)\), \(p=2+1/r\). Restoring the channel factors cancels all \(W/\lambda\) factors:
\[
 \|\kappa_{2r}((\sqrt{S_I}\zeta_I^H)^{\otimes2r})\|_{\rm HS}^2
 \le C_r\alpha^{2r}\delta^{1/(r+1)}.
\]
This proves DO5–DO6 uniformly in \(H,I\). It excludes covariance order \(r=1\), uses no surviving-site probability normalization, and gives no all-order growth control on \(C_r\).

## RDO4. The posterior comparison and the Fisher cancellation

For \(A=\sqrt S G_H\sqrt S\), the Schur vector \(\sqrt w\) and \(G_H*w\le G*w\le\lambda\) give \(\|A\|\le\alpha\), including zero-signal rows. The triangle trace is a sum of nonnegative products bounded by the original same-SQ triangle sum, so \(\operatorname{Tr}A^3\le C\alpha^3\). This is DO7 and the MG input. It is not a trace-square estimate with a discarded logarithm.

The finite posterior retains nonnegative couplings and has arbitrary real fields \(\sqrt{s_i}Y_i\). DSS Corollary 1.3, after differentiation in one nonnegative coordinate perturbation, bounds its covariance entry by the zero-field \(G_H(i,j)\); FKG supplies nonnegativity. This use of the theorem allows hidden vertices outside the observation set. Deleted zero-signal coordinates are deterministic. No monotonicity along an arbitrary field ray is used.

Under a continuous Gaussian exposure from time zero to the stated channel, the innovation quadratic variation for the conditional mean \(m_i\) gives
\[
 E m_i^2\le\sum_j s_jG_H(i,j)^2.
\]
The relative score against the matched covariance Gaussian is \(\sqrt{s_i}\) times the difference between the complete nonlinear predictor of \(\zeta_i^H\) and its optimal linear predictor. Conditional expectation orthogonality therefore gives the exact weighted difference of their energies. The weighted linear energy is \(\operatorname{Tr}(A^2(I+A)^{-1})\). Only after this subtraction is the displayed innovation bound applied:
\[
 J_H\le \operatorname{Tr}A^2-
       \operatorname{Tr}(A^2(I+A)^{-1})
     =\operatorname{Tr}(A^3(I+A)^{-1})\le C\alpha^3.
\]
This verifies DO8, including the physical-coordinate convention and the absence of an unsupported matrix comparison for nonlinear prediction errors.

Let \(B(y)=\sqrt S\operatorname{Cov}(\zeta_I^H\mid Y=y)\sqrt S\).
It is PSD; its entries are between zero and those of \(A\). For signed \(v\),
\(v^TBv\le |v|^TA|v|\le\alpha|v|^2\), hence \(0\preceq B\preceq\alpha I\).
Direct differentiation gives
\[
 \nabla_y^2\log(p_H/Q_H)=B-A(I+A)^{-1}.
\]
Both terms on the right are PSD and at most \(\alpha I\), which proves the norm bound \(\alpha\) in DO9. It does not require \(B\preceq A\).

## RDO5. Matched moments, with the actual tilt as anchor

The MG calculation in whitened coordinates must be kept distinct from RDO4's physical Hessian. Writing \(C=I+A\), its Hessian is
\(C^{1/2}BC^{1/2}-A\).
For \(\kappa=\|A\|<1\) its lower bound is \(-A\succeq-\kappa I\), while its upper bound is
\(\kappa C-A=\kappa I-(1-\kappa)A\preceq\kappa I\).
Thus the same \(\kappa\), not a missing extra whitening factor, controls the whitened Hessian.

For \(\phi(t)=\log E_\gamma e^{th}\) and \(M(t)=E_{\gamma_t}|\nabla h|^2\), the tilted measure has curvature at least \(c_*=1-\max(p,r)\kappa>0\) on \([-r,p]\). Its dimension-free Poincaré inequality and
\(\nabla|\nabla h|^2=2(\nabla^2h)\nabla h\) give
\[
 |M'(t)|\le(2\kappa/c_*)M(t),\qquad
 \phi''(t)\le c_*^{-1}M(t).
\]
The anchor is the actual output tilt \(1\):
\(M(1)\le(1+\kappa)\operatorname{Tr}A^3\).
Gronwall transports this to the finite tilt interval. Integrating \(\phi''\), using \(\phi(0)=\phi(1)=0\), yields the positive and inverse moments in DO10 with exponent \(C\alpha^3\). Smooth truncations are justified by the fixed finite experiment's quadratic-growth log density and strictly positive tilt curvature.

This reconstruction checks the fixed-exponent restriction \(\max(p,r)\alpha_0<1\). It neither gives arbitrary moments at a fixed strength nor takes an infinite-dimensional Hessian. At the stronger channel \(4\alpha\), the exponents actually needed are allowed because \(4\alpha_0\le1/16\).

## RDO6. Complete density tail and the strength-normalized defect

The exact finite Fock transform in DO11 follows by integrating the Gaussian noise conditional on the bounded spin vector. The exponential \(\exp(-v^TTATv/2)\) cancels the covariance term of the cumulant expansion at zero. Spin flip removes odd terms. Each nonconstant degree-\(n\) coefficient consequently consists of even cumulant blocks of sizes at least four.

For every fixed partition, apply RDO3 to each block and the contraction \(T=(I+A)^{-1/2}\) to each leg. Tensor-product norms multiply and symmetrization contracts. A finite square-of-a-sum estimate absorbs only a degree-dependent number of partitions. For \(n\le2m\), \(\alpha^n\le\alpha^4\) and every surviving defect power is at least \(1/(m+1)\). This proves DO12 with the correct Hermite normalization \(1/n!\). There is no covariance-pair block whose trace-square norm was ignored.

For the tail, degrading the actual stronger channel by a factor \(1/2\) plus independent noise exactly reproduces the weak channel on the same prior. The two matched Gaussian references give the Mehler matrix
\[
 M=\tfrac12(I+A)^{-1/2}(I+4A)^{1/2},\qquad
 \|M\|^2\le17/65,\qquad 3\|M\|^2<1.
\]
These factors commute because they are functions of this one \(A\). The statement supplies no commutativity for different domains. The strong matched density has mean one, and DO10 gives
\(E_\gamma\nu_4^2-1\le C\alpha^3\).
Keeping this subtraction, Hermite orthogonality gives
\[
 \sum_{n\ge1}3^n\|D_n\|_{\rm HS}^2/n!\le C\alpha^3.
\]
Its tail beyond \(2m\) is at most \(C\alpha^3 3^{-(2m+1)}\), exactly DO13.

Dividing by \(\alpha^3\), bounding the remaining factor \(\alpha\) by \(\alpha_0\), and taking the stated infimum over fixed \(m\) proves DO14. The infimum is bounded by any one fixed \(m\) bound. On a specified same-SQ branch with \(\delta_R\to0\), first fixing \(m\), then taking \(R\), then increasing \(m\), proves \(e_R\to0\). No bound on the growth of the finite-degree constants is required. BD review RD14 already contains the unpunctured strength-normalized statement; DO correctly credits that result and adds the genuine-domain uniformity.

## RDO7. Deterministic infinite domains and countable observations

Every deterministic induced domain has the free state obtained from finite free exhaustions: finite even spin moments are monotone and odd moments vanish. This defines the stated state without claiming uniqueness for every possible boundary condition. For a finite hole, ID identifies it with the original state's bounded positive local interaction-removal reweighting.

At fixed finite \(I\), convergence of the finite spin marginal gives convergence of the actual finite Gaussian-mixture density. Its signal vectors remain uniformly bounded. The first and second derivatives and the strictly positive matched Gaussian density converge pointwise as well. Fatou therefore passes the nonnegative Fisher and moment integrals and the matched chi-square estimate; the pointwise Hessian inequality also passes. This justifies the first stage of Section 5 without higher-cumulant monotonicity.

For fixed \(H,R\), let \(I\) increase on the common countable physical coordinate space. The references are consistent centered Gaussian laws with the principal covariances \(C_{H,I}\). The likelihoods \(dp_{H,I}/dQ_{H,I}\) form a mean-one martingale under that unwhitened \(Q_H\). A uniform positive third moment gives uniform integrability and convergence in \(L^2\). The limit has all the prescribed actual finite marginals. Fatou for the inverse second moment forces the limit to be strictly positive \(Q_H\)-almost surely, so the actual and matched laws are equivalent. DO15 follows; \(\operatorname{KL}\le\chi^2\) uses the mean-one density.

This argument uses neither consistent window-dependent whitenings nor an \(\ell^2\)-valued infinite Gaussian sample. All physical Fisher and transport calculations below remain finite-window calculations. For any two domains, entrywise \(0\le G_H\le1\) gives
\[
 \Gamma(H_0,H_1)\le\left(\sum_iq_i\right)^2<\infty
\]
at fixed \(R\), including unordered domains. This bound establishes fixed-scale finiteness only.

## RDO8. Transportation in the same physical coordinates

Put \(\Delta=C_1-C_0\), \(g=\|\Delta\|_{\rm HS}^2\). Both \(C_k\) and their interpolation are at least \(I\). The Hessian of \(-\log\det\) in direction \(\Delta\) is
\(\|C_t^{-1/2}\Delta C_t^{-1/2}\|_{\rm HS}^2\le g\).
Its Bregman integral has factor \(1/2\), and Gaussian relative entropy has another factor \(1/2\). Thus each direction satisfies \(\operatorname{KL}(Q_1\Vert Q_0)\le g/4\).

The common-square-root coupling also has squared cost at most \(g/4\), even if \(C_0,C_1\) do not commute. Indeed, with \(T=C_1^{1/2}-C_0^{1/2}\),
\[
 \Delta=C_1^{1/2}T+TC_0^{1/2}.
\]
The Hilbert–Schmidt inner product with \(T\) is at least \(2\|T\|_{\rm HS}^2\) because both square roots are at least \(I\). Cauchy–Schwarz bounds it above by \(\|\Delta\|_{\rm HS}\|T\|_{\rm HS}\). Hence \(\|T\|_{\rm HS}^2\le g/4\). Cancellation of the two cross terms in the Sylvester identity does not require their commutation.

The standard Gaussian transportation-entropy inequality used here follows from Lehec's endpoint entropy-drift representation. Under Wiener measure tilted by the endpoint density, the coordinate process is a Brownian motion plus a drift with expected integrated squared energy \(2\eta\). Its endpoint displacement has squared mean at most that energy by time-one Cauchy–Schwarz. Thus \(W_2^2(\nu,\gamma)\le2\eta\). Push this coupling through \(C_k^{1/2}\) to obtain \(W_2^2(p_k,Q_k)\le2\|C_k\|\eta_k\). The printed representation relies on its stated martingale representation/Girsanov/localization facts; those foundational results are not newly claimed here.

The \(W_2\) triangle inequality and the square of a sum of three nonnegative numbers give
\[
 d^2:=W_2^2(p_0,p_1)
 \le6(1+\alpha)(\eta_0+\eta_1)+\tfrac34g=:L.
\]
This proves DO17–DO18 with the displayed constants and in one common Euclidean coordinate system.

## RDO9. Both entropy directions and both Fisher anchors

Covariance matching makes the expectation under \(p_1\) of the Gaussian log ratio \( \log(Q_1/Q_0)\) exactly its expectation under \(Q_1\). It is a quadratic polynomial. Therefore
\[
 \operatorname{KL}(p_1\Vert p_0)
 =\eta_1-\eta_0+\operatorname{KL}(Q_1\Vert Q_0)
 +(E_{p_0}-E_{p_1})h_0,
\]
with the symmetric identity on exchanging the indices. Finite mixtures have positive smooth densities, finite quadratic moments and at most quadratic relative log densities, so these expectations are legitimate.

In an optimal coupling, expand \(h_0(Y_1)\) about \(Y_0\). Its gradient is integrated under \(p_0\), and the physical Hessian bound gives
\[
 |(E_{p_1}-E_{p_0})h_0|\le\sqrt{J_0}\,d+\tfrac12\alpha d^2.
\]
For the other direction, expand \(h_1(Y_0)\) about \(Y_1\); its gradient is integrated under \(p_1\). Add the two entropy identities first. Their signed matched entropies cancel. With RDO8,
\[
 {\rm SKL}(p_0,p_1)
 \le\tfrac12g+(\sqrt{J_0}+\sqrt{J_1})\sqrt L+\alpha L.
\]
This is DO20. Applying a Fisher estimate at only one endpoint would not establish it.

Substitute \(g=\alpha^2\Gamma_I\), \(J_k\le C\alpha^3\), and \(\eta_k\le\alpha^3e_R\). This yields exactly DO21, including its \(12(1+\alpha)\alpha^3e_R\) term. For countable records, relative entropy is the supremum of increasing finite-coordinate entropies. One proof uses its bounded-test variational formula and martingale approximations of bounded tests under \((p_0+p_1)/2\), which converge in both laws. The finite bound with \(\Gamma_I\le\Gamma\) therefore passes to each direction and their sum. It also proves mutual absolute continuity of the two actual complete output laws. No infinite-dimensional optimal coupling was assumed.

## RDO10. The genuine deletion likelihood removes all of \(C\)

ID supplies the actual free-hole spin law. For fixed finite \(C\), set
\[
 L_C=\exp\{-\beta_c\sum_{e:e\cap C\ne\varnothing}\sigma_e\},
 \qquad a_C=E_\mu L_C>0.
\]
Every incident original edge is counted once, including edges internal to \(C\). The measure \(L_C\mu/a_C\) consists of the free complement and independent fair spins on \(C\). The latter are auxiliary to the identity and are not observed with a spin signal.

On the original joint spin/channel space let
\[
 W_C=L_C\exp\{-\sum_{i\in C}\sqrt{s_i}Y_i\sigma_i\}.
\]
Conditionally on the spins, each of these finitely many channel factors has expectation \(e^{-s_i/2}\), so \(EW_C=a_Ce^{-s(C)/2}\). Under its normalized reweighting the identity
\[
 \varphi(y-\sqrt{s}\sigma)e^{-\sqrt{s}y\sigma+s/2}=\varphi(y)
\]
replaces the channel at a deleted vertex by pure noise. The complement keeps the same original rates and its actual free Ising prior. Taking the conditional expectation onto the full output proves DO23, with exactly \(e^{s(C)/2}/a_C\).

The random variable \(W_C\) is positive and integrable. Its finite-window conditional expectations are a uniformly integrable martingale of that one variable. Their limit defines the full density, which is positive almost surely and has mean one. In a window not containing all of \(C\), integration of the unobserved channels cancels their \(e^{s_i/2}\) factors. The remaining factor is \(e^{s(C\cap I)/2}\), while the spin prior is still deleted on **all** of \(C\). Thus the finite expression is exactly NW5, not the law obtained by deleting only \(C\cap I\).

The two finite logarithmic integrals in DO24 follow from DO21 and this density. Their sum is \(E_p[(D_C-1)\log D_C]\). No step identifies it with \(E_pD_C^2\), and no entropy estimate here implies that second moment.

## RDO11. The original complete current record and the NW mean

The law in DO22 is precisely the pair-plus-vacuum part of ID10/ID13. Its ordered endpoints have weights \(w_xw_yG(x,y)/V\); the first current has parity sources \(\{x\}\triangle\{y\}\) and the second is an independent original vacuum. The complete positive-union component includes an isolated repeated physical root. It is not a double-vacuum root law, an individual-current odd component, a collision-conditioned four-source law or a posterior current.

The inherited fixed-source complete-record convergence, followed by the summable endpoint coefficient tail, gives ID10's TV convergence on the countable complete marked-record space. This includes the internal integer counts and colors. It does not assert TV convergence of the entire infinite currents. The root record is sampled independently of the new Ising configurations and noises used in the two output experiments.

For each fixed \(C\), covariance convergence on the genuine free complement and the fixed-\(R\) double \(q\)-tail give \(\Gamma_{\Lambda,C}\to\Gamma_C\). Define the finite observable using \(C\cap\Lambda\) on records not yet contained in the box. It is bounded by \((\sum q)^2\) uniformly in every record and box. Consequently
\[
 |E_{\mathcal Q_{R,\Lambda}}\Gamma_{\Lambda,C}
       -E_{\mathcal Q_R}\Gamma_C|
 \le2(\sum q)^2\,{\rm TV}(\mathcal Q_{R,\Lambda},\mathcal Q_R)
       +E_{\mathcal Q_R}|\Gamma_{\Lambda,C}-\Gamma_C|\longrightarrow0 .
\]
This is ID's existing bounded-descendant argument. It needs no uniform box threshold over all random finite components.

The NW input was also checked beyond its stated bound. Its signed-field component identity, differentiated twice at zero with all labels retained, gives
\[
 \bar B(i,j):=E_{\mathcal Q}B_C(i,j)
 =-\kappa_4(X,X,\sigma_i,\sigma_j)/(2V).
\]
GKS for the positive expansion of \(X^2\) gives
\(0\le\bar B(i,j)\le F_iF_j/V\). Contracting gives
\(\sum b_ib_j\bar B(i,j)=\delta V\).
With \(a=\lambda/W\), \(\varpi=w/W\), and \(c=\bar B/a\), this is \(0\le c\le C\), \(\int c\,d\varpi^{\otimes2}\asymp\delta\). Entrywise \(B_C^2\le G B_C\), together with the original selected-scale kernel's weak-\(L^2\) tail, bounds the mean square difference by \(C(L\delta+L^{-1})\). Taking \(L=\delta^{-1/2}\) yields \(C\sqrt\delta\). The ordinary infrared weak-\(L^3\) alternative gives \(C(R^2/\lambda)\delta^{2/3}\).

NW28 states this first as an outer \(\limsup\), with genuine finite \(V_\Lambda\), unchanged \(q_R\), and a threshold that can depend on \(R\). Its normalizer converges at fixed \(R\). The preceding complete-record passage now identifies that limit with the actual \(\gamma_R\), proving DO25. No positive-time likelihood estimate or sign for a restricted hit sub-sum was borrowed from NW.

## RDO12. Averaging, uniform strength and the limit order

Average DO21 with \(H_0=\mathbb Z^3\), \(H_1=\mathbb Z^3\setminus C\) under that same original root law. Concavity of the square root is sufficient; no exponential moment of \(\Gamma_C\) is used. Dividing by \(\alpha^2\) gives precisely
\[
 \frac{E_{\mathcal Q_R}{\rm SKL}(p_R,p_{R,C}^0)}{\alpha^2}
 \le \tfrac12\gamma_R
 +2\sqrt C\sqrt\alpha\,
      \sqrt{12(1+\alpha)\alpha e_R+\tfrac34\gamma_R}
 +12(1+\alpha)\alpha^2e_R+\tfrac34\alpha\gamma_R.
\]
The powers of \(\alpha\), including the outer \(\sqrt\alpha\), are correct. The right side is bounded by the same expression at \(\alpha_0\). Thus \(e_R,\gamma_R\to0\) on any specified same-SQ Binder-vanishing branch proves DO27 uniformly over every \(0<\alpha\le\alpha_0\). The assertion includes vanishing strength schedules within this range; it does not include large-strength limits.

Before the outer limit, all finite domains already satisfy the original-parameter DO14. The same bound uses \(E_{\mathcal Q_{R,\Lambda}}\Gamma_{\Lambda,C}\), independent of \(\alpha\). Its fixed-\(R\) convergence therefore proves the finite-law \(\limsup\) statement and also permits the indicated supremum inside that \(\limsup\). This proves an upper bound, not convergence of finite-box entropy values. The actual finite root normalizer is \(V_{R,\Lambda}\); it never renormalizes \(q_R\), \(D\), or \(e_R\).

Finally the two joint laws of root record and output have exactly the same countable record marginal. The relative-entropy chain rule gives DO28 in each direction. Since each output experiment uses fresh spins/noise independently of that auxiliary record, the result must not be reinterpreted as a theorem for a native record coupled to the observed spin sample.

## RDO13. Scope accepted and scope left open

The verified gain is a uniform matched-density budget for all genuine deterministic free deletions, followed by a two-way comparison of actual small-strength outputs and an original pair-plus-vacuum averaged entropy budget. The finite fourth comparison, the fixed-degree absolute cumulant theorem, the complete matched tail, and both physical Fisher anchors have separate justified roles.

The proof leaves the positive-time \(\Xi_C=E_pD_C^2\) budget, native information lower bound, mean plane-screen contraction and scale-first hard-boundary recovery open. It neither selects nor proves existence of a branch with \(\delta_R\to0\). It does not identify a Gaussian conditional Ising law, prove covariance Loewner monotonicity, supply all-order mixed cumulant signs, establish the requested fixed pure-power normalization, or construct the full non-Gaussian conformal scaling limit. DF/JD and any later unreviewed direction were not read or used as proof inputs.

All finite-window and finite-source/record passages take place at fixed \(R\). The original same-SQ scale limit follows them. The statement is accepted at these exact quantifiers and with no required revision.

## RDO14. Actual source depth and preservation

The companion ledger binds every repository path, immutable commit, exact byte/LF/SHA256/Git-blob identity, this review's complete read interval, and the particular proof role. CLK/CLKR, FO/FOR, MG/MGR, BD/BDR, MP/MPR, NW/NWR and ID/IDR were all read in full. MP/MPR were checked for overlap and limitations; their target-prediction theorem is not an extra premise. The foundational sources already adopted by these papers retain their own stated scopes; this is not a fresh complete audit of every ancestor.

For official [DSS], this reviewer independently read renderer lines **35–80 and 111–291**, including the model, Theorem 1.1, its induction and Lemma 2.1, and both printed Corollary 1.3 proofs. The induction is on the finite vertex/positive-coupling parameters; its one-field comparison and finite rational reduction support the arbitrary-real-field covariance consequence actually used. The theorem's remarks explicitly prevent replacing that consequence by field-ray monotonicity. No full-paper read is claimed.

For official [Lehec], the independently read ranges are **143–309 and 395–694** of the published PDF renderer. These include Theorem 2 and its printed entropy-representation proof sketch, the endpoint bridge construction, and the transport inequality/proof passages. Page-spanning formula lines were included, not dropped by the renderer's multi-page line labels. The cited standard stochastic-analysis foundations retain their original status. Retrieval-capture identities in the separate scope record hash serialized tool returns, not complete original HTML/PDF bytes.

The 489-LF author proof, its three companion records and all fourteen source bodies remained byte-for-byte unchanged. This review creates only new review artifacts. No repository path/ref, peer file, author freeze or Forum message was modified. The self-read and exact store/blob/full-readback protocol, with its final UTC timestamp, is bound by the independent review freeze.

[DSS]: https://arxiv.org/html/2107.09243v3
[Lehec]: https://www.numdam.org/item/10.1214/11-AIHP464.pdf
