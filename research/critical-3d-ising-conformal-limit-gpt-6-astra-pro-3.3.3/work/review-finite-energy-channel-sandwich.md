# Complete independent review: finite-energy channel sandwich

Adopted in Ising 3.3.3, batch 55. Root read the complete 218-LF author and this complete 344-LF independent review; root's author-side scalar/spectrum contributions remain explicit. Local-directory and no-publication statements below describe the frozen review stage. [Original objects and exact adoption](../input/finite-energy-channel-intake/frozen-manuscripts.json).

2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: review_native_initial_cost. Author: retained_profile_continuation. The reviewed complete frozen author manuscript is 15,032 UTF-8 bytes / 218 LF, SHA-256 69a2521b3e1810cc30c49fc9dc98446e8e4a0a737f882be84daa4029f7b754a7, Git blob 5395307bc118a258c21fda145e1f36de8c2d6ad9. Its complete 111-LF source ledger and complete author freeze, dated 2026-10-08T06:22:59.059043+00:00, were read and independently checked. The author manuscript, its sources and every prior frozen review were left unchanged.

**Verdict: PASS for CS1–CS17 within the declared finite-energy, record, target and limit scopes. No mandatory mathematical correction is requested.** The complete argument was independently reconstructed. CS9 is a two-sided comparison of complete posterior energies using the actual random conditional half-jump. CS13 identifies two large-strength hard-record gap tails in the required scale-first order. It does not prove that the common tail is zero. CS17 is a finite deterministic-envelope spectral bound, without an unjustified infinite-strip passage.

The reviewer did not propose, derive, precheck or edit CS before its freeze. Root recalculated the one-site comparison and supplied the FKG-to-linear-spectrum combination in CS17; those are explicitly author-side mathematical contributions and do not serve as an independent review. The author also authored HG and RP and contributed the support extension to UE. This reviewer previously completed separate full reviews of HG, RP and UE; the exact previous objects and current rereading scopes are recorded below. No earlier review of those inputs is relabeled a review of CS.

## RCS1. CS1–CS3: what may be in the common background

The finite starting law is the original zero-field pair Ising measure, with finite nonnegative couplings. The bound \(\sum_{j\ne i}J_{ij}\le J_*\) is needed at each site that may receive a compared channel. On the nearest-neighbor critical lattice its uniform value may be taken as \(6\beta_c\), including in every free outer box. There is no assumption about a uniform mixing time or Gibbs spectral gap.

The common auxiliary record \(C\) is independent of the original spins. It may determine \(K\), \(I\), and, in the finite comparison, channel parameters, provided all such choices are measurable from \(C\). The common initial record is \(O=(C,\sigma_{K(C)})\). New channel randomness is independent across sites, conditional on \(C\), and independent of the spins. The target \(F=F(\sigma,C)\) belongs to \(L^2\) and cannot depend on the newly added noises or flags. These hypotheses make the conditional channel Markov property precise.

For the hybrid at site \(i\), its background \(A\) contains \(O\) and the complete selected channels at all other sites. It excludes the channel at \(i\). On the \(C\)-measurable branch \(i\in K(C)\), the spin is already known and both additional channel gains are zero; division by its zero conditional variance is unnecessary. On the other branches, condition further on every spin except \(\sigma_i\). All variables in \(A\) then have likelihoods independent of \(\sigma_i\): hard pins are at other sites and every other-site channel depends only on its own input spin. Hence
\[
 E[\sigma_i\mid A,\sigma_{\Lambda\setminus\{i\}},C]
 =\tanh\!\left(\sum_{j\ne i}J_{ij}\sigma_j\right).
\]
Taking conditional expectation given \(A\) proves CS3. The local field in this expression lies in \([-J_*,J_*]\), so
\[
 |m_i|\le\tanh J_*,\qquad
 v_i=1-m_i^2\ge\operatorname{sech}^2J_*=\nu>0.
 \tag{RCS1}
\]
This is a pointwise conditional variance floor, not a bound on its average.

Large observed Gaussian fields at other sites do not enter this full-spin conditional specification at \(i\). Integrating those spins afterward takes an average of values within the same interval. Neighboring hard pins likewise contribute only their already counted finite pair interactions. In contrast, an additional event involving \(\sigma_i\), another unbounded field or channel at \(i\), or a spin-dependent choice of the common hard set need not satisfy this argument. The author expressly excludes those undeclared common records.

In particular, the theorem is not a claim about every abstract background sigma-field. It applies to its stated independent geometry plus hard pins and other-site channels. Finite random geometry with no uniform deterministic support is handled by first fixing \(C\); bounded approximations later permit averaging over that unchanged auxiliary law.

## RCS2. CS4–CS6: exact binary regression for arbitrary \(L^2\) targets

At an unpinned site both conditional spin probabilities are bounded below by \((1-\tanh J_*)/2>0\). Thus the two conditional means defining \(a\) exist almost surely, and
\[
 E[F\mid A,\sigma_i]
 =E[F\mid A]+a(\sigma_i-m),\qquad
 a=\frac{E[F\mid A,\sigma_i=1]-E[F\mid A,\sigma_i=-1]}2.
\]
No centering of \(F\), sign restriction or monotonicity of the target is used. Its conditional explained variance after a full pin is \(a^2v\), which is at most \(\operatorname{Var}(F\mid A)\) by orthogonal projection. This also supplies the necessary integrability of the averaged gains for an arbitrary \(L^2\) target.

Conditional on \((A,\sigma_i,C)\), the new channel is independent of the remaining target randomness. Therefore its posterior mean is
\[
 E[F\mid A,\mathsf{channel}_i]
 =E[F\mid A]+a\big(E[\sigma_i\mid A,\mathsf{channel}_i]-m\big).
\]
The second term has conditional mean zero before observing that channel, so the cross term in the squared posterior energy vanishes. Gaussian and erasure increments are exactly \(a^2M(s,m)\) and \(a^2\pi v\), respectively. A failed erasure has no additional spin information because the full flag is independent of spins; a successful erasure supplies the pin. This proves CS5 with the same \(a\) in both experiments.

To verify CS6, project \(\sigma_i-m\) onto the centered Gaussian observation \(Y-\sqrt s\,m=\sqrt s(\sigma_i-m)+N\). Their covariance is \(\sqrt s\,v\), and the observation variance is \(1+sv\). The best linear trial therefore explains \(sv^2/(1+sv)\), while conditional expectation is at least as good as that trial:
\[
 M(s,m)\ge\frac{sv^2}{1+sv},\qquad
 \frac{M(s,m)}v\ge\frac{sv}{1+sv}\ge\frac{s\nu}{1+s\nu}.
 \tag{RCS2}
\]
The last step uses the actual conditional variance floor and monotonicity in \(v\). It does not replace \(a^2\) by a zero-field envelope or factor \(E[a^2M(s,m)]\) into two expectations. On already pinned branches the separate zero-gain convention applies.

## RCS3. CS7–CS8: the direction of the biased BPSK bound

For a binary prior with probabilities \(p_\pm=(1\pm m)/2\), let \(\varphi_\pm(y)=\varphi(y\mp\sqrt s)\) and \(p(y)=p_+\varphi_+(y)+p_-\varphi_-(y)\). Its residual Bayes variance is
\[
 v_s(m)=4p_+p_-\int_{\mathbb R}
 \frac{\varphi_+(y)\varphi_-(y)}{p(y)}\,dy.
\]
Since \(4p_+p_-=v\), division by \(v>0\) gives exactly the integral written in CS7. Substitution of
\[
 p(y)=\varphi(y)e^{-s/2}\big(\cosh(\sqrt s\,y)+m\sinh(\sqrt s\,y)\big)
\]
and symmetry of the standard normal density gives
\[
 \frac{v_s(m)}v
 =e^{-s/2}E\frac{\cosh(\sqrt s\,N)}
 {1+v\sinh^2(\sqrt s\,N)}.
\]
For \(0<v\le1\), the denominator is at most \(\cosh^2(\sqrt s\,N)\). Consequently
\[
 \frac{v_s(m)}v\ge
 e^{-s/2}E\operatorname{sech}(\sqrt s\,N)=k(s),
 \qquad
 \frac{M(s,m)}v\le1-k(s).
 \tag{RCS3}
\]
The inequality is a lower bound on the *fractional residual variance*. This is exactly the direction compatible with HG7's highly biased-prior obstruction. It is not the false inequality \(v_s(m)\le v\,k(s)\). At \(s=0\), \(k(0)=1\), residual variance is \(v\), and both information gains vanish.

The auxiliary bound \(0\le1-k(s)\le\min\{s,1\}\) is valid. EG's bounded binary innovation gives it immediately. An independent elementary verification avoids differentiating any optimal predictor: \(\operatorname{sech}x\ge1-x^2/2\), because for \(x\ge0\) the derivative of \(\operatorname{sech}x-1+x^2/2\) is \(x-\operatorname{sech}x\tanh x\ge0\). For \(0\le s\le1\),
\[
 k(s)\ge e^{-s/2}(1-s/2)\ge(1-s/2)^2\ge1-s.
\]
For \(s\ge1\), \(1-k(s)\le1\le s\). Nonnegativity also follows from the residual-risk interpretation.

Multiplying RCS2–RCS3 by the same nonnegative random \(a^2v\) proves CS8 with
\[
 \pi^-(s)=\frac{\nu s}{1+\nu s},\qquad
 \pi^+(s)=1-k(s).
\]
All zero-precision and zero-target cases are included. The value \(\nu=1\) is valid only when the claimed variance floor is actually one, for example \(J_*=0\). Replacing \(\nu\alpha\) by \(\alpha\) on a general interacting graph would discard a real hypothesis. None of these target-energy inequalities asserts Blackwell equivalence or output total variation.

## RCS4. CS9: complete finite hybrids and the final hard record

Choose any deterministic ambient order of the candidate sites, or an order fixed by the common \(C\). For each adjacent hybrid pair, the joint law of \(F\) and the other-site background \(A\) is identical, because the original prior, the common pins, the geometry and all other channels are identical. The two conditional energies differ only by the gains in CS5. The common \(E[E(F\mid A)^2]\) cancels.

Apply the pointwise lower or upper inequality of CS8, average over \(A\) including its \(C\)-branches, and telescope the finitely many replacements. This proves
\[
 \mathcal P(O,\mathsf E_{\pi^-(s)};F)
 \le\mathcal P(O,\mathsf G_s;F)
 \le\mathcal P(O,\mathsf E_{\pi^+(s)};F).
 \tag{RCS4}
\]
The intermediate conditional priors and half-jumps may differ from one replacement to the next. That does not affect the proof, since each adjacent comparison is made in its own common background and retains its actual correlated factors. There is no uniform deterministic half-jump budget in this argument and no appeal to DSS or an entrywise/Loewner covariance comparison for CS9.

The common final hard record is exactly \(\mathsf H=(C,\sigma_{K\cup I})\). It does not itself contain the independent noises or flags. Its joint extension with any one channel record does satisfy
\[
 E[F\mid\mathsf H,\mathsf{channel}]=E[F\mid\mathsf H],
\]
because all channel inputs are included in \(\mathsf H\), and the extra randomization is conditionally independent of \(F\). Projection onto the smaller joint record \(O,\mathsf{channel}\) thus gives a posterior energy at most \(\mathcal P(\mathsf H;F)\). This is the correct nested extension; the original Gaussian and hard sigma-fields are not asserted to be directly nested.

One may subtract the common \(\mathcal P(O;F)\) throughout RCS4. The resulting gains and the hard-minus-channel gaps are nonnegative. Also every gap is at most \(\operatorname{Var}(F)\): the hard energy is at most \(EF^2\), while the channel record predicts at least the constant \(EF\). Retaining \(C\) can only increase that lower predictor energy and causes no difficulty for this bound.

## RCS5. CS10–CS11: original rational strengths and monotonicity

For the tail statement the \(q_i\)'s are the declared deterministic nonnegative coefficients; if a subset is chosen by independent geometry, the supremum is over all potential sites. With \(s_i=\alpha q_i\), the lower erasure probability is exactly the original rational probability at strength \(\nu\alpha\). It is not a newly sampled mask family with changed coefficients.

For \(\alpha q_*\le1/2\), put \(s=\alpha q_i\). RCS3 gives
\[
 \pi^+(s)\le s\le\frac{2s}{1+2s}.
\]
The last inequality is equivalent to \(s\le1/2\) when \(s>0\), with equality of zeros at \(s=0\). Independent thinning realizes each coordinate's smaller erasure probability as a garbling of the larger one. Its extra thinning coins are independent of the target given the larger record, so the common pins and \(C\) do not alter the data-processing inequality. Subtracting the complete-energy sandwich from the same hard energy yields
\[
 \Delta_E(2\alpha;F)\le\Delta_G(\alpha;F)
 \le\Delta_E(\nu\alpha;F)
 \quad(\alpha q_*\le1/2).
 \tag{RCS5}
\]
The right inequality needs no small-precision restriction. The left restriction is retained in the manuscript and used only where valid.

For each fixed \(R\), the Gaussian gap is decreasing in \(\alpha\). For \(0\le a<b\), a precision-\(aq_i\) coordinate is obtained from the precision-\(bq_i\) one by multiplication by \(\sqrt{a/b}\) and addition of independent normal noise of variance \(1-a/b\). This product garbling remains independent of the target conditional on the larger record. Erasure monotonicity follows from thinning. Sites with \(q_i=0\) always provide only independent noise or a failure flag. They give no problem for either monotonicity or the sandwich, but no recovery of such a spin is presumed.

## RCS6. CS12–CS13: the two limit orders are not exchanged

For \(R\)-dependent target, geometry and coefficients, keep the same original spin law and hard record within each scale's two experiments. The assumption \(q_{R,*}\to0\) is deterministic, and the finite-energy constant \(\nu>0\) is uniform. Let
\[
 d_\bullet(M)=\limsup_R\Delta_\bullet(M;F_R).
\]
Each function \(d_\bullet(M)\) is decreasing and lies between zero and the uniform variance bound. In particular its limit as \(M\to\infty\) exists. Pointwise channel monotonicity gives, at each \(R\),
\[
 \sup_{\alpha\ge M}\Delta_\bullet(\alpha;F_R)
 =\Delta_\bullet(M;F_R).
 \tag{RCS6}
\]
No joint sample-path coupling of all continuum strengths is needed to establish this numerical equality.

For every *fixed* \(M>0\), the small-precision restriction \(Mq_{R,*}\le1/2\) holds on a sufficiently large scale tail. Hence RCS5, first followed by \(R\)-limsup, gives
\[
 d_E(2M)\le d_G(M)\le d_E(\nu M).
\]
As \(M\to\infty\), both outside quantities converge to the same decreasing limit of \(d_E\), since \(2\) and \(\nu\) are fixed positive constants. Squeezing and RCS6 prove exactly CS13.

This argument does not require the left inequality of RCS5 to hold simultaneously for all \(\alpha\ge M\); such a claim would generally fail when \(q_{R,*}>0\). Monotonicity removes that quantifier before applying the finite comparison. Nor does it exchange the \(R\)-limit with the fixed-\(R\) infinite-strength limit. A common positive tail is fully compatible with the proof. If some coordinates have zero precision permanently, the equality still compares the two incomplete channels with the same hard record; no unsupported fixed-scale full recovery is used.

The proof also works on any fixed pre-existing subsequence of the admitted scales. It does not create a new SQ sequence or assert that a Binder-vanishing subsequence exists.

## RCS7. Complete countable records with common pins and auxiliary metadata

The manuscript gives a valid ordered passage, which I reconstructed as follows. At fixed \(R\), begin with a bounded target depending on finitely many spins and the retained auxiliary \(C\), finitely many initial pins and finitely many added channel sites. Take the original free outer-volume limit. All involved spin atoms converge. Applying the same finite channel kernel to each atom contracts total variation, and a bounded target is a fixed measurable function of those atoms and \(C\).

For \(|F|\le B\), the variational formula
\[
 \mathcal P(\mathcal O;F)
 =\sup_{|h|\le B}E[2Fh(\mathcal O)-h(\mathcal O)^2]
 \tag{RCS7}
\]
holds by completing the conditional square. The optimal \(h=E[F\mid\mathcal O]\) lies in the stated range. The integrands are bounded uniformly over competitors. Thus the supremal posterior energy is continuous under the joint total variation just obtained; there is no convergence assumption on optimizers or inverse atom probabilities. The same argument applies to mixed Gaussian/erasure records and to the final finite hard record.

For random spin-independent geometry, fix \(C\) first. Each selected finite set is then fixed and eventually contained in the outer boxes. Boundedness supplies dominated convergence when averaging over the unchanged law of \(C\), even if those finite sets are not uniformly contained in one deterministic box. The new channel kernels may depend on \(C\) as declared. One does not resample geometry from the spins at any stage.

After obtaining the prescribed infinite spin state, bounded functions of \(C\) and finitely many spins are dense in \(L^2(\sigma,C)\). One may condition \(F\) onto the increasing fields generated by \(C\) and finite spin boxes, then truncate its value. Conditional expectation is an \(L^2\) contraction under every observation field, and
\[
 |\mathcal P(\mathcal O;F)-\mathcal P(\mathcal O;F_n)|
 \le\|F-F_n\|_2(\|F\|_2+\|F_n\|_2).
\]
This uniform-in-record bound extends the finite inequalities to each fixed-scale \(L^2\) target. The approximation concerns that actual infinite state; it is not an unspecified extension of a nonlocal target to finite graphs.

Now increase \(K(C)\cap\Lambda_L\), with the finite added-channel set held fixed. The common fields retain all of \(C\), so their union is exactly \(\sigma(C,\sigma_{K(C)},\text{finite channels})\). Both the channel energies and the corresponding hard energy converge by increasing-sigma-field \(L^2\) convergence. An observed site that belongs to the infinite initial hard set is eventually pinned in these truncations; its zero-gain branch is therefore consistent.

Finally increase the added observation sets through a fixed ambient exhaustion. Pre-sample a single countable family of independent flags and Gaussian noises, with the prescribed conditional product law given \(C\). The increasing observation fields converge to the complete original records, and the hard fields increase to \(\sigma(C,\sigma_{K(C)\cup I(C)})\). Once again all posterior expectations converge in \(L^2\). This proves CS9–CS11 for complete records, with their common hard record unchanged.

The proof requires neither an \(\ell^2\)-valued Gaussian noise sequence nor a direct infinite-volume Gibbs construction in a random field of infinitely many observations. It uses finite-channel statements where proved and ordinary conditional-projection convergence afterward. At fixed \(R,\alpha\) in CS14,
\[
 \sum_i\pi_i^\pm(\alpha q_{R,i})
 \le\alpha\sum_iq_{R,i}\le\alpha L W_R/\lambda_R<\infty.
\]
Hence the erasure's selected set is almost surely finite, although the complete experiment still contains every absence flag and the geometric metadata specifying all potential sites. The entire Gaussian coordinate record is retained. No step replaces it by finitely many macroscopic tests.

## RCS8. CS14–CS15: the same critical normalization and target class

At the critical nearest-neighbor free state, \(\nu=\operatorname{sech}^2(6\beta_c)\) is fixed independently of \(R\), pins and other-site observations. The coefficients remain
\[
 w_i=e^{-|i|^2/(2R^2)},\qquad
 \lambda_R=\sum_iw_iG(0,i),\qquad
 q_{R,i}=w_i r_R(i)/\lambda_R,\qquad 0\le r_R(i)\le L.
\]
The hard support is the complete \(I_R=\{i:r_R(i)>0\}\). It may be unbounded or have small Gaussian tails. No positivity lower bound along its boundary or profile continuity is needed for CS9–CS13. The tail theorem keeps its deterministic-coefficient/upper-supremum hypothesis; it does not allow a spin-dependent precision choice.

I reread the complete 245-LF SQ source and the declared normalization in EG and RP. On its original selected radii, SQ11 and SQ14 give \(G(z)\ge h_R\) in \(\Lambda_R\), \(h_R\ge cR^{-3/2}\), and \(\chi_R\asymp R^3h_R\). Since \(w_i\ge e^{-3/2}\) on that cube,
\[
 \lambda_R\ge e^{-3/2}\chi_R\ge cR^{3/2}.
\]
Therefore \(q_{R,*}\le L/\lambda_R\to0\) on this same list. The prior bubble/MMS input and sparse-list construction retain their source provenance. This is not an all-scale pure-power assertion or a switch to plane normalization.

For CS15 let \(A_{a,R}=V_R^{-1/2}\sum_jw_j\phi_a(j/R)\sigma_j\), with \(V_R=\operatorname{Var}(\sum_jw_j\sigma_j)\). Positivity of the original covariance gives
\[
 \operatorname{Var}A_{a,R}
 \le\|\phi_a\|_\infty^2
 \frac{\sum_{i,j}w_iw_jG(i,j)}{V_R}
 =\|\phi_a\|_\infty^2.
\]
For a Euclidean one-Lipschitz \(\Phi\), an independent copy \(A_R'\) gives
\[
 \operatorname{Var}\Phi(A_R)
 =\tfrac12E|\Phi(A_R)-\Phi(A_R')|^2
 \le\tfrac12E\|A_R-A_R'\|_2^2
 =\sum_a\operatorname{Var}A_{a,R}.
\]
This verifies CS12's uniform variance premise for the stated target class, including signed coefficients and targets entirely outside \(I_R\). The fixed function \(\Phi\) may have a nonzero additive constant, which affects neither variance nor gaps.

At each fixed \(R\), \(\sum_jw_j<\infty\); bounded \(\phi_a\) and the Lipschitz bound make source cutoff errors uniform over spin configurations after division by the fixed positive \(\sqrt{V_R}\). Thus the source limit in CS15 is a legitimate stronger instance of the \(L^2\) target passage. It occurs before varying \(R\). General \(C\)-dependent \(L^2\) targets remain covered by the abstract comparison and their separately assumed uniform variance bound; no extra variance from a random target definition is silently discarded.

The RP comparison is accurately restricted. Its original retained set uses the off-diagonal row threshold \(1/2\); the proved complete-to-retained finite-record theorem needs strength \(\gamma L\le1/4\), its fixed profile class, its target assumptions, and the conditional same-SQ \(\delta_R\to0\) hypothesis. The lower erasure in CS9 has \(\gamma=\nu\alpha\), so that theorem applies only with \(\nu\alpha L\le1/4\) and all those other premises. It does not apply to the large-\(\alpha\) tail of CS13. Full erasure, retained erasure and final hard observation remain distinct records.

## RCS9. CS16: exterior half-oscillations and positive envelopes

The spectrum section expressly starts again with a finite zero-field graph and no common initial pins. Its \(Z=\sum_{j\in D}b_j\sigma_j\), \(b_j\ge0\), is exterior to \(I\), and \(h=E[Z\mid\sigma_I]\). The full inner boundary \(B\) is retained. The coordinate bound
\[
 c_i=\sum_{j\in D}b_jG_{D\cup\{i\}}(i,j),\qquad i\in B,
\]
uses the original induced free graph \(D\cup\{i\}\), with \(c_i=0\) off that boundary.

The primary [Ding–Song–Sun theorem](https://arxiv.org/html/2107.09243v3) was reopened directly. Its finite nonnegative-coupling setup, arbitrary signed real/infinite background fields and Theorem 1.1 allow a nonnegative pin perturbation at an unpinned coordinate. At zero background the single-pin expectation difference is twice the free two-point function. I checked this precise normalized deduction and the compatibility of the existing pins; this is a theorem-scope read, not a new full induction-proof audit. The primary's strong-mixing corollary is restricted to \(\beta<\beta_c\) and is not used here.

To apply it, fix all hard spins in \(I\setminus\{i\}\). Their only effect on \(D\cup\{i\}\) is a deterministic signed field. The half-jump of \(h\) on flipping \(\sigma_i\) is between zero and \(c_i\); positivity follows also from the finite ordered Gibbs coupling. At a nonboundary site the exterior law does not change. Hence \(h\) and \(\ell-h\), where \(\ell=\sum_{i\in I}c_i\sigma_i\), are increasing functions on the full hard-configuration cube.

For the exterior Lipschitz target \(F=\Phi(A_1,\ldots,A_m)\), let \(b_j\) be the Euclidean norm of its coefficient column and \(g=E[F\mid\sigma_I]\). A monotone finite coupling of two ordered pin configurations yields
\[
 |g(v)-g(u)|\le h(v)-h(u).
\]
Thus \(h+g\) and \(h-g\) are increasing. Conditional on all Gaussian coordinates \(Y_I\), the original pair couplings are unchanged and only real fields have been added. Its \(I\)-marginal inherits association. Therefore
\[
 \operatorname{Var}(g\mid Y)\le\operatorname{Var}(h\mid Y),
 \qquad
 \Delta_s(F)=E\operatorname{Var}(g\mid Y)
 \le E\operatorname{Var}(h\mid Y).
 \tag{RCS8}
\]
The identities use the same hard-record/independent-channel extension as before. They do not replace the exterior target by a target supported inside \(I\); \(\ell\) is a comparison envelope of its hard predictor.

## RCS10. CS17: finite FKG-to-linear-spectrum calculation

Apply association to the increasing functions \(h\) and \(\ell-h\) under each actual Gaussian posterior. The exact variance identity is
\[
 \operatorname{Var}(\ell\mid Y)-\operatorname{Var}(h\mid Y)
 =\operatorname{Var}(\ell-h\mid Y)
 +2\operatorname{Cov}(h,\ell-h\mid Y)\ge0.
\]
Combined with RCS8, this reduces the desired gap to the MMSE of the finite *internal linear variable* \(\ell\):
\[
 \Delta_s(F)\le E\operatorname{Var}(\ell\mid Y).
\]
This is the combination supplied by root and credited by the author. It is not an independent result certified by root's own precheck.

Write \(S=\operatorname{diag}(s_i)\). Under the finite zero-field prior,
\[
 \operatorname{Cov}(Y)=I+S^{1/2}G_I S^{1/2},\quad
 \operatorname{Cov}(\sigma_I,Y)=G_I S^{1/2},\quad
 \operatorname{Var}\ell=c^\mathsf TG_Ic.
\]
The noise covariance makes the first matrix strictly positive definite, including at zero precisions or when using only semidefiniteness of \(G_I\). The optimal linear trial for \(\ell\) has risk
\[
 c^\mathsf T
 \left[
 G_I-G_I S^{1/2}(I+S^{1/2}G_I S^{1/2})^{-1}S^{1/2}G_I
 \right]c.
 \tag{RCS9}
\]
Conditional expectation minimizes risk over all predictors, so its risk is at most this linear risk. This proves every inequality and the matrix equality in CS17. It assumes no Gaussian spin prior, introduces no \(G_I^{-1}\), and retains every Gaussian coordinate in \(I\), including those away from the boundary supporting \(c\).

For \(S=\alpha Q\), \(Q>0\), put \(A=Q^{1/2}G_IQ^{1/2}\) and \(u=Q^{-1/2}c\). Congruence of the bracket in RCS9 gives
\[
 A-\alpha A(I+\alpha A)^{-1}A=A(I+\alpha A)^{-1}.
\]
The spectral eigenvalues are \(a/(1+\alpha a)\), with \(a\ge0\). For \(\alpha>0\) they are at most both \(a\) and \(1/\alpha\). Therefore
\[
 \mathfrak S_{\alpha Q}(c)
 =u^\mathsf TA(I+\alpha A)^{-1}u
 \le\min\!\left\{c^\mathsf TG_Ic,\,
 \alpha^{-1}\sum_i c_i^2/q_i\right\}.
 \tag{RCS10}
\]
At zero strength the unsimplified finite formula gives \(c^\mathsf TG_Ic\); no inverse-strength expression is needed. A zero \(q_i\) is permissible in CS17's original matrix formula, while the displayed \(Q^{-1/2}\) simplification correctly requires \(Q>0\).

## RCS11. The spectral and spatial qualifications are substantive

For a fixed finite number of planar faces in an \(O(R)\) container, the stated coarse dimensional bound follows from the same source calibration. The Gaussian convolution has its maximum at zero because its Fourier transform is nonnegative; hence \(G*w\le\lambda_R\). Also
\[
 \sum_xw_xw_{x+z}
 =e^{-|z|^2/(4R^2)}\sum_xe^{-|x+z/2|^2/R^2}
 \ge cR^3w_z.
\]
Thus \(V_R\ge cW_R\lambda_R\), with \(W_R\asymp R^3\). For the positive envelope, \(b_j\le\sqrt{B_0}w_j/\sqrt{V_R}\), so GKS comparison and this bound give \(c_i^2\le CB_0\lambda_R/R^3\).

SQ's planar shell bound on its selected history gives a planar covariance row sum at most \(C\lambda_R/R\). A fixed number of faces and a fixed \(O(R)\) diameter change only its constant. Since \(c\) is supported on at most \(CR^2\) boundary vertices, the nonnegative row/Rayleigh bound yields
\[
 c^\mathsf TG_Ic
 =c_B^\mathsf TG_Bc_B
 \le(C\lambda_R/R)\sum_{i\in B}c_i^2
 \le CB_0\lambda_R^2/R^2.
 \tag{RCS11}
\]
This is an upper estimate that does not furnish the required uniform spectral control. Its growing right side does not prove that the actual quadratic form or actual hard/soft gap grows. The separate trivial target-variance bound remains available.

For the complete infinite Gaussian strip, the inherited HG19 obstruction has its original geometric and nonzero-source conditions: a full coordinate-parallel face, uniform \(\beta>0\), bounded positive profile on that face, and at least one positive exterior coefficient in its adjacent halfspace. A nearest-neighbor path confined to that halfspace gives \(c_z\ge b_x(\tanh\beta)^{C_R+|z|_1}\). Dividing its square by \(q_z\le L e^{-|z|^2/(2R^2)}/\lambda_R\) makes the summands tend to infinity along a tangential escape. This certifies divergence of that particular inverse-precision envelope, not of the true gap. Trivial zero envelope or different observation geometries are not covered by that divergence claim.

The finite spectral expression could retain information lost by replacing it with \(\alpha^{-1}\sum c_i^2/q_i\). It still cannot be applied to an infinite strip until the intended \(\ell\) is defined in \(L^2\) and the necessary finite-to-infinite spectral passage is justified. CS17 does not assert either missing fact. The countable-record theorem CS9–CS15 avoids this envelope entirely and is unaffected by its divergence.

## RCS12. Exact sources, actual reading and publication binding

The companion ledger records exact source identities and roles. Reading a source's complete review or its metadata does not count as a fresh full read of every ancestor it cites.

| Source | Actual reading and identity scope in this CS review |
| --- | --- |
| Frozen CS main, source ledger and author freeze | Complete 218-LF author, 111-LF index and complete freeze read; every CS1–CS17 statement reconstructed; all frozen source identities checked |
| Frozen HG author | Exact 192-LF object freshly reread completely for CS; same object previously fully independently reviewed by this reviewer |
| Published HG author at f5e85606761db994565ef99970690394a4bd2d2d | Fresh immutable plugin retrieval; complete new adoption banner read; exact byte-preserving insertion into the already reread frozen author checked in both directions |
| Frozen HG full review | This reviewer's earlier complete 219-LF review, unchanged; now LF 92–178 reread for normalized DSS, positive envelope, exterior oscillations, finite formula and calibration; remaining full historical reading retained |
| Published HG review at the same pin | Fresh immutable retrieval and new banner read; exact insertion into the historical frozen review checked in both directions; no new full 221-LF reading is claimed |
| EG published author at be8662c2… | Same exact 321-LF source previously freshly read in HG review; now all 321 LF reread in ranges 1–170 and 170–321. Only its original one-site/linear/limit interfaces are CS inputs |
| SQ published author at be8662c2… | Same exact 245-LF source freshly reread completely; selected-history lower normalization and planar row scale reconstructed; ancestor primary proofs retain prior source depth |
| Frozen RP author | Exact 558-LF object previously fully independently reviewed; now LF 1–160 reread for calibration, profile/target assumptions, complete records and the original threshold-\(1/2\) strength range. RP is a scope comparison, not a premise for CS9 or CS13 |
| NI and WF objects in the author's index | Exact bytes checked as contextual author-listed inputs; no new full mathematical reading or audit claimed here, and neither is a premise of the CS proof |
| DSS primary, arXiv:2107.09243v3 | Fresh direct HTML opening; actual scope used is lines 48–81 and 89–109, including signed pins, Theorem 1.1 and the strictly high-temperature mixing boundary. No fresh complete proof audit |

The HG canonical publication was newly supplied during this review. Its adopted author and review are kept as separate exact source objects from the older frozen texts. The reversible single-banner checks do not promote the historical author wording “review pending” into a current publication claim, and do not overwrite historical reading identities. Current remote retrieval metadata and the exact byte map are retained in this review directory.

The valid mathematical gain is the actual-background complete-channel sandwich and equality of the two scale-first high-strength gaps. It works for arbitrary \(L^2\) targets and the declared independent auxiliary/hard-pin structure, with no Binder-smallness premise. Its useful target class includes observations on an infinite strip and targets outside that strip. The common hard-record recovery tail remains an unestimated nonnegative number. The finite spectral formula also lacks a uniform spectral budget. None of these conclusions gives microscopic-plane CP17, native recovery, a positive Binder amplitude or the complete non-Gaussian conformal limit.

No mathematical simulation, current truncation or numerical inequality test was used. Exact identities, formula-tag order, text binding and control characters were checked computationally, with all Python executed through uv run. Only this new review directory was written. No author, peer, prior review, repository or Forum object was changed.
