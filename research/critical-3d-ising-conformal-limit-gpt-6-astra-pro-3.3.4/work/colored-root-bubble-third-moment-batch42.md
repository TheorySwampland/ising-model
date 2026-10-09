# A proper-Q third root moment with an explicit static bubble cost

Ising 3.3.4. Author: /root/audit_native. New analytic candidate; original problem OPEN. Full independent nonauthor review is pending. All earlier manuscripts, reviews and repository objects remain unchanged.

The result is an actual third moment of the complete root mass under the original proper four-mark current law. It is bounded by a cubic susceptibility term plus a static squared-correlation term. The latter is explicit and contains no changed five-mark law, dynamic source denominator or auxiliary-current occupation. Its ratio to the squared susceptibility has not been bounded uniformly at all critical scales. On the existing fixed-envelope H family the direct bound has a logarithmic loss, which is retained.

Native developed the conditional-color identity, original source contraction, pairing classification and bounds. Root first requested continuation beyond HM/DCI, received these formulas after their formation, selected this bounded static route for a manuscript, and requested that its unpaid bubble and H-family logarithm remain explicit. Those requests supplied no new identity or proof repair. Standard current switching, fair component coloring, ordinary Wick domination and the established critical rooted passage retain their earlier attribution. This is not a new construction of either an Ising representation or a general current coupling.

## 1. The same four-mark experiment

Let G be a finite loopless graph with finite nonnegative ferromagnetic edge couplings, free boundary and zero external field. Edges of zero coupling can be removed. A disconnected graph is allowed. Let w be a nonzero nonnegative source on its vertices. Write
\[
 X=\sum_z w_z\sigma_z,\quad V=E_GX^2>0,\quad
 G_{uv}=E_G\sigma_u\sigma_v,\quad F_u=\sum_vw_vG_{uv},
 \quad F_*=\max_uF_u>0,\quad c=E_GX^4/V^2\in[1,3].
 \tag{CRB1}
\]
The bounds on c follow from Cauchy and the ordinary four-spin pairing inequality. Define a distinct, static quantity
\[
 \mathfrak B_G(w)=\sum_{u,v}w_uw_vG_{uv}^{\,2}.
 \tag{CRB2}
\]
It is not any previously named ordinary deletion loss, Binder remainder or history budget. All sums below retain physical positions even when their mod-two sources cancel.

For an even mod-two source A use factorial integer-current weights
\[
 Z_G^A=\sum_{\partial n=A}\prod_e J_e^{n_e}/n_e!,
 \qquad g_G(A)=Z_G^A/Z_G^0.
\]
On a disconnected graph g_G(A)>0 precisely for componentwise feasible A. The actual proper probability draws ordered physical marks and currents by
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}{cV^2},
 \qquad (n_1,n_2)\mid(a,b,x,y)\sim P_G^{abxy,0}.
 \tag{CRB3}
\]
A tuple with zero displayed mass is not assigned a conditional sourced probability. The undivided formulas below still include it with value zero. Let C_z be the complete component at z in the positive-support union of these same two integer currents, including a singleton seed. Put
\[
 m(C)=\sum_{v\in C}w_v,\qquad M_a=m(C_a),\qquad
 M_b=m(C_b),\qquad M_w=M_a+M_b.
 \tag{CRB4}
\]
The last variable counts the same component twice if the roots coincide or are connected. This is the RM/TCM/DCI proper Q and its root convention. The physical pair-pair experiment P^{ab,xy}, the original pair experiment P^{ab,0} and the switched five-mark mixture Pi are not substituted for it. No exploration policy enters this geometric marginal bound.

The finite theorem is
\[
 \boxed{\displaystyle E_QM_a^3\le
       \frac{36F_*^3+9F_*\mathfrak B_G(w)}{c},\qquad
 E_QM_w^3\le\frac{288F_*^3+72F_*\mathfrak B_G(w)}{c}.}
 \tag{CRB5}
\]
The proof does not assume that the second term has cubic-susceptibility scale.

## 2. Coloring this union and the exact source identity

After sampling the original marks and currents, give every complete union component C an independent fair sign \(\epsilon_C\). Define \(\eta_z=\epsilon_{C_z}\) and \(Y_{\rm col}=\sum_z w_z\eta_z\). These signs are an auxiliary conditional randomization of the same union; they neither resample its currents nor turn it into an FK configuration, a fresh Ising spin field, or an NS observation.

For a formal finite even list B of color positions, let B also denote its mod-two set in a spin correlation or source boundary. Conditional on the complete currents,
\[
 E_{\rm col}\prod_{v\in B}\eta_v
   =\mathbf1_{\mathcal F_B}(n_1+n_2),
 \tag{CRB6}
\]
where the event on the right means that every complete union component contains an even number of the formal B occurrences. This is precisely feasibility of a B-boundary subcurrent on the occupied total integer multigraph. Formal repetitions enter the parity on each component; they do not remove the physical rooted variable in CRB4.

For each feasible A, ordinary switching on the same graph gives the undivided identity
\[
 \boxed{\quad
 g_G(A)\,E_G^{A,0}\mathbf1_{\mathcal F_B}
       =g_G(A\triangle B)g_G(B).
 \quad} \tag{CRB7}
\]
Indeed, for fixed total integer multigraph N the two-color factorial-weight sum for sources (A,0), restricted to feasibility of B in N, equals the sum for sources (A triangle B,B). A fixed B-boundary subgraph of N gives the color-switching bijection; the factorial/binomial factors agree. In the latter sector B-feasibility is automatic because the second current itself has boundary B. Summing N and dividing by (Z_G^0)^2 proves CRB7. It is an identity for the full integer support, including even positive counts. For infeasible A the right side is zero too: a connected graph component containing an odd number of A marks cannot have both B and A triangle B even there. Thus the formula is valid undivided for every A, with no 0/0 convention. The empty list B and fully canceled source lists cause no exception.

Consequently, for fixed positive-mass physical marks and A=abxy,
\[
 E_G^{A,0}E_{\rm col}\prod_{v\in B}\eta_v
       =\frac{g_G(A\triangle B)g_G(B)}{g_G(A)}.
 \tag{CRB8}
\]
This general-source moment formula is reconstructed here from switching. The earlier MR/CC pair-source coloring construction supplies attribution and context; its pair-source probability is not used in place of CRB3.

For each fixed current realization, expansion over the independent component signs gives exactly
\[
 E_{\rm col}[\eta_aY_{\rm col}^3]
    =M_a^3+3M_a\sum_{C\ne C_a}m(C)^2\ \ge M_a^3.
 \tag{CRB9}
\]
The first term uses three factors from C_a. Each surviving remaining term uses one factor from C_a and two from one other component, with three choices of their positions. In particular the extra term is nonnegative; no pointwise sign is asserted for eta_a Y_col^3 before averaging its colors.

Use B=(a,u,v,z) in CRB8 and then sum the original marks with CRB3. Cancellation of g_G(A), including all repeated physical labels, yields
\[
 \begin{split}
 cV^2 E_Q E_{\rm col}[\eta_aY_{\rm col}^3]
  =\sum_{a,b,x,y,u,v,z}
     w_aw_bw_xw_yw_uw_vw_z\,
             g_G(b\triangle x\triangle y\triangle u\triangle v\triangle z)
             g_G(a\triangle u\triangle v\triangle z).
 \end{split}
 \tag{CRB10}
\]
This is a seven-physical-position sum of a six-spin moment and a four-spin moment. The first a occurrence cancels between A and B, but its physical weight w_a remains in the second moment factor. Zero-mass initial tuples contribute zero to the undivided formula. The normalization is cV^2 throughout, not a Pi normalizer or a pairing-prior normalizer.

## 3. The ordinary pairing bound with repeats

Only the ordinary inequality
\[
 0\le g_G(x_1\triangle\cdots\triangle x_{2k})
      \le \sum_{\pi\in\mathcal P_{2k}}
                          \prod_{\{i,j\}\in\pi}G_{x_ix_j}
 \tag{CRB11}
\]
is used, at k=3 and k=2. This is the repaired unit's established Wick domination, not the withdrawn high-order defect estimate with an actual Ising spectator.

One can check its precise finite/repeated scope directly. If x_1 repeats at another physical position j, the j summand of the one-mark recursion G_{x_1x_j}g(the remaining positions) already equals the full left moment, since G_{x_1x_j}=1. If x_1 does not repeat, it is a source of the first current. Its component contains another mod-two source and hence another formal position. A union bound and pair switching give the same one-mark recursion. Source-infeasible left sides are zero; GKS keeps every right summand nonnegative. Induction proves CRB11, retaining each formal pairing even when several physical positions agree.

For later contractions define, for \(k\ge0\),
\[
 P_k=\sum_{v_0,\ldots,v_{k+1}}
              \left(\prod_{i=0}^{k+1}w_{v_i}\right)
              \left(\prod_{i=0}^{k}G_{v_iv_{i+1}}\right).
 \tag{CRB12}
\]
Then \(P_0=V\) and successive endpoint summation, using \(F_u\le F_*\), gives
\[
 P_k\le F_*^k V.
 \tag{CRB13}
\]
No bound on an unweighted row sum of G is used, and source vertices of weight zero simply contribute zero. Two parallel formal correlation edges joining observer positions u,v have exactly the summed weight \(\mathfrak B_G(w)\) from CRB2.

## 4. Thirty-six open diagrams and nine bubble diagrams

Apply CRB11 separately to the two factors in CRB10. There are 15 pairings of the formal six positions (b,x,y,u,v,z) and 3 pairings of the formal four positions (a,u,v,z), hence 45 products. The classification below is at the level of formal positions, not distinct physical vertices. Therefore all later independent index sums and repeated-position cases are retained without a diagonal correction.

Fix a pairing of (a,u,v,z). It joins a to one observer i and pairs the remaining observers j,k to one another. In the union of the two pairings, a,b,x,y each have degree one and u,v,z each have degree two. The union has two open paths between the four degree-one positions, together with any closed cycles on observer positions.

There are only three observer positions. A cycle must alternate edges of the two pairings and therefore has even length. Its only possible form is the doubled j-k pair. It occurs precisely if the six-position pairing also uses j-k. Among the four remaining positions (b,x,y,i), the observer i can be paired to any one of b,x,y, after which the remaining two are paired. Thus there are exactly 3 such pairings for each of the 3 fixed four-position pairings, giving 9 bubble diagrams. Each has one open path with one internal observer, one open path with none, and the doubled j-k cycle. Its full sum is
\[
 P_1P_0\mathfrak B_G(w)
        \le V^2F_*\mathfrak B_G(w).
 \tag{CRB14}
\]
The remaining 12 six-position pairings for each fixed four-position pairing give 36 diagrams with no cycle. Their two open paths contain all three observer positions between them. If those counts are k and 3-k, the full sum is P_k P_{3-k}, so CRB13 gives
\[
 P_kP_{3-k}\le V^2F_*^3.
 \tag{CRB15}
\]
This is a paper classification, not a numerical pairing enumeration. Formal paths can visit the same physical lattice site repeatedly; their labelled sums still factor as CRB12. Combining CRB9--15 proves
\[
 cV^2E_QM_a^3\le36V^2F_*^3
                       +9V^2F_*\mathfrak B_G(w).
 \tag{CRB16}
\]
Finally \((s+t)^3\le4(s^3+t^3)\) for \(s,t\ge0\) and symmetry of the original ordered a,b marks give \(E_QM_w^3\le8E_QM_a^3\). This proves both constants in CRB5, also when a=b or \(C_a=C_b\).

## 5. Passage to the actual critical law at each real scale

Take connected free boxes exhausting the exact critical nearest-neighbor zero-field Ising state on \(\mathbb Z^3\). The established KS section 2 and critical-rooted sections 3--4 give the actual integer support laws for every fixed even source, almost-sure finite complete components, and total-variation convergence of finitely many complete rooted support data. The fixed-source tilts and external critical nonpercolation input remain adopted at their reviewed scope. No monotone coupling of current graphs under volume inclusion, whole-infinite-law TV statement, or uniform-in-mark source tilt is assumed.

First fix a finite source and finitely many observer sites. Complete data rooted at these sites and the physical marks are a.s. finite. Convergence of their finite atoms, followed by the countable probability-mass argument, transfers the current connectivity partition. Adding independent fair signs to its finitely many components is a Markov kernel and transfers every color moment used above. On the infinite lattice one may equivalently color all complete components by their least vertex in a fixed enumeration. Only finite color moments and the summable weighted sums are needed. The auxiliary colors remain independent conditional on the sampled complete currents and marks.

Now fix any real \(R\ge1\) and use the full uncut source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x)<\infty,
 \quad \lambda_R=\sum_xw_R(x)G(0,x),\quad
 \mathfrak B_R=\sum_{u,v}w_R(u)w_R(v)G(u,v)^2.
 \tag{CRB17}
\]
Remove finite observer and source cutoffs after the fixed-source free-box passage. At this fixed R the root masses and absolute colored sum are bounded by W_R, all four-mark weights have summable product majorant, and the seven-position expression CRB10 is bounded in absolute value by W_R^7. The limiting source normalizer c_R V_R^2 is positive. Thus dominated summation passes both the actual-Q expectations and their spin expressions. This is fixed-R domination, not a scale-uniform moment or uniform-integrability assumption.

The familiar Gaussian convolution maximum supplies \(F_{R,u}\le F_{R,0}=\lambda_R\). To state the mechanism rather than infer it for arbitrary graphs: translation invariance and positive definiteness express G through a finite positive spectral measure, and the discrete Gaussian has strictly positive Fourier transform by Poisson summation. The modulus of its translated convolution is consequently at most its value at zero; GKS makes that convolution nonnegative. Before the limits, finite-box/truncated-source responses are bounded by the full critical responses. Therefore their \(F_*\) may be replaced by \(\lambda_R\), while the static bubbles converge by nonnegative summation. We obtain, for every fixed real \(R\ge1\),
\[
 \boxed{\displaystyle
 E_{Q_R}M_a^3\le\frac{36\lambda_R^3+9\lambda_R\mathfrak B_R}{c_R},
 \qquad
 E_{Q_R}M_w^3\le\frac{288\lambda_R^3+72\lambda_R\mathfrak B_R}{c_R}.}
 \tag{CRB18}
\]
Here \(c_R=3-2\delta_R\in[1,3]\), with \(\delta_R=(3V_R^2-EX_R^4)/(2V_R^2)\). There is no H-family restriction on CRB18, no fixed outer-box/source-scale ratio, and no limit interchange uniform in growing R. Pi and an independent FK geometry have not entered the passage.

## 6. What the fixed H envelope actually supplies

For one fixed finite A, use exactly the previously defined maximal family
\[
 \mathcal H_A=\{R\ge1:\ G(d)\le
 \begin{cases}
 A\lambda_RR^{-3/2}(1+|d|_\infty)^{-3/2},&|d|_\infty\le R,\\
 A\lambda_RR^{-3},&|d|_\infty>R
 \end{cases}\text{ for all }d\in\mathbb Z^3\}.
 \tag{CRB19}
\]
This is the inherited HS2/SL envelope, not a new claim that every large scale lies in one such family. Completing the square gives the exact convolution weight
\[
 \sum_u w_R(u)w_R(u-d)
 =e^{-|d|^2/(4R^2)}\sum_u e^{-|u-d/2|^2/R^2}
 \le C R^3e^{-|d|^2/(4R^2)} \quad(R\ge1).
 \tag{CRB20}
\]
The last bound is uniform in the half-lattice shift d/2 and in real \(R\ge1\); each one-dimensional shifted Gaussian sum is at most a universal constant times R, for example by separating the two nearest terms and comparing the remaining decreasing tails to their integral.

In the inner cube CRB19 and CRB20 bound the bubble by a constant times \(A^2\lambda_R^2\) times the sum of \((1+|d|_\infty)^{-3}\). Its lattice shells have \(O((1+n)^2)\) sites, giving \(1+\log R\), including d=0. Outside the cube use the second line of CRB19 and the full Gaussian sum in CRB20. That part is at most \(CA^2\lambda_R^2\). Consequently
\[
 \boxed{\quad \mathfrak B_R\le C A^2\lambda_R^2(1+\log R),
              \qquad R\in\mathcal H_A.\quad}
 \tag{CRB21}
\]
This retains the complete Gaussian tails and all real \(R\ge1\). Its consequence is an \(O_A(1+\log R)\) bound for the normalized third moments, not a uniform bound. Replacing the logarithm by a constant is not justified by this endpoint envelope or by the fact that the H family is unbounded.

## 7. An original-law event interface and the unpaid part

Write \(b_R=\mathfrak B_R/\lambda_R^2\) only within this section. For every event E in the original proper marked-current experiment, Holder and CRB18 give
\[
 \frac{E_{Q_R}[M_w\mathbf1_E]}{\lambda_R}
 \le\left(\frac{288+72b_R}{c_R}\right)^{1/3}Q_R(E)^{2/3}.
 \tag{CRB22}
\]
The event may include the original nominal exploration or retained flags because its law has not changed; no such flag is erased from a cost to obtain this inequality. The old actual-Q second moment separately gives the alternative bound \(\sqrt{60/c_R}\sqrt{Q_R(E)}\), and one may take the minimum of the two genuine bounds. Transferring a particular time cost still requires its already established original-law domination by the displayed root variable.

On any specified actual scale family with \(\sup_R b_R<\infty\), CRB18 gives uniform third moments and hence uniform integrability of \((M_w/\lambda_R)^2\). This is a conditional corollary, not a proof of its static premise. On \(\mathcal H_A\), substituting only CRB21 instead yields an additional \((1+\log R)^{1/3}\) in CRB22. Such a loss cannot be suppressed in a two-parameter scale/tail limit without an additional quantitative relation.

HM ruled out a direct two-observer single-source comparison. TCM retained its true two-component correction, and DCI paid two cross-response terms while leaving the positive deletion-capacity increase. The present proof takes a different upper route through colors of the actual proper-Q union. It establishes CRB5/18 regardless of the sign of that capacity increase or of an averaged signed-domain drift. It does not assert a bound for Xi, Y, or L_H-L_G. The bubble is a static original-spin quantity; no claim is made that its required scale control is already known or impossible.

Ordinary current switching/color moments, Wick pairing domination and fixed-source critical construction are inherited mechanisms. The new combination is the rooted color cubic in CRB9--10, its original four-mark contraction and the 36+9 classification, with the resulting proper-Q bubble bound and the explicit endpoint-envelope consequence. No full bibliography absence claim is made. Mathematical programs, enumeration, simulation, symbolic calculations, old checker runs and received-helper execution are zero; the author's own metadata operations use uv run --no-project python only.

No uniform all-real third moment, unconditional second-power uniform integrability, inverse-source occupation payment, positive native capture, non-Gaussian amplitude, scaling-limit uniqueness, fixed scaling power or conformal covariance is proved here. The original problem remains open.
