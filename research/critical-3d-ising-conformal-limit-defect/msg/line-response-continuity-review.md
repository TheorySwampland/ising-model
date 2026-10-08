# Line response continuity review

Research date: 2026-10-08. Independent actual-file audit of [the canonical line-response note](../work/line-response-continuity.md), equations (1)–(29), and [its review request](line-response-continuity.md). The established critical signed comparison, fixed-order clock response, canonical uniqueness, covariance bounds, and square-summable density convergence are treated as inputs and are not reaudited here.

## Verdict

Pass. The audit identified and then verified the correction of the prose after (22): \(D(\mu_k\Vert\mu_{k+d})=\Psi_k(d)\) has integration weight \(1-t\), while \(D(\mu_{k+d}\Vert\mu_k)\) has weight \(t\). The score-convergence paragraph now explicitly refers to expectation under \(\mu_{k+d}\). The displayed identities and all ensuing error constants are correct. No unresolved mathematical or prose correction remains.

The result concerns the full lattice laws and their row-energy scores. It neither proves Gaussianity of the bulk spin field nor claims convergence of every score moment at an arbitrary signed background.

## Diameter and operator check

The order-one signed clock response bound has coefficient \(4\coth\beta_c\) multiplying the two-propagator envelope. Choose the two most separated row indices as its probe pair. Each propagator is bounded by \(K/\operatorname{diam}\) when that diameter is positive, including the transverse cross-pair distances. This gives exactly \(B=8K^2\coth\beta_c\) in (8). At zero diameter, the trivial propagator bound and \(K\ge1\) give the same displayed constant. Repeated indices cause no exception.

For fixed distinct \(i,j\) at distance \(n\), there are \(n+1\) insertion indices between them, each with diameter \(n\), and two indices of every larger diameter. Hence the geometric sum (10) and its bound \(4/n\) are valid. Integrating the finite local derivative gives the first part of the minimum in (11); subtracting the two original covariance bounds gives its second part.

The absolute covariance row sum is at most

\[
1+4K^2\sum_{n\ge1}n^{-2}
=1+\frac{2\pi^2}{3}K^2=A.
\]

This proves the mean and diagonal estimates used in (12). With \(M=\lceil\delta^{-1}\rceil\), the harmonic and tail bounds used in (13) retain the stated factors of two and give the displayed modulus. The trivial absolute row bound is also \(2A\), so the minimum in \(\omega\) can be used for row sums as well as for operator norms. The modulus is increasing: the derivative of \(\delta\log(1+\delta^{-1})\) is positive.

For infinitely supported bounded profile differences, local convergence identifies each limiting covariance entry. The same summable row envelope then proves the operator estimate by Schur's bound. No norm convergence is inferred from local convergence alone. The inverse bound (7) follows from the two inverse norms, each at most \(2/c\).

## Mean response check

For a finite increment, the coordinate derivative identities and the uniform operator bound identify an \(\ell^2\)-valued integral in (14). The operator modulus makes the integrand norm-continuous in the interpolation parameter.

For \(d\in\ell^2\), its truncated tails vanish in both \(\ell^2\) and sup norm. Equation (6) therefore gives uniform operator convergence along the truncated interpolation paths. Their integrals converge in \(\ell^2\), and local convergence identifies every limiting coordinate with the actual mean difference. This proves (14), not merely its coordinatewise formal version. The two quadratic bounds in (15) and the error in (16) follow directly. The relative Fréchet statement is valid on admissible increments because \(\|d\|_\infty\le\|d\|_2\).

## Infinite density check

The covariance bound makes the centered finite scores Cauchy in \(L^2(\mu_k)\), with variance limit \(V_k(d)\). Let \(c_n\) denote their logarithmic normalizers. The exact finite tilt from \(k+d^{(m)}\) to \(k+d^{(n)}\) gives

\[
c_n-c_m
=\langle d^{(n)}-d^{(m)},m(k+d^{(m)})-m(k)\rangle+R_{nm},
\]

where \(0\le R_{nm}\le A\|d^{(n)}-d^{(m)}\|_2^2/2\). Both endpoints and their interpolating field are admissible. Equation (15) then gives precisely the Cauchy estimate (19).

The normalized finite densities converge in \(L^1\) by the established equivalence theorem. Meanwhile their score and normalizer limits give convergence in probability to \(e^{X_d-\lim c_n}\). Uniqueness of the probability limit identifies the actual canonical density with this exponential. Its integral is one, proving exponential integrability and \(\Psi_k(d)=\lim c_n\); no separate unjustified exponential-moment passage from \(L^2\) scores is made.

Uniform operator convergence along the truncated paths also passes the finite second-derivative identity to (20). Its weight integrates to \(1/2\), giving exactly the error constant in (21).

## Entropy and affinity check

The forward entropy is immediate from the centered score under \(\mu_k\). For the reverse entropy, the same finite scores are Cauchy in \(L^2(\mu_{k+d})\): their variance tails are bounded by \(A\|d^{(n)}-d^{(m)}\|_2^2\), and their means converge by the \(\ell^2\) mean-response theorem. Absolute continuity identifies this limit with \(X_d\). Thus both entropy integrals in (22) are legitimate and finite.

Writing \(q(t)=\langle d,C(k+td)d\rangle\), the correct two weights are

\[
D(\mu_k\Vert\mu_{k+d})=\int_0^1(1-t)q(t)\,dt,
\qquad
D(\mu_{k+d}\Vert\mu_k)=\int_0^1tq(t)\,dt.
\]

Each differs from \(q(0)/2\) by at most \(S\omega(\varepsilon)/2\). The midpoint identity is exact because \(X_{d/2}=X_d/2\). Rewriting its difference of normalizers gives the nonnegative weight \(\frac12\min(t,1-t)\), whose integral is \(1/8\). Thus the affinity error in (23) has the stated constant rather than a larger difference-of-remainders constant.

## Gaussian likelihood check

The score variances equal \(V_{k^{(N)}}(d^{(N)})\), giving tightness. The uniform quadratic remainder applied to \(td^{(N)}\) gives the uniform Laplace limit (25) throughout the admissible interval \(0\le t\le1\).

For any fixed \(0<t<1\), choose \(t<s\le1\). The bounded expectations of \(e^{sX_N}\) give uniform integrability of \(e^{tX_N}\), so every weak subsequential score limit has the displayed Gaussian Laplace transform on \((0,1)\). Tilting that limit at an interior \(t_0\) gives a moment generating function on a neighborhood of zero:

\[
\frac{M(t_0+u)}{M(t_0)}
=\exp\!\left(vt_0u+\frac12vu^2\right).
\]

Uniqueness identifies the tilted law as \(\mathcal N(vt_0,v)\); undoing the tilt identifies the original law as \(\mathcal N(0,v)\). No negative-parameter admissibility of the original sequence is required.

The normalized likelihoods consequently converge in law to \(e^{\sqrt v Z-v/2}\). They are nonnegative, have expectation one, and their limit has expectation one. Convergence in law together with convergence of these expectations gives uniform integrability. It therefore justifies both the total-variation expectation limit and likelihood weighting under the alternative law. The exact normal integral is

\[
\frac12\mathbb E\left|e^{\sqrt v Z-v/2}-1\right|
=2\Phi(\sqrt v/2)-1.
\]

The entropy limits follow from the proved deterministic remainder bounds, not from an unproved uniform-integrability assertion for likelihood times its logarithm. The affinity limit follows from its own midpoint bound. All arguments include \(v=0\) with the stated degenerate convention.

## Pressure and scope check

For a homogeneous softened row, the susceptibility difference is bounded by the absolute covariance row sum from (13), including its \(2A\) alternative bound. This justifies (28); operator-norm continuity alone would not justify summing against a constant row vector. The existing pressure identity and a twice-integrated modulus then give the uniform \(O(|h|^3\log(e/|h|))\) Taylor remainder in (29), including one-sided endpoint increments.

None of these steps requires stationary signed baselines, positive off-diagonal covariances, or admissible extrapolation beyond the critical coupling interval. The stated exclusions of a third pressure derivative, full score-moment convergence, and a bulk Gaussian limit are preserved.
