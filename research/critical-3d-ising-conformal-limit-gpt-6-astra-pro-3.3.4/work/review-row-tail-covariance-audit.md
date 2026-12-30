# Independent review of the fixed covariance row-tail audit

2026-10-08 UTC, research batch 12, Ising 3.3.4. Reviewer: geometry12. This is a non-author review of root's completed [row-tail covariance audit](row-tail-covariance-audit.md). I did not supply its lacunary construction, Fourier estimate or reflection argument. The original lacunary proposal is by observation11. I read both complete files, independently recomputed the estimates below, and reread the complete final audit after one terminology clarification.

## 1. Decision and exact binding

**Pass for RT1–RT20 and every coordinate site/bond covariance reflection form in §6, at the exact final identity below.** The old proposal's scalar and row-tail obstruction is correct. The new Fourier infrared extension and native covariance reflection positivity are also correct. No mathematical correction is requested.

| Object read completely | Bytes | Lines | SHA-256 | Git blob |
| --- | ---: | ---: | --- | --- |
| work/row-tail-covariance-audit.md, final root manuscript | 13362 | 293 | 97b1978c85aff260c5e34d87a267cbdfa577914e9dec36cef56688a659444e49 | caa909a70c4d54c58254ebab44d702e8fc349d56 |
| work/lacunary-row-tail-proposal.md, preserved batch-11 proposal | 7489 | 138 | 1bd120ee3cdfa55bece05f54242fe69269cf783df2e61aba01229728c3dffd02 | 8890cf6576ba4d881eea0b51448a0239beacaf41 |

These are full-byte identities independently recomputed from the actual local files. The second is the source identity recorded at [the fixed mathematical commit cd7757c2](https://github.com/TheorySwampland/ising-model/blob/cd7757c2f154e34eb9b3e4f20ad062192a431d49/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/lacunary-row-tail-proposal.md). The first is a content binding and does not itself assert publication.

The complete reading includes both files' introductions, every displayed equation and every scope/source paragraph. The review does not newly certify the entire historical PL/MC/RC proof chain or any primary Ising theorem. None is needed to check this explicitly constructed covariance kernel and its stated scalar inequalities. “DCP scalar form” below remains a numerical property of that kernel; the actual Duminil-Copin–Panis theorem is not being applied to a proxy.

The accepted conclusion is a counterexample to a stated implication between **two-point properties** and all-scale row-value uniform integrability. It is not a counterexample to the prescribed critical Ising model, to its non-Gaussianity, or to a possible tensor estimate using actual higher correlations.

## 2. The kernel is fixed and its scalar envelopes are uniform

Write \(a=a_m=2^{-2^m}\). Since \(m\ge1\), \(2^m\) is even and both \(R_m=2^{3\cdot2^m}\) and \(N_m=2^{(7/2)2^m}\) are integers. The relation \(a_{m+1}=a_m^2\), the finite sum \(\sum_m a_m<1\), and \(R_m/N_m=a_m^{1/2}\to0\) are correct.

The same sequence enters
\[
q(k)=\frac{(1+k)^{-3/2}
 +\sum_m a_m(1+k)^{-1}e^{-k/R_m}}{1+\sum_m a_m}
\]
at every observation scale. There is no \(N\)-dependent covariance replacement. The positive summands are decreasing in \(k\), their sum is uniformly absolutely convergent, and
\[
q(0)=1,\qquad
Z^{-1}(1+k)^{-3/2}\le q(k)\le(1+k)^{-1}.
\]
The upper bound uses the same normalizing \(Z\) in numerator and denominator. Monotonicity and \(|x|_\infty\le|x|_1\) give exactly the displayed MMS-shaped inequalities for \(G_*(x)=q(|x|_1)\).

For the plane radial sum, the base contributes order \(\sqrt{n+1}\), while each cutoff term contributes
\[
\sum_{k=0}^n\frac{k+2}{k+1}e^{-k/R}
\asymp\min(n+1,R).
\]
The constants are uniform in \(R\ge1\) and \(n\ge1\): below the cutoff the exponential is bounded below on a fixed fraction of the interval, and above it a fixed fraction of the first \(R\) summands supplies the lower bound. The upper bound is the elementary geometric sum.

For the bulk sum, the number of sites on a three-dimensional \(\ell^1\) shell is comparable to \((k+1)^2\). Sandwiching the cube between \(\ell^1\) balls of radii \(n\) and \(3n\), and using
\[
\sum_{k=0}^n(k+1)e^{-k/R}
\asymp\min((n+1)^2,R^2),
\]
gives RT4–RT5 with uniform constants. A fixed enlargement of the radius changes these minimum expressions by only a fixed factor.

All five listed scalar consequences follow at the stated strength. The strict lower growth \(\chi_n/n^{4/3}\to\infty\) is already supplied by \(n^{3/2}\). The bubble lower bound is the harmonic shell sum \(k^2(k^{-3/2})^2\). Dividing RT5 by \(n^2\) gives a function uniformly comparable to
\[
n^{-1/2}+\sum_m a_m\min\{1,(R_m/n)^2\},
\]
which is decreasing; this proves the sliding upper comparison RT6 with a uniform constant.

The direction in RT7 is correct:
\[
q(n)\,[\chi_{4n}+nH_{4n}]
\ge q(n)nH_{4n}
\ge c n^{-3/2}n\sqrt n\ge c.
\]
An upper bound for that product is neither needed nor asserted. This calculation verifies only the numerical scalar form.

## 3. The weighted plane norm and all row sums

For the fixed nonzero nonnegative smooth compact plane profile \(\rho\), a positive patch contains a square \(Q_N\) of side proportional to \(N\) with \(\rho_i\ge\rho_0>0\). For the weighted covariance matrix, take
\[
v_i=\mathbf1_{\{i\in Q_N\}}\rho_i^{-1/2};
\]
it is zero outside the square, so vanishing values of \(\rho\) cause no division by zero. Its Rayleigh quotient is
\[
\frac{\sum_{i,j\in Q_N}G_*((0,i-j))}
     {\sum_{i\in Q_N}\rho_i^{-1}}
\ge\frac{\rho_0}{|Q_N|}
       \sum_{i,j\in Q_N}G_*((0,i-j)).
\]
Restrict the first index to a central sub-square and sum displacements of size at most a fixed fraction of the side. This yields the lower bound \(c_\rho H_{\lfloor c_\rho N\rfloor}\). Row Schur on the unweighted covariance restriction and multiplication by \(\|\rho\|_\infty\) gives the upper bound \(C_\rho H_{\lceil C_\rho N\rceil}\). Positivity is independently supplied by the Laplace calculation in §5 of this review.

The manuscript's fixed-dilation comparison for \(H\) follows just from \(q\) decreasing. For integers \(M\ge m\ge1\),
\[
H_M\le H_m+C M^2q(m),
\qquad
H_m\ge c m^2q(m).
\]
The second inequality is obtained by restricting the inner sum to \(m/2\le k\le m\). Thus \(H_M\le C_{M/m}H_m\) when the ratio is bounded. Integer floors and ceilings are harmless for sufficiently large real \(N\).

For clarity, the claimed uniform row bound is valid even if one lets the row index range over the whole lattice, rather than only the positive-weight support. The number of indices with \(\rho_j>0\) is at most \(C_\rho N^2\). Split any row at \(|i-j|_1\le N\). The near part is at most \(C_\rho H_{\lceil N\rceil}\), and the far part is at most \(C_\rho N^2q(\lfloor N\rfloor)\le C_\rho H_{\lceil N\rceil}\). Therefore
\[
\sup_i\sum_j\mu_{N,j}k_N(i,j)
\le C_\rho
\]
by the lower norm bound and fixed-dilation comparison. This supplementary argument removes any ambiguity about zero-weight row indices; the row-tail failure itself uses a row strictly inside a positive patch.

## 4. Every power at the bad scales and the limiting quantifiers

The previous lacunary term satisfies \(a_{m-1}=a_m^{1/2}\). Its integrated plane mass is \(a_{m-1}^{-2}=a_m^{-1}\), and earlier terms have a uniformly bounded geometric domination by that largest previous term. Hence
\[
\sum_{\ell<m}a_\ell R_\ell=O(a_m^{-1}).
\]
The tail satisfies \(\sum_{\ell>m}a_\ell=O(a_m^2)\). At \(N_m=a_m^{-7/2}\), all earlier cutoffs are below \(N_m\), while \(R_{m+1}=a_m^{-6}\) is above it. Thus the four contributions to \(H_{N_m}\) are
\[
a_m^{-7/4},\qquad a_m^{-2},\qquad
O(a_m^{-1}),\qquad O(a_m^{-3/2}).
\]
The middle term dominates. The same ordering holds at any fixed positive multiple of \(N_m\) for all sufficiently large \(m\). RT10–RT11 therefore follow, including \(\lambda_{N_m}\asymp_\rho a_m^{-2}\).

Choose the center in a smaller positive patch whose closure has a positive distance from the patch boundary. Since \(R_m/N_m\to0\), its full annulus has at least \(cR_m^2\) sites with a uniform positive \(\rho_j\). On that annulus the \(m\)-th summand alone gives \(G_*\ge c a_m/R_m=c a_m^4\). I independently checked
\[
\frac{N_m^2\,a_m^4}{\lambda_{N_m}}
\asymp a_m^{-7}a_m^4a_m^2=a_m^{-1},
\]
and
\[
\lambda_{N_m}^{-1}R_m^2a_m^4
\asymp a_m^2a_m^{-6}a_m^4=1.
\]
The annulus has total cell measure of order \(R_m^2/N_m^2=a_m\); an individual cell inside it instead has weight of order \(N_m^{-2}=a_m^7\). This is the sole terminology clarification requested during review. The final root manuscript now says “the annulus area in cell measure”, and I read that corrected sentence in the final complete file.

For each fixed threshold \(M\), every sufficiently large \(m\) has all annulus kernel values above \(M\), and its row mass is bounded below by a constant independent of \(M,m\). This verifies RT14 with exactly its order of quantifiers. Uniform boundedness of total rows therefore coexists with failure of row-value uniform integrability.

At radius \(R_m=a_m^{-3}\), the same shell calculation gives
\[
H_{R_m}\asymp
a_m^{-3/2}+a_m^{-2}+O(a_m^{-1})+O(a_m^{-1})
\asymp a_m^{-2}.
\]
Thus \(H_{R_m}/H_{N_m}\asymp1\), while \(R_m/N_m\to0\). A selected-scale hypothesis requiring this ratio to be at most \(C(R_m/N_m)^\theta\), with fixed positive \(\theta\), cannot hold on these bad scales. This is fully consistent with selecting different scales. It does not establish bad scales for the actual Ising covariance.

## 5. Positive Laplace mixture and the full Fourier measure

For \(t>0\), the one-dimensional geometric covariance has Fourier density
\[
P_t(s)=\sum_{n\in\mathbb Z}e^{-t|n|}e^{-ins}
=\frac{1-e^{-2t}}{1-2e^{-t}\cos s+e^{-2t}}.
\]
It is positive and has normalized integral one. Products give the three-dimensional density in RT15. The Gamma integral gives RT16. Direct integration gives the shifted identity
\[
\int_{1/R}^{\infty}e^{1/R-t}e^{-tk}\,dt
=\frac{e^{-k/R}}{1+k},
\]
so RT17 has the correct lower endpoint and prefactor.

More explicitly, the full mixing probability has density
\[
\frac1Z\left[
\frac{t^{1/2}e^{-t}}{\Gamma(3/2)}
+\sum_m a_m e^{1/R_m-t}\mathbf1_{\{t\ge1/R_m\}}
\right]\,dt.
\]
Its total mass is one and it has no atom at \(t=0\). Each \(g_t\) is positive definite, so the mixture is positive definite.

Tonelli applied to the nonnegative Fourier densities shows that their mixture is in \(L^1([-\pi,\pi]^3)\), with normalized integral one. Finite Fourier coefficients may then be passed through the mixture by absolute integrability, recovering exactly \(G_*(x)\). This establishes that the Fourier measure is the displayed absolutely continuous measure. There is no additional zero-frequency atom hidden in the limiting mixture. The density may be infinite at the single point \(\vartheta=0\); no pointwise bound there is asserted or required.

## 6. The new infrared estimate has a finite scale-independent constant

For \(0<t\le1\),
\[
1-e^{-t}\asymp t,\qquad
1-\cos s\ge c s^2\quad(|s|\le\pi).
\]
The denominator of \(P_t\) is
\((1-e^{-t})^2+2e^{-t}(1-\cos s)\).
Its numerator is at most \(2t\). This proves
\[
P_t(s)\le C t/(t^2+s^2)
\]
uniformly on the stated range. For \(t\ge1\), the denominator stays bounded away from zero and \(P_t(s)\le C\).

Let \(u=|\vartheta|>0\) and choose a coordinate of modulus at least \(u/\sqrt3\). Use its denominator \(t^2+u^2/3\); the other two denominators are at least \(t^2\). The product is consequently bounded by
\[
\frac{C t^3}{(t^2+u^2)t^4}
=\frac{C}{t(t^2+u^2)}
\le\frac{C}{t u^2}.
\]
This verifies RT18, including directions along a coordinate axis where the other frequencies vanish.

The base Gamma weight makes the resulting small-\(t\) integral finite:
\[
u^{-2}\int_0^1 t^{-1}t^{1/2}\,dt
=2u^{-2}.
\]
For a cutoff term, \(e^{1/R-t}\le e\) when \(R\ge1\), and
\[
u^{-2}\int_{1/R}^1dt/t=u^{-2}\log R.
\]
The large-\(t\) part has a bounded exponential integral. Such a constant can be absorbed into \(Cu^{-2}\) on the compact frequency cube. In particular the entire \(R\)-dependent loss is at most \(C(1+\log R)\).

This loss is summable against the actual lacunary weights:
\[
\sum_m a_m(1+\log R_m)
=\sum_m2^{-2^m}
  (1+3\cdot2^m\log2)<\infty.
\]
For example the ratio of consecutive terms \(2^m2^{-2^m}\) is \(2^{1-2^m}\le1/2\) for \(m\ge1\). The Fourier constant is therefore finite and independent of the bad-scale index.

Finally \(\omega(\vartheta)\le|\vartheta|^2\), so
\[
C|\vartheta|^{-2}\le C/\omega(\vartheta).
\]
This is the direction needed in RT19. Near zero the latter is integrable in three dimensions, using \(1-\cos s\asymp s^2\). With the already identified absolutely continuous Fourier measure, the quadratic-form formula for finitely supported complex coefficients gives RT20 without subtracting a mode or adding an unbounded atom. Positivity and the ordinary scalar infrared bound alone would not have justified this step; the Laplace cutoff estimate and its summable logarithmic costs do.

## 7. Native site and bond reflection forms

For a coordinate site reflection about zero, use \(x_0,y_0\ge0\). Then
\[
|(-x_0)-y_0|=x_0+y_0,
\]
and the reflected kernel is
\[
e^{-t x_0}e^{-t y_0}
 e^{-t|x_\perp-y_\perp|_1}.
\]
For finite coefficients define
\[
F_t(z)=\sum_{x_0\ge0}e^{-t x_0}f(x_0,z).
\]
The full reflected form is the transverse positive quadratic form of \(F_t\). The boundary layer \(x_0=0\) is allowed; there is no strict-side assumption for the site plane.

For the bond plane at \(1/2\), the required half-lattice is \(x_0,y_0\ge1\). Therefore \(x_0+y_0-1\ge1\), and
\[
|1-x_0-y_0|=x_0+y_0-1.
\]
The factor is exactly \(e^t e^{-t x_0}e^{-t y_0}\), with positive scalar \(e^t\), multiplying the same transverse positive form. Using the site-plane half-space \(x_0\ge0\) without changing this formula would be incorrect; the root manuscript retains the correct bond support.

Every reflected kernel value is a \(g_t\) value of modulus at most one. Consequently finite coefficient sums are absolutely integrable under the finite positive Laplace mixing measure, despite the isolated factor \(e^t\) in the bond factorization. One must keep its accompanying time factors; the full covariance value, rather than \(e^t\) alone, is what is integrated. Both reflected forms pass to \(G_*\).

Coordinate permutations and integer translations yield every coordinate site or bond plane, with the corresponding translated half-lattice. This verifies the claimed **covariance** reflection positivity. It supplies neither a nearest-neighbor Ising Markov specification nor an actual signed quadratic response identity. General Euclidean rotations or arbitrary off-axis reflection planes are not claimed.

## 8. Scope, correction record, and final assessment

The one clarification requested by this reviewer concerned the phrase “cell area” after RT13. The root author changed it to identify the annulus area in cell measure. I reread the complete final 293-line file and independently recomputed both file identities in §1. No displayed equation or mathematical hypothesis required correction.

The verified example simultaneously has one fixed positive covariance kernel, the stated pointwise and integrated scalar bounds, bounded plane rows, a full Fourier infrared quadratic-form bound and all native coordinate covariance reflection forms, while its row-value tail fails on the explicit sequence \(N_m\). This demonstrates exactly the insufficiency claimed in the audit.

It does not establish an Ising spin law with those correlations, does not refute a theorem that uses additional fourth/sixth-order or current geometry, and does not replace the selected-scale RC result by an all-scale statement. The original fixed-power full-mesh non-Gaussian conformal-limit problem remains unresolved.

The verification was analytic. Source hashing binds the reviewed contents; it is not a mathematical proof method. No numerical simulation, new mirror checker, entire historical Ising-source re-audit, or new remote publication is claimed by this review.
