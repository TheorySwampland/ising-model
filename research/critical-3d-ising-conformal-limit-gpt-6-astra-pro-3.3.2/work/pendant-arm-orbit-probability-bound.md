# Original-law probability cost of two pendant arms

Unit Ising 3.3.2. Batch144, 2026-10-13 UTC. The complete PAT1--7 manuscript received conditional independent nonauthor PASS with zero required changes; root actually read and accepted that report at2026-10-13 10:55:30 UTC. Its explicit RRT143/ARM143 premises were accepted and published at26d4cbe15b0d4dcd51595edfdf5af7a486bb0339. Original target OPEN.

## 1. Translation-orbit probabilities retain the original law

Fix 0<beta<beta_c, q=tanh(beta), c=q^(-1), and the same original endpoint-mixture law Q of RRT143. For a finite connected induced set H, write [H] for its translation orbit, and let p_beta([H]) be the probability that the complete root component belongs to that orbit. Every translate containing0 is H-u for exactly one u in H, because a nonempty finite set has no nonzero translation period. RRT6 therefore gives
\[
 p_\beta([H])
 =\sum_{u\in H}Q(H-u)
 =\frac{\alpha(H)R_H}{\chi_\beta},
 \qquad R_H=\sum_{u,v\in H}A_H(u,v)>0.
 \tag{PAT1}
\]
This is a sum of probabilities under the original Q, not a new law or a tilt.

Take a finite connected induced core H with distinct vertices a,b. Attach two disjoint induced pendant paths, each of length L>=1, so that the resulting full induced set S_L has exactly these core/path adjacencies and no edges between the paths. The cubes and outward arms of ARM143 satisfy these assumptions. The following argument is uniform in the core and its size. Put d=A_H(u,u)>0, h=A_H(a,b)>0, T_L=sum_(i=1)^L c^i and U_L=sum_(i,j=1)^L c^|i-j|.

## 2. The external partition ratio pays for the paths

In a finite free containing box Lambda, D_H=Lambda\H is the disjoint vertex union of D_S=Lambda\S_L and the two arm vertex sets. Each arm vertex set, with its core attachment edge removed, is an induced path with L vertices and L-1 edges. Their combined free zero-source current partition is
\[
 z_{\mathrm{arms}}^\varnothing=(\cosh\beta)^{2(L-1)}.
\]
Removing the edges between these two paths and D_S leaves a product of three free zero-field spin systems. For their added edges,
\[
 \frac{z_{D_H}^\varnothing}
 {z_{\mathrm{arms}}^\varnothing z_{D_S}^\varnothing}
 =E_{\mathrm{product}}\exp\!\left(\sum_{\mathrm{added}\ e}
             \beta\,\sigma_{e^-}\sigma_{e^+}\right)\ge1.
 \tag{PAT2}
\]
The inequality is Jensen's inequality: every added edge joins distinct factors, whose zero means make the expectation of the exponent zero. This is also valid at L=1, with arm partition1. No exterior source or boundary condition has changed.

Divide by the same z_Lambda^empty and use the fixed-finite-set limits that define alpha in RRT5. Squaring gives
\[
 \alpha(S_L)\le
 \frac{\alpha(H)}{(\cosh\beta)^{4(L-1)}}.
 \tag{PAT3}
\]
Only fixed beta,H,L limits are taken here. The subsequent constants can nevertheless be bounded uniformly over all beta<beta_c.

## 3. A uniform core-independent probability bound

The exact ordered source sum of ARM2 is
\[
 R_{S_L}=(\sinh\beta)^{4L}
 \left\{R_H+2[r_H(a)+r_H(b)]T_L+2dU_L+2hT_L^2\right\}.
 \tag{PAT4}
\]
This bridge calculation works for any core satisfying the stated geometry. Because a and b are distinct and all connected-source matrix entries are nonnegative,
\[
 r_H(a)+r_H(b)\le R_H,\qquad
 2d\le R_H,\qquad 2h\le R_H.
\]
The first inequality sums two distinct rows; the second uses at least two diagonal entries; the third uses the two ordered entries A_H(a,b)=A_H(b,a)=h. Also U_L<=T_L^2, term by term, since |i-j|<=i+j.

Using PAT1, PAT3 and PAT4, the orbit probability ratio consequently satisfies
\[
\begin{split}
 \frac{p_\beta([S_L])}{p_\beta([H])}
 &\le(\cosh\beta)^4q^{4L}
       \left(1+2T_L+U_L+T_L^2\right)\\
 &\le2(\cosh\beta)^4q^{4L}(1+T_L)^2\\
 &\le \frac{2(\cosh\beta)^4}{(1-q)^2}\,q^{2L}.
\end{split}
 \tag{PAT5}
\]
For the last step, 1+T_L=sum_(i=0)^L q^(-i)<=q^(-L)/(1-q). The denominator in the ratio is positive by RRT6. All factors from the two arm paths, their repeated sources and the whole ordered source sum remain present.

Let q_c=tanh(beta_c)<1 and
\[
 C_*=\frac{2(\cosh\beta_c)^4}{(1-q_c)^2}<\infty.
\]
Monotonicity of tanh and cosh then gives the uniform estimate
\[
 \boxed{\quad
 p_\beta([S_L])\le C_*q_c^{2L}p_\beta([H])
 \quad\text{for all }0<\beta<\beta_c.
 \quad}
 \tag{PAT6}
\]
No critical exponent, current simulation or numerical value of beta_c is used.

## 4. Summing a specified family, with its multiplicity exposed

Let (H_j) be a finite or countable family of distinct translation orbits of admissible cores. For each core and each L, specify at most one admissible pair of arms, producing S_(j,L). Then for every integer ell>=1, the union bound and the disjointness of the core-orbit events give
\[
 \boxed{\quad
 Q\{[C_0]\in\{[S_{j,L}]:j,\ L\ge\ell\}\}
 \le \min\!\left(1,\frac{C_*q_c^{2\ell}}{1-q_c^2}\right).
 \quad}
 \tag{PAT7}
\]
Indeed sum_j p_beta([H_j])<=1 and sum_(L>=ell)q_c^(2L)=q_c^(2ell)/(1-q_c^2). The output orbits need not be distinct: the union bound already accounts for possible coincidences. The one-arm-pair-per-core-and-length condition is essential; arbitrary choices require their actual multiplicity in this sum.

For example, take one lattice cube of each odd side length>=3 and attach arms at the centers of its two faces orthogonal to the first coordinate, directed outward. This is an admissible family containing the ARM core selection after enlarging the centered cube as needed. A single prescribed length L_j>=ell per core has the sharper bound C_*q_c^(2ell), without the geometric-sum denominator.

## 5. What is and is not learned

The ARM pointwise obstruction can be realized with arbitrarily long finite arms. PAT7 shows that any specified family of this type has a uniform original-Q probability cost that decays exponentially in the minimum arm length. This uses the actual original component law, including the external partition factor, rather than an auxiliary distribution.

This estimate does not cover every component with small
theta_S=(sum_p r_S(p)a_S(p))/(R_S kappa_S).
There is no proved implication from theta_S<t to membership in the specified pendant-arm family. Consequently PAT7 is not a lower-tail estimate for theta, does not prove E_Q kappa<=constant B, and does not supply the joint response lower estimate. It explains why an exact pointwise counterexample cannot by itself refute an annealed comparison.

## 6. Formation and source boundary

Root formed PAT1--7 analytically from the exact RRT143 component factor and the ARM143 bridge sum. /root/forest_response_frontier supplied complete joint forming scrutiny; root actually read and accepted the full report at2026-10-13 10:39:39 UTC, with zero required changes and zero independent votes. /root/remote_after133_delta independently reviewed the complete111-LF object during2026-10-13 10:32:48--10:43:24 UTC and returned conditional PASS with zero required changes; root actually read and accepted the complete report at2026-10-13 10:55:30 UTC. That review uses the explicit RRT/ARM premises and is not a new independent vote on either earlier proof. The [complete review reader](review-pendant-arm-orbit-probability-bound.md) and [source records](../input/batch144-source-records.json) preserve the actual messages, objects and receptions. No extra posterior gate is imposed.

No new primary-source, ancestor or peer proof adoption is involved. No mathematical programs, numerical probes, simulations, graph/current enumeration, CAS, formal checkers or received helpers were used. All other13 units remain equal and read-only. Original target OPEN.
