# Smooth-record energy sufficiency at every observation strength

Adopted in Ising 3.3.3, batch 50, after the [complete independent review](review-all-strength-smooth-record-energy.md). RP and its complete independent review are now adopted in batch49; the original pending-review language below records the earlier freeze time. All finite positive strengths are covered for prediction energy under the stated target-support condition, not for output density or the dependent retained rule. The frozen mathematical body is unchanged.

2026-10-08 UTC. Unit **Ising 3.3.3**. Root author manuscript, pending complete nonauthor review. The coordinator proposed the direct high-strength reconstruction for bulk targets. The retained-profile continuation supplied the extension to profiles whose observable support contains the targets. That contribution is credited; this author is not presenting that investigator as an independent reviewer of the extension.

This note combines the already reviewed fixed-strength theorem SA, or the separately frozen bounded-profile theorem RP once its review is complete, with an elementary uniform high-strength estimate. It does not extend a density-comparison theorem to all strengths. All experiments below retain the actual original Ising spins, independent flags or independent Gaussian site noises, and the full observation sigma-fields.

## 1. Original laws and precise conclusion

Use the actual critical nearest-neighbor free Ising state on Z³ and the original SQ radii. Set

\[
w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
\lambda=\sum_iw_iG(0,i),\quad V=E\Big(\sum_iw_i\sigma_i\Big)^2,
\quad \mu_R(i)=w_i/W,\quad \eta_R=\sqrt{\frac{V}{W\lambda}}.
\tag{UE1}
\]

The existing Gaussian-source estimates give
\[
0<c_0\le\eta_R^2\le1,\qquad (G*w)_i\le\lambda.
\tag{UE2}
\]
The original defect is \(\delta_R=-\kappa_4(\sum_iw_i\sigma_i)/(2V^2)\). The asymptotic hypothesis in the theorem is always \(\delta_R\to0\) along a subsequence of this same SQ list; the existence of such a subsequence is not asserted.

Let \(r=r_0\mathbf1_\Omega\) be the fixed profile of RP: \(r_0\) is bounded, nonnegative and globally Lipschitz; \(r_0\le L<\infty\); and \(\Omega\) is an intersection of finitely many open affine halfspaces with nonempty interior, allowing \(\Omega=\mathbb R^3\). Require \(r\) to have positive Gaussian mass. Denote by \(\gamma_3\) the standard Gaussian probability measure on \(\mathbb R^3\), which is the weak/Riemann-sum limit of \(\sum_i\mu_R(i)\delta_{i/R}\).

Fix bounded Lipschitz profiles \(\varphi_1,\ldots,\varphi_d\) satisfying the additional observable-support condition

\[
\varphi_a=0\quad\gamma_3\text{-almost everywhere on }\{r=0\},
\qquad 1\le a\le d.
\tag{UE3}
\]

Put \(T_{q,R}=V^{-1/2}\sum_iw_iq(i/R)\sigma_i\), and \(A_R=(T_{\varphi_a,R})_{a=1}^d\). For \(\alpha>0\), write \(r_i=r(i/R)\), \(\nu_R(i)=r_i\mu_R(i)\), and use the original channels on \(I_R=\{i:r_i>0\}\):

\[
s_i=\frac{\alpha w_i r_i}{\lambda},\quad
\pi_i=\frac{s_i}{1+s_i},\qquad
Y_i^G=\sqrt{s_i}\sigma_i+N_i,\qquad
Y_i^E=\frac{1+s_i}{\sqrt{s_i}}B_i\sigma_i.
\tag{UE4}
\]

Here \(B_i\) are independent Bernoulli flags with means \(\pi_i\), and \(N_i\) are independent standard Gaussians, all independent of the original spins. Every nonzero-profile E output retains its flag. The full E record is exactly \((B,\sigma_B)\), with \(B\) finite almost surely for each fixed \(R,\alpha\), since \(\sum_i\pi_i\le\alpha LW/\lambda\). The full G record is a countable product record; no sample is asserted to lie in \(\ell^2\).

For \(h\in C_c^\infty(\mathbb R^3)\), the finite smooth coordinate is

\[
Z_{R,\alpha}^\bullet(h)
=\sum_{i\in I_R}\sqrt{\nu_R(i)}h(i/R)Y_i^\bullet,
\qquad \bullet\in\{G,E\}.
\tag{UE5}
\]

At fixed \(R,h\) this is a finite sum. Write \(\mathcal Y^\bullet\) for the complete original sigma-field and
\(\mathcal P_{\mathcal O}(F)=E|E[F(A_R)\mid\mathcal O]|^2\).
The class \(\mathrm{BL}_1\) consists of real functions bounded by one and one-Lipschitz for Euclidean distance.

**Theorem.** There is a fixed countable family \((h_j)\subset C_c^\infty\), depending only on \(r\) and the target profiles, such that for both original experiments,

\[
\lim_{J\to\infty}\lim_{\epsilon\downarrow0}\limsup_R
\sup_{\alpha>0}\sup_{F\in\mathrm{BL}_1}
\left[
\mathcal P_{\mathcal Y^\bullet}(F)-
\mathcal P_{Z^{\bullet,J}_{R,\alpha}+\epsilon\xi_J}(F)
\right]=0.
\tag{UE6}
\]

The \(\xi_J\) are independent standard Gaussian coordinate noises. The family is independent of \(R,\alpha,F\). The scale/noise/test-count order is exactly the displayed order. The assertion is an unnormalized posterior-energy loss. In particular no division by \(\alpha^3\) is implicit.

For the full bulk profile \(r\equiv1\), condition UE3 holds for every declared bounded Lipschitz target vector. Thus SA's finite-strength statement extends to the supremum over all \(\alpha>0\). For a fixed open strip the same extension applies to target profiles satisfying UE3; an arbitrary target outside the strip retains only RP's bounded-strength statement.

## 2. Exact reconstruction and noise at arbitrary strength

The proof of the large-strength part requires neither a Binder hypothesis nor a Gaussian approximation to the spins. For both actual channels one has the exact finite-sum decomposition

\[
Z_{R,\alpha}^\bullet(h)
=\sqrt{\alpha}\,\eta_R T_{rh,R}
+N^\bullet_{R,\alpha}(h),\qquad
E[N^\bullet_{R,\alpha}(h)\mid\sigma]=0,
\tag{UE7}
\]
\[
E[N^\bullet_{R,\alpha}(h)N^\bullet_{R,\alpha}(k)\mid\sigma]
=\Gamma_{R,r}(h,k)
:=\sum_i\mu_R(i)r_i h(i/R)k(i/R).
\tag{UE8}
\]

For G this is direct independent Gaussian summation. For E, expanding UE5 gives
\[
Z^E(h)=\sqrt{\frac{\lambda}{\alpha W}}
\sum_{i\in I_R}(1+s_i)B_i h(i/R)\sigma_i.
\]
The centered coefficient is \((1+s_i)B_i-s_i\), whose conditional mean is zero and whose variance is exactly
\[
(1+s_i)^2\pi_i(1-\pi_i)=s_i.
\]
Distinct flags are independent conditional on the entire spin configuration. These two facts prove UE7--UE8 for E for every finite \(\alpha>0\), even when some \(s_i\) exceed one. There is no small-precision truncation or conditional central limit theorem in this step.

For any bounded real profile \(q\), the positivity of the original \(G(i,j)\) and \(2|q_iq_j|\le q_i^2+q_j^2\) give

\[
E T_{q,R}^2
\le\frac1V\sum_iw_iq(i/R)^2(G*w)_i
\le\eta_R^{-2}\|q\|_{L^2(\mu_R)}^2.
\tag{UE9}
\]

All sums converge absolutely. The argument includes the diagonal and does not require \(q\) to be nonnegative.

Fix \(d\) smooth compact tests \(h^{(1)},\ldots,h^{(d)}\), and define the finite-record estimator
\[
\widehat A_a
=\frac{Z^\bullet(h^{(a)})+\epsilon\xi_a}
       {\sqrt{\alpha}\eta_R},\qquad 1\le a\le d.
\tag{UE10}
\]
Conditional centering in UE7 makes the channel noise orthogonal to every spin-measurable approximation error, also in the erasure experiment. The added noises are independent. Consequently UE8--UE9 imply

\[
E|A_R-\widehat A|^2
\le\eta_R^{-2}
\left[
\sum_a\|\varphi_a-rh^{(a)}\|_{L^2(\mu_R)}^2
+\frac1\alpha\sum_a\Gamma_{R,r}(h^{(a)},h^{(a)})
+\frac{d\epsilon^2}{\alpha}
\right].
\tag{UE11}
\]

This is a finite-\(R\), all-\(\alpha\) statement whenever UE2 holds. There is no factor that grows with \(\alpha\) on the right.

To turn it into an energy bound, enlarge \(\mathcal Y^\bullet\) by all the independent added noises. Its conditional expectation of \(F(A_R)\) is unchanged, and the finite noised record is now a sub-sigma-field. Hilbert-space projection gives the exact nonnegative loss
\[
\mathcal P_{\mathcal Y^\bullet}(F)-\mathcal P_{\mathcal Z}(F)
=E\left|E[F(A_R)\mid\mathcal Y^\bullet,\xi]
           -E[F(A_R)\mid\mathcal Z]\right|^2.
\]
By the Pythagorean identity it is bounded above by
\(E|F(A_R)-E[F(A_R)\mid\mathcal Z]|^2\), and hence by
\(E|F(A_R)-F(\widehat A)|^2\).
The Lipschitz property bounds this by UE11, uniformly in all \(F\in\mathrm{BL}_1\). Adding more recorded coordinates can only lower the loss.

## 3. Smooth approximation on the observable support

Condition UE3 is sufficient for

\[
\inf_{h\in C_c^\infty}\|\varphi_a-rh\|_{L^2(\gamma_3)}=0.
\tag{UE12}
\]

For completeness, multiplication by the bounded \(r\) is a bounded self-adjoint operator on \(L^2(\gamma_3)\). The orthogonal complement of the closure of its range is its kernel, consisting exactly of functions supported on \(\{r=0\}\). Smooth compact functions are dense in \(L^2(\gamma_3)\), so their images have the same closed range. Condition UE3 puts each \(\varphi_a\) in that range. This proves UE12 without a positive lower bound on \(r\). Equivalently one may first divide \(\varphi_a\) on \(\{r\ge1/n\}\), cut off spatially, and then approximate that bounded measurable quotient in \(L^2(\gamma_3)\) by smooth compact functions.

Choose once and for all tests \(h_{n,a}\in C_c^\infty\) such that
\[
e_n:=\sum_a\|\varphi_a-rh_{n,a}\|_{L^2(\gamma_3)}^2
\longrightarrow0.
\tag{UE13}
\]
Their norms need not be uniform in \(n\). This is harmless because \(n\) is fixed before the strength cutoff is chosen.

At every fixed \(n\), the discontinuities of \(r\) are contained in the finitely many boundary planes of \(\Omega\). Thus the squared approximation errors and the noise integrands below are bounded functions continuous away from those planes, with a Gaussian-integrable uniform tail. Gaussian lattice Riemann sums give
\[
\begin{split}
e_{n,R}&:=\sum_a\|\varphi_a-rh_{n,a}\|_{L^2(\mu_R)}^2\longrightarrow e_n,\\
K_{n,R}&:=\sum_a\Gamma_{R,r}(h_{n,a},h_{n,a})
\longrightarrow K_n:=\sum_a\int r h_{n,a}^2\,d\gamma_3<\infty.
\end{split}
\tag{UE14}
\]
The possible zero set of \(r_0\) causes no further discontinuity: \(r_0\), the target profiles and the chosen \(h_{n,a}\) are continuous there. For the noncompact target tails use boundedness of \(\varphi_a\) and the uniform Gaussian tail of \(\mu_R\); the compact tests vanish outside a fixed ball.

It follows directly from UE11 that, for any \(M>0\), a finite family containing \(h_{n,1},\ldots,h_{n,d}\) satisfies
\[
\limsup_R\sup_{\alpha\ge M}\sup_{F\in\mathrm{BL}_1}
\left[\mathcal P_{\mathcal Y^\bullet}(F)
-\mathcal P_{Z^{\bullet,J}+\epsilon\xi_J}(F)\right]
\le c_0^{-1}\left(e_n+\frac{K_n+d\epsilon^2}{M}\right).
\tag{UE15}
\]
These exact high-strength bounds hold without \(\delta_R\to0\).

## 4. One countable family and the order of limits

For each positive integer \(m\), take a countable family \(\mathcal H_m\) supplied by RP8 on \(0<\alpha\le m\). In the bulk case take the corresponding SA family instead. Form one labelled countable union of all \(\mathcal H_m\) and all \(h_{n,a}\), and enumerate it as \((h_j)_{j\ge1}\). Repeated or zero tests may remain as separate labelled coordinates. Attach an independent standard added noise to each label. No inversion of the Gram matrix of this larger union is needed: every application of the bounded-strength theorem uses its original subfamily with the original independent coordinate noises.

For fixed \(R,\alpha,\epsilon\), adding labels increases the finite observation sigma-field and decreases the loss. A lower noise level also decreases the loss, since the larger Gaussian noise can be obtained by adding another independent Gaussian vector. These monotonicity statements concern posterior energies, and require no common almost-sure representation of distinct noise levels.

Let \(\tau>0\). First choose \(n\) with \(c_0^{-1}e_n<\tau/3\). Next choose a fixed positive integer \(m\) so large that \(c_0^{-1}K_n/m<\tau/3\). At this point \(n,m\) are fixed independently of \(R,\alpha\). Let \(J\) contain all \(h_{n,a}\); UE15 then controls every \(\alpha\ge m\), with its last term vanishing as \(\epsilon\downarrow0\).

For \(0<\alpha\le m\), use RP8 (or SA in the bulk case) on its own finite subfamilies. Every such finite subfamily eventually occurs within a finite prefix of the common union. Its independently noised version is a sub-observation of that prefix, so the same bounded-strength loss estimate applies by monotonicity. Along the declared Binder-vanishing SQ subsequence, this part tends to zero in precisely the order \(R\), then \(\epsilon\), then \(J\).

The supremum over all \(\alpha>0\) is the maximum of the two ranges. Taking the displayed limits and then using arbitrary \(\tau\) proves UE6. This is a quantified union argument; it does not exchange an unbounded strength supremum with the fixed-strength theorem. All choices \(n,m\) precede the scale limit.

The noised result also implies its energy version for the same finite noiseless coordinates, since those coordinates have at least the information of their independently noised versions. It does not provide a rate for a prescribed \(\epsilon_R\), noiseless total variation, or exact finite-\(J\) sufficiency.

## 5. Exhaustion, dependence on sources, and remaining boundary gap

For every fixed \(R,\alpha,h\), the new coordinate calculations are finite. The source sums defining \(A_R\) converge absolutely, since the profiles are bounded and \(\sum_iw_i<\infty\). They may be obtained from true finite free outer spin boxes, followed by the source cutoff. For the full observation fields, increasing finite observation windows gives the usual conditional-expectation martingale limits. The original law and its fixed infinite covariance majorant are unchanged. These outer/source/window passages occur first, before \(R\) or any \(\alpha_R\) is allowed to vary. The elementary high-strength bound survives every passage because its constants UE2 are the same original bounds.

The only Binder-dependent input to UE6 is the bounded-strength full-record theorem: SA for \(r=1\), and RP8 for its declared fixed bounded profiles. Their existing FA/LP/LG, covariance, and finite-noise proof roles remain with those sources. UE7--UE15 and the countable-union argument are the added proof here. RP's original dependent retained-mask rule is not an input to this theorem.

In particular the fixed threshold \(Q_i\le1/2\) does not remain a positive-margin sparse-retention rule at arbitrary strength. UE6 concerns the complete original profile experiments only. It does not extend RP11 to all strengths. Nor does the statement apply to a profile \(r_R\) diverging with \(R\), a shrinking strip, or a microscopic plane with its own covariance normalization.

For a bulk target outside a given fixed observation strip, UE3 may fail. RP8 still covers each bounded strength interval there, but this note proves no uniform all-strength extension in that case. For a target satisfying UE3, the reason the large-strength loss is small is the explicit target estimator UE10. No Gaussian law for that target, domain Markov property for a sparse record, or equality with complete boundary spins is inferred.

Thus the original complete-boundary-to-retained recovery, positive critical Binder amplitude, unique all-real-mesh pure-power field and all Schwartz moments, and full special conformal covariance remain open. The quantitative growing-strength density manuscript WF is a separate result with a different strength window; it is not needed in the proof above.

## 6. Exact source and role record

The exact local identities are in the companion UE source ledger. SA's complete original 330-LF author and complete 211-LF nonauthor review were already read by root before the verified batch-48 publication at c7f82e98998e746694a57f32825fd048e83ed7c9. Root authored SA; the review's participation in earlier LC/LP is disclosed there. RP's complete frozen 558-LF author and 179-LF source record were read by root for this continuation; its new complete review was still in progress at this author freeze and is not silently assumed complete. Adoption of the profile part of UE requires that reviewed RP8 input.

The bulk high-strength idea was proposed by root. The retained-profile continuation contributed the support criterion and the \(rh\to\varphi\) approximation extension. Its separate WF review is independent of WF, but it is not a nonauthor reviewer of this UE extension. A distinct reviewer will be asked to reconstruct UE in full. Neither other units' files nor any previous frozen author/review body was modified.
