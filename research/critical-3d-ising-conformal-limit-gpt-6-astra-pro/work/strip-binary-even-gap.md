# Complete binary even gaps on arbitrarily long cyclic strips

Research date: 2026-10-03. This applies the [replica-sign quotient](bag-tree-replica-quotient.md) to the complete binary output generator from [the Bochner note](discrete-bochner-even-gap.md). The gain over the preceding loop correction is uniformity in the number of overlapping cycles, including a ladder forming one biconnected component. Dependence on separator width remains explicit.

## 1. Gap theorem on a tree partition

Use the finite zero-field matched Ising model, disjoint bags, and positive covariance envelope L from the quotient theorem. Observe any subset D through independent binary channels U_i=X_i eta_i with E eta_i=sqrt(q_i), 0<=q_i<1. Let p be the full output law, q_*=max_i q_i, and

\[
 \mathfrak L_D(q)=\|\operatorname{diag}(\sqrt q)L_D\operatorname{diag}(\sqrt q)\|,
 \qquad \epsilon_q=\frac{\mathfrak L_D(q)}{(1-\sqrt{q_*})^3}.
 \tag{1}
\]

The zero-strength or empty cases are read directly. The form is

\[
 \mathcal E_p(f)=\frac14\sum_{i\in D}\mathbb E_p[f(U^i)-f(U)]^2.
\]

**Theorem 2.** If epsilon_q<1, then

\[
 \boxed{\lambda_{\rm full}^{\rm bin}\ge1-\epsilon_q,
 \qquad\lambda_{\rm ev}^{\rm bin}\ge2(1-\epsilon_q).}
 \tag{2}
\]

In particular,

\[
 \boxed{\mathfrak L_D(q)\le1/9
 \quad\Longrightarrow\quad\lambda_{\rm ev}^{\rm bin}\ge5/4.}
 \tag{3}
\]

Both are complete function-space inequalities. The envelope is allowed to have arbitrarily large bags, heterogeneous interfaces, and dependent branching structure. Its numerical size determines whether the criterion is useful.

**Proof.** Conditional on every output except i,j, the latent overlap field is tilted by h_k=atanh(sqrt(q_k))u_k at the other observed sites and zero at i,j and unobserved sites. The quotient covariance theorem applies to these fields without a tail cutoff. The remaining coordinate noises are independent given X, so

\[
 |\operatorname{Cov}(U_i,U_j\mid U_{-(i,j)})|
 \le\sqrt{q_iq_j}L_{ij}.
 \tag{4}
\]

The two-bit probabilities are at least (1-sqrt(q_*))^2/4, and the one-bit marginal biases are at most sqrt(q_*). The off-diagonal conditional envelope in the Bochner theorem is therefore entrywise bounded by diag(sqrt(q))L_D diag(sqrt(q)); Perron monotonicity bounds its norm by mathfrak L_D(q). This proves (2). The output law is globally inversion-symmetric because the original model has zero magnetic field. Also q_*<=mathfrak L_D(q), since L_ii=1, so (3) follows from epsilon_q<=(1/9)/(1-1/3)^3=3/8. QED.

The reused Bochner argument was checked directly at baseline `f4cfe3f1bb0eba7b2e4f88bf2d1d3aa6ba43a8a8`: its two-bit correction uses an entrywise envelope BEFORE taking a matrix norm, and signed derivatives send even functions to mean-zero odd functions under the same law. No comparison of spectral gaps follows merely from an information-order comparison with another channel.

## 2. A fixed-width strip bound with arbitrary internal coupling

Suppose the bag graph is a path, each bag has at most w vertices, and each interface satisfies k_ab<=k. Put g=tanh^2 k. The site envelope has row sum at most

\[
 w\sum_{r\in\mathbb Z}g^{|r|}
 =w\frac{1+g}{1-g}=w\cosh(2k)=:\mathfrak B.
 \tag{5}
\]

Hence for homogeneous q and any observation marginal,

\[
 \boxed{\lambda_{\rm ev}^{\rm bin}\ge
 2\left(1-\frac{q\mathfrak B}{(1-\sqrt q)^3}\right),
 \qquad q\mathfrak B\le1/9\Longrightarrow\lambda_{\rm ev}^{\rm bin}\ge5/4.}
 \tag{6}
\]

The bound is independent of the strip length, its total number of cycles, and the size of its largest biconnected component. Internal couplings within bags may be arbitrarily strong but finite, and sources may be anywhere, including outside the observed marginal. Heterogeneous observations can use the exact bag compression in equation (9) of the quotient note rather than the homogeneous row-sum estimate.

For a nearest-neighbor tube with w sites in each cross section and homogeneous coupling K on its longitudinal edges, k=wK, so the explicit capacity is w cosh(2wK). This includes any fixed finite K, hence also a tube whose coupling is set equal to the three-dimensional beta_c. It is still the free tube model, not the marginal of the full infinite three-dimensional critical state: transverse paths outside the tube have not been included.

### An arbitrarily long chain of edge-sharing squares

Take the induced graph {0,...,m-1} x {0,1} x {0} in the cubic lattice, free boundary, with tanh K=1/3. Its two-vertex columns form the bags, with two longitudinal edges at each interface. Thus

\[
 g=\tanh^2(2K)=(3/5)^2=9/25,
 \qquad \mathfrak B=2\frac{1+9/25}{1-9/25}=17/4.
\]

At q=1/64,

\[
 \epsilon_q\le\frac{17/256}{(7/8)^3}=34/343,
 \qquad
 \boxed{\lambda_{\rm ev}^{\rm bin}\ge618/343>1
 \quad\text{for EVERY }m.}
 \tag{7}
\]

More generally q<=4/153 gives the uniform bound 5/4. For m>=2 the ladder has m-1 squares and is biconnected. It cannot be reduced to a fixed cyclic core with source-bearing trees attached. The previous global loop factor satisfies

\[
 \Xi_m\ge(1+(3/5)^4)^{\lfloor m/2\rfloor},
 \tag{8}
\]

using vertex-disjoint elementary squares on successive pairs of columns. Its spectral lower bound therefore decays exponentially with length, whereas (7) does not. This comparison does not show that the old inequality is false; it identifies a genuine avoidable loss in that method.

## 3. Complete information consequence, and what its normalization is

For a centered target H whose conditional mean given X is even, the exact binary flow identity gives q I_H'(q)=E_q(E[H|U_q]). At homogeneous q<=T=1/(9 mathfrak B), (6) implies

\[
 q I_H'(q)\ge(2-(27/4)q\mathfrak B)I_H(q).
\]

Integrating backwards from T and using I_H(T)<=Var(H) proves

\[
 \boxed{I_H(q)\le81e^{3/4}(q\mathfrak B)^2\operatorname{Var}(H),
 \qquad q\mathfrak B\le1/9.}
 \tag{9}
\]

Zero information is harmless; on intervals where it is positive the integration is ordinary logarithmic differentiation. This bounds ALL measurable prediction. It is not a polynomial approximation and has no growing loop factor. Its normalization is mathfrak B^2 Var(H), not the stronger source-profile factor B sum_i F_i^4.

For nonnegative M, the earlier fourth-defect criterion may be applied with the actual B=||G circ G|| and source ratio r=sum F_i^4/(B(E M^2)^2), on a window where (6) holds. On a fixed-width class mathfrak B is fixed and B>=1, so a small window q=alpha/B can be chosen with constants depending on the width and interface couplings. This does not establish a positive source ratio for broad probes, or the critical bulk-cube non-Gaussianity step.

## 4. The separator capacity is sharp in the larger coupling class

A connected within-bag spanning tree can be given coupling J, while retaining the w longitudinal matching edges at fixed K. At each FIXED finite length, sending J to infinity forces both replicas separately to be constant within each bag. The original Ising law then converges to a chain of collective column spins with coupling wK. Its overlap covariance is exactly

\[
 L_{ij}=\tanh^{2|a(i)-a(j)|}(wK).
\]

This follows from finite configuration sums: all nonaligned states have strictly smaller internal energy and vanish after normalization; aligned states acquire precisely wK per longitudinal interface. The limit does not apply J=infinity inside the finite-coupling theorem without explanation.

For m bags, the all-ones Rayleigh quotient of this matrix is

\[
 w\left[1+2\sum_{r=1}^{m-1}(1-r/m)g^r\right]
 \longrightarrow w(1+g)/(1-g).
 \tag{10}
\]

Together with (5), this proves that mathfrak B=w cosh(2wK) is the least uniform zero-field covariance-norm bound over this class when both length and finite within-bag couplings may vary. Consequently an improvement of its width dependence needs additional information about those couplings or about typical separator states. The constant 5/4 or the allowed binary-noise window is NOT claimed optimal.

The example uses tunable inhomogeneous within-bag couplings. It is not a sharpness result for a homogeneous three-dimensional critical cube. The checker follows the locked-bag limit on a four-site ladder using exact rational couplings.

## 5. Explicit bulk-cube failure of the current separator envelope

For a homogeneous N x N x N free cube at fixed K>0, choose the obvious coordinate-plane bags. Each has N^2 vertices, there are N bags, and k=N^2 K at each interface. Thus

\[
 g_N=\tanh^2(N^2K),\qquad
 N^3 g_N^{N-1}\le\|L_N\|\le N^3,
 \qquad\frac{\|L_N\|}{N^3}\longrightarrow1.
 \tag{11}
\]

The lower bound follows because every matrix entry is at least g_N^(N-1); the upper bound uses entries at most one. The limit follows from 1-g_N=sech^2(N^2K), hence (N-1)(1-g_N)->0. For a finite cube the trivial bound N^3 is MUCH better than the length-uniform N^2 cosh(2N^2K); retaining this distinction prevents an artificial exponential overstatement of the loss.

At K=beta_c, the separately established infrared/MMS bound gives the actual finite-free-cube B_N<=C N. Therefore, at a desired q=alpha/B_N,

\[
 q\|L_N\|\ge c\alpha N^2\longrightarrow\infty.
 \tag{12}
\]

This coordinate-plane envelope can certify strengths of order N^(-3), not the needed inverse-bubble strength. The calculation is for the specified slicing; it does not prove an optimization lower bound over every possible tree partition or every averaged transfer method. It also does not identify a finite-free-cube measure with an infinite-critical-state window marginal.

Thus the number of longitudinal overlapping cycles is no longer an obstruction for bounded width, but the loss of within-separator structure is still decisive for the bulk target. A transfer bound retaining distributed boundary modes, or an averaged source-sensitive Bochner correction, remains necessary. Pure-power normalization, unique full field convergence and special conformal covariance are separate unresolved obligations.

## 6. Verification

The [exact report](../output/bag-tree-overlap-checks.json) records 478 complete probability-atom identities on ten graphs, 892 tilted covariance checks over forty fields, 16,788 transfer-kernel range checks, 471 downstream-message contraction checks, sixty weighted compression trace checks, and forty complete even/odd covariance-Dirichlet PSD certificates. The ladder constants and locked-bag limit are checked separately. The whole function-space finite tests include proper marginals of a cubic cell; the all-length claims follow from the proof, not from finite eigenvalue extrapolation.

No Monte Carlo, floating-point eigenvalue tolerance, external compute service, or GitHub Actions computation is used. The exact checker was rerun with a byte-identical report. Evidence consists of the written proof, labeled self-review and exact regressions; no independent-agent, proof-assistant, or literature-wide novelty claim is made.
