# Periodic magnetic pressure and the critical response

Date: 2026-10-12 (Asia/Shanghai); work began 2026-10-11 UTC. Unit: Ising 3.3.9, batch 13.
Read-only repository snapshot: `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`.

## 1. Result and scope

Consider the actual nearest-neighbor Ising model on \(\mathbb Z^3\), with dimensionless coupling \(\beta>0\). A magnetic field below is the coefficient of \(\sigma_x\) in the Gibbs exponential. Let
\[
 S=\{x:x_1+2x_2+3x_3=0\pmod7\},\qquad r(x)=7\mathbf1_S(x)-1.
 \tag{PM1}
\]
Write \(P_\beta(h)\) for the usual homogeneous pressure difference, per original lattice site, and \(P_{\beta,S}(u)\) for the pressure difference with field \(u\) on \(S\) and zero field elsewhere. Then
\[
 0\le P_{\beta,S}(7h)-P_\beta(h)\le C_\beta h^2,
 \qquad C_\beta=\frac3{7\beta},\qquad h\in\mathbb R.
 \tag{PM2}
\]
This is a comparison of two actual magnetic perturbations of the original model. It includes a finite periodic-volume inequality uniform in the field, followed by a boundary-independent thermodynamic limit. At \(\beta_c\) the latter is also the pressure of the actual trace of the prescribed infinite free state.

At criticality, no magnetic exponent or pressure-amplitude hypothesis is needed for
\[
 \frac{P_{\beta_c,S}(7h)}{P_{\beta_c}(h)}\longrightarrow1,\qquad
 \frac{m_{\beta_c,S}(7h)}{m_{\beta_c}(h)}\longrightarrow1
 \quad(h\downarrow0).
 \tag{PM3}
\]
Here \(m_{\beta,S}(u)\) is the spin expectation at a site of \(S\) in the actual field \(u\mathbf1_S\). The corresponding expectation at any site outside \(S\) has the same critical asymptotic. The two phase classes even satisfy, for every \(\beta>0,h>0\),
\[
 0\le m_{\beta,S}(7h)-m_{\beta,Q}(7h)\le\frac{2h}{\beta}.
 \tag{PM4}
\]
The uniqueness and identification of the patterned-field state used here are proved below.

A separate zero-field Fourier argument, whenever \(\chi_\beta<\infty\), gives
\[
 0\le7\chi_\beta^S-\chi_\beta\le\frac6{7\beta},
 \quad
 \chi_\beta=\sum_xG_\beta(x),\quad
 \chi_\beta^S=\sum_{s\in S}G_\beta(s).
 \tag{PM5}
\]
In particular \(\chi_\beta^S/\chi_\beta\to1/7\) as \(\beta\uparrow\beta_c\). This concerns complete summable susceptibilities below criticality; it is not an assertion about subtracting two infinite critical sums.

These results transfer the singular pressure and magnetic response to a periodic linear trace. They do not bound that singular response from above at \(h\asymp V_N^{-1/2}\), and provide no positive fourth-defect amplitude. The complete [original problem](../input/problem.md) remains open. No continuum limit, exponent, OS assertion, or conformal identity is inferred.

## 2. Finite field and the exact cell energy

Let \(\Lambda_L=(\mathbb Z/(7L)\mathbb Z)^3\), with each unoriented nearest-neighbor edge counted once. Put
\[
 Z_{\beta,L}(H,s)=\sum_\sigma
 \exp\left\{\beta\sum_{\{x,y\}\in E_L}\sigma_x\sigma_y
       +\sum_x[H+s r(x)]\sigma_x\right\},
 \quad
 p_{\beta,L}(H,s)=|\Lambda_L|^{-1}
 \log\frac{Z_{\beta,L}(H,s)}{Z_{\beta,L}(0,0)}.
 \tag{PM6}
\]
Both \(H\) and \(s\) are arbitrary real numbers. In particular the perturbed field may have mixed signs. Only the reference field \(H\) is spatially constant.

Use the forward difference \(\partial_i a(x)=a(x+e_i)-a(x)\), its adjoint \(\partial_i^*a(x)=a(x-e_i)-a(x)\), and
\[
 -\Delta=\sum_{i=1}^3\partial_i\partial_i^*.
\]
On a function of the phase \(k=x_1+2x_2+3x_3\pmod7\), the six neighbors have precisely the other six phases. Thus the quotient Laplacian is \(7I-\mathbf1\mathbf1^\top\). Since \(r\) has cell average zero and values \(6,-1,\ldots,-1\),
\[
 -\Delta r=7r,\qquad
 \frac1{|\Lambda_L|}\sum_xr(x)^2=6.
 \tag{PM7}
\]
Take \(u=r/7=\mathbf1_S-1/7\) and \(A_i=\partial_i^*u\). Then
\[
 \sum_i\partial_iA_i=r,\qquad |A_i|\le1,\qquad
 \sum_{x,i}A_i(x)^2=\langle u,-\Delta u\rangle
 =\frac67|\Lambda_L|.
 \tag{PM8}
\]
The nonzero flows are exactly the nearest-neighbor edges incident to \(S\). The value \(6/7\) is the minimum squared-flow energy per original site among all periodic flows with divergence \(r\): orthogonal projection onto gradient flows, or Cauchy--Schwarz with \(u\), shows that every other such flow has energy at least \(\langle u,r\rangle\). This optimality is only for this Gaussian-domination flow method, not an optimality claim for the actual Ising pressure gap.

The primary input is Fröhlich--Simon--Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking* (1976), [author-hosted original](https://math.caltech.edu/SimonPapers/65.pdf), Theorem 2.1:
\[
 \log\mathbb E_{\beta,L,H}
   \exp\left\{\sigma\!\left(\sum_i\partial_i a_i\right)\right\}
 \le\frac1{2\beta}\sum_{x,i}a_i(x)^2.
 \tag{PM9}
\]
The common single-site measure is \(e^{H\sigma}(\delta_{-1}+\delta_1)\), which satisfies the stated integrability assumption. Uniform magnetic fields are explicitly allowed in the source's model definition. The theorem is not being extended to an arbitrary nonconstant reference field.

The original \(\S2\) definition, Theorems 2.1--2.3, Lemma 2.4, the complete proof of Theorem 2.1, and Corollary 2.5 with proof were newly read by root. Printed pages 81--84 were also visually inspected. The source proof uses positive-definite Gaussian kernels, a transfer-operator contraction, and trace Hölder bounds to remove bond shifts; it does not require a symmetric single-site measure. No new proof of that classical theorem is claimed.

Since \(\mathbb E_{\beta,L,H}\sigma_x\) is independent of \(x\), \(\mathbb E_{\beta,L,H}\sigma(r)=0\). Jensen and (PM8)--(PM9), with \(a_i=sA_i\), give the stronger two-parameter finite statement
\[
 0\le p_{\beta,L}(H,s)-p_{\beta,L}(H,0)
 \le C_\beta s^2.
 \tag{PM10}
\]
This holds for every \(L,H,s\), without an asymptotic approximation.

## 3. Thermodynamic and original-state identification

For any fixed bounded periodic field, deleting edges between adjacent boxes changes \(\log Z\) by at most \(\beta\) times the number of deleted edges. Tiling by boxes whose side is a multiple of seven gives upper and lower almost-additive bounds. First letting the large box grow and then the tile grow proves existence of the pressure per site. The same edge estimate compares free, fixed, and periodic boundaries. For pressure differences normalized by \(Z(0,0)\), use twice the edge bound.

Consequently
\[
 p_\beta(H,s)=\lim_{L\to\infty}p_{\beta,L}(H,s)
\]
exists for all real \(H,s\), is jointly convex, and obeys (PM10). No Gibbs-state uniqueness is needed for this pressure statement. At \(H=s=h\), \(H+s r=7h\mathbf1_S\), which proves (PM2).

For the prescribed critical free state \(\mu_c=\mu_{\beta_c}^{\mathrm f}\), the DLR boundary comparison for a finite box \(B\) and any fixed interior field \(b\) is
\[
 e^{-2\beta_c|\partial_eB|}
 \frac{Z_B^{\mathrm f}(b)}{Z_B^{\mathrm f}(0)}
 \le
 \mathbb E_{\mu_c}\!\left[e^{\sum_{x\in B}b_x\sigma_x}
                  \mid\sigma_{B^c}\right]
 \le
 e^{2\beta_c|\partial_eB|}
 \frac{Z_B^{\mathrm f}(b)}{Z_B^{\mathrm f}(0)}.
 \tag{PM11}
\]
The common boundary Hamiltonian is bounded in absolute value by \(\beta_c|\partial_eB|\); applying that bound to numerator and denominator proves (PM11). Average and divide the logarithm by \(|B|\). For van Hove boxes,
\[
 \lim_{B\uparrow\mathbb Z^3}\frac1{|B|}
 \log\mathbb E_{\mu_c}
      e^{\,7h\sum_{s\in S\cap B}\sigma_s}
 =P_{\beta_c,S}(7h).
 \tag{PM12}
\]
Thus this is precisely the thermodynamic pressure of the actual marginal \(\nu_c=\mu_c|_S\). It does not replace \(\nu_c\) by a free model with guessed pair couplings. The limit in (PM12) is at each fixed \(h\). A joint finite-boundary/vanishing-field estimate is not claimed.

## 4. Complete subcritical susceptibility

The classical subcritical sharpness input gives \(\chi_\beta<\infty\) for \(0<\beta<\beta_c\). In that unique zero-field state, let
\[
 \widehat G_\beta(k)=\sum_xG_\beta(x)e^{ik\cdot x},\qquad
 \omega(k)=2\sum_{i=1}^3(1-\cos k_i).
\]
Absolute summability makes \(\widehat G_\beta\) continuous. Positivity of the covariance form gives \(\widehat G_\beta\ge0\). FSS Corollary 2.5, applied to this ergodic infinite-volume periodic limit, gives the covariance form bound by \(\beta^{-1}(-\Delta)^{-1}\). Testing wave packets and using continuity away from \(k=0\) therefore yields
\[
 0\le\widehat G_\beta(k)\le\frac1{\beta\omega(k)}
 \quad(k\ne0).
 \tag{PM13}
\]
This is a Fourier bound, not the invalid entrywise real-space covariance comparison warned against immediately after the source corollary.

Set \(k_j=2\pi j(1,2,3)/7\), \(j=0,\ldots,6\). The exact character identity and absolute summability give
\[
 7\chi_\beta^S=\sum_{j=0}^6\widehat G_\beta(k_j).
 \tag{PM14}
\]
For every \(j=1,\ldots,6\), the six residues \(\pm j,\pm2j,\pm3j\) exhaust the nonzero residues modulo seven, so \(\omega(k_j)=7\). Subtracting the \(j=0\) term in (PM14) proves (PM5) using (PM13).

As \(\beta\uparrow\beta_c\), the original \(\chi_\beta\) diverges. For example, monotone free-state correlations approach those of the unique critical state on each finite set, and the critical truncated susceptibility diverges. Hence (PM5) proves
\[
 7\chi_\beta^S/\chi_\beta=1+O_\beta(\chi_\beta^{-1})\longrightarrow1.
 \tag{PM15}
\]
Here the constants are uniform with \(\beta\) bounded away from zero. We did not differentiate the upper pressure inequality twice to obtain (PM5).

## 5. The critical singular part exceeds the quadratic cell cost

The previously proved original-state FKG/DLR tiling bound in [source-audit](source-audit.md), equations (1), (5)--(7), is
\[
 P_{\beta_c}(h)\ge\frac1{|B|}
       \log\mathbb E_{\mu_c}e^{hM_B},
 \qquad M_B=\sum_{x\in B}\sigma_x,\quad h\in\mathbb R.
 \tag{PM16}
\]
Its proof tiles a large box by copies of \(B\), applies FKG to the increasing exponentials, and uses (PM11) to identify the thermodynamic pressure. This old bound is explicitly inherited, not a new result of this batch.

For each fixed \(B\), spin-flip symmetry and the finite Taylor expansion imply
\[
 \liminf_{h\downarrow0}\frac{P_{\beta_c}(h)}{h^2}
 \ge\frac{\mathbb E_{\mu_c}M_B^2}{2|B|}.
\]
The right side tends to infinity along cubes: it equals
\(\frac12\sum_zG_c(z)|B\cap(B-z)|/|B|\), and each fixed overlap fraction tends to one while the sum of \(G_c\) is infinite. Therefore
\[
 \frac{P_{\beta_c}(h)}{h^2}\longrightarrow\infty,\qquad
 \frac{m_{\beta_c}(h)}h\longrightarrow\infty,
 \quad m_{\beta_c}(h)=P_{\beta_c}'(h).
 \tag{PM17}
\]
The second statement follows from convexity, \(hP'(h)\ge P(h)\). The positive-field derivative exists by ordinary Lee--Yang analyticity. The critical continuity input already adopted in [source-audit](source-audit.md) and [real-response](real-response.md) gives \(m_{\beta_c}(0+)=0\). GHS makes \(m_{\beta_c}\) nonnegative, increasing and concave on \([0,\infty)\). Neither a power law nor a rate in (PM17) is asserted.

Combining (PM17) with (PM2) proves the first ratio in (PM3). In particular an existing magnetic pressure exponent, regular variation, logarithmic correction, or leading positive amplitude is exactly retained under the replacement \(h\mapsto7h\mathbf1_S\). Their existence and value are not established by this comparison.

## 6. Patterned-field analyticity and its actual Gibbs state

For a finite free box or torus, \(L_\Lambda(z)=Z_\Lambda(7z\mathbf1_S)/Z_\Lambda(0)\) has no zeros when \(\operatorname{Re}z\ne0\). Indeed ordinary multivariable Lee--Yang applies first to the strictly positive weights \(7\mathbf1_S+\varepsilon\); uniform convergence on compact sets as \(\varepsilon\downarrow0\), Hurwitz, and \(L_\Lambda(0)=1\) give the claim with zero source weights allowed.

On the right half-plane choose the analytic logarithm real for real \(z>0\). For the periodic boxes above,
\[
 \operatorname{Re}\bigl(|\Lambda_L|^{-1}\log L_{\Lambda_L}(z)\bigr)
 \le\operatorname{Re}z,\qquad
 0\le|\Lambda_L|^{-1}\log L_{\Lambda_L}(1)\le1.
 \tag{PM18}
\]
The first estimate uses \(\sum_x7\mathbf1_S(x)=|\Lambda_L|\), bounded spins, and \(|L(z)|\le L(\operatorname{Re}z)\). The function \(z-|\Lambda_L|^{-1}\log L_{\Lambda_L}(z)\) has nonnegative real part and a uniformly bounded real value at \(z=1\). The elementary Carathéodory bound on compact subsets of the half-plane makes these functions a normal family. The real thermodynamic pressure already exists, so the identity theorem identifies every convergent subsequence. Thus \(Q_\beta(h):=P_{\beta,S}(7h)\) is analytic at every \(h>0\).

For clarity, the corresponding field \(7h\mathbf1_S\) has a unique Gibbs state, at every \(\beta>0,h>0\). Here is the needed argument, rather than an assumption about the effective trace interaction.

Let \(\mu^+,\mu^-\) be the maximal and minimal states in that field. Both are invariant under translations by \(S\). Finite-box plus and minus pressure differences converge to \(Q_\beta\), by the boundary estimate. Convex difference quotients therefore identify their limiting derivatives at \(h>0\) with \(Q_\beta'(h)\). To identify the spatial derivative average, remove a fixed-width boundary layer and squeeze each interior plus-box expectation between the infinite plus value and that in a fixed translated plus box; then send the fixed box size to infinity. The same argument applies to minus boundaries. Since \(7|S|/|\Lambda|=1\) asymptotically, it follows that
\[
 \mathbb E_{\mu^+}\sigma_s
 =\mathbb E_{\mu^-}\sigma_s=Q_\beta'(h)
 \quad(s\in S).
 \tag{PM19}
\]

Use a monotone coupling \(\sigma^-\le\sigma^+\). At a fixed \(s\in S\), the DLR conditional mean is
\(\tanh(7h+\beta\sum_{y\sim s}\sigma_y)\).
Each of its six single-neighbor increments is strictly positive. The minimum of these finitely many increments is some \(d_{\beta,h}>0\). Telescoping over the disagreeing neighbors gives
\[
 0=\mathbb E_{\mu^+}\sigma_s-\mathbb E_{\mu^-}\sigma_s
 \ge d_{\beta,h}\sum_{y\sim s}
        \mathbb P(\sigma_y^+\ne\sigma_y^-).
 \tag{PM20}
\]
Every site outside \(S\) has one neighbor in \(S\), so the coupled configurations agree at every site. Thus \(\mu^+=\mu^-\); all Gibbs states coincide. This also identifies every periodic-volume local limit and proves that \(Q_\beta'(h)\) is the actual spin mean on \(S\). No effective pair-Ising representation or high-temperature property of the trace is used.

## 7. A pressure error controls the first magnetic response

We use an elementary convexity lemma. Suppose \(F,G\) are convex and differentiable on \((0,\infty)\),
\(m=F'>0\) is concave with \(m(0+)\ge0\), and
\(0\le G(h)-F(h)\le C h^2\).
For \(0<\varepsilon<1\), convex difference quotients for \(G\) and concavity of \(m\) give
\[
 |G'(h)-F'(h)|
 \le\frac{\varepsilon}{2}m(h)
       +\frac{C h(1+\varepsilon)^2}{\varepsilon}.
 \tag{PM21}
\]
Indeed, on \([h,h+\varepsilon h]\), concavity implies \(m(u)\le (u/h)m(h)\); on \([h-\varepsilon h,h]\), it implies \(m(u)\ge(u/h)m(h)\). Integrating these linear bounds yields \(m(h)(1\pm\varepsilon/2)\). The errors in the two pressure difference quotients are at most \(C(h\pm\varepsilon h)^2/(\varepsilon h)\), because the other endpoint error is nonnegative. These are precisely (PM21).

Taking \(\varepsilon=\sqrt{Ch/m(h)}\), whenever this is at most \(1/2\), gives
\[
 |G'(h)-F'(h)|\le3\sqrt{C h m(h)}.
 \tag{PM22}
\]
Apply this with \(F=P_{\beta_c}\), \(G=Q_{\beta_c}\), \(C=C_{\beta_c}\). Equations (PM17), (PM19) and (PM22) prove the second ratio in (PM3), with the quantitative bound
\[
 \left|\frac{m_{\beta_c,S}(7h)}{m_{\beta_c}(h)}-1\right|
 \le3\sqrt{\frac{3h}{7\beta_c m_{\beta_c}(h)}}
 \quad\hbox{for all sufficiently small }h>0.
 \tag{PM23}
\]
This is an actual response estimate. It was derived using difference quotients, not by differentiating an inequality between two functions.

## 8. The microscopic contrast has an absolute linear budget

For a fixed torus and fixed \(H\), let
\(E(s)=p_{\beta,L}(H,s)-p_{\beta,L}(H,0)\).
It is differentiable and convex, and (PM10) says \(0\le E(s)\le C_\beta s^2\), with \(E(0)=0\). For \(s>0\),
\[
 0\le E'(s)\le\frac{E(2s)-E(s)}s\le4C_\beta s.
 \tag{PM24}
\]
There is a corresponding signed bound for \(s<0\).

At \(H=s=h>0\), write \(m_{S,L}\) for the patterned-field mean on \(S\), and \(m_{Q,L}\) for that at any other phase. The latter is independent of the nonzero phase: multiplication of \((1,2,3)\) modulo seven by any nonzero residue is realized by a signed permutation of the coordinate axes. These lattice symmetries preserve the cubic torus, its nearest-neighbor interaction and \(S\), and act transitively on the six nonzero phases.

Consequently
\[
 E'(h)=|\Lambda_L|^{-1}\sum_xr(x)\mathbb E\sigma_x
      =\frac67(m_{S,L}-m_{Q,L}).
\]
Inserting \(C_\beta=3/(7\beta)\) in (PM24) and passing to the unique patterned-field state proves (PM4). In particular the original-site average
\(\bar m=(m_{\beta,S}+6m_{\beta,Q})/7\) and each of the two site classes satisfy
\[
 \frac{\bar m_{\beta_c}(7h\mathbf1_S)}{m_{\beta_c}(h)}
 \longrightarrow1,\qquad
 \frac{m_{\beta_c,Q}(7h)}{m_{\beta_c}(h)}\longrightarrow1.
 \tag{PM25}
\]
The negligibility of the absolute \(O(h)\) contrast uses \(m_{\beta_c}(h)/h\to\infty\), not a numerical critical exponent.

## 9. What is paid at the original source scale

For a fixed nonzero \(f\ge0\) in \(C_c^\infty\), let \(w_N(x)=f(x/N)\), \(V_N=\mathbb E_{\mu_c}(\sum_xw_N(x)\sigma_x)^2\), and take \(B_N\) containing the support, with \(|B_N|\le C_fN^3\). With \(A=\|f\|_\infty\), \(h_N=A t/\sqrt{V_N}\), the already adopted source geometry \(V_N\asymp_fN^3\chi_{\lceil N\rceil}\) gives
\[
 0\le |B_N|\{P_{\beta_c,S}(7h_N)-P_{\beta_c}(h_N)\}
 \le C_f\frac{t^2}{\chi_{\lceil N\rceil}}.
 \tag{PM26}
\]
The pressure expressions in the old [source-audit](source-audit.md) positive-defect certificate can therefore be interchanged with a vanishing independent additive error, uniformly for \(0\le t\le T_N\) if \(T_N^2=o(\chi_{\lceil N\rceil})\). Their common actual upper amplitude is still missing.

The companion [linear trace response](trace-response.md) studies a different limit: a smooth source at growing observation scale in the fixed original state. Its field/moment/Lee--Yang transfer is not a premise of (PM2)--(PM26). Both branches use FSS, so the shared classical theorem is explicitly visible rather than counted as two independent primary discoveries.

The finite-periodic Gaussian-domination estimate is not an arbitrary free-box estimate. The thermodynamic original-state identification has its own boundary term and order of limits. Neither the \(O(h^2)\) pressure gap nor the \(O(h)\) microscopic magnetization contrast bounds the common singular part, whose actual fixed-normalized-field upper control would be needed to obtain a non-Gaussian amplitude.

## 10. Source and failure record

The main new primary read was FSS \(\S2\), with the exact scope recorded above. Existing critical continuity, GHS, sharpness, ordinary Lee--Yang, and the original source geometry remain explicitly inherited classical inputs; their application and finite/infinite limits are given here. The earlier [source-audit](source-audit.md) was read in full, and [real-response](real-response.md) was consulted at its GHS statement and critical-continuity application. No old mathematical checker was rerun and no mathematical computation was needed.

A bounded fresh source search revisited the unfinished Newman (1979) locator but did not obtain a new original theorem/proof source. It supplied no premise. Duminil-Copin--Panis [arXiv:2404.05700v2](https://arxiv.org/abs/2404.05700) was opened at the abstract/version page only. Camia--El Dakkak--Peccati [2025 article](https://link.springer.com/article/10.1007/s11040-025-09517-z) was read at its abstract, introduction and model/scope paragraph: its discussion combines hypotheses and two-dimensional rigorous results. No three-dimensional pressure or density asymptotic is imported from either read.

No global novelty claim is made for microscopic periodic homogenization. This batch records the exact original-model field comparison, the optimal cell-flow energy for the chosen period-seven geometry, the actual patterned-field state, and the quantitative first-response consequence needed by this unit.
