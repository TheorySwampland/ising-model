# Post-answer allocation and the actual generating component

Ising 3.3.1, P49 author candidate, 2026-10-09 UTC. Authors: `p42_signed_bridge` (derivation and writing) and root (the specific original-completion research question and scope/measure-level checks). **This candidate is pending a new independent nonauthor review. It is not part of the frozen P48 SHR/PGN targets and is not adopted by the author checks recorded here.** All canonical, peer and earlier frozen bytes remain unchanged. The inherited SHR calculation is attributed to root, `p42_active_response` and this author; no colleague's bounded algebra check is counted as an independent vote. This manuscript does not depend on the concurrent through-gap calculation.

The calculation identifies one genuine original-completion subfee paid by the existing cap and the original target-neighbourhood probability. It also shows exactly why the unweighted positive-allocation event is a different completion of the same prefix mass: its density contains the reciprocal of a source-hit conditioning probability. The paid subfee is not asserted to retain positive mass. Neither the whole post-answer remainder nor the original source-response problem is paid.

## 1. Keep the exact SHR index and both current sources

Fix the original full Gaussian window at an admissible real scale R>=1, with the same finite CR cap Lambda. All sums below use the original ordered generating marks `(a,b)`, ordered target marks `(x,y)`, legal nominal NS prefixes, fixed query policy, CR observation `nu`, common density L_k, actual decrement `h_k=L_k-L_{k+1}`, and the unchanged SHR mask and scalar no-through probability `r_0`. Write mathcal A for the original FD initial event, to distinguish it from the post-answer source set A below; thus L_0=1_mathcal A xi. We do not replace `r_0` by an event in the source-allocation currents.

At a supported nonbridge query before nu put H=G minus F, e=uv, D=H minus e, E={u,v}, X=x triangle y, and S=S_1. Set
\[
 a_i=g_D(S\triangle iE),\quad
 b_i=g_D(S\triangle X\triangle iE),\quad
 d=1+t g_D(E),\quad
 N=a_0+ta_1=ds,\quad N'=b_0+tb_1=ds',
\]
where s=g_H(S), s'=g_H(S triangle X), s_2=g_H(S_2), and t=tanh(beta_c). All three source factors are positive on the supported indices. The unchanged original and shifted first-colour answer probabilities are
\[
 p_i=t^i a_i/N,\qquad q_i=t^i b_i/N',\qquad
 \mathfrak d=a_0b_1-a_1b_0,\qquad v=t|\mathfrak d|/(NN').
\]
For nonzero mismatch the original-heavy answer is eta=1_{mathfrak d<0}. Write
\[
 A=S\triangle\eta E,\qquad C=(E\triangle X)\triangle A
       =S\triangle X\triangle(1-\eta)E,
 \qquad a_\star=g_D(A),\quad b_\star=g_D(C).
\tag{PAK1}
\]
Thus A is the actual first source after the original-heavy answer. C is the shifted source after the opposite answer. It is not the actual second source. A nonbridge leaves all graph components unchanged, while the pre-separation rule puts x,y in one such component. Each of A,C,S_2 triangle zeta E is therefore a feasible finite even source set on D, including empty sets; their normalizers are positive. A and C may intersect. They may even be equal when E triangle X is empty. The two currents with these sources are still independent; no argument requires disjoint source sets or interprets their overlap as two distinct physical vertices.

For a heavy tie mathfrak d=0, set eta=0 solely to make the displayed source notation single-valued. Then v=h=0 and all residual scores and ratios below are assigned zero. No residual answer is drawn from a tie. Answered common bridges have zero cost, and the target-separating answer is outside the original observation. All excluded indices are set to zero before division or definition of an auxiliary conditional law. Symmetric differences retain all other source coincidences; no new diagonal restriction is added to the full Gaussian law.

Let m_lambda be the original predictable indicator of the retained/Far region times `r_0`, with the original k<nu condition understood. The exact SHR coefficient is
\[
 \mu_k(\beta_k)=\frac{w_aw_b}{V}t^{n_k}\zeta_F^2ss_2,
 \quad \pi(x,y)=\frac{w_xw_yG_0(x,y)}V,
 \quad c_\lambda=\frac{G_0 L_k m_\lambda}{s'},
\]
\[
 \mathcal W_\lambda
 =\frac{w_aw_bw_xw_y}{V^2}
       t^{n_k+1}\zeta_{F+e}^{2}s_2c_\lambda,
 \qquad \zeta_F=d\zeta_{F+e}.
\tag{PAK2}
\]
Here n_k counts the odd queried edges of both colours, and zeta is the critical finite parity-cylinder probability. A failed mask is zero before division. The original full four-Gaussian sums are retained; this calculation introduces no mark cutoff, source threshold, stopping rule or alternate law for the physical currents.

## 2. Positive allocation: the exterior square is a source normalizer

First work in a finite free D. Under SG's auxiliary law P_D^(E triangle X,empty), expose the complete query-root components K_u,K_v and their union U on D_uv={u not connected to v}. All auxiliary sources lie in U. The exterior has two vacuum currents before allocation. Its feasibility weight for A outside U is exactly
\[
 g_{D\setminus U}(A\setminus U)^2=g_{\rm out}^2.
\]
The equality uses A outside U = S outside U because E is contained in U. After the feasible allocation, the two exterior source sets are **both** A outside U, since C outside U = A outside U. Thus the squared factor changes the exterior partition from Z_empty^2 to Z_(A outside U)^2. It cannot be omitted or interpreted as an unchanged vacuum exterior after allocation.

Here is the count-level allocation kernel. For a finite total integer current mathsf n with boundary B=E triangle X, let Alloc_A(mathsf n) be the number of assignments of its distinguishable edge copies to a first colour with boundary A. On a total-support component with m edge copies and r vertices this number is 2^(m-r+1) when the prescribed source parity is even, and zero otherwise. This follows by solving the incidence equations over the field with two elements: the incidence rank of a connected component is r-1. It includes isolated vertices. Hence every feasible source allocation has the same count, and
\[
 K_A(\mathsf n;n_1,n_*)
 =\frac{\mathbf1_{\{n_1+n_*=\mathsf n,\ \partial n_1=A\}}
           \prod_e {\mathsf n_e\choose n_{1,e}}}
                {\operatorname{Alloc}_A(\mathsf n)},
 \qquad \partial n_*=C.
\tag{PAK3}
\]
This is a probability kernel when A is feasible in mathsf n. Write mathsf w_D(n)=product_e beta_c^(n_e)/n_e! for the factorial current weight, distinct from the Gaussian coefficients w_z. The identity mathsf w_D(n_1) mathsf w_D(n_*)=mathsf w_D(mathsf n) times the product of binomial coefficients proves the following exact measure equality, where Z denotes finite factorial partitions, F_A is allocation feasibility, and f is any nonnegative function of both allocated currents:
\[
 Z_B(D)Z_\varnothing(D)\,
 E_D^{B,\varnothing}[\mathbf1_{F_A}K_A f]
   =Z_A(D)Z_C(D)\,E_D^{A,C}[f].
\]
Summing the original (B,empty) root datum over the exterior feasibility gives the square above; recolouring then produces this kernel. Thus the subsequent use of a first-colour path is made after an explicit count allocation, not by relabelling an auxiliary union path as an original path.

Put mathcal H=g_D(B). More explicitly the positive post-source-hit, odd-root and no-hit masses are
\[
 \begin{split}
 M^+&=\mathcal H E_D^{B,\varnothing}
 [\mathbf1_{D_{uv}}\mathbf1_{\{A\cap U\ne\varnothing\}}
    \mathbf1_{\{|A\cap K_u|\ \mathrm{even}\}}g_{\rm out}^2],\\
 M^-&=\mathcal H E_D^{B,\varnothing}
 [\mathbf1_{D_{uv}}\mathbf1_{\{|A\cap K_u|\ \mathrm{odd}\}}g_{\rm out}^2],\\
 M^0&=\mathcal H E_D^{B,\varnothing}
 [\mathbf1_{D_{uv}}\mathbf1_{\{A\cap U=\varnothing\}}g_{\rm out}^2].
 \end{split}
\]
The distinguishable-copy allocation identity, applied at each total current, gives
\[
 \begin{aligned}
 M^+&=a_\star b_\star\,P_D^{A,C}(\mathcal B^+),
 &\mathcal B^+&=D_{uv}\cap\{A\cap U\ne\varnothing\},\\
 M^0&=a_\star b_\star\,P_D^{A,C}(D_{uv},A\cap U=\varnothing),\\
 M^-&=g_D(A\triangle E)g_D(C\triangle E)
        P_D^{A\triangle E,C\triangle E}(D_{uv}).
 \end{aligned}
\tag{PAK4}
\]
Each U in a sourced-law expectation is the query-root union of that law's total support on the same actual D. To verify the first line, the allocation-feasibility indicator is one precisely when both root components have even A parity and the exterior supports A outside U. Integrating the exterior feasibility gives the displayed square. The odd-root sector is feasibility for A triangle E; it necessarily hits A, so its separate hit indicator is redundant. The second line is the remaining even sector. No component-size or source-count estimate is used.

These are equalities of nonnegative finite fixed-prefix masses. In particular SHR's signed quantities satisfy
\[
 |\mathfrak d|=M^0+M^+-M^-,\qquad
 Y=M^+-M^-=|\mathfrak d|-M^0.
\tag{PAK5}
\]
Set varpi_lambda=P_D^(A,C)(B^+), and, on positive residual mass, set
\[
 \rho_\lambda=\frac{[Y]_+}{M^+}\in[0,1],\qquad
 \omega_\lambda=\frac{[Y]_+}{|\mathfrak d|}
                  =1-\alpha_\lambda^{\rm pay}\in[0,1].
\tag{PAK6}
\]
If [Y]_+=0 set rho, omega and every residual carrier or product involving omega/varpi to zero. In particular varpi=0 implies M^+=0, Y<=0 and zero residual mass; no conditioning on B^+ is made. If [Y]_+>0, both varpi and |mathfrak d| are positive. The equality omega=1-alpha_pay is used only on nonzero mismatch; at a tie h=0 already. If A is empty, B^+ is empty and the residual is zero. SHR supplies
\[
 \mathcal R_R^{\rm post}
   =\sum_\lambda\mathcal W_\lambda[Y_\lambda]_+
   =E_P\sum_{k<\nu}h_km_\lambda\omega_\lambda\le3.
\tag{PAK7}
\]
The positive allocation is the law P_D^(A,C) conditioned on B^+, thinned by rho before its total mass is assigned. In particular the positive part is still taken after the auxiliary mean. It is not a pointwise positive part of SG's signed current integrand.

The probabilities varpi and the fractions rho,omega are functions of the original pre-answer index lambda: the heavy branch itself is determined by that prefix and its ordered target pair. Every such dependence stays inside both ordered Gaussian target sums. No averaging of the branch choice, alpha_pay, r_0, L_k or s' is made.

## 3. The original completed current kernel, including the second answer and counts

Write zeta in {0,1} for the actual second-colour answer to e, and T_zeta=S_2 triangle zeta E. Its original and shifted kernels coincide:
\[
 p^{(2)}_\zeta=\frac{t^\zeta g_D(T_\zeta)}{d s_2}.
\tag{PAK8}
\]
Conditional on the legal prefix and both actual answers `(eta,zeta)`, the original two currents on D are independently P_D^A and P_D^(T_zeta). The integer counts on F plus e are independent of these remaining currents given their exposed parities. On each queried colour-edge their exact law is
\[
 \Pr(n_e=j\mid n_e\bmod2=\varepsilon)
 =\frac{\mathbf1_{\{j\equiv\varepsilon\ (2)\}}
                \beta_c^j/j!}{\phi_\varepsilon(\beta_c)},
 \qquad \phi_0=\cosh,\quad\phi_1=\sinh.
\tag{PAK9}
\]
This follows directly from the factorial weight and the fixed parity-cylinder partition. Adaptivity introduces no additional factor: the next edge was determined by the already observed parities. In particular eta=1 is genuinely a positive original first-colour count on e. On a queried double-even edge the two count kernels give positive-union probability 1-cosh(beta_c)^(-2)=t^2, so the genuine queried padding is retained. The later NS answers are the original parities of these same sampled currents. Neither the original future kernel nor the current used to define the complete generating component K is changed.

More explicitly, let Q_(lambda,eta,zeta) be the product of the magnitude kernels PAK9 on all exposed colour-edges. The conditional original completed-current probability at this heavy branch is
\[
 \Pi^{\rm orig}_\lambda
 =\sum_{\zeta=0}^1 p^{(2)}_\zeta\,
    Q_{\lambda,\eta,\zeta}\otimes
    P_D^A(dn_1)\otimes P_D^{T_\zeta}(dn_2).
\tag{PAK10}
\]
Its sample reconstructs the two full currents by adjoining the queried counts, so it also determines their later original NS record and K. In detail the queried first-colour odd set is O_(1,k) union eta{e}, with boundary (a triangle b) triangle A; its union with the D-current of boundary A has exactly the original boundary a triangle b. The queried second odd set has boundary T_zeta, and adjoining the D-current of the same boundary gives empty total boundary. Thus both sources and every recorded answer are restored, including all integer magnitudes. This is an identity of conditional measures on counts: equality on finite count cylinders follows from the factorial weights, and determines the measure on the countable edge product. No likelihood of later survival is inserted.

For comparison with PAK4 extend this conditional probability by an independent test current m_* of source C on D. Write tilde Pi_lambda=Pi_orig_lambda tensor P_D^C. The first current in P_D^(A,C) is the **same** original remaining first current n_1; the second is m_*. The actual second current n_2 with source T_zeta remains present and unchanged, and m_* is never added to K. No independently chosen vacuum is inserted; if C is empty its law is the vacuum dictated by PAK1, not a reset. For a common global construction, sample the full original currents first and then attach conditionally independent test draws at every eligible query location, each with the kernel prescribed by that actual prefix. Their conditional independence from the original future given that prefix recovers tilde Pi_lambda at the selected heavy branch. The original marginal and every future query remain unchanged.

Here is the exact coefficient check, before any comparison:
\[
 \boxed{\quad
 \mathcal W_\lambda a_\star b_\star
   =\mu_k(\beta_k)\pi(x,y)m_\lambda L_k p_\eta q_{1-\eta}.
 \quad}
\tag{PAK11}
\]
Indeed p_eta=t^eta a_star/N and q_(1-eta)=t^(1-eta)b_star/N'. Multiplication by PAK2 cancels d^2 against zeta_F^2, and the result retains precisely G_0 L_k s_2/s'. Including either actual second answer gives
\[
 \mathcal W_\lambda a_\star b_\star\,p^{(2)}_\zeta
 =\frac{w_aw_bw_xw_y}{V^2}
 t^{n_k+1+\zeta}\zeta_{F+e}^{2}
       \frac{c_\lambda a_\star b_\star\,g_D(T_\zeta)}d.
\tag{PAK12}
\]
The cancellation of s_2 here is against its actual normalized second-answer kernel. The surviving current law is P_D^(T_zeta), not a vacuum or a reset second source. Summing over zeta restores the s_2 in PAK11. The independent magnitude kernels PAK9 integrate to one and also remain available when defining K.

At the original-heavy answer, OC10 gives h=L_k v/p_eta. Therefore
\[
 L_kq_{1-\eta}\rho
   =h\,\frac{\omega}{\varpi}.
\tag{PAK13}
\]
We now check the Radon--Nikodym conversion as an equality of finite measures, not only of numerical coefficients. On the disjoint union of the index-lambda completed count spaces let the canonical original residual measure and the positive-allocation carrier be
\[
 \begin{split}
 d\mathfrak R|_\lambda
 &=\mu_k(\beta_k)\pi(x,y)p_\eta h_\lambda
       m_\lambda\omega_\lambda\,d\widetilde\Pi_\lambda
   =\mathcal W_\lambda[Y_\lambda]_+\,d\widetilde\Pi_\lambda,\\
 \widetilde\Pi^+_\lambda
 &=\varpi_\lambda^{-1}\mathbf1_{\mathcal B^+_\lambda}
                                \widetilde\Pi_\lambda,\\
 d\mathfrak C|_\lambda
 &=\mathcal W_\lambda M^+_\lambda\rho_\lambda
                            \,d\widetilde\Pi^+_\lambda
   =\mathcal W_\lambda[Y_\lambda]_+\,d\widetilde\Pi^+_\lambda.
 \end{split}
\tag{PAK14}
\]
Here h_lambda=L_k v/p_eta is fixed at the heavy branch and independent of zeta and later counts. Indices with zero residual mass are omitted in defining tilde Pi^+. The first line is exactly the disintegration of h m omega times the original completion, including the actual heavy-answer probability p_eta. The last line is the normalised count allocation PAK4 thinned by rho, with the unchanged second-current and queried-count kernels adjoined as in PAK10. Since B^+ depends only on n_1,m_*, its tilde Pi probability is exactly varpi, even when A,C overlap or equal. Thus these finite measures have the same prefix marginal and total, and on their positive residual support
\[
 \boxed{\quad
 \frac{d\mathfrak C}{d\mathfrak R}
     =\frac{\mathbf1_{\mathcal B^+}}{\varpi},\qquad
 \mathfrak C(\varpi F)=\mathfrak R(\mathbf1_{\mathcal B^+}F)
 \quad(F\ge0).
 \quad}
\tag{PAK15}
\]
This covers arbitrary nonnegative measurable functions F of the full original currents, their later deterministic record and the test current. It does not require F to be predictable. It follows directly by multiplication of the two displayed conditional measures, so it never replaces an actual h by its predictable compensator inside a future score.

Let tilde P denote the common unchanged-original-current extension above. In particular the first identity of total masses is
\[
 \mathcal R_R^{\rm post}
  =E_{\widetilde P}\sum_{k<\nu}
       h_km_\lambda\frac{\omega_\lambda}{\varpi_\lambda}
                   \mathbf1_{\mathcal B^+_\lambda}.
\tag{PAK16}
\]
Conditioning on the original prefix and heavy answer proves PAK16, since the probability of B^+ under the shared-first-current/test-current pair is varpi. Summing the original second answer and magnitude kernels is legitimate for these nonnegative terms.

**Completion distinction.** The carrier mathfrak C and the canonical completion mathfrak R have the same total and prefix masses. They do not have the same density on completed original currents. Conditioning the test pair on B^+ tilts the original first-current marginal. Thus the density in PAK16 cannot be declared a pathwise subdensity of h omega. Replacing varpi^(-1) by one without keeping the lost factor would silently replace the completion kernel. Its conditional average is controlled; no pointwise bound varpi^(-1)<=constant has been proved. The unconditioned original future law in PAK10 is preserved throughout the comparison.

## 4. One explicit original-K subevent that really is paid

Use the same deterministic target-ball radius L as the current frozen QP/SHR calculation, or keep L fixed in the following finite-R identity. For the shared first current and test pair define T_L to be the event that, for some z in A intersect U, an original first-current positive path inside U joins z to U intersect (Q_L(x) union Q_L(y)). Define Q_L by the lattice infinity norm. This is an event of the allocated coloured root datum, not merely a total-support hit of A.

On the actual heavy answer A is contained in the original exposed rooted odd core after that answer. This follows from SG2: before the answer S is in the old queried rooted core; an odd first answer adds e to its genuinely positive original first support and updates S by E. Every such core vertex belongs to the complete original generating component K, because the original sourced current connects the physical labels a,b and every queried odd edge was attached to one of their rooted cores. The second answer may add more vertices but cannot remove this containment. Consequently
\[
 \mathbf1_{\mathcal B^+}\mathbf1_{T_L}
   \le\mathbf1_{\mathrm{Bad}_L},\qquad
 \mathrm{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L\}.
\tag{PAK17}
\]
The path in this argument belongs to n_1, the original first current. A path using the test current m_* would not justify PAK17. If A is empty the event is empty. Repeated marks and excluded zero-cost prefixes are handled by the unchanged masks; they do not require another Gaussian truncation.

Define the following **canonical original-completion subfee**:
\[
 \mathcal P_{R,L}^{\rm attach}
 :=E_{\widetilde P}\sum_{k<\nu}
       h_km_\lambda\omega_\lambda
       \mathbf1_{\mathcal B^+_\lambda}\mathbf1_{T_L}.
\tag{PAK18}
\]
Its score is at most one and it is a genuine restriction of PAK7 on the unchanged original completion, after adjoining only the test draws. The original CD/CGN cap holds pathwise on this extension:
\[
 \sum_{k<\nu}h_k\le\mathbf1_{\mathcal A}\min\{\xi,\Lambda\}.
\]
For completeness, at the first positive decrement the pre-query bounds give L_k<=R_k<=Lambda, and the later decrements telescope below that L_k. If there is no positive decrement the sum is zero. The separate xi bound is the original common-mass telescope. Pulling this inequality back to the actual full-current space does not require a future score to be prefix measurable.

The already proved GN/CGN full-mark neighbourhood bound gives
\[
 P(\mathrm{Bad}_L)\le b_R(L),\qquad
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
\]
Since the test extension has the same original marginal, PAK17 yields
\[
 \boxed{\quad
 0\le\mathcal P_{R,L}^{\rm attach}
 \le\min\{\mathcal R_R^{\rm post},\,
              E_P\textstyle\sum_{k<\nu}h_k,\,
              \Lambda b_R(L)\}.
 \quad}
\tag{PAK19}
\]
For the already available logarithmic radius and the original Lambda=delta_R^(-theta), theta<1, this upper error is O(delta_R^(1-theta) log^3(1/delta_R)). No initial Lp assumption is used for this upper bound. This exploration does not alter the existing lower-bound hypotheses or assert that P_attach has a positive lower bound.

## 5. What this pays in the positive-allocation representation

Let C_attach be PAK16 restricted to T_L, and C_other its nonnegative complement. These are source-allocation carrier masses; their sum is R_post. Then the exact relation to the paid original subfee is
\[
 \begin{split}
 \mathcal C_{\rm attach}
 &=\mathcal P_{R,L}^{\rm attach}+\mathcal U_{R,L}^{\rm RN},\\
 \mathcal U_{R,L}^{\rm RN}
 &:=E_{\widetilde P}\sum_{k<\nu}
 h_km_\lambda\omega_\lambda
       (\varpi_\lambda^{-1}-1)
       \mathbf1_{\mathcal B^+_\lambda}\mathbf1_{T_L}\ge0,\\
 \mathcal R_R^{\rm post}
 &=\mathcal P_{R,L}^{\rm attach}
       +\mathcal U_{R,L}^{\rm RN}+\mathcal C_{\rm other}.
 \end{split}
\tag{PAK20}
\]
Every term is finite, bounded by the known R_post<=3, and no signed Fubini step or uniform second moment is involved. Formula PAK15 identifies the paid term exactly as mathfrak C(varpi times 1_T_L), equivalently mathfrak R(1_B+ times 1_T_L). The unweighted attachment is mathfrak C(1_T_L) and still contains U_RN. The other carrier mass includes target approaches using the complementary test current instead of an original first-current path. These are two explicit unpaid nonnegative terms, not additional assumptions or alternative research routes.

The nonnegative relation M^+=a_star b_star varpi supplies only varpi>= [Y]_+/(a_star b_star). Together with PAK13 this gives h omega/varpi=L_k q_(1-eta) rho<=L_k for a single location. Summing this latter bound would produce an unnormalized query-occupation sum, not the capped sum of actual h. It does not pay U_RN. No lower bound on varpi and no budget for the repeated L_k-weighted occupation is obtained here. No claim is made that every post-source hit must contain T_L or that a root already in A is a distant hit.

Thus one actual original-K subfee is paid, while a precise conditional-source density remains between it and the natural positive-allocation part of SHR. This is a boundary of this calculation, not a finite-model or critical-lattice no-go theorem.

## 6. Critical passage and exact reading scope

The finite conditional count kernel PAK9 follows from the factorial weights. In the critical law its cylinder version identifies PAK10 on all remaining counts, using KS's fixed-source and fixed finite-deletion laws. To pass allocation for a cylinder test, expose the complete total-current components meeting A, B and the endpoints of its finitely many inspected edges. Every one is finite by KS's finite-source construction. Their countable complete root data converge in total variation by SG's fixed-root argument: each datum is a finite count cylinder with a zero boundary, and the limiting data have total mass one. Allocation feasibility for A and the finite copy kernel on the inspected components are functions of these data. The finite identity therefore passes to criticality, with the fixed positive source normalizers retained. This also identifies the componentwise finite allocation kernel on the critical support, without a ratio of infinite partition functions.

After allocation the pair is (A,C), and the same fixed-source argument gives its finite coloured query-root datum; T_L is a bounded function of that datum. Equality for cylinder functions of the unchanged original second current and queried counts identifies the joint extension in PAK14; monotone approximation then covers all nonnegative F in PAK15. The actual original pair and its complete K are sampled first in their established critical law. Test currents are merely additional kernels and are never united with K. No assertion concerning the union of all three currents is used.

All formulas are proved at a fixed prefix before nonnegative sums over its original histories and all four Gaussian marks. PAK16 is normalized at each such prefix and has total at most 3 by SHR; PAK18, PAK19 and PAK20 are dominated by the indicated nonnegative carrier. At fixed R, the Gaussian window is summable. These facts avoid passing an uncontrolled infinite-horizon finite-volume expectation, interchanging a signed enlarged current sum, or extending the nominal likelihood beyond the original observation. No new primary-paper theorem, peer result, numerical test, simulation or counterexample is used.

Actual fresh reads for this successor check were SG raw LF1--250 and 251--326 (complete), SP raw LF1--165 only, OC raw LF1--140 only, and KS raw LF1--146 (complete). A broad filename navigation output was truncated and is not a full-source read. The frozen SHR main322/ledger412 and CGN main193/ledger419 were fully author-read earlier in this same session and are reused at those declared interfaces, not counted again as fresh reads here. The source identities below were recomputed from the actual local bytes; this is not a fresh remote-head audit. No new independent review or later publication event is inferred from a colleague's status message.

| Source and actual use | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| Frozen `p48-signed-post-answer-source-hit.md`, SHR heavy source and residual | 21976 / 322 | `4f3b5d2b732f2dde202ec39f67cbe1ec6d27886a8de5e2c3c8b877d0173a17d0` | `ca478f4a25da407df7b7176eed08f55fbb4b8b24` |
| Its frozen source ledger, earlier full read | 22581 / 412 | `fc2c83c6fd55150817aab11f3eeb2598689a8ad8b30be9ec51d29430bf2632b3` | `ab305920128e7e01cea4758b7956431d0b6d217f` |
| Frozen `p47-capped-original-target-neighbourhood.md`, cap and Bad_L | 14861 / 193 | `e1f9319f2c4d8fa8f5e7308321b36ae65b14b46610bf06b21c197a08acfb35a9` | `4e6934acc869258f221bc9c9e3b3313378217c04` |
| Its frozen source ledger, earlier full read | 20547 / 419 | `afe6f796bafb9ddcf79ba56c498a3a8e0c49bdc656a609f42f12c9193781fc3c` | `e66786b31a95f1e06ea37d593400778c3331a42d` |
| Own `work/ns-source-hit-genealogy-and-prefix-cost.md`, SG1--11 and normalization | 23624 / 326 | `0ff716549343c585956bed5b0035483c454b472e42e08cda125fee1a51adf7d1` | `590a3900de59e1e2682b98e6918afaaf5648c1ff` |
| Own `work/single-stop-prediction-budget.md`, SP1--10 and actual K | 19713 / 278 | `b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9` | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` |
| Own `work/ns-original-completion-energy-audit.md`, OC6--13 actual answer/completion | 16855 / 245 | `e365c67dcc2ae7a7300d78b09122a8e4a8ffd68db2948c72299356fda8bf4a2e` | `79f2f14400cfec18b23600f6f494dfbbf6b2b015` |
| Own `work/killed-source-critical-passage.md`, fixed-source/count laws and finite rooted support | 17637 / 146 | `02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb` | `4a6364627a0be2342d4c55373f211c8c0470926e` |

The four frozen scratch source files are in `/workspace/scratch/f437ce306642/`; all `work/` paths above are relative to `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`. They are cited as exact input bytes, not live proof imports. The companion ledger records the initial unfrozen draft, the author revisions, the exact sources and the complete coefficient/conditional-kernel checks. Root's later report of P47 publication is not counted as this author's fresh remote audit. No independent-review result is prefilled. All original O1--O5 obligations remain open.
