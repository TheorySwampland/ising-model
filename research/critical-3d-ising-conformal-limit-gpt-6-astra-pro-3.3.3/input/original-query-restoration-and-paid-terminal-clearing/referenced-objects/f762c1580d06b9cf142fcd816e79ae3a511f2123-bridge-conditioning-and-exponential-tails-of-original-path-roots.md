# Bridge conditioning and exponential tails of original path roots

**BPT-v1; sole new-proof author: `/root/main_frontier_audit`; 2026-10-12 UTC.** This is a complete author candidate awaiting independent review. It has no independent-review vote. The original nearest-neighbor critical three-dimensional Ising problem remains **OPEN**.

The original conditional parity formula in [RPC][RPC] charges for connecting all forced-positive parity components. This paper separates its bridge factors, identifies the resulting reference as a conditional event in the original experiment, and gives a conditional criterion involving only the remaining internal connectivity defect. On a tree the remaining defect is zero, but the original probability of that tree has not disappeared. For induced lattice paths, this distinction can be quantified: their actual original root probabilities have a uniform exponential tail. Consequently sufficiently long induced paths cannot carry a fixed amount of the original retained mass, and their contribution to the original whole-pool coefficient vanishes above an explicit logarithmic length threshold.

The bridge identities are finite-graph statements with a specified critical passage. The path probability estimate uses the nearest-neighbor geometry of the full lattice. It is an estimate of actual original probability, rather than an upper bound on a proposed lower certificate. It does not establish decay of the entire pool response or exclude branching trees and roots with cycles. No pending CMU or RCE claim, unhanded FEP manuscript, altered source experiment, or new observer information is used.

## 1. Original experiment, selector, pool and units

First let \(G\) be a finite connected loopless simple graph with free boundary, zero field and common finite coupling \(J>0\). Let \(w\ge0\) be nonzero, \(W_D=\sum_{z\in D}w_z\), \(W=\sum_z w_z\), \(M_w=\sum_z w_z\sigma_z\), \(V=\mu_G(M_w^2)>0\), and \(G_{ab}=\mu_G(\sigma_a\sigma_b)\). The probability throughout is the original two-prior experiment
\[
 \pi_w(a,b)=\frac{w_aw_bG_{ab}}V,\qquad
 P=\pi_w(a,b)\pi_w(x,y)P_G^{a\triangle b,\varnothing}.
 \tag{BPT1}
\]
Both pairs are ordered; coincident physical marks remain in the sums. Only the source boundary uses symmetric difference. The target pair does not source either current. \(K\) is the complete raw component of the positive union of the two original integer currents containing \(a\), hence also \(b\), including the marked singleton convention. The critical application uses the complete-component contract of [BCR §9][BCR] and its [matching full review][BCR-R]. It does not infer infinite-volume connectivity from local parity alone.

The nominal two-current exploration is run to its genuine ordinary completion on the original graph. Keep the complete integer record \(\beta\), its coarse parity record \(\bar\beta\), and \(\mathscr H_{\rm par}=\sigma(\bar\beta,x,y)\). The original pool is \(E=A_{\bar\beta}\cup V(F)\), including queried-zero endpoints and isolates. Only the two selectors in BCR3/RPC2 and their already permitted parity-measurable restrictions are used:
\[
 \begin{split}
 d_k&=1_{\{k<\nu\}}(L_k-L_{k+1}),\qquad
 \omega_k=\begin{cases}(m_k^{\rm aux}-M_{0,k})_+/m_k^{\rm aux},&m_k^{\rm aux}>0,\\0,&m_k^{\rm aux}=0,\end{cases}\\
 j^\chi&=\sum_k d_k\gamma_k\chi_k,\qquad
 j^{\min}=\sum_k d_k\gamma_k\chi_k\omega_k,
 \qquad 0\le j^{\min}\le j^\chi\le1_{A_s}\xi\le B.
 \end{split}
 \tag{BPT2}
\]
Here \(B\) is the fixed bound of the specified IRM corridor when that corridor is used. The actual answered decrements, cap, guard, late restriction, retained masks, proper exclusion, integrated hit rate and ordinary future retain their original definitions. A live prefix's second residual source is not reset to vacuum. The magnitude cancellation and parity measurability of these particular selectors are the credited BCR3 contract, not a new assertion for general integer-sensitive attachment densities. No sign claim for unused individual summands is needed beyond the established nonnegativity of the specified \(j\).

At finite volume fix a positive unit \(\lambda\). At the actual critical free state on \(\mathbb Z^3\), for every real \(R\ge1\), use exactly
\[
 \begin{split}
 w_R(z)&=e^{-|z|_2^2/(2R^2)},\qquad
 \lambda_R=\sum_z w_R(z)G(0,z),\qquad V_R=\mu_{\beta_c}^{\mathrm f}(M_{w_R}^2),\\
 Z^\Lambda&=\frac{jW_E}{\lambda}1_{\{W_E\le\Lambda\lambda\}},\qquad
 \Theta^\Lambda(D)=E_P[Z^\Lambda\mid K=D],\qquad
 0\le Z^\Lambda\le\frac{BW}{\lambda}.
 \end{split}
 \tag{BPT3}
\]
The last line uses the corresponding \(R\)-indexed quantities at criticality. The deterministic gate \(0<\Lambda\le\infty\) is the original allowed pool gate; finite gates also give \(Z^\Lambda\le B\Lambda\). The unit is never replaced by \(V/W\), and \(m=E_Pj\) is not divided out. With summable \(w\), all displayed fixed-scale upper bounds are finite. Every critical source is already the complete Gaussian source before a scale limit is considered.

## 2. The credited parity formula

Fix a finite nonempty supported set \(D\) with connected induced graph \(G[D]\). Write \(E(D)\) for its internal original edges and \(I(D)\) for all original edges incident to \(D\), including internal edges. For \(a,b\in D\), let \(\mathcal E_D(a,b)\) be the pairs of internal parity configurations with boundaries \((a\triangle b,\varnothing)\). Define
\[
 \begin{split}
 \tau&=\tanh J,\qquad p=\tau^2,\qquad
 \varphi_J(0)=\cosh J,\quad \varphi_J(1)=\sinh J,\\
 A_D(\eta)&=\prod_{e\in E(D)}\varphi_J(\eta_1(e))\varphi_J(\eta_2(e)),\\
 \mathcal A_D&=\sum_{a,b\in D}w_aw_b\sum_{\eta\in\mathcal E_D(a,b)}A_D(\eta),\qquad
 \nu_D(a,b,\eta,x,y)=\frac{w_aw_bA_D(\eta)\pi_w(x,y)}{\mathcal A_D}.
 \end{split}
 \tag{BPT4}
\]
Zero source terms simply have zero weight. Supported \(D\) has \(\mathcal A_D>0\). The target sum remains over the entire original graph. Let \(O_\eta\) be the edges odd in at least one of the two parities; double-odd edges are included. Under the parity-class factorial reference, these edges are forced positive and the other, double-even edges have independent union-positivity bits with parameter \(p\). This independence is before conditioning on connectivity. Let \(r_D(\eta)\) be the resulting probability of connected support covering all of \(D\).

Let \(X^\Lambda(D;a,b,\eta,x,y)\) be the actual original \(Z^\Lambda\) reconstructed from these parities and cross-boundary double zeros, using the original graph's algorithm, ratios and targets. RPC13, with its count-level critical passage in RPC6–8, gives
\[
 \Theta^\Lambda(D)=\frac{E_{\nu_D}[r_DX^\Lambda]}{E_{\nu_D}r_D},\qquad
 P_K(D)=\frac{p_0(D)\mathcal A_D}{V}E_{\nu_D}r_D,\qquad
 p_0(D)=P^{0,0}\{n_i(e)=0\text{ for }i=1,2, e\in I(D)\}.
 \tag{BPT5, credited RPC}
\]
At finite volume \(p_0(D)=Z_0(G\setminus D)^2/Z_0(G)^2\). At criticality it is the displayed finite-cylinder probability in the original vacuum law; no infinite partition quotient is used. In particular \(p_0(D)>0\) for fixed finite \(D\). The exact source/count proof and complete-root construction in RPC/BCR remain the old inputs. A PASS label alone is not their mathematical premise.

## 3. Exact bridge factorization

Let \(\mathsf B_D\) be the bridges of \(G[D]\) and \(b_D=|\mathsf B_D|\). Deleting these bridges leaves connected vertex sets \(D_1,\ldots,D_{b_D+1}\). Contracting them produces a tree. Write \(d_D(a,b)\) for the distance in that tree between the blocks containing \(a\) and \(b\); it counts separating bridges, not the full graph distance.

For any bridge \(e\), sum the parity boundary equation over one side of its cut. All internal contributions cancel in pairs and only \(e\) crosses the cut. Hence
\[
 \eta_2(e)=0,\qquad
 \eta_1(e)=1_{\{e\text{ separates }a\text{ and }b\}},\qquad
 \#\{e\in\mathsf B_D:e\in O_\eta\}=d_D(a,b).
 \tag{BPT6}
\]
This remains valid for \(a=b\), when every bridge is double-even. The \(b_D-d_D(a,b)\) other bridges must be made positive by their double-even bits. Full connectivity additionally requires connected support inside each \(D_i\). There can be no external route between two vertices of a block through the other blocks: that would give a cycle in the contracted bridge tree. These necessary conditions are also sufficient. Since they involve disjoint sets of reference edges,
\[
 r_D(\eta)=p^{b_D-d_D(a,b)}r_\circ(\eta),\qquad
 r_\circ(\eta)=\prod_{i=1}^{b_D+1}r_{D_i}(\eta|_{D_i}).
 \tag{BPT7}
\]
For a restricted block, \(r_{D_i}\) means its edge-support connectivity reliability; its restricted boundary need not be the original two-source boundary. All its parity bits have already been fixed, so the same independent double-even reference applies.

Let \(n_D(\eta)\) count the components of \((D,O_\eta)\), including isolates. Let \(n_i(\eta)\) be the number of components of \((D_i,O_\eta\cap E(D_i))\), including isolates, and put \(\delta_D(\eta)=\sum_i(n_i(\eta)-1)\). Connect these components inside each block by one spanning tree of original double-even edges. Requiring only those edges to be positive gives
\[
 0\le\delta_D(\eta)\le |D|-b_D-1,\qquad
 1\ge r_\circ(\eta)\ge p^{\delta_D(\eta)},\qquad
 n_D(\eta)-1=b_D-d_D(a,b)+\delta_D(\eta).
 \tag{BPT8}
\]
The last equality follows because each forced-positive bridge merges two previously different blocks, whereas the other bridges do not merge forced-positive components. It identifies exactly which part of RPC's old exponent has been separated. None of BPT6–8 asserts independence of the support bits after full-root conditioning.

## 4. The bridge reference is an event in the original law

The following event does not require internal connectivity in the bridge-deleted blocks:
\[
 \mathcal C_D^{\rm br}=\{a,b\in D; n_1(e)=n_2(e)=0
       \text{ on every edge crossing }D;
       n_1(e)+n_2(e)>0\text{ for all }e\in\mathsf B_D\}.
 \tag{BPT9}
\]
The cross zeros ensure that the actual root containing the generating marks is contained in \(D\). The event may also retain other, disconnected components inside \(D\). It is a latent event of the original experiment, not a new sampling prescription and not information given to the observer.

Here is the count-level justification, including this absence of a connectivity condition. Put \(u_D(m)=\prod_{e\in E(D)}J^{m_e}/m_e!\). For any internal pair \(m_1,m_2\) with boundaries \((a\triangle b,\varnothing)\), whether connected on \(D\) or not, source cancellation and exterior vacuum summation give
\[
 \begin{split}
 &P\{a,b,x,y; n_i|_{E(D)}=m_i, n_i|_{\partial D}=0, i=1,2\}\\
 &\hspace{20mm}=\frac{p_0(D)}Vw_aw_bu_D(m_1)u_D(m_2)\pi_w(x,y).
 \end{split}
 \tag{BPT10}
\]
At finite volume the cancellation is \(G_{ab}/[Z_{a\triangle b}(G)Z_0(G)]=1/Z_0(G)^2\); the two remaining exterior sources are empty because all original sources lie in \(D\) and its cross counts are zero. This proof never used internal connectivity. It also works when the two generating marks coincide.

For the critical passage, fix \(D,a,b,m_1,m_2\) first. The specified internal counts and cross zeros form a finite cylinder. Multiply its finite-volume fixed-source probability by \(G_L(a,b)\); BPT10 gives \(p_0^L(D)u_D(m_1)u_D(m_2)\). The fixed-source cylinder convergence and two-point convergence already used in RPC yield the same equality in the constructed critical state. Only then multiply by the complete original generating prior and independent complete target prior. Sum the allowed internal integers by Tonelli in that law. The local factorial sums are finite, since unrestricted sums on finitely many edges are finite. This does not pass a finite-volume selector, cap or guard to its limit, and it does not interchange a growing source cutoff with a graph cutoff.

BPT10 and BPT6–7 show that the marginal of \((a,b,\eta,x,y)\) conditioned on \(\mathcal C_D^{\rm br}\) is
\[
 \begin{split}
 Z_D^{\rm br}&=E_{\nu_D}p^{-d_D(a,b)},\qquad
 d\nu_D^{\rm br}=\frac{p^{-d_D(a,b)}}{Z_D^{\rm br}}d\nu_D,\\
 P(\mathcal C_D^{\rm br})&=\frac{p_0(D)\mathcal A_Dp^{b_D}Z_D^{\rm br}}V.
 \end{split}
 \tag{BPT11}
\]
The factor \(p^{b_D-d_D(a,b)}\) is the reference probability of the required bridge positives. \(Z_D^{\rm br}\) is finite and strictly positive for fixed supported \(D\). The target prior remains exactly \(\pi_w(x,y)\), independently of the internal generating data before selection by \(X^\Lambda\). The generating marks have been genuinely tilted; \(\nu_D^{\rm br}\) is not silently identified with \(\nu_D\).

The actual original coarse trajectory on \(\mathcal C_D^{\rm br}\) is determined by these parities and the cross zeros. Inductively its next query touches its current charged core, which stays inside the actual root and hence inside \(D\). An internal answer uses the specified parity; a query crossing \(D\) returns two zeros. Other unqueried components inside \(D\) cannot change this trajectory. The original graph and marks still determine every residual graph correlation in its cap, guard and hit rate. Thus its \(Z^\Lambda\) is the same function \(X^\Lambda\); neither positive-even counts nor exterior latent spins are supplied to the observer. This extends RPC's reconstruction to the event BPT9 without rerunning an induced-graph algorithm.

The event \(K=D\) is BPT9 plus connectivity inside every bridge-deleted block. Consequently
\[
 \begin{split}
 \Theta^\Lambda(D)&=\frac{E_{\nu_D^{\rm br}}[r_\circ X^\Lambda]}{E_{\nu_D^{\rm br}}r_\circ}
       \ge E_{\nu_D^{\rm br}}[p^{\delta_D}X^\Lambda],\\
 P_K(D)&=\frac{p_0(D)\mathcal A_Dp^{b_D}Z_D^{\rm br}}V
                   E_{\nu_D^{\rm br}}r_\circ .
 \end{split}
 \tag{BPT12}
\]
The inequality uses \(X^\Lambda\ge0\), BPT8, and the denominator at most one. The common bridge factor cancels only in the conditional ratio. It is still fully present in the outer original root atom. Events \(\mathcal C_D^{\rm br}\) for different \(D\) can overlap; their masses must not replace the disjoint original \(P_K(D)\) atoms in an outer sum. Nothing here gives a selected-mass lower bound or makes the root size a cap-controlled variable.

## 5. A conditional criterion with the remaining defect

For a bounded nonnegative deterministic geometry function \(h(D)\), define on the original root distribution
\[
 \begin{split}
 U_h&=E_{P_K}[h(K)\Theta^\Lambda(K)],\\
 L_h&=E_{P_K}[h(K)E_{\nu_K^{\rm br}}X^\Lambda],\qquad
 D_h=E_{P_K}[h(K)E_{\nu_K^{\rm br}}(\delta_KX^\Lambda)].
 \end{split}
 \tag{BPT13}
\]
These are joint quantities, with the original \(P_K\) outside and its stipulated bridge-conditioned reference inside. At a fixed scale \(L_h\) and \(U_h\) are finite by BPT3. Finite \(D_h\) is an additional hypothesis. If \(L_h>0\) and \(D_h<\infty\), divide the nonnegative measure \(h(D)X^\Lambda P_K(dD)\nu_D^{\rm br}(d a,d b,d\eta,d x,d y)\) by \(L_h\). Applying Jensen to the convex function \(u\mapsto p^u\) and using BPT12 gives
\[
                 U_h\ge L_h p^{D_h/L_h}.
 \tag{BPT14}
\]
If \(L_h=0\), only the nonnegative bound is asserted; no division occurs. If \(D_h=\infty\), BPT14 supplies no positive certificate. In a stipulated critical scale family, \(\liminf L_{h,R}>0\) and a uniform upper bound on \(D_{h,R}/L_{h,R}\) are sufficient for a positive lower bound on \(U_{h,R}\). Neither of those joint inputs is established here. Original global \(E_Pj>0\) alone does not pay them.

One concrete choice is the credited RPC18/BCO12 function \(g_{R,t}(D)\): the exterior double-vacuum law followed by its original colored physical graph, with the weighted sum over distinct boundary-touching components separated by an exterior finite union-of-components cut of at most \(t\) edges, divided by \(V_R\). Its bound is \(0\le g_{R,t}\le W_R^2/(2V_R)\); it is bounded at each fixed scale. For this exact choice and the same selector and pool gate,
\[
 U_{g_{R,t}}=\mathcal U_R^\Lambda(t),\qquad
 \mathcal J_R^\Lambda\ge p_{\rm D}^2p_1^2\ell_{\beta_c}(t)\mathcal U_R^\Lambda(t),\quad
 p_{\rm D}=\tanh^2\beta_c,\quad p_1=1-e^{-2\beta_c},\quad
 \ell_J(t)=(1+e^{2Jt})^{-1}.
 \tag{BPT15, credited BCO15/RPC21}
\]
This is the old same-pool comparison, not a new Gaussian projection theorem. A fixed finite \(t\) keeps its color fee positive; a growing \(t\) must retain that fee explicitly. The criterion does not prove a positive fixed-cut mass, a positive \(\mathcal J_R\), or a positive observation at zero Gaussian intensity. The exponent in BPT14 is the remaining internal connectivity defect, whereas \(t\) is an exterior color-cut budget. They are different costs on the same joint law.

## 6. Trees: exact generating law and a conditional path estimate

If the induced graph \(G[D]\) is a tree with \(L=|D|-1\) edges, every edge is a bridge. Then \(\eta_2=0\) and \(\eta_1\) is exactly the unique \(a\)-to-\(b\) path; \(\delta_D=0\) and \(r_\circ=1\). BPT4 gives \(A_D(\eta)=(\cosh J)^{2L}\tau^{\operatorname{dist}_D(a,b)}\). Multiplying by \(p^{L-\operatorname{dist}_D(a,b)}\) in BPT7 yields the conditional mark law
\[
 S_D=\sum_{u,v\in D}w_uw_v\tau^{-\operatorname{dist}_D(u,v)},\qquad
 P(a,b,x,y\mid K=D)=\frac{w_aw_b\tau^{-\operatorname{dist}_D(a,b)}}{S_D}\pi_w(x,y).
 \tag{BPT16}
\]
Repeated generating marks remain present. The deterministic parities do not mean deterministic integer counts: odd path edges keep their original odd factorial counts, and the other edges keep double-even counts conditioned not to be simultaneously zero. The actual full root atom is
\[
                  P_K(D)=\frac{p_0(D)}V(\sinh^2J)^L S_D.
 \tag{BPT17}
\]
Thus vanishing conditional defect does not provide free probability of selecting the root. For a singleton this formula has \(L=0\) and \(S_D=w_v^2\); the specified ordinary-completion selectors are zero there by the old RPC22 empty-charge trace. That case is excluded from the positive-length path tail below.

For an induced path \(D=(v_0,\ldots,v_L)\), \(L\ge1\), suppose \(w_{v_0}w_{v_L}>0\) and set \(M_D=\max_{z\in D}w_z\). Its two ordered endpoint pairs contribute at least \(2w_{v_0}w_{v_L}\tau^{-L}\) to \(S_D\). There are at most \(2(k+1)\) ordered pairs at distance \(L-k\), including a valid overcount when the distance is zero. Therefore, for every integer \(s\ge0\),
\[
 \begin{split}
 &P\{L-\operatorname{dist}_D(a,b)>s\mid K=D\}\\
 &\quad\le\frac{M_D^2}{w_{v_0}w_{v_L}}
       \sum_{k=s+1}^{\infty}(k+1)\tau^k
 =\frac{M_D^2}{w_{v_0}w_{v_L}}
       \frac{\tau^{s+1}[s+2-(s+1)\tau]}{(1-\tau)^2}.
 \end{split}
 \tag{BPT18}
\]
This is a conditional original generating-mark estimate. For the prescribed Gaussian source, endpoints within Euclidean distance \(AR\) of the origin give the prefactor at most \(e^{A^2}\). The estimate supplies no probability of the path event, no lower bound on \(j^{\min}\) or \(j^\chi\), and no assertion that its entire path is in the observed pool. The next argument pays attention to that missing root probability.

## 7. An upper bound for the original incident-zero probability

At finite volume start with any vacuum current on \(G\setminus D\), and independently assign an arbitrary even nonnegative count to each edge in \(I(D)\). Every vertex still has even boundary. These currents are a subset of the full vacuum ensemble, so positivity of the factorial weights gives
\[
 Z_0(G)\ge Z_0(G\setminus D)(\cosh J)^{|I(D)|},\qquad
 p_0^G(D)\le(\cosh J)^{-2|I(D)|}.
 \tag{BPT19}
\]
No spin factor two occurs: an isolated vertex contributes one to the current partition function. Cross edges are included in the even-count assignment, and their even counts cannot create a boundary at an exterior vertex. This upper bound is distinct from the old fixed-hole lower bound that guarantees positivity of \(p_0(D)\).

For any fixed finite lattice set \(D\), sufficiently large free boxes contain its full incident edge set. The original vacuum cylinder convergence then passes BPT19 to the actual critical \(p_0(D)\). The argument uses a finite vacuum event, not an infinite partition quotient, a comparison of growing sourced domains, or a quantitative nonpercolation tail.

## 8. An exponential tail for induced path roots in the full lattice

Now use the actual critical nearest-neighbor lattice \(\mathbb Z^3\). Let \(D\) be a finite set whose induced lattice graph is a path of \(L\ge1\) edges. It has \(L+1\) vertices, \(L\) internal edges, and \(4L+6\) crossing edges, because the full lattice degree sum is \(6(L+1)=2L+|\partial D|\). Thus
\[
 |I(D)|=5L+6,\qquad
 S_D\le (L+1)\tau^{-L}\sum_{z\in D}w_z^2.
 \tag{BPT20}
\]
The second bound uses \(\operatorname{dist}_D(a,b)\le L\) and \(w_aw_b\le(w_a^2+w_b^2)/2\). The incident-edge count is a full-lattice identity. It is not asserted for a path touching an arbitrary finite box boundary.

Combining BPT17, BPT19 and BPT20, using \(\sinh^2J=\tau^2/(1-\tau^2)\), gives the actual original atom estimate
\[
 P_K(D)\le(\cosh J)^{-12}\frac{L+1}{V}
           [\tau(1-\tau^2)^4]^L\sum_{z\in D}w_z^2.
 \tag{BPT21}
\]
Here \(J=\beta_c\) in the critical application. The same algebra is valid at any positive \(J\) for a full-lattice cylinder law having BPT10's contract; only the stipulated critical application and its complete-root construction are adopted here.

Let \(A_L\) count oriented induced nearest-neighbor paths of \(L\) edges starting at a specified lattice vertex. After any last directed edge, there are at most \(5^2=25\) two-step nonbacktracking extensions. Four of them create a forbidden chord: choose the next direction perpendicular to that last edge (four choices), and the following direction equal to the negative of the last edge. The new endpoint is adjacent to the vertex three steps earlier. Those four choices are unavailable to an induced path. Other old-vertex intersections and chords only reduce the count. Grouping extensions into disjoint pairs therefore gives
\[
 A_L\le6\,5^{(L-1)\bmod2}21^{\lfloor(L-1)/2\rfloor}
             \le2(\sqrt{21})^L,\qquad L\ge1.
 \tag{BPT22}
\]
For the final inequality, the odd case reduces to \(6\le2\sqrt{21}\), and the even case to \(30\le42\). This is a combinatorial proof, with no enumeration program or numerical connective-constant input.

The number of such unoriented path sets containing a fixed vertex \(z\) is at most \((L+1)A_L\): place \(z\) at one of the \(L+1\) positions in an oriented path shape and translate the shape. Multiple representations only overcount. Sum BPT21 over the distinct sets \(D\), using the disjoint events \(K=D\), and then sum their nonnegative vertex weights by Tonelli. Dropping the factor \((\cosh J)^{-12}\le1\) yields
\[
 \begin{split}
 &P\{G[K]\text{ is an induced path of }L\text{ edges}\}\\
 &\quad\le 2(L+1)^2\rho_J^L\frac{\sum_z w_z^2}{V}
       \le2(L+1)^2\rho_J^L,\qquad
 \rho_J=\sqrt{21}\tau(1-\tau^2)^4.
 \end{split}
 \tag{BPT23}
\]
The final inequality is the original ferromagnetic \(V\ge\sum_z w_z^2\), with diagonal marks included. No generating pair was made uniform, no source cutoff was changed, and the target prior still sums to one in each original atom.

The function \(u(1-u^2)^4\), \(0<u<1\), has derivative \((1-u^2)^3(1-9u^2)\). It is maximized at \(u=1/3\). Hence
\[
 \rho_J\le\rho_*:=\frac{\sqrt{21}}3\left(\frac89\right)^4<1.
 \tag{BPT24}
\]
For a rational check of strictness, \(\rho_*^2=(7/3)(8/9)^8\), while the first three terms of \((1+1/8)^8\) already sum to \(39/16>7/3\). No numerical estimate of \(\beta_c\) is used. The parameter-uniform comparison BPT24 is algebraic; it does not add a new statement about complete-component finiteness at other temperatures.

For integer \(h\ge1\), let \(\mathcal P_{\ge h}\) be the event that the entire induced graph \(G[K]\) is a path of at least \(h\) edges. For \(0<\rho<1\), set \(S_h(\rho)=\sum_{L=h}^{\infty}(L+1)^2\rho^L\). BPT23–24 give
\[
 P(\mathcal P_{\ge h})\le2S_h(\rho_*),\qquad
 E_P[j1_{\mathcal P_{\ge h}}]\le2B S_h(\rho_*),\qquad
 S_h(\rho)=O_\rho((h+1)^2\rho^h).
 \tag{BPT25}
\]
The last bound follows by writing \(L=h+k\) and summing the three geometric moments of \(1,k,k^2\). In particular, for any \(h\to\infty\), this actual path sector cannot carry a positive unnormalized retained mass with fixed \(B\). The statement concerns the entire induced root graph, not one path contained in a larger root, an exploration trace, or a path in an augmented quotient graph.

## 9. The absolute contribution to the original whole-pool coefficient

For each original full current pair \(N\), let \(E_N\) be the original CFK physical kernel used by BCR: independent raw-component signs, equal-sign augmentation coins of probability \(1-e^{-2J}\), and independent first-spin signs on the resulting components, with the second spin determined by the overlap sign. This is not a fresh terminal Ising sample. Define
\[
 \begin{split}
 T_N(E)&=E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2],\\
 \mathcal J_{\ge h}^{\Lambda,\mathrm{path}}
 &=E_P\!\left[1_{\mathcal P_{\ge h}}1_{\{W_E\le\Lambda\lambda\}}
              \frac{jT_N(E)}{\lambda V W_E}\right],\\
 Y_z^i&=\sqrt{\alpha_Rw_R(z)/\lambda_R}\,\sigma_z^i+G_z^i,\quad z\in E,\quad i=1,2.
 \end{split}
 \tag{BPT26}
\]
The coefficient is the indicated analytic part of the original BCR23 whole-pool coefficient. Use zero on a zero-\(W_E\) sector. In the Gaussian application the observer still has precisely the original integer record \(\beta\) and the two unit-noise records shown, with the stipulated original \(\alpha_R\ge0\). It is not given \(K\), the bridge event, the parity reference, exterior spins or colors. Multiplying an integral by \(1_{\mathcal P_{\ge h}}\) for analysis does not declare that gate admissible for an observer or for the separate parity-padding theorem.

The elementary spin bounds give \(|T_N(E)|\le W^2W_E^2\), without requiring its sign. Therefore, on the actual law and with the original \(j,E,\lambda,V\),
\[
 |\mathcal J_{\ge h}^{\Lambda,\mathrm{path}}|
 \le\frac{BW^3}{\lambda V}P(\mathcal P_{\ge h})
 \le\frac{2BW^3}{\lambda V}S_h(\rho_*).
 \tag{BPT27}
\]
This estimate works for every already stipulated deterministic pool gate, including no gate. It does not rely on positivity of a restricted four-spin expression or on a padding argument for the new latent path indicator.

For the exact Gaussian profile and every real \(R\ge1\), a one-dimensional integral comparison in each coordinate gives
\[
 W_R\le(1+\sqrt{2\pi})^3R^3,\qquad
 \lambda_R\ge w_R(0)G(0,0)=1,\qquad
 V_R\ge\sum_z w_R(z)^2\ge\max\{1,e^{-3}R^3\}.
 \tag{BPT28}
\]
Indeed \(\sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}\le1+\sqrt{2\pi}R\), and \(R\ge1\) absorbs the first term. For the variance bound, the origin gives one; each vertex of the cube \([-\lfloor R\rfloor,\lfloor R\rfloor]^3\) contributes at least \(e^{-3}\) to the diagonal sum, and this cube has at least \(R^3\) vertices. These elementary bounds suffice; no Gaussian scaling limit, susceptibility asymptotic, Binder hypothesis, or replacement of \(\lambda_R\) is involved.

Writing logarithms in base \(e\), take any fixed
\[
 A>\frac6{|\log\rho_*|},\qquad
 h_R=\left\lceil A\log(2+R)\right\rceil .
 \quad\text{Then}\quad
 |\mathcal J_{R,\ge h_R}^{\Lambda_R,\mathrm{path}}|
 =O\!\left(BR^6(h_R+1)^2\rho_*^{h_R}\right)\longrightarrow0.
 \tag{BPT29}
\]
The estimate holds along every real \(R\to\infty\) for fixed \(B\) and the stipulated family of original selectors and gates. For a varying bound \(B_R\), BPT27 retains \(B_R\) and the displayed product, rather than a bare limit, must be controlled. Division by a selected mass is legitimate only when that mass is positive, and a uniform normalized conclusion needs \(m_R\ge m_0>0\). No conclusion is drawn for a vanishing-mass normalization without its rate.

## 10. What is new, what is inherited, and what is still missing

The old RPC exact parity ratio and its spanning-tree fee are retained as BPT4–5. The new separation in BPT6–12 removes the bridge factor only after an explicit actual-event conditioning and the correct generating-mark tilt. BPT13–15 identify a sufficient joint selected-mass and residual-defect condition, not a paid positive input. BPT16–18 give the tree specialization and conditional path-mark estimate. BPT19–29 then give a quantitative original-probability obstruction for the long induced-path shortcut and its actual whole-pool coefficient. The elementary parity cut, finite-energy, spanning-tree, Jensen, Tonelli and lattice counting tools are not individually claimed as discoveries.

The direct old mathematical dependencies are [RPC][RPC] with its [complete review][RPC-R], [BCR][BCR] with its [complete review][BCR-R], and [BCO][BCO] with its [complete review][BCO-R]. Their adopted parts are the original count law, complete critical-root construction, specified selector measurability, original physical kernel and units, and the explicitly credited cut comparison. BCR's other sections and its historical pending-source discussions are not new premises here. This actor has actually read all six bodies, including the stated proof and passage restrictions, and does not inherit another actor's deep source checks or review vote.

After the independent formation checkpoint, this actor read the published peer334 [augmentation/direct-excess report][ARE-report], its three augmentation texts, full scoped check and author calibration, and the direct-excess text, full scoped check and author measure clarification. Their paths and trees join distinct raw components after physical augmentation. They do not state the present event that the whole induced lattice graph of the original raw root is a path. No theorem from that new batch is used as a premise here. This is a comparison with those exact read bodies, not a repository-wide or literature-wide novelty claim; their accepted probability-space clarification is preserved in the accompanying intake. EIV and other bodies mentioned there have not thereby been read.

No result here says that all roots, all branching trees, all short path roots, or the entire physical response have vanishing mass or coefficient. A spanning tree contained in a large cyclic root is not an induced-path root. The criterion BPT14 still needs actual joint mass and defect information on its original root distribution, with the original selector, source and scale family. A fixed finite conditional positive value does not supply a positive liminf. Strict-record and SQ corridor families are not combined unless an actual common family is separately proved.

The author opened this new phase after freezing RCE-v1, recorded the bridge and path formation before reading the newly notified peer mathematics, and supplied a pure old-source locator before handing off this full candidate. Root supplied the research question, constraints and public locators, but no new formula, proof or repair. Root's later receipt of earlier source intake is coordination, not this author's proof or a new independent vote. CMU and RCE remain separate frozen author candidates; neither supplies a mathematical premise here. Late review notifications are recorded separately and are not a new source-body reading. This author's previous reviewer and author roles remain distinct from a future BPT nonauthor review.

All mathematics was developed and checked analytically. No mathematical program, simulation, enumeration program, CAS, formal checker, or received-helper execution/import/source was used. The source metadata and text operations are recorded separately, including one rejected metadata process launch before execution. Candidate preparation changed only this new directory. There is no remote or peer modification.

The original fixed pure-power exponent, all-real-mesh unique tempered-field limit, all Schwartz mixed moments, OS axioms and clustering, non-Gaussianity, and full Möbius covariance remain unproved. The native positive whole-pool response needed for the broader program is also unpaid. Original problem: **OPEN**.

[RPC]: https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc/root-parity-connectivity-conditioning-of-selected-boundary-weights.md
[RPC-R]: https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc-review/review-root-parity-connectivity-conditioning.md
[BCR]: https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc/sources/BCR-main.md
[BCR-R]: https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc/sources/BCR-review.md
[BCO]: https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc/sources/BCO-main.md
[BCO-R]: https://github.com/TheorySwampland/ising-model/blob/33001d7c06465afb1673ad18b630f437c10499d0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/inverse-fee-parity-and-root-self-response/rpc/sources/BCO-review.md
[ARE-report]: https://github.com/TheorySwampland/ising-model/blob/919d1bbcc2d22f21f9d99aedfb3bc21201732682/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/continuation-augmented-root-direct-excess-2026-10-12.md
