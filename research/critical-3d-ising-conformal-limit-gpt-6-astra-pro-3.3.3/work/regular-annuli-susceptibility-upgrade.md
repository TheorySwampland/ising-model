# More critical regular annuli from the established susceptibility lower bound

Written 2026-10-06. This note strengthens the actual critical regular-annulus input and then the growing-window pair-source IIC theorem. It uses the older original unit's all-scale susceptibility estimate, already adopted and independently reviewed in this unit. The susceptibility theorem is not new here. The new conclusions are regular-annulus abundance for every fixed \(\gamma>3/2\), and complete local pair-current convergence on every window of radius at most \(N^\delta\), for every fixed \(\delta<1/9\).

The previously frozen pair-source proof remains unchanged. Its finite source switch, two-hit estimate, finite-volume passage, and IIC limit are reused with a better supply of regular annuli. No numerical experiment, current truncation, or simulation is involved.

## 1. Model, regularity, and conclusions

Work only in the prescribed infinite-volume free-box, zero-field nearest-neighbor Ising state on \(\mathbb Z^3\) at its fixed critical inverse temperature. Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle,\qquad
q(j)=G(je_1)\quad(j\in\mathbb Z_{\ge0}),\qquad
\chi_R=\sum_{\|x\|_\infty\le R}G(x).
\tag{1}
\]

The sum defining \(\chi_R\) is in this one infinite-volume state, even when \(R\) is finite. Throughout the proof, \(|x|=\|x\|_\infty\); an explicitly written \(\|x\|_1\) denotes the coordinate path length. Real radii are allowed. Set \(\Lambda_R=\{x:|x|\le R\}\) and \(\operatorname{Ann}(a,b)=\{x:a<|x|\le b\}\).

We use the wider regularity convention of [Panis, arXiv:2406.15243v1, Definition 5.2](https://arxiv.org/html/2406.15243v1#S5). A dyadic radius \(m=2^k\) is \((c,C)\)-regular when

\[
\begin{array}{ll}
\mathrm{P1}:&
G(y)\le C G(x)
\quad\bigl(x,y\in\operatorname{Ann}(m/2,8m)\bigr),\\[2mm]
\mathrm{P2}:&
|G(x)-G(y)|\le C\,\dfrac{|x-y|}{|x|}G(x)
\quad\bigl(x,y\in\operatorname{Ann}(m/2,8m)\bigr),\\[2mm]
\mathrm{P3}:&
\chi_{2m}-\chi_m\ge c\chi_m,\\[2mm]
\mathrm{P4}:&
G(y)\le\tfrac12G(x)
\quad\bigl(x\in\Lambda_m,\ y\notin\Lambda_{Cm}\bigr).
\end{array}
\tag{2}
\]

The numbering of the last two properties follows Panis; their order is reversed in ADC Definition 5.11.

**Theorem 1: critical regular-annulus abundance.** For every fixed \(\gamma>3/2\), there are constants \(r_\gamma<\infty\), \(c_\gamma>0\), and \(C_\gamma<\infty\) such that, for every pair of real radii

\[
r\ge r_\gamma,\qquad M\ge r^\gamma,
\tag{3}
\]

at least \(c_\gamma\log_2(M/r)\) dyadic radii in \([r,M/2]\) satisfy (2) with the same constants. Given any further fixed \(Q\ge2\), one can retain at least \(c_{\gamma,Q}\log_2(M/r)\) of them with each successive radius at least \(Q\) times the preceding one.

This is a statement at the fixed critical state. The proof does not supply a uniform extension to near-critical states.

Let \(\mu_{xp}\) be the actual infinite-volume single-current law with sources \(\{x,p\}\), and let \(\mu_{x\infty}\) be its established local IIC limit. Both laws retain complete nonnegative integer edge counts. The convention for total variation is \(\operatorname{TV}(\nu,\nu')=\sup_E|\nu(E)-\nu'(E)|\).

**Corollary 2: larger pair-source observation windows.** For every fixed \(0<\delta<1/9\), there are \(C_\delta,N_\delta<\infty\) such that

\[
\boxed{
\sup_{\substack{1\le n\le\lfloor N^\delta\rfloor\\
                 x\in\Lambda_n,\ p\notin\Lambda_N}}
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\,
\mu_{x\infty}|_{E(\Lambda_n)}
\right)
\le C_\delta(\log N)^{-1/2}
\quad(N\ge N_\delta).
}
\tag{4}
\]

This improves the sufficient window exponent \(1/12\) in the frozen predecessor. The endpoint \(1/9\) is not included. It remains a local single-pair-current statement; no joint inner/exterior rate, growing-window general odd-source rate, or first-order conformal cancellation is inferred.

## 2. Established inputs and their attribution

The older original unit proved

\[
\frac{\chi_R}{R^{4/3}}\longrightarrow\infty
\quad\text{as }R\to\infty.
\tag{5}
\]

Its complete proof and all-scale quantifiers are retained in [susceptibility-tangent-budget.md](susceptibility-tangent-budget.md), §1, and [its complete review](review-susceptibility-tangent-budget.md). The original sources are fixed at commit \(21bffd256553e5c1d07b0ba5a71c80418b238a84\):

| Original-unit source | Exact blob | Adopted content |
|---|---|---|
| [susceptibility-bound.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) | \(\texttt{4e52753101323f8d104c95965d2e9829aebdff97}\) | All-scale \(\chi_R\ge cR^{4/3}\) and the shell comparisons |
| [susceptibility-growth-refinement.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) | \(\texttt{291f4e8547cb2201c2b0be9a8de993ea032d4d8b}\) | Strict divergence in (5) |

Only the weaker consequence

\[
\chi_R\ge c_\chi R^{4/3}\quad(R\ge1)
\tag{6}
\]

is needed below. The positive constant may be decreased to include bounded radii and real-radius rounding. Neither a selected subsequence nor a lower logarithmic density replaces the all-scale quantifier in (6).

The other susceptibility input is the already audited sliding infrared inequality from [ADC, arXiv:1912.07973v4, Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4#S5.SS3):

\[
\chi_L\le C_{\rm IR}(L/K)^2\chi_K
\quad(L\ge K\ge1\text{ integers}).
\tag{7}
\]

We increase \(C_{\rm IR}\) to be at least one. In particular, \(\chi_L\le C L^2\). The theorem's nearest-neighbor, \(d>2\), and critical-state hypotheses are satisfied. The fixed factor involving \(\beta_c\) is included in the constant. We use one constant for all ratios; no fixed-ratio error is iterated.

The MMS bounds used below are

\[
q(|x|)\ge G(x)\ge q(\|x\|_1),
\qquad
q(j+1)\le q(j),
\qquad
q(j)\le C\chi_j/j^3\quad(j\ge1).
\tag{8}
\]

The last bound follows by retaining the cube \(\Lambda_{\lfloor j/3\rfloor}\): each of its points has \(G(x)\ge q(j)\), and its size is at least \(cj^3\), after adjusting the constant for bounded \(j\). The plane-reflection form of MMS, including diagonal lattice planes, is [ADC §5.1, (5.2)–(5.4)](https://arxiv.org/html/1912.07973v4#S5.SS1). Section 5 below makes its use for a change in a nondominant coordinate explicit.

Finally, the already reviewed two-site spectral input in [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md), §2, applies to

\[
v_j=G((j,z_\perp)),\qquad w_j=q(j)+v_j.
\]

There is a finite positive measure \(\nu\) on \([0,1]\) such that

\[
w_j=\int_0^1\lambda^j\,\nu(d\lambda),\qquad
\nu([0,1])=1+G((0,z_\perp))\le2.
\tag{9}
\]

This is the quadratic spectral representation of \((\sigma_0+\sigma_{z_\perp})/\sqrt2\), not an asserted positive spectrum of \(v_j\) alone. It remains valid when \(z_\perp=0\). The finite-transverse transfer-matrix proof and critical passage were already completely checked in the cited note and its review. For completeness, the only estimate we require from (9) is derived explicitly in §5.

## 3. A positive proportion of dyadic blocks with sufficient growth

Fix \(\gamma>3/2\), and put

\[
p=\frac43,\qquad
\theta=\frac{p\gamma-2}{\gamma-1}>0.
\tag{10}
\]

Since \(M\ge r^\gamma\), one has \(\log r\le\log(M/r)/(\gamma-1)\). The lower bound (6) and the upper bound following (7) therefore give

\[
\begin{aligned}
\log(\chi_M/\chi_r)
&\ge p\log M-2\log r-C\\
&=p\log(M/r)-(2-p)\log r-C\\
&\ge\theta\log(M/r)-C.
\end{aligned}
\tag{11}
\]

All constants in this proof are fixed before \(r,M\) vary.

Define

\[
k_0=\lceil\log_2 r\rceil,\qquad
K=\lfloor\log_2 M\rfloor,\qquad
D=K-k_0,\qquad
u_k=\log\chi_{2^k}.
\]

Using (6) at \(2^K\) and the quadratic upper bound at \(2^{k_0}\), the same computation, with the two rounding losses included in a constant, gives

\[
u_K-u_{k_0}\ge aD-C_1,\qquad
a=\theta\log2>0.
\tag{12}
\]

Indeed \(2^K\ge M/2\), \(2^{k_0}\le2r\), and \(D\log2\le\log(M/r)\). On the other hand, monotonicity and (7) give the uniform one-step bound

\[
0\le u_{k+1}-u_k\le B,\qquad B=\log(4C_{\rm IR}).
\tag{13}
\]

Choose the fixed integer \(b=7\), so that \(2^b=128\), and a fixed integer \(h\ge1\) large enough that

\[
\frac{\log2}{h}\le\frac a4.
\tag{14}
\]

Starting at \(k_0+b\), take

\[
J=\left\lfloor\frac{K-k_0-b}{h}\right\rfloor
\]

successive disjoint blocks of \(h\) dyadic increments. Their endpoints are \(t_j=k_0+b+jh\), \(0\le j\le J\). The initial omitted interval has length \(b\); the final omitted interval has length less than \(h\). Consequently (12)–(13) give

\[
\sum_{j=0}^{J-1}(u_{t_{j+1}}-u_{t_j})
\ge aD-C_1-B(b+h).
\tag{15}
\]

For \(D\) above a fixed threshold depending on \(\gamma\), the right side is at least \(aD/2\). Such a threshold follows uniformly from (3) by choosing \(r_\gamma\) large enough, because \(D\ge(\gamma-1)\log_2 r-2\).

Call block \(j\) good when

\[
u_{t_{j+1}}-u_{t_j}\ge\log2.
\tag{16}
\]

Let \(g\) be the number of good blocks. Every block has gain at most \(Bh\), while a bad block has gain less than \(\log2\). Since \(J\le D/h\), (14)–(15) imply

\[
\frac{aD}{2}
\le gBh+(J-g)\log2
\le gBh+\frac{D\log2}{h}
\le gBh+\frac{aD}{4}.
\]

Thus

\[
\boxed{g\ge\frac{aD}{4Bh}\ge c_\gamma\log_2(M/r).}
\tag{17}
\]

The last step increases the fixed lower threshold for \(r_\gamma\), so that \(D\ge\frac12\log_2(M/r)\). This explicitly proves a positive proportion of dyadic blocks. A lower bound on the total susceptibility growth has not merely been renamed as an abundance statement.

Associate to a good block the dyadic radius

\[
m_j=2^{k_0+jh},\qquad T=2^{b+h}.
\tag{18}
\]

Equations (16) and (18) say

\[
\boxed{\chi_{Tm_j}\ge2\chi_{128m_j}.}
\tag{19}
\]

Moreover,

\[
r\le m_j,\qquad Tm_j=2^{t_{j+1}}\le2^K\le M.
\tag{20}
\]

In particular \(m_j\le M/T<M/2\). The fixed buffer needed to widen the annulus is included before the counting argument, rather than removed afterwards at a scale-dependent cost.

## 4. Each good block gives a flat axial interval

Let \(m\) be one of the radii in (18), and enlarge \(r_\gamma\) so that \(m\ge256\). By (19),

\[
\chi_{Tm}-\chi_{128m}\ge\chi_{128m}\ge\chi_m.
\]

Every point in \(\Lambda_{Tm}\setminus\Lambda_{128m}\) has correlation at most \(q(128m)\), by (8). The number of such points is at most \(C T^3m^3\). Hence

\[
\boxed{q(128m)\ge c_T\,\chi_m/m^3.}
\tag{21}
\]

Retain instead the inner cube \(\Lambda_{\lfloor m/96\rfloor}\) in \(\chi_m\). Its points have \(\ell^1\) norm at most \(m/32\), and its cardinality is at least \(c m^3\). Since \(m\) is dyadic and at least 256, the argument \(m/32\) is an integer. Therefore

\[
\chi_m\ge c m^3q(m/32),
\qquad
\boxed{q(128m)\ge c_T' q(m/32).}
\tag{22}
\]

All constants depending on \(T\) depend only on the fixed choice of \(\gamma\). They may be small; no optimization of them is needed.

If \(x\in\operatorname{Ann}(m/2,8m)\), then \(\|x\|_1\le24m\), so

\[
q(m/32)\ge q(|x|)\ge G(x)
\ge q(\|x\|_1)\ge q(24m)\ge q(128m).
\tag{23}
\]

Equations (22)–(23) prove P1 on the full wider annulus \(\operatorname{Ann}(m/2,8m)\).

## 5. P2 in every coordinate direction

### 5.1 Additive gradient in a fixed normal direction

Fix a transverse displacement \(z_\perp\). Coordinate MMS gives \(0\le v_j-v_{j+1}\), and axial monotonicity gives

\[
0\le v_j-v_{j+1}\le w_j-w_{j+1}.
\]

For \(j\ge2\), the elementary kernel bound

\[
\lambda^j(1-\lambda)
\le \frac Cj\,\lambda^{\lfloor j/2\rfloor}
\quad(0\le\lambda\le1)
\]

and (9) yield

\[
\begin{aligned}
0\le v_j-v_{j+1}
&\le\frac Cj w_{\lfloor j/2\rfloor}\\
&\le\frac{2C}{j}q(\lfloor j/2\rfloor).
\end{aligned}
\tag{24}
\]

The second line uses \(G((s,z_\perp))\le q(s)\), a consequence of (8) and axial monotonicity. Formula (24) is an additive estimate. It uses a positive quadratic spectrum of mass at most two; no off-axis entry has been assigned an independent positive spectral measure.

### 5.2 Moving a different coordinate by diagonal MMS

Let \(z_i=n=|z|\ge1\), after reflecting and permuting coordinates, and let \(j\ne i\), \(\varepsilon\in\{-1,1\}\). We claim

\[
\boxed{G(z+e_i)\le G(z+\varepsilon e_j)\le G(z-e_i).}
\tag{25}
\]

Here is the exact reflection check. The lattice reflection in the plane

\[
x_i+\varepsilon x_j=-1
\]

sends the origin to \(-e_i-\varepsilon e_j\). If a point \(v\) satisfies \(v_i+\varepsilon v_j\ge-1\), then \(0\) and \(v\) are on its same closed side. Applying the two-point version of MMS, and using translation invariance, gives

\[
G(v+e_i+\varepsilon e_j)\le G(v).
\tag{26}
\]

For \(v=z-e_i\), the required condition is \(n-1+\varepsilon z_j\ge-1\), which follows from \(n\ge|z_j|\). This proves the upper bound in (25).

For the lower bound, use the plane \(x_i-\varepsilon x_j=-1\) and \(v=z+\varepsilon e_j\). Its side condition is \(n-\varepsilon z_j-1\ge-1\), again following from \(n\ge|z_j|\). Equation (26), with \(\varepsilon\) replaced by \(-\varepsilon\), gives \(G(z+e_i)\le G(z+\varepsilon e_j)\).

These are integer diagonal planes whose reflections preserve the nearest-neighbor lattice. A point on the plane is permitted; its reflection is itself and the corresponding comparison is an equality. This explicitly treats a changed coordinate which is not dominant.

Coordinate MMS also places \(G(z)\) between \(G(z+e_i)\) and \(G(z-e_i)\). Therefore (25), including the direct normal moves when \(j=i\), gives

\[
|G(z+\varepsilon e_j)-G(z)|
\le G(z-e_i)-G(z+e_i)
\quad\text{for every }j,\varepsilon.
\tag{27}
\]

Now assume \(m/4\le|z|\le9m\). Apply (24) to the two normal increments at \(n-1,n\), keeping \(z_\perp\) fixed. Since \(m\ge256\), their indices are at least a constant times \(m\), and their half-indices are at least \(m/32\). Thus (27) gives

\[
\boxed{
|G(z+\varepsilon e_j)-G(z)|
\le\frac Cm q(m/32)
\quad(m/4\le|z|\le9m).
}
\tag{28}
\]

Only the left vertex needs to lie in this enlarged annulus. The displayed constants are independent of the changed coordinate and of the transverse displacement.

### 5.3 From one step to the wider annulus

Take \(x,y\in\operatorname{Ann}(m/2,8m)\). If \(\|x-y\|_1<m/4\), a coordinate path of that length stays in \(\operatorname{Ann}(m/4,9m)\). Summing (28) and using (22)–(23) gives

\[
|G(x)-G(y)|
\le C_T\frac{\|x-y\|_1}{m}G(x)
\le C_T'\frac{|x-y|}{|x|}G(x).
\tag{29}
\]

Here \(\|x-y\|_1\le3|x-y|\) and \(|x|\le8m\). If instead \(\|x-y\|_1\ge m/4\), then \(|x-y|\ge m/12\), and P1 gives

\[
|G(x)-G(y)|\le(1+C_T)G(x)
\le C_T'\frac{|x-y|}{|x|}G(x).
\tag{30}
\]

Equations (29)–(30) establish P2, including paths whose naive straight interpolation would pass close to the origin. No normal-direction estimate has been silently promoted to a bound in all directions.

## 6. Susceptibility growth, far comparison, and separation

For \(x\in\operatorname{Ann}(m,2m)\), (8) gives \(G(x)\ge q(6m)\ge q(128m)\). There are at least \(cm^3\) points in this annulus. Equation (21) therefore yields

\[
\boxed{\chi_{2m}-\chi_m\ge c_T\chi_m.}
\tag{31}
\]

This is P3.

For \(x\in\Lambda_m\), one similarly has

\[
G(x)\ge q(3m)\ge q(128m)\ge c_T\chi_m/m^3.
\tag{32}
\]

If \(L=|y|\ge m\), (8) and (7) give

\[
G(y)\le q(L)\le C\chi_L/L^3
\le C'\frac{\chi_m}{m^2L}.
\tag{33}
\]

Dividing (33) by (32) shows that \(G(y)/G(x)\le C_T''m/L\). Choosing a fixed \(C_\gamma\ge2C_T''\) proves P4. Increase the same \(C_\gamma\) to cover P1 and P2, and decrease \(c_\gamma\) to cover P3 and the count in (17).

We have now proved all four properties in (2) for the positive proportion of good dyadic radii. For a prescribed fixed spacing \(Q\ge2\), choose an integer \(q_0\ge1\) with \(2^{q_0}\ge Q\). Among the \(q_0\) residue classes of the good dyadic indices modulo \(q_0\), one contains at least a \(1/q_0\) fraction. Distinct indices in it differ by at least \(q_0\), so their radii differ by a factor at least \(Q\).

This final thinning loses only a constant. Together with (17) and (20), it completes Theorem 1. In particular it provides any fixed spacing demanded by the ordered-annulus two-hit estimate of the predecessor.

## 7. Substitution into the frozen pair-current proof

The established [growing-window-pair-source-iic.md](growing-window-pair-source-iic.md), §§2–6, proves the following estimate whenever suitable separated regular radii \(R_1,\ldots,R_L\) have been chosen in \([r,M/2]\). Its immutable published source is [commit ebfb540c78310f8b4ed4da2ea20fb96508fa8633](https://github.com/TheorySwampland/ising-model/blob/ebfb540c78310f8b4ed4da2ea20fb96508fa8633/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md), with the author and review blobs recorded in §8:

\[
\eta_1(n,N):=
\sup_{\substack{x\in\Lambda_n\\p\notin\Lambda_N}}
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\,
\mu_{x\infty}|_{E(\Lambda_n)}
\right)
\le C\left[
L^{-1/2}+(MN^{-\kappa})^{1/2}+\frac{n^2}{r}
\right].
\tag{34}
\]

Its other hypotheses are

\[
0<\kappa<1/3,\qquad
r\ge6n,\qquad
M\ge2r,\qquad
N\ge C_0M,\qquad
C_\kappa MN^{-\kappa}\le\epsilon_0.
\tag{35}
\]

The proof of (34) depends on P1–P4 and their fixed constants, not on a numerical lower bound on \(\gamma\). The predecessor invoked the published \(\gamma>2\) abundance theorem only to construct the required radii. Theorem 1 now supplies them at the actual critical point under \(M\ge r^\gamma\) for any fixed \(\gamma>3/2\), with

\[
L\ge c_\gamma\log(M/r).
\tag{36}
\]

All constants in (34) are allowed to depend on these newly fixed regularity and spacing constants.

For clarity, (34) is a theorem about complete first-color counts in the inner window. Its finite restricted switch preserves both local colors and all total counts; its error requires only that the distant second color's distinguished source component avoid the inner window. The variance and failure estimates are bounded by finite sums of spin correlations before free exhaustion. The common conditional parity-to-count kernel then passes the full local count laws, and the established local IIC limit supplies the far-endpoint passage. None of these steps is changed by selecting a different deterministic family of regular annuli.

Let \(0<\delta<1/9\). Choose fixed parameters in the following order:

\[
3\delta<\kappa<1/3,\qquad
\frac32<\gamma<\frac{\kappa}{2\delta},\qquad
2\delta<\alpha<\frac{\kappa}{\gamma},\qquad
\gamma\alpha<\beta<\kappa.
\tag{37}
\]

Every displayed interval is nonempty. For any integer \(1\le n\le\lfloor N^\delta\rfloor\), take

\[
r=\lceil N^\alpha\rceil,\qquad M=\lfloor N^\beta\rfloor.
\tag{38}
\]

Because \(\beta>\gamma\alpha\), (3) holds for all sufficiently large \(N\), including rounding. Because \(\alpha>2\delta\) and \(\beta<\kappa<1/3\), all the conditions in (35) hold as well. The regular radii may be chosen uniformly for the entire range of \(n,x,p\), since \(r,M\) depend only on \(N\) and the fixed parameters.

Equation (36) gives \(L\ge c_\delta\log N\). The other two terms in (34) satisfy

\[
(MN^{-\kappa})^{1/2}\le C N^{-(\kappa-\beta)/2},
\qquad
n^2/r\le N^{2\delta-\alpha}.
\tag{39}
\]

Both powers are strictly negative. Their sum is at most a constant times \((\log N)^{-1/2}\) for all sufficiently large \(N\). This proves (4), along the full range of sufficiently large outer radii and uniformly over every remote endpoint \(p\notin\Lambda_N\). There is no selection of a positive-density subsequence of \(N\).

The existing one-port polynomial-density corollary remains valid with its original scope: for root \(0\), internal density bound \(C n^{37}\), and \(n=(\log N)^\zeta\), \(0<\zeta<1/74\),

\[
\chi^2\!\left(
\mu_{0p}|_{E(\Lambda_n)}
\ \middle\|\ 
\mu_{0\infty}|_{E(\Lambda_n)}
\right)
\le C_\zeta(\log N)^{37\zeta-1/2}\longrightarrow0.
\tag{40}
\]

The enlarged polynomial window exponent does not change this logarithmic \(\chi^2\) exponent; the rate in (4) is unchanged.

## 8. Source records and limits of the strengthening

The current critical covariance, every finite source normalization, and the limiting IIC law are the same as in the predecessor. The old original-unit lower bound is essential. The recently audited peer 3.3.2 positive-log-density variance recurrence is not used in this strengthening.

The parameter improvement follows from replacing a linear all-scale susceptibility lower bound by (6) in the first step of the original ADC counting strategy. The rest of that strategy has been reconstructed above, including the fixed initial and terminal blocks, a positive-proportion count, the widened annulus, all coordinate directions, and spacing. No claim is made that the resulting exponents or constants are optimal.

Readback pins of the own-unit inputs used in this proof are:

| File | SHA256 | Git blob |
|---|---|---|
| susceptibility-tangent-budget.md | \(\texttt{f402206c5d69162d104eb40242e3f39ac7826f40f72243b542ed34699ea21858}\) | \(\texttt{6aad6cd5c57294c671387475d03064ef6e244fff}\) |
| review-susceptibility-tangent-budget.md | \(\texttt{a69bd0242c04c36fc7da45b3057eca4e8f2a78211b875009704d003fad0d5c53}\) | \(\texttt{4741386420555a36f2e785249a745fd3cbe9d7e4}\) |
| growing-window-pair-source-iic.md | \(\texttt{ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c}\) | \(\texttt{506c1e26fec2d199b99808cc499b86ac24cca65e}\) |
| review-growing-window-pair-source-iic.md | \(\texttt{9a4d4c7ea645f4ecc56a68f328878232dba9c720266673ed4d4b97cc4ce9f237}\) | \(\texttt{3f1f67bf25a01926aacbd3efaf6f616fcb6715a8}\) |

Fresh primary reading for this note covered ADC v4 §5.1, the relevant two-site spectral statement in §5.3, the complete sliding-scale proof, and the complete regular-scale proof (5.52)–(5.55). Panis v1 Definition 5.2 and Theorem 5.3 were reread to retain the exact \(\operatorname{Ann}(m/2,8m)\) convention. The original proofs of (5) are adopted through the complete, freshly read own-unit proof-and-review pair, which already records their fixed original commit and blobs. The DCP v2 lower-bound derivation had also just been reopened in the source audit; no \(d\ge4\) pointwise or quantitative mixing theorem is imported.

The root researcher identified the unused all-scale susceptibility input and independently checked the counting mechanism and its exponent budget before requesting this complete manuscript. This is collaborative mathematical work; those checks are not represented as external certification. No previous frozen author, review, or index file was changed, and no mathematical program was run for this proof.

The strict inequalities \(\gamma>3/2\), \(\kappa<1/3\), and \(\delta<1/9\) are retained. The divergent factor in (5) has no supplied rate, so it is not used to claim an endpoint theorem. The result gives no quantitative general odd-source joint inner/exterior mixing, no cancellation of the terminal boundary pairing after division by the lattice mesh, and no new solution of the original pure-power, non-Gaussian, OS, or conformal-limit obligations.
