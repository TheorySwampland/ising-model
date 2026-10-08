# Independent review: dual gauge defect and annular topology

Ising 3.3.7, batch 002. Reviewer: the zero_spectrum research agent. Review date: 2026-10-08 UTC.

## Reviewed artifact and disposition

The complete initial [manuscript](../work/dual-surface.md) was read, and the finite identities, topology statements, explicit counterexample, and infinite-volume scope were independently checked. The Wilson and flat-character paragraphs were then reread after the author repaired the issues identified below.

- Initial reviewed manuscript SHA256: a900128b8d241674616e6c17e52c4012e98f9491ec16f9079c67c48620b7e30c.
- **Approved final manuscript SHA256:** b82d04e13fdc5d6e562416047720c12c6e568171f258fe99ac632d7c58d19b59.

The final hash was read directly from the local file after the last correction. No remaining mathematical defect was found in the stated finite results or fixed-string limiting claim. The approval applies to the exact identities and scoped obstructions; the manuscript proves no critical exponent, normalized macroscopic cumulant bound, scaling-limit uniqueness, or conformal covariance.

Two substantive precision issues in the initial Wilson discussion were repaired: the nontrivial first-homology case needs a sector character, and the finite boundary convention gives a relative dual cycle before a geometric boundary completion. A related flat-character distinction was also made explicit. These repairs do not change the source-ratio theorem or the negative-association counterexample.

## Assumptions needed by the proof

The finite algebra uses a finite connected graph which is the one-skeleton of the specified cubical complex, together with its actual binary incidence matrices. It uses
\[
\partial_1\partial_2=0,\qquad \partial_2\partial_3=0.
\]
For geometric descriptions of completed dual walks, the manuscript specializes to filled cubical boxes or shells with genuine boundary components. No assertion about a geometric dual of an arbitrary nonmanifold complex is needed.

All original couplings are finite and strictly positive. Thus \(u_e=\tanh\beta_e\in(0,1)\) and \(K_e=-\frac12\log u_e\) are finite. The original Ising state is the zero-field finite free state. Source sets are even, and connectedness is what ensures that every even source is the boundary of an edge chain. For a disconnected graph, componentwise evenness would be required instead.

The specified gauge ensemble sums over **all** \(\eta\in C_2(X;\mathbb F_2)\) using exactly action (D6). In particular, it uses all and only the primal faces incident to each primal edge. The word “free” does not license a replacement with some other conventional gauge boundary ensemble.

Single-background source formulas require \(H_1(X;\mathbb F_2)=0\). When this fails, the proof requires one representative of **every** class in \(\ker\partial_1/\operatorname{im}\partial_2\), summed with its actual partition weight. Uniformly choosing a background and then separately normalizing each background state would generally be a different measure.

For (D24), the filled boxes must exhaust \(\mathbb Z^3\), the source set and connecting string must be fixed before the volume limit, and the original free-state limit is the one prescribed by the problem. These are the only infinite-state inputs.

## 1. Source ratios and the \(H_1\) sector sum

The following master identity proves the counting assertions without a duality convention being left implicit. For every background \(b\in C_1\),
\[
Z_G[b]
=2^g e^{\sum_eK_e}
\sum_{q\in b+\operatorname{im}\partial_2}\prod_eu_e^{q_e},
\qquad
g=\dim\ker\partial_2.
\tag{R1}
\]
Indeed,
\[
\exp\!\left(\sum_eK_e(-1)^{q_e}\right)
=e^{\sum_eK_e}\prod_e e^{-2K_eq_e},
\]
and each \(q\) in this affine image has exactly \(2^g\) preimages. This proves both the exponential factor and the power of two in the manuscript.

When \(H_1=0\), the affine source space \(\{q:\partial_1q=A\}\) equals \(\gamma+\operatorname{im}\partial_2\). Combining (R1) with the elementary high-temperature spin expansion gives
\[
Z_G[\gamma]=2^g e^{\sum_eK_e}W_A,\qquad
Z_I=2^{|V|-g}\prod_e(\cosh\beta_e\,e^{-K_e})Z_G[0].
\]
Thus (D10) and (D11) have the correct normalization.

For general \(H_1\), the affine source space is the disjoint union of
\(\gamma+h+\operatorname{im}\partial_2\), with \(h\) running through the chosen representatives. Summing (R1) proves (D12), including the same source-independent multiplicity in numerator and denominator. Changing a connecting string adds a cycle; its homology class reindexes the sum, and its boundary part is absorbed by an \(\eta\) relabeling. No single-sector substitution is justified in this argument.

The \(H_1\) correction is a weighted-sector issue, not an additional uncomputed numerical prefactor.

## 2. \(H_2\), flat multiplicity, and the cavity example

The identity
\[
g=\operatorname{rank}\partial_3+b_2
\]
is exactly the dimension formula for
\(\ker\partial_2/\operatorname{im}\partial_3\). Every background action in (R1) factors through the same map \(\partial_2\), including backgrounds with sources. Consequently the entire \(2^g\) factor cancels from the source ratios, whether or not the \(H_1\) sector sum is needed.

This proves the manuscript's limited conclusion: counting an additional flat homology bit supplies no bound on these ratios. It does **not** prove that changing a spatial domain leaves its weighted source enumerators unchanged.

The particular cavity example does leave the domain's one-skeleton and \(\partial_2\) unchanged: only one open three-cell is removed. Thus the Ising measure and the specified gauge action really are identical. The table is consistent with direct chain ranks:
\[
(\operatorname{rank}\partial_1,\operatorname{rank}\partial_2,
\operatorname{rank}\partial_3)
=(63,81,27)\ \text{and}\ (63,81,26).
\]
For the filled box, contractibility gives the first two ranks, and the boundaries of its 27 cubes are independent. Removing only the central cube leaves \(\partial_1,\partial_2\) fixed and removes one of these independent columns from \(\partial_3\). Hence \(b_2\) rises by one while \(g=27\) remains fixed. This independently explains the table; the supplied boundary construction was also reevaluated without running its file-writing main function.

The final flat-character paragraph is correct. Any character with exponent
\(w\in\operatorname{im}\partial_2^{\mathsf T}\) annihilates \(\ker\partial_2\), because
\[
\langle \partial_2^{\mathsf T}J,\alpha\rangle
=\langle J,\partial_2\alpha\rangle=0.
\]
A character nontrivial on a flat shift therefore belongs to a more general class. Its expectation vanishes by pairing \(\eta\) with \(\eta+\alpha\); if it also annihilates \(\operatorname{im}\partial_3\), it is locally gauge invariant. The original surface-boundary Wilson characters cannot detect that flat bit.

## 3. Monopoles, Wilson characters, and repaired boundary scope

The positive defect factor (D13) is the exact Radon–Nikodym numerator for changing the signs of the gauge couplings on \(\gamma\). Its modified curvature has
\[
\partial_1(\gamma+\partial_2\eta)=A.
\]
This proves (D14), including the location of the Bianchi defects. The finite source ratio therefore represents a monopole insertion. A path change which is a face boundary is an \(\eta\) relabeling; it does not move the endpoints.

Conversely, reversing an original Ising bond in \(J\) inserts
\((-1)^{\langle J,q\rangle}\) into the high-temperature expansion. For \(H_1=0\), \(q=\partial_2\eta\), and this is precisely the character with exponent \(\partial_2^{\mathsf T}J\). Thus the two observable dictionaries are distinct and (D15) is correct in its now explicit \(H_1=0\) scope.

### The sector factor is necessary

When \(H_1\ne0\), the physical curvature is \(q=h+\partial_2\eta\). Therefore the character is
\[
(-1)^{\langle J,h\rangle}
\prod_f\tau_f^{(\partial_2^{\mathsf T}J)_f}.
\tag{R2}
\]
The new (D15a) includes this factor and the correct joint weights on \((h,\eta)\). Its representative invariance also checks: replacing \(h\) by \(h+\partial_2\alpha\) and \(\eta\) by \(\eta+\alpha\) cancels the two induced signs. Adding an original spin cut to \(J\) changes neither factor.

A concrete witness shows why the initial shorthand was insufficient. Let the complex be the one-dimensional boundary of a square, with four edges and no included face. There are no \(\tau\) variables. The two homology sectors are the empty chain and the four-edge cycle. Reversing one original bond gives
\[
\frac{Z_I^J}{Z_I}=\frac{1-u^4}{1+u^4},
\]
whereas the bare \(\tau\)-character is identically one. At \(u=1/5\) the correct ratio is \(312/313\). Formula (R2) exactly restores it. The final manuscript retains this witness.

### Boundary completion

The algebraic boundary condition on \(w=\partial_2^{\mathsf T}J\) is
\(\partial_3^{\mathsf T}w=0\). This ensures even incidence at included primal cubes, which are interior dual vertices. With the truncated action, a dual edge attached to a primal boundary face can end at the uncompleted boundary. Calling \(w\) an ordinary closed interior loop would omit that distinction.

The revised completion is valid for the stated boxes and shells. Attach boundary dual edges to one exterior vertex per connected boundary component. The primal faces in each such component form a closed two-chain \(z_B\). Then
\[
\langle w,z_B\rangle=\langle J,\partial_2z_B\rangle=0,
\]
so each added exterior vertex has even degree as well. The completed chain is a union of closed walks. This is a geometric interpretation of the existing character; it introduces no extra interaction into (D6).

The final dictionary now states the relative-cycle convention, the completion, and the homology-sector factor explicitly.

## 4. Cube curvature association counterexample

The cube is an induced graph of \(\mathbb Z^3\), with 8 vertices and 12 edges. Its cycle-space dimension is 5 and its face-boundary map has kernel dimension 1. Thus its 32 even subgraphs all have gauge multiplicity two, and the curvature law (D17) is exact.

An independent enumeration, constructed from the eight coordinate vertices and nearest-neighbor distances rather than the author's cell generator, gives
\[
W=1+6u^4+16u^6+9u^8.
\]
At a fixed corner, the even-incidence constraint permits only zero or two occupied edges. Hence \(F=q_1q_2\) and \(G=q_3\) are increasing functions with \(FG=0\) identically. Positive coupling makes both events have positive weight, already proving strictly negative covariance.

The same independent enumeration gives the unnormalized polynomials
\[
W\,\mathbb EF=u^4+4u^6+3u^8,\qquad
W\,\mathbb EG=2u^4+8u^6+6u^8.
\]
Therefore
\[
\operatorname{Cov}(F,G)
=-2\left[\frac{u^4(1+u^2)(1+3u^2)}{W}\right]^2.
\]
The exact rational value at \(u=1/5\) is \(-49/7204808\), agreeing with the manuscript. With \(a=\mathbb EF\), the pairwise covariance check also holds:
\[
\operatorname{Cov}(q_1,q_2)=a(1-4a)>0,
\quad
W-4Wa=(1-u^4)(1+3u^4)>0.
\]
This confirms that testing only individual edge pairs would miss the failure of association. Reversing the order of all coordinates from occupations \(q\) to signs \(U=1-2q\) preserves the counterexample after negating both transformed functions.

The scope is correctly finite-volume. It excludes a general association theorem for the specified dual curvature ensemble, including when this cube's coupling is set to \(\beta_c\). It does not by itself refute an assertion formulated solely for a separately specified infinite critical gauge state.

## 5. Fixed-string state passage and the quantitative gap

For a fixed finite string \(\gamma\), all faces entering its defect factor are eventually interior to the exhausting boxes. The cylinder function \(D_\gamma\) then becomes independent of the outer boundary and obeys the volume-independent bounds
\[
e^{-2K_*|\gamma|}\le D_\gamma\le e^{2K_*|\gamma|}.
\]
Every local weak subsequential gauge limit therefore has the same expectation of this fixed function, namely the prescribed original free-state spin correlation from the finite exact identity. Gauge-state uniqueness is not required for this statement.

The bound depends exponentially on string length. The manuscript correctly makes no uniform-integrability, renormalization, or macroscopic-string claim when \(|\gamma|\) diverges with the inverse lattice spacing. Existence of the fixed-string limits cannot be used to exchange those two limiting operations without a new estimate.

Finally, (D26) is the ordinary fourth-cumulant identity in a zero-field state, with all three pairings subtracted. Products of disjoint-support pair defect factors give the four-source factor, but their covariance subtracts only one pairing. The manuscript does not confuse those quantities.

## Completion record

The review used the finite proof itself, an independent exact cube enumeration, the explicit \(H_1\) witness, and a check of the author's chain-rank output against elementary dimension arguments. The supplied checker was read, and its boundary constructor was evaluated without running its file-writing main function. Its stored result was left unchanged. No numerical scaling inference was used.

The author repaired the identified Wilson issues and a subsequent LaTeX delimiter typo. Only those revised paragraphs were rechecked after the full initial audit; the unchanged exact tests were not repeatedly rerun. The final artifact at the approved hash is a reusable finite duality dictionary and a sharp counterexample to generic curvature association. Further progress toward the original problem still requires a model-specific macroscopic estimate.
