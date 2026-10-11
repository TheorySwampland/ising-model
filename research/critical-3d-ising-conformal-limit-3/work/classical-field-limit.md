# Full field limit at the classical normalization

Written 2026-10-12. The [native momentum theorem](native-momentum-response.md) identifies the full classical covariance limit of the prescribed critical Ising state. Combining it with the inherited native Coulomb rigidity lemma gives a full random-field limit, including every mixed Schwartz moment. The limit is a massless Gaussian free field with a possibly zero amplitude. This concerns exponent \(1/2\); it does not construct the non-Gaussian field with exponent strictly above \(1/2\) required in [the problem](../input/problem.md).

The rigidity mechanism itself is prior work: [the Euclidean tangent note](../../critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#coulomb-covariance-forces-a-gaussian-ising-tangent) already proves that an Ising tangent with an entire Coulomb covariance is Gaussian. The new conclusion here is full convergence of the actual classical normalization, after the native momentum theorem has supplied a unique covariance amplitude at all scales. The all-order step below uses the [corrected Lee–Yang source estimate](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md), with its explicit repeated-label and signed-envelope scope.

## Statement

Let

\[
X_N(f)=N^{-5/2}\sum_{x\in\mathbb Z^3}\sigma_x f(x/N),
\qquad N>0,
\tag{1}
\]

where the spins have the exact critical infinite-volume free state. Let \(A_c\ge0\) be the constant proved in [the native momentum theorem](native-momentum-response.md):

\[
\mathbb E[X_N(f)X_N(g)]\longrightarrow
Q_c(f,g):=A_c\iint\frac{f(u)g(v)}{|u-v|}\,du\,dv.
\tag{2}
\]

Then, along all real \(N\to\infty\),

\[
\boxed{
X_N\Longrightarrow\mathsf G_{A_c}
\quad\text{in strong }\mathcal S'(\mathbb R^3),
\qquad
\mathbb E e^{i\mathsf G_{A_c}(f)}=e^{-Q_c(f,f)/2}.
}
\tag{3}
\]

Every mixed Schwartz moment converges. Explicitly, the odd moments tend to zero and

\[
\lim_{N\to\infty}\mathbb E\prod_{j=1}^{2m}X_N(f_j)
=\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}Q_c(f_i,f_j).
\tag{4}
\]

For \(A_c=0\), the notation \(\mathsf G_0\) denotes the deterministic zero distribution. For \(A_c>0\), it is the massless Gaussian field with covariance \(A_c/|x-y|\). With the Fourier convention used in the momentum note, \(A_c=L_c/(4\pi)\).

## Compactness and inherited native property

The pointwise infrared bound \(G(x)\le C/(1+|x|)\) gives a uniform variance bound for a fixed nonnegative compact test \(\psi\) dominating a unit cube. Equivalently, this bound follows immediately from the full covariance convergence (2). The [one-test compactness theorem](../../critical-3d-ising-conformal-limit/work/compactness-route.md#one-test-compactness-criterion), applied with \(a=1/N\) and \(b_a=a^{5/2}\), therefore gives tightness in strong \(\mathcal S'\).

The Ising pairing bound also gives, for every real Schwartz \(f\),

\[
\sup_N\mathbb E|X_N(f)|^{2m}
\le(2m-1)!!\,V_f^m,
\qquad
V_f:=\sup_N\mathbb E X_N(|f|)^2<\infty,
\tag{5}
\]

with the supremum restricted to sufficiently large \(N\). Thus every law-convergent subsequence has convergence of all mixed moments by uniform integrability. The limit inherits stationarity, spin-flip symmetry, the Ising pairing inequalities, and polynomial reflection positivity for the coordinate and diagonal lattice mirrors. These are native properties, passed first through the free-box limit and then through field moment convergence; full rotation invariance of the field is not assumed at this point.

Every such tangent \(X\) has the entire covariance (2), including coincident points. Pairing domination then makes all its even moment measures absolutely continuous, dominated by the corresponding products of Coulomb kernels. The products pair disjoint variables and are locally integrable. Hence no higher moment can carry an extra measure on a collision diagonal. This is the [correlation-measure argument](../../critical-3d-ising-conformal-limit/work/correlation-measure.md), now with exponent \(p=1\).

If \(A_c=0\), (2) already makes every tangent evaluation have zero variance; every tangent is zero. Tightness and (5) prove (3)–(4) in that case. Assume \(A_c>0\) below.

## Native null-state identification

Here is the inherited Coulomb argument with every premise tied to this tangent. The [finite-mirror analyticity theorem](../../critical-3d-ising-conformal-limit/work/higher-point-analyticity.md#statement) requires stationarity, tempered moments, polynomial reflection positivity for coordinate and diagonal normals, the pairing bound, and a covariance bounded away from zero separation. All were just established; \(A_c/|x|\) supplies its covariance hypothesis. It follows that \(S_4\) is real analytic on \(\operatorname{Conf}_4(\mathbb R^3)\). This step uses no hypothesized stress tensor, Lorentzian field, or rotational covariance of higher moments.

Let \(\theta\) be a coordinate reflection, and let real \(g\in C_c^\infty\) have strict positive-half-space support. The one-field Osterwalder–Schrader norm is

\[
\|X(\Delta g)\|_{\rm OS}^2
=A_c\iint\frac{\Delta g(x)\Delta g(y)}{|\theta x-y|}\,dx\,dy=0.
\tag{6}
\]

The reflected supports are disjoint and the Coulomb kernel is harmonic there. Integration by parts proves the equality. This is a null vector for the reflection-positive form, not a claim that \(X(\Delta g)\) vanishes in ordinary probability-space \(L^2\).

Cauchy–Schwarz for that positive form, tested against three positive-half-space field insertions, gives \(\Delta_{x_1}S_4=0\) on the open separated configuration set where the first point lies strictly on one side of the plane and the other three strictly on the other. The real-analytic identity theorem extends this equation throughout the connected space \(\operatorname{Conf}_4(\mathbb R^3)\).

Let \(U_4=S_4-W_4\). Each Coulomb pairing is harmonic in \(x_1\) away from the other three points, so \(U_4\) is harmonic there. The exact Ising four-current identity, passed to the limiting moment measures and then their analytic representatives, gives

\[
|U_4(x_1,x_2,x_3,x_4)|
\le2\min\{C_{12}C_{34},C_{13}C_{24},C_{14}C_{23}\},
\qquad C_{ij}=\frac{A_c}{|x_i-x_j|}.
\tag{7}
\]

This is the native minimum bound used in the inherited Coulomb lemma. Near any fixed collision of \(x_1\) with another point, choose a pairing not joining those two points; the resulting bound stays finite. Each singularity is therefore removable for the harmonic function of \(x_1\). At infinity every channel decays as \(O(|x_1|^{-1})\). The harmonic Liouville theorem now yields \(U_4=0\) at every separated configuration. The contact exclusion above promotes this to a zero fourth-cumulant distribution on the entire configuration space.

## Corrected all-order step and full convergence

For a fixed nonnegative compact smooth \(H\), write

\[
v_N(H)=\mathbb E X_N(H)^2,
\qquad d_N(H)=-\kappa_4(X_N(H))\ge0.
\tag{8}
\]

Along the selected law-convergent subsequence, moment convergence and \(U_4=0\) give \(d_N(H)\to0\), while \(v_N(H)\) remains bounded. For a signed compact smooth \(f\) dominated by \(H\), the corrected coefficientwise Lee–Yang estimate gives

\[
\left|\mathbb E e^{itX_N(f)}
-e^{-t^2v_N(f)/2}\right|
\le\frac{d_N(H)}{24}|t|^4
e^{t^2v_N(H)/2},
\qquad t\in\mathbb R.
\tag{9}
\]

The primary positive-weight Lee–Yang input is [Newman–Wu, §1 and Proposition 13](https://arxiv.org/html/1708.08820v3); the exact positive product bound and signed-envelope passage are reconstructed in the [inherited repair](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md#3-signed-probes-only-ordinary-coefficientwise-wick-domination-is-needed). At fixed \(N\), the source is finite and bounded; passage from finite free boxes preserves the estimate. No questionable bound with an actual lower Ising moment substituted for a Wick polynomial is used.

The right side of (9) tends to zero. Hence every compactly smeared tangent evaluation is Gaussian with covariance (2). Finite linear combinations give the joint Gaussian law. Compact-test approximation in the uniform Schwartz moment bounds extends this identification to every Schwartz evaluation. Thus every subsequential field limit is the same \(\mathsf G_{A_c}\).

Tightness now gives full convergence along all real \(N\to\infty\), rather than a newly selected subsequence. The uniform moment estimates give the convergence of all mixed moments and hence (4). This completes the field-law implication of the native covariance theorem.

## Relation to the target exponent

For the field in the original problem, at \(a=1/N\),

\[
\Phi_{1/N}(f)=cN^{\Delta_\sigma-1/2}X_N(f).
\tag{10}
\]

If \(A_c>0\), choose a nonzero nonnegative compact smooth \(f\), so \(Q_c(f,f)>0\). Equation (3) gives a nondegenerate Gaussian limit for \(X_N(f)\). For every \(\Delta_\sigma>1/2\), the prefactor in (10) diverges. For each fixed finite \(M\), convergence to a continuous nondegenerate Gaussian law implies

\[
\mathbb P\{|\Phi_{1/N}(f)|\le M\}\longrightarrow0.
\tag{11}
\]

Thus the positive-amplitude branch would strictly refute the requested tightness at every allowed exponent and normalization constant. The theorem does not establish that branch: \(A_c=0\) remains permitted, and in that case the classical field limit contains no information selecting the stronger normalization in the problem.

Consequently the exact-model progress is the full classical Gaussian-or-zero law and its moments. The sign choice \(A_c>0\) versus \(A_c=0\), the anomalous exponent and amplitude in the latter branch, and the requested non-Gaussian conformal field remain unresolved.
