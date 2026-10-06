# Virial mechanisms: source audit and the first nontrivial hard-spin sector

Status: the lattice algebra and the kinematic obstruction below are proved. The proposed separated-correlation contraction is a sufficient condition, not an established Ising estimate. No theorem in this note proves conformal covariance of a critical three-dimensional Ising scaling limit.

Sources inspected on 2026-10-06; PDF page numbers count the title page as page 1.

Baseline: repository commit `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`; other research units were read-only. This note develops the exact translation-orbit quotient used in the older `local-vector-contact.md` work, without importing that work's conclusions as independent validation.

## 1. What the quoted scale-to-conformal arguments actually require

### 1.1 Delamotte–Tissier–Wschebor

[DTW, arXiv:1501.01776v4](https://arxiv.org/pdf/1501.01776v4), §§III–VI, has three distinct inputs:

* An infrared fixed point with a usable local eigenoperator space; the special-conformal breaking functional in Eqs. (14)–(15) would be an integrated vector eigenperturbation of dimension −1.
* The nonperturbative matching assumption Eq. (24): lattice discretizations with the same naive smooth limit have proportional leading separated correlations.
* A unitary, nonfree scale-invariant continuum theory, used after Eq. (44) to obtain strictly positive anomalous dimension.

The actual inequality in Eqs. (36)–(37) bounds even on-site scalar correlations by the square of the spin propagator. The gain of two inverse powers of separation in the vector bound is transferred from derivatives of scalar scaling functions, Eq. (39), to split composites, Eqs. (40)–(41), using Eq. (24). Thus the vector estimate is not a consequence of Lebowitz inequalities alone. Section III, PDF p. 3, explicitly sets aside continuum-limit existence. An actual nearest-neighbor critical lattice model has not been shown there to satisfy the complete input package.

### 1.2 The later clarification leaves this input open

[De Polsi–Tissier–Wschebor, arXiv:1907.09981v2](https://arxiv.org/pdf/1907.09981v2), §5.1, Eqs. (48)–(50), spells out the same matching assumption, retaining internal and lattice-reflection symmetries. PDF p. 25 explicitly says its validity beyond perturbation theory was not proved. The explanation in terms of adding centered differences is a proposed operator-relevance principle, not a lattice bound proved in that paper.

[DTW's reply, arXiv:1802.07157v2](https://arxiv.org/pdf/1802.07157v2), pp. 2–3, likewise acknowledges that its Eq. (3) was not proved nonperturbatively. Its correction concerning the O(2) current and charge-conjugation symmetry matters: that disputed O(2) example cannot simply be recycled as an Ising counterexample. The unresolved matching input is sufficient to prevent using the argument as an unconditional lattice-to-CFT theorem, without deciding every point in that debate.

### 1.3 Numerical virial exclusion and local stress tensors

[Meneses et al., arXiv:1802.02319v5](https://arxiv.org/pdf/1802.02319v5), §2.3 and Eq. (2.2), matches a particular lattice probe to scaling operators and extracts a numerical lower bound on the lowest visible vector. This does not uniformly exclude operators having zero overlap with that probe. Appendix B gives a valuable exact lattice observation: a polar composite may fail to be a total lattice derivative even when a naive continuum expression is one. The present note supplies a different witness and an orbit proof. The note added on PDF p. 13 retains the authors' objections to DTW; removal of their old critical appendix was not a retraction of those objections.

[Paulos–Rychkov–van Rees–Zan, arXiv:1509.00008v3](https://arxiv.org/pdf/1509.00008v3), §4.2, especially PDF pp. 23–25, explicitly separates assumptions about a scale-invariant local theory, a discrete operator spectrum, and a local stress tensor satisfying Ward identities. Its all-orders perturbative argument in §4.1 does not establish these ingredients for the strongly coupled critical hard-spin lattice. The familiar inference from a virial obstruction to conformal covariance has a current-construction obligation as well as a spectrum obligation.

Locality of reconstructed fields does not itself supply a local stress tensor that is a Wightman operator-valued distribution with the vacuum in its domain. A useful precise caution is [Dütsch–Rehren, arXiv:math-ph/0209035](https://arxiv.org/pdf/math-ph/0209035), §3, especially Eqs. (3.6)–(3.9): their generalized-free-field stress density is a singular quadratic form and is not a Wightman field; its vacuum fluctuations diverge, although its matrix elements on the specified Wightman domain are finite. This example is not a counterexample to Ising conformality. It shows why the regularity class of the proposed current must be stated and proved.

## 2. The exact hard-spin quotient

Let \(\mathcal P\) be the real vector space of finite local observables of spins \(\sigma_x\in\{-1,1\}\), \(x\in\mathbb Z^3\). Its Walsh basis is

\[
m_A=\prod_{x\in A}\sigma_x,
\qquad A\subset\mathbb Z^3\text{ finite},
\]

including \(m_\varnothing=1\). Repeated spin factors disappear because \(\sigma_x^2=1\). Write \(\tau_zm_A=m_{A+z}\). Let

\[
\mathcal D=\operatorname{span}\{\tau_zF-F:z\in\mathbb Z^3,\ F\in\mathcal P\}.
\]

This is exactly the space of finite sums of lattice divergences: an arbitrary translation difference is a finite telescoping sum of unit-coordinate translation differences.

### Proposition 1: orbit sums characterize the quotient

The quotient \(\mathcal P/\mathcal D\) has one basis vector for each translation orbit of finite subsets of \(\mathbb Z^3\). Consequently \(F=\sum_Ac_Am_A\) is in \(\mathcal D\) if and only if the sum of its coefficients within each translation orbit is zero.

**Proof.** Each translation difference has zero coefficient sum in every orbit. Conversely, if an orbit has coefficients summing to zero, choose one set \(A_0\) in it and write its contribution as \(\sum_{A\ne A_0}c_A(m_A-m_{A_0})\). Each summand is a translation difference. Only finitely many sets occur. Distinct Walsh monomials are linearly independent on spin configurations, so there is no extra relation. ∎

This proof is purely algebraic and holds at every temperature and for every spin distribution.

### Proposition 2: the even polar sector begins at four distinct spins

Let \(F\) be globally spin-flip even, inversion odd, and of Walsh degree at most two. Then \(F\in\mathcal D\). In particular every component of an even polar-vector observable of degree at most two is a lattice divergence.

**Proof.** The constant part is inversion even and therefore vanishes. For a two-point set \(A=\{r,s\}\),

\[
-A=A-(r+s).
\]

Inversion therefore acts trivially on the translation-orbit class of every bilinear monomial. It acts as −1 on \([F]\). Over the real numbers this forces \([F]=0\). ∎

The conclusion concerns Walsh degree, meaning the number of distinct spins in a monomial. It does not give a scaling-dimension bound.

## 3. A minimal-degree polar witness surviving the quotient

For \(s=(s_1,s_2,s_3)\in\{-1,1\}^3\), define the tetrahedral stars

\[
A_s=\{0,s_1e_1,s_2e_2,s_3e_3\},
\qquad M_s=m_{A_s},
\]

and

\[
V_i=\sum_{s\in\{-1,1\}^3}s_iM_s
=\sigma_0(\sigma_{e_i}-\sigma_{-e_i})
\prod_{j\ne i}(\sigma_{e_j}+\sigma_{-e_j}).
\tag{3.1}
\]

### Proposition 3: the three components define a nonzero polar subspace in the quotient

The \(V_i\) are spin-flip even, transform as a polar vector under all signed coordinate permutations, and their three classes in \(\mathcal P/\mathcal D\) are linearly independent.

**Proof.** Every monomial has four distinct spins. A sign change of coordinate \(i\) changes the sign of the difference in (3.1); a sign change of another coordinate exchanges the terms in one sum. Permuting coordinates permutes the components. This is the full cubic polar transformation law.

The centroid of \(A_s\) is \(s/4\). If \(A_s+z=A_t\) for an integer translation \(z\), then

\[
z=(t-s)/4.
\]

Every coordinate on the right is \(0\) or \(\pm1/2\). Hence \(z=0\) and \(s=t\). All eight stars belong to distinct translation orbits. A relation \(\sum_iv_i[V_i]=0\) would imply \(\sum_iv_is_i=0\) for every sign vector \(s\). Multiplying by \(s_k\) and summing over the eight sign vectors gives \(8v_k=0\). ∎

Together with Proposition 2, this proves minimality of spin degree four for a nonzero even polar class. No assertion is made that the witness has the smallest possible scaling dimension, that its scaling limit exists, or that it overlaps with a hypothetical virial current.

The eight star classes also give a convenient finite representation space. Its inversion-odd part has basis \(s_1,s_2,s_3,s_1s_2s_3\), viewed as coefficients on the stars; the first three are the polar subspace. This can support a targeted correlation calculation without enumerating arbitrary lattice polynomials.

## 4. The actual correlation quantity to estimate

Take a translation- and cubic-invariant Ising state; at zero field global spin-flip symmetry is compatible with this setup. Put \(G(B)=\langle m_B\rangle\). Every \(M_s\) has the same expectation by coordinate reflections, so \(\langle V_i\rangle=0\).

For \(|x|\) large enough that the two star supports are disjoint,

\[
K_{ik}(x):=\langle V_i\,\tau_xV_k\rangle
=\sum_{s,t\in\{-1,1\}^3}s_it_k\,
G\big(A_s\cup(x+A_t)\big).
\tag{4.1}
\]

This is an exact signed combination of 64 eight-spin correlations of the actual lattice model. Equivalently each summand can be replaced by

\[
G\big(A_s\cup(x+A_t)\big)-G(A_s)G(A_t),
\]

because the disconnected contribution cancels in the signed sum.

A bound for the individual unsigned terms does not retain the cancellations in (4.1). Applying a triangle inequality loses precisely the information needed for improved vector decay. Any claimed gain must identify a signed random-current identity, a uniform estimate for internal shape changes of these clusters, or another mechanism that survives this sum.

There is an exact geometric distinction:

* A translation derivative moves every endpoint of a cluster together.
* The sign \(s_i\) in (4.1) changes one endpoint relative to the others.

The second operation is not a translation derivative in the quotient, as Proposition 3 already proves. This prevents replacing the signed eight-point combination by an ordinary spatial derivative without an additional local-operator matching theorem.

## 5. Why off-diagonal analyticity and smooth-field Taylor expansions do not close this gap

For a fixed smooth scalar function \(f\), replacing spins in (3.1) by \(f(ax)\) gives

\[
V_i[f]=8a f(0)^3\partial_if(0)+O(a^3)
=2a\partial_i\big(f(0)^4\big)+O(a^3).
\tag{5.1}
\]

The leading smooth expression is a derivative, whereas the exact lattice class is nonzero. This is not a contradiction: smooth-field Taylor expansion and the critical rough-field scaling limit are different operations. For hard spins the mismatch is especially visible in the identity \(\sigma_x^{2m}=1\); the on-site derivative of this observable vanishes identically, while split even composites can carry nonzero correlations.

One cannot fix this simply by assuming that continuum spin correlations are analytic when all insertions are distinct. In (4.1), rescaling the macroscopic separation to order one collapses four points in each cluster. Analyticity on compact subsets bounded away from every partial diagonal gives no uniform estimate along this collapsing family. A centered difference that reverses an endpoint even crosses a collision with the center along its straight interpolation path.

### Proposition 4: an explicit dimension-two mixing coefficient obeys the remaining kinematics

This proposition constructs a kinematically allowed coefficient, not an Ising operator or a positive quantum field theory.

Let \(r_1,\ldots,r_4\in\mathbb R^3\), let \(\bar r=\tfrac14\sum_ar_a\), and set

\[
\rho^2=\sum_a|r_a-\bar r|^2,
\qquad
q_i=\sum_a(r_a-\bar r)_i|r_a-\bar r|^2.
\]

For a scalar external dimension \(\Delta_\sigma\) and a hypothetical polar field \(W_i\) of dimension \(\Delta_W\), the term

\[
q_i\rho^{\Delta_W-4\Delta_\sigma-3}W_i(\bar r)
\tag{5.2}
\]

has precisely the scaling, rotation, translation, and identical-field permutation properties allowed in the expansion of four scalar insertions.

**Proof.** The centered moment \(q_i\) is permutation invariant, translation invariant, a polar vector under rotations/reflections, and homogeneous of degree three. The coefficient in (5.2) therefore has degree \(\Delta_W-4\Delta_\sigma\), exactly compensating the difference between the dimension of four scalars and that of \(W\). The scalar contraction of two polar vectors has the required transformation rule. The coefficient is smooth for \(\rho>0\). ∎

For the tetrahedral star \(aA_s\), direct calculation gives

\[
\bar r=as/4,
\qquad
\rho=3a/2,
\qquad
q_i=a^3s_i/8.
\tag{5.3}
\]

Thus (5.2) contributes a coefficient proportional to \(s_i a^{\Delta_W-4\Delta_\sigma}\). The parity sum defining \(V_k\) extracts it because

\[
\sum_ss_ks_i=8\delta_{ik}.
\]

In particular \(\Delta_W=2\) is not excluded by these kinematics. After multiplying by the four lattice-to-spin-field normalizations \(a^{\Delta_\sigma}\), the separated matching data allow a contribution of order \(a^2W_i\), exactly the order relevant for a three-dimensional virial current. This is not existence of a raw \(a^{-2}V_i\) limit, of a renormalized \(W_i\), or of a non-improvable virial current: coincident/contact fluctuations and descendants still need to be treated. The estimate that would rule out this separated channel must use additional dynamical information from the Ising measure.

This example also explains why two identical scalar insertions are special: their centered point configuration is inversion symmetric, whereas the centered third moment of four insertions need not vanish. The algebraic bilinear exclusion and the first possible quartic mixing are consistent.

## 6. A sharper sufficient estimate, with its scope explicit

A replacement for the broad DTW matching assumption can target separated correlations of the actual approximants of a candidate current.

Let \(F_a\) be a family of local polar probes whose physical support radii tend to zero. Their coefficients and lattice support sizes may depend on \(a\). Choose a reflected two-point channel with nonzero continuum norm. For a tangential component reflected across a plane normal to \(e_3\), define

\[
Q_a(R)=\langle F_a\,\theta_RF_a\rangle\ge0,
\]

where \(R\) is an integer lattice separation and \(\theta_R\) reflects through the plane \(x_3=R/2\). The support of \(F_a\) must lie strictly in one half-space of that plane; disjoint reflected supports alone are not the reflection-positivity hypothesis. A probe centered near the origin with shrinking physical support meets this condition eventually at each fixed positive macroscopic separation. Suppose some normalization \(b_a\) gives, for every fixed \(r>0\),

\[
b_a^2Q_a(R_a)\longrightarrow A r^{-2\Delta},
\qquad aR_a\longrightarrow r,
\qquad A>0.
\tag{6.1}
\]

### Proposition 5: a uniform separated-channel contraction excludes dimension two

If there is a constant \(\kappa<2^{-4}\), independent of \(a\) and the macroscopic separation, such that the approximating family satisfies

\[
Q_a(2R)\le\kappa Q_a(R)
\tag{6.2}
\]

at the separated scales needed in (6.1), then \(\Delta>2\).

**Proof.** Multiply (6.2) by \(b_a^2\) and pass to (6.1). The result is \(2^{-2\Delta}\le\kappa<2^{-4}\). ∎

A more flexible sufficient condition is

\[
Q_a(S)\le C(S/R)^{-4-\varepsilon}Q_a(R),
\qquad S\ge R,
\]

with \(C,\varepsilon>0\) uniform along the approximating family and for arbitrarily large ratios \(S/R\). It yields \(\Delta\ge2+\varepsilon/2\). The normalization cancels from both tests, and only separated insertions enter; coincident contact subtractions are not silently assumed to be positive random fields.

These are proposed input estimates, not proved bounds. Reflection positivity gives nonnegative reflected forms but does not by itself give the factor smaller than \(1/16\). A fixed-observable tail bound with an uncontrolled constant is insufficient for an arbitrary cutoff-dependent mixing family. Conversely, demanding (6.2) uniformly over every local observable with unrestricted coefficients may be too strong; the useful target is the actual current/defect approximating family, or a rigorously controlled operator sector. Existence and completeness of such approximants remain separate obligations.

Proving a bound only for the three explicit \(V_i\) would constrain that finite sector and would be useful evidence. It would not exclude a virial current orthogonal to this sector.

## 7. Remaining lattice-to-conformal obligations

The source audit and exact algebra support the following research order:

1. Construct the conformal-breaking insertion or a stress/scale-current family directly from the critical lattice, with a specified renormalization and a proved Ward identity.
2. Express the relevant polar sector through signed cluster correlations. The tetrahedral stars give the smallest spin-degree nontrivial test sector; (4.1) is a concrete starting observable.
3. Establish a separated-channel contraction or another signed decay estimate uniform for that family. Ordinary off-diagonal smoothness, scalar Lebowitz bounds, and naive discretization equivalence do not supply this step.
4. Pass the resulting current identity to the scaling limit and then exponentiate the infinitesimal conformal action on the appropriate domains. Existence, scale covariance, and the scope of admissible conformal maps must be tracked independently.

The main proved advance here is the exact minimal-degree reduction and the explicit kinematic demonstration of the remaining quartic obstruction. The original non-Gaussian conformal-limit problem remains open in this unit.


## Exact finite verification

`code/check-virial-tetrahedra.py` verifies the eight distinct translation orbits, all 48 signed coordinate permutations on all three components, coefficient orthogonality, and the rational identities in (5.3). It uses integer/rational arithmetic only. The analytic proofs above are the justification for the statements at arbitrary lattice position; the finite check verifies the explicit witness and its arithmetic. Results are saved in `checks/virial-tetrahedra.json`.
