# One-smear endpoint tightness and the Gaussian alternative

Research date: 2026-10-06. Live read-only baseline: `4917f1ac9dfad68cad8026fd87d8695ad9f17660`. Original obligations investigated: O1, O2 and O3. No original CFT obligation is completed.

This note removes the independent lower-power premise from the preceding [bubble-marginal endpoint derivation](bubble-marginal-endpoint-gaussianity.md). For the prescribed critical nearest-neighbor Ising model, one endpoint-normalized nonnegative compact smear being tight over ALL scales already forces the two-sided endpoint envelope. The preceding separated four-point theorem then gives a quantitative Gaussian approximation for every Schwartz test. Every convergent field sequence with any deterministic positive scalar normalization is Gaussian under that envelope. Covariance convergence remains a separate question.

The multiscale endpoint theorem is a project dependency, not an established external theorem: its complete proof and self-review are included in the companion project files, with SHA-256 pins in [the source record](../input/sources/endpoint-tightness-gaussian-alternative.json). Its finite check was replayed and its mixing/event transfers were inspected again. Neither that inspection nor this extension is an independent-agent or proof-assistant certification. The statements here are deductions from that written endpoint proof and the named primary inputs, with the same review boundary. An all-order input error discovered during this continuation is corrected in [the Lee--Yang repair](lee-yang-fourth-defect-repair.md); the literal upper bound ADC (6.44) is not used.

[Proof review](review-endpoint-tightness-gaussian.md) | [Exact finite/algebraic checker](../checks/check_endpoint_tightness_gaussian.py) | [Check report](../output/endpoint-tightness-gaussian-checks.json)

## 1. Exact model and the all-scale hypothesis

Let mu be the infinite-volume free, zero-field, unit-coupling nearest-neighbor Ising state on Z^3 at beta_c. Set

\[
 G(x)=\mathbb E_\mu\sigma_0\sigma_x,\qquad
 g(n)=G(ne_1),\qquad
 \chi_n=\sum_{x\in\Lambda_n}G(x),\qquad
 \Lambda_n=\{x:|x|_\infty\le n\}.
 \tag{1}
\]

For every real N>=1 and real Schwartz function f define the actual random tempered distribution

\[
 X_N(f)=N^{-9/4}\sum_{x\in\mathbb Z^3} f(x/N)\sigma_x,
 \qquad C_N(f,h)=\mathbb E X_N(f)X_N(h).
 \tag{2}
\]

The sum is absolutely convergent at each fixed N. It is a continuous linear functional on Schwartz space for every spin configuration; measurability follows by finite partial sums. The exponent in (2) corresponds to Delta_sigma=3/4, not to the expected exponent of the desired non-Gaussian field.

Fix ANY one nonzero nonnegative f_0 in C_c^infinity(R^3). Consider:

* (T) The one-dimensional laws of X_n(f_0), for all sufficiently large integer n, form a tight family.
* (V) The second moments C_n(f_0,f_0) are bounded over those integers.
* (U) There is a finite K_0 with g(n)<=K_0(1+n)^(-3/2) for every integer n>=0.
* (S) sup_(n>=1) chi_n/n^(3/2) is finite.

**Theorem 1.** Conditions (T), (V), (U), and (S) are equivalent. If any holds, there are constants 0<c<=C<infinity such that

\[
 c(1+|x|_\infty)^{-3/2}\le G(x)\le C(1+|x|_\infty)^{-3/2}
 \quad(x\in\mathbb Z^3).
 \tag{3}
\]

The equivalence holds for every such choice of f_0: if one test has (T), every fixed real Schwartz test has a tight endpoint-normalized family, even over real N>=1. A bound only along a selected unbounded sequence of scales is NOT (T), (U), or (S), and does not license (3).

### Tightness, variance and an axial bound

For a nonnegative spin smear Z, the finite ferromagnetic Wick bound gives

\[
 \mathbb E Z^4\le3(\mathbb E Z^2)^2.
\]

The inequality passes to the prescribed free state. Paley--Zygmund applied to Z^2 yields, for v=E Z^2>0,

\[
 \mathbb P(|Z|\ge\sqrt{v/2})\ge\frac1{12}.
 \tag{4}
\]

An unbounded subsequence of variances would contradict tightness, proving (T)=> (V). The converse follows from Chebyshev. This is the standard Ising tightness argument already used by the predecessor; it is not new here.

Because f_0 is continuous, positive somewhere and nonnegative, choose a closed cube of radius eta<=1/12 on which f_0>=a_0>0. At integer scale n this cube contains at least c_0 n^3 lattice sites for all large n. Every pair of those sites has l1-distance at most 6 eta n<=n. Translation invariance, G>=0 and MMS give

\[
 C_n(f_0,f_0)\ge c_1 n^{-9/2}n^6g(n)=c_1 n^{3/2}g(n).
 \tag{5}
\]

The plateau may be centered anywhere; stationarity makes its location irrelevant. Thus (V) implies (U), after absorbing finitely many small n. Conversely MMS bounds G(x) by g(|x|_infinity). On a fixed compact source support, the upper envelope in (U) bounds a covariance row by C n^(3/2) and the number of source sites by C n^3. Hence C_n(f_0,f_0)<=C, proving (U)=> (V).

The maximum-norm sphere of radius k>=1 has 24k^2+2 points. Summing the upper envelope gives (U)=> (S). In the reverse direction, MMS gives G(x)>=g(n) on Lambda_floor(n/3). Therefore

\[
 \chi_n\ge|\Lambda_{\lfloor n/3\rfloor}|g(n)
 \ge(n^3/27)g(n)\quad(n\ge1),
 \tag{6}
\]

so (S)=> (U).

### The lower endpoint envelope follows from the upper one

The substantive additional primary input is Duminil-Copin--Panis (DCP), arXiv:2404.05700v2, Theorem 1.3, equation (1.13). In dimension three, at beta_c, its sharp length is infinity by the statement following Definition 1.1. It gives, for all sufficiently large integer n,

\[
 g(n)\ge
 \frac{c_2/\beta_c}
 {\chi_{4n}+n\sum_{k=0}^{4n}(k+2)g(k)}.
 \tag{7}
\]

Under (U), shell counting and a one-dimensional integral bound yield

\[
 \chi_{4n}\le C_1 K_0 n^{3/2},\qquad
 \sum_{k=0}^{4n}(k+2)g(k)
 \le2K_0\sum_{k=0}^{4n}(k+1)^{-1/2}
 \le4K_0\sqrt{4n+1}.
 \tag{8}
\]

For example, shell counting gives chi_(4n)<=216 K_0 n^(3/2), and 4 sqrt(4n+1)<=9 sqrt(n), so its denominator is at most 225 K_0 n^(3/2). Thus the denominator of (7) is at most C_2 K_0 n^(3/2), and g(n)>=c_3 n^(-3/2). Strictly positive correlations at the finitely many remaining axial sites follow, for example, by GKS comparison with a nearest-neighbor path of positive coupling. Finally MMS gives G(x)>=g(|x|_1), and norm equivalence proves the lower bound in (3).

Only the critical d=3 form of DCP (1.13) is imported. This is not its d>=4 pointwise theorem, nor an inference from the existence of a logarithmic exponent. No covariance limit, exact amplitude, regular variation or cumulant coupling monotonicity is assumed. The inference from a one-sided upper envelope to (3) is the useful new reduction in this section.

## 2. Polynomial source envelopes and uniform Schwartz control

Choose an integer m>3, for example m=6, and define

\[
 h_m(z)=(1+|z|_\infty)^{-m},\qquad
 p_m(f)=\sup_z(1+|z|_\infty)^m|f(z)|.
 \tag{9}
\]

The function h_m need not be smooth or Schwartz. It is an auxiliary summable positive source, and |f|<=p_m(f)h_m. All its lattice moments are defined by finite source truncation followed by dominated convergence. Source coefficients sum to a finite number at each fixed N. The seminorm p_m is continuous on Schwartz space.

Under (3), set F_N(u)=sum_x h_m(x/N)G(u-x). For every real N>=1,

\[
 \sum_xh_m(x/N)\le C_m N^3,\qquad
 F_N(u)\le C_m N^{3/2}(1+|u|_\infty/N)^{-3/2},\qquad
 \sum_u F_N(u)^4\le C_m N^9.
 \tag{10}
\]

Here is a discrete proof with the remote tail retained. If |u|<=2N, split the x-sum into |x|<=4N and dyadic shells outside 4N. The first part is at most C N^(3/2), while the shell of radius r>=4N contributes at most C N^m r^(3/2-m). This dyadic series converges because m>3. If R=|u|>2N, first sum over |x|<=R/2; its contribution is at most C R^(-3/2)N^3. Among the remaining sites, those with |x-u|<=R/2 contribute at most C(N/R)^m R^(3/2), which is at most C N^3R^(-3/2) since m>3. All other sites have G(u-x)<=C R^(-3/2), so their total also has that bound using the first inequality in (10). This proves the convolution estimate. Its fourth power sums to at most C N^6 sum_u(1+|u|/N)^(-6)<=C N^9.

In particular, if v_{N,m}=E X_N(h_m)^2, then

\[
 v_{N,m}=N^{-9/2}\sum_xh_m(x/N)F_N(x)\le C_m.
 \tag{11}
\]

For every real Schwartz f and integer k>=1, the coefficientwise Ising moment bound gives

\[
 \mathbb E|X_N(f)|^{2k}
 \le (2k-1)!!\,p_m(f)^{2k}v_{N,m}^{k}
 \le(2k-1)!!\,C_m^k p_m(f)^{2k}.
 \tag{12}
\]

For clarity, positivity of individual even spin moments first bounds the absolute signed expansion by the h_m expansion. Wick domination is then applied to the positive envelope. No signed-source ferromagnetic cumulant sign is asserted. Equations (10)--(12) do not use the multiscale four-point theorem.

## 3. Quantitative Gaussian approximation on all of Schwartz space

Now invoke Theorem 1 of the preceding [endpoint derivation](bubble-marginal-endpoint-gaussianity.md), under (3). Its specific conclusion is the separated-point estimate

\[
 D_4(x_1,x_2,x_3,x_4)
 \le C[\log L]^{-\gamma}\sum_u\prod_{i=1}^4G(x_i-u)
 \quad\text{if }\min_{i<j}|x_i-x_j|\ge L\ge2,
 \tag{13}
\]

where D_4=-u_4>=0 and gamma>0. Its new three-dimensional mixing and local-annular proofs, rather than ADC's four-dimensional main theorem, are the dependency used here.

Write d_{N,m}=3v_{N,m}^2-E X_N(h_m)^4. We claim

\[
 0\le d_{N,m}\le C_m[\log N]^{-\gamma}\quad(N\ge3).
 \tag{14}
\]

To prove it, set l=floor(sqrt N), initially large enough for l>=2. For source tuples separated by l, contract (13) with prod_i h_m(x_i/N); equation (10) gives the upper bound C(log N)^(-gamma)N^9 before the normalization N^(-9).

For tuples with |x_1-x_2|<l, use the different pairing D_4<=2G(x_1-x_3)G(x_2-x_4). Its contracted sum is at most

\[
 2\sum_{|x_1-x_2|<l}
 h_m(x_1/N)h_m(x_2/N)F_N(x_1)F_N(x_2)
 \le C_m N^6 l^3.
 \tag{15}
\]

Indeed both potentials are at most C_m N^(3/2), h_m<=1, the number of x_2 within l of each x_1 is at most C l^3, and sum_(x_1)h_m<=C_m N^3. The six choices of a close pair cover the complement, including repeated labels. After division by N^9 their contribution is at most C_m N^(-3/2). Increasing C_m over an initial finite range proves (14). The summations at infinite source support are justified by monotone truncation of the positive four-point deficit and by (10)--(12).

Let Wick_{2k}(C_N;f_1,...,f_{2k}) denote the sum over all perfect pairings of products of C_N(f_i,f_j). The separately proved [Lee--Yang source bound and ordinary Wick domination](lee-yang-fourth-defect-repair.md), equations (5) and (7), imply, for k>=2,

\[
 \left|\mathbb E\prod_{i=1}^{2k}X_N(f_i)
 -\operatorname{Wick}_{2k}(C_N;f_1,\ldots,f_{2k})\right|
 \le {2k\choose4}\,d_{N,m}
 (2k-5)!!\,v_{N,m}^{k-2}\prod_i p_m(f_i).
 \tag{16}
\]

The convention (-1)!!=1 covers k=2. There are no omitted contact terms: ordinary coefficientwise Wick domination includes labelled coincidences. Its deficit kernel has nonnegative entries, so absolute values of signed source coefficients reduce it to the positive h_m contraction; the quantitative upper estimate then follows from the scalar Lee--Yang product, not the invalid literal all-order import. Odd moments vanish and second moments already equal C_N exactly. Thus every fixed Schwartz mixed moment has an O((log N)^(-gamma)) Wick error, uniformly on p_m-bounded sets of its arguments.

There is an entire-transform version. For real Schwartz f, every complex z, and a=p_m(f),

\[
 \boxed{
 \left|\mathbb E e^{zX_N(f)}-e^{z^2 C_N(f,f)/2}\right|
 \le\frac{d_{N,m}}{24}\,a^4|z|^4
       e^{a^2v_{N,m}|z|^2/2}.
 }
 \tag{17}
\]

Both series are entire and absolutely convergent by (12). For each even degree 2k>=4, divide (16) for repeated f by (2k)! and sum the absolute coefficients. The identity

\[
 \frac{{2k\choose4}(2k-5)!!}{(2k)!}
 =\frac1{24\,2^{k-2}(k-2)!}
\]

resums the error exactly to the bound in (17). Alternatively apply the entire form (8) of the Lee--Yang repair directly. The positive-source bound is a consequence of the paired Lee--Yang product parameters, with their squared sum equal to d_(N,m)/12. The actual lower Ising moment that appeared in the literal ADC (6.44) is not used. In particular, (14) gives a uniform error on each bounded z-set and p_m-bounded test set. The Gaussian expression keeps the ACTUAL N-dependent covariance. Replacing C_N by an unproved limiting covariance would be a separate, unjustified step.

## 4. Gaussian field subsequences and the remaining covariance question

**Theorem 2.** Under any of the equivalent conditions in Theorem 1, the family X_N, N>=1, is tight in the strong Schwartz dual S'(R^3). Every subsequential limit as N tends to infinity is a nonzero centered Gaussian random distribution, and along a converging subsequence every mixed Schwartz moment converges. Full field-law convergence is equivalent to convergence of C_N(f,h) for every real Schwartz pair f,h.

For tightness, (12) with k=1 gives

\[
 1-\operatorname{Re}\mathbb E e^{iX_N(f)}
 \le\tfrac12 C_m p_m(f)^2.
 \tag{18}
\]

The characteristic functionals are uniformly equicontinuous on Schwartz space: |L_N(f)-L_N(h)|<=E|X_N(f-h)|<=sqrt(C_m)p_m(f-h). Bierme--Durieu--Wang, arXiv:1706.09326v1, Lemma 5.2, gives tightness on the strong dual. The argument applies to any sequence of real N, so it gives the claimed family statement; bounded finite ranges of N satisfy the same bound.

Suppose X_{N_j} converges in law. Evaluation at each test is continuous for the strong dual. Equation (12), Holder and uniform integrability then give convergence of every fixed mixed moment, in particular C_{N_j}(f,h). Passing to (17) with z=i identifies the limiting characteristic functional as exp(-C(f,f)/2). Equivalently (16) identifies its complete Wick hierarchy. Thus the limit is centered Gaussian. The lower bound in (3) and a fixed positive plateau prove C_N(f_0,f_0)>=c(f_0)>0 for large real N. Uniform integrability passes this lower bound, so the limit is not the identically zero field.

Conversely, suppose C_N(f,h) converges for every pair. Its limit C is positive semidefinite and satisfies the continuous bound C(f,f)<=C_m p_m(f)^2. The corresponding centered Gaussian characteristic functional is continuous. Equation (17) gives convergence of the characteristic functionals to it. The strong-dual Levy theorem, BDW Theorem 2.3 (or Theorem 5.1 in the sequence-space proof), yields full convergence in law. The same uniform integrability gives all mixed moments. Necessity of covariance convergence follows from the preceding argument. No unique covariance, pure power amplitude or Möbius covariance is supplied by Theorem 1 alone.

### Arbitrary scalar normalizations

**Corollary 3.** Continue to assume (U). Let N_j tend to infinity through any positive real sequence and b_j>0 be deterministic. If

\[
 Y_j(f)=b_j\sum_x f(x/N_j)\sigma_x
 \quad\Longrightarrow\quad Y\quad\text{in }\mathcal S',
 \tag{19}
\]

then Y is centered Gaussian, possibly zero, and every fixed mixed Schwartz moment converges.

Put a_j=b_j N_j^(9/4), so Y_j=a_j X_{N_j}. Tightness of Y_j(f_0) and the Paley--Zygmund bound (4) bound its variance. Since C_{N_j}(f_0,f_0)>=c(f_0)>0, the positive a_j are bounded. Hence (12) supplies uniform high moments for Y_j, and its fixed-degree Wick errors in (16) still tend to zero after multiplication by a_j^(2k). Law convergence therefore gives moment convergence and a Gaussian limit. There is no need to assume that a_j converges; the covariance of Y_j converges by its own law convergence and uniform integrability. The restriction to scalar normalizations and the unchanged critical state is material.

An immediate necessary condition for the existence of ANY non-Gaussian field limit of the form (19) is

\[
 \boxed{
 \sup_{n\ge1}n^{3/2}G(ne_1)=\infty,
 \qquad \sup_{n\ge1}\frac{\chi_n}{n^{3/2}}=\infty.
 }
 \tag{20}
\]

Equivalently their limsups are infinite; this is an unboundedness statement, not eventual divergence or a liminf bound. For every fixed nonzero nonnegative f_0, the all-integer-scale family X_n(f_0) must then fail tightness by Theorem 1. The conclusion does not say that it fails tightness along every subsequence.

For the original pure-power target at Delta_sigma=3/4, (T) follows immediately from its full law convergence. Corollary 3 then contradicts its non-Gaussian requirement. For Delta_sigma>3/4, the inherited bubble-divergence obstruction remains unchanged. Thus the necessary interval 1/2<Delta_sigma<3/4 is recovered without assuming the target's normalized two-point kernel or its moment convergence in order to exclude the endpoint. The positive non-Gaussian lower estimate anywhere in that strict interval remains unproved.

## 5. A scope guard: a Gaussian power envelope does not fix the covariance

This example is a continuum Gaussian field, NOT an Ising model or a counterexample to its target. It explains why Theorem 2 retains covariance convergence as an additional condition even after Gaussianity is proved.

For 0<epsilon<1, take the positive mass measure

\[
 d\nu(m)=m^{-1/2}[1+\epsilon\cos(\log m)]\,dm,\qquad m>0,
\]

and form a mixture of three-dimensional massive free-field covariances:

\[
 C(r)=\frac1{4\pi r}\int_0^\infty e^{-mr}\,d\nu(m)
 =\frac{r^{-3/2}}{4\pi}
 \left[\Gamma(1/2)+\epsilon\operatorname{Re}
       \{\Gamma(1/2+i)r^{-i}\}\right],\qquad r>0.
 \tag{21}
\]

The equality is the elementary Gamma integral after t=mr. The original positive integral bounds C(r) between (1-epsilon)Gamma(1/2)r^(-3/2)/(4pi) and (1+epsilon) times the same kernel. It is locally integrable and tempered. Its Fourier covariance is the positive function integral dnu(m)/(|k|^2+m^2), comparable to |k|^(-3/2); this proves ordinary covariance positivity and existence by the Gaussian Minlos theorem.

Reflection positivity is also retained. In the time/transverse Fourier representation each massive kernel has reflected quadratic form

\[
 \int_{\mathbb R^2}\frac{dk}{2\sqrt{|k|^2+m^2}}
 \left|\int_0^\infty e^{-t\sqrt{|k|^2+m^2}}\widehat f(t,k)\,dt\right|^2\ge0.
 \tag{22}
\]

Integrating with the positive measure nu proves the assertion, first for compact tests separated from the plane and then by completion. Numerical Fourier convention factors are positive and immaterial to this sign. This is a direct proof for the example, not an imported Ising symmetry theorem.

Nevertheless N^(3/2)C(Nr) oscillates with log N. Its amplitude is nonzero since |Gamma(1/2+i)|^2=pi/cosh(pi)>0 (NIST DLMF 5.4.4). The integer sequences floor(exp(2pi j)) and floor(exp(2pi j+pi)) give two distinct limiting covariance kernels. Their common r^(-3/2) bound justifies convergence after Schwartz smearing. Since the two kernels are distinct continuous functions off zero, some separated bump tests distinguish their covariances. The associated rescaled Gaussian field laws therefore have different subsequential limits despite two-sided endpoint bounds and reflection positivity.

This does not prove that such drift occurs in nearest-neighbor Ising. It rules out removing the covariance proviso using only the general properties just listed. No slowly varying factor is needed for this diagnostic; its factor is bounded and periodic in log r.

## 6. Review scope and research decision

The new lattice step is the critical DCP implication from (U) to a matching lower envelope, followed by the one-smear characterization. The all-Schwartz estimates retain an integrable polynomial envelope, the near-diagonal pairing and the entire-transform coefficients. Their combination upgrades the preceding conditional compact-smear theorem to a Gaussian alternative for all scalar field normalizations. These are results conditional on an all-scale tightness/envelope condition, not proof that the actual model satisfies or violates it.

The principal new dependency is still the preceding endpoint multiscale theorem. The literal all-order ADC (6.44) upper expression failed at ten repeated fair-spin labels; the repair proves the source bound directly, preserves the witness, and also exhibits a finite path with ten distinct labels. The endpoint four-point proof does not use the failed expression, and its all-order consequence is now explicitly repaired. The renewed inspection checked its constrained-switch weight, internal/external measurability, rectangle tensorization, and missed-annulus use of partial source monotonicity against its written proof and the primary finite statements. The old executable was replayed byte-for-byte. This does not supply an independent analytic reviewer, and an error in that theorem would affect Sections 3--4 here. Section 1 and the polynomial moment bounds in Section 2 do not depend on it.

The new checker uses exact finite spin sums, labelled ordinary Wick domination with repeated indices, the Lee--Yang coefficient bound, retained counterexamples to the literal all-order import, positive envelopes for signed tests, Paley--Zygmund events, formal exponential coefficients, integer shell/floor bounds, and positive spectral Gram matrices. It never samples critical Ising data or numerically assumes (U). The general analytic implications are proved above; finite checks cannot certify them by extrapolation.

All O1--O5 remain open. One extra endpoint batch is now sufficient: another transform or normalization reformulation would not resolve the native positive-intersection/screening obstruction. The next genuinely substantive target remains a positive fourth defect for the unchanged growing source, using the established localization/capture or an independent scale argument. The remote mixed-current contact theorem retains a random deleted-domain potential. At publication, the second unit's `native-domain-potential.md` already supplies an averaged localized potential quantile under explicit two-sided power and small-defect assumptions. It does not supply the per-root spatial control needed for positive native meeting; the averaged result must not be mistaken for either an absent result or a closed spatial gap.

Only pro-unit files are part of this batch. Repository publication, concurrent changes, local export ancestry and the unavailable full-checkout consistency run are recorded separately in the manifest. No generated central registry view has been represented as updated.
