# Random actual-spin queries preserve the field and its magnetic experiment

Unit: **Ising 3.3.8**. Batch 08. Author: **root / Lacia**.
Date: 2026-10-09 UTC. Status: complete author proof; independent review pending.

The observation below consists of finitely many locations and the original spins
at those locations. The locations are drawn independently of the spins and of
the unknown magnetic parameter. The Ising configuration is never resampled.
The basic sampling argument works for any bounded spin law; the original
critical susceptibility determines its quantitative cost here.

The random-sampling reconstruction mechanism has a direct antecedent in
Galicza--Pete, *Sparse reconstruction in spin systems II*,
[arXiv:2406.09232v2](https://arxiv.org/pdf/2406.09232v2), Lemma 3.1,
Proposition 3.2 and Corollary 3.3. Their finite-system average-correlation
criterion already gives the inverse-average-correlation sampling scale.
The contribution developed here is the explicit weighted countable-lattice
construction, one-record strong Schwartz-dual approximation, and an
all-real-parameter relative-entropy theorem with one original conditional
reconstruction kernel. No priority claim is made for importance sampling or
the inverse-correlation sample size.

## 1. Fixed original state and the query scale

Write
\[
 \mu_0=\mu_{\beta_c}^{\mathrm f},\quad
 G(z)=E_0\sigma_0\sigma_z,\quad
 \chi_n=\sum_{|z|_\infty\le n}G(z),\quad
 S(a)=\sum_xa_x\sigma_x.
 \tag{RQ1}
\]
The state is the specified infinite critical zero-field nearest-neighbor
three-dimensional Ising state, with unit couplings. Keep the unit's fixed
nonnegative compact smooth reference \(\psi\ne0\) and
\[
 \Gamma_L^2=E_0S(\psi(\cdot/L))^2\asymp_\psi L^3\chi_{\lfloor L\rfloor},
 \qquad X_L(f)=\Gamma_L^{-1}S(f(\cdot/L)),\quad L\ge2.
 \tag{RQ2}
\]
These are the already reviewed all-real-scale source comparisons. In
particular, the inherited \(c n^{4/3}\le\chi_n\le Cn^2\) gives
\[
 n_*(L):=\frac{L^3}{\chi_{\lfloor L\rfloor}},\qquad
 cL\le n_*(L)\le CL^{5/3}.
 \tag{RQ3}
\]
The constants can absorb a fixed initial real-scale interval. The normalizer
in RQ2 remains a research reference; the fixed pure power required in the
original problem is not derived by this manuscript.

## 2. A countable importance-sampling identity

Let \(a_1,\ldots,a_m\in\ell^1(\mathbb Z^3;\mathbb R)\). Choose a probability
\(\pi\) on the lattice, positive wherever any \(a_i\) is nonzero, and assume
\(\sup_x|a_i(x)|/\pi_x<\infty\). Ratios at \(\pi_x=0\) are defined as
zero, since all source coefficients there are zero; equivalently ratio
sums and suprema are over \(\{x:\pi_x>0\}\). Let \(N\ge1\) be an integer
and \(J_1,\ldots,J_N\) be independent
with law \(\pi\), independent of the original spin configuration. Set
\[
 X_i=S(a_i),\qquad
 Z_i=\frac1N\sum_{j=1}^N\frac{a_i(J_j)}{\pi_{J_j}}\sigma_{J_j},\qquad
 U=((J_j,\sigma_{J_j}))_{j=1}^N.
 \tag{RQ4}
\]
Repeated locations give the same original spin. They can be cached; the
number of distinct spin queries is at most \(N\). The probability space is
the product of the original configuration space and the independent location
space. Both it and the record space are standard Borel. Location randomness
is part of the experiment, with the same law at every magnetic parameter.

For every deterministic spin configuration,
\[
 E_J[Z\mid\sigma]=X,\qquad
 E_J[(Z-X)(Z-X)^{\mathsf T}\mid\sigma]
 =\frac1N\{A-XX^{\mathsf T}\},\qquad
 A_{ik}=\sum_x\frac{a_i(x)a_k(x)}{\pi_x}.
 \tag{RQ5}
\]
Indeed the one-sample vector has mean \(X\), and its second moment is
\(A\), since \(\sigma_x^2=1\). Its independent sample average has the
displayed covariance. This proves in particular that \(A-XX^{\mathsf T}\)
is positive semidefinite for every configuration; alternatively this is the
weighted Cauchy--Schwarz inequality. Absolute convergence follows from the
assumed bounded likelihood ratios and \(\sum|a_i|<\infty\).

For a real vector \(v\), put
\(B(v)=\sup_x|\sum_i v_i a_i(x)|/\pi_x\). Then the one-sample value in
direction \(v\) lies in \([-B(v),B(v)]\). A bounded variable in an interval
of length \(2B\) has log moment-generating function with second derivative
at most \(B^2\), under every real exponential tilt: this follows from
\(\operatorname{Var}(Y)\le E(Y-\text{midpoint})^2\le B^2\).
Integrating this derivative twice from zero proves the centered bound,
without an independence assumption on the original spins. Independence of
the locations, conditional on the full configuration, therefore gives
\[
 \boxed{E_J\exp\{v\cdot(Z-X)\}\mid\sigma
       \le\exp\{B(v)^2/(2N)\}.}
 \tag{RQ6}
\]
If \(B(v)^2/N\le v^{\mathsf T}Ev\), this is a joint conditional Laplace
bound with a deterministic positive semidefinite matrix \(E\). It holds
under every choice of the spin law, including every actual real source tilt.

For one nonzero real source, the choice
\(B=\|a\|_1\), \(\pi_x=|a_x|/B\) on its support yields the exact risk
\[
 E_{\mu,J}(Z-X)^2=\frac{B^2-E_\mu X^2}{N},\qquad E=B^2/N.
 \tag{RQ7}
\]
For \(a=\Gamma_L^{-1}\psi(\cdot/L)\), \(E_0X^2=1\), and
\[
 E_{0,J}(Z-X)^2=\frac{\Gamma_L^{-2}
                   (\sum_x\psi(x/L))^2-1}{N}
                 \asymp_\psi\frac{n_*(L)}N
 \quad(L\longrightarrow\infty).
 \tag{RQ8}
\]
The subtracted one is negligible because RQ3 makes the first term diverge.
This is an exact matched risk for this estimator, not a necessary condition
for every conceivable record with \(N\) queries.

## 3. An unbiased conditional-sampling theorem for actual magnetic laws

The following argument is general and does not need Gaussian domination,
Lee--Yang theory, or a covariance comparison after conditioning on the record.

### RQ theorem: all-parameter information transfer

On a standard Borel space with law \(\mu\), let \(X\in\mathbb R^m\)
have all real exponential moments. Add a parameter-independent conditional
sampling kernel, giving a vector \(Z\) measurable from a standard Borel
record \(U\). Suppose, pointwise in the original configuration,
\[
 E[Z\mid\sigma]=X,\qquad
 E[e^{v\cdot(Z-X)}\mid\sigma]\le e^{v^{\mathsf T}Ev/2},
 \quad v\in\mathbb R^m.
 \tag{RQ9}
\]
The conditional sampling kernel itself must be the same at all parameters.
Write \(P_\theta\) for the enlarged **actual** law obtained by tilting only
by \(e^{\theta\cdot X}\), and \(\pi_\theta^U\) for its record marginal.
Let \(K_\eta(U,\cdot)=P_\eta(\cdot\mid U)\). For every pair of finite real
parameters \(\theta,\eta\),
\[
 \boxed{0\le D(P_\theta\Vert P_\eta)
                 -D(\pi_\theta^U\Vert\pi_\eta^U)
       =D(P_\theta\Vert K_\eta\pi_\theta^U)
       \le\tfrac12(\theta-\eta)^{\mathsf T}E(\theta-\eta).}
 \tag{RQ10}
\]
The same inequality holds after interchanging the parameters. In particular
the **one** zero-source kernel \(K_0\), independent of the unknown parameter,
satisfies for every real \(\theta\)
\[
 D(P_\theta\Vert K_0\pi_\theta^U)\le\tfrac12\theta^{\mathsf T}E\theta,
 \qquad
 \|P_\theta-K_0\pi_\theta^U\|_{\rm TV}
          \le\tfrac12\sqrt{\theta^{\mathsf T}E\theta}.
 \tag{RQ11}
\]
Total variation means supremum over events. Projecting the reconstruction
to the original spins preserves these upper bounds. The kernel can condition
on all queried spins or on \(Z\) alone, since either record makes \(Z\)
measurable. The full-query kernel is the actual zero-field Ising conditional
law at the observed spins, together with its recorded locations.

**Proof.** Set \(d=\theta-\eta\) and work with base law \(P_\eta\).
Introduce the auxiliary law
\[
 Q_{\theta;\eta}=
 \frac{e^{d\cdot Z}}{E_{P_\eta}e^{d\cdot Z}}P_\eta,
 \qquad p_X=\log E_{P_\eta}e^{d\cdot X},\quad
 p_Z=\log E_{P_\eta}e^{d\cdot Z}.
 \tag{RQ12}
\]
Conditional Jensen and RQ9 give
\(0\le p_Z-p_X\le d^{\mathsf T}Ed/2\). All quantities are finite.
The true enlarged law at \(\theta\) is \(e^{d\cdot X-p_X}P_\eta\).
The sampling conditional on the original configuration remains unchanged
under that law, so unbiasedness gives
\[
 D(P_\theta\Vert Q_{\theta;\eta})
 =E_{P_\theta}[d\cdot(X-Z)]+p_Z-p_X
 =p_Z-p_X\le\tfrac12d^{\mathsf T}Ed.
 \tag{RQ13}
\]
Because its additional density depends only on \(U\), the auxiliary law
has conditional kernel \(K_\eta\) given \(U\). The entropy chain rule
therefore shows
\[
 D(P_\theta\Vert Q_{\theta;\eta})
 =D(\pi_\theta^U\Vert Q_{\theta;\eta}^U)
  +E_{\pi_\theta^U}D(K_\theta\Vert K_\eta).
\]
The last expectation is both the information loss between the two actual
laws and \(D(P_\theta\Vert K_\eta\pi_\theta^U)\). Dropping the first
nonnegative divergence proves RQ10. RQ11 is its zero-anchor case and Pinsker.
This argument uses the auxiliary law only to bound actual-law information
loss; its record marginal is not identified with \(\pi_\theta^U\).

For the importance sampler, there is also a direct sharper Fisher bound.
The usual score is \(X-E_{P_\theta}X\), and its observed score is its
conditional expectation given \(U\). Total covariance and RQ5 give
\[
 \boxed{0\preceq I^{\rm full}(\theta)-I^U(\theta)
       =E_{P_\theta}\operatorname{Cov}(X\mid U)
       \preceq\frac{A-E_{P_\theta}XX^{\mathsf T}}N
       \preceq A/N.}
 \tag{RQ14}
\]
For each direction, the conditional mean minimizes squared error among
record-measurable predictors, including \(v\cdot Z\). RQ5 is unchanged
under \(P_\theta\). This proves the middle upper bound; the other steps
follow from positivity. At each fixed lattice scale all relevant variables
are bounded, so the differentiations used for the score have no limiting
regularity premise. RQ10 also supplies a Fisher bound by \(E\), though
RQ14 may be sharper.

The direct theorem is stronger for this special random construction than
applying the general RE07 joint-Laplace transfer: its parameter dependence
contains no exponential of the total signal variance. Unbiasedness
conditional on the whole original configuration is essential in RQ13.
An arbitrary small unconditional residual from a deterministic record has
not been shown to satisfy that identity.

## 4. One finite point record for the entire Schwartz field

Fix \(s>3/2\), put \(w(u)=(1+|u|^2)^{-s}\), and choose the locations from
\[
 W_L=\sum_x w(x/L),\qquad \pi_{L,x}=w(x/L)/W_L.
 \tag{RQ15}
\]
This choice depends on \(L\), but not on a probe, the covariance, or a
magnetic parameter. The estimator is the finite random tempered distribution
\[
 \mathcal Z_{L,N}
   =\frac{W_L}{N\Gamma_L}
       \sum_{j=1}^N\frac{\sigma_{J_j}}{w(J_j/L)}\,\delta_{J_j/L},
 \qquad
 \mathcal X_L=\Gamma_L^{-1}\sum_x\sigma_x\delta_{x/L}.
 \tag{RQ16}
\]
The original distribution is tempered because Schwartz tests are summable
on each fixed lattice. The estimator is a finite signed measure, so it too
is tempered. Every fixed real Schwartz test satisfies \(\|f/w\|_\infty<\infty\).
Consequently RQ6 gives, for every underlying spin configuration and every
real \(t\),
\[
 E_J e^{t[\mathcal Z_{L,N}(f)-\mathcal X_L(f)]}\mid\sigma
 \le\exp\left\{\frac{t^2W_L^2}{2N\Gamma_L^2}
                              \|f/w\|_\infty^2\right\}.
 \tag{RQ17}
\]
Unit-cube comparisons give \(W_L\asymp_s L^3\), for all real \(L\ge2\).
For \(\varepsilon_{L,N}=n_*(L)/N\), integration of the resulting Gaussian
tail gives, for every fixed finite \(p\ge1\),
\[
 \|\mathcal Z_{L,N}(f)-\mathcal X_L(f)\|_{L^p(\mu\otimes J)}
       \le C_{p,f,s}\sqrt{\varepsilon_{L,N}},
 \tag{RQ18}
\]
uniformly over **all** spin laws \(\mu\). The normalizer is still RQ2.
For a fixed finite family \(f_1,\ldots,f_m\), RQ9 holds with
\[
 E=\frac{W_L^2}{N\Gamma_L^2}
               \left(\sum_i\|f_i/w\|_\infty^2\right)I_m
       \preceq C_{f,s}\varepsilon_{L,N} I_m.
 \tag{RQ19}
\]
The exact matrix in RQ14 is
\[
 A_{ik}=\frac{W_L}{\Gamma_L^2}
           \sum_x\frac{f_i(x/L)f_k(x/L)}{w(x/L)},\qquad
 A/N\preceq C_{f,s}\varepsilon_{L,N}I_m.
 \tag{RQ20}
\]
The last sum is controlled by a Schwartz seminorm after multiplication by
the polynomial weight \(1/w\); the lattice unit-cube estimate costs \(L^3\).
RQ10--RQ11 now prove preservation of every finite actual magnetic source
experiment, with pairwise KL loss at most
\(C\varepsilon_{L,N}|\theta-\eta|^2\), at **all finite real parameters**.
One reconstruction kernel has forward KL at most
\(C\varepsilon_{L,N}|\theta|^2\). Thus bounded parameter sets are preserved
when \(\varepsilon\to0\), and the same conclusion on growing balls
\(|\theta|\le A_L\) holds whenever \(A_L^2\varepsilon\to0\).

### Strong topology, rather than a separate record for each probe

Choose \(h>3/2\), \(m>3/2\) with \(2m-s>3/2\), and
\(\rho(u)=(1+|u|^2)^{-m}\). With Fourier convention
\(\widehat T(p)=\int e^{-ip\cdot x}T(dx)\), put
\[
 \|T\|_{H^{-h}}^2=(2\pi)^{-3}\int(1+|p|^2)^{-h}|\widehat T(p)|^2dp,
 \qquad b_h=(2\pi)^{-3}\int(1+|p|^2)^{-h}dp<\infty.
\]
The norm squared of \(\delta_u\) is \(b_h\). Absolute summability of
\(\rho(x/L)\) makes \(\rho\mathcal X_L\) a bounded Hilbert-valued
variable for each fixed \(L\). The one-sample random measure in RQ16 has
finite second Hilbert moment because \(\sum_x\rho(x/L)^2/w(x/L)<\infty\).
Hilbert-space variance of an independent average, conditional on \(\sigma\),
then gives the exact identity
\[
 \begin{split}
 E_J\|\rho(\mathcal Z_{L,N}-\mathcal X_L)\|_{H^{-h}}^2\mid\sigma
 =\frac1N\left\{
   \frac{b_hW_L}{\Gamma_L^2}
         \sum_x\frac{\rho(x/L)^2}{w(x/L)}
       -\|\rho\mathcal X_L\|_{H^{-h}}^2\right\}
 \le C_{s,m,h,\psi}\varepsilon_{L,N}.
 \end{split}
 \tag{RQ21}
\]
The integrable polynomial tail \(\rho^2/w\) and a unit-cube comparison
bound its lattice sum by \(CL^3\). The right side is uniform in the full
spin configuration. There is no volume boundary and no integer-scale
restriction in this estimate.

For every bounded set \(\mathcal B\subset\mathcal S\),
\[
 \sup_{f\in\mathcal B}|T(f)|
 \le\|\rho T\|_{H^{-h}}
                  \sup_{f\in\mathcal B}\|f/\rho\|_{H^h}.
\]
The second factor is finite, since multiplication by \(1/\rho\) maps
Schwartz space continuously to itself. RQ21 therefore implies that the
field difference tends to zero in probability in the **strong** Schwartz
dual whenever \(N/n_*(L)\to\infty\). It is one record and one random
distribution for every probe.

Under the original zero-field state, the already reviewed signed Schwartz
moment envelope bounds every fixed \(L^p\) norm of \(\mathcal X_L(f)\).
RQ18 bounds the norms of \(\mathcal Z_{L,N}(f)\) whenever \(\varepsilon\)
is bounded. Expand a difference of two products by changing one factor at
a time and apply Hölder. All fixed finite mixed moments then differ by
\(O_{f_1,\ldots,f_k}(\sqrt\varepsilon)\) when \(\varepsilon\to0\).
No stochastic independence between probe errors is needed.

## 5. A common record on a physical scale interval

Fix \(b>1\), let \(L_t=Re^t\), \(0\le t\le\log b\), and sample **once**
using \(\pi_{R,x}=w(x/R)/W_R\). In this section the same locations are used
for all physical scales in the interval. Set
\[
 a_{i,t}(x)=\Gamma_{L_t}^{-1}f_i(x/L_t),\quad
 X_{i,t}=S(a_{i,t}),\quad
 Z_{i,t}=\frac1N\sum_j\frac{a_{i,t}(J_j)}{\pi_{R,J_j}}\sigma_{J_j}.
 \tag{RQ22}
\]
The inherited real-source derivative estimate RE28--RE29 gives bounded
\(D\log\Gamma_L\) and fixed-ratio comparisons. Schwartz decay then yields
directly
\[
 \sup_x\frac{|a_{i,t}(x)|+|\partial_ta_{i,t}(x)|}{w(x/R)}
                    \le C_{b,f_i,s}/\Gamma_R.
 \tag{RQ23}
\]
Indeed \(\partial_t a_{i,t}=\Gamma_{L_t}^{-1}
[-(x/L_t)\cdot\nabla f_i(x/L_t)-(D\log\Gamma_{L_t})f_i(x/L_t)]\);
the physical arguments range over a fixed dilation interval and the
denominators are uniformly comparable there. This proves RQ23 without
differentiating a changing sampling distribution.

For the two actual sources
\(h=\sum_i\theta_i a_{i,t}\), \(k=\sum_i\eta_i a_{i,u}\), the same sample
is unbiased for both. Decomposing their difference in the two possible
orders gives
\[
 \sup_x\frac{|h(x)-k(x)|}{\pi_{R,x}}
 \le C\frac{W_R}{\Gamma_R}
       \{ |\theta-\eta|+
                     \min(|\theta|,|\eta|)|t-u|\}.
 \tag{RQ24}
\]
Apply the proof of RQ10 to the scalar difference source. The lost divergence
between these two true magnetic laws is at most
\[
 C\frac{n_*(R)}N
       \{ |\theta-\eta|+
                     \min(|\theta|,|\eta|)|t-u|\}^2.
 \tag{RQ25}
\]
This is valid in both orientations and for all finite real parameters.
The same record contains the continuous source path and its derivatives.
The directional Fisher loss, proved from RQ5 for the derivative source,
is bounded by
\[
 C\frac{n_*(R)}N (|\dot\theta|+|\theta|\,|\dot t|)^2.
 \tag{RQ26}
\]
Only the fixed-ratio interval enters the constant. There is no artificial
endpoint error floor when the sources approach one another. These are
estimates on loss under observation; the original physical-scale drift
itself is still present in the record.

## 6. The actual finite-noise channel at the critical query scale

Take the optimized positive reference sampler in RQ7--RQ8, with
\[
 X=X_L(\psi),\quad B=B_L=\Gamma_L^{-1}\sum_x\psi(x/L),\quad
 Z=\frac B N\sum_{j=1}^N\sigma_{J_j}.
 \tag{RQ27}
\]
Here \(E_0X^2=1\), \(B^2\asymp n_*(L)\to\infty\), and the reference
is nonnegative. Conditional on the full original configuration, each
sampled sign has mean \(X/B\). Its entire joint sign law depends on the
configuration only through this scalar. Thus, even if the locations are
discarded, the actual observed signs are conditionally independent with
\[
 P(\sigma_{J_j}=+1\mid X)=\tfrac12(1+X/B).
 \tag{RQ28}
\]
This is conditional independence of repeated random queries given the
full configuration, and hence given the sufficient scalar for their sign
law. It makes no independence assertion for spins at fixed locations.
Keeping the queried locations gives a richer record; this section concerns
the signs or their sum only.

Suppose \(N=N(L)\) are deterministic positive integers such that
\(N/B_L^2\to t\in(0,\infty)\), as every real \(L\to\infty\).
Then along any sequence on which \(X_L(\psi)\) converges in law to
\(X_\infty\),
\[
 \boxed{(X_L(\psi),Z_L-X_L(\psi))
       \Longrightarrow (X_\infty,t^{-1/2}\mathsf G),}
 \tag{RQ29}
\]
where \(\mathsf G\) is a standard Gaussian independent of \(X_\infty\).
All fixed mixed moments of these two variables converge as well. This is
an actual sampling-noise limit at a finite query-to-signal ratio; the law
of \(X_\infty\) is not assumed to be Gaussian or unique.

Here is a direct proof, including the varying-input issue. For real \(u\),
the conditional characteristic function of the sampling error is exactly
\[
 e^{-iuX}\{\cos(uB/N)+i(X/B)\sin(uB/N)\}^{N}.
\]
Uniformly for \(|m|\le1\) and \(|q|\le1/4\), Taylor expansion on the
principal zero-free neighborhood of one gives
\(\log(\cos q+im\sin q)=imq-(1-m^2)q^2/2+O(|q|^3)\).
Apply this with \(m=X/B\) and \(q=uB/N\). The error in its exponent
is \(O_u(B^3/N^2)\), tending to zero uniformly in the configuration.
The main centered exponent is \(-u^2(B^2-X^2)/(2N)\). Since
\(E_0X^2=1\), its replacement by \(-u^2B^2/(2N)\) costs at most
\(u^2/(2N)\) in mean. Therefore, for every measurable \(g_L\) with
\(|g_L|\le1\),
\[
 \left|E_0[g_L(X)e^{iu(Z-X)}]
              -e^{-u^2/(2t)}E_0g_L(X)\right|\longrightarrow0.
\]
Taking \(g_L(x)=e^{ivx}\) proves RQ29 by characteristic functions.
The normalized positive source satisfies \(E_0e^{vX}\le e^{v^2/2}\)
by the inherited Ising moment bound. RQ6 gives a uniform subgaussian
proxy \(B^2/N\) for the error. Hölder and these two bounds give uniform
integrability of every fixed mixed moment, completing the assertion.

Consequently, at this fixed positive ratio, the scalar laws of \(Z_L\)
converge along the whole real-scale family if and only if the scalar
laws of \(X_L(\psi)\) do. One direction follows from RQ29. For the other,
the unit-variance subgaussian bound makes \(X_L\) tight. Every one of its
subsequential limits must convolve with \(N(0,t^{-1})\) to give the same
declared limit of \(Z_L\). Gaussian characteristic functions are nowhere
zero, so convolution is injective. All subsequential limits coincide,
and tightness gives full convergence. The limiting laws are related by
Gaussian convolution. This equivalence is scalar and does not identify
which limiting law, if any, occurs in the original model.

There is also an exact check on the fourth-cumulant effect. For falling
factorials \((N)_j=N(N-1)\cdots(N-j+1)\), the independent conditional
sign calculation gives
\[
 EZ^2=1-1/N+B^2/N,
\]
\[
 EZ^4=\frac{(N)_4}{N^4}EX^4
       +\frac{B^2[6(N)_3+4(N)_2]}{N^4}
       +\frac{B^4(3N^2-2N)}{N^4}.
 \tag{RQ30}
\]
The terms enumerate four distinct labels, the pair/singleton and
triple/singleton patterns, and the double-pair/all-equal patterns.
Global spin flip centers both variables. Since \(EX^4\le3\), expansion
of \(EZ^4-3(EZ^2)^2\) for \(N/B^2\to t\) yields
\[
 \kappa_4(Z)-\kappa_4(X)=O_t(B^{-2}),\qquad
 \frac{-\kappa_4(Z)}{(EZ^2)^2}
       =\left(\frac{t}{1+t}\right)^2[-\kappa_4(X)]+o(1).
 \tag{RQ31}
\]
The first big-O statement uses only that \(N/B^2\) eventually stays in
a compact positive interval, so it does not presume a rate for that ratio.
The added Gaussian noise attenuates a normalized fourth defect but does
not supply a positive original defect. The conditional binomial theorem
and its Gaussian approximation are not a replacement Gibbs measure or
an assumption about a continuum scaling field.

## 7. Interpretation, source scope, and failed upgrades

RQ3 and RQ21 give the explicit sufficient choice
\(N(L)=\lceil L^{5/3}\ell(L)\rceil\) with any \(\ell(L)\to\infty\).
Taking \(\ell(L)=\log(2+L)\) uses a vanishing fraction of the
\(L^3\)-scale number of sites. The count is finite even for the complete
Schwartz field and its noncompact sampling envelope. The sufficient
native query scale is the sharper \(N/n_*(L)\to\infty\), without selecting a
critical exponent.

The companion adaptive-query lower bound is a separately authored theorem,
with a separate nonauthor review gate. It is not a premise of RQ4--RQ26.
Its role, once accepted, is to locate the query scale from the other side.
No statement here makes a universal necessary condition
\(N/n_*\to\infty\) for arbitrary estimators, or says that every set of
\(N\) sites is informative.

The complete ENTRY.md, input/problem.md, input/README.md and repository
AGENTS.md were read at the beginning of the batch; AGENTS2.md was not read.
Only the assigned unit is edited. The full target, including fixed pure
powers, all real meshes, non-Gaussianity, full scalar OS and finite-image
Möbius covariance, remains unproved and unrefuted.

Sources and actual use:

- Galicza--Pete v2: directly read the introductory definitions (including
  the specified nonadaptive subsets), all of Lemma 3.1's returned proof,
  Proposition 3.2's full proof, and Corollary 3.3 with its susceptibility
  convention. The relevant PDF text is printed pages 19--22. This is an
  antecedent and attribution, not an additional premise of the calculations
  above. Its other 77-page results are not claimed to have been read.
- [RE07](retained-magnetic-experiment-batch-07.md), final 957 LF,
  SHA256 `37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8`:
  the original-state source envelope and physical derivative estimates are
  inherited reviewed inputs. Section 10 was written by root in batch 07;
  its general theorem was reread for comparison but is **not** used to
  prove the sharper RQ10. Its complete nonauthor
  [review](../msg/review-retained-magnetic-experiment-batch-07.md) is part of
  the prior published proof gate, not a new independent vote by this author.
- [AM](amplitude-mechanism.md) and RQ2's source comparisons are already
  adopted original-state inputs. Their entire earlier ancestry was not
  reaudited merely to repeat RQ3. No stronger susceptibility exponent or
  pure-power law is assumed.
- The bounded-variable exponential estimate, conditional-sampling entropy
  comparison, Fisher bound, Hilbert second-moment identity and conditional
  binomial limit are proved
  here. No unmentioned statistical asymptotic theorem is invoked.

Stopped or limited routes are recorded explicitly. Applying RE40--RE45
would introduce an unnecessary exponential parameter factor; RQ13 removes
it using the stronger conditional unbiasedness available for this sampler.
The random-spin estimator does not create an independent Ising block law.
Small reconstruction error transfers any limit law and its fixed moments;
it does not select that law, make the original physical scale process
Cauchy, or fix \(\Gamma_L/L^{3-\Delta_\sigma}\).
The statement of RQ11 is a forward-divergence reconstruction bound;
a matching all-parameter reverse-divergence bound for \(K_0\pi_\theta\)
has not been derived by the displayed argument.

No mathematical program or numerical experiment was run for this proof.
The review and publication identities will be recorded separately after
the mathematical text is frozen.
