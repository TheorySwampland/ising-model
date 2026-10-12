# A thermal transfer for the actual magnetic upper amplitude

Date: 2026-10-12 UTC. Unit Ising 3.3.9, batch 14. Author: magnetic_upper.
Read-only mathematical intake: `e7ac6a699f3cf6bf3d5c5ded392327cae8baad10`.
The [complete original problem](../input/problem.md) remains **OPEN**.

## 1. Result and contribution

This note gives an explicit finite-field transfer from the **actual homogeneous subcritical** magnetization or pressure to the critical magnetic upper comparator. The source scale is then expressed using the original critical free-state variance. It also proves why a replacement by the zero-field susceptibility cannot close this transfer: its proposed small parameter is always at least one.

The underlying equal-magnetization-line principle is classical, due to the GHS extrapolation argument discussed by Aizenman–Fernández, [*On the critical behavior of the magnetization in high-dimensional Ising models*](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), Section 2.2 and Appendix B. No novelty claim is made for that principle. Here the finite-torus proof, its pressure companion, endpoint-only denominator, original source normalization, nonlinear requirement and compatible thermal-mass window are written out. No positive original non-Gaussian amplitude is proved.

Use the Gibbs exponential
\[
 \beta\sum_{\{x,y\}:x\sim y}\sigma_x\sigma_y+h\sum_x\sigma_x.
 \tag{MU1}
\]
Every unordered nearest-neighbor edge is counted once. The field \(h\) already is its coefficient in the exponential; changing \(\beta\) holds \(h\) fixed. Let \(M_\beta(h)\) be the actual infinite-volume homogeneous magnetization, and \(P_\beta(h)\) the pressure difference from zero field, per original lattice site. For \(0\le\beta\le\beta_c\) and \(h>0\), these agree with the unique positive-field Gibbs state and the thermodynamic pressure derivative. At zero field the critical state is the prescribed infinite free state. Write
\[
 \varepsilon=\beta_c-\beta,\qquad
 \eta_{\beta,h}=\frac{6\varepsilon M_\beta(h)}h.
 \tag{MU2}
\]

**Theorem A.** If \(h>0\), \(0\le\beta\le\beta_c\), and \(\eta_{\beta,h}<1\), then
\[
 \boxed{\quad
 1\le\frac{M_{\beta_c}(h)}{M_\beta(h)}
 \le\frac1{1-\eta_{\beta,h}},\qquad
 1\le\frac{P_{\beta_c}(h)}{P_\beta(h)}
 \le\frac1{1-\eta_{\beta,h}}.
 \quad}
 \tag{MU3}
\]
In fact,
\[
 0\le P_{\beta_c}(h)-P_\beta(h)
 \le\frac{3\varepsilon M_\beta(h)^2}{1-\eta_{\beta,h}}.
 \tag{MU4}
\]
If only the endpoint pressure is available, it suffices that
\[
 \zeta_{\beta,h}:=\frac{12\varepsilon P_\beta(h)}{h^2}<1,
 \quad\text{in which case}\quad
 P_{\beta_c}(h)\le\frac{P_\beta(h)}{1-\zeta_{\beta,h}}.
 \tag{MU5}
\]
These are comparisons at one fixed positive field. They contain no power-law, regular-variation, pole-residue or positive Binder premise. Their use for a uniform original upper amplitude still requires an independent upper bound on the actual positive-field endpoint.

## 2. Finite proof and infinite-volume passage

Work on a cubic torus of side \(L\ge3\), and write \(m=M_{\beta,L}(h)\), \(\Gamma_{xy}=\operatorname{Cov}_{\beta,L,h}(\sigma_x,\sigma_y)\), and \(\chi_{\beta,L}(h)=\sum_x\Gamma_{0x}\). Translation invariance and the product-cumulant identity give
\[
 \partial_\beta m
 =\sum_{\{u,v\}:u\sim v}
 \left\{\kappa_3(\sigma_0,\sigma_u,\sigma_v)
       +m\Gamma_{0u}+m\Gamma_{0v}\right\}.
\]
GKS supplies the lower derivative sign; GHS makes every third cumulant nonpositive. The six incidences at every vertex therefore give
\[
 0\le\partial_\beta m\le6m\,\partial_hm.
 \tag{MU6}
\]
The factor is six, not three or \(6\beta\). This is the homogeneous specialization of the already recorded product identity [MA4](magnetic-amplitude.md), and is the nearest-neighbor version of AF Appendix B, (B.2). It is not a new cumulant-sign theorem.

Finite spin-flip symmetry gives \(M_{\beta,L}(0)=0\). GHS concavity and positivity then imply
\[
 0<\partial_hm\le\frac mh,\qquad
 \frac{hm}{2}\le P_{\beta,L}(h)\le hm,
 \qquad h>0.
 \tag{MU7}
\]
The pressure lower bound follows by integrating
\(M_{\beta,L}(s)\ge(s/h)M_{\beta,L}(h)\) over \(0\le s\le h\).
In particular, (MU6) gives
\[
 \partial_\beta(m^{-1})\ge-\frac6h.
 \tag{MU8}
\]
For fixed endpoints \(\beta\le b\le\beta_c\), integration yields
\[
 M_{b,L}(h)
 \le\frac{M_{\beta,L}(h)}{1-6(b-\beta)M_{\beta,L}(h)/h}
 \tag{MU9}
\]
whenever the denominator at the upper endpoint is positive.

There is also a useful pressure inequality. Differentiating the finite pressure difference at fixed \(h\), the three edges per site give
\[
 \partial_\beta P_{\beta,L}(h)
 =\frac1{L^3}\sum_e
   \bigl(\langle\sigma_e\rangle_{\beta,L,h}
               -\langle\sigma_e\rangle_{\beta,L,0}\bigr).
\]
GKS makes every difference nonnegative. Since GHS gives
\(\Gamma_{uv}(h)\le\Gamma_{uv}(0)\), and the homogeneous mean at zero is zero,
\[
 0\le\partial_\beta P_{\beta,L}(h)\le3M_{\beta,L}(h)^2.
 \tag{MU10}
\]
Insert (MU9) and integrate in \(b\):
\[
 \begin{split}
 P_{\beta_c,L}(h)-P_{\beta,L}(h)
 &\le3M_{\beta,L}(h)^2
 \int_0^\varepsilon
       \frac{ds}{(1-6sM_{\beta,L}(h)/h)^2}\\
 &=\frac{3\varepsilon M_{\beta,L}(h)^2}
          {1-6\varepsilon M_{\beta,L}(h)/h}.
 \end{split}
 \tag{MU11}
\]
The integral is evaluated before any thermodynamic limit. Combining (MU11) with the lower pressure bound in (MU7) proves both finite ratios in (MU3).

Now fix \(\beta,h\) with the strict condition in (MU2). Periodic pressures converge by the finite-range boundary estimate, and periodic magnetizations converge at every positive field to the actual homogeneous magnetization. The latter follows either from positive-field uniqueness and local limits, or from convex pressure convergence together with the GHS continuity used in AF Appendix B. Consequently the finite denominators are eventually positive, and (MU3)–(MU4) pass to the actual infinite model. No infinite sum of three-point functions or derivative at \(\beta_c\) has been interchanged with a limit. Finally \(M_\beta(h)\le2P_\beta(h)/h\) gives \(\eta\le\zeta\) and (MU5).

## 3. The inverse-field statement and its nonlinear requirement

For \(0\le\beta\le\beta_c\), let \(H_\beta(m)\), \(0<m<1\), be the inverse of \(h\mapsto M_\beta(h)\) on \(h>0\). Critical continuity, strict monotonicity and the large-field limit one give this inverse on the stated interval. Strict monotonicity can also be obtained from the local variance term in the positive susceptibility; at finite \(\beta,h\), the local DLR conditional variance is bounded below by a positive constant. Finite torus inverses converge at each fixed \(m\) by bracketing with two positive fields.

On a finite torus, differentiation at fixed \(m\) in (MU6) gives
\(-6m\le\partial_\beta H_{\beta,L}(m)\le0\). Integrating first and passing to the inverse limit proves the classical characteristic bound in the original parameter convention:
\[
 \boxed{\quad
 0\le H_\beta(m)-H_{\beta_c}(m)\le6\varepsilon m,
 \qquad 0<m<1.
 \quad}
 \tag{MU12}
\]
In particular,
\[
 M_{\beta_c}(h)
 \le M_\beta\bigl(h+6\varepsilon M_{\beta_c}(h)\bigr).
 \tag{MU13}
\]
This implicit inequality is not a closed upper estimate until its right side is controlled. The endpoint formula (MU3) is a convenient way to make that condition explicit.

Let \(0<\beta<\beta_c\), with complete zero-field susceptibility \(\chi_\beta<\infty\), and define the nonlinear inverse remainder
\[
 J_\beta(m)=H_\beta(m)-\frac m{\chi_\beta}\ge0.
 \tag{MU14}
\]
Its sign follows from GHS: \(M_\beta(h)\le h\chi_\beta\). By the already proved [TMI14](thermal-mass-input.md), \(\chi_\beta^{-1}\le6\varepsilon\). Thus the sufficient condition
\[
 J_\beta(m_*)\ge h+
           (6\varepsilon-\chi_\beta^{-1})m_*\quad\Longrightarrow\quad
 M_{\beta_c}(h)\le m_*
 \tag{MU15}
\]
has a nonnegative second term on the right. This exhibits the nonlinear response that must be paid by a subcritical inverse-field estimate. The linear part alone cannot pay it.

## 4. Transfer at the original magnetic normalization

Fix one nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\). For all sufficiently large **real** \(N\), set
\[
 \begin{gathered}
 w_N(x)=f(x/N),\quad A=\|f\|_\infty>0,\quad
 W_N=\sum_xw_N(x),\quad M_N=\sum_xw_N(x)\sigma_x,\\
 V_N=\mathbb E_{\mu_c}M_N^2,\quad Y_N=M_N/\sqrt{V_N},\quad
 R_N(u)=\partial_u\log\mathbb E_{\mu_c}e^{uY_N},\quad u>0.
 \end{gathered}
 \tag{MU16}
\]
The state \(\mu_c=\mu_{\beta_c}^{\mathrm f}\) and the denominator \(\sqrt{V_N}\) never change. The inherited source geometry [real-response (17)](real-response.md) gives
\[
 W_N\asymp_f N^3,\qquad
 V_N\asymp_f N^3\chi_{\lceil N\rceil}^c,\qquad
 \chi_{\lceil N\rceil}^c\le C_fN^2.
 \tag{MU17}
\]
Choose any \(0<\beta_N<\beta_c\), put \(\varepsilon_N=\beta_c-\beta_N\), and retain the fixed positive normalized field \(u\). Define
\[
 \begin{gathered}
 h_N=\frac{Au}{\sqrt{V_N}},\qquad
 q_N(u)=\frac{W_N M_{\beta_N}(h_N)}{u\sqrt{V_N}},\\
 \theta_N=\frac{6\varepsilon_N V_N}{A W_N}
          \asymp_f\varepsilon_N\chi_{\lceil N\rceil}^c.
 \end{gathered}
 \tag{MU18}
\]
Then \(\eta_{\beta_N,h_N}=\theta_Nq_N(u)\) exactly. If this is less than one, GKS comparison of the local source field with the uniform field \(h_N\), followed by (MU3), gives
\[
 \boxed{\qquad
 R_N(u)\le\frac{u q_N(u)}{1-\theta_Nq_N(u)}.
 \qquad}
 \tag{MU19}
\]
The field comparison is first made in enclosing free boxes; the fixed source and field are kept fixed while taking the outer-volume limit. The uniform positive field yields the actual homogeneous state. No finite free box at scale \(N\) has been substituted for the target marginal.

Consequently, if \(\varepsilon_N\chi_{\lceil N\rceil}^c\to0\) and independent evidence bounds \(q_N(u)\) by a fixed \(q_*<1\), then (MU19) supplies a fixed loss from Gaussian response for all large real \(N\). More explicitly, if its right side is at most \((1-\delta)u\), \(0<\delta<1\), the old actual Lee–Yang response inequality [real-response (11)](real-response.md) gives
\[
 3-\mathbb EY_N^4\ge\frac{6\delta}{(1-\delta)u^2}.
 \tag{MU20}
\]
This last implication is a transfer of a hypothesized upper amplitude; it is not a new proof of that amplitude.

There is an endpoint-pressure version. Let \(B_N\) be an integer cube containing the support of \(w_N\), with \(|B_N|\asymp_fN^3\). Put
\[
 K_N(u)=|B_N|P_{\beta_N}(h_N),\qquad
 \alpha_N(u)=\frac{12\varepsilon_N V_N}{A^2u^2|B_N|}
                \asymp_{f,u}\varepsilon_N\chi_{\lceil N\rceil}^c.
 \tag{MU21}
\]
The original-state FKG/DLR comparison [source-audit (2)](source-audit.md) and (MU5) prove, whenever \(\alpha_NK_N<1\),
\[
 \log\mathbb E_{\mu_c}e^{uY_N}
 \le\frac{K_N(u)}{1-\alpha_N(u)K_N(u)}.
 \tag{MU22}
\]
A fixed positive gap below \(u^2/2\) on the right gives the old fourth-defect certificate. Specifically its positive part, multiplied by \(24/u^4\), is a lower bound on \(3-\mathbb EY_N^4\). The two inputs \(K_N\) and \(q_N\) are alternative actual positive-field upper data. Neither is inferred from thermodynamic pressure existence.

## 5. Why the zero-field linear substitution fails exactly

The tempting substitution \(M_\beta(h)\le h\chi_\beta\) gives the proposed denominator
\(1-6\varepsilon\chi_\beta\). But TMI14 says
\[
 \boxed{\qquad 6\varepsilon\chi_\beta\ge1.
 \qquad}
 \tag{MU23}
\]
Thus this linear substitution can never validate (MU3), at any subcritical endpoint. The pressure substitution \(P_\beta(h)\le h^2\chi_\beta/2\) fails by exactly the same factor in (MU5). This is an obstruction to these substitutions, not a claim that the actual finite-field denominator is nonpositive.

At the original scale the obstruction is stronger. Define
\[
 q_N^{\rm lin}=\frac{A W_N\chi_{\beta_N}}{V_N},\qquad
 \rho_N(u)=\frac{M_{\beta_N}(h_N)}{h_N\chi_{\beta_N}}\in(0,1].
\]
Then
\[
 q_N=q_N^{\rm lin}\rho_N,\qquad
 \theta_Nq_N^{\rm lin}=6\varepsilon_N\chi_{\beta_N}\ge1.
 \tag{MU24}
\]
In a temperature window \(\varepsilon_N\chi_{\lceil N\rceil}^c\to0\), one has \(\theta_N\to0\) and \(q_N^{\rm lin}\to\infty\). If an independent argument supplies \(q_N(u)\le Q\), it must therefore supply the actual positive-field suppression
\[
 \boxed{\qquad
 \rho_N(u)\le Q\theta_N
 =O_f\bigl(\varepsilon_N\chi_{\lceil N\rceil}^c\bigr).
 \qquad}
 \tag{MU25}
\]
This is where the complete subcritical susceptibility, rather than just its mass, enters. The original observation window has susceptibility of order \(\chi_N^c\), while the complete subcritical susceptibility is at least \(1/(6\varepsilon_N)\). An upper comparison using a homogeneous field must account for the nonlinear cutoff of this much larger linear response.

The claim is made at a fixed \(u>0\), or on a compact interval bounded away from zero if the endpoint bound is uniform there. It must not be extended to all \(0<u\le T\) from that hypothesis: for each fixed \(N\), \(q_N(u)\to q_N^{\rm lin}\) as \(u\downarrow0\), and the latter diverges along the stated thermal window.

## 6. An unconditional joint temperature and field window

The prior mesoscopic comparison supplies an actual upper function
\[
 U(h)=\min\left\{1,\inf_{R\in\mathbb N,\,R\ge1}
       \left(b_R+h\chi_R^c\right)\right\},\qquad
 M_{\beta_c}(h)\le U(h),\quad U(h)\longrightarrow0
 \quad(h\downarrow0).
 \tag{MU26}
\]
Here \(b_R\) is the zero-field plus-box center mean, and the limit uses only the inherited critical continuity \(b_R\downarrow0\): fix \(R\), take \(h\to0\), then let \(R\to\infty\). No rate or amplitude is inserted. The bound is the homogeneous application of [real-response (9)](real-response.md), with its finite free susceptibility replaced by the larger \(\chi_R^c\).

If \(6\varepsilon U(h)/h\le1/2\), then \(\eta\le6\varepsilon U(h)/h\), so (MU3) proves simultaneously
\[
 0\le\frac{M_{\beta_c}(h)}{M_{\beta_c-\varepsilon}(h)}-1
 \le\frac{12\varepsilon U(h)}h,
 \qquad
 0\le\frac{P_{\beta_c}(h)}{P_{\beta_c-\varepsilon}(h)}-1
 \le\frac{12\varepsilon U(h)}h.
 \tag{MU27}
\]
In particular these ratios tend to one uniformly over \(0\le\varepsilon\le Kh\), for every fixed \(K<\infty\). More generally they do so whenever \(\varepsilon U(h)/h\to0\). This uses no regular-variation hypothesis, but it does not bound the common normalized response.

For the original source field \(h_N\) in (MU18), the schedule \(0<\varepsilon_N\le Kh_N\) also satisfies
\[
 \varepsilon_N\chi_{\lceil N\rceil}^c
 \le C_{f,u,K}\frac{\sqrt{\chi_{\lceil N\rceil}^c}}{N^{3/2}}
 \le C_{f,u,K}N^{-1/2}.
 \tag{MU28}
\]
Thus the already independently reviewed [thermal-mass theorem TMI5](thermal-mass-input.md), applied at the real scale \(\lceil N\rceil\), gives for the actual subcritical exponential mass \(m_{\exp}(\beta_N)\)
\[
 \boxed{\qquad
 N m_{\exp}(\beta_N)\le C_{f,u,K}N^{-1/4}\longrightarrow0.
 \qquad}
 \tag{MU29}
\]
For sufficiently large \(N\), \(\beta_N\ge\beta_c/2\) and TMI's smallness condition follows from (MU28). This is a genuine joint consequence: the actual magnetic response and pressure have the same leading value at the two temperatures, while the zero-field subcritical correlation length is much larger than the source scale. It does not place the source in a subcritical many-correlation-length central-limit regime. The existing [thermal-scale](thermal-scale.md) already provides localized-field/moment stability in the broader sufficient window \(\varepsilon_N\chi_N^c\to0\); that old result is not being re-proved or renamed here.

## 7. A current primary route and its three-dimensional obstruction

The newly acquired original is Romain Panis, [*Mass scaling of the near-critical Ising model in dimensions \(d\ge4\)*, arXiv:2608.24868v1](https://arxiv.org/pdf/2608.24868v1), 25 August 2026. Its Proposition 3.11 is explicitly valid for \(d\ge2\). It controls the coupling derivative of a restricted backbone kernel \(K\) by the weight of paths whose **erased edge set** \(\bar\gamma\) contains that edge. Actual PDF pages 16–17 were inspected: replacing \(\bar\gamma\) by just the traversed path \(\gamma\) would change the statement.

This provides a concrete framework for interpolation under edge deletion. It does not provide the missing magnetic upper amplitude. In its displayed proof of the later random-surface bound, (6.10) contains \(n^{4-d}\), (6.12) contains \(\sum_{k\le n}kG_c(ke_1)\), and (6.14) uses \((an)^2n^{2-d}\le a^2\) for a fixed small fraction \(a\). Substitution of the available three-dimensional infrared estimate into those displayed budgets gives terms of order \(n\), \(n\), and \(a^2n\), respectively. That substitution cannot yield their bounded or arbitrarily small constants. Moreover, (5.20) explicitly uses the high-dimensional magnetic upper estimate from Theorem 2.7. Its use to derive an upper magnetic amplitude here would therefore import the input being sought.

These observations concern the stated proof and its existing deterministic bounds. They are not a theorem that every refinement of its random-surface construction fails in dimension three. The current manuscript adopts none of that paper's high-dimensional mass exponent, its random-surface theorem, or an unaudited three-dimensional extension. Exact read ranges and the acquisition failure/recovery are retained in [the handoff](../msg/magnetic-upper-input.md).

## 8. Status

The accepted prior PM comparison moves the singular response between a uniform field and a period-seven field, with an \(O(h^2)\) cost. The present comparison moves an **already controlled** actual positive-field response between nearby temperatures. They can be composed after their separate hypotheses are checked; neither generates their common upper amplitude. A fixed-temperature OZ pole also supplies no such amplitude or simultaneous near-critical uniformity.

The next source-level target is an upper bound on \(M_{\beta_N}(h_N)/(h_N\chi_{\beta_N})\) strong enough for (MU25), or on the nonlinear inverse field in (MU15), in a temperature window compatible with \(\varepsilon_N\chi_N^c\to0\). A zero-field mass bound, ordinary Lee–Yang pinching, and qualitative critical continuity alone do not pay it. No repeated old mathematical checker was run. This note preserves proofs and the precise obstruction while leaving fixed pure-power normalization, the all-real-mesh law and all Schwartz mixed moments, a positive original non-Gaussian witness, full OS/clustering, smooth separated kernels, and full finite-image Möbius covariance unresolved.
