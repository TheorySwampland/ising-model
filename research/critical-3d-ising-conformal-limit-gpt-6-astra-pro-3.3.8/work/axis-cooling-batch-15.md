# Canonical axis stability inside the actual cooling window

Unit Ising 3.3.8, batch 15. Date: 2026-10-12 UTC.
Formation: audit_geometry proposed the Fourier-mollifier argument and the
two spectral biases; Lacia / root completed the estimates and manuscript
after that agent's conversation failed before saving a draft. These are
joint formation contributions, not independent reviews.
Status: completed manuscript for independent review.

The new estimate compares the actual, canonically defined Fourier axis
values at two temperatures. It is stronger than a comparison of integrated
source variances, but it does not select an exponent or a limiting
critical spectral shape. The complete original problem remains OPEN.

## 1. Model and adopted input

Fix 0 < beta_* < beta_c. All states are the original homogeneous,
zero-field, unit-coupling, nearest-neighbor free Ising states on Z^3.
Write G_beta(x) for their two-point function and g_beta(k) for the
canonical Fourier density on T^3 = [-pi,pi]^3, with measure
dm(k) = (2 pi)^(-3) dk. In particular, a value on an axis is not assigned
to an arbitrary almost-everywhere representative.

The directly adopted source is this unit's
[homogeneous-cooling-window-batch-13.md](homogeneous-cooling-window-batch-13.md)
(HC), completely read together with its complete nonauthor review. The
reading pin for this batch is
`e2b23524f92a8807ac1993f75d6ca8f174e81fa8`.
The proof uses HC1--HC18 only; it does not require its all-moment
extension, any Euclidean tangent theorem, or a classical residue branch.

Specifically, for each indicated beta,
\[
 S_\beta(\lambda)=a_\beta+
    \int_{[0,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
 \qquad a_\beta\ge0,
 \qquad\int(1+t)^{-1}\nu_\beta(dt)<\infty,
 \tag{AX1}
\]
is the actual axis value g_beta(r,0,0) when
lambda = 2(1-cos r), 0 < lambda <= 4. Uniformly in beta,
\[
 g_\beta(\|k\|_1,0,0)-C_0
 \le g_\beta(k)\le g_\beta(\|k\|_\infty,0,0)
 \quad(\|k\|_1\le1).
 \tag{AX2}
\]
The positive transfer construction, the primary axis comparison, and
the DSS inverse-response theorem remain the inherited antecedents
identified in HC and its review. This batch proves a new deduction from
those explicitly adopted results; it does not claim to recertify all
their ancestry.

For real N sufficiently large set
\[
 \lambda_N=N^{-2},\quad
 r_N=2\arcsin(1/(2N)),\quad k_N=r_N e_1,\quad
 S_N=S_c(\lambda_N),\quad
 \varepsilon=h S_N,\quad \beta=\beta_c-h\ge\beta_*.
 \tag{AX3}
\]
Here c in a subscript means beta_c. HC6, HC7 and HC10--HC12 give
\[
 S_\beta(\lambda_N)\le C S_N,\qquad
 g_\beta(k)\le C S_\beta(\lambda_N)
                \max\{1,|Nk|^{-2}\},
 \tag{AX4}
\]
and, for every real M >= N,
\[
 S_c(M^{-2})\le (M/N)^2 S_N.
 \tag{AX5}
\]
The first inequality in AX4 comes from GKS for a positive Gaussian
source and the variance-to-axis comparison. It is only a comparison by
a constant. No pointwise temperature order of Fourier densities is
used. Critical susceptibility divergence and HC11 imply S_N -> infinity.

Let phi(u)=exp(-|u|^2), and let V_beta,M be the variance of
sum_x phi(x/M) sigma_x. The positive Gaussian case of HC17 and HC10 is
\[
 0\le V_{c,M}-V_{\beta,M}
 \le C M^3 S_c(M^{-2})
              \min\{1,\sqrt{hS_c(M^{-2})}\}.
 \tag{AX6}
\]
Entrywise G_c-G_beta >= 0 permits absolute-value domination of any
complex coefficient array by this same positive source. In particular
an oscillating phase does not incur a growing source-derivative norm.

## 2. A lattice Gaussian that resolves the actual axis

Take 0 < eta <= eta_0, where eta_0 is a fixed small constant, and put
M=N/eta. Define
\[
 Z_M=\sum_{x\in\mathbb Z^3}\phi(x/M)^2\asymp M^3,
 \qquad
 W_{M,N}(k)=Z_M^{-1}|\widehat\phi_M(k-k_N)|^2,
 \tag{AX7}
\]
\[
 I_{\beta,N,M}=\int_{\mathbb T^3}W_{M,N}(k)g_\beta(k)\,dm(k).
 \tag{AX8}
\]
Parseval gives integral W dm = 1 exactly. Gaussian Poisson summation
gives
\[
 \widehat\phi_M(p)=\pi^{3/2}M^3
       \sum_{\ell\in\mathbb Z^3}
                  e^{-M^2|p+2\pi\ell|^2/4}.
 \tag{AX9}
\]
Consequently, with d_T the distance on the flat torus,
\[
 W_{M,N}(k)\le C M^3 e^{-cM^2d_T(k,k_N)^2}.
 \tag{AX10}
\]
For completeness, select a nearest period in each coordinate in AX9.
The remaining periods have distances growing by a fixed multiple of
their integer index. Summing their Gaussian tails, then squaring and
using Z_M >= c M^3, proves AX10. Thus aliases are included in the
estimate rather than discarded. Since k_N is near the origin, the
ordinary distance |k-k_N| and d_T(k,k_N) are comparable, by uniform
constants, for k in the displayed Brillouin cube.

**Lemma 1 (axis resolution).** Uniformly in the indicated beta,N,eta,
\[
 \boxed{|I_{\beta,N,M}-S_\beta(\lambda_N)|
      \le C\eta S_\beta(\lambda_N)+C.}
 \tag{AX11}
\]

**Proof.** AX1 implies that S decreases and lambda S increases. More
precisely 0 <= -lambda S'(lambda)/S(lambda) <= 1. On
E={|k-k_N| <= r_N/4}, both axis arguments in AX2 differ from r_N by at
most C|k-k_N| and are comparable to r_N. The derivative of
2(1-cos r) is comparable to r there. Integrating the logarithmic
derivative bound in AX1 therefore gives
\[
 |g_\beta(k)-S_\beta(\lambda_N)|
 \le C S_\beta(\lambda_N)|k-k_N|/r_N+C_0
 \quad(k\in E).
 \tag{AX12}
\]
This uses the two sides of AX2; it assumes no angular differentiability
of the bulk density. AX10 and Nr_N comparable to 1 show that the
integral of the first term on E is at most
C S_beta(lambda_N)/(M r_N) <= C eta S_beta(lambda_N).

The complement includes the singular point k=0, so a uniform sup norm
of g_beta cannot be used there. Instead put q=Nk and q_N=Nk_N. By
AX4 and AX10 its contribution, divided by S_beta(lambda_N), is bounded
by a constant times
\[
 \eta^{-3}\int_{|q-q_N|\ge c_1}
 e^{-c_2|q-q_N|^2/\eta^2}\max\{1,|q|^{-2}\}\,dq.
 \tag{AX13}
\]
Extending the integration to R^3 is an upper bound. The vector q_N
stays in a fixed compact neighborhood of e_1, uniformly in N. On
|q| <= 3 the singularity |q|^(-2) is integrable in three dimensions,
and the separation |q-q_N| >= c_1 supplies exp(-c/eta^2). On |q|>3,
split the Gaussian exponent in half; one half supplies the same
exponential factor, while the other has a Gaussian integral bounded
by C eta^3. Thus AX13 is at most
C eta^(-3) exp(-c/eta^2) <= C eta. The omitted constant
S_beta(lambda_N) times the complement's W mass has the same bound.
Combining this with AX12 proves AX11. All integrations use the
canonical inequalities away from zero; the value at zero is irrelevant.
The additive constant in AX2 has been retained. QED.

## 3. Thermal error of the resolving Gaussian

The integral AX8 is exactly
\[
 Z_M^{-1}\,E_\beta
 \left|\sum_x\phi(x/M)e^{ir_Nx_1}\sigma_x\right|^2.
 \tag{AX14}
\]
The complex source is absolutely summable. Its real and imaginary
parts have the same positive envelope phi(x/M). More directly,
exp(ir_N(x_1-y_1)) has absolute value one in the double covariance sum.
Since G_c-G_beta is entrywise nonnegative,
\[
 |I_{\beta,N,M}-I_{c,N,M}|
 \le Z_M^{-1}(V_{c,M}-V_{\beta,M})
 \le C S_c(M^{-2})\sqrt{hS_c(M^{-2})}.
 \tag{AX15}
\]
The first expression in AX15 need not have a prescribed sign.
Using AX5 now gives
\[
 |I_{\beta,N,M}-I_{c,N,M}|
       \le C S_N\sqrt\varepsilon\,\eta^{-3}.
 \tag{AX16}
\]
There is no differentiation of the oscillating source. This is why the
cost is eta^(-3), rather than a bound involving growing Schwartz
seminorms of a modulated profile at scale N.

**Theorem 2 (actual axis cooling).** There are constants C,N_0, depending
only on the adopted original-model constants and beta_*, such that for
every real N>=N_0 and 0<=h<=beta_c-beta_*,
\[
 \boxed{
 \left|\frac{S_{\beta_c-h}(N^{-2})}{S_c(N^{-2})}-1\right|
 \le C\left[(hS_c(N^{-2}))^{1/8}+S_c(N^{-2})^{-1}\right].}
 \tag{AX17}
\]
The already inherited inverse response also retains its sharper
one-sided estimate
\[
 \frac{S_{\beta_c-h}(N^{-2})}{S_c(N^{-2})}
        \ge\frac1{1+6hS_c(N^{-2})}.
 \tag{AX18}
\]

**Proof.** Use AX11 at both temperatures, AX16, and the paid comparison
S_beta(lambda_N)<=C S_N in AX4. Their triangle inequality is
\[
 \left|S_\beta(\lambda_N)/S_N-1\right|
 \le C\{\eta+\sqrt\varepsilon\,\eta^{-3}+S_N^{-1}\}.
 \tag{AX19}
\]
For 0<epsilon<=eta_0^8 choose eta=epsilon^(1/8). If epsilon is larger,
AX4 bounds the left side by a constant, which is absorbed by increasing
C in AX17. The case h=0 is exact equality. This proves AX17. AX18 is
HC13 at k_N followed by inversion, using the adjacency symbol at most
6 and positive at these sufficiently small axis momenta. QED.

The exponent 1/8 is a proved modulus from this particular mollifier,
not a claimed optimal thermal exponent. The new part of AX17 controls
possible upward as well as downward axis deviations, despite the lack
of Fourier temperature order. It holds at actual temperatures and
all sufficiently large real observation scales.

For any compact interval 0<a<=q<=b<infinity, replace N by N/sqrt(q).
AX1 compares the corresponding critical S values by constants depending
only on a,b. Therefore if
\[
 d_N=(h_NS_N)^{1/8}+S_N^{-1},\qquad h_NS_N\longrightarrow0,
 \tag{AX20}
\]
then, for all sufficiently large real N,
\[
 \sup_{q\in[a,b]}
 \left|\frac{S_{\beta_c-h_N}(qN^{-2})}{S_c(qN^{-2})}-1\right|
 \le C_{a,b}d_N\longrightarrow0.
 \tag{AX21}
\]
In particular the two normalized ratios
S_beta(q lambda_N)/S_beta(lambda_N) and
S_c(q lambda_N)/S_c(lambda_N) differ by at most C_(a,b)d_N.
No derivative of the arbitrary schedule h_N is assumed.

## 4. The spectral measure seen at the observation scale

For each lambda>0 define a probability measure mu_(beta,lambda) on
[0,1] by placing mass a_beta/S_beta(lambda) at y=1 and pushing forward
\[
 \frac{\nu_\beta(dt)}{S_\beta(\lambda)(\lambda+t)}
 \quad\hbox{under}\quad y=\frac{t}{\lambda+t}.
 \tag{AX22}
\]
The point y=0 includes a possible spectral atom at t=0. The mass y=1
represents the nonnegative constant term, not an atom added to nu at
a finite t. Then exactly
\[
 \frac{S_\beta(q\lambda)}{S_\beta(\lambda)}
    =\int_{[0,1]}\frac{\mu_{\beta,\lambda}(dy)}
                              {q+(1-q)y},\qquad q>0.
 \tag{AX23}
\]

**Corollary 3 (preserved observation bias).** Under AX20, the two moving
probability measures mu_(beta_c-h_N,lambda_N) and mu_(c,lambda_N) have
distance tending to zero for weak convergence on [0,1]. In particular
they have identical sets of subsequential weak limits along any common
real-scale sequence.

**Proof.** The normalized transforms in AX23 differ by o(1), uniformly
on each compact q interval, by AX21. If the asserted weak-distance
conclusion failed, compactness of the two probability-measure families
on [0,1] would give two limiting measures with different weak limits
but equal transforms for every q in [1,2]. With x=1-y, the derivatives
at q=1 of that transform are (-1)^n n! times the x^n moments. These
derivatives exist by the uniformly convergent series for |q-1|<1;
equality on an interval makes every moment equal. Polynomials are dense
in the continuous functions on [0,1], so the limiting measures are
equal, a contradiction. This is a comparison of cluster sets and does
not prove that either set contains just one measure. QED.

The companion [spectral-jet-transfer-batch-15.md](spectral-jet-transfer-batch-15.md)
gives a quantitative, separately derived version for every fixed
spectral moment and every fixed logarithmic derivative.

## 5. A rare susceptibility tail retains this shape

This section concerns beta<beta_c, so the actual susceptibility
chi_beta is finite and S_beta(0)=chi_beta. Define pi_(beta,lambda)
on the same y space using mass a_beta/chi_beta at y=1 and the pushforward
of nu_beta(dt)/(chi_beta t) on t>0. There is no atom of nu_beta at zero
at such a temperature. With
\[
 r=\frac{S_\beta(\lambda)}{\chi_\beta},
 \qquad 0<r\le1,
\]
the relation between the actual two probability measures is
\[
 \boxed{\quad d\mu_{\beta,\lambda}(y)
                   =\frac{y}{r}\,d\pi_{\beta,\lambda}(y).
          \quad}
 \tag{AX24}
\]
It also holds at the constant-term atom y=1. This distinguishes the
observation resolvent bias from the susceptibility bias; they are not
interchangeable normalizations of a limiting probability law.

Set
\[
 b_N=2\frac{S_c(2\lambda_N)}{S_c(\lambda_N)}-1
     =\int\frac{y}{2-y}\,d\mu_{c,\lambda_N}(y),\qquad 0\le b_N\le1.
 \tag{AX25}
\]
For beta=beta_c-h_N with h_N>0 satisfying AX20, AX21 shows that the
same integral for mu_beta differs from b_N by at most C d_N.
Fix u in (0,1), set b_u=u/(2-u), A_u={y>=u}, and define
\[
 q_N=\left[\frac{b_N-Cd_N-b_u}{1-b_u}\right]_+.
 \tag{AX26}
\]
By taking C to be the actual transform-comparison constant, 0<=q_N<=1.
The bounded increasing integrand in AX25 is at most b_u off A_u and at
most 1 on A_u. Thus mu_beta(A_u)>=q_N. AX24 then gives the exact useful
bounds
\[
 \boxed{r q_N\le\pi_{\beta,\lambda_N}(A_u)\le r/u,
 \qquad \mu_{\beta,\lambda_N}(A_u)\ge q_N.}
 \tag{AX27}
\]
Since S_beta(lambda_N)/S_N=1+O(d_N), the probability in AX27 is of
order S_N/chi_beta whenever q_N has a positive lower bound. It can be
rare in the susceptibility bias while carrying a fixed mass under the
observation bias.

The critical divergence and scalar response bound in this unit's
[thermal-observation-escape-batch-14.md](thermal-observation-escape-batch-14.md),
OE3--OE4, give chi_(beta_c-h)>=1/(6h). Consequently
\[
 r\le6h_NS_N(1+O(d_N))\longrightarrow0.
 \tag{AX28}
\]
For reference, the relative entropy has the exact expression
\[
 D(\mu_{\beta,\lambda}\Vert\pi_{\beta,\lambda})
       =-\log r+\int\log y\,d\mu_{\beta,\lambda}(y)
       \le\log(1/r).
 \tag{AX29}
\]
It is finite at each fixed beta,lambda: after AX24, the potentially
negative part is bounded by (1/r) sup_(0<y<=1) y|log y|.
Binary data processing and binary entropy at most log 2 give, whenever
r<u,
\[
 \boxed{
 D(\mu_{\beta,\lambda_N}\Vert\pi_{\beta,\lambda_N})
       \ge q_N\log(u/r)-\log2.}
 \tag{AX30}
\]
Indeed for a=mu(A_u), p=pi(A_u), the binary divergence is at least
a log(1/p)-log 2; use a>=q_N and p<=r/u. If b_N stays bounded away from
zero on a family, choose u small enough that b_u is below that bound.
Then q_N has a positive lower bound there, and AX28--AX30 imply a lower
bound c log(1/(h_NS_N))-C on that same family.

The positive shape condition on b_N has not been proved for the
original full scale family. In particular a classical residue can make
b_N tend to zero. No reverse-entropy rate is asserted. Earlier endpoint
escape results in OE, in unit 3.3.9, and in plain-3 already establish
escape of susceptibility-biased mass; the new comparison here is the
preserved observation bias, together with the matching conditional
rare-tail lower bound.

## 6. Contribution and remaining scope

AX17--AX21 are actual scale-uniform thermal estimates for canonical
axis values. AX23--AX30 identify the spectral information preserved
by that estimate, while retaining the rare-event cost under a different
normalization. No local temperature perturbation is substituted for
the homogeneous cooled state. No Fourier monotonicity, isotropic
pointwise critical limit, anomalous exponent, or positive Binder
defect is assumed in the axis estimate.

This does not control the derivative of a varying-temperature path:
differentiating S_(beta(N))(N^-2) also produces a temperature-response
term. It does not select a critical spectral shape, fix the multiplicative
amplitude of the spin field, establish all-scale law uniqueness, or
construct the required non-Gaussian OS/Moebius field. Those original
requirements remain separate unpaid inputs.
