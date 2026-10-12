# Complete independent review of NW v1: three-parameter wheel compensation

**Unit:** Ising 3.3.6. **Reviewer:** /root/two_terminal_review. **Authors:** /root/noncollision_response_review and /root. **Date:** 2026-10-12 UTC.

**Disposition of the frozen v1: REVISION REQUIRED for one local, mandatory prose-scope correction, R1.** The complete finite mathematical argument in NW1–28 passes the hand audit below. There is no missing mathematical hypothesis, failed formula, mathematical proof blocker or reviewer-supplied proof repair. One unnumbered sentence overstates unequal posterior weights at the all-zero endpoint and must be qualified before unqualified acceptance of the whole text. Required corrections: **1**; optional corrections: **0**; unresolved formula/theorem claims: **0**; unresolved literal prose claims: **1**; candidate edits by this reviewer: **0**.

The exact candidate is [three-parameter-wheel-native-compensation.md](sandbox:/workspace/scratch/99a2c69f634e/five-site-native-compensation-development/three-parameter-wheel-native-compensation.md), **23176 bytes / 328 LF / CR0**, SHA256 **7c98fa074428c41d4786524eabda269badaadafbc02a0d10cacfe3f0a77e5880**, Git blob **aa65abf277a4f2627a42be7dc39fcc2805cbbc74**. The author freeze is **11466 bytes / 52 LF / CR0**, SHA256 **9c41c2005b8f6c10562aafab9275921b06fb6d3b8c0e56f429f0fff2cb659243**, Git blob **36070e5f72595b5661a18a54e222fa25dd8f2cee**, recording 19:50:40 UTC. The authors reported their final verification at 19:51:12.491397 UTC. All nineteen author files remain unchanged.

This report assesses the **whole** NW1–28 manuscript, all unnumbered definitions, proofs, examples, endpoints, scope and formation statements, and all ten review requests. It is not a partial inequality check. The review has one independent nonauthor lead and no current helper. My earlier complete NQ review and other previous reviews are disclosed source/history roles; they add no NW votes. This is one continuing review if an author revision subsequently resolves R1, not a new vote for each version. No final acceptance of a not-yet-created revision is asserted here.

The result checked is the specific finite three-parameter wheel and its two opposite marked pairs, together with the stated transfer to the nine-vertex, twelve-edge planar grid. The original full non-Gaussian three-dimensional critical Ising conformal-limit objective remains **OPEN**.

## 1. R1: the precise failed prose assertion and its limited effect

Main LF 116 says:

> In particular, the four rows are not equally weighted.

The parameter domain explicitly includes \(p=q=y=0\). At that endpoint, the definitions give
\[
u=v=2,\qquad Q=1,\qquad F=H=W_A=W_B=4,\qquad T=16.
\]
The displayed actual conditional probabilities are therefore all \(1/4\). This is an exact hand substitution in the frozen formulas, not a program-generated example. Every original spin and overlap allocation still has positive probability.

Thus the literal assertion of unequal weights on the entire parameter domain is false. The valid distinction is between the actual graph-determined weights and an assumed equal-weight convention; the displayed table already makes that distinction correctly. The correction concerns the scope of this one sentence. It does not require changing the table, any normalization, the compensation certificate, the finite-strength domain, the strictness results or the grid transfer.

I reported R1 promptly to both root and the author before completing this report. Both acknowledged this endpoint issue. Root instructed that v1 remain frozen and that any correction be made by the author in a separate complete revision with a reversible formation record. I have not changed the candidate or written its replacement wording. R1 remains open for this exact v1 report. The theorem checks below do not silently reinterpret the false sentence as a universally true one.

**Classification:** one mandatory local scope correction; one obstacle to unqualified acceptance of the whole frozen prose; zero mathematical proof blockers. No source or author-side check is counted as resolving R1 in advance.

## 2. Independence, complete reading and source depth

I did not develop NW, receive its live proof for author-side development, or supply a missing argument before the frozen review assignment. Root's two checkpoints and the author's later three-parameter work are author inputs, first read here as frozen material. Root and /root/noncollision_response_review are coauthors and supply zero independent votes.

I personally read the full main as LF 1–165 and 166–328, then reread its entire numbered body as LF 1–164 and 165–328. I read all ten requests and their surrounding protocol, the complete 78-LF source ledger, 68-LF manifest, 123-LF custody audit, 52-LF freeze and 109-LF author checkpoint. All six formation/status bodies were read completely: root's 133-LF four-atom checkpoint, its 15-LF identity, root's 141-LF equal-spoke checkpoint, its 19-LF identity, the 65-LF NG author reception and its 142-LF identity.

All six immediate sources received **current complete personal semantic reading**, totaling **2115 LF / 194772 bytes / CR0**:

| Source | Complete current reading ranges | Operative use in NW |
|---|---|---|
| NQ, 407 LF | 1–140; 141–280; 281–407 | Original independent replicas, allocation and native sectors, parity support, finite GKS domain addition and entrywise half ceiling |
| NQR, 279 LF | 1–95; 96–190; 191–279 | Complete paired report, exact target identity, source/helper roles and limits |
| TI, 302 LF | 1–151; 152–302 | Actual original retained marginal and tower; entire one-terminal cancellation; retained covariance refinement and sequential marginals |
| TIR, 289 LF | 1–96; 97–192; 193–289 | Complete paired report, both native colors, CP versus PSD and the four-terminal boundary |
| NG, 348 LF | 1–174; 175–348 | General mixed character identity, simultaneous-parity decomposition and coefficient bounds |
| NGR, 490 LF | 1–165; 166–330; 331–490 | Complete paired report, actual original-law proof, strictness distinctions and source/formation roles |

The four complete NQ/NQR/TI/TIR bodies were freshly retrieved read-only from their exact immutable repository pins. Returned UTF-8 and independently computed Git blobs match the frozen source bodies. NG/NGR are exact local frozen sources copied from their declared origins, whose completed source-author reception is retained as status evidence. I do not call those two local sources fresh remote retrievals.

NQR is my own earlier complete independent report. Its old nk_adversarial_check agent had the limited NQ11–22 scope recorded there; that old assistance is not current NW work. I independently reconstructed the current operative interfaces and all new NW mathematics. No current supplemental agent was used. TI was authored by root; TIR was authored as an earlier independent review by the present NW developer. NG was developed by that same developer with root, and NGR was the complete independent review by /root/native_covariance_development, which disclosed its earlier NQ/HC/TG/NV authorship. None of these historical roles supplies another NW vote.

Finite zero-field GKS is the named classical input needed by NW. Its original papers are not freshly read or reproved here. The full finite partition/FKG arguments appearing in NQ and TI were read, but NW's binary degree-two proof does not require a missing broader FKG lemma. NQ's WB/WBR ancestry, NG's BG/HC material and deeper primary papers are not automatically new whole-source readings. Their passages inside the immediate sources were read; their separate source packets are not adopted recursively. No HJK result, infinite-state theorem or critical-limit theorem is a premise of NW.

The metadata records distinguish these semantic readings from byte preservation. The first intake checks 193 complete identity declarations in the three current author JSON objects, across 90 declared paths; all twelve current source/formation copy relations agree. The nineteen-file inventory is exactly 368197 bytes / 3406 LF / CR0. The prior JP guard and current source guards give 353 distinct protected inputs at this intake, all unchanged. The author's sole pre-freeze serialization correction at LF 166 was reversed in memory to its declared former identity and replayed forward exactly. This is custody evidence, not a mathematical proof.

## 3. NW1–3: the actual finite conditional law

For one fixed overlap \(\eta\), the map from \((\sigma,\sigma')\) to \((\sigma,\eta)\), with \(\sigma'=\eta\sigma\), is bijective. Its exponent is
\[
\sum_{ij}J_{ij}(1+\eta_i\eta_j)\sigma_i\sigma_j.
\]
The coupling is exactly \(2J_{ij}\) on each induced monochromatic sector and zero across sectors. No conditional magnetic field is introduced. Both sectors are free, zero field, and independent conditional on the complete overlap.

The original pair counting factor is \(2^{-2|V|}\). For fixed \(\eta\), summing compatible \(\sigma\)'s contributes \(2^{|V|}Z_U(2J)Z_{U^c}(2J)\). Division by \(Z_G(J)^2\) gives the factor \(2^{-|V|}\) in NW2. Normalized partitions on isolated vertices and the empty graph are one. The original strength vector remains \(J\), not \(2J\), in the squared denominator.

The kernel factors as the two free sector moments. An odd number of marks in either sector makes its moment zero by free spin reversal. An odd marked component also gives zero, including disconnected pair endpoints and components created by deleting zero-strength edges. The other moments are nonnegative by GKS and have absolute value at most one. Thus \(0\le K_S\le1\).

The tower gives \(EK_S=g_S\). Global reversal of every overlap sign exchanges the sector factors and preserves their product. If \(\eta_S=-1\), the minus sector has odd marked parity and \(K_S=0\), proving \(\eta_SK_S=K_S\). Every finite Boltzmann weight is positive, so every overlap allocation has positive probability even at zero strengths. Empty sources and symmetric-difference cancellation behave as stated.

**Disposition:** NW1–3 and all corresponding unnumbered normalization, parity and support statements pass.

## 4. NW4–7: compensation and the genuinely entrywise ceiling

For any vertex set \(R\), measurability with respect to the overlap and independence of the original replicas give
\[
E(K_A\eta_R)
=E(\sigma_A\sigma_R\sigma'_R)
=g_{A\triangle R}g_R.
\]
This is the credited NG/NQ character identity. Applying it to the two parity indicators gives
\[
P(E)=\frac{1+m^2+n^2+k^2}{4}=\frac d4,
\quad
E(K_A1_E)=\frac{m+nk}{2},
\quad
E(K_B1_E)=\frac{n+mk}{2}.
\]
The four terms in the first mean expansion are \(m,m,nk,nk\); the second is symmetric. The indicator formula remains exact when constraints coincide or are automatic. Since \(d\ge1\), the only conditional covariance used here is always defined.

The product \(K_AK_B\) vanishes off \(E\). Consequently
\[
C=\frac d4c_{++}+\frac{(m+nk)(n+mk)}d-mn.
\]
Expansion of the final numerator gives
\[
(m+nk)(n+mk)-mn(1+m^2+n^2+k^2)
=(m^2+n^2)(k-mn),
\]
proving NW6. No correlation or covariance is divided out.

For the coefficient,
\[
\lambda-\frac{m^2}{1+m^2}
=\frac{n^2-m^2k^2}{d(1+m^2)}\ge0
\]
because original GKS gives \(n\ge mk\). The exchanged inequality uses \(m\ge nk\). Also \(k\ge mn\), so
\[
1+k^2-m^2-n^2\ge(1-m^2)(1-n^2)\ge0,
\]
which proves \(\lambda\le1/2\).

For the covariance ceiling, take \(Y_S=(\sigma_S+\sigma'_S)/2\). Then \(\operatorname{Cov}(Y_A,Y_B)=D/2\), and conditional on \(\eta\),
\[
Y_S=1_{\{\eta_S=+\}}\sigma_S,\qquad E(Y_S\mid\eta)=K_S.
\]
Thus
\[
\frac D2-C
=E\!\left[
1_E\,\operatorname{Cov}_{\nu_\eta}(\sigma_A,\sigma_B)
\right]\ge0.
\]
The sign comes from native GKS on the actual free ferromagnet with zero cross-sector edges. The fact that this is also an average conditional covariance matrix proves PSD separately; PSD alone would not prove the displayed off-diagonal sign.

If a source is empty, its kernel is one and both covariance terms vanish. If \(A=B\), the conditional term is a variance and \(\lambda=m^2/(1+m^2)\). A zero original source mean forces its nonnegative native kernel to vanish everywhere under full support; it does not generally force the different original covariance \(D\) to vanish. None of the formulas requires that inference. On a general graph the sign of \(c_{++}\) remains unpaid, as the manuscript states.

**Disposition:** NW4–7, every coefficient, repeated/empty/zero case and the credited scope pass.

## 5. NW8–12: physical trace and the entire original-overlap posterior

The wheel has four spokes and four rim edges. Its original strengths are \(p/2,p/2\) on the opposite A spokes, \(q/2,q/2\) on the B spokes and \(y/2\) on all four rim edges. Therefore \(p,q,y\) are the native strengths. The two marked pairs are \(A=\{1,3\}\), \(B=\{2,4\}\), with no direct 13 or 24 edge.

Fix the central physical spin plus, using global physical reversal to account for the other center value. The change to
\[
r=\sigma_1\sigma_3,\quad r'=\sigma_2\sigma_4,
\quad \epsilon=\sigma_1,\quad\epsilon'=\sigma_2
\]
is bijective on the rim spins. Its energy is exactly
\[
p(1+r)\epsilon+q(1+r')\epsilon'
+y(1+r)(1+r')\epsilon\epsilon'.
\]
The normalized trace over the remaining two signs in the \(++\) parity class is
\[
\cosh(2p)\cosh(2q)\cosh(4y)
+\sinh(2p)\sinh(2q)\sinh(4y).
\]
The other three traces are \(\cosh(2p),\cosh(2q),1\). Because \(p,q\ge0\),
\[
\sqrt{u(u-2)}=\sinh(2p),\qquad
\sqrt{v(v-2)}=\sinh(2q),
\]
including zero endpoints. This proves the four weights \(Q,u-1,v-1,1\), \(Z_F=F/4\), and \(H=t+3\) when both spoke pairs vanish.

Weighting those four classes by \(r\) gives numerator \(Q+u-v-1=F-2v\). Weighting by \(r'\) gives \(F-2u\). Hence the full native pair values have the **swapped** deficits \(2v/F\) and \(2u/F\). For the rim, both values are \(1-4/H\).

On the actual event \(E\), each marked pair is monochromatic. The five overlap coordinates then have three independent sign choices as a set, producing eight allocations. Global reversal groups them into four orbits. Pinning the center overlap plus selects one representative of each orbit without changing the invariant kernel vector.

The four induced sector models are exactly the full wheel; the rim with isolated center; the A cone with two isolated B terminals; and the exchanged B cone. A two-spoke native cone has partition \(\cosh^2p=u/2\) and pair moment \(\tanh^2p=1-2/u\). The opposite pair in its two isolates has zero moment. The complete scaled weight/kernel table is therefore:

| Orbit | Scaled weight | Native kernel vector |
|---|---:|---|
| Both pair colors agree with center | \(F\) | \((1-2v/F,1-2u/F)\) |
| Both opposite to center | \(H\) | \((1-4/H,1-4/H)\) |
| Only A agrees | \(2u\) | \((1-2/u,0)\) |
| Only B agrees | \(2v\) | \((0,1-2/v)\) |

All scaled weights are four times the corresponding normalized sector products. One unscaled orbit has mass \(2\cdot2^{-5}w/Z_G(J)^2=w/(16Z_G(J)^2)\). Therefore a scaled weight \(W\) has mass \(W/(64Z_G(J)^2)\), and
\[
P(E)=\frac{T}{64Z_G(J)^2}=\frac d4,
\qquad T=16Z_G(J)^2d.
\]
This checks every factor in NW12. The original partition here has half the native strengths. These are actual posterior probabilities \(F/T,H/T,2u/T,2v/T\), all strictly positive. Their possible equality is precisely the R1 issue; no formula in the table presumes inequality, equal weighting or independent color flags. The two mixed kernel vectors can point in opposite coordinate directions.

**Disposition:** NW8–12 and the full table pass. The unqualified prose at LF 116 is the sole mandatory exception R1.

## 6. NW13–17: exact deficits and the three-parameter certificate

Complementing both coordinates preserves covariance. Under the four displayed weights, the unnormalized first-deficit contributions for A are
\[
2v,\quad4,\quad4,\quad2v.
\]
The B contributions are the exchanged list. The unnormalized product contributions are
\[
\frac{4uv}{F},\quad\frac{16}{H},\quad4,\quad4.
\]
Their sums give the two first moments and the product moment in NW13. Subtracting the full mean product, with no discarded mixed term, gives
\[
c_{++}=\frac4{T^2}\Psi(F,H),
\quad
\Psi=(F+H+2u+2v)
\left(2+\frac{uv}{F}+\frac4H\right)-4(u+2)(v+2).
\]

Put \(P=uv\) and \(S=u+v\) temporarily. Subtracting \(F_0=uvH/4\) directly from \(F\) yields
\[
\Delta=(t-1)\left(\frac{3uv}{4}-u-v+1\right)
+s_y\sqrt{u(u-2)v(v-2)}.
\]
The bracket equals
\[
\frac34(u-2)(v-2)+\frac12(u-2)+\frac12(v-2),
\]
so \(\Delta\ge0\). This uses \(u,v\ge2\), \(t\ge1\), \(s_y\ge0\); no division by a vanishing spoke parameter occurs. In particular \(H\ge4\) and \(F\ge F_0>0\).

At \(F_0\), substitution of \(uv/F_0=4/H\) gives
\[
\Psi(F_0,H)=(H-4)\left(\frac{uv}{2}+2-\frac{4(u+v)}H\right).
\]
The bracket is \((u-2)(v-2)/2+(u+v)(1-4/H)\). This proves both nonnegative terms in NW15 exactly.

To check the finite difference without assuming covariance monotonicity, write the F-dependent part of \(\Psi\) as
\[
F(2+4/H)+uv(H+2S)/F
\]
plus constants independent of F. Subtraction therefore gives
\[
\Psi(F,H)-\Psi(F_0,H)
=\Delta\left(2+\frac4H-\frac{uv(H+2S)}{FF_0}\right).
\]
Since \(F\ge F_0>0\), the negative reciprocal term is at least its value obtained with \(F=F_0\). This gives the next line of NW16,
\[
\Delta\left(2+\frac4H-\frac{16}{uvH}
-\frac{32(u+v)}{uvH^2}\right).
\]
Now \(uv\ge4\) implies \(16/(uvH)\le4/H\), and
\((u+v)/(uv)=1/u+1/v\le1\). The bracket is at least \(2-32/H^2\), which is nonnegative for \(H\ge4\). Multiplication preserves the direction because \(\Delta\ge0\). Every denominator is strictly positive at all included endpoints.

Adding the comparison value and this finite-difference lower bound proves exactly
\[
B_*=\frac{(H-4)(u-2)(v-2)}2
+\frac{(u+v)(H-4)^2}{H}
+\Delta\left(2-\frac{32}{H^2}\right)\ge0,
\qquad c_{++}\ge\frac{4B_*}{T^2}.
\]
This is a graph-derived restriction on the actual weights. Positivity of a two-flag lattice determinant alone would not justify the covariance sign of the nonmonotone mixed vectors. The manuscript instead pays the whole mean-product subtraction through the displayed stronger relation and exact finite difference.

**Disposition:** NW13–17 pass throughout the finite nonnegative three-parameter domain.

## 7. NW18–21: strictness, original half-strength moments and calibrations

If \(y>0\), then \(H>4\). Since \(u+v\ge4\), the second term of \(B_*\) is strictly positive regardless of whether one or both spoke pairs vanish. Thus \(c_{++}>0\). If \(y=0\), then \(H=4\), \(F=uv=F_0\), \(\Delta=0\), and the exact \(\Psi\) is zero. This proves the strict iff in NW18; it does not obtain equality merely from a zero lower bound.

At \(y=0\), the posterior table also factorizes explicitly: \(T=(u+2)(v+2)\), the weights are \(uv,4,2u,2v\), and each kernel depends on its own cone-choice coordinate. This is a genuine endpoint factorization of the actual law, not an assumed product approximation on the rest of the parameter domain. It agrees with the credited cut-vertex/tree baseline.

If \(p=q=0\), then \(u=v=2\) and \(F=H\). The full and rim rows have the same kernel value; the mixed rows are zero. Direct binary covariance gives
\[
c_{++}=\frac{4(H-4)^2}{H(H+4)^2},
\]
which equals \(4B_*/T^2\) in this specialization. This checks the isolated-center cycle endpoint analytically, without adding a new premise.

The equal-spoke root checkpoint uses \(F_{\rm old}=2F\), \(H_{\rm old}=2H\), \(T_{\rm old}=2T\), and its cone weight is twice the present weight. At \(p=q\), its \(\Phi\) is the present \(\Psi\), so \(16\Phi/T_{\rm old}^2=4\Psi/T^2\). Its comparison value and difference have the corresponding factors of two, and its three-term certificate becomes exactly \(B_*\). Thus the old equal-spoke proof is correctly credited and the new independent p/q range is real.

The full-law identity then gives
\[
\lambda D+\frac{dB_*}{T^2}\le C_{\rm wheel}\le\frac D2.
\]
The correction is \(dB_*/T^2\), because \(d/4\) multiplies the conditional lower bound \(4B_*/T^2\). The ceiling remains the general entrywise source result.

For the original moments, repeat the physical trace at \(p/2,q/2,y/2\). The four parity weights are \(R,a,b,1\), with \(a=\cosh p\), \(b=\cosh q\) and the exact R in NW20. Their sum is \(L>0\), and \(Z_G(J)=L/4\). Weighting by the first parity, second parity and their product gives every displayed numerator for \(m,n,k\).

The covariance of two binary signs with weights \(w_{++},w_{+-},w_{-+},w_{--}\) is four times the determinant divided by the squared total weight. Here that determinant is \(R-ab\), so
\[
D=\frac{4(R-ab)}{L^2}
=\frac{4[(\cosh(2y)-1)ab+\sinh(2y)\sinh p\sinh q]}{L^2}.
\]
For \(y>0\), the first term is strictly positive because \(ab\ge1\). Also
\[
R+a-b-1=(a-1)(b+1)+(R-ab)>0,
\]
and the exchanged factorization gives \(n>0\). Thus all original quantities belong to the same half-strength law, including the zero-spoke endpoints.

For \(y=0\), the determinant is exactly zero, although either or both pair means may be positive. The nonnegative lower bound and zero upper bound force the full covariance to be zero. For \(y>0\), the strict certificate gives positive full covariance. This proves both directions of NW21. No infinite-strength endpoint, covariance division, uniform-in-scale lower bound or arbitrary strength-monotonicity theorem is introduced.

**Disposition:** NW18–21 and all stated endpoint, old-credit and strict-gap claims pass.

## 8. NW22–24: exact original elimination and a finite nonnegative Gram factor

For one unmarked vertex with two distinct retained neighbors, finite summation gives
\[
\frac12\sum_{\sigma_w}
e^{\alpha\sigma_i\sigma_w+\beta\sigma_w\sigma_j}
=\cosh\alpha\cosh\beta
[1+\tanh\alpha\tanh\beta\,\sigma_i\sigma_j].
\]
The product of the two tangents lies in \([0,1)\) for finite nonnegative strengths. Thus \(\kappa=\operatorname{arctanh}(\tanh\alpha\tanh\beta)\) is finite and nonnegative, and the last factor is \(e^{\kappa\sigma_i\sigma_j}/\cosh\kappa\). This proves the entire equality NW22, including its constant. A zero leg gives \(\kappa=0\); with zero or one positive neighbor the factor is constant. An existing original ij edge remains and receives the added strength.

This operation integrates the **original** spin law. The resulting law is a finite free zero-field pair ferromagnet. Its native graph subsequently doubles the resulting original strengths. Summing the already doubled decoration would be a different operation and is not substituted.

Restriction of two independent original samples to W preserves independence and gives the product of their exact retained marginal. Since the retained overlap is a sub-sigma-algebra of the full overlap, for every even \(S\subset W\),
\[
E[K_S\mid\xi]=E[\sigma_S\mid\xi]=\bar K_S(\xi).
\]
The tower does not identify full and retained kernels pointwise, nor does it choose a new marginal distribution. Equal means follow at once.

Fix the entire retained overlap \(\xi\). There are two native color cases.

If the two terminal colors differ, either value of \(\eta_w\) puts w into at most one terminal's native sector. Summing its free spin multiplies that sector density by a constant independent of the terminal spin. Therefore the **entire retained sector marginal** is unchanged, even if the retained graph has other edges and marked spins elsewhere. Both color choices give every retained kernel the same value. The same argument covers fewer than two positive attachments.

If the terminal colors agree, one w color leaves it isolated and the other attaches it to both terminals in their native sector. Introduce w as an isolated vertex and turn on its two nonnegative native interactions. For a retained source with even marks in each sector, domain GKS raises the moment in this sector; its opposite-sector factor is unchanged and nonnegative. An odd sector parity makes the kernel zero for both choices. Component-parity zeros cause no exception: the fixed-even-moment GKS comparison still applies when components join.

Hence a whole finite list of retained even kernels has two values \(v_0\le v_1\) in one common coordinatewise order. The actual conditional probability of the attached-color state is \(q_\xi\in(0,1)\), because both overlap completions have positive probability. If the values coincide, the difference is zero; no distinct-atom assumption is needed. The conditional covariance matrix is exactly
\[
q_\xi(1-q_\xi)(v_1-v_0)(v_1-v_0)^{\mathsf T}.
\]
Together with the tower and total covariance this proves NW24. More explicitly, each fiber contributes the outer product of
\[
\sqrt{\rho(\xi)q_\xi(1-q_\xi)}\,(v_1-v_0)\in[0,\infty)^n.
\]
There are finitely many fibers. This is complete positivity itself, not an inference from PSD plus nonnegative entries, and not a decomposition obtained numerically. Constants, repeated coordinates and diagonal entries are included.

No monotonicity of \(q_\xi\), no independent posterior coordinates and no full unconditioned native association are required. The common nonnegative vector difference is the reason for the entrywise direction.

**Disposition:** NW22–24 and every attachment, sector, parity, normalization and matrix statement pass.

## 9. NW25: the four comparisons are genuinely nested original marginals

For several degree-two interiors, the stated absence of edges between them makes every neighbor of an interior a permanently retained vertex. Eliminating one adds only an original pair strength within W. It cannot create an interaction entering another interior or change that interior's attachment count.

Let \(U_j\) be the vertex set after the first j eliminations and \(\mathcal F_j=\sigma(\eta|_{U_j})\), on the initial original pair probability space. Finite spin summation shows that the current original model is its exact marginal on \(U_j\). The two copies remain independent, so its current native retained kernel is
\[
K_S^{(j)}=E[\sigma_S\mid\mathcal F_j],
\qquad S\subset W.
\]
These sigma-algebras decrease with j and
\[
E[K_S^{(j-1)}\mid\mathcal F_j]=K_S^{(j)}.
\]
At each step the current graph satisfies the just-proved single-vertex result, with all other current vertices retained for that step. Its covariance difference is completely positive. The finite differences telescope to NW25, and a finite sum of their nonnegative Gram representations remains completely positive.

This argument proves the whole retained covariance comparison. It does not pretend that separately selected reduced laws are one nested process, or that old kernels are each new law's conditional means without marginalization. All marks remain in W. No center with four positive attachments is eliminated by this two-terminal argument. The four-terminal star in the complete TI source still has its negative refinement increment and zero full covariance; NW does not contradict it.

**Disposition:** NW25, actual-law composition and all associated boundaries pass.

## 10. NW26–28: the complete nine-site planar grid

The retained center and four midpoints have exactly the listed coordinates. Each corner differs in one coordinate by one from its two adjacent midpoints, and from no other retained vertex at nearest-neighbor distance. Two distinct corners are not nearest neighbors, and a corner is at distance two from the center. Thus the full induced finite grid has four center-to-midpoint edges and eight corner legs, twelve edges in total. It has nine vertices; the eight-vertex cube is a different graph.

Each corner is an independent degree-two interior in the graph-theoretic sense of having no edges to another interior. This does not assert stochastic independence of their overlap colors. With original corner legs r, the exact added original rim strength is
\[
\kappa=\operatorname{arctanh}(\tanh^2r).
\]
The four original spoke strengths remain \(p/2,p/2,q/2,q/2\). Eliminating all corners therefore gives precisely the original wheel whose **native** rim strength is \(y=2\kappa\). The four positive finite summation constants multiply and cancel in the retained probability law. The native rim is not \(\operatorname{arctanh}(\tanh^2(2r))\).

All retained original moments \(m,n,k\), and hence \(D,d,\lambda\), agree with those of this exact original wheel. The wheel native kernels are the conditional means of the full grid native kernels given the five retained overlap coordinates. The four intermediate marginals and the covariance comparison are those just proved, not a surrogate coupling.

Consequently
\[
\lambda D+\frac{dB_*}{T^2}
\le C_{\rm wheel}\le C_{\rm grid}\le\frac D2.
\]
The first comparison is the wheel certificate. The middle one is the sum of nonnegative retained refinement entries. The last applies the general original-replica GKS ceiling to the **full grid**. Every quantity on the left is evaluated at the actual retained parameters.

If \(r>0\), then \(\kappa>0\), \(y>0\), and the certificate correction is strictly positive, even with one or both spoke pairs zero. If \(r=0\), then \(y=0\), the original determinant is zero and the lower and upper bounds squeeze \(C_{\rm grid}\) to zero. This proves both directions of NW28 for every finite \(p,q\ge0\).

For twelve equal original edge strengths \(J>0\), the choice \(p=q=2J\), \(r=J\) gives the stated \(y>0\), with no smallness condition. When \(p,q>0\), after deleting A the two B terminals remain joined through \(2,0,4\); after deleting B, A remains joined through \(1,0,3\). These are positive-strength paths in the original finite grid and retained wheel. Thus the uniform-J example is a strict case beyond the pair-separator hypothesis. The proof does not require that hypothesis even in the zero-spoke cases.

**Disposition:** NW26–28, every coordinate and edge, all original/native factors, strictness and the finite non-separator example pass.

## 11. Formation, deduplication and the exact limits of the claim

Root's first full checkpoint derives the actual four-orbit posterior for a general five-site graph and retains the negative cone-cone term and potentially signed rim-cone terms in its covariance expansion. Its conditional allocation determinant does not, by itself, order both kernel coordinates. Its concrete monotonicity counterexample and cut-vertex cancellation have the stated limited meanings. I read the entire checkpoint and its identity as formation, not an independent vote.

Root's second checkpoint treats equal spokes. Its factor-eight scaling is consistent with the present factor-four scaling, as checked above. The current author checkpoint records the independent opposite-spoke generalization, the original determinant and the proposed finite grid interface; the full main supplies that interface. Root's later bracket and law-interface checks remain author contributions. Neither checkpoint is relabeled a new independent result of this review.

NW1–7 retain NQ/NG credit. NW22–25 explicitly specialize TI and do not claim to originate its general refinement theorem. The new content is the three-parameter graph restriction and compensation certificate, its exact full-law strictness and the specified finite grid application. The old equal-spoke, forest and isolated-center cases are appropriately acknowledged.

NG's exact completed author reception is a later status record relative to its frozen pending text. It proves that its author actually received the source review; it supplies no NW mathematical premise beyond the fully read source proof and no extra NW vote. Source metadata, role declarations and hashes do not replace hand derivations.

The new sign is for these two opposite pair observables on the stated three-parameter family. It is not every pair-even entry of an arbitrary five-site ferromagnet, full-vector association, complete coefficient positivity for arbitrary source tests or monotonicity under every strength change. The CP assertion concerns the specified degree-two retained covariance increment. No arbitrary four-terminal marginal is assumed to be a pair ferromagnet, and the wheel center is retained throughout.

The finite grid has no uncontrolled exterior. No infinite conditional state, infinite-strength evaluation, volume limit, critical-box lower bound, scale-uniform covariance/response floor, fixed exponent, pure-power normalization, full-mesh field, OS/SCT theorem or non-Gaussian CFT construction follows. Finite strict positivity can shrink along graph/strength families and is not a macroscopic lower floor. The original objective remains OPEN.

## 12. Complete coverage and v1 disposition

| Request / claim scope | Result |
|---|---|
| 1; NW1–7 and all empty/repeated/parity cases | Pass, Sections 3–4 |
| 2; NW8–11 and physical trace | Pass, Section 5 |
| 3; eight allocations, four actual orbit weights and NW12 | All formulas pass; mandatory prose R1 at LF 116, Sections 1 and 5 |
| 4; both deficit means, product and subtraction NW13 | Pass, Section 6 |
| 5; graph relation NW14 and all signs | Pass, Section 6 |
| 6; NW15–18, finite difference, certificate, strict endpoints and old scaling | Pass, Sections 6–7 |
| 7; NW19–21 and original half-strength determinant | Pass, Section 7 |
| 8; NW22–25, original marginal, both fibers, CP and nested laws | Pass, Sections 8–9 |
| 9; NW26–28 and every grid edge, strength and strictness statement | Pass, Section 10 |
| 10; every source/formation/role/scope boundary | Pass with the explicit source-depth limits, Sections 2 and 11 |

**Final v1 counts:** required local scope corrections **1 (R1)**; optional corrections **0**; mathematical proof blockers **0**; unresolved stated formula/theorem claims **0**; unresolved literal prose claims **1**; author/reviewer proof repairs supplied during this assessment **0**; changes to frozen candidate/source objects **0**. This is one completed whole nonauthor assessment, with unqualified adoption of v1 pending its mandatory scope correction.

A later author revision must retain v1 and its R1 history and receive actual complete review/readback and identity verification in this same continuing review. It does not inherit an unqualified PASS from this report, and it cannot be recorded as a zero-revision history. Actual author reception is separate from the independent review.

All mathematics above was derived by hand. No mathematical, numerical, symbolic, configuration-enumeration, parameter-scan, simulation, CAS, Actions or received-helper execution was used. Python was used only through uv run --no-project for text, files, JSON and byte/hash metadata. No AGENTS2 contents were read. Only the new review directory was written; every author, source, prior review, repository, other-unit and external object remains read-only.
