# Complete nonauthor review of AE: the actual even posterior and quadratic linear prediction

Ising 3.3.3. Reviewer: new_unit_intake. Date: 2026-10-09 UTC. **Verdict: PASS. Mandatory mathematical corrections: 0. Mandatory scope, normalization, limit or attribution corrections: 0.**

This is one complete independent review of AE1–27 and every unnumbered argument in the frozen AE-v1 manuscript. The accepted result describes the original raw even posterior by a centered quadratic of its actual optimal linear predictor, uniformly over all finite strengths in the complete bulk experiment. The conditional quotient projection is retained. Neither vanishing raw even information nor general WA0 nor the original non-Gaussian conformal-limit goal is proved.

## 1. Reviewed object, independence and reading

The main `all-strength-even-quadratic-prediction.md` is 18,373 bytes / 273 LF / 0 CR, SHA256 `d4d13349a6a5b51f2ac2a12702a672446cd151fa2db4f7cd2aa6cee8341b06be`, Git blob `a04e9632cebdb79ef0a0a40aebec0cf744fced4e`. Its freeze is 7,628 bytes / 239 LF, SHA256 `36c05a2ab0a3fa3b2f12f6e198460c3b0380e094e707735e1bbc1e2cbc3320d5`, blob `05941f3ab70207e17ab3f3c3f9a6cc35fe7742fa`. All 28 bound objects and the freeze were checked; all 29 original files are copied unchanged in `author-packet/`.

Foundation_audit is the sole new AE author. Root assigned the question, source locations and review risks; transport supplied a bounded existing-source overlap notice. Neither supplied an AE proof step according to the recorded chronology. Root's complete reception of the main is not this review and supplies no additional independent vote. I prepared old sources before AE froze, received no candidate derivation in that preparation, and first read the new proof after its freeze. I supplied no construction or repair. My earlier GP/MQ/PTA/PB/BQ/CP/HC and SD authorships, and earlier NCS/UG and other review roles, remain separate; none gives an extra vote on an ancestor or makes me an AE author.

The separately frozen source preparation has 21 files / 20 bound objects and is preserved byte for byte under `source-preparation/`. It contains my fresh complete reads of AH257/review189, UT296/review356, PAT262/review289, RG232/review163 and PAI206: 2,250 distinct source LF before AE. All nine matching author-packet source copies agree exactly. The earlier mistaken estimate of 164 LF for the RG review was already corrected to its actual 163 in that preparation; it is not carried into this total.

After freeze I freshly read the full AE273, request16, author ledger15, source ledger354 and freeze239. Additional fresh complete source reads are BS217/review144, EGC295/review95 and PQC224/review87, totaling 1,062 LF. I selected RH main LF1–125 and RH review LF1–90 for their exact DSS and signed-direction interface, 215 LF; the remaining RH bodies are not claimed freshly read. WS210 and review104 retain my earlier complete readings at these same identities and are newly byte-matched to the old SD source copies. Total fresh source reading across preparation and this review is 3,312 complete LF plus 215 selected LF; retained WS reading is separately 314 LF. The candidate and administrative JSON are not added to source totals. A later bounded text search had truncated output and contributes no additional reading scope.

The original DSS paper was not reopened in this AE task. I use its finite arbitrary-field statement as explicitly adopted and reconstructed in RH6–7 and in the selected RH review, whose own earlier primary reading is clearly that reviewer's history. Similarly the deeper current/SQ and tensor ancestry behind the completely read UT/AH/PAT inputs is not represented as a new review here. Exact source copies, canonical/acquisition mappings and retained-read distinctions accompany this report. No mathematical program or received helper was run.

## 2. Original experiment and actual linear predictor: AE1–6

The source remains the whole summable Gaussian (w_R), with (X=\sum w\sigma), (V=EX^2>0), (F=Gw), and original (\lambda=F_0). WS gives (w_x\lambda\le F_x\le\lambda) in the genuine translation-invariant infinite free state. Summation yields (\lambda W_2\le V\le\lambda W). The ratio (W/W_2) is uniformly bounded for real (R\ge1), so (1\le\ell_R=\lambda W/V\le\ell_*). This is not a new SQ exponent or a finite-box radiality assumption.

For (S_x=\sqrt{w_x/\lambda}\sigma_x) and (u_x=\sqrt{\lambda w_x}), (X=u\cdot S), (K=\operatorname{Cov}(S)), (Ku=\sqrt\nu F\le u) and (V=u^TKu). Weighted Schur with (\sqrt\nu) gives (0\preceq K\preceq I). Both (u\) and (d=Ku) are in (\ell^2). The covariance of actual outputs is (I+tK), whereas their covariance vector with (X) is (\sqrt t,d). Solving this coercive normal equation gives exactly AE5. In particular
\[
 E\mathcal L_t^2=t,d^T(I+tK)^{-1}d=E[X\mathcal L_t],
 \qquad E|X-\mathcal L_t|^2=V-p_t.
\]
The inverse is that of (I+tK), never of (K); zero eigenvalues cause no exception. This is a projection in the actual spin/Gaussian law, not a covariance-matched Gaussian replacement of the spins. Its closed linear space is contained in the full posterior space, hence (0\le p_t\le P_t\le V).

UT5 already gives (n_R=\sup_{t<\infty}E|\mu_t-\mathcal L_t|^2/V\to0) for this target and complete bulk on its declared SQ branch with original (\delta_R\to0). AH18 already gives (h_R=\sup_{t<\infty}\operatorname{Var}(H_t)/V^2\to0) on that same branch. Both were read as actual theorems with their limits, not inferred from their review verdicts. AE correctly credits them and does not select an unrelated sequence, assume branch existence, or promote the all-real fixed-radius calibration to all-real asymptotic convergence.

## 3. Signed-direction subGaussian bounds at every finite strength: AE10–13

In a finite pair-ferromagnet the adopted DSS statement, together with FKG, is entrywise (0\le\operatorname{Cov}_h(\sigma_i,\sigma_j)\le G_{ij}) for arbitrary real fields. For a signed vector (a), this implies
\[
 \operatorname{Var}_h(a\cdot S)\le |a|^TK|a|\le\|a\|^2.
\]
For the nonnegative source it gives (\operatorname{Var}_hX\le V). Integrate the log-MGF's second derivative along the further real field corresponding to the target, with its value and first derivative zero at the original zero-field law. The resulting centered MGF bounds are AE11 for both positive and negative scalar parameters. One does not differentiate a covariance inequality or assert the false Loewner comparison (\operatorname{Cov}_h(S)\preceq K).

For finite target support these inequalities pass through genuine finite free boxes with the appropriate original zero-field covariance, then local tilts. Restore the positive full source by deterministic summable tails. At fixed final (R), any (a\in\ell^2) has physical coefficients in (\ell^1), since (\sum_x|a_x|\sqrt{\nu_x}\le\|a\|\sqrt{\sum\nu_x}<\infty). Thus its signal sum and the MGF truncations are uniformly bounded at that fixed radius. AE11 extends by bounded convergence. The argument does not need an unproved infinite-field posterior construction.

Conditional Jensen makes the actual (\mu_t\) centered subGaussian with proxy (V). The signal and noise terms in (\mathcal L_t=t b_t\cdot S+\sqrt t b_t\cdot N) are independent, giving proxy (t(t+1)\|b_t\|^2). Spectral calculus for (K\) gives
\[
 t(t+1)\|b_t\|^2
 =\int\frac{t(t+1)k^2}{(1+tk)^2}\,d\langle u,E_k u\rangle
 \le\|u\|^2=\lambda W\le\ell_*V.
\]
The scalar inequality follows because ((1+tk)^2-t(t+1)k^2=1+tk(2-k)\ge1) for (k\in[0,1]). This bound uses the complete-bulk source vector (d=Ku) and is uniform over all finite (t\ge0). It would not follow for an arbitrary partial-observer coefficient from its norm alone. The Gaussian series is an (L^2) series with deterministic (\ell^2) coefficients, not a sample of white noise in (\ell^2).

Integrating the subGaussian tails proves AE13 with constants independent of (R\ge1) and (t<\infty). The fourth and sixth moments needed below are paid in the original physical law. No moment is transferred from a reference output by total variation.

## 4. Actual centering and the squared error: AE7–8, AE14

The identity (Q_t=\mu_t^2+H_t), together with (EH_t=-P_t), gives exactly AE7. In particular the nonzero centered mean-square term (\mu_t^2-P_t) is retained; a centered-Hessian theorem alone would not remove it.

Let (e=\mu-\mathcal L) and (A=|\mu|+|\mathcal L|). Cauchy–Schwarz applied to (|e|) and (|e|(\mu+\mathcal L)^2) gives
\[
 E e^2(\mu+\mathcal L)^2
 \le(Ee^2)^{1/2}\{Ee^2(\mu+\mathcal L)^4\}^{1/2}
 \le(Ee^2)^{1/2}(EA^6)^{1/2}
 \le C_{\ell_*}V^2\sqrt{n_R}.
\]
This verifies the power (\sqrt{n_R}) and both powers of (V) in AE14. It does not factor dependent quantities from the same replica. Centering is an (L^2) orthogonal contraction, so the same squared-error bound holds for the difference of the two centered squares. Adding (H_t+P_t) and using the two-term squared inequality yields (a_R\le2h_R+C_{\ell_*}\sqrt{n_R}), uniformly in all finite (t). The extra sixth-moment payment is substantive; odd (L^2) convergence alone would not justify this conclusion.

## 5. Compact-strength fourth cumulants: AE15–20

PAT20 owns the finite geometric resolvent polynomial. Its exact remainder is ([t(1-x)/(1+t)]^{n+1}/(1+tx)), so AE16 holds uniformly over (0\le t\le T) and (x\in[0,1]). Since (K^2\preceq K), \(\|Ku\|^2\le V\); spectral approximation therefore gives AE17 with (T r_T^{n+1}\sqrt V).

Entrywise positivity supplies (|(I-K)^jKu|\le(I+K)^jKu\). Induction from (Ku\le u) gives (K^m u\le u) for positive integers (m), so the right side is at most (2^j u). Multiplying by the physical factor (\sqrt\nu), using (\sqrt\nu,u=w), and bounding the geometric coefficients by one gives (B_{n,T}=T(2^{n+1}-1)) in AE18. This is a fixed-degree envelope; it is not a bound with a degree already growing with scale or a global envelope for the exact resolvent at unbounded strength.

For four distinct physical labels the adopted zero-field Lebowitz sign is the old ferromagnetic input. Repeated labels are valid as well: (\kappa(\sigma_i,\sigma_i,\sigma_j,\sigma_k)=-2G_{ij}G_{ik}), the two-pair case is (-2G_{ij}^2), the triple case is (-2G_{ij}), and the all-identical case is (-2). These formulas include overlaps among the residual labels. Thus the entire negative kernel is entrywise nonnegative. Absolute summability of the envelope permits its full fourfold sum. Taking the absolute value of the signed coefficient product before summing proves AE19:
\[
 |\kappa_4(v_{n,t}\cdot S)|\le B_{n,T}^4[-\kappa_4(X)]
 =2B_{n,T}^4\delta_R V^2.
\]
No sign for an arbitrary signed target's cumulant or arbitrary-field fourth cumulant is assumed.

The comparison variable uses the same actual spin field and exactly the unchanged Gaussian noise coefficient (\sqrt t b_t). The independent Gaussian term has zero fourth cumulant. The difference of the two predictors is only a spin linear form with coefficient norm bounded in AE17; AE11 controls its (L^4) norm by (C T r_T^{n+1}\sqrt V). The actual predictor has a uniform (L^4) bound from AE12, and the approximate one has a bound (C_{T,\ell_*}\sqrt V) uniform in (n) by this difference estimate. One does not bound this latter norm using the exponentially growing (B_{n,T}).

Factorization of the fourth powers and Hölder bound their moment difference by (C_{T,\ell_*}r_T^{n+1}V^2). Factoring the squared second moments gives the same bound for the variance-product part of the cumulant. This proves AE20. For each fixed (T,n) the first term tends to zero on the original branch; then (n\to\infty). This proves compact-strength uniform convergence without claiming an algebraic defect rate or exchanging a growing degree with the scale limit.

## 6. Complete-bulk large-strength tail and energy: AE21–23, AE9

At each fixed (R,t>0), (t^{-1/2}u\cdot Z_t=X+t^{-1/2}u\cdot N) is an actual (L^2) linear estimator using the entire bulk record. Its error is (\|u\|^2/t=\lambda W/t). Optimal linear projection gives AE21 without any invertibility of (K). This is the old UT full-bulk MMSE tail, not a new partial-window recovery theorem.

For (A=X) and (B=\mathcal L_t), use (|A^4-B^4|\le|A-B|(|A|+|B|)^3), the paid sixth moments and AE21. Cauchy–Schwarz gives the (C t^{-1/2}V^2) bound for fourth-moment difference. Also (0\le p_t\le V) gives (|p_t^2-V^2|\le2V(V-p_t)\le2\ell_*V^2/t). Together with the exact original (\kappa_4(X)=-2\delta_RV^2), this proves AE22 with the displayed (T^{-1/2}+T^{-1}) tail. No quantitative decay of \(\delta_R\) beyond convergence is needed.

For any fixed (T), first use the compact result just proved (whose (n\)-limit is after the scale limit). The tail has limsup at most (C_{\ell_*}(T^{-1/2}+T^{-1})). Letting (T\to\infty) proves AE15. The logic is a supremum of deterministic moment errors, not a pathwise maximal inequality or a construction at (t=\infty).

Since \(\operatorname{Var}(\mathcal L_t^2)=2p_t^2+\kappa_4(\mathcal L_t)\), energy calibration follows by comparing the two centered random variables. The actual projection bound (EQ_t^2\le\operatorname{Var}(X^2)=2(1-\delta_R)V^2\le2V^2) and AE13 bound both normalized (L^2) norms. Hence their squared-norm difference is at most (C_{\ell_*}\sqrt{a_R}). Adding (c_R) proves AE23 and AE9 with the correct centering and normalization.

The fixed-radius strong-observation statement is consistent with the proof. AE21 forces (p_t/V\to1), and the actual full record eventually identifies the bounded summable source in (L^2); its square is identified as well, or the already adopted AH20 supplies this completion. Thus (EQ_t^2/V^2\to2-2\delta_R) at fixed (R). AE9 is an approximation to a typically nonzero energy. It cannot be read as an even-information vanishing theorem.

## 7. The genuine quotient, not a replacement prior: AE24–27

The two original spin/noise replicas are independent before observation. PAI3–4's local symmetry shows that the kernel of both magnitudes and the product sign depends on the two latent spins only through their physical overlap. Conditional noise independence then gives this property for each finite coordinate record; consistency gives the countable version. The original overlap prior need not be product across sites. A source-independent garbling uses extra randomness independent of the spin/noise sample conditional on the retained record, so the same source property persists.

On this actual joint space, conditioning (X^2) on both raw records leaves (E[X^2\mid Z_t]) by replica independence. Conditioning (XX') on both records gives (\mu_t\mu'_t). The allocation-only kernel makes the corresponding original source insertions equal to (m) and (d) after projection to the quotient. These facts prove both towers in AE25, including their factors (1/V). For a randomized garbling the tower is applied on the space enlarged by its independent random seed. Merely specifying an arbitrary raw-output disintegration given allocation would not have proved these identities.

True conditional-expectation contraction applies to AE8 and gives AE26 with exactly the same (a_R). It leaves (E[(\mathcal L_t^2-p_t)/V\mid O_t]) as an actual conditional quadratic. For AE27 expand \(\mu\mu'-\mathcal L\mathcal L'=(\mu-\mathcal L)\mu'+\mathcal L(\mu'-\mathcal L')\); independent replicas and \(\|\mu\|_2,\|\mathcal L\|_2\le\sqrt V\) give normalized (L^2) error at most (2\sqrt{n_R}), then contract. This odd consequence is already UT's product interface and is correctly not the new main theorem.

There is no factorization after conditioning on the quotient: common orientations can remain correlated, and off-diagonal quadratic terms cannot be discarded. AE proves no additional small-time power, no WA spatial coefficient, and no upper bound tending to zero for this conditional quadratic. The sign-only experiment is a permitted coarsening but inherits only this projection statement. BS19 already pays a different, fixed-profile BSC even budget with a precise window coefficient and an actual stronger-denominator argument; AE does not replace or extend it to arbitrary normalized profiles.

## 8. Completion, uniformity, overlap and final decision

All constructions are at a fixed final real radius in the original infinite free state. Finite free-box passage is used for finitely supported fields and source restrictions; deterministic source tails restore the full original normalization. Finite observer projections converge strongly in (L^2) on exhaustion. The coercivity (I+tK\succeq I), strong convergence of the restricted covariance operators and source vectors, and their bounded inverse norms identify AE5 on the complete observer. Gaussian series are (L^2) series, and their spin partners have the fixed-radius summable coefficient control already checked. Neither an infinite-dimensional filtering SDE nor a formal white-noise density is introduced.

UT and AH are applied only after their fixed-radius completions. New moment and cumulant estimates concern the resulting well-defined variables. At (t=0) all relevant centered predictors, (Q) and (H), vanish; no division by zero is used. Arbitrarily large finite deterministic (t_R) is covered by the common bound, whereas adaptive data-selected strength, expectation of a time supremum, a channel at (t=\infty), and arbitrary partial-window all-strength convergence are not. The all-real bounds AE3 and AE13 do not alter the inherited SQ quantifier.

The full EGC/PQC bodies and complete existing reviews were read for bounded overlap, not re-reviewed as new independent theorems. EGC proves an actual Gaussian versus independent erasure energy comparison with the same independent native geometry; PQC dominates entire adaptive plane transcripts under a substantive full-spin predictable intensity ceiling and pays a particular growing dose. Neither supplies AE's centered quadratic random-variable approximation or removes its conditional quotient projection. Conversely AE pays no such ceiling for a general NS history. The direct fixed-profile BS19 budget, UT's all-strength odd result, AH's centered-Hessian result, PAT's polynomial/envelope construction and PAI's source-preserving quotient retain their original ownership and scopes. No repository-wide priority assertion is supported or made.

**Final PASS, with zero mandatory revisions.** Accept AE1–27 and the unnumbered conclusions precisely for the original complete-bulk Gaussian experiment, full original source, true output law and stipulated same-SQ Binder-smallness branch. Mathematical program executions, numerical scans, integrations and checker replays: **0**. Byte hashing, JSON parsing, source equality and immutable acquisition-string checks are provenance operations. The author package, prior preparation and all older units/freezes remain unchanged. This packet adds one complete nonauthor AE review and zero ancestor review votes. Positive non-Gaussian amplitude, general allocation even control, unweighted native-history payment and the original conformal-limit goal remain open.
