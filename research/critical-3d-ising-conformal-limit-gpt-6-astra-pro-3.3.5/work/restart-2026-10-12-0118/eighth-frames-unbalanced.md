# Four sharp unbalanced eighth-cumulant frames

**Unit:** Ising 3.3.5. **Development:** 60. **Date:** 2026-10-12 UTC.
**Principal author:** /root/remote_delta_oct12. Root selected this continuation and supplied author-side research intake. The principal author derived the marked-cut specialization, the two-input frame, the block-incidence/Euler lemma, all five secondary-decomposition cases, their connectivity arguments, and the one-input frame below. Checks during that derivation are author checks. This author package has **zero complete nonauthor review votes at freeze**; a later verdict belongs in a separate record.

The original three-dimensional non-Gaussian conformal full scaling-limit problem remains **OPEN**. The new finite statement here concerns four flattenings of the complete zero-field eighth tensor. The \(3\mid5\), \(4\mid4\), and \(5\mid3\) flattenings are **not proved here**.

## 1. Finite theorem and exact adopted inputs

Let a finite zero-field pair-Ising model have finite nonnegative couplings. Missing edges have coupling zero. Observe any subset of its vertices at fixed rates \(q_i\ge0\); all unobserved physical spins remain in the model. Write
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A_{ij}=E_0s_is_j,\qquad \rho=\|A\|_{\mathrm{op}},
\]
\[
 P_{i_1\ldots i_4}=-\kappa_{4,0}(s_{i_1},\ldots,s_{i_4}),
 \quad
 Q_{i_1\ldots i_6}=\kappa_{6,0}(s_{i_1},\ldots,s_{i_6}),
 \quad
 \mathcal U_{i_1\ldots i_8}=-\kappa_{8,0}(s_{i_1},\ldots,s_{i_8}).
                                                               \tag{UF-1}
\]
These tensors are symmetric and entrywise nonnegative. The covariance is that of the full model on the observed coordinates, not the induced spin graph on those coordinates. Remove only rate-zero tensor coordinates. If no coordinates remain, all conclusions are the zero statements.

Every tuple is an ordered tuple of labelled occurrences. A repeated physical index still occupies each of its labels. A \(p\mid8-p\) flattening is the resulting linear operator between the complete ordered-tuple Hilbert spaces, with no restriction to product inputs or diagonal tuples.

**Theorem.** For each \(p\in\{1,2,6,7\}\),
\[
 \boxed{\quad
 \|\mathcal U_{p\mid8-p}\|_{\ell^2(I^p)\to\ell^2(I^{8-p})}
          \le272\rho^4.
 \quad}                                                       \tag{UF-2}
\]
The constant 272 is sharp in each of these four cases. There is no physical source-adaptation hypothesis in this theorem.

The exact inputs are as follows.

1. Development 59, AM-2 and AM-17, supplies the finite zero-field signs and the marked-root odd-subset upper bound, including repeated pins, induced models, and zero couplings. Its self-contained proof was completely reviewed by this principal author before this continuation began. That earlier review is not an independent vote on the present new matching argument.
2. Development 57, SF-11–18, supplies the fixed-matching fourth bound, the fourth \(1\mid3\) frame, the structured four-term sixth upper bound, and the sharp sixth \(1\mid5\) frame. Its whole main and author source were read for this continuation. The particular formulas are recalled below. Its historical author-freeze review count is not changed here.
3. The optional original fixed-real-scale passage in Section 7 uses the covariance calibration and finite-free-cylinder framework stated in Development 57, SF-36–39. It does not adopt an infinite current law.

For any pairing of four labelled occurrences,
\[
 0\le P_{abcd}\le2A_{ab}A_{cd},\qquad
 \|P_{1\mid3}\|\le2\rho^2,\qquad
 \|Q_{1\mid5}\|\le16\rho^3.                                  \tag{UF-3}
\]
Permutation gives every choice of the fourth matching. A different matching may be selected in each occurrence of a \(P\) factor.

The sixth estimate used for the one-input argument is, with any selected source occurrence \(x\), root \(a\), and distinguished remaining occurrence \(b\),
\[
 0\le Q_{xabcde}\le
       2A_{xa}P_{bcde}
       +2A_{bc}P_{xade}
       +2A_{bd}P_{xace}
       +2A_{be}P_{xacd}.                                    \tag{UF-4}
\]
A missing covariance channel has its original zero unnormalized interpretation; this inequality requires no division by that covariance. It is not a bound of \(Q\) by a prescribed arbitrary perfect matching of its six labels. No such bound is used.

## 2. The structured eighth cut

Let \(S=\{c,d,e,f,g\}\) be five labelled occurrences distinct as labels from \(x,a,b\). Specialize AM-17 with the two extra marks \(x,b\), root occurrence \(a\), and the six-occurrence list \(\{a\}\sqcup S\). Scaling the physical pin inequality by the product of the eight nonnegative \(\sqrt q\) factors gives
\[
 \boxed{
 \begin{aligned}
 \mathcal U_{xabS}\le{}&
        2A_{xa}Q_{bS}
       +2\sum_{z\in S}A_{bz}Q_{xa,S\setminus\{z\}}\\
       &+2\sum_{\substack{T\subset S\\ |T|=3}}
                  P_{bT}P_{xa,S\setminus T}.
 \end{aligned}}                                               \tag{UF-5}
\]
All arguments of each factor are the listed occurrence labels. The first two families have \(1+5=6\) terms of type \(2A\,Q\); the last has 10 terms of type \(2P\,P\). These counts retain all collisions and no factors have been merged on coincident sites.

The highest deletion difference was already allowed to remain signed in the AM-17 derivation. UF-5 uses the already proved physical signs, not a pointwise comparison at posterior fields. The rates remain fixed when applying the physical coupling result.

For one spin each \(2A\,Q\) term has value \(32q^4\), and each \(2P\,P\) term has value \(8q^4\); the coefficient total is
\[
 6\cdot32+10\cdot8=272.                                     \tag{UF-6}
\]
The next sections show that the complete Hilbert norms have that same constant without a covariance trace.

## 3. The two-input, six-output frame

Choose \((x,b)\) as the two input occurrences in UF-5 and \((a,c,d,e,f,g)\) as the six outputs. Every \(2A\,Q\) term, after input/output permutations, is
\[
 2A_{1\mid1}\otimes Q_{1\mid5}.
\]
Indeed its covariance has exactly one of \(x,b\), and its sixth factor has the other. Each \(2P\,P\) term is, after permutations,
\[
 2P_{1\mid3}\otimes P_{1\mid3}.
\]
Its two factors separately contain \(b\) and \(x\).

These kernels are entrywise nonnegative. For an arbitrary signed two-index input \(v\), UF-5 bounds the absolute value of its image by the sum of these nonnegative kernels applied to \(|v|\). Using UF-3, tensor-product norms, and the triangle inequality,
\[
 \begin{aligned}
 \|\mathcal U_{2\mid6}v\|
 &\le[6\cdot2\rho(16\rho^3)
               +10\cdot2(2\rho^2)^2]\|v\|\\
 &=272\rho^4\|v\|.
 \end{aligned}                                               \tag{UF-7}
\]
This is an operator estimate on all ordered two-index arrays. Transposition and slot permutation prove the \(6\mid2\) case.

## 4. A block-incidence lemma for the one-input Gram matrix

Fix distinct **occurrence symbols** \(i,j\) and a seven-symbol internal set
\[
 S_7=\{a,b,c,d,e,f,g\}.
\]
Consider a partition of \(\{i\}\sqcup S_7\) into blocks of size two or four, and another such partition of \(\{j\}\sqcup S_7\). A size-two block represents a fixed covariance factor \(A\); a size-four block represents a \(P\) factor for which UF-3 permits any of its three matchings.

Build a finite bipartite multigraph whose left vertices are the first partition's blocks and whose right vertices are the second partition's blocks. Each internal label \(z\in S_7\) is an edge from its left block to its right block. Append two degree-one vertices \(I,J\), with the edge labelled \(i\) joining \(I\) to its left block and the edge labelled \(j\) joining its right block to \(J\). A block vertex has degree two or four, including an appended edge when it contains an endpoint label.

**Lemma.** If this graph is connected, the \(P\) matchings can be selected so that all eight covariance factors from the two copies form a single alternating path from occurrence \(i\) to occurrence \(j\), using each internal label once.

**Proof.** The only odd-degree vertices are \(I,J\). A finite connected graph with these two odd vertices has an Euler trail from \(I\) to \(J\): for example, add an \(I\)-to-\(J\) edge, make an Euler tour by successively splicing unused closed trails, and delete the added edge. This is a finite graph argument, not a program or an enumeration of candidate matchings.

At a block vertex, pair the incident edges by their consecutive passages in that Euler trail. At a degree-two block this is its prescribed covariance pair. At a degree-four block the two passages give a permissible pairing of all four distinct occurrence labels. They are exactly one of the allowed fourth matchings.

Reading the edge labels along the trail gives
\[
 i,\ z_1,\ldots,z_7,\ j
\]
for a permutation of \(S_7\). Its passages through successive left and right block vertices give the covariance factors
\[
 A_{iz_1}A_{z_1z_2}\cdots A_{z_7j}.
\]
Thus the path alternates between the two copies and uses every covariance factor. Summing the seven ordered physical indices gives exactly
\[
 \sum_{a,b,c,d,e,f,g}
        A_{iz_1}A_{z_1z_2}\cdots A_{z_7j}
             =(A^8)_{ij}.                                  \tag{UF-8}
\]
Physical coincidences do not change this matrix-power identity. Only the occurrence symbols were distinct. \(\square\)

For later verification, suppose each side has two fixed size-two blocks and one remaining size-four block. The following three conditions suffice for connectedness:

- The two size-four blocks have a shared internal label.
- The four fixed covariance edges have no alternating closed cycle on occurrence labels.
- The fixed edges alone do not join occurrence \(i\) to occurrence \(j\).

The shared label puts both size-four block vertices in the same connected component. Any other component would contain only degree-two block vertices and possibly \(I,J\); it would therefore be a cycle, or a path with both \(I,J\) as its endpoints. The second and third conditions exclude both possibilities. This argument also allows parallel edges in the block-incidence graph.

## 5. All Gram products can be made connected

Set
\[
 \Gamma_{ij}=\sum_{a,b,c,d,e,f,g}
      \mathcal U_{iabcdefg}\mathcal U_{jabcdefg}.
                                                               \tag{UF-9}
\]
In the first copy of UF-5 choose source \(i\), root \(a\), and distinguished occurrence \(b\). In the second choose source \(j\), root \(b\), and distinguished occurrence \(a\). The top-level fixed covariance edges in their \(A\,Q\) terms are respectively
\[
 E\in\{ia,bc,bd,be,bf,bg\},\qquad
 F\in\{jb,ac,ad,ae,af,ag\}.                                  \tag{UF-10}
\]
The two sets have no common edge. Top-level \(P\,P\) terms have the complementary four-block structures described below.

Every product of two top-level terms can be bounded separately. Therefore the legal sixth decomposition and fourth matchings may be selected for that product; they need not be the same for every other product. All selections below depend only on occurrence labels, never on the values of the physical indices or currents.

### 5.1. Two \(P\,P\) terms

Let the first copy's blocks be
\[
 \{b\}\sqcup T,\qquad \{i,a\}\sqcup(S\setminus T),
 \qquad T\subset S,\quad |T|=3,
\]
and the second copy's blocks
\[
 \{a\}\sqcup T',\qquad \{j,b\}\sqcup(S\setminus T'),
 \qquad |T'|=3,
 \qquad S=\{c,d,e,f,g\}.
\]
The label \(a\) joins the second left block to the first right block. The label \(b\) joins the first left block to the second right block. Since two three-subsets of a five-set intersect, any label in \(T\cap T'\) joins the first left block to the first right block. These three connections already connect all four block vertices. The lemma applies.

### 5.2. An \(A\,Q\) term against a \(P\,P\) term

Take the \(A\,Q\) term on the left. Write the right blocks as
\[
 B=\{a\}\sqcup T,\qquad
 C=\{j,b\}\sqcup R,\qquad
 S=T\sqcup R,\quad |T|=3,\ |R|=2.                            \tag{UF-11}
\]
Here \(B\) is the block not containing \(j\); \(C\) contains both \(j,b\).

If the fixed left edge is \(ia\), its sixth factor has label set \(\{b\}\sqcup S\). Exactly three of those labels lie in \(B\), and three in \(C\). Apply any legal UF-4 decomposition to that sixth factor. Each resulting left \(P\) has four labels and therefore meets both right blocks. That left block connects \(B,C\), while the other left blocks and both endpoints attach to one or both. The full incidence graph is connected.

If the fixed left edge is \(bz\), \(z\in S\), there are two different cases.

- If \(z\in T\), then \(b\in C\) and \(z\in B\). The fixed edge block \(bz\) itself joins the two right block vertices. Any legal decomposition of the remaining \(Q\) leaves all its left blocks attached to these right vertices, so the graph is connected.
- If \(z\in R\), write \(R=\{z,r\}\). The fixed edge has both labels in \(C\). The remaining sixth label set is exactly \(\{i,r\}\sqcup B\). A decomposition into a fixed pair \(E'\) and a remaining quartet could be disconnected only for \(E'=\{i,r\}\): then its quartet would be \(B\), separated from the component containing \(i,j,C\).

To avoid that last pair, select two different occurrence labels \(x,y\in B\) and use UF-4 on this \(Q\) with source \(i\), root \(x\), and distinguished remaining occurrence \(y\). Its four possible fixed edges are
\[
 ix,\qquad y\ell\quad
       (\ell\in(\{r\}\sqcup B)\setminus\{x,y\}).             \tag{UF-12}
\]
None is \(ir\). Every branch is connected: a pair inside \(B\) leaves a quartet containing \(i,r\) and two labels of \(B\); a pair \(\{i,u\}\), \(u\in B\), leaves a quartet containing \(r\) and three \(B\) labels; a pair \(\{r,u\}\), \(u\in B\), joins \(C\) to \(B\), with the remaining quartet containing \(i\) and three \(B\) labels. These exhaust the pairs other than \(ir\) on \(\{i,r\}\sqcup B\).

Thus the required connectivity is obtained in all branches, using all four terms of the unchanged sixth inequality. No branch is discarded, and no coefficient is increased. Exchanging the copies proves the \(P\,P\)-against-\(A\,Q\) case.

### 5.3. Two \(A\,Q\) terms: the five complete secondary decompositions

There are 36 choices in UF-10. Up to relabelling the five labels \(c,d,e,f,g\), they divide into five classes with multiplicities \(1,5,5,5,20\). In each row below, apply UF-4 to the remaining \(Q\) in each copy. The marked triple means (source, root, distinguished occurrence); it determines the four possible new fixed covariance edges.

| Top \(E,F\) | Multiplicity | Left marked triple | Left \(E'\) choices | Right marked triple | Right \(F'\) choices |
|---|---:|---|---|---|---|
| \(ia,jb\) | 1 | \((b,c,d)\) | \(bc,de,df,dg\) | \((a,d,c)\) | \(ad,ce,cf,cg\) |
| \(ia,ac\) | 5 | \((c,d,b)\) | \(cd,be,bf,bg\) | \((j,b,d)\) | \(jb,de,df,dg\) |
| \(bc,jb\) | 5 | \((i,a,d)\) | \(ia,de,df,dg\) | \((c,d,a)\) | \(cd,ae,af,ag\) |
| \(bc,ac\) | 5 | \((i,a,d)\) | \(ia,de,df,dg\) | \((j,d,b)\) | \(jd,be,bf,bg\) |
| \(bc,ad\) | 20 | \((i,a,d)\) | \(ia,de,df,dg\) | \((j,b,c)\) | \(jb,ce,cf,cg\) |

Every displayed marked triple belongs to its actual residual sixth list. Its four edges have the UF-4 form: the source-root pair and the three pairs from the distinguished occurrence to the three remaining labels. They are not arbitrary proposed matchings.

For each of the 16 secondary choices in a row, there are two fixed pairs and one \(P\) quartet in each copy. Verify the three sufficient conditions after UF-8 as follows.

**The quartets intersect.** In every row, each remaining \(P\) quartet contains at least two of the three labels \(e,f,g\): a displayed new edge removes either no such label or exactly one. The top edges remove none. Hence the two quartets share at least one of \(e,f,g\).

**There is no fixed-edge cycle.** The table has no common fixed covariance edge between the two colors; this excludes a two-edge alternating cycle. There are only four fixed covariance edges, so a larger alternating cycle would have to use all four. In the first two rows the left top edge contains \(i\), which has no right-copy occurrence, so it cannot be part of a cycle. The third row has the symmetric endpoint \(j\). In the fourth row the top edges form \(b-c-a\); closing a cycle through \(a\) would require a left fixed edge at \(a\), and the table's only such edge is \(ia\), ending at \(i\). In the last row the top opposite-color edges \(bc\) and \(ad\) are disjoint, whereas any two opposite-color edges in an alternating four-cycle share an endpoint. These observations exclude all fixed-edge cycles.

**There is no fixed-edge path from \(i\) to \(j\).** The table also allows a direct rowwise verification. Put \(z,w\in\{e,f,g\}\) where a displayed internal star is chosen.

- In the first row, the path from \(i\) begins \(i,a\). It either stops at a quartet, continues through \(a,d\) and then stops, or continues through \(a,d,z\) and stops; it cannot reach \(j\). The only right edge at \(a\) is \(ad\), and the only possible further left edge at \(d\) is \(dz\).
- In the second row, the path begins \(i,a,c\). It either stops, continues through \(c,d\) and stops, or continues through \(c,d,w\) and stops. Again no endpoint of these continuations is \(j\).
- The third row is the previous case with the copies and the symbols \(i,j\) and \(a,b\) exchanged.
- In the fourth row, \(i\) is already in a quartet unless \(E'=ia\). In that branch the path begins \(i,a,c,b\); it either stops there or follows \(bw\) and stops. The alternative right new edge \(jd\) does not continue from \(b\).
- In the last row, \(i\) is in a quartet unless \(E'=ia\). In that branch the fixed path is \(i,a,d\), and stops at \(d\), since the selected left new edge was \(ia\), not a \(dz\) edge.

Here “stops” means that the next covariance edge is not fixed and will be supplied by a \(P\) matching. It cannot be bypassed by another unused fixed edge of the appropriate color. This verifies the condition for every branch without an enumeration program.

The three conditions prove that each block-incidence graph is connected. The Euler lemma therefore supplies the needed fourth matchings in all 36 top-level cases and all of their secondary branches.

## 6. The one-input frame and sharp constant

Each top-level \(2A\,Q\) term, when decomposed through its four UF-4 summands and bounded at its remaining \(P\), gives four covariance products, each with coefficient
\[
 2\cdot2\cdot2=8.
\]
Each top-level \(2P\,P\) term gives one covariance product with coefficient
\[
 2\cdot2\cdot2=8.
\]
There are 6 top \(A\,Q\) terms and 10 top \(P\,P\) terms, so the coefficient mass in each copy is
\[
 8(6\cdot4+10)=8\cdot34=272.
\]
Section 5 permits every product term to be bounded by the corresponding coefficient times the same \((A^8)_{ij}\). The matched products depend on their top-level pair, but their total coefficient mass does not. Summing the nonnegative inequalities gives
\[
 \boxed{\quad 0\le\Gamma_{ij}\le272^2(A^8)_{ij}.\quad}         \tag{UF-13}
\]
This is an entrywise comparison of the Gram matrix; it is not claimed to be a Loewner comparison.

For an arbitrary signed one-index input \(v\),
\[
 \begin{aligned}
 \|\mathcal U_{1\mid7}v\|^2
 &=\langle v,\Gamma v\rangle\\
 &\le\langle |v|,\Gamma|v|\rangle
 \le272^2\langle |v|,A^8|v|\rangle
 \le272^2\rho^8\|v\|^2 .
 \end{aligned}                                               \tag{UF-14}
\]
Thus \(\|\mathcal U_{1\mid7}\|\le272\rho^4\). Transposition proves the \(7\mid1\) case. The real matrices have the same complex Hilbert-space operator norms.

There is no covariance cycle or summation of the free endpoints in UF-13. In particular the argument introduces no \(\operatorname{Tr}A^2\), trace of a higher covariance power, observation-count factor, or rowwise source adaptation.

For one zero-field spin with \(s=\sqrt q\,\sigma\), \(q>0\), the repeated-spin identity AM-21 gives
\[
 -\kappa_8(\sigma)=12\cdot1\cdot16+20\cdot2^2=272.
\]
Hence
\[
 A=q,\qquad \rho=q,\qquad \mathcal U=272q^4.
\]
Every flattening is a one-by-one matrix, so all four cases of UF-2 attain equality. This is sharpness in the stated finite class, not saturation in the three-dimensional critical model. All zero rates and an empty observation set were handled without division by \(\rho\).

## 7. The original fixed-real-scale operator passage

For the original critical free state and each fixed real \(R\ge1\), retain the previously established calibration in SF-36–39:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 \lambda_R=(G*w_R)_0,\qquad
 q_{R,i}=w_R(i)/\lambda_R,\qquad
 A_R(i,j)=\sqrt{q_{R,i}q_{R,j}}G_{ij},
 \qquad \rho_R=\|A_R\|\le1 .                                \tag{UF-15}
\]
All these quantities refer to the full original model. No source or variance is changed in this pure-tensor assertion.

Take genuine finite free boxes with growing finite observation sets and use the original \(q_R\) in every box. Their zero-extended covariance matrices satisfy \(0\le A_{R,n}\le A_R\) entrywise. Absolute-value quadratic forms give \(\|A_{R,n}\|\le\rho_R\), so UF-2 bounds each finite eighth operator by \(272\rho_R^4\).

For every fixed eight-label tuple, its pure cumulant converges by finite-spin cylinder convergence and the finite moment-partition formula. Fix a finitely supported input and a finite output set. Passing the finite operator inequality to the limit on those finitely many entries preserves its constant. Increasing the finite output set gives the complete squared output norm by monotone convergence. Density of finitely supported inputs extends the actual limiting tensor uniquely to a bounded operator. Thus, for the same four values of \(p\),
\[
 \boxed{\quad
 \|\mathcal U_{R,p\mid8-p}\|
       \le272\rho_R^4\le272,\qquad
 p\in\{1,2,6,7\},\quad R\ge1 .
 \quad}                                                       \tag{UF-16}
\]
This is the original full zero-field pure tensor. The passage constructs no infinite current or Gram law, claims no uniform-in-\(R\) convergence rate, and interchanges no positive-time derivative with the infinite-volume limit.

## 8. Exact remaining boundaries

The \(3\mid5\), \(4\mid4\), and \(5\mid3\) eighth flattenings have not been bounded by this manuscript. UF-7 uses the special allocation of exactly two input labels. With three or four input labels some factors can lie entirely on one side; the displayed tensor-product proof does not pay their internal contractions. UF-14 is specific to a Gram matrix with one free input in each copy and seven shared occurrence labels. It cannot simply be relabelled into those missing cuts.

No complete one-physical-source tenth-cumulant relative energy is proved here. In particular the contraction of a pure eighth tensor against an arbitrary three-index source-fourth tensor and a five-index source-sixth tensor is not paid merely by the \(2\mid6\) result. It belongs to the missing \(3\mid5\) interface unless an additional source-specific argument is supplied.

These are zero-field pure-frame estimates. They do not give a uniform positive-time bound on the complete one-source eighth energy maximized over the original deterministic source cube under the actual Gaussian record. The exact weighted fee RF39 of Development 58 therefore remains unproved. A finite extra initial derivative or a pure-frame bound cannot be substituted for that actual-law time integral.

The original fixed \(c,\Delta_\sigma\), all-real-mesh unique non-Gaussian scaling field, complete real-Schwartz moment convergence, full scalar OS package, separated-point regularity, and finite-admissible Möbius/SCT covariance remain unresolved as a conjunction.

### Sources and process

The author read Development 57 main LF 1–448 and source LF 1–188 completely. The same exact Development 59 main LF 1–341 and source LF 1–266 had already been read completely during this author's preceding nonauthor review, and were byte-checked again for this continuation. Their source records' external-paper and historical-review scopes are not transferred into a new full external read. For the RF39 limitation only Development 58 main LF 378–545 was read; this is not a full review of that manuscript. Exact identities and read domains are in the accompanying source JSON.

The graph lemma, five classes, counts, connectivity arguments, matrix products, and sharp constants were derived and checked by hand. No program enumerated or selected matchings, tested graph connectivity, computed cumulants, evaluated matrices, or checked any mathematical inequality. Code was limited to source retrieval, text, paths, UTF8/line endings, JSON and cryptographic/Git-blob identity. This author writes only this new manuscript and its new source record, has modified no previous file or other unit, and has mutated no Git reference. This package awaits a complete independent nonauthor review.

