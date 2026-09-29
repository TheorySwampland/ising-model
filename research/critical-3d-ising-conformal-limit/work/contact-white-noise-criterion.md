# Contact covariance and a white-noise criterion

Written 2026-09-29. The exact normalized dilation flow turns any positive contact covariance into a pure-contact tangent. Association and the Ising fourth-moment bound identify that tangent as Gaussian white noise. Together with radial covariance positivity, this yields an equivalent lattice criterion for excluding all contact terms. The criterion is not proved for the model here.

## Statement

Use the exact critical free state and the fixed nonnegative smooth normalization bump \(\psi\) of [the normalization-flow note](normalization-flow.md). Let

\[
X_a(f)=b(a)\sum_x\sigma_xf(ax),\qquad
\mathbb E X_a(\psi)^2=1,
\]

and let \(\mathcal K\) be the compact set of all subsequential field laws as \(a\downarrow0\). Define \(\mathsf W_\psi\) to be centered Gaussian white noise with covariance

\[
Q_{\mathsf W_\psi}(f,g)
=\frac{\int_{\mathbb R^3}f(x)g(x)\,dx}{\|\psi\|_2^2}.
\tag{1}
\]

For every \(\mu\in\mathcal K\), the [arbitrary-tangent theorem](arbitrary-tangent-covariance.md) gives its covariance measure in the form

\[
C_\mu=c_\mu\delta_0+C_{\mu,0}(x)\,dx,
\qquad c_\mu\geq0,
\tag{2}
\]

where \(C_{\mu,0}\geq0\) is locally integrable, continuous and radial away from zero, and bounded by \(A_\mu/|x|\) at infinity. The following statements are equivalent:

1. Every \(\mu\in\mathcal K\) has \(c_\mu=0\).
2. \(\mathsf W_\psi\notin\mathcal K\).
3. There are \(\varepsilon>0\) and \(N_0<\infty\) such that

    \[
    \chi_{2N}\geq(1+\varepsilon)\chi_N
    \quad\text{for every integer }N\geq N_0.
    \tag{3}
    \]

Here \(\chi_N=\sum_{|x|_\infty\leq N}G(x)\). The same contact-free assertion applies to every susceptibility-normalized covariance tangent: the two normalizations differ, along further subsequences, by a convergent positive factor bounded away from zero and infinity.

## From contact to pure contact

Write \(f_\lambda(x)=f(x/\lambda)\). The established normalized flow is

\[
\mathcal R_\lambda\mu
=\operatorname{Law}_\mu\left[
f\longmapsto\frac{X(f_\lambda)}{
\sqrt{Q_\mu(\psi_\lambda,\psi_\lambda)}}\right],
\qquad \mathcal R_\lambda\mathcal K=\mathcal K
\quad(\lambda>0).
\tag{4}
\]

The denominator is positive for each \(\lambda\), as proved using the reciprocal lattice normalization identities in [the flow note](normalization-flow.md#positivity-at-every-scale). Flow invariance follows from the exact identity \(\mathcal R_\lambda\operatorname{Law}(X_a)=\operatorname{Law}(X_{a/\lambda})\), continuity, and uniform moment bounds. Thus no growing or shrinking \(\lambda\) is silently interchanged with the original lattice limit.

Suppose \(c_\mu>0\). For compactly supported smooth real \(f,g\), define \(k_{f,g}(z)=\int f(x)g(x+z)\,dx\). Equation (2) gives

\[
\lambda^{-3}Q_\mu(f_\lambda,g_\lambda)
=c_\mu\int fg
+\int C_{\mu,0}(z)k_{f,g}(z/\lambda)\,dz.
\tag{5}
\]

The last term tends to zero: \(k_{f,g}\) is bounded and supported in a fixed compact set, so its absolute value is bounded by a constant times the integral of \(C_{\mu,0}\) over a ball whose radius is \(O(\lambda)\). Local integrability makes this tend to zero. In particular,

\[
\lambda^{-3}Q_\mu(\psi_\lambda,\psi_\lambda)
\longrightarrow c_\mu\|\psi\|_2^2>0.
\tag{6}
\]

It follows that the covariance of \(\mathcal R_\lambda\mu\) converges on compact smooth tests to (1) as \(\lambda\downarrow0\). Every such law belongs to the compact set \(\mathcal K\). Choose any sequence \(\lambda_j\downarrow0\), and extract a convergent subsequence there. Common higher-moment bounds identify the covariance of the limit with (1); continuity extends this identification to Schwartz tests. This constructs a field law in \(\mathcal K\) with pure-contact covariance.

Equivalently, this law is obtained by a diagonal sequence of the original lattice fields. For each fixed \(\lambda_j\), approximate \(\mu\) by lattice laws far enough along its defining subsequence to approximate \(\mathcal R_{\lambda_j}\mu\), using (4); also choose their meshes small enough that \(a_j/\lambda_j\to0\). A diagonal choice on the countable determining tests used to metrize \(\mathcal K\) gives the same limiting law. Compact flow invariance already encodes this construction.

## A pure-contact field limit is Gaussian

Let \(X\) have a law in \(\mathcal K\) and covariance

\[
Q(f,g)=\gamma\int fg,\qquad \gamma>0.
\tag{7}
\]

The exact normalization gives \(\gamma=\|\psi\|_2^{-2}\). Two inherited facts identify the entire law, rather than only its covariance.

First, finite vectors of nonnegative smooth smears are associated. The elementary association estimate proved in [the compactness note](compactness-route.md#clustering-from-covariance-decay) states that, for bounded continuously differentiable functions \(F,G\) with bounded derivatives,

\[
\left|\operatorname{Cov}\bigl(F(X(f_i)),G(X(g_j))\bigr)\right|
\leq\sum_{i,j}\|\partial_iF\|_\infty\|\partial_jG\|_\infty
Q(f_i,g_j),
\tag{8}
\]

when every \(f_i,g_j\geq0\). Thus vectors associated with disjoint supports are independent: their cross-covariances vanish by (7), and (8) factorizes their characteristic functions. Repeated grouping gives mutual independence for any finite collection of disjoint nonnegative smears.

Second, for every nonnegative smooth \(f\), the limiting Ising fourth-moment bound gives

\[
\mathbb E X(f)^4\leq3\gamma^2\left(\int f^2\right)^2.
\tag{9}
\]

Equation (7) extends \(X(f)\) uniquely and linearly in \(L^2\) from smooth tests to every real \(f\in L^2(\mathbb R^3)\). In particular \(X(\mathbf1_B)\) is defined for bounded boxes \(B\). Approximate each box from its interior by nonnegative smooth tests. The extension preserves independence for boxes with disjoint interiors, since their boundaries have Lebesgue measure zero and independence passes under convergence in probability. Fatou's lemma along an almost surely convergent subsequence of the approximations passes (9) to box indicators:

\[
\mathbb E X(\mathbf1_B)^4\leq3\gamma^2|B|^2.
\tag{10}
\]

Partition \(B\) into \(m^3\) equal subboxes \(B_{m,i}\), and put \(Z_{m,i}=X(\mathbf1_{B_{m,i}})\). These variables are independent and centered, their sum equals \(X(\mathbf1_B)\) in \(L^2\), and

\[
\mathbb E Z_{m,i}^2=\frac{\gamma|B|}{m^3},\qquad
\mathbb E Z_{m,i}^4\leq\frac{3\gamma^2|B|^2}{m^6}.
\]

For fixed real \(t\), Taylor's formula and Hölder's inequality give

\[
\mathbb E e^{itZ_{m,i}}
=1-\frac{t^2\gamma|B|}{2m^3}+r_{m,i},
\qquad
\sum_i|r_{m,i}|
\leq C_t\sum_i(\mathbb E Z_{m,i}^4)^{3/4}
\leq C_{t,B,\gamma}m^{-3/2}.
\]

Multiplying these characteristic functions and taking \(m\to\infty\) proves

\[
\mathbb E e^{itX(\mathbf1_B)}
=e^{-t^2\gamma|B|/2}.
\tag{11}
\]

Disjoint box evaluations are therefore independent centered Gaussians. Every finite collection of box step functions can be refined into a common disjoint box partition, so its joint law is Gaussian with covariance (7). Such step functions are dense in \(L^2\); the isometric extension now proves the Gaussian joint law for all Schwartz smears. Hence \(X\) has law \(\mathsf W_\psi\).

This argument uses both association and the fourth-moment bound. White covariance alone would not exclude independently scattered non-Gaussian noise.

## Equivalence with susceptibility growth

The preceding two sections show that a positive contact coefficient in any member of \(\mathcal K\) forces \(\mathsf W_\psi\in\mathcal K\). The reverse implication is immediate from (1). This proves the equivalence of statements 1 and 2.

For the remaining equivalence, use the compact family \(\mathcal T\) of susceptibility-normalized covariance tangents

\[
\nu_N=\frac1{\chi_N}\sum_xG(x)\delta_{x/N},
\qquad C([-1,1]^3)=1\quad(C\in\mathcal T).
\tag{12}
\]

The [arbitrary-tangent theorem](arbitrary-tangent-covariance.md) supplies compactness and the decomposition (2). It also proves that smooth-variance and susceptibility normalizations have the same contact alternatives. In detail, along any integer-mesh subsequence the ratio of their squared field normalizers stays between two positive constants; take a further subsequence on which that ratio converges and the fields converge. The covariance measures then differ by its positive limit. Conversely, every arbitrary-mesh field tangent can be reduced to integer meshes by the same theorem. Consequently \(\delta_0\in\mathcal T\) if and only if \(\mathsf W_\psi\in\mathcal K\).

By the [positive mass representation](radial-mass-representation.md#positive-mass-representation), a nonzero function part \(C_0\) is strictly positive at every nonzero point. Choose a nonzero nonnegative smooth function \(h\), bounded by one and supported in

\[
\{x:1<|x|_\infty<2\}.
\]

The map \(C\mapsto C(h)\) is continuous on \(\mathcal T\), and vanishes there exactly at \(C=\delta_0\). If \(\mathsf W_\psi\notin\mathcal K\), compactness therefore gives

\[
\inf_{C\in\mathcal T}C(h)>0.
\tag{13}
\]

A subsequence contradiction transfers (13) to \(\nu_N(h)\geq\varepsilon>0\) for all sufficiently large \(N\). Since \(h\leq1\) is supported strictly between the two cube boundaries,

\[
\frac{\chi_{2N}-\chi_N}{\chi_N}\geq\nu_N(h)\geq\varepsilon.
\]

This is (3).

Conversely, suppose (3) holds and set \(\delta=\log_2(1+\varepsilon)>0\). For integers \(N\geq m\geq N_0\), iterate (3) from \(m\) through the largest \(2^jm\leq N\). Monotonicity then gives

\[
\frac{\chi_m}{\chi_N}
\leq(1+\varepsilon)\left(\frac mN\right)^\delta.
\tag{14}
\]

Along any convergent covariance subsequence, take \(m=\lfloor rN\rfloor\) for fixed \(0<r<1\). The boundary of \([-r,r]^3\) carries no limiting mass, so (14) implies

\[
C([-r,r]^3)\leq(1+\varepsilon)r^\delta.
\]

Let \(r\downarrow0\). Continuity from above of the locally finite positive measure gives \(C(\{0\})=0\). This excludes contact in every susceptibility tangent, and hence in every field tangent. Statement 3 implies statement 1, completing the equivalence.

## Necessary plateau behavior

If a sequence has pure-contact covariance \(\nu_{N_j}\to\delta_0\), convergence of cube masses gives, for every fixed \(r>0\),

\[
\frac{\chi_{\lfloor rN_j\rfloor}}{\chi_{N_j}}\longrightarrow1.
\tag{15}
\]

A sufficiently slow diagonal choice therefore yields \(A_j\to\infty\), with \(N_j/A_j\to\infty\), such that

\[
\frac{\chi_{\lfloor A_jN_j\rfloor}}
{\chi_{\lfloor N_j/A_j\rfloor}}\longrightarrow1.
\tag{16}
\]

There is no lower rate for this choice of \(A_j\). The [strict susceptibility refinement](susceptibility-growth-refinement.md) and the infrared upper bound constrain its upper rate. More generally, if \(m\to\infty\), \(M\geq m\), and \(\chi_M\leq K\chi_m\) for a fixed \(K\), then

\[
\frac{\chi_M}{M^{4/3}}\longrightarrow\infty,
\qquad \chi_M\leq CKm^2,
\qquad M=o(m^{3/2}).
\tag{17}
\]

Apply (17) to the endpoints in (16), with floors absorbed since both endpoints diverge. It gives

\[
A_j=o(N_j^{1/5}).
\tag{18}
\]

Moreover, every sequence converging to a covariance with a positive contact coefficient satisfies \(\chi_{N_j}/N_j^2\to0\). Indeed, if that coefficient is \(c>0\), then for every fixed \(r>0\),

\[
\liminf_j\frac{\chi_{\lfloor rN_j\rfloor}}{\chi_{N_j}}\geq c,
\qquad
\chi_{\lfloor rN_j\rfloor}\leq Cr^2N_j^2
\]

for large \(j\). Thus \(\limsup_j\chi_{N_j}/N_j^2\leq C'r^2/c\); let \(r\downarrow0\). In particular a white-noise sequence must obey

\[
N_j^{4/3}=o(\chi_{N_j}),\qquad
\chi_{N_j}=o(N_j^2).
\tag{19}
\]

These restrictions do not contradict the present lattice estimates. The theorem isolates eventual uniform growth under doubling as an exact missing input for contact exclusion. It proves neither that input nor uniqueness, regular variation, non-Gaussianity of every tangent, or full-field rotational invariance.

The later [annular refinement](annular-growth-refinement.md) proves the additional necessary white-noise budget \(\chi_{N_j}H_{N_j}/N_j^2\to\infty\), while the absolute annular mass divided by \(N_j\) diverges unconditionally. The [fixed lattice Gaussian benchmark](lattice-mixture-plateau.md) satisfies the retained reflection and covariance inequalities, including the original reflected lower sum, yet has pure-contact tangents. It does not decide the Ising criterion above.

## Review

The contact-to-white reduction and the susceptibility criterion were independently checked at the derivation stage. A complete independent written review and the research lead passed the normalized flow and diagonal construction, block independence, the Gaussian characteristic-function argument, transfer between normalizations, the doubling equivalence, and both little-o plateau bounds.
