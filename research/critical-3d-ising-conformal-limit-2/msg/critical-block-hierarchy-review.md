# Review of the cooled critical block hierarchy

Date: 2026-10-06. Reviewer: Lacia, independent fiber-probe branch. Reviewed source: [the critical block hierarchy](critical-block-hierarchy.md), equations (1)–(25).

**Verdict: pass.** The construction gives actual finite vertex-transitive zero-field ferromagnetic Ising models, with uniform positive sources, whose inverse-bubble ratio tends to \(1/3\). It therefore excludes every proposed universal coefficient strictly larger than \(1/3\), including \(1/2\). The result is stronger than an abstract fourth-tensor obstruction, but it does not supply a fixed-degree or cubic-lattice counterexample or establish any universal positive lower coefficient.

The reviewer reconstructed the one-level saddle, the bubble increment, and the cooling expansion before reading the completed proof, then checked the entire source. The reviewer also exchanged these calculations with the author during development; this is an independent full derivation and source audit, not a blind review. No finite-graph enumeration, floating-point sign test, simulation, or proof assistant is used as a proof input.

## Finite model and normalization

Full support makes the base covariance \(G\) positive definite: a nonzero linear combination of the spin coordinates cannot vanish on every spin configuration. The Schur product theorem then makes \(G\circ G\) positive definite. Weighted vertex transitivity is sufficient to make both the susceptibility and the row bubble constant; full permutation symmetry is unnecessary. Consequently

\[
f=(V/m)^2\mathbf1,\qquad
(G\circ G)\mathbf1=B\mathbf1,\qquad
f^{\mathsf T}(G\circ G)^{-1}f=\frac{V^4}{m^3B}.
\]

These identities check the powers and normalization in the definition of \(R\). In particular \(B\) contains the diagonal term one.

Expanding the square in the finite tilt adds coupling \(J_{n,A}/n>0\) to every distinct pair of spins. The diagonal terms are a configuration-independent constant. Thus the displayed measure is an ordinary finite Ising ferromagnet, including the added pairs within each block. The automorphisms of the weighted base blocks together with block permutations act transitively. Every output therefore satisfies the symmetry and finite-coupling hypotheses needed to serve as a later base.

The proof assumes strictly positive base \(\kappa\), initializes with the single spin, and retains positivity at later finite stages by the positive one-level limit for sufficiently large fixed \(A\). This avoids any need to infer a strict fourth-cumulant inequality from a non-strict form of GHS.

## Exact Gaussian representation and moment limit

The Gaussian prefactor and exponent in equation (8) are correct. Conditional on the spins, the auxiliary variable is Gaussian with mean \(J_{n,A}S/n\) and variance \(J_{n,A}/n\). Conditional on that variable, the blocks are independent and each has exactly the uniformly tilted base law.

The GHS input has the required scope. [Lebowitz, *GHS and other Inequalities*, equation (1.8), printed page 88](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), applies to ferromagnetic pair interactions and nonnegative fields. Summing its third-cumulant inequality over the uniform field gives \(L'''(h)\le0\) for \(h\ge0\). Repeated indices are included in these derivatives.

The assumption \(\kappa>0\) gives \(L''''(0)=-2\kappa<0\). Hence \(L''(h)<V\) for sufficiently small positive \(h\), and GHS extends that strict inequality to every positive \(h\). Integrating twice and using spin-flip symmetry proves that zero is the unique global maximum of

\[
\phi(h)=L(h)-Vh^2/2.
\]

There is therefore no unexamined competing saddle. On a small neighborhood of zero, the quartic Taylor coefficient bounds \(\phi\) above by a negative multiple of \(h^4\). On its complement, compactness and \(L(h)\le m|h|\) give a negative quadratic upper bound. These are the two estimates in equation (10).

With \(x=n^{1/4}\kappa^{1/4}h\), the cooling term is exactly \(-Ax^2/2\), rather than merely its leading approximation. On the small-\(h\) region the scaled density is dominated by \(e^{-c x^4}\). On the complementary region the quadratic bound gives \(e^{-c\sqrt n\,x^2}\), hence a uniform Gaussian majorant. Their sum remains integrable after multiplication by every fixed power of \(|x|\). Dominated convergence therefore justifies the normalizer limit and all absolute-moment limits for the scaled auxiliary variable.

Equation (12) correctly transfers these limits to the magnetization. The Gaussian noise there is independent of the spin configuration and has a coefficient tending to zero. Solving that identity for the scaled magnetization gives bounded moments and convergence in every fixed moment order. In particular, both the second and fourth moments converge, so the normalization

\[
\kappa_n=\frac{3V_n^2-\mathbb E S^4}{2}
\]

produces exactly the constant \(k_A\), with no missing factor of two. This verifies the first two limits in equation (5).

## Bubble and affine recursion

Uniform tilting preserves vertex transitivity of the base block. Its single-site mean is therefore \(u(h)=L'(h)/m\). Conditional independence between different blocks gives their common correlation as \(\mathbb E[u(h)^2]\). Its leading term is

\[
\frac{q_AV^2}{m^2\sqrt{n\kappa}}.
\]

The local error in \(u(h)^2\) is \(O(h^4)\). Outside a fixed neighborhood of zero, boundedness of \(u\) gives a global bound by a constant times \(h^4\) for that error, so the established fourth-moment bound makes its expectation \(O(n^{-1})\).

Same-block correlations converge to their original values. Their row contribution consequently converges to the full base bubble \(B\), including its diagonal. There are exactly \((n-1)m\) cross-block terms in a row; squaring their leading correlation yields the additional term

\[
\frac{q_A^2V^4}{m^3\kappa}.
\]

Thus equation (16) is correct. Substitution into the ratio with the new vertex count \(nm\) gives

\[
R\bigl(T_{n,A}(H)\bigr)\longrightarrow
\frac{k_A}{q_A^4}R(H)+\frac{k_A}{q_A^2}.
\]

Both terms are necessary. In particular, dropping the same-block bubble would erase the first term and produce a different, incorrect hierarchy.

## Cooling expansion

The Gaussian coefficients in equation (17) check by direct evaluation of even Gaussian moments. The remainder is controlled before integration by the Taylor remainder for \(e^{-t}\), with \(t=\epsilon Z^4/12\ge0\). The denominator tends to one, so the division yielding equation (18) is justified as an asymptotic expansion with a bounded remainder, without claiming convergence of an infinite perturbation series.

Integration by parts against the quartic density gives

\[
1=\frac13\mathbb E X_A^4+Aq_A.
\]

Using this identity preserves the cancellations in \(k_A\). With \(\epsilon=A^{-2}\), the independently reconstructed coefficients are

\[
\begin{aligned}
Aq_A&=1-\epsilon+\frac83\epsilon^2-11\epsilon^3
        +\frac{544}{9}\epsilon^4+O(\epsilon^5),\\
k_A&=A^{-4}\left(1-7\epsilon+\frac{149}{3}\epsilon^2
                  +O(\epsilon^3)\right),\\
a_A&=1-3\epsilon+21\epsilon^2+O(\epsilon^3),\\
b_A&=\epsilon-5\epsilon^2+O(\epsilon^3).
\end{aligned}
\]

These agree with the source. They prove, for sufficiently large finite \(A\), that \(k_A>0\) and \(0<a_A<1\), and that

\[
\frac{b_A}{1-a_A}
=\frac13+\frac23A^{-2}+O(A^{-4})\longrightarrow\frac13.
\]

The central-window constants in equations (24)–(25) also check. Their decimal values serve only as calibration; the counterexample relies on the controlled cooling expansion and finite approximation argument.

## Finite iteration and scope

Equation (22) uses the one-level theorem only with a fixed, already chosen finite base. At each stage a sufficiently large finite block count ensures both positive output \(\kappa\) and the prescribed ratio error. If that error is less than \(\delta(1-a_A)\), its propagation through a fixed finite depth is bounded by

\[
\delta(1-a_A)\sum_{j=0}^{\ell-1}a_A^j<\delta.
\]

The order of choices is valid: choose a finite cooling parameter, then a finite depth, then successive sufficiently large finite block counts. No infinite block is substituted into a later Gaussian integral. A diagonal sequence approaching \(1/3\) can be obtained by making the cooling error, scalar-iteration error, and finite-stage approximation error all tend to zero.

For any \(c>1/3\), the strict margin between \(c\) and the chosen finite-depth scalar ratio absorbs the finite-stage approximation error. This gives an actual finite model with \(\kappa<cQ\), as claimed. Neither uniform Laplace bounds in a growing base nor a contraction uniform in \(A\) is required.

The restrictions stated in the source are essential and are retained. The graphs have growing degree and variable positive couplings; the source is uniform. The construction does not address the fixed critical nearest-neighbor cubic model, does not prove that \(1/3\) is a valid universal coefficient, and does not supply the requested non-Gaussian conformal scaling limit. Within its finite-model scope, the proof is complete.
