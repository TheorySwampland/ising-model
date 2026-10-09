# Physical dilation information from Lee–Yang velocity and actual integer queries

Unit **Ising 3.3.8**, batch 11. Author: **root / Lacia**.
Date: 2026-10-09 UTC. Status: author manuscript; complete nonauthor review required.

The object here is the normalized scalar law's **physical scale derivative**.
The ordinary density score and its non-Gaussian excess are different objects.
The new bounds control both, and identify the scale derivative in the original
fixed-count observation after explicitly removing the change of its output
scale. The resulting observation error is integrable in logarithmic physical
scale. This supplies an actual-query sufficient criterion for scalar
full-sequence uniqueness; its required finite length is not proved.

The original critical free zero-field nearest-neighbor unit-coupling state on
Z³ is unchanged throughout. All physical scales are real. The fixed pure-power
normalization, full S′ law and Schwartz mixed moments, non-Gaussianity, scalar
OS and clustering, separated smooth kernels, and finite-image Möbius target
remain unproved and unrefuted. No observation noise is added to a finite spin
record. Gaussian convolution below is an analytic comparison and the paid
limit of the original sampling noise.

## 1. Original source and inherited input

Fix the Gaussian centered at zero, and write

\[
 t=\log L,\quad w_t(x)=e^{-|x|^2/L^2},\quad
 A_t^2=E_0S_{w_t}^2,\quad X_t=S_{w_t}/A_t,\quad
 V_t=\partial_tX_t,\quad k_t=\partial_t\log A_t.
 \tag{DI1}
\]

Here V is a velocity random variable, not a variance. A is the Gaussian
source's own standard deviation, not the prescribed pure power and not the
compact reference Γ used in SV10. SC09 and the positive-envelope argument give

\[
 EX_t=EV_t=0,\quad EX_t^2=1,\quad E(X_tV_t)=0,\quad
 |k_t|\le C,\quad E e^{sX_t}\le e^{s^2/2},\quad
 E e^{sV_t}\le e^{C s^2}.
 \tag{DI2}
\]

For the last bound, the coefficient of V is
\(A_t^{-1}(2|x/L|^2-k_t)w_t(x)\). Its absolute value has a fixed
broader Gaussian envelope divided by A. The original covariance row bound
and the signed-source exponential bound used in AR10 then give DI2.
Equivalently, integrate the DSS **entrywise** tilted covariance estimate
against absolute coefficients twice. No signed covariance Loewner bound is
used. In particular all fixed moments of (X,V) are bounded uniformly in L.
At each fixed scale both variables and all fixed scale derivatives are bounded
random variables; their absolutely summable coefficients vary smoothly on
compact t intervals.

Let the finite-source ordered Lee–Yang coordinates, with multiplicity, be

\[
 M_t(z)=E e^{zX_t}=\prod_{j\ge1}(1+\lambda_j(t)z^2),\qquad
 \lambda_j\ge0,\quad \sum_j\lambda_j=\tfrac12,
 \qquad d_t:=3-EX_t^4=12\sum_j\lambda_j^2.
 \tag{DI3}
\]

RD09/SV10 prove this product and its locally absolutely continuous ℓ¹ root
motion. There is no Gaussian factor at a fixed bounded nonzero summable source;
there may be one in a limit. We have 0<d_t≤2 at finite L. The upper bound
follows from EX⁴≥1. If d=0, DI3 would give the nondegenerate Gaussian law,
contrary to boundedness at fixed L. Formulas below also have their continuous
zero-defect interpretation.

In own-A normalization the nonnegative incoming root velocity is

\[
 b_j=\frac{\partial_t r_j(w_t)}{A_t^2}\ge0,\quad
 \sum_jb_j=k_t,\quad \dot\lambda_j=b_j-2k_t\lambda_j,
 \quad \sum_j\dot\lambda_j=0.
 \tag{DI4}
\]

All root derivatives are first used on the one common full-measure ℓ¹
differentiability set from RD/SV. Since A²/Γ² is bounded above and below,
SV11 becomes, with constants independent of t,

\[
 \sum_jq_jb_j\le C m_q\log(D/m_q),\qquad
 m_q=\sum_jq_j\lambda_j,\quad 0\le q_j\le1.
 \tag{DI5}
\]

The weights are frozen after the time has been chosen. This is the previously
proved original-model Gaussian tail allocation estimate, not a new postulate.
Choose D large enough that all logarithms below are at least one.

## 2. A signed root budget controls the whole transform

Taking q_j=2λ_j in DI5 is legitimate because λ_j≤1/2. Equations DI3–DI4 give

\[
 Q_t:=\sum_j\lambda_j|\dot\lambda_j|
 \le\sum_j\lambda_jb_j+2|k_t|\sum_j\lambda_j^2
 \le C d_t\log(D/d_t)=:C\omega(d_t).
 \tag{DI6}
\]

In particular

\[
 -C d_t\le\dot d_t\le C d_t\log(D/d_t),\qquad
 |\dot d_t|\le C\omega(d_t).
 \tag{DI7}
\]

The lower one-sided bound uses b_j≥0 before taking absolute values.
DI7 is a consequence of the S₂ case of the previous root power-sum budget;
the use made of the stronger weighted variation DI6 is new here.

Absolute locally uniform convergence of the product, and its ℓ¹ derivative,
give the following identity **also at a zero of M**:

\[
 \boxed{\partial_tM_t(z)=
 -z^4\sum_j\lambda_j\dot\lambda_j
                 \prod_{i\ne j}(1+\lambda_i z^2).}
 \tag{DI8}
\]

Indeed the direct product derivative is
z²Σ_j λ̇_j∏_{i≠j}(1+λ_i z²). Subtract
z²MΣ_j λ̇_j=0. Each resulting difference is
−λ_j z⁴∏_{i≠j}(1+λ_i z²). Uniform convergence follows from
Σ|λ̇_j|<∞. There is no division by a possible Lee–Yang zero.
Thus

\[
 |\partial_tM_t(z)|\le Q_t|z|^4 e^{|z|^2/2}.
 \tag{DI9}
\]

A telescoping comparison of ∏(1+λ_jz²) with ∏exp(λ_jz²), using
|e^a−1−a|≤|a|²e^{|a|}/2, also gives

\[
 |M_t(z)-e^{z^2/2}|
 \le \frac{d_t}{24}|z|^4e^{|z|^2/2}.
 \tag{DI10}
\]

For the sharper small-noise argument below use a local estimate as well.
If λ₁|z|²≤1/2, the principal logarithms of the factors give

\[
 M_t(z)=e^{z^2/2+E_t(z)},\qquad |E_t(z)|\le C d_t|z|^4.
 \tag{DI11}
\]

When also d_t|z|⁴≤c, for z=η+iu this implies

\[
 |M_t(z)-e^{z^2/2}|\le C d_t|z|^4e^{(\eta^2-u^2)/2},\qquad
 |\partial_tM_t(z)|\le C\omega(d_t)|z|^4e^{(\eta^2-u^2)/2}.
 \tag{DI12}
\]

For the second estimate each omitted product in DI8 is at most twice |M|.
This local division is used only where every factor is bounded away from zero.
DI8 remains the global identity. Smoothness of E e^{zX_t}, continuity of d_t,
and approximation by differentiability times extend the transform estimates
to all real scales without assigning derivatives to individual colliding roots.

## 3. Density information at every fixed positive noise level

Let G be an independent standard Gaussian used only for comparison. For fixed
v>0 define U=X_t+√v G, σ_v²=1+v, and

\[
 p_{t,v}(z)=E\gamma_v(z-X_t),\quad
 s_{t,v}(z)=-\partial_z\log p_{t,v}(z),\quad
 a_{t,v}(z)=\partial_t\log p_{t,v}(z).
 \tag{DI13}
\]

The two information quantities are

\[
 \mathcal I_v(t)=\int p_{t,v}(s_{t,v}-z/\sigma_v^2)^2dz
 =I(p_{t,v})-\sigma_v^{-2},\qquad
 \mathcal J_v(t)=\int p_{t,v}a_{t,v}^2dz.
 \tag{DI14}
\]

Here 𝓘 is Gaussian-relative spatial Fisher information, whereas 𝓙 is
Fisher information for changing **physical logarithmic scale** while holding
the diagnostic noise variance fixed. Differentiating the actual mixture gives

\[
 s_{t,v}(U)=E[G/\sqrt v\mid U],\qquad
 a_{t,v}(U)=E[V_tG/\sqrt v\mid U],\qquad
 \partial_t p=-\partial_z E[V_t\gamma_v(z-X_t)].
 \tag{DI15}
\]

All differentiations and integrations are first on compact t and positive-v
intervals, where bounded source variables give domination. The estimates
below are uniform in t and in v in an arbitrary compact subset of (0,∞).

### Theorem DI-A

For every fixed v>0 there are positive finite constants such that

\[
 \boxed{\frac{d_t^2}{6(1+v)^5}\le\mathcal I_v(t)\le C_v d_t^2,\qquad
 \mathcal J_v(t)\le C_v[d_t\log(D/d_t)]^2.}
 \tag{DI16}
\]

The lower bound is the already established Hermite bound of unit 3.3.2,
`gaussian-law-flow-entropy-and-score.md`, (3.4), with ε²=v. Its short
algebra is reproduced to fix conventions, not counted as a new lower bound.
The upper spatial bound, the physical Fisher bound, and their native-query
transfer below are the increments here. Constants are not uniform as v↓0.

**Lower bound.** DI3 gives κ₆(X)=240Σλ_j³≤9d. Indeed
λ₁≤√(d/12), d≤2, and 240Σλ³≤20d√(d/12)<9d.
For H₃(z)=z³−3σ_v²z one has

\[
 E H_3(U)^2=6\sigma_v^6-9\sigma_v^2d+\kappa_6(X)
 \le6\sigma_v^6,\quad E[U H_3(U)]=-d,\quad E[s(U)H_3(U)]=0.
 \tag{DI17}
\]

Gaussian integration by parts in the last identity, followed by
Cauchy–Schwarz, proves the left inequality in DI16.

**Upper bound, including small fixed v.** Put d=d_t. When d is bounded
away from zero, DI15 gives 𝓘≤1/v and 𝓙≤EV²/v, so the desired bounds
follow by adjusting constants. It remains to treat sufficiently small d.
Fix v in [v_−,v_+], v_−>0, and choose

\[
 R_d^2=K\log(e/d),\qquad U_d=d^{-1/8},
 \tag{DI18}
\]

where K is a sufficiently large constant depending on v_+. For |z|≤R_d,
shift the Fourier contour for the density to ζ=η+iu, with
η=z/(1+v). This is legitimate: the transform is entire, and

\[
 |M_t(\eta+iu)|\le e^{\eta^2/2},\qquad
 |\partial_tM_t(\eta+iu)|
 =|(\eta+iu)E[V_te^{(\eta+iu)X_t}]|
 \le C|\eta+iu|e^{\eta^2}.
 \tag{DI19}
\]

The second bound uses EV²≤C and E exp(2ηX)≤exp(2η²).
These bounds, multiplied by the Gaussian Fourier factor, make the vertical
contour sides vanish. For |u|≤U_d the conditions of DI12 hold uniformly:
λ₁≤√(d/12), λ₁(U_d+|η|)²→0 and d(U_d+|η|)⁴→0.
Consequently Fourier inversion and DI12 give, for m=0,1,

\[
 |\partial_z^m(p_{t,v}-\gamma_{1+v})(z)|
 \le C_v d(1+|z|^{4+m})\gamma_{1+v}(z),\quad |z|\le R_d,
 \tag{DI20}
\]

and

\[
 |\partial_t p_{t,v}(z)|
 \le C_v\omega(d)(1+|z|^4)\gamma_{1+v}(z),\quad |z|\le R_d.
 \tag{DI21}
\]

Here are the high-frequency and denominator details. On the central frequency
interval the integrand has Gaussian factor exp(−(1+v)u²/2), and shifting
produces exp(−z²/(2(1+v))). Integrating its polynomial factors yields
DI20–DI21. On |u|>U_d use DI19 rather than the root expansion. Its integral
is bounded by a polynomial in U_d,|η| times exp(−c_v U_d²). Relative to
γ_{1+v}(z), the time derivative can also cost exp(η²/2). Since |η|²≤C_v
log(e/d), this is only a fixed power of d⁻¹, absorbed by
exp(−c_v d⁻¹/4). Thus the entire high-frequency term is smaller than any
fixed power of d, uniformly on |z|≤R_d. This pays both displayed estimates.
Finally d(1+R_d⁴)→0, so DI20 gives p≥γ_{1+v}/2 in this interval.

The central integrals in DI14 are therefore at most Cd² and Cω(d)²:
their numerators are, respectively,
\((p-\gamma)' + z(p-\gamma)/(1+v)\) and ∂_tp, and Gaussian
polynomial moments are finite independently of R_d.

For the complementary interval no inverse-density estimate is used. Conditional
Cauchy–Schwarz in DI15 gives

\[
 \int_{|z|>R}p a^2dz
 \le E[(V_tG/\sqrt v)^2 1_{|U|>R}]
 \le C_v e^{-R^2/[4(1+v_+)]}.
 \tag{DI22}
\]

The last step uses uniform fourth moments of V, independence of G, and the
sub-Gaussian tail of U. The same bound holds for the relative spatial score,
which is the conditional expectation of G/√v−U/(1+v).
Choose K in DI18 so this tail is O(d²). This proves DI16 for every
fixed positive v, without the false restriction obtained by using a crude
global denominator γ_v on the whole real axis. ∎

## 4. The exact physical score of the original count law

Return to actual independent position draws, with repeated sites returning
the same spin. Define

\[
 W_t=\sum_xw_t(x),\quad B_t=W_t/A_t,\quad
 \pi_t(x)=w_t(x)/W_t,\quad \beta_t=\partial_t\log B_t.
 \tag{DI23}
\]

SC/QS give |β_t|≤C, B_t²≈L³/χ_L≥cL. For each **fixed integer** N,
let K be the number of plus answers and

\[
 Z=\frac{B_t}{N}(2K-N),\quad v=B_t^2/N,\quad
 p_{t,N}(k)=E K_{X_t,B_t,N}(k).
 \tag{DI24}
\]

The conditional kernel is exactly Bin(N,(1+X_t/B_t)/2). Holding N fixed
while differentiating, set

\[
 \ell_{t,N}(k)=\partial_t\log p_{t,N}(k),\qquad
 C_{t,N}(Z)=v^{-1}E[X_t(Z-X_t)\mid Z],\qquad
 H_{t,N}=\ell_{t,N}(K)+\beta_t C_{t,N}(Z).
 \tag{DI25}
\]

H is the corrected physical count score. The correction removes the changing
output scale B_t; omitting it would measure a different statistical motion.
Introduce the endpoint-safe comparison

\[
 A_{t,N}(Z)=v^{-1}E[V_t(Z-X_t)\mid Z].
 \tag{DI26}
\]

All means of ℓ,C,H,A are zero. The score is defined on positive count
probabilities; values at a null count may be chosen arbitrarily.

### Lemma DI-B: finite count differentiation and its correction

Uniformly when v∈[v_−,v_+],

\[
 \boxed{\|H_{t,N}-A_{t,N}(Z)\|_2\le C B_t^{-2}.}
 \tag{DI27}
\]

**Proof.** Set r=X/B. On |r|<1, differentiation of the exact binomial
kernel gives the latent score

\[
 L_{t,N}=\frac{(Z-X)(V-\beta X)}{v(1-X^2/B^2)},\qquad
 \ell_{t,N}(K)=E[L_{t,N}\mid K].
 \tag{DI28}
\]

Indeed ṙ=(V−βX)/B. The change of π is an actual change in the
sampling locations, not a modification of the critical spin state.
Let q_x=∂_t log π_t(x). Then

\[
 \dot r=\operatorname{Cov}_{\pi_t}(\sigma_x,q_x),\qquad
 \operatorname{Var}_{\pi_t}(q_x)\le C,\qquad
 \frac{\dot r^2}{1-r^2}\le C.
 \tag{DI29}
\]

The middle bound follows directly from Gaussian Riemann sums for the first
two radial moments. It is independent of the spin configuration. At r=±1
all the positively weighted spins are identical, so r is constant and its
derivative is zero; the deterministic conditional count then has zero score.
This defines the endpoint version without division by zero.
Conditional binomial Fisher information and DI29 give

\[
 E[L_{t,N}^2\mid\sigma]=N\dot r^2/(1-r^2)\le CN.
 \tag{DI30}
\]

Thus the part of the true score on |X|>B/2 has L² norm at most
C√N exp(−cB²). Differentiation under E is justified either by the finite
polynomial kernel and the uniformly summable derivatives of π, or by this
integrable score bound. On |X|≤B/2,
|(1−X²/B²)⁻¹−1|≤C X²/B². Conditional sampling has
E[(Z−X)²|σ]=v(1−X²/B²). Uniform moments of (X,V), and |β|≤C, therefore
bound the L² error in dropping this denominator by CB⁻². The corresponding
tail of (Z−X)(V−βX)/v is exponentially small, by the same conditional
variance and uniform moments with the sub-Gaussian X tail. Conditioning is
an L² contraction. Adding βC gives DI27. ∎

C is itself determined by neighboring count laws, not by an unobservable
choice of kernel version. With p_k=p_{t,N}(k), put

\[
 m_1(k)=\frac{k+1}{N+1}\frac{p_{t,N+1}(k+1)}{p_k},\qquad
 m_2(k)=\frac{(k+1)(k+2)}{(N+1)(N+2)}
                         \frac{p_{t,N+2}(k+2)}{p_k}.
 \tag{DI31}
\]

Multiplying the binomial kernel by its success parameter and its square gives
exactly E[X|K]=B(2m₁−1), E[X²|K]=B²(4m₂−4m₁+1). Hence

\[
 C_{t,N}(z_k)=v^{-1}\{z_kB(2m_1-1)-B^2(4m_2-4m_1+1)\}.
 \tag{DI32}
\]

These are law-level identities with different N grids. They do not say one
record supplies the unknown probabilities or their t derivatives for free.

## 5. Quantitative native-to-Gaussian comparison

This section proves a rate, rather than invoking weak convergence to exchange
conditional expectations. It uses the original binomial kernel and moments
already paid above; the older QS10 local limit is its predecessor, not a new
independent proof vote for QS10.

### Lemma DI-C: a uniform local binomial estimate

For δ=2B/N, z_k=−B+δk, |x|≤B/2 and v=B²/N∈[v_−,v_+],

\[
 \boxed{\left|\frac{K_{x,B,N}(k)}\delta-\gamma_v(z_k-x)\right|
 \le \frac{C(1+x^2)}{B^2}.}
 \tag{DI33}
\]

The bound holds for every count k. To prove it, use lattice Fourier inversion
on [−π/δ,π/δ]. The conditional characteristic function is

\[
 [\cos q+i r\sin q]^N,\qquad q=Bu/N=vu/B,\quad r=x/B.
 \tag{DI34}
\]

For |q|≤q₀ with one small fixed q₀,
log(cos q+ir sin q)=ir q−(1−r²)q²/2+O(|r||q|³+q⁴), uniformly
for |r|≤1/2. Its real part is at most −c q². Comparing N times this
logarithm with iux−vu²/2, and using
|e^a−e^b|≤|a−b|max(e^{Re a},e^{Re b}) along the intervening segment,
gives an integrable bound

\[
 \frac C{B^2}(x^2u^2+|x||u|^3+u^4)e^{-c u^2}.
 \tag{DI35}
\]

For q₀≤|q|≤π/2, the exact modulus squared is
1−(1−r²)sin²q≤1−c, so its Nth power contributes only
CB exp(−cB²). The Gaussian Fourier tails have the same required bound.
Integration proves DI33, including the lattice spacing factor δ.

### Posterior control

For the current Gaussian mixture, the conditional moments obey

\[
 E[|X|^m+|V|^m\mid U=z]\le C_m(1+|z|^m),\qquad m\ge1.
 \tag{DI36}
\]

Here and below constants may depend on the compact v interval. To verify
this claim, write the posterior weight as
exp(zX/v−X²/(2v)); its normalizer is at least exp(−1/(2v)) by Jensen.
Uniform sub-Gaussian moments imply, for a sufficiently small a>0,
E[e^{aV²}|U=z]≤C exp(Cz²) by Cauchy–Schwarz. The same holds for X.
Integrating min(1,C exp(Cz²−ar²)) over r gives DI36. Mixed moments follow
by Cauchy–Schwarz. It follows in particular that

\[
 |s_{t,v}(z)|\le C(1+|z|),\quad |a_{t,v}(z)|\le C(1+z^2),
 \quad |\partial_z a_{t,v}(z)|\le C(1+|z|^3),\quad
 |\partial_v a_{t,v}(z)|\le C(1+|z|^4).
 \tag{DI37}
\]

For example ∂_z of a posterior expectation is its covariance with X/v,
in addition to any explicit z derivative. ∂_v is its covariance with
(z−X)²/(2v²), in addition to the explicit derivative. DI36 pays these
formulas. The analogous polynomial derivative bounds for s also follow.
Contour shifting with |M(η+iu)|≤exp(η²/2) gives uniform Gaussian bounds
for p and a polynomial times a Gaussian for p′. Thus
∫|(a²p)′| and the corresponding relative-spatial-score expression are
bounded independently of t.

### Theorem DI-D: actual record convergence with an integrable rate

There is η>0 depending only on [v_−,v_+] such that

\[
 \boxed{\|H_{t,N}-a_{t,v}(Z)\|_2\le C B^{-\eta},\qquad
 \left|\sqrt{E H_{t,N}^2}-\sqrt{\mathcal J_v(t)}\right|
 \le C B^{-\eta}.}
 \tag{DI38}
\]

One safe choice is η=v_−/[32(1+v_+)]. These estimates are uniform in
all large real scales and all integers in the specified noise interval.

**Proof.** DI33, uniform moments and the original X tail yield

\[
 |p_{t,N}(k)/\delta-p_{t,v}(z_k)|\le C B^{-2},
\]
\[
 \left|\delta^{-1}E[V(z_k-X)K_X(k)/v]
              -E[V(z_k-X)\gamma_v(z_k-X)/v]\right|
 \le C B^{-2}(1+|z_k|).
 \tag{DI39}
\]

For |X|>B/2 use the crude K/δ≤CB and Cauchy–Schwarz with uniform
moments; its exponentially small contribution is absorbed. On the complement
DI33 is integrated with |V|(|z|+|X|), and every needed moment is bounded.

The Gaussian denominator is at least exp(−1/(2v))γ_v(z) by Jensen.
On |z|≤R_B, with R_B²=v_− log B, it is ≥cB⁻¹/². Thus the discrete
denominator is at least half of it for large B. DI37–DI39 give

\[
 |A_{t,N}(z_k)-a_{t,v}(z_k)|
 \le C B^{-3/2}(1+R_B^3),\qquad |z_k|\le R_B.
 \tag{DI40}
\]

Conditionally on the full configuration, Z−X has a sub-Gaussian bound with
variance proxy v. It follows that Z has proxy 1+v, and
E A_{t,N}⁴≤v⁻⁴E[V⁴ E((Z−X)⁴|σ)]≤C. By DI37 also
E a_{t,v}(Z)⁴≤C. Consequently their squared tails on |Z|>R_B are at most
C exp(−R_B²/[4(1+v_+)]). This proves the first assertion for A, with
a larger exponent than the stated safe η. DI27 transfers it to H.

For the second assertion compare E a(Z)² with ∫a²p. Inside |z|≤R_B,
DI39 contributes at most CB⁻²(1+R_B⁵). The lattice Riemann-sum error
is O(δ)=O(B⁻¹), because ∫|(a²p)′| is uniformly bounded; restricting
at ±R_B adds only bounded endpoint variation. Both tails have the preceding
exponential bound. Taking a square root of this energy error and using the
first assertion gives DI38 with the stated conservative exponent. No density
is assigned to a discontinuous jitter, and no weak-limit-only argument is
used. ∎

The same calculation with the numerator (z−X)/v gives quantitative comparison
of R_N=v⁻¹E[Z−X|Z] with s_{t,v}(Z), including its quadratic energy.
Using the actual QS10 contact projection Q_N and its native bound
||Q_N−R_N||₂≤CB⁻¹ yields a second consequence. With

\[
 \mathcal F_{t,N}=E Q_N^2-
           \frac1{1+v-N^{-1}}\ge0,
 \tag{DI41}
\]

one has

\[
 \boxed{\left|\sqrt{\mathcal F_{t,N}}-
                       \sqrt{\mathcal I_v(t)}\right|\le C B^{-\eta}.}
 \tag{DI42}
\]

Indeed √𝓕 is exactly ||Q_N−Z/(1+v−N⁻¹)||₂ since EQ_NZ=1 and
EZ²=1+v−N⁻¹. The change to denominator 1+v costs O(N⁻¹), and
DI39 plus the same Riemann argument compares the squared norm of
s(Z)−Z/(1+v) with its Gaussian-mixture norm. The finite N⁻¹ term
has not been silently erased.

Combining DI16, DI38 and DI42 gives actual-model inequalities

\[
 \boxed{c_vd_t-CB^{-\eta}\le\sqrt{\mathcal F_{t,N}}
 \le C_vd_t+CB^{-\eta},\qquad
 \sqrt{E H_{t,N}^2}\le C_v\omega(d_t)+CB^{-\eta}.}
 \tag{DI43}
\]

The additive observation error may exceed a decaying fourth defect. These
bounds do not claim a relative native Fisher asymptotic in that regime.

## 6. Across-scale consequence and a native uniqueness criterion

Fix v₀>0 and evaluate the fixed-integer derivatives above at
N(t)=ceil(B_t²/v₀). Differentiation always held N fixed first;
no derivative of this integer staircase is taken. Then v_t=B_t²/N(t)
satisfies |v_t−v₀|≤CB_t⁻². Equations DI36–DI37, using the common
coupling X+√vG, imply Lipschitz dependence of the L² norms in DI14 on v
on compact positive intervals. The polynomial v and z derivatives, and
sub-Gaussian moments, justify differentiating along this coupling. Hence

\[
 \left|\sqrt{E H_{t,N(t)}^2}-\sqrt{\mathcal J_{v_0}(t)}\right|
 \le C B_t^{-\eta},\qquad
 \int_{t_0}^\infty B_t^{-\eta}dt<\infty.
 \tag{DI44}
\]

The last assertion uses B²≥cL=ce^t. This is a paid original-model,
log-scale-integrable observation error.

For densities use h(p,q)=||√p−√q||₂. Since
||∂_t√p||₂=√𝓙/2, DI16 implies

\[
 \boxed{h(p_{t,v},p_{u,v})\le C_v
               \int_t^u d_r\log(D/d_r)\,dr.}
 \tag{DI45}
\]

More generally DI44 gives the following sufficient condition without a
Gaussian-degeneration assumption:

\[
 \boxed{\int_{t_0}^\infty\sqrt{E H_{t,N(t)}^2}\,dt<\infty
 \ \Longrightarrow\ X_t\text{ converges in law, without subsequences,
 and in every fixed scalar moment}.}
 \tag{DI46}
\]

**Proof.** The hypothesis and DI44 make √𝓙_{v₀} integrable. Thus
√p_{t,v₀} is Cauchy in L², its limit is nonnegative of norm one, and
the densities converge in L¹. The X_t laws are tight by their unit variance.
Every possible subsequential limit has the same Gaussian convolution, whose
characteristic function multiplier exp(−v₀ξ²/2) never vanishes. Thus all
subsequential limits coincide. Uniform sub-Gaussian moments transfer every
fixed scalar moment along the full real-scale limit. ∎

Neither the integral in DI46 nor the amplitude primitive from AR42 has
been shown finite. DI46 concerns this one own-variance-normalized Gaussian
probe; it does not establish uniqueness of every field marginal, the required
fixed pure-power amplitude, or all Schwartz mixed moments.

### Growing windows near a Gaussian subsequence

DI7 implies, by the same Osgood integration already used in SV10,

\[
 d_{t+h}\le D\exp[-y_t e^{-Ch}],\quad
 d_{t-h}\le d_t e^{Ch},\qquad y_t=\log(D/d_t),\quad h\ge0,
 \tag{DI47}
\]

whenever the scales remain in the valid large-scale range. If d_{t_n}→0,
choose any fixed 0<α<1 and h_n=(α/C)log y_{t_n}, increasing C if needed
to cover both one-sided constants. The existing finite-source bound
d_t≥c e^{-5t/3} ensures h_n=O(log t_n), so t_n−h_n→∞.
Then

\[
 \sup_{|r-t_n|\le h_n}d_r\le C\exp[-c y_{t_n}^{1-\alpha}],
 \qquad
 \int_{t_n-h_n}^{t_n+h_n}\sqrt{\mathcal J_v(r)}\,dr\longrightarrow0.
 \tag{DI48}
\]

DI44 also makes the corresponding integral of the actual corrected-count
information length tend to zero: its additional tail is at most
C exp(−η(t_n−h_n)/2). Thus the bounded-ratio Gaussian window of SV10
can be enlarged to ratios exp(h_n)→∞, with **vanishing physical Fisher
length**, on this scalar normalized branch. The use of the old finite floor
only keeps the left window at large physical scales; it is not a positive
non-Gaussian floor. The growing window does not select one full field law.

## 7. Failure boundary and source scope

The first attempted global estimate combined DI10 with p≥cγ_v and
gave square-integrability only for v>1. That restriction came from the crude
tail denominator, not from the original model. DI18–DI22 replace that attempt
by a central small-defect expansion and conditional tail estimates and pay
every fixed v>0. No conclusion at v=0, or uniform estimate as v↓0, is asserted.

The finite count scale score is ℓ, not H and not the ordinary contact Q.
The βC correction is mandatory, N is fixed during its derivative, and the
adjacent-count laws in DI31 refer to distinct output grids. Keeping these
distinctions is necessary for the physical-time interpretation.

The norm bound DI16 supplies no sign for a, no positive defect floor, and no
global integrability of its right side. A stationary non-Gaussian normalized
law would have a=0 while d>0; no reverse inequality 𝓙≥cd² is claimed.
No heat-bath time is identified with t. The essential signed conditional
dilation covariance in the previously credited 3.3.2 entropy identity is not
discarded. Scalar information bounds cannot establish the missing amplitude,
Euclidean/OS, joint-field or special-conformal conclusions.

Direct mathematical premises are the accepted own-unit SC09/AR10 envelope,
RD09/SV10 root-motion and QS10 actual-count contact results. The new analytic
proofs above do not invoke an external information inequality, a log-concavity
claim, a quantum Fisher theorem, or an unverified peer bound. The previous
3.3.2 spatial Hermite lower bound and scalar continuity equation are explicitly
credited; their algebraic convention is checked in DI15 and DI17.
Exact objects, actual reading scopes, screened alternatives and the original
author freeze are retained in [the root attempt record](../msg/root-attempts-batch-11.md)
and the batch source ledger. New mathematical programs: zero. Old checker
reruns: zero. A complete nonauthor review is a separate acceptance gate.
