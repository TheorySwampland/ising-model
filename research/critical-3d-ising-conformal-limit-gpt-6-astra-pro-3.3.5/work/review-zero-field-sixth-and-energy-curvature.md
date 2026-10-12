# Independent review of the zero-field sixth tensor and initial energy curvature

Review date: 2026-10-12 UTC. Research unit: Ising 3.3.5.

Reviewer: /root/review_sixth_curvature. The reviewer did not author the candidate, supply any of its mathematical edits, or participate in its derivation. The candidate's recorded author is /root/survey_geometric; /root froze the completed scratch derivation without editing its mathematics. This review is an independent proof audit, not an assertion of an independent discovery of the result.

## 1. Verdict and the exact object reviewed

**Accept Z1–Z19 and section 8 without a required mathematical correction, within their stated finite-model and zero-time scope.** The sixth-tensor estimate avoids a covariance trace through its second choice of a coupled pair. The filtering calculation retains the actual observation law and all product-rule terms. The constants \(64\) and \(148\) at \(\alpha=\rho=1\) are attained by the one-spin example.

The reviewed candidate is zero-field-sixth-and-energy-curvature.md, frozen in survey_geometric/:

- SHA-256: 20c5131eaf411649f2493b7d18cba01866eadbe2361fac8391fa58f6844c7f08.
- Length: 14,434 bytes, with 348 LF bytes.
- Recorded freeze: 2026-10-12T06:40:30.103918+00:00.

The entire candidate, including all nineteen labelled displays, the source discussion, the sharpness example, the limitations, and the nonnegative source-family extension, was read. The hash and length were verified before the audit. The frozen body was not edited. A post-review verification is recorded at the end of this file.

The result is a finite, zero-field theorem conditional on the explicitly cited published zero-field sign and coupling-monotonicity theorems. This review checked those theorem statements at their primary source and checked their use in the new argument. It did not independently reprove the complete published CJN combinatorial theorem. No dimension-independent positive-time Taylor remainder, complete-observation derivative passage, relative posterior budget on a common positive interval, or conformal scaling limit follows from this audit.

## 2. Source verification and reading scope

The repository's root AGENTS.md was read. AGENTS2.md was not read. No repository file or other unit was modified.

### Primary external source

The reviewer personally opened Camia, Jiang and Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), and read the model and definitions together with equation (6) and Theorem 1, especially rendered lines 41–70. Equation (6) is the stated alternating even-Ursell sign for arbitrary physical labels. Theorem 1 explicitly permits repeated labels and applies to finite zero-field Ising models with nonnegative pair couplings. Its \(k=2\) instance has the sign \(\partial_{J_{uv}}\kappa_4\le0\) used in the candidate. No nonzero-field extension is assumed.

For an absent distinct pair, adding that edge at coupling zero preserves the model class; the one-sided derivative at zero is legitimate, and all finite correlations are analytic in the coupling. For equal physical endpoints, the theorem about graph edges is unnecessary: differentiating a constant \(\sigma_u^2=1\) interaction gives zero and the labelled-derivative identity yields equality.

The independent-spin sentence in the article's Remark 1 is not used. It cannot literally apply to arbitrary repeated labels: \(\kappa_4(\sigma,\sigma,\sigma,\sigma)=-2\) and \(\kappa_6(\sigma,\sigma,\sigma,\sigma,\sigma,\sigma)=16\) at zero coupling. The sign statement and Theorem 1 are the premises used here, not that sentence or any claimed proof inferred from it.

### Cached own-unit sources

The following are exact identities of the bytes available to and inspected by this reviewer. The full file hashes establish provenance; the scope column records which parts were actually read, and must not be read as a full-file re-audit.

| Cached source | Actual local Git blob | Actual reading scope |
|---|---|---|
| work/posterior-martingale-budget.md | 139be4750b13cf02d13a017b5524f98f3ec6aa34 | Lines 430–550: PM25–PM30 and the associated finite differentiation and scope discussion. |
| work/gram-component-second-moment.md | 62d40b0fb9e688a1088861c6a9c3a39023459ce7 | Lines 200–240: end of HM8, section 6, HM9, fixed-matching fourth estimate, and the following trace identities. |
| work/root-pair-posterior-budget.md | 27a05bdaafafd6ee72c9e401e6d8c465f30edc1a | Lines 1–98: complete-component law and the covariance identity, RP1–RP3, and beginning of the actual-output definition. |

The local cache has one additional terminal LF compared with the remote identities supplied in the parent task. Removing exactly one terminal LF in memory gives, respectively,

| Source | Git blob after that one-LF removal |
|---|---|
| PM | ac18ce1658750fbb4e1071f61c1de743b9381451 |
| HM | e49e6d0194262ef4b723a353cd68af2b90aeeeb9 |
| RP | 016dbf0d0bddadbda6910aa0f24852657732f497 |

This reviewer calculated both versions of the hashes and did not relabel the local bytes as a freshly fetched remote blob. The parent retrieval manifest supplies the remote snapshot identity. No mathematical content is changed by the terminal LF difference.

The covariance/Hessian representation underlying the fixed-matching bound is an existing own-unit premise. Its displayed differentiation and its implication for the fourth bound were checked here; the ancestry of the underlying current component law was not re-audited beyond the stated RP reading scope. The remainder of this review also reconstructs the finite filtering identities needed at zero, so it does not rely on an uninspected statement about a missing higher-cumulant trace.

## 3. Hypotheses, repeated occurrences, and degenerate cases

Use a finite zero-field pair ferromagnet, a nonnegative spin source \(X=\sum_xw_x\sigma_x\), and the original nonnegative observation rates \(q_i\). As in the candidate,

\[
F_i=E[X\sigma_i],\quad s_i=\sqrt{q_i}\sigma_i,\quad
f_i=E[Xs_i],\quad A_{ij}=E[s_is_j],\quad
q_iF_i\le\alpha w_i,\quad \rho=\|A\|_{\rm op}.
\]

Here \(\alpha\) is the nonnegative adaptation constant. The argument uses the positive-semidefinite covariance matrix \(A\), its entrywise nonnegativity, and the fourth/sixth zero-field signs. It makes no positive-semidefinite assertion about a deletion difference and no pointwise sign assertion for posterior fourth cumulants at arbitrary fields.

All tensor sums are over ordered observation occurrences. Equal physical labels remain separately differentiated occurrences. This matters in the eight terms of Z8, the six covariance terms of Z9, and the three pair-versus-pair terms of the filtering drift. There is no exclusion of any diagonal.

Zero observation rates multiply the relevant rows and tensor slots by zero. Nothing in the proof divides by \(q_i\), \(F_i\), \(\rho\), or \(T_0\). Hence zero rates, a zero source, \(T_0=0\), and \(\alpha=0\) do not require an omitted limiting argument. Source-free independent graph components can be removed from the observation: their posterior factors remain independent of every source component, and each mixed source cumulant containing one of their variables vanishes. Retaining them instead also leaves the statements valid, with a possibly less useful \(\rho\).

## 4. Audit of the sixth-tensor estimate

Write \(a=-\kappa_4(X,s,s,s)\), \(P=-\kappa_4(s,s,s,s)\), \(B=\kappa_6(X,s,s,s,s,s)\). Their entries are nonnegative by zero-field signs and multilinearity with nonnegative coefficients.

### Adapted source contraction: Z6–Z7

The inequalities do use the original source coefficients. In detail,

\[
(Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j
\le\alpha\sqrt{q_i}\sum_jG_{ij}w_j=\alpha f_i.
\]

Also \(b=P\mathbin{\lrcorner}f\) is the negative fourth tensor with source \(\sum_iq_iF_i\sigma_i\). Thus \(0\le b\le\alpha a\), and positivity of \(P\) gives \(0\le b_2=P\mathbin{\lrcorner}(Af)\le\alpha b\le\alpha^2a\). This proves the two estimates in Z7 without adapting any different source or altering the observation experiment.

### Labelled coupling derivative: Z8–Z10

Let \(K\) be the finite log partition function, allowing independently labelled auxiliary source directions. The identity

\[
\partial_{J_{uv}}K=\partial_u\partial_vK+
(\partial_uK)(\partial_vK)
\]

and four auxiliary derivatives at zero leave exactly the \(1+3\) and \(3+1\) allocations in the product. All other allocations contain a zero odd cumulant. This reconstructs Z8 with coefficient one for each of the eight labelled terms. If \(u=v\), it is the differentiated identity \(K_{uu}+K_u^2=1\), so its left side is zero as required.

Choosing the two observed occurrences \(a,b\) and applying the nonpositive fourth coupling derivative gives two \(fP\) terms and six \(Aa\) terms, exactly Z9. Choosing a source occurrence and \(a\), after expanding \(X\), gives four \(fP\) terms and four \(Aa\) terms, exactly Z10. In the first terms, summing the source occurrence reconstructs \(f_r\); in the second terms it reconstructs the same source tensor \(a\). The two inequalities therefore refer to the same \(B\) and to the same full source. No source replacement has occurred.

### Second selection of a coupled pair: Z11–Z15

Multiplication of Z9 by nonnegative \(B\) and summation is legitimate. Its two \(fP\) terms become \(2I_f\); its six covariance terms become \(6I_A\), by the five observed-slot symmetries. For \(I_f\), multiply Z10 by \(f_aP_{bcde}\). As a representative of each type,

\[
\sum_{abcde} f_af_bP_{bcde}P_{acde}
=\sum_{cde}b_{cde}^2,
\]

\[
\sum_{abcde} f_aP_{bcde}A_{ab}a_{cde}
=\sum_{cde}a_{cde}\sum_b(Af)_bP_{bcde}
=\langle a,b_2\rangle.
\]

There are four terms of each kind. Hence \(I_f\le4\|b\|^2+4\langle a,b_2\rangle\).

For \(I_A\), its prefactor is \(A_{ab}a_{cde}\). Applying Z9 again **with that same pair \(a,b\)** is valid pointwise. Its first two terms each produce \(\langle a,b_2\rangle\). Each of the other six terms has one covariance edge sharing an endpoint with the prefactor. For example,

\[
\sum_{abcde}A_{ab}A_{ac}a_{cde}a_{bde}
=\sum_{bcde}(A^2)_{bc}a_{cde}a_{bde}=H_A.
\]

Thus \(I_A\le2\langle a,b_2\rangle+6H_A\). The matrix \(A^2\) acts on a retained tensor leg, and \(H_A\le\rho^2\|a\|^2\). No term of the form \(\sum_{ab}A_{ab}^2\) separates from the source tensor. This is the specific reason a dimension-dependent covariance trace is absent; replacing this second selected-pair inequality by an arbitrary symmetric bound would lose that reason.

Combining the counts proves exactly

\[
\|B\|^2\le8\|b\|^2+20\langle a,b_2\rangle+36H_A
\le(28\alpha^2+36\rho^2)T_0.
\]

This verifies both the sharper Z15 and the stated Z3, including repeated labels and nonnegative linear sources.

## 5. Audit of the actual filtering curvature

### Generator and differentiability

For this Ising observation, \(\sum_i s_i^2=\sum_iq_i\) is deterministic. Bayes' formula for the full record \(O(t)\) therefore leaves the posterior field \(\sqrt q\,O(t)\); its extra time factor cancels in the normalized posterior. Consequently, in the coordinates \(z=O\), the posterior functions have no additional explicit time dependence. The observation innovation gives

\[
L=\tfrac12\Delta_z+m_s(z)\cdot\nabla_z.
\]

This is the generator of the actual output law, not the centered Gaussian reference generator. At zero field \(m_s=0\), but its derivatives cannot be dropped when applying \(L\) again. The cumulant flow used below includes them automatically.

For a fixed finite graph and rates, all needed conditional spin cumulants and fixed finite-order derivatives are globally bounded. Applying the generator and its product rule is therefore justified at zero, and the first two right derivatives of the averaged energy are \(L\|U\|^2(0)\) and \(L^2\|U\|^2(0)\). This finite justification supplies no uniform Taylor radius as the model changes.

### Reconstructing Z16

The exact normalized cumulant flow gives \(Lr=-Cr\) and \(LC=-C^2\). At zero these are \(-Af\) and \(-A^2\). The fourth drift at zero gives \(LU=b+Sa=d\).

Both \(r\) and \(K\) are even functions of the full field, so their first derivatives vanish at zero. There is no gradient cross term in \(L(r\mathbin{\lrcorner}K)(0)\). The \(Lr\) contribution is \(b_2\). Of the four covariance legs in \(LK\), the three external ones give \(Sb\), while the contracted leg gives the other \(b_2\). Thus

\[
L(r\mathbin{\lrcorner}K)(0)=Sb+2b_2,
\]

with the sign and factor in Z16.

### Product-rule accounting for Z17–Z18

At zero \(U=-a\), \(K=-P\), and \(W=\Theta=T=0\). The energy identity Z17 follows directly by multiplying the exact fourth-cumulant drift by \(2U\) and adding the fifth-tensor quadratic variation. Its covariance coefficient is \(-2S_C\), equivalently three copies of the \(-2\) leg term. Its three symmetric pair-versus-pair terms give the coefficient \(-6\).

For its second generator application, the contributions before collecting terms are as follows.

| Term of Z17 | Its generator at zero |
|---|---|
| \(\|W\|^2\) | \(\|B\|^2\), since \(W(0)=0\) and \(\nabla W(0)=B\). |
| \(-2\langle U,S_CU\rangle\) | \(4\langle d,Sa\rangle+2\langle a,S_2a\rangle\). |
| \(-2\langle U,r\mathbin{\lrcorner}K\rangle\) | \(2\langle d,b\rangle+2\langle a,Sb\rangle+4\langle a,b_2\rangle\). |
| \(-6\sum U\Theta T\) | \(6H\), where \(H=\sum a_{ijk}a_{ilm}P_{jklm}\). |

The first three rows use vanishing gradients of even factors. In the last row, the two odd factors themselves vanish, but their gradient product does not: \(\partial_m\Theta_{il}=-a_{ilm}\) and \(\partial_mT_{jkl}=-P_{jklm}\). Since the product rule for \(L=\frac12\Delta+m\cdot\nabla\) has cross term \(\nabla F\cdot\nabla G\), this contributes exactly \(6H\), with no additional factor two.

Using \(d=b+Sa\), self-adjointness of \(S\), and the displayed signs gives precisely Z18:

\[
E_4''(0)=\|B\|^2+4\|Sa\|^2+8\langle b,Sa\rangle
+2\|b\|^2+2\langle a,S_2a\rangle+4\langle a,b_2\rangle+6H.
\]

Every term is nonnegative. In particular, the mixed term is nonnegative because \(a,b,A\) are entrywise nonnegative. This verifies the curvature's lower sign; no sign of a positive-field tensor has been assumed.

### The fixed matching in Z19 and the final constants

The existing root-component covariance formula gives \(P_{jklm}\le2A_{jl}A_{km}\) for this chosen matching. Its zero-field deletion difference is entrywise between zero and the full covariance. The formula retains the complete root component. Its unnormalized channel handles a vanishing matched covariance, and its labelled differentiation handles all repetitions.

Consequently

\[
H\le2\sum_{ijklm}a_{ijk}a_{ilm}A_{jl}A_{km}
\le2\rho^2T_0.
\]

For each \(i\), the middle expression is the quadratic form of \(A\otimes A\) on the matrix of entries \(a_{ijk}\). Its operator norm is \(\rho^2\). It is a two-leg bound, with no covariance trace and no assumed operator order for deletion covariances.

The contributions excluding \(\|B\|^2\) are bounded respectively by

\[
36\rho^2T_0,\quad24\alpha\rho T_0,\quad2\alpha^2T_0,\quad
6\rho^2T_0,\quad4\alpha^2T_0,\quad12\rho^2T_0.
\]

Adding these gives \((6\alpha^2+24\alpha\rho+54\rho^2)T_0\); adding Z3 gives the stated \((34\alpha^2+24\alpha\rho+90\rho^2)T_0\). The first derivative is \(-2\langle a,Sa+b\rangle\), between \(-2(3\rho+\alpha)T_0\) and zero. The constants and signs in Z4 are therefore verified.

## 6. Sharpness and source-family extension

For the single unbiased spin with \(w=q=1\), all relevant entries are scalars: \(A=f=1\), \(a=P=b=b_2=2\), \(B=16\), \(S=3\), and \(T_0=4\). Substitution into Z15 is equality, giving \(256=64T_0\). Substitution into the exact curvature identity gives \(592=148T_0\).

An independent local expansion also verifies the curvature: the fourth log-cosh derivative is \(-2+8z^2-\frac{34}{3}z^4+O(z^6)\), whose square is \(4-32z^2+\frac{328}{3}z^4+O(z^6)\). Acting with \(L=\frac12\partial_z^2+\tanh z\,\partial_z\) gives \(L(U^2)(0)=-32\), and the coefficient of \(z^2\) in \(L(U^2)\) is \(592\), so \(L^2(U^2)(0)=592\). No computational experiment is needed for this algebraic check.

For section 8, let \(Y=\sum_xv_x\sigma_x\), with \(0\le v\le w\). Keep the original \(A,P,q\). Multilinearity and the zero-field signs give \(a(Y)\le a(X)\) and \(f(Y)\le f(X)\) entrywise. Hence \(b(Y)\le b(X)\le\alpha a(X)\) and \(b_2(Y)\le b_2(X)\le\alpha^2a(X)\). Applying the same contraction identities with the held-fixed source \(Y\) pays each resulting term by the corresponding bound with \(T_0(X)\). In particular,

\[
\langle a(Y),b_2(Y)\rangle\le\alpha^2T_0(X),\qquad
\|b(Y)\|^2\le\alpha^2T_0(X),
\]

and the matrix-leg terms are bounded by \(\rho\) or \(\rho^2\) times \(T_0(X)\). This verifies the entire source-family extension without the false premise that every smaller source is separately adapted. Its first derivative bound follows in the same way. The source \(Y\) must be held fixed when differentiating observation time; the statement does not include a moving source's additional derivatives.

## 7. Display-by-display disposition and remaining gap

| Display | Disposition |
|---|---|
| Z1–Z2 | Valid finite definitions and hypothesis, with ordered occurrences and zero rates retained. |
| Z3 | Proved by the detailed contraction form Z15 and adaptation. |
| Z4 | Proved at zero by the actual generator, the fixed-matching fourth estimate, and Z3. |
| Z5 | Correct existing fixed-matching zero-field fourth bound; checked with the stated RP/HM dependency scope. |
| Z6–Z7 | Correct same-source contractions; no new source-adaptation assumption. |
| Z8 | Exact labelled derivative identity, including constant self-interaction equality. |
| Z9–Z10 | Correct two selected-pair consequences of the explicit CJN \(k=2\) premise. |
| Z11–Z15 | Correct contraction identities and estimates; the second pair selection prevents a detached trace. |
| Z16 | Correct actual cumulant generator and even-factor product rule. |
| Z17 | Correct fourth-energy identity with all seven drift splits represented. |
| Z18 | Exact zero-time second derivative with the \(6H\) gradient-cross contribution retained. |
| Z19 | Correct two-leg \(A\otimes A\) estimate, including repeated labels. |
| Section 8 | Correct bounds for every held-fixed nonnegative source below the original source, paid by original \(T_0(X)\). |

The candidate supplies uniform constants for specified initial quantities, not a uniform interval on which the energy stays near them. In particular, neither the finite Taylor formula nor the source-family extension controls \(\sup_{0\le t\le\tau}E_4''(t)\), an integral Taylor remainder, or the corresponding complete-observation derivatives. A family can have bounded initial derivatives and still have no common positive-time remainder bound. The proof's odd-tensor cancellations and coupling-monotonicity use zero field; they cannot simply be asserted after averaging arbitrary signed posterior fields.

Thus this is a meaningful initial sixth-energy and initial curvature payment for the original rates and source, with an exact source-family consequence. The missing positive-time relative transport/budget remains missing. Nothing here resolves the separate lattice scaling, non-Gaussianity, uniqueness, Euclidean/OS, or special-conformal requirements of the original Ising target.

## 8. Post-review integrity record

At 2026-10-12 06:47:20 UTC, after writing the review body, the candidate was rehashed and remained unchanged: SHA-256 20c5131eaf411649f2493b7d18cba01866eadbe2361fac8391fa58f6844c7f08, 14,434 bytes / 348 LF. Only this scratch review file was written by the reviewer. Its final hash is supplied in the reviewer handoff rather than recursively embedded in the file itself.
