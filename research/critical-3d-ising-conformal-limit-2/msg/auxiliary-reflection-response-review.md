# Independent review of the auxiliary reflection bridge

Date: 2026-10-07. Reviewed [auxiliary-reflection-response.md](auxiliary-reflection-response.md) in full, including equations (1)–(20). The imported [auxiliary field](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-field.md), [physical response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-response.md), and [Ward identity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-ward.md) were also read completely and their relevant finite identities checked directly. A separate algebra check independently verified the conditional covariance and spin embedding. No author or peer file was edited by this reviewer.

**Verdict:** the plane reflection bridge passes. Its positivity, exact physical embedding, separated covariance identity, explicit localization, and vanishing Ward norm are valid with the stated support and coefficient hypotheses. It neither bounds the surviving physical tensor norm uniformly nor supplies spherical inversion positivity or a nonzero stress functional.

## Plane positivity and embedding

The finite Gaussian reference covariance is \(B\), not \(C\). For the stated bond reflection its cross-half block \(K\) is positive semidefinite: it is \(\beta I\) on the interface coordinates and zero elsewhere. Positivity of \(B\) on antisymmetric vectors gives \(D-K>0\). The shared Gaussian construction \((Z+\xi,Z+\xi')\) therefore has exactly covariance

\[
\begin{pmatrix}D&K\\K&D\end{pmatrix}
\]

and proves reflection positivity by conditional independence. Multiplication by the finite product of \(2\cosh\phi_x\) preserves the form because that product factors into a positive-half factor and its reflection. Gaussian exponential integrability handles bounded cylinder probes with these factors. The specified free exhaustion gives positivity for bounded local probes in the inherited infinite-volume auxiliary law. Reflection invariance and ordinary \(L^2\) approximation then extend it to the half-space observables used in the proof.

For the physical embedding, conditional independence of distinct spins given \(\phi\) is the essential input. The reflected support of a positive-half spin cylinder is disjoint from every positive-half support, so

\[
E[(\Theta F)G\mid\phi]
=(\Theta\mathcal IF)(\mathcal IG).
\]

Expectation gives equation (5). The linear map thus preserves the sesquilinear form, descends through the null quotient, and extends isometrically to its Hilbert completion. Its image need not be the entire auxiliary space. It is not a homomorphism on overlapping same-half observables: \(\sigma_x^2=1\) must be reduced before conditional expectation, whereas \((\mathcal I\sigma_x)^2=\tanh^2\phi_x\).

The proof uses bond reflection in a lattice plane. It invokes no inversion of a sphere.

## Metric covariance and localization

With \(\psi=\sigma+\eta\), where \(\eta\sim N(0,C)\) is independent of the spins, expansion gives

\[
Q_H=S_H+\sigma^{\mathsf T}H\eta
+\tfrac12\bigl(\eta^{\mathsf T}H\eta-\operatorname{tr}(CH)\bigr).
\]

The two noise terms have conditional mean zero. Their mutual covariance vanishes by Gaussian parity. Their respective conditional cross covariances with the corresponding \(K\)-terms are \(\sigma^{\mathsf T}HCK\sigma\) and \(\tfrac12\operatorname{tr}(CHCK)\). Total covariance proves (7), with every factor retained. Although \(HCK\) need not be symmetric, its scalar quadratic form equals the expression with \(H,K\) exchanged. Conditioning the joint expectation \(E[F(\sigma)Q_H(\phi)]\) in its two orders proves the exact mixed-response identity.

Support means all endpoint vertices of the source bonds. For symmetric \(H\), this includes its row and column supports. Bounded nearest-neighbor coefficients imply uniformly bounded \(H\sigma\). The absolute row-tail bound for \(C\) consequently gives

\[
\sum_{x\in U,y\in V}|C_{xy}|
\le C|U|q^{d(U,V)}.
\]

This proves the first contribution in (8). In the trace contribution both inverse-kernel factors cross the support gap; bounded degree and one additional pointwise kernel bound actually give \(Ca^{-3}q^{2d_a}\), which implies the displayed estimate. Separation of coefficient centers without their endpoint neighborhoods would not suffice; the main note uses the correct vertex support.

For every \(x\in U_a\), Minkowski and the uniform fourth moments give

\[
\|\psi_x-\psi_x^+\|_4\le Cq^{g_a},\qquad
\|\psi_x\|_4+\|\psi_x^+\|_4\le C.
\]

Expanding each quadratic bond product, applying Hölder, and summing \(O(a^{-3})\) bonds proves both estimates in (11). The half-space cutoff is still an infinite sum within \(H_+\), but it is an \(L^2\) limit of genuine positive-half cylinders. This is sufficient for the reflection space; no finite range in \(\phi\) is asserted.

In the reflected square of the untruncated centered \(Q_H-\mathcal IS_H\), the two mixed covariances and the physical embedding cancel its physical spin covariance exactly. What remains is precisely the separated Gaussian residual from (7). The reflected support gap is at least \(2g_a-1\). Each replacement of \(Q_H\) by \(Q_H^+\), including the change of mean, costs at most \(Ca^{-6}q^{g_a}\) by ordinary \(L^2\) Cauchy–Schwarz. This proves (12), with positivity applied only after localization. Equation (13) follows directly from the covariance comparison and the same replacement bound, so it does not assume that either individual norm is bounded.

The exponential estimates survive any fixed polynomial growth of coefficients. For example, replacing bounded coefficients by \(O(a^{-r})\) changes the bounds in (11) to \(Ca^{-3-r}\) and \(Ca^{-3-r}q^{g_a}\), and the bound in (12) to \(Ca^{-6-2r}q^{g_a}\). The support cardinality and physical gap hypotheses remain necessary.

## Surviving physical norm

Lebowitz bounds each covariance of separated bonds by two products of spin two-point functions. With the assumed \(G_c(z)\le C(1+|z|)^{-p}\), each product is \(O(a^{2p})\); there are at most \(O(a^{-6})\) bond pairs. Taking absolute coefficients gives (14). Positivity of the resulting reflection norm follows separately from spin reflection positivity, not from the signs of the tensor coefficients.

The upper bound \(Ca^{2p-6}\) is insufficient for a uniform stress bound. Its divergent right-hand side proves no divergence of the actual norm. The susceptibility comparison requires a two-sided power law if it is stated as comparability with \(\chi_{1/a}^2\). This minor precision was raised during review, and the final author text explicitly retains the two-sided hypothesis for that comparison.

## Ward insertion

Equation (16) is exact because the differentiation indices in \((M\phi)\cdot\nabla F\) are the nonzero rows of \(M\). Its column support does not matter for this disjoint-probe identity. Smooth cylinders avoiding those rows are dense in the corresponding \(L^2\) subspace, so the zero pairing extends there. Applying it to \(\mathcal IF\) and conditioning back to the spins is legitimate.

For the positive-half representative, both row and column supports do matter: they keep \(M\phi\), the hyperbolic-tangent term, and the trace contribution within the positive-half algebra after replacing \(C\phi\) by \(\psi^+\). The row bound \(Ca^{-1}\) and \(O(a^{-3})\) active rows give \(Ca^{-4}\) for the ordinary \(L^2\) norm and \(Ca^{-4}q^{g_a}\) for the cutoff error, as in (18).

The reflected centered cutoff score is negative-half measurable, hence has exactly zero pairing with the untruncated \(W_M\) by (16). The remaining reflected square is its pairing with the centered cutoff error. Cauchy–Schwarz gives \(Ca^{-8}q^{g_a}\), and auxiliary reflection positivity supplies its nonnegative sign. This proves (19).

For disjoint row-and-column supports, differentiating \(W_N\) leaves only the derivative of \(C\phi\). This proves (20). The two factors \(M\phi,N\phi\) each have \(L^2\) norm \(O(a^{-1})\), and summing the cross-kernel row tail over \(O(a^{-3})\) rows gives the stated \(Ca^{-5}q^{d_a}\) bound.

The distinction from exact finite-mesh nullity is substantive. On a two-vertex edge with coupling \(\beta>0\), choose the one-site diagonal generators \(M=E_{11}\), \(N=E_{22}\). Then (20) gives

\[
E[W_MW_N]
=-\frac{\beta}{b^2-\beta^2}
\left[(b^2+\beta^2)\tanh\beta+2b\beta+\beta\right]<0.
\]

Thus a full quasi-local reflected pairing need not vanish or be nonnegative. These scores are not positive-half observables. The final author text correctly reserves reflection-norm positivity for the localized representatives.

## Review scope

The peer [stress criterion](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/stress-gaussian-criterion.md) and its [review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-stress-gaussian-criterion.md) were read in full. Its imported abstract implication checks: a uniformly bounded functional with an \(s^3\) overlap gives an \(s^6\) norm lower bound, while the degree-two angular Wick calculation gives the displayed coefficient \(64\pi\Delta(2\Delta+1)/15\) and power \(s^{4\Delta+4}\). The radial prefactor cancellation and final four-linear polarization are correct under their stated hypotheses. The optional published continuum stress normalization and generalized-free-field discussion are not inputs to this lattice bridge and were not separately re-audited here.

The present proof establishes quantitative statements at each mesh and passage of the displayed errors to zero. It does not construct a common continuum Hilbert space, a full scalar limit, a bounded nonzero physical stress state, a Ward overlap, or spherical inversion positivity. No critical exponent, Gaussian exclusion, or conformal theorem for the fixed three-dimensional Ising model follows from the reviewed bridge alone.
