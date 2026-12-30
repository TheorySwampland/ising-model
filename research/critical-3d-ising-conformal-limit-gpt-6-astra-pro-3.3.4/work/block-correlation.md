# Positive cross-block correlations on common critical scales

**Batch 5 continuation, 2026-10-07.** [tangent-constraint.md](tangent-constraint.md), §§4–7, proves the positive-kernel / white-noise dichotomy, exact criteria for an all-scale separated-block lower bound, and an actual white-noise tangent for the Gaussian mixture below. Those all-scale criteria remain unproved for the specified Ising model. The mixture also satisfies only a continuous analogue of the Duminil-Copin–Panis pointwise product bound, not its original Ising current inequality. [reflection-deficit.md](reflection-deficit.md) uses the common regular scales here with a fixed matched half-space probe; the strict deficit is still missing.

Date: 2026-10-07. Status: an unconditional subsequence theorem for the specified critical nearest-neighbor cubic Ising state, plus an explicit counterexample to an abstract all-scale inference. This note does not prove an all-scale lower bound or a non-Gaussian four-point amplitude.

The new use of the regular-scale machinery is simultaneous: after a finite family of fixed nonnegative blocks has been chosen, one actual sequence of lattice scales gives positive lower bounds for every cross-block covariance and for the two cross-Wick products. There is no separate scale selection for different legs. The regular-scale machinery itself is due to Aizenman--Duminil-Copin (ADC), and related deductions already appear in read-only peer research; no novelty is claimed for that input.

## 1. Model, normalization, and the two regular-scale properties used

Throughout the main theorem, fix the original zero-field free critical nearest-neighbor Ising state on \(\mathbb Z^3\), with its single critical inverse temperature \(\beta_c\). Write

\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
 \qquad
 \Lambda_R=[-R,R]^3\cap\mathbb Z^3,
 \qquad
 \chi_R=\sum_{x\in\Lambda_R}G(x).
\]

Let \(Q_L=\{0,\ldots,L-1\}^3\), and retain exactly the normalization from [variance-field.md](variance-field.md):

\[
 \Gamma_L^2=\mathbb E\left(\sum_{x\in Q_L}\sigma_x\right)^2,
 \qquad
 X_{i,L}=\Psi_L(f_i)=\Gamma_L^{-1}\sum_xf_i(x/L)\sigma_x.
 \tag{1.1}
\]

The functions \(f_i\) below are fixed, real, nonnegative, nonzero Schwartz functions. In particular they may be smooth functions supported in prescribed, macroscopically separated compact blocks. No function changes with \(L\).

The external input is [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1 and Definition 5.11/Theorem 5.12. Its nearest-neighbor, dimension-\(d>2\) regularity results apply here at \(d=3,\beta=\beta_c\), where the correlation length is infinite. From its regular annulus properties only the following two are needed, with fixed constants \(c_{\mathrm r},C_{\mathrm r}>0\):

\[
 G(y)\le C_{\mathrm r}G(x)
 \quad(x,y\in\Lambda_{4R}\setminus\Lambda_{R/2}),
 \qquad
 \chi_{2R}-\chi_R\ge c_{\mathrm r}\chi_R.
 \tag{1.2}
\]

There are infinitely many such dyadic \(R\), with common constants. More quantitatively, after any fixed choice \(\alpha>2\), ADC provides a logarithmic number between \(r\) and \(N\) when \(r^\alpha\le N\). This is a theorem about the actual critical covariance, not a definition of favorable scales assumed to exist. The other source input is MMS:

\[
 G(x)\ge G(\|x\|_1e_1),
 \qquad n\longmapsto G(ne_1)\text{ is nonincreasing}.
 \tag{1.3}
\]

Neither a critical exponent nor a pointwise power asymptotic is an input. The proof does not require the gradient part of regularity, and does not apply native reflection inequalities to a deleted-edge or replicated graph.

## 2. A regular annulus gives an interior lower envelope

**Lemma 1.** There is a fixed \(a_*>0\) such that at every radius satisfying (1.2),

\[
 \boxed{\quad
 G(z)\ge a_*\frac{\chi_R}{R^3}
 \qquad (\|z\|_1\le R).
 \quad}
 \tag{2.1}
\]

**Proof.** The points of \(\Lambda_{2R}\setminus\Lambda_R\), as well as \(Re_1\), belong to the regular annulus. Thus

\[
 c_{\mathrm r}\chi_R
 \le\sum_{z\in\Lambda_{2R}\setminus\Lambda_R}G(z)
 \le C_{\mathrm r}(5R)^3G(Re_1).
\]

Take \(a_*=c_{\mathrm r}/(125C_{\mathrm r})\), decreasing it if desired. Equation (1.3) then gives (2.1), including \(z=0\). \(\square\)

This deduction is stronger than comparability only between two points of the annulus: it compares all shorter displacements with the actual integrated susceptibility. It is still a statement at the selected regular outer radius.

For comparison with the block normalization, direct pair counting gives

\[
 \Gamma_L^2
 =\sum_{z\in\mathbb Z^3}G(z)
       \prod_{k=1}^3(L-|z_k|)_+
 \le L^3\chi_{L-1}\le L^3\chi_R
 \quad(R\ge L).
 \tag{2.2}
\]

Only the upper comparison in (2.2) is needed for the lower-bound theorem.

## 3. Simultaneous lower bounds for a fixed finite family

For a Schwartz function define the finite seminorm

\[
 p(f)=\sum_{z\in\mathbb Z^3}
         \sup_{u\in z+[0,1]^3}|f(u)|.
\]

The translation-invariant block argument in [variance-field.md](variance-field.md), Lemma 1, gives at every integer scale

\[
 \operatorname{Var}X_{i,L}\le p(f_i)^2.
 \tag{3.1}
\]

For completeness, partition the lattice into \(zL+Q_L\); the \(L^2\) norm of the weighted sum on one block is at most its coefficient supremum times \(\Gamma_L\), by \(G\ge0\). The triangle inequality and the summability of the suprema prove (3.1). This does not use independence between blocks.

Choose, once and for all, nonzero \(\psi_i\in C_c^\infty\) with \(0\le\psi_i\le f_i\). Such a choice is possible because each \(f_i\) is continuous, nonnegative and nonzero. Put

\[
 a_i=\frac12\int_{\mathbb R^3}\psi_i(u)\,du>0.
\]

Riemann sums give, for all sufficiently large \(L\),

\[
 \sum_x\psi_i(x/L)\ge a_iL^3.
 \tag{3.2}
\]

Choose a fixed dyadic integer \(K=2^h\ge1\) exceeding the \(\ell^1\) diameter of \(\bigcup_i\operatorname{supp}\psi_i\). This one choice handles every pair of selected cores. Let

\[
 \mathcal G_K=\{L=2^{k-h}:\ R=2^k\text{ satisfies (1.2)},\ k\ge h\}.
 \tag{3.3}
\]

It is an unbounded set of integer dyadic scales by the actual critical regular-scale theorem.

**Theorem 2 (common-scale block correlations).** For all sufficiently large \(L\in\mathcal G_K\) and every pair \(i,j\),

\[
 \boxed{\quad
 \operatorname{Cov}(X_{i,L},X_{j,L})\ge b_{ij},
 \qquad b_{ij}=a_*K^{-3}a_i a_j>0.
 \quad}
 \tag{3.4}
\]

Consequently, with \(p_i=p(f_i)>0\), the correlation coefficients satisfy

\[
 \boxed{\quad
 \rho_{ij,L}\ge\frac{b_{ij}}{p_i p_j}>0.
 \quad}
 \tag{3.5}
\]

All constants depend on the fixed functions and the fixed regularity class, not on \(L\). The scale set is common to the whole finite family.

**Proof.** If the two core weights at \(x,y\) are nonzero, then \(\|x-y\|_1\le KL=R\). Positivity, Lemma 1 and (3.2) therefore give

\[
 \begin{aligned}
 \operatorname{Cov}\left(\sum_xf_i(x/L)\sigma_x,
                         \sum_yf_j(y/L)\sigma_y\right)
 &\ge \frac{a_*\chi_R}{R^3}
        \left(\sum_x\psi_i(x/L)\right)
        \left(\sum_y\psi_j(y/L)\right)\\
 &\ge a_*K^{-3}a_i a_jL^3\chi_R.
 \end{aligned}
\]

Division by (2.2) proves (3.4). In particular the variances are nonzero. Their upper bounds in (3.1) then prove (3.5). The infinite sums cause no additional limit issue: for each fixed \(L\) the Schwartz coefficients are absolutely summable, uniformly in spin configurations. \(\square\)

For compactly supported \(f_i\), the whole supports can be used instead of smaller cores, taking \(a_i=\tfrac12\int f_i\). The core formulation also covers arbitrary nonnegative Schwartz tails. Macroscopic separation of the supports is allowed throughout; the argument does not depend on touching supports or on choosing blocks after the scale has been selected.

The scale quantifier can be made more explicit without strengthening ADC: fix, for example, \(\alpha=5/2\). For all sufficiently large dyadic \(n\),

\[
 (Kn)^{5/2}\le Kn^3.
\]

Applying abundance between \(Kn\) and \(Kn^3\), then dividing those dyadic radii by \(K\), gives at least \(c\log n\) members of \(\mathcal G_K\cap[n,n^3]\). The constants and the initial threshold may depend on the fixed geometry. This is not a bounded-gap theorem for the logarithmic scales and is not an all-scale lower bound.

## 4. The four-block denominator and passage to a field limit

For four fixed nonnegative blocks use the normalized variables from (1.1), write \(C_{ij,L}=\mathbb EX_{i,L}X_{j,L}\), and define

\[
 W_L=C_{13,L}C_{24,L}+C_{14,L}C_{23,L},
 \qquad
 \omega_{W,L}=\rho_{13,L}\rho_{24,L}
                         +\rho_{14,L}\rho_{23,L}.
\]

The same scales in Theorem 2 give

\[
 \boxed{\quad
 W_L\ge2a_*^2K^{-6}\prod_{i=1}^4a_i>0,
 \qquad
 \omega_{W,L}\ge2a_*^2K^{-6}
                      \prod_{i=1}^4\frac{a_i}{p_i}>0.
 \quad}
 \tag{4.1}
\]

This supplies the previously missing positive cross-block denominator along a common actual sequence of critical scales. It does not bound the even conditional response.

Choose any increasing sequence in \(\mathcal G_K\). By [variance-field.md](variance-field.md), there is a further field-law subsequence, with all Schwartz mixed moments converging. Equations (3.4)--(4.1) pass to every such further limit. In particular all four cross covariances stay positive in that limit, so a separately proved strict even-response inequality on the same scales would produce a nonzero negative fourth cumulant.

An even-response estimate known only on a different infinite set of scales cannot simply be combined with (4.1). An intersection or compatibility argument is still needed. Nor does logarithmic abundance provide the fixed-window even-channel gain analyzed in [annulus-transfer.md](annulus-transfer.md).

## 5. Why the elementary all-scale route is insufficient

The classical critical pointwise envelopes \(c|x|^{-2}\le G(x)\le C|x|^{-1}\) in three dimensions give only a decaying lower bound of order \(L^{-1}\) for a separated block correlation coefficient by direct numerator/denominator comparison. Susceptibility divergence alone does not repair this loss. A power lower bound for susceptibility can yield available scales, but it cannot be silently turned into pointwise doubling at every scale.

The recent primary result [Duminil-Copin--Panis, arXiv:2404.05700v2, Theorems 1.3 and 1.5](https://arxiv.org/html/2404.05700v2) was also checked. Its three-dimensional conclusion \(\eta\le1/2\) explicitly assumes existence of the exponent; the paper states that it does not obtain a more explicit pointwise lower bound there. Accordingly it is not used here as an unconditional estimate \(G(x)\ge c|x|^{-3/2}\).

The next exact example shows a stronger obstruction. Even positive covariance, full rotation symmetry, reflection positivity, Gaussian moment bounds, strong susceptibility growth, and a sliding susceptibility bound do not, as abstract assumptions, force separated-block correlation coefficients to remain positive at every large scale.

## 6. A realizable generalized-free-field counterexample to that abstract implication

This section concerns a different model, explicitly not the critical nearest-neighbor Ising state. Let \(R_1>16\), \(R_{j+1}=R_j^2\), and \(a_j=R_j^{-1/3}\). Let \(\phi_j\) be independent continuum massive Gaussian free fields on \(\mathbb R^3\), with masses \(m_j=R_j^{-1}\), and define the centered Gaussian random distribution

\[
 \Phi=\sum_{j\ge1}\sqrt{a_j}\,\phi_j.
 \tag{6.1}
\]

Its covariance, for \(r=|x|>0\), is

\[
 C(x)=\frac1{4\pi r}\sum_{j\ge1}a_j e^{-r/R_j}.
 \tag{6.2}
\]

The summability of \(a_j\), together with domination of each massive covariance by the massless covariance in Fourier space, makes (6.1) well defined on Schwartz tests. The massless covariance is finite on every Schwartz test in dimension three. One may equivalently construct the centered Gaussian field directly from the positive tempered covariance (6.2).

The field is translation invariant, rotation invariant and reflection positive. To check the last statement without a geometric assumption on an effective interaction, write \(x=(t,u)\in\mathbb R\times\mathbb R^2\). For one mass, partial Fourier transformation gives the covariance

\[
 \widehat C_m(t,p)=\frac{e^{-|t|\sqrt{|p|^2+m^2}}}
                              {2\sqrt{|p|^2+m^2}}.
\]

On tests supported in \(t>0\), the reflected covariance form is the integral of

\[
 \frac1{2\sqrt{|p|^2+m^2}}
 \left|\int_0^\infty e^{-t\sqrt{|p|^2+m^2}}
                      \widehat f(t,p)\,dt\right|^2,
\]

and hence is nonnegative. Positive sums preserve this property, and the Gaussian exponential/Wick construction passes it to the field's reflection positivity. Gaussian third and fourth cumulants vanish, so its analogues of the GHS and Lebowitz cumulant inequalities hold with equality. This is a fully realizable covariance, not an arbitrary scalar sequence.

### 6.1 Strong susceptibility growth and a sliding bound

Let \(\chi(R)=\int_{[-R,R]^3}C(x)\,dx\). Changing variables \(x=Ru\) shows exactly that

\[
 \frac{\chi(R)}{R^2}
 =\int_{[-1,1]^3}\frac1{4\pi|u|}
              \sum_j a_j e^{-R|u|/R_j}\,du
\]

is nonincreasing in \(R\). Thus this example satisfies the all-ratio sliding susceptibility inequality with constant 1.

For \(R_j\le R\le R_{j+1}=R_j^2\), integration over a ball and keeping terms \(j,j+1\) gives

\[
 \chi(R)\ge c\left(R_j^{5/3}+R^2R_j^{-2/3}\right)
             \ge cR^{10/7}.
 \tag{6.3}
\]

For the last step, the geometric mean with powers \(2/7,5/7\) of the two terms is \(R^{10/7}\). Also \(\chi(R)\le CR^2\), since \(\sum_j a_j<\infty\). In particular

\[
 \chi(R)/R^{4/3}\longrightarrow\infty.
\]

There are even pointwise long-distance envelopes

\[
 cr^{-5/3}\le C(x)\le Cr^{-1}\qquad(r\ge R_1).
 \tag{6.4}
\]

Indeed, for \(R_j\le r\le R_j^2\), term \(j+1\) gives
\(C(x)\ge c r^{-1}R_j^{-2/3}\ge c r^{-5/3}\). Thus failure below is not caused merely by finite susceptibility or a lack of polynomial lower growth.

### 6.2 Fixed separated smooth blocks nevertheless decorrelate on a subsequence

Fix a nonzero nonnegative \(f\in C_c^\infty((0,1)^3)\) and put \(g(x)=f(x-3e_1)\). Their dilated supports are separated by at least \(2L\). Define

\[
 M_{f,L}=\Phi(f(\cdot/L)),\qquad
 M_{g,L}=\Phi(g(\cdot/L)).
\]

Take \(L_j=R_j^{13/12}\). Because \(L_j/R_j\to\infty\), a positive interior core of \(f(\cdot/L_j)\) has volume proportional to \(L_j^3\) and contains a ball of radius \(R_j\) around each point of a smaller core. Keeping covariance term \(j\), whose integral on that ball is proportional to \(a_jR_j^2\), gives

\[
 \operatorname{Var}M_{f,L_j}
 =\operatorname{Var}M_{g,L_j}
 \ge cL_j^3R_j^{5/3}.
 \tag{6.5}
\]

For the cross covariance, use the separation of the two fixed supports in (6.2). The terms with index at most \(j\) sum to at most
\((\sum_s a_s)e^{-2L_j/R_j}\), while
\(\sum_{s\ge j+1}a_s\le C a_{j+1}=CR_j^{-2/3}\). The two test integrals contribute \(O(L_j^6)\), and \(r^{-1}\le(2L_j)^{-1}\). Hence

\[
 \operatorname{Cov}(M_{f,L_j},M_{g,L_j})
 \le CL_j^5\left(e^{-2L_j/R_j}+R_j^{-2/3}\right).
 \tag{6.6}
\]

Dividing by (6.5) yields

\[
 \boxed{\quad
 \operatorname{Corr}(M_{f,L_j},M_{g,L_j})
 \le C\left(R_j^{1/2}e^{-2R_j^{1/12}}
                  +R_j^{-1/6}\right)\longrightarrow0.
 \quad}
 \tag{6.7}
\]

No simulations or assumed exponents enter this example. Its one-field effective covariance is a sum of massive resolvents, not the inverse of the one nearest-neighbor Ising/GS local interaction specified in the problem. It therefore does not refute an all-scale theorem for that target. It does refute an attempted derivation based only on the abstract properties explicitly verified above, even when the susceptibility lower growth exceeds \(R^{4/3}\).

## 7. Source audit, peer scope, and remaining input

The source versions directly opened in this batch were ADC v4, §5.1 and §5.6, and Duminil-Copin--Panis v2, Theorems 1.3 and 1.5. The result here uses only the original critical nearest-neighbor regular-scale theorem and MMS. It does not use the occasionally ambiguous HTML rearrangements of ADC's intermediate sliding-infrared proof.

The read-only peer note [unit 3.3.2, critical-regular-annulus.md](https://github.com/TheorySwampland/ising-model/blob/9a6f54e80dde7256554c160575daefc5797b2065/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/critical-regular-annulus.md) was fetched at commit `9a6f54e80dde7256554c160575daefc5797b2065` and read. Its annular susceptibility comparison agrees with Lemma 1. It also gives a stronger critical abundance statement based on a separate retained susceptibility theorem. That additional dependency chain is not needed or adopted here. The contribution of this note is the common selection for fixed test functions, its explicit actual-block normalization, and the simultaneous positive \(W\) consequence.

The current unconditional conclusion is (3.4)--(4.1) on an actual critical subsequence, with nondegenerate covariance in further variance-normalized field limits. The still missing four-point input is a strict upper bound on the two actual even conditional projections at those same scales. Neither the positive two-point denominator, the Gaussian comparison example, nor regular-scale abundance supplies that bound. The prescribed pure-power normalization, all-scale convergence, non-Gaussianity and conformal structure remain unproved.
