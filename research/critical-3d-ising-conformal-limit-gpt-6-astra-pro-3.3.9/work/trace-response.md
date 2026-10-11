# The actual linear trace field at the original magnetic scale

Unit: **Ising 3.3.9**. Batch 13. Author: **trace_response**.

## Status and contribution

The actual period-seven trace introduced in [periodic-decimation](periodic-decimation.md) admits a simpler critical field than its nonlinear conditional observable: the retained spins themselves, multiplied by their reciprocal density seven. The theorem below controls the difference from the original spin source by a subGaussian parameter of order source volume, uniformly over all real source scales and all real Schwartz probes. It supplies a quantitative interface to the **actual linear** retained-source Lee–Yang function. It does not produce a positive fourth amplitude.

The mechanism is a bounded periodic discrete primitive, the original cubic Gaussian-domination theorem, and a slowly varying source remainder. No reflection positivity or pair-only interaction representation of the induced trace potential is asserted. The original homogeneous infinite critical free law is essential to this proof; the estimates are not claimed uniformly over arbitrary deleted finite outer graphs.

The current repository guide, ENTRY.md, input/problem.md and input/README.md were read completely. The mathematical intake is commit 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa. All earlier own-unit files remain frozen. The original target, including its real-Schwartz non-Gaussian witness, all-real-mesh law and moment convergence, OS/clustering and full Möbius conditions, remains open.

## 1. Actual law, trace and inherited scale

Write \(\mu_c=\mu_{\beta_c}^{\mathrm f}\) for the prescribed infinite zero-field free state, and
\[
 S=\{x\in\mathbb Z^3:x_1+2x_2+3x_3=0\pmod 7\},
 \qquad \nu=\mu_c|_S.
 \tag{TR1}
\]
This is the actual marginal, not the free Gibbs measure of a truncated effective potential. Its closed-star partition, conditional background and exact specification are PD1–PD2 and PD29–PD35. Only the definition of the actual marginal and the closed-star geometry are needed for the new linear-field theorem.

For real \(f\in\mathcal S(\mathbb R^3)\) and every real \(N\ge1\), define on the same original configuration
\[
 M_N(f)=\sum_x f(x/N)\sigma_x,
 \quad A_N(f)=7\sum_{s\in S}f(s/N)\sigma_s,
 \quad E_N(f)=M_N(f)-A_N(f).
 \tag{TR2}
\]
All three sums are absolutely convergent at fixed \(N\), even for an unbounded spatial support. Put
\[
 \mathfrak q(f)=\sup_{u\in\mathbb R^3}
 (1+\|u\|_\infty)^6\bigl(|f(u)|+|\nabla f(u)|\bigr).
 \tag{TR3}
\]
The inherited source inputs are \(\chi_n=\sum_{\|x\|_\infty\le n}G_c(x)\to\infty\), \(\chi_n\le Cn^2\), and, for each fixed nonzero nonnegative Schwartz \(f\),
\[
 V_N(f):=E_{\mu_c}M_N(f)^2\asymp_f N^3\chi_{\lceil N\rceil}.
 \tag{TR4}
\]
The full-Schwartz and all-real-\(N\) statement is MW24–MW27 of [magnetic-window](magnetic-window.md), not just its earlier compact-source special case. Its proof also gives the upper estimate for any source dominated by \(C(1+\|x\|_\infty/N)^{-6}\). These interfaces supply no pure-power exponent or positive amplitude.

We use the previously adopted qualitative critical continuity
\(\langle\sigma_0\rangle_{\beta_c}^{+}=0\), recorded with its original ADCS source in [real-response](real-response.md), equation (19). Its use below is state identification, with no rate of plus-boundary decay assumed.

## 2. Gaussian domination in the named critical free state

Let \(\partial_i h(x)=h(x+e_i)-h(x)\). The primary input is Fröhlich–Simon–Spencer (1976), Theorem 2.1, with exactly its convention that each unordered nearest-neighbor pair is counted once:
\[
 \log E_{\mu_{L,\beta}^{\rm per}}
 \exp\left[\sum_x\sigma_x\sum_{i=1}^3\partial_i h_i(x)\right]
 \le \frac1{2\beta}\sum_{x,i}h_i(x)^2.
 \tag{TR5}
\]
Here the \(h_i\) are real functions on a finite cubic torus and the derivatives are periodic. A scalar multiplier may be absorbed into all the \(h_i\). The source in TR5 has **exactly zero sum on the torus**. The original theorem is an exponential estimate, not an inference from a two-point infrared bound.

The source's printed pages 81–84, including Theorems 2.1–2.3, Lemma 2.4, the complete proof of Theorem 2.1, and Corollary 2.5 with its proof, were read directly and inspected as page images. In the proof of Theorem 2.1, the positive-definite Gaussian kernel first gives the shifted transfer-operator contraction. The trace Hölder inequality bounds each directional product by the products with the directional bond shifts removed; repeating in all directions yields the partition-function maximum and then TR5. The single-site measure is common to all sites. The paper permits a uniform magnetic field in that measure; no inhomogeneous-background-field version is used here.

For clarity, the passage to the specified \(\mu_c\) is as follows. Monotone couplings of the infinite plus and minus Gibbs measures satisfy \(\sigma^+\ge\sigma^-\). At criticality their expected difference at every site is twice the plus magnetization and is zero. Thus the spins agree at each site almost surely; countability makes the two entire configurations agree. Every Gibbs measure is between these extremal measures, so the critical Gibbs measure is unique and equals the prescribed free state. Every subsequential local limit of the finite periodic measures is a Gibbs measure, since the interaction range is finite and the wrap-around boundary recedes. Compactness and uniqueness imply convergence of the whole family of growing tori to \(\mu_c\).

Fix finitely supported real \(h_i\), embed them in a torus larger than their support and its one-step neighbors, and apply TR5 at \(\beta_c\). The source and the right side have stabilized, and their exponential is a bounded cylinder function. Passing to the above limit gives TR5 in \(\mu_c\). For \(h_i\in\ell^1\cap\ell^2\), truncate each \(h_i\), rather than truncating its divergence. Then the divergences converge in \(\ell^1\), with error at most \(2\sum_i\|h_i-h_i^{(R)}\|_1\); their spin sums and exponentials at each fixed real parameter converge uniformly in the spin configuration. The squared norms converge too. Consequently
\[
 \boxed{\quad
 \log E_{\mu_c}e^{t\sigma(\sum_i\partial_i h_i)}
 \le \frac{t^2}{2\beta_c}\sum_i\|h_i\|_2^2,
 \qquad t\in\mathbb R,\quad h_i\in\ell^1\cap\ell^2.
 \quad}
 \tag{TR6}
\]
There is no unbounded torus zero mode in this passage. Nor is TR6 being applied to a source with a nonzero total sum. The small remainder introduced next is treated separately.

## 3. A bounded periodic primitive and the volume-order error

Put \(r(x)=x_1+2x_2+3x_3\pmod 7\), and let \(a\) be the real periodic function with values
\[
 \begin{array}{c|rrrrrrr}
 r&0&1&2&3&4&5&6\\ \hline
 a(r)&3&-3&-2&-1&0&1&2
 \end{array}
\]
Its mean is zero and \(\|a\|_\infty=3\). Directly including the wrap from residue six to zero,
\[
 a(r+1)-a(r)=1-7\mathbf1_{\{r=0\}}.
 \tag{TR7}
\]
Write \(w_N(x)=f(x/N)\), \(h_N(x)=a(r(x))w_N(x)\), and
\[
 v_N(x)=a(r(x)+1)\{w_N(x+e_1)-w_N(x)\}.
\]
The exact discrete product rule yields
\[
 (1-7\mathbf1_S(x))w_N(x)=\partial_1h_N(x)-v_N(x),
 \qquad E_N(f)=\sigma(\partial_1h_N)-\sigma(v_N).
 \tag{TR8}
\]
Thus TR6 applies to the first term with parameter at most
\(9\beta_c^{-1}\sum_xw_N(x)^2\). There is no approximation in the mask identity.

The full Schwartz tail satisfies, uniformly in real \(N\ge1\),
\[
 \sum_xw_N(x)^2\le C\mathfrak q(f)^2N^3,
 \quad |v_N(x)|\le\frac{C\mathfrak q(f)}{N}
          (1+\|x\|_\infty/N)^{-6},
 \quad V_c(|v_N|)\le C\mathfrak q(f)^2N^3.
 \tag{TR9}
\]
Here the first bound is an annular lattice sum. The middle bound is the mean-value theorem on a single lattice step. To see the last bound without any implicit pointwise infrared estimate, a cube source of radius \(R\ge1\) has variance at most \(C R^5\), by \(\chi_n\le Cn^2\). Dominate the middle source by a sum of cube sources of radii \(2^{j+1}N\), with coefficients \(C\mathfrak q(f)N^{-1}2^{-6j}\). The \(L^2(\mu_c)\) triangle inequality gives a convergent series proportional to
\(\mathfrak q(f)N^{3/2}\sum_j2^{-6j}2^{5j/2}\). This is the same source-tail mechanism as PD38–PD39, applied to the explicit remainder in TR8.

For any real \(u\in\ell^1\), zero-field GKS and spin reversal give
\[
 E_{\mu_c}e^{t\sigma(u)}
 \le E_{\mu_c}e^{|t|\sigma(|u|)}
 \le\exp\{t^2V_c(|u|)/2\}.
 \tag{TR10}
\]
For finite sources the first inequality follows term by term from nonnegative even spin moments. The second is the already adopted nonnegative-source GHS estimate, integrated on the actual positive source ray. Finite free exhaustion and then the fixed-source \(\ell^1\) tail give the displayed infinite-source statement. It is not GHS at a general mixed-sign field.

If centered \(X,Y\) have subGaussian parameters \(s_X^2,s_Y^2\), optimized Hölder gives the parameter \((s_X+s_Y)^2\) for \(X+Y\), without independence. Apply this to TR8, TR6 and TR9–TR10. We obtain the new main estimate:
\[
 \boxed{\quad
 \log E_{\mu_c}\exp[t\{M_N(f)-A_N(f)\}]
 \le \frac{C}{2}\mathfrak q(f)^2 N^3t^2,
 \quad t\in\mathbb R,\quad N\ge1,\quad f\in\mathcal S(\mathbb R^3;\mathbb R).
 \quad}
 \tag{TR11}
\]
The constant depends only on the original model and the fixed periodic mask. In particular, for every fixed \(1\le p<\infty\),
\[
 \|M_N(f)-A_N(f)\|_p\le C_p\mathfrak q(f)N^{3/2}.
 \tag{TR12}
\]
SubGaussian tails give these moment bounds directly by integrating
\(P(|X|>u)\le2e^{-u^2/(2s^2)}\). Every source tail was removed at fixed \(N\), before taking a scale limit. No integer-scale subsequence, growing source cutoff or radius-dependent retained observable is used.

The same argument works for any fixed real periodic mask \(m\) of spatial mean one. On a finite periodic cell, solve \(-\Delta b=1-m\); the constant mode vanishes, so the solution exists. Set \(a_i=\partial_i^*b\), giving \(\sum_i\partial_i a_i=1-m\). These \(a_i\) are bounded periodic functions. Expanding \(\sum_i\partial_i(a_iw_N)\) leaves the same first-derivative source remainder. Thus TR11 holds with \(A_N=\sum_xm(x)w_N(x)\sigma_x\) and a mask-dependent constant. For a finite-index retained sublattice of density \(\theta\), choose \(m=\theta^{-1}\mathbf1_S\). A fixed periodic cell is essential; no estimate uniform in a changing cell size is inferred.

## 4. The retained susceptibility is genuinely critical

There is also an elementary comparison independent of Gaussian domination. Let \(t_c=\tanh\beta_c>0\), let \(c(x)\in S\) be the unique center of the closed star containing \(x\), and define
\(\chi_n^S=\sum_{s\in S\cap\Lambda_n}G_c(s)\). A nearest-neighbor correlation is at least \(t_c\), by deleting all other edges and using GKS. Multiplying the two spin products \(\sigma_0\sigma_x\) and \(\sigma_x\sigma_{c(x)}\) in GKS gives
\[
 G_c(c(x))\ge G_c(x)G_c(x-c(x))\ge t_cG_c(x).
\]
When \(x=c(x)\), the same last inequality remains valid with the correlation one. There are at most seven sites with the same center, and \(c(x)\in\Lambda_{n+1}\) for \(x\in\Lambda_n\). Hence
\[
 \boxed{\qquad
 \chi_n^S\le\chi_n\le\frac7{t_c}\chi_{n+1}^S.
 \qquad}
 \tag{TR13}
\]
In particular \(\chi_n^S\to\infty\). This does not use the high-temperature mixing of the conditional complement as a premise about the trace. The actual trace carries divergent retained-spin susceptibility.

For a nonnegative \(\ell^1\) source \(w\), set \(\bar w_s=\sum_{x:c(x)=s}w_x\). Applying GKS repeatedly along the two endpoint links gives
\[
 t_c^2G_c(x-y)\le G_c(c(x)-c(y))
                         \le t_c^{-2}G_c(x-y).
\]
For example the left inequality follows from multiplying successively by the two edge spin products, each with expectation at least \(t_c\); reversing their roles proves the right inequality. Repeated endpoints are harmless spin-product identities. Consequently
\[
 t_c^2V_c(w)\le
 \operatorname{Var}_{\nu}\sum_s\bar w_s\tau_s
 \le t_c^{-2}V_c(w).
 \tag{TR14}
\]
This is a coarse comparison for the exactly relocated weight, separate from the asymptotically sharp smooth-source result that follows.

## 5. Original-scale variance and the actual linear Lee–Yang function

Fix now a single nonzero nonnegative Schwartz \(f\), and take sufficiently large \(N\) so that its original variance is positive. Abbreviate \(M=M_N(f)\), \(A=A_N(f)\), \(V=V_N(f)\), \(V^S=E A^2\), and define
\[
 \eta_N=\left(\frac{C\mathfrak q(f)^2N^3}{V}\right)^{1/2}
 \le C_f\chi_{\lceil N\rceil}^{-1/2}\longrightarrow0,
 \qquad r_N=\sqrt{V^S/V}.
 \tag{TR15}
\]
TR11 and the \(L^2\) reverse triangle inequality imply
\[
 |r_N-1|\le\eta_N,
 \qquad V^S/V\longrightarrow1.
 \tag{TR16}
\]
For all sufficiently large \(N\), both variances are nonzero. The source coefficients of \(A\) have square sum
\[
 \sum_{s\in S}\{7f(s/N)\}^2
 \sim 7N^3\int_{\mathbb R^3}f(u)^2\,du,
 \qquad
 \frac{\sum_s\{7f(s/N)\}^2}{V^S}\asymp_f\chi_{\lceil N\rceil}^{-1}.
 \tag{TR17}
\]
To check the density in the first expression, partition the lattice into the seven-point stars. Replacing \(f(x/N)^2\) by \(f(c(x)/N)^2\) has total error \(O_f(N^2)\), by the one-step mean-value bound and the full integrable tail. The ordinary lattice Riemann sum for \(f^2\) is \(N^3\int f^2+O_f(N^2)\). This proves the stated all-real-scale density factor. The second relation uses TR4 and TR16.

The moment-generating function of \(A\) under \(\nu\) is exactly that of the original Ising system with field coefficients \(7f(s/N)\) on \(S\) and zero elsewhere. It inherits the classical positive-source Lee–Yang property. In finite volume one may add \(\varepsilon>0\) to zero field coefficients, apply multivariate Lee–Yang in each open half-plane, then take \(\varepsilon\downarrow0\). Hurwitz applies because the limit is one at zero and is not identically zero. Fixed-source free exhaustion and the \(\ell^1\) tail are locally uniform in the complex field, since the spin source is bounded. A second Hurwitz passage preserves the half-plane zero-free property in the actual \(\nu\).

Thus the bounded positive-source canonical-product contract already used in MS10.8 and OSG13 applies to this linear retained source, including its paired imaginary zeros and fourth-cumulant identities. This is not a Lee–Yang theorem for the nonlinear PD observable \(\Psi_{s,R}\), nor for arbitrary nonlinear tilts of the effective trace potential.

Define the two unit-variance variables under their actual common coupling,
\[
 X_N=M/\sqrt V,\qquad Z_N=A/\sqrt{V^S}.
\]
The variable \((M-A)/\sqrt V\) has subGaussian parameter at most \(\eta_N^2\). The positive-source GHS parameter of \(A/\sqrt V\) is \(r_N^2\). Therefore the decomposition
\(X_N-Z_N=(M-A)/\sqrt V+(1-r_N^{-1})A/\sqrt V\) and TR16 give
\[
 \log E e^{t(X_N-Z_N)}\le\tfrac12\varepsilon_N^2t^2,
 \qquad \varepsilon_N:=2\eta_N.
 \tag{TR18}
\]
Both \(X_N,Z_N\) separately have mean zero, variance one and subGaussian parameter one. In particular
\[
 \left|\{3-E X_N^4\}-\{3-E Z_N^4\}\right|
 \le C\eta_N\longrightarrow0.
 \tag{TR19}
\]
Indeed factor \(X^4-Z^4=(X-Z)(X^3+X^2Z+XZ^2+Z^3)\), use Cauchy–Schwarz, and bound the sixth moments by the unit subGaussian tails. This argument pays the fourth moment on the actual common spin configuration. It does not compare fourth cumulants solely from a variance comparison.

Consequently the original and the retained normalized fourth defects have the same liminf, limsup and any existing limit. A positive liminf or a vanishing defect transfers in either direction. No such positive liminf has been proved here.

## 6. Actual real magnetic pressure and fixed responses

A useful estimate avoids exponential growth of the comparison on the real axis. Suppose centered variables \(U,W\) have actual pressures \(p,q\) with \(0\le p'',q''\le B^2\) on \(\mathbb R\), and \(U-W\) has subGaussian parameter \(e^2\). Then
\[
 |p(t)-q(t)|\le(Be+e^2/2)t^2,
 \qquad t\in\mathbb R.
 \tag{TR20}
\]
For \(\delta>0\), Hölder gives
\[
 q(t)\le\frac{p((1+\delta)t)}{1+\delta}
                       +\frac{1+\delta}{2\delta}e^2t^2.
\]
Since \(p(0)=p'(0)=0\),
\[
 0\le s p'(s)-p(s)\le B^2s^2/2.
\]
For negative \(s\) the same formula is the integral of \(u p''(u)\) from zero to \(s\), with the correct orientation. Differentiating only the explicit scalar expression \(p((1+\delta)t)/(1+\delta)\) with respect to \(\delta\) bounds its increase by \(\delta B^2t^2/2\). Take \(\delta=e/B\) if \(eB>0\) and use continuity in the zero cases. Interchange \(U,W\) for the reverse bound. This proves TR20 without differentiating a pressure inequality.

For \(U=M/\sqrt V\), \(W=A/\sqrt V\), GHS and spin reversal give the curvature bound with \(B=\max(1,r_N)\). The actual field coefficient is \(t/\sqrt V\) in both sources; no source variance is silently changed. Hence
\[
 \left|\log E e^{tM/\sqrt V}-\log E_\nu e^{tA/\sqrt V}\right|
 \le(\eta_N+3\eta_N^2/2)t^2.
 \tag{TR21}
\]
For the two own-variance variables, TR20 and TR18 give
\[
 |\log E e^{tX_N}-\log E_\nu e^{tZ_N}|
 \le(2\eta_N+2\eta_N^2)t^2.
 \tag{TR22}
\]
These are comparisons of the named finite-profile tilts of the actual original and trace laws. They are not a spatially uniform background-pressure assertion. In particular TR21–TR22 give uniform vanishing pressure error on any real window satisfying \(T_N^2\eta_N\to0\), for example \(T_N^4=o(\chi_{\lceil N\rceil})\).

For fixed complex \(z\), interpolate linearly between \(X_N\) and \(Z_N\). Each interpolant has subGaussian parameter at most one by optimized Hölder. Cauchy–Schwarz in the exponential interpolation therefore gives the sharper fixed-complex-set statement
\[
 \boxed{\quad
 |E e^{zX_N}-E_\nu e^{zZ_N}|
 \le 2\eta_N |z|e^{(\operatorname{Re}z)^2}.
 \quad}
 \tag{TR23}
\]
Cauchy's formula pays every fixed derivative on a compact set by choosing a fixed larger compact set. On a fixed real interval the two positive normalizers are at least one; differentiating the actual logarithms through these controlled transforms therefore transfers every fixed finite response cumulant with error \(O_{f,k,T}(\eta_N)\). This is a compact-field statement, not a derivative estimate obtained by differentiating TR21.

For any fixed contour on which one of the two entire functions has modulus at least \(m>0\), TR23 smaller than \(m\) on that contour gives the same zero count by Rouché. Without such a contour margin, local uniform convergence only supports the usual limiting Hurwitz statement. No uniform lower contour modulus, simplicity of zeros, or quantitative first-zero displacement is assumed. Bounded normalized zeros and positive fourth-defect certificates may be transferred using the previously available Lee–Yang criteria, with TR19 supplying the actual error in their amplitude coordinate.

## 7. Mixed sources and the original candidate field

For a finite list of fixed real Schwartz probes, use any fixed nonzero nonnegative Schwartz reference probe to define a common original variance \(V_N^0\). MW24–MW27 and the decaying-envelope version of their proof imply
\(V_c(|f_j(\cdot/N)|)\le C_jV_N^0\). TR10 gives bounded subGaussian parameters for their normalized original sources. TR11 gives differences of parameter \(O_j(\chi_{\lceil N\rceil}^{-1})\), hence bounded parameters for the normalized linear trace sources as well. Expanding a product difference one factor at a time and applying Hölder proves convergence of every fixed mixed-moment difference to zero. All variables use the same original configuration and its same retained marginal; no separate independent trace experiment is introduced.

For the original fixed-power question, choose any candidate \(c>0\), \(\Delta\in(1/2,1)\), let \(a=1/N\) range over all positive real meshes, and set
\[
 \Theta_a^{\rm lin}(f)
 =7c\,a^{3-\Delta}\sum_{s\in S}f(as)\sigma_s.
 \tag{TR24}
\]
The factor seven is the exact inverse retained density, not a fitted amplitude. TR11–TR12 yield, for every fixed \(1\le p<\infty\),
\[
 \boxed{\qquad
 \|\Phi_a(f)-\Theta_a^{\rm lin}(f)\|_p
 \le C_{p,c}\mathfrak q(f)\,a^{3/2-\Delta}.
 \qquad}
 \tag{TR25}
\]
This improves the PD representation to a fixed, radius-zero linear retained-spin observable. No choice of the unknown \(c\) or \(\Delta\), and no growth of an observable neighborhood, is needed for this difference estimate.

For completeness the distribution-space implication uses the exact fixed Hilbert norm already constructed in PD44. Let \(h_k\) be the three-dimensional Hermite basis for \(\mathcal H=-\Delta_x+|x|^2+1\), with \(\lambda_k=2|k|+4\), and
\[
 \|T\|_{-8,\mathcal H}^2=\sum_k\lambda_k^{-16}|T(h_k)|^2.
\]
PD's ladder-operator and three-dimensional Sobolev calculation gives \(\mathfrak q(h_k)\le C\lambda_k^5\). Applying TR25 at \(p=2\) and Tonelli gives
\[
 E\|\Phi_a-\Theta_a^{\rm lin}\|_{-8,\mathcal H}^2
 \le C_c a^{3-2\Delta}\sum_k\lambda_k^{-6}
 \le C_c' a^{3-2\Delta}\longrightarrow0.
 \tag{TR26}
\]
The norm embeds continuously in \(\mathcal S'\) by weighted Cauchy–Schwarz and the Schwartz convergence of the Hermite expansion. Both fields already define tempered distributions by their bounded lattice coefficients. Thus the actual coupled difference tends to zero in probability in this fixed norm and in \(\mathcal S'\).

If either family has the law limit requested by the original problem, the other has the same limit. If either also has all the required real-Schwartz mixed-moment limits, the other has the same moments: use TR25 with sufficiently large fixed \(p\), expand each mixed-product difference, and use the bounded higher moments furnished by the assumed limits on that side. This implication does not presume those higher moments before establishing either side's convergence. Every property of the common limiting law, including the full target's non-Gaussian real-Schwartz witness and conformal conditions, is the same on the two sides; their existence is not proved by the difference estimate.

## 8. What becomes of the nonlinear conditional observable

For a fixed \(\ell^1\) source, PD29 defines
\(g_0(w)=E_{\mu_c}(M_w\mid\sigma_S)\). Since the linear \(A_N(f)\) is already measurable on \(S\),
\[
 g_0(w_N)-A_N(f)
     =E_{\mu_c}(E_N(f)\mid\sigma_S).
 \tag{TR27}
\]
Conditional Jensen passes TR11 to this difference under the actual \(\nu\). Combining it with the full-source relocation bound PD37–PD39 shows
\[
 \log E_\nu\exp\left[t\sum_{s\in S}f(s/N)
              \{\Psi_{s,\infty}-7\tau_s\}\right]
 \le C\mathfrak q(f)^2N^3t^2.
 \tag{TR28}
\]
The relocation bound has a uniform centered subGaussian parameter of order \(N^3\), and optimized Hölder combines the two terms. This is a collective smooth-source identity in scale. It does not assert pointwise equality of the local observables, or that \(\Psi_{s,R}\) at a fixed finite \(R\) has a vanishing localization error. The original macroscopic fluctuation can therefore be studied directly through the actual linear trace field, while PD's conditional mixing and effective-potential information remain available for studying its interactions.

## 9. Failure scope and the still missing input

The retained-spin susceptibility divergence in TR13 and the asymptotic variance identity in TR16 are independent criticality inputs for the trace. Its source-square budget TR17 is diffuse at precisely the original scale, and its actual positive-source Lee–Yang function is available without a nonlinear-observable Lee–Yang hypothesis. These are substantial changes to the usable representation. They do not force a positive fraction of the fourth defect to remain.

A first attempted route was to use only pointwise GKS leg comparison. It proves TR13–TR14 but leaves scale-independent multiplicative constants; a Gaussian field can satisfy such variance and moment comparisons. It does not identify the retained field's amplitude. The periodic divergence argument repairs that loss at the level of the actual random source.

A second tempting shortcut would apply a two-point infrared inequality to a signed source and then declare a small exponential error. A variance inequality alone does not supply the needed high moments or complex transforms. TR5 is the original exponential Gaussian-domination theorem, and TR8 separately pays the nonzero-total-source remainder. Another invalid shortcut would apply its common-single-site-measure proof under an arbitrary inhomogeneous magnetic background. No such claim enters TR11 or the actual zero-field tilted-transform comparisons.

Finally, neither a bounded coarse observable nor nonzero local fourth cumulants imply an extensive normalized fourth amplitude. For example the exact all-equal-label contribution of the linear trace source to \(-\kappa_4(A)\) is
\(2\sum_{s\in S}\{7f(s/N)\}^4=O_f(N^3)\), while \((V^S)^2\asymp_f N^6\chi_{\lceil N\rceil}^2\). That contribution vanishes after normalization. This elementary repeated-label observation is not a new no-go theorem for the remaining distinct-site cumulants. The missing input can now be stated directly as a positive macroscopic fourth response, or an equivalent bounded normalized-zero certificate, for the actual linear retained source. None of TR11–TR28 supplies it.

## 10. Source, ownership and continuation record

The new proofs are the bounded-primitive smooth-source comparison TR7–TR12, its combination with actual retained-source Lee–Yang and original variance normalization TR15–TR23, the linear retained field TR24–TR26, and the nonlinear-observable identification TR27–TR28. The coarse GKS comparisons TR13–TR14 are explicit elementary applications of the inherited correlation inequalities. Their status is separate from a positive fourth-amplitude input.

The inherited manuscript [periodic-decimation](periodic-decimation.md) and its complete [designated review](../msg/review-periodic-decimation.md) were read in full. Its geometry, actual trace law, source-tail and Hermite interfaces retain cycle_scale's and its reviewer's attribution. MP1 in [multi-port-budget](multi-port-budget.md), MW24–MW27 in [magnetic-window](magnetic-window.md), RR19 with its source paragraph in [real-response](real-response.md), and the bounded-source product MS10.8 with its complete scope proof and OSG10–OSG16 in [odd-source-gas](odd-source-gas.md) were read at their stated scopes. The full older [infrared source reconstruction](../msg/infrared-source-reconstruction.md) was read during exploration; its sliding Fourier proof is not a premise of the new periodic-primitive argument. No old Watson program or other mathematical program was executed.

The newly read primary source is J. Fröhlich, B. Simon and T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, Communications in Mathematical Physics 50 (1976), 79–95, DOI [10.1007/BF01608557](https://doi.org/10.1007/BF01608557), [author-hosted original PDF](https://math.caltech.edu/SimonPapers/65.pdf). The adopted result is its Theorem 2.1/(2.1), with the local state passage supplied in Section 2 above. The actual fresh reading was printed pp.81–84, from the model convention through the complete Corollary 2.5 proof; the four actual pages were visually inspected. Corollary 2.5 was useful for checking the zero-mode issue but is not necessary as a separate premise. The proof does not import the paper's phase-transition calculation, its Watson decimal, or any non-cubic Gaussian-domination claim.

The ADCS qualitative critical-continuity theorem is inherited through RR19 at its already audited original-model scope; its proof was not newly reread. Fresh attempts to retrieve arXiv HTML and PDF 1311.1937v3 returned DisabledError, and are recorded as failures, not reads. The classical GKS, GHS and bounded positive-source Lee–Yang/product interfaces remain the previously established unit contracts. No new audit of every ancestor is claimed. No mathematical conclusion from another unit's unseen summary is a premise.

The main theorem uses the actual infinite critical free law. If a later certificate is established only in an isolated finite free box, a separate already available finite/infinite comparison or a new boundary estimate must still pay that box limit. The original complete non-Gaussian conformal-limit problem remains open.
