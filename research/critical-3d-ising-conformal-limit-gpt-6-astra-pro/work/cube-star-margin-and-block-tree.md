# A strong source margin on the cube and arbitrary articulation trees

Ising 3.3.1. Research date: 2026-10-07. Inspected remote baseline: `e9edc94d1622c33f8b807ad1bb9c20044298184e`. Original obligation investigated: O3. The prescribed critical cubic-lattice CFT proposition remains unresolved.

The earlier [articulation proof](articulation-current-transfer.md), Sections 2 and 5, gives an exact one-vertex gluing identity and explicitly leaves open a stronger source-star inequality on the homogeneous cube. That stronger inequality would allow different attachment vertices in a tree of blocks, whereas its proved root Gram condition covers only a common-root bouquet (with the separate bridge extension). The present batch supplies the missing all-source, all-coupling cube certificate, and applies the exact gluing identity without accumulating a loss per block. The gluing formula, current recurrence and previous factor-two cube certificate are inherited tools, not new discoveries in this batch.

The new positivity certificate uses weighted squares in the nonnegative source variables, four rational coupling intervals and exact rational linear systems. No floating optimization, numerical temperature grid or assumed coefficient sign is used in its replay. The same stronger inequality is false on a six-cycle; this scope warning remains part of the result.

[Certificate recipe](../input/certificate/cube-star-margin-recipe.json) | [Checker](../checks/check_cube_star_margin.py) | [Source record](../input/sources/cube-star-margin-and-block-tree.json) | [Self-review](review-cube-star-margin-and-block-tree.md)

## 1. Original experiment and statement

Let H be a finite, free, zero-field pair Ising ferromagnet with finite nonnegative couplings. For a nonzero nonnegative source w define

\[
 M=\sum_iw_i\sigma_i,\quad V=E_HM^2,\quad F_i=E_H[M\sigma_i],
 \quad D=3V^2-E_HM^4,\quad\delta=D/(2V^2).
 \tag{1}
\]

For each of two independent source pairs use the original ordered law `w_a w_b G_H(a,b)/V`. An augmented sample consists of a sourced current with boundary a triangle b and an independent sourceless current, both on H. Retain the complete positive-support component of the marked a. If a=b, the parity boundary is empty but the mark is retained. Let Theta be the direct intersection probability of TWO independently sampled augmented components. This uses four currents; delta is the physical meeting probability using only two sourced currents. They are distinct experiments. Infeasible pairs have zero original weight.

Write the unnormalized quantities

\[
 N_H(w)=V^2\Theta_H(w),\qquad
 L_H(w)=\sum_iw_iF_i^3,\qquad
 J_H(w)=D_H(w)-N_H(w)-L_H(w).
 \tag{2}
\]

All are homogeneous quartic source polynomials and are defined to be zero for the zero source. No normalized zero-source experiment is needed.

**Theorem 1 (computer-assisted, isolated homogeneous cube).** Let H be the eight-vertex cube Q_3, with vertices 0,...,7 in binary coordinates and an edge whenever two labels differ in one bit. All twelve edges have the same coupling K=atanh(t), where 0<=t<1. For EVERY w>=0,

\[
 \boxed{J_{Q_3}(w)\ge0.}                                  \tag{3}
\]

The theorem is uniform in t and in all eight source coefficients, including zero source coefficients and repeated source labels. It does not assert the same inequality for twelve independently variable couplings, nonzero magnetic fields or a cube with a general exterior.

**Theorem 2 (arbitrary finite articulation tree).** Start from any finite number of homogeneous cube blocks as in Theorem 1, arbitrary finite-coupling single-edge blocks, and single vertices. Repeatedly join two previously disjoint graphs by identifying exactly ONE chosen vertex, with no other identifications or added edges. Attachment vertices may differ at every step, including several different vertices of a given cube. Couplings can differ from one cube to another and on all single-edge blocks. All source coefficients throughout the resulting graph are arbitrary and nonnegative. Then

\[
 \boxed{J_H(w)\ge0,\qquad
 \delta_H\le\Theta_H\le
 2\delta_H-\frac{\sum_iw_iF_i^3}{V^2}<2\delta_H.}           \tag{4}
\]

The strict inequality concerns nonzero w. The constants do not grow with the number of blocks, articulation depth, source size or vertex degree. In particular delta_N->0 implies Theta_N->0 on any sequence of these graphs, with no hypothesis on how their block count grows. The converse follows from delta_N<=Theta_N.

The construction describes an arbitrary tree of blocks, not merely cubes sharing one common root. It can also include source-bearing paths of single-edge blocks between cubes. A disconnected union is allowed by summing its unnormalized quantities. Cubes sharing an edge or face, and extra edges between different branches, are outside the construction. A usual connected cubic-lattice box is not a tree of such articulation blocks.

## 2. Exact numerator reconstructed from finite Ising weights

This section reconstructs the component recurrence already in [source-averaged current transfer](source-averaged-current-transfer.md), Section 2, and the cube polynomial builder in [articulation transfer](articulation-current-transfer.md), Section 4. The extra subtraction of L and its positivity certificate are the new parts.

For an induced vertex set S of Q_3 let e(S) count its edges, and define the high-temperature polynomials

\[
 z_S(A;t)=\sum_{\substack{\eta\subset E(S)\\\partial\eta=A}}t^{|\eta|},
 \quad z_S=z_S(\varnothing;t),\quad z_\varnothing=1,
\]
\[
 h_S(w;t)=\sum_{i,j\in S}w_iw_jz_S(i\mathbin\triangle j;t),
 \quad h_4(w;t)=\sum_{i,j,k,l\in H}w_iw_jw_kw_l
 z_H(i\mathbin\triangle j\mathbin\triangle k\mathbin\triangle l;t).
 \tag{5}
\]

The sums are ordered. Source occurrences cancel only in the parity boundary, not in their weights. The empty current partition is `Z_0(S)=z_S/(1-t^2)^(e(S)/2)`, so its square and the source variance are

\[
 W(S)=\frac{z_S^2}{(1-t^2)^{e(S)}},\qquad V_S=h_S/z_S.
 \tag{6}
\]

Let B_w(S) be the raw weight of a sourced and a sourceless current whose marked union component is connected and spans S, with the sourced pair contracted against w. Complete-component decomposition gives

\[
 W(S)V_S=\sum_{\varnothing\ne T\subseteq S}B_w(T)W(S\setminus T).
 \tag{7}
\]

Both current counts on every edge leaving their full marked component are zero. All outside currents are sourceless, which proves the factors and absence of extra crossing weights in (7). This is a partition of the full raw current sum, not a cutoff in current multiplicity. A singleton contributes B_w({i})=w_i^2.

Put `b_S=(1-t^2)^e(S) B_w(S)`. The polynomial recursion is

\[
 b_S=z_Sh_S-\sum_{\varnothing\ne T\subsetneq S}
 b_Tz_{S\setminus T}^2(1-t^2)^{e(S)-e(T)-e(S\setminus T)}.
 \tag{8}
\]

Let U be the full cube vertex set and define

\[
 c_S=b_Sz_{U\setminus S}^2(1-t^2)^{e(U)-e(S)-e(U\setminus S)}.
 \tag{9}
\]

The source-weighted complete-component measure mu=V Q has mass `mu(S)=c_S/z_U^2`. Thus the disjoint-component contribution to mu tensor mu is `sum_(S cap T=empty)c_S c_T/z_U^4`, with all ORDERED nonempty disjoint S,T. Since its total mass is V^2,

\[
 \boxed{z_U^4 J_H(w)=
 2h_U^2z_U^2-h_4z_U^3+
 \sum_{S\cap T=\varnothing}c_Sc_T
 -z_U\sum_iw_i\left(\sum_j w_jz_U(i\mathbin\triangle j)\right)^3.}
 \tag{10}
\]

In the disjoint sum S,T are nonempty. The factor z_U on the last term follows from F_i having denominator z_U. Denote the right side by P(t,w). The cube partition is

\[
 z_U(t)=1+6t^4+16t^6+9t^8>0.
 \tag{11}
\]

The coupling degree of P is at most 48: (8) has degree at most 2e(S), (9) at most 2e(U)=24, and every term in (10) has degree at most 4e(U). This degree budget is also checked directly. There are exactly 330 degree-four source monomials on eight variables, in 19 orbits of the 48 cube automorphisms. Every orbit-member polynomial, not just a sampled representative, is checked for equality.

## 3. Exact nonnegative certificate for all couplings and sources

Plain source/coupling coefficient positivity fails for P. For example, the coefficient of `u^2 w_0^2 w_1^2` in `(1+u)^48 P(u/(1+u),w)` is -2. Discarding the negative coefficient or testing a grid of source values would not prove (3).

The certificate instead uses the following explicitly nonnegative polynomials, only for w>=0:

\[
 S_{i,j;k,l;a,b}(w)=\sum_{g\in\operatorname{Aut}(Q_3)}
 w_{g(i)}w_{g(j)}\,[a w_{g(k)}-b w_{g(l)}]^2,\qquad a,b>0.
 \tag{12}
\]

The group sum contains all 48 automorphisms with their multiplicities. Let O_r be the sum of the DISTINCT source monomials in the orbit with representative r. It too is nonnegative on the nonnegative orthant. The checker constructs (12) from its factors rather than accepting a stored expanded vector.

Partition [0,1] into the four closed rational intervals

\[
 [0,1/4],\quad[1/4,1/2],\quad[1/2,3/4],\quad[3/4,1].
 \tag{13}
\]

For one interval [a,b], choose their common positive denominator q and write a=A/q, b=B/q. Use

\[
 t=\frac{A+Bu}{q(1+u)},\qquad u\ge0,
\]
\[
 \mathcal P_{a,b}(u,w)=q^{48}(1+u)^{48}
 P\left(\frac{A+Bu}{q(1+u)},w\right)
 =\sum_{d=0}^{48}u^d P_{a,b,d}(w).
 \tag{14}
\]

All transformed coefficients are integers. Each of the 196 source-quartic coefficient polynomials has an exact decomposition

\[
 \boxed{P_{a,b,d}(w)=\sum_j\alpha_{a,b,d,j}S_j(w)
                  +\sum_{r}\beta_{a,b,d,r}O_r(w),
 \qquad\alpha_{a,b,d,j},\beta_{a,b,d,r}\in\mathbb Q_{\ge0}.}
 \tag{15}
\]

Here is the complete deterministic specification of its coefficients, so no stored pass flag or numerical solver is part of the certificate. The JSON recipe lists the 19 source representatives, 16 small recipes, and one recipe index for each of the 49 coefficients on each interval. A small recipe contains some generators (12) and the same number of selected representative rows. Reconstruct the actual target coefficients from (5)--(10),(14), solve the resulting square rational system for the generator multipliers alpha, and set beta to the remaining coefficients. The checker verifies nonsingularity, alpha>=0, beta>=0, and the equality of ALL 330 source coefficients. It does not assume that solving the selected rows proves the other rows.

The complete replay contains 911 nonnegative square multipliers and 2487 strictly positive monomial multipliers; zero multipliers are allowed. It verifies 4*49*330=64680 source-coefficient identities. The optional `--certificate` output lists every reconstructed rational multiplier, not just the compact selection recipe. The ordinary replay uses only standard-library integer and rational arithmetic; it does not call an optimizer, SymPy or floating arithmetic.

For each finite u>=0, (15) proves P(t,w)>=0. The right endpoint b follows by polynomial continuity, or from the nonnegative leading coefficient. The intervals cover every 0<=t<1, and z_U>0. This proves Theorem 1. The t=1 polynomial endpoint may be checked as a limit but is not a finite Ising coupling. Arbitrary real nonnegative source weights are covered by the polynomial identity, not by a rational-weight density assumption.

Floating linear optimization was used only to discover useful generator choices. Its approximate multipliers are not used or accepted in the proof. Three boundary coefficient reconstructions initially had insufficient numerical support resolution; exact pair-square elimination supplied their final recipes. No coefficient, expected sign, tolerance or physical definition was changed. In particular (15) can be verified without reproducing the search.

## 4. Exact articulation closure of the full source-star margin

For completeness, the relevant prior one-vertex gluing argument is reconstructed. Let H=A union B, where A and B share exactly one vertex r, no edges and no other connection. Split the nonnegative source into w_A+w_B, counting its root coefficient once. Put

\[
 a=E_A[M_A\sigma_r],\quad b=E_B[M_B\sigma_r],\quad y=a+b,
 \quad \widehat w_A=w_A+b e_r,\quad\widehat w_B=w_B+a e_r.
 \tag{16}
\]

All effective source coefficients remain nonnegative. They are coefficients of an observable, not magnetic fields or changed bonds. The exact identity already proved in the earlier articulation note is

\[
 (D-N)_H(w)=(D-N)_A(\widehat w_A)+(D-N)_B(\widehat w_B)-y^4.
 \tag{17}
\]

One derivation retains the nontrivial crossing source sectors as follows. On either block let mu_w=VQ_w, let rho be the augmented probability law rooted with a repeated source r,r, and let nu_w be the raw root-to-source measure `sum_i w_i G(r,i) Q^(ri,empty)`. It has mass a on A (b on B), and all its sets contain r. Define `j=<mu_w,nu_w>_cap`, `k=<mu_w,rho>_cap` and `T=-kappa4(M,M,M,sigma_r)`. The exact root-loading polynomials are

\[
 D(w+z e_r)=D+4Tz+12a^2z^2+8az^3+2z^4,
\]
\[
 N(w+z e_r)=N+4jz+(2k+4a^2)z^2+4az^3+z^4.              \tag{18}
\]

The first uses the repeated-spin identities. For the second use `mu_(w+ze_r)=mu_w+2z nu_w+z^2 rho`, the one-visit identity `mu_w(r in K)=a^2`, and the fact that all nu/rho sets contain r.

Conditional on sigma_r the spin blocks are independent. Their even conditional moments are their zero-field moments and their odd ones equal sigma_r times the root-inserted moment. Expanding gives

\[
 D_H=D_A+D_B+4bT_A+4aT_B+12a^2b^2.
 \tag{19}
\]

For currents, parity at r in each block is determined by the other source occurrences in that block. Restricted currents factor with those prescribed boundaries. Sorting the four ordered source occurrences gives

\[
 N_H=N_A+N_B+4b j_A+4a j_B+2b^2 k_A+2a^2 k_B+2a^2b^2.
 \tag{20}
\]

In the 2+2 allocation, two cross-block source pairs meet at r. For one within-block source pair in each side, contact can also occur after just ONE of their augmented components reaches r and extends into the other block. Its contribution is `b^2 k_A+a^2 k_B-a^2b^2` for each of two orientations. Requiring both original components to reach r would incorrectly remove these terms. Equations (18)--(20) give (17). Allocated root weights follow by polynomial expansion, including repeated marks.

The full source potential on A is `G_A widehat w_A`, and on B it is `G_B widehat w_B`. This follows by conditioning on sigma_r; attaching a free zero-field block leaves within-block spin correlations unchanged. Hence

\[
 L_A(\widehat w_A)+L_B(\widehat w_B)=L_H(w)+y^4.
 \tag{21}
\]

At the root the two effective source coefficients sum to the original coefficient plus a+b, while the root potential is y. This proves the extra y^4 exactly, with no inequality or source normalization change. Combining (17),(21) gives

\[
 \boxed{J_H(w)=J_A(\widehat w_A)+J_B(\widehat w_B).}       \tag{22}
\]

The older note already identified the usefulness of the stronger L invariant for general gluing. Equation (22) records its elementary algebra explicitly; its application becomes available here because (3), the previously missing cube premise, has been certified.

For a single edge with t=tanh K and endpoint source weights p,q,

\[
 J_{\mathrm{edge}}(p,q)
 =t(1-t^2)pq\big[(p-q)^2+2(1-t)pq\big]\ge0.             \tag{23}
\]

A single vertex has J=0. Theorem 1 and (22) therefore propagate J>=0 through EVERY finite gluing step, regardless of the next attachment vertex. No preservation of a special-root Gram condition is required. Independent disconnected components add D,N and L: cross-component source pairs have zero correlation and components in different trees cannot collide. Finally L>=sum_i w_i^4>0 for nonzero w because F_i>=w_i, and the standard physical/augmentation lower comparison gives (4). This completes Theorem 2.

## 5. Scope guard and the next original obstruction

The stronger margin (3) is NOT a theorem for every finite ferromagnet. The already published [minimum-cut source benchmark](mincut-contact-and-source-benchmark.md), Section 4, gives a homogeneous six-cycle at t=24/25, with weights one at opposite vertices and zero elsewhere. Direct replay in the new checker gives

\[
 J=-\frac{140057232131897394430881687552}
 {35886374018119907493228702810734401}<0,                 \tag{24}
\]

while D-N is strictly positive. This refutes only the stronger invariant, not the possible general factor-two comparison. It is preserved as a negative control rather than replaced by a more convenient theorem hypothesis after testing.

Nor can L be replaced by a single root fourth power. On one edge with t=3/5, source (1,1/10) and root 0,

\[
 D-N-F_0^4=-1166/390625<0,\qquad J\ge0.                \tag{25}
\]

The full source sum in L is essential to the additive gluing formula. A scalar root bound or a fixed-endpoint pairing average is not a substitute for it. For example on a homogeneous path with four positions 0,m,2m,3m, source-weighted averaging over just the three formal pairings leaves the augmentation/physical ratio `1+m(1-t^2)/3`, which is unbounded. This follows from the earlier forest relay formula; it is a guard, not a new critical estimate.

This batch establishes an all-source comparison on arbitrarily large graphs containing many genuine cubic blocks and extends the previous common-root bouquet to different articulation vertices. It does not prove a comparison on cubes sharing edges/faces, on a general cyclic graph, or on the original infinite critical lattice. No inequality permits erasing those additional connections or replacing their environment by these articulation graphs. The preceding cycle-cut result already rules out a vanishing-hit-cost deterministic forest replacement in a macroscopic positive-source critical cube.

The remaining route requires a source-preserving interaction estimate across a separator with more than one vertex (or a different positive native-capacity mechanism). The new invariant need not be stable under those operations, as (24) warns. There is no independent positive critical fourth defect here. Fixed pure-power normalization, full-sequence field convergence, the final OS conjunction and complete conformal covariance remain unresolved.

## 6. Executed verification and maintenance boundary

The polynomial construction follows the pinned existing high-temperature/current recurrence, so it is not falsely called independent of that recurrence. The new exact SOS replay verifies it for every source and coupling as described in Section 3. Separately, a hash-pinned, unchanged earlier oracle sums integer currents in the three exact classes zero, positive-even and odd, with weights 1, cosh(K)-1 and sinh(K). Integer OR convolutions compute the two-current support distributions. They do not use the component polynomial recurrence.

At each of t=3/5 and 24/25 on the full eight-vertex cube, 531441 single-current count-class states independently recover every source parity partition and 9180 source-quadratic component coefficients. Direct spin sums check source variances and fourth moments for nonuniform, sparse, and single-site sources; raw current collisions then match (10). The single-site margin is exactly zero. These two temperatures are regression checks only; the all-temperature result is the exact certificate, not interpolation between them.

Two additional genuine gluings, one involving a triangle and square and another a chain of three triangles with different articulation vertices, check D, N, L and J identities separately with nonuniform sources and couplings. They test the general algebra and do not imply a cube-tree result without (3). The six-cycle and root-only failures above are exact rational computations. The cube's failed plain coefficient sign is retained; weighted squares and interval subdivision are essential parts of the successful certificate.

Evidence consists of a computer-assisted finite polynomial proof, an analytic block-tree theorem, mathematical self-review and independent finite spin/current computations. It is not an independent-agent review, an external referee report or proof-assistant certification. Every peer unit is read-only and equal-status. Only the new Ising 3.3.1 batch is writable. Ordinary Git transport failed local DNS; no complete checkout or repository-wide consistency run was obtained, and central generated views are not claimed regenerated. No verification rule was weakened. Actual publication, concurrent-parent checks and replay/read-back hashes are recorded in the delivery manifest.
