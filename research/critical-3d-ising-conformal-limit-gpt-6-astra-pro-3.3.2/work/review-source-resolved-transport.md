# Audit of source-resolved contact transport

Research date: 2026-10-06 UTC. Reviewer root, independent unit 3.3.2. This late bounded source check uses commit 03a9bfc31af54729b01497f79235d6822eb4cde6, whose parent is the original batch checkpoint ddff5bbf64b1068af6b1abfe727342a64bf02927. Only five pro-unit paths were added between those checkpoints; all earlier own-unit files remain unchanged. This note adopts a finite lower-certificate refinement, not a proof of the critical non-Gaussian limit.

## 1. Read scope and fixed source channel

The complete pro author work/source-resolved-contact-transport.md, blob ac0804da424816db22c3ac549c8279f7d3c612ee, and its complete self-review, blob 5ec420b1975427de59fd5c88354804463ced1cda, were read directly. The author, review, source metadata, checker and reported output have exact input copies. The checker and its report were not executed or independently replayed in this batch. The reconstruction below supplies the adopted finite arguments; reported fixture counts are not treated as new mathematical evidence.

For each feasible ordered pair \(ab\), let \(Q_{ab}\) be the vertex-set law of the marked positive component in one \(ab\)-sourced current plus one independent vacuum current. Both live on the same original finite free graph. Repeated endpoints retain the mark. For the common nonnegative source \(w\),

\[
\lambda_{ab}=\frac{w_aw_bG_{ab}}{V},\qquad
\sum_{ab}\lambda_{ab}=1,\qquad
p_{ab|cd}=\frac{D_4(a,b,c,d)}{2G_{ab}G_{cd}}.
\tag{SR1}
\]

The finite Ursell switch identifies \(p\) with the physical meeting probability of two sourced currents. A channel with zero correlation product has zero source mass and is not normalized. Its fourth cumulant also vanishes by independence of positive-coupling components. These conventions cover every repeated-label and disconnected case.

## 2. The dominated marginals really hold before averaging

Let \(B_{ab}(S)\) be the full connected two-current weight on the marked component and \(W_U=Z_U^2\). Complete-component factorization gives

\[
Q_{ab}(S)=\frac{B_{ab}(S)W_{H\setminus S}}{W_HG_{ab}}.
\tag{SR2}
\]

For disjoint \(S,T\), the switched subcoupling is

\[
\nu_{ab|cd}(S,T)
=\frac{B_{ab}(S)B_{cd}(T)W_{H\setminus(S\cup T)}}{W_HG_{ab}G_{cd}}.
\tag{SR3}
\]

Its total mass \(1-p_{ab|cd}\) can be checked directly: in the two physical sourced currents on the no-meeting event, the two disjoint complete marked components of their original total have exactly the internal weights in SR3, both colors vanish on crossing edges, and the remaining currents are sourceless. This reconstructs the requisite finite switching/component identity without an assumption about independent regrouping of four currents.

Summing \(T\) in SR3 leaves

\[
\nu_1(S)=Q_{ab}(S)\frac{G_{H\setminus S}(c,d)}{G_{cd}}\le Q_{ab}(S);
\tag{SR4}
\]

the other marginal is analogous. A deleted repeated mark has correlation zero in this formula, even though its parity boundary would be empty. GKS applies to the actual free induced graph. Each marginal deficit has mass \(p\), so the product completion divided by \(p\), or the subcoupling itself at \(p=0\), gives exact marginals and meeting at most \(p\).

Consequently the rectangular minimum-contact cost

\[
c_{ab|cd}=\min_{\pi\in\Pi(Q_{ab},Q_{cd})}\pi(S\cap T\ne\varnothing)
\tag{SR5}
\]

satisfies \(0\le c\le p\). This is a channelwise theorem. It would not follow from only the averaged domination in the previous certificate.

## 3. Source contraction and the symmetric minorant

The rectangular Hall formula is the same finite real-capacity flow argument as in the earlier audit, with different left and right marginals. It does not permit reduction of the left family to an intersecting family. Sampling both source pairs independently with their original \(\lambda\), and requiring the component marginals conditional on both labels to remain \(Q_{ab},Q_{cd}\), gives

\[
\mathcal C_w=\sum_{ab,cd}\lambda_{ab}\lambda_{cd}c_{ab|cd},\qquad
\mathfrak d(Q_w)\le\mathcal C_w\le\delta.
\tag{SR6}
\]

An unrestricted transport of marked mixtures could change the conditional laws and is a different problem. The source-channel condition is essential even for independent spins.

Every \(Q_{ab}\) component contains \(a\). The ordinary augmented one-visit switch gives \(Q_{cd}(a\in T)=G_{ca}G_{ad}/G_{cd}\). Thus every coupling pays that much contact, and summing with the exact source coefficients yields

\[
\mathcal C_w\ge\frac{\sum_a w_aF_a^3}{V^2},\qquad F_a=(Gw)_a.
\tag{SR7}
\]

All three \(F_a\) factors arise from explicit sums over \(b,c,d\); the channel denominator cancels correctly.

Each pairing contributes a minorant of the same symmetric \(D_4\). Hence

\[
\mathcal T_4(a,b,c,d)
=2\max_{\text{three pairings}}G_{ab}G_{cd}c_{ab|cd}
\le D_4(a,b,c,d).
\tag{SR8}
\]

The resulting source contraction \(\mathcal C_w^{\rm sym}\) lies between \(\mathcal C_w\) and \(\delta\). This maximum is taken in the unnormalized symmetric fourth numerator; it does not choose a new source law while retaining an old probability denominator.

## 4. Sharp finite classes and a strict gap

If the two pairs share a mark, all component couplings meet and \(c=p=1\). For the internal repetition \(aa|bc\), the visit probability of \(a\) under \(Q_{bc}\) already equals \(p\), giving equality again. Thus all channels with fewer than four distinct marks are exact.

On a tree, each sourced parity is its unique deterministic source path. Off that path, the two even-current counts produce independent open edges with probability \(\tanh^2 J_e\). If the two compulsory paths do not meet, any contact crosses their unique connector. Hitting its endpoint on the other compulsory path has probability equal to the product of those edge probabilities, exactly the physical \(p\). This proves forest exactness in every feasible channel. No critical cubic conclusion follows from this special geometry.

For alternating boundary marks in a disk, the two corresponding connected sets must intersect. One pairing therefore has \(c=p=1\), and the symmetric minorant is exact. The boundary hypothesis is necessary: arbitrary interior planar marks and projected three-dimensional paths do not have this certified intersection property.

The homogeneous \(K_4\) gap was checked analytically. Its even-subgraph polynomial is \(z=1+4t^3+3t^4\): one empty graph, four triangles and three four-cycles. The \(ab\)-source coset has polynomial \(h=t+2t^2+2t^3+2t^4+t^5\); these are the edge, the two two-step paths, the two three-step paths, the two complements of two-step \(cd\) paths, and the complement of the \(cd\) edge. The all-four-source polynomial is \(3t^2+4t^3+t^6\), from three matchings, four stars and the full graph.

Only the two minimal endpoint components can form a disjoint pair. This computes the transport cost without a flow solver. The displayed difference reduces algebraically to

\[
p(t)-c(t)=
\frac{2t(1-t)^5}{(3t^2-2t+1)(1+t^2)^2}>0,\qquad 0<t<1.
\tag{SR9}
\]

For example the polynomial numerator check is

\[
2(t^2-t+1)(3t^2-2t+1)
-(t^3+t^2-t+1)(1+t^2)=(1-t)^5.
\]

All three pairings have the same gap by symmetry; the common-source deficit difference has exactly 24 distinct-label terms. The source's rational specialization is consistent with these expressions, but its broader checker run is not a replay by root. \(K_4\) is not a nearest-neighbor cubic subgraph, and no contact-preserving subdivision is adopted.

## 5. Stability without rare-source denominators

For marked laws \(U_\alpha(S)\) with masses \(m_\alpha\), use the unnormalized rectangular Hall cost

\[
L_{\alpha\beta}(U,V)
=\max_{\mathcal A}
\left[n_\beta U_\alpha(\mathcal A)-m_\alpha V_\beta(\mathcal N(\mathcal A))\right].
\tag{SR10}
\]

At fixed \(V_\beta\), each expression is an integral against \(U_\alpha\) of a function bounded by \(n_\beta\) in absolute value. Summing the resulting variation over both labels costs \(2\operatorname{TV}(U,U')\). Changing both arguments costs four; the three pairing maxima cost at most three times that. Thus

\[
|\mathcal C(U)-\mathcal C(U')|\le4\operatorname{TV}(U,U'),\qquad
|\mathcal C^{\rm sym}(U)-\mathcal C^{\rm sym}(U')|
\le12\operatorname{TV}(U,U').
\tag{SR11}
\]

This argument allows channel masses to change or vanish. No conditional TV divided by a rare \(\lambda_\alpha\) is used.

For source-preserving vertex deletion, the complete marked record has one-sided inside domination by the genuinely smaller free graph. To check its required partition inequality, insert a vertex \(v\): \(Z_{U\cup\{v\}}/Z_U=E_U\cosh(\sum_{x\in U}J_{vx}\sigma_x)\). Its even-spin expansion has nonnegative coefficients. GKS under enlarging \(U\) gives vertex log-supermodularity of \(Z\), hence of \(W=Z^2\). Combining it with SR2 and \(V_D\le V_H\) proves the domination. Therefore its full marked-law TV equals the original exit probability.

The needed infinite critical exit estimate can be reconstructed from the separately audited reflected two-current screen in this batch: unnormalized pair hit mass is at most \(2G(a,\theta b)\); the source-weighted six-face sum is at most \(12W^2q(2(R-N))/V\). The positive-source Cauchy–Schwarz estimate \(V\ge cW^2\chi_N/N^3\), followed by MMS and the retained all-ratio sliding bound, gives \(CN/(R-N)\). Inside-record domination makes finite induced outer-graph exit probabilities no larger than the infinite one. This reconstructs the particular localization premise used here without importing an unread additional mixed-buffer theorem.

Thus the \(4\rho\) and \(12\rho\) finite-free-buffer errors are valid with their own source variances and channel laws. A positive source-scale lower limit above that error is still missing. At fixed \(N\), finite spin moments suffice for the outer-volume limit; no convergence of the optimizing coupling or interchange with \(N\to\infty\) is needed.

## 6. Adoption decision

The finite refinement, its source-star domination, the symmetric minorant, the exact special classes, the strict \(K_4\) gap and the marked-law stability are accepted with the hypotheses above. They strengthen the available geometric lower certificate. They do not produce a positive four-separated-source signal in the critical three-dimensional model.

The original fixed pure power, full-sequence field law, non-Gaussian witness and conformal hierarchy remain open. The two new peer texts were fully read; mathematical programs and their reported fixture counts were not rerun. All peer files remain unchanged, and the archived sources are attributed to their exact late checkpoint rather than to the earlier batch input.
