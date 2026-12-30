# Logarithmic scale concentration and the exact Gaussian scale germ

Research batch 17, 2026-10-07 UTC. Model throughout: the prescribed infinite-volume free-box, zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), at its fixed critical inverse temperature and unit coupling. Every observation width is real. All pre-existing repository files remain read-only.

This note tests a proposed route from scale decorrelation to uniqueness of the normalized field law. It proves an actual-model exponential concentration estimate for logarithmic empirical field observations, and then proves that the sigma-algebra of the entire exact far-scale record is nontrivial: one centered Gaussian probe, observed on any open interval of arbitrarily large widths, still determines the original spin at the origin. A quantitative sensitivity bound reconciles these two facts. Neither result proves a fixed power, a limiting amplitude, or uniqueness of the full spin-field law.

## 1. Native variable and statement

Put

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,\qquad
b_N=V_N^{-1/2},
\]
\[
X_N(f)=b_N\sum_x f(x/N)\sigma_x,\qquad
Y_N=X_N(w_1),\qquad N>0.
\tag{SG1}
\]

The normalization \(b_N\) is deterministic. It is the actual Gaussian variance normalization, with \(\mathbb E Y_N^2=1\), and is not assumed to have a power-law asymptotic.

For a fixed \(p>3\), write

\[
\|f\|_{p,0}=\sup_{u\in\mathbb R^3}(1+|u|)^p|f(u)|.
\]

If \(F:\mathbb R^k\to\mathbb R\) is coordinatewise Lipschitz with constants \(L_1,\ldots,L_k\), meaning

\[
|F(v)-F(v')|\le\sum_{i=1}^kL_i|v_i-v_i'|,
\]

and \(f_1,\ldots,f_k\) are real Schwartz functions, set

\[
F_N=F(X_N(f_1),\ldots,X_N(f_k)),\qquad
\mathcal L_p(F;f)=\sum_{i=1}^kL_i\|f_i\|_{p,0}.
\tag{SG2}
\]

Constants below may depend on \(p\) and the fixed model, but not on the observation widths, the length of the logarithmic interval, or the number of probes except through the displayed seminorm.

**Native concentration theorem.** For \(1\le N\le M\),

\[
\boxed{0\le\mathbb E[Y_NY_M]\le C(N/M)^{1/2},}
\tag{SG3}
\]

and, for two real Lipschitz cylinders as in SG2,

\[
\boxed{
|\operatorname{Cov}(F_N,K_M)|
\le C_p\,\mathcal L_p(F;f)\mathcal L_p(K;g)(N/M)^{1/2}.
}
\tag{SG4}
\]

For \(a\ge0\), \(T>0\), and bounded \(F\), define

\[
\mathcal A_{a,T}(F)=\frac1T\int_a^{a+T}F_{e^t}\,dt,
\qquad
\overline{\mathcal A}_{a,T}(F)=\mathbb E\mathcal A_{a,T}(F).
\]

Then

\[
\boxed{
\mathbb E\exp\!\left\{s[\mathcal A_{a,T}(F)-\overline{\mathcal A}_{a,T}(F)]\right\}
\le \exp\!\left\{\frac{C_p s^2\mathcal L_p(F;f)^2}{T}\right\},
\quad s\in\mathbb R.
}
\tag{SG5}
\]

Consequently,

\[
\boxed{
\mathbb P\!\left(
|\mathcal A_{a,T}(F)-\overline{\mathcal A}_{a,T}(F)|\ge u
\right)
\le 2\exp\!\left\{-\frac{c_p T u^2}{\mathcal L_p(F;f)^2}\right\}.
}
\tag{SG6}
\]

The zero-seminorm case means that \(F_N\) is a deterministic constant and is treated directly. For each fixed \(a\), every countable family of bounded cylinders satisfies, simultaneously almost surely,

\[
\mathcal A_{a,T}(F)-\overline{\mathcal A}_{a,T}(F)
=O_F\!\left(\sqrt{\frac{\log T}{T}}\right),
\qquad T\to\infty.
\tag{SG7}
\]

SG5 concerns concentration around the deterministic average of the moving laws. It does not assert convergence of that deterministic average.

**Exact scale-germ theorem.** Let

\[
r_m=\#\{x\in\mathbb Z^3:|x|^2=m\},\qquad
A_m=\sum_{|x|^2=m}\sigma_x,\qquad
\mathcal R=\sigma(A_m:m\ge0).
\]

For every \(R>0\), and every countable dense set \(D_R\subset(R,R+1)\),

\[
\boxed{
\sigma(Y_N:N\in D_R)
=\sigma(Y_N:N>R)
=\mathcal R.
}
\tag{SG8}
\]

The equality holds as sub-sigma-algebras on the original spin configuration space, and hence also after completion under the critical state. In particular,

\[
\boxed{
\bigcap_{R>0}\sigma(Y_N:N>R)=\mathcal R,\qquad
\mathbb E[\sigma_0\mid\mathcal R]=\sigma_0.
}
\tag{SG9}
\]

Since \(A_0=\sigma_0\) is an unbiased sign, if \(Z_R=(Y_N)_{N\in D_R}\), then

\[
\boxed{
\operatorname{TV}\!\left(
\mathcal L(\sigma_0,Z_R),
\mathcal L(\sigma_0)\otimes\mathcal L(Z_R)
\right)=\frac12.
}
\tag{SG10}
\]

Here TV is the supremum over measurable events, or half the total variation norm. The theorem uses a continuum of real widths through a countable dense subset of an open interval. It makes no recovery claim for a prescribed discrete sequence whose only accumulation point is \(N=\infty\).

**Finite-record sensitivity theorem.** For a coordinatewise Lipschitz \(H:\mathbb R^q\to\mathbb R\) with constants \(\ell_j\), and widths \(N_j\ge R\ge1\),

\[
\boxed{
\left|\mathbb E\left[\sigma_0 H(Y_{N_1},\ldots,Y_{N_q})\right]\right|
\le C\sum_{j=1}^q\ell_jN_j^{-1/2}.
}
\tag{SG11}
\]

If \(e=\|H(Y_{N_1},\ldots,Y_{N_q})-\sigma_0\|_2<1\), then

\[
\boxed{
\sum_{j=1}^q\ell_jN_j^{-1/2}\ge c(1-e),
\qquad
\sum_{j=1}^q\ell_j\ge c\sqrt R(1-e).
}
\tag{SG12}
\]

Uniformly accurate finite-record reconstruction is nevertheless possible: for every \(R>0\) and \(\varepsilon>0\), there are finitely many \(N_j\in D_R\) and signed real coefficients \(c_j\) such that

\[
\boxed{
\sup_{\sigma\in\{\pm1\}^{\mathbb Z^3}}
\left|\sigma_0-\sum_jc_jY_{N_j}(\sigma)\right|<\varepsilon.
}
\tag{SG13}
\]

Thus the analytic recovery in SG8 is not a bounded-sensitivity inference uniform in \(R\). SG12 gives an explicit necessary cost for SG13 in the actual critical state.

## 2. What is inherited, and what is new here

The all-ratio susceptibility estimate used below is Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6):

\[
\frac{\chi_L}{L^2}\le C\frac{\chi_\ell}{\ell^2},
\qquad L\ge\ell\ge1,\qquad
\chi_L=\sum_{|x|_\infty\le L}G(x).
\tag{SG14}
\]

Its dimension assumption is \(d>2\); it applies to the fixed nearest-neighbor model at \(\beta_c\), with \(1/\beta_c\) absorbed in \(C\). The proof is first below criticality and then passes by the stated continuity of fixed correlations. Its Fourier argument and its prefactor correction are reviewed in section 8. No four-dimensional Gaussianity conclusion is used.

The Gaussian variance comparison and the centered coordinate-oscillation bound are already retained in the own unit. The complete texts of [gaussian-variance-spectral-coercivity.md](https://github.com/TheorySwampland/ising-model/blob/4aee7e7c22c3f93252381de6cf5e0e8a3b7bca15/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md) and [lipschitz-local-odd-moment-comparison.md](https://github.com/TheorySwampland/ising-model/blob/4aee7e7c22c3f93252381de6cf5e0e8a3b7bca15/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md) were read before selecting this mechanism. In particular, the latter already proves

\[
|\operatorname{Cov}(U,W)|\le\sum_{x,y}a_x(U)a_y(W)G(x-y),
\]
\[
\mathbb Ee^{s(U-\mathbb EU)}
\le\exp\!\left(s^2\sum_{x,y}a_x(U)a_y(U)G(x-y)\right)
\tag{SG15}
\]

for an arbitrary real spin function with suitable coordinate-oscillation bounds \(a_x\), with infinite-volume and absolutely summable extensions. Neither general inequality is claimed as new.

The earlier spectral-coercivity note also controls the overlap of \(Y_N,Y_M\) and distinguishes it from an auxiliary Laplace overlap. SG3 is the direct real-space all-ratio bound needed for integration over an arbitrarily long logarithmic interval; it has an unspecified fixed prefactor and no additive error floor. Its application to all Schwartz cylinders, the exponential empirical concentration, the complete real-width sigma-algebra identity, the sensitivity bound, and the reconstruction statement are the present additions. The exact record identity SG8 itself needs only bounded spins and a nonzero deterministic normalization; the quantitative estimates use the native critical-state input.

The older amplitude and cocycle analyses were inspected to avoid repeating them. In particular, no claimed inference from regular variation to a constant amplitude is made here, and no new oscillatory comparison model is constructed.

## 3. An all-ratio bound for the actual Gaussian overlap

Write

\[
H_N=\sum_zG(z)e^{-|z|^2/(4N^2)}.
\]

Nonnegative correlations and SG14 give, for all real \(N\ge1\),

\[
H_N\asymp\chi_{\lfloor N\rfloor},\qquad
H_M/H_N\le C(M/N)^2\quad(M\ge N\ge1),\qquad
H_N\le CN^2.
\tag{SG16}
\]

For completeness, keep the cube \(\Lambda_{\lfloor N\rfloor}\) for the first lower bound. For the upper bound, divide its complement into dyadic cubes of radii comparable to \(2^jN\), use the Gaussian factor \(Ce^{-c4^j}\), and apply SG14 once at each actual pair of radii. The susceptibility factor is at most \(C4^j\), with one constant before summation. Rounding uses \(N/\lfloor N\rfloor\le2\). The middle inequality follows by the same comparison and one application of SG14, and the last one uses the fixed lower radius one.

Square completion at equal widths gives

\[
V_N=\sum_zG(z)e^{-|z|^2/(4N^2)}
\sum_{x\in\mathbb Z^3}e^{-|x-z/2|^2/N^2}
\asymp N^3H_N.
\tag{SG17}
\]

The lattice Gaussian sum is uniformly comparable to \(N^3\) for all centers and \(N\ge1\): compare each unit cube with a fixed enlargement or contraction of a Euclidean Gaussian, treating the compact range of widths separately.

For unequal widths \(1\le N\le M\), put

\[
q=\frac{NM}{\sqrt{N^2+M^2}},\qquad
L=\sqrt{\frac{N^2+M^2}{2}}.
\]

Then \(N/\sqrt2\le q\le N\) and \(M/\sqrt2\le L\le M\). The exact completion is

\[
\begin{aligned}
\mathbb E[S_NS_M]
&=\sum_zG(z)e^{-|z|^2/[2(N^2+M^2)]}\\
&\quad\times
\sum_y\exp\!\left[-\frac{|y+zM^2/(N^2+M^2)|^2}{2q^2}\right],
\qquad S_N=\sum_xw_N(x)\sigma_x.
\end{aligned}
\tag{SG18}
\]

The inner sum is at most \(Cq^3\le CN^3\), uniformly in its center, because \(q\ge1/\sqrt2\). Thus

\[
0\le\mathbb E[Y_NY_M]
\le C\frac{N^3H_M}{\sqrt{N^3H_N\,M^3H_M}}
\le C(N/M)^{1/2}.
\]

This proves SG3. The argument is in the actual infinite state and retains both actual variance denominators.

## 4. Schwartz envelopes and nonlinear cylinders

For any real Schwartz \(f\) and \(p>3\),

\[
|f(u)|\le C_p\|f\|_{p,0}
\sum_{j=0}^{\infty}2^{-pj}e^{-|u|^2/(2\,4^j)}.
\tag{SG19}
\]

Indeed, choose \(j=0\) for \(|u|\le1\), and otherwise choose the least \(j\) with \(2^j\ge|u|\). That summand is a fixed multiple of the required polynomial majorant. No Gaussian tail is presumed for a general Schwartz function.

The same all-ratio input gives

\[
\sqrt{V_{2^jN}/V_N}\le C\,2^{5j/2}.
\]

Apply SG3 at widths \(2^jN\) and \(2^\ell M\). For \(M\ge N\),

\[
\left(\frac{\min(2^jN,2^\ell M)}
{\max(2^jN,2^\ell M)}\right)^{1/2}
\le (N/M)^{1/2}2^{(j+\ell)/2}.
\]

Combining these inequalities with SG19 gives the positive-source estimate

\[
\begin{aligned}
&b_Nb_M\sum_{x,y}|f(x/N)||g(y/M)|G(x-y)\\
&\qquad\le C_p\|f\|_{p,0}\|g\|_{p,0}(N/M)^{1/2}
\left(\sum_{j\ge0}2^{-(p-3)j}\right)^2.
\end{aligned}
\tag{SG20}
\]

The geometric sum is finite precisely in the range used here. All summands are nonnegative; Tonelli justifies the envelope sum. Absorbing its value into \(C_p\), SG20 also gives a common normalized covariance bound at \(N=M\).

Flipping \(\sigma_x\) changes the cylinder \(F_N\) by at most

\[
2b_N\sum_iL_i|f_i(x/N)|.
\]

Hence the indicated positive coefficients are admissible in SG15. Equation SG20 proves SG4.

For clarity about the inherited covariance inequality, its short algebra is exact: if \(A=\sum_xa_x(U)\sigma_x\), then \(A+U\) and \(A-U\) are increasing spin functions. Apply FKG to \(A\pm U,B\pm W\), add the two equal-sign inequalities and then the two opposite-sign inequalities, and cancel the cross terms. The result is the first SG15 even when the cylinders use signed Schwartz tests.

The FKG premise for finite free Ising boxes follows from nonnegative pair couplings. A Boolean-cube proof is available by induction: condition on the last spin, apply the induction hypothesis to each conditional Ising measure, and use that their likelihood ratio is an increasing exponential of a nonnegative linear spin form. The upper conditional measure then stochastically dominates the lower one by the same lower-dimensional FKG inequality. Total covariance, with the two increasing conditional means, completes the induction. Local convergence of free boxes and uniform absolute-source approximation pass the covariance calculation to the prescribed state.

## 5. Exponential concentration of the logarithmic empirical observation

For fixed \(a,T\), the coordinate oscillation of \(\mathcal A_{a,T}(F)\) is bounded by

\[
\alpha_x=\frac1T\int_a^{a+T}b_{e^t}
\sum_iL_i|f_i(x/e^t)|\,dt.
\tag{SG21}
\]

This is an \(\ell^1(\mathbb Z^3)\) sequence. On a compact positive width interval, \(b_N\) is continuous and bounded, and the lattice sums of the fixed Schwartz envelopes are uniformly finite. This also makes the scale integrals and source truncations uniform in the spin configuration.

Let \(A=\sum_x\alpha_x\sigma_x\). By SG20 and Tonelli,

\[
\begin{aligned}
\operatorname{Var}(A)
&\le\frac{C_p\mathcal L_p(F;f)^2}{T^2}
\int_a^{a+T}\int_a^{a+T}e^{-|t-s|/2}\,dt\,ds\\
&=\frac{C_p\mathcal L_p(F;f)^2}{T^2}
\big[4T-8(1-e^{-T/2})\big]\\
&\le\frac{4C_p\mathcal L_p(F;f)^2}{T}.
\end{aligned}
\tag{SG22}
\]

Apply the centered bound in SG15 and absorb the numerical factor. This proves SG5; optimization over \(s\) proves SG6.

The centered exponential comparison being used here retains its factor correctly. In a finite box, couple the measures tilted by \(sU\), \(0\), and \(\pm sA\) using common-site heat-bath updates. The coordinate bound places the first two configurations between the last two. Since the original measure is spin-flip symmetric,

\[
\mathbb E_{sU}U-\mathbb EU\le2\mathbb E_{sA}A.
\]

Integration from \(0\) to \(s\ge0\) gives

\[
\log\mathbb Ee^{s(U-\mathbb EU)}
\le2\log\mathbb Ee^{sA}
\le s^2\operatorname{Var}(A).
\]

The final inequality is the standard positive-source zero-field Ising pairing bound, applied to the linear \(A\), as in the retained complete comparison proof. Applying the result to \(-U\) gives negative \(s\). No pairing inequality for a general nonlinear \(U\) is presumed.

The order of approximation for the continuous average is as follows. Fix \(a,T,s\) first, truncate every spatial source to one finite cube, and regard the scale integral as a function of the finitely many spins in that cube. Apply the finite-box comparison and then increase the surrounding free box; the deterministic coefficients retain the original \(b_N\). The truncated covariance converges to its actual infinite-state value. On the fixed compact width interval, Schwartz summability gives uniform convergence of the truncated cylinders and an \(\ell^1\) majorant for the truncated versions of SG21. Thus both the exponential expectation and the quadratic covariance majorant converge when the source cube is removed. Riemann sums may be used before these limits if desired, with uniform convergence at fixed source cube and fixed interval. Only after this exact fixed-\(a,T,s\) passage is SG22 used with its uniform \(1/T\) bound.

For SG7, apply SG6 at integer \(T=n\) with \(u=K_F\sqrt{\log n/n}\), choosing \(K_F\) so that the probabilities are summable. Borel–Cantelli gives the assertion on integers. If \(n\le T<n+1\), boundedness of \(F\) gives

\[
|\mathcal A_{a,T}(F)-\mathcal A_{a,n}(F)|
\le 2\|F\|_\infty/n,
\]

and the same bound holds for their means. This fills every real \(T\), without a sparse-width conclusion being substituted for a full-width one. Taking the intersection of the probability-one events handles any prescribed countable family.

For example, one may take the sine and cosine of every rational linear combination from a countable dense set of real Schwartz functions. These are a determining cylindrical family for possible field laws. SG7 shows that their empirical values asymptotically agree with their deterministic logarithmic averages. No limit for those averages, or for the original unmixed marginal laws, follows from concentration alone.

## 6. Exact reconstruction from arbitrarily far real widths

This section is deterministic on the spin configuration space. The crude bound

\[
r_m\le(2\sqrt m+1)^3\le C(m+1)^{3/2}
\]

is sufficient. For every allowed shell sequence \(A=(A_m)\), the series

\[
\mathscr F_A(z)=\sum_{m=0}^{\infty}A_m z^m,\qquad |z|<1,
\tag{SG23}
\]

converges normally on compact subsets of the open unit disk. It is analytic, and

\[
S_N=\mathscr F_A\!\left(e^{-1/(2N^2)}\right).
\tag{SG24}
\]

Knowing the deterministic positive \(b_N\), the normalized and unnormalized records generate the same sigma-algebra.

Here is a measurable reconstruction, rather than only an appeal to analytic uniqueness. Define the compact metrizable coefficient space

\[
\mathcal K=\prod_{m=0}^{\infty}
\{-r_m,-r_m+2,\ldots,r_m\},
\]

with the singleton \(\{0\}\) when \(r_m=0\). Enumerate \(D_R=\{N_j:j\ge1\}\). The map

\[
\mathcal E_R:\mathcal K\longrightarrow\mathbb R^{\mathbb N},
\qquad
A\longmapsto
\left(b_{N_j}\mathscr F_A(e^{-1/(2N_j^2)})\right)_{j\ge1}
\tag{SG25}
\]

is continuous in the product topologies. For every fixed coordinate, convergence is uniform over \(\mathcal K\) after truncating the series, by the displayed polynomial coefficient bound.

It is injective. If two coefficient sequences have the same image, their difference is an analytic function vanishing on the transformed dense subset of \((R,R+1)\). Those zeros have an accumulation point strictly inside \((0,1)\), hence inside the analytic domain. The identity theorem forces equality of all coefficients.

A continuous injection from a compact space into a Hausdorff space is a homeomorphism onto its image: images of compact closed subsets are closed in that image. Thus every coefficient \(A_m\) is a measurable function of the countable record in SG25. Conversely, each \(Y_N\) is a measurable function of the coefficients by SG24. This proves both inclusions in SG8 and then SG9.

The distinction between an open interval and an arbitrary sequence tending to infinity is essential. For \(N_j\to\infty\), the transformed points tend to \(z=1\), which is on the boundary of the analytic domain. The identity theorem used above has no such implication.

For SG10, let \(h_R(Z_R)=\sigma_0\) be the recovered sign. Under the true joint law the event

\[
E_R=\{(s,z):s=h_R(z)\}
\]

has probability one. Under the product law its probability is \(1/2\), since \(s\) is an independent unbiased sign. This gives the lower bound \(1/2\). For the upper bound, condition on \(z\): the true conditional sign is \(\delta_{h_R(z)}\), while the product conditional sign is \((\delta_{-1}+\delta_{+1})/2\), whose TV distance is exactly \(1/2\). Integration gives equality. In the convention without the half factor, the corresponding variation norm is one.

## 7. Finite reconstruction, sensitivity and stable finite-observation limits

### 7.1 Finite signed combinations can reconstruct a microscopic spin

Let \(\mathcal M=\{m:r_m>0\}\), and use the real Banach space

\[
\mathcal B=\left\{a=(a_m)_{m\in\mathcal M}:
\|a\|_{\mathcal B}=\sum_{m\in\mathcal M}r_m|a_m|<\infty\right\}.
\]

For \(s>0\), let \(v_s=(e^{-sm})_{m\in\mathcal M}\). The linear span of \(v_s\) for \(s=1/(2N^2)\), \(N\in D_R\), is dense in \(\mathcal B\).

To prove this, suppose a bounded linear functional annihilates the span. It has the form

\[
a\longmapsto\sum_m r_m h_m a_m,\qquad \sup_m|h_m|<\infty.
\]

Its values on \(v_s\) define

\[
\mathscr H(s)=\sum_m r_m h_m e^{-sm},
\]

analytic on \(\{\operatorname{Re}s>0\}\), by normal convergence. Its vanishing on the transformed dense set in a positive real interval forces it to vanish throughout that half-plane. Equivalently, \(\sum_m r_mh_m z^m\) vanishes for every \(0<z<1\), so each coefficient is zero. The functional is zero. If the closed span were proper, Hahn–Banach applied to its quotient would provide a nonzero annihilating functional, a contradiction.

In particular, the vector \(a_m=\mathbf1_{\{m=0\}}\) belongs to this closure. Hence there are a finite set of such \(N_j\) and coefficients \(d_j\) with

\[
\sum_m r_m\left|
\mathbf1_{\{m=0\}}-\sum_jd_j e^{-m/(2N_j^2)}
\right|<\varepsilon.
\]

Multiplying by the actual shell spin sums, whose absolute values are at most \(r_m\), proves SG13 with \(c_j=d_j/b_{N_j}\). This argument is an existence proof with signed coefficients. It supplies no uniform bound on their size or on the number of sampled widths.

There is even an exact bounded Lipschitz finite-record classifier of \(\sigma_0\) for each fixed \(R\). Choose \(\varepsilon<1/2\) in SG13 and apply a bounded piecewise linear function equal to \(+1\) on \([1-\varepsilon,\infty)\) and to \(-1\) on \((-\infty,-1+\varepsilon]\). Its Lipschitz constants inherit the large coefficients of the signed combination. Thus the fixed-sensitivity hypothesis in SG11 is substantive.

### 7.2 A quantitative necessary sensitivity

The exact root covariance and SG16–SG17 give

\[
0\le \mathbb E[\sigma_0Y_N]
=\frac{H_{N/\sqrt2}}{\sqrt{V_N}}
\le C\frac{\sqrt{H_N}}{N^{3/2}}
\le CN^{-1/2},\qquad N\ge1.
\tag{SG26}
\]

The coordinate-oscillation majorant for \(H(Y_{N_1},\ldots,Y_{N_q})\) has coefficients \(\sum_j\ell_jb_{N_j}w_{N_j}(x)\). Apply the first SG15 with the other function \(\sigma_0\), and use SG26. This proves SG11.

If the \(L^2\) prediction error is \(e<1\), Cauchy–Schwarz gives

\[
\mathbb E[\sigma_0H]\ge1-\|\sigma_0-H\|_2=1-e.
\]

Combining with SG11 proves SG12. In the uniform approximation SG13 one can take \(e\le\varepsilon\), and the necessary bound applies to \(\ell_j=|c_j|\).

### 7.3 Every fixed microscopic observable becomes independent of a fixed field cylinder

There is a complementary native statement that is stronger than merely recording the nontrivial tail. If \(U\) is any bounded measurable function of the entire original spin configuration and \(F_N\) is a fixed bounded Lipschitz cylinder as in SG2, then

\[
\boxed{\operatorname{Cov}(U,F_N)\longrightarrow0,\qquad N\to\infty.}
\tag{SG27}
\]

For a function \(U\) supported on a fixed finite spin set, its oscillation sequence is finite. For each fixed lattice site \(z\), SG19, a fixed-center Gaussian bound, and SG16–SG17 imply

\[
b_N\sum_xG(x-z)|f(x/N)|
\le C_{p,z}\|f\|_{p,0}N^{-1/2}.
\tag{SG28}
\]

To check the fixed-center bound explicitly, for \(M\ge N\ge1\),

\[
w_M(x)\le e^{|z|^2/(2M^2)}w_{\sqrt2M}(x-z).
\]

The resulting Gaussian correlation sum is \(H_M\), up to a fixed width factor. SG16 bounds its ratio to \(H_N\) by \(C(M/N)^2\). Summing the SG19 coefficients uses \(\sum_j2^{-(p-2)j}<\infty\), and division by \(\sqrt{V_N}\) gives SG28. The covariance inequality SG15 then proves the \(O_U(N^{-1/2})\) version of SG27 for each fixed local \(U\).

For arbitrary bounded \(U\), let \(U_K=\mathbb E[U\mid\sigma_x:x\in\Lambda_K]\). Conditional-expectation martingale convergence gives \(\|U-U_K\|_1\to0\). For fixed \(K\), \(U_K\) is a bounded function on a finite spin cube, so its covariance tends to zero. Also

\[
|\operatorname{Cov}(U-U_K,F_N)|
\le2\|F\|_\infty\|U-U_K\|_1.
\]

First let \(N\to\infty\), and then \(K\to\infty\). This proves SG27. No rate for a nonlocal \(U\) is asserted.

Consequently every subsequential joint law limit of any fixed finite family \(X_N(f_i)\) is asymptotically independent of every fixed bounded original-spin observable, in this stable finite-dimensional sense. This does not conflict with SG8: the recovery function there changes with the entire tail record and cannot be bounded by one fixed cylinder seminorm. SG27 selects no particular subsequential law.

## 8. Source check and implication for the original target

The positive-coupling FKG input was checked against Fortuin–Kasteleyn–Ginibre, [*Correlation Inequalities on Some Partially Ordered Sets*, CMP 22 (1971)](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf), Proposition 1, its complete induction proof, and the two-body Ising specialization on pp. 98–99. Section 4 also supplies the required specialized Boolean-cube proof by conditioning and monotone likelihood ratio. It does not require association of a nonlinearly tilted measure.

For SG14, the primary text of Aizenman–Duminil-Copin, arXiv:1912.07973v4, §5.3 was inspected through the proof of Theorem 5.6. The precise retained bridge is [review-variance-density-envelope.md, §3](https://github.com/TheorySwampland/ising-model/blob/4aee7e7c22c3f93252381de6cf5e0e8a3b7bca15/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-variance-density-envelope.md), freshly read in full through that section during independent review. It restricts the Fourier comparison to \([-r\ell/L,r\ell/L]^3\), \(r=\pi/12\), using coordinate monotonicity to bound the discarded Gaussian tails by the retained integral. Then \(q=(L/\ell)p\) satisfies \(\|q\|_1\le\pi/4\), so both axial and vector comparisons stay within their proved domains. Restoring the Fourier-volume factors gives \((L/\ell)^2\); the additive \(C/\beta\) term contributes its Gaussian integral of order \(\ell^{-3}\) before that conversion. The onsite Ising term absorbs the resulting constant for \(\beta\) in a fixed interval below \(\beta_c>0\). This is an already retained correction, identified more precisely here after the independent reviewer requested the exact bridge.

The critical passage needed for this Gaussian two-point estimate does not require equality of different critical-state prescriptions. For every fixed \(x\), GKS monotonicity and finite-volume continuity give
\[
\sup_{\beta<\beta_c}G_\beta^{\mathrm f}(0,x)
=\sup_{\beta<\beta_c}\sup_kG_{\Lambda_k,\beta}^{\mathrm f}(0,x)
=\sup_kG_{\Lambda_k,\beta_c}^{\mathrm f}(0,x)
=G_{\beta_c}^{\mathrm f}(0,x).
\]
Positive summation, or dominated convergence at each fixed Gaussian width, now passes the subcritical estimate to exactly the prescribed critical free state. No separate critical-continuity theorem is adopted for this step. The transverse spectral assertions behind the primary Fourier argument remain inherited inputs to this note; a separate subsequent flow review freshly reads Appendix A.3 and independently reconstructs only its axial delta specialization. These distinct reading scopes are recorded in the ledger.

The compact coefficient-space argument, Banach-space density proof, TV calculation, Schwartz extension, scale integration, and sensitivity estimate above are proved in this note. No covariance comparison field, critical simulation, finite-current enumeration, or numerical analytic continuation is used.

Three boundaries follow directly.

* SG5–SG7 remove fluctuations of the empirical bounded cylinder observation around its deterministic logarithmic mean. They neither make that mean converge nor imply that the moving mean \(\mathbb EF_N\) is Cauchy.
* SG8–SG13 rule out upgrading bounded-cylinder scale decorrelation to unrestricted total-variation independence of the complete exact far-scale record, even for the actual lattice and a single Gaussian center. Any such upgrade would contradict the recovered unbiased \(\sigma_0\).
* These results concern the common-spin coupling and observable sensitivity. They do not obstruct distributional convergence of \(X_N\), and do not make the fixed-power variance primitive converge.

Law averaging has an additional algebraic boundary. If \(P_t\) is the centered law of \(X_{e^t}(f)\), and \(\overline P\) is an average over a probability distribution of scales, then

\[
\kappa_4(\overline P)
=\operatorname{average}_t\kappa_4(P_t)
+3\operatorname{Var}_t\!\big(\mathbb E_{P_t}X^2\big).
\tag{SG29}
\]

All quantities are finite for averages over compact scale intervals, and the identity is just the expansion of the fourth cumulant. For a nonnegative \(f\), the individual Ising fourth cumulants are nonpositive; their law average need not inherit that sign from this information, because the last term is nonnegative. For the reference Gaussian \(f=w_1\), the variances are all exactly one and that last term vanishes. No actual asymptotic violation of an Ising inequality by the logarithmic mean is being asserted.

The original remaining task still requires control of the actual deterministic law and normalization drift at comparable scales. In particular, a fixed pure-power amplitude requires a finite signed primitive for \(\frac12\partial_{\log N}\log V_N-\kappa\), with a proved exponent \(\kappa\). A proof of full field-law uniqueness must control a determining family of the unmixed expectations \(\mathbb EF_N\). Empirical concentration and stable independence from fixed microscopic observables supply neither missing Cauchy estimate. Every original obligation remains open.
