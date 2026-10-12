# A conditional wired-boundary rate from a critical two-point envelope

**Own unit 3.3.7; candidate 021; author manuscript, complete noncontributor review pending.**

This manuscript concerns the original nearest-neighbor Ising model on \(\mathbb Z^3\). It gives a conditional upper bound for its finite-cube plus-boundary magnetization and then pays an explicitly growing observable cost on a sufficiently large polynomial buffer. Its only unproved model input is the stated critical two-point upper envelope. A useful power is obtained only when the available envelope exponent satisfies \(9/14<\Delta<3/4\). The original non-Gaussian full conformal scaling-limit target remains **OPEN**.

The frozen DBM020 manuscript is unchanged. DBM is used only for the final application to membership boundary conditions. Root proposed the question and scope, and peer032 supplied the conditional derivation and this text; both are contributors. The source readings below are bounded theorem/intake readings, not complete new reviews of all cited papers or the current main research manuscript.

## 1. Original model, field convention and conditional statement

For a finite induced subgraph \(V\subset\mathbb Z^3\), let
\[
 \langle F\rangle^f_{V,\beta,\mathbf u}
 =\frac{\sum_{\sigma\in\{\pm1\}^{V}}F(\sigma)
  \exp\{\beta\!\sum_{\{x,y\}\subset V:x\sim y}\sigma_x\sigma_y
                    +\sum_{x\in V}u_x\sigma_x\}}
 {\sum_{\sigma\in\{\pm1\}^{V}}
  \exp\{\beta\!\sum_{\{x,y\}\subset V:x\sim y}\sigma_x\sigma_y
                    +\sum_{x\in V}u_x\sigma_x\}}.
 \tag{CWB1}
\]
Each unordered nearest-neighbor edge is counted once. In the ordered-pair convention \(\frac\beta2\sum_{x,y}J_{xy}\sigma_x\sigma_y\), this is \(J_{xy}=1\) for nearest neighbors and zero otherwise, with \(|J|:=\sum_yJ_{0y}=6\). The uniform field \(u_x=u\) is dimensionless: it is the coefficient in the exponent. In AF's notation it is \(u=\beta h\), not the physical field \(h\) itself. All temperature derivatives below keep \(u\) fixed; at \(u=0\) this distinction causes no additional term.

Let \(\beta_c\in(0,\infty)\) be this original model's critical inverse temperature. Write
\[
 G_\beta(x)=\langle\sigma_0\sigma_x\rangle^f_{\mathbb Z^3,\beta,0},\qquad
 \chi(\beta)=\sum_xG_\beta(x),\qquad
 B(\beta)=\sum_xG_\beta(x)^2,\qquad
 m(\beta,u)=\lim_{V\uparrow\mathbb Z^3}\langle\sigma_0\rangle^f_{V,\beta,u}.
 \tag{CWB2}
\]
Here \(B\) is the untruncated, zero-field bubble at the displayed \(\beta\). It is neither a positive-field truncated bubble nor a doubled-coupling hidden-domain quantity. We use \(m(\beta,u)\) for \(u>0\); the zero-field spontaneous magnetization is separately denoted \(m^+(\beta,0)\), with the plus-state or \(u\downarrow0\) convention. For \(\beta<\beta_c\), the original zero-field state is unique and \(\chi\) is finite. At criticality the already established original-model uniqueness identifies \(G_{\beta_c}\) with the two-point function of the physical state \(\mu\) used in DBM. No new proof of that uniqueness is claimed here.

The single conditional input is
\[
 E_\Delta:\qquad
 0\le G_{\beta_c}(x)\le C_E(1+\|x\|_\infty)^{-2\Delta}
 \quad(x\in\mathbb Z^3),\qquad \frac12<\Delta<\frac34.
 \tag{CWB3}
\]
Changing a lattice norm only changes \(C_E\). This is a one-sided envelope, not an assertion of an exact critical exponent, two-sided asymptotics or a field normalization theorem. If only an envelope with a smaller \(\Delta\) is known or hypothesized, it cannot be upgraded to one with a larger \(\Delta\) in order to use the conclusion below.

Let \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\), for integer \(R\ge2\), and define
\[
 M(R)=m^+_{\Omega_R}(0)=\langle\sigma_0\rangle^+_{\Omega_R,\beta_c,0}.
 \tag{CWB4}
\]
The plus condition fixes all exterior spins at \(+1\) and retains every original edge crossing from \(\Omega_R\) to its exterior. Thus \(M(R)\) is the original wired one-arm quantity under the Edwards--Sokal representation with \(p=1-e^{-2\beta_c}\) and the exterior identified with a fixed plus ghost. The definition does not replace this finite wired law by an infinite-volume free arm event or by a model at \(2\beta_c\).

**Conditional conclusion.** Under CWB3, throughout a sufficiently small high-temperature neighborhood \(0<\beta_c-\beta<t_0\),
\[
 \chi(\beta)\le C(\beta_c-\beta)^{-s_\Delta},\qquad
 B(\beta)\le C(\beta_c-\beta)^{-\zeta_\Delta},\qquad
 s_\Delta=\frac{3-2\Delta}{2\Delta},\quad
 \zeta_\Delta=\frac{3-4\Delta}{2\Delta}.
 \tag{CWB5}
\]
If, in addition, the exponent already available in CWB3 lies in \((9/14,3/4)\), then for sufficiently small \(u>0\) and all integer \(R\ge2\),
\[
 m(\beta_c,u)\le C u^{e_\Delta},\qquad
 M(R)\le C\left(\frac{\log R}{R}\right)^{\kappa_\Delta},\qquad
 e_\Delta=\frac{14\Delta-9}{18\Delta-9},\quad
 \kappa_\Delta=\frac{e_\Delta}{2}\in(0,1/6).
 \tag{CWB6}
\]
Constants may depend on \(\Delta,C_E\) and the fixed original model, and may change between inequalities. They are independent of \(\beta,u,R\) in their stated ranges. No uniformity as \(\Delta\downarrow9/14\) is asserted. The constant and exponent symbols in AF's differential inequality are identified separately in Section 4.

## 2. The known critical input needed for the reverse integration

The sharpness and critical-susceptibility input is taken from Duminil-Copin--Tassion [DCT], Theorem 2.1, the finite-set criterion immediately following it, and Proposition 2.2. This is a theorem about the original transitive ferromagnet and is available in dimension three. The same theorem supplies finite susceptibility below \(\beta_c\), together with the spontaneous-magnetization lower bound needed by AF.

For completeness, the critical divergence needed here can be kept in the free state. For finite \(S\ni0\), set
\[
 \varphi_\beta(S)=\sum_{x\in S,\ y\notin S}
       \tanh(\beta J_{xy})
       \langle\sigma_0\sigma_x\rangle^f_{S,\beta,0}.
 \tag{CWB7}
\]
DCT proves that the supremum of inverse temperatures admitting some finite \(S\) with \(\varphi_\beta(S)<1\) equals \(\beta_c\). Finite-volume continuity therefore gives \(\varphi_{\beta_c}(S)\ge1\) for every finite \(S\ni0\): otherwise the strict inequality would persist slightly above \(\beta_c\).

Use the graph-distance balls \(L_n=\{x:\|x\|_1\le n\}\), which are distinct from the cubes \(\Omega_R\). Every nearest-neighbor edge crossing out of \(L_n\) has its inner endpoint in the shell \(\|x\|_1=n\). GKS domain monotonicity then gives
\[
 1\le\varphi_{\beta_c}(L_n)
 \le6\tanh(\beta_c)
       \sum_{\|x\|_1=n}G_{\beta_c}(x).
 \tag{CWB8}
\]
Summing the disjoint shells proves \(\chi(\beta_c)=\infty\). This is the finite-range free-state version of DCT's displayed proof of Proposition 2.2: its middle free correlation already dominates every finite-free correlation in CWB7, so the first plus correlation in that proof is not needed for this step.

The left limit in temperature must also be identified. If \(V_n\uparrow\mathbb Z^3\) is an increasing free exhaustion containing \(0,x\), GKS and finite-volume continuity show
\[
 \lim_{\beta\uparrow\beta_c}G_\beta(x)
 =\sup_{\beta<\beta_c}\sup_n
       \langle\sigma_0\sigma_x\rangle^f_{V_n,\beta,0}
 =\sup_n\sup_{\beta<\beta_c}
       \langle\sigma_0\sigma_x\rangle^f_{V_n,\beta,0}
 =G_{\beta_c}(x).
 \tag{CWB9}
\]
Monotone convergence in the nonnegative sum gives \(\chi(\beta)\uparrow\infty\) as \(\beta\uparrow\beta_c\). This fixes the terminal value in Section 4 without presuming a susceptibility power law or exchanging an uncontrolled joint limit.

DCT Theorem 2.1 also gives, for \(\beta>\beta_c\),
\[
 m^+(\beta,0)\ge
 \sqrt{\frac{\beta^2-\beta_c^2}{\beta^2}}
 \ge c(\beta-\beta_c)^{1/2}
 \quad\hbox{near }\beta_c.
 \tag{CWB10}
\]
This pays AF's assumption (1.6). Sharpness pays AF's separation of the finite-susceptibility and ordered regimes. The familiar small-positive-field lower bound \(m(\beta_c,u)\ge c u^{1/3}\), used below only for \(0<u<u_0\), is DCT Proposition 2.3 and AF (1.7). These are known theorem inputs, not extra unproved hypotheses added to CWB3. No assertion about arbitrarily large fields is needed.

## 3. The envelope bounds the bubble in terms of susceptibility

For \(\beta<\beta_c\), GKS gives \(0\le G_\beta\le G_{\beta_c}\). For an integer cutoff \(L\ge1\), split the bubble into a cube and its complement. Because \(4\Delta<3\), shell summation inside the cube, followed by one use of CWB3 outside, gives
\[
 \begin{aligned}
 B(\beta)
 &\le \sum_{\|x\|_\infty\le L}G_{\beta_c}(x)^2
       +\sup_{\|x\|_\infty>L}G_{\beta_c}(x)
          \sum_{\|x\|_\infty>L}G_\beta(x)\\
 &\le C L^{3-4\Delta}+C L^{-2\Delta}\chi(\beta).
 \end{aligned}
 \tag{CWB11}
\]
Here \(G_\beta(0)=1\), so \(\chi(\beta)\ge1\). Choose an integer \(L\) comparable to \(\chi(\beta)^{1/(3-2\Delta)}\); rounding changes only constants. Then
\[
 B(\beta)\le C\chi(\beta)^{b_\Delta},\qquad
 b_\Delta=\frac{3-4\Delta}{3-2\Delta}\in(0,1/2),\qquad
 1-b_\Delta=\frac{2\Delta}{3-2\Delta}.
 \tag{CWB12}
\]
No finite critical bubble is inferred. The upper envelope in CWB3, with \(\Delta<3/4\), does not by itself prove square summability at criticality; a divergent upper comparison sum also does not prove that the actual bubble diverges.

## 4. AF's exact Ising differential inequality and reverse integration

AF Appendix A records a susceptibility inequality of the form
\[
 \frac{d\chi}{d\beta}
 \ge\frac{|J|\chi^2}
 {c_1+c_2(\beta|J|)^{a_{\rm AF}}B(\beta)},
 \qquad c_1=1,\quad c_2=2,\quad a_{\rm AF}=1
 \quad\hbox{for Ising spins}.
 \tag{CWB13}
\]
The subscript distinguishes AF's exponent \(a_{\rm AF}\) from the mesh parameter \(a\) used later. The precise Ising form is also stated in AF (5.31), in the zero-field remark on printed pages 434--435:
\[
 \chi'(\beta)\ge
 \frac{|J|\chi(\beta)^2}{1+2\beta|J|B(\beta)}
 =\frac{6\chi(\beta)^2}{1+12\beta B(\beta)}.
 \tag{CWB14}
\]
This is the original temperature derivative with \(J\) fixed. It is a lower bound on the derivative. The sign and the \(\chi^2\) numerator are essential. The source attributes (5.31) to Aizenman--Graham; the present use is of the inequality recorded by AF, without claiming a new read of the Aizenman--Graham proof.

For source accuracy: Appendix A's tool-produced OCR of (A.4) alone loses part of the formula. The explicit Ising expression (5.31), whose text contains the numerator and denominator, together with the following Appendix A constant-identification sentence, is the readable cross-check used here. Screenshot calls supplied only text placeholders and do not count as visual verification. This correction is recorded in Section 9 and the handoff.

The inequality is used in its high-temperature finite-susceptibility regime and its usual thermodynamic-limit form. Shrink the working neighborhood so that \(\beta\in[\beta_c/2,\beta_c)\). Since \(B\ge1\), CWB12 and CWB14 yield a fixed \(c>0\) with
\[
 \chi'(\beta)\ge c\chi(\beta)^{2-b_\Delta}.
 \tag{CWB15}
\]
The locally differentiable high-temperature susceptibility, or the locally absolutely continuous integrated form of the same published inequality, suffices for the following integration. Put \(f(\beta)=\chi(\beta)^{-(1-b_\Delta)}\). Then
\[
 f'(\beta)
 =-(1-b_\Delta)\chi(\beta)^{-(2-b_\Delta)}\chi'(\beta)
 \le-c(1-b_\Delta).
 \tag{CWB16}
\]
For \(\beta<s<\beta_c\), integration gives
\[
 f(s)-f(\beta)\le-c(1-b_\Delta)(s-\beta).
 \tag{CWB17}
\]
By CWB9 and critical divergence, \(f(s)\to0\) as \(s\uparrow\beta_c\). Thus
\[
 f(\beta)\ge c(1-b_\Delta)(\beta_c-\beta),\qquad
 \chi(\beta)\le C(\beta_c-\beta)^{-1/(1-b_\Delta)}.
 \tag{CWB18}
\]
Substituting CWB18 into CWB12 gives CWB5, because
\(1/(1-b_\Delta)=s_\Delta\) and
\(b_\Delta/(1-b_\Delta)=\zeta_\Delta\).
The derivative lower bound therefore produces a susceptibility upper bound after integration toward the divergent endpoint. Reversing either displayed inequality would give the wrong conclusion.

This step does not use the infrared bound, Fourier-space Gaussian domination or density-of-states hypotheses employed elsewhere in AF Appendix A. CWB11--12 supply the bubble comparison directly from the conditional original-model envelope.

## 5. The AF positive-field criterion and its narrow range

The general Case 3 implication in AF (1.8), (1.10) and Section 2.3 is the following. For a translation-invariant ferromagnetic Ising model satisfying the sharpness and spontaneous-magnetization input just paid in Section 2, an upper bound
\[
 B(\beta_c-t)\le C t^{-\zeta},\qquad
 0<t<t_0,\qquad 0<\zeta<1/3
 \tag{CWB19}
\]
implies the actual one-sided small-field bound
\[
 m(\beta_c,u)\le C u^{(1-3\zeta)/(3-3\zeta)}.
 \tag{CWB20}
\]
The input is a bound along the zero-field high-temperature side. The output is along the critical isotherm in dimensionless field \(u=\beta_c h\). It is not merely an inequality between presumed critical exponents. No existence of a logarithmic-ratio exponent \(\delta\) is assumed. AF's general criterion has no separate requirement that the lattice dimension exceed four; the dimension restriction in its nearest-neighbor application enters through the bubble estimate available there.

Here is the concrete optimization behind CWB20, to retain the source's field and temperature accounting. AF (2.4), (2.10) and the region (2.1) give, at criticality and for a shift \(\tau>0\),
\[
 m_c(u)\le C\bigl(u+|J|m_c(u)\tau\bigr)^{1/3}\tau^{-\zeta},
 \qquad m_c(u):=m(\beta_c,u),
 \tag{CWB21}
\]
provided the shifted high-temperature point
\((t',u')=(\tau,u+|J|m_c(u)\tau)\) is in AF's region \(\mathcal R_1\). The symbol \(\tau\) is AF's optimization parameter \(A\), renamed to keep it separate from the observable amplitude \(A_a\) below. Near criticality that region contains \(0<t'<t_0\), \(0<u'\le c_0(t')^{3\zeta/2}\); constants can be reduced to remain in the strict region required by AF. The AF neighborhood can also be chosen inside \(\beta\ge\beta_c/2\), hence inside the \(\beta\ge\beta_c/24\) range of its underlying Theorem 5.7(b).

For \(0<\zeta<1/3\), set
\[
 \tau=\frac{3\zeta u}{|J|m_c(u)(1-3\zeta)},\qquad
 u'=\frac{u}{1-3\zeta}.
 \tag{CWB22}
\]
The small-field lower bound \(m_c(u)\ge c u^{1/3}\) implies \(\tau\le C u^{2/3}\to0\). Also \(m_c(u)\le1\) implies \(\tau\ge c u\). Consequently
\[
 \frac{u'}{\tau^{3\zeta/2}}
 \le C u^{1-3\zeta/2}\longrightarrow0.
 \tag{CWB23}
\]
Thus the shifted point is actually in the stated region for sufficiently small \(u\); no off-regime use of CWB21 is made. Substitution into CWB21 gives
\[
 m_c(u)\le C u^{1/3-\zeta}m_c(u)^\zeta,
 \qquad
 m_c(u)^{1-\zeta}\le C u^{1/3-\zeta},
 \tag{CWB24}
\]
which yields CWB20. The published AF differential and extrapolation results are adopted as theorem inputs; their complete random-current proof is not re-proved or claimed freshly reviewed here.

For CWB5's value \(\zeta=\zeta_\Delta\), elementary algebra gives
\[
 \zeta_\Delta<\frac13
 \quad\Longleftrightarrow\quad\Delta>\frac9{14},\qquad
 \frac{1-3\zeta_\Delta}{3-3\zeta_\Delta}
 =\frac{14\Delta-9}{18\Delta-9}=e_\Delta.
 \tag{CWB25}
\]
For \(1/2<\Delta\le9/14\), Sections 3--4 still give CWB5, but this AF criterion supplies no positive field power. Nothing in this argument establishes another bound for that range or proves that no other argument can do so. In particular this manuscript does not assert that the original model's true exponent belongs to the narrower window.

## 6. Finite original plus boundary: GHS interpolation and Ott's distance

Keep \(\beta=\beta_c\) and the finite induced graph \(V=\Omega_R\). Define its exterior plus field by
\[
 b_x=\beta_c\#\{y\notin\Omega_R:y\sim x\},\qquad
 \sum_{x\in\Omega_R}b_x=6\beta_c(2R+1)^2.
 \tag{CWB26}
\]
The count includes the separate crossing edges at an edge or corner of the cube. It is an identity for the original physical kernel in CWB1, not a boundary-field surrogate with a changed coupling. For uniform \(u>0\), GKS and that identity give
\[
 M(R)\le\langle\sigma_0\rangle^+_{\Omega_R,\beta_c,u}
      =\langle\sigma_0\rangle^f_{\Omega_R,\beta_c,u\mathbf1+\mathbf b}.
 \tag{CWB27}
\]
All measures in the interpolation below live on this same finite graph. Exact differentiation of its finite partition function yields
\[
 \langle\sigma_0\rangle^f_{u\mathbf1+\mathbf b}
 -\langle\sigma_0\rangle^f_{u\mathbf1}
 =\int_0^1\sum_xb_x\,
     \operatorname{Cov}^f_{u\mathbf1+t\mathbf b}(\sigma_0,\sigma_x)\,dt.
 \tag{CWB28}
\]
The graph and \(\beta_c\) are suppressed in these subscripts only. The finite-graph GHS theorem permits arbitrary nonnegative ferromagnetic pair couplings and arbitrary, nonuniform, nonnegative site fields. It states that the third spin cumulant is nonpositive; a precise readable statement is [CGN], Theorem 3.6, crediting Griffiths--Hurst--Sherman. Therefore
\[
 \partial_{v_k}\operatorname{Cov}_{\mathbf v}(\sigma_i,\sigma_j)
 =\langle\sigma_i\sigma_j\sigma_k\rangle_{\mathbf v}
 -\langle\sigma_i\rangle_{\mathbf v}\langle\sigma_j\sigma_k\rangle_{\mathbf v}
 -\langle\sigma_j\rangle_{\mathbf v}\langle\sigma_i\sigma_k\rangle_{\mathbf v}
 -\langle\sigma_k\rangle_{\mathbf v}\langle\sigma_i\sigma_j\rangle_{\mathbf v}
 +2\langle\sigma_i\rangle_{\mathbf v}
    \langle\sigma_j\rangle_{\mathbf v}\langle\sigma_k\rangle_{\mathbf v}
 \le0.
 \tag{CWB29}
\]
Repeated indices are permitted; in the two coincident-index cases the same sign also follows directly from the spin identity and GKS. Since every field in CWB28 is nonnegative and at least \(u\), integration of CWB29 gives
\(\operatorname{Cov}_{u\mathbf1+t\mathbf b}(\sigma_0,\sigma_x)
\le\operatorname{Cov}_{u\mathbf1}(\sigma_0,\sigma_x)\).
No infinite-volume derivative or statement restricted to uniform perturbations is being substituted for the needed finite inhomogeneous-field result.

Ott [Ott], Lemma 3.2, applies to this finite graph with uniform positive dimensionless field \(u\):
\[
 0\le\operatorname{Cov}^f_{\Omega_R,\beta_c,u}(\sigma_0,\sigma_x)
 \le\langle\sigma_0\sigma_x\rangle^f_{\Omega_R,\beta_c,u}
          \cosh(u)^{-d_{\Omega_R}(0,x)}
 \le\cosh(u)^{-d_{\Omega_R}(0,x)}.
 \tag{CWB30}
\]
Here \(d_{\Omega_R}\) is the graph distance in the induced physical cube, without the ghost vertex. Whenever \(b_x>0\), a shortest lattice path from \(0\) to \(x\) stays in the cube, and \(d_{\Omega_R}(0,x)=\|x\|_1\ge R\). The prefactor in Ott's formula is the positive-field, untruncated two-point function. It is bounded by one here. It is not replaced by the zero-field envelope CWB3.

The finite-graph scope can also be seen in Ott's proof: switching expresses the covariance-to-correlation ratio as the probability that the two-current source cluster avoids the field ghost. A source path in the physical graph forces at least its physical graph distance in vertices; Lemma A.1 bounds the chance of suppressing the corresponding ghost edges by the product of \(\cosh(u)^{-1}\) factors. The proof does not require dimension greater than four, an infrared estimate or an infinite-volume Ornstein--Zernike theorem.

Combining CWB26--30, and using GKS free-domain monotonicity to bound the finite uniform-field magnetization by \(m(\beta_c,u)\), proves the complete finite-boundary estimate
\[
 M(R)\le m(\beta_c,u)
       +6\beta_c(2R+1)^2\cosh(u)^{-R}.
 \tag{CWB31}
\]
The whole surface cost remains visible. The route is related to the warmup finite-boundary interpolation in [OneArm], Section 3.2.1; the estimate here is established directly for the original three-dimensional finite cube and uses only the stated finite-graph inputs.

## 7. Choice of the positive field and the wired power

For all sufficiently large \(R\), set
\[
 u_R=4\sqrt{\frac{\log R}{R}}\le1.
 \tag{CWB32}
\]
For \(0\le u\le1\), \(\cosh u\ge1+u^2/2\) and \(\log(1+v)\ge v/2\) for \(0\le v\le1/2\), so \(\log\cosh u\ge u^2/4\). Thus the second term of CWB31 is at most \(CR^2e^{-4\log R}=CR^{-2}\). CWB20 and CWB25 give
\[
 M(R)\le C\left(\frac{\log R}{R}\right)^{e_\Delta/2}+CR^{-2}
 \le C\left(\frac{\log R}{R}\right)^{\kappa_\Delta}.
 \tag{CWB33}
\]
Enlarging the constant handles the finitely many smaller integers \(R\ge2\). This proves CWB6. It is a conditional upper bound for the original wired quantity. No lower bound on a response, a covariance deficit or any other observable follows from its direction.

## 8. The complete growing-source cost and an explicit polynomial buffer

For a family of real bounded local physical observables \(F_a\), with finite supports \(I_a\), use the full single-spin flip amplitudes
\[
 \delta_iF_a=\sup_{\sigma,\sigma':\,\sigma_j=\sigma'_j\ (j\ne i)}
                    |F_a(\sigma)-F_a(\sigma')|,\qquad
 A_a=\sum_{i\in I_a}\delta_iF_a,\qquad
 K_a=\max\bigl(\{0\}\cup\{\|i\|_\infty:i\in I_a\}\bigr).
 \tag{CWB34}
\]
These amplitudes already include every normalization in the observable. Retain exactly the original fold, all-input membership specification \(\Gamma\) and all-deterministic-domain canonical transform \(T(F)(D)=\kappa_DF\) of frozen [DBM]. For integer \(r(a)\ge2\), choose \(R(a)\ge K_a+r(a)\). The translated cube \(i+\Omega_{r(a)}\) lies in \(\Omega_{R(a)}\) for every source site; original plus-boundary domain comparison gives \(m^+_{\Omega_{R(a)}}(i)\le M(r(a))\). DBM25 therefore yields
\[
 \begin{aligned}
 \sup_{\eta\subset H\setminus H_{R(a)}}
  |\Gamma_{H_{R(a)}}T(F_a)(\eta)-\mu(F_a)|
 &\le A_aM(r(a))\\
 &\le C A_a\left(\frac{\log r(a)}{r(a)}\right)^{\kappa_\Delta}.
 \end{aligned}
 \tag{CWB35}
\]
The supremum is over every complete exterior membership input, as in DBM; no typical-domain or absolute-continuity condition is added. DBM already pays the fact that \(T(F_a)\) can be nonlocal as a function of membership. The physical observable remains local at each fixed \(a\). This statement does not extend the argument to an arbitrary infinite-source physical observable.

The corresponding membership-cylinder amplitude is \(2\sum_x\delta_x^Dg_a\). For total variation on a growing finite membership set \(S_a\), the estimate is \(\min\{1,2|S_a|M(r(a))\}\). These are the full DBM factors; they have not been dropped in passing to a rate.

More generally, if \(A_a\le C_A a^{-q}\), for a fixed \(q\ge0\), choose \(r(a)=\lceil a^{-p}\rceil\). Then
\[
 A_aM(r(a))
 \le C a^{p\kappa_\Delta-q}|\log a|^{\kappa_\Delta}
 \longrightarrow0\quad\hbox{provided }p\kappa_\Delta>q.
 \tag{CWB36}
\]
For a fixed observable with bounded total amplitude, any fixed \(p>0\) suffices under the narrow-window hypothesis. Without that conditional rate, DBM retains its original nonquantitative fixed-support convergence and deterministic diagonal-buffer choice.

For the stated normalized-source example, take real bounded compactly supported \(f\) and, for \(0<a<1\),
\[
 F_a(\sigma)=a^{3-\Delta}\sum_{i\in\mathbb Z^3}f(ai)\sigma_i,
 \qquad
 A_a=2a^{3-\Delta}\sum_i|f(ai)|\le C_f a^{-\Delta},
 \qquad K_a=O(a^{-1}).
 \tag{CWB37}
\]
The sum is finite at every \(a\), and this calculation asserts no scaling limit for \(F_a\). CWB36 now pays the source whenever
\[
 p>\frac{\Delta}{\kappa_\Delta}
 =\frac{\Delta(36\Delta-18)}{14\Delta-9}.
 \tag{CWB38}
\]
For an exact illustrative choice, if the unproved envelope is available with \(\Delta=7/10\), then \(e_\Delta=2/9\), \(\kappa_\Delta=1/9\), and \(p=7\) gives an upper error \(C a^{7/90}|\log a|^{1/9}\to0\). This is an example within the hypothesis, not a claim about the original model's true exponent.

Since \(\kappa_\Delta<1/6<\Delta\), substituting a buffer comparable to \(a^{-1}\) into the displayed upper estimate does not pay \(a^{-\Delta}\). An upper estimate that fails to tend to zero does not prove the true error fails to tend to zero. The sufficient exponents in CWB38 have \(p>1\), so their physical buffer \(a r(a)\) diverges. Consequently this manuscript proves neither a fixed positive macroscopic-buffer statement nor a source-scale \(r(a)=O(a^{-1})\) result.

## 9. Primary sources and actual bounded read scope

The following are theorem sources and exact access locations. The handoff records additional intake and identity details. All webpage/PDF line ranges refer to the web tool's text extraction for the named URL; they are not repository line numbers or a claim to have read unseen pages.

- **[AF]** M. Aizenman and R. Fernández, *On the Critical Behavior of the Magnetization in High-Dimensional Ising Models*, Journal of Statistical Physics 44 (1986), 393--454. Author-hosted PDF: <https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf>. Actual mathematical text read: Sections 1--2, extracted lines 0--373, printed pp. 393--404; Appendix A, lines 1627--1755, printed pp. 441--445; the zero-field remark (5.31), lines 1406--1417, printed pp. 434--435, and the adjacent Theorem 5.7(b) range at lines 1418--1425. The inputs adopted here are the Ising inequality (5.31)/(A.4), its stated constants, and the general Case 3 criterion with the optimization (2.10)--(2.15). The complete Sections 3--5 proof and complete Appendix B were not freshly reviewed.
- **[DCT]** H. Duminil-Copin and V. Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*. The actually read author PDF is dated January 20, 2018: <https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf>. Ising text read: lines 564--718, comprising the setup, Theorem 2.1, finite-set criterion, Proposition 2.2 with its proof, Proposition 2.3, and the GKS domain inequality (2.1); also the GHS-related text at 861--897. The arXiv record is <https://arxiv.org/abs/1502.03050>. No byte identity between this author PDF and an arXiv version is asserted, and the full paper proof was not audited here.
- **[Ott]** S. Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*, author-archive copy identifying arXiv:1810.06869v2, June 26, 2019: <https://access.archive-ouverte.unige.ch/access/metadata/4dc020f1-5013-4b74-8676-aa39ef7e9dc0/download>. Actual text read: model and Theorem 1.2, lines 13--113; complete Section 3, lines 625--683, printed pp. 9--10; complete Lemma A.1, lines 2166--2188, printed p. 26. The finite-graph Lemma 3.2 and its proof are the adopted input; the paper's Ornstein--Zernike results are not adopted.
- **[CGN]** F. Camia, C. Garban and C. M. Newman, *Planar Ising magnetization field I. Uniqueness of the critical scaling limit*, arXiv:1205.6610v5: <https://arxiv.org/html/1205.6610v5>. Actual theorem read: Theorem 3.6 and Corollary 3.7, HTML lines 622--636; the same finite-graph statements in PDF text lines 1815--1844, printed p. 27, <https://arxiv.org/pdf/1205.6610>. Only its explicit general finite-graph GHS statement is used. No two-dimensional scaling, RSW, exponent or boundary-rate theorem is transferred to dimension three. The classical GHS theorem remains credited to Griffiths, Hurst and Sherman, DOI <https://doi.org/10.1063/1.1665211>; the original 1970 paper's formula/proof was not directly accessed in this intake.
- **[OneArm]** D. van Engelenburg, C. Garban, R. Panis and F. Severo, *One-arm exponents of the high-dimensional Ising model*, arXiv:2510.23423v2, December 16, 2025: <https://arxiv.org/html/2510.23423v2>. Actual relevant text read: the original finite wired-law setup, lines 154--206; the three-dimensional discussion and Theorem 1.12 vicinity, 283--291; Theorems 2.20--2.21, 647--659; and the finite-boundary warmup in Section 3.2.1, 684--747. This supplies context and the interpolation ancestry, not an unconditional three-dimensional polynomial upper bound. Its dimension-specific upper results and its one-arm lower bounds retain their original directions and dimensions. Its statement that a three-dimensional polynomial upper was open in that 2025 text is not treated as a global literature-absence certificate in 2026.
- **[DBM]** Own frozen *Disagreement boundary mixing*, [disagreement-boundary-mixing.md](disagreement-boundary-mixing.md), blob **356f53cf271bab7dc9dbcc1564ef5130f8f5ac6c**. This author previously actually read all 298 LF, and freshly reread lines 235--298 for the application above. DBM8 and DBM25 are used at their reviewed original scopes. Existing source-author or reviewer roles do not constitute review of the present candidate.

**Correction of screenshot claims.** Requests were made for AF PDF page indices 3, 10, 11 and 48, DCT indices 8 and 10, and Ott index 26. The returned screenshot content was only a text block containing `<<ImageDisplayed>>`; a direct content-type inspection confirmed no image block, no image bytes and no structured image result. Earlier oral/intake descriptions of these requests as visual formula reading are withdrawn. There is **zero completed pixel/visual read** from these requests. The proof and citations above rely on actually returned readable text, in particular AF's second explicit Ising formula (5.31), and do not use a placeholder as an inspected formula.

A modern cross-check proposed by root, Kamijima--Sakai, arXiv:2501.06592, was inspected only in a bounded way and is **not a theorem premise here**. Its Section 2 bubble is a critical limsup; its displayed susceptibility lower bound also contains a correction factor absent from CWB14. Setting the transverse field to zero does not make the cited displayed statement identical to CWB14 or directly supply a bound in terms of our pointwise \(B(\beta)\). No pointwise variant was silently inferred from an unread proof. Details are in the handoff.

## 10. Formation and remaining original gap

This conditional implication gives a polynomial way to make the DBM upper mixing cost vanish for the stated narrow class of envelope hypotheses and a sufficiently large buffer. It does not prove \(E_\Delta\), enlarge its exponent range, identify the original critical exponent, establish a fixed pure-power normalization or produce a fixed macroscopic buffer. A small upper bound for boundary influence is not a positive lower bound for the normalized macroscopic response required by the non-Gaussianity route.

No positive response floor, fourth deficit, Gaussian exclusion, full-real-mesh field or moment limit, conformal covariance, OS/clustering statement or complete original target has been obtained here. The original nearest-neighbor critical three-dimensional non-Gaussian full conformal scaling-limit problem remains **OPEN**.

Root contributed the question, interface and scope requirements, the modern-source lead and the correction requiring actual screenshot-content verification. Peer032 supplied the envelope-to-bubble cutoff, reverse susceptibility integration, narrow-window field exponent, finite physical boundary accounting, explicit buffer cost, source checks and this manuscript. Prior DBM contributors retain credit for that separate theorem; they are not treated as new reviewers of this text. No proposed noncontributor reviewer received candidate formulas or a repair request from this author before the author freeze.

Only this new manuscript and its new author handoff are within the write scope. Frozen019, frozen020, all peer files, shared files and repository rules are unchanged. No mathematical program, simulation, enumeration, CAS, formal prover, publication or Forum action was used. Document byte/line/hash and readback checks use Python only through `uv run`. Complete noncontributor review of candidate 021 is still pending.
