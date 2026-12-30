# Independent contact noise for block-normalized spin tangents

Written 2026-10-07; unit Ising 3.3.3; author: the native-reflection investigator. This note extends the normalization range of the checked CN35–CN43 mechanism in peer 3.3.5 [contact-noise.md at 9f0089967dab0e1733ec51a17cf1e34c670af859](https://github.com/TheorySwampland/ising-model/blob/9f0089967dab0e1733ec51a17cf1e34c670af859/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/contact-noise.md), Git blob d319652762f371858d590d2e95cde9566a701be0. The imported actual Gaussian-factor construction, finite block method and strong contact-field tightness are within the CN1–CN46 scope of the independent [source audit](review-peer-contact-noise.md); the conditional HQ / CN47 interface is not used. The new content is the deterministic coefficient condition BN1 and its exact adaptation to the existing block and positive smooth-probe normalizations. The probability-factor construction retains its peer attribution. No frozen manuscript or peer file is changed.

Own fixed inputs are [analytic-four-point-shape.md](analytic-four-point-shape.md), AS1–AS2 and the imported actual block-law tightness, Git blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a; and [critical-bubble-hardy-growth.md](critical-bubble-hardy-growth.md), H1–H2, Git blob fc7b6a9e885b49b49d32bb7dbfece789aa22b1da. Only the divergence of \(\chi_R\) is logically necessary for the block-normalized adaptation; H2 provides the displayed, non-optimal rate.

## 1. The exact scalar-coefficient condition

Keep the contact field \(\mathcal Q_N\), finite block systems and outside sigma-fields \(\mathcal F_N\) of CN1, CN12–CN13. Replace the power-normalized spin test by
\[
\Xi_N(f)=\lambda_N\sum_{x\in\mathbb Z^3}\sigma_x f(x/N),
\qquad f\in\mathcal S(\mathbb R^3),
\]
where \(\lambda_N\) is deterministic. Suppose, along the scale sequence under consideration,
\[
N^3\lambda_N^2\longrightarrow0
\tag{BN1}
\]
and \(\Xi_N\Rightarrow\Xi\) as a strong Schwartz law. No power representation of \(\lambda_N\) is assumed.

For each finite compact contact-test list, CN13 selects \(O_M(N^3)\) disjoint double-spin blocks. Given their outside configuration, the blocks are independent. The centered spin-test remainder is the sum of the centered two-spin contributions inside these blocks, each bounded in absolute value by \(4|\lambda_N|\|f\|_\infty\). Hence
\[
E\left[
|\Xi_N(f)-E[\Xi_N(f)\mid\mathcal F_N]|^2
\mid\mathcal F_N
\right]
\le C_M\|f\|_\infty^2N^3\lambda_N^2.
\tag{BN2}
\]
This is the only place where CN35–CN43 used the original condition \(\Delta<3/2\). It does not require a uniform second moment of the entire \(\Xi_N(f)\).

For every already fixed joint law limit \((\Xi,\mathcal Q)\), the same finite-dimensional characteristic-function calculation has error
\[
O_{f,h,s,t}\big(N^{3/2}|\lambda_N|+N^{-3/2}\big)=o(1).
\tag{BN3}
\]
Conditional spin means are tight by BN2 and the existing spin-law convergence. Subsequent extraction of the finite vectors of conditional means and contact covariances leaves the fixed joint law unchanged. The deterministic lower covariance \(v_0G\), the positive-definite joint deconvolution and the single Minlos construction are exactly the imported CN40–CN43 argument. Thus
\[
(\Xi,\mathcal Q)\stackrel{\mathrm{law}}
=(\widetilde\Xi,Y+W),\qquad
W\perp(\widetilde\Xi,Y),\qquad
\operatorname{Cov}(W)=vP\delta,
\tag{BN4}
\]
with the same \(v=e^{-24\beta_c}/(2\cdot12^3)>0\). This holds for every existing joint limit on a sequence satisfying BN1. The factor is constructed on a new probability space, as in the source.

## 2. The actual block-variance normalization satisfies BN1

Use precisely own analytic-four-point-shape.md, AS1–AS2:
\[
Q_L=\{0,\ldots,L-1\}^3,\qquad
\Gamma_L^2=\sum_{x,y\in Q_L}G(x-y),\qquad
L=\lfloor N\rfloor,\qquad
\Psi_{1/N}(f)=\Gamma_L^{-1}\sum_x\sigma_xf(x/N).
\]
All sums are expectations in the same critical infinite-volume free state. Pair counting gives the exact formula
\[
\Gamma_L^2
=\sum_{z\in\mathbb Z^3}
\prod_{i=0}^2(L-|z_i|)_+\,G(z).
\]
Since \(G(z)\ge0\), for \(L\ge2\),
\[
\Gamma_L^2
\ge\frac{L^3}{8}\,
\chi_{\lfloor L/2\rfloor},
\qquad
\chi_R=\sum_{\|z\|_\infty\le R}G(z).
\tag{BN5}
\]
For real \(N\ge2\), \(N/L\le2\), so
\[
\frac{N^3}{\Gamma_{\lfloor N\rfloor}^2}
\le\frac{64}{\chi_{\lfloor N/2\rfloor}}.
\tag{BN6}
\]
No comparison of two unrelated normalization scales has been used.

It suffices that the actual critical susceptibility diverge. A quantitative bound is already present in own critical-bubble-hardy-growth.md, H1–H2:
\[
\chi_R\ge\mathcal B_R:=\sum_{\|z\|_\infty\le R}G(z)^2
\ge c\log(2+R),
\tag{BN7}
\]
where \(0\le G\le1\) gives the first inequality. Therefore BN1 holds for \(\lambda_N=\Gamma_{\lfloor N\rfloor}^{-1}\), and the remainder in BN2 has \(L^2\) norm at most
\[
C_{M,f}(\log(2+N))^{-1/2}.
\tag{BN8}
\]
The bound is not claimed optimal.

The already imported block-law tightness in own AS2 supplies spin tangents along arbitrary real scales. Joint tightness with \(\mathcal Q_N\) follows as in the peer source. Every joint tangent of the actual pair
\[
(\Psi_{1/N},\mathcal Q_N)
\]
therefore has the decomposition BN4. It applies equally to white and nonwhite block-law tangents. It does not construct a pure-power normalization or remove the possibility of a Gaussian spin tangent.

## 3. Fixed positive smooth-probe normalization

The same condition holds if
\[
\lambda_N=
\left[\operatorname{Var}
\sum_x f_0(x/N)\sigma_x\right]^{-1/2}
\]
for a fixed nonzero \(f_0\in C_c^\infty(\mathbb R^3)\) with \(f_0\ge0\). Choose a cube on which \(f_0\ge b>0\). For all sufficiently large real \(N\), its lattice sampling contains a translate of \(Q_{L_N}\) with \(L_N\ge c_{f_0}N\). Positivity of \(G\) gives
\[
\lambda_N^{-2}\ge b^2\Gamma_{L_N}^2
\ge c_{f_0}N^3\chi_{\lfloor L_N/2\rfloor}.
\]
Consequently \(N^3\lambda_N^2\to0\), with the same logarithmic bound using BN7. This argument is restricted to a nonnegative fixed probe; it does not infer a variance lower bound for an arbitrary signed normalizing profile.

## 4. Scope

BN4 is an adaptation of the peer contact-factor theorem to the normalization actually used in the existing 3.3.3 analytic interface. It strengthens the range of available joint tangents without changing the contact normalization \(N^{-3/2}\). It gives no separated reflection amplitude, no scalar four-point defect, no trace approximation, no fixed-power all-mesh law and no conformal Ward identity. In particular, an independent contact noise is compatible with both the Gaussian loophole and the existing auxiliary jet example.
