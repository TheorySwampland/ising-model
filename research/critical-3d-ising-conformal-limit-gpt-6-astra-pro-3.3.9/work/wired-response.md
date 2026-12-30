# Symmetric wired response and a quadratic boundary budget

Ising 3.3.9, second research batch. Written 2026-10-09, Asia/Shanghai, by the symmetric-boundary branch. Read-only intake: [main at 74cbd4b](https://github.com/TheorySwampland/ising-model/tree/74cbd4b46942c393345d1d760e64bcfbc5b38af8). The model and final quantifiers remain those in the [complete problem](../input/problem.md). This note proves a finite comparison and its passage to the prescribed critical free state. It does not prove a positive limiting fourth amplitude.

## 1. Result

Fix a nonzero, finitely supported source \(w\ge0\) on the original lattice, and a finite set \(A\) containing its entire support. Write

\[
M=\sum_xw_x\sigma_x,\quad
V=E_{\mu_c}M^2,\quad
m(h)=\frac{d}{dh}\log E_{\mu_c}e^{hM},\qquad h\ge0.
\tag{WR1}
\]

The actual law is always \(\mu_c=\mu_{\beta_c}^{\mathrm f}\). Let \(m_A^{\mathrm f}(h)\) and \(L_A^{\mathrm f}(h)\) be the source response and moment generating function in the isolated free graph \(A\), at the original coupling. Set

\[
v_A=E_A^{\mathrm f}M^2,\qquad B_A=E_A^+M.
\tag{WR2}
\]

Here plus boundary fixes every exterior neighbor of \(A\) to \(+1\), with the original crossing-edge couplings. It does not pin spins of the source inside \(A\).

There is a finite symmetric wired comparator, defined precisely below, such that

\[
\boxed{
m_A^{\mathrm f}(h)\le m(h)\le m_A^{\mathrm{sw}}(h)
\le m_A^{\mathrm f}(h)+B_A\tanh(hB_A),\qquad h\ge0.
}
\tag{WR3}
\]

Consequently,

\[
\boxed{
0\le \log E_{\mu_c}e^{hM}-\log L_A^{\mathrm f}(h)
\le\log\cosh(hB_A)\le \frac12h^2B_A^2,
\qquad h\in\mathbb R,
}
\tag{WR4}
\]

and

\[
\boxed{0\le V-v_A\le B_A^2.}
\tag{WR5}
\]

The boundary error is quadratic at small source field. The finite comparison retains the full free response, including any nonlinear saturation already present there. Unlike a fixed plus comparator, the symmetric wired response has zero intercept at \(h=0\).

The new comparison does not make its zero-field slope smaller than \(V\): necessarily
\[
V\le V_A^{\mathrm{sw}}
=\operatorname{Var}_A^+(M)+B_A^2.
\tag{WR6}
\]
Thus replacing its full response by \(hV_A^{\mathrm{sw}}\) alone yields no positive fourth-deficit certificate. The finite nonlinear response in WR3, or an independent bound on the normalized boundary cost, must be retained.

## 2. The finite graph operation

First let \(H\) be a finite free graph with nonnegative pair couplings, with \(A\subset H\) containing the entire source. There is no magnetic field outside \(A\). Every field inside is \(hw_x\ge0\).

Add nonnegative pair couplings of strength \(t\) along any tree joining all vertices of \(H\setminus A\), including edges not present in the original graph if necessary. Their role is a comparison operation. For any added edge \(\{u,v\}\),

\[
\frac{\partial}{\partial J_{uv}}E_{H,h}M
=\sum_xw_x
\left(E_{H,h}[\sigma_x\sigma_u\sigma_v]
      -E_{H,h}\sigma_x\,E_{H,h}[\sigma_u\sigma_v]\right)\ge0
\tag{WR7}
\]

by the second GKS inequality with nonnegative external fields. Let \(t\to\infty\). Finite-state summation concentrates on configurations for which every exterior spin has a single common value \(\tau=\pm1\). Exterior-edge energies then become constants. A crossing edge keeps its original strength, so the resulting graph on \(A\cup\{\tau\}\) has couplings

\[
J_{x\tau}=\sum_{y\in H\setminus A}J_{xy},\qquad x\in A,
\tag{WR8}
\]

and exactly the original internal couplings on \(A\). Parallel crossing edges add; quotient loops contribute only constants. The ghost has zero external field because the exterior has no source. It is summed over, not fixed. This is \(A^{\mathrm{sw}}\).

Equation WR7 proves \(m_H(h)\le m_A^{\mathrm{sw}}(h)\). Separately, adding the exterior to \(A\) first as isolated zero-field spins and then adding its original nonnegative couplings gives \(m_A^{\mathrm f}(h)\le m_H(h)\). Adding the ghost couplings to the isolated free graph gives \(m_A^{\mathrm f}(h)\le m_A^{\mathrm{sw}}(h)\).

For the original lattice, take \(H\) to be any finite free box containing \(A\) and all its exterior neighbors. Then the crossing multiplicities in WR8 are independent of \(H\):
\[
J_{x\tau}=\beta_c\,\#\{y\notin A:y\sim x\}.
\tag{WR9}
\]
The proof does not increase \(\beta_c\) on the original edges. Only auxiliary exterior comparison bonds are sent to infinity. There is no assertion that a fourth cumulant increases under this operation.

The same construction is meaningful when the exterior is disconnected: the added tree simply joins its components. If there are no crossing edges, the ghost is independent and the comparator reduces to the free law on \(A\).

## 3. A finite response estimate from Ding–Song–Sun

For a finite pair ferromagnet with internal couplings fixed, denote its source mean at site-field vector \(g\) by \(m[g]=E_gM\). The precise primary input is Ding–Song–Sun, Theorem 1.1:

\[
E_{g+a}\sigma_x-E_{g-a}\sigma_x
\le E_a\sigma_x-E_{-a}\sigma_x,
\qquad g\in\mathbb R^A,\quad a\ge0.
\tag{WR10}
\]

It applies to arbitrary finite real \(g\). Summing against \(w_x\ge0\) gives the same comparison for \(m[g]\). The original theorem, its finite induction and scalar Lemma 2.1, and the warning against mixed-field monotonicity were read in [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), §§1–2. No subcritical spatial-mixing corollary is used at \(\beta_c\).

Let \(b_x=\sum_{y\notin A}J_{xy}\ge0\) be the deterministic plus-boundary field on \(A\), and define
\[
Z_b(h)=\sum_{\sigma_A}
\exp\left\{\sum_{\{x,y\}\subset A}J_{xy}\sigma_x\sigma_y+
\sum_{x\in A}(b_x+hw_x)\sigma_x\right\}.
\tag{WR11}
\]

Spin flip gives \(Z_{-b}(h)=Z_b(-h)\). At zero source field the two ghost signs have equal partition functions. Thus the normalized symmetric wired generating function is exactly

\[
L_A^{\mathrm{sw}}(h)
=\frac{Z_b(h)+Z_b(-h)}{2Z_b(0)}
=e^{q(h)}\cosh\alpha(h),
\tag{WR12}
\]

where
\[
q(h)=\frac{\log Z_b(h)+\log Z_b(-h)}2-\log Z_b(0),
\qquad
\alpha(h)=\frac{\log Z_b(h)-\log Z_b(-h)}2.
\tag{WR13}
\]

The ghost is fair at zero source field; at \(h>0\) its mean is \(\tanh\alpha(h)\). It must not be treated as an independent fair sign after the source tilt.

There are two distinct uses of WR10. First set \(g=b\) and \(a=hw\). Then
\[
q'(h)=\frac{m[b+hw]-m[b-hw]}2
\le m[hw]=m_A^{\mathrm f}(h).
\tag{WR14}
\]

Second set \(g=hw\) and \(a=b\), using spin flip for \(m[b-hw]\). This gives
\[
0\le\alpha'(h)
=\frac{m[hw+b]-m[hw-b]}2
\le m[b]=B_A.
\tag{WR15}
\]

The nonnegative lower bound follows from ordinary FKG field monotonicity. Since \(\alpha(0)=0\), WR15 implies \(0\le\alpha(h)\le hB_A\) for \(h\ge0\). Differentiating WR12 now yields
\[
\begin{aligned}
m_A^{\mathrm{sw}}(h)
&=q'(h)+\alpha'(h)\tanh\alpha(h)\\
&\le m_A^{\mathrm f}(h)+B_A\tanh(hB_A).
\end{aligned}
\tag{WR16}
\]

All multipliers in the last product are nonnegative. This proves the last inequality in WR3. Equations WR14 and WR15 are direct finite comparisons; neither is obtained by applying GHS along a mixed-sign field ray, or by differentiating an inequality between generating functions.

Integrating WR3 from zero to \(h\ge0\), with every normalized generating function equal to one at zero, proves WR4 there. Spin-flip symmetry makes both log generating functions even, proving WR4 for negative \(h\) as well. Dividing WR3 by \(h\) and taking \(h\downarrow0\) gives WR5. More explicitly,
\[
v_A\le V_H\le V_A^{\mathrm{sw}}
=\operatorname{Var}_A^+(M)+B_A^2
\le v_A+B_A^2.
\tag{WR17}
\]
The equality is the conditional variance identity for the zero-field ghost. The final inequality also follows directly from GHS: the plus-boundary centered covariance is bounded above by the zero-field free covariance. It does not identify the centered plus variance with an even wired second moment.

## 4. Passage to the prescribed infinite state

Keep \(w,A,h\) fixed while exhausting the lattice by genuine outer free boxes \(H\). The observable \(M\) is bounded. Thus its finite moments, its exponential moment and its tilted mean converge under the specified local free-volume limit; every denominator is strictly positive for real \(h\). The finite comparator on \(A\cup\{\tau\}\) is unchanged once \(H\) contains all exterior neighbors of \(A\).

Equations WR3–WR5 therefore hold in the actual infinite critical free state. No rate of convergence is assumed, and no outer-box radius is set proportional to a changing source scale in this passage.

There is also a fixed-source quantitative approximation consequence. If \(A_j\) increases to the lattice and eventually contains the fixed source, critical continuity of spontaneous magnetization implies \(B_{A_j}\to0\). Therefore, for every fixed \(T<\infty\),
\[
\sup_{0\le h\le T}|m(h)-m_{A_j}^{\mathrm f}(h)|
\le TB_{A_j}^2,\qquad
\sup_{|h|\le T}
\left|\log Ee^{hM}-\log L_{A_j}^{\mathrm f}(h)\right|
\le \tfrac12T^2B_{A_j}^2.
\tag{WR18}
\]

The qualitative critical input is the nearest-neighbor application of Aizenman–Duminil-Copin–Sidoravicius, Corollary 1.4, [arXiv:1311.1937](https://arxiv.org/abs/1311.1937), already recorded with its exact scope in [real-response.md](real-response.md). WR18 supplies no decay rate when the source grows with \(A_j\).

## 5. Finite non-Gaussian certificate

Retain
\[
D=3V^2-EM^4,\qquad K=D/V^2.
\]
The [first-batch finite certificate](finite-response-certificate.md) proves, for any finite lower variance \(0<v\le V\) and valid finite upper response \(U(h)\),
\[
K\ge
\left[\frac{6}{hU(h)}-\frac{6}{vh^2}\right]_+,\qquad h>0.
\tag{WR19}
\]
Its input is the Lee–Yang lower response in the original state, not a boundary monotonicity of \(D\).

WR3 makes either of the following choices admissible:
\[
U(h)=m_A^{\mathrm{sw}}(h),
\qquad
U(h)=m_A^{\mathrm f}(h)+B_A\tanh(hB_A).
\tag{WR20}
\]
The exact wired response is the stronger of these two bounds. It is a finite partition-function ratio. One may also take the minimum with any other independently proved response upper bound.

With \(v=v_A\), define \(t=h\sqrt{v_A}\), \(\varepsilon_A=B_A^2/v_A\), and the finite free normalized response
\[
\widehat m_A(t)=m_A^{\mathrm f}(t/\sqrt{v_A})/\sqrt{v_A}.
\]
Then the second choice in WR20 gives the explicit certificate
\[
\boxed{
K\ge
\left[
\frac{6}{
t\{\widehat m_A(t)+\sqrt{\varepsilon_A}
\tanh(t\sqrt{\varepsilon_A})\}}
-\frac6{t^2}
\right]_+.
}
\tag{WR21}
\]

Its right side is positive precisely when the displayed free-response deficit exceeds the retained boundary penalty:
\[
t-\widehat m_A(t)>
\sqrt{\varepsilon_A}\tanh(t\sqrt{\varepsilon_A}).
\tag{WR22}
\]
Small normalized boundary cost transfers a finite free nonlinear response to the original law. WR22 has not been established uniformly along the original smooth-source scales. Knowing only \(m_A^{\mathrm f}(h)\le hv_A\) turns the upper response into a line whose slope is at least \(v_A\), and loses this possible gain.

For a rigorous numerical implementation, an enclosure \(\beta_-\le\beta_c\le\beta_+\) may be used without centered-covariance monotonicity: compute \(v_A\) at \(\beta_-\) and the exact wired response at \(\beta_+\). Positive-source GKS gives the required lower and upper directions. The alternative WR20 is likewise valid using both \(m_A^{\mathrm f}\) and \(B_A\) at \(\beta_+\). An approximate floating value of \(\beta_c\) is not a rigorous input.

## 6. What the boundary cost does and does not measure

The quantity \(B_A^2\) is a second-order boundary budget, but it is the square of the maximal all-positive-boundary source mean. It is not the actual explained variance
\[
\operatorname{Var}_{\mu_c} E[M\mid\sigma_{A^c}].
\]
The latter is at most \(B_A^2\) by FKG, in a direction that does not allow substitution into WR3. The zero-field graph identity WR17 also shows that the wired slope already contains the squared boundary mean.

If \(w_N(x)=f(x/N)\), \(R_N\) is a nonnegative integer, and \(x+\Lambda_{R_N}\subset A_N\) for every \(x\) in the source support, where \(\Lambda_R=\{z:\|z\|_\infty\le R\}\), boundary monotonicity gives
\[
B_{A_N}\le W_N b_{R_N},\qquad
W_N=\sum_xw_N(x).
\tag{WR23}
\]
At a fixed proportion \(R_N=\lambda N\), the established \(V_N\asymp_f N^3\chi_N\) then yields
\[
\frac{B_{A_N}^2}{V_N}
\le C_f\frac{N^3b_{\lfloor\lambda N\rfloor}^2}{\chi_N}.
\tag{WR24}
\]
This is the same original-model boundary-to-bulk amplitude appearing in [magnetic-scale.md](magnetic-scale.md), although the finite response comparison here is different. That amplitude remains unproved. The quadratic budget improves how an available boundary estimate is spent; it does not supply the estimate.

For fixed \(w\), enlarging \(A\) makes WR21 approach a strictly positive finite certificate at any fixed \(h>0\). Indeed \(v_A\to V\), \(B_A\to0\), and \(m(h)<Vh\) follows from the bounded positive-source Lee–Yang product. This observation concerns each fixed source separately. It gives no uniform positive value as \(w=w_N\) grows.

The source-containing requirement also changes the geometry of the earlier mesoscopic argument. Its useful translated local boxes may be much smaller than the support of \(w_N\); they cannot all be substituted into WR3 with a zero-field ghost.

## 7. A failure that fixes the domain requirement

If the source is nonzero outside \(A\), the exterior contraction produces a ghost field
\[
hW_{\mathrm{out}},\qquad W_{\mathrm{out}}=\sum_{x\notin A}w_x.
\tag{WR25}
\]
Its zero-source symmetry does not justify dropping this field at \(h>0\). The interior symmetric-mixture formula is replaced by
\[
\text{ghost mean}=
\tanh\{hW_{\mathrm{out}}+\alpha_A(h)\}.
\tag{WR26}
\]
For a local queried spin \(x\in A\), the same two DSS comparisons give
\[
E_{H,hw}\sigma_x
\le E_{A,hw|_A}^{\mathrm f}\sigma_x
+b_A(x)\tanh\{h(W_{\mathrm{out}}+B_A(w|_A))\}.
\tag{WR27}
\]
Here \(b_A(x)=E_A^+\sigma_x\) and \(B_A(w|_A)=E_A^+\sum_{y\in A}w_y\sigma_y\). This is a bound on the queried interior spin; the full source derivative would also include the ghost's source weight.

A one-edge example already disproves the proposed local replacement that omits WR25. Let \(H=\{x,y\}\), \(J_{xy}=J>0\), source \(w_x=w_y=1\), and \(A=\{x\}\). At zero field,
\[
\frac{d}{dh}E_{H,h(\sigma_x+\sigma_y)}\sigma_x\bigg|_{h=0}
=1+\tanh J.
\tag{WR28}
\]
If the exterior spin were replaced by a ghost with no field, its sum would leave a uniform single-spin law on \(x\), whose tilted response has derivative \(1\). The alleged upper bound therefore fails for all sufficiently small positive \(h\).

For broad sources and small local boxes, \(hW_{\mathrm{out}}\) can be large at the variance-normalized source field, and the tanh in WR27 approaches one. In that regime the earlier linear intercept reappears. No source-localization shortcut has been proved here.

## 8. Sharpness of the quadratic order in general finite Ising systems

The power \(B_A^2\) cannot be improved to a uniformly smaller order for arbitrary finite ferromagnetic graphs. Consider \(n\) independent interior spins, one exterior ghost, source
\[
M_n=n^{-1/2}\sum_{i=1}^n\sigma_i,
\]
and identical ghost couplings \(J_n=b/\sqrt n\), with fixed \(b>0\). The exterior has one spin, so this is already its symmetric wired comparator. There are no interior edges. The free variance is one and
\[
B_n=\sqrt n\,\tanh(b/\sqrt n),\qquad
V_n-1=(n-1)\tanh^2(b/\sqrt n),
\tag{WR29}
\]
so \((V_n-1)/B_n^2=(n-1)/n\to1\).

The exact conditional partition functions are products of
\(\cosh((b+h)/\sqrt n)\) and \(\cosh((b-h)/\sqrt n)\). Their elementary Taylor limits give
\[
L_n(h)\longrightarrow e^{h^2/2}\cosh(bh),\qquad
m_n(h)\longrightarrow h+b\tanh(bh),
\tag{WR30}
\]
while \(L_n^{\mathrm f}(h)\to e^{h^2/2}\) and \(B_n\to b\). Thus WR3 and WR4 are asymptotically saturated by this family. The limit is the law of a unit Gaussian plus an independent fair sign of magnitude \(b\).

This calibration does not use the three-dimensional nearest-neighbor graph or fixed \(\beta_c\), and is not a counterexample to a stronger estimate restricted to that graph. It identifies what cannot follow from the general finite ferromagnetic comparison alone.

## 9. Source and verification record

The exact finite checker [wired_response.py](../check/wired_response.py) tests the source-containing graph contraction, crossing-edge multiplicities, the two separate DSS inequalities, the symmetric-mixture derivative identity, the GKS response sandwich and the second-moment bracket. It uses rational physical weights; no approximate critical coupling is used. Its focused sample is a calibration of the algebra and directions, not a verification of a limiting critical amplitude. The saved [result](../output/wired-response-check.json) lists every graph and field.

The proof's primary inputs are:

- Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1 and its finite induction. The theorem allows the arbitrary background fields needed in WR14–WR15. The paper explicitly warns that arbitrary mixed-field scaling need not have monotone boundary influence.
- Lebowitz, [GHS and other inequalities](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf), CMP 35 (1974), 87–92, DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608), §1 for the GKS, FKG and GHS domains; the original six-page source was accessed. Only their stated finite pair-ferromagnet scope is used.
- The already adopted positive-source Lee–Yang factorization and critical continuity are retained with their original scopes in [real-response.md](real-response.md). The new WR3–WR17 comparison itself does not require criticality or a Lee–Yang theorem.

At the pinned intake, unit 3.3.1's [finite two-point wired certificate](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md), Git blob 1f87808f431124106d803016a70bf63693fd09af, already used GKS wiring to bound an even second moment. Unit 3.3.4's [boundary covariance minimum](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/boundary-covariance-minimum.md), Git blob 1891777ef354c4a444e888a54468d2317ee91234, already recorded a quadratic maximal-boundary budget. Those overlaps are acknowledged. The latter's candidate lower covariance comparison is not a premise of this note.

No novelty priority is claimed for WR3. The contribution retained for continuation is its complete positive-field derivation, the finite original-state certificate, the precise source-domain restriction, and the diagnosis of the remaining scale amplitude.
