# Rotation from an integrable noncontact tail

Written 2026-10-02. The covariance contact-free hypothesis can be removed from the bounded-insertion rotation theorem. For an arbitrary Ising tangent with covariance \(c\delta_0+C_0\,dx\), it is enough that the radial noncontact part have an integrable one-dimensional tail. No ultraviolet power bound is needed. Consequently **absence of a Coulomb Gaussian tangent alone implies Euclidean invariance of every tangent**; exclusion of white noise and a strict lower doubling bound are unnecessary for this symmetry conclusion. Neither Coulomb exclusion nor the full target limit is proved here.

The subsequent [Gibbs cell theorem](gibbs-contact-splitting.md) additionally realizes the regular hierarchy as a genuine field law and splits the contact as independent white noise. The rotation argument below only needs its stated OS normal-order construction and retains its integrable-tail premise.

## Statement

Let \(\mu\) be any normalized field tangent of the exact critical model, and write its full covariance as

\[
C=c\delta_0+C_0(x)\,dx.
\tag{1}
\]

The [arbitrary covariance theorem](arbitrary-tangent-covariance.md) and [positive mass representation](radial-mass-representation.md) give \(c\ge0\), a nonnegative radial nonincreasing \(C_0(r)\), local integrability in three dimensions, and the existing moment, analyticity, reflection-positivity, and polynomial round-cone properties. Suppose

\[
\int_1^\infty C_0(r)\,dr<\infty.
\tag{2}
\]

Then all moment distributions and the full field law are Euclidean invariant, and polynomial reflection positivity holds for every affine plane.

If \(C_0=0\), the [contact decomposition](contact-moment-decomposition.md) identifies the law as Gaussian white noise, and the conclusion is immediate. In the rest of the proof assume \(C_0\ne0\).

## Remove contacts on the OS space

Use the regular densities \(s_n\) and the Gaussian contact-normal-order map \(\mathcal W_c\) from [the contact theorem](contact-moment-decomposition.md#regular-hierarchy-and-reflection-positivity). They obey

\[
0\le s_{2m}\le\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}C_0(x_i-x_j)
\quad\text{almost everywhere},
\tag{3}
\]

and have no diagonal measure. They retain translation and cubic invariance, spin-flip symmetry, and their separated real-analytic representative. The measure domination \(0\le s_{2m}\,dx\le S_{2m}\) also supplies tempered continuity and the inherited Schwartz bounds. Their polynomial OS space \(\mathcal H_0\) is unitarily equivalent to the full field's OS space \(\mathcal H\), through

\[
U[P]_0=[\mathcal W_cP].
\tag{4}
\]

This unitary intertwines time and transverse translations and preserves the vacuum. The entire round spectral cone therefore holds on \(\mathcal H_0\). Ordinary positivity of the regular hierarchy as a Euclidean random field is not assumed or required.

There is also exact intertwining of the insertion algebra used below. If \(\eta_\epsilon\) is the usual nonnegative radial mollifier, \(0<\epsilon<t/8\), and \(P\) has tests strictly in the positive time half-space, the special test at time \(t/2\) is disjoint from all tests in \(\tau_tP\). No contact contraction joins them, and hence

\[
\mathcal W_c\bigl(X(\eta_\epsilon(\cdot-tn/2))\,\tau_tP\bigr)
=X(\eta_\epsilon(\cdot-tn/2))\,\tau_t\mathcal W_cP.
\tag{5}
\]

Thus the formal regular-hierarchy insertion and the actual full-field insertion correspond under (4), even though the regular hierarchy has not been given a probability-law realization.

## A row bound using local integrability

Put

\[
A_0=\int_0^1 r^2C_0(r)\,dr<\infty,
\qquad A_\infty=\int_1^\infty C_0(r)\,dr<\infty.
\tag{6}
\]

For \(0<h\le1\), monotonicity gives

\[
C_0(h)\frac{h^3}{3}
\le\int_0^h r^2C_0(r)\,dr\le A_0,
\]

and the integral comparison for a nonincreasing function gives

\[
\begin{aligned}
\sum_{k\ge1}C_0(kh)
&\le C_0(h)+h^{-1}\int_h^\infty C_0(r)\,dr\\
&\le 3A_0h^{-3}
+h^{-3}\int_h^1r^2C_0(r)\,dr+h^{-1}A_\infty\\
&\le(4A_0+A_\infty)h^{-3}.
\end{aligned}
\tag{7}
\]

The covariance row of the reflected insertion chain is bounded by

\[
K_t=2\sum_{k\ge1}C_0(kt/2)
\le16(4A_0+A_\infty)t^{-3},
\qquad0<t\le1.
\tag{8}
\]

For every fixed larger \(t\) the row is also finite by (2). The estimate makes no false claim that \(|x|^{-3}\) is locally integrable. It uses the actual local integral of \(C_0\) to control a **one-dimensional separated row**.

## Bounded insertion and its point limit

On the regular polynomial OS domain define

\[
T^0_{t,\epsilon}P
=X(\eta_\epsilon(\cdot-tn/2))\,\tau_tP.
\tag{9}
\]

The [bounded insertion proof](point-operator-rotation.md#mollified-insertion-on-the-polynomial-domain) uses polynomial OS positivity to establish symmetry, null descent, and

\[
\|T^0_{t,\epsilon}P\|_0^2
\le\|P\|_0\,\|(T^0_{t,\epsilon})^2P\|_0.
\tag{10}
\]

These are available on \(\mathcal H_0\) by (4). Its chain power estimate uses (3) and the finite row sum \(K_t\), rather than ordinary stochastic positivity. For a fixed polynomial \(P\) of degree at most \(d\), it gives

\[
\|(T^0_{t,\epsilon})^NP\|_0^2
\le C_{P,t}(1+N)^{2d}K_t^N.
\tag{11}
\]

Here every endpoint–chain pair has a fixed positive separation and bounded covariance. Endpoint–endpoint integrals are uniformly finite under translations: for compact bounded envelopes, local integrability bounds displacements of length at most one by a constant times \(\int_{|z|\le1}C_0(z)\,dz\); outside that ball monotonicity bounds \(C_0\) by \(C_0(1)\). This substitutes for the covariance Cauchy–Schwarz shortcut in the original stochastic proof. Pairings use disjoint integration variables, and only finitely many endpoint factors occur. These observations justify every constant in (11) directly on the regular hierarchy.

Iterating (10) and taking \(2^k\)-th roots in (11), then sending \(k\to\infty\), gives

\[
\|T^0_{t,\epsilon}\|\le\sqrt{K_t}.
\tag{12}
\]

The mollifier can be removed strongly. In the squared norm of
\((T^0_{t,\epsilon}-T^0_{t,\epsilon'})P\), the two special insertions stay separated from one another and from every endpoint test. The regular hierarchy is analytic at every configuration where the endpoint coordinates are also distinct. In a dominating Wick term, each special pair is uniformly bounded; every remaining endpoint pair is controlled by the **actual** locally integrable function \(C_0(x-y)\). As different covariance pairs have disjoint variables, their product is integrable on the compact endpoint domain. Its collision set has zero Lebesgue measure, and the regular hierarchy has no collision measure. Dominated convergence therefore proves the strong point limit on the dense polynomial domain. Uniform boundedness extends it to all of \(\mathcal H_0\).

The resulting operators are bounded, self-adjoint, and satisfy

\[
T^0_t=\operatorname*{s-lim}_{\epsilon\downarrow0}T^0_{t,\epsilon},
\qquad
\|T^0_t\|\le B t^{-3/2}\quad(0<t\le1),
\qquad
e^{-sH_0}T^0_te^{-sH_0}=T^0_{t+2s}.
\tag{13}
\]

By (5), the full-field insertion also has the strong limit \(UT^0_tU^{-1}\). No unsandwiched point operator is asserted.

## The rotation induction still closes

The round cone and (13) construct the common ordered tubes for \(s_n\) by the same bounded operator product as in [the point theorem](point-operator-rotation.md#the-full-ordered-point-tube). Choose \(t=\min(d_{\mathrm{tube}}/2,1/2)\) so that (13) controls every norm. The generic two-axis cover then gives an entire simultaneous angular continuation at every order. This initial continuation has order-dependent growth, but the [endpoint-cluster induction](higher-rotation-bootstrap.md) only leaves **two** middle insertions in its growth estimate.

The induction starts from radial \(s_2=C_0\). Suppose all lower even \(s_j\) are rotation invariant and consider \(s_{2k+2}\). In the OS factorization with two middle insertions, each endpoint cluster has at most \(k\) points, so its squared norm is a reflected regular moment of order at most \(2k\). Those lower-order functions have the assumed real rotations. Their reflection-geometry identity fixes the endpoint norms as the imaginary angle varies, exactly as in the cited bootstrap. All vectors and norms here belong to the positive regular OS space; ordinary positivity of the regular hierarchy is never invoked.

For a fixed generic real configuration \(x\), the tube margin at complex angle \(a+ib\) is bounded below by a positive configuration constant times \(e^{-|b|}\). Two uses of (13) therefore yield

\[
|s_{2k+2}(R_{a+ib}x)|
\le C_x e^{3|b|}.
\tag{14}
\]

Cubic symmetry makes this entire angular function \(\pi/2\)-periodic. Its Fourier frequencies are \(4j\), \(j\in\mathbb Z\). Shifting the Fourier contour upward or downward in (14) kills every nonzero coefficient because \(3<4\). Thus it is constant. Analytic continuity extends the rotation identity from generic configurations to every distinct-point configuration. Applying this in the three coordinate planes completes the induction.

The contact expansion now restores the full moments. In each term
\(c^{|\pi|}\delta_\pi s_{R_\pi}\), the pair-center measure is rotation invariant and the unmatched density has the proved rotations. Thus all complete moment measures are invariant, including their collision parts. Uniform Schwartz moment bounds extend the identities from compact tests to Schwartz tests, and moment determinacy gives invariance of the law. Translation invariance was already inherited. Conjugating any inherited coordinate reflection by a Euclidean isometry gives polynomial reflection positivity at every affine plane.

## Only the Coulomb endpoint is needed for the all-tangent conclusion

Let \(\mathcal K\) be the compact susceptibility-normalized tangent family, and let \(\mathsf G\) denote its possible unit-cube Coulomb Gaussian member. Suppose

\[
\mathsf G\notin\mathcal K.
\tag{15}
\]

The [Gaussian endpoint theorem](gaussian-endpoint-scale-flow.md#strict-upper-growth-is-exactly-the-absence-of-a-coulomb-tangent) makes this equivalent to eventual strict upper doubling, or to the relative bound

\[
\frac{\chi_M}{\chi_N}\le A(M/N)^\beta,
\qquad M\ge N\ge N_0,\qquad \beta<2.
\tag{16}
\]

For any \(\mu\in\mathcal K\), let \(M_\mu(r)\) be its full covariance mass in \(r[-1,1]^3\). Passing (16) at a fixed ratio gives
\(M_\mu(r)\le Ar^\beta\) for \(r\ge1\). Monotonicity of its radial noncontact density gives

\[
C_{\mu,0}(r)
\le\frac{3M_\mu(r)}{4\pi r^3}
\le\frac{3A}{4\pi}r^{\beta-3},
\qquad r\ge1.
\tag{17}
\]

The first inequality remains valid with a positive contact term because the mass of the Euclidean ball is bounded by the full cube mass. Since \(\beta-3<-1\), (17) proves the integrable tail (2) for every tangent. The preceding theorem applies to each \(\mu\), whether its contact coefficient is zero, positive, or accounts for the entire covariance.

Therefore **strict upper susceptibility doubling by itself implies all-tangent Euclidean invariance**. Every fixed-order finite-rotation defect of the full normalized lattice family then tends to zero, by compactness and mixed-moment convergence along every subsequence. The infinitesimal Ward version follows from the same Schwartz generator approximation already used in [the covariance-only rotation corollary](higher-rotation-bootstrap.md).

This improves the earlier endpoint-free compact-family theorem by removing its lower strict-doubling premise from the symmetry conclusion. Lower strict doubling remains equivalent to exclusion of white noise and of all covariance contacts; that separate equivalence is unchanged. Presence of a Coulomb tangent is also not a symmetry counterexample: \(\mathsf G\) itself is Euclidean invariant. The theorem does not decide arbitrary other tangents in a family containing it, and does not establish (15), unique convergence, a fixed power amplitude, non-Gaussianity, or special conformal covariance.

## Review

Two independent reviewers read the complete written proof after checking the derivation. Both passed the contact-normal-order OS identification, insertion intertwining, the constant in the \(t^{-3}\) row estimate, endpoint bounds without ordinary stochastic positivity, strong convergence using the actual \(C_0\), and every contact-sensitive step of the angular induction. They also passed the implication from strict upper doubling alone, including mixed contacts and pure white noise. The research lead independently checked the same argument and the complete contact decomposition on which it depends. No endpoint-exclusion claim is made.
