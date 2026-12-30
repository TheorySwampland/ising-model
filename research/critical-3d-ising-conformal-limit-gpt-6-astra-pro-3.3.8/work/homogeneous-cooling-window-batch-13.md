# Homogeneous cooling in the actual critical variance window

Unit Ising 3.3.8, batch 13. Author: audit_base. Date: 2026-10-12 UTC.
Status: new author manuscript; a complete nonauthor review is required.
The original fixed-power, full-sequence non-Gaussian conformal-limit
problem remains open.

This note proves a homogeneous temperature comparison at the actual
critical susceptibility scale. Its spectral estimate is uniform over a
fixed ordered temperature interval. It is not a comparison of physical
dilations. All normalizers below are computed in the original critical
state; none is an assumed anomalous power.

The exact original-model inputs are positive Stieltjes axis measures,
the factor-one axis-to-bulk comparison, the native inverse Fourier
response, and GKS. No Euclidean tangent theorem, classical Gaussianity,
positive-residue thermal window, or batch-12 vanishing square-root
coefficient is needed for the estimates below. The all-order moment
corollary separately uses the adopted Wick increment theorem.

## 1. State, sources and inherited inputs

Fix once and for all \(0<\beta_*<\beta_c\). The states are the actual
homogeneous, zero-field, nearest-neighbor Ising free states at
\(\beta\in[\beta_*,\beta_c]\). The upper endpoint is the prescribed
critical state. Write
\[
 G_\beta(x)=\int_{\mathbb T^3}e^{ik\cdot x}g_\beta(k)\,dm(k),
 \qquad dm(k)=(2\pi)^{-3}dk,\qquad \mathbb T^3=[-\pi,\pi]^3,
 \tag{HC1}
\]
\[
 {\cal E}(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad
 \widehat A(k)=6-{\cal E}(k).
\]
The canonical \(g_c\) is the actual pointwise thermal limit at every
nonzero momentum, including the specified nonzero axis points. Its
value at zero does not affect any integral.

The following precisely scoped results are inherited at the pinned
main snapshot
\(\texttt{f6a7a55ef8675b83486f9123b1b1ed530279616f}\).

| Input | Source and scope |
| --- | --- |
| Native inverse response | [plain-3 native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md), (20)–(26): the adopted DSS fourth-cumulant matrix theorem gives \(\partial_\beta(g_\beta^{-1}+\beta\widehat A)\ge0\) below criticality. |
| Canonical density and axis measure | [plain-3 native-momentum-response.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md), (6)–(18): uniform positive lower density, infrared upper bound, canonical critical limit, the uniform small-momentum factor-one axis sandwich, and the positive Stieltjes representation at every indicated temperature. |
| Positive real-space order | Ordinary GKS in the actual common free-box exhaustion gives \(0\le G_{\beta_1}(x)\le G_{\beta_2}(x)\) for \(\beta_1\le\beta_2\le\beta_c\). This is entrywise covariance order, not Loewner or pointwise Fourier order. |
| All even moment increments, used only in section 6 | [defect wick-increment-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md), (3), (12)–(13): the actual normalized ordered-coupling comparison, with repeated labeled sites and canonical critical passage. |

The positive transfer and Fourier comparison antecedents remain those
identified in the axis source. In particular the axis sandwich is the
three-dimensional application of Aizenman--Duminil-Copin v4,
Proposition 5.4 and Corollary 5.5. Its primary formula was inspected in
batch 12. This note does not add a new independent certification of DSS,
the transfer construction, or the Euclidean tangent ancestry.

For every indicated \(\beta\), put
\[
 S_\beta(\lambda)
 =a_\beta+\int_{[0,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
 \quad a_\beta\ge0,\quad
 \int(1+t)^{-1}\nu_\beta(dt)<\infty .
 \tag{HC2}
\]
On \(0<\lambda\le4\) this is exactly
\(g_\beta(r,0,0)\), where \(\lambda=2(1-\cos r)\).
Uniformly in \(\beta\), the inherited estimates are
\[
 c_*\le g_\beta(k)\le C/{\cal E}(k),\qquad
 g_\beta(\|k\|_1,0,0)-C_0
 \le g_\beta(k)\le g_\beta(\|k\|_\infty,0,0)
 \quad(\|k\|_1\le1).
 \tag{HC3}
\]
The Stieltjes density at a nonzero axis point is not selected from an
arbitrary almost-everywhere bulk representative.

At every real \(N\ge2\), define the actual Gaussian variance and the
critical spectral scale by
\[
 \phi(u)=e^{-|u|^2},\quad
 A_{\beta,N}^2=\operatorname{Var}_\beta
       \sum_x\phi(x/N)\sigma_x,\quad A_N=A_{c,N},
 \quad S_N=S_c(N^{-2}),\quad
 \chi_j=\sum_{\|x\|_\infty\le j}G_c(x),\ j=\lfloor N\rfloor .
 \tag{HC4}
\]
The source notation in this note is independent of the adjacency
symbol \(\widehat A\).

Let \(r\ge0\) be smooth with derivatives through order eight in
\(L^1(\mathbb R^3)\), and put
\[
 {\cal Q}(r)=\sum_{|\alpha|\le8}\|\partial^\alpha r\|_1,\qquad
 r_N(x)=r(x/N),\qquad
 V_{\beta,N}(r)=\operatorname{Var}_\beta\sum_xr_N(x)\sigma_x.
 \tag{HC5}
\]
The sampling argument below makes \(r_N\) summable. This class includes
all nonnegative Schwartz sources and
\(r(u)=(1+|u|^2)^{-4}\). The latter has every derivative integrable and
can dominate any fixed finite list of Schwartz profiles and their
fixed finite-order dilation derivatives.

## 2. The actual spectral scale equals the Gaussian variance scale

Stieltjes positivity gives, at each fixed \(\beta\),
\[
 S_\beta(\lambda)\le
 S_\beta(\lambda_0)\max\{1,\lambda_0/\lambda\},
 \qquad
 S_\beta(\lambda)\ge
 S_\beta(\lambda_0)\min\{1,\lambda_0/\lambda\}.
 \tag{HC6}
\]
Indeed \(S_\beta\) decreases and \(\lambda S_\beta(\lambda)\)
increases. These assertions include the nonnegative constant term in
HC2. With \(S_{\beta,N}=S_\beta(N^{-2})\), HC3 and
\(2(1-\cos u)\asymp u^2\) on the indicated domain yield
\[
 g_\beta(k)\le C S_{\beta,N}M(Nk),
 \qquad M(q)=\max\{1,|q|^{-2}\},
 \quad k\in[-\pi,\pi]^3\setminus\{0\}.
 \tag{HC7}
\]
For the region \(\|k\|_1>1\), use the infrared bound and
\(S_{\beta,N}\ge c_*\). All constants are uniform in
\(\beta\in[\beta_*,\beta_c]\) and real \(N\ge2\).

Here is the Fourier estimate that will also cover the polynomial
envelope. If \(f\) is smooth and \({\cal Q}(f)<\infty\), then
\[
 \left|\widehat f_N(k)\right|
 :=\left|\sum_xf(x/N)e^{-ik\cdot x}\right|
 \le C{\cal Q}(f)N^3(1+N|k|)^{-4}.
 \tag{HC8}
\]
To prove it, local Sobolev sampling on cubes of side \(N^{-1}\),
followed by summation over the disjoint cubes, gives
\[
 \sup_{a\in\mathbb R^3}
 \sum_x |f((x+a)/N)|
 \le C N^3\sum_{|\alpha|\le4}\|\partial^\alpha f\|_1.
\]
One may first apply the unit-cube \(W^{4,1}\) evaluation estimate to the
smooth function and rescale; the powers \(N^{-|\alpha|}\le1\) can be
discarded since \(N\ge1\). Apply the same estimate to
\(\partial_j^4 f\). The integral formula for four lattice differences
then gives
\[
 \sum_x|\Delta_j^4 f_N(x)|\le C N^{-1}{\cal Q}(f).
\]
Multiplication of the Fourier series by \((e^{ik_j}-1)^4\) is legitimate
by absolute summability. Choose a coordinate with
\(|k_j|\ge |k|/\sqrt3\), and use
\(|e^{ik_j}-1|\ge c|k_j|\) on this cell. Combining the resulting
\((N|k|)^{-4}\) bound with the first sampling estimate proves HC8.
The same reasoning with order \(m\) uses derivatives through \(m+4\);
hence an all-orders integrable smooth source has every stated
polynomial Fourier decay order.

For \(f=\phi\), HC7--8 and \(q=Nk\) imply
\[
 A_{\beta,N}^2\le C N^3S_{\beta,N}.
 \tag{HC9}
\]
The integral of \((1+|q|)^{-8}M(q)\) is finite in dimension three.

There is a uniform converse. On the fixed rescaled annulus
\(1\le|q|\le2\), HC3 and HC6 imply
\[
 g_\beta(q/N)\ge cS_{\beta,N}-C_0
\]
for all sufficiently large \(N\). The Gaussian Poisson formula is
\[
 \widehat\phi_N(q/N)
 =\pi^{3/2}N^3
 \sum_{\ell\in\mathbb Z^3}
       e^{-|q+2\pi N\ell|^2/4}.
\]
Thus its squared integral over that annulus after the change of
variables \(k=q/N\) lies between \(cN^3\) and \(CN^3\).
Separate the positive \(S_{\beta,N}\) term and the constant error when
integrating the lower sandwich; this gives
\[
 A_{\beta,N}^2\ge cN^3S_{\beta,N}-CN^3.
\]
In addition, \(g_\beta\ge c_*\) and Parseval give
\(A_{\beta,N}^2\ge c_*\sum_x\phi(x/N)^2\ge cN^3\).
This last bound absorbs the additive constant in the preceding
inequality. Consequently
\[
 \boxed{\quad A_{\beta,N}^2\asymp N^3S_{\beta,N}\quad}
 \tag{HC10}
\]
uniformly throughout the indicated temperature interval and all
sufficiently large real \(N\). There is no lower-residue assumption.

For completeness, the critical Gaussian-to-truncated-susceptibility
comparison is elementary here:
\[
 \boxed{\quad
 A_N^2\asymp N^3\chi_{\lfloor N\rfloor},\qquad
 S_N\asymp\chi_{\lfloor N\rfloor}.
 \quad}
 \tag{HC11}
\]
For the upper bound partition the lattice into translated cubes of side
\(j=\lfloor N\rfloor\). Each cube sum has variance at most \(j^3\chi_j\).
The supremum of \(\phi(x/N)\) on cube \(z\) is bounded by
\(C e^{-c|z|^2}\), with summable bound uniform in \(N/j\in[1,2]\).
Nonnegativity of \(G_c\) and covariance Cauchy--Schwarz between cube sums
give \(A_N^2\le Cj^3\chi_j\). For the lower bound restrict both Gaussian
source sites to \([-j,j]^3\), where \(\phi\) is bounded below. Each
displacement of sup norm at most \(j\) has at least \((j+1)^3\) ordered
pairs in that cube, giving \(A_N^2\ge cj^3\chi_j\).
Now use HC10. No differentiation of \(\chi_{\lfloor N\rfloor}\) occurs.

Finally, positive-source GKS and HC10 imply
\(S_{\beta,N}\le CS_N\). Inserting this into HC7 proves the useful
uniform original-density bound
\[
 \boxed{\quad
 g_\beta(k)\le C S_N M(Nk)
 \quad(\beta_*\le\beta\le\beta_c).
 \quad}
 \tag{HC12}
\]
This is obtained by comparing actual Gaussian variances and axis
transforms. It is not an assertion that \(g_\beta(k)\le g_c(k)\).

## 3. Uniform ordered homogeneous temperature comparison

For \(\beta_*\le\beta_1\le\beta_2\le\beta_c\), let
\(h=\beta_2-\beta_1\). Integration of the inverse response in section 1,
with the canonical limit at a critical endpoint, gives
\[
 g_{\beta_1}(k)^{-1}\le
 g_{\beta_2}(k)^{-1}+h\widehat A(k).
 \tag{HC13}
\]
If \(\widehat A(k)\le0\), the positive loss below is zero. Otherwise
inverting HC13 gives
\[
 q_h(k):=(g_{\beta_2}(k)-g_{\beta_1}(k))_+
 \le\frac{h\widehat A(k)g_{\beta_2}(k)^2}
          {1+h\widehat A(k)g_{\beta_2}(k)}
 \le\min\{g_{\beta_2}(k),6h g_{\beta_2}(k)^2\}.
 \tag{HC14}
\]
The denominator is positive. Neither the density difference nor its
Fourier transform is replaced by an everywhere nonnegative density.
This is the same signed inverse-flow loss inequality used in the
batch-12 thermal note; the scale-adapted majorant HC12 is new here.

For the nonnegative source \(r_N\), GKS supplies the left side of
\[
 0\le V_{\beta_2,N}(r)-V_{\beta_1,N}(r)
 \le\int |\widehat r_N(k)|^2q_h(k)\,dm(k).
 \tag{HC15}
\]
The equality before the upper bound uses the signed density difference.
Discarding its negative part is legitimate because
\(|\widehat r_N|^2\ge0\). Absolute source summability and \(g_\beta\in L^1\)
justify every Fourier interchange. No bounded-multiplier sum rule is
needed to make the opposite sign positive.

Put \(\varepsilon=hS_N\). By HC8, HC12 and HC14, the right side of
HC15 is at most
\[
 C{\cal Q}(r)^2N^3S_N
 \int_{\mathbb R^3}(1+|q|)^{-8}
           \min\{M(q),\varepsilon M(q)^2\}\,dq .
 \tag{HC16}
\]
For \(0<\varepsilon\le1\), split \(|q|<1\) at
\(|q|=\sqrt\varepsilon\). In radial coordinates the two bounds are
\[
 \int_0^{\sqrt\varepsilon}1\,d\rho
       =\sqrt\varepsilon,\qquad
 \varepsilon\int_{\sqrt\varepsilon}^1\rho^{-2}\,d\rho
       \le\sqrt\varepsilon.
\]
The part \(|q|\ge1\) is at most \(C\varepsilon\).
For \(\varepsilon\ge1\), use the integrable first member \(M(q)\);
for \(\varepsilon=0\), the loss is zero. Combining with HC10 proves
\[
 \boxed{\quad
 0\le\frac{V_{\beta_2,N}(r)-V_{\beta_1,N}(r)}{A_N^2}
 \le C{\cal Q}(r)^2
       \min\{1,\sqrt{(\beta_2-\beta_1)S_N}\}.
 \quad}
 \tag{HC17}
\]
The constant depends on the fixed \(\beta_*\) and the inherited
model constants, not on \(N,\beta_1,\beta_2,r\).
All physical temperature changes in HC17 are homogeneous on the
whole lattice.

## 4. Signed probes, actual covariance kernels and amplitude cost

Let real coefficient arrays \(c_i(x)\) be summable and satisfy
\[
 |c_i(x)|\le r(x/N)/A_N,\qquad
 X_i=\sum_xc_i(x)\sigma_x .
\]
The coefficient arrays are the same at the two compared temperatures;
the critical normalizer is not changed to a cooled one. Entrywise
\(G_{\beta_2}-G_{\beta_1}\ge0\) gives
\[
 \left|
 E_{\beta_2}X_iX_j-E_{\beta_1}X_iX_j
 \right|
 \le d_N(r),\qquad
 d_N(r):=\frac{V_{\beta_2,N}(r)-V_{\beta_1,N}(r)}{A_N^2}.
 \tag{HC18}
\]
Thus HC17 controls every entry of a fixed covariance matrix. A signed
probe's variance need not be temperature-monotone, and no Loewner
order of these matrices is asserted.

Also
\[
 H_N(r):=V_{c,N}(r)/A_N^2\le C{\cal Q}(r)^2.
 \tag{HC19}
\]
If a list is dominated only by \(b\,r_N/A_N\), replace \(r\) by \(br\).
The covariance error in HC17--18 then carries \(b^2\). For a changing
profile \(r^{(N)}\), its actual \({\cal Q}(r^{(N)})^2\) remains in the
estimate. A growing source or growing list of source derivatives is not
uniformly free.

## 5. The actual cooling window and the zero-residue branch

Suppose \(0\le h_N\le\beta_c-\beta_*\) and
\[
 h_NS_N\longrightarrow0
 \quad\Longleftrightarrow\quad
 h_N\chi_{\lfloor N\rfloor}\longrightarrow0.
 \tag{HC20}
\]
Then every fixed positive envelope in HC5 has vanishing relative
variance loss between the actual homogeneous state at
\(\beta_c-h_N\) and the critical state. HC18 applies at the original
critical normalizer to all fixed dominated signed probes. The result
holds along the full real scale whenever HC20 holds along that scale.
It proves neither HC20 for a prescribed nonvanishing scaled
temperature nor convergence of the critical family itself.

The canonical residue is
\(L_c=\lim_{\lambda\downarrow0}\lambda S_c(\lambda)\ge0\).
On its still-unselected zero branch,
\[
 L_c=0\ \Longrightarrow\
 S_N/N^2\longrightarrow0,\qquad
 \chi_{\lfloor N\rfloor}/N^2\longrightarrow0.
 \tag{HC21}
\]
This uses the Stieltjes residue and HC11, without Euclidean tangents.
For example, the actual sequence
\[
 h_N=\frac1{N\sqrt{S_N}}
\]
is eventually an allowed temperature gap and satisfies
\(h_NS_N=\sqrt{S_N}/N\to0\), whereas
\(N^2h_N=N/\sqrt{S_N}\to\infty\).
Consequently the present sufficient homogeneous window is strictly
wider than \(h_N=o(N^{-2})\) on this branch. Equivalently one can use
\(1/(N\sqrt{\chi_{\lfloor N\rfloor}})\), with the same conclusions.

On \(L_c>0\), \(S_N\sim L_cN^2\), and HC20 reduces to
\(h_NN^2\to0\). The separately inherited positive-residue homogeneous
theorem already permits every fixed bounded \(h_NN^2\); this note does
not improve that branch's endpoint range. Neither branch is selected
here. In particular a fixed nonzero \(h_NS_N\) is not proved to have
vanishing loss by HC17.

The earlier native-scale-comparison (16)–(19) already gives a
susceptibility-sized window for a finite observed record when only its
internal couplings are changed. Its locally cooled Gibbs law is not the
homogeneous cooled state. HC17 pays the latter directly in its actual
translation-invariant spectrum and does not assume a uniform growing
free-box variance-capture estimate.

## 6. All fixed mixed moments and the explicit exponential cost

This section additionally adopts the defect unit's full ordered
Wick-increment theorem as scoped in the source table. For every list of
\(2m\) labeled sites, repeated sites allowed, it gives
\[
 0\le \Delta G(A)\le
 \sum_{\{i,j\}\subset A}
       \Delta g(i,j)\,W_{\beta_2}(A\setminus\{i,j\}),
 \tag{HC22}
\]
where \(\Delta\) is the actual temperature increment and \(W\) is the
Gaussian pairing polynomial. Sum after taking the absolute values of
coefficients bounded by \(r_N/A_N\). Nonnegative terms and summable
sources justify the sums; the finite fixed-list critical passage is
already part of the adopted theorem. The result is
\[
 \left|
 E_{\beta_2}\prod_{i=1}^{2m}X_i-
 E_{\beta_1}\prod_{i=1}^{2m}X_i
 \right|
 \le m(2m-1)!!\,d_N(r)\,H_N(r)^{m-1}.
 \tag{HC23}
\]
There are \(\binom{2m}{2}(2m-3)!!=m(2m-1)!!\) distinguished pairings.
At order two the convention \((-1)!!=1\) applies. Odd moments vanish
by the common zero-field spin-flip symmetry.

For a fixed finite vector and \(z\in\mathbb C^m\), put
\(a=\sum_i|z_i|\). Expanding the entire transforms and using HC23
for the diagonal combination yields
\[
 \boxed{\quad
 \left|E_{\beta_2}e^{\sum_i z_iX_i}
       -E_{\beta_1}e^{\sum_i z_iX_i}\right|
 \le \frac{a^2}{2}\,d_N(r)
                   \exp\{a^2H_N(r)/2\}.
 \quad}
 \tag{HC24}
\]
At each fixed \(N\) the sources are bounded random variables because
their coefficient arrays are summable. Wick domination and HC19
justify the absolute power-series bound and its uniform fixed-\(a\)
use. The factor \(a^2e^{a^2H_N(r)/2}\) is retained for an increasing
amplitude. HC20 alone does not make this bound small on arbitrary
growing amplitude schedules.

In particular every existing subsequential critical law and all its
fixed Schwartz moments are preserved by the homogeneous cooling in
HC20 at this same normalizer. This is a transfer assertion: it does not
construct a critical tangent, identify two different critical tangents,
or supply the original pure-power amplitude. Strong field couplings
require a separate argument; none is asserted by the moment
comparison alone.

## 7. Provenance and remaining task

The deduction is HC10--12's scale-adapted actual spectral envelope,
followed by HC14's retained native positive-loss bound and HC16's
three-dimensional integral. The positive and negative Fourier parts
remain separate throughout. The direct source dependency stops before
the Euclidean/classical sections of the axis manuscript. The
zero-residue conclusion HC21 likewise has that narrower ancestry.
HC22--24 import the distinct all-even ordered-coupling theorem, not a
higher-Ursell monotonicity claim.

The current read-only intake checked Ising 3.3.2 batches 101 and 102,
their EFNT and LNR proofs, and Ising 3.3.4's latest GAS and CCL proofs.
EFNT treats the positive-classical branch and its full-deletion
certificate; LNR retains a magnetic-scale inverse-loss target and
fourth-error budget. GAS and CCL treat physical current-history fees.
No theorem with HC17's homogeneous zero-residue window was located
within that stated reading scope. This is a bounded comparison, not
a repository-wide priority claim.

The original cross-scale selection gap remains: no signed drift
integrability, stabilized critical variance ratios, anomalous exponent,
constant pure-power amplitude, non-Gaussian witness, or full-sequence
OS/Möbius limit is obtained. A temperature derivative has nowhere been
identified with a spatial dilation derivative. The file is new; all
peer units and frozen ancestors are unchanged.

