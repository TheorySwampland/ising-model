# Actual magnetic crossover and the complete variance-weighted zero spectrum

**Unit:** Ising 3.3.9. **Batch:** 10. **Read-only frontier:** `1b13e762a9e22e6ad3301324844fcd07a5fa73c1`. The complete problem remains [the prescribed problem](../input/problem.md). This note does not establish its pure-power normalization, non-Gaussian limiting amplitude, full-sequence limit, or conformal covariance.

The new result is a uniform quantitative use of the **actual homogeneous critical magnetization** for every genuine finite free patch retaining a specified fraction of a fixed source variance. It gives an optimized magnetic scale for its first zero and fourth deficit, and controls its entire variance-weighted zero measure at a scale smaller than the microscopic saturation scale. The last section gives a finite pair-Ising calibration showing why this still need not give a bounded variance-normalized first zero.

The analytic lower-response inequality is old: [real-response](real-response.md), equation (11), already proves it by Jensen and credits the preceding unit work. The physical homogeneous-field strategy and the qualitative fourth-deficit amplification are explicitly present in unit 3.3.6's [B15 MR](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md), including its literature credit. Neither ingredient is claimed as new here. The inverse magnetic crossover, the uniform complete-zero-spectrum bounds below, their explicit modulus, and the finite calibration are the contribution of this note.

## 1. The original field and the actual patch

Use the dimensionless homogeneous field convention
\[
 m(h)=\langle\sigma_0\rangle^+_{\beta_c,h},\qquad
 \text{Gibbs exponent }\beta_c\sum_{\langle xy\rangle}\sigma_x\sigma_y
                         +h\sum_x\sigma_x .
 \tag{MS10.1}
\]
Thus a paper whose physical field enters as \(\beta h\) has physical field \(h/\beta_c\) in this notation. The original nearest-neighbor critical model has
\[
 0<m(h)\le1\quad(h>0),\qquad m(0):=0,\qquad
 \lim_{h\downarrow0}m(h)=0.
 \tag{MS10.2}
\]
Only qualitative continuity is adopted from Aizenman--Duminil-Copin--Sidoravicius; no modulus or magnetic critical exponent is assumed. Finite plus-boundary GHS and passage at each fixed positive field show that \(m\) is increasing and concave on \([0,\infty)\). In particular,
\[
 h\longmapsto m(h)/h\text{ is nonincreasing},\qquad
 m(ch)\le c m(h)\quad(c\ge1).
 \tag{MS10.3}
\]
No inequality for a pressure is differentiated in this argument.

Let \(w\ge0\) be nonzero and in \(\ell^1(\mathbb Z^3)\). Set
\[
 M=\sum_xw_x\sigma_x,\qquad W=\sum_xw_x,
 \qquad A=\|w\|_\infty>0,\qquad V=\langle M^2\rangle_{\beta_c}^{\mathrm f}>0,
\]
\[
 q=V/W^2,\qquad a=AW/V.
 \tag{MS10.4}
\]
Both \(q\) and \(a\) are unchanged when all weights are multiplied by the same positive constant. They have different meanings: \(q^{-1/2}=W/\sqrt V\) is the normalized microscopic saturation scale; \(a\) is the homogeneous bare field corresponding to the normalized source amplitude \(W/\sqrt V\).

For a finite induced set \(S\subset\mathbb Z^3\), let the spins have the ordinary **free, zero-field** nearest-neighbor Ising law on \(S\), at the same \(\beta_c\), and write
\[
 M_S=\sum_{x\in S}w_x\sigma_x,\quad v_S=\langle M_S^2\rangle_S,
 \quad r_S=v_S/V,
 \quad \delta_S=\frac{3v_S^2-\langle M_S^4\rangle_S}{2v_S^2}.
 \tag{MS10.5}
\]
We consider only \(r_S\ge\eta\), for a fixed \(0<\eta\le1\). This ensures \(v_S>0\). GKS gives \(r_S\le1\). All estimates also apply to the **original full-source law**, with \(r=1\) and \(v=V\), by the fixed-source passage given below. For finite \(S\), the bound \(r_S\ge\eta\) is a premise about that actual patch; it is not asserted for arbitrary shapes or prescribed depths.

The real response with the original deterministic denominator is
\[
 L_S(u)=\langle e^{uM_S/\sqrt V}\rangle_S,\qquad
 \mathcal M_S(u)=(\log L_S)'(u).
 \tag{MS10.6}
\]
If \(h>0\) is the peak-field parameter of the full source, then
\[
 u=h\sqrt V/A,\qquad h_x=uw_x/\sqrt V=h w_x/A.
 \tag{MS10.7}
\]
In particular \(h\) and \(u\) are not interchangeable in a growing-source limit.

## 2. Retained finite-source facts, with their limit order

The positive-source Lee--Yang theorem and boundedness give
\[
 L_S(u)=\prod_j(1+\lambda_j u^2),\qquad
 \lambda_j>0,\qquad
 \sum_j\lambda_j=r/2,\qquad
 6\sum_j\lambda_j^2=r^2\delta_S.
 \tag{MS10.8}
\]
The positive imaginary zeros are counted with multiplicity. If \(iy_j\) is a zero for the raw parameter in \(\langle e^{zM_S}\rangle_S\), then
\[
 \lambda_j=(Vy_j^2)^{-1},\qquad
 \rho_j=\sqrt{v_S}\,y_j,\qquad \lambda_j=r/\rho_j^2.
 \tag{MS10.9}
\]
The \(\rho_j\) are the zeros in the patch's **own** variance normalization. The first one is \(\rho_{1,S}=\min_j\rho_j\).

Here is the required scope of the product. In a finite graph, zero weights on spectator sites are first replaced by positive weights and then sent to zero. Hurwitz applies in the open half-planes, since the limit is positive on the real axis. For a finite source in the original free state, exhaust finite free outer volumes with the source fixed. Its boundedness gives locally uniform convergence of the entire moment-generating functions. For an \(\ell^1\) source, exhaust the source afterward; its deterministic \(\ell^1\) tail gives the same convergence. At every fixed final source, \(|M|\le W\), so its raw moment-generating function has exponential type at most \(W\). Pairing the imaginary zeros in Hadamard factorization leaves no quadratic Gaussian factor. Evenness removes the linear factor and the value at zero fixes the constant. A nonconstant bounded positive-source variable must have a zero. Expansion of the product logarithm gives (MS10.8). This is the standard finite-source argument, also written out in B15 MR8; it is not a claim about an unspecified scaling limit.

The normalized zero measure
\[
 \mu_S=2\sum_j\rho_j^{-2}\,\delta_{\rho_j}
 \tag{MS10.10}
\]
is a probability measure on \((0,\infty)\). It is a variance-weighted measure, not unweighted zero counting. The exact response is
\[
 \frac{\mathcal M_S(u)}{r u}
 =\int\frac{\rho^2}{\rho^2+r u^2}\,d\mu_S(\rho),
 \qquad
 \int\rho^{-2}\,d\mu_S(\rho)=\delta_S/3.
 \tag{MS10.11}
\]
Jensen applied to the convex function \(x\mapsto(1+r u^2x)^{-1}\) gives
\[
 \frac{\mathcal M_S(u)}u
 \ge\frac{r}{1+r u^2\delta_S/3}.
 \tag{MS10.12}
\]
This is exactly the old all-amplitude inequality, after changing normalizers. Its integral is finite by (MS10.8); finite Cauchy--Schwarz sums followed by a limit give the same result. Also \(0<\delta_S\le1\): positivity follows from (MS10.8), and the upper bound follows from \(\langle M_S^4\rangle_S\ge v_S^2\).

The actual homogeneous-field upper bound is
\[
 0\le\mathcal M_S(u)
 \le\frac W{\sqrt V}\,m(Au/\sqrt V).
 \tag{MS10.13}
\]
To prove it, first raise each nonnegative source field to the common bound \(Au/\sqrt V\). GKS then permits adding the missing vertices and ferromagnetic edges to a finite enclosing graph. Replace free by plus boundary and exhaust that graph at the fixed positive field. Each original site mean is at most \(m(Au/\sqrt V)\); the source sum is at most \(W\). For the full-source law, perform the same comparison before the fixed-source outer-volume and source-tail passages. The random law, if any, that produces \(S\) is unchanged. This proof uses actual tilted spin means, not derivatives of an ordered pressure bound.

## 3. Optimize the genuine magnetic curve

Define
\[
 E(h)=a\,\frac{m(h)}h,\qquad u(h)=h\sqrt V/A.
 \tag{MS10.14}
\]
Then (MS10.13) reads \(\mathcal M_S(u(h))/u(h)\le E(h)\).

**Theorem MS10-A.** For every \(h>0\) such that \(E(h)<r\),
\[
 \delta_S\ge\frac{3(r-E(h))}{r E(h)u(h)^2},
 \qquad
 \rho_{1,S}^2\le\frac{r E(h)u(h)^2}{r-E(h)}.
 \tag{MS10.15}
\]
Uniformly over every actual patch with \(r\ge\eta\), put
\[
 \mathcal B_\eta(w)^2
 =\inf_{\substack{h>0\\E(h)<\eta}}
     \frac{\eta E(h)u(h)^2}{\eta-E(h)}.
 \tag{MS10.16}
\]
The admissible set is nonempty, since \(m(h)\le1\). Whenever the retained-patch class is nonempty, \(3\le\mathcal B_\eta(w)^2<\infty\), and
\[
 \boxed{\quad
 \rho_{1,S}^2\le\mathcal B_\eta(w)^2,
 \qquad \delta_S\ge3/\mathcal B_\eta(w)^2.
 \quad}
 \tag{MS10.17}
\]

**Proof.** Combine (MS10.12) with \(\mathcal M_S(u)/u\le E\) and solve for \(\delta_S\). In (MS10.11), every \(\rho\ge\rho_{1,S}\); its increasing kernel is therefore at least \(\rho_{1,S}^2/(\rho_{1,S}^2+r u^2)\). Solving the resulting inequality gives the second part of (MS10.15). For fixed \(E<\eta\), \(r/(r-E)\) decreases with \(r\), so the displayed first-zero upper bound is at most its value at \(\eta\), and its reciprocal deficit bound is at least the corresponding value. Take the infimum. Positivity and the lower bound \(\mathcal B_\eta^2\ge3\) follow from any retained patch and \(\delta_S\le1\); no existence of a minimizing field is required. The full-source law gives a retained object for every \(\eta\le1\) if it is included in the class. \(\square\)

This keeps the actual function \(h\mapsto m(h)/h\) throughout the optimization. Replacing it immediately by \(m(a)\) can lose a power of the source scale, as shown below.

The same argument controls a zero quantile. For all \(R,u>0\),
\[
 \mu_S((R,\infty))
 \le\left(1+\frac{r u^2}{R^2}\right)
            \frac{\mathcal M_S(u)}{r u}.
 \tag{MS10.18}
\]
Indeed the kernel in (MS10.11) is at least \(R^2/(R^2+r u^2)\) on this tail. This statement concerns the full zero measure, including all multiplicities.

## 4. A canonical crossover and a one-value modulus

At the original critical point, susceptibility divergence implies
\[
 \lim_{h\downarrow0}m(h)/h=\infty.
 \tag{MS10.19}
\]
For completeness, in any fixed finite free box containing zero, the derivative at zero of its center mean is its finite susceptibility. Its positive-field mean is at most \(m(h)\). Divide by \(h\), send \(h\downarrow0\), and then exhaust the box. GKS and monotone convergence give the infinite critical susceptibility, which diverges. No differentiation of the infinite-volume curve at zero is needed.

For \(a>0\), define the first crossover field
\[
 h_\eta(a)=\inf\{h>0:a m(h)/h\le\eta/2\}.
 \tag{MS10.20}
\]
Concavity, continuity at positive field, (MS10.19), and \(m(h)\le1\) give
\[
 0<h_\eta(a)<\infty,\qquad
 a m(h_\eta(a))/h_\eta(a)=\eta/2.
 \tag{MS10.21}
\]
Flat intervals would not affect this definition or equality. Define
\[
 \Lambda_\eta(w)=\eta\,\frac V{A^2}\,h_\eta(a)^2.
 \tag{MS10.22}
\]
Taking this field in Theorem MS10-A and in (MS10.18) gives
\[
 \boxed{\quad
 \mathcal B_\eta(w)^2\le\Lambda_\eta(w),\qquad
 \rho_{1,S}^2\le\Lambda_\eta(w),\qquad
 \delta_S\ge3/\Lambda_\eta(w),\qquad
 \mu_S\big((0,\sqrt{2\Lambda_\eta(w)}]\big)\ge\tfrac14 .
 \quad}
 \tag{MS10.23}
\]
For the last inequality, \(E=\eta/2\), \(R^2=2\eta u^2\), and \(r\ge\eta\) make the right side of (MS10.18) at most \(\eta/(2r)+1/4\le3/4\). The zero measure uses the patch's own variance, even though the chosen field uses the original \(V\).

Let \(m_0=m(a)\). If \(m_0\le\eta/2\), then the test field \(h_*=2a m_0/\eta\) is at most \(a\), and monotonicity of \(m\) gives \(E(h_*)\le\eta/2\). Consequently,
\[
 h_\eta(a)\le\frac{2a m_0}{\eta},\qquad
 \Lambda_\eta(w)\le\frac{4m_0^2}{\eta q},
\]
\[
 \boxed{\quad
 \delta_S\ge\frac{3\eta q}{4m(a)^2},\qquad
 \rho_{1,S}\le\frac{2m(a)}{\sqrt{\eta q}},\qquad
 \mu_S\!\left((0,\frac{2\sqrt2 m(a)}{\sqrt{\eta q}}]\right)\ge\tfrac14.
 \quad}
 \tag{MS10.24}
\]
This improves the explicit constant that would follow from the coarser cubic response remainder, but the underlying Jensen inequality is the already retained one.

As \(a\downarrow0\), (MS10.21) and \(h_\eta(a)\le2a/\eta\) show that
\[
 h_\eta(a)\longrightarrow0,\qquad
 \frac{h_\eta(a)}a=\frac{2m(h_\eta(a))}{\eta}\longrightarrow0,
 \qquad q\Lambda_\eta(w)=\eta\big(h_\eta(a)/a\big)^2\longrightarrow0.
 \tag{MS10.25}
\]
It follows that \(\delta_S/q\to\infty\) uniformly over retained patches and \(\sqrt q\,\rho_{1,S}\to0\). The former qualitative amplification is already the assertion of B15 MR; the actual crossover and the quantitative simultaneous zero certificate are retained here.

## 5. The whole zero measure contracts at the saturation scale

**Theorem MS10-B.** For every \(s>0\), every nonzero source as above, and every retained actual patch,
\[
 \boxed{\quad
 \mu_S\{\rho:\sqrt q\,\rho>s\}
 \le\min\left\{1,\frac{2}{s\sqrt\eta}
                     m\!\left(\frac{a s}{\sqrt\eta}\right)\right\}.
 \quad}
 \tag{MS10.26}
\]
Hence along any sources with \(a\to0\), the measures of \(\sqrt q\,\rho\) converge uniformly over \(r\ge\eta\) to a unit atom at zero. More strongly, for every fixed \(0<p<1\),
\[
 \sup_{S:r_S\ge\eta}\int(\sqrt q\,\rho)^p\,d\mu_S(\rho)
       \longrightarrow0.
 \tag{MS10.27}
\]
These are statements about zero measures of the actual finite Ising laws. They do not postulate a Lee--Yang property for a conditional expectation or for an arbitrary mixture of patches.

**Proof.** Set \(R=s/\sqrt q\) and \(u=R/\sqrt r\) in (MS10.18). The kernel factor is two. By (MS10.13),
\[
 \mu_S((R,\infty))
 \le\frac{2W}{R\sqrt{v_S}}m(AR/\sqrt{v_S})
 =\frac{2}{s\sqrt r}m(as/\sqrt r)
 \le\frac{2}{s\sqrt\eta}m(as/\sqrt\eta).
\]
This proves (MS10.26). The tail bound tends to zero for each fixed \(s>0\). It is also at most \(\min\{1,2/(s\sqrt\eta)\}\). Integrating the tail against \(p s^{p-1}\,ds\) proves (MS10.27) by dominated convergence; the small endpoint uses \(p>0\), and the large endpoint uses \(p<1\). This proof is uniform over the whole retained-patch class. \(\square\)

An explicit modulus follows from only one value of \(m\). If \(m_0=m(a)\le\eta/2\), then
\[
 \boxed{\quad
 \sup_{S:r_S\ge\eta}\int(\sqrt q\,\rho)^p\,d\mu_S(\rho)
 \le\frac{2^p\eta^{-p/2}m_0^p
             +2\eta^{-1+p/2}m_0^{1-p}}{1-p},
 \qquad 0<p<1.
 \quad}
 \tag{MS10.28}
\]
To verify the constants, for \(0<s\le\sqrt\eta\) the tail is at most
\(\min\{1,\ell/s\}\), with \(\ell=2m_0/\sqrt\eta\le\sqrt\eta\).
For \(s\ge\sqrt\eta\), concavity in (MS10.3) and \(m\le1\) bound it by
\(\min\{M_0,C_0/s\}\), where \(M_0=2m_0/\eta\) and \(C_0=2/\sqrt\eta\).
The two tail integrals are at most
\(\ell^p/(1-p)\) and \(C_0^pM_0^{1-p}/(1-p)\), respectively. Their sum is (MS10.28).

The existence of fractional zero sums and their Mellin representation is not new. In particular, unit 3.3.8's [PL13--PL15](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pressure-mellin-flow-batch-06.md) gives that finite-source identity, with its exponent replaced by \(2-p\) for the sums in (MS10.27). Its PL27--PL28a then concerns a thermodynamic density, with a possibly infinite endpoint integral. The proof here instead bounds every retained patch directly by the actual magnetic curve and pays both tail endpoints explicitly. It uses neither a center average nor a finite thermodynamic Mellin integral.

## 6. Consequences and the still unpaid scale

For the original fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), take \(w_{N,x}=f(x/N)\), at every sufficiently large **real** \(N\). Write \(\chi_N=\sum_{\|x\|_\infty\le N}\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\). The previously retained source comparison and infrared bound give
\[
 A_N\asymp_f1,\quad W_N\asymp_fN^3,\quad
 V_N\asymp_fN^3\chi_N,\quad
 \chi_N\to\infty,\quad \chi_N\le C N^2.
 \tag{MS10.29}
\]
Thus
\[
 a_N\asymp_f\chi_N^{-1}\to0,\qquad
 q_N\asymp_f\chi_N/N^3\to0.
 \tag{MS10.30}
\]
Theorems MS10-A and MS10-B therefore hold uniformly for all actual finite free patches with \(v_{S,N}\ge\eta V_N\), as well as for the full fixed source. In particular, every fixed fractional moment in (MS10.27) tends to zero, with (MS10.28) giving an explicit original-model modulus. A field evaluated on a random patch may depend on its realized variance, but neither its zero-field law nor the outer law generating that patch is changed.

The result \(\sqrt{q_N}\rho_{1,S,N}\to0\) is a smaller scale than the microscopic saturation bound. Since \(q_N\to0\), it does **not** imply \(\rho_{1,S,N}=O(1)\). The full zero-measure contraction in (MS10.27) has the same limitation. A bounded \(\Lambda_\eta(w_N)\), or a bounded optimized \(\mathcal B_\eta(w_N)^2\), would give a positive fixed fourth deficit. This is still an independent original-model requirement.

A direct sufficient input, at a fixed normalized original-source amplitude \(t_0>0\), is
\[
 \frac{W_N}{t_0\sqrt{V_N}}
       m\!\left(\frac{A_Nt_0}{\sqrt{V_N}}\right)\le\eta/2.
 \tag{MS10.31}
\]
It is a bound on the actual magnetic curve at a specified **vanishing bare field**. It would give \(\delta_{S,N}\ge3/(\eta t_0^2)\) and \(\rho_{1,S,N}^2\le\eta t_0^2\). Qualitative continuity alone does not establish (MS10.31).

For a transparent conditional comparison, suppose additionally that
\(m(h)\le C h^\alpha\) near zero, with \(0<\alpha<1\). Then
\[
 h_\eta(a)\le(2Ca/\eta)^{1/(1-\alpha)},
\]
\[
 \Lambda_\eta(w)
 \le\left[
  2C\eta^{-(1+\alpha)/2}
  \frac{A^\alpha W}{V^{(1+\alpha)/2}}
 \right]^{2/(1-\alpha)}
 \tag{MS10.32}
\]
for small enough \(a\). This requires **both** an independently proved magnetic bound and the matching source-variance factor. Neither is replaced by a guessed exponent.

For example, under the entirely hypothetical matching powers
\(V_N\asymp N^{6-2\Delta}\) and
\(m(h)\asymp h^{\Delta/(3-\Delta)}\), with \(1/2<\Delta<1\),
the crossover has \(h_\eta(a_N)\asymp N^{-(3-\Delta)}\), and
\(\Lambda_\eta(w_N)\asymp1\). In contrast,
\[
 \frac{m(a_N)}{\sqrt{q_N}}
        \asymp N^{\Delta^2/(3-\Delta)}.
 \tag{MS10.33}
\]
So even those hypothetical matching powers would leave the one-value replacement (MS10.24) at a diverging normalized zero scale. The genuine optimization in (MS10.16) or (MS10.20) is materially better. This calculation is only algebra under the stated powers, not a proof of hyperscaling or of either exponent.

## 7. A genuine finite-Ising calibration with Gaussianization

This calibration concerns a different graph family with **couplings growing with its size**. It is not a counterexample to any claim about the original nearest-neighbor critical model on \(\mathbb Z^3\). It shows precisely that qualitative continuity of a uniform real-response majorant, \(a\to0\), and the new shrinking zero window do not by themselves force a fixed positive variance-normalized deficit.

For each integer \(L\ge2\), take \(B=L^2\) disjoint chains with \(k=L^2\) vertices each, every chain edge having coupling \(J=L^4\), and \(I=L^5\) independent isolated spins. Give every vertex source weight one. This is an ordinary finite zero-field pair ferromagnet, of maximum degree two. Its source total is
\[
 W_L=Bk+I=L^4(L+1),\qquad A_L=1.
 \tag{MS10.34}
\]
In the comparison law obtained by locking each chain, its magnetization is
\[
 M_L^*=k\sum_{j=1}^B\epsilon_j+\sum_{i=1}^I\epsilon_i',
 \tag{MS10.35}
\]
with all displayed signs independent and fair. Consequently,
\[
 V_L^*=Bk^2+I=L^5(L+1),\qquad
 a_L^*=1/L,\qquad q_L^*=\frac1{L^3(L+1)},
\]
\[
 \delta_L^*=\frac{Bk^4+I}{(Bk^2+I)^2}
           =\frac{L^{10}+L^5}{(L^6+L^5)^2}\asymp L^{-2}.
 \tag{MS10.36}
\]

All these asymptotics hold for the genuine finite-coupling law. To prove it without a simulation, use the exact zero-field chain representation: a root sign is fair and the independent bond products satisfy
\(\mathbb P(\sigma_i\sigma_{i+1}=-1)=(1-\tanh J)/2\le e^{-2J}\).
Couple every chain to its root sign, leaving the isolated spins unchanged. The coupling fails with probability at most
\[
 p_L\le B(k-1)e^{-2L^4}\le L^4e^{-2L^4}.
 \tag{MS10.37}
\]
Since both magnetizations are bounded by \(W_L\), the second- and fourth-moment errors are at most \(2W_L^2p_L\) and \(2W_L^4p_L\). These are smaller than every inverse power of \(L\), even after their required variance divisions. Thus \(V_L/V_L^*\to1\), \(a_L\sim L^{-1}\), \(q_L\sim L^{-4}\), and \(\delta_L\sim L^{-2}\).

There is a single uniform continuous real-response majorant for this family. Increasing chain couplings at nonnegative homogeneous field to their locked values gives, by GKS,
\[
 \frac{\langle M_L\rangle_h}{W_L}
 \le\frac{Bk\tanh(kh)+I\tanh h}{Bk+I}
 \le\tanh h+L^{-1}\min\{1,L^2h\}
 \le\tanh h+\sqrt h.
 \tag{MS10.38}
\]
The function \(F(h)=\min\{1,\tanh h+\sqrt h\}\), extended by \(F(0)=0\), is increasing, concave, and continuous at zero. It may replace \(m\) in all the scalar estimates of this note. For every induced subgraph, its positive total response is at most that of the full graph by GKS; hence the same \(W_LF(h)\) bound applies to every variance-retaining patch, with the full original \(W_L,V_L\) in the definitions. This is an actual response comparison. It is not a claim that any individual vertex has mean at most \(F(h)\).

Nevertheless the genuine variance-normalized law Gaussianizes. For the locked law,
\[
 \mathbb E e^{zM_L^*/\sqrt{V_L^*}}
  =\cosh(kz/\sqrt{V_L^*})^B
     \cosh(z/\sqrt{V_L^*})^I
       \longrightarrow e^{z^2/2}
 \tag{MS10.39}
\]
locally uniformly in \(z\in\mathbb C\). Indeed the largest argument is \(O(|z|/L)\), the sum of squared arguments is \(z^2\), and the sum of fourth powers is \(O(|z|^4/L^2)\). Use the analytic logarithm of \(\cosh\) near zero. The error in replacing the true law by the locked one on any fixed complex disk is at most \(2p_L\exp(CW_L/\sqrt{V_L^*})\); its exponent is \(-2L^4+O_C(L^2)\). The exponentially small variance correction is harmless under the same bound. This proves (MS10.39) with the true own variance as well. In particular every first normalized zero escapes fixed disks, and \(\delta_L\to0\), although \(\delta_L/q_L\asymp L^2\to\infty\).

The first-zero scale is in fact \(\rho_{1,L}\sim\pi L/2\). For a single chain, the moment-generating function of its magnetization divided by \(k\) converges locally uniformly to \(\cosh z\), by the same coupling. Zero exclusion on smaller disks and Rouché near \(i\pi/2\) give \(k y_{1,\mathrm{chain}}\to\pi/2\). The full graph is a product of these chain factors and isolated-spin factors. For large \(L\), the first zero therefore comes from a chain, and \(\sqrt{V_L}/k\sim L\). Theorem MS10-B simultaneously gives
\(\int(\sqrt{q_L}\rho)^p\,d\mu_L\to0\) for every \(0<p<1\).

Finally \(F(h)\sim\sqrt h\) at zero. With \(a_L\sim L^{-1}\), its crossover has \(h_\eta(a_L)\asymp L^{-2}\), so \(\Lambda_\eta\asymp L^2\), of the same order as the actual first-zero square. The one-value proxy \(F(a_L)/\sqrt{q_L}\asymp L^{3/2}\) is weaker. The crossover computation has detected a real normalized scale, but that scale diverges.

## 8. Sources and remaining work

The source acquisition and exact read domains are recorded in [the batch handoff](../msg/magnetic-scale-10.md). The adopted new external input is only the already established critical continuity statement, with its field convention checked at the original paper. The present search did not supply an additional quantitative upper modulus for the original three-dimensional magnetic curve. A 2025 discussion of magnetization density uses conditional higher-dimensional scaling assumptions; a quantitative nonamenable-graph theorem has a hypothesis absent from \(\mathbb Z^3\). Neither is imported as a three-dimensional amplitude theorem.

All fixed-source outer-volume passages precede the growing-source limit. The raw fields in (MS10.20) go to zero; their normalized amplitudes need not stay bounded. No raw first-zero order under added bonds is used. No claim is made about signed sources, multivariate zero stability of an auxiliary mixture, or differentiating an ordered pressure comparison. A fixed normalized magnetic loss such as (MS10.31), or independent control of the optimized crossover scale, remains the required positive-amplitude input. The other quantifiers of the complete conformal-limit problem remain open as well.
