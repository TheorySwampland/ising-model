# Independent review of Development 60: four unbalanced eighth frames

**Unit:** Ising 3.3.5. **Development reviewed:** 60. **Date:** 2026-10-12 UTC.
**Reviewer:** /root/fixed_time_oct12.
**Verdict:** **PASS** within the exact finite and fixed-real-scale scope UF-1 through UF-16.
**Required mathematical amendments:** none found.
**Original non-Gaussian conformal full-limit problem and RF39:** **OPEN**.

This is one complete nonauthor review of the frozen package identified below. It concerns only the \(1\mid7\), \(2\mid6\), \(6\mid2\), and \(7\mid1\) pure eighth-tensor frames. The \(3\mid5\), \(4\mid4\), and \(5\mid3\) cuts are not certified by this review.

I waited for the exact author freeze before reading the new manuscript. I did not read an unfrozen draft, supply its Euler lemma, choose its decompositions, or participate in the author's proof. My earlier independent reviews of Developments 57 and 59 are input history, not votes on Development 60. The principal author's earlier nonauthor review of Development 59 is likewise not a vote on their new Development 60. I separately authored Development 58, whose positive-time fee is a scope boundary here and not a premise of the UF proof.

## 1. Exact identities and complete reading

| Frozen reviewed object | Bytes | LF / CR | SHA256 | Git blob SHA |
|---|---:|---:|---|---|
| eighth-frames-unbalanced.md | 24954 | 319 / 0 | c558049cebd425e5fb2627214c4b2fbb1a76be5b362f3f8c35200754fa5ec388 | cf86198e305cf4113a65aab5afa7b3bf44a43226 |
| eighth-frames-unbalanced-source.json | 16969 | 321 / 0 | e39c1835bdac7b2629774c64f289d8749615217a4ff0ccbbf1e0f32fa5b751e4 | 461aceccb1f7aaa09c683234315a2af9c20ea6fb |

These are the parent- and author-supplied frozen files in the existing unit's work/restart-2026-10-12-0118 directory. Both actual local UTF-8 identities, including final LF, were recomputed and match the freeze. The manuscript was read in full through untruncated 1-160 and 161-319 outputs. The author-source record was read in full, 1-321, and parsed.

I had already completely read and independently reviewed the exact Development 57 main/source and Development 59 main/source during this turn. Their actual identities remain the direct inputs bound in the companion review-source record. This review uses their stated finite formulas and reconstructs the new specializations and contraction proof below. It does not infer a fresh external-paper read from those source records or audit unseen ancestors by reference.

No body of the principal author's earlier Development 59 review was read for this task. The source record's report of that historical review is attributed as such. No earlier vote is transferred to the present proof.

## 2. Finite hypotheses and the marked eighth cut

The model is finite, zero-field, pair-Ising, with finite nonnegative physical couplings and arbitrary fixed nonnegative observation rates. The covariance on the observed coordinates is taken in the full physical model; paths through unobserved spins are retained. There is no source adaptation condition.

The tensors \(A\), \(P=-\kappa_4\), \(Q=\kappa_6\), and \(\mathcal U=-\kappa_8\) have the stated nonnegative entries by the previously proved zero-field signs. Only zero-rate tensor coordinates are removed. The tensor slots are full ordered occurrence labels, including repeated physical indices. \(A\) is a covariance matrix and \(\rho=\|A\|_{\rm op}\).

I checked UF-5 directly from AM-17 at \(m=3\): choose extra marks \(x,b\), root occurrence \(a\), and the six-list \(\{a\}\sqcup S\) with \(S=\{c,d,e,f,g\}\). The odd subsets of \(S\) have sizes 1, 3, and 5. They give respectively five terms \(2A_{bz}Q_{xa,S\setminus z}\), ten terms \(2P_{bT}P_{xa,S\setminus T}\), and one term \(2A_{xa}Q_{bS}\). Multiplication by the eight occurrence-wise nonnegative square-root rates preserves every inequality and count.

The two factors in each term together contain every labelled occurrence exactly once. Hence scaling is valid even when the physical site repeats or a rate vanishes. No artificial rate is assigned to an unobserved physical spin, and no coupling derivative of a recalibrated rate is taken.

UF-4 is used only in its structured four-term form. The proof does not replace \(Q\) by an arbitrary prescribed product of three covariance entries. That distinction is necessary and is respected in every decomposition below.

## 3. The full two-input operator estimate

Assign the input slots to \(x,b\). In each \(A\,Q\) term, the covariance contains exactly one input and the sixth tensor the other. Its kernel is therefore a permutation of \(2A_{1|1}\otimes Q_{1|5}\). In each \(P\,P\) term, one fourth factor contains \(b\) and the other contains \(x\), so its kernel is a permutation of \(2P_{1|3}\otimes P_{1|3}\).

For any signed two-index array \(v\), nonnegative entrywise domination bounds \(|\mathcal Uv|\) by the sum of these kernels acting on \(|v|\). Tensor-product norms and the Hilbert triangle inequality give
\[
 6\cdot 2\rho(16\rho^3)+10\cdot2(2\rho^2)^2
 =192\rho^4+80\rho^4=272\rho^4.
\]
This argument acts on the entire two-index Hilbert space, not only rank-one inputs. It also gives the complex norm by taking absolute values, or by complexification of the real matrix. Transposition yields the complementary \(6\mid2\) cut. UF-7 passes without an observation-count factor.

## 4. Why the Euler lemma supplies exactly the allowed matchings

The block-incidence graph has one edge for each of the seven internal occurrence labels, plus the two endpoint edges \(i,j\). Each left and right block has size two or four; its incidence degree is that size. The appended vertices \(I,J\) have degree one. If the graph is connected, these are its only odd-degree vertices, so a finite Euler trail runs from \(I\) to \(J\).

At a size-two block, the two incident labels are paired exactly as in its fixed \(A\) factor. At a size-four block, the trail has two passages, pairing its four incident labels into one of the three permitted fourth matchings. Such a matching is available in the entrywise inequality \(P\le2AA\). A block may be visited twice in the trail; that only selects its two pairs, without duplicating the tensor or charging a second norm.

The trail has nine labelled edges and eight passages through block vertices. Its edge-label order is \(i,z_1,\ldots,z_7,j\), with each internal occurrence appearing once. Successive block passages alternate between the two copies. After replacing the \(P\)'s by their selected matchings, the eight covariance factors are exactly
\[
 A_{iz_1}A_{z_1z_2}\cdots A_{z_7j}.
\]
Summing the seven independent ordered physical indices gives \((A^8)_{ij}\). The endpoints are not summed.

This proof uses covariance pairings at blocks of size two or four. It does not assert that arbitrary higher-order tensor operator norms control an arbitrary connected tensor network. Each allowed fourth matching is explicitly supplied by UF-3, and the sixth blocks have first been legally decomposed.

The graph is built from distinct occurrence symbols. Later equality of their physical values does not merge labels, change degrees, remove a summation or generate an extra trace. The same matrix-power identity therefore includes every collision, including \(i=j\) as physical sites.

For the later two-quartet situation, the three sufficient conditions are correct. A shared internal label puts both \(P\)-block vertices in the same component. Any remaining component has only degree-two block vertices and possibly \(I,J\). It must then be a cycle, or a path whose two degree-one endpoints are exactly \(I,J\). These alternatives are excluded by absence of a fixed-edge alternating cycle and absence of a fixed-edge \(i\)-to-\(j\) path. Parallel incidence edges are allowed; in a component consisting only of fixed-pair blocks, they give precisely the two-edge alternating fixed-pair cycle covered by this argument.

## 5. The \(P\,P\)-against-\(P\,P\) and mixed products

For two \(P\,P\) terms, label \(a\) connects the second left block to the first right block, and \(b\) connects the first left block to the second right block. Two three-subsets of the five-set \(S\) intersect. A label in that intersection connects the first left block to the first right block. These three connections join all four block vertices, and both endpoint leaves attach. Section 5.1 therefore meets the Euler lemma's hypothesis.

For \(A\,Q\) on the left against \(P\,P\) on the right, write the right quartets exactly as
\[
 B=\{a\}\sqcup T,\qquad C=\{j,b\}\sqcup R,\qquad
 S=T\sqcup R,\quad |T|=3,\quad |R|=2.
\]
I separately checked all fixed-edge cases.

If the left fixed edge is \(ia\), its residual sixth list has exactly three labels in \(B\) and three in \(C\). Every residual quartet after any legal UF-4 term must meet both right blocks. It connects them, while the other blocks and endpoints attach.

If the fixed edge is \(bz\) and \(z\in T\), that size-two left block already connects \(C\) through \(b\) to \(B\) through \(z\). Every other left block has an internal label in one of these right blocks, including the block carrying \(i\). Thus the complete incidence graph is connected.

If \(z\in R\), write \(R=\{z,r\}\). The residual sixth list is precisely \(\{i,r\}\sqcup B\). Among all its candidate pairs, \(ir\) is the only pair whose residual quartet could be disconnected: that quartet would equal \(B\). Every other pair is one of the following:
\[
 B\text{-}B,\qquad i\text{-}B,\qquad r\text{-}B.
\]
A \(B\)-\(B\) pair leaves a quartet containing \(i,r\) and two \(B\) labels; an \(i\)-\(B\) pair leaves a quartet with \(r\) and three \(B\) labels; an \(r\)-\(B\) pair itself connects \(B,C\), and leaves a quartet with \(i\) and three \(B\) labels. Each case is connected.

Choose distinct \(x,y\in B\) and apply UF-4 with source \(i\), root \(x\), and distinguished occurrence \(y\). Its four pairs are \(ix\) and \(y\ell\) with \(\ell\) in the other three residual labels. None is \(ir\). Thus all four legal branches are retained and connected. The fixed \(z\) has already been removed from the residual sixth list; it is not confused with a newly selected \(B\) label. Exchanging the two copies covers \(P\,P\) against \(A\,Q\). No coefficient is increased or branch dropped in either direction.

## 6. All five \(A\,Q\)-against-\(A\,Q\) classes are legal

The two top covariance choices are
\[
 E\in\{ia,bc,bd,be,bf,bg\},\qquad
 F\in\{jb,ac,ad,ae,af,ag\}.
\]
The 36 choices divide into \(1+5+5+5+20\): both external choices, each of the two one-external cases, equal interior endpoint, and distinct interior endpoints. This classification includes every top product once.

The following table checks each displayed marked triple against its actual residual sixth list. All choices are occurrence-wise.

| Top pair | Left residual \(Q\) list | Left triple / four new pairs | Right residual \(Q\) list | Right triple / four new pairs |
|---|---|---|---|---|
| \(ia,jb\) | \(b,c,d,e,f,g\) | \((b,c,d)\): \(bc,de,df,dg\) | \(a,c,d,e,f,g\) | \((a,d,c)\): \(ad,ce,cf,cg\) |
| \(ia,ac\) | \(b,c,d,e,f,g\) | \((c,d,b)\): \(cd,be,bf,bg\) | \(j,b,d,e,f,g\) | \((j,b,d)\): \(jb,de,df,dg\) |
| \(bc,jb\) | \(i,a,d,e,f,g\) | \((i,a,d)\): \(ia,de,df,dg\) | \(a,c,d,e,f,g\) | \((c,d,a)\): \(cd,ae,af,ag\) |
| \(bc,ac\) | \(i,a,d,e,f,g\) | \((i,a,d)\): \(ia,de,df,dg\) | \(j,b,d,e,f,g\) | \((j,d,b)\): \(jd,be,bf,bg\) |
| \(bc,ad\) | \(i,a,d,e,f,g\) | \((i,a,d)\): \(ia,de,df,dg\) | \(j,b,c,e,f,g\) | \((j,b,c)\): \(jb,ce,cf,cg\) |

In every entry, the triple lies in its residual list. The first new pair is the source-root pair; the other three join the distinguished label to the three remaining labels. This is exactly UF-4, rather than a proposed arbitrary matching of \(Q\). Relabelling the interior five-set preserves these properties and all multiplicities.

## 7. All sixteen secondary branches satisfy the three conditions

For any one of the \(4\times4\) choices in each row, the remaining quartet in either copy contains at least two labels from \(\{e,f,g\}\). No top pair uses these three labels, and any new pair uses at most one of them. The two quartets therefore share an internal label.

I checked the fixed-edge cycle exclusion row by row. Within either color its two pairs are disjoint because the new pair belongs to the residual sixth list. The table has no identical edge in the two colors, excluding two-edge alternating cycles. A larger fixed-edge alternating cycle would have to use all four available edges. In rows one and two, the left top edge touches the endpoint \(i\), which is absent from the right copy; it cannot lie on a cycle. Row three has the symmetric endpoint \(j\). In row four, the top pairs form \(b,c,a\); a four-cycle would need the left new edge at \(a\), but the only such choice is \(ia\), which ends at \(i\). In row five the two opposite-color top pairs \(bc,ad\) are disjoint, whereas every pair of opposite-color edges in an alternating four-cycle has a common endpoint. These arguments exclude every fixed-edge cycle in all branches.

For completeness, the fixed-edge endpoint-path checks are as follows; \(z,w\) range over \(\{e,f,g\}\).

- Row one: the path from \(i\) starts \(i,a\). The only possible right continuation at \(a\) is \(ad\); after that the only possible further left continuation is \(dz\). None of the right fixed edges continues from \(z\), and none of these paths reaches \(j\).
- Row two: the path starts \(i,a,c\). It continues only if the left new pair is \(cd\), and then only as far as \(d,w\) if the right new pair is \(dw\). There is no left fixed edge at \(w\); the alternative right pair \(jb\) does not continue from \(d\).
- Row three is exactly row two after exchanging the copies and \(i,j\), \(a,b\). The listed residual choices transform accordingly.
- Row four: \(i\) has no fixed edge unless the left new pair is \(ia\). Then the path is \(i,a,c,b\), with only a possible continuation \(bw\). It stops there; the alternative right new pair \(jd\) is not incident to \(b\).
- Row five: again \(i\) has no fixed edge unless the left new pair is \(ia\). In that case the fixed path is \(i,a,d\) and stops, because neither left fixed pair is now incident to \(d\).

Stopping means the next edge has to be supplied by a \(P\) matching; no unused fixed edge of the required color can bypass this stop. These are exhaustive descriptions of the four choices on each side, not merely sample branches. The three sufficient conditions therefore establish connectedness for all sixteen secondary branches of every top class. The Euler lemma then applies.

## 8. Coefficient accounting and the Gram bound

The legal sixth decomposition and fourth matchings may depend on the top product being estimated. This is legitimate because positivity first bounds the product of the two full eighth tensors by the sum of their nonnegative top products. Each of those products may then be bounded separately by a valid inequality. No single decomposition is claimed to serve every product simultaneously.

A top \(2A\,Q\) produces four branches, each carrying coefficient \(2\cdot2\cdot2=8\) after its remaining fourth tensor is paired. A top \(2P\,P\) produces one covariance product with coefficient \(2\cdot2\cdot2=8\). Thus each copy has coefficient mass
\[
 6\cdot4\cdot8+10\cdot8=272.
\]
Equivalently, an \(A\,Q/A\,Q\) top product has sixteen branches of coefficient 64; a mixed product has four branches of coefficient 64; a \(P\,P/P\,P\) product has one branch of coefficient 64. The product-specific choices do not alter any of these masses.

Every branch has been connected and paired to the same matrix coefficient \((A^8)_{ij}\). Summing gives
\[
 0\le\Gamma_{ij}\le272^2(A^8)_{ij}.
\]
This is entrywise. For arbitrary signed \(v\), positivity of the entries, followed by the covariance matrix norm, gives
\[
 v^\top\Gamma v
 \le |v|^\top\Gamma|v|
 \le272^2|v|^\top A^8|v|
 \le272^2\rho^8\|v\|^2.
\]
No Loewner comparison of \(\Gamma\) with \(A^8\) is needed. Taking square roots proves the \(1\mid7\) estimate, and transposition gives \(7\mid1\). There is no additional covariance cycle, trace, endpoint sum, source-adaptation hypothesis or factor depending on the number of observations.

For one zero-field spin, the equal-pair AM-21 identity gives
\[
 -\kappa_8=12\cdot1\cdot16+20\cdot2^2=272.
\]
With \(s=\sqrt q\,\sigma\), \(q>0\), every flattening is the scalar \(272q^4\) and \(\rho=q\). Hence all four constants are sharp in the stated finite class. This does not assert saturation by the critical three-dimensional model. Zero-rate and empty-set cases require no division.

## 9. Anisotropic rates and the original fixed-real-scale limit

The preceding arguments allow arbitrary nonnegative \(q_i\) and make no assumption of equal rates. All matrix powers contract the actual scaled covariance on the observed coordinates of the full physical model. The rate scaling remains occurrence-wise even at repeated sites.

For each fixed real \(R\ge1\), Section 7 retains the original \(w_R,\lambda_R,q_R\), full critical free-state covariance \(A_R\), and the established cap \(\rho_R\le1\). In genuine finite free boxes with growing observations, domain correlation comparison gives \(0\le A_{R,n}\le A_R\) entrywise. Testing quadratic forms on absolute values gives \(\|A_{R,n}\|\le\rho_R\). It does not require an entrywise-to-Loewner conversion.

Each fixed eight-tuple cumulant converges by finite free cylinder moments and the finite cumulant partition formula. For a finitely supported input and a finite output set, only finitely many such coordinates occur, so the finite norm inequality passes directly to the limit. Increasing the output set uses monotone convergence of the nonnegative squared coordinates. Density of finitely supported inputs gives a unique bounded extension with the actual limiting tensor entries. No full-HS estimate for the pure eighth tensor is presupposed.

This proves the four stated infinite-state operators at each fixed real \(R\), with the same \(272\rho_R^4\le272\) bound. It introduces no selected scale subsequence, box-dependent normalization, uniform-in-\(R\) free-box convergence rate, infinite current law, or interchange with a positive-time derivative. UF-15 and UF-16 pass.

## 10. Scope, source limits and final verdict

The manuscript properly leaves \(3\mid5\), \(4\mid4\), and \(5\mid3\) unproved. The two-input allocation does not pay factors lying wholly on one side of a different cut, and the one-input Gram proof cannot be relabelled into a multi-input Gram estimate. In particular, a pairing of the pure eighth tensor with arbitrary third- and fifth-index source tensors is not bounded by the available \(2\mid6\) frame.

No tenth source-energy theorem, mixed-field eighth frame, actual positive-time source-cube eighth bound or RF39 payment follows here. The original non-Gaussian conformal scaling-limit conjunction remains open. Development 58 appears only to identify that separate remaining obligation; this review gives no vote on the reviewer's own Development 58.

**PASS:** the exact frozen Development 60 package proves all four unbalanced frames with sharp constant \(272\rho^4\), including arbitrary signed tensor inputs, anisotropic rates, every labelled collision, zero couplings and the stated original fixed-real-\(R\) extension. No amendment is required within that scope. This is one new complete nonauthor vote on Development 60 only.

All combinatorics, legal decompositions, connectivity arguments, factors, signed-input bounds and limits in this review were checked by hand. Code was confined to text, path existence, UTF-8, JSON, line endings, byte counts and cryptographic/Git text identity, with Python only through uv run. No mathematical enumeration, matching search, connectivity program, matrix evaluation, cumulant calculation, symbolic computation, numerical test or proof-test helper ran.

Only the two assigned new review paths were written. The author pair, preceding reviews, old manuscripts, other units, root guides and human STATUS were unchanged. The AGENTS2 body was not read. I made no Git or remote mutation and infer neither old-backend termination nor complete unpublished-work recovery from this isolated review.

