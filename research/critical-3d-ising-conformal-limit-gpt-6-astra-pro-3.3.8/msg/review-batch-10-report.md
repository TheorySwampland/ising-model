# Complete nonauthor review of the batch-10 synthesis

Unit **Ising 3.3.8**. Reviewer: **amplitude10**.
Report author: **root / Lacia**. Date: 2026-10-09 UTC.

**Verdict: PASS for the complete report, including the two new combination
corollaries B10-A and B10-B. No mathematical revision is required.**
The exact frozen report is identified below. Its four branch summaries
preserve the hypotheses of the accepted originals. Both combination
proofs are valid on the original critical state, with the normalization
and observation conventions stated in the report.

The complete fixed-power, full-sequence, non-Gaussian conformal-limit
problem remains unproved and unrefuted. This review does not convert a
positive response or a degeneration criterion into the missing positive
floor, signed scale cancellation, or unique field law.

## 1. Reviewed object, independence, and reading scope

The complete accepted object is [batch-10.md](../output/batch-10.md):

- **23,967 bytes / 610 LF**;
- SHA256 b7bd949ebe9265eb33ebd41facbf715b92ec5f6279e137dacbe53ec80b0df1f5;
- Git blob defb34d4df9db1183e641788fe348e1da550bc38.

It was read without truncation in direct ranges 1–220, 221–440 and
441–610. The displayed object identity agrees with the author's freeze.
The review leaves that report and all four branch originals unchanged.

The reviewer authored AR10 and completed the separate nonauthor review
of CT10. AR10 froze before either cross-review began. The reviewer read
and accepted contact10's complete 464-LF AR review. This synthesis review
therefore **adds no independent vote for AR10**, nor a second vote for the
reviewer's earlier CT review. The accepted original review pairing remains
AR by contact10, SV by root, QS by velocity10, and CT by amplitude10.

Root supplied the proposed combination statements as the review
assignment, then froze the report before this review began. The reviewer
did not supply either combined proof to the report author before that
freeze. The two short proofs below were reconstructed after reading the
frozen report and the actual adopted manuscripts.

For this synthesis review the complete SV and QS manuscripts, their
complete formal reviews, and both complete author logs were read. AR and
CT had already been read completely for the original authorship and
formal CT audit; their accepted identities and relevant combination
passages were checked again for this new use. Actual objects are:

| Branch | Main: bytes / LF; SHA256; Git blob | Complete formal review: bytes / LF; SHA256; Git blob |
| --- | --- | --- |
| AR | 33,090 / 906; 5b910235a8cd0ea70b8bd33c7e6f67036c758f6d186e8676e32624d7e06c890e; 15b983207ac571bf6d91a312ae5fc3789bf74dfa | 23,094 / 464; 970502be07585c0c3d5ede2e91cb596a91ec5b2abd174bfb5f5b4f56862d24ef; 3068dbf862739997c5efdd95906ca994a095e714 |
| SV | 26,808 / 716; d929516892aa286ce51000cb27b948a186c1b8eb1c95b738f9e28c96619630c5; e4727465f17297a44c7da54300925ba40af78c83 | 16,531 / 355; 19a52e9709fd1b1a7c12d38a462aa954790b07bca75942011cc415d241977231; 5756d72f17a82ee4e0a53948a17e64e8d31df657 |
| QS | 25,648 / 776; b0b7c50cd69d7bf980f16c97648479b83ac511d83953246e9c68311af096a0de; 7b7088289a94f80ac0bc176a9a268cc113105c0c | 24,140 / 525; a427b7df26b3053dd69e798cc940e864b1ccf233bc53ffdd8e42e1ed457e13c2; 3114bc7a41ab04d8bf9d4637905b8d3c202c42e8 |
| CT | 26,267 / 677; b010c63375c4c74828bc2606cf96789927e050fcdfbd731b7dcffe5332fb1626; 67a352fb725d29425c2ae2b9e0b1159e35d4d373 | 22,676 / 445; a42d6601bfcc55353514513180e5b178461e6178a6e8fce3ef5a9ca216ab353d; a3aa4d952ecdc5d5d173f3d90aafae22aa4701f0 |

The links are the four manuscripts and reviews listed in report §1.
The actual complete author-log identities checked are:

| Author log | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [amplitude-attempts-batch-10.md](amplitude-attempts-batch-10.md) | 17,967 / 302 | 5831d5b53f79c7ca678ddd89e40817192509e521a59650e65fd2749091713bd4 | 56ea38b738a66a857fab615c01b4036c083cef22 |
| [velocity-attempts-batch-10.md](velocity-attempts-batch-10.md) | 13,161 / 233 | 876427c45de67648fce6c31c56b06a592fbf0f824ca2854ab13e6e3bff1561f8 | 69f5444257ec92d1208a27e4c3fa8798775894fe |
| [root-attempts-batch-10.md](root-attempts-batch-10.md) | 13,799 / 286 | 245181657cf469b91128c743a9c759e3cc425d225d611ea35f3948101a3fa30a | 848a4ac14c313c222ec690975485b3e3495783f9 |
| [contact-attempts-batch-10.md](contact-attempts-batch-10.md) | 15,886 / 303 | b09cbb358f54d2462f849373e6cb5a8f6432653655eaf9e4c83b579147b102d7 | 9e88b98f9f703f2c341e086af8a1019c24b35180 |

Reading an accepted branch and its full review verifies the synthesis's
use of that branch; it is not a claim to have freshly read every historical
ancestor or every peer source named by another reviewer.

## 2. Original problem and normalization audit

Repository AGENTS.md and the three task inputs were completely read at
the start of this batch. For this report audit the full ENTRY.md,
input/problem.md and input/README.md were directly read again. The exact
input identities are unchanged:

| Input | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| ENTRY.md | 5,816 / 67 | 471b2d52640ec38dbb82e64e6c6eefd8a5f4031ec5de36b70b9b58c6d0868b0e | c411bc3b5a7f939a50d693eaf7897f673f6dc794 |
| input/problem.md | 2,354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 2,334 / 23 | 0bfd120b79892c607e5faab144f4ba86888522cf0c81abeeaf0bad13ec1c9238 | ae0f26ac702bcf51efb3c8ceb0fb68e19135efc8 |

The report keeps the prescribed infinite-volume free, zero-field,
unit-coupling nearest-neighbor critical Ising state on Z³. Magnetic
tilts, positive-source root coordinates, and record experiments are
constructed from that one state. A comparison at independent spins is
explicitly marked as a different model, and does not count as a
counterexample to the prescribed critical problem.

The target has one existential exponent in (1/2,1) and one fixed positive
constant, with no additional scale-dependent slowly varying factor.
Every real mesh tends to zero without extracting a subsequence. The
strong S′ law and every fixed finite real Schwartz mixed moment, a
non-Gaussian witness, full scalar OS including clustering, Euclidean
invariance and reflection positivity, smooth separated Schwinger kernels,
the exact normalized two-point function, and the finite-image domain
of every Möbius transformation all remain obligations. In particular
special conformal transformations have not been dropped.

The source standard deviation A_c(L), the fixed-reference standard
deviation Γ_L, and QS's own-source inverse standard deviation b are
diagnostic quantities. Comparability A_c(L)≈Γ_L does not give convergence
of their ratio, a fixed power for either, or a field limit. The report
states this distinction before using either normalizer.

No part of the report's successful scalar or source-experiment statements
is presented as a solution of the full target. Its proposed next estimates
address exactly the still unpaid signed amplitude primitive and
nondegeneration/selection problem.

## 3. AR summary: source geometry, actual records, and the endpoint

The report's B10.1 is the finite, arbitrary-cardinality block Gram bound
from AR13. Each diagonal block is diag(1,s_j), with s_j bounded above
and below at every sufficiently large real scale. The off-diagonal Y/Z
blocks have a summable half-power overlap envelope when the bands are
sufficiently separated. The operator constants consequently do not grow
with the number of bands. No independence, stationarity in log scale,
or differentiability of an uncontrolled all-ratio lattice remainder is
being assumed.

The half-power Y/Y overlap is credited to unit 3.3.2's SG3. The new AR
use is its joint Y/Z envelope and the positive within-band scale response
in a uniformly conditioned family. The credited earlier result is not
relabelled as a new decay exponent.

B10.2 uses a **global** ℓ² amplitude ball, not a bound on each coordinate
allowing total amplitude to diverge. On that ball the positive lower
covariance follows from spin reversal and an independent-copy argument,
while the upper bound uses DSS entrywise with absolute coefficients and
the positive envelope. It does not assert an upper covariance Loewner
order for arbitrary signed sources.

The physical scale score contains its magnetic amplitude. Hence a
zero-amplitude scale has zero physical Fisher information. Profiling the
other amplitudes and scales preserves the current θ_j² order because the
whole relevant matrix is uniformly conditioned. The ℓ² infinite extension
is separately defined by an original-space L² random variable and L¹
density limits; it does not pretend the resulting deterministic source is
necessarily in lattice ℓ¹.

For B10.3 each same-band contrast is first normalized by its own positive
quadratic size q_j. Its pointwise wider-Gaussian envelope is uniform even
as the contrast tends to zero arbitrarily fast. Thus the record loss is
relative to Σq_j, not an absolute small lattice error subtracted from an
arbitrarily smaller signal. The zero contrast is handled separately by
identity of the two source laws.

The underlying record samples original locations from fixed polynomial
envelopes. It contains locations and their original answers, with repeats
returning the same spin. Giving the full configuration makes the sampled
locations independent, but does not make the Ising spins independent.
The entropy calculation uses the true observed marginal; its auxiliary
exponential estimator is only a proof device.

The query sum in B10.4 follows from the single all-ratio inequality
ν(L)/ν(M)≤CL/M followed by a geometric sum. The constant is not
multiplied once at every intervening scale. The positive lower bound for
ν pays the ceilings. A sufficiently large fixed K preserves distance and
Fisher order; a fixed K is not said to reconstruct an entire field with
vanishing error.

For B10.5 the old nuisance covariance vector has squared norm at most
Ce^−g, and the old nuisance Gram has a bounded inverse. The observation
residual matrix E is positive semidefinite. Its off-diagonal block obeys
the essential estimate

\[
 \|E_{N0}\|^2\le E_{00}\|E_{NN}\|_{\mathrm{op}}
 \le C\epsilon_{\mathrm{current}}\epsilon_0.
\]

Inserting the actual residual blocks in the same Schur complement gives
the reported loss Ce^−g+Cε_current. Summing one error per old nuisance
would lose this conclusion and is not the argument used.

The physical zero-strength interpretation is taken at each fixed finite
past collection: give the past amplitudes nonzero fixed multiples of a
common small strength, profile before taking its limit, and divide the
current information by its squared strength. The old scale directions
then remain in the nuisance span. There is no interchange of this limit
with growing cardinality or an infinite time integral.

AR37–AR40 give one genuinely nested finite record. The target bands cover
all large real L. The profiled past uses separated indices and a growing
logarithmic guard; it is not every densely spaced old scale. Counts
N_k=ceil(Kν(R_k)(1+k)^p), p>1, give a summable current error, a
summable covariance-to-past error, and total count
O(L^{5/3}(log L)^p)=o(L³). Extra queries beyond the selected past only
decrease the residual matrix.

For completeness the endpoint in B10.8 is mathematically necessary.
Writing b(t)=log A_c(e^t)−κ_amp t and k_c=b'+κ_amp, the exact
identity is

\[
 J(T):=\int_{t_0}^{T}[s_c-(3-\kappa_{\rm amp})]
 =-[b(T)-b(t_0)]+\tfrac12[k_c(T)-k_c(t_0)]
  +\int_{t_0}^{T}e_c,\qquad e_c\in L^1.
\]

If b converges, the actual bounded second derivative implies b'→0.
Conversely convergence of J gives convergence of F=b−b'/2. The bounded
slope rules out the growing homogeneous solution of b'−2b=−2F and
gives

\[
 b(t)=2\int_t^\infty e^{-2(u-t)}F(u)\,du.
\]

This proves convergence of b. The integrable difference s_c−j_hist
then preserves the equivalence. Thus B10.7 is an actual equivalence,
not an assertion that its centered integral converges. No sign, summable
drift, exponent choice, or convergent compact-reference ratio has been
obtained merely from the positive Gram bound. The existing oscillatory
comparison allowed by the two-point inputs is not invalidated.

## 4. SV summary: allocation, exceptional times, and scale propagation

The bare roots retain their ordered indices and multiplicities in the
same positive Gaussian source family. For fixed 0≤w_j≤1, their
weighted functional is monotone in the source and homogeneous of degree
two. A weighted positive increment is bounded by the complete variance
increment. The report does not assume convexity of this functional.

At the common differentiability times, nonnegative root difference
quotients have both coordinate convergence and convergence of their full
sums. Finite-coordinate truncation and the positive remaining mass give
ℓ¹ convergence. This pays simultaneous pairing with every bounded root
weight, including weights chosen after fixing the time and then frozen.
It avoids an uncountable exceptional-set error or a missing infinite
root tail. The physical Gaussian increment and its positive linearization
differ by a covariance-paid O(h²Γ_L²) error.

For the upper half of B10.9, the inequality
d_t≤2R²g_t+e_R gives 4R²m_w from source homogeneity and a
covariance tail Ce^−R²/4. Choosing R² proportional to log(M/m_w)
gives the logarithm; zero mass is handled by R→∞. It is not legitimate
to replace that logarithm by a constant from a pointwise bound on d_t/g_t.

For the lower half, remove the source in a ball of scaled radius ρ.
The original translated convolution row bound and the site count
C(ρL+1)³ give the error C(ρ³+L^−3) after normalization.
Optimizing ρ³ at the available root mass gives the exponent 5/3.
The L^−3 correction remains when the ball can contain one site despite
having radius below one lattice spacing.

The raw b_w inequalities hold on the common derivative set. The report's
subsequent all-real assertion is for Π and Ω: their weak continuity
first extends the integral inequality for continuous f to exceptional
times, and approximation in L¹(Π+Ω) then gives every Borel f in [0,1].
The underlying normalizing masses S_1 and B have uniform upper and
positive lower bounds. This is the legitimate order of quantifiers in
B10.10.

The upper measure inequality gives Ω≪Π at a finite scale and
Π(dΩ/dΠ>u)≤exp(1−u/C), hence a uniform positive exponential
moment. At a joint critical weak limit the lattice correction vanishes,
so both directions of absolute continuity hold. The reverse density h
has Ω∞(h>u)≤Cu^−5/2, giving L^q for q<5/2, not the endpoint.
Neither equality of the measures nor reverse finite-scale domination
without the correction is claimed.

The physical normalized derivative remains

\[
 m_w'=b_w-2k_\Gamma m_w.
\]

Thus the positive allocation does not remove the actual normalization
term. Bounded k_Γ gives an Osgood forward bound and a Gronwall backward
bound. For the first root, the inherited finite-scale floor converts the
relative estimate to B10.11's logarithmic cost. That cost still grows;
it is not a summable Cauchy modulus.

For a fixed ratio window, the two time directions give
sup_window λ_1≤C_b λ_1(L)^{η_b}. The inequalities
12λ_1²≤δ≤6v*λ_1 yield B10.12. The Gaussian comparison at a scale
retains its actual reference-normalized variance, which need not have
one limit throughout the window.

Finally for f_u(λ)=uλ/(1+uλ),

\[
 \Pi_L(\lambda)=\frac{\sum_j\lambda_j^2}{\sum_j\lambda_j}
 =\frac{\delta_L}{6v_L^{\rm src}},
 \qquad
 \Pi_L(f_u)\asymp_u\delta_L.
\]

B10.10 gives B10.13 and therefore the all-real sequential equivalence
between δ→0 and the response deficit tending to zero. It also
equates eventual positive floors, but neither floor is proved. The
Gaussian alternative Π∞=Ω∞=δ_0 remains allowed.

## 5. QS summary: the actual scalar channel and its strong limit

The report uses each fixed positive profile's own variance normalization,
so EX²=1. Its M, A and C_3 are source coefficient sums of order L³,
whereas B²≈L³/χ and B→∞. These are distinct from SV's
reference-normalized source variance.

Given one original spin configuration, independent location sampling
has success probability (1+X/B)/2. Because this probability depends on
the configuration only through X, the binomial kernel remains exact
after conditioning on X alone. Repeated locations do not produce fresh
spin values.

B10.14 is used on the interior |x|<B, with shifts in the binomial
parameter domain, as explicitly specified in QS11. It follows directly
from the binomial theorem. Differentiation twice in each shift gives the
QS13 coefficients 2, 4(N−2), and (N−2)(N−3). On the cutoff support,
its weighted derivative norms are uniform with the displayed powers of
v and the spin-flip exponential factor. The report's following endpoint
payment is essential; the formula is not applied at x=±B.

The exact half spin difference retains the local v_x factor, producing
bar v rather than a falsely constant leading coefficient. Weighted
Cauchy–Schwarz pays the small mixture denominators globally. The weaker
LE33 self-averaging bound is sufficient for its replacement by one.
The second derivative, cutoff tails, cutoff derivatives, and the
B^−2 correction between the formal interior parameter score and the
posterior residual are all present in QS10.

For fixed positive compact noise range this proves B10.15. The direct
Fourier calculation then supplies local uniform kernel and posterior
limits. Its high-latent-value part is paid by the original sub-Gaussian
tail even with the crude lattice mass bound of order B. The limiting
mixture density has an explicit positive lower bound on compact sets,
so the posterior denominator is controlled.

The upgrade to strong L² needs the uniform fourth moment of the
posterior residual and the linear growth of the limiting score. Together
with the actual-record sub-Gaussian tails these give the required global
quadratic tail control. Thus B10.16 is stronger than identifying only a
conditional mean in a weak joint limit. It also gives the exact limiting
second moment. It does not imply all higher moments of Q_N or a statement
about conditioning on the full location record.

The adjacent-count expression B10.17 follows from
pK_x^(N)(k)=(k+1)K_x^(N+1)(k+1)/(N+1). The same source and B
are used at the two counts, but their physical Z grids differ. The
formula uses success indices and is an identity between count laws; it
does not supply those unknown probabilities from one observed record.

When N=o(B⁴) the full QS10 error still vanishes at the same finite
scale, even if v→0. The example N=ceil(B²log(2+L)) has this
property. However the limiting density/score identification in B10.16
requires a positive finite noise limit. QS43 concerns an L-dependent
comparison score, not convergence to a uniquely selected score function.

## 6. CT summary: matching local equations and the known anchor

The complete CT audit already reconstructed CT1–CT40. The report adopts
its final scope-corrected object. The Gaussian secant compactness and
Riemann-sum argument give d_2≈Q/χ_R relatively even for arbitrarily
small gaps; an absolute lattice remainder has not been subtracted from
an arbitrarily smaller contrast.

The tilted local equation uses D_x^h=σ_x−tanh(ℓ_x+h_x) in the
actual μ_h. Its conditional variance and the local secant self-average
with the stated O(R^−1/2) bound. This is a matching-tilt statement,
not the zero-field residual substituted into an unrelated magnetic law.

The report correctly records the only requested CT wording correction:
the two conditional parity KL losses in B10.19 are both evaluated at the
same initial μ_h. Their sum is not a successive E-then-O entropy loss.
The Bernoulli conditional KL contributes coefficient 1/2.

For the fixed anchor k, each parity kernel is its conditional product
projection and K_k is their equal average. The square conditional
affinity contributes 1/4, and averaging the two projections gives the
1/8 in B10.20. The infinite-parity justification truncates the source
difference and controls the conditional density; it does not assume an
unreviewed tail Gibbs uniqueness statement.

B10.21 follows from a stationary reversible K_k path and the scalar
inequality 1−s^n≤n(1−s), since 0≤K_k≤I. It remains valid for
all integers n≥0 even though intermediate evolved laws need not be in
the magnetic family. Hellinger and TV triangle inequalities preserve
the source-distance order for n≤cχ_R with small fixed c; KL lower
bounds follow from Hellinger and upper bounds from data processing.
The same known k is used for all alternatives. This is not an
unknown-anchor universal channel or a comparison of every evolved pair.

The clock counts full parity updates. It is not the number of original
spin queries and has not been identified with log physical scale. The
report's final statement about a χ^−1 relative effect is read exactly
as the upper bound B10.21; there is no matching lower bound for the law
change at every n inferred from that inequality.

The heat-bath spectral identities in B10.22 use
(I−K_0)S_a=(1/2)Σa_xD_x. Strict contact coercivity supplies the
positive ratio m_2/m_1. Consequently the original spectral probability
concentrates at zero while a fixed fast band has mass of order χ^−1.
That small band can still carry a fixed fraction of the first moment.
Frequency weighting therefore produces a positive resolvent deficit.

This is a different measure from SV's root-source-velocity Ω. The
independent-spin comparison has a positive heat-bath spectral deficit
and a Gaussian block limit. It excludes the proposed identification as
a general mechanism, while explicitly using a temperature other than
the original critical model. No actual critical counterexample is claimed.

## 7. Full independent check of B10-A

This section checks the new combination itself, rather than merely
repeating the two branch verdicts.

### 7.1 The exact normalization factor

Let S_L=S_gL, A_L²=E_0S_L², and Y_L=S_L/A_L. SV instead uses
X_L^ref=S_L/Γ_L. Hence

\[
 X_L^{\rm ref}=\sqrt{v_L^{\rm src}}\,Y_L,\qquad
 v_L^{\rm src}=A_L^2/\Gamma_L^2.
\]

The fourth cumulant is homogeneous of degree four. Since EY_L²=1 and
EY_L=0, −κ_4(Y_L)=3−EY_L⁴=Δ_4(L). Therefore

\[
 -\kappa_4(X_L^{\rm ref})
 =(v_L^{\rm src})^2\Delta_4(L).
\]

The factor is the **square of the variance ratio**, not that ratio
itself and not the observation-noise variance. MR13, also used explicitly
in SV4 and QS2, gives uniform positive upper and lower bounds for v_src
at every sufficiently large real scale. No limit of v_src is required
to conclude δ→0 if and only if Δ_4→0.

### 7.2 The actual finite excess is nonnegative

For the Gaussian own-variance source, QS has
B_L²≈L³/χ_L→∞. With
N(L)=ceil(B_L²/v_0), v_0>0 fixed,

\[
 N(L)\longrightarrow\infty,\qquad
 v_L^{\rm obs}=\frac{B_L^2}{N(L)}
 =\frac{v_0}{1+v_0 e_L/B_L^2}\longrightarrow v_0,
 \qquad 0\le e_L<1.
\]

Thus rounding causes no noise-window problem, including at arbitrarily
chosen real scales. The actual sampler gives E[Z_N|σ]=Y_L and
Var(Z_N|Y_L)=v_obs(1−Y_L²/B_L²). Consequently

\[
 E Z_N^2=1+v_L^{\rm obs}-N(L)^{-1}.
\]

The DLR normalization gives E[T Y_L]=1, so conditioning through the
actual record gives E[Q_NZ_N]=1. Cauchy–Schwarz yields

\[
 E Q_N^2\ge\frac1{E Z_N^2}
 =\frac1{1+v_L^{\rm obs}-N(L)^{-1}}.
\]

This proves exact finite-scale nonnegativity of the report's F_L.
Replacing its denominator by 1+v_0 at finite scale would not be the
same definition. F_L is this specified contact-projection excess; no
classical derivative of a raw lattice density is being asserted.

### 7.3 Both directions of the sequential equivalence

SV38 gives
c_u(δ−C_uL^−3)_+^{5/3}≤1−R_L(u)
≤C_uδlog(C_u/δ). Along L_n→∞ these inequalities imply
1−R_Ln(u)→0 if and only if δ_Ln→0. Together with the exact
factor in §7.1, this is the first equivalence in B10.25.

For the second, the positive unit-variance source has
Σλ_j=1/2 and Δ_4=12Σλ_j². If Δ_4→0, the largest root
vanishes and the complete product logarithm converges on fixed complex
disks to z²/2. Thus Y_L converges to N(0,1). Conversely the original
uniform sub-Gaussian bound gives fourth-moment uniform integrability,
so a Gaussian marginal limit makes Δ_4→0.

Along any subsequential spin law Y_L⇒Y_∞, QS41–QS42 identify

\[
 \mathcal F_L\longrightarrow
 I(p_\infty)-(1+v_0)^{-1},
\]

where p_∞ is the density of Y_∞+√v_0 G with independent standard G.
Equality in its Fisher lower bound forces
s_∞(z)=z/(1+v_0) almost everywhere under its everywhere-positive
smooth density. The corresponding differential equation identifies the
centered Gaussian density of variance 1+v_0. Division by the nonzero
Gaussian characteristic factor then identifies Y_∞ as N(0,1).
The converse is direct.

The uniform sub-Gaussian bounds give subsequential compactness with
retained variance. Hence if F_L→0, every possible spin subsequential
limit is the unit Gaussian and Δ_4→0. If Δ_4→0, every such
subsequence has the Gaussian Fisher limit and F_L→0. This proves
the second equivalence without assuming a unique spin tangent in advance.

### 7.4 Uniform propagation across a fixed ratio window

Fix b>1 and a sequence satisfying B10.25. SV35 gives
sup_[L_n/b,bL_n] δ_M→0 with the same center 0 throughout each window.
Uniform bounds on v_src convert this to uniform Δ_4(M)→0.

If B10.26 failed, a subsequence and points M_n in those windows could be
selected with F_Mn bounded below by one fixed positive number. They
satisfy M_n≥L_n/b→∞, and the same integer count rule gives
v_obs(M_n)→v_0. The sequential equivalence just proved then forces
F_Mn→0, a contradiction. Continuity of the integer-valued count rule
or attainment of a supremum is unnecessary; approximate bad points suffice.

This proves the full report statement for every fixed ratio b. It gives
no rate for an expanding ratio window, no eventual positive floor, and
no joint Gaussian statement for all field probes. In particular it does
not select between the common zero and nonzero degeneration alternatives.

## 8. Full independent check of B10-B

At each finite current band, AR38 supplies one fixed finite record
U_≤j containing all its location groups and their answers from a single
original configuration. The random seed remains independent under any
magnetic tilt, since the tilt depends only on the spins. Its count is
deterministic and satisfies AR40:

\[
 |A(U_{\le j})|\le N_{\rm tot}
 \le C L^{5/3}(\log L)^p,\qquad p>1,
 \quad L\in[R_j,2R_j].
\]

The constant absorbs the fixed factor between L and R_j. A finite
linear combination of current and selected past Gaussian sources is in
ℓ¹ at each fixed band, with real coefficients. Therefore its original
magnetic density μ_h is defined and the conditional parity law and
matching residual D_x^h from CT apply. No infinite source or dense past
limit is needed.

The deterministic coefficient sequence

\[
 u_{L,x}=L^{-3/2}f(x/L)
\]

belongs to ℓ² for every fixed Schwartz f and finite L. The two-parity
variance bound defines Σu_xD_x^h in L²; for this fixed Schwartz
sequence its absolute summability is also sufficient. CT19 is valid
under the matching μ_h, with the actual policy and actual independent
seed. Apply it directly:

\[
 \begin{aligned}
 \left\|E_h\left[\sum_xu_{L,x}D_x^h\mid U_{\le j}\right]\right\|_2^2
 &\le 2E_h\sum_{x\in A(U_{\le j})}u_{L,x}^2v_x^h\\
 &\le 2L^{-3}\|f\|_\infty^2 N_{\rm tot}\\
 &\le C\|f\|_\infty^2L^{-4/3}(\log L)^p.
 \end{aligned}
\]

Here v_x^h≤1 pointwise and repeated locations count only once in the
first line; bounding them by the total number of queries is safe.
This proves B10.27 with its stated exponent and all-real-scale limit.
It does not use a zero-field covariance identity under a tilted law.

The conditional-mean bound itself is uniform in any such finite h,
because the last two lines use only v_x^h≤1 and the deterministic
count. The simultaneous statement that this record also retains AR's
magnetic distances and Fisher response inherits AR's global bounded
ℓ² amplitude budget and its scale separation. It is not a new uniform
metric assertion for arbitrarily large total amplitude.

The original policy is never given the opposite parity: that extra
information occurs only in CT's martingale proof and is projected out.
The same record can consequently retain the separated-scale magnetic
experiment while the displayed volume-normalized local conditional mean
vanishes. There is no contradiction, since the variables and their
normalizations differ.

No conditional-law independence, white-noise limit, full conditional
field convergence, all mixed moments, or arbitrary dense infinite
history follows from this first-conditional-moment statement. Those
claims are explicitly excluded in the report.

## 9. Source scope, credit, and failed-route audit

For the two new combinations, the source information used is concrete:
SV35 and SV38–SV39, QS9 and QS41–QS47, AR37–AR40, and CT19.
The actual proofs were read and the normalization and finite-record
interfaces were independently checked above.

The additional old direct reads in this report audit were MR07 lines
1–205 and LE09 lines 331–465. The adopted MR scope is the bounded
positive-source product and Gaussian/reference comparison, not the
thermodynamic claims also visible in that window. The adopted LE scope
is the exact native sampling setup and the complete weaker local
self-averaging proof. Their exact full-file identities are:

| Antecedent | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [MR07](../work/magnetic-root-measure-batch-07.md) | 36,456 / 858 | b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3 | c7bd273ae8ea70851906ae75f338b375192505ce |
| [LE09](../work/local-equation-batch-09.md) | 26,039 / 608 | bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e | 28dbdff5e5ca509883d41c27b1940f7ea1fbed7e |

The reviewer's earlier actual complete SC09 main/review and complete
CR08 review, with the relevant direct CR and LE proof ranges, were
retained rather than rerun without a new mathematical question. Their
receipts are in the original AR log and the full CT review. In particular
the real-center envelopes and matching tilted parity argument were
already directly audited there.

The report's peer-source credit matches the full author logs and formal
reviews. This reviewer previously read the complete relevant SG3 proof
and its review fragment at the pinned remote commit; the exact partial
retrieval identities are preserved in the AR record. No full new reading
of the entire SG file or its entire review is claimed.

For the other three peer main texts, the report follows root's and
velocity10's documented full reads at commit
1b13e762a9e22e6ad3301324844fcd07a5fa73c1. This synthesis audit read
their complete source/adoption records, not a new independent full copy
of each peer theorem. In particular it imports neither the peer stronger
even-local estimate nor an additional fourth-defect lower bound, and it
does not treat an unrelated planar mask result as a premise.

The DSS primary scope was already independently opened in this reviewer's
AR work: the finite model, arbitrary-real-field entrywise covariance
comparison, and its corollary derivation were read. No fresh full main
induction audit is claimed here. The report correctly avoids a signed
upper covariance Loewner order and a high-temperature mixing theorem
at criticality.

For this report review, the author-hosted primary academic page
[Geyer, Stat 5421 Notes: Likelihood Inference](https://www.stat.umn.edu/geyer/5421/notes/likelihood.html)
was independently opened, displaying date October 03, 2026.
The adopted external check is only §7.5's elementary binomial parameter
score and Fisher formula, visible at web text lines 382–384 on
2026-10-09. Under p=(1+x/B)/2 its chain rule gives
I_x=N/(B²−x²), consistent with the direct QS kernel differentiation.
No likelihood asymptotics or MLE theorem from the surrounding page is
used. The two direct page opens supply retrieval provenance, not extra
theorem premises.

The report correctly retains the stopped routes and their scope:
positive Fisher density does not pay the centered primitive; a fixed
guard causes a nonsummable possible accumulated loss; uncut binomial
scores fail at endpoints; weak convergence alone does not imply the
strong projection; a piecewise constant jitter density has no classical
Fisher conclusion from its within-cell derivative; and the heat-bath
resolvent deficit is not a Lee–Yang source-velocity deficit.
The uncompleted positive-cone first-zero convexity search is not used as
either a theorem or a general impossibility argument.

The linked common source ledger was still a pending metadata artifact
when this report was assigned. This PASS covers the mathematical report
and the actual sources just specified. It does not certify bytes of an
unwritten ledger or a future remote publication. A separate final
metadata/source-ledger and publication audit is the correct remaining
operation; it must not be counted as another mathematical review.

## 10. Verification and final boundary

All mathematical checks were analytic. **New mathematical programs
executed: zero. Old checker reruns: zero.** Python through uv run python
was used only for file reading and byte/LF/SHA256/Git-blob/control-character
metadata. There was no simulation, fitted critical exponent, or finite-box
numerical substitute for a proof.

This reviewer wrote only this new review file during the synthesis
audit. No git operation, forum action, peer-unit edit, rule change,
cleanup of concurrent work, or modification of a frozen proof occurred.

B10.1–B10.22 accurately summarize the four accepted branches.
B10.23–B10.26 validly connect the fixed Gaussian source's reference-root
response deficit, own-variance fourth defect, and actual scalar-record
Fisher excess, including uniform degeneration on fixed ratio windows.
B10.27 validly uses the same finite AR record under a matching real
magnetic tilt to make the volume-normalized local conditional mean
vanish.

The report claims no more than these conclusions. The centered signed
scale integral, the existence of a fixed pure exponent with positive
finite amplitude, a non-Gaussian lower floor, and selection of the whole
full-sequence field law remain unpaid. The complete original mixed-moment,
OS, clustering, separated-kernel, and finite-image Möbius obligations
remain in force. **PASS binds the exact 610-LF report in Section 1.**
