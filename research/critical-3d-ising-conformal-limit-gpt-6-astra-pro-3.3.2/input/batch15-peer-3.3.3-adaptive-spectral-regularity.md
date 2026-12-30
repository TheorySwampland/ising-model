# Adaptive spectral interpolation: every exponent below one third

Written 2026-10-06. This note sharpens the actual critical-lattice estimates in [the annealed source proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md) and [microscopic rounding](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/microscopic-rounding-stability.md). Keeping the truncation scale adjustable, and retaining both source distances in the comparable case, gives the following uniform statements for the prescribed critical nearest-neighbor Ising free state on \(\mathbb Z^3\): for every fixed \(0<\kappa<1/3\),

\[
\left|\frac{G(x\pm e_i)}{G(x)}-1\right|
\le C_\kappa\|x\|_\infty^{-\kappa},
\qquad
\frac{G(z-s)G(z-t)}{G(s-t)}
\le C_\kappa\min\{\|z-s\|_\infty,\|z-t\|_\infty\}^{-\kappa}.
\tag{1}
\]

The relative estimate is for \(x\ne0\); the bridge estimate is for distinct \(z,s,t\), so both distance parameters are at least one. No exponent or power-law asymptotic for the target field is assumed. The number \(1/3\) is a boundary of this argument, coming from the MMS comparison with the \(\ell^1\) norm and the one-power gap between the established critical upper and lower bounds. It is not a claimed physical exponent, an optimal bound, or a proof at the endpoint \(\kappa=1/3\).

The estimates improve the earlier convenient exponents \(1/47\) and \(1/191\). They still concern microscopic regularity and remote-source escape. They neither give an \(O(1/\|x\|)\) relative gradient nor supply the signed special-conformal cancellation.

## 1. Inputs, versions and provenance

Put \(f(k)=G(ke_1)\), for integer \(k\ge0\). The inputs, already audited in the preceding notes, are

\[
f(\|x\|_1)\le G(x)\le f(\|x\|_\infty),
\qquad c k^{-2}\le f(k)\le C k^{-1}\quad(k\ge1),
\tag{2}
\]

coordinate and diagonal reflection monotonicity, and the positive axial spectral representation for one-site and two-site transverse tests. The one-site representation makes the integer sequence \(f\) log convex. The two-site representation applies to

\[
v_j=G((j,x_\perp)),\qquad w_j=f(j)+v_j.
\tag{3}
\]

The primary source is [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): Proposition 5.1, Eq. (5.3); Proposition 5.3, Eqs. (5.16)–(5.17); Eqs. (5.37), (5.39); and the proof around Eqs. (5.47)–(5.50). Appendix A.3 explains the positive transfer spectrum. These ingredients apply in dimension three. One may first prove the finite spectral inequalities at \(\beta<\beta_c\), then pass each fixed inequality to the critical free state. No limiting spectral density is postulated. The mass formula needed for the finite transverse tests is Eq. (5.16), not an unneeded general \(\ell^2\)-mass estimate.

The earlier additive-gradient argument belongs to the read-only plain unit, [two-point-regularity.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md), Git blob `feeed3f71dea7f89689c7b3020a0ed07681ef4dd`. The preceding own-unit proofs already reconstructed its reflection argument. This note changes its cutoff and the subsequent interpolation; it does not attribute the spectral representation or reflection mechanism to this unit. It also does not use the apparently reciprocal ratio printed in ADC Eq. (5.45).

All constants below may depend on the fixed model and the explicitly fixed interpolation parameters. They are independent of sites and scales. Large-scale estimates extend to the finitely many bounded distances by positivity and the fixed-edge GKS comparison.

## 2. Adjustable additive gradient

**Lemma 1.** For every \(0<a<1\), there are \(C_a,n_a<\infty\) such that, for every \(n=\|x\|_\infty\ge n_a\),

\[
|G(x\pm e_i)-G(x)|\le\frac{C_a}{n}f(\lfloor an\rfloor).
\tag{4}
\]

**Proof.** First control a step in a maximal coordinate. By cubic symmetry write \(x=(n,x_\perp)\), and use (3). For integers \(0\le h<j\), the spectral integrand satisfies

\[
e^{-j t}(1-e^{-t})
\le t e^{-j t}
\le \frac{1}{e(j-h)}e^{-h t}\qquad(t\ge0).
\]

Coordinate monotonicity gives \(v_j\ge v_{j+1}\), \(f(j)\ge f(j+1)\), and \(v_h\le f(h)\). Thus

\[
0\le v_j-v_{j+1}
\le w_j-w_{j+1}
\le\frac{2}{e(j-h)}f(h).
\tag{5}
\]

Choose \(a<a'<1\), and set \(h=\lfloor a'j\rfloor\). For both \(j=n-1,n\), once \(n\) exceeds a constant depending on \(a,a'\),

\[
h\ge\lfloor an\rfloor,
\qquad j-h\ge(1-a')j\ge c_a n.
\]

Adding the two bounds (5) therefore controls \(v_{n-1}-v_{n+1}\) by the right side of (4).

For a different coordinate, take the maximal coordinate to be \(x_1=n\ge0\). The same diagonal reflections used in the predecessor give

\[
G(x-e_1)\ge G(x+e_i)\ge G(x+e_1).
\tag{6}
\]

For completeness, reflection in \(y_1-y_i=n-x_i\) pairs \(x+e_1\) with \(x+e_i\), while reflection in \(y_1+y_i=n+x_i\) pairs \(x+e_i\) with \(x-e_1\). The origin and the latter, nearer point lie on the same side in each MMS application; a zero offset is covered by reflection symmetry. The integer offsets are nonnegative because \(|x_i|\le n\). Also \(G(x)\) lies between the outer two terms by coordinate monotonicity. Reflection in coordinate \(i\) handles the negative step. Hence every step is bounded by \(v_{n-1}-v_{n+1}\), proving (4). \(\square\)

The small buffer \(a<a'\) is deliberate: it handles the predecessor index \(n-1\) without silently replacing a floor by a larger argument of the decreasing function \(f\).

## 3. An integer interpolation lemma

**Lemma 2.** Fix \(0<\lambda<a<b\). For large real \(L\), let

\[
\ell=\lfloor\lambda L\rfloor,
\quad A=\lfloor aL\rfloor,
\quad B=\lceil bL\rceil,
\quad \theta_L=\frac{A-\ell}{B-\ell}.
\]

Then

\[
\frac{f(A)}{f(B)}\le C L^{1-\theta_L},
\qquad
\theta_L\longrightarrow\frac{a-\lambda}{b-\lambda}.
\tag{7}
\]

In particular, if \(\theta_*<(a-\lambda)/(b-\lambda)\), then

\[
\frac{f(\lfloor aL\rfloor)}{f(\lceil bL\rceil)}
\le C_{\lambda,a,b,\theta_*}L^{1-\theta_*}
\tag{8}
\]

for all sufficiently large \(L\).

**Proof.** All three interpolation sites are integers, and \(A=(1-\theta_L)\ell+\theta_L B\). Log convexity gives

\[
\frac{f(A)}{f(B)}
\le\left(\frac{f(\ell)}{f(B)}\right)^{1-\theta_L}
\le\left(C\frac{B^2}{\ell}\right)^{1-\theta_L}
\le C' L^{1-\theta_L}.
\]

Here \(B\asymp L\) and \(\ell\asymp L\); the lower bound in (2) is used for the denominator. The displayed limit and (8) follow. \(\square\)

## 4. Relative gradient and microscopic transport

Fix \(0<\kappa<1/3\). Choose \(0<\lambda<a<1\) with

\[
\frac{a-\lambda}{3-\lambda}>\kappa.
\tag{9}
\]

This is possible by sending \(a\uparrow1\), \(\lambda\downarrow0\). Divide (4) by \(G(x)\ge f(3n)\), and apply (8), choosing an intermediate \(\theta_*\) strictly between \(\kappa\) and the left side of (9). It gives

\[
\left|\frac{G(x\pm e_i)}{G(x)}-1\right|
\le C_\kappa n^{-\theta_*}\le C_\kappa n^{-\kappa}.
\tag{10}
\]

This proves the first statement in (1). The same shortest coordinate path as in the previous rounding note stays at norm at least \(n/2\) when \(\|h\|_1\le n/2\). Since the relative jumps are at most \(1/2\) for sufficiently large \(n\), summing logarithms proves

\[
|\log G(x+h)-\log G(x)|
\le C_\kappa\|h\|_1 n^{-\kappa}.
\tag{11}
\]

Consequently every budget \(\|h\|_1=o(n^\kappa)\), with fixed \(\kappa<1/3\), preserves the two-point ratio uniformly. No assertion is made at the endpoint exponent or for all sublinear displacements.

## 5. Uniform bridge escape with the same range of exponents

Translate \(z\) to zero and exchange \(s,t\) if necessary, so that

\[
m=\|s\|_\infty\le M=\|t\|_\infty.
\]

Fix \(\kappa<1/3\). The proof uses a large **fixed** number \(K>2\), chosen below as a function of \(\kappa\). It is not allowed to grow with the sites inside estimates whose constants depend on it.

### 5.1 Both distances retained in the comparable branch

Suppose \(m\le M\le Km\). Put

\[
B=3(m+M),\qquad \ell=\lfloor\lambda m\rfloor,
\qquad
\theta_1=\frac{m-\ell}{B-\ell},\quad
\theta_2=\frac{M-\ell}{B-\ell},\quad S=\theta_1+\theta_2.
\]

For fixed small \(\lambda>0\) and large \(m\), all interpolation indices are positive integers. MMS, \(\|s-t\|_1\le B\), and two separate interpolations imply

\[
\begin{aligned}
q(0;s,t)
&\le\frac{f(m)f(M)}{f(B)}\\
&\le f(\ell)^{2-S}f(B)^{S-1}.
\end{aligned}
\tag{12}
\]

Here \(0<S<1\), so the factor \(f(B)^{S-1}\) uses the critical lower bound. Because \(\ell\asymp_\lambda m\) and \(B\asymp_K m\),

\[
q(0;s,t)\le C_{\lambda,K}m^{-(2-S)+2(1-S)}
=C_{\lambda,K}m^{-S}.
\tag{13}
\]

Unlike replacing both numerators by \(f(m)\), this keeps the contribution of the more distant source. Writing \(r=M/m\ge1\) and \(t_0=\ell/m\le\lambda\),

\[
S=\frac{1+r-2t_0}{3(1+r)-t_0}
\ge\frac{2-2\lambda}{6-\lambda}.
\tag{14}
\]

Indeed the displayed ratio increases with \(r\), and decreases with \(t_0\). Choose \(\lambda\) so small that the right side is greater than \(\kappa\). Equations (13)–(14) prove \(q\le C_{\kappa,K}m^{-\kappa}\) throughout this branch, for any subsequently fixed \(K\).

### 5.2 Distant branch with a cutoff close to the actual radius

Suppose \(M\ge Km\). A coordinate-monotone path from \(t\) to \(t-s\) has at most \(3m\) edges and stays at norm at least

\[
(1-1/K)M.
\]

For any fixed \(0<a<1\), Lemma 1 bounds the gradient at every path vertex by

\[
\frac{C_{a,K}}{M}
 f\big(\lfloor a(1-1/K)M\rfloor\big).
\]

Thus

\[
|G(t)-G(t-s)|
\le C_{a,K}\frac mM
f\big(\lfloor a(1-1/K)M\rfloor\big).
\tag{15}
\]

Multiplying by \(G(s)\le C/m\) before estimating the ratio cancels the path length. Since

\[
G(t-s)\ge f\big(\lceil3(1+1/K)M\rceil\big),
\]

one obtains

\[
q(0;s,t)\le\frac Cm+
\frac{C_{a,K}}M
\frac{f\big(\lfloor a(1-1/K)M\rfloor\big)}
 {f\big(\lceil3(1+1/K)M\rceil\big)}.
\tag{16}
\]

Choose fixed \(K\) large, fixed \(a<1\) close to one, and then fixed \(\lambda'>0\) small enough that

\[
\frac{a(1-1/K)-\lambda'}{3(1+1/K)-\lambda'}>\kappa.
\tag{17}
\]

Such choices exist since the left side tends to \(1/3\). Lemma 2, with an intermediate exponent above \(\kappa\), turns (16) into

\[
q(0;s,t)\le C_\kappa(m^{-1}+M^{-\kappa})
\le C'_\kappa m^{-\kappa}.
\tag{18}
\]

If \(m\) is bounded, the GKS inequality \(G(s-t)\ge G(s)G(t)\), or rooted switching, gives \(q\le1\). The remaining finite scales are absorbed in the same constant. Together with §5.1, this proves the second statement in (1), uniformly over every source geometry. \(\square\)

The choices in the two branches are compatible: (14) works for every fixed \(K\); after choosing the \(K\) required by (17), its constant is fixed. The interpolation parameters in the two branches need not coincide.

## 6. Larger windows in the exact source coupling

The source-cluster exchange and root-record identities proved in [the annealed note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md) and [the annulus audit](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/panis-annulus-rate-audit.md) can now use any \(\kappa<1/3\). For a finite root set \(S\) at distance at least \(m\) from both sources,

\[
\left\|\mathcal L_{\mu^{st}}(\mathcal R_S)
-\mathcal L_{\mu^\varnothing}(\mathcal R_S)\right\|_{\rm TV}
\le C_\kappa |S|m^{-\kappa}.
\tag{19}
\]

The record \(\mathcal R_S\) is the full single-current rooted-cluster record defined there. Its spatial extent is unrestricted. This is direct substitution into an already proved coupling, with no fresh limit exchange.

If both sources lie outside \(\Lambda_m\) and \(1\le r<m\), first entrance at the boundary of \(\Lambda_r\) gives

\[
\left\|\mu^{st}|_{E(\Lambda_r)}-
\mu^\varnothing|_{E(\Lambda_r)}\right\|_{\rm TV}
\le C_\kappa r^2(m-r)^{-\kappa}.
\tag{20}
\]

For example, for every prescribed \(0<\alpha<1/6\), choosing \(2\alpha<\kappa<1/3\) proves convergence in total variation for the growing observation radius \(r=\lfloor m^\alpha\rfloor\). More generally the displayed bound states the actual admissible budget.

Likewise the source-current annulus comparison becomes

\[
\big|\mu^{st}(\partial\Lambda_n\leftrightarrow\partial\Lambda_R)
-\mu^\varnothing(\partial\Lambda_n\leftrightarrow\partial\Lambda_R)\big|
\le C_\kappa n^2(m-n)^{-\kappa},
\tag{21}
\]

uniformly in the outer radius \(R>n\), when both sources lie beyond \(\Lambda_m\). It follows from the complete rooted record with roots \(\partial\Lambda_n\), not a comparison of all edge counts in \(\Lambda_R\). The unresolved vacuum annulus term remains.

For local four-source motion, the previously proved bound remains

\[
|p_{ur;st}-p_{vr;st}|
\le\varepsilon_W(ur,vr)+C_\kappa |\partial_{\rm in}W|m^{-\kappa}.
\tag{22}
\]

Here \(m\) is the distance from the deterministic boundary to \(s,t\). The new power does **not** provide a polynomial rate for the separate exterior source-change modulus \(\varepsilon_W\). In particular, (20) compares a remote even source pair to vacuum in an inner window; it is not a quantitative Panis exterior comparison of two currents with a shared remote odd source.

## 7. What the stronger estimate leaves open

No sequence of normalized fields, regular variation, pure-power normalization, non-Gaussian lower bound, or emergent rotational invariance is constructed here. The primary two-sided critical bounds and reflection comparisons still allow scale dependence. The gradient bound controls microscopic transport over a strictly submacroscopic budget. Dividing it by the mesh does not give a bounded first derivative, and summing absolute errors over a macroscopic path remains insufficient.

Weak summation by parts may identify derivatives without such pointwise rates, as already explained in [the first-order gap](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-order-conformal-gap.md). The missing actual-model input is still the signed cancellation in the special-conformal direction. The present improvement gives a substantially larger rigorous mesoscopic window for the source comparison while preserving that distinction.
