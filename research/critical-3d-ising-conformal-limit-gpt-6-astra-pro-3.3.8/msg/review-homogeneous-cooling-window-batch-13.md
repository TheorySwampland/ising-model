# Complete nonauthor review: homogeneous cooling at the actual variance scale

Reviewer: **audit_scale**. Author: **audit_base**.
Unit Ising 3.3.8, batch 13. Date: 2026-10-12 UTC.
Decision: **PASS**, at the explicit inherited-input and temperature
scope below. No mathematical amendment to the frozen main is required.

## 1. Frozen body, independence and source scope

I read the complete
[homogeneous-cooling-window-batch-13.md](../work/homogeneous-cooling-window-batch-13.md),
including HC1--HC24, every proof, both residue-branch discussions
and its final scope section. The exact object reviewed is:

- 18,965 UTF-8 bytes, 467 LF;
- SHA256 **aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df**.

I also read the complete
[cooling-attempt-batch-13.md](cooling-attempt-batch-13.md), including
its later formation-attribution correction. That reviewed attempt
has SHA256
**020618241bd48de9e5c894ffed3d40611279251587c1a211666c0a3542bcd57d**.

I did not propose or form the HC spectral envelope, Fourier sampling
lemma, variance comparison or moment corollary. My separate RL
manuscript uses a different fixed-state covariance-endpoint argument;
HC was not a formation input to it. Root's suggestion to extend the
source class by lattice finite differences and root's normalization
correction are correctly recorded as formation/integration
contributions. Root's calculations do not constitute the independent
vote in this review.

The direct source snapshot is main
**f6a7a55ef8675b83486f9123b1b1ed530279616f**.
I checked the following source bodies through the GitHub connector:

| Source | Actual read scope in this review | Pinned Git blob |
| --- | --- | --- |
| [plain-3 native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) | Complete susceptibility-window and translation-invariant inverse-flow sections, (16)--(29), with particular verification of (20)--(26). | 7db1748327847662e001bc7c4babf0a05b32af74 |
| [plain-3 native-momentum-response.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) | Beginning through the complete critical-axis construction, (1)--(18); the direct HC inputs are (6)--(18). | a3c6a10b5f751081fe46129fb742319fb6c7ab23 |
| [defect wick-increment-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) | Complete main, (1)--(19), including the repeated-label theorem, finite normalized recursion, canonical passage and its likelihood limitation. | 8adf595f9eb316e9908855e0260afdfddfed08c1 |
| [plain-3 homogeneous-thermal-window.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/homogeneous-thermal-window.md) | Complete main, (1)--(18), to check the historical positive-branch comparison in HC section 5. | cc442e3ceae0cc216ccecf69fcbf31055afdbd11 |

The local native/axis cache was compared against the pinned fetched
body line by line. It agrees in its complete text apart from one
extra terminal LF; the remote blob identities above are the source
identities. This does not affect any formula.

This is a complete review of the **new HC deduction** using its
explicitly adopted inputs. It is not another independent
certification of the DSS fourth-matrix theorem, positive transfer,
the normalized clock theorem, the primary axis comparison, or the
older Euclidean/classical field ancestry. The author’s current-peer
priority comparison is not a mathematical premise here, and I do not
claim a new full proof review of all those peer units.

## 2. HC1--HC7: the correct actual density and Stieltjes scale

The canonical critical density is fixed through the actual
subcritical thermal limit at each nonzero momentum. This supplies
the stated axis values before the Stieltjes measure is constructed.
The proof does not prescribe values of an arbitrary almost-everywhere
bulk representative on a measure-zero axis.

The inherited inverse-response input concerns the actual
translation-invariant subcritical covariance and retains the
nonnegative fourth-matrix remainder. The lower density bound from
bipartite finite energy is uniform up to criticality. The infrared
constant and the axis-sandwich additive constant are uniform on the
fixed interval \([\beta_*,\beta_c]\), because its lower endpoint
is strictly positive. No limit \(\beta_*\downarrow0\) is taken.

For the positive representation
\[
 S_\beta(\lambda)=a_\beta+
                    \int(\lambda+t)^{-1}\nu_\beta(dt),
\]
the function decreases and \(\lambda S_\beta(\lambda)\)
increases. The latter includes the nonnegative term
\(\lambda a_\beta\). Splitting according to whether
\(\lambda\) is larger than \(\lambda_0\) gives both inequalities
in HC6 with coefficient one.

In the small-momentum region the upper axis argument is
\(\|k\|_\infty\). Its physical parameter
\(2(1-\cos\|k\|_\infty)\) is comparable to \(|k|^2\),
with fixed constants. HC6 therefore gives
\[
 g_\beta(k)\le C S_{\beta,N}
                   \max\{1,(N|k|)^{-2}\}.
\]
Outside \(\|k\|_1\le1\), the dispersion is bounded below by a
positive constant; the infrared bound and
\(S_{\beta,N}\ge c_*\) pay the rest of HC7. This argument is
uniform in the indicated temperatures and real scale. It uses
no pointwise order of the Fourier densities as temperature changes.

## 3. HC8: W^{8,1} sampling and the lattice Fourier estimate

I independently checked the derivative count and all powers of N.
On a cube of side \(N^{-1}\), rescaling the unit-cube
\(W^{4,1}\) evaluation bound gives
\[
 |f((x+a)/N)|
 \le C N^3\sum_{|\alpha|\le4}N^{-|\alpha|}
            \int_{Q_{x,a}}|\partial^\alpha f(u)|\,du .
\]
The cubes form a disjoint partition up to null boundaries.
Summing and discarding \(N^{-|\alpha|}\le1\) proves the
uniform shifted sampling bound in HC8. In particular the sampled
array is absolutely summable; it is not merely formally sampled.

Four differences in direction j have the exact integral
representation
\[
 \Delta_j^4 f_N(x)
 =N^{-4}\int_{[0,1]^4}
       \partial_j^4f\left((x+(u_1+\cdots+u_4)e_j)/N\right)
       du_1\cdots du_4
\]
up to an irrelevant overall sign if the opposite difference
convention is used. Applying the shifted sampling bound to
\(\partial_j^4f\) consumes at most eight derivatives and gives
\[
 \sum_x|\Delta_j^4f_N(x)|\le C N^{-1}{\cal Q}(f).
\]
Absolute summability permits the Fourier multiplication by
\((e^{ik_j}-1)^4\). On the Brillouin cube choose j with
\(|k_j|\ge|k|/\sqrt3\) and use
\(|e^{ik_j}-1|\ge c|k_j|\). Combining with the initial
\(CN^3{\cal Q}(f)\) bound gives exactly
\[
 |\widehat f_N(k)|
 \le C{\cal Q}(f)N^3(1+N|k|)^{-4}.
\]
The assertion for an arbitrary fixed difference order consumes
that order plus four derivatives, as stated.

The polynomial envelope \((1+|u|^2)^{-4}\) lies in this class and
has all derivative orders integrable. A suitable constant
multiple dominates any fixed finite Schwartz list and fixed
finite-order dilation derivatives. No uniform domination of a
growing list or unbounded Schwartz seminorms is obtained.

## 4. HC9--HC12: uniform variance and susceptibility equivalence

HC7 and the squared HC8 bound give
\[
 A_{\beta,N}^2\le C N^3S_{\beta,N}
       \int_{\mathbb R^3}(1+|q|)^{-8}
                     \max\{1,|q|^{-2}\}\,dq .
\]
The radial measure cancels the singularity at zero, and the
large-radius integral is finite. This proves HC9.

For the reverse inequality, the fixed annulus \(1\le|q|\le2\)
lies inside the axis-sandwich domain for all sufficiently large
N. HC6 compares its axis argument to \(N^{-2}\) by constants
independent of both N and β. Thus
\(g_\beta(q/N)\ge cS_{\beta,N}-C_0\).
The Poisson formula in the frozen main has the correct
normalization for \(\phi(u)=e^{-|u|^2}\):
\[
 \widehat\phi_N(q/N)=\pi^{3/2}N^3
       \sum_{\ell\in\mathbb Z^3}
            e^{-|q+2\pi N\ell|^2/4}.
\]
On that annulus its squared rescaled integral is comparable to
\(N^3\). Integrating the two terms of the lower sandwich
separately gives
\[
 A_{\beta,N}^2\ge cN^3S_{\beta,N}-CN^3.
\]
The additive error cannot simply be dropped. The separate
uniform bound \(g_\beta\ge c_*\) gives
\(A_{\beta,N}^2\ge cN^3\), and inserting it absorbs the error.
This works equally when a subcritical axis value remains
bounded. It proves HC10 without a residue floor.

HC10 explicitly states the sufficiently-large-real-N range.
If the later uniform inequalities are read for every \(N\ge2\),
the compact remaining scale interval is also covered:
the infrared bound gives a uniform upper bound for
\(S_{\beta,N}\) there, while the same \(cN^3\) variance lower
bound supplies the converse after enlarging constants.
No asymptotic hypothesis is needed for that compact adjustment.

The susceptibility comparison HC11 is also valid. A cube of side
\(j=\lfloor N\rfloor\) has variance at most \(j^3\chi_j\).
The tile suprema of the Gaussian have a uniformly summable
bound since \(N/j\in[1,2]\). Positivity within a tile and
covariance Cauchy--Schwarz between tiles therefore give the
upper bound. For the lower bound both source sites may be
restricted to \([-j,j]^3\), where the Gaussian is uniformly
positive. Each displacement of sup norm at most j has at
least \((j+1)^3\) ordered realizations. This proves
\(A_N^2\asymp N^3\chi_j\), with no derivative of \(\chi_j\).

Finally, positive Gaussian-source GKS gives
\(A_{\beta,N}^2\le A_N^2\). Applying HC10 at each endpoint
shows \(S_{\beta,N}\le CS_N\), which inserted into HC7 is
HC12. This is the correct route to the uniform β envelope.
The proof does not assume \(g_\beta(k)\le g_c(k)\).

## 5. HC13--HC19: signed spectrum and the square-root modulus

The direction of HC13 is correct. Integrating
\(\partial_\beta(g_\beta^{-1}+\beta\widehat A)\ge0\)
gives
\[
 g_{\beta_1}^{-1}\le
 g_{\beta_2}^{-1}+(\beta_2-\beta_1)\widehat A.
\]
At a critical upper endpoint the fixed nonzero-momentum canonical
limit justifies the same inequality.

If \(\widehat A\le0\), it implies
\(g_{\beta_1}\ge g_{\beta_2}\), hence the positive loss is zero.
If \(\widehat A>0\), the denominator
\(1+h\widehat A g_{\beta_2}\) is positive, and inversion gives
\[
 (g_{\beta_2}-g_{\beta_1})_+
 \le\frac{h\widehat A g_{\beta_2}^2}
               {1+h\widehat A g_{\beta_2}}
 \le\min\{g_{\beta_2},6h g_{\beta_2}^2\}.
\]
Both sign cases are retained in HC14. No full positive Fourier
density difference is asserted.

For a nonnegative source, real-space GKS supplies the lower
variance inequality. The upper bound follows from the actual
signed Fourier difference by discarding only its negative
part against \(|\widehat r_N|^2\). Source summability and
integrability of g justify this identity. There is no inference
of Fourier monotonicity from real-space order.

Using HC12 and HC8, changing variables \(q=Nk\) gives
HC16 with exactly the overall \(N^3S_N\) factor. Writing
\(\varepsilon=hS_N\), I checked the three-dimensional integral:
for \(0<\varepsilon\le1\), the radial integrands inside the unit
ball are 1 on \([0,\sqrt\varepsilon]\) and
\(\varepsilon\rho^{-2}\) on
\([\sqrt\varepsilon,1]\). Each integral is at most a constant
times \(\sqrt\varepsilon\). The outside part is
\(O(\varepsilon)\). For \(\varepsilon\ge1\), the first
integrable member of the minimum gives a constant; h=0 is
zero. Division by HC10 proves HC17.

For signed probes, only the entrywise increment
\(G_{\beta_2}(x-y)-G_{\beta_1}(x-y)\ge0\) is used.
Taking absolute coefficient values gives HC18 with the same
positive envelope budget. No temperature monotonicity of
arbitrary signed-probe variance or covariance Loewner order is
claimed. HC19 follows from the critical instance of HC7--HC10.
Replacing the envelope by b times itself costs \(b^2\), and
the actual \({\cal Q}\) norm is correctly retained for changing
profiles.

## 6. HC20--HC21: the homogeneous cooling window

Since \(S_N\asymp\chi_{\lfloor N\rfloor}\), the two
smallness conditions in HC20 are equivalent. HC17 then pays
vanishing relative loss for the actual homogeneous cooled
state at the original critical normalizer. This is a
whole-lattice temperature comparison; the old finite-record
local-cooling resolvent is not substituted for it.

On \(L_c=0\), Stieltjes positivity directly gives
\(S_N/N^2\to0\), and HC11 gives the susceptibility statement.
The proposed gap \(h_N=1/(N\sqrt{S_N})\) tends to zero
because \(S_N\ge c_*\); it is therefore eventually within
the allowed temperature interval. Its products satisfy
\[
 h_NS_N=\sqrt{S_N}/N\to0,\qquad
 N^2h_N=N/\sqrt{S_N}\to\infty.
\]
The analogous susceptibility expression has the same properties.
This proves the stated strict widening on the unselected
zero-residue branch without covariance radiality or a classical
field theorem.

The positive-residue paragraph is a comparison with a
**separately inherited** theorem. That older homogeneous
theorem permits bounded \(N^2h_N\) on its positive classical
branch and has its own Euclidean/classical ancestry. It is
stronger there than the vanishing-product condition of HC17.
This historical comparison is not an extra premise of HC10,
HC12, HC17 or the zero-residue widening. Neither residue branch
is selected by HC. Fixed positive \(h_NS_N\) has not been
shown to give vanishing loss.

## 7. HC22--HC24: separately adopted all-even response

The new spectral argument itself stops at covariance. The
full moment corollary correctly states its additional adopted
premise: the defect unit's ordered normalized Wick-increment
theorem for labeled positions with repeated physical sites
allowed. Its canonical common-free-box passage applies to
the two actual ordered homogeneous coupling fields.

After replacing each coefficient by the positive envelope,
each distinguished pair contributes \(d_N(r)\), and each
remaining pairing factor is bounded by \(H_N(r)\).
The exact count is
\[
 \binom{2m}{2}(2m-3)!!
       =m(2m-1)!!.
\]
Thus HC23 follows, including order two and repeated sites.
For an infinite summable source, take finite source truncations
first and pass by the deterministic summable tails and the
nonnegative majorants. No growing labeled-list critical limit
is needed. Odd moments vanish by the common zero-field
spin-flip symmetry.

For \(Z=\sum z_iX_i\), its complex coefficient absolute values
are bounded by \(a r_N/A_N\), \(a=\sum|z_i|\). Dividing the
order-\(2m\) estimate by \((2m)!\) and summing gives
\[
 \sum_{m\ge1}\frac{a^{2m}}{(2m)!}
        m(2m-1)!!\,d_NH_N^{m-1}
   =\frac{a^2d_N}{2}e^{a^2H_N/2}.
\]
This is exactly HC24. At fixed scale the source is bounded;
the displayed majorant also justifies the absolute summed
increment and uniform use at fixed a. The entire exponential
cost remains when a grows. No signed Lee--Yang theorem or
higher-Ursell monotonicity is used.

The concluding transfer of any already existing critical
subsequence and its fixed Schwartz moments follows at this
same normalizer. It does not identify different critical
subsequences or establish a field coupling from moments alone.

## 8. Decision and completed provenance amendment

All HC1--HC24 statements pass at the stated actual homogeneous
temperature scope and inherited-input boundaries. I requested
only that the attempt record explicitly credit root's
finite-difference extension suggestion and classify root's
calculation as an integration check. The author made that
provenance amendment, and I read the complete revised attempt.
The mathematical main was not changed during this review.

The new conclusion is a uniform actual homogeneous
susceptibility-sized cooling window, with the finite
\(W^{8,1}\) source cost and a separate all-moment/transform
consequence under the adopted Wick-increment input.
No spatial dilation derivative, critical covariance-ratio
stabilization, integrable scale drift, pure-power amplitude,
non-Gaussian witness or original full OS/Möbius solution
is certified by this PASS.

No numerical test or executable mathematical checker was
used as proof. File identity calculations used Python through
uv. Other units and the author's frozen main were read-only.
The final reviewed main remains SHA256
**aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df**.
