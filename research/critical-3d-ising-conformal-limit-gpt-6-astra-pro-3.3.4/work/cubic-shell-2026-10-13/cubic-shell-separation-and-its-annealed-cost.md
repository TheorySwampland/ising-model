# Cubic shell separation and its annealed cost

Unit: Ising 3.3.4. Formation-side authors: /root/audit_root_star and root; proof writer: /root/audit_root_star. Date: 2026-10-13, Asia/Shanghai. Status: frozen analytic draft awaiting a complete independent review. Original non-Gaussian conformal-limit problem **OPEN**.

This continuation tests whether the previous finite diamond calibration can survive the actual cubic support, its exterior paths, its source parity, and its original full Gaussian normalization. It does: at every sufficiently large real radius, a finite prescribed-current event has positive probability in the original critical law, and on it the old path/tree budget stays macroscopically large while the mandatory-color budget and true conditional excess vanish after normalization. The exact event is also exponentially rare, and its entire original, and admissibly selected, annealed contribution vanishes. This is a conditional separation of criteria, not an estimate for typical critical geometry or a failure of the original scaling conjecture.

Root suggested the six-sector shell refinement, aggregated-interface threshold, crude Gaussian normalization route, vacuum partition lower-bound route, diagonal-likelihood extension, and all-real-radius refinement. The writer supplied and checked the construction and proofs below, including the full exterior bound and the exponential upper probability. Formation and actual source-reading scope are recorded separately. No mathematical program, enumeration or simulation was used.

## 1. Original law and inherited budgets

Use the original nearest-neighbor free critical Ising model on \(\mathbb Z^3\), with its fixed coupling \(J=\beta_c>0\). Keep the original generating marks \(a,b\), independent original target marks \(x,y\), currents, ordinary completion, and full pre-color record \(\mathscr D\) from WPV/DE/RS. Write
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 W_R=\sum_z w_R(z),\quad
 V_R=\sum_{z,t}w_R(z)w_R(t)G(z-t),\quad
 \pi_R(z,t)=w_R(z)w_R(t)G(z-t)/V_R .
 \tag{CS1}
\]
The generating and target priors are \(\pi_R\); given the generating pair, the two independent currents have the original source-plus-vacuum laws. In particular \(a=b=0\) gives two vacuum currents and has generating-prior probability \(1/V_R\). All target labels, including coincidences, remain present. The field extension \(\overline P_R\) preserves this pre-color law \(P_R\).

For complete raw components \(K_0,K_1,\ldots\), with \(a\in K_0\), put \(x_i=W_{K_i}\). Their complete original-edge quotient has interface multiplicities \(m_{ij}\) and
\[
 s_{ij}=1-e^{-2Jm_{ij}},\qquad r_{ij}=s_{ij}/2.
 \tag{CS2}
\]
Use exactly DE's simple-path sums \(S_{0i}\), minimal three-terminal tree sums \(L_{0ij}\), and coefficients \(u_i=\min(1,S_{0i})\), \(v_{ij}=\min(u_i,u_j,L_{0ij})\). Their budget is
\[
 B_0=\sum_{i\ne0}(2x_0x_i+x_i^2)u_i
       +2\sum_{0<i<j}x_ix_jv_{ij}.
 \tag{CS3}
\]
MC's \(M_i\) consists of the nonroot raw vertices on every finite simple quotient path from \(0\) to \(i\), including \(i\). The mandatory budget \(B_{\rm mand}\) uses coefficients \(2^{-|M_i|}\) and \(2^{-|M_i\cup M_j|}\) in this same polynomial. MC's \(\widehat B\) additionally takes the minima with the original path/tree coefficients. The already proved, same-kernel contract is
\[
 0\le E_{\overline P_R}[A_\Omega^2-x_0^2\mid\mathscr D]
 \le\widehat B\le\min(B_0,B_{\rm mand}),\qquad B_0\le W_R^2-x_0^2.
 \tag{CS4}
\]
This uses independent fair colors on complete raw components and the original equal-color augmentation coins; it is not an independent replacement law on all quotient edges.

Only the elementary Gaussian and Ising bounds are needed:
\[
 cR^3\le\sum_z w_R(z)^2\le V_R\le W_R^2\le CR^6,\qquad R\ge1.
 \tag{CS5}
\]
Indeed \(G(0)=1\), \(0\le G\le1\), the diagonal sum has order \(R^3\), and the product of three one-dimensional Gaussian sums bounds \(W_R\) by \(CR^3\). The diagonal lower bound can be obtained just by summing over \(\{|z|_\infty\le\lfloor R\rfloor\}\). No infrared bound, susceptibility exponent or scaling limit is used.

## 2. Why the original exterior matters

Here is the finite-component topological constraint behind this test. For any partition of \(\mathbb Z^3\) into finite connected raw components, its nearest-neighbor quotient is connected and locally finite. Deleting finitely many quotient vertices is equivalent, at the level of connected components, to deleting their finite union \(U\) in the lattice: each remaining raw component stays inside one component of \(\mathbb Z^3\setminus U\), lattice paths project, and finite quotient paths lift through the connected raw components.

A cube contains \(U\), and the exterior of that cube is connected. Consequently \(\mathbb Z^3\setminus U\), and hence the quotient after the deletion, has exactly one infinite component. Finiteness of individual raw components ensures that an infinite lattice component corresponds to infinitely many quotient vertices. Thus this quotient is one-ended. A proper mandatory raw component, distinct from the endpoints, can separate them only by putting at least one endpoint in a finite cavity of its lattice complement. It need not enclose the root; a target cavity is another possibility.

This observation prevents importing the generic diamond picture merely by placing its paths in a finite lattice region and forgetting the remaining edges. The next construction uses complete enclosing lattice shells. Their root cavities are explicitly nested cubes, so all exterior bypasses are excluded by actual raw components. The quantitative proof below needs no size estimate for exterior raw components; after the prescribed cut they remain wholly outside the constructed region.

## 3. A supported cubic shell configuration

Fix an integer \(L\ge1\), depending only on \(J\), sufficiently large that
\[
 \underline r=\tfrac12\bigl(1-e^{-2J(2L+1)^2}\bigr),
 \qquad q=6\underline r^{\,2}>1.
 \tag{CS6}
\]
This is possible since \(\underline r\) tends to \(1/2\). For every real \(R\ge L+2\), put
\[
 n=n(R)=\left\lfloor\frac{R-L}{2}\right\rfloor\ge1,\qquad
 N=L+2n,\qquad N\le R<N+2.
 \tag{CS7}
\]
Thus \(N\asymp R\), with constants allowed to depend on \(L\). Write \(\Lambda_r=\{z:|z|_\infty\le r\}\) and \(S_r=\{z:|z|_\infty=r\}\). Partition \(U_n=\Lambda_N\) into the root cube \(\Lambda_L\), the full even shells \(F_k=S_{L+2k}\), \(1\le k\le n\), and six sectors of each intervening odd shell \(S_r\), \(r=L+2k-1\):
\[
 \begin{aligned}
 C_{1,\pm}(r)&=\{(\pm r,z_2,z_3): |z_2|,|z_3|\le r\},\\
 C_{2,\pm}(r)&=\{(z_1,\pm r,z_3): |z_1|\le r-1,\ |z_3|\le r\},\\
 C_{3,\pm}(r)&=\{(z_1,z_2,\pm r): |z_1|,|z_2|\le r-1\}.
 \end{aligned}
 \tag{CS8}
\]
These disjoint rectangles cover the shell: choose the first coordinate, in order \(1,2,3\), attaining absolute value \(r\). Each rectangle is connected. Full shells and the root cube are connected as well.

Every sector has at least \((2r-1)^2\) nearest-neighbor edges to the inner full shell \(S_{r-1}\), or to the root cube when \(k=1\): use the sector vertices whose two tangential coordinates have absolute value at most \(r-1\), and take their inward normal edges. Its outward normal edges give at least this many edges to \(S_{r+1}\). Hence both quotient interface weights \(r_{ij}\) for each of these six two-step branches are at least \(\underline r\). Additional original adjacencies among sectors are retained and only increase the path/tree sums used for a lower bound.

Prescribe the following counts for **each** of the two integer currents. An edge with both endpoints in the same partition member has count \(2\). Every other edge with at least one endpoint in \(U_n\) has count \(0\), including every edge leaving \(U_n\). Counts outside this finite incident-edge set are unrestricted. Let \(F_n^{\rm cur}\) be this two-current cylinder event, and define the original pre-color event at radius \(R\) by
\[
 E_R=\{a=b=0\}\cap F_{n(R)}^{\rm cur}.
 \tag{CS9}
\]
All prescribed counts are even, so they contribute zero source parity at every vertex. The positive edges connect precisely each specified partition member, and all crossing edges have zero count. Those members are therefore **complete** raw components on \(E_R\), regardless of the exterior currents. In particular \(K_0=\Lambda_L\). The ordinary completion and the independent original target prior remain unrestricted. The full source is \(w_R\), not a restriction to \(U_n\).

## 4. Exact positive support and exponential rarity

Let \(m_n\) be the number of original edges with at least one endpoint in \(U_n\), and \(k_n\le m_n\) the number prescribed positive for one current. Direct edge counting gives
\[
 m_n=6(N+1)(2N+1)^2\asymp R^3.
 \tag{CS10}
\]
There are \(6N(2N+1)^2\) internal edges and \(6(2N+1)^2\) exiting edges.

For a free finite outer box \(\Gamma\) containing \(U_n\) and all its incident edges, use the vacuum integer-current partition function \(Z^\varnothing_\Gamma\). Zero cut counts imply the exact one-current event probability
\[
 \mathbb P^\varnothing_\Gamma(F_n^{\rm one})
   =(J^2/2)^{k_n}
       \frac{Z^\varnothing_{\Gamma\setminus U_n}}{Z^\varnothing_\Gamma}.
 \tag{CS11}
\]
The exterior has vacuum sources, because every fixed count incident to it is even. The usual finite spin expansion is the elementary identity
\[
 Z^\varnothing_\Gamma
 =2^{-|V(\Gamma)|}\sum_\sigma
       \exp\!\left(J\sum_{uv\in E(\Gamma)}\sigma_u\sigma_v\right).
 \tag{CS12}
\]
Bound each of the \(m_n\) incident interaction factors by \(e^J\) and sum over the \(U_n\) spins to get the upper partition bound below. For the lower bound, independently allow every incident current count to range over all nonnegative even integers; such counts preserve zero source parity, and each contributes the factor \(\cosh J\). Every exterior vacuum current is then admissible. Thus
\[
 (\cosh J)^{m_n} Z^\varnothing_{\Gamma\setminus U_n}
 \le Z^\varnothing_\Gamma
 \le e^{Jm_n} Z^\varnothing_{\Gamma\setminus U_n}.
 \tag{CS13}
\]
Define fixed constants
\[
 a_J=e^{-J}\min\{1,J^2/2\}>0,\qquad
 h_J=\frac{\max\{1,J^2/2\}}{\cosh J}<1 .
 \tag{CS14}
\]
The strict inequality follows from \(\cosh J>1+J^2/2\) for \(J>0\). Equations CS11--13 give \(a_J^{m_n}\le\mathbb P^\varnothing_\Gamma(F_n^{\rm one})\le h_J^{m_n}\).

Fix \(R\), and hence \(n\), before taking the original fixed-source free-current local limit. The event uses finitely many discrete integer counts, and the two bounds are uniform in the outer box, so they pass to that same prescribed limit. The two vacuum currents remain independent. Now restore the exact full Gaussian generating prior, and integrate the unchanged target prior and ordinary completion. The result is the original-law estimate
\[
 \boxed{\quad
 \frac{a_J^{\,2m_n}}{V_R}
 \le P_R(E_R)
 \le\frac{h_J^{\,2m_n}}{V_R}.
 \quad}
 \tag{CS15}
\]
This is positive support for every such real \(R\), together with exponential rarity in \(R^3\). It uses no infinite-volume conditioning on an exterior configuration and no source repair. No positive-probability simultaneous event over all radii is asserted. The rarity statement concerns this exact extensive \(0/2\) prescription, not every event displaying enclosing raw components.

## 5. Conditional separation with the full original Gaussian

On \(E_R\), every original path from the root cube to \(F_j\), or farther, must meet each preceding full shell. Contracting complete raw components preserves this necessity. In particular every quotient root-to-\(F_j\) path contains \(F_1,\ldots,F_j\).

For each stage choose one of its six odd-shell sectors. Concatenation gives \(6^k\) distinct simple quotient paths to \(F_k\), each of weight at least \(\underline r^{\,2k}\). Thus
\[
 S_{0,F_k}\ge q^k>1.
 \tag{CS16}
\]
For \(1\le i<j\le n\), every root-to-\(F_j\) path contains \(F_i\). A finite minimal tree joining the three terminals \(0,F_i,F_j\) is exactly such a simple path: its root-to-\(F_j\) subpath already joins every terminal, so any extra edge would contradict minimality. Conversely every such simple path is a minimal joining tree. Their products use the same interface weights. Consequently
\[
 L_{0,F_i,F_j}=S_{0,F_j}>1,\qquad
 u_{F_k}=v_{F_i,F_j}=1.
 \tag{CS17}
\]
Put \(X_k=W_{F_k}\). Since \(w_R\ge e^{-3/2}\) throughout \(U_n\) and \(|S_r|=24r^2+2\), summing the \(n\) even shells gives
\[
 \sum_{k=1}^n X_k\ge c_JR^3,\qquad
 B_0\ge\left(\sum_{k=1}^nX_k\right)^2
             +2x_0\sum_{k=1}^nX_k\ge c_JR^6.
 \tag{CS18}
\]
Here and below constants may change and depend on \(J\), including its fixed choice of \(L\), but not on \(R,n\) or exterior currents. For the shell-mass estimate, \(\sum_{k=1}^n(L+2k)^2\ge c n^3\) and \(R<L+2n+2\le(L+4)n\) suffice. Equations CS5 and CS18 give \(B_0/V_R\ge c_J'>0\) on the entire event.

The mandatory budget gives a different estimate while retaining all exterior Gaussian mass. Assign the six stage-\(k\) sectors and \(F_k\) to stage \(k\), and let their total mass be
\[
 t_k=W_{S_{L+2k-1}\cup S_{L+2k}}\le C_J(k+1)^2.
 \tag{CS19}
\]
Every component assigned to stage \(k\) has at least \(k\) mandatory nonroot vertices: the first \(k-1\) full shells and its own endpoint. The mandatory union for endpoints in stages \(k,\ell\) has at least \(\max(k,\ell)\) vertices. Every exterior component has all \(n\) full shells mandatory. These facts require no control of the component configuration outside \(U_n\).

Write \(z\) for the total Gaussian mass outside \(U_n\). Group the nonnegative terms of the mandatory polynomial by stages. The terms involving an exterior endpoint have coefficients at most \(2^{-n}\), so they are bounded by
\(2^{-n}[2(x_0+\sum_k t_k)z+z^2]\le2^{-n}W_R^2\). Therefore
\[
 \begin{aligned}
 B_{\rm mand}
 &\le 2x_0\sum_{k=1}^n t_k2^{-k}
       +\sum_{k,\ell=1}^n t_kt_\ell2^{-\max(k,\ell)}
       +2^{-n}W_R^2\\
 &\le C_J .
 \end{aligned}
 \tag{CS20}
\]
For the last inequality, \(x_0\le|\Lambda_L|\) is fixed, both polynomially weighted geometric series converge, and \(2^{-n}(L+2n+2)^6\) is uniformly bounded. For example the terms of the double series with maximum \(s\) are bounded by \(C_J(2s-1)(s+1)^4 2^{-s}\), a summable sequence. This includes every intermediary and exterior component, not only the full-shell spine.

Combining CS4, CS5, CS18 and CS20 proves the pointwise-on-\(E_R\) separation
\[
 \boxed{\qquad
 \frac{B_0}{V_R}\ge c_J'>0,\qquad
 \frac{E_{\overline P_R}[A_\Omega^2-x_0^2\mid\mathscr D]}{V_R}
 \le\frac{\widehat B}{V_R}\le C_JR^{-3}\longrightarrow0.
 \qquad}
 \tag{CS21}
\]
Unlike MC's finite generic graph calibration, this statement holds on positively supported events of the original critical cubic law, at every sufficiently large real \(R\), with its actual \(V_R\) and complete Gaussian source. Its role is limited: a pointwise conditional converse from small true excess, or small \(\widehat B\), to small \(B_0\) is false even on this original support.

## 6. The event does not pay for an original average

The unconditional contribution of these events is controlled in the opposite direction. CS4, CS5 and CS15 give
\[
 E_{P_R}\!\left[\frac{B_0}{V_R}\,1_{E_R}\right]
 \le\frac{W_R^2}{V_R^2}h_J^{\,2m_n}
 \le C_J e^{-c_JR^3}\longrightarrow0.
 \tag{CS22}
\]
The same bound holds with \(\widehat B\) or the conditional physical excess in place of \(B_0\). It cannot contradict convergence in probability or a favorable high-probability gate for \(B_0/V_R\); no estimate for the complement of \(E_R\) has been obtained.

There is a precise selected extension. The original likelihood, using all four physical labels, is
\[
 \xi_R=\frac{\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle}
                 {G(a-b)G(x-y)} .
 \tag{CS23}
\]
On \(E_R\), \(a=b=0\), hence the numerator is \(G(x-y)\), the denominator is \(1\cdot G(x-y)>0\), and \(\xi_R=1\) for every original target. For any unchanged nonnegative pre-color density \(0\le j\le\xi_R\), therefore \(j1_{E_R}\le1_{E_R}\). MC's conditioning rule and CS22 give
\[
 \begin{aligned}
 E_{\overline P_R}\!\left[
       \frac{j(A_\Omega^2-x_0^2)}{V_R}\,1_{E_R}\right]
 &\le E_{P_R}\!\left[\frac{j\widehat B}{V_R}\,1_{E_R}\right]\\
 &\le E_{P_R}\!\left[\frac{jB_0}{V_R}\,1_{E_R}\right]
 \le C_J e^{-c_JR^3}.
 \end{aligned}
 \tag{CS24}
\]
This is an unnormalized selected estimate. No positive selected-response mass is asserted, and division by a separately vanishing selection mass is not licensed by it.

The shell construction closes the unpaid-exterior gap in the earlier conditional calibration and shows exactly why its support-level separation still cannot supply a macroscopic average obstruction. It does not prove that such nesting is common, that another shell event has this rarity, that \(\widehat B/V_R\) is usually small, or that the original non-Gaussian conformal-limit goal has advanced to a scaling theorem. The original fixed-power, all-real-mesh limit and conformal/non-Gaussian requirements remain open.

## Sources and proof boundary

- **MC**, complete own proof, [mandatory-color-budget-and-path-overcount.md](https://github.com/TheorySwampland/ising-model/blob/fec6f30b6fd9df8f0b655f3e94bc79afa04fce28/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/colored-geometry-2026-10-13/mandatory-color-budget-and-path-overcount.md), frozen SHA-256 a4c8fdc65fcaf38595a014febde98f0870d5ca68a75847a61e3f07d98bcecd14. Its same-kernel representation, mandatory coefficient bound, and selected conditioning rule are adopted. The complete independent review and subsequent reviewer reception were personally read for the earlier batch.
- **DE**, [direct-excess-mass-budget.md](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess/direct-excess-mass-budget.md), blob 2028585e8579025be6d97734fd7cdb562338a1bc, and its [author measure clarification](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-author-reception/author-acceptance-and-measure-clarification.md), blob 746a91559fc377554be32fc40f17006181107a55. Both bodies were personally read completely in the immediately preceding audit.
- **WPV**, [whole-pool-response-and-colored-fk-variance.md](https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whole-pool-response-and-colored-fk-variance.md), blob 70955b7d265d7c08499f22e7b78818a1eb3715eb. The body was personally read completely; its original-law construction and density contract are retained. This is not a new independent certification of its deeper source ancestry.
- **EL**, [endpoint-likelihood-and-field-transfer.md](https://github.com/TheorySwampland/ising-model/blob/fec6f30b6fd9df8f0b655f3e94bc79afa04fce28/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/endpoint-likelihood-2026-10-13/endpoint-likelihood-and-field-transfer.md), frozen SHA-256 392469faca2f09cdf469519b0533551fcc3b87ef24f31a6e2db1675351309d5e. Only the displayed original weights, mark priors, and exact likelihood definition, lines 23--46, were newly read here. No EL transfer theorem or quantitative corridor contract is used or counted as fully read.

RS main/check and GM main were personally read fully during the preceding audit, as recorded in its formation note; no additional quantitative conclusion from them is needed here. Apart from the explicitly adopted original constructed law and the MC/DE bounds, the displayed cubic geometry, finite partition estimates and Gaussian arithmetic are proved in this note. No new external theorem, critical exponent, positive separator-density assumption or independent review vote is asserted.
