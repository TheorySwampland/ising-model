# Schwinger measure and the contact-free fourth defect

> 第七批接续：[lattice-continuity.md](lattice-continuity.md) 在原格点直接证明全分离配置的定量 Hölder 界。沿既定实际场律子序列，原始点核在分离紧集上局部一致收敛到同一 Schwinger 代表；不用再抽子序列。该结论不覆盖随网格碰撞的融合、格点高阶差商或有自碰撞的尖锐平面迹。下述第五批全阶上界撤回记录仍然有效。

> 第六批接续（2026-10-07）：[contact-removal.md](contact-removal.md) 将第四接触识别推广到全阶 Gaussian 配对接触，证明所有三阶以上 connected 分布全局绝对连续，并补出正则二点协方差的普通正定性。[rotation-audit.md](rotation-audit.md) 给全部分离密度实解析代表；[compact-detector.md](compact-detector.md) 因而使任意固定正四探针都能检测每个非高斯极限。本稿的正测度和第四检测证明保留，旧文有关更高正则性/去接触正定性的保留由上述后继证明更新；实际严格四点幅度仍未证明。

Date: 2026-10-07. Scope: every actual-block-variance field-limit law \(P\) of the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). This note proves a positive-measure description of all even Schwinger distributions, locally bounded densities at separated configurations, and a globally locally integrable density for the negative fourth cumulant. It does not prove that this fourth density is nonzero or that every higher separated kernel is smooth.

The main inputs already proved in this unit are [variance-field.md](variance-field.md), [moment-transfer.md](moment-transfer.md), [two-point-kernel.md](two-point-kernel.md), and the exponent-free contact estimate in [contact-normalization.md](contact-normalization.md). The extra finite correlation inequality is explicitly identified below.

## 1. Finite correlation input and marked repetitions

Write \(S_{n,\Lambda}(x_1,\ldots,x_n)=\mathbb E_\Lambda\prod_i\sigma_{x_i}\) in a finite zero-field ferromagnetic Ising graph. Odd moments vanish and even moments are nonnegative by spin-flip symmetry and GKS. For \(2m\) labels let
\[
\mathcal W_{2m,\Lambda}(\mathbf x)
=\sum_{\pi\in\operatorname{Pair}(2m)}
       \prod_{\{i,j\}\in\pi}G_\Lambda(x_i,x_j),
\]
and let \(Q_{4,\Lambda}=-U_{4,\Lambda}\). We use ordinary finite Wick domination,
\[
0\le S_{2m,\Lambda}\le\mathcal W_{2m,\Lambda}.
\tag{1.1}
\]
Its independent switching proof is short. For distinct marks, switching the pair \(x_1,x_j\) gives
\[
G_{1j}S_{2m-2}^{\widehat{1j}}
 =S_{2m}\mathbb P^{A,\varnothing}(x_1\leftrightarrow x_j).
\]
The component of \(x_1\) contains another source. Summing its connection indicators gives
\[
 S_{2m}\le\sum_{j=2}^{2m}G_{1j}S_{2m-2}^{\widehat{1j}}.
 \tag{1.2R}
\]
GKS and induction imply (1.1). A complete repeated-label and measure-compatible derivation also appears in [contact-removal.md](contact-removal.md), §1.

**Sixth-batch correction.** The former additional upper bound (1.2), imported literally from ADC (6.44) with the actual lower moment \(S_{2m-4}\), has been withdrawn. Ten occurrences of one fair spin give \(944>630\). The error, a distinct-source finite counterexample, and a valid Lee–Yang replacement are recorded in [gaussian-detection-repair.md](gaussian-detection-repair.md). Reading the primary display did not validate its use in the asserted generality.

Marked repetitions in (1.1), (1.2R) and the fourth inequality below follow by a finite graph device: attach a distinct ferromagnetic leaf for each marked occurrence. Summing the leaves leaves the parent-spin marginal unchanged; every labelled term carries the same positive power of \(\tanh K\), or one can let \(K\to\infty\). This proves the marked extension of these valid statements. It does not rescue the withdrawn upper bound.

For the fourth term we also use the already reviewed switching identity
\[
0\le Q_{4,\Lambda}(\mathbf x)
\le2G_\Lambda(x_i,x_j)G_\Lambda(x_k,x_l)
\tag{1.3}
\]
for each pairing \(\{\{i,j\},\{k,l\}\}\), including marked repetitions. Fixed-source free-volume limits transfer all these inequalities to the prescribed infinite-volume state.

## 2. Every even Schwinger distribution is a positive measure

Fix a field subsequence \(\Psi_{L_j}\Rightarrow P\), using
\[
\Gamma_L^2=\operatorname{Var}\sum_{x\in Q_L}\sigma_x,\qquad
\Psi_L(f)=\Gamma_L^{-1}\sum_x f(x/L)\sigma_x.
\]
Define the lattice moment measure on \((\mathbb R^3)^n\) by
\[
\mathsf S_{n,L}
=\Gamma_L^{-n}\sum_{\mathbf x\in(\mathbb Z^3)^n}
S_n(\mathbf x)\,
\delta_{(x_1/L,\ldots,x_n/L)}.
\tag{2.1}
\]
For odd \(n\) it is zero. For even \(n\) it is a positive locally finite measure.

To check uniform local finiteness, choose a fixed nonnegative smooth compact \(\eta\) equal to at least one on the coordinate projections of a given compact set \(K\). Then
\[
\mathsf S_{2m,L}(K)
\le\int\eta^{\otimes2m}\,d\mathsf S_{2m,L}
=\mathbb E[\Psi_L(\eta)^{2m}],
\tag{2.2}
\]
which is uniformly bounded by the actual-field exponential-moment estimates. Thus the measures have vaguely convergent subsequences.

On products of compact smooth functions, their integrals are exactly the mixed field moments. Those moments converge along the chosen field subsequence. Finite sums of product functions determine every compact test integral, using a containing product box, uniform approximation and the mass bound (2.2). Consequently all vague accumulation points agree with the Schwinger distribution of \(P\). Hence the whole chosen field subsequence converges vaguely to one positive Radon measure, denoted \(\mathsf S_{2m,P}\).

These measures are tempered, with a uniform polynomial growth bound along the sequence. One can choose \(\eta_R\ge1\) on the cube of radius \(R\), supported in the cube of radius \(R+1\), with \(0\le\eta_R\le C\). The unit-cube supremum seminorm from variance-field.md obeys \(p(\eta_R)\le C(1+R)^3\). The uniform moment estimate therefore gives
\[
\mathsf S_{2m,L}(B_R^{\,2m})
\le C_m(1+R)^{6m}.
\tag{2.3}
\]
Weighted tail summation and compact approximation extend the convergence to all Schwartz tests. This also identifies the measure with the full tempered Schwinger distribution, rather than only with its values on tensor-product tests.

The two-point measure has the form
\[
\mathsf S_{2,P}(dx\,dy)=dx\,\mu_P(d(y-x)),
\qquad
\mu_P=c_P\delta_0+k_P(z)\,dz
\tag{2.4}
\]
from two-point-kernel.md. In particular \(k_P\) is nonnegative, locally integrable and locally bounded on \(\mathbb R^3\setminus\{0\}\).

## 3. Wick domination passes as a measure inequality

For a pairing \(\pi\), take the tensor product of \(m\) copies of \(\mathsf S_{2,L}\) and put each copy in the disjoint coordinate pair prescribed by \(\pi\). Denote the resulting sum by \(\mathsf W_{2m,L}\). This operation never multiplies distributions sharing a coordinate.

Equation (1.1), multiplied by any nonnegative lattice weight, says precisely
\[
0\le\mathsf S_{2m,L}\le\mathsf W_{2m,L}.
\]
Tensor products of positive locally uniformly bounded measures preserve vague convergence. To see this directly, first use products of compact continuous tests on the separate factors, then uniformly approximate a general compact test on a product box. Hence along the field subsequence
\[
\boxed{\qquad
0\le\mathsf S_{2m,P}\le
\mathsf W_{2m,P}:=
\sum_{\pi\in\operatorname{Pair}(2m)}
 \bigotimes_{\{i,j\}\in\pi}\mathsf S_{2,P}^{\,ij}.
\qquad}
\tag{3.1}
\]

Let
\[
\operatorname{Conf}_n
=\{\mathbf x:x_i\ne x_j\text{ whenever }i\ne j\}.
\]
On this open set, every covariance contact term is absent from the Wick measure. Its density is
\[
w_{2m,P}(\mathbf x)
=\sum_{\pi\in\operatorname{Pair}(2m)}
     \prod_{\{i,j\}\in\pi}k_P(x_i-x_j).
\tag{3.2}
\]
This density is locally bounded on \(\operatorname{Conf}_{2m}\). Measure domination proves that every even Schwinger distribution has a separated-point density satisfying
\[
\boxed{\qquad
\mathsf S_{2m,P}|_{\operatorname{Conf}_{2m}}
=s_{2m,P}(\mathbf x)\,d\mathbf x,\qquad
0\le s_{2m,P}\le w_{2m,P}
\quad\text{almost everywhere}.
\qquad}
\tag{3.3}
\]
In particular \(s_{2m,P}\in L^\infty_{\rm loc}(\operatorname{Conf}_{2m})\). Its representative is presently only identified almost everywhere; no continuity of this higher-point density follows just from domination.

If \(c_P=0\), each tensor product on the right of (3.1) has a locally integrable density on the entire configuration space. Therefore
\[
c_P=0\quad\Longrightarrow\quad
\mathsf S_{2m,P}\text{ is absolutely continuous on all of }(\mathbb R^3)^{2m}.
\tag{3.4}
\]
This is a statement about integrable kernels and possible contacts. It does not itself yield the smooth separated kernels required by the complete problem.

## 4. The fourth defect has no singular contact

Define the positive fourth-defect measures
\[
\mathsf Q_{4,L}=\mathsf W_{4,L}-\mathsf S_{4,L},
\qquad
\mathsf Q_{4,P}=\mathsf W_{4,P}-\mathsf S_{4,P}.
\tag{4.1}
\]
The lattice definition is exactly
\[
\mathsf Q_{4,L}
=\Gamma_L^{-4}\sum_{x_1,\ldots,x_4}
 [-U_4(x_1,\ldots,x_4)]
 \delta_{(x_1/L,\ldots,x_4/L)}.
\]
All repeated marks remain in this sum. Section 3 shows vague convergence to \(\mathsf Q_{4,P}\). On \(\operatorname{Conf}_4\) its density is \(q_P=w_{4,P}-s_{4,P}\), and (1.3) gives
\[
0\le q_P(\mathbf x)\le
2\min\{k_{12}k_{34},k_{13}k_{24},k_{14}k_{23}\}
\quad\text{almost everywhere}.
\tag{4.2}
\]

It remains to prove that \(\mathsf Q_{4,P}\) charges no diagonal, rather than silently deleting possible concentration there. Put
\[
D_\epsilon=\{\mathbf x:\min_{i<j}\|x_i-x_j\|_\infty<\epsilon\}.
\]
Choose the same kind of nonnegative compact smooth envelope \(f\), at least one on the relevant compact coordinate projections. The compact-weight contact estimate from contact-normalization.md, §4, and the uniform upper bound on \(\operatorname{Var}\Psi_L(f)\), imply
\[
\int f^{\otimes4}\mathbf1_{D_\epsilon}\,d\mathsf Q_{4,L}
\le C_f(\epsilon+L^{-1})^3.
\tag{4.3}
\]
This is the actual entire near-pair contribution bound; it is not merely a bound on one term of a lower estimate.

The finite positive measures \(f^{\otimes4}\mathsf Q_{4,L}\) converge weakly, since they have common compact support. For the open set \(D_\epsilon\), the Portmanteau inequality has the needed direction:
\[
\int f^{\otimes4}\mathbf1_{D_\epsilon}\,d\mathsf Q_{4,P}
\le\liminf_{j\to\infty}
 \int f^{\otimes4}\mathbf1_{D_\epsilon}\,d\mathsf Q_{4,L_j}
\le C_f\epsilon^3.
\tag{4.4}
\]
Let \(\epsilon\downarrow0\), then exhaust configuration space by such compact envelopes. This proves
\[
\mathsf Q_{4,P}(\operatorname{Conf}_4^c)=0.
\tag{4.5}
\]
Together with the off-diagonal density and local finiteness, it gives
\[
\boxed{\qquad
\mathsf Q_{4,P}=q_P(\mathbf x)\,d\mathbf x,\qquad
q_P\ge0,\quad
q_P\in L^1_{\rm loc}((\mathbb R^3)^4)
\cap L^\infty_{\rm loc}(\operatorname{Conf}_4).
\qquad}
\tag{4.6}
\]
Thus the negative fourth cumulant has no singular contact, even if the two-point covariance does have one. For nonnegative compact tests \(f_i\),
\[
-\kappa_4(\Psi(f_1),\ldots,\Psi(f_4))
=\int q_P(\mathbf x)\prod_{i=1}^4f_i(x_i)\,d\mathbf x.
\tag{4.7}
\]
Tempered continuity extends this equality to Schwartz tests. The positive-measure assertion means positivity on nonnegative configuration tests; it does not imply positive semidefiniteness of a reflected bilinear form on quadratic observables.

## 5. The singular part of the fourth moment is exactly Wick contact

Because \(\mathsf Q_{4,P}\) is absolutely continuous, (4.1) determines the singular part of \(\mathsf S_{4,P}\) completely from its covariance. With the convention that every product below concerns disjoint pairs of labels,
\[
\boxed{\quad
\mathsf S_{4,P}
=(w_{4,P}-q_P)\,d\mathbf x+
c_P\!\!\sum_{\pi=\{ij,kl\}}
  [\delta_{ij}\,k_{kl}+\delta_{kl}\,k_{ij}]
+c_P^2\!\!\sum_{\pi=\{ij,kl\}}\delta_{ij}\delta_{kl}.
\quad}
\tag{5.1}
\]
Here \(\delta_{ij}\) is the usual measure \(\delta^{(3)}(x_i-x_j)\) in those two coordinates; a factor \(k_{kl}\) means its Lebesgue density in the complementary pair. There are three pairings, six terms linear in \(c_P\), and three terms quadratic in \(c_P\). The regular density satisfies \(w_{4,P}-q_P=s_{4,P}\ge0\) almost everywhere.

The coefficients in (5.1) are fixed, without an arbitrary fourth contact counterterm. This is a statement about moment measures, not an independent Gaussian-plus-interacting decomposition of the random field. No subtraction of \(c_P\delta_0\) from the covariance is assumed to preserve positivity on all signed tests.

## 6. The fourth density detects every possible non-Gaussian limit

The former measure upper bound (6.1), with an actual spectator Schwinger measure, is withdrawn together with the old finite (1.2). This section uses the separately proved [Lee–Yang repair](gaussian-detection-repair.md), which preserves the needed conclusion.

For any nonnegative Schwartz \(h\), put \(V_h=\mathbb E_PX(h)^2\) and \(q(h)=-\kappa_{4,P}(X(h))\). Weighted finite-source Lee–Yang factorization and an occupancy union bound give, after the actual infinite-state and field-subsequence passages,
\[
0\le(2m-1)!!V_h^m-\mathbb E_PX(h)^{2m}
\le\binom{2m}{4}(2m-5)!!\,V_h^{m-2}q(h),
\qquad m\ge2.
\tag{6.3}
\]
Here \((-1)!!=1\). This replaces the old derivation of (6.3), improves its coefficient from \(3/2\) to one, and retains a Gaussian spectator moment.

For any real Schwartz \(f_1,\ldots,f_{2m}\), choose a common positive Schwartz envelope \(|f_i|\le a_i h\). Ordinary Wick domination makes
\(\mathsf D_{2m,P}=\mathsf W_{2m,P}-\mathsf S_{2m,P}\)
a positive measure. Consequently
\[
 |\mathsf D_{2m,P}(f_1,\ldots,f_{2m})|
 \le\left(\prod_i a_i\right)
 \binom{2m}{4}(2m-5)!!V_h^{m-2}q(h).
 \tag{6.1R}
\]
No product with an actual lower Schwinger measure is asserted here.

If \(\mathsf Q_{4,P}=0\), every such \(q(h)\) vanishes. Equation (6.1R) gives all mixed Wick moments, and odd moments vanish by symmetry. The common exponential moment bounds ensure that every real linear combination has its Gaussian moment-determined law. Conversely a Gaussian field has zero fourth cumulant. Hence
\[
\boxed{\qquad
P\text{ is Gaussian}\quad\Longleftrightarrow\quad
\mathsf Q_{4,P}=0
\quad\Longleftrightarrow\quad
q_P=0\text{ almost everywhere}.
\qquad}
\tag{6.2}
\]
The repair supplies the required proof for the full real Schwartz class; it does not assume a signed source has Lee–Yang zeros.

This equivalence does not identify a free-field covariance, establish a nonzero fourth density, or determine whether the actual limit is Gaussian. It proves that a non-Gaussian field in this specific Ising tangent class cannot hide only in a higher cumulant. The new derivation and its infinite-limit order are checked in [review-gaussian-detection-repair.md](review-gaussian-detection-repair.md).

## 7. A nonzero defect admits a native-plane separated witness

If \(P\) is non-Gaussian, (6.2) and (4.6) imply that \(q_P\) has positive mass on \(\operatorname{Conf}_4\). The configurations at which two first coordinates coincide,
\[
\bigcup_{i<j}\{x_{i,1}=x_{j,1}\},
\]
have twelve-dimensional Lebesgue measure zero. Thus one can choose a product neighborhood of a positive-density configuration where the four first coordinates are strictly ordered. Permutation symmetry of \(q_P\) lets us relabel them so that a plane perpendicular to \(e_1\) separates labels 1,2 from 3,4.

Choose four disjoint compact balls inside this product neighborhood and nonnegative smooth probes \(f_i\) supported in those balls such that
\[
\int q_P(\mathbf x)\prod_i f_i(x_i)\,d\mathbf x>0.
\tag{7.1}
\]
For completeness, product balls with rational centers and radii form a countable basis; a positive measure on the neighborhood charges one such product box. Smooth interior approximations and monotone convergence then supply the \(f_i\). Hence no pointwise continuity of \(q_P\) is assumed.

Translation invariance of \(P\) moves the separating plane to \(\{x_1=0\}\), while retaining a positive buffer between each support and the plane. We have proved:

**Native-plane witness criterion.** A variance-normalized field limit is non-Gaussian if and only if it has four nonnegative compact smooth probes, two in each open coordinate half-space and all supports disjoint, whose mixed fourth cumulant is strictly negative.

The forward implication uses the corrected positive-source Lee–Yang Gaussianity criterion and the absence of fourth contact. The reverse implication is immediate for a Gaussian field. This criterion can be combined with the positive-cone reflection symmetrization in [reflection-deficit.md](reflection-deficit.md) to search using a single matched positive half-space block. No continuum boundary trace or conditional sigma algebra of pointwise field values is introduced here.

The criterion only identifies sufficient and necessary witnesses after a field limit has been selected. Producing a strictly positive fourth density, or a uniform lattice witness along actual critical scales, remains the unresolved non-Gaussian step.

## Source and review boundary

- Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), finite switching (3.6)–(3.7), supplies the directly reconstructed ordinary Wick recursion. The literal upper display (6.44), adopted in the fifth batch, is now explicitly withdrawn in that claimed generality; the failure and replacement are retained in gaussian-detection-repair.md.
- Newman–Wu, [arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3), §1 and Proposition 13: weighted positive Ising sources have imaginary Lee–Yang zeros, with the stated entire-product scope. The repaired scalar and signed-envelope estimates are derived independently in this unit.
- The same ADC source, equation (3.11), and this unit's [scale-transfer.md](scale-transfer.md): the fourth current inequality with its normalization and marked convention.
- [contact-normalization.md](contact-normalization.md), §4, and [its independent review](review-contact-normalization.md): the full nonnegative weighted near-pair contribution, including all six possible close pairs.
- [two-point-kernel.md](two-point-kernel.md): the positive displacement covariance and locally bounded separated two-point density; [variance-field.md](variance-field.md) and [moment-transfer.md](moment-transfer.md): tightness, common moment bounds and all mixed-moment passage.
- The measure passage, fourth-contact removal and singular coefficients retain the valid parts of [the historical review](review-schwinger-measure.md). Its approval of the withdrawn all-order upper bound was incorrect; Gaussianity detection now uses [the independent repair review](review-gaussian-detection-repair.md). Exact finite witnesses detect the source error, while the new infinite passages are justified analytically.

The complete original target remains open: neither the nonzero fourth density nor full-sequence fixed-power normalization, all higher smooth separated kernels, rotation invariance, or Möbius covariance is proved by this note.
