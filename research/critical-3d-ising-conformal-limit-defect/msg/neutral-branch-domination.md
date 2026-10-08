# Neutral branch domination at a fixed attachment

Research date: 2026-10-08. A source-free branch attached through one fixed vertex of the charged residue skeleton admits a direct comparison with a vacuum residue branch. The comparison retains the four original source weights and has no inverse collision-probability factor. It yields inclusion-moment domination, an inverse-linear radius tail, and an inverse-square pointwise occupation bound. Neutral branches attached at the four sampled source vertices are consequently negligible on their macroscopic source scale. No conditional domination given an adaptively selected terminal core is asserted.

## Finite setting

Let \(G=(V,E)\) be a finite free zero-field ferromagnetic graph, with tangents \(t_e=\tanh J_e\). Fix four nonnegative weights \(w_i\) with pairwise disjoint supports and retain their original independent source sums. For \(r_e\in\mathbb Z/4\mathbb Z\), put

\[
h(0)=0,\qquad h(1)=h(3)=1,\qquad h(2)=2.
\]

Write \(\Psi_0(G)\) for the vacuum residue partition function and

\[
\mathcal A_G
=\sum_{\boldsymbol x}\left(\prod_{i=1}^4w_i(x_i)\right)
\sum_{\operatorname{div}r=-\sum_i\mathbf1_{x_i}\ (4)}
\prod_et_e^{h(r_e)}.
\tag{1}
\]

Assume \(\mathcal A_G>0\). The normalized source-tuple and residue law is denoted by \(\rho_G\), and the vacuum residue law by \(\nu_G^0\). By [four-charge-flow.md](../work/four-charge-flow.md), all four physical marked vertices lie in one nonzero-residue component \(K\), and

\[
Q_G=-\kappa_G(M_1,M_2,M_3,M_4)
=\frac{2\mathcal A_G}{\Psi_0(G)}.
\tag{2}
\]

Fix a deterministic vertex \(a\). If \(a\notin K\), define \(\mathcal N_a=\varnothing\). Otherwise remove \(a\) from the occupied graph on \(K\). Let \(\mathcal N_a\) be the union of those remaining occupied components that contain none of the four physical marked vertices. These are the neutral branches at \(a\). Each is attached to \(a\) by at least one nonzero-residue edge. The attachment vertex itself is excluded from \(\mathcal N_a\), and it may be one of the source vertices.

The definition excludes sources at their physical locations, not merely a nonzero total parity or charge. Under the disjoint-support assumption all four source coordinates are distinct. A branch may intersect the support of a profile without containing the source coordinate sampled from that profile.

## Complete branch record

Take a nonempty \(B\subseteq V\setminus\{a\}\). A complete branch record specifies every residue on edges internal to \(B\) and on edges between \(B\) and \(a\), with the following properties:

* The nonzero internal support is connected on \(B\), and at least one \(a\)-to-\(B\) edge is active.
* Every other edge from \(B\) to its complement has zero residue.
* Every vertex of \(B\) has zero divergence, and no sampled source coordinate lies in \(B\).

Conservation implies that the record's net divergence at \(a\) is also zero modulo four. Consequently deleting this record preserves the source charge at \(a\), including when \(a\) itself is a marked source. Let \(b(B,r)\) be its product of tangent weights and put \(D=G\setminus B\); the vertex \(a\) remains in \(D\).

For the charged law, first consider the event that this record occurs and all source coordinates lie in \(D\), without imposing \(a\in K\). Summing the remaining flow gives exactly

\[
\rho_G(\text{this record, all sources outside }B)
=b(B,r)\frac{\mathcal A_D}{\mathcal A_G}.
\tag{3}
\]

Here \(\mathcal A_D\) uses the original source coefficients, zeroed at the removed vertices. This is the original fourfold sum restricted to surviving coordinates, not a new source profile. The corresponding vacuum event has probability

\[
\nu_G^0(\text{this record})
=b(B,r)\frac{\Psi_0(D)}{\Psi_0(G)}.
\tag{4}
\]

The ratio of (3) to (4) is precisely

\[
\boxed{\frac{Q_D}{Q_G}\le1.}
\tag{5}
\]

The inequality follows from the [proved fourth-deficit comparison](../work/signed-energy-product.md): delete the incident couplings and zero the removed source coefficients. Equivalently, apply the pointwise coupling comparison to every surviving source tuple, then use nonnegativity of every original four-point deficit. Only records with \(b(B,r)>0\) need to be considered in the ratio: zero-weight records have zero mass under both laws and can be omitted. If \(\mathcal A_D=0\), the charged record has zero mass and (5) is understood without constructing a remaining source law.

Requiring additionally \(a\in K\) only reduces the charged event in (3). Thus every neutral-branch record of the original charged skeleton is dominated by the same vacuum branch record. This is a comparison of record masses; it does not condition on a sampled terminal core or assert positive association of source-flow events.

## Inclusion-moment domination

Let \(C_a^0\) be the component of \(a\) in the vacuum nonzero-residue graph. For every finite set \(F\subseteq V\setminus\{a\}\),

\[
\boxed{
\rho_G(F\subseteq\mathcal N_a)
\le\nu_G^0(F\subseteq C_a^0).
}
\tag{6}
\]

The empty-set case is immediate. For a sample in the charged event with \(F\ne\varnothing\), reveal exactly the distinct occupied components after deleting \(a\) that contain the vertices of \(F\). Each selected component is source-free, is attached to \(a\), and has no other nonzero crossing edge. Their unordered collection and its complete records are uniquely determined by the sample. Apply (3)–(5) with \(B\) equal to their union; each component contributes zero divergence at \(a\). The same vacuum records partition the event that every vertex of \(F\) connects to \(a\). There is no overcount in this sum, even when several specified vertices lie in the same branch. Dropping the additional charged requirement \(a\in K\) proves (6).

For every nonnegative finite vertex weight \(q\), let

\[
X_a=\sum_{z\ne a}q(z)\mathbf1_{\{z\in\mathcal N_a\}},
\qquad
Y_a=\sum_{z\ne a}q(z)\mathbf1_{\{z\in C_a^0\}}.
\]

Expanding powers into products of inclusion indicators gives, for every integer \(m\ge1\),

\[
\boxed{\mathbb E_{\rho_G}X_a^m\le\mathbb E_{\nu_G^0}Y_a^m.}
\tag{7}
\]

Likewise, expanding the finite product
\(e^{\lambda X_a}=\prod_{z\ne a}[1+(e^{\lambda q(z)}-1)\mathbf1_{\{z\in\mathcal N_a\}}]\)
shows

\[
\mathbb E_{\rho_G}e^{\lambda X_a}
\le\mathbb E_{\nu_G^0}e^{\lambda Y_a},
\qquad \lambda\ge0.
\tag{8}
\]

All coefficients in these expansions are nonnegative. Neither formula is an assertion of domination for arbitrary increasing events of the whole branch collection.

## Vacuum comparison and cubic estimate

The zero-charge version of the flow/current correspondence couples the vacuum residue support inside the union support of two sourceless integer currents. Here is a coefficientwise verification. Fix edge totals \(k_e\), replace each edge by \(k_e\) labeled copies, and let \(M=\sum_e k_e\), \(n=|V|\), and \(c\) be the number of support components, including isolated vertices. Orient the copies arbitrarily and write \(d^0\) for the resulting integer divergence and \(A\) for their incidence matrix over \(\mathbb F_2\). Reversing a subset \(b\) of the copies produces zero divergence modulo four precisely when every \(d_v^0\) is even and

\[
Ab=d^0/2\pmod2.
\]

Evenness of \(d^0\) is equivalent to evenness of every total degree of \(k\). In that case the right side sums to zero on each support component, since the integer divergence does so. The incidence equation is therefore solvable, and its solution count is \(2^{M-n+c}\). For two current colors with total \(k\) and empty sources in each color, the red-copy constraint is \(Ab=0\); once the total degrees are even, the blue constraint follows. Its solution count is exactly the same. If a total degree is odd, both counts vanish. Multiplication by the common factor \(\prod_e J_e^{k_e}/k_e!\) gives equality of the two fixed-total weights, including zero edges and isolated vertices.

The oriented integer flow therefore has exactly the total-multiplicity law of two sourceless currents. Summing its edge magnitudes at a fixed residue gives

\[
(c_0,c_1,c_2,c_3)
=(\cosh^2J_e,\sinh J_e\cosh J_e,\sinh^2J_e,
\sinh J_e\cosh J_e)
=\cosh^2J_e(1,t_e,t_e^2,t_e).
\]

After the common edge factors cancel, its residue marginal is precisely \(\nu_G^0\). A nonzero residue always has positive total multiplicity, giving the required support inclusion. Consequently

\[
\nu_G^0(a\leftrightarrow z)
\le\mathbf P_G^{00}(a\leftrightarrow z)
=G_G(a,z)^2.
\tag{9}
\]

The last equality is the two-current switching identity. Combining (6) for a singleton with (9) gives the fixed-root estimate

\[
\boxed{
\rho_G(z\in\mathcal N_a)\le G_G(a,z)^2,
\qquad z\ne a.
}
\tag{10}
\]

Now use homogeneous critical couplings in cubic free boxes, and let \(G_c\) be the full critical propagator. Equation (10) and the infrared bound imply

\[
\mathbb E_{\rho_G}|\mathcal N_a\cap B_\infty(a,L)|
\le\sum_{\substack{z\ne a\\\|z-a\|_\infty\le L}}G_c(a,z)^2
\le C L,\qquad L\ge1.
\tag{11}
\]

For the constants, write the standing infrared estimate as \(G_c(a,z)\le K_{\rm IR}/(1\vee\|z-a\|_\infty)\) and set \(K_*=2K_{\rm IR}\). Then \(G_c(a,z)\le K_* /(1+\|z-a\|_\infty)\). The shell count \(24r^2+2\) gives the last bound in (11) with \(26K_*^2L\).

For a branch \(B\), define its attachment radius as \(\max_{z\in B}\|z-a\|_\infty\), and let \(N_a(L)\) count neutral branches of radius at least the positive integer \(L\). Summing (3)–(5) over all such branch records gives

\[
\mathbb E_{\rho_G}N_a(L)
\le\mathbb E_{\nu_G^0}N_a^0(L).
\tag{12}
\]

This sum counts branches, rather than distinct samples. The multiplicity is controlled: a source-free branch requires at least two active attachment edges, because one nonzero residue alone cannot have total flux zero modulo four. At a cubic vertex there are at most six incident edges, so the vacuum law has at most three attached branches. Hence

\[
\mathbb E_{\nu_G^0}N_a^0(L)
\le3\,\nu_G^0(C_a^0\not\subseteq B_\infty^\circ(a,L))
\le3\,\mathbf P_G^{00}(C_a\not\subseteq B_\infty^\circ(a,L)),
\tag{13}
\]

where \(B_\infty^\circ(a,L)=\{z:\|z-a\|_\infty<L\}\) and \(C_a\) is the filled double-vacuum component.

The [finite free-graph screen](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen) applies to the diagonal pair \((a,a)\), with its physical marked vertex retained. In an outer box containing this cube and its external boundary, its six reflected separations have length \(2L\), so

\[
\mathbf P_G^{00}(C_a\not\subseteq B_\infty^\circ(a,L))
\le\frac{12K_*}{1+2L}.
\]

Consequently

\[
\boxed{
\rho_G(N_a(L)\ge1)
\le\mathbb E_{\rho_G}N_a(L)
\le\frac{36K_*}{1+2L}
\le\frac{18K_*}{L}.
}
\tag{14}
\]

These constants have no source-distance, source-mass, or inverse-deficit factor. The screen is applied only in boxes containing the fixed local screening cube.

## Critical passage and source attachment

Fix the source scale \(R\), with the unchanged weights \(w_{i,R}(x)=b_Rf_i(x/R)\), before exhausting free boxes. The established [internal-flow lift](../work/four-charge-flow.md#flow-and-component) gives total-variation convergence of the joint endpoint and finite skeleton record. For fixed \(a,L\), the branch count is bounded by three and is a measurable function of that record. Fixed-window occupations and all their fixed powers are bounded as well. Thus the bounds by \(G_c(a,z)^2\), its finite-window sum, and \(18K_*/L\) pass directly to the actual critical source-skeleton law. More generally, (6)–(8) give the corresponding critical left sides bounded by the liminf of their finite-volume vacuum right sides. The vacuum comparison is applied before passage; no global infinite-volume vacuum residue law is needed.

The same finite proof applies to a deterministic source tuple, with point weights at its four distinct marks. Its constants are uniform in the tuple and in the choice of attachment vertex. In particular, condition on the original sampled tuple \((x_1,x_2,x_3,x_4)\), apply (14) at \(a=x_i\), then average using that tuple's original collision-conditioned probability. This conditioning does not change the source mixture. A union bound over the four original marks gives, for each \(\varepsilon>0\),

\[
\boxed{
\rho_{R,\mathrm{crit}}
\left(\begin{array}{c}
\text{some source vertex }x_i\text{ has a neutral attached branch}\\
\text{containing a vertex }z\text{ with }\|z-x_i\|_\infty\ge\varepsilon R
\end{array}\right)
\le\frac{C}{\varepsilon R},
}
\tag{15}
\]

for \(\varepsilon R\ge1\), with integer rounding understood. Thus the four endpoint-attached neutral decorations are negligible at the source scale, under the original four fixed nonnegative smooth probes.

For any deterministic finite attachment set \(A\), the corresponding union bound is \(C|A|/L\). The fixed-root theorem does not justify replacing \(|A|\) by the expected size of an adaptively selected terminal core, nor does it give a vacuum comparison conditional on that core. Neutral blocks attached at arbitrary internal core vertices remain a separate geometric problem. The result also does not control excursions that remain inside a source-bearing block after deleting the chosen attachment vertex.

The proof uses the already established fourth-deficit monotonicity, exact residue component factorization, and the credited diagonal pair screen. No new source profile, numerical scan, navigation edit, or commit is used, and no historical novelty is asserted.
