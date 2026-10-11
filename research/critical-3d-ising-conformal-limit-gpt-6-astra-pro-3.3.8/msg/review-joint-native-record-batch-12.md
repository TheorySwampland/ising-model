# Independent review of the joint native dilation record

Reviewer: **audit_base**. Author: **root / Lacia**. Unit **Ising 3.3.8**,
batch 12. Reviewed file: `work/joint-native-record-batch-12.md`.
Reviewed SHA-256:
`7c50b296297d11f4465eb8e5fd68d773a9078dca540ff1391ff1385e736db682`.

Verdict: **accepted for the stated original-model, fixed finite family,
fixed positive noise, and inherited-input scope**. I read the manuscript
in full and reconstructed JN1--JN24. I also read the actual DI33 Fourier
argument, rather than treating the scalar summary as a black-box review.
No mathematical correction to the new proof is required. The unproved
information-length bound at the end is a real remaining hypothesis and
is not silently supplied by this acceptance.

This is a nonauthor review of this manuscript. It does not independently
recertify every theorem in the adopted DSS, susceptibility, and prior
field-tightness chains.

## 1. JN1--JN6: the actual moving profiles and common normalization

The physical derivative of f_i(x/L) is
-(x/L) dot grad f_i(x/L), with the macroscopic xi_i and s_i held fixed.
This is different from varying a Gaussian width about a fixed lattice
center, and the manuscript uses the correct derivative.

For each fixed family, these derivatives and the f_i themselves have
one broader centered positive Gaussian envelope. The bounded logarithmic
slope of A gives the same envelope for V_i. Applying the inherited
entrywise signed-field covariance bound with absolute coefficients gives
the uniform joint sub-Gaussian bound JN4. The needed variance estimate is
for this positive envelope; it does not require covariance Loewner
monotonicity under a signed field. Arbitrarily many fixed derivatives
are locally summable, so differentiating the actual spin sums at a fixed
t is legitimate.

Gaussian lattice sums give W_i comparable to L^3, with bounded relative
first derivative. Together with the original A^2 comparable to L^3 chi,
this proves B_i comparable to B, B^2 comparable to L^3/chi and B^2 at
least cL. The Fisher variance of the moving sampling law is a Gaussian
polynomial moment and is uniformly bounded. No derivative of the
integer-valued susceptibility cutoff is taken.

Only the upper susceptibility bound is needed for B^2 at least cL and
the eventual integrability of the observation error. The lower
susceptibility estimate is a retained inherited input, not a new result
of the count experiment.

## 2. JN7--JN12: exact joint law and every coordinate correction

The product in JN8 is a product **conditional on one full spin
configuration**. Independent locations remain independent conditional
on that configuration even when locations repeat. Integrating the
product against the same joint law of X preserves the inter-probe
dependence. Nothing in the proof replaces it by a product of marginal
count laws.

Writing Z_i=X_i+epsilon_i, the conditional mean of epsilon_i is zero,
its conditional variance is v_i(1-X_i^2/B_i^2), and conditional
cross-covariances vanish. This proves exactly JN8a, including its
-C_ii/N_i diagonal correction and its unchanged off-diagonal entries.

For r_i=X_i/B_i, direct differentiation of the binomial kernel at a
fixed entire vector N gives

\[
 \partial_t\log K_i
 =\frac{(Z_i-X_i)(V_i-\beta_iX_i)}
        {v_i(1-r_i^2)}.
\]

Thus the correction in JN9 has the displayed positive sign and factor
beta_i/v_i. All m corrections are required. In particular, differentiating
an output-normalized statistic while omitting this term would not
produce the claimed physical count score.

The identities in JN10 hold with the other m-1 binomial factors still
inside the same expectation. Multiplication of the ith factor by its
success probability gives the N+e_i law; multiplication twice gives
the N+2e_i law. This proves both conditional moments on the positive
count support without a posterior factorization.

The endpoint estimate follows directly from

\[
 (\partial_t r_i)^2
 \le (1-r_i^2)\operatorname{Var}_{\pi_i}
                  (\partial_t\log\pi_i).
\]

At r_i=+/-1 the positive Gaussian support forces all queried spins to
have the same value and r_i is constant, so the conditional score has
the prescribed zero version. On the exceptional event |X_i|>B_i/2,
the latent Fisher bound is CN_i and the sub-Gaussian tail is
exponentially small. On its complement, the denominator replacement
has squared error bounded by

\[
 C B_i^{-4}E[X_i^4(V_i-\beta_iX_i)^2].
\]

The conditional sampling variance pays the remaining factor.
Conditional expectation is an L2 contraction. Summing a fixed number
of coordinates proves JN11. Correlations of X_i and V_j do not disturb
this argument.

## 3. JN13--JN17: common posterior denominator and its tails

The derivative in JN13 holds every coordinate of the noise vector
fixed. Its numerator is the time derivative of the joint Gaussian
mixture, and the posterior in it has one common joint denominator.
No invertibility of the field covariance matrix is needed.

Factoring out gamma_D(z), the remaining denominator is

\[
 E\exp\{z^{\mathsf T}D^{-1}X
              -X^{\mathsf T}D^{-1}X/2\}.
\]

Its Jensen lower bound is a positive constant because EX=0 and the
second moments are bounded. This proves JN15 uniformly on the compact
positive noise rectangle. For the upper bound, splitting at
|X|=|z|/2 gives Gaussian decay with constants controlled by m, K and
v_+. This is sufficient also for the quantitative exponent used below.

For Y equal to X or V, choose a small a>0 from JN4. Cauchy--Schwarz,
the exponential-square moment, and the linear exponential moment of X
bound the posterior expectation of exp(a|Y|^2) by C exp(C|z|^2).
Consequently the conditional tail is bounded by
min(1,C exp(C|z|^2-aR^2)). Its integral gives exactly the polynomial
posterior moment bound JN16, including for V correlated with X.

For clarity, the differentiated posterior identities are

\[
 \partial_{z_j}E[F\mid U=z]
 =E[\partial_{z_j}F\mid U=z]
    +\operatorname{Cov}(F,X_j/v_j\mid U=z),
\]
\[
 \partial_{v_j}E[F\mid U=z]
 =E[\partial_{v_j}F\mid U=z]
    +\operatorname{Cov}
       \left(F,\frac{(z_j-X_j)^2}{2v_j^2}\mid U=z\right).
\]

The constant -1/(2v_j) in the noise likelihood derivative cancels from
the covariance. Applying these formulas to the degree-two score
integrand gives the degrees two, three and four in JN17. It also gives
a polynomial times a Gaussian bound on grad(a^2 p), including the
supremum over a neighborhood of fixed radius. This stronger derivative
bound is actually available; a bare W^{1,1} assertion would not be
enough for arbitrary point quadrature in dimension m.

## 4. JN18--JN21: the local kernel and information energy

I checked the scalar antecedent DI33 directly. On |x/B|<=1/2,
the logarithm of the binomial characteristic function has error

\[
 C B^{-2}(x^2u^2+|x||u|^3+u^4)e^{-cu^2}
\]

after subtraction of iux-vu^2/2. The rest of the fundamental Fourier
interval has exponentially small modulus. Fourier inversion includes
the factor delta_i=2B_i/N_i. This proves the uniform scalar local bound
for every admissible count, every large real B_i and every integer N_i
in the fixed noise interval.

On the simultaneous central event, each binomial density divided by
delta_i is bounded uniformly. Product telescoping therefore gives
C B^{-2}(1+|X|^2), with constants allowed to depend on the fixed m.
This is a statement about the **conditional** kernels. Integrating
once gives JN18; integrating after multiplication by the joint score
numerator gives JN19. On the complement, the crude density product is
only polynomial in B, whereas the joint source tail is exponentially
small. All factors involving V are paid by JN4. No independence of
the coordinates of X or V is invoked.

On |z|<=R_B, R_B^2=v_- log B, the joint density is at least
cB^{-1/2}. The discrete mixture has the same lower bound up to a fixed
factor by JN18. Dividing the numerator and denominator errors by
this same joint lower bound proves JN21.

Conditional Hoeffding and JN4 give the vector tail with proxy K+v_+.
Jensen and conditional sampling fourth moments give E A_N^4<=C.
The polynomial posterior bound similarly controls E a(Z)^4. These
are enough for both L2 tails; no tail lower bound for the discrete
posterior is required.

For the energy comparison, the central density replacement costs
C B^{-2}(1+R_B^{m+4}). The full rectangular-grid Riemann error is
O(max_i delta_i): associate a cell with each lattice point, apply the
mean-value theorem within that cell, and integrate the uniform
polynomial-Gaussian majorant of the derivative over all cells.
The central truncation can be removed using that same majorant.
Deleting the cells beyond the actual count box costs an exponentially
small term because every B_i is comparable to B.

The successive L2 and square-root losses leave a strictly positive
power. The stated choice

\[
 \eta=\frac{v_-}{128m(K+v_++1)}
\]

is conservative. For example, the pointwise density bound obtained
above has decay at least exp[-|z|^2/(8m(K+v_+))] up to a fixed
constant; its grid tail and the square root still allow a larger
power after logarithmic polynomial factors are absorbed. Thus
JN20 does not rely on an untracked tail constant that could invalidate
the displayed eta.

## 5. JN22--JN24: staircase scheduling and strong field convergence

The scheduled N_i(t) is an evaluation choice only. Every derivative
in the count score is first computed at fixed N. Since
B_i^2/N_i=v_0+O(B^{-2}), the noise vector is eventually in a single
compact positive rectangle.

In the coupling with the same X,V,G, changing the square-root noise
matrix changes U by O(B^{-2}) in every fixed Lp. Applying JN17 along
the segment in both z and all noise coordinates gives the required
O(B^{-2}) comparison of the two scores in L2. This uses no derivative
of the integer staircase and no derivative of V. JN6 then gives
the integrable B^{-eta} error and hence both directions of JN24.

For a fixed positive noise, the mixture path is locally absolutely
continuous in L1 and its square root is locally absolutely continuous
in L2, with derivative ap^{1/2}/2. One direct justification is the
pointwise smooth mixture formula, the polynomial posterior bounds and
the uniform Gaussian density majorant on a compact time interval.
The finite Hellinger length therefore makes the square roots Cauchy
in L2. Norm one and nonnegativity survive in the strong L2 limit.
This gives a limiting probability density, rather than a defective
limit. Gaussian convolution injectivity and sub-Gaussian tightness
then select one joint X limit; uniform higher moments prove all
fixed mixed-moment limits.

The countable Gaussian family can indeed be chosen to have real
Schwartz-dense span. For example take g(u-q), g(u)=exp(-|u|^2),
q in Q^3. Rational finite differences approximate every derivative
of g in Schwartz topology. Those derivatives span all polynomials
times g, equivalently a rescaled Hermite basis, whose finite spans
are Schwartz dense. Continuity of translation supplies the rational
restriction.

For the field conclusion there is a concrete inherited tightness input,
not only one-test tightness. The positive covariance-envelope estimate
and the uniform Schwartz moment bound in GD5 give a bounded second
moment in a sufficiently negative harmonic-oscillator Hilbert space.
Its unit balls are compact in a weaker oscillator Hilbert space,
which embeds continuously into strong S'. This is the explicit argument
in GD04 section 7; CG02 section 7 gives a second weighted Sobolev
realization of the same required compactness. Multiplying by the
bounded deterministic ratio Gamma_L/A_t preserves the bound.

Any two tangent laws consequently agree on every finite Gaussian
subfamily by JN24, hence on its real linear span. Pathwise continuity
of tempered distributions extends characteristic-functional agreement
to every real Schwartz test, and the common separable Hilbert support
makes those evaluations law determining. This proves the full real-scale
strong-S' law conclusion under the stated **every finite subfamily**
hypothesis. Uniform high moments give uniform integrability for all
fixed real Schwartz mixed moments. Separate scalar length hypotheses
would not have sufficed, and the manuscript does not make that claim.

## 6. Source boundary and remaining mathematical gap

The own-unit antecedents actually read for this review were:

- `work/dilation-information-batch-11.md`: DI1--DI2,
  DI23--DI40, and the fixed-noise continuation argument.
- `work/gaussian-defect-transfer-batch-04.md`: GD1--GD6 and
  section 7's explicit oscillator tightness construction.
- `work/cell-gaussianization.md`: CG1--CG6 and section 7's
  explicit compact weighted Sobolev embedding.
- `work/source-velocity-batch-10.md`: SV1--SV4 and their
  stated original-model covariance-envelope scope.

These are the local copies of the fixed remote main
`36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`; the batch-12 manuscript
itself is the author draft identified by the hash above. No other unit
was modified, and no new Euclidean tangent or thermal theorem is needed
for this proof.

The remaining missing estimate is the actual finiteness of the joint
native information length for a Schwartz-determining collection. The
new integrable **observation error** does not imply that finiteness.
No present estimate fixes the pure-power normalizer, proves a positive
non-Gaussian limiting witness, or establishes special conformal covariance.
Acceptance of JN20--JN24 must retain these distinctions. No correction
of a proved new claim was needed.

