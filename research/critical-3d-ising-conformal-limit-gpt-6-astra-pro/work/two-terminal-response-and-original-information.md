# Exact two-terminal response compression of the original retained hull

Ising 3.3.1. R2C-v1 author candidate. Author: /root/plane_core_successor. 2026-10-12 UTC. This is a new bounded deduction after SAC-v1 and its real author acceptance. It has not yet received an independent noncontributor review. The author contributed SAC; root supplied coordination and scope only, with no new formula, parameter, proof or repair here.

**Outcome.** In the original positive-support record, source-free pieces with two retained attachment vertices can be replaced, as statistics, by their exact even/odd response ratio. Their interiors may have arbitrary cycles, and multiple pieces between the same two vertices may be combined. All possible original source positions and all plane contact vertices remain. The erased graph information, together with the previously erased SAC pieces, has zero conditional P-versus-Q information at fixed response record and original plane forest. After the actual numerator selection its exact cost is a gate cost at most \(m\log(1/m)\). If the plane forest is also forgotten, the same single bound \(m\log(C_\beta/m)\) pays the entire conditional record, without a factor for the number or size of the pieces.

This is an original-weight conditional information payment. The response ratios themselves remain in the retained record and may be very large or very small. Their signed count/bin information is not bounded here. PS16 and every original O1–O5 obligation remain open. The construction never replaces the physical model by an effective Ising graph or changes the original count law.

## 1. Exact old inputs and the fixed positive-support activity

Use the original selected integer \(R\), fixed integer \(L\ge8\), original critical free state, and the nonnegative compact profiles \(u_R,v_R\) of PS/SAC. Write
\[
 \Pi=\{0\}\times[-LR,LR]^2,\quad p=1_\Pi,\quad
 \mathcal U=\operatorname{supp}u_R\cup\operatorname{supp}v_R\cup\Pi,\qquad
 P=Q_{uv},\quad Q=Q_p .
 \tag{R2C1}
\]
The original normalizers are \(C_{uv}=E M_{u_R}M_{v_R}\) and \(V_p=E M_p^2\). P selects ordered marks with mass \(u_R(a)v_R(b)G(a,b)/C_{uv}\), then the independent currents with boundaries \(a\triangle b,\varnothing\). Q retains all ordered plane pairs, including repetitions, with its own normalizer. No successful-source prior is introduced.

The record \(\omega=(S,F)\) consists of the complete marked positive-total-current component and every positive edge in it. All crossing edges and all induced internal edges outside F have count zero in both currents. Every positive edge has all its positive integer total magnitudes summed, with every allocation between the two currents. The inherited fixed-record probabilities are
\[
 P(\omega)=\frac{A_{uv}(F)}{C_{uv}}\,e(S),\qquad
 Q(\omega)=\frac{A_p(F)}{V_p}\,e(S).
 \tag{R2C2}
\]
Here \(e(S)>0\) is the actual critical limit of the finite exterior vacuum partition ratio squared. It is not an infinite partition quotient.

Set \(E=\cosh(2\beta)-1>0\), \(O=\sinh(2\beta)>0\), and \(r=O/E=(\tanh\beta)^{-1}\). For any finite connected positive-edge graph \((V,F)\), all its marked-source activities have the already known exact formula
\[
 W_F(a,b)=2^{1-|V|}
  \sum_{\substack{\eta\subset F\\\partial\eta=a\triangle b}}
                   O^{|\eta|}E^{|F|-|\eta|}.
 \tag{R2C3}
\]
This is SV4, not a new parity representation. For clarity, its full integer justification is short. Fix a positive total current with \(N_e\) labelled copies on every edge. Connectedness makes the incidence rank \(|V|-1\), so the number of allocations with prescribed first boundary \(a\triangle b\) is \(2^{\sum_eN_e-|V|+1}\). Multiplying by the total factorial weight and grouping allocations recovers both original current weights. Summing each positive even total count gives E; summing each odd total count gives O. A repeated pair has empty parity but retains its mark. The singleton has activity one.

The other operative input is the accepted SAC-v1. Its old PLCE core \(\mathfrak c\), source-preserving articulation hull \(\kappa=(S_*,F_*)\), and original removed plane forest \(\mathcal T\) are retained with their precise meanings. In particular, \((\mathfrak c,\mathcal T)\) reconstructs \(\omega\); \(P_0=S_*\cap\Pi\), \(d=|P_0|\ge1\); all cores over one \(\kappa\) have one plane forest alphabet; and SAC11–16 give the actual quantities \(\mathcal E_\kappa(\mathcal T),b_\kappa,Z_\kappa,\pi_\kappa,\bar\theta_\kappa\) with \(1\le\bar\theta_\kappa\le C_\beta\). SAC25–28 retain the original PLCT count restriction and PS target. These are named old inputs, not new proofs or additional independent votes.

## 2. A canonical disjoint decomposition with protected terminals

Fix one finite SAC hull and put \(A=\mathcal U\cap S_*\). This set contains every possible original source in the hull, not merely the sampled marks. In particular it contains all its plane contacts and is nonempty. Consider the connected components D of the positive graph induced by \(F_*\) on \(S_*\setminus A\). Their attachment sets are
\[
 \partial_A D=\{a\in A:\{a,x\}\in F_*\text{ for some }x\in D\}.
 \tag{R2C4}
\]
Every attachment set is nonempty, by connectedness of \(F_*\). Retain all of A and every component with at least three attachments. Call the retained vertex set K and retain every original positive edge with both endpoints in K; call this edge set \(F_K\).

For each single terminal a, group all deleted components with attachment set \(\{a\}\), if any, into one graph \(B_a\). For each unordered pair of distinct terminals \(\{a,b\}\), group all deleted components with exactly that attachment set into \(B_{ab}\). A group includes those components, its terminal(s), and precisely all original positive edges having at least one endpoint in those components. It contains no edge of \(F_K\). Each group is connected; distinct groups have disjoint interiors and edges and can meet only at protected terminals. Every deleted vertex belongs to exactly one group. Grouping all components with a common pair is part of the definition, so no ordering or overlap convention is needed.

The one-terminal provision is harmless even if none occurs in a particular minimal SAC hull. The two-terminal provision is not restricted to dangling decorations: a removed piece can be necessary to connect two different source regions. Its response is then essential retained data. Nor is the kept graph \((K,F_K)\) required to be connected before the response edges are inserted.

All removed vertices lie outside the finite \(\mathcal U\), hence outside \(\Pi\). A vertex in the coordinate plane beyond the finite patch can still be removed; “source-free” concerns \(\mathcal U\). The exact plane vertex set and every positive edge wholly within \(\Pi\) stay unchanged. No assertion is made that these are separators in the ambient cubic lattice. The original record still fixes every unused ambient chord and crossing count to zero.

## 3. The exact response of a completely occupied block

For any group B with terminal set J of size one or two and positive edge set \(F_B\), define
\[
 Z_B(\theta)=
 \sum_{\substack{\eta\subset F_B\\\partial\eta=\theta}}
                   O^{|\eta|}E^{|F_B|-|\eta|},
 \qquad
 \gamma_B=2^{-|V(B)\setminus J|}Z_B(\varnothing).
 \tag{R2C5}
\]
The boundary equality holds on all vertices of B; thus every interior vertex has even total-current parity. When \(J=\{a\}\) only \(\theta=\varnothing\) is possible. When \(J=\{a,b\}\), the two possible sectors are \(\varnothing\) and \(\{a,b\}\), and put
\[
              \rho_B=\frac{Z_B(\{a,b\})}{Z_B(\varnothing)}
                   \in(0,\infty).
 \tag{R2C6}
\]
Both sums are strictly positive: the empty odd-edge set contributes to the denominator and a terminal path contributes to the numerator. They are finite sums at a fixed finite positive beta. No correlation inequality, computational certificate or probability lower bound is required.

Construct an abstract finite multigraph on K by retaining \(F_K\) and adjoining one labelled response edge \(e_B\) for each two-terminal group. Its labels record the two actual protected terminal positions and the exact value \(\rho_B\), without the erased interior. Keep the response edges distinct from any original edge between the same terminals. The resulting graph is connected: each passage through a removed two-terminal group becomes its response edge, while a one-terminal excursion is dispensable for connecting kept vertices.

Define its analytical source activity by
\[
 W_\sigma(a,b)=2^{1-|K|}E^{|F_K|}
  \sum_{\substack{\zeta\subset F_K\sqcup\{e_B\}\\
                         \partial\zeta=a\triangle b}}
       r^{|\zeta\cap F_K|}
       \prod_{B:e_B\in\zeta}\rho_B,\qquad
 \Gamma_2(\kappa)=\prod_B\gamma_B .
 \tag{R2C7}
\]
The label \(\sigma\) is the entire retained object \((K,F_K,\{(J_B,\rho_B):|J_B|=2\})\). It is a deterministic statistic of \(\kappa\); on the inherited cemetery set assign \(\sigma=\dagger\). Empty products and the connected singleton use the preceding conventions. Connectedness and positive weights make \(W_\sigma(a,b)>0\) for every retained even pair, including a repetition.

**Exact contraction.** For every \(a,b\in K\), and hence for all original source pairs, simultaneous restriction of the odd-edge set in R2C3 to the disjoint groups gives
\[
 \boxed{\quad
 W_{F_*}(a,b)=\Gamma_2(\kappa)W_\sigma(a,b),\qquad
 A_{uv}(F_*)=\Gamma_2(\kappa)A_{uv}^{\sigma},\qquad
 A_p(F_*)=\Gamma_2(\kappa)A_p^{\sigma}.
 \quad}
 \tag{R2C8}
\]
Here the two latter quantities use exactly the old ordered source sums of \(W_\sigma\), with the coefficients at their actual retained positions. Every interior parity must vanish because no source lies there. Each two-terminal group therefore supplies precisely one of its two R2C5 weights; its parity adds modulo two to that of the retained edges at the terminals. Conversely these choices with the global retained parity constraint reconstruct every odd-edge set exactly once. The factor \(2^{1-|S_*|}\) splits as \(2^{1-|K|}\prod_B2^{-|V(B)\setminus J_B|}\), proving every factor in R2C8. In particular no assumed factorization of two conditioned physical current laws is hidden in the contraction.

The same identity holds after attaching any admissible original plane forest \(\mathcal T\): all its vertices are disjoint from the erased interiors and all its possible plane sources remain in the enlarged kept set. The factors \(\Gamma_2(\kappa)\) are unchanged.

The exact response has a necessary distinction from a free-block spin correlation. For a completely occupied path of length \(h\ge2\) it is \(\rho_B=r^h>1\). For two internally disjoint occupied terminal paths of lengths \(h,k\ge2\), grouped into one cycle block,
\[
 \rho_B=\frac{r^h+r^k}{1+r^{h+k}}<1,
 \quad\text{since }(r^h-1)(r^k-1)>0 .
 \tag{R2C9}
\]
The two even sectors are both paths even or both odd; the two odd sectors choose exactly one odd path. These are hand calculations of the displayed finite polynomials. They show why setting \(\tanh K_{\rm eff}=\rho_B\), or asserting one uniform comparison direction with 1, would be wrong. The weights in R2C7 are analytical responses of a fixed fully occupied support, not a new physical Ising law.

The old three-terminal-current-signature note already proves a different two-terminal reduction for unrestricted free-block currents, preserving projected connectivity at fixed ordinary terminal correlation. Its full five-sector signature includes the sector where the terminals are disconnected. R2C5 instead fixes every edge of the observed block to be positive in the total current. That older result is credited for the gluing mechanism and the distinction between projected and hidden information; it does not provide the original-record entropy calculation below. No claim of literature-wide or repository-wide priority is made.

## 4. Preserve the exact plane forest, then sum the actual exterior

Let \(\mathcal K_\sigma\) be all genuine finite SAC hulls giving the same \(\sigma\). This is at most countable even though the response values are written as exact real numbers: the domain consists of countably many finite lattice graphs at one fixed beta. No algorithm for deciding equality of symbolic response expressions is assumed.

All hulls in \(\mathcal K_\sigma\) have the same \(P_0=K\cap\Pi\), the same positive plane edges, and the same first plane point. Therefore SAC9's plane forest alphabet is common; denote it by \(\mathscr A_\sigma\). The common factor R2C8 cancels in every ordered plane-root coefficient of SAC10. Its source tilt consequently satisfies
\[
 T_\kappa(\mathcal T)=T_\sigma(\mathcal T)\ge1
       \qquad(\kappa\in\mathcal K_\sigma,\ 
                       \mathcal T\in\mathscr A_\sigma).
 \tag{R2C10}
\]
This preserves the same-root mutual tree distances, the ordered cross terms and all diagonal marks. It does not replace them by independent depths.

Define directly in the already constructed original critical law
\[
 \mathcal E_\sigma(\mathcal T)
       =\sum_{\kappa\in\mathcal K_\sigma}
                   \Gamma_2(\kappa)\mathcal E_\kappa(\mathcal T),
 \qquad b_\sigma=\mathcal E_\sigma(\varnothing).
 \tag{R2C11}
\]
This includes the entire original SAC sum over old cores and the actual \(e(S_0(\mathfrak c)\cup V(\mathcal T))\) in every summand. Neither \(b_\sigma\) nor \(\mathcal E_\sigma\) is identified with a free exterior partition factor on K.

The summation is legitimate without a tail bound on the erased graphs. Using the actual bare-core atoms from SAC12, which are mutually distinct, gives
\[
 \frac{A_p^\sigma}{V_p}b_\sigma
    =\sum_{\kappa\in\mathcal K_\sigma}
       \sum_{\mathfrak c\in\mathcal C_\kappa}Q(\omega=\mathfrak c)
    \le1,\qquad 0<b_\sigma<\infty .
 \tag{R2C12}
\]
There is at least one genuine hull/core, and \(A_p^\sigma>0\) because a plane mark remains. Nonnegative summation preserves the old exterior monotonicity, so \(0<\mathcal E_\sigma(\mathcal T)\le b_\sigma\) on the common finite alphabet. Put D equal to its ratio there and zero on invalid forests. It is decreasing under extension of forest addresses and \(D_\sigma(\varnothing)=1\).

With \(x=\sinh^2\beta\), define
\[
 Z_\sigma=\sum_{\mathcal T\in\mathscr A_\sigma}
                 x^{n(\mathcal T)}D_\sigma(\mathcal T),\qquad
 \pi_\sigma(\mathcal T)=
        Z_\sigma^{-1}x^{n(\mathcal T)}D_\sigma(\mathcal T),\qquad
 \bar\theta_\sigma=E_{\pi_\sigma}T_\sigma .
 \tag{R2C13}
\]
The alphabet is finite at fixed \(R,L,\sigma\), and \(1\le Z_\sigma<\infty\). Summing the original atoms, with no conditioning of Q, proves
\[
 \begin{split}
 P(\sigma)&=\frac{A_{uv}^\sigma}{C_{uv}}b_\sigma Z_\sigma,
 & Q(\sigma)&=\frac{A_p^\sigma}{V_p}
                       b_\sigma Z_\sigma\bar\theta_\sigma,\\
 P(\mathcal T\mid\sigma)&=\pi_\sigma(\mathcal T),
 & Q(\mathcal T\mid\sigma)&=
             \pi_\sigma(\mathcal T)T_\sigma(\mathcal T)/\bar\theta_\sigma .
 \end{split}
 \tag{R2C14}
\]
The P conditional is used only when \(P(\sigma)>0\).

For completeness the old uniform tilt bound passes without any new forest comparison. By nonnegative summation,
\[
 \bar\theta_\sigma
 =\frac{\sum_{\kappa\in\mathcal K_\sigma}
          \Gamma_2(\kappa)b_\kappa Z_\kappa\bar\theta_\kappa}
        {\sum_{\kappa\in\mathcal K_\sigma}
          \Gamma_2(\kappa)b_\kappa Z_\kappa}
 \in[1,C_\beta].
 \tag{R2C15}
\]
The denominator is \(b_\sigma Z_\sigma>0\). This is a convex average of SAC16 with auxiliary positive weights, including zero-bulk-mass reference fibers. It is not an assertion that P and Q use the same unconditional hull weights.

## 5. The erased interior information has its original gate cost

At fixed \((\sigma,\mathcal T)\), on a positive P fiber, the original old hull has the common conditional law
\[
 P(\kappa\mid\sigma,\mathcal T)
 =Q(\kappa\mid\sigma,\mathcal T)
 =\frac{\Gamma_2(\kappa)\mathcal E_\kappa(\mathcal T)}
              {\mathcal E_\sigma(\mathcal T)} .
 \tag{R2C16}
\]
Combining this with SAC15 gives the same common conditional distribution of the entire original old core \(\mathfrak c\), and hence of the full record \(\omega\), given \(Y=(\sigma,\mathcal T)\). This identity includes the genuinely weighted embeddings of all erased blocks and all their correlations with the exterior. It asserts neither independent blocks nor a common conditional law at fixed \(\sigma\) alone.

Let \(\xi(\omega)\) be any indicator supported on finite positive-contact records in a fixed finite box, including the unchanged original dense, spatial and PLCT gates. Set \(\nu=\xi P\), \(m=\nu(1)\le1\), and \(a_Y=P(\xi=1\mid Y)\). The count \(M\) is known from Y. Since the ungated conditionals just proved agree,
\[
 \boxed{\quad
 \sum_Y\nu(Y)D\!\left(\nu(\omega\mid Y)\Vert Q(\omega\mid Y)\right)
   =\sum_Y P(Y)a_Y\log(1/a_Y)
   \le m\log(1/m).
 \quad}
 \tag{R2C17}
\]
The equality follows because the selected conditional density is \(\xi/a_Y\). The bound is concavity of \(a\log(1/a)\), with a zero-selection remainder for any other P mass. It holds for the original unnormalized measure, with the continuous zero convention at \(m=0\). It does not assume that density or spatial success is preserved under graph compression.

If the plane forest is forgotten as well, R2C14 and R2C16 give
\[
 \frac{dP(\omega\mid\sigma)}{dQ(\omega\mid\sigma)}
       =\frac{\bar\theta_\sigma}{T_\sigma(\mathcal T(\omega))}.
 \tag{R2C18}
\]
Writing \(a_\sigma=P(\xi=1\mid\sigma)\), the selected conditional KL is
\[
 \log\bar\theta_\sigma-\log a_\sigma
       -E_{\nu(\cdot\mid\sigma)}\log T_\sigma
       \le \log C_\beta-\log a_\sigma.
 \]
Consequently the entire selected conditional record has one uniform allowance,
\[
 \boxed{\quad
 0\le\mathcal L_\sigma(\nu):=
   \sum_\sigma\nu(\sigma)
      D\!\left(\nu(\omega\mid\sigma)\Vert Q(\omega\mid\sigma)\right)
 \le B(m):=m\log(C_\beta/m)\le\log C_\beta+1/e .
 \quad}
 \tag{R2C19}
\]
It is not multiplied by the number of response edges, the number of internal vertices or the number of articulation pieces.

Indeed the deterministic chain \(\mathfrak c\mapsto\kappa\mapsto\sigma\) gives exactly
\[
 \mathcal L_\sigma
 =\mathcal L_\kappa+
   \sum_\sigma\nu(\sigma)
     D\!\left(\nu(\kappa\mid\sigma)\Vert Q(\kappa\mid\sigma)\right).
 \tag{R2C20}
\]
SAC19 further splits the first term. All these nonnegative terms together are covered by R2C19. R2C17 is the sharper exact statement when the original plane forest is retained. These statements concern only the specified \((S,F)\) record. They make no additional entropy claim for the separately hidden source coordinates, current colors or integer magnitudes.

## 6. The original signed count/bin interface on the response record

Retain the entire original Q count law q and exactly the PS bins, including overflow. For \(\alpha_k=\nu(M=k)\), use the old weighted definitions on the new record:
\[
 \begin{split}
 \mathscr C^\sigma&=
   \sum_B\alpha_B D(\nu(\sigma\mid B)\Vert Q(\sigma\mid B)),\\
 \mathscr H^\sigma&=
   \sum_k\alpha_k D(\nu(\sigma\mid M=k)\Vert Q(\sigma\mid M=k)),\\
 \mathscr T^\sigma&=
   \sum_{\sigma,B}\nu(\sigma,B)
       D(\nu(M\mid\sigma,B)\Vert Q(M\mid\sigma,B)).
 \end{split}
 \tag{R2C21}
\]
The reference includes all genuine response records and its cemetery sector. Only zero numerator terms are absent. At fixed numerator box there are finitely many original positive-edge records, hence finitely many selected response records, and every positive selected atom has positive reference mass.

The two orders of the joint \((\sigma,M)\) chain rule, then conditional data processing from \(\omega\) to M, give
\[
 \mathcal R(\alpha)+\mathscr H^\sigma
      =\mathscr C^\sigma+\mathscr T^\sigma,\qquad
 0\le\mathscr T^\sigma\le\mathcal L_\sigma\le B(m).
 \tag{R2C22}
\]
Thus
\[
 \boxed{\quad
 \mathscr C^\sigma-\mathscr H^\sigma
 \le\mathcal R(\alpha)
 \le\mathscr C^\sigma-\mathscr H^\sigma+B(m).
 \quad}
 \tag{R2C23}
\]
The signed difference cannot be replaced by either nonnegative term separately. It is precisely the original-weight compensation that remains to be estimated.

For \(Z=\kappa\) or \(Z=\mathfrak c\), conditional chain rules at fixed \((\sigma,B)\) and \((\sigma,M)\) prove
\[
 \begin{split}
 0&\le\mathscr C^Z-\mathscr C^\sigma\le B(m),&
 0&\le\mathscr H^Z-\mathscr H^\sigma\le B(m),\\
 \left|(\mathscr C^Z-\mathscr H^Z)
             -(\mathscr C^\sigma-\mathscr H^\sigma)\right|
       &\le B(m).
 \end{split}
 \tag{R2C24}
\]
For example the first difference is part of the full-record conditional KL at fixed \(\sigma\), after the nonnegative bin term has been split off; the count version is identical. The two differences lie in the same interval \([0,B(m)]\), so their difference has absolute value at most B(m), not twice B(m). No sign for the signed discrepancy is claimed.

## 7. The same count gate and exact remaining target

On every finite positive-contact original record,
\[
 d(\sigma)=|K\cap\Pi|=d(\kappa)=d(\mathfrak c),\qquad
 M=d(\sigma)+n(\mathcal T).
 \tag{R2C25}
\]
Therefore the exact original PLCT event \(\mathsf G_R=\{M\le A_\beta d+(4/\eta_\beta)\log V_p\}\) has the same indicator with any of these d statistics. Its proof is not rerun. Averaging SAC25 with each law's own conditional hull weights also gives
\[
 E_P[e^{\eta_\beta M}\mid\sigma]\le e^{b_\beta d(\sigma)},\qquad
 E_Q[e^{\eta_\beta M}\mid\sigma]\le
                         C_{\beta,*}e^{b_\beta d(\sigma)} .
 \tag{R2C26}
\]
Every conditional is on positive finite-record mass, and P and Q use their own mixtures. No equality of their hull priors is assumed.

Take the original selected measure \(\nu=\chi_{N_R}1_{\mathsf G_R}P\), with the actual dense test evaluated on the original induced graph on S and \(N_R\asymp R^4\) from PS. Its count law is the already defined \(\widehat\mu_{N_R}\). Apply the paid PLCT19 localization error and R2C23 directly, using one conditional allowance:
\[
 \left|\mathcal R(\mu_{\rm dense})
          -(\mathscr C^\sigma(\nu)-\mathscr H^\sigma(\nu))\right|
 \le C_L/R+C'_\beta V_p^{-2}+B(m).
 \tag{R2C27}
\]
No extra SAC allowance is added; R2C19 already covers the whole conditional chain.

At each fixed L on the stipulated original branch \(J_R=\log(1/\delta_R)\to\infty\),
\[
 \mathcal R(\mu_{\rm dense})=o(J_R)
 \quad\Longleftrightarrow\quad
 \mathscr C^\sigma(\nu)-\mathscr H^\sigma(\nu)=o(J_R).
 \tag{R2C28}
\]
The removed conditional information is uniformly \(O(1)\), hence \(o(J_R)\), under the actual original weights. The right side remains an unpaid estimate. Neither a collapse branch nor positive retained mass is assumed to exist merely to state this equivalence.

On a positive bulk response record the remaining exact likelihood is
\[
 \frac{P(\sigma)}{Q(\sigma)}
 =\frac{V_p}{C_{uv}}\,
       \frac{A_{uv}^\sigma}{A_p^\sigma}\,
       \frac1{\bar\theta_\sigma}.
 \tag{R2C29}
\]
The factor \(\bar\theta_\sigma\) is bounded, but neither the analytical activity ratio nor its within-bin variation has been bounded here. A long source-connecting corridor leaves its large \(r^h\) response in \(\sigma\). A removed cyclic component need not leave a response comparable to one. Pieces with three or more protected attachments retain their actual graphs. Their sizes, source activities and original weighted signed information remain uncontrolled by this theorem.

## 8. Limit order, provenance and conclusion boundaries

R2C3–9 are finite connected-support identities. They first hold in a genuine finite free outer graph containing the full original source supports and the record collar, with its own \(C_{uv,H},V_{p,H}\) and exact exterior ratio. For each fixed record the existing passage to the prescribed critical free state is used before R2C11's countable sum. Finiteness comes from actual Q mass in R2C12, not a graph enumeration or a new partition function. The plane alphabet at each response record is finite. Conditional entropy is computed directly at fixed numerator box against the unconditioned full reference, with infinite or zero-contact records kept at their designated cemetery value. There is no growing-record entropy exchange with an outer-volume limit.

Only after this fixed-\(R,L\) construction are the original \(N_R\) and \(\mathsf G_R\) used. The selected-radius limit is taken at fixed L and L remains last. There is no new all-real-radius statement, exponent, pure-power normalization, positive physical defect, scale-law uniqueness or conformal covariance.

SAC supplies the original law, articulation and plane-forest contracts, their accepted conditional-information proof, and the old PS/PLCT reduction. SV supplies the known connected full-integer parity representation and an important failed-bound boundary: its ordinary-spin potential majorant has large original-law cost, which is not a lower bound on the true count KL. The old two-terminal free-block signature supplies the bounded gluing comparison just explained. This manuscript does not reuse CEW as a new result or infer a typical core-cost obstruction from a rare fiber. The initial exploration also inspected older parity, articulation and low-branch notes; their different theorems are not silently imported. The personal ledger records those ranges and the absence of any mathematical program execution.

The new bounded content is the canonical fully occupied source-free two-terminal contraction, the genuine summed-exterior conditional law, and its single original-mass information payment R2C8–24. R2C25–28 carry the paid geometry into the smaller response record and identify its remaining signed interface. They do not pay that remaining interface. Root and other agents have supplied no new derivation or repair. All frozen old author, reviewer and acceptance records, canonical/peer/shared files and other units remain unchanged. This author is a contributing SAC successor and the author of R2C, not its independent reviewer. An eventual noncontributor review and actual author acceptance must be recorded separately.
