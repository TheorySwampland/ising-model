# The positive-field disagreement domain and the normalized susceptibility budget

Unit Ising 3.3.6, batch 24 candidate, 2026-10-12 UTC. Author: /root/peer_survey_recent, with root's proposed direction and development checks. **Author manuscript; independent review pending. The original non-Gaussian conformal-limit problem remains open.**

## 1. Result, attribution and the probability laws retained

Take two independent samples from the actual homogeneous nearest-neighbor Ising state at \(0<\beta\le\beta_c\), \(h>0\). Their disagreement set has a positively associated domain law. Conditioning that law on disagreement at the root gives an exact representation of the original normalized susceptibility \(\chi_\beta(h)/(1-M_\beta(h)^2)\). Its field derivative can be decomposed into nonnegative, bounded local response covariances and then into nonnegative finite reveal contributions.

The duplication, domain partition product, domain FKG mechanism and scalar response sign are classical Percus–Lebowitz ingredients. P337's [conditional-cumulant](https://github.com/TheorySwampland/ising-model/blob/7b44c29b46a354d43618455c941938bae1c41501/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md) recently used that mechanism for a distinct, physically glued plane and supplied an explicit finite reveal interface. Own [query-bridge](https://github.com/TheorySwampland/ising-model/blob/7b44c29b46a354d43618455c941938bae1c41501/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md) already supplied the finite FK boundary approximation needed to identify complete allocation-conditioned moments. Those are credited inputs, not new methods claimed here.

The purpose of this note is to pay their particular positive-field root-disagreement application, including the infinite conditional q-sector, the two-index response sum and its exact relation to [TF22](batch22-tilted-current-flow.md). The agreement-sector observable is kept as its actual conditional expectation; no infinite complementary magnetization sum is formed. A direct diagonal contribution gives an unconditional lower bound, whose integrated size is also explicitly insufficient for TF22's large moving-window requirement.

The present domain is not a current component. Its law is not TF22's susceptibility-normalized tilted-current law \(\nu_{\beta,h}\), nor the earlier Gaussian two-endpoint source mixture, nor a source-weighted CMR output. The scalar budgets will agree by physical differentiation; no membership law is identified between these measures.

## 2. Exact finite duplication, the lattice condition and the root normalization

Let H be a finite graph, with finite ferromagnetic edge strengths \(J_e\ge0\) already including inverse temperature, and fields \(h_x\ge0\). Use normalized spin partitions

\[
 Z_H(J,\mathbf h)=2^{-|H|}\sum_{\sigma\in\{\pm1\}^H}
 \exp\left\{\sum_eJ_e\sigma_{e_-}\sigma_{e_+}
                  +\sum_xh_x\sigma_x\right\},\qquad Z_\varnothing=1.
 \tag{DR1}
\]

Under two independent physical replicas define

\[
 q_x=\frac{\sigma_x-\sigma'_x}{2},\qquad
 t_x=\frac{\sigma_x+\sigma'_x}{2},\qquad
 X_x=q_x^2,\qquad D=\{x:X_x=1\}.
 \tag{DR2}
\]

Thus \(q_xt_x=0\), and exactly one of \(q_x,t_x\) is a sign. The overlap used in earlier CMR notation is \(\sigma_x\sigma'_x=1-2X_x\); it is not the q in DR2.

For fixed D, the transformation is a bijection between the two physical spin configurations and one sign configuration on D and one on \(H\setminus D\). The doubled exponent is
\(2\sum_eJ_e(q_{e_-}q_{e_+}+t_{e_-}t_{e_+})+2\sum_xh_xt_x\).
Consequently the exact domain law is

\[
 \rho_{H,\mathbf h}(D)=
 \frac{2^{-|H|}Z_D(2J,0)Z_{H\setminus D}(2J,2\mathbf h)}
      {Z_H(J,\mathbf h)^2}.
 \tag{DR3}
\]

Conditional on D, the two finite sign sectors are independent. The q sector is free zero-field Ising at 2J on the induced graph D; the t sector is free Ising at \(2J,2\mathbf h\) on the complementary induced graph. In unnormalized spin partitions the factor \(2^{-|H|}\) in DR3 disappears. In normalized partitions it must be retained: at \(J=\mathbf h=0\), every domain has probability \(2^{-|H|}\).

For a fixed finite ferromagnet with nonnegative fields, its induced-domain partition obeys

\[
 Z(A)Z(B)\le Z(A\cup B)Z(A\cap B).
 \tag{DR4}
\]

Here is the field extension of the explicit P337 CC8 proof. Put \(I=A\cap B\), \(U=A\setminus B\), \(V=B\setminus A\), and first remove U-to-V edges. Sum the spins in U or V to obtain their respective functions of the I spins. Expanding every edge factor as \(\cosh J(1+\sigma_x\sigma_y\tanh J)\) and every removed-vertex field factor as \(\cosh h_x(1+\sigma_x\tanh h_x)\) leaves nonnegative monomial coefficients after the sums. GKS in the I model with its retained nonnegative fields gives nonnegative covariance of the two functions. Restoring U-to-V edges increases the union partition by GKS. This proves DR4 for raw partitions; \(2^{|A|+|B|}=2^{|A\cup B|+|A\cap B|}\) proves the same normalized formula. Empty sets and isolated spins retain their partition factors.

Apply DR4 to each factor in DR3, with complements reversing unions and intersections. Thus \(\rho(D)\rho(E)\le\rho(D\cup E)\rho(D\cap E)\). Every finite weight is strictly positive. The FKG lattice condition persists under prescribed membership bits, including \(X_0=1\). It also gives the usual monotone conditional kernels: after any past pins, the likelihood ratio for changing a new bit from zero to one is increasing on the other bits. Under the zero-child law, FKG applied to this ratio proves stochastic domination of the one-child law.

Write \(m_x=E\sigma_x\), \(\Gamma(x,y)=E(\sigma_x\sigma_y)-m_xm_y\), and \(v_0=1-m_0^2>0\). Let hats denote conditioning the two-replica law or its domain projection on \(X_0=1\). Direct replica independence gives

\[
 P(X_0=1)=\frac{v_0}{2},\qquad
 E(q_0q_y)=\frac{\Gamma(0,y)}2,\qquad
 s_y:=\widehat E(q_0q_y)=\frac{\Gamma(0,y)}{v_0}.
 \tag{DR5}
\]

No source marks are sampled in this conditioning. For a domain containing 0 put

\[
 F_y(D)=\mathbf1_{\{y\in D\}}G^{\mathrm f}_{D,2J}(0,y),\qquad
 T_z(D)=\mathbf1_{\{z\notin D\}}
                   m^{\mathrm f}_{H\setminus D,2J,2\mathbf h}(z).
 \tag{DR6}
\]

The first function is increasing and the second decreasing in D. This follows by introducing missing independent spins and then their nonnegative edges, using GKS, with absent-site observables assigned zero. Repeated labels are retained: \(F_0=1\), \(T_0=0\) under the rooted law. Finite sector independence and domain FKG yield

\[
 \mathcal J_{yz}:=
 -\widehat{\operatorname{Cov}}(q_0q_y,t_z)
 =-\operatorname{Cov}_{\widehat\rho}(F_y,T_z)\ge0.
 \tag{DR7}
\]

Changing the original field \(h_z\) changes the two-replica score by \(2t_z\). The conditioning normalization is differentiated as well. Thus

\[
 \partial_{h_z}\frac{\Gamma(0,y)}{v_0}
       =2\widehat{\operatorname{Cov}}(q_0q_y,t_z)
       =-2\mathcal J_{yz}.
 \tag{DR8}
\]

At a homogeneous field on a finite transitive graph, put
\(v=1-m^2\), \(\chi=\sum_y\Gamma(0,y)\) and \(\mathcal A=\chi/v\). Summing the finite identities gives

\[
 \mathcal A=\widehat E_\rho\chi^{\mathrm f}_{D,2J}(0),\qquad
 -\frac12\mathcal A'(h)=\sum_{y,z}\mathcal J_{yz},\qquad
 -\frac12\partial_h\log\mathcal A
              =\frac1{\mathcal A}\sum_{y,z}\mathcal J_{yz}.
 \tag{DR9}
\]

Equivalently, the finite homogeneous derivative is
\(\mathcal A'=2\operatorname{Cov}_{\widehat\rho}
(\chi^{\mathrm f}_{D,2J}(0),\sum_{z\notin D}m^{\mathrm f}_{H\setminus D,2J,2h}(z))\le0\).
That expression is used only on finite H. The infinite construction below keeps each z separate.

## 3. A paid infinite conditional q-sector at fixed positive field

Fix \(0<\beta\le\beta_c\) and \(h\in[\epsilon,H_*]\), where \(\epsilon>0\). Let \(\mathbb P_{\beta,h}=\mu_{\beta,h}^{\otimes2}\) be the actual original product state and \(\rho_{\beta,h}\) its D law. The finite free-box limits defining these measures are the actual positive-field limits, not a choice of doubled-coupling boundary state.

TF14–17 provide, on every finite free nearest-neighbor subgraph and on the original lattice,

\[
 \begin{split}
 p_\epsilon&=2\log\cosh\epsilon>0,\qquad
 k_\epsilon(x)=e^{-p_\epsilon(|x|_1+1)},\\
 K_\epsilon&=\sum_xk_\epsilon(x)
       =e^{-p_\epsilon}\coth^3(p_\epsilon/2),\\
 0\le\Gamma_{H,h}(x,y)&\le k_\epsilon(x-y),\qquad
 \chi_\beta(h)=M_\beta'(h)<\infty.
 \end{split}
 \tag{DR10}
\]

These are bounds at the original \(\beta,h\); they are not estimates for a quenched 2β domain.

Append independent local blue coins to the physical replicas: a nearest-neighbor edge with both endpoints in D and equal q signs is opened with probability \(1-e^{-4\beta}\); every other edge is closed. Only disagreement vertices belong to this typed-blue graph. Conditional on D in a finite free box, these are the ordinary Edwards–Sokal bonds for the q sector at 2β.

Hence the finite probability that x and y are in a common typed-blue component is \(\Gamma_{H,h}(x,y)/2\). In the actual infinite local spin/coin law, pass each bounded-radius path event first, and then increase its radius. This proves

\[
 P_{\beta,h}(x\leftrightarrow y
        \text{ in disagreement blue})
 \le\frac{\Gamma_{\beta,h}(x,y)}2,\qquad
 E_{\beta,h}|C_x^{\rm blue}|\le\frac{\chi_\beta(h)}2.
 \tag{DR11}
\]

The cluster is empty if x is absent from D. Every typed-blue root cluster is therefore finite almost surely, simultaneously for all lattice roots. The vertex domain D itself is not asserted to be finite.

We now identify the conditional q law, rather than inferring infinite conditional independence from its finite counterpart. Take a monomial \(q^\mathbf n=\prod_{x\in A}q_x^{n_x}\), where A is finite and every \(n_x\ge1\). Put \(O=\{x\in A:n_x\text{ is odd}\}\). In a finite outer box H its conditional expectation is

\[
 F_H^\mathbf n(D)
 =\mathbf1_{\{A\subset D\}}
           \langle\sigma_O\rangle^{\mathrm f}_{D\cap H,2\beta}.
 \tag{DR12}
\]

Missing roots force zero even if their exponent is even. If \(|O|\) is odd, the free zero-field moment is exactly zero. If O is empty, it is exactly the membership indicator. These cases do not require a cluster limit.

For the remaining even O, the moment is the FK probability that every component meets O evenly, multiplied by the membership indicator. Let L be an induced inner box containing A strictly inside H, and define \(F_L^\mathbf n\) with the free induced domain \(D\cap L\). The finite FK boundary coupling from query-bridge gives

\[
 0\le F_H^\mathbf n(D)-F_L^\mathbf n(D)
 \le\sum_{x\in A}
       P_{D\cap H,2\beta}^{\rm FK,f}
          (x\leftrightarrow\partial_{\rm in}L).
 \tag{DR13}
\]

Absent FK roots give zero. To see the coupling explicitly, condition on the outer bonds. The inner FK law has the resulting boundary wiring and dominates its free inner law. Explore all clusters meeting the inner interface in the upper configuration using monotone edge coupling. Every edge of their final cut is closed in both copies. On the unexplored complement, both specifications are free and can be drawn identically. Thus the full partitions of the marked roots agree unless one upper root cluster hits the interface. The even-parity event is increasing when clusters are merged, so the left sign in DR13 also holds. This argument does not assume anything about Ising uniqueness at 2β.

A path from a root to the inner boundary has a prefix entirely in L. Averaging DR13 over the actual finite domain law and using the original two-replica connection identity and DR10 yields

\[
 0\le E_{\rho_H}(F_H^\mathbf n-F_L^\mathbf n)
 \le \frac12\sum_{\substack{x\in A\\z\in\partial_{\rm in}L}}
                      k_\epsilon(x-z)
       =:b_{\epsilon,A}(L)\longrightarrow0.
 \tag{DR14}
\]

The bound is uniform in the outer box and in \(h\in[\epsilon,H_*]\). For fixed roots and cubic L, polynomial boundary growth times the displayed exponential tends to zero. This is an averaged approximation with the original model's covariance, not a bound on every deterministic color domain.

Let Ψ be a bounded cylinder function of D and t. Finite sector independence gives
\(E_H[q^\mathbf n\Psi]=E_H[F_H^\mathbf n(D)\Psi]\).
Replacing \(F_H^\mathbf n\) by \(F_L^\mathbf n\) costs at most
\(\|\Psi\|_\infty b_{\epsilon,A}(L)\). First send H to the original infinite state at fixed L and Ψ. All remaining observables are bounded cylinders. Then enlarge L. At each fixed infinite D, its free even moments increase to their free induced-domain limit by GKS; odd moments are zero, and the empty-parity convention remains unchanged. Bounded convergence and DR14 prove

\[
 \boxed{\quad
 E_{\beta,h}(q^\mathbf n\mid D,t)
 =\mathbf1_{\{A\subset D\}}
                 \langle\sigma_O\rangle^{\mathrm f}_{D,2\beta}.
 \quad}
 \tag{DR15}
\]

The equality against all bounded D/t cylinders identifies this conditional expectation by monotone class. Monomials determine every finite q law, since each q coordinate is in \(\{-1,0,1\}\). Thus DR15 pays the complete conditional free q-sector and its independence of t given D. The free law means the actual limit over finite induced pieces of that fixed domain. No uniqueness assertion at doubled temperature, or on all possible domains, has been made.

For the root-pair monomial this identifies \(F_y(D)\) from DR6 as the actual conditional expectation given D and t. Combining DR5, Tonelli and \(\chi_\beta(h)<\infty\) gives

\[
 \boxed{\quad
 \mathcal A_\beta(h):=
 \frac{\chi_\beta(h)}{1-M_\beta(h)^2}
 =E_{\widehat\rho_{\beta,h}}\chi^{\mathrm f}_{D,2\beta}(0)<\infty .
 \quad}
 \tag{DR16}
\]

In particular that free domain susceptibility is finite for almost every rooted domain sampled by this actual law. Infinite vertex domains remain allowed.

## 4. Actual agreement means, association and local physical responses

Local convergence of the replica spins passes domain FKG and its conditioned versions for every finite list of bits. Each finite pattern has positive probability by the original finite-energy property. All its conditional expectations are ratios of convergent bounded cylinder moments.

Fix an enumeration of the nonroot vertices and let \(\mathcal F_n\) be their first n bits, under the rooted law. Set

\[
 T_{z,n}= \widehat E(t_z\mid\mathcal F_n),\qquad
 T_z(D)=\limsup_{n\to\infty}T_{z,n}(D).
 \tag{DR17}
\]

For each n, \(T_{z,n}\) is decreasing in its revealed bits. Indeed the finite outer-box T function in DR6 is decreasing, and the positive lattice condition gives monotone conditional kernels after every past pin. Passing those finitely many conditional values preserves the sign. They lie in [0,1]. The bounded martingale theorem makes DR17 an actual version of \(\widehat E(t_z\mid D)\); its limsup definition is decreasing on all rooted domains. Almost surely it is zero on \(z\in D\). It is not being defined by an infinite complementary partition function.

The functions \(F_y(D)\) are increasing limits of their bounded finite-domain approximants. FKG for these approximants and \(T_{z,n}\), followed by bounded convergence and bounded martingale convergence, gives negative covariance of \(F_y,T_z\). More importantly, DR15 pays the needed conditional product identity. Consequently, in the actual original state,

\[
 \boxed{\quad
 \mathcal J_{\beta,h}(y,z)
 :=-\widehat{\operatorname{Cov}}_{\beta,h}(q_0q_y,t_z)
 =-\operatorname{Cov}_{\widehat\rho_{\beta,h}}(F_y,T_z)\ge0 .
 \quad}
 \tag{DR18}
\]

This identity also follows for the sign alone by passing DR7 as a bounded physical cylinder inequality. The full conditional-product statement is what will permit exhaustion of the reveal decomposition.

A finite change u of the original field at z is the bounded physical tilt by \(e^{u\sigma_z}\) in each replica. After root conditioning its joint density is proportional to \(e^{2ut_z}\). Differentiating at u=0 proves DR8 directly in the infinite state. At a homogeneous field, with \(M=M_\beta(h)\), \(v=1-M^2\), this is

\[
 \begin{split}
 \partial_{h_z}\frac{\Gamma_{\beta,h}(0,y)}v
 &=-2\mathcal J_{\beta,h}(y,z),\\
 2\mathcal J_{\beta,h}(y,z)
 &=-\frac{\kappa_3(\sigma_0,\sigma_y,\sigma_z)}v
       -\frac{2M\,\Gamma_{\beta,h}(0,y)
                        \Gamma_{\beta,h}(0,z)}{v^2}.
 \end{split}
 \tag{DR19}
\]

The rank-one term has a minus sign. All repeated labels are covered by this bounded differentiation. In particular the whole row \(y=0\) and column \(z=0\) vanish, since \(F_0=1\) and \(t_0=0\) under the rooted law.

## 5. The two-index sum and the exact TF22 budget

The following passage uses the already paid TF22 bounds to control y and z separately. It never differentiates a covariance with an infinite total magnetization.

Use the finite cubic tori of TF22, with side \(2L+1\ge5\) and centered coordinates. Their positive-field local limits are the same original state as the free-box limits above. Finite GKS/GHS gives

\[
 0\le-\kappa_{3,H}(0,y,z)
 \le m_H\{\Gamma_{H,h}(y,z)+\Gamma_{H,h}(0,z)\}
 \le k_{\epsilon,H}(y-z)+k_{\epsilon,H}(z).
 \tag{DR20}
\]

Here \(k_{\epsilon,H}\) uses torus distance. For fixed y, this has a uniformly summable z tail: the triangle inequality bounds its first term by
\(e^{p_\epsilon|y|_1}k_{\epsilon,H}(z)\). Local convergence therefore passes the entire z sum for each y.

For the y tail use the actual current decomposition already proved in TF3/TF21–23. With \(w_H(y,C)\) the TF22 unnormalized weight, \(n=|C|\), and \(F_{H,C}=-\log R_{H,C}\), those results give

\[
 \begin{split}
 -\partial_h\Gamma_{H,h}(0,y)
 &=2\sum_Cw_H(y,C)F'_{H,C}(h),\\
 0\le F'_{H,C}(h)&\le c_\epsilon n,
       \qquad c_\epsilon=1+12\beta K_\epsilon,\\
 \sum_{\operatorname{dist}_H(0,y)>N}
           [-\partial_h\Gamma_{H,h}(0,y)]
 &\le 2c_\epsilon
       \left(\sup_{n>N}n e^{-p_\epsilon n/2}\right)
         e^{-p_\epsilon/2}\coth^3(p_\epsilon/4)
       \longrightarrow0.
 \end{split}
 \tag{DR21}
\]

The endpoint condition forces \(n>N\); TF23 pays the last line. All these bounds are uniform in the torus size and on \([\epsilon,H_*]\). Since the finite derivative in the first line is
\(\sum_z\kappa_{3,H}(0,y,z)\), its nonpositive sign controls the entire y tail of the double sum. First discard that tail, then use DR20 for the finitely many remaining y, and finally pass their finite cylinder moments.

TF22 already proves convergence of the complete derivative row to the continuous \(\chi_\beta'(h)\). This two-step tail argument now identifies that limit with the actual double cumulant sum:

\[
 \sum_{y,z}[-\kappa_3(\sigma_0,\sigma_y,\sigma_z)]
       =-\chi_\beta'(h)<\infty .
 \tag{DR22}
\]

This holds at every \(h>0\), not only at almost every h. Finite energy supplies
\(v_H,v\ge\operatorname{sech}^2(H_*+6\beta)>0\).
The rank-one sum in DR19 is finite because \(\sum_y\Gamma(0,y)=\chi\). Moreover \(0\le2\mathcal J(y,z)\le-\kappa_3(0,y,z)/v\), so the same bounds pay all response tails. Summing DR19 and using \(v'=-2M\chi\) proves

\[
 \boxed{\quad
 -\frac12\mathcal A_\beta'(h)=\sum_{y,z}\mathcal J_{\beta,h}(y,z),
 \qquad
 \mathscr D_\beta(h)
 =\frac1{\mathcal A_\beta(h)}
       \sum_{y,z}\mathcal J_{\beta,h}(y,z).
 \quad}
 \tag{DR23}
\]

The second equality uses TF24–25,
\(\mathscr D_\beta=-\tfrac12\partial_h\log(\chi_\beta/v)\).
It equates two paid expressions for the same physical response. The associated measure here is \(\widehat\rho_{\beta,h}\), not TF22's current law. No association of that current law, or transfer of its component events to D, follows.

## 6. An exhaustive nonnegative reveal budget and its finite-prefix lower bounds

Fix y,z. For a finite or infinite reveal order \(x_1,x_2,\ldots\) of distinct nonroot vertices, write \(X_k=\mathbf1_{\{x_k\in D\}}\) and \(\mathcal F_k=\sigma(X_1,\ldots,X_k)\). On every past pattern put

\[
 \begin{split}
 p_k&=\widehat P(X_k=1\mid\mathcal F_{k-1}),\\
 a_{y,k,b}&=\widehat E(q_0q_y\mid\mathcal F_{k-1},X_k=b),\\
 b_{z,k,b}&=\widehat E(t_z\mid\mathcal F_{k-1},X_k=b),\\
 \delta a_{y,k}&=a_{y,k,1}-a_{y,k,0},\qquad
 \delta b_{z,k}=b_{z,k,0}-b_{z,k,1}.
 \end{split}
 \tag{DR24}
\]

They are bounded physical conditional expectations, not observations of hidden currents. Finite energy makes all their denominators positive. The finite lattice condition and the opposite domain monotonicities give, after passage of every fixed finite prefix,

\[
 0<p_k<1,\qquad \delta a_{y,k}\ge0,\qquad\delta b_{z,k}\ge0.
 \tag{DR25}
\]

To justify the conditional signs explicitly, fixing past coordinates preserves the lattice condition. The one-child to zero-child likelihood ratio on the remaining coordinates is increasing. FKG in the zero-child law therefore increases the expectation of an increasing function after that change; the observable \(F_y\) also increases when the new bit itself changes. Apply the same argument to \(-T_z\). In the infinite state these conclusions are limits of the bounded finite-prefix physical ratios.

If the reveal order exhausts all nonroot vertices, the two bounded martingales in DR24 converge in \(L^2\) to \(F_y(D)\) and \(T_z(D)\), respectively. This uses the full conditional identity DR15. Their successive increments are
\((X_k-p_k)\delta a_{y,k}\) and
\(-(X_k-p_k)\delta b_{z,k}\).
Different-time products have zero mean. Thus

\[
 \boxed{\quad
 \mathcal J_{\beta,h}(y,z)
 =\sum_{k\ge1}
       \widehat E_{\beta,h}
       [p_k(1-p_k)\delta a_{y,k}\delta b_{z,k}].
 \quad}
 \tag{DR26}
\]

There is no remaining q/t conditional covariance at full observation: DR15 has paid exactly that point. This differs from merely retaining a finite-list inequality without identifying the terminal conditional law. No \(L^2\) claim for the full random susceptibility or for an infinite complementary magnetization is used; each martingale in DR26 is bounded.

Since every term is nonnegative, Tonelli and DR23 now give the complete budget

\[
 \mathscr D_\beta(h)=
 \frac1{\mathcal A_\beta(h)}
 \sum_{y,z}\sum_{k\ge1}
       \widehat E_{\beta,h}
       [p_k(1-p_k)\delta a_{y,k}\delta b_{z,k}].
 \tag{DR27}
\]

In particular, for any finite endpoint set Y, finite field-probe set Z, and any finite ordered reveal list of length n,

\[
 \boxed{\quad
 \mathscr D_\beta(h)\ge
 \frac1{\mathcal A_\beta(h)}
 \sum_{y\in Y,z\in Z}\sum_{k=1}^{n}
       \widehat E_{\beta,h}
       [p_k(1-p_k)\delta a_{y,k}\delta b_{z,k}]
 \ge0.
 \quad}
 \tag{DR28}
\]

Extend the finite list to an exhaustion to obtain this inequality. The finite sets and list may depend on a proposed scale or positive field: the original infinite-volume passage is completed at that fixed field and those fixed finite sets first. No uniform rate as \(h\downarrow0\) has been inserted.

## 7. A paid diagonal lower bound, and its limited size

There is an immediate physical contribution requiring no choice of reveal list. At homogeneous field, direct expansion of \(X_0=(1-\sigma_0\sigma'_0)/2\) gives

\[
 \widehat E(t_y)
 =M\left(1-\frac{\Gamma(0,y)}v\right)
 =M(1-s_y).
 \tag{DR29}
\]

The pointwise identity \(q_yt_y=0\) then yields

\[
 \mathcal J_{\beta,h}(y,y)
 =\widehat E(q_0q_y)\widehat E(t_y)
 =M s_y(1-s_y).
 \tag{DR30}
\]

The diagonal includes y=0, whose contribution is zero. In a homogeneous state Cauchy–Schwarz gives \(0\le\Gamma(0,y)\le v\), so \(0\le s_y\le1\). Let \(B_\beta(h)=\sum_y\Gamma_{\beta,h}(0,y)^2\), which is finite and at most \(v\chi\). Dropping the nonnegative off-diagonal contributions in DR23 proves

\[
 \boxed{\quad
 \mathscr D_\beta(h)\ge
 M_\beta(h)\left[
       1-\frac{B_\beta(h)}
                {(1-M_\beta(h)^2)\chi_\beta(h)}
                \right]\ge0 .
 \quad}
 \tag{DR31}
\]

This is an unconditional bound in the actual model, not an assumed normalized deficit. It has no artificial field or source normalizer.

For clarity about its possible asymptotic strength, consider any sequence \(0<\beta_j\le\beta_c\), \(h_j\downarrow0\), with \(\chi_{\beta_j}(h_j)\to\infty\). GKS for the means and critical continuity give \(M_{\beta_j}(h_j)\to0\). GHS at each fixed β, followed by zero-field GKS, gives the legitimate chain
\(\Gamma_{\beta_j,h_j}(0,y)\le G_{\beta_j,0}(0,y)\le G_{\beta_c,0}(0,y)\).
It is not positive-field covariance monotonicity in the couplings.

Let \(e_L=\sup_{|y|_1>L}G_{\beta_c,0}(0,y)\to0\), using the already adopted critical two-point decay. For every fixed L,
\(B_{\beta_j}(h_j)\le |B_L|+e_L\chi_{\beta_j}(h_j)\).
First let j increase, then L. Since \(v_j\to1\), this proves

\[
 \frac{B_{\beta_j}(h_j)}{v_j\chi_{\beta_j}(h_j)}\longrightarrow0,
 \qquad
 \mathscr D_{\beta_j}(h_j)\ge
             M_{\beta_j}(h_j)(1-o(1)).
 \tag{DR32}
\]

This does not pay the large integrated budget needed for the original moving-window certificate. The explicit diagonal amount itself satisfies

\[
 0\le
 \int_\epsilon^h
 M_\beta(t)\left[1-\frac{B_\beta(t)}{v_\beta(t)\chi_\beta(t)}\right]dt
 \le P_\beta(h):=\int_0^h M_\beta(t)\,dt
 \le hM_\beta(h)\le h.
 \tag{DR33}
\]

Thus this particular certified contribution tends to zero as the upper field tends to zero. This is an upper bound on the size of the displayed lower certificate, not an upper bound on the actual \(\int\mathscr D_\beta\).

TF35–37 require substantially earlier and larger integrated response under their explicit bounded-actual-response premise: in their subcritical notation \(D=\chi_\beta(0)/\lambda_R\to\infty\), the terminal necessary budget is at least \(\tfrac12\log D-\tfrac12\log B_{\rm resp}+o(1)\), where \(B_{\rm resp}>0\) is their fixed response constant. Neither DR31 nor association supplies that. One would need quantitative off-diagonal or finite-reveal contributions with sufficient aggregate weight at the original moving parameters.

All identities here are established on positive field intervals. TF22's subcritical improper integral from zero remains valid; its critical improper budget is infinite because \(\chi_{\beta_c}(0)=\infty\). This manuscript does not insert an infinite zero-field susceptibility as a probability normalizer or exchange a temperature limit with a zero-endpoint integral.

## 8. Sources, formation and execution scope

The full source identities and actual reading scopes are recorded in the [source ledger](../input/batch24-disagreement-source-ledger.md). The repository pin used for read-only intake is 7b44c29b46a354d43618455c941938bae1c41501.

- **Percus–Lebowitz.** J. L. Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), 87–92, [author PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). All returned renderer text LF0–201 was read. The adopted classical scope is the original duplicate-variable law, domain partition product and GKS/FKG mechanism, especially (2.8) and (2.13)–(2.17). No source-page image reading is claimed in this task. DR1–3 derive the factors directly, avoiding reliance on the source's damaged OCR or displayed normalization slips.
- **P337 CC and complete review.** Both were read in full at the stated pin. Their explicit domain proof and finite reveal argument are used with full credit. Their glued-plane conditional law, H2/G consequences and normalization are not substituted for the two-independent-replica law here.
- **Own query-bridge.** The finite setup/query passages and complete Section 8, including its finite FK boundary coupling, complete-allocation repair and source-scope discussion, were read. The exact new use is the coupling in DR13 and its averaged positive-field payment DR14. No fresh audit of its other source-information ancestors or whole-file reading is claimed.
- **Own CMR/source completion.** cmr-source-sufficiency.md was fully read; current-fk-completion.md Sections 1–5 were read for the physical local spin/coin convention and scope. The red refinement and its source-likelihood theorems are not used to replace the present law. No new CMR representation or source-current coupling is claimed.
- **Own TF22.** The complete earlier author manuscript and its independent review were read in the preceding batch. Its positive-interval bounds and exact flow, specifically TF14–25, are reread and used at their published scope. This manuscript's author and root were TF22 development contributors; this is not a second independent review of that ancestor.

Root proposed the positive-field independent-replica domain direction, the root-normalized susceptibility derivative and the need for a paid infinite passage. The author developed the bounded local response formulation, the positive-field typed-blue approximation, the actual decreasing agreement-mean version, the exhaustive bounded-observable reveal formula and the diagonal contribution. Root checked the checkpoint and the two-index tail strategy during development. Neither contributor is an independent reviewer of this manuscript.

There were no new mathematical programs, enumerations, simulations or old checker reruns. Shell/uv Python operations only read sources and calculate file identities. No repository, other unit, or Forum object was written by this author task. The original fixed-normalization full-mesh field law, positive non-Gaussian deficit, OS reconstruction, smooth separated kernels and full finite-image conformal covariance remain unproved.
