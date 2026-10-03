# Full binary even gaps on arbitrary ferromagnetic forests

Research date: 2026-10-03. This applies the [two-fiber Bochner theorem](discrete-bochner-even-gap.md) to dependent hidden spins. It removes the one-junction restriction of the earlier direct binary spectral proof. It does not establish the critical cubic overlap gap. The earlier all-tilt Gaussian criterion already has a forest consequence using the same correlation input; the new result is a direct full binary-generator gap, not a claim that forest non-Gaussianity is first addressed here.

## 1. Primary input and the latent Ising theorem

For a finite pairwise ferromagnetic Ising model with zero-field two-point matrix G, Ding--Song--Sun, Corollary 1.3, equation (1.4), proves

\[
 \operatorname{Cov}_{h}(\sigma_i,\sigma_j)\le G_{ij}
 \quad\text{for arbitrary mixed-sign external fields }h.
 \tag{1}
\]

Nonnegativity of these two-spin covariances follows from FKG, valid also with mixed-sign fields. Hence (1) is also an absolute-value bound. The checked primary source is [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3. This theorem is an external mathematical input, not a finite-test inference. It concerns pairwise Ising spins; it is not asserted for an arbitrary replica-overlap model with loops.

Suppose the input X to the binary observation is itself a zero-field pairwise ferromagnetic Ising field, or a finite observed marginal of one. Let C_ij=E[X_iX_j] on the observed set and

\[
 \Lambda(q)=\|\operatorname{diag}(\sqrt q)C\operatorname{diag}(\sqrt q)\|,
 \qquad q_* =\max_i q_i<1.
\]

The punctured fields of the Bochner theorem are fields on the original Ising graph, with zero values at unobserved sites. Thus (1) supplies the envelope L_ij=C_ij. The off-diagonal matrix K is entrywise bounded by the weighted C. Since both are symmetric and entrywise nonnegative, Perron monotonicity gives ||K||<=Lambda(q); this is not a claimed Loewner comparison after deleting the diagonal. Therefore

\[
 \boxed{\lambda_{\rm full}^{\rm bin}\ge1-\varepsilon_q,\qquad
 \lambda_{\rm ev}^{\rm bin}\ge2(1-\varepsilon_q),\qquad
 \varepsilon_q=\frac{\Lambda(q)}{(1-\sqrt{q_*})^3}<1.}
 \tag{2}
\]

The even inequality uses the zero-field inversion symmetry. The full-gap statement also holds for an arbitrary fixed background field, using the zero-field G as its envelope, but the even conclusion is not inferred without symmetry.

For latent single Ising spins, (2) holds on graphs with arbitrary loops. Its C is the spin covariance, not the squared covariance of an unrelated Ising model.

## 2. Matched overlaps on every forest

Now take independent matched zero-field Ising replicas on a finite forest, with finite couplings K_e>=0. Write t_e=tanh K_e. Root each component. Its original root spin is fair and its edge products are independent signs with means t_e. For the replica overlap X_v=sigma_v sigma'_v, the component root is again fair and the independent overlap-edge signs have means t_e^2. Thus X is EXACTLY a pairwise ferromagnetic Ising model on the same forest, with edge couplings

\[
 J_e^{\rm ov}=\operatorname{atanh}(t_e^2),\qquad
 \mathbb E[X_iX_j]=G(i,j)^2.
 \tag{3}
\]

Zero couplings and disconnected components are included. Marginalizing unobserved vertices does not invalidate (1): external fields are applied on the full underlying forest before taking the selected covariance.

**Forest theorem.** For every finite zero-field ferromagnetic forest, every selected observation set, and independent binary observations with q_*<1, (2) holds with

\[
 C=(G(i,j)^2)_{i,j\in D}.
\]

In particular, since C_ii=1 gives q_*<=Lambda(q),

\[
 \boxed{\Lambda(q)\le\frac19
 \quad\Longrightarrow\quad
 \lambda_{\rm ev}^{\rm bin}\ge\frac54,\qquad
 \lambda_{\rm full}^{\rm bin}\ge\frac58.}
 \tag{4}
\]

Indeed epsilon_q<= (1/9)/(1-1/3)^3=3/8. The constants do not depend on depth, number of branching junctions, number of vertices, couplings, or source positions. Every function in the complete even output space is included. Sources do not enter the gap statement at all; source applications may put arbitrary weights at observed or unobserved vertices.

As a simple all-depth example, if the tree degree is at most three and t_e<=1/2, then

\[
 \max_i\sum_jG(i,j)^2
 \le1+\frac{3/4}{1-1/2}=\frac52.
\]

At homogeneous q=1/64, the sharper (2) gives lambda_ev>=646/343, independently of the number or depth of the source-bearing junctions. This is an analytic shell count, not a numerical spectrum of a large tree.

The proof can also be used when the observed overlap marginal is known independently to have a pairwise ferromagnetic Ising representation. It does not assert that every ferromagnetic overlap marginal has such a representation; the previous cyclic covariance counterexamples preclude that blanket inference.

## 3. Full information along the binary flow

For homogeneous q, B=||C|| and any centered target H whose conditional mean given X is even, the previously proved exact identity is

\[
 q I_H'(q)=\mathcal E_q(\mathbb E[H\mid U_q]).
 \tag{5}
\]

The forest theorem therefore controls the complete information of arbitrary such targets. For 0<q<=T=1/(9B), (2) gives

\[
 q I_H'(q)\ge\left(2-\frac{27}{4}Bq\right)I_H(q).
\]

Integrating backwards from T yields

\[
 \boxed{I_H(q)\le81e^{3/4}(qB)^2\operatorname{Var}(H),
 \qquad0\le qB\le1/9.}
 \tag{6}
\]

If I_H vanishes the inequality is immediate; otherwise it is monotone and positive on the interval being integrated. Formula (6) is a complete-target bound, not a polynomial projection. Its normalization is B^2 Var(H), NOT the stronger B sum_i F_i^4 source-profile normalization proposed in the earlier inverse-form route. That latter forest source-profile inequality is not established by this argument.

The source-square fourth-defect criterion from the binary spectral-flow note can now be applied on every forest rather than just on stars. No new critical cubic conclusion follows: a forest is not a critical cubic box, and ordinary information-order comparisons do not transfer spectral-gap lower bounds between unrelated output generators.

## 4. The precise critical-graph gap left open

For a cyclic Ising graph, X=sigma sigma' is generally not a pairwise Ising field. In the actual critical problem, define the entrywise punctured-field envelope on D

\[
 L^{(q)}_{ij}=\sup_{u\in\{\pm1\}^{D\setminus\{i,j\}}}
 |\operatorname{Cov}_{h^{ij,u}}(X_i,X_j)|,
 \qquad h_k^{ij,u}=\operatorname{atanh}(\sqrt q)u_k
 \text{ away from }i,j,
 \quad h_i=h_j=0.
 \tag{7}
\]

At fixed finite D these are genuine finite sums. With zero diagonal define K(q)_ij=q L^(q)_ij. A bound

\[
 \|K(q)\|<(1-\sqrt q)^3/2
 \tag{8}
\]

through the required inverse-bubble window would prove a full even gap greater than one. Neither (8) nor the sharp entrywise replacement L^(q)_ij<=G(i,j)^2 is proved for the critical model. The supremum in each entry can choose a different output pattern, so a norm bound for each individual tilted covariance would not automatically prove (8).

The exact two-fiber correction, before its absolute-value bound, offers an alternative way to retain typical-output averaging. No critical estimate on it is claimed. The existing all-graph covariance-inflation examples, and the known failure of sharp overlap covariance domination on cycles, remain compatible with the forest theorem.

## 5. Verification and audit

The [standalone checker](../checks/check_discrete_bochner.py) was run directly with uv and exact Fraction arithmetic. It compares the squared-edge forest overlap law with direct original two-replica enumeration; checks conditional covariance envelopes for every two-coordinate fiber in the tested selected marginals; and verifies the full odd/even covariance-Dirichlet PSD inequalities. Proper marginals retain their original hidden vertices. The same checker independently verifies the generic two-fiber identity on unrelated priors, so the operator identity is not tested only through the Ising specialization.

The [report](../output/discrete-bochner-checks.json) records 666 fiber identities, 30 full Bochner checks, 10 general full-gap and 5 general even-gap certificates, 6 original-replica forest identities, 114 conditional covariance bounds, and 20 forest parity certificates. Its all-depth numerical fraction checks only the displayed constant; the all-depth proof is the geometric sum above. The DSS theorem is a cited input, not certified by the 114 finite tests.

This work has written proofs, self-review and exact separate formulations, not independent-agent review or proof-assistant certification. Literature-wide novelty is not claimed. The original fixed-model target still requires pure-power normalization, a unique full scaling limit, non-Gaussianity and special conformal covariance.
