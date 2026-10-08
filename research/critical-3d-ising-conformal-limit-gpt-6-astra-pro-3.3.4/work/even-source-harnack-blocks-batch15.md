# Source Harnack on cycles and graphs joined at one vertex

2026-10-08 UTC, batch 15, author fusion15. This continues the exact finite-model question left open in [the batch-14 positive-field audit](even-source-harnack-audit-batch14.md). The full two-point source Harnack inequality is proved here for every finite cactus graph, with arbitrary finite nonnegative edge couplings and every marked source coincidence. A separate exhaustive integer certificate proves the same assertion on \(K_5\), \(K_{3,3}\), and the physical eight-vertex cube, for every choice of their couplings. The property is closed under joining graphs at one vertex, so these additional certified blocks can occur in arbitrarily large graphs. The general ferromagnetic-graph inequality, and its critical-lattice amplification, remain open.

This manuscript is an author result awaiting independent review. Its cycle and joining proofs are analytic; the three additional block claims depend on the complete finite integer certificates described in §5. None is a positive scale-uniform Binder estimate for the original cubic lattice.

## 1. Quantity, statement, and repeated marks

For a finite zero-field pair-interaction Ising model with \(J_e\ge0\), retain
\[
G_{uv}=E[\sigma_u\sigma_v],\qquad
Q(a,b,c,d)=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}
-E[\sigma_a\sigma_b\sigma_c\sigma_d].
\tag{HC1}
\]
Call a graph Harnack-valid when, for every coupling vector and every five marked labels,
\[
D_{x\to y}(b,c,d):=Q(y,b,c,d)-G_{xy}Q(x,b,c,d)\ge0.
\tag{HC2}
\]
All labels are observable insertions. A repeated spin cancels in the source set of a high-temperature expansion, but remains a repeated entry of the cumulant.

**Theorem.** The following finite graphs are Harnack-valid.

1. Every simple cycle, every edge, and every finite cactus graph.
2. \(K_5\), \(K_{3,3}\), and the eight-vertex nearest-neighbor cube, including arbitrary deletion of their edges by setting couplings to zero.
3. Every graph obtained by finitely many joins at one vertex from Harnack-valid graphs. In particular, cycles and the three blocks in item 2 may be mixed in an arbitrary finite tree of blocks.

The theorem concerns the graph actually carrying the Ising model. It supplies no comparison with a larger graph obtained by adding connections across different blocks.

First handle every coincidence without a graph restriction. The two-point GKS inequality, switching upper bound, and source-star lower bound give
\[
G_{uv}\ge G_{ux}G_{xv},\qquad
0\le Q(a,b,c,d)\le2G_{ab}G_{cd},\qquad
Q(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}.
\tag{HC3}
\]
The last two hold for any pairing or chosen center. Their marked conventions and finite proofs are already given in [scale-transfer.md, §§1–3](scale-transfer.md). They are the only imported inequalities used below.

If, for example, \(c=d=r\), then \(Q(z,b,r,r)=2G_{zr}G_{br}\), so HC2 is exactly GKS multiplied by \(2G_{br}\). If \(x=y\), the difference is zero. If \(x=b\), the required lower bound is
\[
Q(y,x,c,d)\ge2G_{xy}G_{xc}G_{xd}=G_{xy}Q(x,x,c,d),
\tag{HC4}
\]
which is the source-star bound centered at \(x\). If \(y=b\), the upper bound \(Q(x,y,c,d)\le2G_{xc}G_{yd}\), followed by \(G_{xy}G_{xc}\le G_{yc}\), proves HC2. These cases, after permuting \(b,c,d\), cover every failure of five-way distinctness. Thus the genuinely new case has five different sites.

## 2. Exact five-point cycle identities

In a zero-field path whose internal sites have no other attachments, summing those sites gives a two-terminal edge with high-temperature parameter equal to the product of the original \(\tanh J_e\)'s. More generally, an arbitrary zero-field graph attached through a single vertex contributes a spin-independent partition factor at that vertex and can be integrated out.

Five different marked sites on one cycle therefore reduce exactly to a five-cycle with parameters \(a,b,c,d,e\in[0,1)\) in cyclic order. Let its vertices be \(0,1,2,3,4\), with \(a\) on \(01\), \(b\) on \(12\), \(c\) on \(23\), \(d\) on \(34\), and \(e\) on \(40\). The normalized high-temperature partition sum is
\[
Z=1+abcde.
\tag{HC5}
\]
For an even source set \(S\), there are exactly two edge subsets of the cycle with boundary \(S\), and
\[
Z_S=\sum_{\partial F=S}\prod_{j\in F}t_j,\qquad
E\sigma_S=Z_S/Z .
\tag{HC6}
\]
Products of marked spins use the symmetric-difference source set. Substituting HC6 into HC1–HC2 gives the following two identities.

When the cyclic order is \((x,y,b_*,c_*,d_*)=(0,1,2,3,4)\),
\[
\boxed{
Z^3D_{0\to1}(2,3,4)
=2bc(1-a^2)(1-d^2e^2)(abe+cd).
}
\tag{HC7}
\]
Here \(b_*,c_*,d_*\) name sites; the unstarred \(b,c,d\) in the polynomial are edge parameters. When the cyclic order is \((x,b_*,y,c_*,d_*)=(0,1,2,3,4)\),
\[
\boxed{
\begin{aligned}
Z^3D_{0\to2}(1,3,4)=2c\{&
b(abe+cd)(1-a^2)(1-d^2e^2)\\
&+ad(de+abc)(1-b^2)(1-e^2)\}.
\end{aligned}}
\tag{HC8}
\]
Every factor is nonnegative. Rotating the cycle, reflecting its order, and permuting the three unmoved source labels covers all five-distinct-site configurations: the two moving sites are either adjacent in the five marked positions or have one intervening mark on a shortest marked arc. HC3–HC4 cover all other configurations. This proves the cycle assertion without numerical sampling.

For transparency, in the second identity the unfactored polynomial after division by \(2c\) splits into \(aeF_1+bcdF_2\), where \(A=a^2,B=b^2,D=d^2,E=e^2\) and
\[
\begin{aligned}
F_1&=ABDE-AB-BD+B-DE+D\\
&=B(1-A)(1-DE)+D(1-B)(1-E),\\
F_2&=ABE-AB+ADE-AE-DE+1\\
&=(1-A)(1-DE)+A(1-B)(1-E).
\end{aligned}
\tag{HC9}
\]
This is the elementary positive regrouping in HC8. The attached checker compares the entire integer-coefficient polynomial of HC7 and HC8 with the three-partition-sum expansion; it does not infer these formulas from a finite set of coupling values.

## 3. Joining at one vertex

Let \(H=H_1\cup H_2\), where the two graphs have disjoint edge sets and intersect only at \(v\). Let \(g_z=G_{zv}\) in the piece containing \(z\). Under the full zero-field model, the marginal on either piece is its standalone zero-field Ising law. Given \(\sigma_v\), the two pieces are independent. For an observable spin product in one piece, its conditional expectation is its ordinary expectation if its parity is even, and equals \(\sigma_v\) times its correlation with \(\sigma_v\) if its parity is odd. Therefore
\[
G_{zw}=g_zg_w\quad(z\in H_1,\ w\in H_2),
\tag{HC10}
\]
\[
Q(a,b,c,d)=
\begin{cases}
g_d Q_{H_1}(a,b,c,v),&a,b,c\in H_1,\ d\in H_2,\\
2g_ag_bg_cg_d,&a,b\in H_1,\ c,d\in H_2 .
\end{cases}
\tag{HC11}
\]
The formulas also hold with a marked site equal to \(v\), when it is assigned to either piece. They follow by substitution into HC1; no conditional-covariance ordering is required.

Assume both pieces are Harnack-valid. If \(x,y\in H_1\), count the number \(k\) of labels \(b,c,d\) lying in \(H_2\setminus\{v\}\). For \(k=0\), HC2 is the assertion on \(H_1\). For \(k=1\), the first line of HC11 factors out the same nonnegative \(g\), leaving HC2 on \(H_1\) with one source at \(v\). For \(k=2\) or 3, HC11 makes \(Q(z,b,c,d)\), \(z=x,y\), equal to \(g_z\) times the same nonnegative constant; then \(g_y\ge G_{xy}g_x\) is GKS on \(H_1\).

It remains to take \(x\in H_1\setminus\{v\}\), \(y\in H_2\setminus\{v\}\). Again let \(k\) count the three other labels in the second piece.

| \(k\) | Required comparison after common nonnegative factors are removed | Sufficient established comparison |
| --- | --- | --- |
| 0 | \(Q_{H_1}(v,b,c,d)\ge g_xQ_{H_1}(x,b,c,d)\) | HC2 on \(H_1\) |
| 1, with \(d\in H_2\) | \(2g_bg_c\ge g_xQ_{H_1}(x,b,c,v)\) | HC2 on \(H_1\), moving \(x\) to \(v\) |
| 2, with \(b\in H_1\) | \(Q_{H_2}(y,v,c,d)\ge2g_x^2g_yg_cg_d\) | HC2 on \(H_2\) gives the stronger right side without \(g_x^2\) |
| 3 | \(Q_{H_2}(y,b,c,d)\ge g_x^2g_yQ_{H_2}(v,b,c,d)\) | HC2 on \(H_2\) gives the stronger right side without \(g_x^2\) |

All displayed removals can be read as multiplication arguments, so zero factors require no division. Since \(0\le g_x\le1\), every row proves the desired inequality. Marks at \(v\) may be put into either row with the corresponding piece assignment; the repeated-mark result already covers \(x=v\) or \(y=v\) coincidences with other sources, and the same-piece proof covers \(x=v\) or \(y=v\) when the five labels are distinct. Thus the property is closed under the join.

An edge is Harnack-valid by HC3–HC4, since five different labels do not exist there. A finite connected cactus decomposes into edge or cycle blocks joined through articulation vertices. Repeated application proves item 1 of the theorem. Disconnected graphs cause no difficulty: four marked insertions not contained in one connected component have zero fourth cumulant, while \(G_{xy}=0\) for sites in different components. The remaining case lies in a single component.

## 4. An exact certificate method for other finite blocks

For any finite graph with \(m\) edges, let \(t_e=\tanh J_e\) and use the high-temperature sums HC6, now over all edge subsets. They obey \(Z_0>0\). Define
\[
\begin{aligned}
P_{x,y;b,c,d}(t):=Z_0^3D_{x\to y}
={}&Z_0(Z_{yb}Z_{cd}+Z_{yc}Z_{bd}+Z_{yd}Z_{bc}-Z_0Z_{ybcd})\\
&-Z_{xy}(Z_{xb}Z_{cd}+Z_{xc}Z_{bd}+Z_{xd}Z_{bc}-Z_0Z_{xbcd}).
\end{aligned}
\tag{HC12}
\]
Each exponent in this integer polynomial is at most three. Group its monomials by their exponent parity:
\[
P(t)=\sum_{p\in\{0,1\}^{E}}t^pH_p(s),\qquad s_e=t_e^2,
\tag{HC13}
\]
where every \(H_p\) is multi-affine. Write \(H_p(s)=\sum_q c_{p,q}s^q\), with \(p,q\) binary edge masks. Its vertex values are exact integers
\[
B_{p,A}:=H_p(\mathbf1_A)=\sum_{q\subseteq A}c_{p,q}.
\tag{HC14}
\]
Multi-affine interpolation gives the polynomial identity
\[
\boxed{
P(t)=\sum_{p,A}B_{p,A}\,t^p
\prod_{e\in A}t_e^2\prod_{e\notin A}(1-t_e^2).
}
\tag{HC15}
\]
Thus \(B_{p,A}\ge0\) for every pair \((p,A)\) is a finite exact certificate for HC2 at every ferromagnetic coupling vector. Zero polynomials \(H_p\) may be omitted, because all their coefficients in HC15 are zero. Neither approximate optimization nor a continuity extrapolation from sampled couplings is involved.

The graph-specific certificate is stronger than positivity of \(P\) on its physical cube: it demands the sign of each separate parity group. No assertion that this stronger property holds for every finite graph is made here.

## 5. Complete finite block certificates

The standard-library [integer checker](../check/even_source_harnack_blocks_batch15.py) enumerates the high-temperature edge subsets, forms HC12, groups by parity, and computes every sum HC14 using the subset zeta transform. It verifies that graph automorphisms preserve the entire edge set, partitions all configurations with different \(x,y\) and an unordered triple of other distinct marks into complete orbits, and checks a representative of each orbit. An automorphism permutes edge variables, so this orbit reduction preserves the assertion for arbitrary, unequal couplings. The other three source labels can be unordered because \(Q\) is symmetric in them. The universal coincidence proof in §1 completes all marked cases.

Actual exhaustive results are stored in the [certificate record](../check/even_source_harnack_blocks_batch15_result.json).

| Graph | Vertices / edges | Distinct-mark configurations | Orbits tested | Integer corner coefficients | Positive / zero / negative |
| --- | --- | --- | --- | --- | --- |
| \(K_5\) | 5 / 10 | 20 | 1 | 65,536 | 5,292 / 60,244 / 0 |
| \(K_{3,3}\) | 6 / 9 | 120 | 4 | 32,768 | 6,164 / 26,604 / 0 |
| cube | 8 / 12 | 1,120 | 30 | 3,932,160 | 908,348 / 3,023,812 / 0 |

Each representative record contains its labels, orbit size, exact coefficient counts, and SHA-256 of the complete ordered corner-coefficient stream. The script reconstructs that stream; it does not trust the saved digest or a stored success flag. Its only arithmetic is integers and exact fractions. The cycle identities are checked as full polynomial identities. A separate spin enumeration calibrates the high-temperature source sums on specified nonuniform rational models, so the source conventions do not rest only on the same polynomial code.

The \(K_5\) certificate proves HC2 for every finite zero-field model on at most five spins, by allowing missing edges and adding isolated vertices. Via the batch-14 pinning equivalence, it also proves the exact positive-field covariance inequality EH8 on every ferromagnetic model with at most four unpinned spins and arbitrary nonnegative fields. This is a finite-size extension of EH8, not its general proof.

The cube is the actual finite nearest-neighbor graph \(\{0,1\}^3\). The certificate includes uniform coupling \(\beta_c\), but does not include the external critical cubic environment. Its external influence cannot be represented by freely choosing only the twelve internal pair couplings.

Combining these three certificates with the analytic one-vertex joining result proves items 2–3 of the theorem. The computation certifies the stated finite blocks, whereas the joining argument has no bound on the number of blocks or the number of vertices in their union.

## 6. What the polynomial experiments do and do not supply

The direct high-temperature numerator in HC12 is not coefficientwise nonnegative. On the five-cycle in HC7, the coefficient of \(a^3b^2ce\) is exactly \(-2\). There are eight nonzero monomials in that numerator, four positive and four negative; the factors \((1-a^2)(1-d^2e^2)\) restore the positive physical expression. On \(K_5\), the corresponding numerator has 34,688 nonzero monomials, exactly 17,344 negative.

This refutes the proposed shortcut of proving HC2 by declaring each ordinary \(t\)-monomial contribution positive. It does not refute HC2, and does not refute a proof in integer-current variables or a differently grouped three-current representation. HC13–HC15 provide a concrete grouping that succeeds in the fully recorded finite examples.

For a general graph, proving all the integers HC14 nonnegative would prove HC2. This would require a graph-uniform combinatorial argument; checking more graphs does not establish one. In a three-replica expansion, setting a square variable to one merges the zero/two-occupation or one/three-occupation sectors of that edge. The resulting regrouped constraints do not automatically give a positive Gibbs model after arbitrary partial contraction. No such representation is claimed as a proof in this note.

The exact cycle factors and the joining lemma are the adopted analytic mechanism. The larger parity-group conjecture is retained only as a precisely testable continuation target. The batch-14 large floating-point scans were not repeated.

## 7. Normalized transport and a necklace with loops

Whenever the two denominators are positive, define the original two-current connection probability \(p_{ab\mid cd}=Q(a,b,c,d)/(2G_{ab}G_{cd})\). HC2 and \(G_{xb}\ge G_{xy}G_{yb}\) imply, on each valid graph,
\[
p_{yb\mid cd}\ge G_{xy}^{\,2}p_{xb\mid cd}.
\tag{HC16}
\]
This is exactly the normalization loss anticipated in the earlier audit.

Its limitation persists on graphs containing arbitrarily many genuine cycles. Take a chain of square cells sharing only opposite-corner junctions \(v_j\), with every original square edge having the same finite parameter \(t\in(0,1)\). Each cell has exact terminal correlation
\[
g=\frac{2t^2}{1+t^4}\in(0,1).
\tag{HC17}
\]
Summing the two other spins of each square gives an exact Ising chain on the junctions with edge parameter \(g\). For four ordered distinct junctions \(v_a,v_b,v_c,v_d\),
\[
Q(v_a,v_b,v_c,v_d)=2g^{\,b-a+2(c-b)+d-c},
\qquad
p_{v_av_b\mid v_cv_d}=g^{\,2(c-b)}.
\tag{HC18}
\]
Thus moving \(v_b\) one cell toward \(v_a\), keeping the labels distinct, multiplies \(Q\) by \(g\) and \(p\) by \(g^2\), while the full correlation between the old and new sites is \(g\). The constants in HC2 and HC16 remain sharp in this class with loops. The number of cells can grow without improving the exponentially decaying long-gap probability.

These squares can be drawn as nearest-neighbor plaquettes with junctions \(v_j=(j,j,0)\), but retaining just their edges changes the full lattice model. Taking every retained coupling to be \(\beta_c\) does not restore the missing ambient edges. HC18 is therefore a limitation of a finite-graph transport mechanism, not a counterexample to the original critical problem.

## 8. Source qualification and continuation

The frozen source checkpoint for this batch is main 46affa8c776e616f28826c13a76d91343ebafb77. I fully read the problem statement, ENTRY, the batch-14 EH audit and independent review, and the earlier scale-transfer proof. I also read the defect unit's fourth-monotone-response manuscript and its corresponding review, and the canonical fused-vector-response and junction-conditional-response manuscripts, at their fixed tree identities recorded in the batch source ledger. The latter two reviews were not read.

The thermal result concerns relative fourth-deficit loss on a softened, source-excluding shell, not a uniform critical-endpoint estimate for the positive correction in EH17. Its later appended contact/localization consequences have additional sources that were not reopened here and are not adopted as new premises. The fused-vector channel is a two-replica defect observable with coincident microscopic legs; its improved inverse-gap moments do not bound the present four separate spin insertions. The junction obstruction concerns conditional allocation/bond covariances, so it does not invalidate the ordinary-spin nonnegative-field GHS used in EH. These are relevance and scope judgments, not new independent reviews of their complete dependency chains.

The primary-literature screen reopened Camia–Jiang–Newman's [zero-field Ursell monotonicity statement and beginning of its current expansion](https://arxiv.org/html/2207.12247v2), Lebowitz's [1972 covariance-decay bounds](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_90.pdf), and the Gaussian-inequality section of Brydges–Fröhlich–Spencer's [1981 preprint](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_81_44/P_81_44_web.pdf). These screens did not yield the required positive-field refinement. Formula-poor OCR or abstract-only retrieval was not promoted into a new theorem. The new proofs HC5–HC15 use only finite high-temperature algebra, conditional independence, and the previously audited HC3.

The next substantive target is a graph-uniform proof or exact obstruction for the parity-group integers HC14, or a boundary interface with more than one common vertex that preserves a useful source-Harnack statement. A general Harnack theorem would still leave the macroscopic gain needed to compensate HC16. No two-dimensional RSW, Pfaffian boundary formula, continuum OPE, or unproved conformal identification is used here.
