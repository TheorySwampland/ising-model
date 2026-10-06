# Marked odd-component intersection: switching proof and review

Date: 2026-10-06. This bounded review reads the unit entry, input orientation, and problem specification in full. It proves a finite combinatorial strengthening of the inherited odd-union comparison. It supplies no scale-uniform critical lower bound.

The proof below was reached independently in two orientations: the parent native-geometry branch preserves the blue marked component; the delegated counterexample search preserves the red marked component. The latter first proved the support version. The same injection preserves an odd component and therefore proves the stronger statement recorded here. All repeated-mark cases and the sharpness example are checked separately.

## Statement

Let \(M\) be a finite multigraph whose links are distinguished, with four formal marked occurrences \(a,b,c,d\). Assume

\[
\partial M=a\mathbin\triangle b\mathbin\triangle c\mathbin\triangle d,
\]

and that all four marks lie in one support component of \(M\). An allocation colors every labeled link red or blue. For the three pairing channels

\[
ab\mid cd,\qquad ac\mid bd,\qquad ad\mid bc,
\]

prescribe the red boundary to be the first pair and the blue boundary to be the second pair. Each allocation fiber has the same cardinality

\[
N=2^{|E(M)|-|V(M)|+k(M)},
\tag{1}
\]

where links are counted with multiplicity and \(k(M)\) includes isolated vertices. The red four-source/blue empty-source fiber has cardinality \(N\) as well. Equation (1) follows from the rank of the incidence map over \(\mathbb F_2\); feasibility holds because every prescribed source set has even cardinality in each support component.

For an allocation, let \(\eta_R\) and \(\eta_B\) be the graphs of base edges carrying odd red and odd blue multiplicity, respectively. In each channel define \(E^{\mathrm{odd}}\) to be the event that the red odd component containing its marked pair intersects the blue odd component containing its marked pair. A component includes its marked vertex even when that vertex is isolated. Repeated occurrences cancel in boundary sets but remain as marks.

Then

\[
\boxed{
2N\le
\#E^{\mathrm{odd}}_{ab\mid cd}
+\#E^{\mathrm{odd}}_{ac\mid bd}
+\#E^{\mathrm{odd}}_{ad\mid bc}
\le3N.
}
\tag{2}
\]

The lower constant \(2\) is attained on a finite connected multigraph with four distinct marks. Replacing odd components by full support components preserves (2); in that support version the constant is approached by a sequence of finite examples.

This is direct intersection of the two individually marked components. It is stronger than connectivity of the marks in the union of all red and blue odd components, since that union can use unmarked alternating components.

## Injection for distinct marks

Fix an ordering of all labeled links and a deterministic rule selecting a simple path between two connected vertices in any vertex-deleted subgraph of \(M\). For example, select a shortest path and then the lexicographically first labeled-link realization. This rule depends only on \(M\), the deleted vertex set, and the two endpoints; it never depends on link colors.

Consider a bad allocation in the \(ab\mid cd\) channel. Let \(A\) be the vertex set of the red odd component containing \(a\). It contains \(b\): every finite graph component contains an even number of odd-degree vertices, and the red odd graph has exactly the two odd vertices \(a,b\). The blue odd component containing \(c,d\) avoids \(A\), by badness. In particular, \(M\setminus A\) has a \(c\)-to-\(d\) path.

Select the canonical path \(P=P(M\setminus A;c,d)\), and reverse the color of every labeled link on \(P\). Exactly one link on each base edge of this simple path changes color. Thus both red and blue edge parities toggle along \(P\), and the output boundaries are

\[
\partial\eta'_R=\{a,b,c,d\},\qquad
\partial\eta'_B=\varnothing.
\tag{3}
\]

No path edge is incident to a vertex of \(A\). Hence the red odd component \(A\) remains exactly unchanged: all its internal edges and all incident edge parities are unchanged, so no new red odd connection can enter or leave it. In the output it contains precisely the two marked vertices \(a,b\). The other two odd-degree vertices \(c,d\) must lie together in another red odd component, again by parity.

The output determines the input uniquely. Read its red odd component containing \(a\), which is \(A\); read the other mark in that component, which identifies the original pairing; reconstruct the canonical path between the remaining two marks outside \(A\); and reverse its link colors again.

For bad allocations from \(ac\mid bd\) and \(ad\mid bc\), use the same construction, always preserving the red odd component of \(a\). The images of the three bad fibers are disjoint because their output red odd source-component partitions are respectively

\[
ab\mid cd,\qquad ac\mid bd,\qquad ad\mid bc.
\]

Consequently their combined image lies injectively in the single red four-source/blue empty-source fiber of size \(N\). Therefore

\[
\sum_{\pi}\#(E^{\mathrm{odd}}_\pi)^c\le N,
\]

which proves (2). Surjectivity is neither asserted nor required: reversing the canonical path on an arbitrary four-source allocation need not produce a bad allocation.

There is a small refinement. If \(H_{\mathrm{odd}}\) counts allocations in the red four-source/blue empty-source fiber whose four marks belong to one red odd component, the image avoids all such allocations. Hence

\[
\sum_\pi\#E^{\mathrm{odd}}_\pi\ge2N+H_{\mathrm{odd}}.
\tag{4}
\]

The same proof can instead preserve the full red support component. It gives the support analogue of (4), although (2) for support intersection already follows by inclusion from odd-component intersection.

## Repeated mark

If some vertex occurs at least twice among the four formal marks, at least two of the three formal pairings place an occurrence of that vertex in each color's marked pair. Both individually marked components then contain that vertex, for every allocation. Those two channels alone contribute \(2N\), independently of source cancellation and independently of whether odd or support components are used.

More explicitly, multiplicity patterns \(2+1+1\) and \(2+2\) have two such channels; patterns \(3+1\) and \(4\) have all three. Thus (2) holds for every repetition pattern. The refinement (4) above is only claimed as written for four distinct marks.

## Sharp example

Join vertices \(x=x_0\) and \(z=x_n\) by \(n\ge1\) consecutive double-edge segments \(x_{j-1}x_j\). Attach four single-edge leaves: \(a,b\) at \(x\), and \(c,d\) at \(z\). All four marked vertices are distinct, every interior degree is even, and the total boundary is exactly \(\{a,b,c,d\}\). Each pairing fiber has \(N=2^n\) labeled-link allocations.

In the aligned channel \(ab\mid cd\), the left two leaves are red and the right two leaves are blue. Each corridor segment must have even red multiplicity, so its two links are both red or both blue. Neither odd graph contains any corridor edge. The marked red and blue odd components therefore never intersect:

\[
\#E^{\mathrm{odd}}_{ab\mid cd}=0.
\]

In either crossing channel, each corridor segment must contain one red and one blue link. Both odd source components contain the entire corridor. Hence each crossing channel has \(N\) good allocations, and the lower bound \(2N\) is attained exactly.

For full support components in the aligned channel, the red component extends from the left through a red prefix, and the blue component extends from the right through a blue suffix. They meet exactly for the \(n+1\) corridor words \(R^jB^{n-j}\), \(0\le j\le n\). Thus the support intersection count summed over channels is

\[
2N+n+1,
\qquad
\frac{2N+n+1}{N}=2+\frac{n+1}{2^n}\longrightarrow2.
\tag{5}
\]

## Current consequence and scope

For a fixed total current, each labeled-link allocation has the same total-current weight. Grouping allocations with the same red and blue multiplicities restores the binomial factor and exactly the product of the two original current weights. Therefore (2) can be summed over connected total currents without changing coupling weights or source normalizers.

Let \(D(a,b,c,d)=-u_4(a,b,c,d)\), and let \(\mathcal J^{\mathrm{odd}}_\pi\) be the original unnormalized two-current contribution, divided by the squared sourceless current partition function, for direct intersection of the two marked odd components in pairing channel \(\pi\). The usual four-point switching identity gives each physical union-connectivity channel the value \(D/2\). Equation (2) then yields

\[
\boxed{
D\le\sum_\pi\mathcal J^{\mathrm{odd}}_\pi\le\tfrac32D.
}
\tag{6}
\]

The current identity is used only to translate the proved finite allocation inequality; it is the same finite identity stated in the inherited [source-pairing comparison](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/parity-core-source-comparison.md).

Under the physical two-current law obtained by sampling both ordered endpoint pairs with the same nonnegative source weights, let \(\theta_{\mathrm{odd,native}}\) be direct marked odd-component intersection, let \(\theta_{\mathrm{native}}\) be direct marked support-component intersection, and let \(\delta\) be physical union connectivity, equivalently the normalized fourth defect. Symmetry of the endpoint contraction in (6) gives

\[
\boxed{
\frac23\delta
\le\theta_{\mathrm{odd,native}}
\le\theta_{\mathrm{native}}
\le\delta.
}
\tag{7}
\]

There is no corresponding constant lower comparison for an arbitrary one of the three fixed channels: the sharp example has zero odd-native intersection in its aligned channel, and its support-native intersection fraction tends to zero. The conclusion requires the three raw pairing contributions or the stated symmetric nonnegative source average. Equation (7) establishes equivalence of degeneration for these observables; it does not prove that any of them is positive uniformly at critical scale, and it does not settle normalization, full-limit uniqueness, or conformal covariance.

## Audit

The potentially delicate point is that the canonical switched path is chosen from the uncolored total graph with one marked component deleted. It need not be monochromatic. Its existence is witnessed by the other color's source path; its color independence and avoidance of every vertex of the preserved component give invertibility. For odd components, toggling one labeled link changes the base-edge parity exactly once, while leaving every edge incident to the preserved component untouched. These facts close the unmarked-loop obstruction that defeats recoloring whole source components.

This note is a direct proof and independent review, not a finite scan, critical estimate, literature-priority claim, or formal proof-assistant certification. No file outside this research unit was modified.
