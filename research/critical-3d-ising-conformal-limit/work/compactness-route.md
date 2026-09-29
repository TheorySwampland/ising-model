# Compactness and moment route

**Later strengthening, 2026-09-29.** The [arbitrary-tangent theorem](arbitrary-tangent-covariance.md) now supplies radial covariance and moment clustering for every fixed-smear-normalized subsequential field constructed here, with a possible covariance contact term. A [selected subsequence](radial-tangent-field.md) excludes that term and has explicit inner and outer covariance bounds. Neither result gives a unique law or pure-power normalization.

This note studies the exact free, zero-field nearest-neighbor state in [the problem](../input/problem.md). It proves a nonzero subsequential limit with a variance-dependent normalization, and gives explicit sufficient conditions for the requested normalization, full convergence, moment convergence, and several Osterwalder–Schrader properties. It does **not** establish the requested pure power, uniqueness, rotation invariance, non-Gaussianity, or conformal covariance.

The distinction matters: Gaussian domination makes each subsequential law moment determinate, but does not make different subsequences have the same moments.

## Setting

Write

\[
G(x-y)=\mathbb E_{\mu_{\beta_c}^{\mathrm f}}[\sigma_x\sigma_y],
\qquad X_a(f)=b_a\sum_{x\in\mathbb Z^3}\sigma_x f(ax),\quad b_a>0.
\]

Initially the deterministic normalization is arbitrary. The problem asks for the special choice \(b_a=c a^{3-\Delta}\), with \(\Delta\in(1/2,1)\). At each fixed \(a>0\), the sum defines a real tempered distribution pathwise because \(|\sigma_x|=1\) and \(\sum_x|f(ax)|<\infty\).

Free finite-volume measures, and their infinite-volume limit, are spin-flip symmetric and have nonnegative spin correlations. The free infinite-volume state is invariant under lattice translations and signed coordinate permutations. These properties do not require knowing a critical exponent. All infinite-volume inequalities below follow by taking the free finite-volume limit, first for local observables and then for absolutely summable coefficients.

For a function \(f\in\mathcal S(\mathbb R^3)\), \(|f|\) need not be smooth. The notation \(X_a(|f|)\) below denotes the absolutely convergent **lattice sum**; it is not an assertion that an arbitrary limiting distribution acts on \(|f|\).

## Lattice moment inequality

For every \(2m\)-tuple of sites, including repeated sites,

\[
0\le\mathbb E\prod_{j=1}^{2m}\sigma_{x_j}
\le\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}G(x_i-x_j).
\tag{1}
\]

This is the Gaussian/Wick upper bound, not an assertion that the Ising law is Gaussian. A primary reference is Aizenman's original [1982 paper, Theorem 12.1](https://doi.org/10.1007/BF01205659); the author restates the stronger quantitative bound in [Proposition 7.2, equation (7.1), of his scaling-limit article](https://arxiv.org/pdf/2112.04248).

For completeness, the elementary reduction behind (1) is as follows. For a set \(A\) of distinct sites of even cardinality and \(v\in A\), a current with source set \(A\) has a path from \(v\) to another source. A union bound over that source, followed by the current switching identity, gives

\[
\langle\sigma_A\rangle
\le\sum_{u\in A\setminus\{v\}}
\langle\sigma_v\sigma_u\rangle\,
\langle\sigma_{A\setminus\{v,u\}}\rangle.
\]

Iteration gives (1) for distinct sites. For repetitions, remove equal-site pairs using \(\sigma_x^2=1\); pair each removed pair together in the Wick sum. The resulting matchings form a subset of its nonnegative terms, so the same bound holds. This also covers microscopic collisions in subsequent integrals.

Expansion, positivity of correlations, and (1) imply the useful signed-test estimate

\[
\mathbb E|X_a(f)|^{2m}
\le (2m-1)!!\,\bigl[\mathbb E X_a(|f|)^2\bigr]^m.
\tag{2}
\]

If \(V_f=\sup_a\mathbb E X_a(|f|)^2<\infty\), spin-flip symmetry and the nonnegative series for \(\cosh\) give

\[
\sup_a\mathbb E e^{tX_a(f)}\le e^{t^2V_f/2},
\qquad
\sup_a\mathbb E e^{t|X_a(f)|}\le2e^{t^2V_f/2},\quad t\ge0.
\tag{3}
\]

Thus a uniform envelope second-moment bound is enough to control every moment; an independent hierarchy of high-moment estimates is unnecessary here.

## One-test compactness criterion

Fix a nonnegative \(\psi\in C_c^\infty(\mathbb R^3)\) which is at least one on \([0,1]^3\). Suppose

\[
\sup_{0<a\le1/2}\mathbb E X_a(\psi)^2\le B<\infty.
\tag{4}
\]

Then, for every \(N>3\), a constant \(C_N\), independent of \(a,f\), satisfies

\[
\mathbb E X_a(|f|)^2\le C_N B\,p_N(f)^2,
\qquad p_N(f)=\sup_z(1+|z|)^N|f(z)|.
\tag{5}
\]

Here is a proof that respects lattice, rather than continuum, translation invariance. Put \(m_a=\lfloor1/a\rfloor\) and partition \(\mathbb Z^3\) into

\[
I_{a,k}=m_a k+\{0,\ldots,m_a-1\}^3,
\qquad k\in\mathbb Z^3.
\]

The physical block sidelength \(a m_a\) lies in \([1/2,1]\). Positivity of \(G\), the comparison with \(\psi\), and stationarity imply

\[
\mathbb E Z_{a,k}^2\le B,
\quad Z_{a,k}=b_a\sum_{x\in I_{a,k}}\sigma_x,
\quad |\mathbb E Z_{a,k}Z_{a,\ell}|\le B.
\]

Set \(w_{a,k}=\sup_{x\in I_{a,k}}|f(ax)|\). Comparison of the covariance sums gives

\[
\mathbb E X_a(|f|)^2\le B\Big(\sum_k w_{a,k}\Big)^2.
\]

This is a comparison of sums with nonnegative covariance entries, not a pointwise comparison of random spin sums. The geometry of the blocks yields \(w_{a,k}\le C_N p_N(f)(1+|k|)^{-N}\); summing proves (5).

For the characteristic functional \(\chi_a(f)=\mathbb E e^{iX_a(f)}\),

\[
|\chi_a(f)-\chi_a(g)|
\le\bigl[\mathbb E X_a(f-g)^2\bigr]^{1/2}
\le (C_NB)^{1/2}p_N(f-g).
\tag{6}
\]

Consequently these laws are tight in the strong dual \(\mathcal S'(\mathbb R^3)\), and any sequence \(a_k\downarrow0\) has a subsequence converging in law there. The functional-analytic input is the equicontinuity tightness criterion in [Biermé–Durieu–Wang, Lemma 5.2](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf); their Theorem 5.1 also supplies the corresponding Lévy continuity theorem for the strong topology. This specifies the topology rather than silently replacing it by convergence of a few evaluations.

The converse is also useful: tightness of just the scalar family \(X_a(\psi)\) forces (4). Put \(v_a=\mathbb E X_a(\psi)^2\). Equation (2) gives \(\mathbb E X_a(\psi)^4\le3v_a^2\). For \(v_a>0\), the Paley–Zygmund inequality, applied to \(X_a(\psi)^2\), yields

\[
\mathbb P\bigl(|X_a(\psi)|\ge\sqrt{v_a/2}\bigr)\ge1/12.
\tag{6a}
\]

An unbounded sequence of variances would contradict scalar tightness. In particular, convergence in law of \(X_a\) as \(a\downarrow0\) implies an eventual uniform bound (4). No power law is used in this converse.

## Unconditional nonzero subsequence

Define

\[
V_a=\mathbb E\Big[\sum_x\sigma_x\psi(ax)\Big]^2,
\qquad b_a=V_a^{-1/2}.
\tag{7}
\]

The number \(V_a\) is finite and positive: \(\psi\) has finite lattice support and its diagonal terms already give \(V_a\ge\sum_x\psi(ax)^2>0\). Equation (4) now holds with \(B=1\), exactly. Hence (7) gives tight laws and a convergent subsequence from every sequence tending to zero.

Every resulting law is nonzero. Indeed, (2) applied to \(\psi\) gives a uniform fourth moment at most three, so \(X_a(\psi)^2\) is uniformly integrable. Therefore along any convergent subsequence

\[
\mathbb E X(\psi)^2=\lim_a\mathbb E X_a(\psi)^2=1.
\tag{8}
\]

This is an unconditional partial theorem for the specified critical state. It is also true much more generally for stationary symmetric ferromagnetic Ising states. It has not identified \(V_a\) asymptotically. In particular, it does not show \(b_a\sim c a^{3-\Delta}\), or even regular variation of \(b_a\). The problem's normalization cannot be replaced by (7) in a claim of success.

## Moment convergence and determinacy

Under (4), if \(X_{a_k}\Rightarrow X\) in \(\mathcal S'\), then for every \(n\) and every real Schwartz tuple,

\[
\mathbb E\prod_{j=1}^nX_{a_k}(f_j)
\longrightarrow\mathbb E\prod_{j=1}^nX(f_j).
\tag{9}
\]

Evaluation is continuous, so the finite vector converges in law. For \(Y_a=\prod_jX_a(f_j)\), Hölder's inequality and (2) give

\[
\sup_a\mathbb E|Y_a|^2
\le\prod_{j=1}^n
\bigl(\sup_a\mathbb E|X_a(f_j)|^{2n}\bigr)^{1/n}<\infty.
\]

Thus \(Y_a\) is uniformly integrable, proving (9). The limit inherits (3), by truncation or Portmanteau. Every real linear combination of finitely many evaluations is another Schwartz evaluation and has exponential moments of every order. Its characteristic function is determined by its convergent moment series. Consequently all finite-dimensional laws, and therefore the random-distribution law, are determined by the **full** hierarchy of moments.

Together with (6a), this proves a sharper reduction: **for this stationary ferromagnetic Ising family, convergence in law in \(\mathcal S'\) already implies the entire mixed-moment convergence clause of the problem.** The second-moment bound needed for uniform integrability is forced by tightness, rather than imposed as an independent scaling hypothesis. The same statement holds along any convergent subsequence.

This does not mean that the covariance determines the law. Even the scalar variables consisting of a standard Gaussian and a symmetric \(\{-1,1\}\)-valued variable have equal variance, spin-flip symmetry, and the upper bounds (2), but different fourth moments. This example diagnoses the logical weakness of deducing uniqueness from a covariance and Wick upper bounds; it is not offered as a counterexample to the fixed Ising model.

A sufficient full-limit criterion is now particularly small to state. In addition to (4), take a fixed countable rational vector subspace \(D\subset\mathcal S\), dense in its usual topology, and assume every mixed moment with entries in \(D\) has a limit as \(a\downarrow0\). All subsequential laws then share these moments. Their finite-dimensional laws on \(D\) agree by determinacy, and their distribution laws agree because evaluations on \(D\) determine a continuous linear functional and generate its Borel law. Tightness therefore gives full convergence; (9) gives all the required Schwartz moments. Equivalently, one can extend the moments from \(D\) by the uniform multilinear bounds following from (2) and (5).

## Property inherited by the limit

The following conclusions hold under (4), for every subsequential limit.

### Regularity and symmetry

For even \(n\), expanding mixed moments and applying (1), followed by Cauchy–Schwarz to each covariance, gives

\[
|S_n(f_1\otimes\cdots\otimes f_n)|
\le(n-1)!!\,K^n\prod_{j=1}^np_N(f_j)
\le n!\prod_{j=1}^n[Kp_N(f_j)],
\tag{10}
\]

where \(K=(C_NB)^{1/2}\), and \(S_0=1\). Odd moments vanish. Complex tests are covered by their real and imaginary parts, absorbing a factor into \(K\). The Schwartz kernel theorem gives a tempered \(S_n\) on \(\mathbb R^{3n}\); permutation symmetry is automatic. Equation (10) is a factorial growth bound with one fixed Schwartz norm, stronger than merely having finite moments separately.

For an explicit reconstruction convention, (10) verifies the regularity condition OS0 used in [Gubinelli–Hofmanová, Section 5, equation (5.1)](https://link.springer.com/article/10.1007/s00220-021-04022-0), in the Eckmann–Epstein variant. This precision matters: the [1975 Osterwalder–Schrader paper](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms-for-Euclidean-Greens-functions-II-with-an-Appendix-by/cmp/1103899050.pdf) corrected the earlier reconstruction argument and added an appropriate growth condition. We do not substitute bare temperedness for the requisite regularity.

### Translation and lattice rotation

Fix \(h\in\mathbb R^3\), choose \(k_a\in\mathbb Z^3\) with \(ak_a\to h\), and use lattice stationarity for translation by \(ak_a\). The \(L^2\) norm of the difference between the tests translated by \(ak_a\) and \(h\) tends to zero by (5), because translation is continuous in \(\mathcal S\). Passing to the limit proves invariance under every continuum translation. The finite signed coordinate-permutation group passes to the limit exactly.

This does **not** establish invariance under arbitrary rotations. Isotropy is an additional required result.

If the normalization has the requested pure-power form and the **full** limit exists, dilation covariance follows from an exact identity:

\[
X_a(f(\cdot/\lambda))
=\lambda^{3-\Delta}X_{a/\lambda}(f),\qquad\lambda>0.
\tag{11}
\]

For only a subsequence, \(a_k/\lambda\) can approach a different limiting law. Equation (11) then relates possible limits, but does not prove that an individual limit is scale invariant.

### Reflection positivity

Use the coordinate reflection \(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\), which preserves every lattice \(a\mathbb Z^3\). In a symmetric finite free box, condition on the spins in the plane \(x_1=0\). The two open half-boxes are conditionally independent and have reflected identical conditional laws, because the interaction is nearest-neighbor. Hence for any complex observable \(F\) depending only on the positive half,

\[
\mathbb E[\overline{F(\theta\sigma)}F(\sigma)]
=\mathbb E\bigl[|\mathbb E(F\mid\text{plane spins})|^2\bigr]\ge0.
\tag{12}
\]

Take the free infinite-volume limit for local observables, then approximate Schwartz smearings by finite sums. For a polynomial in smearings supported in the positive open half-space, moment convergence (9) passes (12) to the limit. Finite sums of tensor-product tests are dense in the corresponding Schwartz test space; continuity of each \(S_n\) extends this to the usual Schwinger-function reflection-positivity inequality. Thus the required coordinate-time reflection positivity is available without proving full rotation invariance. Once rotation invariance is separately established, it also transfers the inequality to every rotated plane.

### Clustering from covariance decay

Clustering needs a further hypothesis; it is not a formal consequence of tightness. A sufficient one is

\[
S_2(f,\tau_hg)\longrightarrow0\quad(|h|\to\infty)
\tag{13}
\]

for all nonnegative compactly supported smooth \(f,g\), where \((\tau_hg)(x)=g(x-h)\). Under (13), the Ising association property upgrades two-point decay to clustering of every mixed moment. Here is a proof, avoiding an unproved uniform lattice mixing rate.

The finite-dimensional vectors of nonnegative lattice smearings are associated by the [Fortuin–Kasteleyn–Ginibre inequality](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf): increasing real functions have nonnegative covariance. This passes to the limiting vectors for bounded continuous increasing functions, and then by truncation to the integrable increasing functions used below.

Let \(U=(X(f_i))_i\), \(V_h=(X(\tau_hg_j))_j\), with nonnegative compact smooth tests. For bounded real \(C^1\) functions \(F,G\) with bounded derivatives, put

\[
L_U=\sum_i\|\partial_iF\|_\infty U_i,
\qquad L_V=\sum_j\|\partial_jG\|_\infty(V_h)_j.
\]

All four functions \(L_U\pm F(U)\), \(L_V\pm G(V_h)\) are coordinatewise increasing. Add the association inequalities for the two equal signs, then for the two opposite signs. The mixed linear terms cancel, giving

\[
|\operatorname{Cov}(F(U),G(V_h))|
\le\sum_{i,j}\|\partial_iF\|_\infty
\|\partial_jG\|_\infty S_2(f_i,\tau_hg_j).
\tag{14}
\]

Linear-growth increasing functions are justified by clipping and an \(L^2\) limit. Equation (13) sends the right side to zero. A signed compact smooth test is a difference of two nonnegative compact smooth tests: choose a smooth bump majorizing its absolute value. Cut off polynomial functions of the resulting vectors. Uniform higher moments and translation invariance bound the cutoff error uniformly in \(h\), so (14) yields polynomial clustering.

Finally replace each Schwartz test by compactly supported smooth approximations. Moment estimates control the approximation in every \(L^p\); translation invariance makes this error independent of \(h\) for a translated test. This proves the usual Schwartz Schwinger cluster property.

If the covariance distribution agrees with \(|x-y|^{-2\Delta}\) away from the diagonal, with \(\Delta>0\), (13) already holds: two fixed compact supports separated by large \(h\) avoid the diagonal, and the kernel there is \(O(|h|^{-2\Delta})\). Possible diagonal contact terms do not affect this clustering argument. An off-diagonal formula does not, however, identify the entire covariance distribution for overlapping tests; that stronger conclusion needs additional control.

For the precise target, full convergence with its pure-power normalization supplies dilation covariance through (11); [the two-point contact-term argument](symmetry-reduction.md#two-point-contact-term) then identifies the entire covariance with the Riesz kernel. Therefore, once the target's law convergence and separated-point two-point identity are established, the lattice inequalities already supply all moments, regularity, permutation symmetry, reflection positivity, and clustering. Rotation invariance, special conformal covariance, and non-Gaussianity still require proof. The subsequent [finite-mirror analyticity theorem](higher-point-analyticity.md) gives separated higher-point analyticity for every existing normalized tangent without assuming full rotations; it strengthens the earlier [OS regularity reduction](os-regularity-reduction.md). The [lattice hierarchy theorem](lattice-higher-point-convergence.md) also proves locally uniform convergence of the actual separated lattice correlations along each such convergent subsequence.

## Off-diagonal convergence route

Here is a concrete sufficient condition that also removes the contact-term issue. Suppose there are \(\Delta\in(1/2,1)\), \(c>0\), and \(C<\infty\) such that

\[
G(x)\le C(1+|x|)^{-2\Delta}\quad(x\in\mathbb Z^3),
\tag{15}
\]

and, for each \(n\) and every tuple of distinct continuum points,

\[
c^n a^{-n\Delta}\mathbb E\prod_{j=1}^n
\sigma_{\lfloor z_j/a\rfloor}\longrightarrow S_n(z_1,\ldots,z_n).
\tag{16}
\]

The floor is coordinatewise. Require \(S_2(z,w)=|z-w|^{-2\Delta}\). These are hypotheses, not established properties of the three-dimensional model. In particular, (15) uses the same unknown exponent as the intended normalization; a weaker upper bound with another exponent is not a substitute.

To verify rigorously that (15)–(16) suffice for full smeared-moment convergence, write the lattice moment as a continuum integral over cells. Put \(f_a(z)=f(a\lfloor z/a\rfloor)\). Then

\[
\mathbb E\prod_{j=1}^n\Phi_a(f_j)
=\int_{(\mathbb R^3)^n}
\left[c^n a^{-n\Delta}\mathbb E\prod_{j=1}^n
\sigma_{\lfloor z_j/a\rfloor}\right]
\prod_{j=1}^n(f_j)_a(z_j)\,d\mathbf z.
\tag{17}
\]

For two cells, (15) and their geometry imply, for \(z\ne w\),

\[
c^2a^{-2\Delta}G(\lfloor z/a\rfloor-\lfloor w/a\rfloor)
\le C'(a+|z-w|)^{-2\Delta}
\le C'|z-w|^{-2\Delta}.
\tag{18}
\]

For even \(n\), (1) consequently bounds the bracket in (17) by

\[
(C')^{n/2}\sum_{\pi\in\mathcal P_2(n)}
\prod_{\{i,j\}\in\pi}|z_i-z_j|^{-2\Delta}.
\tag{19}
\]

For \(a\le1\), the factors \((f_j)_a\) have uniform rapidly decreasing envelopes and converge pointwise to \(f_j\). Each term in (19) pairs disjoint variables, so integrability reduces to a product of two-variable integrals. Their singularities are locally integrable because \(2\Delta<3\), and their tails are integrable against the Schwartz envelopes. Dominated convergence proves (17) tends to the integral of \(S_n\prod_j f_j\). Odd moments vanish identically. This argument includes all lattice collisions and excludes extra diagonal distributions in the limit.

The case \(n=2\) bounds \(\mathbb E\Phi_a(\psi)^2\), so the compactness theorem applies with \(b_a=c a^{3-\Delta}\). All moments now have unique limits; determinacy proves full \(\mathcal S'\) convergence and every moment clause in the problem. The normalized power covariance and association give clustering by the preceding argument.

If the functions in (16) are additionally smooth off the diagonal and obey the problem's Möbius identities, those pointwise requirements are satisfied as stated, on precisely the allowed finite-image domains. Rotation invariance of these functions extends to their distributions by (17)–(19), providing the missing Euclidean axiom. Smoothness and Möbius identities do not follow merely from the dominated-convergence argument.

For non-Gaussianity, a sufficient additional condition is a real Schwartz \(f\) with

\[
\int S_4(\mathbf z)\prod_{j=1}^4f(z_j)\,d\mathbf z
-3\left[\iint |z-w|^{-2\Delta}f(z)f(w)\,dz\,dw\right]^2\ne0.
\tag{20}
\]

Moment convergence makes (20) the fourth cumulant of \(\Phi(f)\), so it proves the exact non-Gaussian criterion requested. Nonzero variance alone proves only that the field is nontrivial.

## Status and verification boundary

The block argument, moment passage, determinacy argument, reflection argument, and association-to-clustering argument are explicit derivations in this note. The imported tools are the Ising pairing inequality, FKG association, and the stated Schwartz-space tightness theorem; their primary sources are linked at the point of use. A separate agent checked the pairing bound with repeated sites, the signed-test moment estimate, the lattice-aligned block proof, and the algebra of (14). A second independent reviewer checked the full note, including the strong topology, the precise regularity convention, the one-subsequence moment quantifier, and reflection positivity.

The useful unconditional output is (7)–(10), translation invariance, cubic symmetry, and reflection positivity. The useful conditional reduction is (15)–(20): no separate ultraviolet moment estimate or separate moment-determinacy assumption is then needed. The remaining requirements are not replaced by those reductions. A completion claim would still require evidence for the fixed pure-power exponent and amplitude, the full off-diagonal hierarchy or another uniqueness mechanism, arbitrary rotation and Möbius covariance, and a non-Gaussian witness. Separated smoothness of the existing tangents now follows directly from the finite-mirror theorem cited above.
