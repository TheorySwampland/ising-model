# Independent review of the noisy microscopic boundary observation identity

Research date: 2026-10-07; unit Ising 3.3.3. Reviewer: the native-reflection and analytic-kernel investigator, independent of the current-mixing author. The review target is [markov-gaussian-observation.md](markov-gaussian-observation.md), 30,717 bytes / 563 lines, SHA256 **81dc0bd2d0de9897042d439872321694ed51c01cd61bf9cac62fa47a8ea7c090**, Git blob **be79080b5aa80c42cdb35a0bc9a92ea74087428b**. The complete candidate GF1–GF32 was independently reconstructed before the formal move; the frozen formal file was then checked against the candidate, including every change to the subsequence quantifiers, the hypotheses of GF28 and the final distinction between the linear contradiction interface and the nonlinear open target. No author, peer, index or status file was edited.

## 1. Verdict and hypothesis boundary

**Verdict: all stated results GF1–GF32 pass independent reconstruction within their explicit hypotheses. No mathematical repair is required.** GF24 is a formal linear sufficient criterion whose smallness is in fact excluded when the stated Riesz two-point premises hold. Its role in the Gaussian contradiction route is a conditional conversion of the nonlinear polynomial approximation target. The finite identities and their quantitative observation-time tail are established; they do not establish that nonlinear approximation, non-Gaussianity, a continuum trace, a fixed-power all-mesh limit or conformal covariance.

The decisive separation is as follows.

| Conclusion | Sufficient premises actually used | What is not supplied by that conclusion |
|---|---|---|
| GF2–GF8: posterior and exact signed gluing error | Finite spin law; independent Gaussian observation of each microscopic plane spin; finite reflection/gluing when identifying the conditional error | No continuum conditional independence or limiting random-field law |
| GF10–GF16: pin influence times the retained single-spin variance, and an exponential time tail | A signed linear residual on the original finite ferromagnetic graph; bounded incident coupling sum for a uniform tail | No domination by the square of a zero-field signed response; no asserted extension of the linear tail bound to arbitrary polynomials |
| GF18: outer-volume enclosure | A fixed mesh and fixed finite linear observable/predictor, finite symmetric free boxes, and a uniform comparison sum \(K_a\) | No asserted limit of the observation process or its finite-time energy as the box grows |
| GF20–GF23: \(a^{p-2}\) comparison sum and logarithmic horizon | The additional actual-lattice upper bound (P), \(1<p=2\Delta<2\), and fixed compact smooth tests with the bulk test away from the plane | No proof of (P) for the critical three-dimensional model; no small retained energy |
| GF26: equality of the limiting linear and polynomial defects | The one chosen subsequence, joint Gaussian bulk/trace all-moment convergence on it, and a fixed finite test family before the mesh limit | Bulk Gaussian convergence alone does not supply the trace premise; second moments alone do not identify the polynomial optimum |
| GF28: a strictly positive intermediate-time energy budget | (P) and the stated locally uniform Riesz two-point asymptotic along one specified sequence | No Gaussian law, higher moments or continuum trace sigma-field is needed; the statement is still conditional on its lattice two-point premises |
| GF29–GF32: failure of two proposed shortcuts | Explicit finite ferromagnets and an exact observation likelihood | No counterexample to the original critical-lattice conjecture |

The observation identity is a finite binary specialization of a known Bayesian construction. Its application to the full signed gluing norm, the retained pin-variance factor, the uniform observation-time cutoff, and the finite small-time response calculation are the specific objects checked here. The original Riesz projection gap and the underlying finite regression example retain their original source attribution.

## 2. The posterior is the original graph with changed fields

Let \(\mu_0\) be any zero-field finite ferromagnetic Ising law. The observed set \(B\) is finite. Under the joint planted experiment,
\[
\sigma\sim\mu_0,\qquad
Y_z(s)=s\sigma_z+W_z(s),\qquad z\in B,
\]
the Brownian motions are independent of the entire spin configuration. Conditional on a possible configuration \(\tau\), the likelihood of the observed increments through time \(s\), relative to zero drift, is
\[
\exp\!\left\{\sum_{z\in B}Y_z(s)\tau_z-\frac{s}{2}\sum_{z\in B}\tau_z^2\right\}
=
e^{-s|B|/2}\exp\!\left\{\sum_{z\in B}Y_z(s)\tau_z\right\}.
\tag{RO1}
\]
The constant factor cancels in Bayes' rule. The product likelihood depends only on the endpoint, for every finite partition. Passing through rational partitions and path continuity identifies the posterior for the full completed observation filtration. Thus GF2 is exact for the full spin configuration, not just its plane marginal.

The normalization and the original Ising interaction remain present. The posterior's fields are distributed by the planted experiment; they are not independent of the original spins. This matters when expectations of responses are taken later. No independent random-field Gibbs measure has been inserted.

Klartag–Putterman, [arXiv:2107.09496v2](https://arxiv.org/html/2107.09496v2), §4, Proposition 4.1 and (46)–(50), do give the cited Bayesian interpretation. Their proposition is stated for a Euclidean density. RO1 is the finite proof needed here and requires neither such a density nor log-concavity.

### 2.1 Innovation and the exact coefficient in the energy identity

For an arbitrary real finite-spin observable \(R\), put
\[
F_R(h)=E_hR,\qquad
m_z(h)=E_h\sigma_z,\qquad
r_z(h)=\operatorname{Cov}_h(R,\sigma_z).
\]
Differentiating the finite quotient and using \(\sigma_z^2=1\) gives
\[
\partial_zF_R=r_z,\qquad
\partial_z^2F_R=-2m_zr_z.
\tag{RO2}
\]
For example, \(\partial_zE_h(R\sigma_z)=E_hR-m_zE_h(R\sigma_z)\), which yields the second formula after differentiating \(F_Rm_z\). It is valid for signed \(R\), including \(R\) that already depends on \(\sigma_z\).

Define
\[
\overline W_z(s)=Y_z(s)-\int_0^s m_z(Y(u))\,du.
\]
The conditional-expectation tower identity and the independent future Brownian increments show that this is a continuous martingale in the observation filtration. Its quadratic covariation is \(s\delta_{zw}\). The finite-dimensional Lévy characterization therefore makes \(\overline W\) a Brownian vector in that filtration.

Itô's formula applied to \(F_R(Y(s))\) has drift
\(\sum_z m_zr_z+\frac12\sum_z(-2m_zr_z)=0\). Consequently
\[
dE[R\mid\mathcal F_s]
=
\sum_{z\in B}r_z(Y(s))\,d\overline W_z(s).
\tag{RO3}
\]
There is no additional factor of two in the Itô isometry.

For fixed finite \(B\), \(Y_z(s)/s\to\sigma_z\) almost surely. The completed terminal observation sigma-field is the one generated by \(\sigma_B\) and the Brownian paths: one inclusion is immediate from \(Y=s\sigma_B+W\), and the other follows by recovering \(\sigma_B\), then \(W\), from the observations. Since \(W\) is independent of the full spin configuration,
\[
E[R\mid\mathcal F_\infty]=E[R\mid\sigma_B].
\]
The conditional-expectation martingale is bounded and converges in \(L^2\). Taking the time limit in its isometry proves
\[
\|E[R\mid\sigma_B]\|_2^2
=
(E R)^2+\int_0^\infty
\mathbf E\sum_{z\in B}\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds.
\tag{RO4}
\]
The same argument started at time \(T\) gives GF6. No interchange with an infinite-volume experiment is involved.

### 2.2 Arbitrary boundary polynomials and the mean term

In the symmetric finite box, the already verified gluing factors satisfy
\[
d\mu_B=\frac{V^2}{\|V\|_0^2}\,d\mu_B^0,\qquad
E[X\mid\sigma_B]=\frac{U_X}{V}.
\]
Apply RO4 to \(R=X-P(\sigma_B)\). Since \(P\) is plane measurable,
\[
\frac{\|U_X-PV\|_0^2}{\|V\|_0^2}
=
(E[X-P])^2+
\int_0^\infty
\mathbf E\sum_z\operatorname{Cov}_{Y(s)}(X-P,\sigma_z)^2\,ds.
\tag{RO5}
\]
This proves GF7 with the entire vacuum factor \(V\) retained. The positive surface expansion has not been truncated, and signed cancellations in \(PV\) have not been suppressed.

The squared mean in RO5 is necessary for arbitrary \(P\). At zero field, odd \(X\) and odd \(P\) have zero mean. For a polynomial space closed under spin reversal, an even component of \(P\) is orthogonal to the odd conditional mean and can be removed from an optimum. These facts justify its disappearance only in the stated odd setting.

For a linear residual \(R=\sum_i a_i\sigma_i\),
\[
\operatorname{Cov}_h(R,\sigma_z)
=
\sum_i a_i\operatorname{Cov}_h(\sigma_i,\sigma_z).
\]
The signed sum is taken before squaring. For a nonlinear \(P\), RO5 remains valid, but its integrand is not a two-point-only expression. The later linear comparison sum and its logarithmic time cutoff are not thereby extended to arbitrary polynomial residuals.

## 3. The DSS comparison retains the variance of the observed spin

The imported fact is the single-pin consequence of Ding–Song–Sun, [Theorem 1.1](https://arxiv.org/html/2107.09243v3): for any finite background field on the original ferromagnetic graph, the change in the mean of \(\sigma_i\) between the two signs of a pin at \(z\) lies between zero and \(2G_\Gamma^0(i,z)\). The hypotheses allow this pin and arbitrary signed finite background fields. For \(i=z\), the change equals two.

For the binary variable \(\sigma_z\), with \(p_z=P_h(\sigma_z=1)\), direct conditioning gives
\[
\operatorname{Cov}_h(R,\sigma_z)
=
2p_z(1-p_z)
\big(E_h[R\mid\sigma_z=1]-E_h[R\mid\sigma_z=-1]\big).
\]
Since \(v_z=1-m_z^2=4p_z(1-p_z)\), linearity and the pin bound give exactly
\[
|\operatorname{Cov}_h(R,\sigma_z)|
\le
v_z(h)\sum_i|a_i|G_\Gamma^0(i,z)
=
v_z(h)A_z(R).
\tag{RO6}
\]
This verifies the coefficient in GF11. There is no division by a small variance, no signed quadratic-form comparison, and no alteration of the graph used to define \(G_\Gamma^0\).

## 4. The exponential tail is uniform in the number of observed sites

Let \(J_*=\max_{z\in B}\sum_{i:\,iz\in E}K_{iz}\). With all other spins integrated out,
\[
m_z(h)=\tanh\big(h_z+b_z(h_{B\setminus z})\big),\qquad |b_z|\le J_*.
\tag{RO7}
\]
To verify the last inequality, compare the two positive partition sums obtained by setting \(\sigma_z=\pm1\) while fixing every other spin in a summand. Their termwise ratio lies between \(e^{-2J_*}\) and \(e^{2J_*}\). The same bounds hold after summing, independently of all other fields.

For \(s\ge4J_*\), the event \(|Y_z(s)|\ge s/2\) implies
\(|Y_z(s)+b_z|\ge s/4\), so
\[
v_z(Y(s))^2\le16e^{-s}.
\]
Conditionally on either value of \(\sigma_z\), \(Y_z(s)\) is Gaussian with mean \(\pm s\) and variance \(s\). Thus
\[
\mathbf P(|Y_z(s)|<s/2)\le2e^{-s/8}.
\]
This argument does not assume independence of \(b_z\) and \(Y_z\). It gives
\[
\mathbf E\,v_z(Y(s))^2
\le C_{J_*}e^{-s/8},\qquad s\ge0,
\tag{RO8}
\]
with the author's valid choice \(C_{J_*}=18e^{J_*/2}\). For \(s<4J_*\), the right side is at least 18 while the left side is at most one; for larger \(s\), the two bounds just obtained suffice.

Combining RO6–RO8 and summing gives, with \(K_\Gamma(R)=\sum_{z\in B}A_z(R)^2\),
\[
\begin{aligned}
\int_T^\infty\mathbf E\sum_z\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds
&\le8C_{J_*}e^{-T/8}K_\Gamma(R),\\
\int_0^{s_0}\mathbf E\sum_z\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds
&\le s_0K_\Gamma(R).
\end{aligned}
\tag{RO9}
\]
For nearest-neighbor boxes \(J_*\le6\beta\), so the tail constant is independent of the exterior box and the cardinality of its plane. The dependence on the observable remains in \(K_\Gamma(R)\). There is no asserted monotonicity of the signed response in time.

## 5. The outer-volume order and the logarithmic cutoff

Fix the mesh \(a\) and a compactly supported bulk linear test \(X_a\), its reflection, and a compactly supported plane linear predictor \(L_a\). Their coefficients and finite spin supports are fixed before the symmetric outer box \(\Lambda_N\) grows. Write \(R_a=X_a-L_a\). Reflection and conditional independence in that finite box yield
\[
D_{a,L,N}
=
E_N|E_N[X_a\mid\sigma_{B_N}]-L_a|^2
=
E_N[X_aX_a^-]-2E_N[X_aL_a]+E_N[L_a^2].
\tag{RO10}
\]
All terms on the right are local zero-field moments once \(a\) is fixed. Their free-volume limit gives \(D_{a,L}^\infty\).

If \(K_{\Lambda_N}(R_a)\le K_a\), define \(I_N(T)\) as the response integral through \(T\). Since \(R_a\) is odd, RO4 and RO9 give
\[
I_N(T)\le D_{a,L,N}\le I_N(T)+8C_\beta e^{-T/8}K_a.
\]
Taking the appropriate one-sided limits gives exactly
\[
\limsup_N I_N(T)\le D_{a,L}^\infty
\le\liminf_N I_N(T)+8C_\beta e^{-T/8}K_a.
\tag{RO11}
\]
The apparently reversed limsup/liminf positions are correct. Nothing here requires that \(I_N(T)\) itself converge, or that a posterior on the entire infinite plane be constructed.

### 5.1 The two dimensions where \(1<p<2\) enter

Under (P),
\[
G(x)\le C(1+|x|)^{-p},\qquad p=2\Delta\in(1,2),
\]
the bulk coefficients are \(ca^{3-\Delta}f(ai)\) and the plane coefficients are \(ca^{2-\Delta}h(ai)\). The bulk support lies a positive physical distance from the plane. For a plane site \(z\),
\[
A_z(R_a)\le C_{f,h}a^\Delta(1+|az|)^{-p}.
\tag{RO12}
\]
For \(az\) in a fixed compact region, the bulk contribution follows from separation from the plane and \(O(a^{-3})\) source sites. For the plane contribution, use
\[
\sum_{|y-z|\le C/a}(1+|y-z|)^{-p}\le C'a^{p-2}.
\]
This includes the coincident site; its separate coefficient \(a^{2-\Delta}\) is at most \(a^\Delta\) for \(a\le1\) and \(p<2\). Far from the supports, the distance factor gives the displayed decay in \(|az|\).

Squaring RO12 and summing over the two-dimensional plane,
\[
K_{\Lambda_N}(R_a)
\le
C a^p\sum_{z\in\mathbb Z^2}(1+|az|)^{-2p}
\le C'a^{p-2}.
\tag{RO13}
\]
The condition \(p<2\) controls the plane convolution near a source; \(p>1\) makes the squared far-field comparison summable. A bare \(G(x)\le C/(1+|x|)\) estimate would not prove the latter infinite-plane sum.

For
\[
T_a=8(2-p+\varepsilon)\log(1/a)
\]
one has \(e^{-T_a/8}a^{p-2}=a^\varepsilon\). RO11 therefore proves GF23 with either outer-volume one-sided limit. The order remains: fix \(a\), hence fix \(T_a\), and take \(N\to\infty\) first. There is no exchange of the two limits.

## 6. Fixed coefficients, fixed polynomial degree and the Gaussian subsequence

At each fixed \(M\), the deterministic predictor is
\[
L_{a,M}=\sum_{j\le M}\ell_{M,j}T_a(h_j),
\]
with coefficients independent of \(a,N\). The constant in RO13 may depend on \(M\); this is harmless because the mesh limit precedes \(M\to\infty\). If GF24 holds, GF23 makes the fixed-predictor defects tend to zero in precisely that order. The best polynomial defect is no larger. This proves the stated sufficient implication without an increasing-dimension inverse Gram estimate.

For the proposed Gaussian contradiction, the formal manuscript now expressly restricts every mesh limit in GF24 and its implication to the same chosen bulk/trace subsequence. This restriction is necessary and is correctly present in the frozen file.

Suppose that, on that sequence, all moments of each fixed joint list of bulk and plane tests converge to their joint Gaussian limits. The finite covariance matrix \(C_M^G\) is positive definite because the plane Riesz norm is strictly positive on a nonzero test and the test family is linearly independent. Hence
\[
\ell_M=(C_M^G)^{-1}b_M^G
\]
is well defined and fixed before the mesh changes.

For the fixed linear predictor, RO10 already shows using second moments that its limiting defect is
\[
E[XX^-]-(b_M^G)^{\mathsf T}(C_M^G)^{-1}b_M^G.
\tag{RO14}
\]
For the polynomial optimum, use all monomials of the given finite family up to the stated finite degree. Their Gram matrix in a nondegenerate Gaussian vector is strictly positive definite: a nonzero polynomial cannot vanish almost surely under its positive density. All-moment convergence makes the finite-mesh Gram matrix positive definite for sufficiently small mesh and makes its inverse and regression coefficients converge. Relations among monomials at a particular finite spin discretization cannot persist along arbitrarily small meshes with this positive definite Gram limit.

In a joint Gaussian vector, the conditional mean of \(X\) given that finite plane vector is linear. The polynomial space contains all of these linear functions. Its limiting optimal projection therefore agrees with the linear one, proving GF26. This argument uses all moments only at each fixed \(M\); it gives no bound uniform in degree and no interchange of \(M\) and the mesh limit.

Consequently GF24 with GF25 and the polynomial approximation target have the same limiting value in this expressly hypothetical Gaussian/trace regime. Before that additional regime, only the sufficient direction is claimed. A Gaussian bulk law without a same-sequence identification of the trace does not justify this passage.

## 7. The strict Riesz gap and the stronger two-point-only budget

The strict projection gap used in GF27 is imported from the original [Markov route at f245ef4](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md), rather than proved for the first time by the observation construction. The following reconstruction checks its exact role.

Put \(\alpha=(3-p)/2\in(1/2,1)\). After Fourier transformation parallel to the plane, the Riesz covariance at nonzero transverse frequency \(q=|\xi|\) has the form
\[
Q_q(t)=c_\alpha\int_q^\infty
(r^2-q^2)^{-\alpha}e^{-r|t|}\,dr,\qquad c_\alpha>0.
\tag{RO15}
\]
The integral at \(t=0\) is finite for \(q>0\), both near \(q\) and at infinity. Thus \(Q_q(t)/Q_q(0)\) is the Laplace transform of a probability distribution with nondegenerate support in \((q,\infty)\). For \(t,u>0\),
\[
Q_q(t+u)-\frac{Q_q(t)Q_q(u)}{Q_q(0)}
=
Q_q(0)\operatorname{Cov}_{\nu_q}(e^{-rt},e^{-ru})>0.
\tag{RO16}
\]
Indeed, the covariance equals half the expectation of the product of the two differences evaluated at independent rates. Both exponentials are strictly decreasing and the rate law is nondegenerate.

For the author's fixed nonzero product \(f(t,z)=\rho(t)h(z)\), with \(\rho,h\ge0\) and \(\rho\) supported a positive distance into the half-space, multiply RO16 by
\(\rho(t)\rho(u)|\widehat h(\xi)|^2\) and integrate. This gives a strictly positive number \(d_f\). The near-zero transverse-frequency singularity is integrable in two dimensions; the value \(q=0\) itself has zero Lebesgue measure. In a Gaussian field, the Hilbert-space projection onto all plane tests is the true conditional expectation, giving exactly GF27.

### 7.1 What is sufficient for GF28 without a field law

The new formal §7.2 is valid under only (P) and the locally uniform asymptotic on one specified sequence
\[
c^2a^{-p}G(x_a)\longrightarrow |u|^{-p}
\quad\text{whenever }ax_a\to u\ne0.
\tag{RO17}
\]
For completeness, the required moment passage involves only second moments. Away from coincident points, the finite Riemann sums converge by RO17. The near-diagonal bulk contribution is bounded by \(C r^{3-p}+C a^{3-p}\) when the excluded physical separation is \(r\), and the plane contribution by \(C r^{2-p}+C a^{2-p}\). Both vanish in the prescribed limits. The mixed bulk-plane and reflected bulk pairs are separated by the support condition. Thus all of the covariance entries in RO10 and the plane Gram matrix converge on that same sequence.

The symbols \(C_M^G,b_M^G\) in GF25 may in this argument be read simply as deterministic covariances of the Riesz kernel. Formula RO14 then holds for the fixed linear predictor and is at least \(d_f\), because projection onto a finite span cannot exceed projection onto the closed space of all plane linear tests. This is a statement in the Riesz covariance Hilbert space; no Gaussian realization or trace sigma-field is needed.

At fixed \(M\), use RO9 with
\[
s_a=\lambda_M a^{2-p}
\]
and RO13. The energy before \(s_a\) is at most \(C_M\lambda_M\), while the energy after \(T_a\) is at most \(C'_Ma^\varepsilon\). Hence
\[
\int_{s_a}^{T_a}\mathbf E_N
\sum_z\operatorname{Cov}_{Y(s)}(R_{a,M},\sigma_z)^2\,ds
\ge
D_{a,L_{a,M},N}-C_M\lambda_M-C'_Ma^\varepsilon.
\tag{RO18}
\]
First take the outer-volume lower limit at fixed \(a\), then the lower limit on the specified mesh sequence. Choosing \(C_M\lambda_M\le d_f/2\) proves GF28.

This separation of hypotheses is substantive. Under only RO17, \(d_f\) is a gap for **linear** projection; it is not identified with the gap after the true nonlinear conditional expectation of an unspecified non-Gaussian field. GF28 forces a positive response budget for each fixed Riesz linear predictor even without Gaussianity. It therefore does not prove failure of nonlinear polynomial approximation.

The lower bound does not disappear as \(M\to\infty\). More precisely, GF23 and RO14 give, for each fixed \(M\),
\[
\lim_{a\downarrow0}\liminf_{N\to\infty} I_{a,M,N}(T_a)
=
\lim_{a\downarrow0}D_{a,L_{a,M}}^\infty
\ge d_f,
\tag{RO18a}
\]
where the mesh limits follow RO17. The same equality holds with the outer-volume upper limit. Projection onto any fixed finite linear span, with any choice of its fixed coefficients, cannot improve on the full Riesz linear projection. The lower bound \(d_f\) is independent of \(M\), so the limiting value appearing in GF24 cannot be zero in this regime.

Accordingly, GF24 is not an independently plausible linear smallness input to prove under these Riesz premises. In the Gaussian contradiction route, an independently proved **polynomial** approximation target SG4b would, by the Gaussian all-moment passage GF26, force GF24 and contradict RO18a. The actual open approximation problem is the full signed identity GF7 optimized over the stated plane polynomial spaces, including nonlinear predictors. In a non-Gaussian regime such predictors are not constrained to equal the Riesz linear projection.

The time \(s_a\) and the time horizon \(T_a\) may depend on the fixed mesh, and \(\lambda_M\) may depend on \(M\). No simultaneous volume/mesh limit, probability-of-an-event statement or infinite-plane posterior is inferred.

## 8. Exact check of the signed-response counterexample

For the five-spin finite ferromagnet in GF29, let
\[
L=b_1+b_2+b_3,\qquad P=b_1b_2b_3,\qquad
\tanh J=\frac12.
\]
The two bulk spins \(s_+,s_-\) interact with all three boundary spins and are conditionally independent given them. The imported finite calculation gives
\[
E[s_+\mid b]=\frac5{14}L-\frac17P.
\]
Direct summation of its plane weights gives
\[
E L^2=\frac{117}{19},\qquad
E LP=\frac{30}{19}.
\]
These values reproduce the optimal linear coefficient
\[
\lambda=\frac{E[s_+L]}{E L^2}=\frac{25}{78}.
\]
For \(R=s_+-\lambda L\), symmetry and this regression give \(E[Rb_j]=0\) for every \(j\). Also,
\[
q:=E[RP]
=
\left(\frac5{14}-\frac{25}{78}\right)\frac{30}{19}-\frac17
=
-\frac{21}{247},
\tag{RO19}
\]
and
\[
\|E[R\mid b]\|_2^2
=
-\frac17E[RP]=\frac3{247}.
\]
Thus the zero initial signed responses vanish although the total eventual response energy is positive.

To check the local-in-time coefficient, write
\[
F_R(h)=\frac{E[R e^{h_1b_1+h_2b_2+h_3b_3}]}
{E[e^{h_1b_1+h_2b_2+h_3b_3}]}.
\]
Global spin reversal removes even numerator degrees, and the linear degree vanishes. A repeated index in the cubic numerator reduces to one of the already vanishing \(E[Rb_j]\); only the three distinct indices remain. The denominator is \(1+O(|h|^2)\), so
\[
F_R(h)=q h_1h_2h_3+O(|h|^5),\qquad
\operatorname{Cov}_h(R,b_j)=q\!\!\prod_{k\ne j}h_k+O(|h|^4).
\tag{RO20}
\]
The differentiated remainder can be taken uniformly for real \(h\): derivatives of finite-spin expectations are bounded cumulant polynomials of bounded variables; alternatively, the local Taylor bound combined with bounded covariance suffices outside a fixed neighborhood.

Under the planted observation law \(h=s b+\sqrt{s}\,\xi\), the Gaussian coordinates are independent conditionally on \(b\). For distinct \(i,j\),
\[
\mathbf E[h_i^2h_j^2]=(s+s^2)^2.
\]
The cross term with the remainder in RO20 is \(O(\mathbf E|h|^6)=O(s^3)\), and its square is \(O(s^4)\). Therefore
\[
\mathbf E\sum_{j=1}^3\operatorname{Cov}_{Y(s)}(R,b_j)^2
=
3q^2s^2+O(s^3)
=
\frac{1323}{61009}s^2+O(s^3).
\tag{RO21}
\]
This independently confirms the exact rational constant in GF31 and the failure of the displayed proposed bound by a finite function of time times the zero-field signed-response square. It is a finite ferromagnetic counterexample to that bound, not a claim about the critical cubic-lattice scaling limit. The original source also supplies its nearest-neighbor cell variant; the frozen manuscript does not use that variant to infer any macroscopic asymptotic.

## 9. Coarse Gaussian probes change couplings

For a deterministic matrix \(A\), observing
\[
\widetilde Y(s)=sA\sigma_B+\widetilde W(s)
\]
produces the likelihood
\[
\exp\!\left\{
\widetilde Y(s)^{\mathsf T}A\sigma_B
-\frac{s}{2}\sigma_B^{\mathsf T}Q\sigma_B
\right\},\qquad Q=A^{\mathsf T}A.
\tag{RO22}
\]
For each unordered distinct pair \(z,w\), the quadratic form has coefficient \(2Q_{zw}\), so the change in the pair coupling is exactly \(-sQ_{zw}\). A single positive-weight observation supported at two non-neighboring sites therefore creates a negative coupling between them for every \(s>0\).

On the full spin cube, the degree-two Walsh functions \(\sigma_z\sigma_w\), \(z<w\), are linearly independent. Accordingly the quadratic term is constant exactly when \(Q\) is diagonal. A general coarse observation does not satisfy this condition.

The manuscript correctly excludes use of the original field-only DSS comparison after this graph change. It does not claim that every nondiagonal \(Q\) necessarily makes every modified graph nonferromagnetic, or that no other method could estimate its posterior. The explicit positive-weight example is enough to refute the proposed unrestricted replacement by finitely many coarse channels.

## 10. Source audit, completed checks and remaining task

The initial repository checkpoint is [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c). The review does not promote a peer review label to a theorem and does not automatically import changes from later snapshots.

| Source object | Exact content identifier | Independent read/reconstruction scope |
|---|---|---|
| Original unit, [markov-non-gaussian-route.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md) | Git blob 695c16a17507d62f26aa7a051770ab11c870bdd8 | Full note read; finite reflection projection, same-sequence trace hypotheses, two-point near-diagonal passage and the strict Riesz projection gap independently checked |
| Original unit, [boundary-regression-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit/work/boundary-regression-obstruction.md) | Git blob 9162ad31f6d595ffc49f70bb62cc9fc6494bfa26 | Full note read; the finite conditional polynomial and linear regression recomputed; the new observation-time coefficient checked in RO19–RO21 |
| Peer 3.3.5, [boundary-response.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/boundary-response.md) | Git blob 622088025b787697c1551857dc269369bb8f55ed | Earlier complete read; finite pinning and conditional-law scope checked against the primary DSS statement |
| Own [markov-boundary-gluing.md](markov-boundary-gluing.md) | Frozen SHA256 7f620fdd97dcba64120c16152bdc78590a7f5b5bf7014c960efcc52e29a2a772 | SG1–SG4b reread; covered by the separate independent [gluing review](review-markov-boundary-gluing.md); RO5 and RO10 reconstructed here |
| Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) | Theorem 1.1 and Corollary 1.3 | Primary statements and pinning hypotheses reread; only the proven finite pin bound is imported |
| Klartag–Putterman, [arXiv:2107.09496v2](https://arxiv.org/html/2107.09496v2) | §4, Proposition 4.1 and (46)–(50) | Primary Bayesian formulation and density hypothesis read; finite binary posterior, innovation and terminal isometry independently proved in this review |
| Original boundary-regression-bound.md | Author records Git blob 8869d7cf49d1b57d023c80f8ea7dc925467c58b4 | Fetched for context; its full proposed mixed-field route is not independently accepted by this review and is not needed for any verdict above |

The complete mathematical audit checks the Bayes normalization, full-history filtration, Itô coefficients, the arbitrary-\(P\) mean term, original-graph pin comparison, variance factor, time-tail constants, outer-volume order, all powers in the cutoff, fixed-\(M\) Gram passage, the two different hypothesis sets for GF26 and GF28, the rational counterexample coefficient and the sign of the coarse-observation coupling. The target's hash and every formal change from the independently read candidate were verified.

There are **no required corrections** to the frozen target. The final scope wording correctly places the unresolved input at the signed boundary approximation in GF7 / SG4b for the full polynomial predictor spaces. It is not obtained by taking absolute values of the responses, and the Riesz linear criterion GF24 is obstructed by RO18a outside its use as a conditional Gaussian contradiction interface. The finite identities retain the nonlinear quantity and exclude two particular substitutes; they do not verify its vanishing. In particular, neither (P), a same-sequence Riesz asymptotic, joint Gaussian trace moments, nor the desired all-mesh critical scaling limit is silently supplied by the finite observation argument.
