# Exact separator data for physical and independently augmented contact

Ising 3.3.1. Research date: 2026-10-07. Read-only baseline: `ebfb540c78310f8b4ed4da2ea20fb96508fa8633`. Original obligation investigated: O3. No original O1--O5 obligation is completed.

The tree-decomposition route controls a coarse bag trace. This continuation instead retains the original currents and derives exact composition across an arbitrary deterministic vertex separator. All four boundary parity vectors, three same-colour connectivity partitions and one nontransitive bipartite incidence relation suffice. A rectangular-avoidance transform then closes under gluing while storing substantially less than the entire incidence law. The construction permits a common source throughout both regions and the separator, including repeated marks. It is an exact finite representation, NOT an upper contact estimate or a new critical lower bound. No claim of priority is made for connectivity-state transfer as a general method.

A four-vertex path shows why the extra incidence relation is necessary. Even the boundary connectivity partitions of ALL fifteen nonempty subset sums of the four currents, together with every boundary parity and the full edgewise total current, fail to determine augmented contact. The same example also separates a probability-level disentangling inequality from a false samplewise inclusion under the naive shared-current coupling. Four distinct source marks can be attached without changing either conclusion.

[Signature checker](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_separator_contact_signature.py) | [Avoidance checker](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_separator_avoidance_kernel.py) | [Source record](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/separator-contact-signature.json) | [Self-review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-separator-contact-signature.md)

## 1. One original common-source probability space

Let H=(V_H,E_H) be a finite, free, zero-field pair Ising ferromagnet with finite K_e>=0. Remove no positive edge. A current n has raw weight

\[
 w_H(n)=\prod_{e\in E_H}K_e^{n_e}/n_e!,\qquad
 Z_H(A)=\sum_{\partial n=A}w_H(n),\qquad Z=Z_H(\varnothing).
 \tag{1}
\]

This is the current partition, not the spin partition: the latter is 2^{|V_H|}Z. Fix a nonzero source w_x>=0 and put M=sum_x w_x sigma_x, V=E_H M^2, and delta=(3V^2-E_H M^4)/(2V^2). For each of two independent ordered endpoint pairs use w_a w_b G_H(a,b)/V. Given a,b,c,d, sample four independent currents with

\[
 \partial n_1=a\triangle b,\quad
 \partial n_2=c\triangle d,\quad
 \partial n_3=\partial n_4=\varnothing.
 \tag{2}
\]

A notation such as a triangle b means the symmetric difference of the two singleton source sets. Marks are not removed when they cancel in (2). Define

\[
 P=\{a\leftrightarrow c\text{ in }\operatorname{supp}(n_1+n_2)\},
\]
\[
 A=\{C_{n_1+n_3}(a)\cap C_{n_2+n_4}(c)\ne\varnothing\}.
 \tag{3}
\]

The original physical contact probability is P(P)=delta; P(A)=Theta is the independently augmented contact probability. The finite switching/disentangling results give delta<=Theta at the level of these TWO MARGINAL PROBABILITIES. They do not assert P subset A in the coupling (2). Section 5 computes positive probabilities for both set differences in exactly that coupling.

After the G factors in the endpoint law cancel the sourced-current partitions, the full joint mass is

\[
 \boxed{\mathsf P_w(a,b,c,d;n_1,n_2,n_3,n_4)
 =\frac{w_aw_bw_cw_d}{V^2Z^4}\prod_{j=1}^4w_H(n_j)}
 \tag{4}
\]

on (2). Indeed sum_ab w_a w_b Z_H(a triangle b)=VZ, so the total unnormalized mass in (4) is (VZ)^2Z^2=V^2Z^4. Zero-correlation channels have zero raw weight; none is divided by zero. Formula (4) is useful because it permits source contraction before any estimate, with a SINGLE original denominator.

Only the finite definitions and the physical contact/marginal comparison are external inputs from Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3. No four-dimensional limit or reverse comparison is imported. The composition below is proved directly from (1).

## 2. Separator, source ownership and residual parity

Write H=L union R, where the edge sets are disjoint, the vertex intersection is a deterministic set S, and there is no edge from V_L minus S to V_R minus S. Both pieces contain all vertices of S, possibly isolated locally. An edge with both endpoints in S is assigned to EXACTLY one piece. Assign every physical source vertex to exactly one of the pieces containing it; for example assign all S vertices to L. This assignment changes no coefficient or interaction; it only avoids counting source occurrences twice.

Keep the four ordered occurrence labels 1,2,3,4, corresponding to a,b,c,d. For each endpoint tuple, let I_L,I_R be the occurrence labels whose physical vertices have the corresponding ownership. Their union is all four labels and they are disjoint. Repeated occurrences at the same site have the same owner. In piece X, set A_1^X equal to the parity set of its owned occurrences from {1,2}, A_2^X to that from {3,4}, and A_3^X=A_4^X=empty. Source cancellation is modulo two, but the observable weights and marks still occur separately.

For a local current n_j^X require

\[
 (\partial n_j^X\triangle A_j^X)\cap(V_X\setminus S)=\varnothing,
 \qquad \epsilon_j^X=(\partial n_j^X\triangle A_j^X)\cap S.
 \tag{5}
\]

Then a pair of local four-current records yields the prescribed global sources if and only if

\[
 \boxed{\epsilon_j^L=\epsilon_j^R\quad(j=1,2,3,4).}
 \tag{6}
\]

In fact boundary degrees add modulo two, and A_j=A_j^L triangle A_j^R. Equation (6) is precisely partial(n_j^L+n_j^R)=A_j on S; (5) supplies it off S. These residual sets need not individually have even cardinality. A piece owning one occurrence can require an odd residual set. In particular, a globally sourceless current need not restrict to sourceless currents on the pieces.

The raw current weight factors as w_H(n_j)=w_L(n_j^L)w_R(n_j^R), since the edge sets are disjoint. No factor 2^{|S|}, no magnetic pinning, and no fictitious independent free exterior appear in this current convention.

## 3. A sufficient finite connectivity signature

For each piece let its visible terminals be S together with its owned occurrence labels, each label attached at zero distance to its actual physical vertex. Separate labels attached to the same vertex are thereby in the same component. This formal-label convention avoids losing repeated marks. A local record keeps the following data.

* The four residual parity sets epsilon_j from (5).
* The terminal partitions pi_P, pi_R and pi_B induced respectively by the local supports of n_1+n_2, n_1+n_3 and n_2+n_4. Every visible terminal is present, even if isolated. Pi_P is required because physical contact is not union connectivity after adding all four currents.
* A bipartite relation I between the cells of pi_R and the cells of pi_B. The pair (U,W) belongs to I exactly when their FULL local red and blue components share a physical vertex anywhere in that piece, including its unobserved interior.

Only same-colour components containing a visible terminal are recorded. A component without any separator vertex or source mark cannot attach to a future same-colour root component; it may be discarded. An intersection with such an unmarked internal component does not allow a colour change in the definition of A.

### Composition rule

First match the four residual parities. For each of P,R,B SEPARATELY, identify the copies of each shared separator vertex and take the equivalence relation generated by the two local partitions. This is an ordinary same-colour join. Its classes are exactly the global visible component classes of that support.

Next map each local incidence pair through the red and blue joins and take their UNION. This relation must NOT be transitively closed, either by itself or together with the red/blue partitions. It records direct contact between one global red component and one global blue component, not paths that alternate through other components and colours.

Finally restrict to the terminals needed later. Drop any class containing none of them, and restrict I accordingly. If all interface ports are being removed, the four occurrence labels still remain visible. Read physical contact by asking whether labels 1 and 3 are in the same pi_P cell. Read augmented contact by asking whether the pi_R cell of label 1 and the pi_B cell of label 3 form an incidence pair.

**Lemma 1 (exact sewing).** This operation returns the global three partitions and the global direct red/blue incidence on all retained terminals. It is associative under further gluing, provided a port is forgotten only after all pieces incident to it have been included, and source marks needed in the final observable are retained.

**Proof.** A path in any one of the three global supports breaks into local path segments at S; it is therefore represented by the corresponding same-colour partition join. Conversely, each finite chain in that join is realized by concatenating local paths at their identical physical interface vertices. This proves the three connectivity claims.

If a global red and blue component share a vertex x, that vertex belongs to at least one piece. Their local red/blue components at x are active: a path from x to the appropriate global mark either reaches that mark inside the piece or first hits S. Thus both components contain a visible terminal, and their local incidence is recorded. Conversely, every recorded local incidence is a genuine common vertex and remains so after joining same-colour components. This proves both directions for the UNION rule. An inactive local component cannot escape without reaching S, so it cannot become globally rooted after being discarded. The same argument proves safe forgetting. Each composition equals the signature of the actual union graph; the order of valid compositions therefore does not change the answer. This proves associativity without an independence assumption about connectivity events. Square.

If a piece has s interface vertices and at most four occurrence labels, the number of possible signatures is bounded by

\[
 \boxed{2^{4s}\,\operatorname{Bell}(s+4)^3\,2^{(s+4)^2}}
 \tag{7}
\]

for a fixed allocation of the labels. There are at most 16 allocations to two pieces. This is a crude finite upper bound, not a minimal-state theorem. Component cells number at most s+4. Neither the number of interior vertices nor current multiplicities enter the alphabet, although they determine its weights. The growth in s is severe and no polynomial-time claim follows.

### A smaller closed avoidance kernel

The full distribution of the incidence relation is more information than needed for a single global rooted-contact query. It admits a closed exact transform. Let gamma retain the source allocation, four residual parities and the three partitions, but omit the incidence relation. For subsets U of its red cells and W of its blue cells, define the UNNORMALIZED weight

\[
 \mathcal A_X(\gamma;U,W)
 =\sum_{\text{local records with base }\gamma}
 \text{raw source/current weight}\,
 \mathbf1\{\mathcal I\cap(U\times W)=\varnothing\}.
 \tag{7a}
\]

Raw source/current weight is the product specified in Section 4. Empty U or W makes the indicator one, so the ordinary base-partition weight is already an entry of this same table.

Fix compatible local base partitions and their joined global partitions. Let f_R^X and f_B^X map each active local red or blue cell into the corresponding global cell, with a null value for a component discarded after forgetting. These maps depend ONLY on the same-colour partitions, not on incidence. Then

\[
 \boxed{\mathcal A_{L\cup R}(\gamma;U,W)
 =\sum_{\gamma_L,\gamma_R\leadsto\gamma}
 \mathcal A_L\bigl(\gamma_L;(f_R^L)^{-1}U,(f_B^L)^{-1}W\bigr)
 \mathcal A_R\bigl(\gamma_R;(f_R^R)^{-1}U,(f_B^R)^{-1}W\bigr).}
 \tag{7b}
\]

The summation includes the source-ownership allocations and the residual parity conditions. To prove (7b), the global selected red and blue components avoid one another exactly when the corresponding selected local components avoid in BOTH pieces, by Lemma 1. Their indicators therefore multiply on each pair of records. Raw current and source weights also multiply. Sum the two independent nonnegative local series before the outer finite sum. No independence of individual incidence entries, or of a boundary probability after dropping its conditioning, is used.

This table suffices to recover the two global observables: physical contact reads pi_P and the empty-rectangle weight; augmented avoidance reads the singleton red-root cell and singleton blue-root cell after the final join. At intermediate stages several local cells can map to one global rooted cell, which is why ALL subsets U,W, not only singleton entries, must be retained. Repeating (7b) is associative because every resulting entry equals its defining raw sum (7a).

For each base gamma there are at most 2^{c_R+c_B}<=4^{s+4} entries, rather than 2^{(s+4)^2} possible incidence relations. Thus for a fixed source allocation the stored scalar array has the bound

\[
 \boxed{2^{4s}\,\operatorname{Bell}(s+4)^3\,4^{s+4}.}
 \tag{7c}
\]

This is a storage bound for an exact observable-specific transform, not a claim that it determines the entire incidence distribution, or that it is minimal. Interface growth remains expensive. The improvement changes what must be propagated; it does not provide any sign for the contraction in (9).

## 4. Exact positive tensor and the remaining signed inequality

For piece X, allocation I_X and signature sigma, define T_X(I_X,sigma) as the sum of product_{i in I_X} w_{x_i} product_j w_X(n_j^X) over all owned endpoint placements and local currents producing that signature and satisfying (5). All terms are nonnegative. For fixed finite H, every sum is finite in mass since sum_n w_X(n)=exp(sum_e K_e); there is no current-count cutoff. The finite endpoint sum and nonnegative current sums can therefore be rearranged.

Let K be the contraction over all allocations and all signature pairs satisfying (6), with the deterministic connectivity composition of Section 3. A global endpoint/current record has exactly one pair of restrictions and one ownership allocation, and conversely compatible restrictions reconstruct exactly one global record. Consequently

\[
 \boxed{\mathcal K[1]=V^2Z^4,\qquad
 \mathcal K[\mathbf1_P]=V^2Z^4\delta,\qquad
 \mathcal K[\mathbf1_A]=V^2Z^4\Theta.}
 \tag{8}
\]

This uses the original source w and original denominator throughout. It covers overlapping source labels, sources on S, zero source entries, arbitrary finite couplings, multiple interface vertices, and pieces with any internal cycles. It is not a replacement by a tree, a field, or a zero-source restriction of each piece.

For a partially glued graph with ports retained, residual parities on a shared retained port are XORed. Only ports that become internal are constrained to have zero residual. This is the parity version of the safe-forgetting rule. Thus the same construction can be iterated along a valid graph decomposition, without assuming that currents become independent after their geometry alone is observed.

To prove a scale-independent common-source factor C by this approach, the actual unresolved inequality is

\[
 \boxed{\mathcal K[C\mathbf1_P-\mathbf1_A]\ge0.}          \tag{9}
\]

Equation (8) is NOT a proof of (9). Positive local weights do not imply a positive signed contraction. In fact individual compatible signatures with P=false,A=true give a negative integrand for every C. A successful proof must exploit relations between the weights of DIFFERENT signatures and the complete common-source sum, rather than checking this integrand pointwise. A more general vanishing modulus has the same remaining issue. The theorem supplies exact data for that question, not its answer.

## 5. Fifteen boundary partitions still lose contact

Use a path 0--1--2--3 and observe only the connector endpoints S={0,3}. The roots are 0 for red and 3 for blue; initially the source pairs are repeated 00|33. Consider these two exact integer four-current records (all unlisted counts are zero):

\[
 \begin{array}{c|ccc|ccc|c}
 &n_1(01)&n_1(12)&n_1(23)&n_2(01)&n_2(12)&n_2(23)& n_3,n_4\\\hline
 \mathsf N&2&0&2&0&2&0&0\\
 \mathsf Y&2&0&0&0&2&2&0
 \end{array}
 \tag{10}
\]

Every individual current is sourceless in both records. Edgewise total current equals two on every connector edge, also in both. For ANY nonempty subset of the four current indices, its boundary partition on {0,3} connects the two ports if and only if it contains both indices 1 and 2. Otherwise the two ports are disconnected. Thus all fifteen subset-sum boundary partitions, not only pi_P,pi_R,pi_B, agree exactly.

Nevertheless record N has red root component {0,1} and blue root component {3}, so A=false. Record Y has red component {0,1} and blue component {1,2,3}, so A=true. Their physical event P is true in both. The missing entry is the direct incidence between the rooted red and blue cells. In N the unmarked blue component {1,2} can relay an uncoloured union path, but it is not the blue rooted component. Closing the bipartite incidence graph transitively would wrongly turn that relay into contact.

The exact records have the same positive raw product weight K^6/(2!)^3 at every common K>0. More generally, require precisely these occupied current edges to be positive-even and all others zero; the two count-class events have equal raw weight (cosh K-1)^3 and the same conclusion. At K=log 2 this weight is 1/64. These are positive-probability events after the common current partition normalization. They are not exceptional zero-weight integer configurations.

Four distinct sources do not remove the defect of the compressed signature. Attach two different leaves a,b to 0 and two leaves c,d to 3. Put count one on both left leaf edges in n_1 and on both right leaf edges in n_2, leaving the connector as in (10), and n_3=n_4=0. Sources are now ab|cd; each record has the same total current and the same boundary partitions for every subset of currents on the two separator ports together with all four leaf marks. Physical contact is true in both; augmented contact differs. The graph is a finite nearest-neighbour cubic subgraph of maximum degree three. With all couplings K=log 2, the corresponding positive-even connector/odd-leaf class weights are both (1/4)^3(3/4)^4=81/16384. A common nonnegative source assigning positive weight to all four leaves gives both records positive mass in exactly the same ordered channel. This refutes only deterministic sufficiency of the reduced interface signature, not a source-AVERAGED Ising inequality.

### A probability comparison is not the naive event inclusion

On the three-edge connector in the repeated-root experiment, all four currents are independent vacuum currents. At K=log 2 each edge in each current is positive with probability 1-sech K=1/5, independently along the forest. Direct enumeration of the 2^{12} support choices in this actual coupling gives

\[
 \begin{array}{c|cc}
 &A=0&A=1\\\hline
 P=0&1660672/1953125&201328/1953125\\
 P=1&26368/1953125&64757/1953125
 \end{array}
 \tag{11}
\]

Both off-diagonal probabilities are strictly positive. The marginals remain

\[
 P(P)=729/15625,\qquad P(A)=53217/390625>P(P).
\]

They agree independently with the forest relay formula q=p^3 and Theta=q[1+3(1-p)] at p=tanh^2 K=9/25. Thus the usual marginal disentangling bound is intact. It cannot be justified by assuming physical contact survives when each source current is grouped with a different new vacuum current. The pendant-source version has the same connector joint law; nonconnector leaf decorations cannot bypass the connector or join the two ports.

Finally n_1=n_2=0,n_3(01)=n_3(12)=n_3(23)=2,n_4=0 gives P=false,A=true. Its positive raw weight proves that no integrand-level positivity in (9) is possible even on a forest, where an averaged bound is already proved. Common-source cancellation is a property of the full weighted sum, not of each interface cell.

## 6. Original critical scope and research decision

Every statement above applies to a genuine finite free cubic box at beta_c, with its own true source variance and all its edges retained. An interface may be a full lattice face. This does not by itself provide any estimate uniform in source scale or interface area. The exact signature alphabet grows with the interface, and its weights contain the original spatial dependence.

For the prescribed infinite free state, first fix a finite source and exhaust actual free boxes. The physical delta passes through finite spin moments. No whole-current convergence, weak-to-TV inference, or uniqueness on random punctured domains is required for the finite identities. An application to an independent augmented-contact limit would need its own limiting argument or a finite-volume uniform bound; neither is supplied here.

The previous largest-bag estimate deliberately forgets the incidence information retained here. This batch does not repair it by another optimized union bound. It identifies a finite exact interface observable and demonstrates that even all subset-union boundary partitions cannot replace it. The next substantive missing estimate is a source-preserving bound on the signed contraction (9), or a different lower bound for native spatial capacity. More finite nonviolations of a common-source factor would not prove it. No critical exponent, positive limiting fourth defect, full field limit or conformal covariance is claimed.

## 7. Executed evidence and maintenance

The checker is standalone and uses only Python's standard library. It independently sums spins and all integer-current multiplicities in zero/positive-even/odd classes, with rational exp(K). One-current source/support tables reconstructed by exact separator sewing agree with direct tables in every tested parity sector. These checks include nonempty induced sources rather than treating global vacuum currents as locally vacuum. Ordinary source-weighted OR convolutions independently give both physical contact and the augmented component law, and physical contact agrees with the spin fourth defect.

The geometry checker exhausts two-colour SUPPORT pairs rather than attempting to enumerate all four current tuples on the larger graphs. It compares the entire sewn retained partitions and incidence against direct component computation, independently of the current weights. Physical connectivity joins are the same elementary path concatenation with a single support; its event is checked independently by the two-current OR calculation. The full four-current tensor is justified by raw factorization in Sections 2--4, not by a claim of enumerating its enormous alphabet.

Five finite fixtures include a path, a square, two source-bearing triangles sharing an edge, a two-square ladder, and zero/isolated components. There are 60 global source-parity sectors, 144 independent spin/current partition comparisons, 755 ordered source channels, 19,520 exhaustive two-colour support sewing checks and 64 three-piece associativity tests with intermediate forgetting. A further 3044 ownership/residual-parity comparisons include 62 compatible odd residual cases. Source coefficients are nonuniform and may vanish; repeated endpoints occur in the full source sums. The path witness keeps all fifteen reduced partitions. Its joint-probability table uses an additional complete 4096-state support enumeration with exact rational weights. No floating tolerance or old verifier modification is used. A second checker explicitly constructs the complete rectangular-avoidance kernel for two paths forming an unequal-coupling square. Its two local sums each contain 625 four-current support tuples; an independent global sum contains 65,536. All 72 final avoidance-array entries agree exactly with the composition of 124 compatible base-partition pairs. Keeping only empty induced source sectors loses a strictly positive part of the partition mass. These numbers describe one full finite tensor replay, not arbitrary-interface enumeration.

Evidence is written finite derivation, self-review and separately implemented finite calculations, not independent-agent, external-referee or proof-assistant certification. Only Ising 3.3.1 files are writable. The preceding blocked publication is not retried or re-encoded in this batch; this is independent new work. Ordinary Git transport still fails local DNS. A full checkout and repository consistency run have not been obtained; central generated views are not claimed regenerated. Actual new publication and byte read-back are recorded separately after the corresponding operation.
