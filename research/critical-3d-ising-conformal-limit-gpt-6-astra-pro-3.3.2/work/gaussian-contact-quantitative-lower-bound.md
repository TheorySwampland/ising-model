# A quantitative lower bound on the Gaussian DLR contact response

Date: 2026-10-06. Model: the prescribed infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). This note is a sequel to `gaussian-variance-spectral-coercivity.md`; its frozen body is unchanged. The improvement comes from limiting how much positive radial mass the native infrared bound allows inside a ball.

## 1. Result and definitions

Use the same Gaussian source and actual variance:

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
S_N=\sum_xw_N(x)\sigma_x,\qquad
V_N=\mathbb ES_N^2,\qquad
\mathcal A_N=\sum_xw_N(x)^2.
\tag{1.1}
\]

Set \(t=\log N\), use a dot for \(\partial_t\), and write

\[
\overline H_N=\frac{V_N}{\mathcal A_N},\qquad
k_N=\tfrac12\partial_t\log V_N,\qquad
j_N=\tfrac12\partial_t\log\mathcal A_N.
\tag{1.2}
\]

There are fixed constants \(c>0\), \(N_1<\infty\) such that, for every real \(N\ge N_1\),

\[
\boxed{
k_N-j_N\ge c\frac{\overline H_N}{N^2}
\ge c'\frac{\chi_{\lfloor N\rfloor}}{N^2}.}
\tag{1.3}
\]

The already proved strict critical susceptibility growth then implies

\[
\boxed{N^{2/3}(k_N-j_N)\longrightarrow\infty.}
\tag{1.4}
\]

For the contact-normalized DLR score \(T_N\) in the preceding note, this is exactly

\[
N^{2/3}\bigl(-\mathbb E[T_N\dot Y_N]\bigr)\longrightarrow\infty,
\qquad Y_N=V_N^{-1/2}S_N.
\tag{1.5}
\]

These are all-real-scale statements in the fixed actual model. They do not assert a positive limiting value of the contact response.

## 2. Exact radial second-moment identity

Let \(o(z)\in\{0,1,2,3\}\) be the number of odd coordinates of \(z\in\mathbb Z^3\), and put

\[
r_N=\frac{\sum_{n\in\mathbb Z}e^{-(n-1/2)^2/N^2}}
           {\sum_{n\in\mathbb Z}e^{-n^2/N^2}},\qquad
h_N(z)=G(z)e^{-|z|^2/(4N^2)}r_N^{o(z)}.
\tag{2.1}
\]

The half-lattice Gaussian completion and Jacobi product proved in the preceding note give

\[
0<r_N<1,\qquad \dot r_N>0,\qquad
\overline H_N=\sum_z h_N(z).
\tag{2.2}
\]

For precision, the product used there is

\[
r_N=\prod_{n\ge1}
\left(\frac{1-q^{2n-1}}{1+q^{2n-1}}\right)^2,
\qquad q=e^{-\pi^2N^2}\in(0,1).
\]

Its source is [NIST DLMF, (20.5.3)--(20.5.4) at \(z=0\)](https://dlmf.nist.gov/20.5). The positive derivative and the absolute uniform convergence of the differentiated logarithmic product on each compact positive scale interval were checked in `gaussian-variance-spectral-coercivity.md`, Section 6.

Define the unnormalized radial second moment and parity moment

\[
M_{2,N}=\sum_z |z|^2h_N(z),\qquad
P_N=\sum_z o(z)h_N(z),
\tag{2.3}
\]

where \(|z|\) is the Euclidean norm. Termwise differentiation is valid on compact positive scale intervals because the Gaussian factor absorbs every fixed polynomial in \(|z|\). It yields the exact identity

\[
\boxed{
k_N-j_N
=\frac{M_{2,N}}{4N^2\overline H_N}
+\frac{\dot r_N}{2r_N}\frac{P_N}{\overline H_N}.}
\tag{2.4}
\]

Both terms are nonnegative. In particular, retaining the exact radial second moment gives

\[
k_N-j_N\ge\frac{M_{2,N}}{4N^2\overline H_N}.
\tag{2.5}
\]

There is no approximation by a continuum covariance or omission of a lattice-parity error in (2.4).

## 3. The infrared bound forces half the mass to a sufficient radius

The native infrared estimate, with the origin absorbed in its constant, is

\[
0\le G(z)\le\frac{C}{1+|z|_\infty}.
\tag{3.1}
\]

This is the specified model's three-dimensional consequence of the infrared and MMS bounds, also stated in [Duminil-Copin--Panis, arXiv:2404.05700v2, (1.6) and footnote 1](https://arxiv.org/html/2404.05700v2). The maximum-norm shell of integer radius \(m\ge1\) has \(24m^2+2\) sites. Since \(h_N(z)\le G(z)\), there is \(C_0\ge1\), independent of \(N\) and the real radius \(R\ge0\), such that

\[
\sum_{|z|_\infty\le R}h_N(z)
\le C_0(1+R)^2.
\tag{3.2}
\]

Fix a scale at which \(\overline H_N\ge8C_0\), and choose the real cutoff

\[
R_N^2=\frac{\overline H_N}{8C_0}.
\tag{3.3}
\]

Then \(R_N\ge1\), and (3.2) gives

\[
\sum_{|z|_\infty\le R_N}h_N(z)
\le4C_0R_N^2=\frac{\overline H_N}{2}.
\tag{3.4}
\]

Therefore at least half of the total mass lies at \(|z|_\infty>R_N\). On that set \(|z|^2\ge R_N^2\), so

\[
\boxed{
M_{2,N}\ge R_N^2\frac{\overline H_N}{2}
=\frac{\overline H_N^2}{16C_0}.}
\tag{3.5}
\]

Combining (2.5) and (3.5) proves the explicit bound

\[
k_N-j_N\ge\frac{\overline H_N}{64C_0N^2}
\quad\text{whenever }\overline H_N\ge8C_0.
\tag{3.6}
\]

The radius need not be an integer, and the argument does not require an additional restriction \(R_N\le N\). It uses the entire positive Gaussian-weighted mass and a bound on each inner ball. The known upper bound \(\overline H_N\le CN^2\) in any event implies \(R_N=O(N)\).

## 4. All-scale critical consequence and provenance

The preceding Gaussian variance note proves

\[
\overline H_N\asymp\chi_{\lfloor N\rfloor}
\quad(N\ge2).
\tag{4.1}
\]

For example, its exact center decomposition gives \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\), while \(\mathcal A_N\asymp N^3\). Constants do not depend on the real observation scale. That comparison uses the all-ratio sliding infrared theorem in [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6).

The strict growth

\[
\frac{\chi_n}{n^{4/3}}\longrightarrow\infty
\tag{4.2}
\]

is existing work of the original equal-status unit, in its [susceptibility bound](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) and [strict refinement](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md). Both were read in full at this pinned commit, including the fixed-earlier-scale interpolation and the order of limits. The source adoption and underlying primary hypotheses are recorded in `review-susceptibility-growth-adoption.md`. Equation (4.2) is credited to that unit; the present note adds the consequence for the native Gaussian contact response.

Equations (4.1)--(4.2) imply \(\overline H_N\to\infty\), so the threshold in (3.6) holds at every sufficiently large real scale. They also give

\[
N^{2/3}(k_N-j_N)
\ge c\frac{\chi_{\lfloor N\rfloor}}{N^{4/3}}
\longrightarrow\infty,
\tag{4.3}
\]

because \(\lfloor N\rfloor/N\to1\). This proves (1.3)--(1.4). The exact DLR contact identity \(\mathbb E[T_N\dot Y_N]=j_N-k_N\) proves (1.5). No rate is assigned to the divergent factor in (4.3).

Since \(j_N=3/2+O(e^{-cN^2})\), the same statement may also be written

\[
N^{2/3}(k_N-3/2)\longrightarrow\infty.
\tag{4.4}
\]

## 5. Comparison with the radial-moment route and the remaining drift

The separate weighted radial theorem at \(r=4\) gives \(A_4(N)/N^{16/5}\to\infty\). Inserting this directly into \(M_{2,N}\), then using only \(\overline H_N\le CN^2\), would yield \(N^{4/5}(k_N-j_N)\to\infty\). The half-mass argument instead uses the total mass itself to choose the radius, and gives the stronger exponent \(2/3\) in (1.4). It requires no weighted-moment theorem beyond the already established susceptibility growth.

Equation (1.3) does not supply a scale-independent positive lower bound, because no positive lower bound on \(\chi_N/N^2\) has been proved. Small responses along selected scales are not excluded by this estimate. The bare power \(N^{-2/3}\) is integrable with respect to \(d\log N\), while the divergent factor in (1.4) has no specified rate. This is not a claim that the contact response tends to zero on the full sequence: that would contradict \(\overline H_N\gg N^{4/3}\) after integrating its exact logarithmic derivative. Finally, \(j_N\) is the volume-normalization center, approaching \(3/2\). The unknown critical exponent in the original pure-power problem is not identified with this center. No sign, integrability, or finite total variation is established here for the drift after subtraction of that unknown exponent. The fixed pure-power amplitude and full-sequence conformal scaling limit remain unresolved.
