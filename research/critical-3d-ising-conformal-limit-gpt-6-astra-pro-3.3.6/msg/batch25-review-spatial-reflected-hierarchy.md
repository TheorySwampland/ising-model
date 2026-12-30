# Independent review of the fixed spatial reflected hierarchy

Date: 2026-10-12 UTC. Unit under review: Ising 3.3.6.
Reviewer: /root/peer_survey_recent. Review identifier: RHR25.

## Verdict and independence

**PASS. Mandatory corrections: 0.**

The complete frozen manuscript, all four repository source manuscripts, the complete source ledger and manifest, and the author freeze record were read. Every assertion RH1–28 and its stated scope was checked. The reviewer independently recomputed the positive heat-kernel difference, the actual ordered-edge strip, the uniform occupation comparison, the same-covariance peak and valley limits, and the law-level Gaussian and sign transfers. The result proved is an auxiliary spatial insufficiency theorem for the explicitly enumerated inputs. It is not an actual-model Ising lower bound or a solution of the original conformal-limit problem.

The reviewer did not propose the hierarchy, the strip mechanism, the reflected estimate, or any part of this manuscript. The two developers are /root and /root/conformal_os_bridge. The reviewer separately authored the Gaussian-source domain manuscript proposed for the same research batch; that manuscript is not a premise of RH, and this review does not review it. Prior review work on other manuscripts does not count as the present review. No source-review label was used in place of checking the arguments.

No frozen author input, repository file, other unit, or Forum item was modified. Reviewer output is confined to reflected-hierarchy-review/. There was no mathematical program, enumeration, numerical estimate, simulation, fit, or scan. Python was used through uv run only to compare bytes and compute file identities.

## RHR1. Exact frozen identity and independently checked sources

The verdict binds the following author inputs in reflected-hierarchy-investigation/:

| File | Bytes / LF | SHA256 |
|---|---:|---|
| spatial-hierarchy-reflected-boundary.md | 29208 / 442 | 05a19695dbb7ea67b34bd47ec0bbcbeda8bb8acb3a5d38838c467ddafa1121f9 |
| source-ledger.md | 8620 / 63 | 76182be1711ab4363be12c049c84f58fec9bf7c7200a90c039d35a154f79f197 |
| source-manifest.json | 4213 / 92 | cc87bc2c4a0fe179ef80b0c1ad3a1bc28269e8e89a16fcaae799fbc280a4a81b |
| freeze.json | 1907 / 48 | c46ed1621477d3a4114b220c3674d9e4d8fc5df45edb9941ca6c52c80148682e |

The manuscript's Git blob computed from its exact bytes is bf16196fb19e02fa97240cf058cc056be4ea5622. The final source-ledger link is already the intended publication-relative path, ../input/batch25-reflected-hierarchy-ledger.md. No mathematical conclusion is inferred from that destination or its future publication.

Each repository source was independently fetched with the GitHub connector at its immutable commit. The connector-returned blob, the locally recomputed canonical Git blob, and the author's source copy agree in every case. Reviewer copies are in canonical-sources/. These are exact canonical UTF-8 bytes, including their existing final LF; no extra terminal LF was added.

| Source and complete reading scope | Commit | Canonical Git blob | Bytes / LF | SHA256 |
|---|---|---|---:|---|
| [RF], Sections 1–7, RF1–RF21 and provenance | 7ba29d5ef91d706ed84c3a845880e4b312dd9a67 | df044e200fd35380c63274fa5fb520b822b7a199 | 13335 / 278 | f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08 |
| [SC], Sections 1–9, SC1–SC25 and limitations | 7ba29d5ef91d706ed84c3a845880e4b312dd9a67 | b8f5eacc2a47ce978b6407e3f00adc01cdd7f63e | 21185 / 358 | c3a9502492ebb10e460d7c9f3c356f196af4f7dfa7e0f8add6e68aae26ef2b21 |
| [HS], Sections 1–7, HS1–HS18 | 2a9b9ecdc6beac08f1381fe39676c4357a057a30 | 8a23ea07903d39eade6b06b5e652b42b88d74487 | 9465 / 205 | 893bbaded221639de7f71d4294482dff872578713b974270ed9e13804c24e1e7 |
| [RM], complete manuscript, equations (1)–(16) and limitations | 7ba29d5ef91d706ed84c3a845880e4b312dd9a67 | a5bf0eb4a3ad38b1835aa7789ff63db8a3090be2 | 9384 / 213 | a50fc30b53ce31cb942e0f327f472ebdea4bcc6425556116ba7a3a836d80e347 |

The precise repository paths are in the source links below and in canonical-audit.json. This verifies the four named source identities; it is not a repository-wide source search or a literature-wide priority determination.

The [DCP] primary HTML v2 was directly opened. The reading covered its title and authors, Definition 1.1 and the critical sharp-length note, the cube/reflection convention, Theorem 1.2 with (1.12), Theorem 1.3, and its displayed proof through (1.19). The complete paper, its full current proof, and its Griffiths–Simon extension were not read for this review. The adopted purpose is to verify the comparison geometry and theorem quantifiers. No DCP theorem is applied to the constructed law.

The actual-model Hardy equivalence upstream of RF and the arbitrary-tangent theorem upstream of RM are not premises of RH. Those upstream manuscripts were not newly audited here. Their omission is consistent with the frozen source ledger.

## RHR2. Fixed model of the construction and its quantifiers: RH1–4

The Laplacian normalization is internally consistent. The one-coordinate heat kernel has transform exp[-2t(1-cos k)], so its threefold product has transform exp[-t lambda(k)] and the mass damping is exp[-m²t]. Integrating gives precisely the resolvent in RH1, with inverse Fourier factor (2 pi)^(-3).

The weights, masses, and normalization are selected once, before any observation radius:

\[
w_{j+1}=w_j^3,\qquad L_j=w_j^{-4},\qquad m_j=L_j^{-1}.
\]

The ratio w_{j+1}/w_j is at most 1/4, which gives 1/2 <= W <= 2/3. In particular, the countable mixture has a finite positive weight independent of the scale later chosen. The integer facts used later are exact: L_0=16, every L_j is divisible by four, and N_j=w_j^{-5} is an integer.

The definition RH3 has both endpoints in the closed cube and uses ordered nearest-neighbor pairs. The reflection coordinate is 2R-x_1. Therefore the second factor is exactly q_H(2(R-y_1)); its value at y_1=R is the onsite value one. The first difference vanishes at x_1=R. There is no omitted zero-distance singularity or convention change.

RH4 is a statement about one fixed covariance G, and later one fixed sign field. The constants are permitted to depend on that covariance, but not on R or the selected interval index j. The proof will give two diverging sequences within this same field. It does not switch between covariances to produce the limsup and liminf.

The text distinguishes the geometric numerical functional from the physical hypotheses that produce it in the actual Ising model. A single positive prefactor beta_* can be incorporated in a fixed constant, but this does not provide a temperature family, a sharp-length inequality for that family, or a Gibbs law. This qualification is explicit and essential; the manuscript respects it throughout.

## RHR3. Uniform heat-kernel lower bound and exact recurrence: RH5–7

The Fourier absolute-value bound gives p_t(n) <= p_t(0). The elementary cosine lower bound on [-pi,pi] then gives the uniform upper estimate C(1+t)^(-1/2). Positivity follows directly from the Poisson convolution.

The lower estimate in RH5 is fully supplied, rather than invoked with a hidden mass-dependent constant. For t>=1, the Poisson mode u=floor(t) has probability at least 1/(8 sqrt(t)): Chebyshev gives mass at least 3/4 in an interval containing at most 6 sqrt(t) integers. When t is an integer there may be two modes; floor(t) is still a valid mode, so that endpoint causes no problem.

For |k-t|<=B sqrt(t) and t>=4B², each upward product is bounded below using factors (1+B/sqrt(t))^(-1). Each downward product is bounded below using 1-B/sqrt(t). There are at most B sqrt(t)+1 factors. The stated logarithm inequalities give a strictly positive constant depending only on B. This works on both sides of the mode.

For t>=max(16,4(A+1)²), the retained interval for ell has at least sqrt(t)/4 integers; both ell and ell+n lie within (A+1)sqrt(t) of t. Each product contributes at least a constant times t^(-1), giving the required t^(-1/2) after summation. Negative n follows by symmetry. On the remaining compact time interval, the ell=0 term is bounded below by exp(-2T_A)/M_A!: t>=1 and 0<=|n|<=M_A are enough. This also covers A=0. Thus the constant c_A is uniform over all times and integers in the stated range.

For RH6, integrate the derivative of exp[-2t(1-cos u)] sin(nu). The sine vanishes at both integration endpoints. The product-to-sum identity yields

\[
t[p_t(n-1)-p_t(n+1)]=n\,p_t(n).
\]

The factor is n/t, not n/(2t). The generator convention in RH1 and the Poisson means in RH5 agree with this coefficient.

For RH7, retain t in [r²,2r²], with r>=1 and mr<=1. Each of the three coordinate factors is at least c/r, the damping at least exp(-2), and the interval length r². The resulting c/r is uniform in r,m,x in the stated domain. The use of a closed cube and the case r=1 are both covered.

## RHR4. Exact lattice reflected gradient: RH8

The parity telescope is exact:

\[
p_t(R-k)-p_t(R+k)
 =\sum_{a=0}^{k-1}[p_t(R-k+2a)-p_t(R-k+2a+2)].
\]

Applying RH6 gives the displayed sum in the manuscript, whose indices run from R-k+1 to R+k-1 in steps of two. All indices are positive under 1<=k<=R/2; every summand is nonnegative for every t>0. It is therefore legitimate to discard the time integral outside [R²,2R²].

Within that interval the recurrence index lies in [R/2,3R/2]. The index divided by t is at least a constant times R^(-1), and RH5 supplies a further factor R^(-1). Each recurrence term is consequently at least c/R². Each transverse factor is at least c/R, while exp(-m²t)>=exp(-2). Summing k terms and integrating an interval of length R² gives c k/R².

This proves a lower bound on the exact lattice difference. It neither subtracts two separate Green asymptotics nor assumes positivity of an off-axis scalar spectral measure. The positivity before integration is the decisive justification for the retained interval. The strict and non-strict endpoints in RH8 are all compatible with the proof.

## RHR5. Normalization, real MMS, covariance RP, and Fourier scope: RH9–13

The uniform diagonal upper bound is integrable in dimension three. For m<=1, the no-jump event on [0,1] bounds the integrand below by exp(-7t), and hence the integral below by exp(-7). All masses in RH2 are <=1, so

\[
e^{-7}W\le Z\le CW.
\]

This proves both the convergence and the positive normalization of the mixture. Fubini for the spectral formula is paid by the summed diagonal integrals; the possible infinite value at zero momentum is irrelevant to the integrable spectral density.

The density is positive almost everywhere. A nonzero finite trigonometric polynomial cannot vanish almost everywhere, proving strict finite-set positive definiteness. Combined with symmetry and G(0)=1 this gives G(x)<1 for x!=0; entrywise positivity has already been established from the heat kernels.

The needed log-concavity and MMS proof is explicitly credited to SC and is restated with sufficient content. The Poisson sequence and its reflection are log-concave without internal zeros. The order-two Toeplitz minors and Cauchy–Binet argument preserve this under convolution; finite intermediate sums followed by increasing limits justify the infinite sum. Symmetry then gives coordinate decrease. Comparing successive ratios yields p_t(a)p_t(b)>=p_t(a+b)p_t(0). Two applications give the lower norm comparison, and coordinate decrease gives the upper comparison. Positive time and mass mixtures preserve these pointwise inequalities.

The resulting coordinate monotonicity is stronger than merely comparing the two norms. It proves that every mass term of G(x)-G(R_R x) is nonnegative when x_1<=R, since |2R-x_1|>=|x_1|. Thus both discarded edges and discarded first-difference mass components used in the later lower bound have the required sign.

The one-dimensional resolvent coefficient RH11 has the correct prefactor. The root r_D in (0,1) satisfies r_D+r_D^(-1)=D+2, and the geometric Fourier series gives r_D^|n|/sqrt[D(D+4)]. For site reflection, the cross coordinate has length x_1+y_1; for bond reflection it has length x_1+y_1+1. This yields exactly the Gram form RH12 and its additional factor r_D in the bond case. Summing the positive forms is allowed by the finite diagonal normalization. Plane translations and coordinate symmetries give all asserted coordinate site and bond reflections. Law-level RP is verified separately in Section 7.

For the Fourier comparisons, each summand is decreasing in lambda. The cosine addition identity has the correct sign under the stated restriction ||k||_1<=pi. The opposite comparison uses ||k||_infinity and no such extra restriction. Along the axis, differentiating t²/[m²+2(1-cos t)] leaves the sign of

\[
m^2+2(1-\cos t)-t\sin t
 =m^2+4\sin(t/2)\{\sin(t/2)-(t/2)\cos(t/2)\}\ge0.
\]

Positive summation preserves the monotonicity. RH9 supplies the IR bound. The pointwise claims are naturally read away from the possible infinite value at zero; the manuscript explicitly allows that value. No off-axis positive scalar spectral measure is used.

## RHR6. The complete ordered-edge lower bound: RH14–15

For every integer R>=16 there is a unique j with L_j<=R<L_{j+1}. The selected k interval contains integers, including at j=0, since L_j is divisible by four. It obeys 1<=k<=R/2. The chosen first coordinate R-k lies in the cube, and both transverse coordinates, together with the +e_2 displacement, remain within the cube. The number of transverse choices is bounded below by cR² uniformly for R>=16.

The first factor retains mass j+1, for which m_{j+1}R<1, and RH8 gives c Z^(-1) w_{j+1} k/R². The second factor is exactly G(2ke_1), because y_1=x_1. Retaining mass j and applying RH7 at r=L_j gives c Z^(-1)w_j/L_j, since 2k<=L_j.

These two retained masses may differ: RH3 is a product of positive mass sums, so retaining this particular cross term is valid. Every other first-difference mass term is nonnegative, and every discarded ordered edge has a nonnegative product. The proof is therefore a lower estimate on the full native functional, not a comparison with a modified graph or a radial surrogate.

The retained strip has at least L_j/4 values of k with k>=L_j/4. Its contribution is at least

\[
\frac{c}{Z^2}w_{j+1}w_j
 \left(R^2\right)\frac{1}{R^2L_j}
 \left(c'L_j^2\right)
 =\frac{c''}{Z^2}w_{j+1}w_jL_j
 =\frac{c''}{Z^2}.
\]

The cancellation w_{j+1}w_jL_j=1 is exact. All constants in the heat estimates, the counting, and Z are uniform in j and R. This is what maintains the bound even deep inside a gap between adjacent mass scales.

For 1<=R<16, the single actual edge 0 to e_2 gives [1-G(2Re_1)]G(2Re_1)>0. The proof of strict finite-set positive definiteness and entrywise positivity supplies this without computing any of those values. The minimum over the finite remaining set of radii is positive. No numerical enumeration is needed.

The onsite convention is retained in the functional. The chosen lower-bound strip need not include every onsite term because all omitted terms have already been shown nonnegative. This distinction is handled correctly.

## RHR7. Uniform occupation comparison and attachment of the scalar hierarchy: RH16–18

For a single resolvent, the total time integral bounds its cube susceptibility by L². The other upper estimate uses

\[
\mathbb P(X_t\in\Lambda_R)
 \le\min\{1,CR^3(1+t)^{-3/2}\}.
\]

Integrating up to R² and then the tail gives CR², uniformly in L. Combining the two bounds gives C min(R²,L²).

For the lower estimate, r=min(R,L) is a positive integer. The retained time interval [r²,2r²] lies where mass damping is bounded below. At each of order r³ sites of Lambda_r, RH5 gives probability at least c/r³. Thus the probability of Lambda_r is bounded below uniformly, and integration gives c r². This covers r=1, avoiding an unstated large-scale-only restriction.

Tonelli gives RH17 with a single pair of constants independent of all masses and observation scales. For R>=1, floor(R)>=R/2; replacing R by floor(R) changes each min(R²,L_i²) by a factor between 1/4 and one. The real-radius extension is therefore uniform.

The scale sum is precisely the one already in HS. For L_j<=R<L_{j+1}, the first j+1 summands have saturated and the remaining summands have not. The head is comparable to w_j^(-7), and the tail weight is comparable to w_j^3, with uniform constants. Therefore

\[
\chi_G(R)\asymp w_j^{-7}+w_j^3R^2.
\]

The manuscript gives HS the correct credit for the weight choices and scalar bookkeeping. The additional statement here is the uniform attachment to an actual spatial lattice kernel through RH16 and the reflected estimate from RHR6; neither was proved by the scalar profile alone.

## RHR8. Same-field peaks, valleys, strict growth, and sliding bound: RH19–21

At R=L_j=w_j^(-4), the head term is w_j^(-7) and the tail term is w_j^(-5). The first dominates, so chi_G(L_j)/L_j^(3/2) is comparable to w_j^(-1), tending to infinity.

At N_j=w_j^(-5), which satisfies L_j<N_j<L_{j+1}, both terms are w_j^(-7). Consequently

\[
\frac{\chi_G(N_j)}{N_j^{3/2}}
 \asymp w_j^{1/2}=N_j^{-1/10}\longrightarrow0.
\]

Both subsequences use exactly the same covariance and fixed constants. Since chi_G is positive, these subsequences establish the asserted limsup infinity and liminf zero over all real radii. Multiplying the valley ratio by any fixed power of log(2+N_j) still tends to zero; this justifies the stated failure of every eventual lower bound with only a fixed logarithmic loss.

For the all-scale 4/3 statement, write R=u w_j^(-5). Dividing the two terms in RH18 by R^(4/3) yields

\[
w_j^{-1/3}(u^{-4/3}+u^{2/3}).
\]

The parenthesis has a strictly positive infimum for u>0. Since the interval index j tends to infinity with R, this gives an all-scale divergent ratio, not merely a subsequence lower bound.

The upper exponent 7/4 is also correct term by term. The head is at most R^(7/4) because R>=w_j^(-4). The tail is at most R^(7/4) because w_j^3 R^(1/4)<=1 on R<L_{j+1}=w_j^(-12). Finitely many bounded radii can be absorbed in one constant.

Each min(R²,L_i²) obeys the exact exponent-two sliding inequality; RH17 then transfers it with a fixed multiplicative constant to chi_G. The argument does not claim an exact constant one for the finite-lattice susceptibility. This is different from the asymptotic fixed-ratio result discussed in RM.

## RHR9. Pointwise bounds and all-scale bubble growth: RH22–23

The lower MMS comparison on the order n³ points with l1 norm at most n gives q(n)<=C chi_G(n)/n³. Using RH21 and upper MMS gives G(x)<=C(1+||x||_infinity)^(-5/4).

For the lower pointwise bound at r=||x||_infinity>=16, choose the interval L_j<=r<L_{j+1}. Retaining mass j+1 in RH7 at scale r gives G(x)>=c w_j^3/r. The elementary inequality w_j^3 r>=w_j^3L_j=w_j^(-1)>=2 implies the stated c/r² bound. Strict positivity covers the finite set of smaller sites. The shell count makes G³ summable, because n² n^(-15/4)=n^(-7/4). The stronger upper pointwise decay also implies rG(x)->0.

For the bubble at L_j, retain mass j throughout Lambda_{L_j}. Its covariance contribution is at least c w_j/L_j at every such site. Squaring and summing order L_j³ sites gives c w_j²L_j=c w_j^(-2). On every interval L_j<=R<L_{j+1}, bubble monotonicity gives this same lower bound while log(2+R)<=C log(w_j^(-1)). Thus B_G(R)/log(2+R) tends to infinity at all scales. No upper estimate for the reflected functional is needed for this conclusion, and none is claimed.

## RHR10. Gaussian law, association, and the sign covariance: RH24–27

Strict positive definiteness supplies consistent nonsingular finite Gaussian laws and hence the stationary Gaussian field. The covariance RP form gives a positive semidefinite reflected cross-covariance B on any finite positive-half-space set. For characters, the reflected expectation is exactly RH24, including the two marginal factors and the positive cross term a^T B b.

The exponential kernel exp(a^T B b) is positive definite: its power series is a positive sum of tensor-power Gram kernels. Diagonal multiplication preserves positivity. Character combinations are dense in finite-dimensional Gaussian L²: an orthogonal L² function defines a finite signed measure with zero Fourier transform and hence is zero. The reflected form is continuous by Cauchy–Schwarz, since reflection preserves the marginal law. This proves law-level RP for all bounded cylinder observables. The argument remains valid when some sites lie on a site-reflection plane; the joint reflected Gaussian vector may then be degenerate, but neither the character identity nor the L² extension assumes its nonsingularity.

For association, the interpolation Y=tX+sqrt(1-t²)X' has fixed covariance C and cross-covariance tC. Differentiating the expectation gives exactly one sum C_ij E[(partial_i f)(partial_j g)]: the two cross blocks cancel the usual covariance-derivative factor 1/2. Since all C_ij are nonnegative, the derivative is nonnegative for smooth increasing functions. Integrating up to t<1 and passing to the endpoint, then smoothing bounded increasing functions, gives association. No full GKS hierarchy follows from that argument, and none is asserted.

The coordinatewise sign map is increasing and commutes with the reflections. It therefore preserves association and law-level RP. The nonsingular finite Gaussian density is strictly positive, so each finite orthant has positive probability. This is full finite-pattern support, with no claimed uniform lower bound on conditional probabilities.

The arcsine formula has the correct normalization, and u<=arcsin(u)<=pi u/2 on [0,1] gives

\[
(2/\pi)G(x)\le S(x)\le G(x).
\]

This transfers the susceptibility and bubble comparisons and all the proved real-space limits. Increasing arcsine transfers the real MMS comparisons and coordinate decrease.

For the native reflected functional, RH10 gives 0<=G(R_R x)<=G(x)<=1. The bound arcsin(u)-arcsin(v)>=u-v therefore applies to every first difference; the second factor is at least (2/pi) times its Gaussian counterpart. Multiplying yields RH27 with factor (2/pi)² on the complete ordered sum. This includes the onsite value correctly: the factor there is exactly S(0)=1, and the lower comparison remains valid.

## RHR11. The exact Fourier boundary for the sign field: RH28

The ratio [arcsin(u)-u]/u³ is bounded on [0,1], using its continuous extension at zero. Hence E(x)=S(x)-(2/pi)G(x) satisfies 0<=E(x)<=C G(x)³ and is summable by RH22. Its Fourier transform is bounded.

The signed density (2/pi)h_G+Ehat has the Fourier coefficients of the covariance S. Uniqueness of Fourier coefficients for finite measures identifies it with the positive spectral measure of S, so the density is nonnegative almost everywhere. Its upper bound is (2/pi)C/lambda+||Ehat||_infinity; since lambda<=12, the bounded term is absorbed into C'/lambda. This proves the stated Fourier IR bound.

A bounded perturbation of a positive density does not in general preserve its coordinate or axial monotonicities. RH explicitly reserves those exact Fourier claims for G and does not transfer them to S. The statement and source ledger are consistent on this point.

## RHR12. Contribution, source credit, and unresolved boundary

The review finds the distinction among the three predecessor roles accurate. RF supplies the physical native geometry and the distinction between a constant functional bound and a bubble fraction; its actual-model equivalence is not invoked for the auxiliary law. SC already supplies the massive-resolvent RP calculation, the heat-kernel MMS method, Gaussian association and reflection positivity, the sign transformation, and a spatial endpoint calibration. HS supplies the single fixed hierarchy and its scalar peaks/valleys. RH's additional argument is the mass- and scale-uniform spatial realization and the exact positive lattice reflected strip that survives the gaps between adjacent masses.

RM was read in full for scope and deduplication. Its physical-model conclusions depend on its upstream arbitrary-tangent theorem, which this review does not independently certify or use. Its continuum mass representation alone is not a proof of the specific lattice difference RH8. The distinction between its asymptotic constant-one scale comparison and the fixed-constant finite-scale statement RH21 is expressly retained.

The resulting insufficiency claim has the right logical form: one actual spatial Gaussian covariance, and a separately specified bounded associated sign law, satisfy their enumerated properties yet have vanishing normalized susceptibility along one sequence. The geometric functional has a positive lower bound at every integer radius for both. This rules out deriving an eventual R^(3/2) susceptibility floor from precisely those listed constraints alone.

The manuscript does not assert that either construction has the nearest-neighbor Ising Gibbs specification, a random-current switching representation, full GKS, uniform conditional finite energy, or a temperature-dependent sharpness family. It also does not assert that the list exhausts the available physical information. A scalar numerical consequence cannot supply those omitted structures. Consequently this is not a counterexample to a proposed theorem about the actual critical Ising model.

No actual critical Binder floor, higher-point limit, uniform Ward closure, non-Gaussian continuum limit, or conformal covariance is paid by RH. The manuscript's explicit statement that the original target remains unresolved is correct.

## Final disposition

All proof and scope checks above pass on the frozen bytes specified in RHR1. No correction is required before integration. The distinctions already written into the manuscript concerning the auxiliary model, fixed temperature prefactor, sign-law Fourier scope, same-field quantifiers, and source adoption must remain part of any report of this result.

The companion review-receipt.json records the final review identity, canonical source audit, complete read scopes, author-input identity checks, and absence of mathematical computation. It is a receipt for this review, not an additional independent vote.

[RF]: https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-spatial-reflected-flux.md
[SC]: https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-spatial-spectral-endpoint.md
[HS]: https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch23-fixed-hierarchy.md
[RM]: https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md
[DCP]: https://arxiv.org/html/2404.05700v2
