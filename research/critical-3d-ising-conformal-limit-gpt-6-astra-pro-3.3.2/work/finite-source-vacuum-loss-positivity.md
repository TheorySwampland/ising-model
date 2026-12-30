# Positive averaged vacuum loss for at most three source locations

Research batch 36, Ising 3.3.2, 2026-10-08 UTC. Author: occupied_proof_review. The coordinating investigator requested a quantitative domain comparison and checked the deductions below during preparation; frontier_intake supplied the specific increment candidate discussed in Section 7 and the earlier two-source calibration. The three-source identities and support-reduction argument were derived in this investigation. The [complete separate review](review-finite-source-vacuum-loss-positivity.md) by frontier_intake discloses those earlier contributions and its SM authorship. The [source index](../input/batch36-source-index.json) binds the exact raw text and editorial changes. All previously frozen manuscripts remain unchanged.

For any finite free zero-field ferromagnetic Ising graph and any nonzero nonnegative source supported at at most three vertices, the original double-vacuum weighted squared-loss difference satisfies
\[
 \boxed{\quad \mathfrak B_f(H)\ge
 \sum_{w\in H} f_w^2\Gamma_w^H(f)
 \ge \sum_{w\in H}f_w^6>0.\quad}
 \tag{TS1}
\]
The graph may contain arbitrary cycles. This is an averaged statement, proved without asserting that every rooted squared loss is domain monotone.

A companion identity isolates the graph information appearing in a rooted loss with three marked source locations. It involves their original double-vacuum three-point connectivity probability in addition to the three pair correlations. Its domain increment remains unsigned. The nonnegative critical sources considered in the original scaling problem have growing support, so TS1 does not settle the critical negative-part budget or the original non-Gaussian conformal limit.

## 1. Finite conventions and the exact clearing inputs

Let H be a finite graph with finite nonnegative pair couplings, free boundary and zero magnetic field. For every induced domain A use the inherited couplings and the unchanged surviving coefficients of a fixed nonnegative source f. Write
\[
 \begin{gathered}
 X_f=\sum_x f_x\sigma_x,\qquad
 V_A(f)=\langle X_{f|A}^2\rangle_A,\qquad
 G_A(x,y)=\langle\sigma_x\sigma_y\rangle_A,\\
 \Gamma_z^A(f)=
 E_A^{00}\!\left[(V_A(f)-V_{A\setminus C_z^A}(f))^2\right],
 \qquad
 \Psi_A(f)=\sum_{z\in A}f_z\Gamma_z^A(f).
 \end{gathered}
 \tag{TS2}
\]
The superscript 00 means two independent original sourceless integer currents in A. Their complete positive-support union component of z is C_z^A, with an isolated physical root included. The square in TS2 is inside the expectation. Set G_A(x,y)=0 if either endpoint is absent, and Gamma_z^A=0 if z is absent. An empty-domain variance or weighted loss is zero.

Currents have weight w_A(n)=product_e J_e^{n_e}/n_e!, boundary given by the odd-degree vertices, and normalizer Z_A^B=sum_{partial n=B}w_A(n). A source pair with coinciding endpoints has empty parity boundary but retains its physical marked location. No current multiplicity cutoff or change to these laws is used.

The exact finite singleton identities, retained in [HP] and reproduced in [SM, Section 2], are
\[
 \begin{gathered}
 P_A^{00}(x\leftrightarrow y)=G_A(x,y)^2,\\
 E_A^{00}\!\left[
 G_A(x,y)-G_{A\setminus C_z^A}(x,y)\right]
     =G_A(x,z)G_A(y,z).
 \end{gathered}
 \tag{TS3}
\]
These include x=y, deleted endpoints and isolated roots. The first is the ordinary switching identity. The second is the complete-component pair-clearing identity with a singleton hit set. In particular, contraction against any nonnegative coefficients h gives
\[
 E_A^{00}\!\left[V_A(h)-V_{A\setminus C_z^A}(h)\right]
 =\left(\sum_xh_xG_A(x,z)\right)^2 .
 \tag{TS4}
\]

Conditional on the complete current record on C_z^A, the unrevealed pair in its complement consists of fresh independent sourceless currents with the inherited couplings. All crossing edges have current zero. This follows directly by factoring the two current weights and their partition functions. Consequently the same complement law holds when conditioning only on the vertex set, because the complement distribution does not depend on the internal record. It is an original-current statement, not an assertion of positive association.

Define the weighted difference studied in [SM] and [SB] by
\[
 \mathfrak B_f(H)=
 \sum_{w\in H}f_w
 \left[\Psi_H(f)-
 E_H^{00}\Psi_{H\setminus C_w^H}(f)\right].
 \tag{TS5}
\]
Every remainder uses a fresh actual current law in that induced graph through TS2. The repeated symbol f always means restriction, not a retuned source.

## 2. Monotonicity in source coefficients on a fixed graph

Fix H and a realized current component C. Extend the remainder covariance by zero to all vertices of H. Its entrywise loss kernel is nonnegative:
\[
 K_C(i,j)=G_H(i,j)-G_{H\setminus C}(i,j)\ge0.
 \tag{TS6}
\]
If an endpoint is removed this is ordinary nonnegative correlation. If both survive, cut the edges meeting the removed vertices and apply the finite GKS comparison. The diagonal convention gives K_C(i,i)=1 when i is removed and zero otherwise.

For nonnegative h<=f entrywise, the corresponding scalar losses therefore satisfy
\[
 0\le \sum_{i,j}h_ih_jK_C(i,j)
 \le \sum_{i,j}f_if_jK_C(i,j).
\]
Squaring and averaging on the same current law proves Gamma_z^H(h)<=Gamma_z^H(f) for every root. The current law itself is independent of f. Thus Psi_H also has nonnegative coefficients as a polynomial of degree five in the nonnegative source coefficients, and is coordinatewise increasing.

For h=f-f_w delta_w, separate the w-root term rather than merely invoking that monotonicity:
\[
 \Psi_H(f)-\Psi_H(h)
 =f_w\Gamma_w^H(f)+
 \sum_{z\ne w}f_z
       [\Gamma_z^H(f)-\Gamma_z^H(h)]
 \ge f_w\Gamma_w^H(f).
 \tag{TS7}
\]
This is source-coefficient monotonicity on one fixed graph. It does not prove monotonicity under changing the graph and its current law.

## 3. The complete two-source domain comparison

Take distinct a,b and h=alpha delta_a+beta delta_b with alpha,beta>=0. Put g=G_H(a,b) and A_0=alpha^2+2alpha beta g. Deleting C_a always removes a. If b survives, its remainder variance is beta^2, and if b is deleted its remainder variance is zero. Hence the exact loss is A_0+beta^2 1_{a<->b}, and TS3 gives
\[
 \Gamma_a^H(h)
 =A_0^2+g^2(2A_0\beta^2+\beta^4).
 \tag{TS8}
\]
The b-root formula is the same with alpha and beta exchanged. This reasoning does not require the ambient graph to be a tree; paths and cycles outside the marked pair are already integrated into the original current probability g^2.

Every coefficient in the resulting polynomial in g is nonnegative. If A contains both a and b, then 0<=G_A(a,b)<=G_H(a,b) by GKS, so each of the two source-rooted Gamma terms, and hence Psi_A(h), is at most its value in H. If A contains only a, then Psi_A(h)=alpha^5; the a-root contribution in H is already at least alpha^5. The analogous assertion holds when only b survives. If neither survives, Psi_A=0. A source supported at one point has precisely Psi=alpha^5 whenever that point survives. It follows in every case that
\[
 |\operatorname{supp}h|\le2,\quad A\subset H
 \quad\Longrightarrow\quad
 \Psi_A(h)\le\Psi_H(h).
 \tag{TS9}
\]
Only weighted roots carrying the source are asserted in TS9. No formula or domain comparison for an additional external zero-weight root is inferred from TS8.

## 4. Proof of the three-source averaged positivity

Assume 1<=|supp f|<=3. For each w with f_w>0 let h_w=f-f_w delta_w. This source is supported at at most two locations. On every realization, D=H\setminus C_w omits w, so f restricted to D equals h_w restricted to D. Apply TS9 to this deterministic domain after it has been specified:
\[
 \Psi_{H\setminus C_w}(f)
 =\Psi_{H\setminus C_w}(h_w)
 \le\Psi_H(h_w).
\]
No comparison of two random current configurations is needed. Average, multiply by f_w, sum and apply TS7:
\[
 \begin{aligned}
 \mathfrak B_f(H)
 &\ge \sum_w f_w[\Psi_H(f)-\Psi_H(h_w)]\\
 &\ge \sum_w f_w^2\Gamma_w^H(f).
 \end{aligned}
 \tag{TS10}
\]
Since C_w includes w, the nonnegative loss kernel in TS6 contains the term f_w^2 K_{C_w}(w,w)=f_w^2. Every realized scalar loss at w is at least f_w^2. Thus Gamma_w^H(f)>=f_w^4, proving TS1.

The bound is sharp for a single isolated nonzero source. It also gives the necessary source-support condition that any finite example with B_f<0 must have at least four distinct positive source locations. It supplies no such example.

The proof does not require a sign for individual rooted domain differences with three source locations. It uses a two-source domain theorem only after the positive-weight root has actually been removed. Nor does it require pointwise positivity of the full weighted partition integrand from SM15; expectation and the support reduction are the steps used in this proof.

For completeness, SB gives the exact same-source identity D E_Qhat M_f^2=4 A_f-6 B_f and 0<=A_f<=5F_*^2D, so TS1 is compatible with its second-moment budget. When support has at most three points, the elementary bound M_f<=sum f<=3F_* already bounds the moment by 9F_*^2. The significance of TS1 here is the signed averaged comparison and the restriction on a possible counterexample, not an improved critical moment estimate.

## 5. A genuine three-point current quantity

The preceding proof does not need this section. It locates the missing current information in a rooted three-source formula.

Take distinct physical vertices a,b,c. Put
\[
 u=G_H(a,b),\quad v=G_H(a,c),\quad g=G_H(b,c),
 \qquad p_3=P_H^{00}(a,b,c\text{ lie in one complete component}).
\]
Draw the complete a-root component C and set g_C=G_{H\setminus C}(b,c), with the zero endpoint convention. TS3 gives E g_C=g-uv. There is also the exact second identity
\[
 E g_C^2=g^2-p_3,\qquad
 E[(g-g_C)^2]=2guv-p_3.
 \tag{TS11}
\]
Indeed the event b<->c in the original double-vacuum draw is a disjoint union: either their component also contains a, with probability p_3, or it avoids C. Conditional on the complete C record, the latter connection probability in the remaining domain is g_C^2 by its true fresh-current law and TS3. This proves the first equality. Expansion using E g_C=g-uv proves the second. No independent replacement for the revealed complement, no additional conditioning event in a pair identity and no source change are made.

GKS gives 0<=g-g_C<=g. Its mean is uv. Bounding its square above by g(g-g_C), and below in expectation by Jensen, yields
\[
 guv\le p_3\le 2guv-u^2v^2.
\]
Permuting the root gives the symmetric refinement
\[
 \boxed{\quad
 guv\le p_3\le
 2guv-\max\{u^2v^2,u^2g^2,v^2g^2\}.
 \quad}
 \tag{TS12}
\]
These are finite inequalities for the original current probability. They are not domain-difference inequalities. No assertion of historical novelty for such elementary switching consequences is needed.

## 6. The rooted three-source formula

Let f=x delta_a+y delta_b+z delta_c with x,y,z>=0. The root a is a physical location even if x=0. Set s=yu+zv and A_0=x^2+2xs. Let I_b and I_c indicate that b and c, respectively, lie in C. Deleting C removes a, so the realized scalar loss equals
\[
 A_0+L_Y,\qquad
 L_Y=y^2I_b+z^2I_c+2yz(g-g_C).
\]
By TS4, E L_Y=s^2. Moreover E I_b=u^2, E I_c=v^2 and E(I_bI_c)=p_3. If I_b=1 or I_c=1 then g_C=0, so E[I_b(g-g_C)]=gu^2 and E[I_c(g-g_C)]=gv^2. Expanding L_Y^2 and using TS11 now gives
\[
 \boxed{\begin{aligned}
 \Gamma_a^H(f)={}&A_0^2+2A_0s^2+y^4u^2+z^4v^2\\
 &+4y^3z\,gu^2+4yz^3\,gv^2
   +y^2z^2(8guv-2p_3).
 \end{aligned}}
 \tag{TS13}
\]
All mixed factors count ordered source occurrences through the displayed square expansions. In particular the formula covers both three positive sources with the root in their support and two positive sources observed from a distinct zero-weight root. Setting one of y,z to zero recovers TS8; setting x=0 does not remove the physical root.

As a nonessential calibration against SM, put Y=y sigma_b+z sigma_c and use its mixed q_a and raw original four-source collision mass T_a. Repeated physical marks give
\[
 \begin{aligned}
 q_a(Y)
 &=2[y^3u+3y^2z\,gu+3yz^2\,gv+z^3v],\\
 T_a(Y)
 &=y^4u^2+z^4v^2
   +4(y^3z+yz^3)uv+6y^2z^2p_3 .
 \end{aligned}
 \tag{TS14}
\]
For four b occurrences or four c occurrences, the two current boundaries are empty and the additional a-root hit has mass u^2 or v^2. For three b occurrences and one c occurrence, or the reverse, there are four ordered slot choices; each uses one bc-source current and one vacuum current, with unnormalized singleton-hit mass uv. For two occurrences of each there are six choices: two put equal marks within each current pair, and four put one b and one c in each pair. In the latter four cases switching both bc boundaries into two vacuum boundaries preserves the union and adds precisely b<->c. Requiring a in that component gives p_3 in all six cases. Physical marks are retained when parity cancels. These are raw masses, so no division by a possibly zero G_bc or by a mixed fourth defect is involved. The identity 3 Gamma_a(Y)=2F_a(Y)q_a(Y)-T_a(Y) from SM reproduces the x=0 case of TS13.

Two fixed exact rational calibrations were checked during preparation using the already retained SM spin/current-parity code with a local in-memory extension; no frozen driver was edited. At tangent 1/2, the triangle with f=(1,2,3) gives Gamma at the first vertex equal to 11503/27. The diamond with edges ab,ac,cb,ad,db, source (2,3,4,0) and the same tangent gives the a-root value 579661/196 on the full four-vertex graph and 60796/27 after deleting d. In all three domains the direct complete-current partition calculation and TS13 agree exactly. These finite checks do not prove the general formula, its domain monotonicity, or an averaged sign beyond TS1; the proofs above are analytic.

## 7. What remains to control under a domain change

For A subset H containing a,b,c, let P_x(u,v,g) denote the pair-correlation polynomial on the right of TS13 before the term -2y^2z^2 p_3. Its coefficients in u,v,g are nonnegative. Thus
\[
 \Gamma_a^A(f)-\Gamma_a^H(f)
 =2y^2z^2[p_3(H)-p_3(A)]
  -[P_x(u_H,v_H,g_H)-P_x(u_A,v_A,g_A)].
 \tag{TS15}
\]
The second bracket is nonnegative by GKS. Neither TS11 nor TS12 compares the two actual three-point probabilities across domains. An upper bound on their increment of the appropriate size would suffice here, but none is proved. Pair-correlation monotonicity alone cannot be silently substituted for such a current-law comparison.

In the general finite-source problem, write Delta F_z=F_z^H-F_z^A and Delta q_z=q_z^H-q_z^A. The clock input in SB makes both nonnegative. The proposed sufficient estimate
\[
 \Gamma_z^A-\Gamma_z^H\le C q_z^H\Delta F_z
\]
would, by the exact SM identity, be equivalent to
\[
 T_z^H-T_z^A
 \le 2F_z^A\Delta q_z+(2+3C)q_z^H\Delta F_z.
 \tag{TS16}
\]
This coefficient-sensitive mixed-domain inequality has not been proved. Separate estimates T_z<=2F_zq_z on the two domains do not imply it. If its Gamma form held with a uniform constant, averaging against the true w-root deletion and using TS3 would give B_f^-<=C F_*^2D after the same-source contraction sum_z f_z q_z=D. This conditional implication is a research target, not an additional theorem of this note.

TS1 handles support at most three; it does not give a uniform estimate for compact critical f_R with support increasing with R. No critical infinite-volume passage, probability quantile, original Binder lower bound, native odd-support energy claim, or conformal scaling limit follows from these finite deductions alone.

## 8. Reading and role scope

The finite switching and complete-component identities are retained from HP and reproduced in the fully read SM manuscript. SM and SB were previously independently reconstructed by this investigator as their non-author reviewer. That earlier role does not make the present contributed identities or proof independently reviewed. The complete SB canonical text was freshly reread during the present investigation; SM is a retained complete reading, not a claim of another fresh full review.

The adopted SM text is work/collision-mass-signed-remainder.md, immutable blob c979d46cbec1fa60fd524d72a55d55d31984e2a8, 22,621 bytes / 349 LF, SHA-256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07. The adopted SB text is work/collision-mass-vacuum-square-remainder.md, blob 858e202d49151814556553d45359d31920710184, 19,282 bytes / 258 LF, SHA-256 a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09. Both are actually published at 511bb633b9fea4a6377ec56cbca23174b99c7188. The ordinary finite GKS comparison and the original-current switching statements in TS3 are the exact adopted finite inputs.

The coordinating investigator communicated the frontier-intake investigator's preliminary two-source calibration and proposed quantitative Gamma increment, and independently checked the support-reduction chain and the three-point clearing algebra. The proof here derives the two-source formula explicitly rather than treating an unpublished calculation as a premise. The new support-reduction theorem and three-source representation were developed by occupied_proof_review; a different investigator must provide any complete non-author review.

The signed pathwise partition obstruction and its positive-average calibration remain unchanged and are not proof inputs to TS1. The bridge comparison and boundary-law obstruction are separate contributions, not replaced or independently reviewed here. A short literature check of Klausen's 2022 discussion was used only to avoid assuming stochastic monotonicity or positive association of double currents; no such assertion enters the proofs and no current literature-status claim is made.

At the frozen author-draft stage the execution backend was offline and this complete text was held for transmission, with no remote write, other-unit edit or Forum contribution during its derivation. It was subsequently preserved exactly as raw Git blob 6bbff4ef5ffc0e92adb4eb940265a9377515e767. The [four-source extension](four-source-vacuum-loss-positivity.md) is a separate contribution with its own review. Independent exact calibration files are linked from the [checks guide](../checks/README.md); they supplement the analytic proof. The complete review and [source index](../input/batch36-source-index.json) preserve each contributor's actual role and reading scope. The original critical problem remains open.

[HP]: https://github.com/TheorySwampland/ising-model/blob/96a3713d1d218cd7ff91208f6275fdaed3a4d859/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md
[SM]: https://github.com/TheorySwampland/ising-model/blob/511bb633b9fea4a6377ec56cbca23174b99c7188/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-signed-remainder.md
[SB]: https://github.com/TheorySwampland/ising-model/blob/511bb633b9fea4a6377ec56cbca23174b99c7188/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-vacuum-square-remainder.md
