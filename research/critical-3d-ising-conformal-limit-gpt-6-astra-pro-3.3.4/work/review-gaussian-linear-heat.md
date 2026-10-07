# Independent review of the full-Gaussian linear heat certificate

Date: 2026-10-07, batch 8. Reviewer: root, independently of the
critical-deficit author. **Verdict: §§2–6 pass as actual-model theorems
and conditional consequences; §7 passes at its explicit source-screening
scope.** The complete local manuscript, and the complete fixed peer
Gaussian main and review, were read. The new plateau, matrix contraction,
Gaussian-tail energy, and real-scale conclusions were recomputed.

The reviewed main before its status edit has 17,854 bytes, SHA256
\(\texttt{0e7cb138891bd7a4ed31c1b54515e2ea6c10941997a74facebb92fc8d0c9360d}\),
Git blob
\(\texttt{027717836a25ecb834505be9463d38d9f2bd3f38}\).
It includes the explicit \(0<\varepsilon<1\) range in §7.

## 1. The infinite matrix preserves the full source

At fixed \(N\), the Gaussian coefficients are summable, and
\(\|M_N-M_N^{(R)}\|_\infty\le\sum_{|x|>R}w_N(x)\to0\).
Thus every fixed cumulant passes after the outer free-volume limit.
The finite signed-field Hessian premise is the previously independently
verified DSS input in deletion-transfer §1. No infinite-pressure
derivative or uniform critical susceptibility is required.

Finite principal positivity, Lebowitz entrywise positivity, the
repeated-spin diagonal identity, and matrix Cauchy–Schwarz have their
separate roles in (2.2). Applying the diagonal congruence first on finite
principal matrices avoids assuming boundedness of the infinite
\(\sqrt{w/F}\) multiplier. Each finite compression of \(A_N\) has trace
at most one, so the quadratic form extends to a positive bounded
operator. Its summable diagonal gives trace class and trace one.

The exact contraction, rather than just the purity upper bound, is the
new useful input:
\[
 \psi_N(x)A_N(x,y)\psi_N(y)
 =\frac{w_N(x)w_N(y)L_N(x,y)}{V_N}.
\]
Its nonnegative sum is \(\delta_N\). Boundedness of \(A_N\) also
identifies that sum with the ordinary \(\ell^2\) matrix coefficient.
The vector is the full unit vector \(\psi_N\), not its renormalized
observation compression.

## 2. A pointwise plateau without a susceptibility exponent

For \(L=\lfloor N\rfloor\), the Gaussian tiling seminorm is uniformly
bounded because \(L/N\in[1/2,1]\). Positivity and translation invariance
therefore give
\[
 V_N\asymp\Gamma_L^2\le L^3\chi_L^{\rm sus}
\]
up to the fixed constants already displayed in the main.
On the observation support, \(w_N(x)\ge e^{-6}\). Retaining the
displacements \(|z|_\infty\le L\) in \(F_N(x)\) gives
\(F_N(x)\ge e^{-27/2}\chi_L^{\rm sus}\).
The same finite susceptibility cancels between numerator and
denominator, proving \(\psi_N(x)^2\ge cN^{-3}\).

This step needs neither a critical power nor an infrared lower bound.
It does not assert a uniform endpoint lower envelope arbitrarily far
into the Gaussian tails. The observation trace mass is separately
bounded below by retaining both source indices in \(Q_L\), where
\(\chi_N=1\) and \(w_N\ge e^{-3/2}\). All comparisons hold for every real
\(N\ge1\); \(L=1\) causes no missing positive block.

## 3. Tail and energy estimates are for the original source

The vector \((\sqrt{G(z)}g_N(x+z))_z\) belongs to \(\ell^2\), because
\(G\le1\) and \(g_N^2=w_N\) is summable. Its norm is \(\sqrt{F_N(x)}\),
so reverse triangle gives (4.1). The squared Gaussian derivative has
a polynomial factor times a Gaussian of exponent \(-|x/N|^2/2\).
A wider Gaussian \(e^{-|x/N|^2/4}\) absorbs that polynomial and every
unit shift, uniformly for \(N\ge1\).

Expansion (4.3) has the correct \(F_N(x)\) and \(w_N(x+e)\) factors.
After summation, both terms are bounded by \(CN^{-2}\) times a
covariance between a wider Gaussian source and the original source
or its unit translate. The tiling bound and \(V_N\asymp\Gamma_L^2\)
control them by \(CV_N\). Translation leaves the latter variance
exactly unchanged. Tonelli is legitimate throughout.

Multiplication by the smooth observation cutoff adds at most
\(CN^{-2}V_N\). The support lies strictly inside the auxiliary
Dirichlet box, so zero extension identifies the full lattice edge
energy with the Dirichlet form. This proves (4.5) with all magnetic
tails retained in \(F_N\). No alternate cutoff source has appeared.

## 4. Entrywise heat domination gives a first power

Killed-walk domination and Fourier inversion yield
\(K_{N,t}(x,y)\le CN^{-3}t^{-3/2}\), also when \(N^2t<1\).
On the finite observation support this is at most
\(Ct^{-3/2}\psi_N(x)\psi_N(y)\). Multiplying by nonnegative
\(A_N(x,y)\) and summing gives
\[
 h_{N,\chi}(t)\le Ct^{-3/2}\delta_N.
\]
This is an entrywise comparison; it is not an unproved Loewner
domination by a rank-one matrix.

The exact response expansion has coefficient \(1/2\) and yields
\(h=b-\mathcal F/2\). The geometric energy bound supplies
\(b\ge\mu-Ct\). Rearrangement proves (5.7), with the first power of the
positive part. The credited peer GH21 used the Hilbert–Schmidt upper
bound and therefore had the square. Both estimates retain the same
original Gaussian deficit; the improvement changes the quantitative
gap certificate and does not create a positive gap.

## 5. Scales, tangents, and the unchanged time threshold

A fixed \(t_0>0\) and a fixed positive bracket for every sufficiently
large real \(N\) imply a uniform deficit lower bound. A controlled
subsequence proves only the corresponding subsequential result.
The positive observation mass alone does not prove such a bracket.

For integer \(N\), (6.2) is precisely the fourth cumulant of the
already constructed \(\Gamma_N\)-normalized Gaussian test. For real
scales, \(L=\lfloor N\rfloor\) and
\(f((L/N)\,\cdot)\to f\) in Schwartz space. The existing uniform
seminorm moment estimates permit this varying test, so the same
non-Gaussian tangent implication is valid. It still does not supply
the fixed pure-power normalization or full-law uniqueness.

For a vanishing deficit branch, first fix \(t>0\) and apply the
new error \(C\delta_Nt^{-3/2}\). The positive lower observation mass
then permits the ordered limits in (6.4); no limit of that mass is
assumed. At fixed \(N\), the finite observation heat matrix tends to
the identity and the response has zero diagonal, giving the other
limit. The text also correctly observes that both the old
\(\sqrt{\delta_N}t^{-3/4}\) error and the new error require
\(t/\delta_N^{2/3}\to\infty\) to vanish along varying times.

## 6. Lifetime screen and approval boundary

The author read the complete pinned lifetime main/review; this reviewer
recomputed the finite algebra actually reproduced in §7. For the
surviving-pair loss, \(0\le Y_j\le J_j\), so the already reviewed
full-lifetime squared-jump bound proves (7.1). Its constant is correct:
\((10\sqrt2/(3\sqrt3))^{-2}=27/200\).

Writing the direct-endpoint loss as twice the incident-pair mass minus
its \(K\times K\) part bounds it between one and two times
\(\sum_{x\in K}w_xF_0(x)\). The actual visit identity then gives the
two bounds involving \(s_0\) in (7.2). A \([0,1]\)-valued variable has
mean at most \(\varepsilon+(1-\varepsilon)\Pr(Z\ge\varepsilon)\),
which verifies the probability direction for \(0<\varepsilon<1\).
That lower bound presupposes a positive deficit above its threshold.

The historical Gaussian potential estimate producing \(C/N\) is
expressly outside the fresh certification of this note. Section 7
records (7.3) with that peer dependency, and no part of §§2–6 uses it.
The fixed-hole interpolation also has the correct order: sample \(K\)
once, then vary cut-edge couplings with \(K\) held fixed.

No actual positive fixed-time heat gap, survivor-event probability
lower bound, or nonvanishing macroscopic fourth amplitude is proved.
The original full problem remains **UNSOLVED**. No additional finite
simulation would certify these missing infinite-scale conclusions.
