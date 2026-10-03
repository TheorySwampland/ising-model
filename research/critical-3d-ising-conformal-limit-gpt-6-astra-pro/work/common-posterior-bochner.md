# A common-posterior Bochner identity and an operator-norm even-gap criterion

Research date: 2026-10-03. Baseline: `2180d385c6fda4a8b9cac0c82520b073d5366840`. The preceding separator proof loses internal modes by taking a scalar worst-boundary contraction. An earlier Bochner proof also took a separate worst-case covariance for every punctured pair of outputs before taking a matrix norm. This note removes the latter operation exactly: all pair corrections, together with their diagonal terms, form ONE full posterior covariance matrix at the SAME output. It does not prove the needed critical-volume operator estimate or remove the separator-width loss by itself.

## 1. General sign input and the identity

Let n>=1 and let X be any random vector in {-1,+1}^n; its law may have zero atoms and need not be ferromagnetic, associated, or inversion-symmetric. Observe independent binary channels

\[
 U_i=X_i\eta_i,\qquad \mathbb E\eta_i=\theta_i=\sqrt{q_i},\qquad 0\le q_i<1.
\]

The noise is independent of X. The complete output law p is strictly positive. All hidden coordinates of an underlying model are integrated in its ACTUAL input marginal, not removed from its graph. Put

\[
 \Sigma(u)=\operatorname{Cov}(X\mid U=u),\qquad
 D=\operatorname{diag}\!\left(\frac{\sqrt{q_i}}{1-q_i}\right),\qquad
 R=\operatorname{diag}\!\left(\frac1{1-q_i}\right).
 \tag{1}
\]

For u^i obtained by flipping bit i, use the signed derivative, arithmetic Dirichlet form, and nonnegative self-adjoint operator

\[
 g_i(u)=\partial_i f(u)=\frac{u_i}{2}[f(u)-f(u^i)],\quad
 \mathcal E_p(f)=\sum_i\mathbb E_p g_i^2,
\]

\[
 A_i f(u)=\frac{p(u)+p(u^i)}{4p(u)}[f(u)-f(u^i)],\qquad A=\sum_iA_i.
 \tag{2}
\]

Thus g_i is independent of u_i, partial_i partial_i f=0, and E_p(f)=<f,Af>_p. Positivity of p and connectedness of the cube imply ker A consists of constants.

**Theorem 1 (exact common-posterior identity).** Every real function on the entire output cube satisfies

\[
 \boxed{\quad
 \|Af\|_{L^2(p)}^2
 =\mathbb E_p[g^{\mathsf T}(R-D\Sigma(U)D)g]
  +\sum_{i\ne j}\mathbb E_p(\partial_i\partial_j f)^2.
 \quad}
 \tag{3}
\]

The second sum is over ORDERED pairs. The covariance is conditioned on ALL outputs, including i and j. There is no replacement by an entrywise envelope, no lower bound on individual output probabilities, and no sign assumption on the covariance entries. Its full matrix remains PSD even when off-diagonal entries have different signs.

### Exact conversion of a punctured pair to the common posterior

Fix outputs away from distinct i,j. Let the resulting latent pair law have covariance c, and let

\[
 \pi(u,v)=\mathbb P(U_i=u,U_j=v\mid U_{-(i,j)}),\qquad
 k=\operatorname{Cov}(U_i,U_j\mid U_{-(i,j)})=\theta_i\theta_jc.
\]

For a two-sign probability table, covariance is four times its determinant. Adding the two coordinate likelihoods multiplies its two rows by 1+theta_i u x and its two columns by 1+theta_j v y, followed by normalization Z=4 pi(u,v). The determinant therefore proves

\[
 \boxed{\Sigma_{ij}(U)=\frac{(1-q_i)(1-q_j)c}{16\pi(U_i,U_j)^2},\qquad
 \frac{k}{16\pi(U_i,U_j)^2}
 =\frac{\theta_i\theta_j}{(1-q_i)(1-q_j)}\Sigma_{ij}(U).}
 \tag{4}
\]

This is valid also when c is negative or a reliability vanishes. No division by c or theta is used.

The exact two-fiber calculation is recalled to fix normalization. Write the restricted function as a+b u+c_1 v+d uv. The conditional one-bit marginals pi_1,pi_2 satisfy pi_1(u)pi_2(v)=pi(u,v)-k uv/4. Substituting (2) gives

\[
 \mathbb E[A_i f A_j f\mid U_{-(i,j)}]
 =d^2-\frac{k}{16}\sum_{u,v}\frac{(b+dv)(c_1+du)}{\pi(u,v)}.
 \tag{5}
\]

The sum over the four fiber values is not a conditional expectation until its pi factor is inserted. Using (4) and then averaging yields

\[
 \mathbb E_p[A_i f A_j f]
 =\mathbb E_p(\partial_i\partial_j f)^2
  -\mathbb E_p\frac{\theta_i\theta_j\Sigma_{ij}(U)}{(1-q_i)(1-q_j)}g_i g_j.
 \tag{6}
\]

This is the step that puts every pair at the SAME full posterior. Simply interchanging supremum and matrix norm in the older estimate would not prove it.

### The diagonal terms cancel the independent-channel contribution

Fix outputs away from i and write v=E[X_i|U_-i]. The output mean on this fiber is theta_i v. Binary updating gives

\[
 \mathbb E[\Sigma_{ii}(U)\mid U_{-i}]
 =\frac{(1-v^2)(1-q_i)}{1-q_i v^2},\qquad
 \mathbb E[(A_i f)^2\mid U_{-i}]=\frac{g_i^2}{1-q_i v^2}.
\]

Since g_i does not depend on U_i,

\[
 \boxed{\mathbb E_p(A_i f)^2
 =\frac{\mathbb E_p g_i^2}{1-q_i}
  -\frac{q_i}{(1-q_i)^2}\mathbb E_p[\Sigma_{ii}(U)g_i^2].}
 \tag{7}
\]

Expanding ||sum_i A_i f||^2, summing (6) over ordered off-diagonal pairs and adding (7) proves (3). For independent fair X, Sigma(U)=diag(1-q_i); R-D Sigma D=I exactly. Equation (3) then reduces to the usual uniform-cube identity at every strength. This checks a cancellation that would be lost by discarding the diagonal posterior variance.

## 2. Operator and averaged-gradient criteria for the full even gap

**Theorem 2.** Suppose a number rho>0 satisfies

\[
 \mathbb E_p[g_f^{\mathsf T}(R-D\Sigma(U)D)g_f]\ge\rho\mathcal E_p(f)
 \quad\text{for EVERY real output function }f.
 \tag{8}
\]

Then the full gap of A is at least rho. If p is invariant under global inversion, the complete nonconstant even gap is at least 2 rho. A sufficient pointwise condition for (8) is R-D Sigma(u) D >= rho I for every output u.

**Proof.** Equation (3) first gives ||Af||^2 >= rho E_p(f) plus the nonnegative ordered second-derivative sum. Apply it to the nonconstant eigenfunctions of the finite self-adjoint A to obtain the full Poincare inequality. If p and f are even, each signed derivative partial_i f is odd, hence mean zero under the SAME p. Applying the full inequality to that derivative gives

\[
 \sum_{j\ne i}\mathbb E_p(\partial_j\partial_i f)^2\ge\rho\mathbb E_p(\partial_i f)^2.
\]

Sum in i and return to (3). On the invariant even eigenspace, lambda^2 >= 2 rho lambda proves the even assertion. All function spaces are complete; no polynomial truncation or generator-invariance of a low-degree subspace is assumed. QED.

A directly usable matrix-norm version is as follows. Suppose

\[
 \boxed{\kappa\ge\max_u\|\operatorname{diag}(\sqrt q)\Sigma(u)
                                  \operatorname{diag}(\sqrt q)\|.}
 \tag{9}
\]

There is one simultaneous posterior matrix at each u; no entrywise absolute value or separate pairwise supremum precedes its norm. Then (8) holds with

\[
 \boxed{\rho_\kappa=\min_i\frac{1-q_i-\kappa}{(1-q_i)^2},\qquad
 \lambda_{\rm ev}^{\rm bin}\ge2\rho_\kappa\quad(\rho_\kappa>0).}
 \tag{10}
\]

Indeed write z_i=g_i/(1-q_i) in the posterior term of (3) and apply (9) to z. In particular kappa < (1-q_*^2)/2, where q_*=max_i q_i, makes rho_kappa>1/2 and the even gap greater than one. For homogeneous strengths and a bound ||Sigma(u)||<=L, this is

\[
 \lambda_{\rm ev}^{\rm bin}\ge
 2\left[\frac1{1-q}-\frac{qL}{(1-q)^2}\right]
 \tag{11}
\]

when the bracket is positive.

The averaged-gradient hypothesis (8) is weaker than a pointwise matrix bound. However, it is NOT implied by replacing Sigma(U) with its expectation: g_f and Sigma(U) depend on the same output. Section 5 gives an exact counterexample to that shortcut.

## 3. Improved forest and separator windows

On a finite ferromagnetic forest the overlap is pairwise Ising with edge couplings atanh(tanh(K_e)^2). The singleton-bag case of [the replica-sign quotient proof](bag-tree-replica-quotient.md) gives 0<=Sigma_ij(u)<=C_ij=G(i,j)^2 at every output. On general tree partitions it gives |Sigma_ij(u)|<=L_ij, retaining its original envelope and hidden vertices. For any real z, absolute values in z^T Sigma z and the symmetric nonnegative envelope show that (9) holds with

\[
 \kappa=\Lambda(q):=\|\operatorname{diag}(\sqrt q)C\operatorname{diag}(\sqrt q)\|
 \quad\text{on forests},
\]

or with mathfrak L_D(q) based on L for wider bags. The physical covariance C is not substituted for the larger L without proof. No external result is needed for this forest/bag application. The same conclusion for a latent SINGLE pairwise Ising input on any graph also follows from Ding--Song--Sun, Corollary 1.3 (1.4), using its zero-field spin covariance rather than a general overlap covariance.

Let lambda denote the applicable weighted envelope norm. Its diagonal entries imply q_i<=lambda. If 0<=lambda<=1/3, elementary algebra gives

\[
 \frac{1-q_i-\lambda}{(1-q_i)^2}-(1-\lambda)
 =\frac{q_i[(1-q_i)-\lambda(2-q_i)]}{(1-q_i)^2}\ge0.
\]

Thus on all the stated forest/bag classes,

\[
 \boxed{\lambda\le1/4\quad\Longrightarrow\quad
 \lambda_{\rm full}^{\rm bin}\ge3/4,\qquad
 \lambda_{\rm ev}^{\rm bin}\ge3/2.}
 \tag{12}
\]

This improves the earlier envelope-based window lambda<=1/9 with even gap 5/4. Formula (10), rather than (12), retains the best constants supplied by this argument.

For the arbitrarily long two-row ladder at tanh K=1/3, the proven envelope norm is at most mathfrak B=17/4. At q=1/64, (11) now gives

\[
 \boxed{\lambda_{\rm ev}^{\rm bin}\ge7520/3969>1,}
 \tag{13}
\]

instead of 618/343. At homogeneous q B_env<=1/4, where B_env is B on a forest or a valid bag-envelope norm, exact binary dissipation q I_H'(q)=E_p(f_q) and the bound lambda_ev>=2(1-q B_env) yield

\[
 \boxed{I_H(q)\le16e^{1/2}(qB_{\rm env})^2\operatorname{Var}(H).}
 \tag{14}
\]

Integrate backwards from T=1/(4B_env); the intermediate sharper factor is exp(1/2-2qB_env). H needs an even conditional mean, not positivity. The normalization remains B_env^2 Var(H); (14) does not establish the stronger source-profile bound B sum F_i^4. The coordinate-plane bulk envelope still grows as N^3, so the previous width obstruction survives even with the improved constants.

## 4. A finite cubic-cell certificate without a global loop factor

Take the induced graph {0,1}^3 with all twelve edges at tanh K=1/3, free boundary, and observe all eight overlaps with theta=1/4, so q=1/16. For every one of the 256 output patterns, the checker computes the FULL posterior covariance exactly. All its entries are nonnegative. The largest absolute row sum over all outputs and rows is

\[
 L_* = \frac{30172381142851891868219400}{17384077462555088054308009}.
\]

Consequently ||Sigma(u)||<=L_* for every u, and (11) proves

\[
 \boxed{\lambda_{\rm ev}^{\rm bin}\ge
 \frac{491922732363678781752321568}{260761161938326320814620135}
 >\frac{943}{500}>1.}
 \tag{15}
\]

This is an exhaustive rational certificate combined with Theorems 1--2, not a rounded spectral computation. The old global loop polynomial on this same cell equals Xi=1045024/390625>2, so even its zero-noise limiting lower estimate 2/Xi is below one. Equation (15) avoids that particular global penalty. It is a finite eight-site result at an explicitly chosen coupling, NOT an estimate on growing critical boxes or at a numerically substituted beta_c.

The calculation uses integer single-replica weights and Walsh transforms to obtain every posterior covariance. All 65,536 original spin pairs are also enumerated independently, checking the overlap moments, and 185 posterior moments on five outputs are checked directly against weighted original-pair sums. The remaining output patterns are covered by the exact transform, not sampled.

## 5. Why the ordinary averaged posterior covariance is insufficient

The law of total covariance gives E_p Sigma(U) <= Cov(X). It does not bound the random-gradient quadratic form in (3) by the norm of E_p Sigma.

An exact guard uses the complete graph on four vertices with tanh K=1/2, matched replicas, theta=9/10 (q=81/100), and the even test

\[
 f(u)=\frac13\sum_{i<j}u_i u_j-u_0u_1u_2u_3.
\]

By permutation symmetry and entrywise positivity, the norm of the averaged posterior covariance is its common row sum. Direct rational enumeration gives

\[
 \|\mathbb E_p\Sigma\|=\frac{42285992203}{229880266797},\qquad
 \mathcal E_p(f)=\frac73,
\]

\[
 \boxed{\mathbb E_p[g_f^{\mathsf T}\Sigma(U)g_f]
 -\|\mathbb E_p\Sigma\|\mathcal E_p(f)
 =\frac{497636235922461187}{16157870168680895400}>0.}
 \tag{16}
\]

This rejects the unrestricted averaged-matrix substitution. It is at a relatively strong observation, on a graph that is not an induced cubic subgraph, and does not refute a small-noise or critical-model-specific averaged-gradient estimate. No such estimate is proved in this note.

## 6. Critical obligation and verification

For homogeneous binary observations in an infinite-critical-state window, the complete posterior is the ACTUAL overlap tilt at h_i=atanh(sqrt(q))u_i on observed sites and zero elsewhere. The new sufficient operator problem is to control q||Sigma_{N,q}(u)|| simultaneously in u on a fixed inverse-bubble window q=alpha/B_N. A bound uniformly below 1/2 with a margin, once q tends to zero, supplies an even gap greater than one by (10). This requires neither the norm of an entrywise field supremum nor covariance control for every intermediate field amplitude. Alternatively one can establish (8) directly, retaining the random gradients.

Neither critical bound is established here. The earlier bubble divergence only fixes the vanishing signal scale, and the separate positive macroscopic source-ratio obligation still applies to the fourth-defect criterion. Pure-power normalization, unique full field convergence and special conformal covariance remain independent obligations. The new identity opens a way to use matrix or separator-mode estimates; it is not itself such an estimate.

The standalone [checker](../checks/check_common_posterior_bochner.py) verifies 485 entries of the complete bilinear identity, 392 unpuncturing atoms, ten full-gap and six full-even-gap PSD certificates, including non-FKG and biased inputs. It also checks total covariance without substituting it into (8), the cubic-cell certificate, the averaged-matrix guard, and 2,000 rational constant comparisons. Its [report](../output/common-posterior-bochner-checks.json) was reproduced byte for byte. All computation is local exact arithmetic. No independent-agent, proof-assistant or literature-wide novelty claim is made. See the [self-review](review-common-posterior-bochner.md).
