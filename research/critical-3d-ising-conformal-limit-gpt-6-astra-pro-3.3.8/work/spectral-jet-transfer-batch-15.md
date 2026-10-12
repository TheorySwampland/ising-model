# Quantitative preservation of the spectral scale derivative

Unit Ising 3.3.8, batch 15. Author: Lacia / root.
Date: 2026-10-12 UTC. Status: completed manuscript for independent review.

The original critical Ising problem remains OPEN. This note proves that
the actual homogeneous cooling window preserves every fixed logarithmic
derivative of the canonical Stieltjes axis transform. The derivatives
at the cooled endpoint are taken with that endpoint temperature held
fixed. A temperature schedule is not differentiated by this theorem.

The proof has two parts. A self-contained quantitative inversion lemma
for probability Stieltjes transforms turns a real-interval error delta
into an error C_n delta (1+log(1/delta))^(2n) for each fixed moment.
The actual-axis estimate [AX17--AX21](axis-cooling-batch-15.md) then
supplies delta in the original Ising model. No regular-variation or
critical shape-convergence hypothesis is introduced.

## 1. A quantitative moment lemma

Let mu and nu be any probability measures on [0,1], and write
\[
 R_\mu(q)=\int\frac{\mu(dx)}{1+(q-1)x},\qquad
 R_\nu(q)=\int\frac{\nu(dx)}{1+(q-1)x},\qquad q>0.
 \tag{SJ1}
\]
Let F=R_mu-R_nu. Suppose
\[
 \sup_{1\le q\le2}|F(q)|\le\delta,
 \qquad 0<\delta\le e^{-1}.
 \tag{SJ2}
\]

**Theorem 1 (fixed moment stability).** For every fixed integer n>=1,
\[
 \boxed{\left|\int x^n\,d(\mu-\nu)\right|
   \le C_n\delta\,[1+\log(1/\delta)]^{2n}.}
 \tag{SJ3}
\]
The constants depend only on n. The same conclusion with right side zero
holds when the transforms are exactly equal on [1,2]. No density or
absence of endpoint atoms is required.

### Endpoint polynomial bound

For a polynomial P of degree at most K and 1<=n<=K,
\[
 |P^{(n)}(1)|
   \le 2^n K^{2n}\sup_{1\le q\le2}|P(q)|.
 \tag{SJ4}
\]
Here P's argument is q, and 1 is the left endpoint of this interval.
The following proof records the needed endpoint inequality directly,
so no general polynomial-derivative theorem is an unstated input.

On [-1,1] interpolate a degree-K polynomial at
z_j=cos(j pi/K), 0<=j<=K, with Lagrange polynomials L_j. For j>=1,
L_j(z)=(z-1) Q_j(z)/D_j, where every root of Q_j is less than 1 and
the sign of D_j is (-1)^j. Hence for each 1<=n<=K,
L_j^(n)(1) has sign (-1)^j: it equals n Q_j^(n-1)(1)/D_j and the
numerator is positive. For j=0 every derivative at 1 is positive as
well. The Chebyshev polynomial T_K satisfies T_K(z_j)=(-1)^j. Thus
\[
 \sum_{j=0}^K|L_j^{(n)}(1)|=T_K^{(n)}(1).
\]
Differentiating its polynomial equation
(1-z^2)T_K''-zT_K'+K^2T_K=0 at z=1 yields
\[
 T_K^{(n)}(1)=
 \frac{\prod_{j=0}^{n-1}(K^2-j^2)}{(2n-1)!!}
 \le K^{2n}.
\]
Interpolation therefore bounds the endpoint derivative by K^(2n)
times the interval sup norm. Reflection gives the bound at -1, and
z=2q-3 supplies the factor 2^n in SJ4. The case K=1 is included.

### Proof of Theorem 1

Expand the kernel about q=3/2:
\[
 \frac1{1+(q-1)x}
 =\frac1{1+x/2}
   \sum_{k=0}^{\infty}
       \left[-(q-3/2)\frac{x}{1+x/2}\right]^k.
 \tag{SJ5}
\]
On 0<=x<=1 the ratio x/(1+x/2) is at most 2/3. The signed measure
mu-nu has total variation at most 2. Consequently F(q)=sum c_k(q-3/2)^k,
with |c_k|<=2(2/3)^k. If P_K is its degree-K truncation, then
\[
 \sup_{q\in[1,2]}|F(q)-P_K(q)|\le3^{-K}.
 \tag{SJ6}
\]
This is the summed geometric tail, not an assumed analytic
continuation bound on the observed error delta.

For n<=K, termwise differentiation is justified by the same uniformly
convergent series in a neighborhood of [1,2], and
\[
 |(F-P_K)^{(n)}(1)|
 \le2^{n+1}\sum_{k>K}(k)_n3^{-k}
 \le C_n(K+1)^n3^{-K}.
 \tag{SJ7}
\]
For the last inequality write k=K+j, bound
(K+j)^n <= (K+1)^n j^n for j>=1, and sum j^n 3^(-j).
Take K=max{n,ceil(log(1/delta)/log 3)}. Equations SJ2 and SJ6 give
sup|P_K|<=2 delta. Apply SJ4 and SJ7, noting that 3^(-K)<=delta:
\[
 |F^{(n)}(1)|
 \le 2^{n+1}K^{2n}\delta+C_n(K+1)^n\delta
 \le C_n\delta[1+\log(1/\delta)]^{2n}.
 \tag{SJ8}
\]
Finally F^(n)(1)=(-1)^n n! integral x^n d(mu-nu), by dominated
differentiation of SJ1, proving SJ3. If delta=0, SJ8 can be applied
with arbitrarily small positive upper bounds, or analytic uniqueness
can be used. QED.

The factor with the logarithm is a quantitative error bound; its
optimality is not asserted. Fixed n is essential. This proof does not
provide a uniform estimate for a growing number of derivative orders.

## 2. Actual spectral moment and its logarithmic recurrence

Use the actual zero-field critical/free-state transform AX1, at every
beta in [beta_*,beta_c]. For lambda>0 let rho_(beta,lambda) be the
probability measure on [0,1] with mass a_beta/S_beta(lambda) at x=0
and the pushforward of
\[
 \frac{\nu_\beta(dt)}{S_\beta(\lambda)(\lambda+t)}
 \quad\hbox{under}\quad x=\frac{\lambda}{\lambda+t}.
 \tag{SJ9}
\]
This is the reflection x=1-y of AX22, not the susceptibility bias.
A critical zero-mass atom t=0 is placed at x=1. Define
\[
 m_{0,\beta}(\lambda)=1,\qquad
 m_{n,\beta}(\lambda)=\int x^n\,d\rho_{\beta,\lambda}(x)
 =\frac{(-1)^n\lambda^nS_\beta^{(n)}(\lambda)}
             {n!S_\beta(\lambda)}\quad(n\ge1).
 \tag{SJ10}
\]
Thus every m_n is in [0,1]. The positive measure in AX1 dominates
the differentiated integrands at every fixed lambda>0, so all
derivatives in SJ10 exist even at beta_c. This is differentiation in
momentum, not in temperature.

Put D=lambda d/dlambda, always holding beta fixed. Differentiating
both the weighting and x in SJ9 gives exactly
\[
 \boxed{D m_n=(n+m_1)m_n-(n+1)m_{n+1}\quad(n\ge0),
 \qquad D\log S=-m_1.}
 \tag{SJ11}
\]
Indeed D x=x(1-x), and the logarithmic derivative of the normalized
finite-t weight is -x+m_1. At the constant-term atom the derivative
of its mass is m_1 times that mass, and x=0; hence it obeys the same
identity, including n=0. Domination by the original Stieltjes weight
pays all differentiations.

In particular, with theta=D log(1/S)=m_1,
\[
 D\theta=\theta+\theta^2-2m_2,
 \qquad D^2\log S=2m_2-m_1-m_1^2.
 \tag{SJ12}
\]
Recursively every D^k log S is a fixed polynomial P_k(m_1,...,m_k).
Starting at P_1=-m_1, it is obtained by replacing Dm_j using SJ11.
On [0,1]^k this polynomial has a finite Lipschitz constant depending
only on k. These identities and bounds require no limiting power law.

## 3. A paid transfer at every fixed derivative order

Retain AX3 and let h_N be any function on all sufficiently large real
scales satisfying
\[
 0\le h_N\le\beta_c-\beta_*,\quad
 \varepsilon_N=h_NS_c(N^{-2})\longrightarrow0,
 \quad
 \zeta_N=\varepsilon_N^{1/8}+S_c(N^{-2})^{-1}.
 \tag{SJ13}
\]
Then zeta_N -> 0, by critical susceptibility divergence and HC11.
Write beta_N=beta_c-h_N and lambda_N=N^(-2).

**Theorem 2 (spectral derivative transfer).** For every fixed integer
n>=1 and all sufficiently large real N,
\[
 \boxed{
 |m_{n,\beta_N}(\lambda_N)-m_{n,c}(\lambda_N)|
 \le C_n\zeta_N[1+\log(1/\zeta_N)]^{2n}.}
 \tag{SJ14}
\]
For every fixed k>=1,
\[
 \boxed{
 |D^k\log S_{\beta_N}(\lambda_N)-D^k\log S_c(\lambda_N)|
 \le C_k\zeta_N[1+\log(1/\zeta_N)]^{2k}\longrightarrow0.}
 \tag{SJ15}
\]
The same bound holds for log(1/S) after changing signs, and for the
corresponding fixed-temperature logarithmic derivatives with respect
to the observation scale, after multiplication by 2^k.

**Proof.** AX21 on q in [1,2], together with its q=1 denominator
control, gives
\[
 \sup_{q\in[1,2]}
 \left|\frac{S_{\beta_N}(q\lambda_N)}{S_{\beta_N}(\lambda_N)}
       -\frac{S_c(q\lambda_N)}{S_c(\lambda_N)}\right|
 \le C\zeta_N.
 \tag{SJ16}
\]
The relevant probability transforms are exactly SJ1 for the two
measures SJ9. Apply Theorem 1 with delta=C zeta_N, once this is small
enough. Absorb the fixed comparison constant inside C_n and the
logarithm to obtain SJ14. The polynomial recurrence SJ11, its bounded
Lipschitz constants, and SJ14 for n<=k give SJ15. For the last claim
use d/dlog N=-2D when temperature is fixed. QED.

For example, the actual inverse-covariance elasticity theta obeys
\[
 |\theta_{\beta_N}(N^{-2})-\theta_c(N^{-2})|
 \le C\zeta_N[1+\log(1/\zeta_N)]^2.
 \tag{SJ17}
\]
Its fixed-temperature first logarithmic derivative has the fourth
power of that logarithm as a sufficient bound, using SJ12. Thus the
cooling transfer preserves the local shape of the spectral scale flow,
not only its value. The critical elasticity itself is still unknown.

There is also a constructive weak metric statement. For measures in
the x coordinate put
\[
 d_{\rm mom}(\rho,\widetilde\rho)
   =\sum_{n=1}^{\infty}2^{-n}
          \left|\int x^n\,d(\rho-\widetilde\rho)\right|.
 \tag{SJ18}
\]
This metrizes weak convergence of probabilities on [0,1]: one direction
uses dominated convergence; the other uses polynomial approximation
of continuous functions. For every fixed J>=1, SJ14 yields
\[
 d_{\rm mom}(\rho_{\beta_N,\lambda_N},\rho_{c,\lambda_N})
 \le2^{-J}+C_J\zeta_N[1+\log(1/\zeta_N)]^{2J}.
 \tag{SJ19}
\]
First let N grow and then J grow. No uniform growing-J constant is
assumed. AX's matching-cluster-set assertion follows quantitatively.

## 4. What is not transferred for free

All differentiations in SJ14--SJ17 freeze beta at its endpoint value.
If t=log N and a schedule h(t) is differentiable with beta(t)<beta_c,
the actual total derivative is instead
\[
 \frac{d}{dt}\log S_{\beta_c-h(t)}(e^{-2t})
 =2m_{1,\beta_c-h(t)}(e^{-2t})
       -h'(t)\,\partial_\beta\log S_\beta(e^{-2t})
                        \big|_{\beta=\beta_c-h(t)}.
 \tag{SJ20}
\]
The extra temperature-response term is not estimated by SJ15.
The basic comparison does not require differentiability of h at all.

Likewise a bounded or convergent spectral elasticity would not by
itself prove a fixed amplitude. If theta_c tended to alpha, integrating
D log(1/S_c)=theta_c still leaves the signed primitive of
theta_c-alpha. This manuscript proves neither that limit nor
convergence of that primitive. A critical Stieltjes shape need not be
unique merely because both endpoints of a cooling window have the
same set of shapes.

The original field uses a fixed pure-power normalization and all
Schwartz observables. S_c(N^(-2)) is a canonical spectral diagnostic;
its comparison with a positive Gaussian variance in HC is by constants,
and is not an equality of their logarithmic derivatives. No Gaussian
field, non-Gaussian field, or OS/Moebius covariance is deduced from this
spectral-jet result alone.

## 5. Source and proof boundary

The new quantitative inversion proof SJ1--SJ8 is self-contained.
SJ9--SJ12 are proved directly from the adopted positive Stieltjes
representation. The new actual-Ising input for SJ14--SJ19 is the
separately reviewed AX theorem of this batch, whose prior source is
HC at pinned main e2b23524. The source chain stops before any assumed
Euclidean tangent or classical-limit statement.

The complete original problem and its quantifiers are unchanged.
This is a scale-uniform statement about an actual thermal regularization
of the original spectrum, not a proof of the missing critical scale
selection. No numerical experiment is a premise of either theorem.
