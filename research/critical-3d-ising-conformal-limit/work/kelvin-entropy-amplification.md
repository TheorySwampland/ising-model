# Kelvin entropy amplification by recursive annular selection

Written 2026-10-02. Under the hypotheses of the [Kelvin-law dichotomy](kelvin-law-dichotomy.md), a nonconformal field admits a fixed noisy annular probe whose observation laws at \(n\) successive scales satisfy

\[
D(P_n\Vert Q_n),\ D(Q_n\Vert P_n)
\ge c\frac{n}{\log(n+1)}-C.
\tag{1}
\]

This improves the previously established \(c\sqrt n-C\) lower bound, without an additional field hypothesis. The proof recursively discards separating intervals while retaining at least half the observation times. At a Laplace parameter of order \(1/\log n\), the gaps suppress the error from every recursive split. Consequently

\[
\boxed{\quad
D(Q_n^{f,\sigma}\Vert P_n^{f,\sigma})
=o\!\left(\frac{n}{\log n}\right)
\quad\text{for every fixed real }f\in C_c^\infty(\mathbb R^3\setminus\{0\})
\quad}
\tag{2}
\]

at one fixed \(\sigma>0\) suffices for Kelvin covariance and hence full Möbius covariance. The reverse entropy direction also suffices. No upper bound of this order is established for the specified Ising field; the automatic bound remains \(O(n)\). This is a conditional improvement of the comparison criterion, not an existence, uniqueness, non-Gaussianity, or conformal-invariance theorem for the target lattice model.

## Hypothesis and separating observable

Assume an existing centered, spin-flip-symmetric, Euclidean-invariant, scale-covariant Ising field law \(\mu\), with covariance \(A|x-y|^{-2\Delta}\), where \(A>0\) and \(1/2<\Delta<1\), and association of vectors of nonnegative compact smooth smearings. Let \(\nu=K_*\mu\) be its Kelvin-transform law on the punctured space. The [earlier note](kelvin-law-dichotomy.md#hypothesis-and-transform) gives the pullback convention and proves that \(\nu\) has the same covariance, association, and dilation stationarity. Scale covariance of the full law is a hypothesis; it is not inferred here for a nonunique tangent from its covariance alone.

If \(\mu\ne\nu\), characteristic functionals and inherited spin-flip symmetry supply a single real punctured compact smooth test \(f\) and a cosine witness separating their one-time laws. With independent \(\xi_j\sim N(0,\sigma^2)\), define

\[
Z_j=(T_{2^j}\Phi)(f)+\xi_j,
\qquad H_j=\cos Z_j\in[-1,1].
\tag{3}
\]

Gaussian convolution multiplies the difference of the cosine expectations by \(e^{-\sigma^2/2}\), so

\[
\delta=|m_\mu-m_\nu|>0,
\qquad m_\rho=\mathbb E_\rho H_0.
\tag{4}
\]

The cosine argument can be absorbed into \(f\). Denote the law of \((Z_0,\ldots,Z_{n-1})\) by \(P_n\) under \(\mu\) and by \(Q_n\) under \(\nu\).

The estimates below also hold for a fixed finite signed probe family and any fixed bounded smooth witness with bounded first derivatives, rescaled into \([-1,1]\). Only the single-probe version is needed for (2).

## Block estimate from association

Split \(f\) into a difference of two nonnegative compact smooth tests in the punctured space, and let \(U_j\) be their two-dimensional dilated signal vector. There exist constants \(C_0<\infty\) and \(\kappa=\Delta\log2>0\) such that, under either law, every coordinate cross covariance satisfies

\[
0\le\operatorname{Cov}_\rho(U_i^\alpha,U_j^\beta)
\le C_0e^{-\kappa|i-j|}.
\tag{5}
\]

The large-separation estimate follows directly from the Riesz covariance and the supports being bounded away from zero. Increasing \(C_0\) covers the finitely many smaller separations. Association gives, for bounded differentiable functions of disjoint collections of these coordinates,

\[
|\operatorname{Cov}_\rho(F(U_A),G(U_B))|
\le\sum_{i\in A,\ j\in B}\sum_{\alpha,\beta}
\|\partial_{i,\alpha}F\|_\infty
\|\partial_{j,\beta}G\|_\infty
\operatorname{Cov}_\rho(U_i^\alpha,U_j^\beta).
\tag{6}
\]

This is the elementary increasing-function comparison proved in the [dichotomy note](kelvin-law-dichotomy.md#dilation-mixing-from-association); the constants below absorb the fixed coordinate count and witness derivatives.

Fix either law \(\rho\), set \(Y_j=H_j-m_\rho\), and write \(S_A=\sum_{j\in A}Y_j\). In particular \(\mathbb E_\rho S_A=0\) and \(|Y_j|\le2\). First, (5)–(6), averaging independent noise before taking distinct-time covariances, imply

\[
\operatorname{Var}_\rho(S_A)\le V|A|
\tag{7}
\]

for every finite index set \(A\), with \(V\) independent of \(A\) and of the choice \(\rho\in\{\mu,\nu\}\). Indeed the absolute off-diagonal covariances are bounded by a summable geometric sequence, and \(\operatorname{Var}H_j\le1\).

Next let \(A\) lie to the left of \(B\), with at least \(g\) omitted integer sites separating them, and let \(|A|+|B|\le s\). For real \(t\), condition on the signal and average the independent noises separately. The resulting function corresponding to \(e^{tS_A}\) is a product of \(|A|\) factors; each coordinate derivative has absolute value at most

\[
C|t|e^{2|t||A|}.
\]

The analogous derivative bound holds for \(B\). Moreover

\[
\sum_{i\in A,\ j\in B}e^{-\kappa(j-i)}
\le C_\kappa e^{-\kappa g},
\]

by extending the sets to the two half-lines ending and starting at their nearest endpoints. Consequently

\[
\left|
\mathbb E_\rho e^{t(S_A+S_B)}
-\mathbb E_\rho e^{tS_A}\,\mathbb E_\rho e^{tS_B}
\right|
\le Ct^2e^{2|t|s-\kappa g}.
\tag{8}
\]

The derivative estimate uses only boundedness of \(H_j\), the fixed witness derivative, and independence of the auxiliary noises. It makes no independence assumption about the field at different scales.

Every centered partial sum satisfies \(\mathbb E_\rho e^{tS_A}\ge1\) by Jensen's inequality. Thus an additive error bound \(\varepsilon\) on the right of (8) also gives the multiplicative upper bound

\[
\mathbb E_\rho e^{t(S_A+S_B)}
\le(1+\varepsilon)
\mathbb E_\rho e^{tS_A}\,\mathbb E_\rho e^{tS_B}.
\tag{9}
\]

Centering at the stationary mean is essential for this simple conversion.

## Recursive choice of observation time

Put

\[
\ell=\log(n+1),\qquad
a=b=4/\kappa,\qquad
B\ge64(b+1),\qquad
0<\eta\le\min\!\left(1,\frac{\log2}{16a}\right),
\qquad t_n=\eta/\ell.
\tag{10}
\]

Here \(a,b,B,\eta\) are fixed constants; \(t_n\) decreases with \(n\). Starting from \(I_0=\{0,\ldots,n-1\}\), apply this deterministic rule to an integer interval \(I\) of length \(s\):

* If \(s\le B\ell\), retain the entire interval as a leaf.
* If \(s>B\ell\), remove a middle gap of
    \[
    g(s)=\left\lceil at_ns+b\ell\right\rceil
    \tag{11}
    \]
    sites. Split the remaining sites into a left and right interval whose lengths differ by at most one, and recurse on both.

For all sufficiently large \(n\), the gap satisfies \(g(s)\le s/2\) whenever a split occurs: \(at_n\le1/4\), and \((b\ell+1)/s\le(b+1)/B\le1/4\). Each child therefore has length at least \(s/4-1\) and at most \(s/2\). The process terminates, and every terminal interval has length at least \(B\ell/8\), after enlarging the lower threshold for \(n\). To check the last assertion, use the lower child bound at its parent, whose length is greater than \(B\ell\). The root is split for all sufficiently large \(n\).

Let \(J_n\) be the union of the leaves and \(M_n=|J_n|\). There are at most \(8n/(B\ell)\) leaves and fewer internal nodes. At any fixed depth the intervals are disjoint, so their lengths sum to at most \(n\); the number of depths is at most \(\log_2n+1\). Hence the total number of omitted sites is bounded by

\[
\begin{aligned}
n-M_n
&\le at_n n(\log_2n+1)
+(b\ell+1)\frac{8n}{B\ell}\\
&\le\frac n8+\frac n8\le\frac n2
\end{aligned}
\tag{12}
\]

for sufficiently large \(n\), by (10). In the first term one uses \(\log n\le\ell\) and \(\ell\ge\log2\). The relaxed conclusion

\[
M_n\ge n/2
\tag{13}
\]

is all that will be needed. The same deterministic index set \(J_n\) is used under both candidate laws.

## Laplace estimate and testing error

At an internal node of original interval length \(s\), use (8) for the retained descendants in the two children. Their combined cardinality is at most \(s\), and the separating gap is (11). For \(t=t_n\) or \(t=-t_n\),

\[
Ct_n^2e^{2t_ns-\kappa g(s)}
\le Ct_n^2e^{-2t_ns-4\ell}
\le Ct_n^2(n+1)^{-4}
=:\varepsilon_n.
\tag{14}
\]

Iterating (9) throughout the tree multiplies at most \(n\) factors \(1+\varepsilon_n\). For a terminal interval \(I\), (7), \(\mathbb E S_I=0\), and \(|S_I|\le2|I|\) give

\[
\begin{aligned}
\mathbb E_\rho e^{tS_I}
&\le1+\frac{t^2}{2}e^{2|t||I|}\mathbb E_\rho S_I^2,\\
\log\mathbb E_\rho e^{tS_I}
&\le\frac V2 e^{2\eta B}t_n^2|I|,
\qquad t\in\{t_n,-t_n\}.
\end{aligned}
\tag{15}
\]

The first line is the elementary Taylor bound \(e^u\le1+u+\tfrac12u^2e^{|u|}\). The second uses \(|I|\le B\ell\), so \(t_n|I|\le\eta B\), uniformly in \(n\).

Summing the leaf bounds and using \(\log(1+\varepsilon_n)\le\varepsilon_n\) proves, for a fixed finite constant \(C_1\),

\[
\log\mathbb E_\rho e^{\pm t_n S_{J_n}}
\le C_1t_n^2n+n\varepsilon_n.
\tag{16}
\]

For every fixed \(u>0\), exponential Markov and (13) now give

\[
\begin{aligned}
\mathbb P_\rho\left\{
\pm\frac1{M_n}S_{J_n}\ge u
\right\}
&\le\exp\!\left(-\frac{ut_nn}{2}
+C_1t_n^2n+n\varepsilon_n\right)\\
&\le C_u\exp\!\left(-c_u\frac n{\log(n+1)}\right).
\end{aligned}
\tag{17}
\]

The second line follows because \(t_n\to0\), while \(n\varepsilon_n=o(1)\). Constants may depend on the fixed witness and on \(u\), and are not asserted to remain uniform as \(u\downarrow0\).

Take \(u=\delta/2\), and define \(E_n\) to be the event that the average of \(H_j\) over \(j\in J_n\) lies on the \(\nu\)-mean side of the midpoint between \(m_\mu\) and \(m_\nu\). Then

\[
P_n(E_n),\ Q_n(E_n^c)
\le C\exp\!\left(-c\frac n{\log(n+1)}\right).
\tag{18}
\]

These are tests of the original length-\(n\) observation vectors: ignoring the omitted coordinates is a measurable operation, not a change in the laws appearing in (1).

## Entropy consequence and remaining gap

Let \(e_n\) denote the right side of (18), increased if needed to cover finitely many small \(n\). The binary log-sum bound gives, in either relative-entropy direction,

\[
D(P_n\Vert Q_n),\ D(Q_n\Vert P_n)
\ge (1-e_n)\log(1/e_n)-\log2
\ge c'\frac n{\log(n+1)}-C'.
\tag{19}
\]

Only sufficiently large \(n\), for which \(e_n<1\), are used in the first inequality. Cauchy–Schwarz on \(E_n\) and its complement also gives

\[
\operatorname{Aff}(P_n,Q_n)
=\int\sqrt{p_nq_n}
\le2\sqrt{e_n}
\le C'\exp\!\left(-c'\frac n{\log(n+1)}\right).
\tag{20}
\]

If (2) held for every fixed single probe, a nonconformal pair would contradict (19) for its separating probe. Thus the two punctured laws must agree. The covariance-continuous extension through the puncture and the finite Möbius-domain passage are already proved in the [dichotomy note](kelvin-law-dichotomy.md#equality-or-singularity); they apply unchanged.

For comparison, independent coupling of the two signal vectors followed by the common Gaussian noise gives only

\[
D(P_n\Vert Q_n),\ D(Q_n\Vert P_n)
\le \frac{n\,\mathbb E_\mu\Phi(f)^2}{\sigma^2}.
\tag{21}
\]

The improvement from \(\sqrt n\) to \(n/\log n\) therefore narrows the missing entropy upper estimate to a logarithmic factor below the automatic linear estimate. It does not prove that estimate. A merely sublinear upper bound, without a rate strong enough for (2), would still not meet the criterion. No linear entropy lower bound is claimed by the recursive argument.

## Review

The derivation is elementary and uses no external concentration theorem. An independent collaborator reviewed the argument and then read the complete written note, checking the signed-probe derivative estimate, Gaussian conditioning, centering before the relative-error conversion, all constants and rounding in the recursive selection, retention count, leaf variance estimate, both tails, entropy directions, affinity, and remaining hypothesis. A further independent deterministic check of the tree count agreed. No correction was required. The review certifies the conditional amplification theorem; it does not supply the missing Ising entropy upper bound.
