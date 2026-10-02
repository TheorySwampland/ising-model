# Fixed mathematical target

Source: the predecessor's `input/problem.md` at commit `5318328d10ccb2f469af4134f4d691abe71783bb`, which identifies its `input/upstream/problem.md` as authoritative. The mathematical proposition below is unchanged.

Let \(\mu_{\beta_c}^{\mathrm f}\) be the infinite-volume limit of free-boundary box measures for the ferromagnetic nearest-neighbor Ising model on \(\mathbb Z^3\), with spins \(\sigma_x\in\{-1,1\}\), unit coupling, zero magnetic field, and critical inverse temperature \(\beta_c\). Prove that there exist \(\Delta_\sigma\in(1/2,1)\) and \(c>0\) such that the random tempered distributions

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

converge in law as \(a\downarrow0\), without subsequence extraction, in \(\mathcal S'(\mathbb R^3)\) to a real random distribution \(\Phi\). For every \(n\ge1\) and real Schwartz functions \(f_1,\ldots,f_n\), require convergence of \(\mathbb E\prod_i\Phi_a(f_i)\) to the corresponding finite moment of \(\Phi\). The limiting Schwinger functions must satisfy the scalar Osterwalder–Schrader reconstruction axioms, including regularity, Euclidean invariance, symmetry, reflection positivity, and clustering. Require a non-Gaussian law, meaning that \(\Phi(f)\) is not Gaussian for at least one real Schwartz function \(f\). Away from coincident points, require smooth \(n\)-point functions \(S_n\), normalized by \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), with

\[
S_n(gx_1,\ldots,gx_n)=\prod_{i=1}^n\Omega_g(x_i)^{-\Delta_\sigma}S_n(x_1,\ldots,x_n).
\]

This must hold for every Möbius conformal transformation \(g\) of \(\mathbb R^3\cup\{\infty\}\) and every tuple of distinct finite points for which every \(gx_i\) is finite, where \(g^*\delta=\Omega_g^2\delta\) on its finite domain.

The exponent and normalization are existential conclusions. This is a fixed-lattice proposition, not universality across lattices or a demand to classify all local operators. A finite-star or general-tree theorem is an auxiliary result, not a solution of this proposition.
