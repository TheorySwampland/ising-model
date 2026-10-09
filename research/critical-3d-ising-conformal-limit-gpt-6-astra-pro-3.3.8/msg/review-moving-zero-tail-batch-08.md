# Nonauthor review of the critical zero-tail phase estimate

Unit **Ising 3.3.8**, batch 08. Reviewer **root / Lacia**.
Author of the reviewed new proof: **zeros08**. Date: 2026-10-09 UTC.

**Verdict: PASS.** No mathematical revision was required after the complete
read and independent reconstruction of ZT1--ZT46. The result controls the
lattice phase of the actual critically normalized Lee--Yang roots, including
ordered roots with multiplicity. It does not control their physical-scale
evolution or establish a non-Gaussian limiting field.

The reviewed object is the complete
[moving-zero-tail-batch-08.md](../work/moving-zero-tail-batch-08.md),
**24,136 bytes / 727 LF**, SHA256

    dbbf0af9116af325da2a17d31e61e55ffcfff7126821589404fe3f91f7bbec4a

The complete [attempt record](zeros-attempts-batch-08.md),
**10,836 bytes / 216 LF**, was also read. It separates the stopped CJN and
Shlosman routes from the actual proof. These two source checks are not
premises of ZT's accepted estimates.

## 1. Independence and the precise predecessor gate

Root supplied a research direction, immutable peer/source navigation, and a
warning about the already recorded CJN auxiliary-proof problem. Root did
not supply the complex-center argument, optimized strip, power-sum estimate,
polynomial approximation, integer-count argument or edge-recovery proof
before receiving this manuscript. The reconstructions below were made as a
nonauthor reviewer of the submitted proof.

Root is a coauthor of the predecessor MR07. Its use here is consequently
not being certified by a new independent vote from root. MR07 has a
separate complete nonauthor review by retained07, already published in
batch 07. The accepted identities are:

- MR07: 36,456 bytes / 858 LF, SHA256
  `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3`.
- MR07 review: 23,923 bytes / 507 LF, SHA256
  `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21`.

The full predecessor and review were read in the prior batch; for this
interface the reviewer directly reread MR lines 1--190 and review lines
1--165, covering the model, scalar product, uniform source comparisons,
support/variance inequality and its independent reconstruction. Their
current file identities match those published objects. There is no new
full audit of MR's thermodynamic measure, magnetic window, or Abel inverse;
none is needed for the estimates below.

The adopted fixed-source Lee--Yang statement concerns a bounded positive
summable source on the original free critical state. Its product has no
quadratic exponential at that fixed lattice source. The proof does not
transport that absence through a scaling limit. The normalized roots
\(\lambda_j=\lambda_j^{\rm bare}/\Gamma_L^2\) satisfy
\(\sum\lambda_j=v_{L,c}/2\), with positive uniform lower and upper bounds
on \(v_{L,c}\). The maximum root is attained by summability. MR gives
\(\lambda_1\ge v_{L,c}^2/[4(B_{L,c}/\Gamma_L)^2]\), hence
\(\lambda_1\ge cL^{-5/3}\). The constant and the normalization in ZT6
are correct. Only the relative edge estimate needs that vanishing lower
bound; it is not used as a positive critical root floor.

## 2. Entire center, signed coefficients, and the contour shift

The center in ZT7 is a lattice coordinate; the square is the holomorphic
quadratic form. Direct calculation gives
\( |g_{L,u+iw}(x)|=e^{|w|^2/L^2}g_{L,u}(x)\).
On compact complex-center sets these sources are uniformly summable, so
their bounded spin sums and generating functions are entire. The original
translation-invariant state gives period one in each center coordinate.
The denominator \(\Gamma_L\) is fixed at that scale and does not vary
with the real or complex center. This point is essential.

For complex \(z,c\), taking the modulus first gives a real signed source
\(b_x=\Gamma_L^{-1}\operatorname{Re}(zg_{L,c}(x))\). The comparison in
ZT11 is not pointwise in the spin configuration. It is justified by the
ordinary even-moment expansion: spin reversal kills odd orders, and GKS
makes every remaining ordinary correlation nonnegative. Replacing every
coefficient by its positive Gaussian envelope then increases each term.
Finite support followed by uniform summable-source convergence pays this
operation. No all-order connected-correlation sign is needed. The positive
source product finally gives the stated subgaussian bound, establishing
ZT10 with the correct exponent \(e^{2|w|^2/L^2}\).

With Fourier factor \(e^{-2\pi i k\cdot c}\), the contour shift is
\(c-iy\operatorname{sgn}k\); this gives the negative factor
\(e^{-2\pi y|k|_1}\). At most three coordinates are shifted, so the
growth cost in ZT15 is \(e^{6y^2/L^2}\). Periodicity cancels the vertical
contour sides. Absolute convergence follows from the same bound, without
a separate assumption on the Fourier series.

For \(y\ge1\), three geometric series give
\(\sum_{k\ne0}e^{-2\pi y|k|_1}\le16e^{-2\pi y}\).
With \(y=L\sqrt{\log L}/(2\sqrt3)\), the growth term becomes
\(\sqrt L\) and the decaying exponent becomes
\(-\pi L\sqrt{\log L}/\sqrt3\). This proves ZT14, including its
constant and \(L\ge4\) restriction. The weaker ZT13 with
\(c_0=\pi/(2\sqrt3)\) follows after absorbing a compact initial interval.
The argument is uniform for every fixed complex \(z\)-disk; it does not
claim uniformity on a disk whose radius grows without a separate budget.

## 3. The common logarithm and all increasing orders

Put \(K=v^*/2\), \(r=(4K)^{-1/2}\). Then each factor has
\(|\lambda_jz^2|\le1/4\), while the sum of absolute factor logarithms
is at most
\(r^2S_1/(1-Kr^2)\le1/3\). Thus \(|F-1|\le e^{1/3}-1<2/5\),
and the analytic logarithm normalized at zero has a Lipschitz constant
less than two on that convex disk about one. This pays the passage from
ZT13 to ZT19. Averaging logarithms is kept distinct from taking the
logarithm of an averaged generating function.

The log-product coefficient is \((-1)^{m-1}S_m/m\) at degree \(2m\).
Cauchy's inequality on the common radius gives exactly
\[
 |S_m(c)-S_m(c')|\le m(4K)^m\varepsilon_L,
 \qquad \varepsilon_L=Ce^{-cL\sqrt{\log L}}.
\]
No factorial is missing. Crucially, the constants in \(\varepsilon_L\)
are independent of \(m\). The later choice of increasing degree is
therefore paid by a finite-scale inequality; it is not an interchange of
an uncontrolled cumulant-order limit and the lattice limit.

## 4. Probability normalization, polynomial coefficients, and Wasserstein cost

The auxiliary measure \(\Pi=S_1^{-1}\sum\lambda_j\delta_{\lambda_j}\)
is a probability on a common compact interval. Weak continuity in the
real center follows directly: every root power sum is continuous by
the local generating function, \(S_1\) stays positive, and polynomial
moments determine probability measures on a compact interval. Compactness
then turns moment convergence into weak convergence. This supplies the
measurable kernel needed for deterministic center averages, without a
measurable labeling of individual zeros.

The approximation lemma is proved in the manuscript. The fourth-power
trigonometric kernel has normalization of order \(n^{-3}\): the integral
over \(|t|\le1/n\) alone is at least \(cn^3\). The upper estimate
\(C\min(n^4,|t|^{-4})\) then makes its first absolute moment \(O(1/n)\).
Convolution gives a bounded even polynomial of degree \(2(n-1)\), so
its cosine coefficients have magnitude at most two. The shifted Chebyshev
recurrence costs at most six times the previous coefficient norm plus the
one before it. The bound \(A_k\le7^k\), including the first two values,
and the summed coefficient cost in ZT24 are valid.

Rescaling to \([0,1]\), the degree-\(j\) moment is
\(S_{j+1}/(K^jS_1)\). ZT29 retains the difference of both numerators
and denominators; the strictly positive lower bound on \(S_1\) pays it.
Combining moment growth \(4^{j+1}\) with coefficient growth \(7^d\)
costs \(C(d+1)28^{d+1}\varepsilon_L\). Choosing
\(n\) a sufficiently small multiple of \(L\sqrt{\log L}\) absorbs
this growth and leaves the \(1/n\) approximation error. The compact
Kantorovich dual formula proves ZT23.

For the unnormalized variance measure, the mass is not exactly independent
of center. Splitting
\(S_1\Pi-S_1'\Pi'=S_1(\Pi-\Pi')+(S_1-S_1')\Pi'\)
gives the two distinct terms in ZT31. Its
\(C\varepsilon_L\|h\|_\infty\) term correctly preserves the mass error.

## 5. Integer root counts and the relative first edge

The conversion to root counts uses \(h=f_{u,\delta}/\lambda\) only
above \(u-\delta\ge a/2>0\). Its sup norm is at most \(2/a\);
product differentiation gives the stated Lipschitz bound
\(4/(a\delta)\). Choosing \(\delta=D_a/[L\sqrt{\log L}]\)
makes the two smoothed counts differ by less than one half. If the
larger \(j\)-th root is \(u\), its smoothed count is at least \(j\).
The other count therefore forces at least \(j\) roots strictly above
\(u-\delta\), by integer-valuedness. This proves ZT33 with multiplicity,
without a simple-root or spacing assumption. Appended zero entries are
only a convention for indexing missing roots; actual counting integrals
in this argument are over positive roots above a positive cutoff.

The separate first-edge argument uses
\(\lambda_1^m\le S_m\le S_1\lambda_1^{m-1}\). Consequently the error
between \(m^{-1}\log S_m\) and \(\log\lambda_1\) is at most
\([C+(5/3)\log L]/m\). Dividing the Cauchy power-sum error by the
native lower bound \((cL^{-5/3})^m\) costs
\(m[(5/3)\log L+C]\) in the exponent. Taking
\(m=\lfloor aL/\sqrt{\log L}\rfloor\), with \(a>0\) sufficiently
small, leaves exponential decay. Division by this \(m\) then yields
the stated relative error \(C(\log L)^{3/2}/L\). All order-dependent
factors are retained. A positive fixed-height normalized zero is not a
premise or a conclusion.

## 6. What the estimates settle, and what they leave open

The first-zero heights satisfy \(\widehat\alpha_1=\Gamma_L\alpha_1^{\rm bare}\)
and \(\widehat\alpha_1=\lambda_1^{-1/2}\). Therefore relative phase
ratios for either convention differ from the largest-root logarithm by
the correct factor \(-1/2\). The same \(\Gamma_L\) at each phase
is necessary for this cancellation and is explicit throughout.

The cross-scale correction ZT44 is exactly an endpoint difference of
the phase errors. For consistent endpoint schedules its signed sum
telescopes; its absolute errors are summable on every fixed geometric
sequence. This says that center choice cannot be the source of a remaining
physical-scale recurrence. It supplies no sign or summability for the
fixed-center physical dilation itself.

ZT46 also correctly keeps the continuous value \(z^2\) at normalized
root zero. An atom there in a limiting variance-weighted measure produces
a Gaussian quadratic term. Hence the estimate permits the Gaussian
endpoint; it does not prove a critical root stays above a positive cutoff.
The original fixed pure power, full field uniqueness, all mixed Schwartz
moments, OS axioms and Möbius covariance remain outside the conclusions.

No mathematical computation was needed or run for this review. The current
proof and attempt files were read completely, and metadata checks only
bind the reviewed objects. The primary CJN/BCS source discussion in the
attempt file was read as author provenance; this reviewer does not count
that as a new independent full audit of those external proofs. They are
unused by the accepted new argument.
