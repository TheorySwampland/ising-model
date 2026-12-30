# Gaussian slab observation and random pinning

Date: 2026-10-06. This note gives a finite comparison in the original Ising measure. It has no exponent hypothesis and does not require a Gaussian scaling branch or an erasure posterior limit theorem. Its consequence is a sufficient deleted-domain screening bound, not a proof that such screening occurs.

The scalar binary regression identity and successive coordinate replacement are reused from [the inherited native channel theorem at the pinned input revision](https://github.com/TheorySwampland/ising-model/blob/f529cc566b7aaeec43d44eae9048e4701b6af027/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-channel-universality.md), whose complete proof was read here. That theorem already gives quantitative same-strength erasure/Gaussian risk comparison. The additional finite observation here is a lower-density reveal comparison for positive cross covariances, using the original model's finite-energy constant; the slab power-counting corollary below is an application of the inherited quantitative theorem, not a new channel-universality theorem.

## Finite comparison

Let \(\mu\) be a zero-field pair ferromagnet on a finite graph \(\Lambda\), with nonnegative couplings and

\[
\sup_i\sum_{j:ij\in E}J_{ij}\le J_*,
\qquad v_*=\operatorname{sech}^2J_*>0.
\tag{1}
\]

For the nearest-neighbor cubic model at its critical coupling, one may take \(J_*=6\beta_c\). All hidden spins are retained. Let \(I\subset\Lambda\) be the observed set, and compare two independent-coordinate records:

\[
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad s_i\ge0,
\tag{2}
\]

and exact spin reveals at independent probabilities

\[
p_i=\frac{v_*s_i}{1+v_*s_i}.
\tag{3}
\]

The Gaussian noises are independent standard normals. The reveal mask \(A\subset I\) is independent of the spins, and the complete reveal record is \(\mathcal E=(A,\sigma_A)\).

For any two coordinatewise increasing real observables \(U,V\), association and coordinate replacement prove

\[
\boxed{\quad
0\le\mathbb E\operatorname{Cov}(U,V\mid Y)
\le\mathbb E\operatorname{Cov}(U,V\mid\mathcal E).
\quad}
\tag{4}
\]

In particular, this is an order for the actual averaged cross covariance. The entrywise cross assertion uses association; it does not follow just by polarizing a prediction-variance inequality.

### Scalar gain with the other outputs fixed

At a replacement step, let \(\mathcal F\) contain all observation outputs except the one at site \(i\). Each other output is either Gaussian or an exact reveal, including its mask flag. Put

\[
B=\sigma_i,\qquad m=\mathbb E[B\mid\mathcal F],\qquad
v=1-m^2,\qquad
c_U=\operatorname{Cov}(U,B\mid\mathcal F),\quad
c_V=\operatorname{Cov}(V,B\mid\mathcal F).
\tag{5}
\]

Given \(\mathcal F\), the unpinned spins still have their original nonnegative pair couplings and signed site fields. Gaussian outputs add only fields because \(B_j^2=1\); exact reveals fix spins and add fields to their neighbors. Association gives \(c_U,c_V\ge0\).

The field at \(i\) is not itself observed at this step. Conditional on every spin other than \(i\), all the outputs in \(\mathcal F\) are independent of \(B\). The original one-site conditional mean is bounded in absolute value by \(\tanh J_*\). Taking its conditional expectation given \(\mathcal F\) therefore gives

\[
|m|\le\tanh J_*,
\qquad v\ge v_*.
\tag{6}
\]

This tower argument is why arbitrarily large fields in the other Gaussian outputs do not invalidate the finite-energy constant.

For any additional channel \(\mathcal C\) acting only on \(B\), its increment in the explained cross moment, conditional on \(\mathcal F\), is exactly

\[
\frac{c_Uc_V}{v^2}
\operatorname{Var}\bigl(\mathbb E[B\mid\mathcal F,\mathcal C]\mid\mathcal F\bigr).
\tag{7}
\]

Indeed, every conditional mean on a binary variable is affine, so

\[
\mathbb E[U\mid\mathcal F,\mathcal C]
=\mathbb E[U\mid\mathcal F]
+\frac{c_U}{v}
\bigl(\mathbb E[B\mid\mathcal F,\mathcal C]-m\bigr),
\]

and the same formula holds for \(V\). A perfect reveal has gain \(c_Uc_V/v\); an independent reveal of probability \(p_i\) has \(p_i\) times that gain.

For the Gaussian channel in (2), the best conditional linear predictor of \(B\) already explains variance

\[
\frac{s_i v^2}{1+s_i v}.
\]

The optimal predictor explains at least this much. Its fraction of the perfect-reveal gain is consequently at least

\[
\frac{s_i v}{1+s_i v}
\ge\frac{s_i v_*}{1+s_i v_*}=p_i.
\tag{8}
\]

Equations (7)–(8), with \(c_Uc_V\ge0\), show that replacing the reveal channel at \(i\) by the Gaussian channel cannot decrease the explained cross moment. All other outputs have the same distribution during this one-coordinate comparison. Replace the finitely many coordinates successively; every intermediate posterior has the native ferromagnetic form used above. Finally use

\[
\operatorname{Cov}(U,V)
=\mathbb E\operatorname{Cov}(U,V\mid\mathcal C)
+\operatorname{Cov}\bigl(\mathbb E[U\mid\mathcal C],
                         \mathbb E[V\mid\mathcal C]\bigr)
\]

to obtain the upper inequality in (4). Association of the posterior given the complete Gaussian record gives its lower inequality. No Gaussian output has been replaced by independent centered disorder, and no Bayesian normalizing denominator has been discarded.

## Deleted-domain consequence

Now let

\[
U=\sum_{x\notin I}w_x\sigma_x,\qquad
V=\sum_{y\notin I}w'_y\sigma_y,\qquad w_x,w'_y\ge0.
\]

Conditional on the complete reveal record, the unpinned graph is \(\Lambda\setminus A\), with unchanged internal couplings and signed fields induced by the pinned pattern. DSS, in the same pinned-to-free use as [the earlier slab calculation](boundary-information.md#a-slab-bypass-and-its-exact-missing-estimate), and association give

\[
0\le\operatorname{Cov}(\sigma_x,\sigma_y\mid A,\sigma_A)
\le G^{\mathrm f}_{\Lambda\setminus A}(x,y).
\tag{9}
\]

The comparison is to the zero-field free measure on this deleted graph. It is an entrywise covariance inequality, not a Loewner comparison. Combining (4) and (9) gives the exact native bound

\[
\boxed{\quad
0\le\mathbb E\operatorname{Cov}(U,V\mid Y)
\le\sum_{x,y}w_xw'_y\,
\mathbb E_A G^{\mathrm f}_{\Lambda\setminus A}(x,y).
\quad}
\tag{10}
\]

The last expectation is only over the independent mask with probabilities (3). Pin colors need not be averaged explicitly after (9). Both the channel comparison and the deleted-graph comparison are uniform in the outer free box.

## Natural slab scale

Fix a bounded slab patch

\[
S_{\varepsilon,R}
=\{(t,z):|t|<\varepsilon,\ |z|_\infty<R\},
\]

and nonnegative smooth bulk tests \(f_+,f_-\) on opposite sides, whose supports stay a positive distance from the slab. Use the unchanged sources and natural volume precision

\[
U_a^\pm=c a^{3-\Delta}\sum_x f_\pm(ax)\sigma_x,
\qquad s_a=\alpha c^2a^{3-2\Delta}.
\tag{11}
\]

For every \(1/2<\Delta<1\), every fixed finite \(\alpha\), and sufficiently small mesh, (3) becomes

\[
p_a=\frac{v_*\alpha c^2a^{3-2\Delta}}
           {1+v_*\alpha c^2a^{3-2\Delta}}
\sim v_*\alpha c^2a^{3-2\Delta}.
\tag{12}
\]

Let \(A_a\) independently retain the slab sites at this probability. Then (10) reads

\[
\mathbb E\operatorname{Cov}(U_a^+,U_a^-\mid Y_a)
\le
c^2a^{6-2\Delta}\sum_{x,y}f_+(ax)f_-(ay)
\mathbb E_{A_a}G^{\mathrm f}_{\Lambda_a\setminus A_a}(x,y).
\tag{13}
\]

These identities are first finite. At any fixed mesh, the sources and observed patch involve finitely many spins; free-box exhaustion passes their mixed channel laws and posterior risks to the prescribed infinite-volume free marginal. Alternatively, retain a common diagonal sequence of sufficiently large finite free boxes. The finite-energy constant stays fixed in either construction.

For a fixed positive slab width, making the right side of (13) vanish with mesh first and then increasing \(R,\alpha\) would prove native Gaussian-record screening. Explicitly, the remaining sufficient estimate is

\[
\inf_{R,\alpha}\limsup_{a\downarrow0}
c^2a^{6-2\Delta}\sum_{x,y}f_+(ax)f_-(ay)
\mathbb E_{A_a}G^{\mathrm f}_{\Lambda_a\setminus A_a}(x,y)=0,
\tag{14}
\]

with (12) and an outer-box convention preserving the original critical free marginal.

## Same-strength consequence of the inherited theorem

For completeness, the inherited finite comparison also applies at the natural slab scale without importing its later inverse-susceptibility normalization theorem. Put \(p=2\Delta\), assume the native covariance envelope \(G(x,y)\le C(1+|x-y|)^{-p}\), and use erasure probability \(s_a\) itself, for sufficiently small mesh at fixed strength.

For a fixed real linear combination \(W=\sum_xw_x\sigma_x\) of the normalized bulk tests in (11), write \(F_i=\sum_x|w_x|G(x,i)\) and \(\mathcal I_W(\mathcal C)=\operatorname{Var}(\mathbb E[W\mid\mathcal C])\). Equations (2) and (13) of the inherited theorem give

\[
0\le\mathcal I_W(\mathcal E_{s_a})-\mathcal I_W(Y_{s_a})
\le
\sum_i s_aF_i^2\sum_{j\ne i}s_aG(i,j)^2
+\sum_i s_a^2F_i^2.
\tag{15}
\]

Source separation gives \(F_i\le C a^\Delta\) on the bounded observed slab, hence \(\sum_i s_aF_i^2\le C\). The three-dimensional bubble sum gives

\[
\sup_i\sum_{j\ne i}s_aG(i,j)^2\le C\,r_p(a),\qquad
r_p(a)=
\begin{cases}
a^p,&1<p<3/2,\\
a^{3/2}\log(2/a),&p=3/2,\\
a^{3-p},&3/2<p<2.
\end{cases}
\tag{16}
\]

The last term in (15) is \(O(a^{3-p})\), so the full same-strength prediction-risk difference is \(O(r_p(a))\) and tends to zero in all these analytic ranges. Constants may depend on the fixed slab, sources, and strength. Apply (15) to \(U+V\) and \(U-V\), using their absolute source envelopes. Polarization then shows that the averaged cross covariances for Gaussian observations and same-strength erasures differ by \(O(r_p(a))\) as well.

Consequently any established fixed-strength Gaussian-branch limit for these explained variances or averaged source cross covariances also transfers to complete erasure records. This does not identify the two posterior means on a common probability space, their raw likelihoods, or their record entropies. The exact lower-density inequality (10) is separate: it holds at every finite precision and does not require a vanishing comparison error.

## Scope

The channel comparison removes the need to extend an erasure Gaussian-limit theorem before using a pinning comparator for the slab route. It does not establish (14). Removing the actual signed pinning fields in (9) can discard the screening mechanism; the free deleted graph is only an upper comparator and may be too crude at this dilute density. No equivalence with uniform microscopic saturation, no fixed-density deletion assertion, and no moment bound under an amplified defect-plane coupling is claimed.

The later [posterior disagreement analysis](posterior-disagreement-obstruction.md), with [independent review](posterior-disagreement-review.md), retains the Bayesian normalization in a two-replica FK representation. Its native two-pin example excludes replacing the posterior shape by the original overlap law conditioned to avoid pins, or by a simply ferromagnetically locked doubled-spin model. Those failures do not affect the coordinate comparison proved here and do not establish (14).

The analytic estimates in (16) are stated for \(1<p<2\). For the specified nearest-neighbor model, the separate inherited pure-power obstruction recorded in [scale-conformal.md](scale-conformal.md) already requires \(p\le3/2\). Thus the surviving endpoint \(p=3/2\), rather than admission of larger pure-power exponents for this model, is the relevant extension beyond the older strict bulk Hilbert–Schmidt range.

The exact coordinate comparison, deleted-domain consequence, and inherited same-strength error application passed [independent review](slab-channel-review.md). That review separately checked the reused finite channel proof and all three slab power-counting rates.

The later [interface information theorem](entropy-interface-bound.md), with [independent review](entropy-interface-review.md), proves that these natural records leave extensive dependence between complete microscopic halves, even with slowly growing strength. Its direct affinity bound also excludes total-variation approximation by any full posterior product. This prevents using full-state independence as a majorant for the desired collective screening. The theorem's separate covariance-to-information bound applies to smooth sources, but supplies no native upper bound forcing their conditional information to vanish.
