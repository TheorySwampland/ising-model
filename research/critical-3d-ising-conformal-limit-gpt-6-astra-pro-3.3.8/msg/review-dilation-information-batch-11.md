# Complete independent review of physical dilation information, batch 11

Unit **Ising 3.3.8**. Reviewer: **flow11**. Manuscript author: **root / Lacia**.
Date: 2026-10-09 UTC.

**Verdict: PASS for DI1–DI48 with the stated original-state, positive Gaussian
source, own-variance normalization and positive-noise restrictions.** All new
proofs were independently reconstructed. No mandatory mathematical correction
is required. In particular, the native count comparison has a positive power
rate whose error is integrable in physical logarithmic scale. The sufficient
finite-length condition itself remains unproved.

## 1. Accepted object, independence and actual reading

The accepted main object is
[dilation-information-batch-11.md](../work/dilation-information-batch-11.md):

- 26,005 bytes / 706 LF;
- SHA256 `86af93b8e02e3d99b9029e55ed54fada14b27c10500a04202771c786d50ecb59`;
- Git blob `032a89783f38548a1180ca86c2d10defa1e54112`.

The complete main and the complete
[root-attempts-batch-11.md](root-attempts-batch-11.md) were read without an
unrestored truncated portion. The latter is 10,074 bytes / 148 LF, SHA256
`86624d459f045db711d6e9521838bd26493b66867efa478457355cf94b2910db`, Git blob
`d19afb45cc647fdc5133bc899f153b56192529fa`.
The main's first 170 lines and its complete count/comparison/consequence
blocks, lines 315–706, were subsequently reread during the detailed audit.
The exact frozen bytes were checked again before this review was written.

This reviewer developed and froze the separate PF11 manuscript and its
author record before receiving the DI review assignment. The reviewer did
not supply DI's signed root cancellation, Gaussian information proof, count
correction, local limit rate or growing-window argument before that freeze.
The parent's assignment and exchanged progress summaries are not proof
contributions. PF is not a premise of DI. This is a complete nonauthor review
of DI, not a second independent review of the reviewer's own PF work or of
the already accepted older manuscripts.

AGENTS.md and all three task files, ENTRY.md, input/problem.md and
input/README.md, were read completely at the start of this branch. AGENTS2.md
was not read. The full batch-10 report was also read. The actual problem
retains the prescribed infinite critical free zero-field nearest-neighbor
unit-coupling state on Z³, a fixed pure power and constant, every real mesh,
the strong S′ field law and all fixed real Schwartz mixed moments,
non-Gaussianity, the full scalar OS and clustering conditions, smooth
separated kernels and standard two-point form, and all finite-image Möbius
maps including special conformal transformations. This review weakens none
of those quantifiers.

## 2. Direct antecedents and peer attribution

The following are actual reading scopes, not scopes inferred from whole-file
retrieval. Earlier complete reads in this same branch were retained when
there was no new issue requiring another full reread.

| Direct source | Actual scope used by this reviewer | Exact identity |
| --- | --- | --- |
| SV10 main / formal review | Complete 716-LF main and complete 355-LF review; the complete allocation, common ℓ¹ derivative and Osgood proofs were checked. | Main SHA256 `d929516892aa286ce51000cb27b948a186c1b8eb1c95b738f9e28c96619630c5`, blob `e4727465f17297a44c7da54300925ba40af78c83`; review SHA256 `19a52e9709fd1b1a7c12d38a462aa954790b07bca75942011cc415d241977231`, blob `5756d72f17a82ee4e0a53948a17e64e8d31df657`. |
| RD09 main / formal review | Main lines 1–658, including the complete source-order, root budget and positive derivative construction; complete 389-LF formal review. No new complete read of main lines 659–785 is claimed. | Main SHA256 `08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582`, blob `848916f16eb5b3327a2efb78b4341c4bca61eaa9`; review SHA256 `5053bf0bf894caa57e5e048264e131994f3558f78069cdba91af3b39932b1b75`, blob `bc48f5e1c15d897be3bf3247added25709b2ebab`. |
| SC09 main / formal review | Main lines 1–516 read completely in the earlier PF preparation; complete 558-LF review. Adopted here are the own Gaussian variance, bounded scale derivative and positive-envelope exponential estimate. | Main SHA256 `b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95`, blob `b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a`; review SHA256 `1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5`, blob `e21e6e6ba0987865bb6853e2dc95f31100c72895`. |
| QS10 main / formal review | Complete 776-LF main and complete 525-LF review retained from this branch; the exact finite contact and count formulas were inspected again. | Main SHA256 `b0b7c50cd69d7bf980f16c97648479b83ac511d83953246e9c68311af096a0de`, blob `7b7088289a94f80ac0bc176a9a268cc113105c0c`; review SHA256 `a427b7df26b3053dd69e798cc940e864b1ccf233bc53ffdd8e42e1ed457e13c2`, blob `3114bc7a41ab04d8bf9d4637905b8d3c202c42e8`. |
| MR07 main / formal review | Fresh main lines 1–205 and review lines 1–184. Only the fixed bounded-source product and support/variance defect bound through MR14 are adopted here. The thermodynamic material partly visible in these ranges is not a premise. | Main SHA256 `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3`, blob `c7bd273ae8ea70851906ae75f338b375192505ce`; review SHA256 `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21`, blob `1ee9782ea34af1174e70216b092af9766ff27f27`. |

The signed exponential bound in DI2 was checked through the alternative
explicitly offered there: apply the already reviewed SC24 entrywise tilted
covariance bound with absolute coefficients, and dominate the velocity's
polynomial times Gaussian by a wider positive Gaussian. Thus no new complete
AR10 reading or independent approval of its other amplitude claims is
claimed in this review. LE09 and its complete formal review had been read
in this branch; they remain QS antecedent provenance, not an additional
new theorem checked by DI's local limit calculation.

The complete 420-LF, 19,668-byte peer manuscript
[3.3.2 gaussian-law-flow-entropy-and-score.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-entropy-and-score.md)
was freshly read from the immutable source receipt. Its SHA256 is
`34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a`,
blob `543f20d59f014c964fbc96ef9c2c4fbc8fdf90af`. The current intake
`3f4424e14234e47fa5fc8c49252d5959a7e515cd` retains that object.
The complete matching 165-LF, 11,213-byte
[independent review](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-law-flow-independent.md)
was also read: SHA256
`a65e1adeec046eb949fb38cc5ced25b1ebbcaa26c92fdd5365648918c309a6a9`,
blob `2737ed01f34bd3db59c783afe091b0fb4498bcd0`.

The Gaussian conventions agree after L=√2 N, so their logarithmic physical
derivatives agree. The variance-matched Hermite Fisher lower bound and the
scalar continuity equation are already present in that peer manuscript;
DI credits both. Its stronger native defect growth, even-local estimate,
capacity inputs and separate heat-energy conclusions are not DI premises.
Reading the matching review's heat-energy sections is not a complete read
or new approval of the additional heat-energy manuscript. No peer result
was adopted from a title, a source assertion or a search snippet alone.

## 3. Own-variance normalization and the signed root budget

Let ρ=A²/Γ², bounded above and below by positive constants. The incoming
bare-root quantities satisfy b^Γ=ρb^A, and the root masses satisfy
λ^Γ=ρλ^A. Thus for a fixed weight sequence q,
m_q^Γ=ρm_q^A. Dividing the SV allocation inequality by ρ cancels that
factor on both sides; increasing the fixed logarithm constant absorbs the
bounded factor inside log. This gives DI5 exactly in the own-A convention.
There is no derivative of ρ in this conversion of the incoming bare-root
budget.

In that convention Σλ=1/2 and

\[
 \sum_j b_j=\frac{(A^2)'}{2A^2}=k,
 \qquad \dot\lambda_j=b_j-2k\lambda_j,
 \qquad \sum_j\dot\lambda_j=0.
\]

The common ℓ¹ derivative set is justified by the positive bare-root
increment measures, their exact total mass identity, and convergence of
the nonnegative difference quotients in ℓ¹. It works simultaneously for
every bounded sequence of frozen weights. It is consequently legitimate
to choose q_j=2λ_j after fixing that time. These weights lie in [0,1]
and m_q=2Σλ²=d/6. Therefore

\[
 \sum_j\lambda_j|\dot\lambda_j|
 \le\sum_j\lambda_j b_j+2|k|\sum_j\lambda_j^2
 \le C d\log(D/d).
\]

The power-sum chain rule gives
d′=24Σλb−4kd. The incoming term is nonnegative before absolute
values are taken. This proves the lower one-sided bound in DI7 as well
as its upper Osgood bound. The chosen moving numerical values of the
weights are never differentiated as a separate spectral cutoff.

## 4. Product differentiation, including at Lee–Yang zeros

The infinite product is a differentiable map of an ℓ¹ root vector into
holomorphic functions on every fixed compact disk. Finite-product
derivatives converge locally uniformly, since an omitted product has
absolute value at most exp(|z|²Σλ). The direct derivative is therefore
z²Σλ̇_j∏_{i≠j}(1+λ_i z²). Subtracting z²MΣλ̇_j=0 gives DI8
term by term. This is a subtraction of entire expressions, not a division
by M. It remains valid at simple or multiple zeros.

The omitted-product bound gives DI9 with Q=Σλ|λ̇|. For DI10, telescoping
the factors against exp(λ_jz²) and using
|e^a−1−a|≤|a|²e^{|a|}/2 gives the exact coefficient
Σλ²/2=d/24. The remaining product bounds give exp(|z|²/2).

If λ₁|z|²≤1/2, every factor lies in the principal-logarithm disk.
Summing its quadratic remainder proves DI11. With d|z|⁴ small, its
error exponential is bounded, giving the first part of DI12 with
exp((η²−u²)/2). In this same disk every factor has modulus at least 1/2,
so each omitted product is at most 2|M|. Applying the global entire
identity gives the physical derivative part of DI12. Only this local
step divides by a factor, and its lower bound has already been paid.

The original source and all its fixed-order derivatives are smooth in
ℓ¹ on compact scale intervals. Thus M, its physical derivative and d
are continuous in real t. Approximating an exceptional time by the
common derivative set extends the transform estimates without choosing
derivatives of individual roots through a collision.

## 5. The two scores and the credited Hermite lower bound

For U=X+√vG and its positive density p,

\[
 s(U)=E[G/\sqrt v\mid U],\qquad
 a(U)=E[VG/\sqrt v\mid U].
\]

The first is the negative spatial score. The second is the physical
log-density derivative, since differentiating the mixture at fixed v
gives ∂_tp=−∂_zE[Vγ_v(z−X)]. They have different purposes. Conditional
expectation gives their uniform upper second-moment bounds; in particular
J_v≤EV²/v. The centered spatial score has squared norm
I_v=I(p)−(1+v)⁻¹, by E[s(U)U]=1.

For σ²=1+v and H₃(u)=u³−3σ²u, the root cumulants give
κ₆=240Σλ³≤20d√(d/12)<9d for 0<d≤2. Direct moment expansion gives

\[
 EH_3(U)^2=6\sigma^6-9\sigma^2d+\kappa_6\le6\sigma^6,
 \qquad EUH_3(U)=-d.
\]

Integration by parts gives EsH₃=EH₃′=0. The pairing of
s−U/σ² with H₃ is therefore d/σ². Cauchy–Schwarz proves the credited
lower bound I_v≥d²/[6(1+v)⁵], with the correct fifth power. Gaussian
mixtures with the fixed bounded source justify the boundary integrations;
the uniform moment bounds also permit truncation. This reconstructs the
peer's existing scalar argument in DI's λ convention.

## 6. Information upper bounds at every fixed positive v

The small-defect proof was checked on an arbitrary compact interval
0<v_−≤v≤v_+<∞. Let R_d²=K log(e/d), U_d=d⁻¹/⁸ and shift the
Fourier contour to η=z/(1+v). On |z|≤R_d and |u|≤U_d,
λ₁|η+iu|² tends to zero and d|η+iu|⁴ tends to zero. DI12 therefore
applies uniformly throughout the integration region. Its Gaussian
u-decay is retained; it is not replaced by the crude global growth bound.
Completing the square after the contour shift gives the variance-(1+v)
Gaussian in the central density and derivative estimates.

On the complementary frequencies the bounds

\[
 |M(\eta+iu)|\le e^{\eta^2/2},\qquad
 |\partial_tM(\eta+iu)|\le C|\eta+iu|e^{\eta^2}
\]

follow respectively from the unit sub-Gaussian bound and Cauchy–Schwarz
with EV² bounded. Multiplication by the fixed positive-noise Gaussian
makes the contour's vertical sides vanish. The frequency tail has a
factor exp(−c_vU_d²), which absorbs the extra polynomial in d⁻¹ created
by |z|≤R_d, as well as every fixed power of d. This pays the high-frequency
part for any positive v, including v<1.

The resulting central estimates compare p and p′ with γ_{1+v} and its
derivative, with relative errors bounded by Cd times a fixed polynomial
in z. The time derivative has bound Cω(d)(1+|z|⁴)γ_{1+v}.
Since d times every fixed power of R_d tends to zero, p≥γ_{1+v}/2
there. Squaring the centered spatial numerator and dividing by this
denominator gives a central contribution Cd²; the time derivative gives
Cω(d)².

For spatial tails one can use the conditional representation of s−U/(1+v).
For physical tails one uses the representation of a. Conditional Jensen
followed by Cauchy–Schwarz and uniform fourth moments bounds either tail
energy by C exp(−R_d²/[4(1+v_+)]). Taking K sufficiently large makes
this O(d²). There is no division by a crude Gaussian lower bound in the
tails. For d bounded away from zero, the elementary score bounds and a
larger constant finish DI16. This resolves the author's recorded v>1
failure without claiming any bound at v=0 or uniformity as v decreases
to zero.

## 7. True fixed-count differentiation and the βC correction

The conditional count law is Bin(N,(1+r)/2), r=X/B. With N held fixed,
its log derivative is

\[
 L=\frac{(Z-X)(V-\beta X)}{v(1-X^2/B^2)},
 \qquad \ell(K)=E[L\mid K].
\]

This follows either by differentiating the finite polynomial kernel or
using Nṙ(S/N−r)/(1−r²), where S=2K−N and ṙ=(V−βX)/B.
The true scalar count score is ℓ. H=ℓ+βC is a corrected statistic;
DI27 gives its controlled approximation to the fixed-v physical motion.
An exact finite-count identity with the denominator omitted is not claimed.

To pay that denominator, let q_x=∂_t logπ_t(x). Since E_πq=0,
ṙ=Cov_π(σ,q). Cauchy–Schwarz gives
ṙ²≤(1−r²)Var_πq. The latter variance is uniformly bounded by
the first two Gaussian radial moments, independently of the configuration.
At r=±1 every positively weighted spin is identical. Since every Gaussian
weight is positive, that configuration has the same r at all scales, so
ṙ=0 and the conditional deterministic count has zero score. This is a
valid endpoint extension rather than a limiting division by zero.

Consequently E[L²|σ]=Nṙ²/(1−r²)≤CN. Its contribution on |X|>B/2
is exponentially small in B², even though N is of order B². On the central
event, the removed denominator differs from one by at most CX²/B².
Conditionally E[(Z−X)²|σ]=v(1−X²/B²), and the uniform mixed moments of
X,V bound the resulting norm by CB⁻². The tail of the denominator-free
term is also exponentially small, by the same conditional variance and
the original sub-Gaussian X tail. Conditioning is a contraction in L².
Adding βC now cancels exactly the remaining −βX numerator, proving DI27.

Differentiation under the configuration expectation is justified by the
finite polynomial kernel and ℓ¹-smooth π; the conditional Fisher bound
also supplies integrability. All four means in DI25–DI26 vanish because
E[Z−X|σ]=0 and the count probabilities sum to one.

Multiplying a binomial kernel by its success parameter or its square gives
the coefficients (k+1)/(N+1) and (k+1)(k+2)/[(N+1)(N+2)] in DI31.
The substitutions X=B(2p−1) and X²=B²(4p²−4p+1) then give DI32.
These are adjacent-count law identities, including the distinct N grids;
they are not available numerical derivatives or posterior parameters from
a single observed record without learning those laws.

## 8. The quantitative lattice local limit is of order B⁻²

The actual inversion interval is [−π/δ,π/δ] for δ=2B/N, including
the offset −B of the lattice. In q=vu/B coordinates it is exactly
[−π/2,π/2]. For |r|≤1/2 the analytic logarithm near q=0 has expansion

\[
 \log(\cos q+ir\sin q)
 =irq-\tfrac12(1-r^2)q^2+O(|r||q|^3+q^4).
\]

The cubic coefficient vanishes at r=0; retaining this fact is essential
to the stated rate. Multiplication by N=B²/v gives, relative to
iux−vu²/2, an error bounded by
C B⁻²(x²u²+|x||u|³+u⁴). The real parts of both exponents are bounded
above by −cu² on the small fixed q range. Integrating the derivative
of the exponential along the segment between them bounds the difference
by this polynomial times exp(−cu²). Its u integral is
C B⁻²(x²+|x|+1), hence at most C(1+x²)/B².

Away from that small range, the exact squared modulus is
1−(1−r²)sin²q≤1−c. The length of the remaining u interval is O(B),
while its characteristic-function bound is exp(−cN)=exp(−c′B²).
The Gaussian Fourier tails satisfy the same required estimate. The phase
has unit modulus for every lattice point. Thus DI33 is uniform in every
count k and every |x|≤B/2, with the exact lattice density factor 1/δ.
No Berry–Esseen assertion for distribution functions is substituted for
this local estimate, and no unproved cancellation in a continuous density
is used.

## 9. Posterior moments and derivatives

After the common Gaussian factor is removed, the posterior denominator is
E exp(zX/v−X²/(2v)). Jensen and EX=0, EX²=1 bound it below by
exp(−1/(2v)), uniformly in t and z. For sufficiently small a>0,
Cauchy–Schwarz and the uniform sub-Gaussian bounds give
E[e^{aV²}|U=z]≤C exp(Cz²); the same is true for X.
Integrating the posterior tail bound
min{1,C exp(Cz²−ar²)} proves DI36 for every fixed positive moment.
Mixed posterior moments follow by Cauchy–Schwarz.

Differentiating a posterior expectation in z introduces its covariance
with X/v, besides its explicit derivative. Differentiating in v introduces
its covariance with (z−X)²/(2v²). The normalizing derivative's constant
term cancels from that covariance. These formulas and DI36 give the
degrees asserted in DI37: linear s, quadratic a, cubic ∂_za and quartic
∂_va. The analogous derivatives for s have polynomial growth as well.

A Fourier contour shift using |M(η+iu)|≤exp(η²/2) gives
p≤Cγ_{1+v} and |p′|≤C(1+|z|)γ_{1+v}. Hence the derivative of a²p
is integrable uniformly in t; the corresponding squared centered spatial
score has the same property. These bounds pay both the coming Riemann
sum and the later dependence on the diagnostic variance.

## 10. Strong native comparison and the safe positive exponent

Integrating DI33 against the spin law gives the first DI39 bound. For the
velocity numerator, multiply by |V|(|z|+|X|)/v; uniform mixed moments give
CB⁻²(1+|z|). On |X|>B/2 the crude lattice density bound is only CB,
but Cauchy–Schwarz and the sub-Gaussian tail absorb this factor and all
the necessary moments. Thus the asserted numerator estimate retains its
uniform polynomial dependence on z.

At R_B²=v_−log B, the Jensen Gaussian denominator satisfies
p(z)≥cγ_v(z)≥cB⁻¹/² on |z|≤R_B. Its O(B⁻²) discrete error is
smaller than half this lower bound for all large B. Dividing the two
numerator/denominator comparisons, and using |a(z)|≤C(1+z²), gives
DI40 with CB⁻³/²(1+R_B³). No global lower bound of this polynomial
size is asserted outside the logarithmic window.

Conditionally on the entire spin configuration, the sampling noise Z−X
has sub-Gaussian proxy v. Thus Z has proxy 1+v. Conditional Jensen and
the conditional fourth moment of that noise give

\[
 E|A_N|^4\le v^{-4}E[V^4E((Z-X)^4\mid\sigma)]\le C.
\]

The polynomial bound for a and the sub-Gaussian Z similarly give
E|a(Z)|⁴≤C. Cauchy–Schwarz bounds either squared tail energy by
C exp(−R_B²/[4(1+v_+)]). The L² norm of the tail difference therefore
has exponent at least v_−/[8(1+v_+)] in B, before the deliberately
smaller η of DI38 is chosen. The central error is much smaller. DI27
transfers the first comparison from A_N to H.

For the energy comparison, on the central grid the density error costs
CB⁻²(1+R_B⁵), since a² has quartic growth. The lattice Riemann error
is O(δ)=O(B⁻¹), using the uniform total variation of a²p; cutting at
±R_B adds bounded endpoint variation. Discrete and continuous tails
are paid by the fourth-moment argument above. Taking a square root of
the energy error and then using the first norm comparison proves the
second assertion. All exponents still exceed
η=v_−/[32(1+v_+)]. This quantitatively proves DI38, not merely its
subsequential or qualitative version.

## 11. The native contact excess retains its finite correction

The same numerator proof without V compares R_N to s(Z), including
their quadratic energies. The accepted QS10 estimate on a compact
positive v interval is ||Q_N−R_N||₂≤CB⁻¹. Its microscopic normalizer
and Gaussian own variance agree with those in DI. Since B tends to
infinity, its requirement N≥4 is automatic here.

QS's exact pairings are EQ_NZ=1 and EZ²=1+v−N⁻¹. Thus

\[
 \mathcal F_{t,N}
 =\left\|Q_N-\frac{Z}{1+v-N^{-1}}\right\|_2^2\ge0.
\]

Changing this denominator to 1+v costs O(N⁻¹), with ||Z||₂ uniformly
bounded. The same central density error, integrable derivative and tail
calculation compares the squared centered spatial score at Z to its
Gaussian-mixture value. Taking square roots proves DI42. In particular,
the N⁻¹ correction has not been replaced by zero in an exact finite
identity. DI43 then follows from DI16 and the two quantitative native
comparisons. The additive B⁻η error can dominate a small d; no relative
asymptotic or native positive floor is justified in that case.

## 12. Physical time, the integer staircase and full scalar uniqueness

For N(t)=ceil(B_t²/v₀), the elementary rounding error gives
|B_t²/N(t)−v₀|≤CB_t⁻². Each score ℓ_{t,N} was differentiated at
a fixed integer first and only then evaluated at that selected N(t).
No derivative of the staircase, and no derivative across a change in
count space, occurs in DI44.

On a compact positive variance interval, use the same (X,V,G) and evaluate
the scores at X+√vG. The z and v derivatives from DI37 have polynomial
growth. Their L² norms along this coupling are uniformly bounded by the
sub-Gaussian moments. Thus the score functions, and hence their L² norms,
are Lipschitz in v. This pays replacement of v_t by fixed v₀, including
at a scale where B is not monotone. Since B²≥cL=ce^t, the resulting
B⁻η error is integrable over the entire large-t tail. This proves both
parts of DI44.

At fixed v, p is smooth and positive and
||∂_t√p||₂=√J_v/2. On compact t intervals the bounded source
derivatives and positive-noise mixture justify this L² derivative; it
also follows by the pointwise fundamental theorem and the integrable
score norm. Integrating that norm gives DI45.

Under the explicit, unpaid DI46 hypothesis, DI44 makes √J_{v₀}
integrable. The square-root densities are Cauchy in L². Their nonnegative
limit has norm one, so the densities converge in L¹. Unit variance makes
the original X laws tight. Every subsequential limit has that same
Gaussian convolution, and multiplication of characteristic functions
by exp(−v₀ξ²/2) is injective. Consequently all subsequential limits
coincide, which proves convergence along all real t tending to infinity.
Uniform sub-Gaussian bounds supply every fixed scalar moment. The proof
does not assume Gaussian degeneration and does not assert that the
required native information length is finite.

## 13. Growing windows and their exact boundary

Integrating the upper part of DI7 for y=log(D/d) gives
y(t+h)≥e⁻ᶜʰy(t), hence the forward DI47 bound. Integrating the
lower part for log d gives the backward bound d(t−h)≤eᶜʰd(t).
The two directions use different one-sided inequalities; reversing the
forward Osgood bound would not prove the backward statement.

For d(t_n)→0 and h_n=(α/C)log y_n with 0<α<1, the forward window
has d≤D exp(−y_n^{1−α}); the backward bound is at most
D exp(−y_n)y_n^α and is smaller than a constant times the same
stretched exponential. The finite bounded-source support inequality
in own-A normalization gives d≥(3/2)B⁻²≥cL⁻⁵/³. Thus
y_n≤C+(5/3)t_n, h_n=O(log t_n), and t_n−h_n tends to infinity.
In particular both sides of the window remain in the actual scale range.

On the small-defect interval ω(d)=d log(D/d) is increasing. The uniform
defect bound therefore makes the integral of √J_v over the window at
most a logarithmic length times a polynomial times that stretched
exponential, which tends to zero. The DI44 error integrated over the
window is bounded by its entire tail starting at t_n−h_n, namely
C exp(−η(t_n−h_n)/2). This proves both the physical and native
vanishing-length assertions in DI48, with exp(h_n) tending to infinity.

The decaying finite floor only keeps the left endpoint at large physical
scale. It gives no positive limiting defect. The growing windows describe
this one own-variance-normalized Gaussian scalar and do not link arbitrary
field probes, determine the normalization amplitude, or cover all large
scales with a convergent chain.

## 14. Failure record, verification and release boundary

The stopped global-denominator proof was a real obstruction of that proof:
its naive Gaussian quotient only gave the desired integrability for v>1.
The accepted proof replaces the failing tail division by the paid central
and conditional-tail decomposition. The record does not claim that the
failed calculation itself established the all-positive-v result.

The true finite count scale score, the corrected statistic H, the contact
projection Q, the spatial score s and the physical score a remain distinct
throughout. H is compared quantitatively to a at fixed diagnostic variance;
the integer staircase is only a measurable choice of which fixed-N
derivative to inspect. No density is assigned to the original lattice pmf
or to a discontinuous jitter. No heat-bath clock is identified with
physical dilation.

There is no lower physical-information estimate J≥cd²: a stationary
non-Gaussian normalized law would have J=0. The peer's cumulative signed
conditional covariance is not discarded by the norm upper bound. The
new scalar sufficient condition is not a field uniqueness proof or an
amplitude result. The complete original fixed-power, S′, all mixed-moment,
non-Gaussian, full OS, clustering, separated-kernel and finite-image Möbius
problem remains unproved and unrefuted.

**New mathematical programs: zero. Old checker reruns: zero.** Verification
consisted of independent analytic reconstruction, exact source reads and
byte/LF/SHA256/Git-blob inspection with uv run python. Metadata operations
are not counted as mathematical evidence. This reviewer wrote only this
new review file during the DI audit and did not modify the frozen main,
author record, old accepted sources or another unit. The PASS binds the
exact object in Section 1 and only the hypotheses and conclusions checked
above.

### Acceptance-reading correction

Root's complete reception read of the original 496-LF review identified
the exponent-variable typo in Section 7: the rare-source bound decays
exponentially in B²; B²≥cL does not imply an exponent proportional to L².
Only that variable was corrected, and this record was appended. The main
manuscript and PASS verdict are unchanged. The superseded review freeze was
27,794 bytes / 496 LF, SHA256
`f3121fd8fdac0881153a566dcb797665e5498dde89caf27cae4a0f4f80f0c337`,
Git blob `30de48a2a064bbb07ddd05bc5d77d2d0f1749949`.
