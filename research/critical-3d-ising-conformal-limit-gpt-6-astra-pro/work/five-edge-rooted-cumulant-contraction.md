# Five-edge rooted contractions and the next original-current moment interface

Ising 3.3.1; sole author of the new five-edge argument: Lacia /root. This is a new author draft, not yet an independently reviewed result. The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN.

The finite fourth-moment proof QFM of Ising 3.3.9 identifies a real boundary of its four-edge contraction argument: five parallel observation-index edges can join two sixth-cumulant vertices without a self-loop. The already published sixth-Ursell matching theorem FM6 of Ising 3.3.3 supplies a suitable additional input. This note combines their precise finite contracts, proves a five-edge contraction bound, and pays the fourth Laplacian of the original root/source covariance product. It does **not** yet pay the fifth occupation moment: the additional signed deletion terms on the other side of the exact current identity remain to be estimated.

The constants below are deliberately the constants of FM6's direct three-replica proof. Its stronger clock-dependent matching constant is not a premise here. No general higher-Ursell coupling monotonicity, arbitrary-order selected-pair inequality, or fifth-moment conclusion is assumed.

## 1. Finite original law and the source contraction

Let \(\Lambda\) be a finite loopless graph with free boundary, zero external field and finite pair couplings \(J_e\ge0\). Keep a nonzero original nonnegative source and the original finite nonnegative rates:
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad
 q_iF_i\le w_i,\qquad
 \|\sqrt QG\sqrt Q\|_{\mathrm{op}}\le1,\quad Q=\operatorname{diag}(q).
 \tag{FEC1}
\]
There is no bound on the total rate. Fix a retained physical root \(k\) with \(F_k>0\), allowing \(q_k=0\). Write
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A_{ij}=E_0s_is_j,\qquad
 f_i=E_0Xs_i=\sqrt{q_i}F_i,\qquad
 v_i=E_0\sigma_ks_i=\sqrt{q_i}G_{ki}.
 \tag{FEC2}
\]
Entrywise nonnegativity and the original adaptation give
\[
 Af\le f,\qquad v^{\mathsf T}f\le F_k,\qquad
 0\le\theta_{4,k}:=\frac{v^{\mathsf T}A^4f}{F_k}\le1.
 \tag{FEC3}
\]
Indeed, \((Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j\le f_i\); apply the nonnegative matrix \(A\) four times, and use \(\sum_iq_iG_{ki}F_i\le F_k\). These are the same source-vector comparisons as QTM/QFM, not new moment estimates. No division by an observation rate or an individual \(F_i\) occurs.

For physical fields \(h_i=\sqrt{q_i}z_i\), put
\[
 \Phi_k(z)=\sum_m
 \operatorname{Cov}_h(\sigma_k,s_m)
 \operatorname{Cov}_h(X,s_m),\qquad
 \Delta=\sum_i\partial_{z_i}^2 .
 \tag{FEC4}
\]
All derivatives in this note are at zero field in this finite model. The theorem is
\[
 \boxed{\quad
 0\le\Delta^4\Phi_k(0)
 \le73368\,v^{\mathsf T}A^4f
 =73368\,F_k\theta_{4,k}\le73368\,F_k .
 \quad}
 \tag{FEC5}
\]
No absolute-value bound for a positive-time derivative or remainder is asserted. The contraction theorem proved below is the new finite step behind FEC5.

## 2. The exact old cumulant inputs

For an even list of \(2r\) odd spin observables, use the signed notation
\[
 U_{2r}=(-1)^{r-1}\kappa_{2r}.
 \tag{FEC6}
\]
This notation does not assert a sign for \(U_8\) or \(U_{10}\) at arbitrary arguments. For \(U_2\) it denotes covariance. All occurrences are separately labelled; coincident physical sites remain repeated arguments of the same cumulant.

The needed fourth bound is the one reconstructed in QTM9 and used in QFM20. For any chosen two occurrences \(a,b\), with \(c,d\) the other two,
\[
 0\le U_4(a,b,c,d)
 \le U_2(a,c)U_2(b,d)+U_2(a,d)U_2(b,c).
 \tag{FEC7}
\]
It follows by averaging the two fixed-pair bounds with coefficient two. Arguments may be weighted spins, the unweighted root, or the original nonnegative source.

The sixth input is FM6 F1/F12, with its classical sixth sign and the direct charged-replica proof:
\[
 0\le U_6(Y_1,\ldots,Y_6)
 \le\frac94\sum_{\substack{M\ {\rm perfect}\\M\cap M_0=\varnothing}}
       \prod_{\{a,b\}\in M}U_2(Y_a,Y_b).
 \tag{FEC8}
\]
Here \(M_0\) is **any one specified perfect matching of the six formal positions**; the sum contains exactly eight matchings avoiding all its pairs. This is not a theorem for an arbitrary family of eight matchings. FM6 proves the finite physical-spin version with all coincidences retained; multiplication by nonnegative rate factors and nonnegative source smearing extend it to the arguments used here. The direct \(9/4\) proof does not use the clock-dependent sharpening in FM6 F25.

Finally QFM19 supplies the exact repeated-spin identity. If two chosen occurrences are the same \(s_j\), and \(L\) is the remaining labelled list of length \(2r-2\), then
\[
 U_{2r}(s_j,s_j,L)
 =\sum_{\substack{I\subseteq L\\|I|\ {\rm odd}}}
 U_{|I|+1}(s_j,I)\,
 U_{2r-|I|-1}(s_j,L\setminus I).
 \tag{FEC9}
\]
For completeness, differentiate the finite identity \(K_{jj}+K_j^2=q_j\), for the log generating function of the weighted spins, in the \(2r-2\) separately labelled odd directions. At zero field only odd allocations to each first-derivative factor survive. Moving their sum to the other side and multiplying by \((-1)^{r-1}\) gives FEC9. The two factors \(\sqrt{q_j}\) go to the two new cumulants; there is no additional rate factor. Zero \(q_j\) makes all affected terms zero. Other physical coincidences change none of the labelled subset counts.

The proof uses FEC9 only at a self-loop of a tensor-index graph. Such a loop guarantees two equal observation-index occurrences. It does not infer an available loop merely because some summation assignments happen to have equal physical indices.

## 3. Five-edge contraction graphs

A graph in this section is a **tensor contraction graph**, not the physical Ising graph or the support of an integer current. It is a finite connected multigraph with two external leaves labelled \(\sigma_k\) and \(X\), both of degree one. Every other vertex has positive even degree, carries at most one of the external leaf edges, and carries the cumulant \(U_d\) of its incident occurrences, where \(d\) is its degree.

There are exactly five internal edges. Each internal edge has one freely summed observation index \(i\); its two endpoints receive the same argument \(s_i\). A self-loop therefore gives the repeated pair needed in FEC9. The contraction \(\mathcal T(\mathcal G)\) sums the product of vertex cumulants over all five indices. All these sums are finite.

If every internal vertex has degree two, connectedness and the two external leaves force one root-to-source path containing every internal edge. Its contraction is exactly
\[
 \mathcal T(\mathcal G)=v^{\mathsf T}A^4f .
 \tag{FEC10}
\]
A detached index cycle would create an additional trace and is excluded by connectedness, not bounded by a volume estimate.

Set
\[
 c_2=1,\qquad c_4=2,\qquad c_6=18,\qquad
 c_8=296,\qquad c_{10}=8768.
 \tag{FEC11}
\]
The five-edge theorem is
\[
 \boxed{\quad
 0\le\mathcal T(\mathcal G)
 \le\left(\prod_{a\ {\rm internal}}c_{\deg(a)}\right)
       v^{\mathsf T}A^4f .
 \quad}
 \tag{FEC12}
\]
The list ends at degree ten because there are twelve internal half-edge incidences after counting the two external edges, at least two internal vertices, and each internal degree is at least two. Two external leaves cannot attach to a single internal vertex under the stated at-most-one convention.

### 3.1. The inherited fourth-vertex splitting

The following connectivity fact is QFM21's finite parity argument, restated to specify its use. At an even internal vertex of degree at least four, either there is a self-loop, or two incident internal half-edges have their other ends in the same component after the vertex is deleted. Otherwise every deleted-vertex component would attach through exactly one edge. The degree-sum parity identity in each such component then requires an odd number of external leaves in it. There are only two external leaves, contradicting degree at least four.

Choose that pair, or the two halves of the loop. Place its two occurrences at distinct new vertices when splitting the old vertex into two positive even degrees. The old outside path, or the split loop itself, connects the two new vertices. Every other former component remains attached, so the split graph stays connected. No internal edge or observation index is removed.

For a fourth-cumulant vertex use FEC7 with the chosen pair as \(a,b\). Its two terms make exactly such connected splits into two degree-two vertices. If all other factors are \(U_2,U_4,U_6\), they are nonnegative, so the inequality may be multiplied by those factors before summation. Each split costs a factor two and decreases
\[
 \mathfrak c(\mathcal G)
 =\sum_{a\ {\rm internal}}\frac{\deg(a)-2}{2}
 \tag{FEC13}
\]
by one. This use of the old fourth splitting does not invoke a sixth selected-pair inequality.

### 3.2. One sixth vertex with no self-loop

First suppose all vertices have degree at most six, there is exactly one sixth vertex, and it has no self-loop. Split all fourth vertices as in Section 3.1. All products have nonnegative factors by FEC7/FEC8, and every resulting graph stays connected. The only remaining degrees are six and two.

The sixth vertex has one external leaf. Otherwise its six incident half-edges would require six different internal edges, impossible when only five exist and there is no self-loop. Removing that vertex therefore leaves one path from the other external leaf to one of its five internal half-edges, and two paths pairing the other four half-edges. A path may consist of a single degree-two vertex joined twice to the removed vertex; this is included. There is no unattached cycle because the full graph was connected.

Define a reference matching \(M_0\) of the six occurrences at the removed vertex as follows: pair its external occurrence with the half-edge whose outside path leads to the other external leaf, and pair the remaining half-edges according to the two outside paths. Apply FEC8 with this matching.

For each avoiding matching \(M\), the union \(M\cup M_0\) is one alternating six-cycle: two disjoint perfect matchings on six positions cannot have a two-cycle, and a decomposition into shorter even cycles would require one. Replacing the reference edge involving the external occurrence by its actual path ending at the other external leaf opens that six-cycle into a single root-to-source path. Thus replacing the sixth vertex by the three \(U_2\) factors of any of these eight matchings keeps the full graph connected and leaves no detached index cycle.

Each resulting contraction is FEC10. The sixth cost is consequently \((9/4)\cdot8=18=c_6\), after the factors two from the preceding fourth splits. The reference matching was chosen from the actual outside paths of the current contraction graph. No claim that every matching or every eight-matching family preserves connectivity is used.

### 3.3. Two sixth vertices

If there are two sixth vertices and no vertex of higher degree, their twelve incidences already account for all internal vertex degrees. There are exactly those two vertices, each with one external leaf. If neither has a self-loop, all five internal edges run between them.

Apply FEC8 at the first vertex with any fixed reference matching. The other sixth cumulant is nonnegative, so this substitution is legitimate. Every resulting matching pairs the first external occurrence with one internal occurrence, while its other four internal occurrences form two pairs. All three new degree-two vertices remain connected through the untouched second sixth vertex. Hence each resulting graph has one sixth vertex, all other degrees two, and is of the precise type handled in Section 3.2.

Apply that argument with the reference matching determined by its outside paths. The two costs are \(18\) and \(18\), giving \(c_6^2\). This is the extra two-vertex case missing from the four-edge argument in QFM. It does not assume that the first reference matching remains the correct reference matching for the second vertex.

### 3.4. Self-loops and higher degrees

A vertex of degree at least eight must have a self-loop: without one, at most one external leaf leaves at least seven distinct incident internal edges, exceeding five. If a sixth vertex has a self-loop, that loop is also available for the exact identity FEC9.

Apply FEC9 at any such vertex before using an inequality in a product that might contain an unknown-sign \(U_8\) or \(U_{10}\). The loop becomes an edge joining the two new vertices. Connectedness, the five internal edges, and the at-most-one external leaf property are preserved; \(\mathfrak c\) decreases by one. Each branch can be treated by induction. At the end of this exact stage only \(U_2,U_4,U_6\) remain, and the no-self-loop sixth cases are exactly Sections 3.2–3.3. If there is no sixth vertex, the fourth splitting alone finishes the graph.

The scalar costs are valid under this induction. For the self-loop identity at degree six, the child-cost sum is
\[
 \binom41c_2c_4+\binom43c_4c_2=16\le18.
\]
At degrees eight and ten they are
\[
 \begin{aligned}
 \binom61c_2c_6+\binom63c_4c_4+\binom65c_6c_2
 &=216+80=296,\\
 \binom81c_2c_8+\binom83c_4c_6+
 \binom85c_6c_4+\binom87c_8c_2
 &=4736+4032=8768.
 \end{aligned}
 \tag{FEC14}
\]
Every branch of an exact split is bounded by its own product of child costs and the same root/source contraction. Summing those bounds proves FEC12. Their nonnegativity also proves the lower bound in FEC12; no sign of a general \(U_8\) or \(U_{10}\) factor was presumed. This completes the finite graph proof, including parallel edges, zero rates, disconnected physical Ising graphs, and all physical coincidences of summed indices.

## 4. The fourth Laplacian and its original normalization

Apply four Laplacians to the two covariance factors in FEC4. Regard the resulting eight derivative occurrences as labelled, even where their physical indices agree. At zero field only even numbers of derivative occurrences can land at either factor. If \(j\) land at the first factor, its cumulant degree is \(j+2\) and the second degree is \(10-j\).

The four traced derivative pairs supply four internal edges; the original summed dot-product index \(m\) supplies a fifth edge joining the two vertices. Thus every term is a connected graph of the class in Section 3. The signs of its two cumulants multiply to \((-1)^{j/2}(-1)^{(8-j)/2}=1\), so it is the corresponding product of the \(U\)'s with no remaining global sign.

The full occurrence counts are

| \(j\) | Number of allocations | Degrees | Cost per contraction |
|---:|---:|---|---:|
| 0 | 1 | \(2,10\) | 8768 |
| 2 | 28 | \(4,8\) | 592 |
| 4 | 70 | \(6,6\) | 324 |
| 6 | 28 | \(8,4\) | 592 |
| 8 | 1 | \(10,2\) | 8768 |

Consequently
\[
 2(8768)+56(592)+70(324)
 =17536+33152+22680=73368.
 \tag{FEC15}
\]
FEC12 proves FEC5, and FEC3 pays the original root normalizer. The constant is not claimed optimal. In particular the extra slack at \(c_6=18\) is explicitly inherited from using FM6's direct \(9/4\) theorem.

The ordinary covariance in FEC4 is evaluated under the original zero-field pair ferromagnet and differentiated in its physical fields. It has not been replaced by a posterior law, a four-source conditional current law, or a Gram-weighted probability.

## 5. What has been paid in the original current identity

Keep the original \(Q_k\) of QFM2: choose \(x\) with probability \(w_xG_{xk}/F_k\), take the original independent currents of sources \((x\triangle k,\varnothing)\), and retain the complete positive-support union component \(C\) of the physical root. Repeated marks, the vacuum channel, positive even edges and all internal branches remain present. Set \(S_C=\sum_{i\in C}q_i\).

Use the original finite normalized partition-ratio functions of QFM5:
\[
 H_C(z)=
 \left[
 \frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}
      {Z_{\Lambda\setminus C}(0)/Z_\Lambda(0)}
 \right]^2,\qquad
 d_{C,i}(z)=E_hs_i-\widetilde E_{\Lambda\setminus C,h}s_i .
 \tag{FEC16}
\]
The complement observables are zero on deleted sites. The exact old identity is
\[
 F_k E_{Q_k}\!\left[
 H_C(z)\{S_C-\|d_C(z)\|_2^2\}\right]=\Phi_k(z).
 \tag{FEC17}
\]
Here \(Q_k,F_k\) are fixed zero-field objects. This is the already established QTM7/QFM5 identity; this note does not claim a new component factorization.

For finite jets only, put \(\widehat H_C(z)=H_C(iz)\) and \(g_C(z)=d_C(iz)/i\). Define the real fourth traced jet
\[
 \mathcal J_C=
 \left.\Delta^4\!\left[
 \widehat H_C(z)\left(S_C+\sum_i g_{C,i}(z)^2\right)
 \right]\right|_{z=0}.
 \tag{FEC18}
\]
The fourth trace has total order eight and \(i^8=1\). Since the finite component sum may be differentiated term by term, FEC17 and FEC5 give the new exact expectation budget
\[
 \boxed{\quad
 0\le E_{Q_k}\mathcal J_C
 =\frac{\Delta^4\Phi_k(0)}{F_k}
 \le73368\,\theta_{4,k}.
 \quad}
 \tag{FEC19}
\]
Individual \(\mathcal J_C\) are not asserted nonnegative.

For the finite original ordered-pair law with
\[
 V=w^{\mathsf T}Gw>0,\qquad
 \pi(k,x)=\frac{w_kw_xG_{kx}}{V},
\]
mix the original root laws with weights \(w_kF_k/V\), omitting only zero-weight sectors before division. The same \(\mathcal J_C\) depends on \(C\) and the original rates, not on a new root normalization. Because \(\sum_kw_kv_k=f\), FEC19 yields
\[
 0\le E_{\mathcal Q}\mathcal J_C
 \le73368\,\frac{f^{\mathsf T}A^4f}{V}
 \le73368 .
 \tag{FEC20}
\]
The last bound uses \(A^4f\le f\) and
\(\|f\|^2=\sum_iq_iF_i^2\le\sum_iw_iF_i=V\).
This remains a finite original-law statement.

### The remaining fifth-moment obligation

FEC19 is a bound on the complete signed jet expectation. Extracting \(E_{Q_k}S_C^5\) requires a lower estimate on that same jet with all additional deletion-cumulant terms retained. The four-edge work QFM14–18 paid its own third traced jet by identifying and estimating two specific negative terms. Those computations do not provide the fourth-jet lower estimate required here.

No fifth occupation moment, fourth-moment uniform integrability, exponential occupation bound or whole nonlinear Gaussian prediction bound follows from FEC19 alone. Nor has this note constructed or passed an infinite-volume fourth traced partition ratio: such a passage needs its own fixed-source, deleted-domain and signed-jet justification. The finite five-edge source contraction is ready for that work; those further steps are not silently supplied.

## 6. Direct sources, formation and bounded novelty

The direct adopted mathematical inputs are the complete main proofs and complete reviews of the following already published sources, read from fixed main \(70b71b85b207307ffb5df0e468de5aba52c4839e\):

- Ising 3.3.9 [QTM main][QTM] and [QTM review][QTMR]: original finite law, source-vector adaptation, repeated-spin and current identities. The finite third-moment theorem is a predecessor, not a new theorem of this note.
- Ising 3.3.9 [QFM main][QFM] and [QFM review][QFMR]: the four-edge connected-splitting argument, exact self-loop identity, original root/source product, and its explicit five-edge algorithmic boundary.
- Ising 3.3.3 [FM6 main][FM6] and [FM6 review][FM6R]: the general finite sixth sign and direct \(9/4\) inequality for matchings avoiding one specified reference matching, including repeated arguments and nonnegative source smearing. FM6's positive-time and clock-dependent applications are not used.

The exact source-reading ledger records which QTM cache was originally fetched at fd30 and freshly checked against the newer fixed main. Each main/review body's complete reading is personal to this author; other authors' recursive source reading and earlier reviews are not counted as new votes. Sylvester's original PDF and the full histories of the cited older replica and clock manuscripts have not been newly read here. The finite FM6 mechanism used above is reconstructed in its complete main and complete review; the clock refinement is deliberately outside the adopted input.

The newly fetched CTP and critical fourth-moment/deletion-square application of Ising 3.3.9 were also read for original-law scope and current frontier. Their infinite current construction is not a premise of the finite FEC proof. Their exact bodies, reviews and any actual reading limitations are listed individually in the ledger, with no automatic inheritance of their FE/ID/CT ancestry.

This note's new work is Section 3's adaptive avoiding-matching treatment of one and two sixth vertices, the five-edge induction, and its complete eight-direction application in Sections 4–5. The fourth splitting, repeated-spin identity, sixth bound and original-current identity keep the cited authors' ownership. This bounded comparison is not a claim of exhaustive repository or global priority.

The root author formed the argument after personally reading the listed sources. Agents a, b and c supplied no formula, pairing choice, constant, proof or repair. Agent b is separately forming the LAC actual-density energy candidate and has not received this manuscript or its new proof before its author freeze. Source-title navigation given to that agent concerns already published fourth moments and does not change either authorship. The prior CPE independent reviewer is not thereby a reviewer of this note.

Only new own scratch text is written during formation. No other unit, shared file, frozen candidate, frozen review or author reception is edited. No mathematical program, enumeration, simulation, CAS, received helper or mathematical checker was run; only self-written text/JSON and byte-identity administration uses Python through uv. Root AGENTS remains the previously fully read blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a; AGENTS2 was not read.

The original required fixed pure-power normalization, unique all-real-mesh field law, all real Schwartz mixed moments, positive non-Gaussian amplitude, complete OS/clustering, smooth separated kernels and full admissible Möbius/SCT covariance remain OPEN. A complete new noncontributor review, followed by the actual author's complete reception, is required before this new finite result is adopted.

[QTM]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-third-moment.md
[QTMR]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-third-moment-review.md
[QFM]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-fourth-moment.md
[QFMR]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-fourth-moment-review.md
[FM6]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md
[FM6R]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-matching-sixth-ursell-and-initial-fourth-budget.md
