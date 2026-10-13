# Vacuum-intersection moduli and exact parallel amplification

Author version v1; batch candidate 046. Mathematical contributors: root and peer032. Independent complete review is pending; no verdict, author reception or publication is recorded in advance.

## 1. Statement and unresolved question

Let \(\mathcal G=(V,E)\) be a finite graph, with distinct terminals \(a,c\), zero external field, free boundary and finite nonnegative dimensionless interactions \(J_e\). Parallel edges are initially separately labeled; no self-loops are needed. Take four independent sourceless random currents with the same interactions and put
\[
 r=G_{\mathcal G,J}(a,c),\quad
 A=\mathbf P^{\varnothing,\varnothing,\varnothing,\varnothing}
 \{\mathcal C_{n_1+n_2}(a)\cap\mathcal C_{n_3+n_4}(c)\ne\varnothing\}.
 \tag{VMA1}
\]
Every root cluster contains its root, even when isolated. All graph families below allow arbitrary finite size and degree. Define two classes: \(\mathfrak G\), all finite simple graphs with these terminal choices and interactions; and, for a fixed \(B>0\), \(\mathfrak G_B\), the subclass with \(0\le J_e\le B\). Zero edges can be removed, so the results also hold with strictly positive interactions on present edges.

**Theorem A (equivalence of uniform questions).** On either class, the following statements are equivalent:

1. There is a function \(\eta:(0,1)\to[0,\infty)\), with \(\eta(s)\to0\) as \(s\downarrow0\), such that \(A\le\eta(r)\) whenever \(r>0\).
2. There exists \(\varepsilon>0\) such that \(r\le\varepsilon\) implies \(A\le1/2\).
3. There exists a finite constant \(C\), independent of the graph, size, degree and assignment within the class, such that \(A\le Cr\).
4. There exist finite \(C_0\) and \(\theta>0\) such that \(A\le C_0r^\theta\).

For statement2 we may reduce the threshold to
\[
 0<\varepsilon\le\tfrac12
 \quad\hbox{on }\mathfrak G,\qquad
 0<\varepsilon\le\min\{\tfrac12,B\}
 \quad\hbox{on }\mathfrak G_B .
 \tag{VMA2}
\]
Then the explicit conclusion is
\[
 \boxed{A\le(4/\varepsilon)r.}
 \tag{VMA3}
\]
The constants in the bounded-interaction version may depend on \(B\). No estimate of a working threshold \(\varepsilon\), or proof that one exists, is asserted.

**Theorem B (amplification of an unbounded ratio).** Suppose a sequence in either class has \(r_k>0\) and \(A_k/r_k\to\infty\). A sequence of legitimate finite simple graphs can then be constructed in the same class, after discarding finitely many terms in the bounded-interaction case, for which
\[
 R_k\longrightarrow0,\qquad
 \widetilde A_k\ge1-e^{-1}>0 .
 \tag{VMA4}
\]
If \(A_k\to0\), the construction additionally has
\[
 \widetilde A_k\longrightarrow1-e^{-1}.
 \tag{VMA5}
\]
This is a conditional construction: no initial sequence with unbounded \(A_k/r_k\) is produced here.

The new content is the uniform-question reduction and the exact amplification, with simple-graph and bounded-interaction realization. The parallel-current identity underlying it already appears in [SPR041](series-parallel-current-reverse-modulus.md), within that paper's series-parallel setting. We reprove it for arbitrary blocks. No series-parallel property of their interiors is required. The result does not prove the general conjecture \(A\le1-(1-r)^4\), any finite linear constant, or a counterexample to either. It does not address arbitrary four-source laws or establish the original three-dimensional non-Gaussian conformal limit.

## 2. Currents, correlations and degenerate cases

For a current \(n\in\mathbb N^E\), let
\[
 w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\quad
 \partial n=\{x:\sum_{e\ni x}n_e\text{ is odd}\},\quad
 Z^D=\sum_{\partial n=D}w_J(n).
 \tag{VMA6}
\]
The convention \(0^0=1\) is used. A zero interaction cannot carry a positive current. The sourceless partition function satisfies \(1\le Z^\varnothing\le e^{\sum_eJ_e}<\infty\), and \(\mathbf P^\varnothing(n)=1_{\{\partial n=\varnothing\}}w_J(n)/Z^\varnothing\). A nonempty-source law is used only when its partition function is positive.

Expanding the finite zero-field Ising exponential and summing the spins gives
\[
 Z^\varnothing=2^{-|V|}Z_{\rm spin},\qquad
 r=\frac{Z^{ac}}{Z^\varnothing}\in[0,1).
 \tag{VMA7}
\]
Here \(ac=\{a,c\}\). Nonnegativity follows from current weights. The strict upper bound follows from the positive probability of spin configurations with \(\sigma_a\ne\sigma_c\), since every interaction is finite.

The positive-edge graph connects \(a,c\) if and only if \(Z^{ac}>0\). For the forward implication, put one unit on any simple positive-edge path and zero elsewhere. Conversely, in any current every support component contains an even number of its source vertices, so a current with precisely sources \(a,c\) connects them. Thus
\[
 r=0\ \Longrightarrow\ A=0 .
 \tag{VMA8}
\]
Indeed the two root clusters remain in disjoint components of the positive-edge graph, regardless of the number of current copies. This includes disconnected graphs and graphs separated only by zero edges.

At finite interactions \(A<1\): all four currents can simultaneously be zero, with probability \((Z^\varnothing)^{-4}>0\), leaving distinct singleton root clusters. In particular logarithms of \(1-A\) below are defined. If \(r>0\), then \(A>0\): put two units on every edge of a positive \(a\)-\(c\) path in one color and zero in the other colors. This is a sourceless current of positive weight whose support connects the terminals, and it gives a positive-probability intersection. No switching comparison is needed for this elementary positivity.

## 3. Exact parallel law for arbitrary two-terminal blocks

Let \(\mathcal G_i\), \(1\le i\le m\), be arbitrary finite two-terminal graphs. Identify all their \(a\) terminals and all their \(c\) terminals; otherwise their vertex sets are disjoint. All edges retain distinct labels. Write \(Z_i^\varnothing,Z_i^{ac},r_i,A_i\) for the quantities in each original block.

Restrict a full-graph sourceless current to one block. Every interior vertex must still have even current degree; the only possible sources are \(a,c\). Their parities agree by the handshaking identity. The block source is therefore either \(\varnothing\) or \(ac\), and the number of blocks of the latter kind must be even. Conversely any such compatible list of block currents is a full-graph sourceless current. Edge weights factor exactly. Therefore
\[
 Z^\varnothing=\Bigl(\prod_iZ_i^\varnothing\Bigr)d,\qquad
 Z^{ac}=\Bigl(\prod_iZ_i^\varnothing\Bigr)o,
 \tag{VMA9}
\]
where
\[
 d=\sum_{|I|\ {\rm even}}\prod_{i\in I}r_i
   =\frac{\prod_i(1+r_i)+\prod_i(1-r_i)}2\ge1,\qquad
 o=\sum_{|I|\ {\rm odd}}\prod_{i\in I}r_i .
 \tag{VMA10}
\]
No extra shared-vertex factor occurs in these current partition functions. The full correlation is \(R=o/d\).

For one sourceless current, the actual block-label law is
\[
 \mathbf P(I)=d^{-1}\prod_{i\in I}r_i,\qquad |I|\ {\rm even}.
 \tag{VMA11}
\]
Given a positive-mass label, all block currents are independent, with source \(ac\) on the labeled blocks and source \(\varnothing\) on the others. If \(r_i=0\), labels containing \(i\) have zero mass and no nonexistent normalized source law is introduced.

If any of the four current colors has a nonempty label, its support connects \(a,c\) in at least one block. The double-current group containing that color then connects \(a,c\), so its root cluster necessarily meets the other group's root cluster. Global disjointness therefore forces all four labels to be empty, an event of probability exactly \(d^{-4}\).

Conditioned on those empty labels, every block and color is independent with its original vacuum law. In this condition global disjointness is equivalent to disjointness in every block. One implication is immediate. For the reverse implication, local disjointness already excludes either double-current group crossing that block from \(a\) to \(c\). A global simple path from \(a\) to its first visit to \(c\) must stay inside a single block, because changing blocks requires a visit to one of the two shared terminals. Therefore neither group can gain a new terminal crossing by alternating blocks. Its global root-cluster restriction in each block is exactly the local root cluster. The common terminals cannot create an extra intersection either, since that would be a terminal crossing. This proves the equivalence.

Consequently the exact identity for arbitrary blocks is
\[
 \boxed{1-\widetilde A=d^{-4}\prod_{i=1}^m(1-A_i).}
 \tag{VMA12}
\]
Both nonempty source-label sectors and their denominator are retained. In particular \(\widetilde A\) is not computed by treating unconditioned vacuum blocks as independent.

For \(m\) identical blocks of correlation \(r\) and intersection probability \(A\), these formulas specialize to
\[
 d_m=\frac{(1+r)^m+(1-r)^m}{2},\qquad
 R_m=\tanh(m\,\operatorname{atanh}r),\qquad
 1-A_m=\frac{(1-A)^m}{d_m^4}.
 \tag{VMA13}
\]
The hyperbolic identity follows by dividing the odd/even expressions by \((1-r)^m\); it is valid also at \(r=0\). Since \(d_m\ge1\),
\[
 A_m\ge1-(1-A)^m.
 \tag{VMA14}
\]
This lower bound is used only after proving the complete normalized identity.

## 4. Simple-graph realization and interaction caps

Parallel copies of a simple block have distinct interior vertices. The only possible repeated edge after identifying the terminals is a direct edge \(ac\). Its copies can be merged exactly. More generally, merging parallel edges of interactions \(J_1,\ldots,J_m\) into one edge of interaction \(J_{\rm tot}=\sum_iJ_i\) preserves the distribution of the summed current, because for every \(N\ge0\)
\[
 \sum_{\substack{n_1+\cdots+n_m=N\\n_i\ge0}}
 \prod_i\frac{J_i^{n_i}}{n_i!}
 =\frac{(\sum_iJ_i)^N}{N!}.
 \tag{VMA15}
\]
The parity at each endpoint depends only on \(N\). Thus the pushforward of the normalized sourceless current law is exactly the sourceless law on the merged graph. This applies independently to all four colors. Connectivity and the root-cluster intersection event are unchanged, because a parallel connection is present precisely when its aggregate count is positive. The same summation also preserves \(Z^{ac}/Z^\varnothing\). No FK comparison or change of field is used.

The merged graph is simple and all its interactions remain finite. Hence VMA13 is realizable in \(\mathfrak G\), even when the original terminals are adjacent.

For the cap \(B\), let \(J_{\rm dir}\) be the original direct-edge interaction, if such an edge exists. Removing just that edge leaves a zero-field ferromagnetic correlation \(r_0\ge0\). Writing \(t=\tanh J_{\rm dir}\), the exact finite spin tilt gives
\[
 r=\frac{r_0+t}{1+tr_0}\ge t,\qquad
 J_{\rm dir}\le\operatorname{atanh}r .
 \tag{VMA16}
\]
The first inequality follows by subtracting \(t\), yielding \(r_0(1-t^2)/(1+tr_0)\ge0\). It remains valid if removal disconnects the terminals. For \(0\le r\le1/2\), integration of \(1/(1-s^2)\) gives
\[
 \operatorname{atanh}r\le2r .
 \tag{VMA17}
\]
Thus the only possibly increased interaction after taking \(m\) copies is bounded by
\[
 mJ_{\rm dir}\le m\operatorname{atanh}r\le2mr .
 \tag{VMA18}
\]
There is no replacement network or approximate wiring. In Section5 the chosen \(m\) makes this at most \(\varepsilon\le B\); in Section6 it tends to zero. Every other edge keeps its original interaction. This proves exactly the needed capped closure in those applications; it does not claim arbitrary parallel replication preserves the cap.

## 5. Proof of the uniform equivalences

Assume statement2 of Theorem A and reduce \(\varepsilon\) as in VMA2. If \(r=0\), VMA8 gives the conclusion. For \(0<r\le\varepsilon/4\), take
\[
 m=\left\lfloor\frac{\varepsilon}{2r}\right\rfloor .
 \tag{VMA19}
\]
The quantity inside the floor is at least two. Hence
\[
 m\ge\frac{\varepsilon}{4r},\qquad
 R_m\le m\operatorname{atanh}r\le2mr\le\varepsilon .
 \tag{VMA20}
\]
The first inequality uses \(\lfloor u\rfloor\ge u/2\) for \(u\ge2\); the second uses \(\tanh v\le v\) and VMA17. Merge any terminal parallel edges as in Section4. This is a graph in the original class; on \(\mathfrak G_B\), VMA18 is at most \(\varepsilon\le B\).

The assumed threshold therefore implies \(A_m\le1/2\). Combining it with VMA13 and \(d_m\ge1\) yields
\[
 (1-A)^m=d_m^4(1-A_m)\ge1-A_m\ge\tfrac12 .
 \tag{VMA21}
\]
Taking logarithms and using \(-\log(1-A)\ge A\) gives
\[
 mA\le m[-\log(1-A)]\le\log2,\qquad
 A\le\frac{4\log2}{\varepsilon}r
 \le\frac4\varepsilon r .
 \tag{VMA22}
\]
For \(r>\varepsilon/4\), simply use \(A\le1<(4/\varepsilon)r\). This proves statement3 with the explicit constant VMA3.

Statement1 implies statement2 because a function tending to zero is eventually at most \(1/2\); no monotonicity of \(\eta\) is needed. The zero case is already settled. Statement3 implies statement1 with \(\eta(r)=Cr\), and statement4 by taking \(\theta=1\). Statement4 implies statement1 because every positive power tends to zero. This completes all equivalences.

Equivalently, a graph-uniform implication “\(A\ge c\) forces \(r\ge f(c)>0\)” for every fixed \(c>0\) would already provide such a threshold, by taking \(c=1/2\) and a strictly smaller \(r\)-threshold. Conversely a uniform linear bound supplies \(f(c)=c/C\). Merely changing the requested modulus from linear to a positive power does not bypass the existence question on these full graph classes.

## 6. Exact amplification of any unbounded ratio sequence

Suppose \(A_k/r_k\to\infty\). Since \(A_k\le1\), necessarily \(r_k\to0\). The ratios are positive eventually, so \(A_k>0\), and we may set
\[
 m_k=\lceil1/A_k\rceil,\qquad
 1\le m_kA_k\le1+A_k,\qquad
 m_kr_k\le r_k/A_k+r_k\longrightarrow0 .
 \tag{VMA23}
\]
Use \(m_k\) identical parallel copies and merge any direct terminal edges. For all sufficiently large \(k\), VMA17 applies, and
\[
 R_k\le2m_kr_k\longrightarrow0,\qquad
 \widetilde A_k\ge1-(1-A_k)^{m_k}
 \ge1-e^{-m_kA_k}\ge1-e^{-1}.
 \tag{VMA24}
\]
The construction stays in \(\mathfrak G\). On \(\mathfrak G_B\), the merged direct interaction is at most \(2m_kr_k\to0\), so it stays within \(B\) for all sufficiently large \(k\); all other interactions are unchanged. This proves Theorem B's first assertion with the exact, fully normalized current laws.

If \(A_k\) does not tend to zero, a subsequence with a positive lower bound already violates any vanishing modulus before amplification. The uniform construction VMA23 still works and avoids choosing between cases.

If \(A_k\to0\), then \(m_kA_k\to1\) and \(m_kA_k^2\to0\), so
\[
 m_k\log(1-A_k)\longrightarrow-1 .
 \tag{VMA25}
\]
For example, the error bound
\(0\le-\log(1-u)-u=\int_0^u t/(1-t)\,dt\le u^2/[2(1-u)]\)
proves this directly. Also \(m_kr_k\to0\) implies \((1+r_k)^{m_k}\to1\) and \((1-r_k)^{m_k}\to1\): use \(\log(1+r)\le r\) and \(-\log(1-r)\le r/(1-r)\). Therefore
\[
 d_{m_k}\longrightarrow1,\qquad
 1-\widetilde A_k
   =d_{m_k}^{-4}(1-A_k)^{m_k}\longrightarrow e^{-1}.
 \tag{VMA26}
\]
This proves the exact limiting value VMA5. In particular all the odd-block normalization costs vanish in this conditional small-\(A_k\) amplification limit because \(m_kr_k\to0\), rather than because they were omitted.

## 7. Attribution, actual sources and limits of this reduction

The classical current expansion, parity handshaking and elementary multinomial identity are all proved at the precise finite scope needed above. No external new theorem is a premise. The direct own antecedent is [SPR041](series-parallel-current-reverse-modulus.md), 21,703 B /337 LF, blob **bc76ec3d01d0689bdb8b4fa58a651eb5efa188fd**, SHA256 **b7c95c49278054fbb354bde98b35da842c2147f48fc5a53a144593cf4a45f878**.

Peer032, an SPR041 coauthor, freshly read its LF1–160 and161–215 for this formation and recomputed the complete file identity. These ranges contain its finite current convention and the entire parallel-label/disjointness proof. They are a bounded fresh read, not a new full337 read or new source review. The earlier genuine SPR authorship/review reception remains earlier history. The general-block law is rederived here, so the new conclusion does not extend SPR's old review vote by assertion.

Root posed the general-vacuum comparison question, checked the threshold arithmetic, contributed the exact simple-graph merging route and confirmed the bounded-interaction control and scope. Peer032 derived the amplification/equivalence, supplied the arbitrary-block law and cap argument, and wrote this candidate. Both are contributors. An independent complete reviewer has not yet read and passed this object.

The conclusion is an equivalence, not either side of the unresolved alternative. It proves neither existence of a uniform linear constant nor existence of an unbounded ratio sequence. It does not establish the specific coefficient4 or envelope \(1-(1-r)^4\). The new graph class is not restricted to series-parallel interiors, but no general stochastic support or partition domination by same-interaction FK has been assumed.

Parallel replication can increase terminal degree without bound. Merging edges can change their values. Accordingly this proof makes no closure claim for a fixed degree bound, homogeneous assignments or the original \(\mathbb Z^3\) nearest-neighbor geometry. A geometry-specific modulus there is not ruled out or reduced by this construction. The theorem concerns four vacuum currents only; arbitrary four-endpoint source priors, physical FCS deletion/rung compensation, and a non-Gaussian response floor remain outside it.

Only hand mathematics was used; document tools serve text and byte identities, not enumeration, simulation or mathematical computation. No existing frozen source, peer unit or shared rule was modified. The original full three-dimensional critical nearest-neighbor non-Gaussian conformal scaling-limit problem remains **OPEN**.
