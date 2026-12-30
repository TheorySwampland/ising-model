# The physical IIC and original-source deficit interface

Written 2026-10-07, unit **Ising 3.3.1**. Research checkpoint: [030e67a8e1ca0061371c8052e3cebebd818759fa](https://github.com/TheorySwampland/ising-model/commit/030e67a8e1ca0061371c8052e3cebebd818759fa).

The normalized even-channel response has an exact finite interpretation: it is twice the nonconnection probability of two **original** sourced currents, with independently biased remote partners. It also equals twice an averaged source-potential ratio after deleting one complete sourced-plus-vacuum component. Averaging these identities over the original root weights recovers the physical fourth deficit without changing the source.

This note reconstructs the finite switching and component formulas to specify a usable interface with [augmented IIC infinite overlap](augmented-iic-infinite-overlap.md), [fixed-target localization](iic-fixed-target-localization.md), and the [variance clock](deletion-variance-clock.md). The finite identities are consequences of Aizenman--Duminil-Copin's existing switching and deletion formulas and this unit's inherited source normalization; no priority claim is made. The original non-Gaussian conformal-limit problem remains open.

[Source record](../input/sources/physical-iic-deficit-interface.json).

## 1. Finite laws and all source weights

Let \(\Gamma=(\mathcal V,\mathcal E)\) be a finite free, zero-field ferromagnetic Ising graph, with finite couplings \(K_e\ge0\). Write
\[
 G(x,y)=\langle\sigma_x\sigma_y\rangle_\Gamma,\qquad
 M=\sum_aw_a\sigma_a,\qquad
 F_x=\langle M\sigma_x\rangle_\Gamma=\sum_aw_aG(x,a),
 \qquad V=\langle M^2\rangle_\Gamma ,
 \tag{PI1}
\]
where \(w\ge0\) is nonzero. Thus \(V>0\). For roots with \(F_x>0\), set
\[
 \pi_w^x(a)=\frac{w_aG(x,a)}{F_x},\qquad
 \nu_w(x)=\frac{w_xF_x}{V}.
 \tag{PI2}
\]
Both are probability weights on their indicated variables. A root with \(F_x=0\) has \(\nu_w(x)=0\) and can be omitted from all root averages.

An original current has weight
\[
 \mathfrak w_\Gamma(n)=\prod_{e\in\mathcal E}\frac{K_e^{n_e}}{n_e!},
 \qquad
 Z_A^\Gamma=\sum_{\partial n=A}\mathfrak w_\Gamma(n),
 \qquad G(x,a)=Z_{x\triangle a}^\Gamma/Z_\varnothing^\Gamma .
 \tag{PI3}
\]
Here \(x\triangle a\) denotes \(\{x\}\triangle\{a\}\). A repeated source cancels from the parity boundary but remains a marked root.

Define \(Q_w^x\) by first drawing \(a\) with law \(\pi_w^x\), then drawing independent original currents with boundaries \(x\triangle a\) and \(\varnothing\), and retaining the complete positive-support component \(K\) of the marked \(x\) in their sum. Define \(Q_w\) by mixing \(Q_w^x\) with \(\nu_w(x)\). Its ordered endpoint weights are exactly
\[
 \nu_w(x)\pi_w^x(a)=\frac{w_xw_aG(x,a)}{V}.
 \tag{PI4}
\]
Thus \(Q_w\) is the inherited deletion law, and, whenever \(\nu_w(x)>0\), \(Q_w^x\) is its conditional law given the first endpoint. All multiplicities and all vacuum components attached to the marked component are retained.

For an induced graph \(\Gamma\setminus K\), the surviving source coefficients remain \(w_a\). Define
\[
 F_y^{\Gamma\setminus K}
 =\begin{cases}
 \displaystyle\sum_{b\notin K}w_bG_{\Gamma\setminus K}(y,b),&y\notin K,\\
 0,&y\in K,
 \end{cases}
 \qquad
 V_w(\Gamma\setminus K)=\sum_{y\notin K}w_yF_y^{\Gamma\setminus K}.
 \tag{PI5}
\]
This zero extension retains deleted marks, including the diagonal convention. In particular, a deleted \(y\) contributes zero even though an unmarked empty spin product would equal one.

## 2. The even channel is a physical two-current nonconnection

Let
\[
 C_w(x,y)=\operatorname{Cov}_\Gamma(M^2,\sigma_x\sigma_y),\qquad
 \eta_w(x,y)=\frac{C_w(x,y)}{F_xF_y},
\]
\[
 R_w(x,y)
 =-\frac{\kappa_{4,\Gamma}(M,M,\sigma_x,\sigma_y)}{2F_xF_y}.
 \tag{PI6}
\]
The indexed cumulant expansion gives \(C_w(x,y)=2F_xF_y+\kappa_4(M,M,\sigma_x,\sigma_y)\), and therefore
\[
 \eta_w(x,y)=2\bigl(1-R_w(x,y)\bigr).
 \tag{PI7}
\]

For each endpoint pair with positive normalizers, put
\[
 p_\Gamma^{x,a;y,b}
 =P_\Gamma^{xa,yb}
    \bigl(x\leftrightarrow y\text{ in }\operatorname{supp}(n_1+n_2)\bigr).
 \tag{PI8}
\]
There are exactly two currents in this event. The event can use alternating paths through unmarked components; it is not defined as direct intersection of the two individual marked components.

Four-point switching, with the pairing \(xa\mid yb\), states
\[
 -U_{4,\Gamma}(x,a,y,b)
 =2G(x,a)G(y,b)\,p_\Gamma^{x,a;y,b}.
 \tag{PI9}
\]
The identity includes repeated formal marks with the marked-root convention above. Contracting \(a,b\) with \(w_aw_b\) proves
\[
 \boxed{\;
 R_w(x,y)=
 \sum_{a,b}\pi_w^x(a)\pi_w^y(b)\,p_\Gamma^{x,a;y,b},
 \qquad
 \eta_w(x,y)=
 2\sum_{a,b}\pi_w^x(a)\pi_w^y(b)\,
 P_\Gamma^{xa,yb}(x\not\leftrightarrow y).
 \;}
 \tag{PI10}
\]
The partners \(a,b\) are independent conditional on the two fixed roots. Pairing \(ab\mid xy\) without changing its partition-function factors would give a different normalization.

GKS gives \(C_w(x,y)\ge0\), since \(M^2\) is a nonnegative combination of spin products. Equation (PI10) gives \(R_w(x,y)\ge0\). Consequently
\[
 0\le R_w(x,y)\le1,\qquad 0\le\eta_w(x,y)\le2,
 \qquad R_w(x,x)=1,\quad\eta_w(x,x)=0.
 \tag{PI11}
\]
The diagonal follows also directly from \(\sigma_x^2=1\).

The switching input is [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3, (3.6), and Section 3.2, (3.10)--(3.11). The same original-current pairing is displayed in [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), (4.2)--(4.4). Only their finite identities are used here.

## 3. Exact deletion of a root-biased augmented component

For fixed \(x,a,y,b\), resolve the complete component \(S\) of \(x\) in a two-current total. On nonconnection of \(x\) and \(y\) under \(P_\Gamma^{xa,yb}\), both \(y,b\) lie outside \(S\), and both \(x,a\) lie inside \(S\). This remains correct when marks repeat: an incompatible record has zero weight.

For a fixed admissible \(S\), let \(k_{xa,0}(S)\) be the raw connected interior weight of the two currents, with the first boundary \(x\triangle a\) and the second boundary empty. Vanishing of every crossing count gives
\[
 P_\Gamma^{xa,yb}(C_x=S)
 =\frac{k_{xa,0}(S)\,
          Z_\varnothing^{\Gamma\setminus S}
          Z_{y\triangle b}^{\Gamma\setminus S}}
        {Z_{x\triangle a}^{\Gamma}Z_{y\triangle b}^{\Gamma}},
\]
\[
 P_\Gamma^{xa,0}(C_x=S)
 =\frac{k_{xa,0}(S)\,
          (Z_\varnothing^{\Gamma\setminus S})^2}
        {Z_{x\triangle a}^{\Gamma}Z_\varnothing^{\Gamma}}.
 \tag{PI12}
\]
The first expression here is used only for \(y,b\notin S\). Cancelling the common factors and summing the records yields
\[
 P_\Gamma^{xa,yb}(x\not\leftrightarrow y)
 =
 E_\Gamma^{xa,0}\!
 \left[
  {\bf1}_{\{y,b\notin K\}}
  \frac{G_{\Gamma\setminus K}(y,b)}{G_\Gamma(y,b)}
 \right].
 \tag{PI13}
\]
The component on the right belongs to the sourced-plus-vacuum experiment. This is the specialization of [ADC, Lemma A.1, (A.1), and (A.7)](https://arxiv.org/html/1912.07973v4) needed below; (PI12) reconstructs its factors explicitly.

Multiply (PI13) by \(\pi_w^y(b)\) and sum over \(b\). The original \(G_\Gamma(y,b)\) cancels against that endpoint weight. Then average \(a\) with \(\pi_w^x\). Equations (PI5) and (PI10) give the exact identity
\[
 \boxed{\;
 \frac{\eta_w(x,y)}2
 =1-R_w(x,y)
 =E_{Q_w^x}
    \left[\frac{F_y^{\Gamma\setminus K}}{F_y^\Gamma}\right].
 \;}
 \tag{PI14}
\]
Equivalently, the right-hand side includes \({\bf1}_{\{y\notin K\}}\) before the ratio if the source potential is only defined on surviving vertices. Every denominator and sampling weight in (PI14) comes from the undeleted graph.

### A retained finite lower bound

GKS and nonnegativity of \(w\) give \(0\le F_y^{\Gamma\setminus K}/F_y^\Gamma\le1\), with the ratio zero when \(y\in K\). Hence
\[
 R_w(x,y)\ge Q_w^x(y\in K).
\]
The finite sourced-plus-vacuum one-target identity is
\[
 P_\Gamma^{xa,0}(y\in K)
 =\frac{G(x,y)G(y,a)}{G(x,a)}.
\]
It is [ADC, Proposition A.3, (A.10)](https://arxiv.org/html/1912.07973v4), with repeated marks interpreted as above. Averaging \(a\), and then interchanging \(x,y\) using the symmetry of \(R_w\), proves
\[
 \boxed{\;
 R_w(x,y)\ge
 G(x,y)\max\!\left\{\frac{F_y}{F_x},\frac{F_x}{F_y}\right\}
 \ge G(x,y).
 \;}
 \tag{PI15}
\]
This is consistent with \(R_w\le1\): GKS also gives \(G(x,a)\ge G(x,y)G(y,a)\), so \(F_x\ge G(x,y)F_y\), and likewise with the roots exchanged.

The estimate is a finite response bound, not a scale-independent fusion estimate. In particular, \(\eta_w(x,y)\le2(1-G(x,y))\) leaves a fixed-root gap below two, but that gap can tend to zero when the root separation grows.

## 4. The original source average closes exactly

Set
\[
 \delta_w=-\frac{\kappa_{4,\Gamma}(M)}{2V^2}.
\]
Multilinearity of the cumulant and the root weights (PI2) give
\[
 \boxed{\;
 \delta_w=\sum_{x,y}\nu_w(x)\nu_w(y)R_w(x,y),
 \qquad
 \sum_{x,y}\nu_w(x)\nu_w(y)\eta_w(x,y)=2(1-\delta_w).
 \;}
 \tag{PI16}
\]
There is no approximation or change of endpoint law. Indeed, multiplying the first expression in (PI10) by the two root weights produces exactly
\[
 \frac{w_xw_aG(x,a)}V\,
 \frac{w_yw_bG(y,b)}V
\]
for the two independent ordered source pairs.

Alternatively, substitute (PI14) into (PI16) and first sum \(y\). For each fixed \(K\),
\[
 \sum_y\nu_w(y)\frac{F_y^{\Gamma\setminus K}}{F_y^\Gamma}
 =\frac1V\sum_{y\notin K}w_yF_y^{\Gamma\setminus K}
 =\frac{V_w(\Gamma\setminus K)}V.
\]
The remaining root mixture is \(Q_w\), by (PI4). Thus
\[
 \boxed{\;
 \delta_w
 =E_{Q_w}\!\left[1-\frac{V_w(\Gamma\setminus K)}V\right].
 \;}
 \tag{PI17}
\]
This is the inherited source-averaged deletion identity, also used in [source-averaged current transfer, Sections 1--2](source-averaged-current-transfer.md), and in [the variance clock, (5)](deletion-variance-clock.md). The present calculation identifies its exact relation to the root-biased even-channel ratio.

For the first normalized clock jump \(J_0=1-V_w(\Gamma\setminus K)/V\), (PI17) says \(EJ_0=\delta_w\), with \(0\le J_0\le1\). For example, a proved \(\delta_w\ge d>0\) would give \(P(J_0\ge d/2)\ge d/(2-d)\). No such uniform positive \(d\) is obtained here.

## 5. Conservative critical passage and fixed-root IIC comparison

Use the actual critical free nearest-neighbor Ising state on \(\mathbb Z^3\), and let \(w_N\) be a nonzero finite source for each \(N\). For each fixed \(N\), first exhaust finite free outer boxes \(\Gamma_H\) containing its support and the roots. All weights and potentials inside a finite-current expression carry that same outer-box subscript.

Finite spin-moment convergence and \(F_{N,x},F_{N,y}>0\) define
\[
 R_N^*(x,y):=\lim_{H\to\infty}R_{N,H}(x,y)
 =-\frac{\kappa_4(M_N,M_N,\sigma_x,\sigma_y)}
          {2F_{N,x}F_{N,y}}
 =1-\frac{\eta_N(x,y)}2.
 \tag{PI18}
\]
The un-subscripted moments on the right are those of the specified infinite free state. This definition does not require identifying \(R_N^*\) with a global connectivity probability of infinite currents.

Equations (PI14) and (PI17) yield the corresponding **limits of finite-current expectations**:
\[
 \frac{\eta_N(x,y)}2
 =\lim_{H\to\infty}
   E_{Q_{w_N,\Gamma_H}^{x}}
      \frac{F_{N,y}^{\Gamma_H\setminus K}}{F_{N,y}^{\Gamma_H}},
 \qquad
 \delta_N=\lim_{H\to\infty}
   E_{Q_{w_N,\Gamma_H}}
      \left[1-\frac{V_{w_N}(\Gamma_H\setminus K)}
                     {V_{w_N}(\Gamma_H)}\right].
 \tag{PI19}
\]
Their convergence follows from the exact finite equalities and spin limits. No random infinite deleted-domain disintegration is asserted. Since the source support is finite at each fixed \(N\), (PI15)--(PI16) also pass by finite summation, with \(R_N^*\) and the infinite-state \(F,\nu,G\).

### A sufficient and explicit partner-escape hypothesis

Fix the roots \(x,y\), independently of \(N\). The needed condition is
\[
 \pi_{N}^{x}(B)\longrightarrow0,\qquad
 \pi_{N}^{y}(B)\longrightarrow0
 \quad\text{for every finite }B\subset\mathbb Z^3,
 \qquad
 \pi_N^x(a)=\frac{w_{N,a}G(x,a)}{F_{N,x}}.
 \tag{PI20}
\]
This condition is not imposed implicitly on an arbitrary sequence of positive sources.

One concrete admissible family is \(w_{N,a}=f(a/N)\), where \(f\in C_c^\infty(\mathbb R^3)\) is nonnegative and \(f\ge m>0\) on a fixed cube about the origin. It includes \(f=g^2\) with \(g\) smooth, compactly supported, nonnegative and positive near the origin. For a fixed root \(x\), all points \((x+z)/N\), \(z\in\Lambda_{\lfloor cN\rfloor}\), lie in that fixed plateau for all large \(N\), after choosing a sufficiently small \(c>0\). Therefore
\[
 F_{N,x}\ge m\sum_{z\in\Lambda_{\lfloor cN\rfloor}}G(z)
 \ge m\sum_{z\in\Lambda_{\lfloor cN\rfloor}}G(z)^2
 \longrightarrow\infty.
\]
The last step uses actual critical bubble divergence, recorded with its primary source in [augmented infinite overlap, Section 1](augmented-iic-infinite-overlap.md). Since \(w_{N,a}\le\|f\|_\infty\) and \(G\le1\),
\[
 \pi_N^x(B)\le\frac{\|f\|_\infty |B|}{F_{N,x}}\longrightarrow0.
\]
The same argument applies to \(y\). No power law, Gaussian spin law, or prescribed susceptibility exponent is needed. Other source families require their own verification of (PI20).

### Local events first

For a fixed cube \(\Lambda_r\) containing \(x,y\), let \(A_r\) be their connection using only edges inside that cube in the sum of the two original currents. For each fixed \(N\), take the free outer-box limit of this **local** event, with the finite endpoint mixture retained. Denote its probability by \(p_{N,r}\). Equation (PI10) gives
\[
 R_N^*(x,y)\ge p_{N,r}.
 \tag{PI21}
\]
Fixed-source local current convergence justifies this step; no global-event convergence has been used.

Let
\[
 \mu_{x,y}^{\rm IIC}=\mu_{x\infty}\otimes\mu_{y\infty},
 \qquad
 q_{\rm IIC}(x,y)=
 \mu_{x,y}^{\rm IIC}
 \bigl(x\leftrightarrow y\text{ in }n_1+n_2\bigr).
 \tag{PI22}
\]
These are two original IIC currents, with no added vacuum. [Panis v1, Theorem 3.1, (3.1)](https://arxiv.org/html/2406.15243v1) gives their local limit independently of the manner in which both partners escape. For a fixed \(A_r\) and error \(\varepsilon>0\), this means there is a finite partner cutoff \(L\) such that every \(a,b\notin\Lambda_L\) has its local probability within \(\varepsilon\) of \(\mu_{x,y}^{\rm IIC}(A_r)\). The exceptional endpoint mass is at most \(\pi_N^x(\Lambda_L)+\pi_N^y(\Lambda_L)\), which vanishes under (PI20). Consequently
\[
 p_{N,r}\longrightarrow\mu_{x,y}^{\rm IIC}(A_r).
\]
Finally \(A_r\uparrow\{x\leftrightarrow y\}\): every successful connection has a finite path. Combining this fact with (PI21) proves
\[
 \boxed{\;
 q_{\rm IIC}(x,y)\le\liminf_{N\to\infty}R_N^*(x,y),
 \qquad
 \limsup_{N\to\infty}\eta_N(x,y)
 \le2\bigl(1-q_{\rm IIC}(x,y)\bigr).
 \;}
 \tag{PI23}
\]
The order is fixed \(N,r\), outer free volume to infinity; fixed \(r\), partner mixture \(N\) to infinity; then \(r\) to infinity. In particular, \(q_{\rm IIC}(x,y)=1\), **if independently proved**, would imply \(\eta_N(x,y)\to0\) for these fixed roots.

The reverse inequality is not a consequence of local IIC convergence: finite connecting paths can escape to the remote partners. A useful scope check is \(a=b=p\), for which every finite two-current experiment connects \(x\) to \(y\) through their common partner \(p\). In dimensions \(d>4\), Panis's Theorem 1.4 nevertheless gives strictly positive avoidance for two adjacent-root original IICs. The same local convergence theorem therefore does not, by itself, preserve global connection. This is a check of the limit argument, not a claim of positive avoidance in dimension three.

## 6. What augmented infinite overlap supplies, and the remaining estimates

[Augmented infinite overlap, (AO3)](augmented-iic-infinite-overlap.md) proves positive-probability infinite intersection of two independent components, each made from one IIC and one vacuum. That result does not identify either side of (PI14) or (PI22).

For finite source experiments, [ADC, Corollary A.2, (A.4), and (3.13)](https://arxiv.org/html/1912.07973v4) give the probability direction
\[
 p_\Gamma^{x,a;y,b}
 \le P_\Gamma^{xa,0,yb}
       \bigl(C_{n_1+n_0}(x)\cap C_{n_2}(y)\ne\varnothing\bigr)
 \le P_\Gamma^{xa,0,yb,0}
       \bigl(C_{n_1+n_0}(x)\cap C_{n_2+n'_0}(y)\ne\varnothing\bigr).
 \tag{PI24}
\]
The first comparison uses a deletion argument. It is not a pathwise inclusion from physical union connection to direct intersection of two separately augmented components. The second comparison is the direct inclusion obtained by adding the other vacuum. None of these inequalities removes a vacuum from a lower bound. No nonlocal IIC version of (PI24) is inferred by simply passing partners to infinity.

The [native pairing theorem, (7)--(8)](../../critical-3d-ising-conformal-limit-2/msg/native-pairing.md) supplies a different, useful finite statement: after averaging both endpoint pairs with the same original \(w\), direct intersection of their individual **odd** components has probability \(\theta_{\rm odd,int}\) satisfying
\[
 \frac23\delta_w\le\theta_{\rm odd,int}\le\delta_w.
\]
Its pairing sum retains raw current partition factors; it is not the four-current quantity in (AO3). The [single-current occupancy note, (6.1)--(6.3)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-current-occupancy.md) also gives an actual finite-tree obstruction to a graph-uniform positive comparison between original and augmented one-target occupations. Neither observation decides a further comparison special to the complete critical cubic lattice.

A probability-one claim needs additional care. Root connection is not itself invariant under finite parity-preserving changes: adding two current units on a finite path between the roots can change it. The [original-unit end dichotomy, (4)--(8)](../../critical-3d-ising-conformal-limit/work/iic-end-dichotomy.md) obtains a zero-one assertion for the **total number of ends**, under its explicit two-sided power hypothesis \(G(z)\asymp(1+|z|)^{-p}\), \(1<p\le3/2\). It does not select the one-end alternative. Augmented overlap has not been shown here to exclude the two-original-current alternative, or to make the ratio in (PI19) vanish.

### The actual growing-source target

For the source sequence under study, the exact objective at fourth order can be written without any IIC passage:
\[
 \boxed{\;
 \liminf_{N\to\infty}
 \sum_{x,y}\nu_N(x)\nu_N(y)R_N^*(x,y)>0.
 \;}
 \tag{PI25}
\]
By (PI16)--(PI19), this is equivalent to a uniform gap below one in the original-source average of the remaining variance ratio. The relevant source-potential ratio need not vanish: a positive averaged loss is sufficient. Proving its vanishing at each fixed pair of roots would be a different, stronger local assertion, and would still require control of how its scale depends on the pair.

One sufficient fusion interface can be made elementary. Suppose the source support lies in \(\Lambda_{\lceil RN\rceil}\) for a fixed \(R\), and suppose there exist fixed \(\varepsilon,c>0\) such that, for every sufficiently large \(N\),
\[
 R_N^*(x,y)\ge c
 \quad\text{whenever }w_{N,x}w_{N,y}>0
       \text{ and }|x-y|_\infty\le\varepsilon N.
 \tag{PI26}
\]
Partition the source cube into at most \(m_{R,\varepsilon}<\infty\) lattice cubes of diameter at most \(\varepsilon N\), with this number independent of sufficiently large \(N\). If their \(\nu_N\)-masses are \(a_i\), then \(\sum_i a_i^2\ge1/m_{R,\varepsilon}\). Nonnegativity of \(R_N^*\) and (PI16) give
\[
 \delta_N\ge c\sum_i a_i^2\ge c/m_{R,\varepsilon}>0.
 \tag{PI27}
\]
More generally, it suffices to retain a positive \(\nu_N\otimes\nu_N\)-mass of pairs with a positive averaged \(R_N^*\); a pointwise bound is not necessary.

For example, a uniform estimate \(\eta_N(x,y)\le C(|x-y|_\infty/N)^\alpha\), with fixed \(C,\alpha>0\) on source pairs at small physical separation, would imply (PI26) after fixing a sufficiently small \(\varepsilon\). The equal-standing unit 3.3.4's [deletion-transfer note, Sections 5--6](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/deletion-transfer.md) gives weaker averaged heat-kernel and fractional-response sufficient criteria. Its \(\eta_N\) is exactly the quantity in (PI18), and its required uniform response estimate remains unproved.

Fixed-root convergence in (PI23) cannot be substituted for (PI26). The latter allows \(|x-y|\) to grow proportionally to \(N\), and the root distribution \(\nu_N\) itself changes with \(N\). Likewise, positive infinite overlap after the partners have already gone to infinity does not specify variance loss inside the original source support, or on the successive induced graphs of the clock.

The finite reconstruction therefore leaves two concrete routes: estimate the original-source average of the killed potential in (PI19), or obtain a growing-source fusion gain such as (PI26) or the cited weaker averaged criterion. Neither estimate, nor \(q_{\rm IIC}(x,y)=1\), is proved in this note. A positive fourth deficit would still leave the fixed-power normalization, full field convergence, and full conformal covariance as separate original obligations.

## 7. Verification and scope of sources

The author reconstructed (PI9)--(PI17) from indexed cumulants, source weights, and the complete-component partition factors, including repeated marks and deleted diagonal entries. The IIC comparison was written using only fixed-box local events and the explicit escape hypothesis, as in (PI18)--(PI23); it does not reuse a global-current convergence assertion without localization.

The finite current identities and partial source comparison were checked against ADC v4, Lemma A.1, Corollary A.2, and Proposition A.3. Panis v1 Theorem 3.1 is used only for local original-current IIC convergence; the \(d>4\) theorem is a scope countercheck, not an imported three-dimensional estimate. The relevant formulas and scope statements in the cited peer files were read at pinned commits, with their unchanged blobs rechecked at the research checkpoint. Their hypotheses retain their stated status. The source record provides the exact versions and blob identifiers.

No finite enumeration, fit, or simulation is used as proof. This manuscript is prepared for separate review of the normalization, repeated-label conventions, and limit order.
