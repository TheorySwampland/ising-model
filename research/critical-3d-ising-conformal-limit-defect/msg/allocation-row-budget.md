# Local overlap budget handoff

Full note: [allocation-row-budget.md](../work/allocation-row-budget.md). No commit made.

For arbitrary finite zero-field ferromagnets and nonnegative sources, the note proves an exact equivalence up to constants. A universal bound

\[
\max_{u\in B}\sum_{v\ne u}G_{uv}^2\le\delta
\quad\Longrightarrow\quad
-\kappa_4(M)\ge c\sum_{z\in B}\langle M\sigma_z\rangle^4
\]

with source-disjoint pivots implies

\[
\kappa=-\kappa_4/2\ge(c\delta/2)Q_+(f,C),\qquad
Q_+=\max_{x\ge0}(2f\cdot x-x^{\mathsf T}Cx),\quad
C=G\circ G,\quad f_i=\langle M\sigma_i\rangle^2.
\]

Conversely a universal \(\kappa\ge\alpha Q_+\) implies the row theorem with \(c=2\alpha/(1+\delta)\).

The first direction appends heterogeneous weak pendant spins. Their integration leaves the original marginal and fourth cumulant exactly unchanged, their finite squared-correlation rows satisfy the budget, and their summed source covariances tend to the variational expression. No nonlinear feature is declared to be an Ising vertex.

Retaining the row bubble in the previously reviewed neighboring cooled hierarchy also proves the coefficient ceiling \(c(\delta)\le2/(1+3\delta)\). A strong finite pendant source enforces disjointness in that calibration. This excludes an unchanged one-pivot coefficient under a positive local budget; it does not exclude every positive coefficient.

The reduction concerns all finite ferromagnetic graphs. No universal positive inverse-bubble coefficient, cubic-lattice counterexample, or stronger critical non-Gaussianity bound is claimed. Focused independent review passed the written proof, including the construction, variational identity, row cap, constants, and limiting quantifiers. Its unit-source clarification is incorporated.

## Current localization

For distinct source sites \(a,b,c,d\), a pivot \(z\) outside them, and \(G_{ab}G_{cd}>0\), ordinary switching gives the exact identity

\[
\frac{G_{az}G_{bz}G_{cz}G_{dz}}{G_{ab}G_{cd}}
=\mathbf P^{ab,\varnothing,cd,\varnothing}
\bigl(z\in C_{n_1+n_2}(a)\cap C_{n_3+n_4}(c)\bigr).
\]

Here the four currents are independent on the same finite graph, with the displayed source sets. The one-pivot allocation bound controls the overall physical collision probability under \(\mathbf P^{ab,cd}\) from below by this quantity. The additional localization to the event \(E_z\), where \(a,b,c,d,z\) lie in one component of the physical two-current union, is now proved in [current-localization.md](../work/current-localization.md). Its proof supplements switching with source monotonicity, a component-parity identity, and pinned-spin GHS. It yields a physical collision-occupation lower bound; the conditional occupation estimate needed to deduce a positive inverse-bubble coefficient remains unproved.
