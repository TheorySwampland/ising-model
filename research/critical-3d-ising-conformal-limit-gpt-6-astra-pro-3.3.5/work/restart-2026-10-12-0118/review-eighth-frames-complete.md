# Independent review of all sharp eighth-cumulant frames

**Unit:** Ising 3.3.5. **Reviewed development:** 62. **Reviewer:** /root/higher_energy_oct12. **Date:** 2026-10-12 UTC.

**Verdict: PASS within the stated finite zero-field and fixed-real-scale scope. Mandatory corrections: 0. This record supplies one new complete nonauthor review vote for the exact frozen Development 62 author pair below.** The original positive-time criterion RF39 and the original non-Gaussian conformal scaling-limit problem remain OPEN.

## 1. Object, complete reading and independence

The reviewed author files are [eighth-frames-complete.md](eighth-frames-complete.md) and [eighth-frames-complete-source.json](eighth-frames-complete-source.json), exactly:

| File | UTF-8 bytes | LF | CR | SHA256 | Git blob SHA1 |
|---|---:|---:|---:|---|---|
| Main | 28007 | 446 | 0 | 4a1a91b113bfbdbe98fdad5040c527d85f6f6614219eedd081699719580a2dc6 | 081d3a4dff08ca2799a9763b1afcd66c5f98223d |
| Author source | 18352 | 321 | 0 | f4b0e6192a1a5e90ee781cbaa68b7fbb13611b31f1188bebcd56fce5664ba00e | 4b904f8c9b91adc297a793929f8225f061667a5f |

Both have a final LF. I read the main completely in LF ranges 1–225 and 226–446, and the source completely in ranges 1–170 and 171–321. The outputs were untruncated. I parsed the source JSON and matched its manuscript and all eight bound dependency/boundary files: nine identities in total. Reading only a title, summary or selected proof branch is not the basis of this vote.

I did not participate in the new Development 62 proof, its selected-pair classifications, the four-tuple weight, or its three/five polynomial Schur closure. I received the frozen pair only after its author's complete readback. I did not read the candidate while authoring Development 64; that author pair was frozen before this review began.

I am an author of the inherited SF57 input and a coauthor of the inherited AM59 input. Those roles are disclosed: this review creates no independent vote on either earlier object. Root's author-side contributions to Development 62 likewise give no independent vote here. The principal author's earlier reviews of SF57, AM59 and UF60 are not transferred to the present manuscript. This vote assesses the distinct new Development 62 argument and its explicit use of those frozen inputs.

## 2. Statement and dependency audit

The main theorem concerns the original finite observed covariance \(A\) of a zero-field ferromagnetic pair-Ising model, arbitrary nonnegative rates, and the complete ordered pure eighth tensor
\[
 \mathcal U=-\kappa_{8,0}(s^{\otimes8}),\qquad
 s_i=\sqrt{q_i}\sigma_i,\qquad \rho=\|A\|.
\]
It proves the new \(3\to5\), \(4\to4\), and \(5\to3\) operator bounds \(272\rho^4\). Its \(1\to7\), \(2\to6\), \(6\to2\), and \(7\to1\) bounds are explicitly inherited from UF60. The theorem is on full signed ordered-tuple Hilbert spaces. It neither inserts a physical source into an adapted experiment nor restricts inputs to product arrays. Only rate-zero coordinates are removed; no source-active restriction is required.

I checked the exact eighth cut by substituting \(m=3\) in physical marked-root AM-17. With source \(x\), root \(a\), distinguished label \(b\), and five remaining occurrence labels \(S\), odd subsets of sizes five, one and three give respectively
\[
 2A_{xa}Q_{bS},\qquad
 2\sum_{z\in S}A_{bz}Q_{xa,S\setminus z},\qquad
 2\sum_{|T|=3}P_{bT}P_{xa,S\setminus T}.
\]
These are exactly one plus five AQ terms and ten PP terms. Scaling gives one square-root rate for each occurrence. No rate derivative or posterior-field inequality is used.

I reread AM main LF 205–250 for this substitution. The same complete 341-LF AM main had just been read and manually checked in the preceding Development 64 work. I also reread SF main LF 80–150, 170–235 and 366–448. Its selected fourth matching and structured sixth inequality at SF-11–12 agree with FC-3, including zero channels and repetitions. The complete SF main/source had earlier been read during my authorship; that history is not represented as an independent review.

For the four adopted eighth cases I newly read all 319 LF of [UF60](eighth-frames-unbalanced.md). Section 7 below records that input check. UF's source record was identity-checked here; I do not claim a new complete body read of that source record or a separate UF review vote.

## 3. Selected-pair expansion and the balanced cut

### 3.1. The four sixth branches are legal

FC-5 follows from four separate allowed fourth matchings in FC-3. In order, they are \((ab)(cd)\), \((vw)(cd)\), \((vw)(bd)\), and \((vw)(bc)\). They yield
\[
 Q_{vwabcd}\le4A_{vw}
 [A_{ab}A_{cd}+A_{ab}A_{cd}+A_{ac}A_{bd}+A_{ad}A_{bc}].
\]
The first two equal products remain two branches. A selected pair \(v,w\) may be prescribed because SF-12 permits choosing source and root among all six occurrences. This does not assert a bound by an arbitrary prescribed matching of all six labels. Every subsequent use obeys FC-5's actual four-branch form.

A leading \(2AQ\) therefore produces four coefficient-eight branches; a leading \(2PP\) produces one after choosing both fourth matchings. The total coefficient mass is \(8(6\cdot4+10)=272\), checked by hand.

### 3.2. Every balanced branch has the required open paths

For the input \(u_xu_yB_{pq}\), with \(Au\le ru\), \(Bu\le\beta u\), the root choice \(x,p,y\) gives exactly the five families below.

| Family | Branch count | Complete contraction apart from coefficient eight |
|---|---:|---|
| \(A_{xp}Q_{yqO}\) | 4 | \((Au)_a(ABA u)_bA_{cd}\), its stated duplicate and output permutations |
| \(A_{yq}Q_{xpO}\) | 4 | The same forms after \(x\leftrightarrow y,\ p\leftrightarrow q\) |
| \(A_{yz}Q_{xpq,O\setminus z}\) | 16 | \((Au)_z(ABA u)_aA_{bc}\) and output permutations |
| PP, \(q\notin T\) | 4 | \((Au)_a(ABA u)_dA_{bc}\) |
| PP, \(q\in T\) | 6 | \((Au)_c(ABA u)_dA_{ab}\) |

For example, the first row has the actual product \(A_{xp}A_{ya}A_{qb}A_{cd}\). Summing \(x,p,q\) against \(u_xB_{pq}\) gives \((ABA u)_b\); summing \(y\) gives \((Au)_a\). In the last row the actual fourth factors permit \((yq)(ab)\) and \((xc)(pd)\); symmetry of \(B\) makes the path through \(y,q,p,d\) another \(ABA u\). Every selected matching was checked against its actual factor labels.

The \(B\) edge always lies on one path from a \(u\) endpoint to an output. The other \(u\) endpoint has one \(A\) edge to an output, and the remaining two outputs have one \(A\) edge. There is no path joining the two \(u\) endpoints, closed covariance component, leftover output \(ABA\), or unpaired internal sum. Successive entrywise nonnegative matrix actions give \(ABA u\le\beta r^2u\) without commutation. Each of the 34 branches is at most \(\beta r^3u_au_bA_{cd}\), with an output permutation.

### 3.3. The two factors six cancel exactly

Averaging \(u_au_bA_{cd}\) over the 24 labelled output permutations gives \(S_A^{(4)}/6\): each unordered \(A\) pair occurs four times. The equality retains labelled multiplicities on diagonal physical tuples.

The full input \(S_B^{(4)}\) has six monomials. Kernel symmetry makes their complete input sums equal, so its contraction is \(6L_B\). Therefore
\[
 \mathcal U_{4\to4}S_B^{(4)}
 \le272\beta r^3S_A^{(4)},\qquad
 \mathcal U_{4\to4}S_A^{(4)}
 \le272r^4S_A^{(4)}.
\]
No extra factor six remains. The resulting positive-weight quadratic-form proof applies to the full symmetric matrix and arbitrary signed inputs. It does not assume that this eighth flattening is PSD.

## 4. The rectangular three/five closure

### 4.1. Forward direction: three input terms and fifteen output monomials

For \(u_xB_{pq}\), choosing \(p,x,q\) gives FC-16. Its AQ families have \(1\cdot4\) and \(5\cdot4\) branches, and its PP family has ten. Each branch has the path \(u_x,A_{xp},B_{pq},A_{qa}\) and two covariances among the four other outputs. Its sum is \((ABA u)_aA_{bc}A_{de}\le\beta r^2u_aA_{bc}A_{de}\).

The complete \(S_B^{(3)}\) input supplies three equal sums. The output average has fifteen monomials: five singleton choices and three pairings of the other four labels. Each occurs eight times in the 120 permutations. The ratio \(3/15\) therefore gives
\[
 \mathcal U_{3\to5}S_B^{(3)}
 \le\frac{272}{5}\beta r^2W_5.
\]
This forward bound holds for every symmetric entrywise nonnegative \(B\) with \(Bu\le\beta u\), permitting the later polynomial choice.

### 4.2. Reverse direction: the complete 28 plus 6 split

For \(u_xA_{pq}A_{hk}\), the AQ table has one, two and three top-level terms. The first twelve branches each have a five-edge path from the \(u\) endpoint to an output, plus one output covariance. They give \((A^5u)_aA_{bc}\).

For each of the last three AQ terms, FC-19 gives two copies of that type and two split-path terms. I verified all four sums:
\[
 (A^5u)_zA_{bc},\quad (A^5u)_zA_{bc},\quad
 (A^3u)_b(A^3)_{zc},\quad (A^3u)_c(A^3)_{zb}.
\]
The third branch has paths \(x,h,k,b\) and \(z,q,p,c\). The original input factors \(A_{hk}\) and \(A_{pq}\) remain on those paths. The AQ total is eighteen \(A^5u\,A\) branches and six \(A^3u\,A^3\) branches.

The ten PP terms contain zero, one or two of \(h,k\) in \(T\), with counts \(1,6,3\). Their matching templates produce paths \(x,h,k,p,q,a\), \(x,p,q,h,k,c\), and \(x,p,q,h,k,a\), each with an output \(A\) pair. All ten add to the first class. Thus the complete count is 28 branches bounded by \(r^5uA\), and six by \(r^3uA^3\).

The six output matrices \(A^3\) are retained. An entrywise \(A^3\le r^2A\) is not inferred from the covariance norm. The full \(W_5\) input gives fifteen equal sums, while output averaging gives \(S_A^{(3)}/3\) or \(S_{A^3}^{(3)}/3\). Including coefficient eight yields exactly
\[
 \mathcal U_{5\to3}W_5
 \le1120r^5S_A^{(3)}+240r^3S_{A^3}^{(3)},
\]
since \(15\cdot8\cdot28/3=1120\) and \(15\cdot8\cdot6/3=240\).

### 4.3. The polynomial closes both sides with the sharp constant

The selected matrix
\[
 L=\frac{14}{17}A+\frac{3}{17r^2}A^3
\]
is symmetric and entrywise nonnegative, with \(Lu\le ru\). Its coefficients are exactly \(1120/1360=14/17\) and \(240/1360=3/17\). The reverse bound is \(1360r^5S_L^{(3)}\), while the forward bound with \(B=L\) is \((272/5)r^3W_5\).

For \(M=\mathcal U_{3\to5}\), \(v=S_L^{(3)}>0\), \(w=W_5>0\), these are \(Mv\le aw\) and \(M^{\mathsf T}w\le bv\), with \(a=(272/5)r^3\), \(b=1360r^5\). Weighted Cauchy–Schwarz gives \(\|Mf\|^2\le ab\|f\|^2\) for every signed or complex input. As \(ab=272^2r^8\), both rectangular norms are at most \(272r^4\). This is a direct two-sided Schur argument, with no interpolation premise.

## 5. Components, collisions, zero cases and optimality

The components are those of the full physical graph, including hidden spins. Different positive-coupling components are independent; a joint cumulant involving more than one is zero. Thus a mixed-component tuple is a zero row or column, and a nonzero matrix entry has all eight occurrences in one physical component.

After removing rate-zero coordinates, every \(A_{ij}\) inside an observed physical component is positive: a positive-coupling path gives a positive current weight for the two-point function, and \(A_{ii}=q_i>0\). The resolvent vector \(u\) is positive. The weights \(S_A^{(4)}\), \(W_5\), \(S_L^{(3)}\) are positive on every nonzero block. Assigning a positive value to a zero formula weight on a zero row or column changes no nonzero matrix product and safely extends the Schur test.

The symmetric argument bounds the absolute quadratic form; the rectangular argument bounds the complete output norm. They justify the full signed spaces and complexification without treating nonnegative entries as a PSD cumulant matrix.

All templates use occurrence labels. Independent dummy indices may coincide physically without removing a rate factor, merging sums or changing a labelled permutation count. Covariances can become \(A_{ii}\), but the matrix-product identities remain exact. Zero couplings require no division by a covariance.

The numerical bound holds for each \(r>\rho\); taking \(r\downarrow\rho\) requires no convergence of weights. Nonempty effective coordinates imply \(\rho>0\) because \(q_i>0\); otherwise all tensors are zero. The one-spin values \(P=2q^2\), \(Q=16q^3\), \(\mathcal U=272q^4\) give equality in every one-by-one flattening. Sharpness is in the finite class, with no assertion of saturation on the critical lattice.

## 6. Fixed real \(R\): the actual complete tensor and original rates

At each fixed real \(R\ge1\), the proof retains the original infinite critical free-state covariance \(G\), \(w_R\), \(\lambda_R=(G*w_R)_0\), and \(q_R=w_R/\lambda_R\). The inherited calibration gives \(\rho_R\le1\). I checked the complete SF-36–39 interface; its original calibration proof had also just been read in Development 64. No box, window or source dependent replacement of \(\lambda_R\) is introduced.

For genuine free boxes and growing observation sets, covariance comparison is entrywise. Absolute vectors correctly turn \(0\le A_{R,n}\le A_R\) into \(\|A_{R,n}\|\le\rho_R\), without asserting a PSD difference. All finite eighth operators have the same bound \(272\rho_R^4\).

Every fixed eighth entry converges through free-cylinder moments and the finite moment-partition identity, including repeats. A finite-support input and finite output set involve only finitely many entries, so their operator inequality passes directly. Increasing the output set uses monotone convergence of squared coordinates to obtain a full \(\ell^2\) output. Density uniquely extends the linear map, and coordinate tests identify all its entries with the actual full free-state cumulant.

This proves the complete operators and their transposed identities at every fixed real scale. It assumes no eight-index HS bound or current-law limit, proves no uniform-in-\(R\) convergence rate, exchanges no time derivative with volume limits, and chooses no scale subsequence. These boundaries agree with FC-30–31.

## 7. The four inherited UF60 cuts

I read all UF60 main as an input check. The two-input cut places one input in each factor of every AQ or PP term. The inherited \(Q_{1|5}\) and \(P_{1|3}\) norms give \(6\cdot2\cdot16+10\cdot2\cdot4=272\), with the stated powers of \(\rho\). Transposition gives the six-input case.

For the one-input Gram argument, the connected block-incidence graph has exactly two odd endpoints and hence an Euler trail. Pairing occurrence edges along its passages selects a legal matching in each \(P\) block. The nine edge labels from one endpoint through seven internal labels to the other yield eight covariance factors, summing to \((A^8)_{ij}\). This remains valid at physical collisions.

The PP/PP case connects its four blocks by the \(a,b\) edges and the intersection of two three-subsets of a five-set. In AQ/PP the only potentially separated residual pair is \(\{i,r\}\); the chosen sixth decomposition avoids it in all four branches without changing coefficients. These cover the mixed products.

The AQ/AQ table has multiplicities \(1,5,5,5,20\). Every marked triple lies in its actual residual sixth factor and gives the four listed edges. Both remaining quartets contain at least two of \(e,f,g\), so they intersect. No row has a common fixed edge between colors. The rowwise endpoint and incidence arguments exclude a four-edge alternating cycle and a fixed path from \(i\) to \(j\). I checked these cases by hand, without an enumeration program.

The coefficient mass is \(272^2\), independently of branch-specific matching choices. The entrywise Gram bound \(\Gamma_{ij}\le272^2(A^8)_{ij}\), followed by absolute vectors, proves the one-input case; transposition gives the seven-input case. This supports adopting the four frozen UF cases. It is not a new standalone UF review or vote and does not expand UF's historical claim to the later three FC62 cuts.

## 8. Limits of the verdict and process

The author source correctly distinguishes new and inherited cuts, full prior reads and targeted rereads, authorship and earlier review roles. Its experiment, source and variance boundaries agree with the main. All nine embedded bindings match. I found no mandatory mathematical correction or scope repair in either author file.

The result gives the full signed three/five pairing at zero field. It proves no one-source tenth-energy theorem, general even-order energy recurrence, positive-time posterior bound, or actual-law source-cube fee RF39. Its weights are deterministic proof weights, not another source, root law, clock or density. Neither Development 61 nor the reviewer's Development 64 is needed for this proof.

All mathematics was checked by hand. Code was confined to text, paths, UTF-8/JSON, byte and LF/CR counts, and SHA256/Git-blob comparisons. No program enumerated branches, selected matchings, checked connectivity, evaluated matrices or cumulants, or verified a mathematical inequality. No new complete external-paper read is claimed.

Only this new review and its authorized source record were written. The author pair, frozen Development 64 pair, older files, other units, root guides and human STATUS are unchanged. AGENTS2 body was not read; no Git or remote mutation was made. Root's remote absence check is attributed to root. Old backend termination and complete unpublished-work recovery remain UNKNOWN.

The zero-vote author-freeze history remains intact. This separate exact-object PASS supplies one complete new nonauthor vote after full reading and manual verification. It supplies no vote on another development and no claim that the original research problem is solved.
