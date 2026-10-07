# Joint source geometry review

Review date: 2026-10-08. Independent manuscript audit of [joint-endpoint-geometry.md](../work/joint-endpoint-geometry.md) and [joint-source-geometry.md](joint-source-geometry.md), for the prescribed critical three-dimensional nearest-neighbor Ising free state and the four unchanged nonnegative smooth profiles.

**Verdict: passed.** The positive cube-average argument, nonradial convolution comparison, uniform conditional atom estimate, susceptibility optimization, and stated order of limits are valid. No mathematical correction is required. A second independent narrow audit checked the conditional chain rule, relative-coordinate counting, exponent arithmetic, and interpretation of the endpoint input.

## Positive cube average

For a fixed integer \(k\), the monomials of total degree below \(k\) are linearly independent in \(L^2([-1,1]^3)\). Their continuous Gram matrix is therefore positive definite. The normalized grid Gram matrices \(A_n\) converge entrywise to it, so their least eigenvalues stay bounded away from zero for \(n\ge n_k\). The monomial vector is uniformly bounded on the cube. Thus

\[
a_{n,y}=|Q_n|^{-1}e_0^{\mathsf T}A_n^{-1}v(y/n)
\]

has \(|a_{n,y}|\le C_k/|Q_n|\) and reproduces evaluation at zero for every polynomial of degree below \(k\). This is an exact discrete identity, not a continuum approximation to that identity.

Taylor expansion of \(f(t-y/R)\) about \(t\) gives a polynomial in \(y/n\) with a uniform remainder at most \(C_{f,k}(n/R)^k\). The derivative constant is uniform in \(t\) because \(f\) is fixed and smooth with compact support. Summing with the reproducing weights gives

\[
f(t)=\sum_{y\in Q_n}a_{n,y}f(t-y/R)
+O_{f,k}((n/R)^k).
\]

Nonnegativity of every sampled profile value permits replacement of the signed coefficient by its absolute upper bound. Therefore the claimed positive average lower estimate follows. When \(n<n_k\), retaining the central sample supplies the uniform lower bound \(f(t)/|Q_{n_k}|\); the radius-zero case is exact. This handles the possible singularity of small-grid Gram matrices without invoking an inverse there.

For \(r=\lfloor R^{1-\eta}\rfloor\), the error is at most \(C_{f,k}R^{-k\eta}\), uniformly over \(n\le r\). The fixed choice \(k\eta>2\) makes this \(o(R^{-2})\). On the set \(f(t)\ge R^{-2}\), it can therefore be absorbed into the main term with one lower threshold on \(R\), independent of \(t\) and \(n\). No estimate of a derivative by a power of \(f(t)\) is needed, including at smooth zeros.

## Nonradial covariance comparison

The MMS lower bound \(G(0,y)\ge q(3\|y\|_\infty)\), with \(q(n)=G(0,ne_1)\) decreasing, gives a positive cube-radial minorant. Its finite layer decomposition is exact:

\[
\sum_{y\in Q_r}q(3\|y\|_\infty)f(t-y/R)
=q(3r)\sum_{y\in Q_r}f(t-y/R)
+\sum_{n=0}^{r-1}[q(3n)-q(3n+3)]\sum_{y\in Q_n}f(t-y/R).
\]

Every coefficient is nonnegative, so the uniform positive cube-average bound applies term by term. The proof uses radiality only for this deterministic minorant of the covariance, not for the profile.

The comparison of its total mass with \(\chi_r\) also checks. Put

\[
F_N=\sum_{j=0}^N(j+1)^2q(j),\qquad
K_r=\sum_{y\in Q_r}q(3\|y\|_\infty).
\]

MMS and the three-dimensional shell counts imply \(\chi_N\asymp F_N\). More explicitly, the upper bound uses \(\ell^\infty\) shells, while \(\ell^1\) shells of radius at most \(N\) lie inside \(Q_N\) and give the lower bound. Grouping \(j=3n,3n+1,3n+2\), monotonicity gives

\[
F_r\le C\sum_{n\le\lfloor r/3\rfloor}(n+1)^2q(3n)
\le CK_r.
\]

The last comparison includes the central site and uses \(|Q_n\setminus Q_{n-1}|\asymp(n+1)^2\). Consequently \(K_r\ge c\chi_r\), with a scale-independent constant.

For \(1\le r\le R\), monotonicity also gives

\[
F_R\le F_r+CR^3q(r),\qquad
F_r\ge cr^3q(r).
\]

Together with \(F_N\asymp\chi_N\), this proves

\[
\chi_r\ge c(r/R)^3\chi_R.
\]

It requires no regular scale sequence or susceptibility exponent. Floors are harmless after increasing the lower threshold on \(R\).

On the remaining set \(0<f(z/R)<R^{-2}\), the point \(z/R\) lies in the fixed compact support. Summing the classical critical lower bound \(cR^{-2}\) over a fixed positive subregion of the same profile gives \(F_R(z)\ge cb_RR\). The desired right side is at most \(Cb_RR^{-\varepsilon}\), because \(\chi_R\le CR^2\) and \(f(z/R)<R^{-2}\). Thus this case is covered uniformly; zero values of the profile give zero right side. Choosing \(\eta=\varepsilon/3\) for \(0<\varepsilon<3\), with fixed \(k>2/\eta\), proves the claimed comparison. Larger losses follow from a smaller positive loss. All constants are independent of \(b_R\).

## Conditional atom

The [source-transport theorem](shifted-source-transport.md) and its [independent audit](shifted-source-transport-review.md) were read. Its coefficient is the full two-point function, and its direction is used correctly:

\[
Q(x_1,\ldots,y,\ldots,x_4)
\ge G(y,x_i)Q(x_1,\ldots,x_i,\ldots,x_4).
\]

Summing against the original \(i\)-th profile bounds the fully conditioned denominator below by \(F_{i,R}(x_i)Q(\mathbf x)\). Therefore the conditional probability is at most \(w_{i,R}(x_i)/F_{i,R}(x_i)\), and the convolution estimate gives \(C_\varepsilon R^\varepsilon/\chi_R\). At positive source weight, \(F_{i,R}(x_i)>0\) already follows from the diagonal term of the convolution. If \(Q(\mathbf x)=0\), the probability is zero, so no division by that quantity is necessary. Zero source weight is handled separately as in the manuscripts.

The estimate is uniform over every full conditioning with positive denominator. A partial conditioning averages these full conditional laws by the tower property; it retains the same constant. This is a property of the actual conditioned endpoint measure, not an independence assertion.

The [endpoint diffusion theorem](../work/endpoint-diffusion.md) applies to the same fixed profiles, the same arbitrary normalization \(b_R\), and every source label. Its \(R^{-3+\varepsilon}\) atom bound is used once for the anchor. The conditional chain rule then supplies one factor \(\chi_R^{-1}\) for each of the \(m\) remaining selected endpoints, with an arbitrarily small total power loss. Thus

\[
\|\Pi_R^{(m+1)}\|_\infty
\le C_\varepsilon R^{-3+\varepsilon}\chi_R^{-m}.
\]

A specified relative tuple has at most \(CR^3\) possible anchor sites, because the anchor remains in its original profile support. Summing the joint marginal over that fiber gives \(C_\varepsilon R^\varepsilon\chi_R^{-m}\). The full-relative alternative obtained by three consecutive source transports is also valid: every moved coordinate is summed against its original profile, and the retained anchor coefficient remains the original first-source weight.

## Complementary estimate and optimization

The [susceptibility input audit](susceptibility-growth-audit.md) was read with its all-scale state and theorem scope. The manuscripts use its Duminil-Copin–Panis bound

\[
q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}},
\qquad H_N\le C\sqrt{\chi_N},
\]

together with the MMS comparisons and \(\chi_R\le CR^2\). Choosing \(n\asymp R\) beyond the relevant \(\ell^1\) distances is legitimate for the fixed bounded source supports. Fixed-ratio comparison \(\chi_{CR}\le C'\chi_R\) follows from the same monotone-shell calculation checked above. Since \(\chi_R\le CR\sqrt{\chi_R}\), the resulting separated-pair estimate is indeed

\[
\frac{c}{R\sqrt{\chi_R}}
\le G(x_i,x_j)\le\frac{C\chi_R}{R^3}.
\]

The imported lower theorem applies at every sufficiently large critical scale. Neither a susceptibility exponent nor the separately audited strict growth refinement is needed here.

Switching contributes two upper correlation factors, while the source-star lower bound contributes three lower factors to the denominator. Four profile masses contribute \(b_R^4R^{12}\). Hence

\[
Q(\mathbf x)\le C\chi_R^2R^{-6},\qquad
D_R\ge cb_R^4R^9\chi_R^{-3/2},\qquad
\|\Pi_R\|_\infty\le C\chi_R^{7/2}R^{-15}.
\]

Marginalizing the \(3-m\) unused endpoints costs at most \(CR^{3(3-m)}\). Summing the anchor on a relative fiber costs another \(CR^3\). The complementary bounds are therefore exactly

\[
\|\Pi_R^{(m+1)}\|_\infty
\le C\chi_R^{7/2}R^{-3(m+2)},\qquad
\|\rho_R^{(m)}\|_\infty
\le C\chi_R^{7/2}R^{-3(m+1)}.
\]

Put \(t_m=2m/(2m+7)\) on the complementary bound and \(1-t_m=7/(2m+7)\) on the conditional-transport bound. The susceptibility exponent is \((7/2)t_m-m(1-t_m)=0\). The relative power is \(3(m+1)t_m\), while the joint marginal gains three additional powers. The arithmetic is:

| \(m\) | Relative atom exponent | Joint atom exponent | Relative radius exponent |
| --- | --- | --- | --- |
| \(1\) | \(4/3\) | \(13/3\) | \(4/9\) |
| \(2\) | \(36/11\) | \(69/11\) | \(6/11\) |
| \(3\) | \(72/13\) | \(111/13\) | \(8/13\) |

The arbitrary input power loss can be rescaled before this geometric-mean step to give any prescribed final \(\varepsilon>0\). Counting the relative box and taking the final loss to be \(\delta\) gives exactly \(R^{-(3m-1)\delta}\), including \(R^{-8\delta}\) in the full-relative companion statement. The entropy and independent-draw collision consequences follow from the largest-atom bounds. They do not assume independence among the endpoints within one draw.

## Finite passage and interpretation

The finite current mixture weights each marked tuple by \(\prod_iw_iG_{12}G_{34}\). Its joining probability is \(Q/(2G_{12}G_{34})\); after conditioning, the factor \(2\) cancels with the total joining probability, leaving exactly \(\prod_iw_iQ/D_R\). At every sufficiently large fixed \(R\), only finitely many tuples occur. The source-star lower bound makes the limiting denominator positive. Passing the finite spin moments and their normalized ratios through free outer boxes is therefore justified before any large-scale limit.

Translation invariance, the convolution estimate, MMS, and the critical susceptibility comparisons are applied only in that limiting critical state. No existence or convergence theorem for an infinite nonlocal current joining event is used. Conditional events with positive limiting mass have well-defined finite-dimensional conditional ratios.

The translation-fiber disintegration is exact because \(Q\) is constant under a common lattice translation. When its profile overlap integral is positive, the stated fiber limit follows from Riemann sums with the relative shifts converging. This conditional limit leaves the relative law's \(Q\)-factor intact. The manuscripts correctly refrain from claiming a full-dimensional continuum density, macroscopic nonconcentration, independence, a positive normalized fourth deficit, or a non-Gaussian field limit.

No numerical experiment was needed. This audit changed only the present review file and made no commit.

## Occupation addendum

The subsequently saved [source-containing occupation section](../work/joint-endpoint-geometry.md#source-containing-occupation), equations (20)–(22), was independently checked against the actual text. **Verdict: passed; no correction required.** The finite strong localized seed, the [critical component-set construction](../work/collision-component-escape.md), and the earlier [radial occupation result](../work/shifted-current-seed.md) were read for this check.

The exact finite normalization is

\[
D_R^\Lambda\,\mathbb E_{\nu_R^\Lambda}N_{\Omega_R}
=2\sum_{z\in\Omega_R}\mathcal T_z^\Lambda
\ge\sum_{z\in\Omega_R}F_{i,R}^\Lambda(z)q_i^\Lambda(z).
\]

The coefficient is correct: the factor \(2\) in the switching normalization matches the factor \(2\mathcal T_z\ge F_iq_i\) in the strong seed. At fixed \(R\), the window and source sums are finite. Total-variation convergence of the component-set laws gives convergence of \(\mathbb E N_{\Omega_R}\), since \(0\le N_{\Omega_R}\le|\Omega_R|\). Local moment convergence gives convergence of \(D_R^\Lambda,F_i^\Lambda,q_i^\Lambda\). Thus this is an inequality for the actual critical expectation \(c_R\), not merely a liminf statement.

Multilinearity gives \(\sum_z w_{i,R}(z)q_i(z)=D_R\). Nonnegativity of \(q_i\), the convolution lower bound, and inclusion of the entire positive support of \(w_{i,R}\) therefore give

\[
D_Rc_R\ge c_\varepsilon R^{-\varepsilon}\chi_RD_R.
\]

The fixed-scale deficit is positive, so cancellation of \(D_R\) is valid and does not assume a nonzero continuum amplitude. The already audited all-scale lower bound \(\chi_R\ge cR^{4/3}\) then proves (21). The ordinary infrared bound gives \(B_{CR}\le C'R\), so the displayed ratio diverges for every fixed \(0<\varepsilon<1/3\), exactly as stated. Constants may depend on the fixed profiles, the chosen loss, and the fixed bubble-radius multiplier; they are uniform over windows satisfying the required inclusion.

For \(|\Omega_R|\le CR^3\), the positive-probe estimate gives

\[
\sup_z\prod_jF_{j,R}(z)
\le C\frac{\chi_R^2}{R^6}V_*.
\]

Summing at most \(CR^3\) terms proves \(L_R\le C\chi_R^2R^{-3}V_*\). Dividing by the proved **lower** bound on the exact occupation yields

\[
\frac{2L_R}{c_RV_*}
\le C_\varepsilon R^\varepsilon\chi_R/R^3
\le C_\varepsilon R^{-1+\varepsilon}.
\]

The inequality direction is therefore correct. The product seed independently gives \(2L_R/c_R\le D_R\); these two facts bound the certificate, not \(D_R\) from above. Its finite-box numerator converges through the finite local moment sums, and its denominator converges to the positive \(c_R\). Hence the finite-box certificate converges to this exact critical certificate at each fixed \(R\), with no limsup replacement needed.

Both conclusions require a window containing the complete positive support of at least one source. They yield no source-excluding-window estimate. The earlier radial monotonicity proof retains its stronger bounds without the power loss. The revised scope paragraph correctly separates the endpoint law's finite-moment passage from the additional proved total-variation passage used for component occupation. Only this review addendum was edited; no numerical test, new research branch, navigation change, or commit was made.
