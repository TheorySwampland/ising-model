# A polynomial boundary cost for a finite zero certificate

Ising 3.3.9, batch 04. Date: 2026-10-09, Asia/Shanghai. Derivation: root; explicit constant and complete write-up: `zero_geometry`. Read-only repository checkpoint: `3a3508a4335e81173eb42b3517cce6b2e4fddad2`.

The [complete problem](../input/problem.md) remains the target. This is a corollary of the already proved scalar boundary comparison in [boundary-scale.md](boundary-scale.md), BS2 and BS23k–BS23l, and the established positive-source Lee–Yang sum rules. It transfers an existing finite normalized zero certificate. It supplies no new positive amplitude or finite zero-localization input for the growing three-dimensional critical model.

## 1. Exact source and normalization

Fix one nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\). In precisely the prescribed original critical infinite free state
\(\mu_c=\mu_{\beta_c}^{\mathrm f}\), set, for every sufficiently large real \(N\),
\[
 M_N=\sum_{x\in\mathbb Z^3}f(x/N)\sigma_x,
 \qquad V_N=E_{\mu_c}M_N^2,
 \qquad X_N=M_N/\sqrt{V_N}.
 \tag{ZB1}
\]
The source is finite at each fixed \(N\); \(N\) is not restricted to integer scales. Let \(R\) be an integer such that the entire source lies in the actual nearest-neighbor free cube \(\Lambda_R\), at exactly the same coupling \(\beta_c\). Use the same weights, and write
\[
 v_{N,R}=E_{\Lambda_R,\beta_c}^{\mathrm f}M_N^2,
 \qquad Y_{N,R}=M_N/\sqrt{v_{N,R}},
 \qquad \delta_{N,R}=\frac{V_N-v_{N,R}}{V_N}.
 \tag{ZB2}
\]
There are constants \(C_f,L_f,N_f<\infty\), from the preceding batch, such that for every real \(N\ge N_f\) and every integer \(R\ge L_fN\),
\[
 0\le\delta_{N,R}<1,\qquad
 \delta_{N,R}\le C_fN/R.
 \tag{ZB3}
\]
Those constants refer to the original fixed lattice model and fixed probe. Their numerical values have not been computed.

Define each law's own variance-normalized fourth deficit by
\[
 K_N=3-E_{\mu_c}X_N^4,
 \qquad K_{N,R}^{\mathrm f}=3-E_{\Lambda_R,\beta_c}^{\mathrm f}Y_{N,R}^4.
\]
The established boundary result is
\[
 K_N\ge K_{N,R}^{\mathrm f}-\Psi(\delta_{N,R}),
 \qquad
 \Psi(u)=12u[1+\log(2/u)],\quad 0<u\le1,\quad \Psi(0)=0.
 \tag{ZB4}
\]
In particular, the two fourth deficits in this formula are normalized separately. No monotonicity of fourth cumulants is used.

Let \(y_{1,N}\) be the first positive imaginary zero distance of
\(z\mapsto E_{\mu_c}e^{zX_N}\), and let \(y_{1,N,R}^{\mathrm f}\) be the corresponding distance for \(z\mapsto E_{\Lambda_R,\beta_c}^{\mathrm f}e^{zY_{N,R}}\). If \(\rho_{1,N}\) and \(\rho_{1,N,R}^{\mathrm f}\) instead denote raw magnetic-field zero distances, then
\[
 y_{1,N}=\sqrt{V_N}\,\rho_{1,N},\qquad
 y_{1,N,R}^{\mathrm f}=\sqrt{v_{N,R}}\,\rho_{1,N,R}^{\mathrm f}.
 \tag{ZB5}
\]
Every bound below concerns \(y_1\), not an unnormalized thermodynamic zero.

## 2. Finite zero to original fourth deficit

For either bounded variance-one positive-source law, its already established Lee–Yang product and sum rules read
\[
 F(z)=\prod_{j\ge1}\left(1+\frac{z^2}{y_j^2}\right),
 \qquad \sum_{j\ge1}y_j^{-2}=\frac12,
 \qquad K=12\sum_{j\ge1}y_j^{-4}.
 \tag{ZB6}
\]
Zeros are counted with multiplicity. Keeping the first zero gives the lower bound; using \(y_j^{-4}\le y_1^{-2}y_j^{-2}\) gives the upper bound:
\[
 \boxed{\frac{12}{y_1^4}\le K\le\frac6{y_1^2}.}
 \tag{ZB7}
\]
The critical infinite-state use of (ZB6) is at a fixed finite source, obtained from increasing finite free boxes before varying \(N\), as checked in the earlier source and boundary manuscripts. There is no exchange of this outer-volume limit with the growing-source limit.

Suppose a finite certificate, for the same \(N,R\) as in (ZB2), gives
\[
 y_{1,N,R}^{\mathrm f}\le T.
 \tag{ZB8}
\]
It then follows immediately from (ZB4) and (ZB7) that
\[
 \boxed{
 K_N\ge\left[\frac{12}{T^4}-\Psi(\delta_{N,R})\right]_+.
 }
 \tag{ZB9}
\]
No zero separation, zero simplicity, characteristic-function sign change, or contour margin is needed for this scalar implication. The input is the actual finite normalized first-zero bound (ZB8).

## 3. Explicit polynomial threshold

For \(T\ge\sqrt2\), put
\[
 d(T)=\frac1{10T^4\log(4T)}.
 \tag{ZB10}
\]
The sum in (ZB6) implies that any normalized positive zero is at least \(\sqrt2\), so this range is a harmless necessary range for a usable bound \(T\). It also gives \(0<d(T)<1\).

The function \(\Psi\) is increasing on \((0,1]\), because
\(\Psi'(u)=12\log(2/u)>0\). If \(0\le\delta\le d(T)\), therefore,
\[
 \Psi(\delta)\le\Psi(d(T))
 =\frac{12}{10T^4\ell_T}
       [1+\log(20T^4\ell_T)],
 \qquad \ell_T=\log(4T).
 \tag{ZB11}
\]
The bracket can be bounded without an asymptotic approximation:
\[
 1+\log(20T^4\ell_T)
 =4\ell_T+\log\ell_T+1-\log(64/5)
 \le5\ell_T.
\]
Here \(\log\ell_T\le\ell_T-1\) for every \(\ell_T>0\), and \(\log(64/5)>0\). Consequently
\[
 \boxed{
 0\le\delta\le[10T^4\log(4T)]^{-1}
 \quad\Longrightarrow\quad
 \Psi(\delta)\le\frac6{T^4}.
 }
 \tag{ZB12}
\]
At \(\delta=0\) the implication uses the defined value \(\Psi(0)=0\).

Combining (ZB8), (ZB9) and (ZB12) proves the announced transfer:
\[
 \boxed{
 y_{1,N,R}^{\mathrm f}\le T,\quad
 \delta_{N,R}\le[10T^4\log(4T)]^{-1}
 \quad\Longrightarrow\quad
 K_N\ge\frac6{T^4}>0,\qquad y_{1,N}\le T^2.
 }
 \tag{ZB13}
\]
The final inequality follows from the **upper** bound in (ZB7):
\(6/T^4\le K_N\le6/y_{1,N}^2\).
This changes the zero-radius bound from \(T\) to \(T^2\) while retaining a positive original-model fourth amplitude.

By (ZB3), a sufficient physical-radius condition is explicitly
\[
 \boxed{
 \frac RN\ge
 \max\{L_f,\;10C_fT^4\log(4T)\}.
 }
 \tag{ZB14}
\]
Thus the depth needed for this scalar amplitude transfer grows as \(T^4\log T\). The constant depends on the independently proved \(C_f\); (ZB14) is not a numerically evaluated box-size prescription.

## 4. Quantifier for a growing finite family

Fix a finite \(T\ge\sqrt2\), choose a single \(L\) satisfying
\[
 L\ge\max\{L_f,10C_fT^4\log(4T)\},
 \qquad R_N=\lceil LN\rceil.
 \tag{ZB15}
\]
If an independent argument proves
\[
 y_{1,N,R_N}^{\mathrm f}\le T
 \quad\text{for every real }N\ge N_0,
 \tag{ZB16}
\]
then, for every real \(N\ge\max\{N_f,N_0\}\),
\[
 \boxed{K_N\ge6/T^4,\qquad y_{1,N}\le T^2.}
 \tag{ZB17}
\]
Integer rounding is harmless since \(R_N/N\ge L\). The same pointwise implication applies if the finite input is available only on a stated subset of real scales; it then yields a conclusion only on that subset.

The phrase **same finite family** in (ZB16) is essential. A bound established at some shallower depth \(L_0\) does not authorize increasing the cube to the \(L\) in (ZB15) while retaining the same normalized first-zero bound. The variance normalization changes with the box, and no monotonicity of normalized zeros under that change is assumed. An input \(T=T(L)\) must instead satisfy its own compatibility inequality
\(L\ge10C_fT(L)^4\log(4T(L))\), together with the geometric source-enclosure condition. This corollary does not solve that compatibility problem.

The prior whole-circle argument in [boundary-scale.md](boundary-scale.md), BS25–BS30, remains useful when a zero count or a radius close to the finite certificate must be retained. The present corollary addresses the scalar non-Gaussian amplitude and accepts the explicit larger radius \(T^2\). It follows directly from the already reviewed Binder continuity estimate; no older proof was re-audited to obtain it.

## 5. Remaining input

No bound of the form (ZB16) is proved here for growing actual finite free critical cubes. Neither finite-volume non-Gaussianity at each fixed size nor the qualitative thermodynamic pinching of raw magnetic zeros supplies this variance-normalized input. The fixed probe, original critical free-state prescription, actual finite boundary, separate variance normalization, full real scale and finite-family compatibility are retained throughout.

If the complete field and moment convergence in the original problem were independently proved, (ZB17) would certify a non-Gaussian limiting positive probe, after matching the nonzero limiting variance. The corollary itself proves neither that convergence nor a fixed pure-power normalization. The remaining OS/clustering, separated smooth kernel and full Möbius requirements are unchanged.
