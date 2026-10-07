# FK domination of the normalized defect law

## Scope and provenance

All finite-volume statements below hold for a finite graph `G=(V,E)`, zero external field, free boundary, arbitrary signs \(\eta_e\in\{\pm1\}\), and finite magnitudes \(K_e\ge0\). Write

\[
Z_\eta=\sum_\sigma\exp\!\left(\sum_{e=xy}K_e\eta_e\sigma_x\sigma_y\right),
\qquad p_e=1-e^{-2K_e}.
\]

For the unit's model, \(K_e=\beta_c\). This is an application and self-contained derivation of established signed FK comparison, not a claim to discover that comparison. A primary source is C. M. Newman, [Disordered Ising systems and random cluster representations](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf), §1, equations (1.5), (1.8), (1.13) and its following paragraph. Newman's Hamiltonian convention puts \(\beta J_e/2\) in the exponent; our \(K_e\) corresponds to his \(\beta |J_e|/2\).

## Positive representation

For \(\omega\subset E\), let \(k(\omega)\) count all occupied components, including isolated vertices. Set

\[
\mathcal A_\eta=\{\omega:\prod_{e\in C}\eta_e=1
\text{ for every occupied cycle }C\}.
\]

The identity

\[
e^{K_e\eta_e\sigma_x\sigma_y}
=e^{K_e}\big[(1-p_e)+p_e\mathbf1\{\sigma_y=\eta_e\sigma_x\}\big]
\]

expands into a positive sum over occupied edges. Its spin constraint has exactly \(2^{k(\omega)}\) solutions if \(\omega\in\mathcal A_\eta\), and none otherwise: propagate a root sign along each component, with path independence equivalent to positive cycle holonomy. Thus, if \(\phi_+\) is the ordinary free FK measure with cluster weight 2 and parameters \(p_e\),

\[
R_\eta:=\frac{Z_\eta}{Z_+}=\phi_+(\mathcal A_\eta)>0,
\qquad \phi_\eta=\phi_+(\cdot\mid\mathcal A_\eta).
\tag{1}
\]

The empty configuration ensures positivity, including when some \(K_e=0\). Also \(R_\eta\le1\). The density imposes a decreasing event: deleting occupied edges cannot create a frustrated cycle.

## Domination theorem

For every increasing bond function \(F\),

\[
\phi_\eta(F)\le\phi_+(F).
\tag{2}
\]

Indeed, the ferromagnetic FK measure has positive association. Apply it to \(F\) and the increasing function \(-\mathbf1_{\mathcal A_\eta}\), obtaining \(\phi_+(F\mathbf1_{\mathcal A_\eta})\le\phi_+(F)\phi_+(\mathcal A_\eta)\), then divide by the positive probability. For completeness the FK lattice condition follows from supermodularity of the number of graph components: \(k(A\cup B)+k(A\cap B)\ge k(A)+k(B)\); edge weights cancel and the cluster weight is at least one. Degenerate zero edge probabilities follow by continuity.

No positive-association assertion is made for \(\phi_\eta\), nor for the frustrated spin law.

Let \(S\subset V\), and let \(\mathcal E_S\) be the event that every occupied component meets \(S\) in an even number of vertices. This event is increasing: merging two components of even parity preserves even parity. Given an admissible bond configuration, the spins are independently fair at one root per component and otherwise fixed by parallel transport. Therefore

\[
\langle\sigma_S\rangle_\eta
=\phi_\eta(\chi_{\eta,S}\mathbf1_{\mathcal E_S}),
\qquad |\chi_{\eta,S}|=1\text{ on }\mathcal E_S.
\]

Combining with (2) gives the normalized, volume-uniform bound

\[
\boxed{\ |\langle\sigma_S\rangle_\eta|
\le\phi_\eta(\mathcal E_S)
\le\phi_+(\mathcal E_S)
=\langle\sigma_S\rangle_+.\ }
\tag{3}
\]

Repeated spin labels reduce modulo two. Odd products vanish by spin-flip symmetry. There is no \(R_\eta^{-1}\) factor in (3), even when the disorder expectation tends to zero exponentially with line length.

## Smeared-field consequence

For real coefficient arrays \(h_j(x)\) on a finite graph, expand the product and apply (3) term by term:

\[
\left|\left\langle\prod_{j=1}^n\sum_x h_j(x)\sigma_x\right\rangle_\eta\right|
\le\left\langle\prod_{j=1}^n\sum_x |h_j(x)|\sigma_x\right\rangle_+.
\tag{4}
\]

In particular, for \(X_h=\sum h(x)\sigma_x\),

\[
\langle X_h^{2m}\rangle_\eta\le\langle X_{|h|}^{2m}\rangle_+,
\qquad
\langle e^{X_h}\rangle_\eta\le\langle e^{X_{|h|}}\rangle_+.
\tag{5}
\]

The exponential expansion is absolutely convergent in finite volume; odd powers vanish. These estimates transfer any independently proved ferromagnetic moment bound to an arbitrary sign background at the same coefficient normalization. They do not produce the unknown exponent, identify a limit, or give a positive lower bound. For Schwartz smearing at a fixed mesh the sums converge absolutely, so bounded domination of the spin sums passes (4)–(5) to any local weak limit of these finite free signed laws, compared with the corresponding ferromagnetic free limit, by truncation. At the unit's critical coupling, [uniqueness](thermodynamic-limit.md) identifies this with the unique signed Gibbs state. For arbitrary lower temperatures, the comparison must not be asserted for every Gibbs state: a symmetry-breaking plus state already violates the odd-moment comparison. Uniformity as the mesh tends to zero still requires a ferromagnetic estimate at that normalization. In particular, a statement only for Schwartz test functions should not be applied to \(|f|\) without justification: one may instead choose a nonnegative Schwartz majorant or prove the required absolute-coefficient bound directly.

## Connected correlation obstruction

Raw moment domination must not be silently promoted to domination of truncated even correlations. Consider a four-edge cycle with all magnitudes \(K>0\), one negative edge, and \(t=\tanh K\). For each positive edge \(e\), put \(X_e=\sigma_x\sigma_y\). The high-temperature sum gives

\[
\langle X_e\rangle_\eta=\frac{t-t^3}{1-t^4}=\frac{t}{1+t^2},
\qquad
\langle X_e\rangle_+=\frac{t+t^3}{1+t^4}.
\]

For two opposite positive edges \(e,f\), the two contributing paths have opposite sign and the same weight, so \(\langle X_eX_f\rangle_\eta=0\). Consequently

\[
\operatorname{Cov}_\eta(X_e,X_f)=-\frac{t^2}{(1+t^2)^2}<0.
\tag{6}
\]

Also \(\operatorname{Var}_\eta X_e\to3/4\) as \(K\to\infty\), whereas \(\operatorname{Var}_+X_e\to0\). Thus no universal all-temperature constant bounds all these signed energy variances by their ferromagnetic counterparts. The four-cycle is a cubic-lattice subgraph, but this observation alone is not a counterexample to a separately formulated estimate for the full critical three-dimensional lattice.

## Research implication

The normalized defect field has a useful upper-control channel to the bulk field despite the small bare insertion. This removes the naive inverse-partition-ratio loss for raw moments. It supplies neither a strict connected four-point lower bound nor a scale-dependent energy covariance estimate. Those are separate inputs needed, respectively, for bulk non-Gaussianity and for a continuum displacement response.
