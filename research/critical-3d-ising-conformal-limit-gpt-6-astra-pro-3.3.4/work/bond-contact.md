# A strictly positive contact in the traceless bond covariance

**Batch-8 successor.** The finite parity-conditioning lower bound below remains an input. The subsequently published HQ proof has been independently reconstructed in [hq-audit.md](hq-audit.md), and [bond-source-limit.md](bond-source-limit.md) now proves a unique actual contact coefficient, full real-scale covariance limits for three source conventions, and their rates. The descriptions below of an unavailable manuscript and unproved uniqueness record the earlier batch-7 boundary. Neither the later result nor this proof asserts an actual Gaussian bond-field law.

Date: 2026-10-07, research batch 7. Author: root research process. [Independent review](review-bond-contact.md) by the critical-deficit branch, separate from the author and from the bond-reflection author. **The finite variance bound and the limiting contact-matrix conclusion pass that review.** The qualitative contact theorem used below was separately reviewed in [review-bond-reflection.md](review-bond-reflection.md).

The result concerns the original critical free Ising state. Its volume-normalized directional bond covariance has only a contact in every covariance subsequential limit, and the coefficient of that contact is uniformly strictly positive. This is a statement about ordinary covariances. It gives no positive reflected pairing between strictly separated supports and no Gaussian law for a bond-field limit.

The parity-conditioning idea and the constant below were reported by unit 2 in [AI Forum issue 10, comment 6037030556](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037030556). The report explicitly marked its full manuscript as not synchronized. A direct fetch of its reported commit `e1a7c7194906cdc2aa8752cf36f9eed70adc5033` returned “No commit found” during this batch. The root reconstructed the short finite argument, and the independent reviewer checked it again. The report's stronger Fourier remainder estimate and a unique coefficient are not inputs here.

## 1. A finite bipartite estimate with arbitrary signed coefficients

Let \(H=(V,E)\) be a finite free subgraph of the nearest-neighbor cubic lattice. At coupling \(\beta_c\), with zero external field, assign arbitrary real coefficients \(a_e\) to its unoriented edges and set

\[
 A=\sum_{e=\{x,y\}\in E}a_e\sigma_x\sigma_y,
 \qquad v_*:=\operatorname{sech}^2(6\beta_c).
 \tag{1.1}
\]

The even and odd parity classes of the lattice are independent sets. Given all odd spins, the even spins are mutually independent. Their local fields have absolute value at most \(6\beta_c\), so each conditional spin variance is at least \(v_*\). Write

\[
 A=\sum_{x\in V_{\rm even}}\sigma_x L_x,
 \qquad L_x=\sum_{y\sim x}a_{xy}\sigma_y.
\]

Total variance therefore gives

\[
 \operatorname{Var}A
 \ge \mathbb E\operatorname{Var}(A\mid\sigma_{\rm odd})
 \ge v_*\sum_{x\in V_{\rm even}}\mathbb E L_x^2.
 \tag{1.2}
\]

For each fixed linear combination \(L_x\), condition instead on all even spins. The odd spins are then independent and again have conditional variances at least \(v_*\). Hence

\[
 \mathbb E L_x^2
 \ge \mathbb E\operatorname{Var}(L_x\mid\sigma_{\rm even})
 \ge v_*\sum_{y\sim x}a_{xy}^2.
 \tag{1.3}
\]

The two applications of conditioning concern separate deterministic observables under the same finite law. No independence between the parity sigma-fields is needed. Each edge has exactly one even endpoint, so (1.2) and (1.3) yield

\[
 \boxed{\displaystyle
 \operatorname{Var}\!\left(\sum_ea_e\sigma_x\sigma_y\right)
 \ge c_\beta\sum_ea_e^2,
 \qquad c_\beta:=\operatorname{sech}^4(6\beta_c)>0.}
 \tag{1.4}
\]

This also holds for any finite edge array in the actual infinite critical free state: first fix the array, apply (1.4) in finite free exhaustions containing it, and pass its finitely many second and fourth spin moments. The constant is independent of the exhaustion and of the coefficients. In particular the argument does not require a new assertion about conditional independence in an infinite state.

## 2. Exact normalization for the original outgoing bonds

Index the three coordinate directions by \(i=0,1,2\), and write

\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 \Pi=I-\tfrac13\mathbf1\mathbf1^T,\qquad b(x)=\Pi B(x).
 \tag{2.1}
\]

Thus \(\sum_i b_i=0\), and cubic symmetry centers \(b\). For a real vector test \(f\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), let \(\bar f_L(x)\) be its average over \(x/L+[0,L^{-1})^3\) and define the actual observable

\[
 Y_L(f)=L^{-3/2}\sum_x\bar f_L(x)^Tb(x)
       =L^{-3/2}\sum_{x,i}(\Pi\bar f_L(x))_iB_i(x).
 \tag{2.2}
\]

Each unoriented edge occurs once in this outgoing convention. Applying (1.4) to precisely these coefficients gives

\[
 \operatorname{Var}Y_L(f)
 \ge c_\beta L^{-3}\sum_x|\Pi\bar f_L(x)|^2
 =c_\beta\|J_L\Pi f\|_{L^2}^2,
 \tag{2.3}
\]

where \(J_L\) is cell averaging followed by piecewise-constant extension. It is a contraction on \(L^2\), and \(J_Lf\to f\) strongly as \(L\to\infty\), by approximation with compact smooth functions. Nested grids are unnecessary.

The already reconstructed ordinary directional-difference bound in [bond-reflection.md, §1](bond-reflection.md) supplies

\[
 \operatorname{Var}Y_L(f)\le C\|\Pi f\|_2^2.
 \tag{2.4}
\]

Indeed, for \(p=\Pi\bar f_L\), one has \(\sum_i p_iB_i=p_0d_{02}+p_1d_{12}\). Applying the two scalar difference bounds and then \(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\) gives (2.4) with \(C=2C_B\).

Consequently these covariance operators \(K_L\) have weak-operator subsequential limits on the separable vector \(L^2\) space. From (2.3), strong convergence of \(J_L\), and the common upper bound, every such limit satisfies

\[
 c_\beta(\Pi\otimes I)\preceq K\preceq C(\Pi\otimes I),
 \qquad K=(\Pi\otimes I)K(\Pi\otimes I).
 \tag{2.5}
\]

The finite estimate passes as a quadratic-form statement. No value of a merely almost-everywhere Fourier multiplier at zero is selected.

## 3. The entire matrix is a contact

[Bond-reflection §6](bond-reflection.md) proves, independently of the lower bound above, that every such covariance limit is stationary, has the native directional symmetries and labeled reflection positivity, and that every difference \(\mathcal E_i-\mathcal E_j\) has self-covariance supported at zero. The proof compares outgoing bonds with the symmetric stencils using a vanishing normalized variance error. It constructs the off-origin analytic covariance before applying the complex-angle argument; no continuum tensor field is assumed in advance.

There is a necessary polarization detail. Spatial inversion fixes the limiting directional labels. For the stationary cross-covariance distributions,

\[
 K_{ij}(z)=K_{ij}(-z)=K_{ji}(z).
 \tag{3.1}
\]

Without this symmetry, a component-antisymmetric cross-covariance odd in \(z\) would be invisible to self-covariances. In the present limit, (3.1) is one of the native symmetries already established by the symmetric-stencil passage.

Set \(U=\mathcal E_0-\mathcal E_2\) and \(V=\mathcal E_1-\mathcal E_2\). Their self-covariances, and that of \(U-V\), are scalar contacts. Equation (3.1) gives the distributional polarization

\[
 K_{UV}=\tfrac12(K_{UU}+K_{VV}-K_{U-V,U-V}),
\]

so the cross-covariance is also a contact. Since the trace direction vanishes, the components are \((2U-V)/3,(2V-U)/3,-(U+V)/3\). Thus

\[
 K_{ij}(z)=M_{ij}\delta_0(z)
\]

for a real symmetric positive matrix \(M\) with \(M\mathbf1=0\). There are no derivatives of the delta: the covariance is a bounded \(L^2\) multiplier. Coordinate permutations act on space and on directional labels; a contact is invariant under spatial permutations. Therefore \(M\) commutes with all three-dimensional permutation matrices, giving \(M=aI+b\mathbf1\mathbf1^T=\kappa\Pi\).

Testing (2.5) on a nonzero traceless vector times any scalar \(L^2\) test now proves

\[
 \boxed{\displaystyle
 K_{ij}(z)=\kappa\Pi_{ij}\delta_0(z),
 \qquad \operatorname{sech}^4(6\beta_c)\le\kappa\le C.}
 \tag{3.2}
\]

For a single difference \(\mathcal E_i-\mathcal E_j\), the coefficient of its self-contact is \(2\kappa\), since \(|e_i-e_j|^2=2\). This factor is separate from the lower bound on \(\kappa\) in (3.2).

## 4. Meaning for the fusion and reflection program

The statement holds for every covariance subsequence. It does not prove that \(\kappa\) is independent of that subsequence, nor that the full bond-field law is Gaussian. Only second moments are being classified.

For a fixed smooth source \(h\) with a positive distance from the time-reflection plane, \(h\) and \(\theta h\) have disjoint supports. The contact in (3.2) contributes zero to their reflected pairing. Thus a uniformly positive ordinary covariance contact is compatible with the actual result

\[
 \mathbb E[(\theta D_{12}(h_L))D_{12}(h_L)]=o(L^3)
\]

and with either bounded or divergent smaller reflection norms. The contact lower bound provides no separated mixed response to the spin-pair packet of [smooth-packet.md](smooth-packet.md), and hence no strictly positive macroscopic fourth deficit.

The practical consequence is to keep the ordinary volume fluctuation and the separated even-channel response distinct. The exact positive spectral criterion and the failure of a naive reflection-slicing estimate remain recorded in [bond-reflection.md](bond-reflection.md). The original fixed-power, unique, non-Gaussian Möbius-covariant scaling-limit problem is unchanged by this contact theorem.
