# Independent slab channel review

Date: 2026-10-06. Reviewer: Lacia, native-geometry route. The complete [Gaussian observation and random pinning note](slab-channel-comparison.md) passes independent review. The exact lower-density cross-covariance comparison, the DSS deleted-graph consequence, and the same-strength power-counting application are valid with their stated hypotheses. This review separately checked the finite argument in Sections 1–4 of [the inherited native channel theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-channel-universality.md); it does not recertify that older note's subsequent susceptibility or all-scale estimate.

## Exact coordinate comparison

Fix a coordinate \(i\), omit its own output, and condition on all the other mixed Gaussian/reveal outputs \(\mathcal F\). The posterior is still a pair ferromagnet with nonnegative couplings, arbitrary signed site fields, and possible pinned spins. For increasing \(U,V\), association gives

\[
c_U=\operatorname{Cov}(U,\sigma_i\mid\mathcal F)\ge0,
\qquad
c_V=\operatorname{Cov}(V,\sigma_i\mid\mathcal F)\ge0.
\]

Given every other spin, the noises and mask flags in \(\mathcal F\) have a law independent of \(\sigma_i\). Its one-site conditional law consequently remains the original one. The incident coupling bound gives \(|\mathbb E[\sigma_i\mid\sigma_{\ne i},\mathcal F]|\le\tanh J_*\), so the conditional-expectation tower gives

\[
v=\operatorname{Var}(\sigma_i\mid\mathcal F)
\ge \operatorname{sech}^2J_*=v_*.
\]

Large observed fields elsewhere do not affect this argument. It is essential that coordinate \(i\)'s own output is absent at this comparison step.

For any channel acting only on this binary coordinate, conditional independence and binary affine regression give the exact explained-cross-moment gain

\[
\frac{c_Uc_V}{v^2}
\operatorname{Var}\!\left(
\mathbb E[\sigma_i\mid\mathcal F,\mathcal C]\mid\mathcal F
\right).
\]

For \(Y_i=\sqrt{s_i}\sigma_i+Z_i\), projection onto the conditional linear span of \(Y_i\) explains variance \(s_iv^2/(1+s_iv)\). Thus the full Gaussian gain is at least \(s_ic_Uc_V/(1+s_iv)\). A perfect reveal has gain \(c_Uc_V/v\). Their guaranteed gain ratio is

\[
\frac{s_iv}{1+s_iv}
\ge \frac{s_iv_*}{1+s_iv_*}=p_i.
\]

An independent reveal with probability \(p_i\) has exactly this probability times the perfect-reveal gain. If \(c_Uc_V=0\), both gains vanish and the comparison is immediate. Otherwise the displayed ratio applies. Since \(c_Uc_V\ge0\), replacing that reveal channel by the Gaussian one increases the explained cross moment. The distribution of the other outputs is unchanged during each replacement, and every intermediate posterior has the same ferromagnetic form. Successive replacement and total covariance prove the asserted averaged conditional-covariance inequality. Association also gives its nonnegative lower bound.

This proves the desired order for individual positive source cross covariances; it is not inferred from a matrix Loewner order or a generic channel-degradation assertion.

## Pinning consequence

For each realized independent mask \(A\) and pinned spin pattern, the unpinned graph has its original nonnegative pair couplings and the signed fields induced by those pins. The DSS signed-field covariance bound gives

\[
0\le
\operatorname{Cov}(\sigma_x,\sigma_y\mid A,\sigma_A)
\le G^{\mathrm f}_{\Lambda\setminus A}(x,y).
\]

The source sites are outside the observation region, hence outside \(A\). Nonnegative source weights preserve this entrywise order when summed. The right side no longer depends on pin colors, so averaging leaves only the independent mask distribution. Combined with the coordinate comparison, this proves equations (10) and (13) of the reviewed note. The finite-energy constant is uniform in the free outer box, and the stated finite-support passage to the original infinite-volume free marginal preserves the inequalities.

## Inherited finite error and slab rate

The reused finite theorem has a separate, valid proof. For a symmetric binary-input channel, let \(A\in[0,1]\) be its squared reliability under the fair-input output measure, and put \(q=\mathbb E A\). After conditioning on the other outputs, write \(u=m_i^2\) and \(c=\operatorname{Cov}(W,\sigma_i\mid\mathcal F)\). Its exact scalar explained-variance gain is

\[
c^2\mathbb E\frac{A}{1-uA}.
\]

Convexity in \(A\) puts this between the binary and erasure endpoint gains \(c^2q/(1-uq)\) and \(c^2q/(1-u)\). For the Ising source envelope \(F_i=\sum_x|w_x|G(x,i)\), DSS boundary influence and monotone coupling give \(|\beta_i|\le F_i\), where \(c=(1-u)\beta_i\). This uses the inherited boundary-influence theorem, not merely its covariance corollary.

The reveal-Doob argument independently checks the needed posterior-bias bound

\[
\mathbb E m_i^2\le\sum_{j\ne i}q_jG(i,j)^2.
\]

Each reveal increment has coefficient at most \(G(i,j)\); its variance is at most the square of that coefficient, and independent mask averaging gives the displayed sum. The exact endpoint gap is

\[
q\,u\,\beta_i^2
\frac{(1-q)(1-u)}{1-qu}
\le qF_i^2u.
\]

Tensorization therefore gives the inherited \(\Xi_W(q)\) bound. Reliability continuity costs at most \(\sum_i|q_i-r_i|F_i^2\). For the Gaussian coordinate, the fair-input reliability obeys \(s/(1+s)\le q(s)\le s\): the lower bound is linear prediction, and the upper bound follows from the binary posterior identity and the one-Lipschitz property of \(\tanh\). These facts prove its finite same-strength error

\[
0\le\mathcal I_W(\mathcal E_s)-\mathcal I_W(Y_s)
\le \Xi_W(s)+\sum_i s_i^2F_i^2,
\qquad 0\le s_i\le1.
\]

For the separated compact slab sources at \(p=2\Delta\), the power envelope gives \(F_i\le Ca^{p/2}\). There are \(O(a^{-3})\) observed sites and \(s_a=O(a^{3-p})\), so \(\sum_i s_aF_i^2\le C\). The remaining lattice bubble satisfies

\[
B_a\le C
\begin{cases}
a^{-(3-2p)},&1<p<3/2,\\
\log(2/a),&p=3/2,\\
1,&3/2<p<2.
\end{cases}
\]

Hence the total error is at most \(C(s_aB_a+s_a)\). This is \(O(a^p)\), \(O(a^{3/2}\log(2/a))\), or \(O(a^{3-p})\) in the respective cases, exactly as asserted. No susceptibility estimate is needed. The source weights in \(U+V\) and \(U-V\) have the same controlled absolute envelope, so polarization gives the claimed vanishing difference of averaged cross covariances at the same strength.

## Scope

The exact comparison holds at every finite precision; the inherited same-strength comparison requires \(s_i\le1\), satisfied eventually at the natural slab scale. The analytic power-counting range and the separate exact-model restriction \(p\le3/2\) remain distinguished. Neither result proves decay of the free deleted-graph comparator, microscopic saturation, or Gaussian exclusion.

One wording clarification was requested and incorporated: entrywise cross-covariance order should not be described as generally stronger than positive-semidefinite matrix order, since those matrix orders are not comparable without additional information. The actual channel inequalities and proof require no mathematical correction. No commit was made by this route.
