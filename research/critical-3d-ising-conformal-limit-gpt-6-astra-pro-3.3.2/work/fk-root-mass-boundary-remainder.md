# The FK root-mass boundary remainder
Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Proposed own path: work/fk-root-mass-boundary-remainder.md.
Authors: root, frontier_338_3310, and contributing coauthor fk_bridge_check. Frontier_338_3310 derived the exact-cluster partition ratio, positive remainder, fixed-domain passage, root-susceptibility interface, and boundary interpolation. Root supplied the explicit induced nearest-neighbor pendant diagnostic and the GKS union-missing-edge observation. Fk_bridge_check independently reconstructed the ratio, diagonal root-set coupling, random-domain formula, and color interpretation as contributing author work. None of these contributions is a complete nonauthor review. The canonical links the [complete nonauthor review](review-fk-root-mass-boundary-remainder.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.
The result isolates exactly what the published free-box covariance estimate leaves unpaid in the published root-mass FK confinement problem. It supplies no uniform positive confinement, bounded boundary-response budget, positive Binder floor, pure-power normalization, or full non-Gaussian conformal scaling limit. The prescribed critical free state and all original final quantifiers remain unchanged. The new FRA source is later than the earlier frontier79 intake snapshot; it is adopted separately below, without changing that frozen historical intake.
## 1. Finite laws and normalization
For real s>=0, B_s={x in Z^3: |x|_infinity<=s}; thus B_s=B_{floor s}. Cube radii used below have this convention throughout.
First let H be a finite induced subgraph of the cubic lattice, let A be an induced vertex subset containing the physical root 0, and let I be a finite observation set with 0 in I and I contained in A. Edges retain their actual couplings J_e>=0, all finite. The finite identities also hold on any finite ferromagnetic pair graph. For a vertex set D, use zero field and free boundary, with
\[
 Z_D=2^{-|D|}\sum_{\sigma_D}
 \exp\!\left(\sum_{e\in E(D)}J_e\sigma_{e_-}\sigma_{e_+}\right),
 \quad Z_\varnothing=1,\qquad
 G_D(x,y)=\langle\sigma_x\sigma_y\rangle_D .
 \tag{FBR1}
\]
Isolated vertices contribute one to Z. Deleted vertices may equivalently remain as independent zero-field isolated spins on one common vertex set. The physical FK law phi_D has q=2 and p_e=1-exp(-2J_e). Its Edwards--Sokal marginal is exactly this Ising law. If v_e=exp(2J_e)-1 and k_D(omega) counts all clusters, including isolated vertices, then
\[
 {\cal Z}_D=\sum_{\omega\subset E(D)}2^{k_D(\omega)}
                 \prod_{e\in\omega}v_e
 =2^{|D|}\exp\!\left(\sum_{e\in E(D)}J_e\right)Z_D .
 \tag{FBR2}
\]
Closed edges have weight one in this FK polynomial convention. Write K_D=K_D(0), mu_D(K)=phi_D(K_D=K), and
\[
 \chi_{D,I}=\sum_{x\in I\cap D}G_D(0,x),\quad
 W_I(K)=|K\cap I|,\quad
 {\cal E}_H(I,A)=E_{\phi_H}[W_I(K_H);K_H\not\subset A].
 \tag{FBR3}
\]
Set chi_{D,I}=0 when 0 is not in D. When 0 is in D, the root diagonal is retained. In particular chi_{A,I}>=1. No source weighting or FK parameter is changed by the following identities.
## 2. Exact-cluster weights and the positive remainder
For 0 in K contained in A, let C_K(v) be the sum of product v_e over connected spanning subgraphs of the induced graph on K; C_{ {0} }=1. A root cluster equal to K has all crossing edges closed, internal connected weight C_K, and a free exterior. Consequently
\[
 \mu_H(K)=\frac{2C_K(v){\cal Z}_{H\setminus K}}{{\cal Z}_H},
 \qquad
 \mu_A(K)=\frac{2C_K(v){\cal Z}_{A\setminus K}}{{\cal Z}_A}.
 \tag{FBR4}
\]
For sets of positive mu_A mass, division and FBR2 give
\[
 \boxed{\quad
 s_A^H(K):=\frac{\mu_H(K)}{\mu_A(K)}
 =e^{-J(K,H\setminus A)}
   \frac{Z_A Z_{H\setminus K}}{Z_H Z_{A\setminus K}},
 \quad}
 \tag{FBR5}
\]
where J(K,H\setminus A) sums the couplings of edges joining those two sets. The connected-graph factor and powers of two cancel. The uncancelled edge exponential is exactly the displayed negative crossing sum. It must not be dropped. A zero mu_A set has C_K=0 and zero mu_H mass, so it contributes zero without a conditional-law division.
For completeness, the partition inequality uses the standard finite zero-field GKS inequalities. On a common vertex set,
\[
 \partial_{J_e}\partial_{J_f}\log Z
 =\operatorname{Cov}(\sigma_{e_-}\sigma_{e_+},
                     \sigma_{f_-}\sigma_{f_+})\ge0,
 \qquad
 Z(E_1)Z(E_2)\le Z(E_1\cap E_2)Z(E_1\cup E_2).
 \tag{FBR6}
\]
The second statement follows by integrating the first over the two disjoint edge increments above their intersection. Take E_1=E(A), E_2=E(H\setminus K). Their intersection is E(A\setminus K). Their union omits the edges from K to H\setminus A. Adding these nonnegative couplings increases Z by first GKS. Thus
\[
 Z_AZ_{H\setminus K}\le Z_{A\setminus K}Z_H,\qquad
 0<s_A^H(K)\le e^{-J(K,H\setminus A)}\le1,\qquad
 \mu_H(K)\le\mu_A(K).
 \tag{FBR7}
\]
This is pointwise domination of exact contained-root-set probabilities, not a claim that every exact-cluster event is increasing.
The contained contribution to chi_{H,I} is sum_{K subset A}W_I(K)mu_H(K). Subtract this and add chi_{A,I}. The result is the exact positive decomposition
\[
 \boxed{\quad
 {\cal E}_H(I,A)
 =(\chi_{H,I}-\chi_{A,I})+{\cal R}_H(I,A),\qquad
 {\cal R}_H(I,A)
 =E_{\phi_A}[W_I(K_A)(1-s_A^H(K_A))]\ge0 .
 \quad}
 \tag{FBR8}
\]
The first term is nonnegative by free-domain GKS. Hence a small upper bound on chi_{H,I}-chi_{A,I} alone does not upper-bound the escape mass: it controls just the first summand of FBR8.
## 3. A diagonal monotone coupling of the root sets
Ordinary FK stochastic monotonicity gives mu_A <=_st mu_H for the inclusion order on root sets. One can obtain it by putting both laws on H, setting the smaller law's edges outside A to zero, and using ordered FK edge heat baths. The conditional opening probabilities are p_e and p_e/[p_e+2(1-p_e)], according to whether the endpoints are connected without that edge; the shared-uniform finite heat-bath construction preserves the order. This standard construction is also written out in BS Section 2 and JB Section 3.
There is a particular root-set coupling which agrees whenever the larger root set stays in A. Let alpha be mu_H restricted to sets contained in A, and set
\[
 \nu=\mu_A-\alpha,\qquad \eta=\mu_H-\alpha .
 \tag{FBR9}
\]
By FBR7 both are nonnegative; they have the same total mass. Subtracting alpha from the stochastic-order inequalities shows nu <=_st eta. Apply the standard finite-poset stochastic-order coupling theorem, equivalently the finite Strassen/max-flow theorem, to these residual measures. Its finite form follows by a transport network with allowed arrows K to L only when K subset L: every source-subset cut is paid because its upward closure has at least the corresponding target mass. Add the diagonal coupling of alpha. If the residual mass is zero only this diagonal part is needed. The resulting root sets satisfy
\[
 K_A\subset K_H,\qquad
 K_H\subset A\ \Longrightarrow\ K_A=K_H.
 \tag{FBR10}
\]
This is a root-set coupling. No assertion is made that an arbitrary monotone coupling of entire edge configurations enjoys its extra diagonal property. In this coupling,
\[
 \chi_{H,I}-\chi_{A,I}
   =E|(K_H\setminus K_A)\cap I|,\qquad
 {\cal R}_H(I,A)=E[W_I(K_A);K_H\not\subset A].
 \tag{FBR11}
\]
The covariance loss counts newly added observation mass. The remainder counts already present inner-cluster mass that leaves with the whole enlarged cluster.
## 4. A random-domain and color interpretation
Explore in phi_H every FK cluster meeting O=H\setminus A. Start from all vertices of O and query only edges incident to already reached vertices, adding a vertex whenever an open edge reaches it. At termination let D be the unreached set; D is contained in A. Edges between D and the explored set have been found closed, and no edge with both endpoints in D was queried. Conditional on this full exploration record, the unqueried graph on D has precisely the free FK law. This is also immediate from factorization of the finite FK polynomial, including its cluster factor.
For 0 in D, its full cluster stays in A, while 0 outside D means that it reaches O. Conditional free FK on D therefore gives
\[
 \sum_{x\in I}\phi_H(0\leftrightarrow x,K_H\subset A)
 =E\chi_{D,I},\qquad
 \boxed{\ {\cal R}_H(I,A)=\chi_{A,I}-E\chi_{D,I}\ge0.\ }
 \tag{FBR12}
\]
The last inequality holds for every realized D by free-domain comparison. The missing term is thus a susceptibility loss after deleting the vertices reached by outside clusters, not the deterministic free-box covariance loss.
There is a compatible spin interpretation. In the finite Edwards--Sokal coupling reveal the complete FK geometry and all spins in O; call this sigma-field H_out. A vertex's conditional spin mean is its known outside-cluster color if its cluster meets O, and zero otherwise. Independent fair cluster colors give
\[
 \operatorname{Cov}\!\left(E[\sigma_0\mid H_{\rm out}],
                           E[\sigma_x\mid H_{\rm out}]\right)
 =\phi_H(0\leftrightarrow x,K_H\not\subset A).
 \tag{FBR13}
\]
The unconditional means are zero. Revealing only outside spins is a smaller record; prediction variance contraction supplies a lower bound on the richer record's quadratic form, not the needed upper bound. For root--source cross terms, PSD order must not be replaced by entrywise order. Neither this record nor the random domain D is CM's spin-grid record.
## 5. The actual boundary-response cost
For fixed finite H,A, let J_e(t)=tJ_e on crossing edges partial_H A, and J_e(t)=J_e otherwise, 0<=t<=1. Let G_{H,t}(e) denote the correlation of the two endpoints of edge e in this genuine zero-field free model. Define G_{H\setminus K,t}(e)=0 if e has an endpoint in K; this is the expectation obtained by keeping deleted vertices isolated on the common vertex set. All other correlations use the induced complement with the same crossing interpolation.
Define L_A^H(K)=-log s_A^H(K). At t=0 the outside factors of the two partitions cancel, while at t=1 the full ratio in FBR5 is restored. Differentiating finite log partitions proves
\[
 \boxed{\quad
 L_A^H(K)=J(K,H\setminus A)+
 \int_0^1\sum_{e\in\partial_H A}J_e
 [G_{H,t}(e)-G_{H\setminus K,t}(e)]\,dt .
 \quad}
 \tag{FBR14}
\]
Each difference is nonnegative by GKS, including edges incident to an isolated deleted spin. Every graph on this path is ferromagnetic. The elementary bound by one gives
\[
 0\le L_A^H(K)\le2\sum_{e\in\partial_H A}J_e.
 \tag{FBR15}
\]
It supplies only a surface finite-energy bound for cubic boxes.
A further explicit upper budget is available for separated deletion. Suppose no vertex of K is incident to partial_H A; for cubes it suffices that K subset B_S and T>=S+2. Let E_K contain all edges of H incident to K. It is then disjoint from partial_H A. Multiply couplings in E_K by u in [0,1], simultaneously retaining the t interpolation at the outer boundary. Differentiation in u yields
\[
 G_{H,t}(e)-G_{H\setminus K,t}(e)
 =\int_0^1\sum_{f\in E_K}J_f
 \operatorname{Cov}_{H,t,u}
 (\sigma_{e_-}\sigma_{e_+},\sigma_{f_-}\sigma_{f_+})\,du .
 \tag{FBR16}
\]
At u=0 all K spins are isolated, which gives exactly the deleted correlation. For the uniform cubic critical couplings, the standard zero-field Lebowitz four-spin covariance inequality and GKS domination by the original infinite free two-point function G give
\[
 \boxed{\quad
 L_A^H(K)\le {\cal J}_A(K):=
 \sum_{e\in\partial_H A}\sum_{f\in E_K}J_eJ_f
 \{G(e_--f_-)G(e_+-f_+)
   +G(e_--f_+)G(e_+-f_-)\}.
 \quad}
 \tag{FBR17}
\]
There is no direct J(K,H\setminus A) term in this separated case. The Lebowitz inequality is an imported standard Ising inequality, not a sign assertion for higher cumulants. All weakened-coupling and deleted graphs are dominated by the original critical graph, so no estimate in an unverified tilted law is substituted.
The original bound G(z)<=C/(1+|z|_infinity), also following from BS17 with n=1 and bounded short distances, gives for A=B_T, K subset B_S, T>=S+2,
\[
 {\cal J}_A(K)\le
 C|K|\frac{(1+T)^2}{(T-S-1)^2}.
 \tag{FBR18}
\]
There are O((1+T)^2) crossing edges and at most 6|K| incident edges; all paired endpoints are separated by at least a fixed positive multiple of T-S-1 for the stated range, with integer rounding absorbed in the constant. For T>=2S+4 this is merely C|K|. This budget is not a uniform mass-biased O(1) estimate. No growth bound for the actual L is inferred from a diverging upper bound.

## 6. Fixed-domain passage to the original critical law
Now fix the prescribed zero-field nearest-neighbor cubic Ising free state at beta_c, with its physical free FK marginal phi and G(x-y)=<sigma_x sigma_y>. All H in this section are genuine increasing outer free boxes, with every internal edge coupling beta_c. First fix finite A and I. For a fixed 0 in K subset A, the event K_H=K is determined by the finitely many edges within K and crossing its vertex boundary. Local free FK convergence gives
\[
 \mu_H(K)\longrightarrow\mu_\infty(K):=\phi(K(0)=K),\qquad
 s_A^H(K)\longrightarrow
 s_A^\infty(K):=\mu_\infty(K)/\mu_A(K).
 \tag{FBR19}
\]
The quotient is used only on the positive mu_A support. Finite energy and a positive connected internal graph give mu_infinity(K)>0 on that support. There are finitely many K subset A, so all contained-root-set sums pass term by term. Original fixed-site two-point functions converge to G. Therefore
\[
 \boxed{\quad
 {\cal E}(I,A)
 =(\chi_I-\chi_{A,I})+
 E_{\phi_A}[W_I(K_A)(1-s_A^\infty(K_A))],\qquad
 \chi_I=\sum_{x\in I}G(x).
 \quad}
 \tag{FBR20}
\]
Here E(I,A)=E_phi[W_I(K(0));K(0) not subset A]. No infinite partition Z is defined: s_A^infinity is a probability ratio or the fixed-A outer-box limit in FBR19.
FBR14 also passes at fixed A,K. Once H contains all neighbors of A the crossing-edge list is fixed and finite. For each t the weakened-coupling free spin correlations, with or without K deleted, have their cofinal free-volume limits; each is bounded by one. Dominated convergence passes the integral. Let G_t and G_{K^c,t} denote those actual free limits, with the latter correlation zero on an edge touching K. Then
\[
 \boxed{\quad
 L_A(K):=-\log s_A^\infty(K)
 =J(K,A^c)+\int_0^1\sum_{e\in\partial A}J_e
       [G_t(e)-G_{K^c,t}(e)]\,dt .
 \quad}
 \tag{FBR21}
\]
The complement law here is the genuine induced deletion, with the same remaining couplings. The bounds FBR15 and, in the separated case, FBR17 pass as well. This proves the fixed-domain identity before any source radius is allowed to vary.
One may also explore the clusters meeting A^c directly. Whether a vertex of A reaches A^c is decided by its path up to first exit, using only edges inside A and crossing its boundary; hence the unreached set is a finite-window function. The infinite-state random-domain version of FBR12 follows alternatively from its finite probabilities or from the fixed-A complete exploration. No mixing or convergence rate uniform in growing A is asserted.
## 7. What the published BS proof pays for every real radius
Take real R>=1 and T>=R, I=B_R, A=B_T. Put
\[
 \chi_R=\sum_{x\in B_R}G(x),\quad
 \chi_{R,T}^{\mathrm f}=\sum_{x\in B_R}G_{B_T}^{\mathrm f}(0,x),\quad
 d_{R,T}=\chi_R-\chi_{R,T}^{\mathrm f},\quad
 \delta_{R,T}=d_{R,T}/\chi_R .
 \tag{FBR22}
\]
The quantities are defined for every such pair; chi_{R,T}^f>=1 and 0<=delta<1.
The imported all-scale statements are exactly BS11 and BS16--17 in Ising 3.3.9, not its normalized smooth-source theorem used without adaptation. Write r=floor R>=1, t=floor T. For the integer cube B_t, BS11 gives the six reflected-image bound. BS17 gives the following bound for every integer n>=1:
\[
 0\le G(x)-G_{B_t}^{\mathrm f}(0,x)
 \le\sum_{i=1}^3\sum_{\epsilon=\pm}G(x^{i,\epsilon}),
 \qquad
 G(z)\le C\,\frac{\chi_n}{n^2|z|_\infty}
       \quad(|z|_\infty\ge6n).
 \tag{FBR23}
\]
Here x^{i,epsilon} is reflection of x across coordinate face x_i=epsilon t. The first display includes x=0 by its trivial zero left side. BS's proof works in the actual critical free state: its reflected-image input uses finite first-hit backbone upper inclusions before a fixed-box outer limit, and its susceptibility comparison is valid on all scales. Neither a high-dimensional power law nor a regular-scale/SQ restriction is imported.
If T>=16R, then t>=T/2 and every reflected separation is at least 2t-r>=T-R>=15R>=6r. Summing FBR23 with n=r over (2r+1)^3 sites gives
\[
 \boxed{\quad
 0\le d_{R,T}\le C\frac RT\chi_R,\qquad
 0\le\delta_{R,T}\le C\frac RT
 \quad(R\ge1,\ T\ge16R).
 \quad}
 \tag{FBR24}
\]
Integer rounding changes only a universal constant. This is a root-susceptibility consequence of the published BS proof, not a new reflected-image theorem. No smooth-source normalizer, signed-source martingale, fixed power, or exponent assumption is inserted. For 1<=R<=T<16R the definitions and exact identities still hold, but this proof claims only the trivial delta<1.
## 8. The actual free mass bias and its unpaid Laplace factor
Define two distinct probability laws:
\[
 d\nu_R=\frac{|K(0)\cap B_R|}{\chi_R}\,d\phi,\qquad
 d\nu_{R,T}^{\mathrm f}
 =\frac{|K_{B_T}(0)\cap B_R|}{\chi_{R,T}^{\mathrm f}}\,
   d\phi_{B_T}^{\mathrm f}.
 \tag{FBR25}
\]
The first is precisely the original mass bias of CM/FRA; the second is an actual finite-free-box mass bias. The root is always in B_R, so their denominators and mass weights are nonzero. Set L_T(K)=L_{B_T}(K), evaluated on the finite root-set support in the second law. Dividing FBR20 by chi_R proves
\[
 \boxed{\quad
 \nu_R(K(0)\subset B_T)
 =(1-\delta_{R,T})
 E_{\nu_{R,T}^{\mathrm f}}e^{-L_T(K_{B_T})},
 \qquad
 \frac{{\cal E}(R,T)}{\chi_R}
 =\delta_{R,T}+
 (1-\delta_{R,T})
 E_{\nu_{R,T}^{\mathrm f}}(1-e^{-L_T(K_{B_T})}).
 \quad}
 \tag{FBR26}
\]
Here E(R,T) is exactly CM14. The second factor in the first identity is the unpaid transfer target. A small delta does not lower-bound it.
For p in [0,1], ell>=0, and eta>0, elementary bounds on exp(-L) give
\[
 \begin{aligned}
 \nu_{R,T}^{\mathrm f}(L_T\le\ell)\ge p
 &\ \Longrightarrow\
 \nu_R(K(0)\subset B_T)\ge(1-\delta_{R,T})p e^{-\ell},\\
 \nu_R(K(0)\subset B_T)\ge\eta
 &\ \Longrightarrow\
 \nu_{R,T}^{\mathrm f}(L_T\le\ell)
 \ge\frac{\eta}{1-\delta_{R,T}}-e^{-\ell}.
 \end{aligned}
 \tag{FBR27}
\]
Negative lower bounds may be replaced by zero. The reverse statement assumes its premise is possible, hence eta<=1-delta. Indeed, if q=nu_free(L<=ell), then E exp(-L)<=q+exp(-ell). Also Jensen gives
\[
 E_{\nu_{R,T}^{\mathrm f}}L_T\le C_*
 \ \Longrightarrow\
 \nu_R(K(0)\subset B_T)\ge(1-\delta_{R,T})e^{-C_*}.
 \tag{FBR28}
\]
These are conditional criteria, not established uniform estimates. A bounded positive quantile suffices; bounded mean is stronger and is not asserted necessary. The elementary Laplace/quantile step parallels already published FRA17 and is credited as the same elementary mechanism for a different exact experiment.
For a fixed c with c>=16 and C/c<1, take T=cR, with the lattice-cube convention above. A uniform positive Laplace factor in FBR26 would combine with CM15 to give, for integer grid spacing a_grid>=4T+2,
\[
 m_{a_{\rm grid}}
 \ge\frac{\chi_R}{8}(1-\delta_{R,T})
       E_{\nu_{R,T}^{\mathrm f}}e^{-L_T}.
 \tag{FBR29}
\]
The symbol m here is CM's original spin-grid conditional-variance density, not a current mass. CM15, including its independent nonnegative geometry remainder, is an adopted input. Formula FBR29 does not estimate that separate geometry remainder or close the Laplace factor.
FBR15 only gives E exp(-L_T)>=exp(-C T^2), the already recognized surface finite-energy cost. FBR18 does not repair this: even if separated root sets could first be retained, its C|K| majorant is not uniformly integrable without normalization under a growing mass bias. In fact E_{nu_free}|K|>=E_{nu_free}W_R>=E_{phi_A}W_R=chi_{R,T}^f by Cauchy--Schwarz. Along T=cR with C/c<1 this last quantity diverges with chi_R. This diagnoses the inadequacy of that particular upper budget; it is not a lower bound on L_T or a proof that the desired positive quantile fails.
## 9. The induced nearest-neighbor pendant diagnostic
The following example is a generic missing-term test, not a counterexample for full cubic outer boxes or the prescribed infinite state. Let T be a positive integer, A=B_T, u=(T,0,0), v=(T+1,0,0), and H=A union {v}, with all induced nearest-neighbor edges at the same beta_c. The added vertex has only the neighbor u in H. Summing its spin gives the constant factor 2 cosh(beta_c), so the entire spin marginal on A is unchanged. The FK bridge is independent of the inner FK configuration and opens with probability tau=tanh(beta_c). Thus for every B_R subset A,
\[
 \boxed{\quad
 \chi_{H,B_R}-\chi_{A,B_R}=0,\qquad
 {\cal E}_H(B_R,A)
 =\tau\sum_{x\in B_R}\phi_A(0\leftrightarrow x,\ 0\leftrightarrow u)>0 .
 \quad}
 \tag{FBR30}
\]
The positivity follows already from x=0 and a positive-probability path in A from 0 to u. An added leaf cannot create a new connection between two vertices of A; its attachment can nevertheless carry an existing root cluster outside A.
The ratio in FBR5 becomes
\[
 s_A^H(K)=
 \begin{cases}
 1,&u\notin K,\\
 e^{-\beta_c}/\cosh(\beta_c)=1-\tanh(\beta_c),&u\in K.
 \end{cases}
 \tag{FBR31}
\]
This verifies the otherwise easy-to-miss edge exponential. It rules out a generic bound of escape mass by a constant times the free-box two-point difference, even within finite induced nearest-neighbor cubic shapes at the same coupling. It does not rule out an additional estimate exploiting the full exterior of Z^3. Root proposed this concrete diagnostic; the authors checked both the spin and FK calculations.
## 10. Sources, relation to existing work, and limits
CM already defines the mass-biased confinement target and proves its grid consequence. BS already controls actual free-boundary covariance loss through reflected images and all-scale susceptibility. FRA already proves root-source-preserving mass moments, ordinary-arm to mass-bias comparisons, fixed-window IIC limits with the moving-window limitation, and the current/complement attachment formula. These are credited results, not rediscovered conclusions.
FBR26 has a different intermediate law from FRA16: it uses the actual finite-free FK root set and its exact external completion ratio. It does not replace FRA's single-current complete component, root-endpoint law, or induced-complement FK by another law. The source-dependent FK spin-color couplings of BS/JB control source differences or moments; the diagonal construction here is a root-set coupling. The magnetic cosh tilt and its entropy/variance costs in MC are different from this zero-field domain-completion ratio. Similarity of partition or Laplace formulas is not an identification of their measures.
Finite GKS, Edwards--Sokal factorization, FK domain Markov property, the finite-poset coupling theorem, and the ordinary Lebowitz covariance bound are standard imported tools. Their finite applications are shown above. SPC8 already records the same GKS partition-supermodularity mechanism; FBR does not claim a new partition inequality. SPC is authored by peer_survey_b and the root of Ising 3.3.5. That source-local root label is not attributed to the present Ising 3.3.2 root.
All source objects below are in TheorySwampland/ising-model. P338, P339, P333 and P335 denote research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/, ...3.3.9/, ...3.3.3/, and ...3.3.5/, respectively. The earlier intake pin is cc0e236eb3384b932223e6f150f04412ed4da9d5; the later FRA/related-path pin is cfadd1ee6f580f22b2f22d2111ae5d0b2a19f99d.
| Source path | Actual Git blob; UTF-8 bytes / literal LF | SHA-256 | This branch's actual reading and use |
|---|---|---|---|
| P338/work/contact-mass-batch-03.md (CM) | 579875774d753b5961f78855a62c59a88dc896ed; 16351 /283 | 0c6aa74384fb7859c5e53fc02f4a771c80dc4df603cf9395a10853ac4522683e | Full LF1–283 read at 23:00:26 UTC; whole identity recovered at 23:37:45. CM14–17 and CM15 grid consequence used; no claim of a fresh full ancestor review. |
| P339/work/boundary-scale.md (BS) | 8b43886278ba9d2129945e87e7a6e660b38796e9; 35600 /620 | 2e50f8ef469f33b51668371cb58ffefc7f7cba204d653a30421462b9d62fab12 | Full LF1–620 completed 23:18:53; LF159–274 freshly reread 23:44:48 for BS11, finite reflection passage, BS16–17, and rounding. Root bound FBR24 is explicitly derived here. |
| P333/work/root-mass-fk-moments-and-current-attachment.md (FRA) | 9a21a9b4703d41a7cdc7432317b9fa58ca84cf5c; 16958 /207 | 4d7ca766d80c371cb57b139bc56eca8c49d608f2fcc8bc5fc20fda01288ba195 | Full LF1–207 read 23:34:23; later fixed commit/path matched 23:37:45. All distinctions and existing interfaces above checked; its review and primary ancestry were not freshly read. |
| P335/work/single-positive-component-capacity.md (SPC) | 950e634ffc6b50741c7e857a4304aa2934ba6e39; 23400 /329 | ff6048c3f9b8a675bbc1d02ac1132d7275890c8bcfe02e0288554c952b44bcc1 | Actual LF1–196 and LF314–329 read 23:30:04–25, plus selected LF302. Path and whole hash checked by 23:30:51. SPC8's standard partition mechanism is credited; its current-capacity conclusions are not premises. |
| P339/work/joint-boundary-response.md (JB) | c5bb078f6fbbb7f38f7c58fb556e2b76d6d52894; 19441 /311 | 23ded2635a774a9e3013e83c30469dc90b13dbfec2a773f2613b4c8d0fe23b89 | Whole fetched/hashed at later pin 23:44:48; heading/key-line scan and LF86–120 read by 23:44:53. Only the specific existing common-color coupling was compared; no full-manuscript reading or adoption of its field theorem is claimed. |
| P339/work/magnetic-cluster.md (MC) | 5cb7c7784b90c07984793fbbf314c85e95acd31e; 16174 /343 | ea9b4768d93453ca9e121a3185ab8d6b971b9fc9bdc65ffde1ed86f3bab7c702 | Whole fetched/hashed 23:44:48; heading/key-line scan and LF190–239,327–343 read by 23:44:53. Its magnetic change-of-law costs were compared only; no full proof review or new application is claimed. |
All displayed times are 2026-10-08 UTC. The author's functions store loss was actually observed at 23:18:28; the source ledger distinguishes preserved tool-history readings from later whole-object recovery. BS was recovered and hash-matched before its complete 23:18:53 reading. CM was recovered without pretending that recovery was a second full semantic review.
The finite-poset theorem and standard Ising inequalities are invoked in their stated forms; no new external-primary or literature-exhaustiveness audit is claimed. BS retains credit to CJN for the reflected-image inequality and to Aizenman--Duminil-Copin for MMS/sliding susceptibility; FBR uses its explicitly read reconstruction and does not claim to have freshly read those complete papers. The author performed no simulation, finite-current enumeration, or numerical beta_c fitting. Symbolic finite identities and analytic inequalities, not a numerical checker, carry the conclusions.
No estimate of the mean or a positive bounded-cost quantile of L_T under nu_{R,T}^f has been established here. FRA's root-mass exponential moments do not on their own estimate the dependence of that mass on this boundary interaction cost. No whole-current containment or fixed-window IIC assertion is substituted for the moving root-mass event. All original normalization, non-Gaussianity and conformal-limit gaps remain as stated at the start.
This complete author manuscript is held in memory only. It requires a separate complete nonauthor review before adoption. No new blob, file, tree, commit, ref or Forum object has been written under this task. Any further exploration after the freeze is not a premise of this frozen manuscript.

Author freeze: 2026-10-08 23:49:56 UTC. The complete 310-LF pre-freeze body and all 31 full displays FBR1–FBR31 were read and checked in memory; this freeze line was checked in context. This exact author body is frozen for a new complete nonauthor review. No save attempt has occurred. Later exploratory deductions are separate and are not premises of this frozen text. The pending-review and memory-only statements at raw LF310 and in this final paragraph describe the author freeze on 2026-10-08, before the subsequent authorized immutable saves and the independent review; they are retained as historical text. The exact raw was subsequently saved as 1769229441b97db1b71e81de38c3dbd1d2bfd9da and fully read back at 2026-10-08 23:51:03 UTC. Its separately actual complete raw-review prefix is b3059b2f7095f6ab54be8087ca4c3ba199d6d800, 38371 B /180 literal LF, SHA-256 e39ef2120c7ae15635b9c28040952df9b6cd9cd9dc6ca7d52eed626c479547b8, read back at 2026-10-09 00:04:29 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
