# Six formal spins on a forest: any eight matching products bound the sixth cumulant

Unit Ising 3.3.3. Author: `new_unit_intake`. This is a new author candidate, not an independent review. The root assigned the general fixed-matching question and its intended source-tensor use. `transport_review` supplied the particular six-cycle obstruction to deriving it directly from the old NK majorant. The three-pair identity in Section 6 was obtained by both investigators before comparing formulas; it is recorded as overlapping author-side work, not independent review. The tree reduction, its two skeleton formulas, the any-eight argument and the displayed cycle computation below were developed here. No nonauthor review has yet been completed.

The general-graph candidate remains open in this packet. What is proved here is a sharp, stronger statement on arbitrary finite zero-field ferromagnetic **forests**, including repeated physical marks. One specified homogeneous cycle is also checked exactly. Neither statement supplies the missing estimate for the actual three-dimensional critical model.

## 1. Statement with formal positions

Let a finite free zero-field Ising model have a forest interaction graph and couplings `J_e>=0`. Take six formal positions `1,...,6`, with arbitrary physical marks `x_1,...,x_6`; different positions may have the same mark. Write `G_ij=<sigma_(x_i) sigma_(x_j)>`, and let `U_6` be their joint cumulant. Let `M_6` be the fifteen perfect matchings of the formal positions and `w_M=product_{ij in M} G_ij`.

For **every subset `A` of eight distinct formal matchings**, the following holds:

\[
0\le U_6\le 2\sum_{M\in A}w_M. \tag{FT1}
\]

In particular, for any prescribed perfect matching `M_0`, its eight disjoint matchings give

\[
|U_6|\le 2\sum_{M\cap M_0=\varnothing}w_M. \tag{FT2}
\]

The matchings in this formula are distinct as formal edge sets, even if repeated physical marks make some products numerically equal. The constant two is sharp in the class permitting repeated marks: for six copies of one spin, `U_6=16` and every `w_M=1`.

No classical sixth-cumulant sign theorem is required for this forest result; its sign follows from the formulas below. If the marked positions occupy two or more independent forest components, their joint cumulant is zero. The right side is nonnegative. We may therefore restrict to one tree.

## 2. Exact reduction to two six-leaf skeletons

For an edge write `t_e=tanh J_e in [0,1)`. Root a zero-field tree at one vertex. Its spin law has the exact representation by an independent symmetric root sign and independent edge signs `eta_e`, with `E eta_e=t_e`; a spin is the root sign times the edge signs on its root path. Consequently, for every even set of formal positions,

\[
\left\langle\prod_{i\in B}\sigma_{x_i}\right\rangle
=\prod_e t_e^{\,|B\cap T_e|\bmod2}, \tag{FT3}
\]

where `T_e` denotes the formal positions on either side of the edge cut, counting multiplicity. This follows directly by expanding the edge-sign product. Odd moments vanish. The formula extends continuously to `t_e=1`.

Attach one new pendant leaf to each of the six formal positions, even if several positions coincide physically. Giving each new edge reliability one makes its leaf spin exactly the original spin. Equivalently, first give the six edges finite couplings and pass their reliabilities to one; attaching a zero-field pendant leaf does not change the old marginal, and its conditional expectation is its reliability times the parent spin. No external field or source reweighting is introduced.

Remove all branches containing no labelled leaf. Contract every unlabelled degree-two vertex, replacing its two edge reliabilities by their product. The cut formula (FT3) proves this operation preserves every marked moment. Resolve each remaining vertex of degree at least four into a trivalent tree by inserting reliability-one edges. All new internal spins are constrained equal, so this too preserves every marked moment. With the terminal zero-length attachments retained when needed, the result is a trivalent unrooted tree with precisely six labelled leaves.

Such a tree has four internal vertices. Their induced connected graph is either a three-legged star or a path of length three: these are the only trees on four vertices with maximum degree at most three. Thus there are exactly two shapes: three cherries attached to a center, and a caterpillar with two end cherries and one leaf at each of its two middle vertices. All relabellings are allowed. Each has three internal edge reliabilities `a,b,c in [0,1]`.

Let `L` be the product of the six external leaf-edge reliabilities. Every term in the sixth-cumulant expansion, and every product `w_M`, contains every formal position exactly once across its moment factors. The pendant edge for that position therefore contributes once. Both sides of (FT1) have the common factor `L`, including when `L=0`; it suffices to establish the inequality after suppressing this factor. Suppression is an algebraic factorization, not division by a possibly zero number.

## 3. The balanced skeleton

Label the cherries `{1,2}`, `{3,4}`, `{5,6}`. The internal cuts have sizes two, two, two, with reliabilities `a,b,c`. After suppressing `L`, the even moment formula gives

\[
S_6=1,\qquad
\sum_{i<j}G_{ij}S_{\widehat{ij}}
=3+4(a^2b^2+a^2c^2+b^2c^2),
\]
\[
\sum_{M\in M_6}w_M
=1+2(a^2b^2+a^2c^2+b^2c^2)+8a^2b^2c^2. \tag{FT4}
\]

For the first sum, the three within-cherry pairs contribute one each and the four cross pairs for each pair of cherries contribute the corresponding squared product. For the matching sum, there is one matching consisting of the three cherries; six matchings have exactly one within-cherry edge, giving two of each displayed cross-square product; the remaining eight have no within-cherry edge and have product `a²b²c²`.

At zero field the exact cumulant expansion is

\[
U_6=S_6-\sum_{i<j}G_{ij}S_{\widehat{ij}}
       +2\sum_{M\in M_6}w_M.
\]

Substitution in (FT4) proves

\[
U_6=16a^2b^2c^2. \tag{FT5}
\]

For any matching, the number of edges crossing any of the three two-position cuts is zero or two. Since each reliability lies in `[0,1]`, every matching product is at least `a²b²c²`. Any eight matching products sum to at least `8a²b²c²`. This proves (FT1) on the balanced skeleton.

## 4. The caterpillar skeleton

The internal cuts, in order, can be labelled `{1,2}`, `{1,2,3}`, and `{5,6}`, with reliabilities `a,b,c`. After suppressing `L`, the leaf spins may equally be represented as the six formal variables `A,A,B,C,D,D` on a four-site chain `A--a--B--b--C--c--D`. Formula (FT3) gives

\[
S_6=b,\qquad
\sum_{i<j}G_{ij}S_{\widehat{ij}}
=b(3+4a^2+4c^2+4a^2c^2),
\]
\[
\sum_{M\in M_6}w_M
=b(1+2a^2+2c^2+4a^2c^2+6a^2b^2c^2). \tag{FT6}
\]

For the middle cut of size three, every perfect matching crosses either once or three times. There are exactly `3!=6` three-crossing matchings. The other nine have one crossing: their products are `b` once, `a²b` twice, `bc²` twice, and `a²bc²` four times. For the pair-times-complement sum, the two repeated pairs and the middle `BC` pair give `3b`; four pairs involving one end and its adjacent or next middle position give `4a²b`, four give `4bc²`, and the four opposite-end pairs give `4a²bc²`. This verifies both expansions without appealing to numerical evaluation.

The exact cumulant formula now yields

\[
U_6=4a^2bc^2(1+3b^2). \tag{FT7}
\]

For any matching with a single middle crossing, the other two cuts have at most two crossings each, so its product is at least `a²bc²`. For a three-crossing matching its product is at least `a²b³c²` (in fact equality holds). Any eight-element family contains at least two single-crossing matchings because there are only six three-crossing matchings in total. If it contains `n` single-crossing matchings, then `n>=2` and

\[
\sum_{M\in A}w_M
\ge a^2bc^2\{n+(8-n)b^2\}
\ge a^2bc^2(2+6b^2)=U_6/2. \tag{FT8}
\]

The second inequality is `(n-2)(1-b²)>=0`. It remains valid throughout `[0,1]^3`, including every boundary face, without division. This proves (FT1) for the other skeleton and finishes the forest proof, including repeated formal positions and all zero-coupling cases.

## 5. One actual cycle check and why the old majorant does not settle it

This is a separately specified finite-graph calculation, not a proof for arbitrary graphs. Take a homogeneous six-cycle with vertices `0,...,5`, `t=tanh J`, and reference matching `M_0={01,25,34}`. Write `D=sum_{M cap M_0=empty}w_M`. Its high-temperature partition polynomial is `Z=1+t^6`; the common product of hyperbolic cosines cancels from correlations. For cyclic distance `d`, `G_d=(t^d+t^(6-d))/Z`.

Enumerating the 64 edge subsets by parity boundary gives, exactly,

\[
Z^3U_6=24t^7+80t^9+24t^{11},
\]
\[
Z^3D=8t^5+12t^7+24t^9+12t^{11}+8t^{13},
\]
\[
Z^3(2D-U_6)=16t^5(1-t^4)^2\ge0. \tag{FT9}
\]

The derivation uses integer polynomial addition and multiplication and the exact zero-field labelled cumulant expansion. The complete saved program and its one saved raw standard output reproduce these identities. There is no numerical parameter sampling.

As `t` decreases to zero, `U_6/D` is asymptotic to `3t²`, while the old single-edge-avoiding majorant divided by `D` can diverge. The latter obstruction was supplied by `transport_review`: the two nearest-edge perfect matchings on the cycle are disjoint, so for every excluded single edge one of their weights `G_1³` remains; but `D` has order `t^5`. Thus the minimum of the twelve-term single-edge-avoiding sums is at least of order `t³`. This is an obstruction to a deduction from that loose majorant, not a counterexample to the fixed-matching claim. The actual cumulant cancels its lower-order terms.

## 6. General-graph identity and the exact unpaid step

For any zero-field spin law and a prescribed matching `M_0={A,B,C}`, let `Y_A=sigma_A`, and similarly for the other two two-spin observables. For a formal cross edge `e` between two distinct pairs of `M_0`, let `f_e` connect the two remaining formal positions of those two pairs; let `h_e` be the untouched third pair. Exact expansion gives

\[
2D-U_6=-\operatorname{cum}(Y_A,Y_B,Y_C)
 +\sum_{e\text{ crossing the original pairs}}G_e
       \{S_{f_e\cup h_e}-G_{f_e}G_{h_e}\}. \tag{FT10}
\]

There are twelve formal cross edges. To verify the coefficient, partition the fifteen matchings into `M_0` itself, six matchings sharing exactly one edge with it, and the eight disjoint matchings. Each of the six one-shared-edge products is counted twice in the cross sum. The three-pair cumulant is `S_6-sum_{h in M_0}G_h S_(complement h)+2w_(M_0)`. Substituting these two statements in (FT10) gives the six-spin cumulant expansion exactly. Repeated physical marks do not change these formal counts.

In a ferromagnet, the twelve braces in (FT10) are nonnegative by GKS. The three-bond cumulant does not, however, have an automatic nonpositive sign. For instance, at zero couplings on three independent spins, the three bond variables `sigma_a sigma_b`, `sigma_b sigma_c`, `sigma_c sigma_a` each have mean zero and pair moment zero, but product one; their third cumulant equals one. Therefore discarding the first term of (FT10) would be invalid even for a finite ferromagnet with repeated physical marks.

The upper bound `U_6<=2D` in the candidate general-graph result is exactly the assertion that this three-bond cumulant is bounded by the displayed twelve nonnegative covariance terms. Together with a separately established sixth-Ursell sign it would give the absolute bound. This packet does not establish that comparison. Nor does it supply a counterexample to a finite universal constant greater than two. The forest proof uses independent edge signs and a six-leaf skeleton; a graph with cycles has no such independent edge-sign representation. It cannot be transferred by conditioning on a spanning forest without changing the model, introducing fields or preserving an unproved comparison.

## 7. Source-tensor implications and source attribution

The motivation comes from peer336 TD20: after the exact thermal decomposition, the squared Hilbert–Schmidt norm of the original fourth-observation tensor is controlled up to an explicit chain budget if its positive thermal part is. A general-graph matching-exclusion bound with `M_0={source-source,ij,kl}` would be useful because the remaining diagrams have source-ended chains after contraction and multiplication by the observation pair factors. We do not replace that missing premise by the forest theorem. No actual three-dimensional critical current, Gaussian source average, positive-time remainder, fixed positive non-Gaussian amplitude or conformal property is bounded by the present result.

The existing own-unit NK2–NK5 already proves the original-law six-spin bound by twelve matchings avoiding one chosen edge; NK11–NK12 pays a squared sum of six-cycles. Those finite inputs and their repeated-position treatment retain their published credit. This note does not claim to improve them on general graphs. The current tree argument is self-contained in elementary edge independence and labelled cumulant expansion. The primary Sylvester sign theorem is mentioned in the read TD source, but is not a premise of the forest proof or the cycle identity. Direct access to its publisher PDF was blocked during this bounded search; an abstract or search snippet is not counted as reading its proof.

The companion source/reading ledger identifies the exact local NK and TD bodies, the ranges actually read, the bounded external lookup, and the author exchanges. Existing reviews cited by these bodies are not inherited as new review votes. The currently recoverable tool record confirms **two dependency failures before any mathematical check, two successful inline calculations, and one successful saved-checker execution**. A recovered earlier author text and a byte-identical earlier report are preserved in `recovered-history/`; the operation that generated that older report, and whether it was merely a save of an already counted calculation, have not been recovered. File existence and timestamps do not establish another execution. Therefore these are confirmed counts for the recovered record, not a claimed exact all-history total. No additional run is inferred from the duplicate report. The earlier author text was first read during final provenance reconciliation; it is a same-author predecessor, not an independent derivation or review. Prior SP artifacts and their zero-program counts are unchanged. No mathematical program was used as a substitute for the proofs in Sections 2–4.
