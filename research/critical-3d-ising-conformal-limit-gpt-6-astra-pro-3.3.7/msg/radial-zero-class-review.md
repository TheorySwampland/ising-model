# Complete independent review of the radial zero classification

**Unit:** Ising 3.3.7.  
**Batch:** 007.  
**Reviewer:** radial_curvature007.  
**Author reviewed:** root / Lacia; the initial eighth-order diagnostic is separately credited to radial_matching007.  
**Date:** 2026-10-09 UTC.  
**Verdict:** **PASS** for the complete frozen manuscript **RZ1–RZ26**, including its full scalar classification, weak-coupling stability, compact escape, all-order Hankel identity, physical cumulant certificates, and stated application boundaries. No author-file correction or checker rerun was required. The original critical three-dimensional non-Gaussian conformal-limit target remains **OPEN**.

## 1. Frozen identities, complete reading, and independence

The reviewer completely read the actual proof, handoff, checker source, and saved output. Their identities were independently computed from the local files:

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [work/radial-zero-class.md](../work/radial-zero-class.md) | 24684 | `3245c3fa29b158ccb03fc552f854d827e75024a1890719c5200348856e25521a` | `3bfdd324d9c388ce6ab5cbea14c3f0cc230e78ed` |
| [msg/radial-zero-class.md](radial-zero-class.md) | 10507 | `0d472761b85df51599b3def111511c77932e16f30eab90c6e4e4a0256b809dbc` | `eb7391ee2c543ebc7d672a62ad3500f0c28afe77` |
| [check/radial_zero_class.py](../check/radial_zero_class.py) | 5592 | `392802f24cee682c7f43640e2c7dc646e1e2ce82dbac3b27acfdc59dba5a1d25` | `5f0e52656ebff2049f3cea81abd3f5793958de85` |
| [check/radial_zero_class.json](../check/radial_zero_class.json) | 1152 | `822f642c3a9239fab326e3f0065a032c33b04de1f380e2d7cb1230c041e01203` | `7323212aa6ee2a72a7652ebc82e4e8d213ff7710` |

The repository guide and complete own ENTRY.md, input/problem.md and input/README.md had been read for this same batch before the review. AGENTS2.md was not read. The reviewer authored the separate RC branch and supplied no derivation, candidate determinant, or proof step to RZ. The assignment message and subsequent review communication occurred after the RZ proof was frozen. Root's review of RC does not create an authorship contribution by this reviewer to RZ.

The initial eighth-order Hankel observation came from radial_matching007, as the author and handoff disclose. That contributor is not counted as the complete independent reviewer here. The present review independently reconstructs the relevant scalar moments and the all-order argument.

The actual complete PT manuscript and its complete nonauthor review were read earlier in this batch while developing RC. Their identities are, respectively, 14,055 bytes / SHA256 `dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d` and 17,511 bytes / SHA256 `f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354`. The actual GC definitions and radial finite-model portions were also read; RZ uses only the explicit one-site reduction, which is rederived in the review below. No old global field-limit theorem or quantitative mixing estimate enters this proof.

For the nondependency statement in RZ23, the reviewer read Sections 1–3 of the actual [RM manuscript](../work/radial-matching.md), including its Wick-matching formula, half-plane induction, and signed-source counterexample. That file was 23,986 bytes, SHA256 `772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5`, at this scoped reading. This is a scoped consistency check of the cross-reference; it is not a second complete RM review, and no RM result is needed for RZ's scalar or determinant proof.

## 2. Claim-by-claim disposition

| Manuscript scope | Verdict | Main independent check |
|---|---|---|
| RZ1–RZ3 | PASS | Gamma normalization, entire MGF, moment series, ordinary Kummer convention, ODE recursion and transformation |
| RZ4–RZ6 | PASS | Rodrigues coefficient normalization; all endpoint terms in orthogonality; exactly simple positive polynomial roots, including the zero-free case |
| RZ7 | PASS | Derivative order, nonvanishing Pochhammer prefactor, correctly normalized positive Beta integral, Rolle bound, and absence of negative zeros |
| RZ8–RZ10 | PASS | Zero-free logarithm, explicit Fourier coefficient estimate, growth bound, both ODE alternatives, and infinitely many nonreal zeros |
| RZ11 | PASS | Fixed-graph positive precision, compact uniform domination, normalized transform convergence, and Rouché persistence off the imaginary axis |
| RZ12 | PASS | Joint parameter analyticity, real continuation of every simple positive root, exact compact zero count, and the positive varying-scale map |
| RZ13–RZ15 | PASS | Riccati signs and indices, polynomial degree and positivity, physical cumulant normalization and the excluded variance index |
| RZ16–RZ19 | PASS | Rank-to-multiplicity lemma, both distinct root families, negative-odd reflection, degree exhaustion, and positive nonzero rational constant |
| RZ20–RZ22 | PASS | First negative determinant within the stated leading hierarchy, physical scale exponent, canonical-product PSD implication, and eighth-order identity |
| RZ23–RZ26 | PASS | Actual one-site GC/PT application; fixed-graph/weak-coupling and scalar/multivariate/source distinctions; no claimed original-target solution |

## 3. Scalar normalization and the polynomial side of the classification

The one-dimensional normalizer is correct. Splitting at zero and setting \(u=qx^2/2\) gives
\[
 2\int_0^\infty x^t e^{-qx^2/2}\,dx
 =(2/q)^{(t+1)/2}\Gamma((t+1)/2).
\]
The same change of variables yields the product formula for every even moment. At \(t=0\), the normalizer is \(\sqrt{2\pi/q}\), and the moments reduce to the Gaussian ones. For complex source in a fixed compact set, completing a quadratic bound controls the exponential linear insertion by a Gaussian with a smaller positive coefficient; the local factor \(|x|^t\) is integrable. This proves the stated entire MGF and justifies its moment expansion.

The conversion \((2m)!=4^m m!(1/2)_m\) gives the ordinary Kummer series with parameters \(((t+1)/2,1/2)\), at argument \(z^2/(2q)\). Its transform to \(e^{z^2/(2q)}F_t(-z^2/(2q))\) is consistent with the Kummer equation. The coefficient recursion at the regular singular point divides by \((m+1)(m+1/2)\), which is nonzero at every needed index; fixing the value one uniquely fixes the analytic solution. Direct substitution gives the stated transformation, so no zero-distribution theorem is hidden in that step.

At \(t=2n\), the Rodrigues formula is correctly normalized. In the product differentiation, taking \(j\) derivatives on the exponential and \(n-j\) on the power produces the coefficient
\[
 \frac{(-1)^j\binom nj\Gamma(n+1/2)}{(1/2)_n\Gamma(j+1/2)}
 =\frac{(-n)_j}{(1/2)_j j!}.
\]
The leading coefficient is \((-1)^n/(1/2)_n\), so the polynomial has degree exactly \(n\). Integrating against a polynomial of degree below \(n\) and the weight \(e^{-w}w^{-1/2}\) transfers all \(n\) derivatives to that polynomial. At zero, the worst power in any boundary term is \(w^{1/2}\), because at most \(n-1\) derivatives have fallen on \(e^{-w}w^{n-1/2}\). Polynomial derivatives remain bounded. Infinity is exponentially controlled. Thus all integration-by-parts terms vanish.

The sign-change proof uses the strictly positive weight on \((0,\infty)\). Multiplying by one factor for every sign-changing positive root would leave a nonzero fixed sign if there were fewer than \(n\) such roots. Its degree would be below \(n\), contradicting orthogonality. Hence exactly \(n\) distinct positive roots occur, each is simple, and there are no remaining roots elsewhere. Since \(F_{2n}(0)=1\), its factorization is precisely \(\prod_j(1-w/r_j)\). The sign and the scale of the MGF zero pairs are \(\pm i\sqrt{2qr_j}\). The case \(n=0\) is separately handled by \(F_0=1\), giving the zero-free Gaussian.

## 4. The excluded scalar parameters and the finite-zero lemma

For \(t>0\) outside the even integers, \(a=-t/2\) is a negative noninteger and
\(k=\lfloor t/2\rfloor+1\). Then \(c=a+k\in(0,1)\), \(d=b+k\), and
\(d-c=b-a=(t+1)/2>0\). None of the factors of \((a)_k\) is zero, so the derivative prefactor in RZ7 is a fixed nonzero real number.

The ordinary Kummer Beta integral has the factor
\(\Gamma(d)/[\Gamma(c)\Gamma(d-c)]\). Expanding the exponential in its integral gives its \(m\)-th coefficient as \((c)_m/[(d)_m m!]\), verifying the normalization directly. For real argument the integrand is strictly positive and integrable at both ends. Therefore the \(k\)-th derivative of \(F_t\) never changes sign or vanishes. Any \(k+1\) distinct real zeros would force a zero of that derivative by repeated Rolle, so there are at most \(k\) distinct real zeros. For negative real \(w\), the corresponding source \(\sqrt{-2qw}\) is real, and the positive MGF gives \(F_t(w)>0\). Zero is not a root either.

The elementary finite-zero factorization is valid with multiplicities. After removing the finite root polynomial, the logarithmic derivative of the quotient is entire and has an entire primitive on \(\mathbb C\). Choosing the additive constant correctly gives a global logarithm \(H\). On all sufficiently large circles the polynomial has modulus bounded below by a fixed positive constant times \(R^N\), because every root is in a fixed bounded disk. The assumed exponential-type bound thus gives
\(\sup\operatorname{Re}H\le AR+C\).

Writing \(u_R(\theta)=\operatorname{Re}H(Re^{i\theta})\), the Fourier coefficient identity is
\[
 \frac1{2\pi}\int_0^{2\pi}u_R(\theta)e^{-im\theta}\,d\theta
 =\frac12h_mR^m\quad(m\ge1).
\]
Subtracting its supremum and using that the resulting difference is nonnegative bounds its absolute Fourier coefficient by its mean, namely \(\sup u_R-\operatorname{Re}H(0)\). This proves the factor two in RZ8.1. Sending \(R\to\infty\) kills each \(h_m\) for \(m\ge2\). Thus the lemma proves exactly the needed exponential-affine-times-polynomial form without invoking an unstated Hadamard factorization.

For the excluded parameters, the series ratio \(|(a)_m/(b)_m|\) is bounded: all sufficiently late multiplicative ratios are positive and less than one, and the finitely many earlier values have a finite maximum. Hence \(|F_t(w)|\le C_te^{|w|}\), so the lemma applies if its zero set were finite.

Substituting \(F_t=e^{cw+d}P_N\) into the equation gives RZ9.2 with the displayed coefficients. Its degree \(N+1\) term forces \(c^2-c=0\). For \(c=0\), the degree \(N\) coefficient forces \(-N-a=0\); for \(c=1\), it forces \(N+b-a=0\). The alternatives are therefore \(a=-N\) and \(a=b+N\), respectively. Neither is a negative noninteger. This includes \(N=0\) and rules out a zero-free exceptional case as well.

The infinitely many resulting complex zeros contain infinitely many nonreal ones because the real zero set is finite. If \(-z^2/(2q)\) is nonreal, \(z\) can be neither real nor imaginary. The exponential MGF factor has no zeros. This proves the full classification and the stated infinitude off the imaginary axis, for every positive \(q\).

## 5. Weak-coupling stability and compact escape

At a fixed finite graph, its symmetric interaction matrix has finite operator norm. A sufficiently small real coupling parameter leaves the quadratic precision uniformly above \(qI/2\). On each fixed complex source disk, the linear insertion is bounded by \(e^{R\sqrt{|V|}\,|\phi|}\). Together with that positive quadratic lower bound and the finite product of coordinate powers, this gives an integrable Gaussian majorant independent of the small parameter. Normalizers converge to a strictly positive value, so the normalized uniform-source MGF converges locally uniformly to the independent product.

The product has the chosen off-axis zero with positive finite multiplicity. A small closed disk can be chosen disjoint from the imaginary axis and with a zero-free boundary. Its boundary minimum is positive. Rouché then preserves the root count for every sufficiently small positive coupling. The graph can be connected with all its edge weights positive; their weakness comes only from the common small multiplier. The allowed continuous diagonal perturbations preserve the same positive-precision neighborhood and the same argument. Every threshold is fixed-graph and fixed-parameter; no estimate at \(\beta_c\) or in growing volume is supplied.

For RZ12, the coefficients of the Kummer series are locally uniformly bounded in the parameter by a polynomial in the series index. This follows by bounding the late Pochhammer ratios by \(1+C/(m+1/2)\), then taking their product. The remaining factorial ensures normal convergence jointly on complex parameter and source compacts. Each simple positive polynomial root at \(2n\) therefore has a unique analytic local continuation. At real nearby \(t\), conjugation produces the same local root by uniqueness, so the continuation stays real; proximity to a positive root keeps it positive.

Choose a contour enclosing both the requested compact and all \(n\) polynomial roots. Rouché counts exactly \(n\) zeros for nearby \(t\), and the \(n\) real branches already exhaust that count. Thus no additional nonreal root remains in the compact. For \(n=0\), the nonvanishing constant limit gives the same conclusion directly. A positive continuous \(q(t)\) maps compact MGF source sets to a common compact in the \(w\)-plane. For physical real \(t\ge0\), real MGF zeros are excluded by positivity, so an off-imaginary MGF zero would supply a nonreal \(F_t\)-zero. The claimed transfer of escape follows.

These arguments are consistent with the global failure of the zero property: roots may enter from unbounded source values while every fixed-order moment and every transform on a fixed compact converges. No rate of zero escape is claimed.

## 6. Riccati coefficients and the physical normalization

Writing \(L=-F_t'/F_t\), the differential equation becomes
\[
 w(-L'+L^2)-(1/2-w)L+t/2=0.
\]
Its constant term gives \(A_1=t\). Its coefficient of \(w^{k-1}\) gives
\[
 (k-1/2)A_k=A_{k-1}+\sum_{i=1}^{k-1}A_iA_{k-i},
\]
with the signs and all endpoint terms exactly as in RZ13. The recurrence proves \(\deg A_k\le k\), because every product on the right has degree at most \(k\). For \(t>0\), it also proves strict positivity by induction. Direct substitution reproduces the listed \(A_2,A_3,A_4\).

Integrating the logarithmic derivative with \(F_t(0)=1\) gives
\(\log F_t(w)=-\sum_{k\ge1}A_kw^k/k\) near zero. Substitution of \(w=-z^2/(2q)\) yields the cumulant series in RZ15. For \(k\ge2\), the factor
\((2k)!/[2k(2k-1)!]=1\) verifies
\(p_k=A_k/(2q)^k\). At \(k=1\), the additional Gaussian exponential contributes the variance \(1/q\); the physical variance is \((t+1)/q\). Excluding this index from the Hankel matrices is necessary and correctly observed throughout.

In particular, the explicit fourth, sixth and eighth cumulants in RZ22 follow from the three displayed Riccati polynomials. Their normalized determinant is
\[
 \frac{t^2(t+1)^2(t-2)(t+3)}{18900q^6}.
\]
The coefficient can also be checked directly as
\(H_2/(2q)^6\), with \(H_2=(16/4725)t^2(t+1)^2(t-2)(t+3)\). This independently verifies the initial diagnostic and its physical scale.

## 7. All-order determinant identity

The rank-to-multiplicity lemma needs a constant change of basis, which the manuscript correctly chooses. If the rank at \(t_0\) is at most \(n\), choose \(m-n\) independent kernel vectors and complete them to a fixed basis. Multiplication by that invertible constant matrix makes the final columns entrywise divisible by \(t-t_0\). Their factors produce determinant multiplicity at least \(m-n\); the nonzero basis determinant does not affect divisibility.

At \(t=2n\), the positive simple roots give
\(A_k=\sum_jr_j^{-k}\). The Hankel matrix indexed by \(i+j+2\) is therefore the Gram sum of vectors \((1,u_j,\ldots,u_j^{m-1})\) with weights \(u_j^2>0\), where \(u_j=r_j^{-1}\). This proves the rank upper bound \(n\), including rank zero when \(n=0\).

The negative-odd reflection is also correctly indexed. The transformation is
\(F_{-2n-1}(w)=e^wF_{2n}(-w)\), whose logarithmic derivative gives
\[
 -\frac{F'_{-2n-1}(w)}{F_{-2n-1}(w)}
 =-1-\sum_{k\ge1}A_k(2n)(-w)^{k-1}.
\]
Its coefficient at every \(k\ge2\) is \((-1)^kA_k(2n)\). The constant coefficient is instead \(-1-A_1(2n)=-2n-1\); it is not silently included in the reflection formula for the Hankel entries. Since those entries start at index two, the reflection is exactly congruence by \(\operatorname{diag}((-1)^i)\). The same rank bound follows. These negative odd parameters are used as polynomial values only; no nonintegrable density is introduced.

For a determinant permutation \(\pi\), its degree is at most
\(\sum_i(i+\pi(i)+2)=m(m+1)\). The forced multiplicities at the distinct points \(2n\) and \(-2n-1\), for \(0\le n<m\), total
\(2\sum_{n=0}^{m-1}(m-n)=m(m+1)\). They exhaust the degree bound exactly. Thus the determinant is a constant multiple of the stated product, with no residual polynomial factor possible.

To exclude the zero polynomial, evaluate at \(t=2m\). There are now \(m\) distinct positive atoms, and their square Vandermonde matrix is invertible. The Gram determinant is strictly positive. All product factors at \(2m\) are strictly positive, so the remaining constant is positive. The rational recurrence evaluated at that integer also makes it rational. This proves the identity for every \(m\), without extrapolation from any finite computation.

If \(2k<t<2k+2\), every factor is positive up through size \(k+1\). At size \(k+2\), precisely the factor with \(n=k+1\) is negative and has exponent one. This proves the first negative determinant within the stated leading hierarchy. The manuscript appropriately does not claim to have classified all other moment-matrix minors of smaller size. At even integer \(2n\), the Gram description or the product gives positivity for \(m\le n\) and zero for \(m>n\).

## 8. Positive products, finite certificates, and model scope

For the displayed canonical product with \(\theta_j\ge0\) and \(\sum_j\theta_j<\infty\), a sufficiently small source disk permits absolute summation of the logarithmic series. Its normalized higher cumulants are the positive power sums \(p_k=\sum_j\theta_j^k\), \(k\ge2\). The quadratic form of its Hankel matrix is exactly the sum of squares with weights \(\theta_j^2\). The sums are finite because the summable nonnegative sequence is bounded and square-summable. Positive semidefiniteness, and hence nonnegative leading determinants, follows directly.

The physical scaling of a size \(m\) radial determinant is \((2q)^{-m(m+1)}\): factor \((2q)^{-(i+1)}\) from row \(i\) and the same from column \(i\). Its largest coefficient index is \(2m\), so it uses physical cumulants only through order \(4m\). A negative determinant at \(m=k+2\) is therefore the advertised finite certificate for every parameter in \((2k,2k+2)\), independent of positive \(q\). Separate alternating cumulant signs do not enforce Hankel positivity.

No converse representation theorem is necessary. The canonical-product implication is proved in one direction, while the full imaginary-axis classification was already proved through the independent entire-function argument. This avoids a hidden assumption that arbitrary imaginary-axis zero sets automatically have the stated nonnegative summable product.

The application to the actual one-site GC and PT reductions is exact. The principal lattice precision retains \(d=6\beta_c\). For a one-site set, \(g=1/d\), so the GC coefficient is \(q(t)=d+t\), and the PT coefficient is
\(q(t)=d+t+(d-1)t/(1+t)>0\). Because the scalar classification holds for every positive \(q\), both paths have the property exactly at the even integers. This defeats a general finite-volume continuous-parameter preservation rule. It does not determine the zero set at the original interacting critical coupling on growing cubes.

The RM cross-reference has the correct different scope. Its even-integer matching identity and positive-half-plane source theorem concern continuous fields, and its signed-source example explicitly prevents extension to arbitrary signed sources. RZ's scalar theorem neither derives nor assumes that multivariate result. Neither theorem is assigned to the sign marginal after radial averaging. The references to endpoint estimates and to RC identify continuation tasks; they are not premises that upgrade the finite scalar classification to the original full target.

## 9. Independent source check and finite checker review

The reviewer freshly consulted the following official NIST pages on 2026-10-09, in addition to reconstructing the formulas above:

- [DLMF §13.2](https://dlmf.nist.gov/13.2): the equation, ordinary series, ordinary/regularized conversion, and transformation 13.2.39 with their displayed notation.
- [DLMF §13.4](https://dlmf.nist.gov/13.4): formula 13.4.1 and its two real-part hypotheses. It is the regularized function; multiplying by \(\Gamma(d)\) gives the ordinary normalization in RZ7.
- [DLMF §13.9(i)](https://dlmf.nist.gov/13.9): the opening general zero statement and 13.9.1–13.9.7 for the stated classical attribution and parameter comparison. No asymptotic formula or exact zero count is used as a proof premise here.

The manuscript's account of those conventions is correct. The original historical papers were not read or adopted by this reviewer. No historical novelty claim is certified. The handoff distinguishes the author's successful HTML reading from its failed formula-endpoint requests; there is no missing special-function premise in the proofs.

The checker was read statically together with its complete saved JSON; it was **not rerun**. Its polynomial arithmetic uses exact `Fraction` values, and determinants are expanded by the permutation definition. The Gamma-to-cumulant recurrence is implemented independently of the Riccati recurrence. The reflection is checked by direct multiplication of power series, and the explicit physical eighth-order determinant is compared separately. The saved script hash matches the independently hashed source.

The reported counts follow from the actual loops: five full polynomial determinant equalities; \(2\sum_{m=1}^5m=30\) rank-root values; four sizes times three interval points giving 12 negativities; five sizes times three integers giving 15 positivities; eight parameters times two scales times nine cumulant indices giving 144 comparisons; six reflection parameters times thirteen coefficients giving 78 checks; and sixteen explicit eighth-order identities. Maximum determinant size five and maximum cumulant order twenty are correctly recorded.

Those finite checks support fragile algebraic normalization. They do not prove the all-order determinant theorem, the complex classification, weak-coupling persistence, or any infinite-volume limit. The first three have complete written proofs inspected above. The original critical scaling-limit target is still open. No concrete remaining algebraic uncertainty required a rerun or an additional numerical zero search.

## 10. Final disposition

The complete frozen RZ1–RZ26 manuscript passes independent review with no requested correction. The exact scope is the scalar radial law for all \(t\ge0,q>0\), its fixed-graph weak-ferromagnetic continuation near independence, its compact zero-escape statement, and the all-order formal/physical Hankel hierarchy. The formal negative parameters are not probability laws; the first variance index is excluded from the power-sum normalization; and the all-order conclusion does not rest on finite test extrapolation.

No author file, checker output, old proof, other-unit file, repository state, or forum content was modified. This review file is the only new artifact written for the review assignment. No new proof contribution has been inserted into RZ under the label of an independent review.
