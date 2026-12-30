# Bounded late-source refresh: fixed cubic detection and the observation cutoff

Date: 2026-10-07, batch 9. Investigator: bond_law. **Directed conditional PASS.** This bounded refresh does not certify every historical premise or change a batch-9 main theorem.

## 1. Exact objects read

Both files were read completely via the GitHub plugin; their UTF-8 bytes reproduce the requested blobs.

Commit: 074b34ab1cebc3184cfd507df86851f0e2837c99. Root-supplied tree, not refetched: f4395c623596960914e2648dc83b454d5a45bb33.

| Unit 3.3.3 source | Bytes / lines | Git blob | SHA256 |
| --- | --- | --- | --- |
| [cubic-boundary-extension.md](https://github.com/TheorySwampland/ising-model/blob/074b34ab1cebc3184cfd507df86851f0e2837c99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/cubic-boundary-extension.md) | 28,859 / 411 | 910a56868c377a7b703ca44ea9fa8c5c299e6457 | e89224c39a582d2e88160604b25efddcf5535b6d6d3e9e80b73e1e723e98d411 |
| [review-cubic-boundary-extension.md](https://github.com/TheorySwampland/ising-model/blob/074b34ab1cebc3184cfd507df86851f0e2837c99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-cubic-boundary-extension.md) | 28,548 / 382 | 197c5edc372c575bf3a826f80a76ed715fd4477d | 76026a3441bc4941a2041a94ab57a004951cf5b87243a661d7e772564b5ba1e2 |

The review binds candidate SHA256 b96713be0e45da589c5d38b2f51200ea038cb0973ddab1131c8a654447c8e0b0. The main reports a status-only adoption change; the published mathematics was directly read here.

The comparison is [boundary-observation-clock.md](boundary-observation-clock.md) and its [review](review-boundary-observation-clock.md): mathematical freeze SHA256 67daa5a8a819a67c2393e41ea66c4ef9aab74a8f70d65f2ccc0149b44c6aafbf, blob 34078fee02c309798483fe40f5ca7ac079020ddf.

## 2. The precise conditional equivalence

CP requires the actual global bound P with \(p=2\Delta\in(1,2)\), the locally uniform off-diagonal Riesz asymptotic R with fixed \(c>0\), and one actual field-law subsequence of those spacings. Traces, moments and kernels belong to that same \(\mu\). Outer volume tends to infinity first. Tests, cutoff and polynomial coefficients are selected after \(\mu\), then fixed before the lattice limits.

The conditional equivalence is
\[
\mu\text{ non-Gaussian}
\iff \exists f=\rho\otimes\psi\ge0,\ h\ge0:\ b_{f,h}\ne0
\iff \exists f=\rho\otimes\psi,h,\ R<\infty,\lambda:\ \mathcal D_\mu(P_{f,h,R,\lambda})<d_f.
\tag{LC1}
\]
Here all tests are nonnegative, nonzero and compact smooth, with a positive bulk normal gap. LP's baseline \(d_f\) is the limiting **complete microscopic** linear-prediction defect.

Necessity also uses the inherited same-law trace, Euclidean invariance, separated analyticity, original point-kernel convergence, and positive-source Lee–Yang detection. LC1 is not asserted for arbitrary Riesz-covariance fields. P, R and a non-Gaussian actual tangent remain unproved here.

## 3. Finite polynomial cost independently recomputed

Write \(X=\Phi(f)\), \(L_f=T(h_f)\), \(L_R=T(h_{f,R})\), and
\[
Y=T(h),\quad v=EY^2,\quad C_h=Y^3-3vY,\quad S=EC_h^2,\quad
\epsilon_R^2=E(L_f-L_R)^2.
\]
Set \(b_R=E[(X-L_R)C_h]\), \(b=E[(X-L_f)C_h]\). For centered linear \(Z\), \(E[ZC_h]=\kappa_4(Z,Y,Y,Y)\). This normal ordering does not make the cubic orthogonal to actual linear traces.

Finite-mesh versions satisfy \(m=E[X\mid\sigma_B]\) and
\[
E|m-P|^2=E[XX^-]-2E[XP]+EP^2.
\]
Passing fixed moments in the prescribed order, then expanding \(P=L_R+\lambda C_h\) using linear orthogonality, gives
\[
\mathcal D_\mu(P)=d_f+\epsilon_R^2-2\lambda b_R+\lambda^2S.
\tag{LC2}
\]
The limiting \(v\) stays fixed at every mesh; finite-mesh cumulant cancellation is not assumed.

Cauchy gives \(|b_R-b|\le\epsilon_R\sqrt S\). Minimizing LC2 yields
\[
\lambda=b_R/S,\qquad
\mathcal I_R=b_R^2/S-\epsilon_R^2.
\tag{LC3}
\]
If \(b=0\), \(\mathcal I_R\le0\) always. If \(b\ne0\), a finite \(R\) with \(\epsilon_R\sqrt S\le|b|/4\) gives \(\mathcal I_R\ge b^2/(2S)>0\). The cutoff cost is essential.

The kernel mass and Fourier ratio were recomputed:
\[
s=1-p/2,\qquad
\mathsf P_\tau(z)=\frac{s}{\pi}
\frac{\tau^{2s}}{(\tau^2+|z|^2)^{1+s}},\qquad
\widehat{\mathsf P_\tau}=Q(q,\tau)/Q(q,0).
\]
Thus \(h_f=O(|z|^{-(4-p)})\). Scaling its double tail integral gives \(\epsilon_R^2\le C_fR^{p-4}\), with integrable diagonal since \(p<2\).

Given the adopted Lee–Yang bound \(m_6\ge15v^3-15vq\), \(q=3v^2-m_4\ge0\), CP19's algebra checks: \(S\ge6v^3-9vq\), \(S\ge q^2/v\), \(S\le18v^3\). Splitting at \(q=v^2/2\) proves \(v^3/4\le S\le18v^3\). The historical factorization was not reread.

## 4. Reconstruction of cubic completeness

The three-pairing current inequality CP22 bounds the actual separated fourth kernel by
\[
-2\min_{\{ij\}\{kl\}}|x_i-x_j|^{-p}|x_k-x_l|^{-p}
\le U_4\le0.
\]
Fix three distinct plane sources and write \(u(z)\) for the remaining plane variable. Choosing a different partner near each collision makes \(u\) globally bounded off those points, with \(u=O(|z|^{-p})\) at infinity.

If all \(b_{f,h}\) vanish, positive-cone polarization gives the mixed identity with coefficient six. Bulk product tests localize; boundedness of \(u\) and the \(L^1\) regression tail justify Fubini and cutoff removal:
\[
U_4((\tau,z),(0,y_1),(0,y_2),(0,y_3))
=(\mathsf P_\tau*u)(z).
\tag{LC4}
\]
Locally uniform bounds over separated source triples upgrade the tensor identity to this continuous pointwise identity.

Analyticity gives an \(O(\tau)\) normal increment, which is \(o(\tau^{2s})\) since \(2s=2-p<1\). The integral quotient converges absolutely: local \(C^1\) gives radial majorant \(r^{-2s}\), and boundedness controls infinity. Hence \((-\Delta)^su=0\) off the sources.

The review's added distributional step is valid:
\[
\|(-\Delta)^s\varphi\|_1
\le C_s(\|\nabla\varphi\|_1+\|\varphi\|_1).
\]
Thus \(F=(-\Delta)^su\) is tempered and supported at the three points. Rescaled compact tests satisfy \(|\langle F,\varphi_\epsilon\rangle|\le C\epsilon^{2-2s}\to0\). Arbitrary test jets exclude every Dirac derivative, including the mass. With \(F=0\), Fourier division on tests away from zero shows \(\operatorname{supp}\widehat u\subset\{0\}\); boundedness and decay force the resulting polynomial to vanish.

Euclidean invariance handles nondegenerate tetrahedra; continuity handles other separated configurations. P and pairing majorants remove all fourth-order contacts, including cross-pair diagonals. The inherited detection theorem then gives Gaussianity, proving the required contrapositive.

CP3's block-pair Riemann sum also checks: P gives diagonal budget \(O((a+\delta)^{3-p})\), and R identifies the complement, giving a positive constant multiple of the selected \(\Gamma\)-tangent. The trace's thin-layer theorem remains adopted.

## 5. Exact relationship with this batch's BO cutoff

CP's degree-three polynomial has fixed tests \(h_{f,R},h\) and fixed \(v,\lambda\). BO19–BO25 applies to its original homogeneous microscopic observation, replacing CP §8's longer time by
\[
T_a=8(2-p+\varepsilon)\log(1/a),
\qquad
\mathcal T_{X_a-P_a}(T_a)
\le C\left[a^\varepsilon+\frac{a^{2-p}}{\log(1/a)}\right].
\tag{LC5}
\]
For the complete finite-plane linear predictor, checkerboard coercivity and the uniformly bounded bulk variance under P give \(\|g_{a,M}\|_2^2\le C\). BO16–BO18 therefore give, on the same homogeneous experiment and same time,
\[
\mathcal T_{X_a-L_{a,M}}(T_a)
\le C[a^\varepsilon+1/\log(1/a)].
\]
For the two odd residuals, let \(I_L,I_P\) be retained energies and \(D_L,D_P\) complete energies. Finitely,
\[
(I_L-I_P)-(D_L-D_P)
=\mathcal T_{X-P}-\mathcal T_{X-L}.
\tag{LC6}
\]
The error vanishes uniformly in outer volume. With CP/LP's defect limits, both ordered limsup and liminf of \(I_L-I_P\) tend along the same spacings to \(\mathcal I_R\). The finite difference is taken first, avoiding subtraction of unrelated limsup values. No integrand sign follows.

BO37 changes the experiment and supplies neither P nor R. LC1 supplies no nonzero \(b\) or positive retained budget by itself.

## 6. Hidden energy and historical audit boundary

Here \(V_f=E_\mu[X\,X^-]\), with \(X^-=\Phi(f^-)\), is the reflected covariance, not the ordinary variance \(E_\mu X^2\).

For the actual trace algebra, \(m_f=E[X\mid\mathcal T]\). Polynomial density and finite-defect positivity give \(\|m_f\|_2^2\le V_f\), hence
\[
d_f=\|m_f-L_f\|_2^2+(V_f-\|m_f\|_2^2).
\]
Both terms are nonnegative. Cubic improvement certifies the first, without extinguishing the hidden second term. For a Gaussian tangent \(m_f=L_f\), so a positive LP deficit can be entirely hidden. No limiting Markov theorem follows.

Historical interfaces below are reported identities, not newly complete audits:

| Interface | Source identity reported there | Boundary retained here |
| --- | --- | --- |
| Complete linear predictor | 3.3.3 linear-plane-projection.md, blob 30228b0357c27b2d89bfae101f172be9f104b99b | Baseline and graph-core adopted; CP20 passage checked |
| Analytic/Euclidean kernels | 3.3.3 analytic-four-point-shape.md, blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a | Rotation/kernel convergence chains adopted |
| Same-law plane trace | 3.3.5 plane-trace.md at f245ef496b4de1c8fba44871c6b1f1f2afa9163c, blob 85c4847484ba2473271f08ded4e16c8fd7ce9fbd | Trace/all-moment theorem adopted |
| Gaussian detection | 3.3.4 gaussian-detection-repair.md at the same pin, blob c8033128742b87b2667aa6690c7bfe916492bdbe | Lee–Yang/detection adopted; sixth-moment algebra checked |

CP20's fixed-\(a\) cubic covariance is dominated by finitely many translates of \(G\), in plane \(\ell^2\) because \(p>1\). Given LP's strong coefficient convergence, dominated convergence proves the scalar-product limit. That graph-core theorem is not newly proved.

ADC 1912.07973v4 (3.11) and Caffarelli–Silvestre math/0608640v2 §§2.4, 3.1 are the reported primary sources. Their displayed calculations were reconstructed without reopening the papers or pursuing other new manuscripts. The original target, a positive amplitude, and hidden-energy extinction remain open.
