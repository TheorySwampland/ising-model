# Conditional upper bound on boundary magnetization

Written 2026-09-29. A critical bulk covariance upper bound does imply an upper bound on boundary magnetization for part of the admissible exponent range. The mechanism passes through the subcritical bubble diagram, the Aizenman–Fernández magnetization inequality, the Duminil-Copin–Panis sharp length, and a boundary induction. It does not establish the matching bound needed in [the Lee–Yang route](lee-yang-route.md). No novelty claim is made.

## Statement and scope

Consider the specified nearest-neighbor Ising model on \(\mathbb Z^3\), and write

\[
G_\beta(x)=\langle\sigma_0\sigma_x\rangle^\mathrm f_{\beta,0},
\qquad
b(R)=\langle\sigma_0\rangle^+_{\Lambda_R,\beta_c,0},
\qquad \Lambda_R=[-R,R]^3\cap\mathbb Z^3.
\]

The bulk correlation belongs to the infinite-volume free state. The quantity \(b(R)\) belongs to a finite box with plus boundary conditions. Assume

\[
G_{\beta_c}(x)\leq C_0(1+|x|)^{-2\Delta},
\qquad \frac12<\Delta\leq\frac34.
\tag{H}
\]

The exact uniform Riesz asymptotic in [the two-point note](two-point-regularity.md), if obtained from the target covariance convergence, implies (H). The proof here needs only the upper bound, not its amplitude, lower bound, or rotational asymptotic.

For

\[
\frac9{14}<\Delta<\frac34,
\qquad q=q(\Delta):=\frac{14\Delta-9}{18\Delta-9},
\]

the following conditional bounds hold for sufficiently small \(h>0\) and all \(R\geq2\):

\[
m_c(h)\leq Ch^q,
\qquad
b(R)\leq C R^{-s},\qquad s=\frac{14\Delta-9}{5-4\Delta}.
\tag{1}
\]

Here \(m_c(h)=\langle\sigma_0\rangle_{\beta_c,h}\), with dimensionless homogeneous field entering the Gibbs weight as \(\exp(h\sum_x\sigma_x)\). At the endpoint \(\Delta=3/4\),

\[
m_c(h)\leq Ch^{1/3}\log(e/h),
\qquad
b(R)\leq C R^{-3/4}(\log R)^2.
\tag{2}
\]

For \(1/2<\Delta\leq9/14\), this chain proves the susceptibility and bubble bounds below but gives no positive boundary-decay exponent. None of (1)–(2) is asserted unconditionally for the actual three-dimensional critical model, since (H) with a specified exponent in this range has not been proved.

## Bubble estimate from critical covariance

For \(\beta<\beta_c\), put

\[
\chi=\chi(\beta)=\sum_xG_\beta(x),\qquad
B=B(\beta)=\sum_xG_\beta(x)^2,\qquad t=\beta_c-\beta.
\]

Sharpness of the Ising transition gives \(\chi(\beta)<\infty\) for every \(\beta<\beta_c\), while \(\chi(\beta)\to\infty\) as \(\beta\uparrow\beta_c\). GKS monotonicity gives \(0\leq G_\beta(x)\leq G_{\beta_c}(x)\), so all constants inherited from (H) are uniform in subcritical \(\beta\). No estimate of a correlation length is assumed.

Suppose first that \(\Delta<3/4\). Splitting the bubble at an integer radius \(L\geq1\) gives

\[
\begin{aligned}
B
&\leq C\sum_{|x|\leq L}(1+|x|)^{-4\Delta}
+C L^{-2\Delta}\sum_{|x|>L}G_\beta(x)\\
&\leq C\left(L^{3-4\Delta}+L^{-2\Delta}\chi\right).
\end{aligned}
\tag{3}
\]

In the second part, only one factor of \(G_\beta(x)^2\) is bounded by (H). Taking \(L\) comparable to \(\chi^{1/(3-2\Delta)}\) yields

\[
B\leq C\chi^a,
\qquad a:=\frac{3-4\Delta}{3-2\Delta}\in(0,1).
\tag{4}
\]

At \(\Delta=3/4\), the first sum in (3) is logarithmic instead. Taking \(L\asymp\chi^{2/3}\) gives

\[
B\leq C\log(e\chi).
\tag{5}
\]

This real-space interpolation replaces an off-critical Fourier hypothesis. Pointwise domination of correlations is used only in real space; no unjustified domination of their Fourier transforms is invoked.

## Susceptibility integration

The exact zero-field susceptibility inequality [Aizenman–Fernández, equation (5.31), printed page 434](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) is

\[
\frac{d\chi}{d\beta}
\geq\frac{|J|\chi^2}{1+2\beta|J|B}.
\tag{6}
\]

For nearest-neighbor couplings normalized to one, \(|J|=6\). Appendix A of that source uses the infinite-volume subcritical form of the inequality. Dimension does not restrict (6); in the original high-dimensional application, dimension enters the bound on \(B\). Restricting \(\beta\) to a fixed left neighborhood of \(\beta_c\), (4) gives

\[
\chi'\geq c\chi^{2-a}.
\]

Since \(a-1<0\),

\[
\frac{d}{d\beta}\chi^{a-1}\leq-c(1-a).
\]

Integrating from \(\beta\) to \(\beta_c\), where \(\chi^{a-1}\to0\), gives \(\chi^{a-1}\geq c(1-a)t\). The direction therefore produces an upper bound:

\[
\chi(\beta)\leq C t^{-(3-2\Delta)/(2\Delta)},
\qquad
B(\beta)\leq C t^{-\zeta},
\qquad \zeta:=\frac{3-4\Delta}{2\Delta}.
\tag{7}
\]

At \(\Delta=3/4\), (5)–(6) instead give \(\chi'\geq c\chi^2/\log\chi\) once \(\chi\) is large. The function \(H(u)=(\log u+1)/u\) has derivative \(-\log u/u^2\), so integration gives

\[
\frac{\log\chi+1}{\chi}\geq ct.
\]

Inverting the decreasing function \(H\), or comparing it at \(u=Ct^{-1}\log(e/t)\), proves

\[
\chi(\beta)\leq Ct^{-1}\log(e/t),
\qquad B(\beta)\leq C\log(e/t).
\tag{8}
\]

All statements concern sufficiently small positive \(t\); changing constants covers any fixed compact interval of subcritical parameters if needed.

## Sharp length from local susceptibility

Write \(p=2\Delta\in(1,3/2]\). Use the sharp length of [Duminil-Copin–Panis, Definition 1.1](https://arxiv.org/html/2404.05700v2):

\[
L(\beta)=\inf\left\{k\geq1:\ \exists S\ni0,\quad
\operatorname{diam}_\infty S\leq2k,\quad\varphi_\beta(S)<\frac12\right\},
\quad
\varphi_\beta(S)=\beta\sum_{\substack{u\in S,v\notin S\\u\sim v}}
\langle\sigma_0\sigma_u\rangle^\mathrm f_{S,\beta,0}.
\tag{8a}
\]

This length is finite for subcritical \(\beta\). For \(\beta\in[\beta_c/2,\beta_c)\) and sufficiently large integers \(n\leq L(\beta)\), equation (1.19) in that source's proof of Theorem 1.3 gives

\[
c\leq C G_\beta(\lfloor n/4\rfloor e_1)
\left[\chi_n(\beta)+n\mathcal H_n(\beta)\right],
\qquad
\mathcal H_n(\beta)=\sum_{k=0}^n(k+2)G_\beta(ke_1).
\tag{8b}
\]

Here \(\chi_n(\beta)=\sum_{x\in\Lambda_n}G_\beta(x)\). Using (8b) before its axial reindexing avoids any range issue from the reindexing. Put \(X=\chi_n(\beta)\). MMS and the \(\ell^1\) ball of radius \(\lfloor n/4\rfloor\) give \(G_\beta(\lfloor n/4\rfloor e_1)\leq CX/n^3\). Counting \(\ell^1\) shells also gives

\[
\sum_{k=0}^n(k+1)^2G_\beta(ke_1)\leq CX.
\]

Split \(\mathcal H_n\) at \(K\geq1\). Bound its first part by \(CK^{2-p}\) using (H), and its second by \(CX/K\) using the shell comparison. Taking \(K\asymp X^{1/(3-p)}\) proves

\[
\mathcal H_n\leq CX^{b_0},\qquad b_0=\frac{2-p}{3-p}.
\]

This includes \(K>n\), when the second sum is empty. Equation (8b) now implies \(n^3\leq C[X^2+nX^{1+b_0}]\). Meanwhile (H) gives \(X\leq Cn^{3-p}\), so \(X^{1-b_0}\leq Cn\) and the square term is absorbed into the second term. Hence

\[
\chi_n(\beta)\geq cn^\theta,\qquad
\theta=\frac{2}{1+b_0}=\frac{2(3-p)}{5-2p},
\quad n\leq L(\beta).
\tag{8c}
\]

Taking an integer \(n\) comparable to a fixed fraction of \(L(\beta)\), and absorbing bounded lengths into constants, proves

\[
L(\beta)\leq C\chi(\beta)^{1/\theta}.
\tag{8d}
\]

For \(p<3/2\), (7) therefore gives

\[
L(\beta_c-t)\leq Ct^{-\nu_*},\qquad
\nu_*:=\frac{5-2p}{2p}.
\tag{8e}
\]

Here \(\nu_*\) labels an upper-bound exponent, not an asserted critical exponent. At \(p=3/2\), (8) and (8d) instead give

\[
L(\beta_c-t)\leq Ct^{-2/3}\bigl(\log(e/t)\bigr)^{2/3}.
\tag{8f}
\]

The original threshold \(1/2\) suffices below; no comparison of differently defined sharp lengths is required.

## Homogeneous-field response

[Aizenman–Fernández, equations (1.8)–(1.10)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) gives the following implication: an off-critical zero-field bubble upper bound \(B(\beta_c-t)\leq Ct^{-\zeta}\), with \(\zeta<1/3\), implies

\[
m_c(h)\leq C h^{(1-3\zeta)/(3-3\zeta)}.
\tag{9}
\]

Its logarithmic case \(B(\beta_c-t)\leq C\log(e/t)\) gives \(m_c(h)\leq Ch^{1/3}\log(e/h)\). The source assumes a sharp transition and the mean-field lower bound on spontaneous magnetization; both hold for the specified nearest-neighbor model. Its interaction assumptions allow this model in dimension three. No high-dimensional conclusion is imported without its bubble hypothesis.

For the value of \(\zeta\) derived in (7),

\[
\zeta<\frac13\quad\Longleftrightarrow\quad\Delta>\frac9{14},
\qquad
\frac{1-3\zeta}{3-3\zeta}=\frac{14\Delta-9}{18\Delta-9}=q.
\tag{10}
\]

This proves the first part of (1). Equation (8) proves the first part of (2). The threshold \(9/14\) is a limitation of this argument; it is not a newly established restriction on the scaling exponent.

## Boundary induction

The finite-volume inequality in [van Engelenburg–Garban–Panis–Severo, Lemma 2.10](https://arxiv.org/html/2510.23423v2#S2.SS1) applies in every dimension at least two. In the notation needed here, if couplings equal \(\beta\) on the edges inside \(\Lambda_{n/2}\), and \(S\ni0\) lies inside \(\Lambda_{n/2-1}\), then

\[
\langle\sigma_0\rangle^+_{\Lambda_n,J,h}
\leq \langle\sigma_0\rangle^{\mathrm f}_{\Lambda_n,J,h}
+\varphi_\beta(S)
\max_{x\in\partial^{\mathrm{ext}}S}
\langle\sigma_x\rangle^+_{\Lambda_n,J,h}.
\tag{11}
\]

The argument below adapts that paper's Section 3.2.2. Its high-dimensional estimates of length and field response are replaced by the conditional bounds proved above; Lemma 2.10 itself has no high-dimensional hypothesis.

First suppose \(9/7<p<3/2\). Put \(\nu=\nu_*\) and define

\[
\alpha=\frac{1}{\nu(1-q)},\qquad
s=\alpha q=\frac{q}{\nu(1-q)}
=\frac{7p-9}{5-2p}\in(0,3/4).
\]

For dyadic integers \(n\), set

\[
t_n=Tn^{-1/\nu},\qquad
\beta_n=\beta_c-t_n,\qquad
h_n=Hn^{-\alpha},\qquad
F_n=\langle\sigma_0\rangle^+_{\Lambda_n,\beta_c,h_n}.
\tag{12}
\]

Choose \(T\) large enough that (8e) gives \(L(\beta_n)\leq n/16\). Fix a sufficiently large starting dyadic scale \(n_0\), depending on \(T\), so that \(\beta_n\in[\beta_c/2,\beta_c)\) and the length estimate holds whenever \(n\geq n_0\). By the definition of \(L\), there is a set \(S_n\ni0\), contained in \(\Lambda_{n/2-1}\), with \(\varphi_{\beta_n}(S_n)<1/2\). For example, choose a witness with diameter at most \(4L(\beta_n)\); since it contains zero, it lies inside \(\Lambda_{n/4}\).

Enlarge the response constant so that \(m_c(h)\leq C_m h^q\) for every \(h>0\), using \(m_c(h)\leq1\) for large fields. Choose a fixed \(D\) satisfying

\[
2^s(D/2+C_m)\leq D.
\]

This is possible because \(2^{s-1}<1\). Choose \(H\geq1\) last, sufficiently large that

\[
D H^q n_0^{-s}\geq1,
\qquad
\frac{H}{T}(2^\alpha-1)\geq6D H^q2^s.
\]

We prove \(F_n\leq DH^q n^{-s}\) by induction. The first inequality supplies the base case. For the step, give edges inside \(\Lambda_{n/2}\) coupling \(\beta_n\), all other edges coupling \(\beta_c\), and call the resulting coupling family \(J\). Interpolate the inner couplings from \(\beta_n\) to \(\beta_c\), while lowering the homogeneous field linearly from \(h_{n/2}\) to \(h_n\). Every inner vertex has magnetization at most \(F_{n/2}\) along this interpolation: its translated box of radius \(n/2\) fits in \(\Lambda_n\), and replacing the exterior spins by plus spins, increasing its couplings to \(\beta_c\), and increasing the field to \(h_{n/2}\) only increases magnetization.

GHS gives

\[
\langle\sigma_0;\sigma_u\sigma_v\rangle
\leq\langle\sigma_0;\sigma_u\rangle\langle\sigma_v\rangle
+\langle\sigma_0;\sigma_v\rangle\langle\sigma_u\rangle.
\]

Since the degree is six, the derivative along the interpolation is at most

\[
\left(6F_{n/2}-\frac{h_{n/2}-h_n}{t_n}\right)
\sum_{x\in\Lambda_{n/2}}\langle\sigma_0;\sigma_x\rangle
\leq0.
\]

The field derivative on the remaining vertices is nonpositive and has been dropped. The final inequality follows from the induction hypothesis, the choice of \(H\), and \(\alpha-1/\nu=s\). Consequently, (11), monotonicity of the free magnetization, and the translated-box comparison give

\[
F_n\leq\langle\sigma_0\rangle^+_{\Lambda_n,J,h_{n/2}}
\leq\frac12F_{n/2}+m_c(h_{n/2})
\leq 2^s(D/2+C_m)H^q n^{-s}
\leq DH^q n^{-s}.
\tag{13}
\]

Dropping the positive field and using monotonicity in the box radius extend the estimate from dyadic scales to all \(R\), proving the boundary part of (1).

At \(p=3/2\), use instead

\[
t_n=T(\log n)n^{-3/2},\qquad
h_n=H(\log n)^3n^{-9/4},\qquad
g(n)=n^{-3/4}(\log n)^2.
\]

Equation (8f) gives \(L(\beta_n)\leq C T^{-2/3}n\) for sufficiently large \(n\), uniformly in \(H\). Choose \(T\) and then a fixed dyadic \(n_0\geq32\) so that the same witness sets exist and \(\beta_n\geq\beta_c/2\). For \(n\geq n_0\),

\[
\frac{h_{n/2}-h_n}{t_n}\geq c\frac HT g(n),
\qquad
g(n/2)\leq2^{3/4}g(n).
\]

Extend the response bound to \(m_c(h)\leq C h^{1/3}\log(e+1/h)\) for all \(h>0\). Then, for every \(H\geq1\),

\[
m_c(h_{n/2})\leq C H^{1/3}g(n).
\]

Indeed \(\log(e+1/h_{n/2})\leq C\log n\), uniformly for \(H\geq1\). Choose \(D\) so that \(2^{-1/4}D+C\leq D\), and then choose \(H\) large enough that \(D H^{1/3}g(n_0)\geq1\) and \(H^{2/3}\geq C D T\). The same interpolation and (13) prove \(F_n\leq D H^{1/3}g(n)\). This proves the endpoint boundary bound (2). Choosing \(H\) after the fixed base scale avoids any dependence of the induction's starting scale on the field prefactor.

A weaker comparison is available without the sharp length. GHS followed by [Ott, Lemma 3.2](https://arxiv.org/html/1810.06869v2#S3) bounds the effect of plus boundary fields by \(CR^2\cosh(h)^{-R}\), so \(b(R)\leq m_c(h)+CR^2\cosh(h)^{-R}\). The choice \(h\asymp\sqrt{\log R/R}\) gives only \(R^{-q/2}(\log R)^{q/2}\), or \(R^{-1/6}(\log R)^{7/6}\) at the endpoint. Ott's finite-graph prefactor is the two-point function at the same positive field; it need not be compared with the zero-field covariance for this argument.

## Quantitative zero consequence under two-sided covariance scaling

Suppose now that the exact Riesz asymptotic is assumed, so a fixed compact smooth nonnegative test \(f\not\equiv0\) has

\[
S_N=\sum_x f(x/N)\sigma_x,\qquad
V_N=\mathbb E S_N^2\asymp N^{6-2\Delta}.
\]

Let \(R_N\) be the nearest positive imaginary zero distance of the mgf of \(X_N=S_N/\sqrt{V_N}\). The letters \(R_N\) in this section denote a zero distance, not a lattice radius. The [Lee–Yang note](lee-yang-route.md) proves

\[
\sqrt2\leq R_N\leq\frac{2W_N}{\sqrt{V_N}},
\qquad
-\kappa_4(X_N)\geq\frac{12}{R_N^4},
\quad W_N=\sum_xf(x/N).
\tag{14}
\]

For \(9/14<\Delta<3/4\), its response criterion and (1) imply

\[
R_N\leq CN^{e(\Delta)},\qquad
-\kappa_4(X_N)\geq cN^{-4e(\Delta)},
\tag{15}
\]

where

\[
e(\Delta)=\frac{\Delta-q(3-\Delta)}{1-q}
=8\Delta-15+\frac{27}{4\Delta}>0.
\]

The small-field response estimate is applicable at the first zero: writing \(A_N=\max_xf(x/N)\), (14) gives \(R_NA_N/\sqrt{V_N}\leq2W_NA_N/V_N=O(N^{2\Delta-3})\to0\).

At \(\Delta=3/4\), use the same \(A_N\). Then \(A_N\) is bounded above and bounded away from zero for all large \(N\). If \(h_N=R_N A_N/\sqrt{V_N}\), (14) gives

\[
cN^{-9/4}\leq h_N\leq CN^{-3/2}.
\]

In particular \(h_N\) is small and \(\log(e/h_N)\leq C\log N\). The real-field derivative comparison in the Lee–Yang note, evaluated at its zero distance, yields

\[
\frac{R_N}{2}\leq
C\frac{W_N A_N^{1/3}}{V_N^{2/3}}R_N^{1/3}\log(e/h_N)
\leq C R_N^{1/3}\log N.
\]

Hence

\[
R_N\leq C(\log N)^{3/2},\qquad
-\kappa_4(X_N)\geq c(\log N)^{-6}.
\tag{16}
\]

These bounds permit the fourth cumulant to vanish. They quantify the remaining gap but do not prove a non-Gaussian limit, including at the endpoint.

## Remaining boundary gap

For \(9/14<\Delta<3/4\),

\[
\frac{\Delta}{3-\Delta}-q
=\frac{32(\Delta-3/4)(\Delta-9/8)}{(3-\Delta)(18\Delta-9)}>0.
\]

Thus the response upper exponent obtained here is strictly smaller than the matching exponent required by the Lee–Yang non-Gaussian mechanism. At \(\Delta=3/4\), the powers match but the response upper bound has an extra logarithm. Likewise, the boundary exponent satisfies \(s<\Delta\) throughout the open interval, since \(s-\Delta=(2p-3)(p+6)/[2(5-2p)]<0\). At the endpoint its power matches \(\Delta=3/4\), but the factor \((\log R)^2\) remains.

The exact bulk asymptotic also gives the known opposite-direction bound \(b(R)\geq cR^{-\Delta}\), from \(G_{\beta_c}(2Re_1)\leq b(R)^2\); see [Tasaki, Appendix A](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/tasaki.pdf). That lower bound does not close the upper-bound gap. The result here shows that a useful upper boundary power is conditionally accessible on part of the exponent interval, while neither the matching upper bound nor a positive exponent on the full interval follows from this chain.

## Review

The real-space interpolation, susceptibility integration direction, Aizenman–Fernández assumptions and endpoint logarithm, local sharp-length estimate, and both boundary inductions were independently checked. The checks included witness geometry, the original threshold \(1/2\), the GHS interpolation direction, and the endpoint's choice of the field prefactor after the starting scale. Equation (5.31) was visually checked in the original Aizenman–Fernández scan. The zero consequence was independently checked against the earlier Lee–Yang product and response comparison. These are conditional deductions from the stated covariance hypothesis and cited inequalities, not an unconditional determination of a critical exponent.
