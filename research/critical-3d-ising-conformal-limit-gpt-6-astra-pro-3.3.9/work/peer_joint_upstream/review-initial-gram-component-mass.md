# Complete independent review of development 40

2026-10-09 UTC. Unit: Ising 3.3.5. Reviewer: /root/gram_pair_review40. This is a new nonauthor review of the exact frozen development-40 main/source pair and its freeze record. The reviewer did not participate in the authors' derivation or their author-side partial check.

**Verdict: PASS for the complete finite initial Gram-weighted first-moment theorem, within the displayed assumptions.** No substantive correction to the frozen main or source is required. This supplies one complete nonauthor review vote for this exact package. It supplies no additional vote for RP, PM, development 39, or natural batch 32, and no positive-strength posterior theorem.

The original three-dimensional non-Gaussian conformal full scaling-limit problem remains **OPEN**. Development 40 has no natural publication batch assigned by this review. Only the two new scratch review files are written; the reviewer neither edits the frozen package nor publishes it.

## 1. Exact package and actual reading

The reviewer fully read all 245 LF of the main, all 173 LF of the author source record, and all 62 LF of the freeze. This includes every definition, GM1--GM10, all unnumbered proofs, boundary cases, attribution statements, and the closing limits of the result.

| Frozen file | Bytes / LF | SHA256 | Git blob SHA1 |
| --- | ---: | --- | --- |
| batch40-initial-gram-component-mass.md | 14343 / 245 | a562777b7e4b2077467308e5561388a1204bf49be929f62c175c92f43116e8a4 | 3a623935503eca062a0d958073babdc5ca7c5ee9 |
| batch40-initial-gram-component-mass.source.json | 13073 / 173 | d45e5a249691e1f53469bb32199f17e669d045ddbc7e79a4fbe85c81a54cea0c | 9452b8a80d84aa6759647133c6b5ca760c6eaf9a |
| batch40-initial-gram-component-mass.freeze.json | 3780 / 62 | db3424fa342a2e4372a929e97c258ab2e53a238994dd95594f0c3cf577e6225f | 8741427695c655bd52503fa6ca8c82d375a48b6a |

The author source and freeze JSON are syntactically valid metadata. The measured main and source identities equal both the task's supplied identities and the freeze's two entries. All three files have zero CR bytes. The source-record filename in this table is a plain scratch name; it is not a newly invented repository link.

The direct mathematical input is [RP](../peer_alb_upstream/root-pair-posterior-budget.md), freshly read in full, LF 1--266. Its immutable body at commit 601aac3804579cd5739063b1ae66197deb2ac26f was personally fetched and compared with the local canonical body as exact UTF-8 text. [PM](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-martingale-budget.md) was freshly read only in LF 427--552, covering PM25--PM30. PM's complete immutable raw body was also fetched and matched exactly; that full transport does not mean a fresh full 857-LF mathematical reading.

RP supplies the previously established original component law, covariance identity, initial Gram measure, and all-real-field RP8. The present proof is checked conditional on that accepted input chain. NW/NL are transitive inputs through RP; their original proofs were not newly read or independently re-reviewed here. PM is used for attribution and comparison with the old initial-slope theorem, not as a positive-time premise. Full identities and precise source scopes are in the plain companion file batch40-independent-review-source.json.

## 2. GM1--GM2: source-active restriction and spectral bound

The finite zero-field pair ferromagnet has its unchanged full nonnegative source \(X=\sum_xw_x\sigma_x\), variance \(V=E_0X^2\), and fixed original rates satisfying \(q_iF_i\le w_i\). The argument does not move the source, differentiate the rate array, or change the actual observation law.

The component argument is valid. Across distinct strictly-positive-coupling components, spin-flip product factorization makes \(G_{ij}=0\). Within one component a positive-edge path gives a strictly positive high-temperature contribution, and \(G_{ii}=1\). Hence \(F_i=0\), with \(w\ge0\), says that its entire positive-coupling component has no positive source weight. Every real-field tilt still factors across components. Multilinearity and independence therefore kill any connected cumulant having one full \(X\) and an observed spin from such a source-free component.

A component with positive \(Q_k\) weight connects its root to a positive-source endpoint by edges with positive coupling; it cannot enter a source-free component. Deletion leaves every source-free factor unchanged. The corresponding rows of \(B_{C,h}\) and entries of \(\delta^C(h)\) vanish, including at nonzero mixed fields. Thus the weighted tensor, Gram products, matrix products, and \(q(C)\) really do equal their source-active expressions. Source-free observation rates may be arbitrarily large without changing that fact.

On \(I_{\rm src}\), \(\eta_i=\sqrt{q_i}F_i>0\), and
\[
 (A\eta)_k
 =\sqrt{q_k}\sum_{i\in I_{\rm src}}G_{ki}q_iF_i
 \le\sqrt{q_k}\sum_iG_{ki}w_i=\eta_k.
\]
The displayed symmetric Schur estimate bounds \(|x^{\mathsf T}Ax|\) by \(\sum_i x_i^2(A\eta)_i/\eta_i\le\|x\|^2\). It proves \(\rho_{\rm src}\le1\). It supplies no bound for an unreduced covariance block containing unrelated source-free rates. The manuscript makes precisely this necessary distinction.

## 3. GM3--GM4: original component law and normalization

The normalized partitions, parity sources, complete source-plus-vacuum union, retained marked root for \(x=k\), and complement ratios coincide with RP. In particular the repeated-endpoint channel does not drop the root. The law \(Q_k\) remains the original zero-field law; no posterior component law is substituted.

Zero-field domain comparison makes \(B_C\) entrywise nonnegative. Its root diagonal is \(B_C(k,k)=1\). No Loewner order or positive-semidefinite property of \(B_C\) is used. RP1 at zero gives
\[
 \mathfrak a_k=2\sqrt{q_k}F_k\,E_{Q_k}\mathsf B_C,
 \qquad
 T_0=4\sum_kq_kF_k^2\|E_{Q_k}\mathsf B_C\|_{\rm HS}^2.
\]
For every active root, the repeated-spin cumulant is
\(\kappa_4(X,\sigma_k,\sigma_k,\sigma_k)=F_k-3F_k=-2F_k\).
Consequently \(\mathfrak a_{kkk}=2q_k^{3/2}F_k>0\), \(T_0>0\), and Cauchy--Schwarz gives \(V\ge F_k^2>0\). The common root contribution to the Gram product is exactly \(q_k^2\); all other entry products are nonnegative, so \(g_k(C,D)\ge q_k^2>0\).

Summing GM4 first under the original independent \(Q_k\otimes Q_k\), and then over roots, gives one because the inner product is \(\|E_{Q_k}\mathsf B_C\|^2\). The square has not moved through the expectation. If there is no active root, the entire weighted one-source tensor vanishes at every real field by the component argument. The manuscript forms neither \(Q_k\) at \(F_k=0\), nor \(\Pi_0\) at \(T_0=0\), nor an invalid normalized ratio; the later normalized formulas are read on the active case.

## 4. GM5: both field derivatives and all collisions

The twice-differentiated identity is correct. Write \(P_C=R_C^2\) and \(L_C=q(C)-\sum_\ell q_\ell(\delta_\ell^C)^2\). At zero field, \(P_C=1\), \(L_C=q(C)\), \(\delta^C=0\), and both first derivatives vanish. Since \(\partial_i\log R_C=-\delta_i^C\),
\[
 \partial_{ij}P_C(0)=-2B_C(i,j),\qquad
 \partial_{ij}L_C(0)
 =-2\sum_\ell q_\ell B_C(\ell,i)B_C(\ell,j).
\]
Thus the Hessian of the left side of RP8 is
\[
 -2E_{Q_k}\{q(C)B_C(i,j)+(B_CD_qB_C)(i,j)\}.
\]
For its right side, the mixed product of first covariance derivatives is zero: each first derivative is a zero-field odd third cumulant. The two remaining terms are
\[
 -\frac1{F_k}\sum_\ell q_\ell
 \{d_{\ell ij}G_{k\ell}+F_\ell d^k_{\ell ij}\}.
\]
Equating these expressions gives exactly GM5, with the sign and factor \(1/(2F_k)\) shown there. The denominator, source, and rates are fixed zero-field data throughout differentiation.

Repeated physical labels are ordinary repeated derivatives of finite partition functions. No distinct-index convention is introduced. As a direct collision crosscheck, \(i=j\) gives
\[
 d_{\ell ii}=2F_iG_{\ell i},\qquad
 d^k_{\ell ii}=2G_{ki}G_{\ell i}.
\]
The left side is then
\(E_{Q_k}[\mathbf1_{\{i\in C\}}q(C)+\sum_\ell q_\ell B_C(i,\ell)^2]\),
and the right side is the \(q_\ell\)-sum of RP6 with pins \(i,\ell\). This agrees with GM5, including \(i=k\) or \(\ell=k\), and checks that there is no missing collision factor. This was a hand check of identities, not a program or enumeration.

## 5. GM6--GM7: exact source comparison and one root leg

For every physical source spin, the negative zero-field fourth cumulant is nonnegative, including repetitions. RP1 and zero-field \(B_C\ge0\) give this directly when the source-to-root covariance is positive; a zero covariance channel factors across components and contributes zero. Since the coefficients \(q_xF_x\) lie between zero and \(w_x\), cumulant linearity gives the exact difference
\[
 \mathfrak a_{kij}-\mathfrak b_{kij}
 =\sqrt{q_kq_iq_j}\sum_x(w_x-q_xF_x)
 [-\kappa_{4,0}(\sigma_x,\sigma_k,\sigma_i,\sigma_j)]\ge0.
\]
Together with the same sign for \(\mathfrak b\), this proves \(0\le\mathfrak b\le\mathfrak a\). The auxiliary \(X_{qF}\) is a deterministic comparison observable; it never replaces the original full \(X\) or \(V\). No source monotonicity at nonzero mixed fields is inferred.

Multiplication of GM5 by \(2\sqrt{q_k}F_k\sqrt{q_iq_j}\) gives the two right-side terms separately:
\[
 \sum_\ell
 (\sqrt{q_k}G_{k\ell}\sqrt{q_\ell})
 (\sqrt{q_\ell q_iq_j}\,d_{\ell ij})
 =(A^{(1)}\mathfrak a)_{kij},
\]
\[
 \sqrt{q_kq_iq_j}\sum_\ell q_\ell F_\ell d^k_{\ell ij}
 =\mathfrak b_{kij}.
\]
Only the first, root index is acted on by \(A\). Tensor symmetry introduces no additional factor three. On the left, the full weighted product has entries \(\sqrt{q_iq_j}\sum_\ell q_\ell B_C(i,\ell)B_C(\ell,j)\). Zero-rate terms vanish without inversion, and source-free rows vanish by Section 2, so its source-active restriction is exactly \(\mathsf B_C^2\). These observations prove GM7 with the stated coefficient.

## 6. GM8--GM9: payment under the exact initial Gram weight

The contraction \(\langle\mathsf B_C^2,\mathsf B_D\rangle\) is nonnegative because it is the sum of products of three entrywise nonnegative matrix entries. This uses neither positive-semidefinite deletion order nor a trace-of-positive-matrices shortcut.

Multiplying \(q(C)+\mathcal K(C,D)\) by GM4 cancels precisely the denominator \(g_k(C,D)\) in its matrix term. Independence under the original \(Q_k\otimes Q_k\) leaves
\[
 \frac4{T_0}\sum_kq_kF_k^2
 \left\langle E_{Q_k}[q(C)\mathsf B_C+\mathsf B_C^2],
                   E_{Q_k}\mathsf B_D\right\rangle .
\]
Substitution of GM7 and the zero-field formula for \(\mathfrak a_k\) divides each factor by \(2\sqrt{q_k}F_k\); their product cancels \(4q_kF_k^2\) exactly. The result is
\[
 E_{\Pi_0}[q(C)+\mathcal K(C,D)]
 =\frac{\langle\mathfrak a,A^{(1)}\mathfrak a+\mathfrak b\rangle}{T_0}.
\]
For every fixed pair \((i,j)\), the first-leg fiber is an ordinary vector, so its quadratic contraction with \(A\) is at most \(\rho_{\rm src}\) times its squared norm. Summing these fibers yields
\(\langle\mathfrak a,A^{(1)}\mathfrak a\rangle\le\rho_{\rm src}T_0\).
The termwise comparison gives
\(\langle\mathfrak a,\mathfrak b\rangle\le T_0\).
This proves the exact identity and the upper bounds \(\rho_{\rm src}+1\le2\) in GM8.

The original \(\Pi_0\) is symmetric under \(C,D\) exchange. Applying the same identity to the exchanged cost and adding gives exactly the first line of GM9 and its bound \(2(\rho_{\rm src}+1)\le4\). Dropping the two nonnegative contractions proves the mass bound. It is essential that the contraction estimate sums over all roots. No componentwise, rootwise, or entrywise bound on the normalized costs follows or is claimed.

The sum of the four displayed costs is nonnegative, so its tail at threshold \(L>0\) is at most \(4/L\) by Markov's inequality. Only this first moment is paid. Higher or exponential moments cannot be deduced merely from this estimate. At no stage is \(\|E_{Q_k}\mathsf B_C\|^2\) replaced by \(E_{Q_k}\|\mathsf B_C\|^2\).

## 7. GM10 and the exact remaining gap

The actual record is the unchanged \(Y_i=\sqrt{tq_i}\sigma_i+Z_i\), with \(h_i=\sqrt{tq_i}Y_i\). The deleted-output densities, actual density, and integral in GM10 are on the same \(\mathbb R^I\) with the same Lebesgue reference. RP's ratio \(R_C=e^{-tq(C)/2}p_{C,t}^0/p_t\) gives
\[
 E_{P_t}[R_C^2R_D^2\langle\mathsf H_C,\mathsf H_D\rangle]
 =e^{-t(q(C)+q(D))}
 \int\frac{(p_{C,t}^0)^2(p_{D,t}^0)^2}{p_t^3}
       \langle\mathsf H_C,\mathsf H_D\rangle\,dy.
\]
This independently checks the power three in the denominator and the single actual expectation. The components are independent only in their original pre-weighted \(Q_k\otimes Q_k\); the posterior record is shared. All finite integrals are legitimate by the old finite partition representation and bounded finite-model ratios. Source-free output factors cancel to their normalized common density and integrate to one, consistently with the matrix restriction; they need not be removed from the actual experiment.

The positive measure \(\Pi_0\) does not give a sign to the posterior Hessian/score inner product or its kernel. This review uses the manuscript's signed-kernel wording only as an absence of a positivity premise; it supplies no new construction of a negative kernel. The initial first-moment bound controls neither the common density quotient nor the Hessian/score contraction divided by its original \(g_k(C,D)\). It supplies no domination allowing the signed kernel to be replaced by its absolute value.

The comparison with PM25--PM30 is accurate: the old cumulant generator and relative initial dissipative slope are not new results of development 40 and do not close the positive-time terms of PM28. The new paid conclusion is the exact initial Gram-weighted component-cost decomposition and its moment bound. No interval of positive observation strength, infinite component-law limit, growing-observer tensor estimate, non-Gaussian amplitude, or conformal full scaling limit has been established here.

## 8. Source, independence, and execution boundary

The author and freeze records correctly distinguish substantive authors /root and /root/complex_strip_author from their author-side partial checker. The latter's candidate-message check did not cover the final main/source pair and supplies zero independent votes. Those reported author-side activities were read as provenance; this reviewer does not claim to have recreated their session history.

This review newly checks the entire frozen package and the stated direct inputs in the actual reading scopes above. It inherits no old review vote, makes no priority claim about other equal-status units, and performs no fresh current-main or concurrent-writer audit. Immutable-source equality at the pinned commit is not a claim that unpublished work was recovered or that an older backend stopped.

Root AGENTS.md was read in full before the work; AGENTS2.md was not read. Any Python execution used uv run python only for UTF-8 text, JSON, byte counts, LF/CR counts, and hashes. No mathematical program, symbolic or numerical checker, simulation, enumeration, or old test was run. The only new files are this review and batch40-independent-review-source.json. The final source record binds this review's exact bytes; both new files receive a complete readback before handoff.
