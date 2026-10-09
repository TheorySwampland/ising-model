# All-degree positive source-coefficient summation at the original physical precision

Unit Ising 3.3.3. Author: transport_review. Status: author candidate awaiting complete nonauthor review. Root supplied the research question and source navigation, not the coefficient contraction or determinant/plane estimates below. This is a new object. Earlier GP, MQ and their reviews, and the independently developed posterior-tail reduction, remain unchanged.

The result controls the entire nonnegative square-coefficient sum for both original allocation sources at the physical quotient's unconditional reliabilities. The input is the already proved DL coefficientwise Gaussian comparison, with its determinant retained. The matrix here contains the original spin covariance \(G\), not GP's overlap kernel \(G^2\). Its operator norm becomes small on the original planes, while its squared Hilbert–Schmidt norm enters an exponential and need not tend to zero.

## 1. Finite original sources and a coefficient contraction

Start with any finite free zero-field ferromagnetic pair-Ising graph. Let \(X=\sum_xw_x\sigma_x\), \(w\ge0\), \(V=EX^2>0\), and let \(X'\) use an independent original replica. Write
\[
q=\sigma\tau,\qquad d=E(XX'/V\mid q),\qquad
m=E(X^2/V\mid q),\qquad G_{xy}=E\sigma_x\sigma_y,\quad F_x=EX\sigma_x.
\tag{NCS1}
\]
For a finite copied observation set \(I\), physical sites \(x_i\) may repeat. Let \(0\le e_i<1\), \(q_S=\prod_{i\in S}q_{x_i}\), \(e_S=\prod_{i\in S}e_i\), and define
\[
b_h(S)=E(hq_S),\qquad
N_{h,I}(e)=\sum_{S\subset I}e_S b_h(S)^2,
\quad h=d\ \hbox{or}\ m-1.
\tag{NCS2}
\]
The empty coefficient is zero in both cases. Formal copied positions are retained even when their physical labels coincide.

The exact source identities DL10 and the nonnegative GKS/source weights imply
\[
0\le b_d(S)=\frac{[EX\sigma_{x_S}]^2}{V}\le1,\qquad
0\le b_{m-1}(S)
=G_{x_S}\left(\frac{EX^2\sigma_{x_S}}V-G_{x_S}\right)
\le G_{x_S}(1-G_{x_S})\le\frac14.
\tag{NCS3}
\]
The first upper bound is Cauchy–Schwarz, since \(\sigma_{x_S}^2=1\). In the second, \(X^2\ge0\) and \(\sigma_{x_S}\le1\) give \(EX^2\sigma_{x_S}/V\le1\); GKS gives the nonnegative centered factor. Odd/even parity makes respectively the inappropriate coefficients vanish. These bounds include repeated labels and zero-source correlations.

Put \(t_i=\operatorname{arctanh}e_i\ge0\). Expanding the finite product, using NCS3, and then its exact exponential representation gives
\[
\begin{aligned}
N_{d,I}(e)&\le E\!\left[d\prod_i(1+e_iq_{x_i})\right]
\le E[d e^{\sum_i t_iq_{x_i}}],\\
N_{m-1,I}(e)&\le\frac14E\!\left[(m-1)\prod_i(1+e_iq_{x_i})\right]
\le\frac14E[(m-1)e^{\sum_i t_iq_{x_i}}].
\end{aligned}\tag{NCS4}
\]
Indeed \(\prod_i(1+e_iq_i)=(\prod_i\sqrt{1-e_i^2})e^{\sum_i t_iq_i}\). The prefactor is at most one, and both exponential source expectations are nonnegative by the coefficientwise source identities, including all repeated positions in their power series. No pointwise sign of \(d\) or \(m-1\) is asserted or needed.

## 2. Retaining DL's Gaussian determinant

On the copied covariance matrix define
\[
T=D_{\sqrt t}G_I D_{\sqrt t},\quad
r=\|T\|_{\rm op},\quad H=\operatorname{Tr}T^2,\quad
a=\sum_i t_iF_{x_i}^2/V .
\tag{NCS5}
\]
It is positive semidefinite, including repeated rows. Zero \(t_i\)'s may be removed. **Finite summation theorem:** if \(r<1\), then
\[
\boxed{\quad
N_{d,I}\le \frac{a}{1-r^2}
\exp\!\left(\frac{H}{2(1-r^2)}\right),\qquad
N_{m-1,I}\le \frac{ar}{4(1-r^2)}
\exp\!\left(\frac{H}{2(1-r^2)}\right).
\quad}\tag{NCS6}
\]
Only the operator radius must be less than one; no assumption \(H<1\) is imposed.

Here is the inherited comparison and the new choice of its bound. Let \(\phi,\psi\) be independent centered Gaussian fields with covariance equal to the original spin covariance, and set \(Z_\phi=(w\cdot\phi)/\sqrt V\), \(Z_\psi=(w\cdot\psi)/\sqrt V\). DL7–10 compare, coefficient by coefficient at nonnegative \(t\),
\[
E[d e^{\sum t_iq_i}]
\le E[Z_\phi Z_\psi e^{\sum t_i\phi_{x_i}\psi_{x_i}}],
\qquad
E[(m-1)e^{\sum t_iq_i}]
\le E[(Z_\phi^2-1)e^{\sum t_i\phi_{x_i}\psi_{x_i}}].
\tag{NCS7}
\]
The second inequality is the already proved connected source-moment comparison, not subtraction of two separately upper-bounded moments. The comparisons use ordinary pair-Ising Wick/source inequalities, not a general higher-Ursell sign. All formal repetitions are allowed by DL.

For clarity, on a finite covariance space containing source and copied coordinates, realize the two Gaussian fields by standard Gaussian vectors and set \(B=\Gamma^{1/2}D_t\Gamma^{1/2}\), \(z=\Gamma^{1/2}w/\sqrt V\), extending \(t\) by zero. Equivalently duplicate coordinates in the covariance realization; singular covariance causes no difficulty. The nonzero eigenvalues of \(B\) and \(T\) agree, \(\|z\|=1\), and \(z^TBz=a\). DL15/17 give the exact Gaussian expressions
\[
\begin{aligned}
\mathcal Z&=\det(I-B^2)^{-1/2},\\
E[Z_\phi Z_\psi e^{\sum t_i\phi_i\psi_i}]
&=\mathcal Z\,z^TB(I-B^2)^{-1}z,\\
E[(Z_\phi^2-1)e^{\sum t_i\phi_i\psi_i}]
&=\mathcal Z\,z^TB^2(I-B^2)^{-1}z .
\end{aligned}\tag{NCS8}
\]
For \(0\le B\le rI\), the latter source factors are at most \(a/(1-r^2)\) and \(ar/(1-r^2)\). Also
\[
\log\mathcal Z
=\frac12\sum_\ell-\log(1-\lambda_\ell(B)^2)
\le \frac{\operatorname{Tr}B^2}{2(1-r^2)}
=\frac{H}{2(1-r^2)}.
\tag{NCS9}
\]
This uses \(-\log(1-x)\le x/(1-r^2)\) for \(0\le x\le r^2<1\). Combining NCS4 and NCS7–9 proves NCS6. If \(a=0\) or \(r=0\), the same inequalities yield zero without division by those quantities.

The comparison series is legitimate: the finite spin exponential is entire, its source coefficients are nonnegative at nonnegative \(t\), and the Gaussian bilinear exponential and its polynomial source insertions are absolutely integrable for \(r<1\). Partial coefficient sums are dominated by the Gaussian series. Thus NCS6 sums all degrees; it is not a finite Taylor bound with an unestimated remainder. The Gaussian integration and coefficientwise mechanism themselves are credited to DL, including its normalization by the original \(V\).

## 3. The actual physical planes pay this different operator

Now work in the prescribed three-dimensional nearest-neighbor critical free state, on the original SQ list. Retain the complete original Gaussian source \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(V_R\), \(\lambda_R\), and the actual complete-Gaussian plane norm \(\Lambda_R\). For any finite ordered list of planes at integer heights \(s_j\), including repetitions, let
\[
\rho_{j,u}=\frac{\alpha_j\zeta_R(u)}{\Lambda_R},
\quad \zeta_R(u)=e^{-|u|^2/(2R^2)},\quad
S_2=\sum_j\alpha_j^2.
\tag{NCS10}
\]
The symbol \(\rho\) here is physical scalar precision, not a meeting probability. The quotient is exactly PAI's paired original Gaussian-output quotient. Its unconditional local reliability is \(e_{j,u}=ET_{j,u}^2=b(\rho_{j,u})^2\), and PAI7 proves \(e_{j,u}\le\rho_{j,u}^2\). Assume for the estimate that \(\max_j\alpha_j/\Lambda_R\le1/\sqrt2\). Then \(e_i\le1/2\) and
\[
0\le t_i=\operatorname{arctanh}e_i\le2e_i
\le2\alpha_j^2\Lambda_R^{-2}\zeta_R(u)^2.
\tag{NCS11}
\]
At each fixed radius these deterministic weights are summable over the complete countable planes.

QT2–3 and PC6/9, with precisely this source and SQ, give
\[
F_R\le\lambda_R,\quad V_R\asymp R^3\lambda_R,\quad
\lambda_R\ge cR^{3/2},\quad \Lambda_R\asymp\lambda_R/R,
\]
\[
G((s_j-s_l,u-v))
\le C\lambda_R\{R^{-3/2}(1+|u-v|_\infty)^{-3/2}+R^{-3}\}.
\tag{NCS12}
\]
Dropping normal separation is only an upper bound. For all \(u\), splitting at \(|u-v|_\infty=R\) proves
\[
\sum_v\zeta_R(v)^2(1+|u-v|_\infty)^{-3/2}
\le CR^{1/2}.
\tag{NCS13}
\]
Inside the radius-\(R\) square use \(\zeta_R^2\le1\) and the two-dimensional shell count; outside use \(R^{-3/2}\sum_v\zeta_R(v)^2\le CR^{1/2}\). This proves the needed uniform bound without an unweighted summability assertion for the power-\(3/2\) kernel.

The weighted Schur test with weight \(\sqrt{t_i}\), NCS11–13 and \(\sum\zeta_R^2\le CR^2\), gives
\[
\begin{aligned}
r&\le \sup_i\sum_j t_jG(x_i,x_j)
\le C S_2\Lambda_R^{-2}\lambda_R/R
\le C S_2R/\lambda_R,\\
a&\le C S_2\Lambda_R^{-2}R^2\lambda_R^2/V_R
\le C S_2R/\lambda_R.
\end{aligned}\tag{NCS14}
\]
For the Hilbert–Schmidt term, square NCS12. The in-plane power-three kernel is summable; its doubly Gaussian-weighted sum is \(O(R^2)\), whereas the constant far term has weighted sum \(O(R^4)\). Therefore
\[
H=\sum_{i,j}t_it_jG(x_i,x_j)^2
\le C S_2^2\Lambda_R^{-4}\lambda_R^2(R^{-1}+R^{-2})
\le C S_2^2R^3/\lambda_R^2
\le C S_2^2.
\tag{NCS15}
\]
All diagonal terms and copied-site coincidences are retained. Constants do not depend on height separation, height range, observer size or representation by repeated planes. The matrix in NCS14 is the spin matrix \(G\); the last sum contains \(G^2\) because it is its squared Hilbert–Schmidt norm. These are not interchangeable with GP's matrix \(D_{\sqrt e}(G^2)D_{\sqrt e}\).

For any strength sequence with \(S_{2,R}^2=o(\log R)\), the weak-rate premise holds eventually, since \(\max_j\alpha_j^2\le S_2\) and \(\Lambda_R\ge c\sqrt R\). NCS14 gives \(r\to0\). Uniformly over the original whole plane observers and ordered height lists, NCS6 then implies
\[
\boxed{\quad
N_{d,R}\le R^{-1/2+o(1)},\qquad
N_{m-1,R}\le R^{-1+o(1)}.
\quad}\tag{NCS16}
\]
More explicitly these follow from a constant times
\[
\frac{S_2R}{\lambda_R}
\exp(CS_2^2R^3/\lambda_R^2),\qquad
\frac{S_2^2R^2}{\lambda_R^2}
\exp(CS_2^2R^3/\lambda_R^2),
\]
on a tail where \(r\le1/2\). Constants in this last display absorb \(1-r^2\) and the factor \(1/4\). The original fixed-strength NDT schedule has \(M_R=O(\sqrt{\log\log(3+R)})\), by PAI12; hence \(S_2=\alpha^2M_R\) and \(S_2^2=O_\alpha(\log\log R)\). It satisfies the stated condition with room to spare. No deficit-vanishing assumption is needed for these upper estimates themselves. If the NDT reconstruction experiment is used on its conditional branch, its additional assumptions remain its own.

## 4. Full source and observer passage, without an infinite determinant assertion

For finitely many copied observation labels and finite source support, first pass the coefficientwise DL inequalities through free outer-box exhaustion. They are finite spin-moment statements. Alternatively construct their finite covariance Gaussian comparison directly from the limiting matrix, after those inequalities pass. This avoids any assumed convergence of finite-volume allocation conditional disintegrations. Restore the fixed nonnegative summable source next: spin sums converge uniformly, variance stays above a retained positive source portion, and all \(F\) and source coefficients converge. The fixed full Gaussian source is included.

At each fixed \(R\), the whole plane weights satisfy \(\sum_i t_i<\infty\). For finite observers, NCS14–15 give the same bounds. Increasing them exhausts NCS2 monotonically, since every summand is nonnegative. Thus NCS6 and NCS16 pass uniformly to the entire countable observer. There is no need to assert an infinite inverse or to define an infinite determinant. At that fixed radius one can also identify the all-degree product and exponential in NCS4 by uniform product convergence and dominated convergence: \(|h|\) is bounded by a fixed multiple of \(\|w_R\|_1^2/V_R+1\), and \(\exp(\sum_i t_i)\) is finite. This fixed-radius bound is not used as a scale-uniform estimate.

Only after these steps is \(R\) varied along the original SQ. Height metadata are independent of the original fields and noises; every preceding bound is uniform before their original-law averaging. They may repeat or be far apart and are neither conditioned nor reweighted. All countably many copied magnitudes/signs remain those of the original physical quotient, whose unconditional reliabilities, rather than selected conditional values, enter NCS2.

## 5. Provenance and remaining interpretation

DL already proves the repeated-label source identities, nonnegative coefficients, connected Gaussian majorants and determinant/source resolvents. PAI already identifies the physical quotient and its unconditional reliability \(e\le\rho^2\), and bounds the original NDT count. QT/PC supply the same-SQ source and complete-plane normalizations. The additions here are the coefficient cap \(b^2\le b\) or \(b^2\le b/4\) used to contract the whole squared source series, the determinant bound requiring only operator radius below one, and the actual-plane spin-kernel estimates that make this summation uniform at the original schedule. This is a bounded comparison to the specified sources, not a claim of first occurrence of a determinant estimate.

The newly captured peer334 batch23 logistic package is a different experiment: it controls a normalized source-aligned scalar response and specified covariance subclasses, with source covariance or component-trace costs explicitly retained. Its post-freeze attribution credits parallel peer336 results. In the ranges actually read, it does not sum NCS2 at the original complete physical quotient reliabilities. Its already-paid DL mechanism remains credited here; its finite-screen counts are not evidence for this theorem. Exact read ranges and the immutable peer334 capture are in the source ledger.

The independently developed PTA manuscript by new_unit_intake handles the true full-output denominator using a source-\(L^4\) truncation and introduces the same numerator NCS2. This author did not participate in that proof; after the present coefficient/determinant candidate was sent, its frozen path was received. Its complete 228-LF manuscript was read after NCS1–16 were drafted, as an interface check, not as a premise or an independent review of PTA. That separate reduction and any combined full-posterior corollary require their own exact adoption and review. The present theorem is a stand-alone all-degree numerator bound. Early four-replica identities were independently contemplated by both authors and are not claimed as an exclusive new mechanism here.

No positive macroscopic Ising deficit, pure-power normalization, full-real-mesh unique field or conformal covariance follows merely from an upper information bound. The original joint goal remains open. No mathematical program, graph scan, symbolic checker or numerical fit was run. File/source copying, metadata parsing and hashing were the only program operations. This author proof requires complete nonauthor review before adoption.
