# A fixed covariance obstruction to all-scale row-tail control

2026-10-08 UTC, batch 12. Author: root. The older [lacunary proposal](lacunary-row-tail-proposal.md) is read and independently recomputed here; its original author is observation11. The proposal itself is preserved unchanged. Sections 2–4 below certify its stated scalar counterexample. Sections 5–6 add a full Fourier infrared bound and positivity under every native coordinate site or bond reflection. The new additions require a separate non-author review before adoption.

This is a statement about a deliberately constructed covariance kernel. It does **not** construct the prescribed critical nearest-neighbour Ising state, Ising higher moments, or a counterexample to the original scaling-limit problem. It says exactly that the listed two-point inputs, even with the additional Fourier and native reflection conditions, do not imply the all-scale row-value uniform integrability used in [MC21](mesoscopic-cubic-source.md). The selected-scale theorem [RC](regular-scale-cubic-source.md) remains unaffected.

## 1. Reading and review binding

The complete old proposal was read, including its scope qualifications. Its identity in the published batch-11 snapshot is:

- path: work/lacunary-row-tail-proposal.md;
- bytes: 7489;
- SHA-256: 1bd120ee3cdfa55bece05f54242fe69269cf783df2e61aba01229728c3dffd02;
- Git blob: 8890cf6576ba4d881eea0b51448a0239beacaf41;
- fixed containing commit: [cd7757c2](https://github.com/TheorySwampland/ising-model/blob/cd7757c2f154e34eb9b3e4f20ad062192a431d49/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/lacunary-row-tail-proposal.md).

Root recomputed the convergent mixture, its three-dimensional and plane sums, all powers at the bad scales, the positive-patch Rayleigh comparison, and the nonvanishing annulus mass. No numerical test substitutes for these computations. The old file's historical “not yet independently reviewed” header is not rewritten; this new audit is the subsequent review.

The use of the “DCP scalar form” below means that the constructed kernel satisfies a numerical inequality of that form. The Duminil-Copin–Panis theorem is not applied to this artificial kernel. Its actual-model use remains the separately sourced [PL proof](plane-susceptibility-lower-bound.md).

## 2. One fixed kernel and uniform scalar bounds

Put
\[
 a_m=2^{-2^m},\qquad R_m=a_m^{-3},\qquad
 N_m=a_m^{-7/2},\qquad Z=1+\sum_{m\ge1}a_m.
 \tag{RT1}
\]
For \(m\ge1\), both \(R_m\) and \(N_m\) are integers, since \(2^m\) is even. We have \(a_{m+1}=a_m^2\), \(1<Z<2\), and \(R_m/N_m=a_m^{1/2}\to0\). Define a single, scale-independent kernel by
\[
 q(k)=Z^{-1}\left[(1+k)^{-3/2}
       +\sum_{m\ge1}a_m(1+k)^{-1}e^{-k/R_m}\right],
 \qquad G_*(x)=q(|x|_1).
 \tag{RT2}
\]
Absolute uniform convergence follows from \(\sum_m a_m<\infty\).
Consequently
\[
 q(0)=1,\quad q(k+1)\le q(k),\quad
 Z^{-1}(1+k)^{-3/2}\le q(k)\le(1+k)^{-1},
 \quad q(|x|_1)\le G_*(x)\le q(|x|_\infty).
 \tag{RT3}
\]
The left MMS comparison is equality.

Define
\[
 H_n=\sum_{k=0}^n(k+2)q(k),\qquad
 \chi_n=\sum_{|x|_\infty\le n}G_*(x).
\]
With absolute comparison constants, uniformly for \(n\ge1\),
\[
 H_n\asymp (n+1)^{1/2}
               +\sum_m a_m\min(n+1,R_m),
 \tag{RT4}
\]
\[
 \chi_n\asymp (n+1)^{3/2}
               +\sum_m a_m\min((n+1)^2,R_m^2).
 \tag{RT5}
\]
Indeed, \((k+2)/(k+1)\in[1,2]\) and
\(\sum_{k\le n}e^{-k/R}\asymp\min(n+1,R)\), uniformly for \(R\ge1\).
For RT5, an \(\ell^1\) ball of radius \(n\) is contained in the cube, which is contained in the \(\ell^1\) ball of radius \(3n\); the \(\ell^1\) shell has order \((k+1)^2\) vertices. The relevant exponential sum is
\(\sum_{k\le n}(k+1)e^{-k/R}\asymp\min((n+1)^2,R^2)\).
Fixed enlargement of \(n\) changes these expressions by a uniform constant, independent of \(m\).

In particular the same fixed kernel satisfies:

1. \(\chi_n\le Cn^2\), \(G_*(x)\le C/(1+|x|)\), and \(H_n\ge c\sqrt n\).
2. \(\chi_n/n^{4/3}\to\infty\), since the base term gives \(\chi_n\ge cn^{3/2}\).
3. \(\sum_{|x|_\infty\le n}G_*(x)^2\ge c\log(2+n)\), from the base term.
4. For \(L\ge K\ge1\),
   \[
   \chi_L/L^2\le C\chi_K/K^2.
   \tag{RT6}
   \]
   This follows by dividing RT5 by \(n^2\): it is uniformly comparable to
   \(n^{-1/2}+\sum_m a_m\min(1,(R_m/n)^2)\), a nonincreasing expression.
5. For every \(n\ge1\),
   \[
   q(n)\ge \frac{c}{\chi_{4n}+nH_{4n}}.
   \tag{RT7}
   \]
   The direction is checked by
   \(q(n)nH_{4n}\ge c n^{-3/2}n\sqrt n=c\).
   No upper bound on this product is needed.

These assertions concern the displayed scalar quantities only. For example, RT7 supplies no Ising current representation.

## 3. Spectral normalization and the bad annulus

Fix \(0\not\equiv\rho\ge0\) in \(C_c^\infty(\mathbb R^2)\). For large real \(N\), put
\[
 \rho_i=\rho(i/N),\quad \mu_{N,i}=N^{-2}\rho_i,\qquad
 \lambda_N=\left\|
  \big(\sqrt{\rho_i}\,G_*((0,i-j))\,\sqrt{\rho_j}\big)_{i,j}
 \right\|.
 \tag{RT8}
\]
Positivity of this matrix is proved in §5; only nonnegative weights are used here.
The same elementary positive-patch Rayleigh and row-Schur arguments as in PL give
\[
 c_\rho H_{\lfloor c_\rho N\rfloor}
       \le\lambda_N\le C_\rho H_{\lceil C_\rho N\rceil}.
 \tag{RT9}
\]
For the lower bound, choose a lattice square inside a fixed positive patch of \(\rho\). The covariance of its sum divided by its number of sites is bounded below by a constant times the plane susceptibility at its side length, hence by \(H_{\lfloor c_\rho N\rfloor}\). The upper bound follows from a plane row sum over the support diameter. The factors \(\rho_i\), including vanishing boundary weights, are handled exactly by the Rayleigh vector \(1_{\text{square}}/\sqrt{\rho_i}\) and the unweighted row-Schur bound multiplied by \(\|\rho\|_\infty\).

At \(N=N_m\), write \(a=a_m\). Then
\[
 \sum_{\ell<m}a_\ell R_\ell=O(a^{-1}),
 \qquad
 \sum_{\ell>m}a_\ell=O(a^2).
\]
All \(R_\ell\) with \(\ell\le m\) are smaller than \(N_m\), and all the later \(R_\ell\) are larger. RT4 therefore gives
\[
 H_{N_m}\asymp
 a^{-7/4}+a^{-2}+O(a^{-1})+O(a^{-3/2})
 \asymp a^{-2}.
 \tag{RT10}
\]
The same calculation holds at \(cN_m\) for every fixed \(c>0\). Thus
\[
 \lambda_{N_m}\asymp_\rho a_m^{-2}.
 \tag{RT11}
\]

Choose \(i_m\) in a fixed smaller positive patch of \(\rho\). For all large \(m\), the entire plane annulus
\[
 A_m=\{j:R_m\le|j-i_m|_1\le2R_m\}
\]
lies inside that patch and has at least \(cR_m^2\) sites with \(\rho_j\ge\rho_0>0\).
The \(m\)-th summand of RT2 gives
\[
 G_*((0,i_m-j))\ge c a_m/R_m=c a_m^4
 \quad (j\in A_m).
\]
For
\[
 k_N(i,j)=N^2G_*((0,i-j))/\lambda_N
\]
we consequently obtain
\[
 \inf_{j\in A_m} k_{N_m}(i_m,j)\ge c_\rho a_m^{-1}\to\infty,
 \tag{RT12}
\]
\[
 \sum_{j\in A_m}\mu_{N_m,j}k_{N_m}(i_m,j)
 =\lambda_{N_m}^{-1}\sum_{j\in A_m}\rho_jG_*((0,i_m-j))
 \ge c_\rho.
 \tag{RT13}
\]
This independently verifies both powers in the original proposal: the annulus area in cell measure has order \(a_m\), kernel density has order at least \(a_m^{-1}\), and their product is bounded below.

The full row sums remain uniformly bounded for all large real \(N\).
Monotonicity of \(q\) gives \(H_{\lceil c_2N\rceil}\le C_{c_1,c_2}H_{\lfloor c_1N\rfloor}\) for fixed \(0<c_1<c_2\), by bounding the extra annulus with \(q(\lfloor c_1N\rfloor)\) and the inner sum from below with that same value. Apply this to RT9.

Nevertheless, for every fixed \(M<\infty\),
\[
 \limsup_{m\to\infty}\sup_i
 \sum_j\mu_{N_m,j}k_{N_m}(i,j)
       \mathbf1_{\{k_{N_m}(i,j)>M\}}\ge c_\rho.
 \tag{RT14}
\]
Thus the all-scale row-value uniform-integrability conclusion is false for this fixed covariance kernel. The example is not a different kernel chosen separately at each \(N\).

## 4. Relation to the selected-scale repair

The bad annulus has physical radius \(R_m/N_m=a_m^{1/2}\to0\). This is an actual row-mass concentration at vanishing physical distances, while each full row has bounded total mass.

The selected-record hypothesis in RC controls
\(H_r/H_N\le C(r/N)^\theta\) for all \(r\le N\).
At the present bad scales,
\[
 H_{R_m}/H_{N_m}\asymp1,\qquad R_m/N_m\to0,
\]
so these scales cannot satisfy that hypothesis with any fixed positive \(\theta\) and fixed constant. There is no contradiction with RC: the latter deliberately selects scales at which this concentration is excluded.

The construction does not prove that the actual critical Ising kernel has such bad scales. It explains why the scalar premises used in PL, bounded rows, and the extra inputs in §§5–6 alone cannot certify their absence.

## 5. New extension: a full Fourier infrared bound

For \(t>0\), let
\[
 g_t(x)=e^{-t|x|_1},\qquad r=e^{-t}.
\]
Its Fourier density on \([-\pi,\pi]^3\) is
\[
 \widehat g_t(\vartheta)
 =\prod_{\ell=1}^3 P_t(\vartheta_\ell),\qquad
 P_t(s)=\frac{1-r^2}{1-2r\cos s+r^2}>0.
 \tag{RT15}
\]
This follows by summing the one-dimensional geometric series and taking its threefold product. The convention is
\(g_t(x)=(2\pi)^{-3}\int e^{ix\cdot\vartheta}\widehat g_t(\vartheta)\,d\vartheta\).

Both pieces of RT2 have explicit positive Laplace representations:
\[
 (1+k)^{-3/2}
 =\Gamma(3/2)^{-1}\int_0^\infty
       t^{1/2}e^{-t}e^{-tk}\,dt,
 \tag{RT16}
\]
\[
 (1+k)^{-1}e^{-k/R}
 =\int_{1/R}^\infty e^{1/R-t}e^{-tk}\,dt.
 \tag{RT17}
\]
Hence \(G_*\) is positive semidefinite. Tonelli applied to the nonnegative densities in RT15 also gives an \(L^1\) Fourier density for \(G_*\), with total normalized integral \(G_*(0)=1\). In particular, no atom at zero frequency is inserted.

For \(0<t\le1\) and \(|s|\le\pi\),
\[
 P_t(s)\le \frac{Ct}{t^2+s^2};
\]
for \(t\ge1\), \(P_t(s)\le C\). These estimates follow directly from
\((1-r)^2+2r(1-\cos s)\) in the denominator.
Write \(u=|\vartheta|>0\), and choose a coordinate with
\(|\vartheta_\ell|\ge u/\sqrt3\). The other two denominators are at least \(t^2\), so
\[
 \widehat g_t(\vartheta)
 \le\frac{C}{t(t^2+u^2)}
 \le\frac{C}{tu^2}
 \qquad(0<t\le1).
 \tag{RT18}
\]
For RT16, the small-\(t\) contribution is therefore at most
\[
 C u^{-2}\int_0^1 t^{-1/2}\,dt.
\]
For RT17, with \(R\ge1\), it is at most
\[
 C u^{-2}\int_{1/R}^1\frac{dt}{t}
 \le C u^{-2}\log R.
\]
The large-\(t\) integrals are bounded constants, which may be absorbed into \(Cu^{-2}\) because \(u\le\pi\sqrt3\).
Finally,
\[
 \sum_m a_m(1+\log R_m)
 =\sum_m2^{-2^m}(1+3\cdot2^m\log2)<\infty.
\]
Thus, writing \(\omega(\vartheta)=2\sum_{\ell=1}^3(1-\cos\vartheta_\ell)\),
\[
 \boxed{\quad
 0\le\widehat G_*(\vartheta)
 \le \frac{C}{\omega(\vartheta)}
 \quad\text{for almost every }\vartheta\ne0.
 \quad}
 \tag{RT19}
\]
Indeed \(\omega(\vartheta)\le|\vartheta|^2\), so the \(C|\vartheta|^{-2}\) bound implies RT19. The singularity is integrable in dimension three.

Consequently every finitely supported complex \(f\) obeys the full quadratic-form inequality
\[
 \sum_{x,y}\overline{f(x)}G_*(x-y)f(y)
 \le \frac{C}{(2\pi)^3}
   \int_{[-\pi,\pi]^3}\frac{|\widehat f(\vartheta)|^2}
                            {\omega(\vartheta)}\,d\vartheta.
 \tag{RT20}
\]
This is stronger than the pointwise and susceptibility infrared bounds listed in the old proposal. Its constant is finite and independent of the selected bad scale.

## 6. New extension: all native coordinate reflection forms

Consider the site reflection
\(\theta_0(x_0,x_\perp)=(-x_0,x_\perp)\) and finite coefficients supported on \(x_0\ge0\).
For each \(t>0\),
\[
 g_t(\theta_0 x-y)
 =e^{-tx_0}e^{-ty_0}e^{-t|x_\perp-y_\perp|_1}.
\]
The transverse kernel is positive semidefinite by the two-dimensional version of RT15. Absorbing \(e^{-tx_0}\) into the coefficients therefore proves
\[
 \sum_{x,y}\overline{f(x)}g_t(\theta_0 x-y)f(y)\ge0.
\]
For the bond reflection
\(\theta_{1/2}(x_0,x_\perp)=(1-x_0,x_\perp)\), take \(x_0,y_0\ge1\). Then
\[
 g_t(\theta_{1/2}x-y)
 =e^t e^{-tx_0}e^{-ty_0}e^{-t|x_\perp-y_\perp|_1},
\]
which gives the same positivity. Only finite sums are used before the positive Laplace mixture; its covariance values are bounded. Integrating RT16–RT17 proves these reflection forms for \(G_*\). Coordinate permutations and lattice translations cover every native coordinate site and bond plane.

Thus the obstruction retains covariance reflection positivity at the same native coordinate planes used by the lattice, as well as translation and cubic symmetry. It does not claim Euclidean rotation invariance of a continuum limit, a nearest-neighbour Markov property, or any signed quadratic Ising response inequality.

## 7. Consequence and boundary of adoption

The old lacunary construction is independently verified at its stated level. The new computation strengthens its list of satisfied two-point conditions to include RT19–RT20 and every native coordinate covariance reflection form, while RT14 still fails.

A proposed all-scale replacement for RC must therefore use additional actual-model information or bypass row-value uniform integrability altogether. No conclusion about the sign or size of the actual Ising mixed fourth or sixth cumulants follows from this proxy. In particular, a tensor estimate using more than the two-point envelopes is not refuted.

The original fixed-power full non-Gaussian conformal-limit problem remains open. This audit is retained to prevent an unsupported upgrade of a selected-scale theorem and to keep the precise failed shortcut available for later work.

