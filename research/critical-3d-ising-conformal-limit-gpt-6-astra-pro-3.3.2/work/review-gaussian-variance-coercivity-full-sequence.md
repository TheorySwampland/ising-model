# Independent review: exact Gaussian-source variance coercivity

Date: 2026-10-06. Reviewer: full-sequence branch. Complete proof reviewed: `/workspace/scratch/721cd34a7607/gaussian-variance-spectral-coercivity.md`. The complete mathematical draft was read, and the final simplification and precision changes were checked separately. Final reviewed SHA256: `db85feb96916ba75e8ed983c94f9773faa3cdcd54129d8922a4ca80f12f4abf9`.

## Verdict and scope

All displayed assertions pass. The argument proves a uniform strict curvature inequality for the exact Gaussian-source variance, an exact three-scale comparison, a signed exponentially small comparison between two overlaps, and a strict negative DLR contact response. It does not prove that the centered scale drift is integrable, that the unknown anomalous exponent exists, or that scalar or field laws have a unique full-sequence limit.

No tests were added or rerun for this review. The checks below are analytic. The two nonblocking precision suggestions—representing the spectral torus by a half-open fundamental domain and removing artificial prose line breaks—have been incorporated. The replacement of the bounded-ratio estimate by the exact bound \(F(m)/F(T)\le(T/m)^3\) is valid and strengthens its scope.

## Exact variance and spectral representation

* At each fixed positive real \(N\), the Gaussian lattice source and any fixed number of its scale derivatives are absolutely summable. Bounded spins therefore justify the source, covariance and derivative calculations directly in the prescribed infinite state. There is no finite-volume exchange hidden in this argument.

* The completing-square identity in (2.3) has the correct Gaussian factor \(e^{-|z|^2/(4N^2)}\) and center shift \(z/2\). The centered lattice sum is uniformly comparable to \(N^3\), including half-integer centers. Dyadic displacement shells and the all-ratio sliding estimate then give \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\), with rounding absorbed in fixed constants. For \(s=N^2\), this indeed gives \(F(T)/F(s)\le C(T/s)^{-1/2}\).

* Raw variance is nondecreasing because both source weights and all entries of \(G\) are nonnegative. Hence, exactly for every \(0<m\le T\),

  \[
  \frac{F(m)}{F(T)}
  =\frac{V_{\sqrt m}}{V_{\sqrt T}}\left(\frac{T}{m}\right)^3
  \le\left(\frac{T}{m}\right)^3.
  \]

  In particular \(F(s/2)/F(s)\le8\) and \(F(R^2s)/F(s)\ge R^{-6}\). These facts use no lower critical power envelope.

* The covariance spectral measure has total mass \(G(0)=1\); no Lebesgue density is required. The convention \(G(x)=\int e^{ip\cdot x}\rho(dp)\) accounts for the normalization \((2\pi)^3s^3\) in \(F\). Poisson summation gives the stated exact double sum with latent energy

  \[
  E_{a,b}(p)=\frac{|p+2\pi a|^2+|p+2\pi b|^2}{2}.
  \]

  A bounded energy interval permits only finitely many index pairs, uniformly in \(p\in[-\pi,\pi)^3\), so the pushed-forward measure is locally finite. Its Laplace transform is finite for every \(s>0\), and a smaller exponential parameter dominates each differentiated energy power. All Poisson terms remain in this representation.

## Curvature and the three-scale bound

* With dimensionless \(\lambda=sE\), the derivative convention \(t=\log N=\tfrac12\log s\) gives exactly

  \[
  k=3-u,\qquad \dot u=2(u-v),\qquad
  \dot k=2(v-u),\qquad
  (\log F)''(s)=v/s^2.
  \]

  In particular, the factors of two and the shift by three in the exponent process are correct. Nonnegativity of \(E\) and monotonicity of \(V\) give \(0\le u\le3\). The displayed uniform moment bound follows from \(x^re^{-x}\le C_re^{-x/2}\) and the exact ratio bound above.

* The auxiliary Laplace overlap is \(F((s+T)/2)/\sqrt{F(s)F(T)}\). A fixed large ratio \(T/s=R^2\) makes it at most one half. Under the \(s\)-tilted law, with \(W=e^{-c_R\lambda}\), \(c_R=(R^2-1)/2\), its squared normalized mean is precisely this overlap squared. Thus

  \[
  \operatorname{Var}W\ge\tfrac34\mathbb EW^2
  =\tfrac34\frac{F(R^2s)}{F(s)}
  \ge\tfrac34R^{-6}.
  \]

  The Lipschitz bound \(\operatorname{Var}W\le c_R^2v\) gives the stated positive uniform \(d_0\). This step does not assume that small variance implies a bounded density, nor any separate mixing theorem.

* Since \((\log F+d_0\log s)''\ge0\), its midpoint inequality gives the overlap factor \((2\sqrt{sT}/(s+T))^{d_0}\). Restoring the prefactor \(s^3\) yields exactly the exponent \(3-d_0\) in (1.4) and the reciprocal normalization in (1.5). There is no omitted multiplicative constant in those two inequalities.

* The upper bound \(k\le3-d_0\) follows from the future differential inequality for \(u\): if \(u<d_0\) at one scale, \(\dot u\le2(u-d_0)\) forces a negative value at a later scale, contradicting \(u\ge0\). Likewise the derivative of \((u-d_0)/s\) is exactly \(-(v-d_0)/s^2\). This proves the stated nonnegative decreasing weighted drift without supplying a sign for \(\dot k\).

## Actual versus auxiliary overlaps

* Both vectors \(\mathsf A_s,\mathsf B_s\) in (5.1) have norm one in the stated Hilbert space. Their inner products are respectively the Laplace overlap and the covariance of the two actual Gaussian-source variables. This separates a latent spectral construction from the common-spin coupling.

* For every nonzero Poisson index, \(|p+2\pi a|^2\ge\pi^2\). The index tail is uniformly exponentially small in \(s\); no density or boundary-mass assumption on \(\rho\) is needed. The diagonal spin contribution supplies \(F(s)\ge cs^{-3/2}\), so normalization costs only a polynomial factor. The exact squared norm difference is

  \[
  \frac{2}{F(s)}\int r_s(p)
       \bigl(r_s(p)-e^{-sA_0(p)/2}\bigr)\rho(dp).
  \]

  This proves the exponential error uniformly for every \(T\ge s\), including arbitrarily large ratios.

* Pointwise Cauchy--Schwarz gives \(r_{(s+T)/2}^2\le r_sr_T\). Hence the actual overlap is at least the auxiliary one, and the signed error in (5.4a) has the correct direction. Combining this with the norm estimate proves (1.6); the proof does not incorrectly drop its exponential error.

* Conditional on \(p\), the two Poisson indices are independent and have distribution \(\pi_{s,p}\). The conditional mean of \(\lambda\) is \(s m_s(p)\), and its conditional variance is \(s^2\operatorname{Var}_{\pi}A/2\). Differentiating the physical spectral vector gives multiplier \(u-sm_s(p)\). Therefore the exact decomposition (5.5), including its factor \(s^2/2\), is correct. Its remainder is nonnegative and exponentially small by the same index tail bound with an energy polynomial. The conclusion \(\|\dot Y_N\|_2^2\asymp1\) is about this particular common-spin coupling and is correctly separated from convergence in law.

## Theta product and DLR contact sign

The primary products were independently opened and checked at [NIST DLMF (20.5.3)--(20.5.4)](https://dlmf.nist.gov/20.5). At zero argument, their common factors cancel to give precisely the squared ratio in (6.2). Poisson summation maps the half-integer shifted Gaussian to \(\theta_4\), so the stated theta quotient has the correct order.

* On each compact interval of positive \(N\), the logarithmic terms and their differentiated terms are bounded by summable geometric sequences with one polynomial index factor. The derivative is therefore legitimately termwise and equals

  \[
  \frac{d}{dN}\log r(N)
  =8\pi^2N\sum_{n\ge1}
  \frac{(2n-1)q^{2n-1}}{1-q^{2(2n-1)}}>0.
  \]

* The three-dimensional shift separates by coordinate parity, so the exact spatial identity for \(V_N/\mathcal A_N\) has the factor \(r(N)^{o(z)}\). Every summand is nondecreasing, and a nonzero separation with \(G(z)>0\) makes its derivative strictly positive. Gaussian domination of the differentiated sums is uniform on compact scale intervals. Thus the sign holds for every real \(N>0\), not just asymptotically.

* The DLR contact formula gives \(\mathbb E[D_x\sigma_y]=\kappa\mathbf1_{x=y}\). Contracting once with the source and once with its derivative gives \(\mathbb E[T_NY_N]=1\) and \(\mathbb E[T_N\dot Y_N]=j_N-k_N\), with the stated denominator \(\kappa b_G\mathcal A_N\). This is exactly minus one half the logarithmic derivative of \(V_N/\mathcal A_N\), so its sign is negative. The Poisson estimate \(j_N=3/2+O(e^{-cN^2})\) is sufficient for the final lower bound on \(k_N\), with polynomial factors absorbed by reducing \(c\).

## Preserved logical boundary

The native input is the all-ratio sliding infrared estimate, together with positive covariance and its spectral representation. No assumption about radiality of a scaling limit, growing-window IIC convergence, or a pure critical power enters. The cited infrared statement is the dimension-three auxiliary theorem, not the external paper's four-dimensional Gaussian limit theorem. A homogeneous \(F(s)=Cs^{-\alpha}\) has \(u=v=\alpha\), so positive curvature is compatible with exact scaling. The proof leaves the sign and integrability of \(v-u\) unresolved and does not turn a positive Hilbert-space dilation speed into nonconvergence of laws.
