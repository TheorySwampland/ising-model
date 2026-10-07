# Independent review of the regular-scale cubic-source theorem

Batch 11. Reviewer: ghost_geometry11. **Verdict: PASS for the stated original-model, selected-scale theorem, including the endpoint exponent \(1/10\), the physical close-pair exclusion, and the complete Gaussian cubic upper bound.** No positive critical fourth amplitude is proved.

I am not the author of the reviewed manuscript. During independent examination of the initial \(0<\theta<1/2\) argument, I suggested the bounded/unbounded endpoint alternative and the physical close-pair corollary. Root then independently derived and wrote them in the final manuscript. This review records that contribution and verifies the entire final proof; it is not presented as a blind review of an unseen statement.

## 1. Frozen object and source depth

The reviewed complete object is [regular-scale-cubic-source.md](regular-scale-cubic-source.md):

| Identity | Value |
| --- | --- |
| Bytes / LF | 12753 / 259 |
| SHA-256 | 9efdd0b8a0afdcf965f5eeef4209d3ecff9f249a874240b32e57d09726db2e8c |
| Git blob | 0dce4059c5f0168ce4bc97db21681a151998e6f3 |

I read all 259 final lines, including every RC1–RC19 statement and RC11a–RC11c, after previously reading the initial draft. The final draft includes the endpoint argument, the explicit patch-to-\(H_N\) comparison, and the clarification that a reverse implication from a normalized gain needs vanishing observation strength.

The source review is bounded and explicit:

- I read all 263 lines of the current [plane-susceptibility-lower-bound.md](plane-susceptibility-lower-bound.md), SHA-256 96c64adff93f500bc0ee346169ee5f1fe7af47459603b5b3a06da87a9a7aaebc, and independently reconstructed its PL3–PL11 input needed here. Its comparison-kernel and observation-rate discussions are not extra premises of RC.
- I read the actual definitions, positive source estimate and conditional appendix MC1–MC24 in [mesoscopic-cubic-source.md](mesoscopic-cubic-source.md), including the proofs of MC9 and MC22–MC24. The complete Gaussian Schur and projection interfaces OC15–OC27 in [observation-critical-transfer.md](observation-critical-transfer.md) were read and reconstructed at their used scope. Their separate complete reviews retain responsibility for their remaining operator/source chains.
- I directly reread WT18–WT20 in [weak-noise-transfer.md](weak-noise-transfer.md) and SO35–SO36 in [sparse-observation-equivalence.md](sparse-observation-equivalence.md), including the positive-source convexity and mixed-defect argument. The underlying DSS arbitrary-field comparison remains its already adopted primary input; I did not newly reprove or reopen its entire primary paper.
- I independently reopened [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), checking the finite/free infinite-state definitions, the precise MMS consequences, the sharp-length statement at criticality, and Theorem 1.3/(1.13). This was a direct primary statement/hypothesis check, not a new review of the complete proof of Theorem 1.2 or all its random-current machinery.

The main precursor identities at the time of this review are recorded in scratch as batch11_rc_review_objects.json. The full audit and exact scopes are recorded in batch11_regular_scale_review_sources.json. No frozen source file was changed for this review.

## 2. The actual plane input is in the required direction

The primary inequality applies in dimension three, at \(\beta_c\), for every sufficiently large integer \(n\), because the stated sharp length is infinite there. Its specialization is
\[
q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}}.
\tag{RRC1}
\]
The nonincreasing axial sequence and the MMS upper bound imply
\[
\chi_{4n}\le CnH_{4n},\qquad
H_{4n}\le CH_n,\qquad
q(n)\le CH_n/n^2.
\]
Combining them gives \(CH_n/n^2\ge c/(nH_n)\), hence \(H_n\ge c\sqrt n\). This is an integrated lower estimate, not a pointwise lower bound \(q(n)\ge cn^{-3/2}\). RC does not make that false reversal.

I also checked the stronger normalization comparison actually used by RC. A positive patch of the fixed smooth \(\rho\), the Rayleigh vector \(1_B/\sqrt\rho\), and the overlap counts of a lattice square give
\[
\lambda_N\ge c_\rho\chi^{\rm pl}_{\lfloor a_\rho N\rfloor}
\ge c_\rho H_{\lfloor a_\rho N\rfloor}.
\]
For every fixed radius ratio \(A\ge1\), axial monotonicity gives
\[
H_{\lfloor An\rfloor}
\le H_n+C_A n^2q(n)\le C_A'H_n.
\]
Choosing a fixed \(A\) large enough for the positive patch changes the radius to \(\lfloor N\rfloor\), proving \(\lambda_N\ge c_\rho H_{\lfloor N\rfloor}\). Rounding is absorbed on one large real-scale tail. No susceptibility lower bound is asserted for the finite outer box \(\Lambda\).

These checks establish the exact interfaces used in RC2 and RC8 without requiring the stronger, unproved ratio \(H_N/\sqrt N\to\infty\). The dimensional use is material: the plane has two-dimensional shells, whereas the bulk shell estimate in RRC1 has dimension three.

## 3. Scale selection, including the endpoint

For \(0<\theta<1/2\), the lower bound just proved implies \(H_n/n^\theta\to\infty\). Its strict record maxima therefore occur at unbounded integer indices. On any such record,
\[
H_m/H_N\le(m/N)^\theta,\qquad1\le m\le N.
\]
Removing finitely many initial indices preserves this inequality, including comparison against the finitely many earlier \(m\).

The endpoint \(\theta=1/2\) needs the separate alternative in the final draft:

1. If \(H_n/\sqrt n\) is unbounded, its strict record maxima again give an unbounded sequence, with comparison constant one.
2. If its supremum is finite, say \(A\), then \(H_m\le A\sqrt m\) and \(H_N\ge c\sqrt N\) give \(H_m/H_N\le(A/c)\sqrt{m/N}\) for every sufficiently large integer \(N\).

The latter constant need not be known numerically; it is one finite constant for the fixed original state. The proof need not determine which alternative the actual critical model satisfies. This is enough to obtain an unbounded sequence satisfying RC6 with \(\theta=1/2\). It does not justify labeling that sequence as square-root record maxima in the bounded alternative, and the final text correctly uses all large integers there.

The selected sequence depends only on the original axial two-point function and the fixed choice of \(\theta\). It is independent of the finite outer domain, the noise strength, the optimization coefficients, and the fixed observation profile. Constants and the initial retained index may depend on the profile. This verifies the claimed common sequence for different fixed \(\rho\), without a uniform assertion over all profiles.

## 4. Pointwise kernel and discrete row tails

For an integer distance \(1\le r\le N\), monotonicity gives
\[
q(r)\le C H_r/(r+1)^2.
\]
Inserting RC6 and \(\lambda_N\ge c_\rho H_N\) yields
\[
k_{N,\Lambda}(i,j)
\le C_{\rho,\theta}
\left(\frac{N}{1+|i-j|_\infty}\right)^{2-\theta}.
\tag{RRC2}
\]
The two boundary cases are covered separately and correctly. At distance zero, \(q(0)=1\le H_1\) and RC6 with \(m=1\) give the same bound. At distance greater than \(N\), \(q(r)\le q(N)\le CH_N/N^2\), while the fixed observation window has diameter \(O_\rho(N)\); increasing the constant recovers RRC2 there. Finite-volume domination is applied only to the positive two-point kernel.

For an independent check of RC10–RC11, put \(a=2-\theta\) and
\[
L=N(C/M)^{1/a}.
\]
If \(k(i,j)>M\), then \(1+|i-j|_\infty<L\). When \(L\le1\) this set is empty. Otherwise the discrete shell count, including its single diagonal site, gives
\[
\begin{aligned}
\sum_j\mu_{N,j}k(i,j)1_{\{k(i,j)>M\}}
&\le C N^{-\theta}
 \sum_{0\le r<L}(r+1)^{\theta-1}\\
&\le C_{\rho,\theta}N^{-\theta}L^\theta\\
&\le C_{\rho,\theta}M^{-\theta/(2-\theta)}.
\end{aligned}
\tag{RRC3}
\]
The first line uses \(\mu_{N,j}\le N^{-2}\|\rho\|_\infty\); the shell at \(r=0\) contributes one rather than \(8r\). This proof agrees with root's equivalent \(H_{\max(1,\lfloor L\rfloor)}/H_N\) calculation. There is no extra diagonal error left after taking a supremum over selected \(N\): if the threshold radius is smaller than a lattice spacing, the large-value set is empty. Bounded \(M\ge1\) is absorbed by the existing uniform whole-row bound.

At the endpoint, the row-value tail is \(O(M^{-1/3})\). In particular this verifies MC21 along the selected sequence as an actual model theorem. A bounded row sum alone would not give this conclusion; the new ingredient is RC6 applied to the original spatial covariance.

## 5. Physical close pairs and tensor-value uniform integrability

Summing RRC2 to radius \(L\) gives
\[
\sup_i\sum_{|i-j|_\infty\le L}\mu_{N,j}k(i,j)
\le C_{\rho,\theta}\left(\frac{L+1}{N}\right)^\theta.
\tag{RRC4}
\]
For \(L>N\), the full-row bound suffices because the displayed right side is at least a constant. The \(+1\) is necessary at \(L=0\), and preserves all repeated labels.

On the event \(|i-j|_\infty\le L\), MC9 gives
\[
d(i,j,k)^2\le C_\rho k(i,j)k(i,k).
\]
One application of RRC4, one whole-row sum, and the bounded total mass \(\sum_i\mu_{N,i}\) bound its tensor mass. Summing the three pair events gives RC11b. With \(L=\eta N_j\), the right side is \(C(\eta+N_j^{-1})^\theta\); therefore
\[
\lim_{\eta\downarrow0}\limsup_j\sup_\Lambda
\|d_{N_j,\Lambda}1_{D_{N_j,\eta N_j}}\|^2=0.
\]
The order of the two limits is correct. This is a physical-distance exclusion along the chosen sequence, stronger there than merely choosing one lattice cutoff \(L_N=o(N)\). It is not an all-scale upgrade of MC12.

The far-cubic consequence RC11c uses the existing exact inverse of the compressed Schur operator and the same complete linear space. Comparing the two \(O(\alpha)\) source-norm approximations gives the stated upper error. No identity between inverse-then-compress and compress-then-invert is assumed.

For the separate tensor-value tail, \(|d|>M\) forces each of its three pair kernels to exceed \(M/C_\rho\). The same inequality \(d^2\le Ck(i,j)k(i,k)\) now permits two large-value row sums:
\[
\|d\,1_{\{|d|>M\}}\|^2
\le C_\rho\sum_i\mu_i
\left(\sum_j\mu_jk(i,j)1_{\{k(i,j)>M/C_\rho\}}\right)^2.
\]
Thus RC12 follows with
\[
\nu=\frac{2\theta}{2-\theta};
\quad\text{at }\theta=\tfrac12,\qquad
\|d\,1_{\{|d|>M\}}\|^2\le C_\rho M^{-2/3}.
\tag{RRC5}
\]
The square of the row tail, rather than one row tail, is essential for the final deficit exponent.

## 6. Original magnetic source and the exponent \(1/10\)

All coefficients of \(X_{N,\Lambda}\) and \(T(h)\) are nonnegative, with one fixed smooth \(h=1\) on \(\operatorname{supp}\rho\). Hence \(-d\ge0\) and
\[
A_{N,\Lambda}=\int(-d_{N,\Lambda})\,d\mu_N^{\otimes3}.
\]
The reread WT/SO argument applies on exactly this positive-source cone. Its convexity step comes from the already adopted arbitrary-field covariance maximum, differentiated twice in a signed field direction; it does not infer a matrix inequality from entrywise covariance domination. Homogeneity then makes the fourth root of \(D=-\kappa_4\) subadditive, and differentiation gives
\[
A^4\le D(X)D(T(h))^3.
\]
The spectral normalization yields \(E T(h)^2\le\|h\|_{\mathscr H_N}^2\), and
\(D(T(h))\le2(E T(h)^2)^2\). Since the target variance is at most \(V_*\),
\[
A\le C_\rho\delta_{N,\Lambda}^{1/4}.
\tag{RRC6}
\]
The deficit here is the actual finite-box deficit. It has not been replaced by its infinite-volume value before exhaustion. Dividing the target by the block factor \(\Gamma_{\lfloor N\rfloor}\) cancels exactly from this normalized deficit.

Splitting at the positive threshold \(M\) now gives
\[
\|d\|^2\le M A+C_{\rho,\theta}M^{-\nu}
\le C_{\rho,\theta}
 \left(M\delta^{1/4}+M^{-\nu}\right).
\tag{RRC7}
\]
For \(0<\delta\le1\), choosing \(M=\delta^{-1/[4(1+\nu)]}\) proves
\[
\|d\|^2\le C_{\rho,\theta}
\delta^{\,\nu/[4(1+\nu)]}
=C_{\rho,\theta}
\delta^{\,\theta/[2(2+\theta)]}.
\]
At \(\theta=1/2\), \(\nu=2/3\), the threshold is \(M=\delta^{-3/20}\), and both terms in RRC7 have order \(\delta^{1/10}\). At \(\delta=0\), RRC6 gives \(A=0\); sending \(M\) to infinity proves the same zero conclusion without dividing by \(\delta\). These checks verify RC15–RC16 exactly.

This is an upper bound for the norm of the original positive cubic source. It is not a lower bound for the deficit, unless a positive norm is established by another argument on the same selected scales.

## 7. Exact Schur upper bound and limiting quantifiers

In the full microscopic Gaussian cubic space, the exact identity is
\[
\alpha^{-3}(Q_3^G-Q_1^G)
=\frac16\langle e_\alpha,\widehat S_\alpha^{-1}e_\alpha\rangle,
\qquad
\widehat S_\alpha\succeq I,\quad
\|e_\alpha-d\|\le C_\rho\alpha.
\]
Consequently
\[
0\le\alpha^{-3}(Q_3^G-Q_1^G)
\le\tfrac16\|e_\alpha\|^2
\le C_\rho\left(\|d\|^2+\alpha^2\right).
\tag{RRC8}
\]
The inequality \(\|d+u\|^2\le2\|d\|^2+2\|u\|^2\) pays the cross term. Combining RRC8 with RRC7 proves RC18, including the stronger \(\alpha^2\) remainder. This is a direct one-sided upper bound; it does not improve OC's general two-sided \(O(\alpha)\) asymptotic error.

The selected \(N_j\) and the original infinite-state \(\lambda_{N_j}\) are fixed before taking an outer free-box limit. The observation set is finite at each such scale, the complete Gaussian target is summable, and the relevant moments converge. Strict noise lower bounds make the finite Gaussian Gram/Schur inverses stable. The manuscript correctly uses \(\delta_{N_j,\Lambda}\) before that limit and \(\delta_{N_j}\) afterwards.

Only after each fixed-scale exhaustion may \(j\to\infty\) and \(\alpha_j\downarrow0\). This proves the displayed implication from \(\delta_{N_j}\to0\) to vanishing complete cubic coefficient and normalized Gaussian cubic gain. For the reverse implication from a positive normalized gain, the condition \(\alpha_j\to0\) is material: it removes the additive \(C\alpha_j^2\). The final text makes this requirement explicit. A fixed-strength small positive gain can be absorbed in that term.

The conclusions remain upper bounds for the complete degree-at-most-three Gaussian class, rather than for the full nonlinear posterior. They also do not compare that complete class with the Bernoulli mask optimum. The manuscript preserves these distinctions, the original magnetic source, and the original observation normalization.

## 8. Outcome and remaining mathematical input

The final proof closes an actual missing geometric condition on an unbounded sequence selected from the original critical two-point function. Both the large-value row tail and the physical close-pair square-mass exclusion hold there, including their diagonal terms and the endpoint selection alternative. The original normalized fourth deficit then controls the entire cubic source norm by the explicit \(1/10\) power, and controls the complete Gaussian cubic gain with the stated one-sided remainder.

The proof does not establish a positive tensor norm or a positive normalized gain on that sequence. It also does not show that the selected sequence meets an independently prescribed unbounded sequence. In the bounded square-root-ratio alternative the comparison holds for every sufficiently large integer scale, but the actual model has not been assigned to that alternative. None of these facts yields an all-real-mesh amplitude bound, a fixed pure-power normalization, uniqueness of a field limit, or special conformal covariance.

No finite enumeration was added or rerun for this spatial theorem. Such an enumeration would not verify the original infinite-state scale selection or uniform integrability. The explicit discrete estimates, exact source normalization, independent reconstruction and bounded primary check provide the verification appropriate to the claim.

## 9. Further close-pair estimate certified for integration I11.1

After the preceding review was frozen, observation11 proposed a sharper discrete use of the same pointwise minimum; root reconstructed it and requested this independent verification for I11.1. I independently checked the calculation below, including all diagonal and cutoff cases. **PASS for this stated strengthening.** The RC main manuscript and its bound SHA above are unchanged. This subsection certifies the formula below, not an unseen or later version of the integration document.

Retain a fixed \(0<\theta\le1/2\), put \(p=2-\theta\in[3/2,2)\), and use RC's selected scales, original source and finite outer domain. For fixed observed \(i,j\), write \(\ell=|i-j|_\infty\). The same MC9 minimum and RC8 envelope give
\[
|d(i,j,k)|^2
\le C_{\rho,\theta}\min\{k(i,j)^2,k(i,k)^2\}
\le C_{\rho,\theta}N^{2p}
\min\{(1+\ell)^{-2p},(1+|i-k|_\infty)^{-2p}\}.
\tag{RRC9}
\]
Thus, using \(\mu_{N,k}\le C_\rho N^{-2}\) and at most \(C(s+1)\) lattice sites in the plane shell of radius \(s\), including its single site at \(s=0\),
\[
\sum_{k\in I_N}\mu_{N,k}|d(i,j,k)|^2
\le C_{\rho,\theta}N^{2p-2}
\sum_{s\ge0}(s+1)
\min\{(1+\ell)^{-2p},(1+s)^{-2p}\}
\le C_{\rho,\theta}N^{2p-2}(1+\ell)^{2-2p}.
\tag{RRC10}
\]
To verify the last step, set \(a=1+\ell\). The part \(s+1\le a\) is at most \(Ca^2a^{-2p}\). The remaining part is bounded by the convergent sum of \((s+1)^{1-2p}\), at most \(C_pa^{2-2p}\), since \(p>1\). Extending this nonnegative upper envelope beyond the actual observation window is legitimate; no statement about a current or spin outside that window is introduced.

Now sum the \(j\)-shells with \(0\le\ell\le L\), and then the \(i\)-weight, whose total mass is uniformly bounded. This yields
\[
\begin{aligned}
\sum_{\substack{i,j,k\in I_N\\|i-j|_\infty\le L}}
\mu_{N,i}\mu_{N,j}\mu_{N,k}|d(i,j,k)|^2
&\le C_{\rho,\theta}N^{2p-4}
 \sum_{0\le\ell\le L}(1+\ell)^{3-2p}\\
&\le C_{\rho,\theta}N^{2p-4}(L+1)^{4-2p}\\
&= C_{\rho,\theta}
 \left(\frac{L+1}{N}\right)^{2\theta}.
\end{aligned}
\tag{RRC11}
\]
Here \(p<2\) ensures \(3-2p>-1\), so the second shell sum has the displayed power. Its constant may depend on the fixed \(\theta\); no uniform \(\theta\downarrow0\) assertion is made. The argument retains \(\ell=0\), works for every real \(L\ge0\) through its integer shell cutoff, and also holds when \(L>N\). One may alternatively use the whole tensor bound for that last range.

Symmetry in the three observed coordinates and a union bound for the three close-pair events now prove
\[
\boxed{\quad
\|d_{N_j,\Lambda}\mathbf1_{D_{N_j,L}}\|^2
\le C_{\rho,\theta}
\left(\frac{L+1}{N_j}\right)^{2\theta},
\qquad L\ge0.
\quad}
\tag{RRC12}
\]
At the endpoint \(p=3/2\), the second shell exponent is zero, so it produces \(L+1\) without a logarithm. For \(L=\eta N_j\) the bound is therefore
\[
\boxed{\quad
\|d_{N_j,\Lambda}\mathbf1_{D_{N_j,\eta N_j}}\|^2
\le C_\rho(\eta+N_j^{-1}).
\quad}
\tag{RRC13}
\]
This improves RC11b's exponent from \(\theta\) to \(2\theta\) for the intended integrated statement, while leaving the weaker frozen RC theorem correct. It uses the same selected-scale and original-source hypotheses, is uniform in the containing free outer box, and requires no additional critical input. No change to the original amplitude claim or an all-scale extension follows from this analytic refinement.
