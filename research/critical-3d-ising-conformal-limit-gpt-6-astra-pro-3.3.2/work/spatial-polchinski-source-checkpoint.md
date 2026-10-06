# The ferromagnetic boundary of a spatial Polchinski interpolation

Research date: 2026-10-06. This checkpoint checks a specific possible use of a near-critical log-Sobolev result in the present spatial-normalization problem. It proves two elementary obstructions to a direct transfer: the standard heat-covariance interpolation produces an antiferromagnetic effective edge even on a nearest-neighbor graph, and a volume-uniform critical Glauber log-Sobolev constant is incompatible with the already proved susceptibility divergence. Neither statement rules out a different renormalization construction.

## 1. The inspected primary result

Roland Bauerschmidt and Benoit Dagallier, *Log-Sobolev inequality for near critical Ising models*, Communications on Pure and Applied Mathematics 77 (2024), 2568–2576, first published online 16 October 2023, DOI [10.1002/cpa.22172](https://onlinelibrary.wiley.com/doi/full/10.1002/cpa.22172), has a [published open PDF](https://www.repository.cam.ac.uk/bitstreams/0e495e74-a323-4721-89e8-1753fcaf7738/download).

The complete displayed argument in Sections 1.1–1.2, equations (1.1)–(1.35), was read in this batch. The paper's general Polchinski criterion is a cited input from Bauerschmidt–Bodineau, Theorem 2.5; that earlier theorem's proof was not reread here, and no new conclusion of that criterion is imported into the present unit.

For a finite ferromagnetic matrix \(A\) with \(0<A<I\), the inspected argument uses

\[
C_t=(tA+(\alpha-t)I)^{-1},\qquad 0\le t\le\beta<\alpha.
\tag{PC1}
\]

Its effective Ising pair couplings are those at inverse temperature \(t\). The arbitrary-field covariance bound enters through a spectral-radius estimate, and the resulting log-Sobolev estimate contains the zero-field susceptibilities integrated over inverse temperature. The polynomial critical corollary assumes the displayed mean-field susceptibility bound, including its finite-volume version. The paper does not assert that corollary for the critical three-dimensional model used here.

In particular, the parameter in (PC1) has an exact coupling interpretation. It is not the width \(N\) of the fixed critical Gaussian source. The following calculations test two concrete transfers, instead of treating the word renormalization as an identification of those parameters.

## 2. A heat covariance creates a positive off-diagonal precision

Let \(A=\lambda I-J\mathsf A\) on a finite nearest-neighbor graph, where \(\mathsf A\) is its adjacency matrix, \(J>0\), and \(\lambda>J\|\mathsf A\|\). Then \(A\) is positive definite and its off-diagonal entries are nonpositive. Consider the usual heat-covariance path

\[
\widetilde C_t=\int_0^t e^{-sA}\,ds=A^{-1}(I-e^{-tA}),\qquad t>0.
\tag{PC2}
\]

For small \(t\), its inverse has the convergent matrix expansion

\[
\widetilde C_t^{-1}
=\frac1t I+\frac12A+\frac{t}{12}A^2+O(t^3).
\tag{PC3}
\]

**Proof.** The scalar function \(x/(1-e^{-x})\) is analytic at zero, with expansion \(1+x/2+x^2/12+O(x^4)\). Diagonalize the finite positive matrix \(A\), apply this expansion to each eigenvalue \(t\lambda_i(A)\), and divide by \(t\). Finiteness of the spectrum gives the operator-norm remainder \(O(t^3)\). This proves (PC3), with no asymptotic assertion uniform in a growing graph needed.

Choose two vertices \(u,v\) at graph distance two. Then

\[
A_{uv}=0,\qquad (A^2)_{uv}=J^2(\mathsf A^2)_{uv}>0.
\tag{PC4}
\]

For example \(u=(0,0,0)\) and \(v=(2,0,0)\) in any free cubic box containing their common neighbor have exactly one length-two path. Thus

\[
\boxed{
(\widetilde C_t^{-1})_{uv}
=\frac{tJ^2}{12}(\mathsf A^2)_{uv}+O(t^3)>0
}
\tag{PC5}
\]

for all sufficiently small positive \(t\), at that fixed graph.

To see why the sign matters, define the finite renormalized potential by the exact Gaussian convolution of the spin measure,

\[
\widetilde V_t(\varphi)
=-\log\sum_{\sigma\in\{\pm1\}^{\Lambda}}
\exp\!\left[-\frac12(\sigma-\varphi)^{\mathsf T}
\widetilde C_t^{-1}(\sigma-\varphi)\right].
\tag{PC6}
\]

Expanding the quadratic form shows that the conditional spin law inside this expression has off-diagonal pair coupling

\[
J_{uv}^{\mathrm{eff}}=-(\widetilde C_t^{-1})_{uv}.
\tag{PC7}
\]

Equation (PC5) makes this effective distance-two coupling negative. The fields \(\widetilde C_t^{-1}\varphi\) do not change that pair-coupling sign.

Consequently the ferromagnetic hypothesis needed to apply the inspected arbitrary-field covariance estimate to this conditional spin law fails for the path (PC2). This failure already occurs on the actual nearest-neighbor geometry; it is not caused by a continuum limit or by a long-range approximation. Adding a scalar diagonal to \(A\) does not change the leading positive distance-two coefficient in (PC5).

The affine inverse path (PC1) avoids this sign problem, because its off-diagonal precision is \(tA_{uv}\le0\). A different covariance decomposition could also avoid it; no impossibility for all spatial renormalization schemes has been proved. The result above only closes the direct substitution of (PC2) into that ferromagnetic proof.

## 3. The critical susceptibility cost in a Glauber estimate

Use the same Dirichlet-form convention as the inspected paper:

\[
\mathcal D_\Lambda(F)=\frac12\sum_{x\in\Lambda}
\mathbb E_\Lambda\bigl(F(\sigma)-F(\sigma^x)\bigr)^2.
\tag{PC8}
\]

Suppose a finite free-box law has log-Sobolev constant \(\gamma_\Lambda\) in the convention

\[
\operatorname{Ent}_\Lambda(F)
\le\frac{2}{\gamma_\Lambda}\mathcal D_\Lambda(\sqrt F),
\qquad F\ge0.
\tag{PC9}
\]

Testing with \(F=(1+\varepsilon X)^2\), for a bounded centered real \(X\) and sufficiently small \(\varepsilon\), gives

\[
\operatorname{Var}_\Lambda X
\le\gamma_\Lambda^{-1}\mathcal D_\Lambda(X).
\tag{PC10}
\]

Indeed \(\operatorname{Ent}_\Lambda((1+\varepsilon X)^2)=2\varepsilon^2\operatorname{Var}_\Lambda X+O(\varepsilon^3)\), while the square root equals \(1+\varepsilon X\) and its Dirichlet form is \(\varepsilon^2\mathcal D_\Lambda(X)\). Divide (PC9) by \(2\varepsilon^2\) and let \(\varepsilon\to0\).

For \(X=\sum_x a_x\sigma_x\) in a zero-field box,

\[
\mathcal D_\Lambda(X)=2\sum_xa_x^2,\qquad
\gamma_\Lambda\le
\frac{2\sum_xa_x^2}{\operatorname{Var}_\Lambda(\sum_xa_x\sigma_x)}.
\tag{PC11}
\]

Now suppose, for contradiction, that all sufficiently large critical free boxes had a common positive lower bound \(\gamma_\Lambda\ge\gamma_*>0\). First fix a finitely supported source and pass (PC10)–(PC11) through the prescribed free-box limit. Then approximate the Gaussian \(w_N\) in \(\ell^1\), at each fixed real \(N\). This gives

\[
V_N\le\frac{2}{\gamma_*}\sum_xw_N(x)^2.
\tag{PC12}
\]

The retained Gaussian comparison says

\[
\frac{V_N}{\sum_xw_N(x)^2}\asymp\chi_{\lfloor N\rfloor}\longrightarrow\infty,
\tag{PC13}
\]

which contradicts (PC12). This proves that a positive volume-uniform critical Glauber log-Sobolev constant cannot supply the desired spatial-law contraction.

The limit order is essential. This argument does not replace the infinite-state susceptibility \(\chi_N\) by a susceptibility of a same-size free box, or claim the quantitative estimate \(\gamma_{\Lambda_N}^{-1}\gtrsim\chi_N\) without a finite-volume comparison. It proves the stated absence of a uniform constant by keeping each test source fixed before the thermodynamic limit.

Rescaled dynamics, nonuniform log-Sobolev bounds, and a separate spatial renormalization argument remain possible. Neither (PC5) nor (PC13) decides the centered integral of the actual Gaussian variance drift, the full non-Gaussian field law, or its conformal covariance.

## 4. Scope of adoption

The two completed conclusions of this checkpoint are the direct finite-matrix calculation (PC5) and the susceptibility contradiction (PC12)–(PC13). They are self-contained deductions from the displayed definitions and the already proved native variance comparison. The inspected log-Sobolev article supplies the particular proposed proof route and its precise hypotheses; its higher-dimensional corollary is not used as an input to any three-dimensional claim in this batch.
