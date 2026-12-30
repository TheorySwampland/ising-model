# Critical full-cut restoration and the actual retained-response budget

Unit **Ising 3.3.10**. Original formation authors: /root and /root/batch24_integration; pre-freeze recovery contributor: /root/batch44_author_recovery. Date: 2026-10-13 UTC. **Status: adopted after one complete independent noncontributor review, scoped PASS with zero mathematical R1.** Root and the available recovery contributor actually received and accepted the entire review and handoff; root also received the complete recovery acceptance. All formation, reception and documentation roles add zero independent votes. No final review reception by the unavailable original writer is presumed.

The original model throughout the native statements is the zero-field nearest-neighbor Ising model on \(\mathbb Z^3\), with every original bond at inverse temperature \(\beta_c\). The source is the complete \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(R\ge1\) real, and \(V_R=E_{\beta_c}^{\rm f}X_{w_R}^2\) is its original variance. Finite cut-bond comparisons below keep every internal original bond and finish at the original graph. They are not a homogeneous change of temperature or a change of obstacle law.

We prove an exact full-cut response representation with the true intermediate covariances and scalar normalizers, its order-averaged version, a strictly positive bounded-degree local floor, and a critical fixed-finite-hole extension of the operative MP130 multiport bound. The main target characterization is an exact positive endpoint-pair Stieltjes resolvent: the limit of expected complete finite-window cut-restoration sums is multiplicatively comparable to the actual integrated retained response. A separate supremum, outside expectation, differs from that response by at most an explicit vanishing endpoint fee. Positivity of this macroscopic budget remains unproved. The local floor alone is shown to have only an \(O(u)\) normalized expectation under an ordinary RI obstacle. The original conformal-limit problem remains open.

## 1. Exact finite objects and genuine cut restoration

Begin on a finite free subgraph H of the cubic lattice, with finite nonnegative couplings. Fix a deterministic vertex set S and let D be its full induced complement. For \(f\ge0\), put \(X_D=\sum_{x\in D}f_x\sigma_x\), \(V_H(f)=E_H X_f^2\), and use the actual free zero-field correlations in each graph. Define ordered sums
\[
 \begin{split}
 T_{H,S}(f)&=\sum_{\{(x,y):x\in S\ {\rm or}\ y\in S\}}
                    f_xf_yG_H(x,y),\\
 d_{H,S}(f)&=\sum_{x,y\in D}f_xf_y[G_H(x,y)-G_D(x,y)],\\
 \Delta_{H,S}(f)&=V_H(f)-V_D(f1_D)=T_{H,S}(f)+d_{H,S}(f).
 \end{split} \tag{CFR1}
\]
All pairs are ordered; diagonals are present in T and have zero surviving response. GKS gives \(T,d\ge0\) and \(\Delta\le V_H(f)\).

Let E be the set of all actual edges between S and D. Retain all edges internal to S or D. For \(A\subseteq E\), let \(H_A\) restore precisely the edges in A with their original couplings; \(H_\varnothing\) is the product of the two actual internal models and \(H_E=H\). For \(e=pa\in E\setminus A\), \(p\in S,a\in D\), write \(t_e=\tanh J_e<1\) and \(Y_e=\sigma_p\sigma_a\). The finite spin partition identity is
\[
 \frac{d\mu_{H_{A\cup\{e\}}}}{d\mu_{H_A}}
       =\frac{1+t_eY_e}{1+t_eG_{H_A}(p,a)} .
 \tag{CFR2}
\]
The missing \(\cosh J_e\) cancels from this density, whereas the displayed scalar denominator remains. In particular no marginal law on S is presumed unchanged.

Set \(g_A=E_{H_A}Y_e\) and \(C_e(A;f)=\operatorname{Cov}_{H_A}(X_D^2,Y_e)\). The exact increment is
\[
 \delta_e(A;f):=E_{H_{A\cup\{e\}}}X_D^2-E_{H_A}X_D^2
       =\frac{t_eC_e(A;f)}{1+t_eg_A}\ge0 .
 \tag{CFR3}
\]
The nonnegative covariance follows by expanding \(X_D^2\) and applying GKS to each pair of spin products, with repeated labels reduced as spin products. Global spin flip makes these second moments variances.

There is also an exact expression in the graph after restoration. For arbitrary integrable Z and a \(\{-1,1\}\)-valued Y, the density \((1+tY)/(1+tEY)\) sends \(g=EY\) to \(g'=(g+t)/(1+tg)\) and sends \(\operatorname{Cov}(Z,Y)\) to \((1-t^2)\operatorname{Cov}(Z,Y)/(1+tg)^2\). Directly expand the three expectations to verify both identities. Therefore
\[
 \delta_e(A;f)=
 \frac{t_e\,\operatorname{Cov}_{H_{A\cup\{e\}}}(X_D^2,Y_e)}
      {1-t_eG_{H_{A\cup\{e\}}}(p,a)} .
 \tag{CFR4}
\]
Every denominator in CFR2–4 is strictly positive. For the original equal coupling \(t=\tanh\beta_c\), the before-restoration denominator lies in \([1,1+t]\).

For any permutation \(\pi=(e_1,\ldots,e_m)\) of the entire cut E, let \(A_j=\{e_1,\ldots,e_j\}\), \(A_0=\varnothing\). Telescoping proves
\[
 d_{H,S}(f)=\sum_{j=1}^{m}\delta_{e_j}(A_{j-1};f).
 \tag{CFR5}
\]
This equality holds for every ordering. It retains the same \(X_D\) throughout and ends at H. It does not add inequalities formed in unrelated reduced graphs. Empty E gives the empty sum and zero response.

## 2. Order averaging, exact continuous averaging, and a sharp generic cost

Uniformly average CFR5 over the m! permutations when \(m\ge1\). For a fixed edge e and a subset \(A\subseteq E\setminus\{e\}\), the probability that A is exactly its predecessor set is
\(|A|!(m-1-|A|)!/m!=1/[m\binom{m-1}{|A|}]\). Thus
\[
 d_{H,S}(f)=\sum_{e\in E}
       \sum_{A\subseteq E\setminus\{e\}}
       \frac{\delta_e(A;f)}{m\binom{m-1}{|A|}}.
 \tag{CFR6}
\]
These are actual successive-graph increments. Order averaging changes none of their laws into the base graph.

Let \(A_p\) be independent Bernoulli-p inclusion of the edges in E, used only as an auxiliary randomization of comparison graphs, and put
\(F(p)=E_{A_p}E_{H_{A_p}}X_D^2\).
This finite polynomial obeys
\[
 F'(p)=\sum_{e\in E}E_{A_p\subseteq E\setminus\{e\}}\delta_e(A_p;f)\ge0,
 \qquad
 d_{H,S}(f)=\int_0^1F'(p)\,dp .
 \tag{CFR7}
\]
One may differentiate the finite multilinear polynomial term by term. Equivalently integrate each subset weight, using
\(\int_0^1p^k(1-p)^{m-1-k}dp=1/[m\binom{m-1}{k}]\).
This Bernoulli law concerns which real cut edges have been restored in the auxiliary identity; it is not an iid replacement for any physical obstacle.

CFR5 also gives the following valid lower bound using the full final graph. Make any prescribed e the last edge, discard the earlier nonnegative increments, and then maximize or average over e:
\[
 d_{H,S}(f)\ge\max_{e\in E}\delta_e(E\setminus\{e\};f)
 \ge\frac1m\sum_{e\in E}
 \frac{t_e\,\operatorname{Cov}_{H}(X_D^2,Y_e)}
      {1-t_eG_H(e)} .
 \tag{CFR8}
\]
Here \(G_H(e)\) abbreviates its endpoint correlation. This is a bound on the true total response, with an explicit \(1/m\) cost, not an unweighted sum of separately selected lower certificates.

That generic cost cannot be removed solely from positivity and finite partition algebra. Take an actual finite path of even length m, common coupling \(\beta>0\), let S be its odd-indexed vertices and D its even-indexed vertices, and choose source one at each endpoint and zero elsewhere. All m path edges are cut edges. With \(t=\tanh\beta\), direct successive summation on this Ising tree gives
\[
 d_{H,S}=2t^m,\qquad
 \delta_e(E\setminus\{e\})=2t^m\quad(e\in E),\qquad
 F(p)=2+2t^mp^m .
 \tag{CFR9}
\]
Indeed an absent edge disconnects the two source endpoints; only the final restoration connects them. Thus an inequality \(d\ge c\sum_e\delta_e(E\setminus\{e\})\) with a positive constant c independent of m fails in this finite class. This example uses a finite path and its stated endpoint source; it is not a counterexample in the original three-dimensional full-Gaussian model, to an averaged obstacle theorem, or to any separately formed reduced-path conjecture.

## 3. A strict local floor in the actual successive graphs

This section gives a quantitative lower bound without replacing a successive-graph covariance by a base-graph value. Suppose a finite graph K is a subgraph of the physical cubic nearest-neighbor graph, has zero field, all couplings at most \(\beta_c\), and contains the edge pb at its full \(\beta_c\) coupling. Let \(p,b,a\) be three distinct vertices. Write
\(t=\tanh\beta_c\), \(r=\tanh(6\beta_c)<1\).
In \(K\setminus\{pb\}\), set
\(c=G_0(p,b)\), \(v=G_0(b,a)\), \(z=G_0(p,a)\).
GKS applied to \(\sigma_p\sigma_a\) and \(\sigma_a\sigma_b\) gives \(c\ge zv\ge0\). Conditioning the spin at p or b on every other spin gives \(0\le z,v\le r\), because the physical degree is at most six and each remaining bond is at most \(\beta_c\). No effective-graph degree bound is used.

CFR2 with the edge pb gives, by direct multiplication,
\[
 \begin{split}
 G_K(p,b)-G_K(p,a)G_K(a,b)
 &=\frac{(1+t^2)(c-zv)+t(1+c^2-z^2-v^2)}
          {(1+tc)^2}\\
 &\ge\frac{t(1-r^2)^2}{(1+t)^2}=:\eta_\star>0 .
 \end{split} \tag{CFR10}
\]
The inequality uses
\(1+c^2-z^2-v^2\ge(1-z^2)(1-v^2)\).
All other edges may already be restored. The hypotheses that pb is retained with positive coupling, the three sites are distinct, and the physical degree is bounded are essential. No strict lower bound is asserted for an arbitrary three-point minor without them.

For CFR11–13, take H with every present original bond at the common coupling \(\beta_c\). Return to a finite S. Put \(B_p=\{a\in D:a\sim p\}\) and \(k_p=|B_p|\). For each \(p\in S\) with \(k_p>0\), choose an anchor \(b_p\in B_p\). First restore the single edge \(pb_p\) for every such p. Then restore every remaining cut edge, in any order, retaining all internal S and D bonds. Each original cut edge occurs once and every nonanchor edge \(pa\) is restored when its anchor edge \(pb_p\) is already present.

The ordered source expansion and CFR10 give, in that actual predecessor graph K,
\[
 \operatorname{Cov}_K(X_D^2,\sigma_p\sigma_a)
 \ge2f_af_{b_p}\operatorname{Cov}_K(\sigma_a\sigma_{b_p},\sigma_p\sigma_a)
 \ge2\eta_\star f_af_{b_p}.
 \tag{CFR11}
\]
All discarded source terms are nonnegative by GKS. CFR3 and its denominator bound therefore prove
\[
 d_{H,S}(f)\ge c_\star
   \sum_{\substack{p\in S\\k_p>0}}
          f_{b_p}\sum_{a\in B_p\setminus\{b_p\}}f_a,
 \qquad
 c_\star=\frac{2t^2(1-r^2)^2}{(1+t)^3}>0 .
 \tag{CFR12}
\]
This is a complete-restoration lower bound. The initial anchor increments can also be positive but have only been discarded.

Average the finitely many anchor choices independently, uniformly in each nonempty \(B_p\). Since the left side is unchanged and each choice had a legal full restoration order,
\[
 d_{H,S}(f)\ge L_S(f):=
 c_\star\sum_{\substack{p\in S\\k_p>0}}
 \frac{(\sum_{a\in B_p}f_a)^2-\sum_{a\in B_p}f_a^2}{k_p}.
 \tag{CFR13}
\]
Terms with \(k_p=0\) or 1 are zero. This averaging is only a finite proof device; it changes no hole law. The quantity can be strictly positive whenever a hole vertex has two positive-source retained neighbors. Section 7 below bounds exactly what its expectation can supply at a vanishing ordinary intensity.

## 4. Critical fixed-finite-hole and complete-source passages

Now set every present original cubic bond to \(\beta_c\), fix a finite \(S\subset\mathbb Z^3\), and take \(f\ge0\) in \(\ell^1(\mathbb Z^3)\). The cut E is finite, with \(|E|\le6|S|\). For every \(A\subseteq E\), define the canonical free state on the infinite graph \(H_A\) by increasing finite free boxes, retaining all original internal bonds. For a fixed finite spin product, odd moments vanish and even moments increase by GKS as the box grows, so the required local moments converge.

All functions of the source in CFR1–13 pass by finite-source approximation. Indeed \(|X_D|\le W_f:=\|f\|_1\) and the uniform truncation error for \(X_D\) is at most the omitted \(\ell^1\) mass; its square and mixed moments consequently converge uniformly in the choice of spin law. A finite graph differs from its exhaustion only through these local moments and the source tail. The denominators of CFR3 are at least one and those of CFR4 are at least \(1-\tanh\beta_c>0\). For this fixed S there are only finitely many cut subsets and orders, so all finite sums and polynomial coefficients pass. The resulting critical equalities include
\[
 d_S(f)=\sum_{j=1}^{m}\delta_{e_j}(A_{j-1};f)
       =\int_0^1\sum_{e\in E}
            E_{A_p\subseteq E\setminus\{e\}}\delta_e(A_p;f)\,dp,
 \qquad d_S(f)\ge L_S(f).
 \tag{CFR14}
\]
The first representation is an exact finite sum in infinite-volume canonical laws, not a formal restoration along infinitely many cut edges. The second integral passes because the finite polynomial coefficients converge, not by an unproved derivative convergence. The pointwise original final-graph bound CFR8 also passes. The physical degree bound in CFR10 remains six on every exhaustion and in the limit.

These statements hold for every fixed real R with the full \(f=w_R\). No prescribed relation between physical box size and R is required or claimed. All source truncations in this proof are limiting devices, not replacements of the final source. No lower variance-amplitude estimate is assumed. Finite subsets form a countable space, so any fixed cut-order or anchor prescription depending on S and f is measurable. It is evaluated in each actual canonical graph after fixing S; it is not conditioning a previously sampled Ising field on S.

## 5. The finite MP130 input and its precise critical extension

We credit peer Ising 3.3.2 [MP130][MP], whose entire 373-LF body was read at the immutable pin in the source record. Its finite construction permits multiple ports into one actual complement component. We reproduce the operative argument and pay the critical fixed-hole extension; we do not import its separate subcritical susceptibility-row limit into the critical model.

The only all-order spin input needed is the raw labelled Wick upper bound. Here is a finite-current derivation from the standard switching statement [AD, Lemma 3.3][AD]. For a distinct even source set B and \(b_0\in B\), every component of the positive union of currents with sources B and empty has an even number of B-sites. Therefore the component of \(b_0\) contains another B-site. Switching gives
\[
 G(B)P^{B,\varnothing}(b_0\leftrightarrow b)
       =G(b_0,b)G(B\setminus\{b_0,b\}),
 \quad
 G(B)\le\sum_{b\in B\setminus\{b_0\}}
             G(b_0,b)G(B\setminus\{b_0,b\}).
 \tag{CFR15}
\]
In the switched pair the current with pair sources already connects those pair sites. A zero source partition is handled with the undivided current weights; if \(G(B)=0\) the desired bound is immediate. Induction yields the raw Wick sum. For repeated physical labels, first remove two equal labels, whose product is one. Pairing these two labels is one family in the labelled Wick sum, with weight \(G(x,x)=1\); all other families are nonnegative. Induction includes all repetitions. This proof does not use the stronger normalized-clock premise in the separately read Defect manuscript.

For a finite selected list of distinct actual cut edges \(e_i=p_ia_i\), set \(0\le t_i=\tanh K_i\le\tanh J_{e_i}<1\). Actual endpoints may repeat; indices may not. In the free internal S and D laws,
\[
 M_t=E_S\prod_i(1+t_i\sigma_{p_i}\sigma_{a_i}),\qquad
 \mathfrak D(t)=E_DM_t,\qquad
 \frac{d(\mu_{H_t}|_D)}{d\mu_D}=\frac{M_t}{\mathfrak D(t)}.
 \tag{CFR16}
\]
All internal couplings remain present, and the unused cut edges are absent in \(H_t\). The last density follows by summing S spins, with the cosh factors cancelled. It does not assume that the S marginal remains free.

For an even subset I of cut indices, put \(t_I=\prod_{i\in I}t_i\) and use labelled physical moments. Expanding the complete numerator and denominator yields
\[
 \begin{split}
 \mathfrak D(t)&=\sum_{|I|\ {\rm even}}t_I G_S(p_I)G_D(a_I)\ge1,\\
 \operatorname{Cov}_D(X_D^2,M_t)
   &=\sum_{|I|\ {\rm even}}t_I G_S(p_I)
           \operatorname{Cov}_D(X_D^2,\sigma_{a_I})\ge N_2(t;f),\\
 N_2(t;f)&=\sum_{i<j}t_it_jG_S(p_i,p_j)
            \operatorname{Cov}_D(X_D^2,\sigma_{a_i}\sigma_{a_j}),\\
 d_S(f)&\ge N_2(t;f)/\mathfrak D(t).
 \end{split} \tag{CFR17}
\]
All covariance coefficients are nonnegative by GKS. Odd subsets vanish, and the empty covariance vanishes. If two exterior endpoints coincide, their two-index covariance is zero. The inequality restores remaining original bonds by GKS after taking the actual normalized comparison. In particular, the denominator is common to the whole sum.

Let A and B have zero index diagonal and off-diagonal entries
\(A_{ij}=\sqrt{t_it_j}G_S(p_i,p_j)\),
\(B_{ij}=\sqrt{t_it_j}G_D(a_i,a_j)\).
Use CFR15 for both moments in each denominator term. A pair of labelled perfect matchings decomposes into vertex-disjoint cycles with alternating A and B edges, including a double-edge two-cycle. Its weight is the product of its edge weights. Conversely each such compatible cycle collection determines its two matchings. Dropping compatibility between cycles bounds their partition sum by the product of \(1+\)cycle weight, then by the exponential of the sum of cycle weights. A labelled alternating cycle of length \(2k\) has exactly \(2k\) representations in \(\operatorname{Tr}((AB)^k)\), including the two-cycle case: at each starting vertex the first color fixes the orientation. Allowing trace walks with repeated indices only adds nonnegative terms. Hence
\[
 \mathfrak D(t)\le e^{\mathscr L(t)},\qquad
 \mathscr L(t)=\frac12\sum_{k\ge1}\frac{\operatorname{Tr}((AB)^k)}k
 \quad\hbox{if }\rho(AB)<1.
 \tag{CFR18}
\]
No positive-semidefinite assumption is imposed on A or B. Their entries imply nonnegative trace-walk sums; for any finite matrix, including a nondiagonalizable one, its power trace is the sum of eigenvalue powers, so its magnitude is at most \(m\rho(AB)^k\). This proves convergence of the displayed series in the stated strict range. The determinant interpretation, if used, is the positive real branch defined by this series.

For fixed base transmissions \(0\le q_i\le\tanh J_{e_i}\), form A0,B0 similarly and put
\(\zeta_0=\rho(A_0B_0)\), \(\gamma_S=(1+\zeta_0)^{-1/2}\).
Set \(t_i=\gamma_Sq_i\). These are genuine reduced couplings and their product-matrix radius is \(\zeta_0/(1+\zeta_0)<1\). Thus
\[
 c_{\rm MP}(S;f):=\gamma_S^2e^{-\mathscr L(\gamma_Sq)}N_2(q;f)
             \le d_S(f),\qquad c_{\rm MP}\ge0.
 \tag{CFR19}
\]
Set the score to zero for an empty list. This is the credited MP130 score, not a newly claimed discovery of its alternating-cycle estimate.

MP130 states its fixed-hole infinite passage below \(\beta_c\). At the original \(\beta_c\), fix S, its finite list and f. Section 4 passes all source moments and covariances. A0 is fixed and B0 converges entrywise, so spectral-radius continuity passes \(\zeta_0,\gamma_S\). The reduced radii converge to a number strictly below one and are eventually bounded by one common \(r_0<1\) for this fixed S. The majorant \(\sum_k mr_0^k/(2k)\) passes the loop series. Therefore CFR19 holds in the critical canonical states, for full \(w_R\) at every real R. This uses no susceptibility summation or new critical source-current probability. It gives no uniform convergence rate or favorable probability for growing S.

The same-component covariance retained here is
\(\operatorname{Cov}_D(X_D^2,\sigma_a\sigma_b)
=2E_D[X_D\sigma_a]E_D[X_D\sigma_b]
+\kappa_{4,D}(X_D,X_D,\sigma_a,\sigma_b)\).
Its GKS lower sign is zero, while the fourth-order Wick inequality makes the product-potential term an upper bound. This is why the joint numerator still needs an actual estimate. CFR14 instead sums the covariances in the genuine complete restoration; these two constructions are not identified.

## 6. Exact finite-window budgets and the true infinite-hole limit

Fix once and for all the ordinary walk Green kernel \(g=(-\Delta)^{-1}\) with jump rate one along each directed nearest-neighbor edge, as in [NCO23–26][NCO]. Put \(\gamma=g(0)>0\). The independent ordinary RI marginal has
\[
 P(\mathcal O^u\cap B=\varnothing)=e^{-u\operatorname{cap}_g(B)},
 \qquad
 c_{xy}:=\operatorname{cap}_g\{x,y\}
       =\frac{2}{\gamma+g(x-y)}\in[1/\gamma,2/\gamma].
 \tag{CFR20}
\]
This retains the singleton value \(c_{xx}=1/\gamma\). Capacity is defined by nonnegative probability charges. The finite flux construction and the binary-window limit in NCO pay this law; no new trajectory process or iid deletion law is assumed.

Fix nonzero \(w\ge0\) in \(\ell^1\), \(V=V_w>0\), and u before any window limit. Write \(D^u=\mathbb Z^3\setminus\mathcal O^u\), \(J_N=[-N,N]^3\cap\mathbb Z^3\), \(S_N=\mathcal O^u\cap J_N\), \(D_N=\mathbb Z^3\setminus S_N\). Each \(S_N\) is finite, so Section 4 first defines its exact complete cut-restoration sum in the critical free states.

We need continuity as these finite holes increase; it does not follow merely by exchanging decreasing domains with an infinite-volume free limit. [ORM14–15][ORM] pays the following uniform estimate, and we recall its proof. Let \(m_N(x)\) be the plus magnetization in the full original box \(J_N\) at \(\beta_c\). The established [ADS][ADS] theorem for this model gives \(m_N(x)\to0\) at each fixed x, with no rate. Condition a larger finite free model on its exterior of \(J_N\). In the retained inner domain, its conditional law and the free law can both be coupled between the all-plus and all-minus boundary laws using common monotone heat-bath updates. A mismatch at x costs at most the retained plus magnetization, which GKS bounds by the original full-box \(m_N(x)\). The product at x,y changes by at most twice the number of endpoint mismatches. First pass the larger free volume and then the source truncation. For every deterministic induced domain D this proves
\[
 \begin{split}
 0\le G_D(x,y)-G_{D\cap J_N}(x,y)&\le2[m_N(x)+m_N(y)]
       \quad(x,y\in D\cap J_N),\\
 0\le V_w(D)-V_w(D\cap J_N)&\le E_N(w),\\
 E_N(w)&=2W\,t_N(w)+4W\sum_{x\in J_N}w_xm_N(x)\longrightarrow0,
 \quad W=\|w\|_1,\quad t_N(w)=\sum_{x\notin J_N}w_x .
 \end{split} \tag{CFR21}
\]
The tails use \(0\le G_D\le1\), and dominated convergence for fixed w proves the last limit. This is uniform over D. It is a critical original-domain statement, not an assertion about arbitrary added edges, fields or doubled couplings.

Since \(D_N\cap J_N=D^u\cap J_N\), CFR21 and domain GKS give
\[
 0\le V_w(D_N)-V_w(D^u)\le E_N(w).
 \tag{CFR22}
\]
Thus \(\Delta_N=V-V_w(D_N)\uparrow\Delta_\infty=V-V_w(D^u)\). Also \(T_N=T_{S_N}(w)\uparrow T_\infty\), with
\(0\le T_\infty-T_N\le2W t_N(w)\). It follows that
\(d_{S_N}(w)=\Delta_N-T_N\) converges uniformly over obstacle configurations at fixed w to
\[
 d_\infty(\mathcal O^u;w)=
       \sum_{x,y\in D^u}w_xw_y[G_{\mathbb Z^3}(x,y)-G_{D^u}(x,y)]\ge0.
 \tag{CFR23}
\]
The error is at most \(E_N(w)+2Wt_N(w)\). The sequence \(d_{S_N}\) is not asserted monotone; it is a difference of two increasing sequences.

Define normalized deterministic scalar functions
\[
 \begin{split}
 \bar d_w(u)&=E\,d_\infty(\mathcal O^u;w)/V
       =\lim_{N\to\infty}E\,d_{S_N}(w)/V,\\
 \mathcal C_w(u)&=\sup_{N\in\mathbb N}E\,d_{S_N}(w)/V,\\
 L_w(u)&=1-EV_w(D^u)/V,\qquad
 \tau_w(u)=ET_\infty/V
 =V^{-1}\sum_{x,y}w_xw_yG_{\mathbb Z^3}(x,y)(1-e^{-u c_{xy}}).
 \end{split} \tag{CFR24}
\]
The supremum is outside expectation and over deterministic finite cubes; it is not \(E\sup_N\). Avoidance gives the exact last equality. Splitting ordered pairs gives
\[
 L_w(u)=\tau_w(u)+\bar d_w(u),\qquad
 0\le\tau_w(u)\le1-e^{-2u/\gamma}\le2u/\gamma,\qquad
 \bar d_w(u)\le\mathcal C_w(u)\le L_w(u).
 \tag{CFR25}
\]
Every budget in CFR24 uses the complete source w; no restriction of w to \(J_N\) replaces it. Source tail estimates are used only to establish the displayed fixed-w limit.

## 7. Resolve the true response by endpoint pairs

[ORM3, ORM17 and ORM20][ORM] provide the actual cumulative retained-response measure:
\[
 \mathsf F_w(u)=\mathcal I_w(u)/V,\qquad
 L_w(u)=\mathsf F_w(u)+h_w(u),\qquad
 h_w(u)=V^{-1}\int_0^u\mathcal H_w(v)\,dv,
 \tag{CFR26}
\]
where \(\mathsf F_w\) is continuous, nondecreasing, zero at zero, and
\(\mathcal H_w(v)=E\sum_{x,y\in D^v}w_xw_yc_{xy}G_{D^v}(x,y)\).
In particular \(\mathsf F_w\) defines a positive atomless Lebesgue–Stieltjes measure; absolute continuity is not known or used. ORM integrates each actual finite-volume retained response before passing its uniform fixed-source limit. Its stated class is every nonnegative summable source, not only a Gaussian.

Write \(g^I_{xy}=G_{\mathbb Z^3}(x,y)\) for the Ising correlation, distinct from the walk kernel g, and \(A_{xy}(u)=E G_{D^u}(x,y)\), with zero extension when an endpoint is absent. For \(x\ne y\), apply ORM to the finite source \(\delta_x+\delta_y\). Its original variance is \(2+2g^I_{xy}\), its obstacle variance is \(2e^{-u/\gamma}+2A_{xy}(u)\), and its endpoint rate is \(2e^{-u/\gamma}/\gamma+2c_{xy}A_{xy}(u)\). The two diagonal terms therefore cancel exactly from its cumulative retained response, giving
\[
 I_{xy}(u):=g^I_{xy}-A_{xy}(u)-c_{xy}\int_0^u A_{xy}(v)\,dv
       =\tfrac12\mathcal I_{\delta_x+\delta_y}(u)\quad(x\ne y).
 \tag{CFR27}
\]
Thus \(I_{xy}\) is continuous, nondecreasing and zero at zero, and defines a positive atomless Stieltjes measure. This sign and monotonicity follow from the actual ORM theorem, not from the sign of the displayed difference. For \(x=y\), define \(I_{xx}=0\); the same expression is exactly zero because \(g^I_{xx}=1\), \(A_{xx}(u)=e^{-u/\gamma}\), and \(c_{xx}=1/\gamma\). Also \(I_{xy}=I_{yx}\).

The actual static retained-pair loss is
\[
 d_{xy}(u)=g^I_{xy}e^{-u c_{xy}}-A_{xy}(u)
   =E[1_{\{x,y\in D^u\}}(g^I_{xy}-G_{D^u}(x,y))]\ge0 .
\]
Pair avoidance proves the equality and GKS proves its sign. Substituting \(A_{xy}=g^I_{xy}e^{-u c_{xy}}-d_{xy}\) in CFR27 yields the exact Volterra equation
\[
 I_{xy}(u)=d_{xy}(u)+c_{xy}\int_0^u d_{xy}(v)\,dv .
 \tag{CFR28}
\]
In this substitution the original exponential contribution cancels because
\(g^I_{xy}-g^I_{xy}e^{-u c_{xy}}-c_{xy}\int_0^u g^I_{xy}e^{-v c_{xy}}dv=0\).
Continuity of \(A_{xy}\) follows from the same two-point ORM source calculation or the uniform-domain approximation. Equation CFR28 makes \(d_{xy}\) continuous and of bounded variation on every compact interval.

The product rule for the continuous BV function \(d_{xy}\) and \(e^{u c_{xy}}\) cancels the Lebesgue term in CFR28. Since \(d_{xy}(0)=0\), it gives the known-capacity resolvent
\[
 \boxed{\quad
 d_{xy}(u)=\int_{(0,u]}e^{-c_{xy}(u-s)}\,dI_{xy}(s),\qquad
 g^I_{xy}-E[G_{D^u}(x,y)\mid x,y\in D^u]
       =\int_{(0,u]}e^{s c_{xy}}\,dI_{xy}(s).
 \quad} \tag{CFR29}
\]
The conditional expectation is well-defined at every finite \(u\ge0\), because its conditioning event has probability \(e^{-u c_{xy}}>0\). It conditions only the obstacle on avoiding the endpoints and then evaluates the canonical hole covariance; it does not condition the original Ising field on endpoint spins. The second expression is nonnegative and nondecreasing in u. For repeated endpoints both sides are zero. The integral retains any singular continuous response part and does not assert monotonicity of \(d_{xy}\) itself.

For general fixed nonnegative summable w, all correlation sums are bounded by \(W^2\), and on a finite intensity interval \([0,U]\) the integrated terms are bounded by \(2UW^2/\gamma\). Thus summing CFR27 over all ordered pairs is justified by absolute convergence and Tonelli. ORM's exact source variance and endpoint split give
\[
 \mathcal I_w(u)=\sum_{x,y}w_xw_yI_{xy}(u),\qquad
 d\mathcal I_w=\sum_{x,y}w_xw_y\,dI_{xy}
 \quad\hbox{as positive measures}.
 \tag{CFR30}
\]
The second assertion follows because the positive sum has the first displayed mass on every interval \((0,u]\), and these determine its measure. Its total mass is finite by ORM's \(\mathcal I_w\le V\). No pointwise response density or interchange of derivatives of an infinite source series is invoked.

Consequently the normalized limit of full-cut sums has the exact representation and bounds
\[
 \begin{split}
 \bar d_w(u)&=\frac1V\sum_{x,y}w_xw_y
       \int_{(0,u]}e^{-c_{xy}(u-s)}\,dI_{xy}(s),\\
 \int_{(0,u]}e^{-2(u-s)/\gamma}\,d\mathsf F_w(s)
 &\le\bar d_w(u)\le
       \int_{(0,u]}e^{-(u-s)/\gamma}\,d\mathsf F_w(s),\\
 e^{-2u/\gamma}\mathsf F_w(u)&\le\bar d_w(u)\le\mathsf F_w(u).
 \end{split} \tag{CFR31}
\]
This is a multiplicative comparison even when the true response is much smaller than u. When \(\mathsf F_w(u)=0\), the static loss vanishes too; otherwise its ratio to \(\mathsf F_w(u)\) is between \(e^{-2u/\gamma}\) and one. Every pair uses its own actual capacity \(c_{xy}\), including the diagonal convention.

There is a further valid compensated monotonicity:
\[
 u\longmapsto e^{2u/\gamma}\bar d_w(u)
        \quad\hbox{is nondecreasing}.
 \tag{CFR32}
\]
For each pair, CFR29 makes \(e^{u c_{xy}}d_{xy}(u)\) nonnegative and nondecreasing. Multiply by the nondecreasing factor \(e^{(2/\gamma-c_{xy})u}\), then sum the nonnegative source weights. This proves CFR32; it does not assert monotonicity of \(\bar d_w\) or a coupling of every obstacle intensity on one probability space.

For completeness, the same response has an exact scalar bounded-rate form. Differentiating only the explicit bounded-capacity touch series in CFR24, and using ORM's continuous endpoint rate, gives
\[
 a_w(v):=\tau_w'(v)-\mathcal H_w(v)/V
   =V^{-1}\sum_{x,y}w_xw_yc_{xy}d_{xy}(v),\qquad
 \bar d_w(v)/\gamma\le a_w(v)\le2\bar d_w(v)/\gamma.
\]
Both \(a_w\) and \(\bar d_w=L_w-\tau_w\) are continuous, and
\(\mathsf F_w(u)=\bar d_w(u)+\int_0^u a_w(v)dv\).
Define the measurable \(\kappa_w(v)=a_w(v)/\bar d_w(v)\) on its positive set and \(1/\gamma\) on its zero set. The bounds force \(a_w=0\) at every zero, hence \(a_w=\kappa_w\bar d_w\) everywhere with \(1/\gamma\le\kappa_w\le2/\gamma\). The same BV integrating-factor argument proves
\[
 \bar d_w(u)=\int_{(0,u]}
   \exp\!\left[-\int_s^u\kappa_w(v)\,dv\right]\,d\mathsf F_w(s).
 \tag{CFR33}
\]
No continuity of the quotient at zeros is claimed. This aggregate identity agrees with the more explicit endpoint-pair resolution; neither is a response-density theorem or a subcritical current clock.

The separate supremum budget retains a different upper bound. CFR25–26 and \(\mathsf F_w-\bar d_w=\tau_w-h_w\ge0\) give \(0\le h_w\le\tau_w\), and hence
\[
 \bar d_w(u)\le\mathcal C_w(u)\le\mathsf F_w(u)+h_w(u),\qquad
 |\mathcal C_w(u)-\mathsf F_w(u)|
       \le\tau_w(u)\le1-e^{-2u/\gamma}.
 \tag{CFR34}
\]
There is no claim \(\mathcal C_w\le\mathsf F_w\) or a multiplicative upper comparison for the supremum. CFR31 concerns the actual limit in CFR24. A reduced MP score likewise has only its proved lower-certificate direction.

Take the original complete \(w_R\), \(V_R\), and any prescribed positive \(u_R\to0\), with the same ordinary kernel fixed, in particular \(u_R=\alpha/R\), \(\alpha>0\). Every fixed-R passage is already paid, so
\[
 e^{-2u_R/\gamma}\frac{\mathcal I_{w_R}(u_R)}{V_R}
 \le \lim_{N\to\infty}
       \frac{E\,d_{\mathcal O^{u_R}\cap J_N}(w_R)}{V_R}
 \le\frac{\mathcal I_{w_R}(u_R)}{V_R}.
 \tag{CFR35}
\]
Thus \(\mathcal C_{w_R}(u_R)\), this limit, the true normalized response, and \(L_{w_R}(u_R)=1-EV_{w_R}(D^{u_R})/V_R\) have identical liminf and limsup over all real \(R\to\infty\). Relative size is retained by CFR35 whenever the response is positive, with matching zeros handled without division. A positive limiting lower margin itself is still unproved. No variance-amplitude premise or rate for a physical cutoff appears.

There is a concrete limitation on the paid local floor CFR13. For any almost surely finite random \(S\subseteq\mathcal O^u\), evaluate its canonical graph floor after fixing S. Cauchy–Schwarz and \(k_p\le6\) give
\[
 0\le L_S(w)\le c_\star\sum_{p\in S}\sum_{a:a\sim p}w_a^2,\qquad
 0\le \frac{E L_S(w)}{V_w}
       \le6c_\star(1-e^{-u/\gamma})
       \le6c_\star u/\gamma .
 \tag{CFR36}
\]
Indeed \([(\sum_{B_p}w)^2-\sum_{B_p}w^2]/k_p\le\sum_{a\in B_p}w_a^2\), \(P(p\in S)\le P(p\in\mathcal O^u)=1-e^{-u/\gamma}\), every a has six neighbors, and \(V_w\ge\sum_a w_a^2\) by GKS and the diagonal. Tonelli applies to the fixed \(\ell^1\) source. This includes every \(S_N\), without independence of occupied sites. Thus this particular strict local floor has vanishing normalized expectation at \(u_R=\alpha/R\). CFR36 is not an upper bound on \(d_S\), on its complete full-cut sum or on \(\mathcal I_w\). The remaining actual successive covariances need a quantitative estimate.

## 8. The exact current-law boundary and the capacity direction

This section compares with the **particular peer332 susceptibility row** used in MP14–18 and OC126. Denote it \(Q_\beta^\chi\), to distinguish it from the original critical Gaussian ordered-mark, single-current odd-component law denoted \(Q_R\) in NCO. No equivalence between those two Q laws is asserted.

At the actual parameters of that row,
\[
 C=V_R,\quad W_R=\sum_xw_R(x),\quad\lambda=C/W_R,\quad
 \beta=\beta_c-\frac{s}{6\lambda}\in(0,\beta_c),\quad
 Q_\beta^\chi=\chi_\beta^{-1}\sum_yG_\beta(0,y)
                    P_\beta^{\varnothing,\,0\triangle y}.
 \tag{CFR37}
\]
Here S is the complete positive union-current component of the physical root, including positive even counts. The unnormalized row is
\((\chi_\beta/\lambda)Q_\beta^\chi\); no Gaussian endpoint factor is inserted. [EFNR][EFNR] supplies its fixed-subcritical current law and local-count passage. The physical-root \(y=0\) channel is double vacuum and has exact mixture weight \(1/\chi_\beta\).

On a finite graph containing the root star, the event that all six root incident counts of a vacuum current are zero has probability \(Z^{\varnothing}_{\rm removed}/Z^{\varnothing}\). In the spin partition representation, removing those six couplings changes its Boltzmann factor pointwise by at most \(e^{6\beta}\). Therefore that ratio is at least \(e^{-6\beta}\). Two independent vacuum currents have this event with probability at least \(e^{-12\beta}\). The fixed-subcritical local-count limit preserves this local event. In every \(y\ne0\) channel the sourced current has odd source parity at 0. This finite-star parity condition is preserved by the stated fixed-subcritical local-count passage, so at least one root-incident count is positive and its component cannot be the singleton. Consequently
\[
 Q_\beta^\chi(S=\{0\})
 =\chi_\beta^{-1}P_\beta^{\varnothing,\varnothing}(S=\{0\})
 \ge e^{-12\beta}/\chi_\beta>0 .
 \tag{CFR38}
\]

To compare laws on the same finite space, choose a deterministic J containing 0 and all its six nearest neighbors. Let \(\mu_{\beta,J}\) be the \(Q_\beta^\chi\)-law of \(S\cap J\), and \(\nu_{u,J}\) the ordinary RI law of \(\mathcal O^u\cap J\). Connectivity of S implies \(S\cap J=\{0\}\) if and only if \(S=\{0\}\). An ordinary complete nearest-neighbor trajectory visiting 0 visits a neighbor, so \(\nu_{u,J}(\{0\})=0\). The same fact follows directly from NCO's finite outer-flux approximation: once its outer domain contains the root star, a path can neither be born nor be killed at 0 without a step to a retained neighbor; a path containing 0 has a neighbor in its trace. This zero cylinder probability passes to the actual limiting binary-window law.

With total variation defined as \(\sup_B|\mu(B)-\nu(B)|\), we obtain
\[
 \begin{split}
 \|\mu_{\beta,J}-\nu_{u,J}\|_{\rm TV}
   &\ge\max\{e^{-12\beta}/\chi_\beta,\ e^{-u/\gamma}\},\\
 \|\mu_{\beta,J}-\nu_{u,J}(\,\cdot\mid0\in\mathcal O^u)\|_{\rm TV}
   &\ge e^{-12\beta}/\chi_\beta\qquad(u>0).
 \end{split} \tag{CFR39}
\]
The first singleton event proves the first lower bound and the failure of absolute continuity in that direction. The separate root-occupation event proves the \(e^{-u/\gamma}\) lower bound only for the unconditioned ordinary law. Conditioning at \(u=0\) is undefined. These finite-parameter statements do not assert mutual singularity and do not exclude an approximate comparison with a separately justified allowed error; in particular the singleton lower bound may vanish as \(\beta\uparrow\beta_c\).

The critical susceptibility is not summable, as stated in the retained primary critical/subcritical interface [AD][AD]. Thus setting \(s=0\) in CFR37 does not create a normalized critical Q probability. This entire section is a law boundary at the displayed subcritical parameters, not a source-current clock used in CFR26–35.

Finally, for any fixed finite S and nonzero nonnegative charge a supported on S, the weighted capacity uses
\(\operatorname{cap}_{G,w}(S)=\sup_a(a\cdot w)^2/(aGa)\), with empty-set value zero. Entrywise GKS increases its denominator as \(\beta\) increases, so
\[
 \operatorname{cap}_{G_{\beta_c},w}(S)
       \le\operatorname{cap}_{G_\beta,w}(S)
       \quad(0<\beta<\beta_c).
 \tag{CFR40}
\]
The positive original-row capacity windows proved in [OC126][OC] therefore cannot be made critical lower bounds by that monotonicity alone. OC's actual touching bridge has one potential factor \(F_0\), not an automatically supplied second factor from the surviving-pair covariance. Those results are assessed in their own law and assumptions; their entire probability estimates are not new premises of the critical full-cut equivalence.

## 9. Source ownership, limits and remaining payment

The exact complete restoration, order averaging, strict retained-edge floor and its expectation bound are derived here in the actual graphs. The raw Wick proof is reconstructed from the primary switching statement. The finite joint multiport construction and loop estimate are credited to MP130; its critical fixed-hole passage is the limited extension proved here. The full-source uniform-domain and cumulative-response inputs are the actual ORM statements, with its explicit ADS qualitative critical-magnetization premise. NCO is used for the ordinary kernel normalization, finite flux and finite-window marginal, not for a new unproved critical covariance comparison.

Root supplied the initial interface target, the complete-restoration motive, the fixed-source full-window budget comparison, the positive scalar and endpoint-pair Stieltjes resolvents, full-source measure reconstruction, compensated monotonicity, and the total-variation strengthening. The writing coauthor supplied the detailed successive-edge identities, order averaging, retained-edge minor/floor, raw labelled Wick reconstruction, critical MP passage, Q singleton event and capacity direction, and independently reconstructed the resolvent and domain-limit arguments. Both are formation contributors and neither can independently review this candidate. Actual per-person source reading is recorded separately in the source record; reading another person's ledger does not inherit that person's reading depth. The recovery contributor actually reread the complete saved candidate and serialized source, reconstructed the displayed algebra under its stated interfaces, made the CFR35 loss notation explicit, and replaced the singleton exclusion by the local root-parity argument. This is author-side formation and source integration, not an independent review; it inherits none of the original authors' personal reading depth.

The order of limits is: first a fixed finite hole and a fixed full summable source in its canonical free graphs; then the ordinary finite-hole window limit for each fixed u and source; then the family of all real R and its prescribed \(u_R\). No rate for a growing source is asserted. Source tails justify these passages but never redefine \(w_R\). The supremum budget is distinct from the limit budget and remains outside expectation. The Stieltjes response need not have a density, and the static retained response need not be monotone.

The complete-restoration budget is now quantitatively equivalent to the true response in CFR29–35. This identifies a sufficient and necessary limiting positive margin, but does not prove that margin. The strict local floor has only the explicit \(O(u_R)\) normalized expectation upper bound for that floor. The unestimated quantity is the rest of the sum of genuine successive covariances. No field convergence, pure-power amplitude, Binder margin, non-Gaussian limiting law, OS/stress estimate or Möbius/special-conformal conclusion follows without further mathematics.

No peer/shared file, B43 formation, existing frozen main, navigation, Forum or remote object was modified in this formation. No simulation, graph enumeration, CAS, formal checker or document hash is used as mathematical evidence. The original problem remains **OPEN**.

[MP]: https://github.com/TheorySwampland/ising-model/blob/0ebc499310b95e17fc3bb117d8ce2483e6ba3da4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/multiport-wick-loop-normalizer-and-response.md
[OC]: https://github.com/TheorySwampland/ising-model/blob/0ebc499310b95e17fc3bb117d8ce2483e6ba3da4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-current-energy-capacity-and-hitting-windows.md
[EFNR]: https://github.com/TheorySwampland/ising-model/blob/0ebc499310b95e17fc3bb117d8ce2483e6ba3da4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[AD]: https://arxiv.org/html/1912.07973v4
[ADS]: https://arxiv.org/html/1311.1937v3

**Final adopted scope:** one complete independent review by /root/batch42_independent_review covers all CFR1–40 and every unnumbered proof, limit and law boundary. Root and the available recovery contributor have actually completed full review/handoff reception and acceptance; root has received the recovery receipt. The interrupted original writer has no presumed final-version or review reading. Only this status line and the opening status differ from the reviewed initial main; the initial source, freeze, mirror and review retain their historical states. Positive macroscopic response is still UNPAID; the original problem remains OPEN. See the complete review, batch44 source record and adoption scope for exact identities and reading events.
