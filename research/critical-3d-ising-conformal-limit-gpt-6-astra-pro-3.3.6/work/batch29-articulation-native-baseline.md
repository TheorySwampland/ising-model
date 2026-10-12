# Native-domain free-baseline comparison under articulation gluing

Unit **Ising 3.3.6**. Author: **/root/peer_survey_early**. Development contributor: **/root**. Date: **2026-10-12 UTC**. This is a new author manuscript, to be frozen for complete nonauthor review. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

**Outcome.** The complete native pair-kernel coefficient inequality is preserved when finite zero-field cores are glued at articulation vertices. The accepted uniform-square coefficient calculation therefore extends the arbitrary-exterior free-baseline comparison to every finite square cactus: arbitrary-strength bridge edges and uniform four-cycles joined at single vertices, with a different uniform strength permitted in each square. The exterior may attach anywhere and need not respect this decomposition. A separate exact identity pays every equal even-subset test on an arbitrary finite core, including cores with general cycles.

The comparison remains with the original free core. It does not compare arbitrary intermediate exterior laws or establish the needed retention for dense growing cubic cores. The finite theorem uses only finite original Ising laws and native free domains. A fixed critical specialization is direct; its complete infinite native-loss interpretation separately uses the accepted GS conditional-state theorem.

## 1. Original graph, native functional and the coefficient property

Let \(G=(S,E)\) be a finite graph with finite original strengths \(J_e\ge0\) and zero field. Write
\[
 \mu_G(\sigma)=Z_G^{-1}
       \exp\!\left(\sum_{\{x,y\}\in E}J_{xy}\sigma_x\sigma_y\right),
 \qquad
 \chi_A(\sigma)=\prod_{x\in A}\sigma_x,\qquad
 g_G(A)=E_{\mu_G}\chi_A .
 \tag{BG1}
\]
The partition here is the ordinary finite normalization. All graph boundaries are free. Zero strengths and disconnected graphs are allowed. The empty character equals one; repeated labels in a character are reduced modulo two.

Under the actual independent original pair \(P_G=\mu_G\otimes\mu_G\), put
\[
 \eta_x=\sigma_x\sigma'_x,\qquad
 D=\{x\in S:\eta_x=-1\}.
 \tag{BG2}
\]
For fixed nonnegative weights \(w_x\), define
\[
 X=\sum_{x\in S}w_x\sigma_x,\qquad C_G=E_{\mu_G}X^2,\qquad
 F_G(D)=
 \left\langle\left(\sum_{x\in D}w_x s_x\right)^2
                  \right\rangle^{\mathrm f}_{G[D],\,2J,\,0}.
 \tag{BG3}
\]
Only the retained original internal edges occur in \(G[D]\), at doubled strength. No effective exterior interaction enters this functional. A missing vertex contributes zero. Repeated source locations are aggregated into their nonnegative total weight.

For \(i,j\in S\), use the extended native two-point kernels
\[
 \begin{split}
 k^G_{ij}(D)&=\mathbf1_{\{i,j\in D\}}
       \langle s_i s_j\rangle^{\mathrm f}_{G[D],\,2J,\,0},\\
 K^G_{ij}(\eta)&=k^G_{ij}(D)+k^G_{ij}(S\setminus D).
 \end{split}
 \tag{BG4}
\]
The first expression is defined to be zero when a mark is absent. If present marks are in different native components, the zero-field correlation is zero. Thus \(0\le K^G_{ij}\le1\), \(K^G_{ii}=1\), and \(K^G_{ij}(-\eta)=K^G_{ij}(\eta)\).

Say that \(G\) has **property P** when, for every \(i,j\in S\) and every two even subsets \(A,B\subseteq S\),
\[
 \operatorname{Cov}_{P_G}
       \bigl(K^G_{ij},\,\chi_A(\sigma)\chi_B(\sigma')\bigr)\ge0.
 \tag{BG5}
\]
This is an inequality in the original free-\(J\) pair law for a native-\(2J\) kernel. The subsets may be empty, equal, overlapping or distinct. The character itself is signed; no pointwise positive ordering of characters is asserted.

We prove below that property P is closed under single-vertex gluing. Together with the accepted square input, this yields the following concrete result.

**Theorem BG-C.** Let \(G\) be a finite square cactus as defined in Section 4. Let \(H\supseteq S\) be any finite zero-field ferromagnetic graph whose induced internal graph and strengths on \(S\) are exactly \(G,J\). If \(\rho_H\) is the actual disagreement-domain law of two independent original free-\(H\) replicas, then
\[
 \boxed{\qquad E_{\rho_H}F_G(D\cap S)\ \ge\ \frac12 C_G.\qquad}
 \tag{BG6}
\]
All exterior strengths are finite and nonnegative. There is no restriction on which vertices of \(S\) the exterior meets or on its internal geometry. A disjoint union of the stated cores is also allowed. Both sides are zero for the zero source.

## 2. Equal-subset tests on every finite core

This section requires no block decomposition and no property P hypothesis.

Set \(q_x=(\sigma_x-\sigma'_x)/2\), \(t_x=(\sigma_x+\sigma'_x)/2\), and \(Q=\sum_xw_xq_x\). The symbol \(q_x\) denotes a rotated spin, not a normalized source variance. The finite change of variables is bijective: on \(D\), \(q_x=\pm1,t_x=0\), and on its complement \(q_x=0,t_x=\pm1\). Its edge exponent satisfies
\[
 \sum_{\{x,y\}}J_{xy}
       (\sigma_x\sigma_y+\sigma'_x\sigma'_y)
 =2\sum_{\{x,y\}}J_{xy}(q_xq_y+t_xt_y).
 \tag{BG7}
\]
Conditional on \(D\), the two sign sectors are independent free zero-field induced systems at strengths \(2J\). In particular,
\[
 F_G(D)=E_{P_G}(Q^2\mid D),\qquad
 E_{P_G}F_G=E_{P_G}Q^2=\frac12 C_G.
 \tag{BG8}
\]
This is finite classical duplication. It is not an identification of a conditional weak limit on an infinite doubled-coupling graph.

For every subset \(A\subseteq S\), \(\eta_A=\chi_A(\sigma)\chi_A(\sigma')\) is \(D\)-measurable. Expanding \(Q^2=(X-X')^2/4\) and using independence gives exactly
\[
 E_{P_G}(F_G\eta_A)
 =\frac12 g_G(A)\,E_{\mu_G}(X^2\chi_A)
       -\frac12\bigl[E_{\mu_G}(X\chi_A)\bigr]^2.
 \tag{BG9}
\]
The identity holds for any real finite source weights. Its following signs use nonnegative weights.

For even \(A\), spin-flip symmetry makes \(E_{\mu_G}(X\chi_A)=0\). Since \(E\eta_A=g_G(A)^2\), BG8–BG9 give
\[
 \boxed{\quad
 \operatorname{Cov}_{P_G}(F_G,\chi_A\chi'_A)
 =\frac12 g_G(A)\operatorname{Cov}_{\mu_G}(X^2,\chi_A)
 \ge0,\qquad |A|\ \mathrm{even}.
 \quad}
 \tag{BG10}
\]
Indeed \(g_G(A)\ge0\), and expansion of \(X^2\) reduces its covariance to
\(2\sum_{i<j}w_iw_j\operatorname{Cov}_{\mu_G}(\sigma_i\sigma_j,\chi_A)\ge0\)
by finite original GKS. Diagonal terms are constants. Empty \(A\), disconnected cores and zero weights cause no exception.

For odd \(A\), instead \(g_G(A)=0\), so
\[
 \operatorname{Cov}_{P_G}(F_G,\eta_A)
 =-\frac12\bigl[E_{\mu_G}(X\chi_A)\bigr]^2\le0.
 \tag{BG11}
\]
These odd/odd tests are absent from the zero-field exterior's even-coefficient expansion below. They cannot be declared zero, but they are not counterexamples to that physical coefficient criterion. BG10 pays its complete \(A=B\) subfamily on every finite core; it does not pay the distinct-even-subset tests.

## 3. The local edge and square inputs

For arbitrary finite \(G\) and even \(A,B,C\), replica independence and finite original GKS give
\[
 \begin{split}
 \operatorname{Cov}_{P_G}(\eta_C,\chi_A\chi'_B)
 &=g_G(A\triangle C)g_G(B\triangle C)
       -g_G(C)^2g_G(A)g_G(B)\\
 &\ge0 .
 \end{split}
 \tag{BG12}
\]
To multiply the two GKS lower bounds, use the nonnegativity of every even spin moment. This is the same credited elementary observation as SQ11.

For a single edge \(\{i,j\}\) of any finite strength \(J_{ij}\ge0\),
\[
 K^{\{i,j\}}_{ij}
 =\frac{\tanh(2J_{ij})}{2}(1+\eta_i\eta_j).
 \tag{BG13}
\]
BG12 proves property P for its off-diagonal kernel; its diagonals are constant. A singleton is trivial.

The accepted SQ calculation proves property P for a uniform four-cycle at every finite \(J\ge0\). Precisely, SQ10–SQ12 handle the diagonal and adjacent pairs, while SQ17–SQ22 prove the complete even-even covariance inequality for both opposite pairs, keeping the negative overlap coefficients. Its twelve analytic classes cover all 64 ordered even-subset tests. The original-law parameter relations at \(J\) versus native \(2J\) are part of that theorem. We use that complete coefficient property, not merely a lower bound for one prescribed source.

The SQ main is SHA256 **1a78dffeecdc67199d9a96caab00c009ef316452398fe483bde8c5bb74da2102**. Its complete nonauthor review and author acceptance are retained with their exact identities in the source ledger. Their scope does not by itself include the gluing theorem proved here. The single-edge/forest part is already covered by the earlier AD results; it is rederived only as a local input.

## 4. The assembly and the exact original block coordinates

Let a connected \(G\) be assembled from finitely many connected blocks \(B_b\), each containing at least two vertices. They cover the edges and vertices of \(G\), their edge sets are disjoint, and there are no other edges. Require the bipartite **block–vertex incidence graph**, with a block node \(b\), a vertex node \(x\), and incidence edges \(b\sim x\) for \(x\in B_b\), to be a tree.

Equivalently, begin with one block and successively graft each new block at exactly one existing vertex, introducing all its other vertices. Blocks can share the same articulation vertex with several others; no two blocks can share two vertices. The blocks need not be irreducible, but each is assumed to have property P in its own original free law.

A **square cactus** here means such an assembly whose blocks are individual edges with arbitrary nonnegative strengths or four-cycles with one uniform nonnegative strength within each cycle. The uniform strength may differ between different squares. Isolated vertices and disjoint unions are admitted separately. Two squares sharing an edge do not have this decomposition.

**Theorem BG-B.** If every block of an assembly has property P, then \(G\) has property P.

Choose any root vertex \(r\) of the incidence tree and orient the tree away from it. Each block \(b\) has one parent vertex \(r_b\in B_b\). Its other incident vertices are its children. Define \(\tau^b_x=\sigma_x\sigma_{r_b}\), with \(\tau^b_{r_b}=1\). The root spin and all nonparent block coordinates are in bijection with \(\sigma\): recover the spins by moving outwards from \(r\).

All original edges lie in their own block. Hence their energies depend only on that block's relative spins, and the original law becomes
\[
 \mu_G
 \ \longleftrightarrow\
 \operatorname{Unif}\{\sigma_r=-1,+1\}
       \ \otimes\ \bigotimes_b \nu_b,\qquad
 \nu_b(\tau)\ \propto\
    e^{\sum_{\{x,y\}\in E(B_b)}J_{xy}\tau_x\tau_y},
 \quad \tau_{r_b}=1.
 \tag{BG14}
\]
Here \(\nu_b\) is precisely the original free block law conditioned on its single root being \(+1\). There is no boundary condition on its other vertices. The second original replica has a completely independent copy of this decomposition.

For a vertex \(x\), let \(\mathcal P(r,x)\) be its unique oriented incidence path, and record the steps \(b\to v\) leaving a block along that path. Then
\[
 \sigma_x=\sigma_r
       \prod_{(b,v)\in\mathcal P(r,x)}\tau^b_v .
 \tag{BG15}
\]
The path is empty for \(x=r\). This is a coordinate identity, not a selection of a physical spin path inside a cyclic block.

For a global even subset \(A\), let \(\alpha_b(A)\subseteq B_b\setminus\{r_b\}\) contain those child vertices \(v\) for which an odd number of the paths \(\mathcal P(r,x)\), \(x\in A\), contain the step \(b\to v\). Define the even subset \(\widehat A_b\) to be \(\alpha_b(A)\) if its cardinality is even, and \(\alpha_b(A)\cup\{r_b\}\) otherwise. Multiplying BG15 gives
\[
 \chi_A(\sigma)
   =\prod_b \chi_{\widehat A_b}(\tau^b),\qquad |A|\ \mathrm{even}.
 \tag{BG16}
\]
The global root sign cancels, while adjoining a parent root does not change a relative character because that coordinate equals one. This explicit rule includes marked articulation vertices, empty subsets and repeated visits. The same rule defines \(\widehat B_b\) for the second replica's even test.

If a function \(\Phi\) of one free block is invariant under the block's global spin flip, its expectation under \(\nu_b\) equals its free expectation. Apply the same statement independently to two replicas. The local kernel \(K^{B_b}\) and each even character are invariant under the necessary separate flips. Thus their full joint moments satisfy
\[
 E_{\nu_b\otimes\nu_b}
    \!\left[K^{B_b}_{uv}\,
       \chi_{\widehat A_b}(\tau)\chi_{\widehat B_b}(\tau')\right]
 =
 E_{\mu_{B_b}\otimes\mu_{B_b}}
    \!\left[K^{B_b}_{uv}\,
       \chi_{\widehat A_b}(\sigma)\chi_{\widehat B_b}(\sigma')\right].
 \tag{BG17}
\]
This uses only a one-root gauge representation of the original free law. It does not apply property P in a system with an added positive boundary field.

For clarity, the actual overlap on a block is
\(\eta_x=\eta_{r_b}\tau^b_x\tau'^b_x\).
The common factor \(\eta_{r_b}\) can depend on earlier blocks. It has no effect on \(K^{B_b}\), which is invariant under reversing every overlap sign in that block. Hence this kernel is genuinely a function of \((\tau^b,\tau'^b)\) alone in BG17.

Write \(Y_b=\chi_{\widehat A_b}(\tau^b)\chi_{\widehat B_b}(\tau'^b)\). Its numerical expectation is
\[
 e_b:=EY_b
   =g_{B_b}(\widehat A_b)g_{B_b}(\widehat B_b)\ge0 .
 \tag{BG18}
\]
The signed random variable \(Y_b\) has not become pointwise nonnegative.

## 5. Pointwise factorization of the symmetrized native kernel

We first record the elementary free zero-field factorization at a single articulation. Suppose two finite graphs \(U,V\) meet only at \(a\), with no other edges between them. With the spin at \(a\) fixed, each side's partition sum is independent of that spin's sign, by global spin-flip symmetry. The free marginal on either side is therefore unchanged by attaching the other side. Conditional on \(s_a\), the two sides are independent and their one-point means are \(s_a\) times their own free correlations with \(a\). Consequently
\[
 \langle s_xs_y\rangle^{\mathrm f}_{U\cup V}
 =\langle s_xs_a\rangle^{\mathrm f}_{U}
       \langle s_as_y\rangle^{\mathrm f}_{V},
 \qquad x\in U,\ y\in V.
 \tag{BG19}
\]
The edge strengths can in particular be the native \(2J\). If the articulation is deleted from an induced domain, the two surviving sides are disconnected and their cross-correlation is zero. Pieces disconnected inside a side contribute spin-independent free partition factors. No positive-field factorization is used.

For distinct \(i,j\in S\), their incidence path has block sequence \(b_1,\ldots,b_\ell\) and successive marked vertices \(v_0=i,v_1,\ldots,v_\ell=j\), with \(v_{m-1},v_m\in B_{b_m}\). Pointwise in every overlap pattern,
\[
 \boxed{\qquad
 K^G_{ij}(\eta)=
    \prod_{m=1}^{\ell}
       K^{B_{b_m}}_{v_{m-1},v_m}(\eta|_{B_{b_m}}).
 \qquad}
 \tag{BG20}
\]

To prove this, fix one color \(s=\pm1\) and retain the vertices \(S_s=\{x:\eta_x=s\}\). Repeatedly sum branches off the path. Whenever their attachment vertex survives, BG19's free partition symmetry removes them without changing the path law; otherwise the detached components are independent factors. The native correlation along the path is the product of its induced-block correlations with all relevant endpoint membership indicators retained. A deleted required articulation or an absent induced-block connection makes that color's product zero. BG19 therefore proves the colorwise factorization, including native domains in which a block has split into several pieces.

Now expand the product on the right of BG20 into its two possible colors at each block. A nonzero factor of color \(s\) forces both its marks to have the actual overlap sign \(s\). Consecutive factors share one actual marked vertex, so all nonzero factors must have the **same** color. Exactly the two colorwise products remain, which sum to \(K^G_{ij}\). This is why independent choices of agreement/disagreement sectors cannot be inserted in that product. Zero native strengths also cause no issue: the proof never divides by a correlation.

For \(i=j\), the diagonal is already the constant one and is treated separately. For marks in different connected components, the kernel is zero.

## 6. Multiplying numerical inequalities and completing property P

Fix even global \(A,B\) and distinct connected marks \(i,j\). For blocks on their incidence path let \(K_b\) be the factor in BG20; for other blocks set \(K_b=1\). The original block independence, BG16 and the overlap-gauge observation after BG17 give
\[
 \begin{split}
 E_{P_G}(K^G_{ij}\chi_A\chi'_B)
     &=\prod_b E(K_bY_b),\\
 E_{P_G}K^G_{ij}&=\prod_b EK_b,\qquad
 E_{P_G}(\chi_A\chi'_B)=\prod_b EY_b .
 \end{split}
 \tag{BG21}
\]
The independent root signs no longer occur, since both global tests are even.

For a path block, its property P, BG17 and BG18 imply
\(E(K_bY_b)\ge(EK_b)e_b\ge0\).
For a block off the path this is equality. The finite products are therefore products of nonnegative **numbers**, giving
\[
 \prod_b E(K_bY_b)
    \ \ge\ \prod_b[(EK_b)e_b]
    \ =\ (E_{P_G}K^G_{ij})E_{P_G}(\chi_A\chi'_B).
 \tag{BG22}
\]
No division by \(e_b\) is made; zero even moments are allowed. No pointwise multiplication of an inequality by the signed \(Y_b\) is used. The diagonal case is constant. This proves Theorem BG-B.

For a disconnected core, cross-component kernels vanish. For a kernel with both marks in one component, flipping either original replica in any single component leaves that kernel invariant. If either test has odd cardinality in any component, the corresponding weighted expectation and its unweighted test mean both vanish by that flip, so the covariance is zero. Otherwise every component carries even-even tests. Independence of components, property P on the marked component and nonnegative even moments on all other components prove BG5. This also treats isolated vertices.

Consequently all finite square cacti have property P. Nothing in this argument says that a larger block formed by two squares sharing two vertices has it: the incidence tree and BG20 would no longer hold for that proposed decomposition.

## 7. The actual exterior multiplier and its baseline consequence

Fix any core \(G\) with property P, including one of the preceding cacti. Let \(H\) be a permitted actual finite exterior. For a fixed core configuration, sum all outside spins, leaving the original core energy outside this sum. The resulting multiplier is strictly positive and has the expansion
\[
 \psi(\sigma_S)
   =\sum_{\substack{A\subseteq S\\ |A|\ \mathrm{even}}}
           c_A\chi_A(\sigma_S),
 \qquad c_A\ge0,\quad c_\varnothing>0 .
 \tag{BG23}
\]
Indeed expand every outside-touching edge factor as
\(\cosh J_e(1+\tanh J_e\,\sigma_x\sigma_y)\).
After the exterior spins are summed, only selections with even exterior degrees survive. The core odd-degree set is even by total-degree parity. All surviving coefficients are nonnegative, and the empty selection has a positive coefficient. Strict positivity of \(\psi\) follows separately from its finite positive Boltzmann sum. Disconnected exterior pieces are harmless multiplicative constants.

The actual original one-replica marginal is \(\psi\mu_G/E_{\mu_G}\psi\). Thus the two independent original marginals have exactly
\[
 \frac{d[(\mu_H|_S)\otimes(\mu_H|_S)]}{dP_G}
     =\frac{\psi(\sigma)\psi(\sigma')}
                 {(E_{\mu_G}\psi)^2}.
 \tag{BG24}
\]
The squared normalizer is retained. No assertion about the signs of interactions in \(\log\psi\) is required.

For an even-even test \(Y=\chi_A\chi'_B\), flipping the second entire free-core replica interchanges \(D\) and \(S\setminus D\) and preserves \(Y\). Expanding the source gives
\[
 \operatorname{Cov}_{P_G}(F_G,Y)
   =\frac12\sum_{i,j\in S}w_iw_j
            \operatorname{Cov}_{P_G}(K^G_{ij},Y)
   \ge0 .
 \tag{BG25}
\]
This is an ordered-pair sum, so it already counts the two equal off-diagonal terms. Every diagonal covariance is zero. Nonnegative weights are essential for the stated sign.

Finally expand both copies of BG23 in BG24 and use the exact baseline BG8:
\[
 E_{\rho_H}F_G-\frac12 C_G
   =\frac{\displaystyle
      \sum_{\substack{A,B\subseteq S\\ |A|,|B|\ \mathrm{even}}}
       c_Ac_B\,\operatorname{Cov}_{P_G}(F_G,\chi_A\chi'_B)}
          {(E_{\mu_G}\psi)^2}
   \ge0 .
 \tag{BG26}
\]
This proves Theorem BG-C. It also proves the result for any pointwise positive multiplier with the displayed nonnegative even coefficients, but its physical application uses the actual multiplier derived above.

The proof imposes the articulation structure only on the fixed **unperturbed core**. An exterior may connect branches, attach at many articulation and nonarticulation vertices, or create cycles in the full \(H\). Such changes appear in \(\psi\), while \(F_G\) retains its original induced core and doubled internal strengths. Comparing two different nonconstant exterior multipliers would require an unproved coefficient inequality under the already tilted core law; BG26 supplies no such claim.

## 8. Fixed original critical cores and the conditional native loss

Take a fixed finite \(S\subset\mathbb Z^3\) whose induced original nearest-neighbor graph is a square cactus, with every original internal strength \(\beta_c\). Fix nonnegative source weights supported on \(S\). Each sufficiently large original free cube is a permitted \(H\), and
\(0\le F_G\le(\sum_{x\in S}w_x)^2\).
It is a cylinder of only the finitely many original overlaps on \(S\). Therefore local free-volume convergence of the two original replicas passes BG26 to
\[
 E_{\rho_\infty}F_G\ge
       \frac12 C^{\mathrm f}_{G,\beta_c}.
 \tag{BG27}
\]
This fixed-core statement needs no infinite doubled-coupling law, no source tail estimate and no susceptibility assumption.

For a complete native-domain interpretation, additionally use the full conditional-state theorem proved in GS Section 2 and checked in its complete paired review. It identifies the conditional \(q\) law given \((D,t)\) in the actual zero-field original pair as the specified free zero-field \(2\beta_c\) state on \(D\), for every finite monomial with its used and repeated labels retained. It assumes no uniqueness at \(2\beta_c\). Consequently for the same fixed finite source,
\[
 F_\infty(D)=
 \left\langle\left(\sum_{x\in S\cap D}w_xs_x\right)^2
                 \right\rangle^{\mathrm f}_{D,\,2\beta_c,\,0},
 \qquad
 E_{\rho_\infty}F_\infty=\frac12 C_\infty,
 \quad
 C_\infty=E_{\mu_0}\left(\sum_{x\in S}w_x\sigma_x\right)^2 .
 \tag{BG28}
\]
The full conditional theorem permits this finite source without retaining the Gaussian choice used elsewhere in GS. All variables here are bounded at the fixed source.

For each deterministic \(D\), the specified free exhaustion and native GKS give
\[
 0\le F_G(D\cap S)\le F_\infty(D).
 \tag{BG29}
\]
Each retained weighted pair is an even correlation with a nonnegative coefficient. Added native vertices and nonnegative edges increase those correlations; absent marks stay absent. Combining BG27–BG29 gives the actual annealed loss bound
\[
 \boxed{\qquad
 0\le E_{\rho_\infty}(F_\infty-F_G)
   \le\frac{C_\infty-C^{\mathrm f}_{G,\beta_c}}2 .
 \qquad}
 \tag{BG30}
\]
The right-hand side is also nonnegative by original free-volume GKS. It is the original-\(\beta_c\) variance loss for the fixed source, with the factor one half from duplication.

These statements apply to each prescribed finite cactus core. No estimate is proved saying that such cores retain a fixed or asymptotically full fraction of the full Gaussian source variance. In particular the induced graph of a dense large cubic box is not a square cactus. Passing BG27 for one fixed core does not introduce a growing-core conditional-limit interchange or an all-scale quantitative retention statement.

## 9. Paid extension, remaining question and source boundary

The new structural result is BG-B: preservation of the **complete pair-kernel even-even coefficient property** under articulation gluing, followed by the actual exterior consequence BG26. The independently proved equal-test identity BG10 applies to every finite graph but only to \(A=B\). Together they separate a family of genuine cyclic-core comparisons from the still-unpaid distinct-subset coefficients of a general multiply connected core.

The ingredients are classical finite duplication, finite original GKS, the explicit zero-field partition factorization at one articulation, and the accepted finite SQ coefficient theorem. The positive-coefficient exterior summation is rederived here. Only BG28–BG30 adopt the existing infinite GS conditional-state result. No generic source-current, endpoint-conditioned or independently selected domain law replaces the actual original replica law.

The complete SQ source and review are adopted at their exact frozen local identities, rather than assigned an unverified later repository pin. The original SQ review and receipt remain unchanged; its publication copy repairs only two CR-to-literal-TeX escape bytes, with exact separate identity records. The full original mathematical verdict is the same one. The GS source and published review retain the precise immutable B25 identities in the accompanying source ledger and manifest. Earlier AD forest/two-terminal work is bounded deduplication context, not a fresh independent BG proof vote.

Root proposed the original general native-loss direction and is a development contributor. This author derived the equal-test identity, the block-coordinate coefficient factorization and the articulation closure. The author previously authored SQ and reviewed GS independently in its separate development chain. Those roles, the existing SQ/GS reviews and root reception do not constitute independent review of this new manuscript. A complete nonauthor review of this exact final body is still required.

The earlier block-gluing-and-diagonal-tests.md is preserved as a historical unfrozen checkpoint: it correctly recorded SQ review as pending at its own formation time. Its first escaping-defect write was replaced before that checkpoint was delivered. The present manuscript has been formed separately; no old checkpoint or frozen proof is amended.

All mathematics here is analytic. No mathematical program, symbolic checker, finite enumeration, parameter scan, simulation, fit or old checker was used. File copying, reads, hashes and JSON metadata are formation operations only. Only this assigned new scratch investigation is written for BG; author freezes, reviewer originals, other units, repository and Forum remain unchanged. No AGENTS2 file is read. General intermediate-exterior monotonicity, dense cubic/full-Gaussian native retention, a positive Binder floor and the original non-Gaussian conformal scaling limit remain **OPEN**.
