# A scale-averaged real-tilt energy balance for the critical Gaussian source

Date: 2026-10-06. The state is the specified infinite-volume free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\). The scale \(N\) is real and the Gaussian source is unchanged from the preceding batch. This note proves a uniform cumulative lower bound for the full real-tilt energy loss, relative to the actual scalar non-Gaussian defect. It does not prove scalar-law convergence, monotonicity of the variance-normalized fourth defect, or a positive limiting defect.

## 1. Actual source and retained input

Write

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,\quad
b_N=V_N^{-1/2},\quad
Y_N=b_N\sum_xw_N(x)\sigma_x.
\tag{R1}
\]

Let \(t=\log N\), \(k_N=\frac12\partial_t\log V_N\), and \(c_N=3-k_N\). With the normalization fixed at center zero, put

\[
X_N(a)=b_N\sum_x e^{-|x-a|^2/(2N^2)}\sigma_x,\qquad
K_N=N^2|\nabla_aX_N(0)|^2.
\tag{R2}
\]

The scalar moment generating function, fourth defect, real tilt, and energy loss are

\[
M_N(z)=\mathbb Ee^{zY_N},\quad B_N=3-\mathbb EY_N^4,
\]

\[
Q_N(z)=\frac{\mathbb E[K_Ne^{zY_N}]}{M_N(z)},\qquad
\delta_N(z)=Q_N(0)-Q_N(z),\qquad z\in\mathbb R.
\tag{R3}
\]

The full proofs in `work/gaussian-law-flow-gradient-energy.md` and `work/gaussian-law-flow-signed-energy.md` give

\[
\partial_t M_N(z)=c_N\bigl(zM_N'(z)-z^2M_N(z)\bigr)
+z^2M_N(z)\delta_N(z)+\widetilde R_N(z),
\]

\[
|\widetilde R_N(z)|\le C_R|z|^4e^{-cN}\quad(|z|\le R),\qquad
\delta_N(z)>0\quad(z\ne0),
\tag{R4}
\]

and \(\delta_N\) is even and nondecreasing in \(|z|\). The finite-volume proof retains signed gradient coefficients, reflection symmetry, and the finite summable-field tilt before passing to the prescribed free state. No alternate nonzero-field Gibbs-state prescription enters (R3).

The same retained proof package establishes \(c_N\ge d_0>0\) at all sufficiently large real scales and

\[
V_N\le CN^5,\qquad
V_N/N^{13/3}\longrightarrow\infty,\qquad
0<B_N\le2,\qquad
N^{3/4}\log(2+N)B_N\longrightarrow\infty.
\tag{R5}
\]

The strict susceptibility input used in the second statement is explicitly credited to the original unit's `work/susceptibility-bound.md` and `work/susceptibility-growth-refinement.md`, at the already audited commit `21bffd256553e5c1d07b0ba5a71c80418b238a84`; the Gaussian comparison is \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\). The last statement is this unit's previously proved native capacity and weighted radial-growth composition. These are retained inputs, not new claims of this note.

All variables in (R1)--(R3) are bounded at each fixed scale, because their coefficient vectors are in \(\ell^1\). Scale derivatives and tilt derivatives are therefore ordinary differentiations of bounded spin sums, uniformly on compact scale intervals. The already proved exponential error is uniform on every fixed complex \(z\)-disk.

## 2. Scalar Lee--Yang defect and its exact logarithmic slope

Define, for real \(z\),

\[
H_N(z)=\frac{z^2}{2}-\log M_N(z).
\tag{R6}
\]

The canonical representation in `work/lee-yang-coordinates.md` gives nonnegative masses \(p_j=p_j(N)\), with \(\sum_jp_j\le1\), such that

\[
H_N(z)=\sum_j h(u_j),\qquad
h(u)=u-\log(1+u),\qquad
u_j=\frac{p_jz^2}{2},\qquad
B_N=3\sum_jp_j^2.
\tag{R7}
\]

Any allowed Gaussian canonical mass cancels from \(H_N\). Since \(B_N>0\), \(H_N(z)>0\) for every real \(z\ne0\). The bound \(p_j\le1\) and

\[
\frac{u^2}{2(1+u)}\le h(u)\le\frac{u^2}{2}
\tag{R8}
\]

imply the uniform comparison

\[
\boxed{
\frac{z^4}{24(1+z^2/2)}B_N\le H_N(z)\le\frac{z^4}{24}B_N.
}
\tag{R9}
\]

Both inequalities in (R8) follow directly from \(h(u)=\int_0^u s/(1+s)\,ds\), by replacing the denominator with \(1+u\) or \(1\). All sums and their real derivatives converge locally uniformly, since \(\sum_jp_j^2\le1\).

For \(u>0\), set

\[
\varphi(u)=\frac{2u^2}{(1+u)\bigl(u-\log(1+u)\bigr)},\qquad \varphi(0)=4.
\tag{R10}
\]

This function is strictly decreasing, with \(2<\varphi(u)<4\) when \(u>0\) and \(\varphi(u)\to2\) as \(u\to\infty\). Here is a direct proof of monotonicity. If

\[
a(u)=\frac{(1+u)h(u)}{u^2},
\]

then

\[
a'(u)=\frac{(u+2)\log(1+u)-2u}{u^3}>0.
\]

The numerator vanishes at zero and its derivative is \(\log(1+u)-u/(1+u)>0\), the latter inequality following by differentiation once more. The endpoint values follow from the Taylor expansion of \(\log(1+u)\) at zero and its sublinear growth at infinity. Since \(\varphi=2/a\), the assertions follow.

Termwise differentiation of (R7) now shows

\[
\zeta_N(z):=\frac{zH_N'(z)}{H_N(z)}
=\frac{\sum_j h(u_j)\varphi(u_j)}{\sum_jh(u_j)}.
\]

Consequently

\[
\boxed{
\varphi(z^2/2)\le\zeta_N(z)\le4
\qquad(z\in\mathbb R\setminus\{0\}).
}
\tag{R11}
\]

This uses a scalar canonical product at the same actual scale. It asserts neither complete monotonicity of the signed energy transform nor a sign for its individual higher Taylor coefficients.

## 3. Exact logarithmic balance and an integrable lattice remainder

Combining (R4) with (R6) gives

\[
\partial_t H_N(z)=c_N zH_N'(z)-z^2\delta_N(z)
-\frac{\widetilde R_N(z)}{M_N(z)}.
\tag{R12}
\]

For real \(z\), symmetry gives \(M_N(z)=\mathbb E\cosh(zY_N)\ge1\). Define

\[
\Theta_N(z)=\frac{z^2\delta_N(z)}{H_N(z)}>0,
\qquad
\epsilon_N(z)=-\frac{\widetilde R_N(z)}{M_N(z)H_N(z)}.
\tag{R13}
\]

Thus

\[
\boxed{
\partial_t\log H_N(z)=c_N\zeta_N(z)-\Theta_N(z)+\epsilon_N(z).
}
\tag{R14}
\]

For any fixed \(0<r\le R<\infty\), equations (R4), (R9), and \(M_N(z)\ge1\) give

\[
\sup_{r\le|z|\le R}|\epsilon_N(z)|
\le C_R\frac{e^{-cN}}{B_N}.
\tag{R15}
\]

The cancellation of \(z^4\) in this bound is exact. The last estimate in (R5) implies that the right side is integrable in \(t=\log N\) on a sufficiently large tail. In fact it is eventually at most a fixed multiple of \(e^{-ce^t}e^{3t/4}(1+t)\).

For a fixed sufficiently large \(t_0\), integrate (R14):

\[
\int_{t_0}^{T}\Theta_{e^t}(z)\,dt
=\int_{t_0}^{T}c_{e^t}\zeta_{e^t}(z)\,dt
-\log\frac{H_{e^T}(z)}{H_{e^{t_0}}(z)}
+O_{r,R,t_0}(1).
\tag{R16}
\]

The error in (R16) is uniform in the upper endpoint and in \(r\le|z|\le R\). It is the accumulated lattice remainder in the actual centered source, with no phase-mixture or entropy substitution.

## 4. Uniform cumulative loss at every fixed nonzero real amplitude

The variance identity gives

\[
\int_{t_0}^{T}c_{e^t}\,dt
=3(T-t_0)-\frac12\log\frac{V_{e^T}}{V_{e^{t_0}}}.
\tag{R17}
\]

Equation (R5) therefore yields

\[
\frac12\le
\liminf_{T\to\infty}\frac1{T-t_0}\int_{t_0}^{T}c_{e^t}\,dt
\le
\limsup_{T\to\infty}\frac1{T-t_0}\int_{t_0}^{T}c_{e^t}\,dt
\le\frac56.
\tag{R18}
\]

For \(r\le|z|\le R\), (R9) says \(\log H_N(z)=\log B_N+O_{r,R}(1)\), uniformly in \(N\). The fourth-defect bounds in (R5) give

\[
\liminf_{T\to\infty}\inf_{r\le|z|\le R}
\frac{-\log H_{e^T}(z)}{T-t_0}\ge0,
\]

\[
\limsup_{T\to\infty}\sup_{r\le|z|\le R}
\frac{-\log H_{e^T}(z)}{T-t_0}\le\frac34.
\tag{R19}
\]

Since \(c_N>0\) on this tail, one may multiply (R11) by \(c_N\). Substitution into (R16), followed by (R18)--(R19), proves

\[
\boxed{
\frac{\varphi(R^2/2)}{2}
\le
\liminf_{T\to\infty}\inf_{r\le|z|\le R}
\frac1{T-t_0}\int_{t_0}^{T}\Theta_{e^t}(z)\,dt,
}
\tag{R20}
\]

\[
\boxed{
\limsup_{T\to\infty}\sup_{r\le|z|\le R}
\frac1{T-t_0}\int_{t_0}^{T}\Theta_{e^t}(z)\,dt
\le\frac{49}{12}.
}
\tag{R21}
\]

The upper constant is \(4\cdot(5/6)+3/4=49/12\). The lower constant is strictly larger than one for every finite \(R\), and tends to two as \(R\downarrow0\). No limit of \(k_N\), \(B_N\), or \(M_N\) is assumed.

These conclusions can also be written with \(B_N\) as denominator. For a fixed \(z\ne0\), (R9) and (R13) give

\[
\frac{z^2}{24(1+z^2/2)}\Theta_N(z)
\le\frac{\delta_N(z)}{B_N}
\le\frac{z^2}{24}\Theta_N(z).
\tag{R22}
\]

Consequently

\[
\boxed{
\frac{z^2\varphi(z^2/2)}{48(1+z^2/2)}
\le
\liminf_{T\to\infty}\frac1{T-t_0}
\int_{t_0}^{T}\frac{\delta_{e^t}(z)}{B_{e^t}}\,dt,
}
\tag{R23}
\]

\[
\boxed{
\limsup_{T\to\infty}\frac1{T-t_0}
\int_{t_0}^{T}\frac{\delta_{e^t}(z)}{B_{e^t}}\,dt
\le\frac{49z^2}{288}.
}
\tag{R24}
\]

The bounds in (R23)--(R24) do not assert existence of the time average. Their small-amplitude constants are consistent with the retained fourth-order identity: \(\delta_N(z)=\frac12[-\operatorname{Cov}(K_N,Y_N^2)]z^2+O_N(z^4)\) and \(H_N(z)=B_Nz^4/24+O_N(z^6)\), so formally \(\Theta_N(z)\to12[-\operatorname{Cov}(K_N,Y_N^2)]/B_N\) at each fixed scale. The proof above does not exchange that small-amplitude limit with the infinite scale average.

## 5. One common sequence of scales for a compact real-amplitude interval

Fix \(0<r\le R<\infty\), and choose

\[
0<\eta<\frac{r^2\varphi(r^2/2)}{48(1+r^2/2)}.
\tag{R25}
\]

Equation (R23) at \(z=r\) implies that there are arbitrarily large real scales for which \(\delta_N(r)\ge\eta B_N\). Otherwise the time average on its left would eventually be bounded by \(\eta\). Since \(\delta_N\) is nondecreasing in \(|z|\), these same scales satisfy

\[
\boxed{
\inf_{r\le|z|\le R}\delta_N(z)\ge\eta B_N.
}
\tag{R26}
\]

Thus a single unbounded sequence of scales works simultaneously for the entire fixed interval. In terms of the unnormalized transform,

\[
-\operatorname{Cov}(K_N,e^{zY_N})=M_N(z)\delta_N(z)\ge\eta B_N
\quad(r\le|z|\le R)
\tag{R27}
\]

on that sequence, because \(M_N(z)\ge1\). The conclusion uses monotonicity of the actual energy tilt; pointwise-in-\(Y_N\) monotonicity of the conditional energy is unnecessary.

## 6. Consequence and remaining estimate

The mixed energy term in the fixed-amplitude law flow cannot be \(o(B_N)\) at every large scale for any fixed nonzero real amplitude. Equations (R20)--(R27) establish this for the full exponential transform, without assuming a sign for a higher signed cumulant and without extending a real-field inequality to imaginary fields.

The fixed-amplitude drift remains the difference \(c_N\zeta_N(z)-\Theta_N(z)\) in (R14). Its positive and negative contributions have comparable cumulative size, while their centered difference has not been shown to have a finite improper integral. A finite signed integral of that difference for a determining family of amplitudes and positive sources would yield the missing convergence of scalar shapes; the present balance does not prove it. Gaussian limits remain allowed because \(B_N\) itself may tend to zero. The pure-power amplitude needs its separate centered integral of \(k_N-\kappa\).

## 7. Read and derivation record

The complete texts of `work/lee-yang-coordinates.md`, `work/gaussian-law-flow-entropy-and-score.md`, `work/gaussian-law-flow-gradient-energy.md`, `work/gaussian-law-flow-signed-energy.md`, and `work/fourth-cumulant-matrix-and-field-comparison.md` were read for this branch. The only mathematical inputs to this note are the canonical product, actual source-flow error, real-tilt energy sign and monotonicity, and native growth bounds identified in Section 1. Their original proof and source records remain authoritative for their scope; this note does not relabel every earlier primary proof as newly reread.

Every new scalar estimate, endpoint bound, limit order, and uniformity assertion used here is proved above. The entropy conditional covariance from the preceding batch is not removed or altered. No theorem is imported from the higher-Ursell or multivariate reciprocal-transform literature.
