# Four-current allocation requires compensation across total currents

Date: 2026-10-06. This note records a limitation of the proposed four-color switching proof of the same-positive-source transfer inequality. The limitation is exact: no universal comparison constant is valid separately on every fixed total-current fiber, even after the complete original source average is performed on that fiber. It does not refute a comparison after all total currents are summed.

## Experiment and normalization

Let \(H=(V,E)\) be a finite zero-field pair ferromagnet, with current weight

\[
\mathsf w(n)=\prod_{e\in E}\frac{K_e^{n_e}}{n_e!},\qquad
Z=\sum_{\partial n=\varnothing}\mathsf w(n).
\]

For one nonnegative source \(h\not\equiv0\), let \(M_h=\sum_xh_x\sigma_x\), \(v=\mathbb E M_h^2\), and \(\delta=-\kappa_4(M_h)/(2v^2)\). Four independent current colors have respective boundaries \(a\triangle b,\varnothing,c\triangle d,\varnothing\). Define

\[
E_A=\{C_{n_1+n_2}(a)\cap C_{n_3+n_4}(c)\ne\varnothing\},
\qquad
E_N=\{a\leftrightarrow c\text{ in }n_1+n_3\}.
\tag{1}
\]

Marks remain present when a source pair repeats. Write

\[
\mathcal T_E(h)=
\sum_{a,b,c,d}h_ah_bh_ch_d
\sum_{\substack{\partial n_1=a\triangle b,\ \partial n_3=c\triangle d\\
\partial n_2=\partial n_4=\varnothing}}
\prod_{j=1}^4\mathsf w(n_j)\,\mathbf1_E.
\tag{2}
\]

With the original endpoint distribution \(h_ah_bG_{ab}/v\),

\[
\mathcal T_A=Z^4v^2 A,\qquad
\mathcal T_N=Z^4v^2\delta.
\tag{3}
\]

For the second identity the two auxiliary sourceless currents contribute \(Z^2\), and ordinary two-current switching identifies the remaining native meeting mass with \(Z^2v^2\delta\). Thus adding the auxiliary colors to the denominator introduces no change to the physical quantity.

## A fixed-total obstruction

Take a tree with backbone \(x_0,\ldots,x_L\), and attach two distinct leaves \(a,b\) to \(x_0\) and two distinct leaves \(c,d\) to \(x_L\). Fix the total current \(m=n_1+n_2+n_3+n_4\) to have multiplicity two on each backbone edge and multiplicity one on the four leaf edges. Distinguish the two links of each doubled edge. Then

\[
\partial m=\{a,b,c,d\}.
\tag{4}
\]

Fix \(a\) as a color-1 source and consider the three unordered source pairings. In the aligned channel \(ab\mid cd\), the two leaves at \(x_0\) both have color 1, and the two at \(x_L\) both have color 3. On every backbone cut, each color must have even crossing parity. The two links on a backbone edge must therefore have the same color. There are \(4^L\) allocations, represented by color strings of length \(L\).

The marked color-\(\{1,2\}\) component covers the prefix before the first color from \(\{3,4\}\), and the marked color-\(\{3,4\}\) component covers the suffix after the last color from \(\{1,2\}\). They intersect if and only if the group string is a prefix from \(\{1,2\}\) followed by a suffix from \(\{3,4\}\). There are \(L+1\) possible splitting vertices and \(2^L\) choices of the individual colors. Native meeting occurs if and only if every backbone edge has color 1 or 3. Consequently

\[
\#E_A(ab\mid cd)=(L+1)2^L,\qquad
\#E_N(ab\mid cd)=2^L.
\tag{5}
\]

In either crossing channel \(ac\mid bd\) or \(ad\mid bc\), the leaf edges at each end have colors 1 and 3. Cut parity forces every backbone edge to contain one link of color 1 and one of color 3. Each edge allows two distinguishable-link allocations, and every allocation satisfies both events. Thus

\[
\begin{array}{c|cc}
\text{Channel}&\#E_A&\#E_N\\ \hline
ab\mid cd&(L+1)2^L&2^L\\
ac\mid bd&2^L&2^L\\
ad\mid bc&2^L&2^L
\end{array}
\tag{6}
\]

In particular,

\[
\boxed{\frac{\sum_{\text{three channels}}\#E_A}
{\sum_{\text{three channels}}\#E_N}=\frac{L+3}{3}.}
\tag{7}
\]

The events concern full supports, and (5) explicitly allows native connection through alternating source-free components of colors 1 and 3. Replacing that native event by direct intersection of the individual colored source components would be a different, smaller denominator.

## Original weight and the complete source average on this fiber

Every distinguishable-link coloring has the common factor \(\mathsf w(m)\): the number of colorings realizing a split \(n_1,\ldots,n_4\) is \(\prod_e m_e!/\prod_j n_j(e)!\). Hence their common-factor sum reproduces exactly \(\prod_j\mathsf w(n_j)\), with no multiplicity truncation.

For uniform coupling \(K>0\),

\[
\mathsf w(m)=2^{-L}K^{2L+4}.
\tag{8}
\]

Thus the three-channel masses are respectively \((L+3)K^{2L+4}\) and \(3K^{2L+4}\). Arbitrary positive backbone and tail couplings only change the common factor.

More strongly, (4) implies that every source quadruple contributing to the original sum (2) at this same total \(m\) consists of the four distinct labels \(a,b,c,d\), each appearing once. Four formal occurrences cannot realize a four-element symmetric-difference boundary otherwise. There are eight ordered tuples for each unordered pairing, and each carries the identical source factor \(h_ah_bh_ch_d\). Therefore, for any source positive on these four leaves,

\[
\boxed{
\frac{\mathcal T_A(h;m)}{\mathcal T_N(h;m)}=\frac{L+3}{3}.}
\tag{9}
\]

Here \(\mathcal T_E(h;m)\) means that the sum in (2) is restricted to \(\sum_jn_j=m\). Source weights away from the four leaves make no contribution to this fiber. This is already the complete same-source contraction available at this fixed total current, rather than a partial average over its feasible endpoint tuples.

Consequently, no universal constant \(C\) can satisfy \(\mathcal T_A(h;m)\le C\mathcal T_N(h;m)\) for every fixed \(m\). In particular \(C=2\) fails for \(L\ge4\). Any proposed bounded-to-one injection which preserves the total current and retains all source weights has this obstruction, regardless of how it permutes the four source occurrences or recolors the links.

The obstruction can also have a cycle in its positive total support. Attach a triangle at one backbone vertex, introducing two new vertices, and give each triangle edge total multiplicity one. Parity at the two new vertices forces all three triangle links to have the same color. The four possible colors contribute the same factor four to every count in (6). This attached cycle cannot change either meeting event because it meets the rest of the graph at a single vertex. Thus (9) is unchanged for this cyclic total support.

## What remains possible

The [inherited forest theorem](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md) proves \(A\le(1+t_{\max})\delta<2\delta\) on the underlying tree of this example after all source tuples and all total currents are included. Thus (9) cannot be promoted to a counterexample to that actual averaged inequality.

In particular, source tuples with repeated labels or with all four occurrences near one end live in other total-boundary sectors. Their positive contribution can absorb the negative coefficient represented by (9). The forest proof does precisely this at the level of positive source potentials using \(a^3b+ab^3\ge2a^2b^2\). Its mechanism is a nonnegative quartic inequality after source contraction, not an inequality between individual distinct-source coefficients.

The [proof review](four-current-switch-review.md#boundary-sector-refinement) also checks the stronger obstruction after every total current in this four-leaf boundary sector has been summed. For a fixed homogeneous \(t=\tanh K\in(0,1)\), its ratio is \(1+L(1-t^2)/3\), still unbounded. That calculation uses the inherited exact tree connector formula. Thus changing the total current while preserving this endpoint multiset is insufficient for a universal comparison.

A general-graph proof by four-current allocation would therefore need compensation between different source multisets and total-boundary sectors, or an argument that does not attempt pointwise control after conditioning on the source multiset. Adding ghost edges with weights proportional to \(h_x\) does not by itself remove this requirement: fixing their total multiplicities also fixes the source multiset. No such compensating switch, universal all-graph transfer constant, or counterexample to the fully averaged inequality is proved here.

## Verification

The allocation count was obtained by the delegated fixed-fiber branch and checked directly from the tree cut parity constraints in this note. The separate [proof review](four-current-switch-review.md) checked the normalization, link weights, source contraction and boundary-sector refinement. Its reviewer participated in the earlier obstruction search, so this is a fresh proof audit rather than a blind independent discovery. No numerical scan or formal verification is used. The external identities are standard two-current four-Ursell switching and the inherited exact tree connector formula; the new assertion (9) is the elementary four-color count above.
