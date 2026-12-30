# Native Ising pair kernels: association, separating pairs and exact response

Unit **Ising 3.3.6**. Developers: **/root/peer_survey_recent** for the preceding frozen NK checkpoint under root's direction; **/root/native_covariance_development** and **/root** for this complete continuation. The inherited single-multiplier identity is credited to **/root/peer_survey_early**. Dated **2026-10-12 UTC**. This is a complete author manuscript awaiting a separate full nonauthor review. It is not a review of any developer's work. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

The results concern one finite free zero-field ferromagnetic Ising model and its two actual independent replicas. They prove association of every common-root native-kernel row, a quantitative covariance interval when one pair separates the other, a universal one-half covariance-matrix ceiling, and monotonicity of fixed old common-root kernels under any finite sequence of strength increases incident to that root. The graph may have arbitrary overlapping cycles. The sign for general nonseparating disjoint pairs remains **OPEN**; no analytic counterexample is claimed.

## 1. The original law and native conditional moments

Let G=(V,E) be a finite undirected graph, with finite original strengths J_e>=0, free boundary and zero external field. Edges have distinct endpoints. Zero-strength edges may be retained or deleted. For B subset V, use normalized counting measure and define

\[
 Z_B(J)=2^{-|B|}\sum_{s\in\{-1,1\}^B}
 \exp\!\left(\sum_{e=uv\in E(B)}J_es_us_v\right),
 \qquad Z_\varnothing=1,
 \qquad g_S=E_\mu\sigma_S,
 \qquad \mu=\mu^{\mathrm f}_{G,J}.
\tag{NQ1}
\]

Here S is a vertex set, sigma_S is the product over S, and sigma_emptyset=1. Repeated marks in a product cancel by symmetric difference. Thus g_emptyset=1, and finite zero-field spin-flip symmetry makes odd moments zero. Finite GKS supplies nonnegativity of all moments and of covariances of spin monomials at nonnegative strengths. These are the named classical finite inputs retained from the fully read WB source and its complete paired review [WB, WBR]. The domain inequality actually needed below is proved in Section 2.

Take two independent samples sigma,sigma' from this one original law, and put eta_x=sigma_x sigma'_x, A={x:eta_x=+1}. The substitution sigma'=eta sigma gives the exact exponent

\[
 \sum_{e=uv}J_e(\sigma_u\sigma_v+\sigma'_u\sigma'_v)
 =\sum_{e=uv}J_e(1+\eta_u\eta_v)\sigma_u\sigma_v.
\tag{NQ2}
\]

Consequently, conditional on eta, sigma has independent free zero-field sectors on A and A^c, each at the native strengths 2J. Denote this conditional law by nu_eta. For every even set S, define K_S(eta)=E_nu_eta sigma_S. The exact allocation law and conditional moments are

\[
 \rho_J(\eta)=\frac{2^{-|V|}Z_A(2J)Z_{A^c}(2J)}{Z_V(J)^2},
 \qquad
 K_S(\eta)=G^{\mathrm f}_{A,2J}(S\cap A)
           G^{\mathrm f}_{A^c,2J}(S\cap A^c),
 \qquad E_{\rho_J}K_S=g_S.
\tag{NQ3}
\]

The notation G_B,L(R) means the free spin moment on B with strengths L and marked set R subset B, and equals one when R is empty. The factor 2^{-|V|} comes from the original pair counting factor 2^{-2|V|} and the 2^{|V|} conditional sign assignments for a fixed allocation. Every allocation has strictly positive mass. No endpoint bias, current source, FK marginal, or changed normalization is used.

For a pair S={i,j} of distinct vertices, NQ3 reduces to

\[
 K_{ij}(\eta)=\mathbf1_{\{\eta_i=\eta_j\}}
  G^{\mathrm f}_{A_i(\eta),2J}(i,j),
 \qquad A_i(\eta)=\{x:\eta_x=\eta_i\}.
\tag{NQ4}
\]

If the endpoints are disconnected inside that sector after deleting zero-strength edges, this free correlation is zero. The harmless diagonal convention is K_ii=1. For every even S, the following pointwise identities hold:

\[
 0\le K_S\le1,\qquad K_S(-\eta)=K_S(\eta),\qquad
 \eta_S K_S=K_S.
\tag{NQ5}
\]

The last identity follows because eta_S=-1 makes the number of minus-sector S marks odd, and therefore a free-sector factor in NQ3 vanishes. Global eta reversal preserves rho_J and exchanges its two sector factors. Each event eta_i=+1 has probability exactly one half. All statements so far use the actual finite original law.

## 2. Pinned allocation FKG, with the finite partition proof

For arbitrary fixed finite nonnegative strengths L, normalized free partitions obey

\[
 Z_B(L)Z_C(L)\le Z_{B\cup C}(L)Z_{B\cap C}(L).
\tag{NQ6}
\]

Here is the WB14–15 proof on the present definitions. Write M=B intersection C, X=B minus C, Y=C minus B, and first use unnormalized partitions. In the graph on M union X union Y, multiply the M–Y and X–Y strengths by s in [0,1], leaving all other strengths fixed. In the graph on M union Y, multiply the M–Y strengths by the same s. Define

\[
 L_0(s)=\log Z_{MXY,s}-\log Z_{MX}
        -\log Z_{MY,s}+\log Z_M.
\tag{NQ7}
\]

At s=0, the first and third graphs factor across Y, and L_0(0)=0. Differentiation of finite sums gives

\[
 L_0'(s)=
 \sum_{e\in E(M,Y)}L_e
  \bigl(\langle\sigma_e\rangle_{MXY,s}
       -\langle\sigma_e\rangle_{MY,s}\bigr)
 +\sum_{e\in E(X,Y)}L_e
  \langle\sigma_e\rangle_{MXY,s}\ge0.
\tag{NQ8}
\]

For each difference in the first sum, add X as isolated vertices and then turn on its nonnegative interactions; finite GKS makes the correlation increase. Every correlation in the second sum is nonnegative by GKS. This proves NQ6 for unnormalized partitions. The normalized powers of two cancel because |B|+|C|=|B union C|+|B intersection C|. Empty pieces and zero strengths are included.

Apply NQ6 to Z_A(2J). Apply it again after taking complements, which interchange union and intersection. Their product

\[
 w_J(A)=Z_A(2J)Z_{A^c}(2J)
\tag{NQ9}
\]

is log-supermodular. If disjoint sets P,M of vertices are pinned into A and A^c, the exact posterior is proportional to the same positive weight on the Boolean interval P subset A subset V minus M. That interval is a lattice, and the positive FKG lattice theorem therefore gives association of increasing real functions of A under every such membership-pinned posterior. This reproduces precisely the WB allocation ingredient used here. No blue-edge lattice condition or association after arbitrary closed-edge observations is assumed.

Domain enlargement also raises every fixed free even spin moment: embed a smaller induced graph in a larger vertex set with the additional vertices isolated, then turn on the missing nonnegative strengths. Finite GKS applies at each step. This is the kernel monotonicity used below, including when the kernel's prescribed strengths differ from the strengths defining rho_J.

## 3. Association of a whole common-root family

**Theorem 1 (common root).** Fix i in V. The native vector (K_ij:j in V minus {i}) is associated under the original unconditioned overlap law rho_J. Thus every two increasing real functions of that finite vector have nonnegative covariance.

**Proof.** Every coordinate is invariant under global eta reversal. Therefore the whole vector has the same law under rho_J as under rho_J conditioned on eta_i=+1: the two equally probable sign strata give identical vector laws. On that pinned space A contains i. Each K_ij is zero when j is absent from A, and is the nonnegative free correlation G_A,2J(i,j) when j belongs to A. Introducing j cannot decrease it, and subsequent domain enlargement cannot decrease it by GKS. Each coordinate is therefore increasing in A. Composing with any coordinatewise increasing function of the vector preserves this property. The pinned allocation FKG theorem of Section 2 proves the result. This is the shared-root argument of the preceding frozen NK checkpoint, with its finite proof and original normalization retained. **End of proof.**

A useful extension concerns fixed functions rather than conditional expectations. For each alpha in any finite index set, choose a predetermined ferromagnetic graph H_alpha on W_alpha subset V containing i and j_alpha, and fixed strengths L_alpha>=0. Define

\[
 F_\alpha(\eta)=\mathbf1_{\{\eta_i=\eta_{j_\alpha}\}}
 G^{\mathrm f}_{H_\alpha[A_i(\eta)\cap W_\alpha],L_\alpha}
       (i,j_\alpha).
\tag{NQ10}
\]

Exactly the same argument proves association of the entire vector (F_alpha) under rho_J. Neither the graphs nor their prescribed strengths have to coincide with those defining the actual overlap law. This does not identify these fixed functions as that law's conditional spin means; it proves their common-root monotonicity and association. The extension will allow old native kernels to stay fixed in Section 8.

**Several anchors with their condition retained.** Let R be a nonempty vertex set and let E_R say that all eta_r, r in R, agree. The whole family of native pair kernels with at least one endpoint in R is associated conditional on E_R. Indeed, reversal symmetry identifies its conditional invariant-vector law with its law under all eta_r=+1, r in R. Each listed kernel then increases in A, and the pinned allocation law is FKG. For one anchor E_R is the entire space, recovering Theorem 1. For several anchors its conditioning is not removed. Its finite probability is positive; both all-plus and all-minus anchor events have equal mass and together are E_R.

## 4. A universal covariance ceiling of one half

This theorem is not restricted to pairs. Let S_1,...,S_m be any finite list of even vertex sets, and define the covariance matrices C_original and C_native from the vectors (sigma_Sa) under mu and (K_Sa) under rho_J. Write A preceq B for positive-semidefinite matrix order.

**Theorem 2 (replica-average ceiling).**

\[
 \boxed{\quad 0\preceq C_{\mathrm{native}}
                  \preceq\tfrac12 C_{\mathrm{original}}.\quad}
\tag{NQ11}
\]

Moreover the residual C_original/2-C_native is entrywise nonnegative. In particular, for any even S,T,

\[
 \operatorname{Cov}_{\rho_J}(K_S,K_T)
 \le\tfrac12\bigl(g_{S\triangle T}-g_Sg_T\bigr).
\tag{NQ12}
\]

**Proof.** Set Y_S=(sigma_S+sigma'_S)/2. The original replicas are independent and identically distributed, so Cov(Y_S,Y_T)=Cov_mu(sigma_S,sigma_T)/2. Conditional on eta, the pointwise identity is Y_S=1_{eta_S=+1}sigma_S. By NQ5, E(Y_S|eta)=K_S. If

\[
 U_{S,T}(\eta)=\operatorname{Cov}_{\nu_\eta}(\sigma_S,\sigma_T),
\qquad
 R_{S,T}=E_{\rho_J}
   [\mathbf1_{\{\eta_S=\eta_T=+1\}}U_{S,T}],
\tag{NQ13}
\]

then the exact total-covariance identity is

\[
 \boxed{\quad
 \tfrac12 C_{\mathrm{original}}=C_{\mathrm{native}}+R.
 \quad}
\tag{NQ14}
\]

For each eta, the conditional covariance matrix of the vector Y is positive semidefinite; R is its average. Thus R is positive semidefinite. It is also entrywise nonnegative: nu_eta is a finite zero-field ferromagnet with the intersector strengths zero, and GKS gives U_S,T>=0. The prefactors in NQ13 are nonnegative. Since C_native is itself a covariance matrix, NQ11 and NQ12 follow. **End of proof.**

The positive-semidefinite lower bound in NQ11 does not assert entrywise nonnegativity of C_native. In particular, Theorem 2 alone does not settle the disjoint-pair sign. The constant one half is optimal uniformly over these finite models: Section 6 gives a single-edge variance ratio tending to one half through finite increasing strengths.

## 5. Pinning both endpoints of one pair

Let T={u,v} be a pair of distinct vertices, let S be any even vertex set, and put

\[
 \begin{gathered}
 r=g_T,\qquad s=g_S,\qquad h=g_{S\triangle T},\\
 D_{S,T}=h-rs=\operatorname{Cov}_\mu(\sigma_S,\sigma_T)\ge0,
 \qquad W=\eta_u\eta_v,\qquad p=\tfrac12(1+r^2).
 \end{gathered}
\tag{NQ15}
\]

Every original spin pattern has positive probability, so 0<=r<1. Independence of the original replicas and conditional expectation give

\[
 \begin{gathered}
 P(W=+1)=p,\qquad E(K_SW)=E(\sigma_S\eta_T)=r h,\\
 E(K_S\mid W=\pm1)=\frac{s\pm rh}{1\pm r^2},\\
 E(K_T\mid W=+1)=\frac{2r}{1+r^2},
 \qquad K_T=0\quad(W=-1).
 \end{gathered}
\tag{NQ16}
\]

The first conditional-mean difference is

\[
 E(K_S\mid W=+1)-E(K_S\mid W=-1)
 =\frac{2rD_{S,T}}{1-r^4}.
\tag{NQ17}
\]

Define c_T^+(S)=Cov_rho(K_T,K_S|W=+1). The other within-stratum covariance is zero because K_T vanishes on W=-1. The between-stratum term is p(1-p) times 2r/(1+r^2) times the right side of NQ17. Therefore

\[
 \boxed{\quad
 \operatorname{Cov}_{\rho_J}(K_T,K_S)
 =\frac{1+r^2}{2}\,c_T^+(S)
  +\frac{r^2}{1+r^2}D_{S,T}.
 \quad}
\tag{NQ18}
\]

This root-supplied identity is exact without any separation assumption, and includes r=0. It pins the two endpoints of T, unlike the earlier NK11 identity pinning one endpoint from each of two disjoint pairs. No sign for c_T^+(S) is inferred in the general case.

**Theorem 3 (a separating pair).** Form the positive-strength graph G_+ by retaining exactly the edges with J_e>0. Suppose every connected component C of G_+ minus {u,v} satisfies |C intersection S|<=1. Then

\[
 \boxed{\quad
 \frac{g_T^2}{1+g_T^2}
 \operatorname{Cov}_\mu(\sigma_T,\sigma_S)
 \le\operatorname{Cov}_{\rho_J}(K_T,K_S)
 \le\tfrac12\operatorname{Cov}_\mu(\sigma_T,\sigma_S).
 \quad}
\tag{NQ19}
\]

For S={x,y}, the hypothesis holds whenever S intersects T, and otherwise means exactly that x,y are in different components after deleting u,v. If the reversed pair separation also holds, exchange S,T to obtain the larger of the two lower coefficients g_T^2/(1+g_T^2) and g_S^2/(1+g_S^2). Arbitrarily dense subgraphs and overlapping cycles are allowed inside the components and at their attachments to T.

**Proof.** Global reversal fixes K_T,K_S and identifies their joint law under W=+1 with their law under eta_u=eta_v=+1. On this latter space, A contains T and K_T increases in A. If any vertex of S lies in A^c, take the connected component of the induced positive-strength minus-sector graph that contains it. That component lies in a component of G_+ minus T. By the hypothesis it contains exactly one S mark. Its free spin-flip symmetry makes its contribution to the conditional S moment zero. Thus K_S vanishes whenever any S mark is missing from A. If every S mark lies in A, NQ3 gives K_S=G_A,2J(S), which is nonnegative and increases under domain enlargement by GKS. Introducing the last missing S mark cannot decrease it. Hence K_S increases throughout the pinned allocation space. Pinned FKG gives c_T^+(S)>=0 in NQ18 and proves the lower bound. Theorem 2 gives the upper bound. **End of proof.**

The proof pays the even-set extension as well as the pair case. It does not require the components themselves to be trees or cacti. It requires the stated distribution of marks among the components; a general larger even set meeting T does not satisfy the hypothesis merely because it meets T.

## 6. Quantitative common-root covariance and an equality case

Take distinct i,j and any k different from i, allowing k=j. With b=g_ij, d=g_ik, e=g_jk, the shared-root specialization of NQ18 is

\[
 \operatorname{Cov}_{\rho_J}(K_{ij},K_{ik})
 =\frac{1+b^2}{2}\operatorname{Cov}_{\rho_J}
    (K_{ij},K_{ik}\mid\eta_i\eta_j=+1)
  +\frac{b^2}{1+b^2}(e-bd).
\tag{NQ20}
\]

The first covariance is nonnegative because its invariant-vector law is the membership-pinned law with i,j plus. Applying the same identity with j,k exchanged, and applying NQ12, gives

\[
 \boxed{\quad
 \max\!\left\{\frac{g_{ij}^2}{1+g_{ij}^2},
               \frac{g_{ik}^2}{1+g_{ik}^2}\right\}
 (g_{jk}-g_{ij}g_{ik})
 \le\operatorname{Cov}_{\rho_J}(K_{ij},K_{ik})
 \le\tfrac12(g_{jk}-g_{ij}g_{ik}).
 \quad}
\tag{NQ21}
\]

Thus shared-root native covariance retains an explicit fraction of the original spin-monomial covariance. That fraction depends on the original two-point correlations; no positive lower bound uniform in macroscopic separation is asserted.

For k=j, NQ20 also yields the exact variance decomposition

\[
 \operatorname{Var}_{\rho_J}K_{ij}
 =\frac{1+g_{ij}^2}{2}
    \operatorname{Var}_{\rho_J}(K_{ij}\mid\eta_i\eta_j=+1)
  +\frac{g_{ij}^2(1-g_{ij}^2)}{1+g_{ij}^2}.
\tag{NQ22}
\]

The second term is therefore a universal lower bound. On a graph consisting of a single edge ij, let b=tanh J_ij. Direct finite two-spin algebra gives K_ij=tanh(2J_ij)=2b/(1+b^2) on eta_i eta_j=+1 and K_ij=0 otherwise. Its conditional variance in NQ22 is zero, so the lower bound is attained exactly. The ratio Var K_ij / Var_mu(sigma_i sigma_j) is b^2/(1+b^2), tending to one half as J_ij tends to infinity through finite strengths. This verifies the sharp uniform constant stated after Theorem 2. These are analytic formulas, not computed examples.

## 7. The exact remainder for general disjoint pairs

Let i,j,k,l now be distinct, S={i,j}, T={k,l}, and H=E_nu_eta(sigma_i sigma_j sigma_k sigma_l). Let Omega_0 mean all four eta signs agree. Let Omega_ab|cd mean eta_a=eta_b=-eta_c=-eta_d, with all unmarked allocations unrestricted. If an eta sector contains an odd number of these four marks, H vanishes. On a two-and-two event, the two sectors are independent and H is the product of the native correlations in that event's pairing. On Omega_0, write U_ij;kl=H-K_ij K_kl>=0 by native GKS.

The exact original replica identity is

\[
 g_{ij}g_{kl}=E_\rho[\eta_k\eta_l H].
\tag{NQ23}
\]

The eta multiplier is plus on Omega_0 and Omega_ij|kl and minus on the other two pairings. Consequently the prior NK8 decomposition is

\[
 \begin{aligned}
 \operatorname{Cov}_{\rho}(K_{ij},K_{kl})
 ={}&E_\rho[\mathbf1_{\Omega_{ik|jl}}K_{ik}K_{jl}]
    +E_\rho[\mathbf1_{\Omega_{il|jk}}K_{il}K_{jk}]\\
    &-E_\rho[\mathbf1_{\Omega_0}U_{ij;kl}].
 \end{aligned}
\tag{NQ24}
\]

All three expectations use exactly NQ3. Subtracting NQ23 from E H=g_ijkl also identifies the sum of the first two nonnegative terms as D_S,T/2. Thus NQ24 and Theorem 2 agree in the simpler exact form

\[
 \boxed{\quad
 \operatorname{Cov}_{\rho}(K_{ij},K_{kl})
 =\tfrac12\bigl(g_{ijkl}-g_{ij}g_{kl}\bigr)
  -E_\rho[\mathbf1_{\Omega_0}U_{ij;kl}].
 \quad}
\tag{NQ25}
\]

The nonseparating disjoint-pair sign is exactly the missing comparison of the last expectation against D_S,T/2. GKS gives positivity of its integrand and hence the upper bound; it does not give the required upper estimate on its size. If Theorem 3's separation hypothesis holds, the new lower bound does pay the stronger estimate

\[
 E_\rho[\mathbf1_{\Omega_0}U_{ij;kl}]
 \le\frac{1-g_T^2}{2(1+g_T^2)}D_{S,T}.
\tag{NQ26}
\]

That estimate is asserted only for the proved separating-pair class.

For completeness, the earlier NK11 alternative remainder is retained with its different pins. Set a=g_ik, W'=eta_i eta_k and p'=(1+a^2)/2. Independence gives

\[
 E(K_{ij}\mid W'=\pm1)=\frac{g_{ij}\pm a g_{jk}}{1\pm a^2},
 \qquad
 E(K_{kl}\mid W'=\pm1)=\frac{g_{kl}\pm a g_{il}}{1\pm a^2}.
\tag{NQ27}
\]

Let d_plus and d_minus be the covariances of K_ij,K_kl conditional on W'=+1 and W'=-1. Under equivalent pins eta_i=eta_k=+1, both kernels increase in A, so d_plus>=0. Under pins eta_i=+1, eta_k=-1, the first increases in A and the second decreases, so d_minus<=0 by FKG. The two mean differences are respectively 2a(g_jk-a g_ij)/(1-a^4) and 2a(g_il-a g_kl)/(1-a^4). Total covariance gives

\[
 \operatorname{Cov}_\rho(K_{ij},K_{kl})
 =\frac{1+a^2}{2}d_{\mathrm{plus}}
  +\frac{1-a^2}{2}d_{\mathrm{minus}}
  +\frac{a^2(g_{jk}-a g_{ij})(g_{il}-a g_{kl})}{1-a^4}.
\tag{NQ28}
\]

The last term is nonnegative by original GKS. The denominator is positive because i,k are distinct and strengths finite. The unknown magnitude of the nonpositive opposite-pin covariance is retained. Neither NQ18 nor NQ28 permits one to replace a mixed increasing/decreasing pair of tests by an increasing pair without checking the actual support. No general sign follows from WB's mixed-order blue theorem for the sum of the two possible sector contributions.

## 8. Exact fixed-kernel response and arbitrary star strengthening

It is useful to distinguish changing the original spin law from changing the kernel function. If F(eta) is any fixed real function, differentiating the finite exact weight NQ3 with respect to the strength of a pair T gives

\[
 \frac{\partial}{\partial J_T}\log\rho_J(\eta)
 =2(K_T^J(\eta)-g_T^J),
 \qquad
 \frac{\partial}{\partial J_T}E_{\rho_J}F
 =2\operatorname{Cov}_{\rho_J}(F,K_T^J).
\tag{NQ29}
\]

A missing edge can be included with initial strength zero; the derivative then has its finite one-sided interpretation along nonnegative strengths. If the endpoints have opposite eta signs the changed edge enters neither native partition. Otherwise differentiating its native sector partition contributes 2K_T. Differentiating the original squared denominator contributes -2g_T. This proves both identities with the original normalization retained. The superscript J on K_T matters: it is the current law's native kernel. A fixed old F need not be that conditional expectation.

There is also an exact finite increment, originating with /root/peer_survey_early and recalculated in the preceding NK12 checkpoint. Keep K_S=K_S^J fixed and multiply each original replica weight by 1+t sigma_T, with 0<=t<1. Thus each new single-replica law is mu_t(sigma)=(1+t sigma_T)mu(sigma)/(1+t g_T), and E_t denotes expectation under its two independent replicas and their overlap. The new pair normalizer is (1+t g_T)^2. The two linear terms are E K_S K_T, because both conditional expectations of sigma_T and sigma'_T equal K_T by NQ5. The quadratic term is E K_S eta_T=g_T g_(S symmetric difference T). Subtracting the old mean gives

\[
 \boxed{\quad
 E_tK_S-E_0K_S
 =\frac{2t\operatorname{Cov}_\rho(K_S,K_T)
        +t^2g_T\operatorname{Cov}_\mu(\sigma_S,\sigma_T)}
       {(1+t g_T)^2}.
 \quad}
\tag{NQ30}
\]

Setting t=tanh delta identifies this with increasing the original pair strength by a finite delta>=0; the common cosh delta factors cancel. Theorem 3 therefore proves a nonnegative increment for its separating-pair class, including shared roots. This single-multiplier deduction keeps the base kernel fixed and all quantities on the right at the base law.

The next theorem permits an arbitrary finite sequence for a specified class and every increasing function of the old row.

**Theorem 4 (star strengthening).** Fix a root i and two finite nonnegative strength vectors J^0<=J^1 on the same finite ambient graph, differing only on edges incident to i. Let F be any globally eta-reversal invariant real function whose restriction to eta_i=+1 is increasing in A. Then

\[
 \boxed{\quad E_{\rho_{J^1}}F\ge E_{\rho_{J^0}}F.\quad}
\tag{NQ31}
\]

In particular, the whole old native row (K^J0_ij:j!=i), kept fixed as a function of eta, increases in distribution under these changes. The same holds for any predetermined finite vector NQ10 of ferromagnetic subgraph kernels with common root i.

**Proof.** It suffices to increase one current strength J_ij by delta>=0. Condition on eta_i=+1. The ratio of the new and old unnormalized allocation weights is exactly

\[
 R(A)=
 \begin{cases}
 1,&j\notin A,\\
 \cosh(2\delta)+\sinh(2\delta)G^{\mathrm f}_{A,2J}(i,j),&j\in A.
 \end{cases}
\tag{NQ32}
\]

For j absent the changed edge crosses the sectors, so neither partition changes. For j present only Z_A changes. The two-value identity exp(2delta sigma_i sigma_j)=cosh(2delta)+sigma_i sigma_j sinh(2delta) gives the second branch. This ratio is positive and increasing in A. Its second branch is at least one, and GKS raises it under domain enlargement. Under the old pinned FKG law, Cov(F,R)>=0. Division by E R gives E_new(F|eta_i=+1)>=E_old(F|eta_i=+1). Global reversal and the invariant F identify both pinned expectations with their unconditional counterparts. This proves a single step. Composing finitely many edge increases proves NQ31; F stays fixed at every step. **End of proof.**

For an increasing function f of an old vector NQ10, F=f((F_alpha)) has exactly the invariance and monotonicity required by the theorem. This proves the stated stochastic comparison of the whole vector, and resolves the old-kernel issue for arbitrary finite star sequences without pretending that an old kernel is a later law's conditional expectation. The theorem is valid on arbitrary finite graphs, including ones with overlapping cycles and zero initial star strengths.

An edge with neither endpoint i can change a native partition in either sector. Its ratio can increase inside A or inside A^c, so the proof supplies no common-root allocation order for general changes away from i. The theorem does not assert arbitrary external-law monotonicity.

## 9. Scope, sources and development record

The four theorems are finite statements with exact original normalizations. The common-root association is an inherited result with a complete proof here; the quantitative bounds, universal one-half ceiling, separating-pair extension and star-response theorem are additional development. The quantitative lower coefficients can tend to zero when original two-point correlations do. No positive macroscopic retained Gaussian variance, positive non-Gaussian amplitude, critical exponent, continuum uniqueness or conformal limit follows from these finite statements alone. No theorem for general nonseparating disjoint pairs, full arbitrary-exterior property P, or unrestricted changes of the original law is asserted.

No passage to an infinite conditional native law is made. In particular, this paper does not replace finite native conditional expectations by an unproved infinite 2-beta_c state, assume uniqueness on arbitrary infinite allocations, or infer convergence of nonlocal kernels from cylinder convergence alone. Those questions require their own explicit arguments.

[WB] The complete [ordinary blue open-pin association manuscript](https://github.com/TheorySwampland/ising-model/blob/9d1170af23bfab7dde9eedc45d29d91cbf337d49/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch28-ordinary-blue-open-pin-association.md), 20411 bytes / 270 LF, SHA256 `3cd8298f386db387814e3b87c97a53653a78bdda919d0276b5f7505c25e5a2e1`, Git blob `45d78f8c843a6d0d11c414d475a9b88e43569664`. Its full body, WB1–23 and formation section, was read, and then freshly fetched through GitHub read-only at the displayed immutable own B30 commit. The complete fetched UTF-8 body matches the canonical own-unit local copy and the returned Git blob. WB14–17 are the pinned allocation input reproduced in Section 2; no new primary-source reading is claimed.

[WBR] The complete [paired nonauthor review of WB](https://github.com/TheorySwampland/ising-model/blob/9d1170af23bfab7dde9eedc45d29d91cbf337d49/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch28-review-blue-association.md), 26585 bytes / 218 LF, SHA256 `f02ecfb01d618e6547d9212e922a63b59590284b1dad3f81632239ab51a2a1bf`, Git blob `87811542b8bc9d0126c2e582a6adb2bb11d1b774`. Its entire WBR1–11 body and source scope were read; the same full canonical fetch and byte check were performed. Its PASS is an earlier source verdict, not a review of this continuation. No fresh full reading of WB's GS/SF ancestor chain or of its primary PDFs is claimed.

[NK] The preceding complete frozen development checkpoint `native-kernel-covariance-investigation/checkpoint-01.md`, 11071 bytes / 164 LF, SHA256 `f4da4bc2b49b8c09be1f521093f6068054933c79919585b9e56eb56bc3364146`, Git blob `90a908dc6458082171c102763e197d244afe5eb5`, and its receipt were read completely. Its shared-root association, four-root decomposition and two-anchor remainder originated with /root/peer_survey_recent under root's direction. NQ23–24 and NQ27–28 preserve those formulas and credit. Its external-multiplier formula credits /root/peer_survey_early; NQ30 recalculates it with that origin retained. That old checkpoint is unchanged and was never independently reviewed by this continuation developer.

[RD] Root's complete `root-native-separator-checkpoint.md`, dated 2026-10-12 15:08:02 UTC, was read as a new development input. Root supplied NQ18 and the separating-pair proof, then the even-set component extension. The continuation agent checked and completed their proofs here. The continuation agent supplied the quantitative shared-root remainder, the one-half pair-vector ceiling and the fixed-kernel star comparison; root subsequently recorded the general-even-set ceiling, which was checked and proved here. Root's check is author-side development, not a nonauthor review. The exact formation identities and copies of these local development records are bound in the separate source ledger and author freeze.

The entire general two-terminal posterior manuscript was not imported into this proof. Its distinct author and reviewer roles remain separate. No author of this combined argument can supply its later independent review vote. Any reviewer who contributed to an older cited source must disclose that older role without counting it as authorship of these new results.

No mathematical program, numerical calculation program, symbolic calculation program, configuration enumeration, parameter scan, simulation, fit, or Actions run was used. Python was used only as `uv run --no-project` for text/file/JSON and byte/hash/LF metadata. No received helper script was run. Only the assigned new continuation directory was written; every frozen source, previous checkpoint, repository object, Forum object, other unit and peer file remained unchanged. `AGENTS2.md` was not read. The later author freeze binds this complete text after full readback; an independent review is a separate next step.
