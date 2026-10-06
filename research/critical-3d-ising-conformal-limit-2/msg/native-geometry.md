# Native geometry: a bounded route assessment

Date: 2026-10-06. Workspace baseline: `aadb3911e8ebdccd48064d9be7d3e5bcee51b178`. This note follows full reading of this unit's `ENTRY.md`, `input/README.md`, and `input/problem.md`. It concerns the fourth-cumulant/non-Gaussianity obligation for the exact infinite-volume critical free nearest-neighbor model. It supplies no scale-uniform positive fourth defect and no resolution of the full target.

The investigation separated two questions that can easily be conflated: direct physical-current meeting, and variance captured by restricting the actual two-replica colored FK configuration to a cyclic buffer. The concrete finite result below identifies the exact response governing the second question. The companion [native intersection note](native-intersection-review.md) supplies two rigorous obstructions to proposed shortcuts for the first question. Neither obstruction is a counterexample to the critical Ising conjecture. A subsequent bounded attempt resolved the proposed source-pairing comparison in the stronger individual odd-component form; see [the complete pairing theorem](native-pairing.md).

## Inherited boundary

The following records were used from the older unit, read-only, with the requested `f529cc566b7aaeec43d44eae9048e4701b6af027` input package as the inherited entry:

* `work/cycle-budget-variance-capture.md` and `input/pending-cycle-budget-capture-overlay.json`: independently preselected query networks of source-weighted cycle rank `o(chi_N)` capture a vanishing fraction of the diffuse critical source variance. The result does not cover a forest selected after observing the bonds.
* `work/fragment-field-transport.md`: actual captured variance tending to full variance would transfer the complete field law and all fixed moments through independent fragment recoloring. Its cyclic-buffer comparison with free-buffer Ising variance is not proved. A four-cycle has negative coefficients in the relevant overlap Fourier expansion, so termwise GKS does not prove it.
* `work/parity-core-source-comparison.md` and `work/rooted-parity-corridors.md`: same-source averaging is essential in the proved odd-union/physical-meeting comparison. Raw unrooted odd-loop overlap is not a valid marked meeting lower bound.

The present work does not recheck those complete packages or promote a quarantined coupling-monotonicity assertion. The finite argument below uses only the explicitly reconstructed colored representation and differentiation of finite Gibbs sums.

## Exact cyclic-buffer response

Let `H=(V,E)` be a finite graph with zero-field Ising couplings `K_e>=0`, all finite. Fix a query edge set `F subset E`, retaining every vertex as a singleton when necessary. Draw independent spins `sigma,tau` in the original Ising measure, set `q_x=sigma_x tau_x`, and draw independent auxiliary bonds conditionally on the spins. An edge can be open only if both replicas align on it; on an eligible edge its opening probability is

\[
p_e=1-e^{-4K_e}.
\]

Write `omega` for the full bond configuration and `omega_F` for its restriction to `F`. Put

\[
C_{uv}=\mathbf 1\{u\leftrightarrow v\text{ in }\omega\},
\qquad
A^F_{xy}=\mathbf 1\{x\leftrightarrow y\text{ in }\omega_F\}.
\]

All expectations and covariances below are in this original annealed spin/bond law. The full connectivity has expectation `G_H(u,v)`, while restricted connectivity is a different observable.

**Proposition.** Let `e={u,v}` be an edge outside `F`. For any bounded function `A=A(q,omega_F)` with no explicit dependence on `K_e`,

\[
\boxed{\frac{\partial}{\partial K_e}\mathbb E_H A
       =2\operatorname{Cov}_H(A,C_{uv}).}
\tag{1}
\]

At `K_e=0`, the formula means a right derivative. In particular,

\[
\frac{\partial}{\partial K_e}\mathbb P_H(x\leftrightarrow y\text{ in }\omega_F)
 =2\operatorname{Cov}_H(A^F_{xy},C_{uv}).
\tag{2}
\]

For a deterministic nonnegative source `w`, with fragment quadratic mass

\[
Q_F=\sum_{D\text{ component of }\omega_F}
           \left(\sum_{x\in D}w_x\right)^2,
\]

one also has

\[
\boxed{\frac{\partial}{\partial K_e}\mathbb E_H Q_F
       =2\operatorname{Cov}_H(Q_F,C_{uv}).}
\tag{3}
\]

**Proof.** First verify the conditional sign statement directly. For a closed edge with `q_u=q_v`, the replica Gibbs factor is `exp(2K_e sigma_u sigma_v)`. If the signs align, closing the eligible edge contributes `exp(-4K_e)`; if they disagree, the edge is automatically closed. Either way the resulting weight is `exp(-2K_e)`, independent of the signs. On an edge with `q_u!=q_v`, the replica interaction cancels and the edge is closed. An open edge forces equal `q` and equal `sigma` at its endpoints. Consequently, conditional on the complete geometry `(q,omega)`, the sigma signs on distinct full components are independent fair signs. The same is true for tau, because q is constant on each full component. Therefore

\[
\mathbb E[\sigma_u\sigma_v\mid q,\omega]
 =\mathbb E[\tau_u\tau_v\mid q,\omega]=C_{uv}.
\tag{4}
\]

For the derivative, first integrate out all auxiliary bonds outside `F`. Because `e` is outside `F`, the remaining conditional sampling kernel for `omega_F` is independent of `K_e`. Finite Gibbs differentiation gives

\[
\partial_{K_e}\mathbb E A
 =\operatorname{Cov}(A,\sigma_u\sigma_v+\tau_u\tau_v).
\]

Reintroduce the full bond configuration and condition on `(q,omega)`. The observable A is measurable there, so (4) turns the last expression into `2 Cov(A,C_uv)`. This proves (1), including the one-sided endpoint by finite analyticity. Equation (2) is its indicator specialization. Finally, `Q_F=sum_{x,y}w_xw_y A^F_{xy}`; finite linearity gives (3). No association or stochastic monotonicity is used. ∎

### Integral form and the missing sign

Let `H_s` keep the query couplings fixed and replace every external coupling `K_e`, `e outside F`, by `s K_e`, for `0<=s<=1`. At `s=0` the full colored representation is precisely the free Ising model on F, together with isolated vertices. Thus

\[
\boxed{\mathbb E_H Q_F-v_F^{\mathrm f}(w)
 =2\int_0^1\sum_{e=\{u,v\}\notin F}K_e
          \operatorname{Cov}_{H_s}(Q_F,C_{uv})\,ds.}
\tag{5}
\]

Here `v_F^f(w)` uses the same source and the original query couplings. Equation (5) is an exact identity, not a proof that its right side is nonnegative. A nonnegative covariance for all displayed states would prove the comparison. Conversely, a negative integral would refute the comparison. A negative covariance at one state would refute coordinatewise monotonicity but, by itself, would not refute comparison with the free baseline.

The ordinary Ising GKS inequality does not directly give the needed sign: `Q_F` and `A^F_xy` are functions of the coupled geometry. The existing failure of the uncolored law's FKG lattice condition does not establish a negative covariance either. It only blocks that sufficient criterion. The individually positive association of the plus and minus colored processes, and their negative association with one another, likewise do not immediately determine the sign of an uncolored union-connectivity covariance.

For comparison, all-open edge events do have a monotonicity argument. If `B subset F`, then

\[
\mathbb P_H(B\subset\omega)
 =\left(\prod_{e\in B}p_e\right)
   \left[\mathbb P_H(\sigma\text{ constant on every component of }B)\right]^2.
\tag{6}
\]

The constant-on-component indicator is a product of factors

\[
2^{1-|D|}\sum_{A\subset D:\ |A|\text{ even}}\sigma_A.
\]

Its spin expansion has nonnegative coefficients, so GKS proves that (6) is nondecreasing in every external ferromagnetic coupling. By (1), its covariance with `C_uv` is nonnegative. A connection event is a union of path-open events, however; its inclusion-exclusion expansion has negative coefficients. Equation (6) therefore does not settle (2) or (5). This distinction is the precise obstruction to replacing the cyclic calculation with the forest proof.

### Discriminating next calculation

A bounded exploratory search used exact rational colored weights on small complete and bipartite graphs and random restricted edge sets. It found no negative instance of (2). These nonviolations are not evidence for a general theorem and no critical or growing-volume claim rests on them. The next useful calculation is an analytic sign proof for the covariance in (2), or an explicit finite graph with a negative integral in (5). Enlarging a catalogue of nonviolations is not the proposed next step.

Even a proved positive answer to (5) would only bound captured variance below by free-buffer variance. One would still need a growing-source comparison between free-buffer and infinite-state variances, and an independent positive fourth-defect mechanism. No such comparison is silently imported here.

## Direct current distinction

The [companion analysis](native-intersection-review.md) derives an exact fixed-coupling nearest-neighbor tree example where the two individual marked source components intersect with a probability exponentially smaller than the physical connection event in the union of the currents. Thus a direct lower proof based only on individual source-component intersection can discard most of the physical event on general graphs. This does not invalidate using that intersection as a sufficient witness, and it does not refute a comparison after the full physical same-source pairing average.

The same companion records a separate abstract connected-set construction in a cubic box: exact flat one-point occupation of order `L^-p`, `1<p<3/2`, produces diverging expected overlap but vanishing meeting probability. This construction is not an Ising-current law. Its role is narrower: spatial connectedness and an overlap first moment at the expected three-dimensional order do not, by themselves, supply the second-moment or capacity estimate required by a Paley–Zygmund route. Native-current structure beyond those facts must enter.

The proposed stronger statement was unresolved at the end of this first bounded assessment and has now been proved separately: [native-pairing.md](native-pairing.md) shows that direct intersection of the individual marked odd components retains at least two thirds of physical union meeting after the complete same-source average. Its reversible path switch gives the missing proof; the inherited odd-union theorem alone did not imply this strengthening. The long tree example remains a fixed-channel obstruction and is compatible with the new correctly weighted comparison.

## Result and source

The first assessment produced a calibrated finite response identity and two explicit shortcut obstructions. The subsequent pairing theorem makes native odd-component intersection equivalent, up to universal constants, to the physical fourth defect. It still leaves the principal growing-scale problem in place: a scale-uniform positive intersection estimate, or a source-weighted capacity estimate using critical current structure, is missing. A bare overlap divergence or another finite reliability certificate does not resolve it.

The finite double-cluster representation and its distinct colored association properties are described in D. van Engelenburg, L. Heeney and M. Lis, [Double cluster swapping for spin models: Pfaffian relations and sharpness, arXiv:2609.01362v1](https://arxiv.org/html/2609.01362v1), Sections 3.2–3.4. Only that finite representation is used here; the response identities are proved above. The current and pairing convention is the one in the inherited exact-current records, ultimately from M. Aizenman and H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.1. No four-dimensional limiting theorem or unverified raw-cumulant monotonicity enters.
