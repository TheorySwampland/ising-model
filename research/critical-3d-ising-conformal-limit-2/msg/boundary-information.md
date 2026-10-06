# Boundary information and the Hilbert–Schmidt budget

Research date: 2026-10-06. Starting repository commit: `af2cfee5ba27e5cc4e9b71d02ba26905b43466f0`. This note tests a bridge from the inherited [Markov exclusion criterion](../../critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md) to the [all-strength Gaussian posterior theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/all-strength-gaussian-posterior.md). The latter file's latest modifying commit in the inspected checkout is `d63bd4e99e6f36650facdd428caf6c122c3f667b`. Old units were read only. The root entry and both input documents of this unit were read in full.

The bridge does not close Gaussian exclusion. There is, however, a quantitative obstruction stronger than the failure of an assumption in a proof: **under a power-law covariance upper bound with exponent \(\Delta>1/2\), every coordinatewise Gaussian observation of the separating plane with bounded global covariance Hilbert–Schmidt budget explains asymptotically zero variance of a fixed bulk smear away from the plane.** The observation precision may vary by site and the finite observed set may grow arbitrarily. Conversely, explaining order-one bulk variance forces the squared Hilbert–Schmidt budget to grow at least as \(a^{2-4\Delta}\). At natural surface strength that budget diverges, and the actual Ising record's entropy and every fixed \(p>1\) likelihood moment against standard Gaussian noise diverge as well. The inherited common-white-noise likelihood proof therefore cannot be extended to this plane by keeping its global budget bounded.

This result leaves two distinct mathematical tasks: a source-specific posterior limit without global likelihood integrability, and a uniform approximation of full microscopic boundary information by finite-strength records. Even a solution of the first task would not supply the second. Their exact separation is given below.

## Source and hypothesis

The external comparison used here is [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3, equation (1.4)](https://arxiv.org/pdf/2107.09243v3), checked in the primary PDF on 2026-10-06. Together with ferromagnetic association it gives entrywise

\[
0\le C_h(x,y)\le G(x,y)
\tag{1}
\]

for the central spin covariance at every signed real field, compared with the zero-field free graph. This is not a matrix order for signed test vectors. Its use below is through an absolute source envelope. No coupling monotonicity of a fourth cumulant is used. In particular the CJN proof warning in [the input record](../input/README.md) and the inherited [source repair](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cjn-free-response-repair.md) is not bypassed or silently removed.

Let \(\tau(x)=\mathbb E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_x\). For the quantitative scaling conclusion assume explicitly

\[
\tau(x)\le C(1+|x|)^{-2\Delta},\qquad \frac12<\Delta<1.
\tag{2}
\]

The upper envelope (2) is automatic under the target's *full* pure-power second-moment convergence, by an elementary inherited argument worth retaining. Put \(q(n)=\tau(ne_1)\). The [MMS consequences recorded by Duminil-Copin–Panis, arXiv:2404.05700v2, footnote 1](https://arxiv.org/html/2404.05700v2) give decreasing \(q\) and \(q(|x|_1)\le\tau(x)\le q(|x|_\infty)\). Choose one nonnegative smooth bulk test at least one on a small cube. At \(a=1/n\), its variance sum contains \(c_0n^6\) positive terms whose displacements have \(\ell^1\) length at most \(n\). Hence its bounded variance is at least \(c_1n^{2\Delta}q(n)\), giving \(q(n)\le Cn^{-2\Delta}\) and then (2) by norm equivalence. This is the proof in the inherited [exponent obstruction](../../critical-3d-ising-conformal-limit/work/exponent-obstruction.md), reconstructed here; it does not require Gaussianity. A lone arbitrarily sparse scaling subsequence does not automatically give this all-scale envelope, so (2) remains explicit in that setting. The stronger directional asymptotic used later is still stated separately. The plane argument applies throughout the requested interval \((1/2,3/4]\), and in fact extends to \((1/2,1)\).

Fix a real \(f\in C_c^\infty(\mathbb R^3)\) supported in \(\{x_1\ge d\}\), \(d>0\), and use the unchanged bulk source

\[
U_a=c\,a^{3-\Delta}\sum_x f(ax)\sigma_x.
\tag{3}
\]

All sums and Gaussian experiments are first finite. They can be performed either in a finite free box containing the source and observed set, or on the corresponding finite marginal of the prescribed infinite free state. For the latter interpretation, take the free-box limit with the source, observation support and precision fixed. Finite real-field reweighting is a bounded local reweighting with positive normalizing denominator, so (1) passes to this marginal. The unobserved spins remain in the measure. Only subsequently let \(a\downarrow0\) and the observation support grow. Finite free-box correlations are bounded above by \(\tau\) by the usual ferromagnetic domain comparison, so the estimates below are uniform in the outer box as well.

## A finite source-specific information bound

Let \(I\) be any finite observed set, and choose arbitrary diagonal precisions \(s_i\ge0\). Observe every selected spin through an independent scalar standard Gaussian noise:

\[
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad (Z_i)_{i\in I}\sim N(0,I_{|I|}),
\quad Z\perp\sigma.
\tag{4}
\]

Write

\[
K_{ij}=\sqrt{s_i}\,G_{ij}\sqrt{s_j},\quad
B=\|K\|_{\mathrm{HS}}^2,\quad \kappa=\|K\|_{\mathrm{op}},\quad
F_i=\sum_x |w_x|G(x,i),\qquad U=\sum_xw_x\sigma_x.
\tag{5}
\]

The mean of \(U\) is zero. Let \(\mathcal I(U;Y)=\mathbb E(\mathbb E[U\mid Y])^2\) denote explained variance, not Shannon mutual information. Then

\[
\boxed{\quad
\mathcal I(U;Y)\le\sum_i s_iF_i^2
\le \sqrt B\left(\sum_iF_i^4\right)^{1/2}.
\quad}
\tag{6}
\]

Here is the finite proof, including the role of diagonal readouts. Run the Brownian observation \(R_i(t)=t\sqrt{s_i}\sigma_i+W_i(t)\), \(0\le t\le1\). Its path up to \(t\) has sufficient statistic \(R(t)\), and the posterior Gibbs weight differs from the original one only by the site fields \(\sqrt{s_i}R_i(t)\); the quadratic term \(-t\sum_i s_i\sigma_i^2/2\) is constant. For \(m_t=\mathbb E[U\mid R(r),0\le r\le t]\), direct Itô differentiation of the finite Bayesian quotient gives

\[
dm_t=\sum_i\sqrt{s_i}\operatorname{Cov}_t(U,\sigma_i)\,dJ_i(t),
\qquad
\frac d{dt}\mathbb E m_t^2
=\sum_i s_i\mathbb E\operatorname{Cov}_t(U,\sigma_i)^2,
\tag{7}
\]

where \(J\) is the innovation Brownian motion. All coefficients are bounded at this fixed finite experiment. Equation (1) implies \(|\operatorname{Cov}_t(U,\sigma_i)|\le F_i\). Integrating from \(m_0=0\) proves the first inequality in (6). For the second use Cauchy–Schwarz and \(K_{ii}=s_i\), since \(G_{ii}=1\): \(\sum_i s_i^2\le B\). This argument does not require a Hilbert–Schmidt approximation theorem, Gaussianity of the source, an operator-norm smallness condition, or a small fourth cumulant. Dense readouts are not covered because their quadratic observation penalty changes pair couplings.

## The plane cannot carry useful bounded-budget records

Take \(I_a\) to be any finite subset of the entire lattice plane \(\{x_1=0\}\), with arbitrary nonnegative precisions. For (3), compact support separated from the plane and (2) give uniformly in \(i=(0,z)\)

\[
F_{a,i}
=c\,a^{3-\Delta}\sum_x|f(ax)|G(x,i)
\le C_f a^\Delta(1+|az|)^{-2\Delta}.
\tag{8}
\]

To see this directly, on the source support \(|ax-ai|\) is bounded below by \(d\) and is comparable, with constants depending on that support and \(d\), to \(1+|ai|\). Thus \((1+|x-i|)^{-2\Delta}\le C_f a^{2\Delta}(1+|ai|)^{-2\Delta}\), while \(\sum_x|f(ax)|\le C_f a^{-3}\). Consequently

\[
\sum_{i\in\{x_1=0\}}F_{a,i}^4
\le C_f a^{4\Delta}\sum_{z\in\mathbb Z^2}(1+|az|)^{-8\Delta}
\le C_f a^{4\Delta-2}.
\tag{9}
\]

The last Riemann-sum bound is uniform for \(0<a\le1\); its integrability requires only \(8\Delta>2\). Applying (6), and enlarging the last sum to the whole plane, proves

\[
\boxed{\quad
\mathcal I(U_a;Y_a)\le C_f a^{2\Delta-1}\sqrt{B_a}.
\quad}
\tag{10}
\]

Thus \(B_a=o(a^{2-4\Delta})\), in particular \(\sup_a B_a<\infty\), implies \(\mathcal I(U_a;Y_a)\to0\) whenever \(\Delta>1/2\). More generally, if \(\liminf_a\mathcal I(U_a;Y_a)\ge\varepsilon>0\), then eventually

\[
B_a\ge c_f\varepsilon^2 a^{2-4\Delta}.
\tag{11}
\]

The set \(I_a\) may occupy a fixed patch, may grow in macroscopic diameter, or may have nonuniform sparse weights. A bounded global Hilbert–Schmidt design cannot avoid (10) by moving its precision to a larger portion of the plane. The use of a signed bulk test causes no difficulty because its absolute coefficient envelope was retained throughout. The conditional model here is the actual critical free state, subject only to the stated covariance upper bound; this is not a finite-cell replacement model.

For comparison, a \(k\)-dimensional observation set with the same source decay gives the exponent \(2\Delta-k/2\). The plane threshold is therefore \(\Delta=1/2\), while the three-dimensional volume threshold is \(\Delta=3/4\). This agrees with the respective local square-integrability thresholds of a Riesz covariance kernel and explains why a volume posterior theorem can coexist with this plane obstruction.

## Natural surface strength necessarily has divergent entropy

On a fixed plane square \(D\) of positive area, the trace normalization is

\[
T_a(h)=c\,a^{2-\Delta}\sum_{i\in\{x_1=0\}}\sigma_i h(ai).
\tag{12}
\]

Its natural coordinatewise Gaussian precision is

\[
s_a=\alpha c^2a^{2-2\Delta},\qquad \alpha>0.
\tag{13}
\]

Indeed the piecewise constant trace signal \(\xi_a(z)=c a^{-\Delta}\sigma_i\) has coefficient \(c a^{1-\Delta}\sigma_i\) in each normalized cell vector \(a^{-1}\mathbf1_{Q_i}\). The Gaussian observation \(\sqrt\alpha\xi_a+W\) therefore gives exactly (13), with one independent standard noise per cell.

Since \(|I_a|\asymp |D|a^{-2}\), the diagonal alone gives

\[
B_{a,\alpha}=s_a^2\sum_{i,j\in I_a}G_{ij}^2
\ge |I_a|s_a^2
\ge c_D\alpha^2a^{2-4\Delta}\longrightarrow\infty.
\tag{14}
\]

This lower bound does not need (2), Gaussianity, or an off-diagonal continuum limit. Under (2), plane square summability \(\sum_{z\in\mathbb Z^2}\tau((0,z))^2<\infty\) gives the matching upper bound \(B_{a,\alpha}\le C_D\alpha^2a^{2-4\Delta}\). Also (2) and the plane row-sum bound give \(\kappa_{a,\alpha}\le C_D\alpha\). In the continuum, \(|z-w|^{-2\Delta}\) is an integrable kernel on \(D\times D\), but its square has radial integral proportional to \(\int_0^1 r^{1-4\Delta}dr=\infty\). The Gaussian Riesz field has a surface trace for \(\Delta<1\); existence of that trace does not imply a Hilbert–Schmidt covariance.

There is an exact finite entropy lower bound for the actual Ising output, independent of the inherited posterior theorem. Let \(\nu=\mathcal L(Y)\), let \(\gamma=N(0,I_{|I|})\), and let \(f=d\nu/d\gamma\). Its covariance is \(I+K\). Writing \(q=N(0,I+K)\), the quadratic function \(\log(dq/d\gamma)\) has the same expectation under \(\nu\) and \(q\), hence

\[
H(\nu\mid\gamma)
=H(\nu\mid q)+\frac12\operatorname{tr}[K-\log(I+K)]
\ge\frac12\sum_j[\lambda_j-\log(1+\lambda_j)]
\ge\frac{B}{4(1+\kappa)}.
\tag{15}
\]

The last inequality uses \(\lambda-\log(1+\lambda)=\int_0^\lambda t/(1+t)dt\ge\lambda^2/[2(1+\kappa)]\) for \(0\le\lambda\le\kappa\). Finite Gaussian mixtures have all the required finite entropies. Jensen under \(\nu\) also gives, for every fixed \(p>1\),

\[
\log\mathbb E_\gamma f^p
=\log\mathbb E_\nu e^{(p-1)\log f}
\ge(p-1)H(\nu\mid\gamma).
\tag{16}
\]

Combining (14)–(16) at fixed \(\alpha>0\),

\[
H(\nu_{a,\alpha}\mid\gamma_a)
\ge c_{D,\alpha}a^{2-4\Delta},\qquad
\mathbb E_{\gamma_a}f_{a,\alpha}^p
\ge \exp\{c_{D,\alpha,p}a^{2-4\Delta}\}\longrightarrow\infty.
\tag{17}
\]

Adding unused independent reference coordinates to compare grids does not alter these quantities. Thus no fixed positive Rényi exponent, and hence no inherited uniform \(W^{1,p}\) bound for the complete likelihood, is possible at natural plane strength. This is a lower-bound obstruction for the true Ising likelihood, not just failure to prove an upper bound. It does not rule out a source-specific ratio or posterior limit in another topology.

There is also a conclusion for arbitrary precision profiles without a bounded-operator assumption: \(\kappa\le\sqrt B\), so (15) implies \(H(\nu\mid\gamma)\ge B/[4(1+\sqrt B)]\to\infty\) whenever \(B\to\infty\). Combining this with (11), every profile that explains a nonvanishing variance of the fixed source has divergent white-noise-reference entropy and divergent fixed-\(p>1\) likelihood moments. This statement concerns prediction of a linear source. It does not assert independence of the whole bulk field from records with vanishing explained variance.

The choice of reference is essential. The inherited [covariance-matched reference note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/covariance-matched-observation-reference.md) already proves an exact alternative formula and an independent-spin diagnostic. For \(n\) independent signs at precision \(s\), relative to \(N(0,(1+s)I_n)\),

\[
1+\chi^2=J(s)^n,\qquad
J(s)=\frac{1+s}{\sqrt{1+2s}}
e^{-s^2/(1+2s)}\cosh\!\left(\frac{s(1+s)}{1+2s}\right),
\quad \log J(s)=s^4/6+O(s^5).
\tag{17a}
\]

At plane counts \(n\asymp a^{-2}\) and natural precision \(s\asymp a^{2-2\Delta}\), the white-reference budget \(ns^2\) diverges for \(\Delta>1/2\), while \(ns^4\to0\) for \(\Delta<3/4\). The complete record in that independent-spin diagnostic approaches its covariance-matched Gaussian in total variation. At \(\Delta=3/4\), its fourth-order budget instead remains of order one. This is an inherited calculation, independently reproduced by the coordinator, not a new critical-lattice theorem. It shows exactly why (17) must not be advertised as an obstruction to Gaussian approximation under a matched reference. The inherited note leaves a uniform finite-strength remainder and marked-source control open for the correlated model; the concurrent [matched-reference investigation](matched-reference.md) pursues that distinct question.

## The Gaussian source posterior remains meaningful without a global density

For clarity, the failure of a complete white-noise-reference likelihood does not make the desired source posterior ill-defined. Assume in addition to (2) the local uniform directional asymptotic

\[
c^2a^{-2\Delta}\tau(x_a)\longrightarrow|v|^{-2\Delta}
\quad\text{whenever }ax_a\longrightarrow v\ne0.
\tag{18}
\]

On the fixed patch let \(K_D\) be the positive bounded operator with kernel \(|z-w|^{-2\Delta}\), and set

\[
u(z)=\int f(x)|x-(0,z)|^{-2\Delta}\,dx.
\tag{19}
\]

The lattice step operators \(K_{a,D}\), with kernel \(c^2a^{-2\Delta}G_{ij}\), converge to \(K_D\) in operator norm. One direct proof cuts off \(|z-w|<\epsilon\): the near-diagonal row integral is uniformly \(O(\epsilon^{2-2\Delta}+a^{2-2\Delta})\), by (2), while the complement converges uniformly by (18). Schur's test controls the first part and the bounded-domain uniform bound controls the second. The source cross kernels \(u_a(z)=c a^{-\Delta}\operatorname{Cov}(U_a,\sigma_i)\) converge to \(u\) in \(L^2(D)\), since the source is separated from the plane. Cell boundary strips can be omitted with the same integrable domination. Neither assertion is strong Hilbert–Schmidt convergence.

Therefore the optimal linear predictor from all native Gaussian outputs has explained variance converging to

\[
q_\alpha=\alpha\langle u,(I+\alpha K_D)^{-1}u\rangle.
\tag{20}
\]

This follows by the finite normal equations and positive resolvent continuity. If \(f\ge0\) is nonzero, then \(u\ne0\), so \(q_\alpha>0\). The natural scale is thus informative and attains the budget order forced by (11), at least at the level of this necessary lower order. No full posterior claim has been used.

Under a jointly Gaussian bulk/trace hypothesis, define the generalized observation \(Y_\alpha(h)=\sqrt\alpha T(h)+W(h)\), with an independent isonormal \(W\) on \(L^2(D)\). Its covariance is \(I+\alpha K_D\). The conditional mean of \(U=\Phi(f)\) is

\[
\mathbb E[U\mid Y_\alpha]
=\sqrt\alpha\,Y_\alpha((I+\alpha K_D)^{-1}u),
\tag{21}
\]

and its explained variance is (20). This is Gaussian Hilbert-space projection and needs no density relative to white noise. An eigenbasis construction gives all of these variables directly from independent Gaussian coordinates.

Indeed no such global density exists for this Gaussian record. If \(\lambda_j\) are the eigenvalues of the compact positive \(K_D\), then \(\sum_j\lambda_j^2=\infty\). The Hellinger affinity between the first \(n\) Gaussian output modes and their standard white-noise counterparts is

\[
\prod_{j\le n}\frac{(1+\alpha\lambda_j)^{1/4}}
{(1+\alpha\lambda_j/2)^{1/2}}
\le\exp\!\left\{-\frac{\alpha^2\sum_{j\le n}\lambda_j^2}
{16(1+\alpha\|K_D\|)(1+\alpha\|K_D\|/2)}\right\}
\longrightarrow0.
\tag{22}
\]

The scalar inequality follows by integrating the derivative of \(\tfrac14\log(1+t)-\tfrac12\log(1+t/2)\). Affinity of full measures is bounded above by that of every finite-coordinate projection, so the two full Gaussian laws are mutually singular. This is a direct product calculation, not an assumption that every divergent finite-dimensional entropy sequence is singular in an unspecified limit.

## The additional saturation gap

Let a symmetric finite free box be separated by its entire lattice plane \(\mathcal B_a\). For reflected bulk sources \(U_a,U_a^-\), exact nearest-neighbor locality and reflection give

\[
M_a=\mathbb E[U_a\mid\mathcal B_a]
=\mathbb E[U_a^-\mid\mathcal B_a],\qquad
C_a:=\mathbb E[U_aU_a^-]=\mathbb E M_a^2.
\tag{23}
\]

For any noisy observation \(Y_{a,\alpha}\) generated only from that plane, conditional independence of the observation noise gives the exact identity

\[
\boxed{\quad
C_a-\mathcal I(U_a;Y_{a,\alpha})
=\mathbb E\operatorname{Var}(M_a\mid Y_{a,\alpha})\ge0.
\quad}
\tag{24}
\]

If every boundary spin is observed at a positive precision, then at fixed finite \(a\) this gap tends to zero when all precisions are multiplied by \(\alpha\to\infty\). For example, sign thresholding recovers each of finitely many boundary spins with error tending to zero; every bounded function of that finite spin vector can consequently be recovered in \(L^2\). This fixed-cutoff fact contains no uniformity as \(a\downarrow0\). For a record only on a patch, one must additionally enlarge the patch; infinite-plane information must not be inferred from a fixed patch alone.

The subsequent [auxiliary bulk-record theorem](source-filtering-anchor.md) proves, under the Gaussian branch and \(1/2<\Delta<2/3\), that at each fixed patch \(D_R\) and finite \(\alpha\) the *full nonlinear* explained variance tends to the Gaussian value \(q_{R,\alpha}\) in (20). Outside that range this remains a separate premise of the following calculation. Let \(R\uparrow\infty\) and then \(\alpha\uparrow\infty\), or take these two monotone limits in the reverse order. Gaussian projection gives

\[
\sup_{R,\alpha}q_{R,\alpha}
=\|\mathbb E[U\mid\mathcal T]\|_2^2,
\qquad \mathcal T=\sigma(T(h):h\in C_c^\infty(\mathbb R^2)).
\tag{25}
\]

For the nonnegative reflected test pair in the inherited Markov calculation and every \(1/2<\Delta<1\),

\[
r:=\mathbb E[UU^-]-\|\mathbb E[U\mid\mathcal T]\|_2^2>0.
\tag{26}
\]

One can check strictness without a Markov classification theorem: writing \(\rho=3/2-\Delta\in(1/2,1)\), the tangential Fourier covariance at frequency \(q>0\) is a positive nondegenerate mixture \(Q_q(t)=b_\Delta\int_q^\infty e^{-r|t|}(r^2-q^2)^{-\rho}dr\). Hence \(Q_q(t+u)-Q_q(t)Q_q(u)/Q_q(0)>0\) for \(t,u>0\), as the covariance of two strictly decreasing functions of the same nondegenerate random variable. Smearing with a nonnegative normal test and a nonzero tangential test preserves strict positivity. This concerns the trace sigma-field, not an unproved identification with a larger boundary germ.

Consequently the fixed-strength posterior theorem yields

\[
\inf_{R,\alpha}\lim_{a\downarrow0}
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})=r>0
\tag{27}
\]

along a Gaussian branch with the joint moment hypotheses needed for \(C_a\to\mathbb E[UU^-]\). To contradict it using lattice locality requires the genuinely additional estimate

\[
\inf_{R,\alpha}\limsup_{a\downarrow0}
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})=0.
\tag{28}
\]

The full microscopic observation limit at each fixed \(a\) does not prove (28). Nor does a fixed-\(\alpha\) posterior theorem become uniform just by taking \(\alpha\) larger after its proof. Equation (28) is a uniform sufficiency or saturation statement about the lattice boundary. The inherited conditional Markov criterion is another precise formulation of this missing information transfer.

All \(M_a\) in this comparison remain conditional means in symmetric finite free boxes chosen diagonally. For each fixed \(a,R,\alpha\), the source and record involve finitely many spins, and their nonlinear explained variance passes to the infinite-free marginal under box exhaustion: squared-loss minimization can restrict predictors to the bounded range of \(U_a\), so convergence of finite spin probabilities controls the Bayes risk. The outer boxes can therefore approximate a growing finite list of fixed-strength experiments as well as \(C_a\). No infinite-half-space conditional-independence theorem is assumed.

## A slab bypass and its exact missing estimate

Consider a fixed three-dimensional slab patch

\[
S_{\epsilon,R}=\{(t,z):|t|<\epsilon,\ |z|_\infty<R\},\qquad 0<\epsilon<d,
\]

with natural bulk precision \(s_a=\alpha c^2a^{3-2\Delta}\). For \(\Delta<3/4\), its Riesz covariance is square integrable, which permits the inherited all-strength volume theorem under its full branch assumptions. The later [bulk-Hessian theorem](bulk-hessian-control.md), with [independent review](bulk-hessian-review.md), now supplies complete matched-likelihood and unchanged-source prediction convergence throughout \(1/2<\Delta<1\), including \(\Delta=3/4\), under the full Gaussian bulk moment branch. Its cubic spatial estimates remain integrable despite the raw Hilbert–Schmidt divergence. Thus (10) does not exclude this fixed-width volume route anywhere in the target interval.

It nevertheless leaves a microscopic limit exchange. Conditional independence holds after conditioning on all microscopic spins in a separating slab. Its conditional means are generally different functions on the two sides, because reflection permutes slab configurations rather than fixing them pointwise. Hence one must not copy the plane squared-norm identity (24) verbatim. If \(M_a^\pm=\mathbb E[U_a^\pm\mid\mathcal S_a]\) for a full microscopic separating slab and \(Y_a\) is generated from its spins, the correct identity is

\[
\mathbb E\operatorname{Cov}(U_a^+,U_a^-\mid Y_a)
=\mathbb E\big[(M_a^+-\mathbb E[M_a^+\mid Y_a])
                 (M_a^--\mathbb E[M_a^-\mid Y_a])\big].
\tag{28a}
\]

The absolute value is bounded by the product of the two conditional-mean approximation errors in \(L^2\). Finite-cutoff noiseless reconstruction makes these errors vanish; finite-strength continuum posterior convergence alone supplies no uniform tail bound. Shrinking \(\epsilon\), enlarging \(R\), or increasing \(\alpha\) after taking \(a\downarrow0\) must therefore be justified separately.

A concrete native sufficient estimate uses independent exact reveals. The inherited erasure-record corollary first supplied this option in its own range. The later [slab channel comparison](slab-channel-comparison.md), with [independent review](slab-channel-review.md), now connects it to the Gaussian record throughout the bulk theorem's interval: the inherited quantitative finite channel bound makes same-strength source risks and averaged cross covariances differ by a vanishing amount under the power envelope. For a spin-independent Bernoulli mask \(S_a\) in the slab patch, with probability \(p_a=\alpha c^2a^{3-2\Delta}\) for sufficiently small \(a\), condition on both the mask and its recorded spins. For each mask and each spin pattern, the conditional law on \(\Lambda\setminus S_a\) has its original nonnegative pair couplings and signed fields induced by the pinned spins. DSS then gives, for unpinned source sites,

\[
0\le\operatorname{Cov}(\sigma_x,\sigma_y\mid S_a,\sigma_{S_a})
\le G_{\Lambda\setminus S_a}^{\mathrm f}(x,y).
\tag{28b}
\]

For nonnegative reflected bulk tests, summing yields

\[
0\le\mathbb E\operatorname{Cov}(U_a^+,U_a^-\mid S_a,\sigma_{S_a})
\le c^2a^{6-2\Delta}\sum_{x,y}f_+(ax)f_-(ay)
       \mathbb E_{S_a}G_{\Lambda\setminus S_a}^{\mathrm f}(x,y).
\tag{28c}
\]

This is a finite exact-model inequality, with the same safe free-box exhaustion order as before. A bound forcing its right side to zero, uniformly enough to take \(a\downarrow0\) first and then enlarge the patch and increase \(\alpha\), would give a screening input. The needed probability is the small lattice pin density \(p_a\), not a fixed positive deletion density. Neither the all-strength likelihood theorem nor finite-range locality proves it. The separate [Gaussian slab theorem](gaussian-locality-transfer.md), checked in [its independent review](gaussian-germ-review.md), now proves the required positive continuum residual for nonnegative sources throughout \(1/2<\Delta<1\): one positive bound holds for every slab separated from their supports, all patches and strengths, and exact observation of the full slab. Combined with the bulk and channel theorems, this settles the continuum comparison for Gaussian records and same-strength erasures. The native screening estimate remains unproved.

There is also an exact comparison requiring no channel asymptotic. Put \(v_*=\operatorname{sech}^2(6\beta_c)\). The slab channel note proves that the Gaussian residual at site precisions \(s_i\) is at most the reveal residual for independent probabilities \(v_*s_i/(1+v_*s_i)\), for two increasing sources. Thus (28c) at these slightly smaller reveal probabilities directly bounds the Gaussian residual above. This is a finite-energy and association argument in the actual posterior; it does not assume that the random signed fields are independent centered disorder.

This deleted-domain inequality is a diagnostic sufficient condition, not a recommendation to reopen the parked thermal route. Dropping the random signed pinning fields can discard the mechanism by which the actual record predicts the source. The inherited [single-hole comparison](../../critical-3d-ising-conformal-limit/work/sparse-deletion.md) makes a local site's removal comparable to incident-bond thermal response, and the [thermal stability note](../../critical-3d-ising-conformal-limit/work/thermal-stability.md) keeps the required path comparison explicit. The later [calibration](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/reassessment-2026-10-04.md) explains why the inverse-susceptibility thermal scale need not produce a nonvanishing critical response. Those results supply no vanishing right side in (28c); the crude free-deletion comparator may be much too large. A substantive slab argument should control the actual conditional covariance with its signed fields retained, or give a new independently calibrated deletion mechanism. The strong deleted-domain assertion must not be assumed merely because it would complete the route.

## What remains to prove

There is a source-specific analytic route that avoids global likelihood integrability, but its crucial input is still unknown. In the finite experiment let \(c_i=\operatorname{Cov}(U,\sigma_i)\), \(A=\operatorname{diag}(\sqrt{s_i})\), and

\[
v=(I+AGA)^{-1}Ac,\qquad \ell(Y)=v^{\mathsf T}Y.
\]

The inherited [Gaussian observation transport argument](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/gaussian-observation-transport.md) gives the output a Poincaré constant at most \(e^\kappa\), with no Hilbert–Schmidt hypothesis. Differentiation of the actual posterior mean then gives the valid source-specific bound

\[
\mathbb E|\mathbb E[U\mid Y]-\ell(Y)|^2
\le e^\kappa\mathbb E\left\|A\operatorname{Cov}(\sigma_I,U\mid Y)-v\right\|^2.
\tag{29}
\]

For the surface natural scale, \(\kappa\) is bounded on each fixed patch, and (8) makes the right-hand source gradient budget bounded. The missing step is *vanishing* of this posterior covariance error. Zero-field Gaussian moments of fixed bulk/trace smears do not currently control its random-sign-field average. The inherited [boundary regression calculation](../../critical-3d-ising-conformal-limit/work/boundary-regression-bound.md) explains why microscopic collapsed cumulants cannot simply be discarded, and [the finite-cell obstruction](../../critical-3d-ising-conformal-limit/work/boundary-regression-obstruction.md) rules out an argument using only generic Gaussian moment convergence and Gibbs locality. Neither example negates an estimate using the full homogeneous critical lattice geometry.

The later [matched-Hessian theorem](wick-hessian-control.md) and [auxiliary bulk-record theorem](source-filtering-anchor.md) now supply the fixed-strength plane posterior conclusion in the cubic-budget range \(1/2<\Delta<2/3\), without proving the gradient criterion (29). The [volume extension](bulk-hessian-control.md) supplies the slab conclusion throughout \(1/2<\Delta<1\). The remaining locality step is uniform microscopic saturation, expressed by (28) for the plane or by recovery of the two conditional means in (28a) for a slab, or another actual-model screening estimate. Replacing that step by another coordinatewise plane scheme with bounded global covariance Hilbert–Schmidt budget is ruled out by (10). The fixed-cutoff recovery argument does not supply its order of limits. No requirement concerning pure-power full convergence, non-Gaussianity, or conformal covariance is discharged by these conditional results.

## Verification

The finite information identity, covariance-entropy decomposition, power counting, operator-norm cutoff argument, and projection identities are proved explicitly above. Their general statements do not depend on finite numerical checks. One independent reviewer checked (6)–(11), (15)–(17), and the plane saturation identity and limit exchange; the constants and exponents were confirmed, with the finite-patch operator restriction retained. A [second independent review](boundary-information-review.md) checked the complete initial proof and subsequently approved the slab identities (28a)–(28c), while retaining their unproved continuum screening premise. The short inherited MMS variance argument was added after the initial review and is separately exposed above. The matched-reference diagnostic is credited to the inherited exact derivation; its correlated finite-strength remainder is not certified here. The broader inherited all-strength posterior proof is treated within its written hypotheses, not independently certified as a whole by reading it.
