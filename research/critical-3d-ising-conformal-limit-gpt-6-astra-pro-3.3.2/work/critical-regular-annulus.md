# Critical regular annuli from the native susceptibility gain

Research date: 2026-10-06 UTC. Independent Ising unit 3.3.2, batch 14. This manuscript proves a quantitative abundance statement for regular annuli in the prescribed critical, zero-field, free nearest-neighbor Ising state on Z³. It improves the required separation of the starting and ending scales by using the already proved native susceptibility lower bound. It does not prove a susceptibility exponent or a pure-power asymptotic.

The critical input is the retained theorem \(\chi_N/N^{4/3}\to\infty\), together with the ordinary sliding infrared bound. The original primary regular-scale theorem requires an exponent greater than two and also treats subcritical parameters. The argument below is an independent critical specialization with exponent greater than \(3/2\). It does not apply the primary statement outside its hypotheses.

## 1. Statement and exact native input

Use the infinity norm for cubes and annuli, and put
\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\qquad
\chi_R=\sum_{\|x\|_\infty\le\lfloor R\rfloor}G(x),\qquad
q(j)=G(je_1).
\]
A dyadic radius \(m\ge1\) is called regular with constants \(c,C>0\) if the following four properties hold.

* For every \(x,y\) in \(\operatorname{Ann}(m/2,8m)\), \(G(y)\le C G(x)\).
* For every such \(x,y\), \(|G(x)-G(y)|\le C\|x-y\|_1\|x\|_\infty^{-1}G(x)\).
* \(\chi_{2m}-\chi_m\ge c\chi_m\).
* For every \(x\in\Lambda_m\) and \(y\notin\Lambda_{Cm}\), \(G(y)\le G(x)/2\).

The constants are common to all selected radii. Different fixed norm conventions only change them. These are the P1--P4 properties used by the retained full-annulus current comparison; P3 and P4 are numbered here in Panis's order.

**Theorem 1.** For every fixed \(\gamma>3/2\), there are \(c_\gamma,C_\gamma>0\) and \(N_\gamma<\infty\) such that, for all integers \(Q\ge N_\gamma\) and \(r\ge1\) with \(r^\gamma\le Q\), there are at least
\[
c_\gamma\log(Q/r)
\tag{RA1}
\]
regular dyadic radii \(m\) in \([r,Q/2]\). For any additional fixed separation factor \(F>1\), a subset of at least \(c_{\gamma,F}\log(Q/r)\) radii can be selected with consecutive ratio at least \(F\). No assertion is made at \(\gamma=3/2\).

The precise native scalar inputs are
\[
c_* R^{4/3}\le\chi_R\le C_*R^2\quad(R\ge1),\qquad
\frac{\chi_T}{T^2}\le C_{\rm sl}\frac{\chi_R}{R^2}
\quad(T\ge R\ge1).
\tag{RA2}
\]
The lower bound follows from the retained strict growth theorem by choosing a smaller positive constant on the bounded initial interval. The upper and sliding bounds hold with fixed constants at \(\beta_c>0\); the primary sliding bound's factor \(1/\beta\) is therefore included in \(C_{\rm sl}\). This is a single uniform all-ratio comparison. Repeated use of a fixed-ratio estimate with a growing accumulated constant is not a replacement for it.

The native MMS comparisons give
\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),
\tag{RA3}
\]
with \(q\) nonincreasing and the evident lattice interpretation. Coordinate reflections and permutations preserve \(G\). A positive transverse quadratic spectral measure also gives the absolute finite-difference bound proved in Section 3. All these inputs concern the original critical lattice covariance.

## 2. A full logarithmic count of good blocks

Set
\[
a_\gamma=\frac{4\gamma/3-2}{\gamma-1}.
\]
Then \(0<a_\gamma<4/3\). If \(r^\gamma\le Q\), direct algebra gives
\[
\frac{Q^{4/3}}{r^2}\ge(Q/r)^{a_\gamma}.
\]
Indeed \(4/3-a_\gamma=2/[3(\gamma-1)]>0\), and the exponents agree at \(Q=r^\gamma\). By (RA2),
\[
\frac{\chi_Q}{\chi_r}\ge c_\gamma(Q/r)^{a_\gamma}.
\tag{RA4}
\]

Fix \(B=32d=96\), with \(d=3\), and choose a dyadic integer \(L=2^b\ge2\), depending only on \(\gamma\), so large that
\[
\frac{\log2}{\log L}<\frac{a_\gamma}{2}.
\]
Increase the sliding constant to be at least one. Put \(K=C_{\rm sl}L^2>1\).

Let \(m_0\) be the smallest dyadic integer at least \(\max(r,128)\), and set \(m_j=L^jm_0\). Let \(J\) be the largest integer such that \(Bm_J\le Q\). For all sufficiently large \(Q\) under \(r^\gamma\le Q\), one has \(J\ge1\), uniformly in \(r\), because \(\gamma>1\) and \(m_0/r\) is bounded by a fixed constant.

Call a block \(j\in\{0,\ldots,J-1\}\) good if
\[
\chi_{BLm_j}\ge\chi_{Bm_j}+\chi_{m_j}.
\tag{RA5}
\]
All other blocks are bad. Monotonicity gives, on a bad block,
\[
\frac{\chi_{Bm_{j+1}}}{\chi_{Bm_j}}
<1+\frac{\chi_{m_j}}{\chi_{Bm_j}}\le2.
\]
For every block, the sliding bound in (RA2) gives
\[
\frac{\chi_{Bm_{j+1}}}{\chi_{Bm_j}}\le K.
\tag{RA6}
\]

The endpoints do not lose a power of \(Q/r\). Since \(Bm_0/r\) is bounded by a fixed constant and \(Q/(Bm_J)<L\), another direct use of the all-ratio bound gives
\[
\chi_{Bm_0}\le C_\gamma\chi_r,\qquad
\chi_Q\le K\chi_{Bm_J}.
\]
Combining this with (RA4) yields
\[
\log\frac{\chi_{Bm_J}}{\chi_{Bm_0}}
\ge a_\gamma\log(Q/r)-C_\gamma.
\tag{RA7}
\]

If \(g\) is the number of good blocks, multiplication of (RA6) over the blocks, using the bound two on each bad block, gives the convenient, slightly weaker inequality
\[
\log\frac{\chi_{Bm_J}}{\chi_{Bm_0}}
\le J\log2+g\log K.
\]
Since \(J\log L\le\log(Q/r)\), equations (RA7) and the choice of \(L\) give
\[
g\ge
\frac{a_\gamma\log(Q/r)/2-C_\gamma}{\log K}.
\tag{RA8}
\]
The condition \(r^\gamma\le Q\) also gives \(\log(Q/r)\ge(1-1/\gamma)\log Q\). Thus the fixed additive loss in (RA8) is absorbed uniformly for all large \(Q\), and
\[
g\ge c_\gamma\log(Q/r).
\tag{RA9}
\]

Every good radius \(m_j\) lies between \(r\) and \(Q/(BL)\), hence below \(Q/2\). All are dyadic. This proves the desired count of good blocks without assuming that \(r\) stays fixed, and without a hidden tail-dependent constant.

## 3. The absolute gradient estimate needed for regularity

For sufficiently large \(n=\|x\|_\infty\) and every coordinate direction, the native covariance satisfies
\[
\boxed{
|G(x\pm e_i)-G(x)|
\le \frac{C}{n}\,q(\lfloor n/4\rfloor).
}
\tag{RA10}
\]

Here is the spectral calculation and its precise transverse input. After a coordinate permutation and reflection, let a largest coordinate be \(x_1=n\ge0\), and write \(x=(n,a)\). For \(k\ge0\), set
\[
u_k=q(k),\qquad v_k=G((k,a)),\qquad w_k=u_k+v_k.
\]
The native transfer representation for the positive quadratic transverse test \(\sigma_0+\sigma_a\) gives a positive finite measure \(\mu_a\) on \([0,1]\) with
\[
w_k=\int\lambda^k\,\mu_a(d\lambda).
\]
This is a representation of the sum \(u_k+v_k\); no positive measure is assumed for the off-axis entry \(v_k\) alone.

For \(k\ge2\), the elementary bound
\[
\lambda^k(1-\lambda)\le\frac{C}{k}\lambda^{\lfloor k/2\rfloor},
\qquad0\le\lambda\le1,
\]
therefore gives
\[
w_k-w_{k+1}\le\frac{C}{k}w_{\lfloor k/2\rfloor}
\le\frac{C}{k}q(\lfloor k/2\rfloor).
\]
The last inequality is coordinate MMS, \(0\le v_j\le u_j\), with its factor two included in \(C\). Since \(u_k-u_{k+1}\ge0\), it follows that
\[
0\le v_k-v_{k+1}\le\frac{C}{k}q(\lfloor k/2\rfloor).
\tag{RA11}
\]

For a transverse step, the native MMS finite-difference comparison, obtained by the two site-plane comparisons in the retained gradient proof, is
\[
|G(x\pm e_i)-G(x)|
\le G(x-de_1)-G(x+de_1),\qquad i\ne1.
\]
This comparison is the one used in ADC v4, equation (5.50); it is applied to the original homogeneous critical lattice, not to a defect or field-perturbed graph. Summing (RA11) over the at most \(2d\) axial increments, and using \(k\ge n-d\ge n/2\), proves (RA10). The principal-coordinate step follows directly from (RA11), including a backward step after the same bounded shift. Finitely many small \(n\) are irrelevant below, because \(m_0\ge128\); enlarging constants would cover them as well.

Thus (RA10) follows from the fully retained quadratic spectral and MMS argument. It does not use a claimed pointwise critical power or an off-axis positive spectral measure.

## 4. Each good block supplies one regular annulus

Fix a good dyadic radius \(m=m_j\). Its block inequality and (RA3) imply
\[
\begin{aligned}
\chi_m
&\le\chi_{BLm}-\chi_{Bm}\\
&=\sum_{Bm<\|x\|_\infty\le BLm}G(x)
\le C_{B,L}m^3q(Bm).
\end{aligned}
\tag{RA12}
\]
On the other hand, restrict \(\chi_m\) to the cube of radius \(\lfloor m/(16d)\rfloor\). Every point in that cube has \(\|x\|_1\le m/16\). Since \(m\ge128\) is dyadic, \(m/16\) is an integer, and the cube has at least \(c_dm^3\) sites. Hence
\[
\chi_m\ge c_dm^3q(m/16).
\]
Combining with (RA12) proves the two useful bounds
\[
q(Bm)\ge c_\gamma q(m/16),\qquad
q(Bm)\ge c_\gamma\chi_m/m^3.
\tag{RA13}
\]
All constants depend only on the fixed choices and the actual model.

For every \(x\) in the enlarged annulus \(\operatorname{Ann}(m/4,16m)\), (RA3) gives
\[
q(Bm)\le q(\|x\|_1)\le G(x)
\le q(\|x\|_\infty)\le q(m/16),
\tag{RA14}
\]
where \(B=32d\ge16d\). The first and last inequalities are deliberately coarse. Together with (RA13), they give uniform comparability on this enlarged annulus. In particular P1 holds on \(\operatorname{Ann}(m/2,8m)\).

For P2, first take \(x,y\in\operatorname{Ann}(m/2,8m)\) with \(\|x-y\|_1<m/8\). A coordinate path of exactly \(\|x-y\|_1\) steps stays in \(\operatorname{Ann}(m/4,16m)\). On this path \(\|v\|_\infty\ge m/4\), so (RA10) and dyadic integrality give
\[
|G(v\pm e_i)-G(v)|
\le C_\gamma m^{-1}q(m/16)
\le C_\gamma m^{-1}G(x).
\]
Summing the path proves the required difference bound. If \(\|x-y\|_1\ge m/8\), P1 gives the same bound after increasing its constant. Finally \(\|x\|_\infty\le8m\) changes \(m^{-1}\) to at most \(8\|x\|_\infty^{-1}\), as in P2. This argument handles the geometry of the path explicitly; it does not presume that an arbitrary coordinate path remains in the original thinner annulus.

For P3, every \(x\in\operatorname{Ann}(m,2m)\) satisfies \(G(x)\ge q(Bm)\). Its number of sites is at least \(cm^3\), and (RA13) therefore yields
\[
\chi_{2m}-\chi_m\ge c_\gamma\chi_m.
\tag{RA15}
\]

For P4, (RA3) and (RA13) first show
\[
G(x)\ge c_\gamma\chi_m/m^3,\qquad x\in\Lambda_m.
\]
Choose a fixed integer \(s\ge1\). If \(y\notin\Lambda_{dsm}\), then every point of \(\Lambda_{sm}\) has two-point function at least \(G(y)\), by (RA3) and monotonicity of \(q\). Consequently
\[
G(y)\le\frac{\chi_{sm}}{|\Lambda_{sm}|}
\le\frac{C_{\rm sl}}{s}\frac{\chi_m}{m^3}
\le\frac{C_\gamma}{s}G(x).
\]
Choose \(s\) sufficiently large, depending only on the regularity constants. This makes the last coefficient at most \(1/2\) and proves P4, with \(C_\gamma\ge ds\).

All four regularity properties now hold at every good radius, with common constants. Equation (RA9) proves Theorem 1. To impose any additional fixed separation factor \(F\), retain a greedy subsequence of dyadic radii. Each retained index discards at most \(1+\lceil\log_2 F\rceil\) later dyadic indices before the next retained radius. This loses only a fixed factor from the logarithmic count.

## 5. The annular denominator cancels the Gaussian susceptibility scale

A consequence used by the companion full Taylor proof is worth recording with its direction explicit. At a regular radius \(R\), P1 and P3 give
\[
\chi_R\le C_\gamma R^3 g_R,\qquad
g_R=G(Re_1),
\]
and the same comparison controls \(\chi_{4R}\). For a larger Gaussian observation scale \(N\ge R\), put \(\rho_N=\chi_N/N^3\). The single native sliding estimate in (RA2) then yields
\[
\boxed{
\frac{\rho_N}{g_R}
\le C_\gamma\frac{\chi_N}{N^3}\frac{R^3}{\chi_R}
\le C_\gamma\frac{R}{N}.
}
\tag{RA16}
\]
This is not a pointwise asymptotic for \(G\). Its denominator is the correlation at the selected regular radius. It permits a positive Gaussian-field perturbation of size \(C\rho_N\) on an ordinary two-point leg to be bounded relatively by \(CR/N\) when that leg is comparable to \(g_R\).

In particular one need not replace \(g_R\) by the weaker global lower envelope \(cR^{-2}\). The cancellation in (RA16) retains the actual \(\chi_N\) and \(\chi_R\). It imports no exponent assumption and does not assign reflection or regularity properties to a graph with a ghost or a deleted bond.

The abundance theorem concerns available critical annuli. Converting it to a current law, a quantitative local limit, or a scale derivative requires the additional probabilistic argument in the companion manuscript. It is not itself a full-sequence field convergence theorem.

## 6. Source, novelty boundary, and limit order

The native strict susceptibility theorem was retained and fully audited in the own-unit susceptibility-growth adoption proof, at the unchanged source checkpoint 9996b6f663059cc14f1e9d1d6adf0dee2839449c (own bytes unchanged from 838bf2522e1695c77efdb9f81b54dd37334822e6). The current proof uses only its coarser all-scale lower bound \(cR^{4/3}\). The exact all-ratio infrared inequality and its Gaussian comparison were also retained and independently checked. No new numerical value or existence of a critical exponent is claimed.

The primary references reopened by root in this batch were ADC v4, Section 5.6, Definition 5.11, Theorem 5.12 and its complete proof (5.52)--(5.55), together with the complete displayed gradient argument in (5.47)--(5.50); and Panis v1, Definition 5.2 and Theorem 5.3 with its exact scale condition. ADC uses an annulus with outer factor four and swaps the last two property labels relative to Panis. The current manuscript explicitly proves the outer-factor-eight version above and uses Panis's property order.

The primary references are [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) and [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1). The native quadratic-transverse clarification is retained in the own complete [radius-memory review](review-gaussian-radius-memory.md). No independent positive spectral measure for a single off-axis correlation is asserted.

The new deductions are the critical block count (RA4)--(RA9), its uniform moving-start quantifier for \(\gamma>3/2\), the expanded-annulus proof (RA12)--(RA15), and the explicit application of the annular denominator cancellation (RA16). The original mechanism of obtaining regular scales from susceptibility growth is credited to ADC. The source and radial investigators independently checked the proposed block count and the ghost application's annular denominators during development. Their communications are collaboration; complete final-file review is retained separately.

There is no volume limit inside the good-block count. Its input is the already prescribed infinite-volume critical covariance. The positive spectral representation and the covariance inequalities are inherited from their finite free constructions as recorded in the cited proof audit. Radius choices occur only after that state has been fixed.

No mathematical executable, finite-current truncation, simulation or numerical estimate of \(\beta_c\) is used. Fingerprint checks verify file identity only. The fixed pure-power amplitude, persistent non-Gaussian witness, unique full field law, final OS conjunction and Möbius covariance remain open.

