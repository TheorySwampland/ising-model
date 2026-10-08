# Native pairing comparison: independent injection review

Date: 2026-10-06. The assigned counterexample challenge instead yields a proof of the proposed bound, including the stronger version for the two individual odd-edge source components. This note records the full inverse map and sharpness. It concerns a finite total-current fiber and supplies no critical lower bound by itself.

## Statement

Let \(M\) be a finite connected loopless multigraph, with every edge copy distinguished. Four formal marked occurrences lie at \(a,b,c,d\), and their parity is \(\partial M\). Write \(m=|E(M)|\), \(v=|V(M)|\), and \(N=2^{m-v+1}\). For each formal pairing \(ap\mid qr\), where \(p\) ranges over \(b,c,d\), color the edge copies red and blue, with red boundary \(a\triangle p\) and blue boundary \(q\triangle r\). Each of the three fibers has exactly \(N\) elements, by the rank \(v-1\) of the incidence map over \(\mathbb F_2\).

There are two native events to distinguish:

* \(I_{\rm supp}\): the red support component marked by \(a\) intersects the blue support component marked by \(q\).
* \(I_{\rm odd}\): the red odd-edge component marked by \(a\) intersects the blue odd-edge component marked by \(q\).

An edge is present in an odd-edge graph when its number of copies of that color is odd. A marked vertex remains a vertex of the marked component even when its parity sources cancel. With distinct endpoints, each marked component contains both of its color's sources by the handshaking lemma.

For the uniform law on the disjoint union of the three equally sized fibers,

\[
\boxed{\quad P(I_{\rm supp})\ge P(I_{\rm odd})\ge\frac23.\quad}
\tag{1}
\]

The proof does not replace the individual component intersection by connectivity in the union of the two odd graphs.

## Injection

First assume the four marked vertices are distinct. The argument below applies to either support or odd-edge components; use the same choice throughout.

Take a failed allocation from the \(ap\mid qr\) fiber. Let \(B\) be its blue component containing \(q,r\). Its red component containing \(a,p\) is disjoint from \(V(B)\). There is therefore an \(a\)-to-\(p\) path in the fixed total graph \(M\setminus V(B)\).

Choose one such simple path \(P=P(M,V(B),a,p)\) by a fixed deterministic rule using only these arguments and the fixed edge-copy labels. For example, choose the lexicographically first among the shortest eligible paths. **Do not choose the path by inspecting which edges are currently red.** Toggle the colors of its edge copies.

The resulting red boundary is empty, and the resulting blue boundary is \(\{a,b,c,d\}\). No edge incident to \(V(B)\) was toggled, so \(B\) remains exactly the same blue component, for either component convention. In the odd-edge version, toggling one copy changes edge parity only along \(P\), again entirely outside \(V(B)\).

The output determines the input:

1. Find the output blue component containing \(a\). The only other odd-degree marked vertex in this component must be \(p\): the unchanged component \(B\) contains \(q,r\), and every connected component has an even number of odd-degree vertices. Thus the output recovers the pairing.
2. Recover \(B\) as the output blue component containing the two remaining marks \(q,r\).
3. Recompute the same deterministic path from \((M,V(B),a,p)\), then toggle it again.

For support components, use the parity of the blue current degree in the same handshaking argument; its parity agrees with the odd-edge degree. Hence the argument remains valid even when there are positive even edge multiplicities.

This is one injection from the disjoint union of all three failure sets into the single empty-red-boundary fiber. The latter also has size \(N\). Consequently,

\[
\sum_{p\in\{b,c,d\}}|I_p^c|\le N,
\qquad
\sum_{p\in\{b,c,d\}}|I_p|\ge2N.
\tag{2}
\]

In fact every image has its four blue sources split into two distinct blue components; surjectivity onto that smaller set is unnecessary and is not asserted.

If marks repeat, at least two of the three formal pairings place a repeated vertex in both colors' marked components. Those two native events hold for every allocation, under either convention. This proves (1) for repeated occurrences as well, without applying the distinct-source inverse map to canceled sources.

## Sharpness

Use four distinct marks and a tree-shaped support consisting of the one-copy edges \(ab\), \(cd\), and a corridor of \(L\ge1\) edges from \(a\) to \(c\), each having exactly two distinguished copies. All four marks have odd total degree. Every fiber has \(N=2^L\) allocations.

In the aligned \(ab\mid cd\) fiber, every doubled corridor edge is either entirely red or entirely blue. Both individual odd source components are just their odd tails, so \(I_{\rm odd}\) never occurs. In either crossing fiber, every corridor edge has one copy of each color. Both odd source components contain the corridor, so \(I_{\rm odd}\) always occurs. Therefore

\[
P(I_{\rm odd})=\frac23
\tag{3}
\]

for every \(L\ge1\).

For support intersection in the aligned fiber, read the corridor from \(a\) to \(c\). The marked red prefix and blue suffix intersect exactly when its color sequence has the form \(R^kB^{L-k}\) for some \(0\le k\le L\). There are \(L+1\) such sequences. Consequently,

\[
P(I_{\rm supp})=
\frac23+\frac{L+1}{3\,2^L}\longrightarrow\frac23.
\tag{4}
\]

Thus the constant is exactly attained for odd components and is optimal for support components, already within finite connected multigraphs with distinct marks.

## Why the old union argument does not suffice

There is a small explicit allocation where the total-odd graph connects all four marks but neither native intersection occurs. Use vertices \(a,b,c,d,x,y\) and these color multiplicities:

| Underlying edge | Red copies | Blue copies |
| --- | ---: | ---: |
| \(ab\) | 1 | 0 |
| \(cd\) | 0 | 1 |
| \(ax\) | 0 | 3 |
| \(cy\) | 3 | 0 |
| \(xy\) | 1 | 1 |
| \(cx\) | 1 | 0 |
| \(ay\) | 0 | 1 |

The red source component is \(\{a,b\}\), and the blue source component is \(\{c,d\}\), for support as well as odd edges. The other red edges form an even-degree component on \(c,x,y\); the other blue edges form one on \(a,x,y\). Nevertheless the total-odd graph contains the cycle \(a-x-c-y-a\), together with both source tails. It connects all four marks. The union of the odd graphs is therefore connected too, but the native marked components remain disjoint.

This shows why the new injection is needed: total-odd or odd-union connectivity does not prove native intersection allocation by allocation. Inequality (1) is an aggregate statement over the three equal source fibers.

## Review scope

The delegated switching-proof agent supplied the injection independently while this reviewer pursued structured cyclic examples. The parent native-geometry agent independently found the same deletion-of-blue-component path construction and proposed the odd-component upgrade. This reviewer checked the inverse map, even-multiplicity handshaking argument, repeated-label extension, and both sharpness formulas directly. The delegated agent then separately re-audited the odd-component upgrade and its exact sharpness, finding no gap.

A bounded exact enumeration additionally checked the support injection on the \(L=3\) doubled corridor: the three native counts were \((4,8,8)\) in fibers of size \(8\), with four distinct empty-boundary images. A cyclic extension with the multiplicities in the preceding table gave counts \((126,128,128)\) in fibers of size \(128\), with two distinct images. These calculations are auxiliary checks; the proof and the explicit allocation above do not depend on them.

To pass from a fixed fiber to the random-current measure, multiply each labeled allocation by the common total-current factor, sum over totals, and then perform the original nonnegative source contraction. This uses the original pairing partition weights, rather than equally weighted independently normalized pairing experiments. The comparison can identify the part of the physical fourth defect carried by native odd-source intersection; it does not provide a scale-uniform positive value for that defect, uniqueness of a field limit, or conformal covariance.
