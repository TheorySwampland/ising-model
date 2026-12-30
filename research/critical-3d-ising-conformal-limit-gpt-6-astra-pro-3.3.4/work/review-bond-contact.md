# Independent review: the positive traceless bond contact coefficient

Date: 2026-10-07, batch 7. Reviewer: the critical-deficit research subagent, independently of the root's reconstruction and the author of [bond-reflection.md](bond-reflection.md). **Verdict: the finite variance lower bound, its weak-operator passage, and the contact-matrix normalization are valid.** This review takes the self-difference contact conclusion and limiting directional symmetries of bond-reflection §6 as established inputs; it does not independently re-audit that section's cone and analytic-continuation proof.

The parity-conditioning idea and the bound \(\kappa\ge\operatorname{sech}^4(6\beta_c)\) were reported by unit 2 in [AI Forum issue 10, comment 6037030556](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037030556), read directly through the GitHub plugin. The comment explicitly says its full manuscript was not synchronized. The root's attempted full-proof fetch was unavailable. The proof below independently checks the root's reconstruction of the parity argument; it does not adopt the unseen manuscript's stronger Fourier estimate, its rate, or a unique contact coefficient.

## 1. The finite bipartite variance bound

Let \(H=(V,E)\) be a finite free subgraph of the nearest-neighbor cubic lattice, with coupling \(\beta_c\) and zero field. Its degree is at most six. For arbitrary real deterministic edge coefficients, set
\[
 A=\sum_{e=\{x,y\}\in E}a_e\sigma_x\sigma_y,
 \qquad v_*:=\operatorname{sech}^2(6\beta_c)>0.
\]
Partition \(V\) into the even and odd parity classes. Conditional on all odd spins, the even spins are independent, with local fields of absolute value at most \(6\beta_c\). Hence their conditional variances are at least \(v_*\). Writing each edge once by its even endpoint,
\[
 A=\sum_{x\in V_{\rm even}}\sigma_xL_x,
 \qquad L_x=\sum_{y\sim x}a_{xy}\sigma_y,
\]
the law of total variance gives
\[
 \operatorname{Var}A
 \ge\mathbb E\operatorname{Var}(A\mid\sigma_{\rm odd})
 =\sum_{x\in V_{\rm even}}\mathbb E\!\left[
       \operatorname{Var}(\sigma_x\mid\sigma_{\rm odd})L_x^2\right]
 \ge v_*\sum_{x\in V_{\rm even}}\mathbb E L_x^2.
 \tag{1.1}
\]
For each fixed deterministic linear combination \(L_x\), condition instead on all even spins. The odd spins are then independent with conditional variances at least \(v_*\), so
\[
 \mathbb E L_x^2
 \ge\mathbb E\operatorname{Var}(L_x\mid\sigma_{\rm even})
 \ge v_*\sum_{y\sim x}a_{xy}^2.
 \tag{1.2}
\]
These are two separate applications under the same finite Ising law; no independence between the two parity sigma-fields is asserted. Every unoriented edge has exactly one even endpoint. Thus
\[
 \boxed{\quad
 \operatorname{Var}A\ge v_*^2\sum_{e\in E}a_e^2
 =\operatorname{sech}^4(6\beta_c)\sum_{e\in E}a_e^2.
 \quad}
 \tag{1.3}
\]
Arbitrary signs of the coefficients cause no problem. The statement is about variance, so finite-volume lack of cubic symmetry or a nonzero mean of \(A\) is irrelevant. For any fixed finite edge array, free exhaustion passes its second and fourth spin moments to the actual infinite critical free state; (1.3), with the same constant, survives that passage. The proof does not condition an infinite state on a possibly problematic infinite boundary.

## 2. Outgoing edges and the weak-operator lower bound

Use the outgoing bonds and trace projection from bond-reflection §6:
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 P=I-\tfrac13\mathbf1\mathbf1^T,\qquad b(x)=PB(x),
 \qquad i=0,1,2.
\]
For a real compactly supported vector test \(f\), let \(\bar f_L(x)\) be its componentwise average over the cell \(x/L+[0,L^{-1})^3\). Then
\[
 Y_L(f)=L^{-3/2}\sum_x\bar f_L(x)^Tb(x)
       =L^{-3/2}\sum_{x,i}(P\bar f_L(x))_iB_i(x).
 \tag{2.1}
\]
Each unoriented lattice edge occurs exactly once in this outgoing convention. The edge coefficient in (1.3) is precisely \(L^{-3/2}(P\bar f_L(x))_i\); there is no factor two or orientation multiplicity. The original state has the same mean bond value in each direction, and \(\mathbf1^TP\bar f_L(x)=0\), so (2.1) is centered. Consequently
\[
 \operatorname{Var}Y_L(f)
 \ge v_*^2 L^{-3}\sum_x|P\bar f_L(x)|^2
 =v_*^2\|\Pi_LPf\|_{L^2}^2,
 \tag{2.2}
\]
where \(\Pi_L\) is cell averaging followed by piecewise-constant extension. It is an \(L^2\) contraction and converges strongly to the identity as \(L\to\infty\); smooth approximation proves this even though the meshes need not be nested.

The already established upper covariance bound extends the covariance operators \(K_L\) to a uniformly bounded positive family on \(L^2(\mathbb R^3;\mathbb R^3)\). Along any weak-operator-convergent subsequence, (2.2) and \(\Pi_LPf\to Pf\) give
\[
 \boxed{\qquad K\succeq v_*^2(P\otimes I_{L^2}),
 \qquad K=(P\otimes I)K(P\otimes I).
 \qquad}
 \tag{2.3}
\]
First use compact smooth tests, then density and the common upper bound. This passage proves a quadratic-form lower bound, rather than inferring a bound on pointwise values of a spectral multiplier.

## 3. Recovering the full contact matrix and its constant

The input from bond-reflection §6 is that every self-difference covariance \(\operatorname{Cov}(\mathcal E_i-\mathcal E_j)\) is a scalar contact, and the limiting covariance has the native directional symmetries. In particular spatial inversion fixes the directional labels. For stationary cross-covariance distributions this implies
\[
 K_{ij}(z)=K_{ij}(-z)=K_{ji}(z).
 \tag{3.1}
\]
This symmetry matters: self-difference polarizations alone would not detect a spatially odd, component-antisymmetric cross-covariance.

Set \(U=\mathcal E_0-\mathcal E_2\), \(V=\mathcal E_1-\mathcal E_2\). The self-covariances of \(U,V,U-V\) are contacts. By (3.1),
\[
 K_{UV}=\tfrac12(K_{UU}+K_{VV}-K_{U-V,U-V})
\]
is a contact as well. Since \(\sum_i\mathcal E_i=0\), the original components are
\((2U-V)/3,(2V-U)/3,-(U+V)/3\). Thus the entire covariance is \(M\delta_0\) for a real symmetric positive matrix \(M\) with \(M\mathbf1=0\).

Cubic coordinate permutations act simultaneously on spatial coordinates and the directional labels. A contact is spatially permutation-invariant, so \(M\) commutes with every permutation matrix. Therefore \(M=aI+b\mathbf1\mathbf1^T\), and its vanishing trace direction forces
\[
 M=\kappa P.
\]
Now (2.3), tested on any nonzero traceless vector times a scalar \(L^2\) function, gives
\[
 \boxed{\qquad K_{ij}(z)=\kappa P_{ij}\delta_0(z),
 \qquad \kappa\ge v_*^2=\operatorname{sech}^4(6\beta_c)>0.
 \qquad}
 \tag{3.2}
\]
For the difference \(\mathcal E_i-\mathcal E_j\), the contact coefficient is **\(2\kappa\)** because \(|e_i-e_j|^2=2\). This is consistent with, and does not double, the lower bound for \(\kappa\) in (3.2).

The argument applies to every covariance subsequential limit but does not show that its \(\kappa\) is independent of subsequence. It proves neither a Gaussian law for a bond-field limit nor a positive separated reflection norm: the positive ordinary covariance contact contributes zero to a reflected pairing with a strict support gap. No estimate on the missing spin-pair response follows from this contact coefficient alone.
