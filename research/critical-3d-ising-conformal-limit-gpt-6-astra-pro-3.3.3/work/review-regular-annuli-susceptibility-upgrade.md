# Root review of the critical regular-annulus upgrade

Written 2026-10-06. Reviewed manuscript: [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md), complete Sections 1–8, 528 lines, 23015 bytes, SHA256 6b97ac8d257aa44c5816d88b84ed7ff2091c1b1851995dd6a24eef4205a88fc4, Git blob c952f5895a4d4627b8a140022169b56ca6ddb574.

Root identified the unused older susceptibility input and checked the counting proposal before the author wrote the complete manuscript. The review below then independently recalculates the frozen proof, its geometric interfaces, and its exact parameter range. This collaboration is disclosed; the review is not external certification. The author file and all older proof files remain unchanged.

## 1. Verdict and exact scope

The proof passes for the prescribed critical free nearest-neighbor Ising covariance on \(\mathbb Z^3\).

For every fixed \(\gamma>3/2\), and every \(M\ge r^\gamma\) with \(r\) sufficiently large, it supplies at least \(c_\gamma\log(M/r)\) complete regular dyadic annuli in \([r,M/2]\). The constants in all four regularity properties are independent of these radii. A fixed proportional separation can be imposed with only a constant loss.

Consequently the already proved pair-current comparison gives, for every fixed \(0<\delta<1/9\),

\[
\sup_{\substack{1\le n\le\lfloor N^\delta\rfloor\\
x\in\Lambda_n,\ p\notin\Lambda_N}}
\operatorname{TV}\left(
\mu_{xp}|_{E(\Lambda_n)},\mu_{x\infty}|_{E(\Lambda_n)}
\right)\le C_\delta(\log N)^{-1/2}.
\tag{R1}
\]

This concerns the complete internal integer counts of one current, uniformly in the remote endpoint, at every sufficiently large outer radius. There is no near-critical uniformity claim and no endpoint statement at \(\gamma=3/2\) or \(\delta=1/9\).

The new result does not establish the original field limit, its fixed power and amplitude, non-Gaussianity, the full OS package, or special conformal covariance. Those remain the joint obligations in [the exact target](../input/problem.md).

## 2. The inherited growth input is genuinely all-scale

The quantity
\(\chi_R=\sum_{\|x\|_\infty\le R}G(x)\)
uses the infinite-volume free critical correlation, restricted only in the summation variable. It is not the susceptibility of a finite free Gibbs box.

The original unit's pinned susceptibility proof and refinement establish
\(\chi_R/R^{4/3}\to\infty\) along all integer critical radii. The complete reconstruction in [susceptibility-tangent-budget.md](susceptibility-tangent-budget.md) and [its review](review-susceptibility-tangent-budget.md) were reread. They retain the actual DCP critical inequality, the MMS shell comparison, the all-ratio infrared input, and the limit order needed for strict divergence.

For the present proof only

\[
cR^{4/3}\le\chi_R\le CR^2
\tag{R2}
\]

is used. The lower bound extends to real \(R\ge1\) by \(R/\lfloor R\rfloor\le2\), and by decreasing a positive constant on bounded radii. The upper bound follows from the already audited sliding infrared theorem with a fixed lower radius.

In particular, no positive-density statement about Gaussian widths can replace the lower half of (R2). The recently read peer variance-density result is a separate theorem and is not an input to this upgrade. The original source commit 21bffd256553e5c1d07b0ba5a71c80418b238a84 and its two exact blobs are retained in the author manuscript; the susceptibility result is not attributed to the present batch.

## 3. Recalculation of the dyadic count

Write \(p=4/3\) and
\(\theta=(p\gamma-2)/(\gamma-1)>0\).
For \(M\ge r^\gamma\),

\[
\log(\chi_M/\chi_r)
\ge p\log(M/r)-(2-p)\log r-C
\ge\theta\log(M/r)-C.
\tag{R3}
\]

The sign of \(2-p\) matters in using
\(\log r\le\log(M/r)/(\gamma-1)\). It is positive.

Set \(k_0=\lceil\log_2r\rceil\), \(K=\lfloor\log_2M\rfloor\),
\(D=K-k_0\), and \(u_j=\log\chi_{2^j}\).
One can check the rounding directly:

\[
D\ge(\gamma-1)\log_2r-2,\qquad
k_0\le\frac{D+2}{\gamma-1}+1.
\]

Thus (R2) implies

\[
u_K-u_{k_0}\ge
[pD-(2-p)k_0]\log2-C
\ge aD-C_\gamma,\qquad a=\theta\log2.
\tag{R4}
\]

The all-ratio infrared estimate gives in particular

\[
0\le u_{j+1}-u_j\le B=\log(4C_{\rm IR}).
\tag{R5}
\]

This fixed increment bound is sufficient for the counting step. It does not introduce a multiplicative \(C_{\rm IR}\) at each scale into an estimate which requires a single all-ratio constant.

Choose \(b=7\), then choose one fixed integer \(h\) with
\((\log2)/h\le a/4\). Use disjoint blocks of \(h\) increments starting at \(k_0+b\), ending before \(K\). Their total omitted length is less than \(b+h\). By (R4)–(R5), their total gain is at least
\(aD-C_\gamma-B(b+h)\), hence at least \(aD/2\) once \(r\) exceeds a fixed threshold.

A bad block has gain less than \(\log2\), every block has gain at most \(Bh\), and the number of blocks is at most \(D/h\). If \(g\) blocks are good, then

\[
\frac{aD}{2}\le gBh+\frac{D\log2}{h}
\le gBh+\frac{aD}{4},
\qquad
g\ge\frac{aD}{4Bh}.
\tag{R6}
\]

Also \(D\ge\log_2(M/r)-2\), so \(D\) is a fixed positive fraction of \(\log_2(M/r)\) after the same lower threshold is increased. No bounded terminal interval was charged once for every block.

For a good block starting at \(k_0+b+jh\), use the radius \(m=2^{k_0+jh}\) and \(T=2^{b+h}\). Its gain says

\[
\chi_{Tm}\ge2\chi_{128m},\qquad r\le m,\qquad Tm\le M.
\tag{R7}
\]

Since \(T>2\), every such marker radius lies in the required \([r,M/2]\). The fixed factor 128 needed for the wider annulus was paid for in the initial block construction. These estimates prove a count of distinct scales, not just total logarithmic growth.

## 4. Recalculation of the axial comparison and P1

The annulus outside \(128m\) contains at most \(CT^3m^3\) sites. By MMS every correlation there is at most \(q(128m)\). Equation (R7) yields

\[
CT^3m^3q(128m)\ge
\chi_{Tm}-\chi_{128m}\ge\chi_m.
\tag{R8}
\]

The cube of radius \(\lfloor m/96\rfloor\) has order \(m^3\) sites and their \(\ell^1\) norms do not exceed \(m/32\). For dyadic \(m\ge256\), this latter radius is an integer. Hence

\[
\chi_m\ge cm^3q(m/32),\qquad
q(128m)\ge c_Tq(m/32).
\tag{R9}
\]

For any point in \(\operatorname{Ann}(m/2,8m)\), its infinity norm is above \(m/2\) and its \(\ell^1\) norm is at most \(24m\). MMS therefore puts its correlation between \(q(128m)\) and \(q(m/32)\). This proves P1 on exactly the wider annulus in Panis Definition 5.2.

The primary ADC definition uses \(4m\) as its outer radius and reverses the numbering of the last two properties. The manuscript handles both differences explicitly; an unmodified appeal to the narrower definition would not have sufficed.

## 5. P2 has a valid normal and transverse proof

For a fixed transverse displacement, let
\(v_j=G((j,z_\perp))\), \(w_j=q(j)+v_j\).
The positive spectral measure is that of the quadratic transverse test
\((\sigma_0+\sigma_{z_\perp})/\sqrt2\). Its mass is
\(1+G((0,z_\perp))\le2\). When \(z_\perp=0\), this simply gives \(w_j=2q(j)\) and mass two; no exceptional normalization is lost.

Coordinate monotonicity and
\(\lambda^j(1-\lambda)\le Cj^{-1}\lambda^{\lfloor j/2\rfloor}\)
give

\[
0\le v_j-v_{j+1}
\le w_j-w_{j+1}
\le \frac Cj w_{\lfloor j/2\rfloor}
\le \frac{2C}{j}q(\lfloor j/2\rfloor).
\tag{R10}
\]

The last step follows from \(G((s,z_\perp))\le q(s)\); it does not require \(s\) to dominate the transverse coordinates. An individual off-axis correlation has not been assigned a positive spectral measure.

For the change of a nondominant coordinate, independently check the author's two reflection planes. After cubic symmetry, let \(z_i=n=\|z\|_\infty\). The reflection in
\(x_i+\varepsilon x_j=-1\) sends the origin to \(-e_i-\varepsilon e_j\). If \(v_i+\varepsilon v_j\ge-1\), the origin and \(v\) are on the same closed side. MMS and translation invariance give
\(G(v+e_i+\varepsilon e_j)\le G(v)\).

Taking \(v=z-e_i\) proves the upper bound in

\[
G(z+e_i)\le G(z+\varepsilon e_j)\le G(z-e_i).
\tag{R11}
\]

For the lower bound use the plane \(x_i-\varepsilon x_j=-1\) with \(v=z+\varepsilon e_j\). The two side conditions are
\(n-1+\varepsilon z_j\ge-1\) and
\(n-\varepsilon z_j-1\ge-1\), both consequences of \(n\ge|z_j|\).
These reflections preserve the lattice and its nearest-neighbor edges. If a test point is on the plane, its comparison reduces to equality. Ties between dominant coordinates cause no loss.

Coordinate monotonicity also brackets \(G(z)\) by the two outer values in (R11). Adding (R10) at \(n-1,n\) therefore bounds every coordinate step. If \(m/4\le|z|\le9m\), both indices are of order \(m\) and their half-indices are at least \(m/32\), for \(m\ge256\). Thus

\[
|G(z+\varepsilon e_j)-G(z)|\le Cm^{-1}q(m/32).
\tag{R12}
\]

For two points in the wider annulus with \(\ell^1\) separation less than \(m/4\), a shortest coordinate path stays in the enlarged interval \(m/4<|z|<9m\). Sum (R12) and then use (R9). If the separation is at least \(m/4\), its infinity norm is at least \(m/12\), so P1 alone supplies P2. The conversion of norms costs only the fixed factors \(3\) and \(8\).

This proves P2 for every pair of points in the complete wider annulus, including pairs whose long direct paths might cross near the origin.

## 6. P3, P4, and the final separation

The annulus \(\operatorname{Ann}(m,2m)\) has order \(m^3\) sites with correlations at least \(q(6m)\ge q(128m)\). Equation (R8) gives

\[
\chi_{2m}-\chi_m\ge c_T\chi_m.
\tag{R13}
\]

This is P3 in the adopted convention.

For every \(x\in\Lambda_m\), the same MMS comparison gives
\(G(x)\ge c_T\chi_m/m^3\). For \(|y|=L\ge m\), first retain an inner cube to obtain
\(q(L)\le C\chi_L/L^3\), then apply the one-constant all-ratio bound. The result is

\[
G(y)\le C\chi_m/(m^2L),\qquad
G(y)/G(x)\le C_Tm/L.
\tag{R14}
\]

A sufficiently large fixed multiplier therefore proves P4. This step uses the infinite-volume critical susceptibility at both radii; no bulk estimate is transplanted into a finite free box.

For a prescribed spacing \(Q\), select one residue class of dyadic indices modulo an integer \(q_0\) with \(2^{q_0}\ge Q\). At least a \(1/q_0\) fraction of the good indices remain. Since \(Q\) is fixed after \(\gamma\) and its regularity constants, this preserves the logarithmic abundance uniformly in \(r,M\).

## 7. The pair-current interface and the exponent budget

The frozen pair-source proof, published at ebfb540c78310f8b4ed4da2ea20fb96508fa8633, supplies

\[
\eta_1(n,N)\le C\left[
L^{-1/2}+(MN^{-\kappa})^{1/2}+n^2/r
\right]
\tag{R15}
\]

for a deterministic family of \(L\) separated regular annuli in \([r,M/2]\), provided
\(\kappa<1/3\), \(r\ge6n\), \(M\ge2r\), \(N\ge C_0M\), and
\(C_\kappa MN^{-\kappa}\) is sufficiently small.

Its finite switch, source-cluster failure estimate, and two-hit concentration only read the four regularity properties and their constants. The number \(\gamma>2\) occurred in the predecessor solely when invoking the available abundance theorem. The present proof may therefore replace that invocation after proving all of P1–P4 above.

The finite-volume order is unchanged: each box uses its own source ratios and mean-one annular variable; finite sums of spin coefficients bound the errors before exhaustion. On a fixed internal edge set, conditioned parity gives the common even/odd Poisson count kernel. Its supports are disjoint, so the full-count local TV passage is valid. The subsequent endpoint-to-infinity limit uses the same fixed annular mixture and the already constructed IIC. A new choice of annuli does not alter any of these steps.

For every \(0<\delta<1/9\), choose

\[
3\delta<\kappa<1/3,\qquad
3/2<\gamma<\kappa/(2\delta),\qquad
2\delta<\alpha<\kappa/\gamma,\qquad
\gamma\alpha<\beta<\kappa.
\tag{R16}
\]

These choices are fixed before \(N\) varies. With \(r=\lceil N^\alpha\rceil\) and \(M=\lfloor N^\beta\rfloor\), the strict inequalities absorb every rounding factor and ensure all hypotheses of (R15). In particular \(M\ge r^\gamma\), uniformly for all \(n\le N^\delta\). The marker set can depend on \(N\), but need not depend on \(n,x,p\).

The three terms in (R15) are bounded respectively by
\(C(\log N)^{-1/2}\),
\(CN^{-(\kappa-\beta)/2}\), and
\(N^{2\delta-\alpha}\).
Both power exponents are strictly negative. This proves (R1) on all sufficiently large \(N\), with no selected subsequence. It does not provide uniform constants as \(\delta\uparrow1/9\).

The one-port density remains \(Cn^{37}\). Consequently the existing \(\chi^2\) corollary on \(n=\lfloor(\log N)^\zeta\rfloor\), \(\zeta<1/74\), keeps its exponent \(37\zeta-1/2\). Enlarging the admissible polynomial observation window did not improve the logarithmic TV rate. The density direction remains finite source relative to IIC, with root zero.

## 8. Reading record and remaining boundary

Fresh full reading for this review covered the complete frozen author manuscript and, during this continuation, the complete own susceptibility proof and its independent review. The pair-current author and review were fully read when that predecessor was published; its intermediate-scale estimate, exhaustion, endpoint limit, parameter section, and density corollary were reread for the present interface. The adaptive spectral proof's additive-gradient and reflection sections were reopened; its complete proof-and-review pair remains an earlier audited input.

The primary sources were reopened at these precise locations:

* [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): MMS (5.2)–(5.4), the actual finite-transverse spectral mass and representation (5.16)–(5.17), the sliding infrared statement and its scale-factor issue, the proof surrounding (5.47)–(5.50), and the complete abundance proof (5.52)–(5.55).
* [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1): complete Definition 5.2 and Theorem 5.3, including the wider annulus and the different P3/P4 ordering. Its IIC is inherited through the already audited predecessor; no new IIC construction is asserted.
* [DCP, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2): Theorem 1.3 and the displayed derivation (1.14)–(1.19), in checking the already established susceptibility input. The critical Ising reflected-current proof was audited earlier in the continuation. Neither a \(d\ge4\) pointwise theorem nor a high-dimensional mixing rate is used.

The author and review retain the original unit's ownership of the susceptibility lower bound. No simulation, checker, or finite current truncation was used to establish the new claim.

The proof closes this particular improvement of regular-annulus abundance and the pair-local window range. It gives no rate for a general odd-source annular deficit or for simultaneous inner/exterior mixing. The terminal source-response pairing still lacks the mesh factor needed for a conformal derivative. All original O1–O5 obligations remain unresolved.
