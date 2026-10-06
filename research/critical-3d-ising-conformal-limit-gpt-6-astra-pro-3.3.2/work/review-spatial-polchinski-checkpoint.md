# Independent audit of the spatial Polchinski checkpoint

Research date: 2026-10-06. Reviewer: the amplitude-flow branch of batch 11. This note records an independent mathematical and source-scope check; it changes no other unit or draft.

## 1. Reviewed artifact and verdict

The complete draft reviewed was `/workspace/scratch/721cd34a7607/batch11-root-spatial-polchinski-checkpoint.md`, SHA256 `5bf2317c349fc530ad26c547354cc4d2e430bde43d058c301eac79bd7f8a9612`.

**Verdict: passed.** No mathematical correction is requested. The heat-covariance calculation is a finite-matrix obstruction to the stated ferromagnetic transfer. The susceptibility argument excludes a common positive critical free-box log-Sobolev constant in the displayed convention. Neither conclusion supplies a same-size finite-box susceptibility estimate, nor excludes other spatial renormalization paths.

## 2. Independent coefficient and sign calculation

For a fixed finite positive definite matrix A, functional calculus gives

\[
\widetilde C_t^{-1}=A(I-e^{-tA})^{-1}
=t^{-1}I+\tfrac12 A+\tfrac t{12}A^2-\tfrac{t^3}{720}A^4+O(t^5).
\]

In particular the draft's remainder after the quadratic term is correctly O(t³), in operator norm at the fixed graph. The coefficients follow from the scalar Taylor series of x/(1−e^(−x)). No estimate uniform in a growing graph is required.

If A=λI−J𝔄 and u,v have graph distance two, the off-diagonal identity and adjacency entries vanish, while

\[
(A^2)_{uv}=J^2(\mathsf A^2)_{uv}>0.
\]

Thus the leading nonzero precision entry is t J²(𝔄²)uv/12>0. A scalar diagonal shift only changes terms that vanish at this order for such u,v. Expanding −(σ−φ)ᵀQ(σ−φ)/2 assigns an unordered pair the coefficient −Q_uv: the two off-diagonal terms cancel the displayed factor 1/2. The field Qφ does not alter this pair coefficient. The draft therefore correctly identifies a negative effective Ising pair coupling at sufficiently small positive t.

This proves failure of the ferromagnetic hypothesis for the proposed heat path. It does not prove failure of every possible covariance interpolation. The displayed affine precision tA+(α−t)I has nonpositive off-diagonal entries and avoids this particular obstruction, exactly as the checkpoint states.

## 3. Independent log-Sobolev test and limit order

With the draft's convention D(F)=(1/2)Σx E(F(σ)−F(σˣ))², take a bounded centered X and choose ε sufficiently small that 1+εX>0. Then

\[
\operatorname{Ent}((1+\varepsilon X)^2)
=2\varepsilon^2\operatorname{Var}X+O(\varepsilon^3),
\qquad
\mathcal D(\sqrt{(1+\varepsilon X)^2})
=\varepsilon^2\mathcal D(X).
\]

The inequality Ent(F)≤(2/γ)D(√F) consequently yields Var(X)≤D(X)/γ. For the zero-field linear test X=Σa_xσ_x, its flip difference is 2a_xσ_x, giving D(X)=2Σa_x². The factor 2 in PC11 and PC12 is therefore correct.

Suppose γΛ≥γ*>0 for all sufficiently large free boxes at the fixed critical coupling. For a finitely supported source, local convergence to the prescribed critical free-box state passes its mean and second moment to the limit. Hence the infinite-state variance inequality holds first for each fixed finite source. At each fixed real N, truncate w_N in ℓ¹. Since |σ_x|≤1, the corresponding random variables converge uniformly, hence in second moment. Their squared coefficient sums converge as well. This proves

\[
V_N\le (2/\gamma_*)\sum_x w_N(x)^2
\]

at each fixed N. Only now send N to infinity and invoke the previously proved native comparison V_N/Σw_N²≍χ_floor(N)→∞. The contradiction is valid and involves no simultaneous volume-width limit.

In particular this argument neither replaces the infinite-state χ_N by the susceptibility of a box of size N nor proves γ_(Λ_N)^(−1)≳χ_N. The checkpoint expressly preserves this distinction.

## 4. Independently inspected primary source and adoption boundary

The primary source is Bauerschmidt–Dagallier, *Log-Sobolev inequality for near critical Ising models*, DOI [10.1002/cpa.22172](https://doi.org/10.1002/cpa.22172), available as the [published Cambridge repository PDF](https://www.repository.cam.ac.uk/bitstreams/0e495e74-a323-4721-89e8-1753fcaf7738/download).

The reviewer read all of Sections 1.1–1.2, including equations (1.1)–(1.35) and the final assembly of the argument. Equations (1.2)–(1.3) agree with the checkpoint's Dirichlet and entropy conventions. The proof uses affine precision in inverse temperature, and its critical polynomial corollary assumes the stated infinite- and finite-volume susceptibility bounds. Those hypotheses are not established here for three dimensions.

The general Polchinski criterion quoted by that article from Bauerschmidt–Bodineau, Theorem 2.5, was not independently reread in this audit. No conclusion requiring adoption of that external theorem has been used. The two deductions audited above are self-contained once the existing native Gaussian variance comparison and susceptibility divergence are supplied.

No correction, unproved three-dimensional log-Sobolev input, or same-size-box assertion remains hidden in the reviewed checkpoint. The centered amplitude integral and the original conformal-limit problem remain unresolved.
