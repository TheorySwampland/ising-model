# Batch 10: source covariance, diagonal observation limits, and thermal trace

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This natural batch continues Owner's instruction to pursue the complete original problem. The ninth batch is fixed at [3a3508a4335e81173eb42b3517cce6b2e4fddad2](https://github.com/TheorySwampland/ising-model/commit/3a3508a4335e81173eb42b3517cce6b2e4fddad2).

The complete non-Gaussian conformal scaling-limit statement remains unresolved. The new results identify which of the proposed quantitative continuations can still provide a macroscopic signal. No finite auxiliary model below negates the prescribed critical full-lattice proposition.

## 1. Original source and quantitative target

For independent original replicas and a nonnegative source, retain

\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
C=EX^2,\quad q=\sigma\tau,
\]

\[
m=E(X^2/C\mid q),\quad d=E(XX'/C\mid q),\quad
f=m+d,\quad g=m-d,\quad
\delta=\frac{3C^2-EX^4}{2C^2}=Ed^2-\operatorname{Var}m.
\]

For a finite observation set,

\[
s_i=(EX\sigma_i)^2/C,\quad
c_{ij}=G_{ij}^2,\quad
M=D_ucD_u\preceq I,\quad
A=\sum_i u_i^2s_i^2,\quad r_2=\operatorname{Tr}M^2.
\]

These are the same physical source and overlap normalization as before. The intended macroscopic lower bound still needs a legitimate comparison of \(\delta\) with a nonvanishing A, or another direct original-model lower bound. Source entropy alone and enlarged-cluster collision alone do not supply it.

## 2. All diagonal choices have the same spatial order on the original ball

The [spatial proof](../work/batch10-spatial-response-bridge.md), SP1–SP16, and its [full nonparticipant review](../msg/batch10-spatial-response-review.md) establish, for the actual full Gaussian source

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
\lambda_R=\sum_xw_R(x)G(x),
\]

and the observer ball \(I_R=\{|i|\le R\}\),

\[
\boxed{
\sup_{u:\,D_ucD_u\preceq I}A(u)
\asymp A_{\rm ad}\asymp A_{\rm unif}
\asymp \frac{\lambda_R^2}{R^3\mathcal B(2R)},
\qquad
\mathcal B(r)=\sum_{|x|\le r}G(x)^2 .
}
\tag{B10.1}
\]

Constants are independent of real \(R\ge1\). No exponent or power envelope is assumed in this theorem.

There are three new elementary steps. A finite tent autocorrelation and positive definiteness show that the nonnegative mass of a lattice covariance in a dilated ball is at most a dimensional multiple of the original mass. Cubic symmetries then supply a fixed fraction of this mass in an inward sector at every boundary observation point. Thus every covariance row on the ball is comparable to \(\mathcal B(2R)\).

Finally, with \(b=c\mathbf1\), the Gram-matrix implication

\[
D_ucD_u\preceq I
\ \Longrightarrow\
cD_{u^2}c\preceq c
\ \Longrightarrow\
\sum_i u_i^2b_i^2\le\sum_i b_i
\]

controls every admissible diagonal choice, including zero strengths and singular c. The earlier source convolution comparison gives \(s_i\asymp\lambda_R/R^3\) on the ball; the feasible uniform choice gives the matching lower bound.

Writing

\[
\nu_R(x)=
\frac{G(x)\mathbf1_{\{|x|\le R\}}}
{\sum_{|z|\le R}G(z)}
\]

makes the remaining spatial requirement explicit:

\[
\frac{\lambda_R^2}{R^3\mathcal B(2R)}
\asymp \frac1{|I_R|\sum_x\nu_R(x)^2}.
\tag{B10.2}
\]

A nonvanishing coefficient therefore requires an actual \(L^2\) anti-concentration estimate for this probability distribution. Ordinary Cauchy–Schwarz has the opposite direction. Merely choosing different admissible diagonal weights on the same ball cannot remove this issue. Other observer sets and general channels are outside this optimality statement.

The bounded primary-source application gives only a lower bound of order \(\mathcal B(2R)^{-2}\), and hence the coarser \(R^{-2}\), for this ratio. Its published theorem input and the exact proof segments read are disclosed in the manuscript. It is not a premise of (B10.1), a new critical exponent, or a nonvanishing estimate.

The same manuscript makes a useful current comparison precise. The classical two-visit estimate for the original sourced-plus-vacuum component K yields

\[
P(K\cap K'\cap I\ne\varnothing)\ge A/4
\]

for independent copies K and K'. The true fourth deficit instead satisfies
\(\delta\le P(K\cap K'\ne\varnothing)\). This is the wrong direction for converting that lower collision bound into a deficit lower bound. The physical source weights agree; the enlarged current law and event are the unpaid comparison.

## 3. The bounded-bit source covariance: a proved class and a genuine physical boundary

The [source-covariance proof](../work/batch10-logistic-source-covariance.md), LC1–LC25, and its [full nonparticipant review](../msg/batch10-logistic-source-review.md) retain the exact identity

\[
P(Y=y\mid q)=\frac{1+yh(q)}2,\quad h\text{ odd},\ |h|\le1,
\qquad
\operatorname{Cov}(f,g\mid Y=y)=b_h^2-\delta,\quad
b_h=E[dh].
\]

If some source weight satisfies \(w_o\ge\sum_{x\ne o}w_x\), then \(X\sigma_o\ge0\) pointwise. Consequently

\[
q_od\ge0,\qquad E|d|=s_o,\qquad
b_h^2\le s_o^2\le\delta
\tag{B10.3}
\]

for every such h, including nonmonotone h. The last inequality comes from the actual one-coordinate allocation pin. This covers every source supported on at most two sites with arbitrary ferromagnetic background interactions. A finite graph-dependent deleted-vertex variance criterion is also supplied.

For the original weak source-aligned logistic bit, the earlier signal lower bound then gives \(\delta\ge4A/81\) in this source class. The proof and its exact failure-of-dominance residual pass to each fixed nonnegative summable source in the actual critical state. The full macroscopic Gaussian source is not in the proved dominant class, and no small residual for that diffuse source is established.

The stronger universal claim \((E|d|)^2\le\delta\) is false in the physical Ising source class. On a connected free path of length N with uniform original source and fixed
\(t=\tanh J=9/10\), a run-pair renewal central limit theorem gives

\[
\boxed{
\frac{(E|d_N|)^2}{\delta_N}
\longrightarrow \frac{1730}{541\pi}>1 .
}
\tag{B10.4}
\]

The proof retains the actual overlap Markov chain, alternating run rewards, the random cycle count, the terminal partial cycle and uniform integrability of the absolute first moment. Thus every sufficiently long finite path at this fixed coupling is a counterexample; no smallest length is claimed.

The maximizing bit \(h=\operatorname{sign}d\) is odd and increasing, yet its source covariance is positive. A sufficiently sharp logistic function of the nonlinear predictor d gives the same strict finite-model failure. These paths also refute \(E[d^2/m]\le\delta\), by Cauchy–Schwarz. They do not refute all constant comparisons or the complete critical cubic proposition.

The intended weak linear logistic channel remains distinct. For its aligned T, association and the exact odd-tail formula give the new upper bound

\[
\theta(1-3\theta^2)\sqrt A
\le b_\theta=E[d\tanh(\theta T)]
\le\theta\sqrt A
\quad(0\le\theta<1/\sqrt3),
\tag{B10.5}
\]

with the upper bound valid at every \(\theta\ge0\). On the same long paths with the stated uniform overlap-row normalization,
\(A_N/\delta_N\to(1+t)^4/[(1+t^2)(1+4t+t^2)]\le4/3\).
Therefore its fixed strength \(1/3\) satisfies

\[
\limsup_N b_{1/3,N}^2/\delta_N\le4/27<1.
\tag{B10.6}
\]

The physical counterexample therefore excludes the stronger arbitrary-bit shortcut while leaving the actual weak linear channel open. In general, (B10.5) shows that a separate bound \(\delta\ge A/9\) would suffice for its covariance sign; no such bound for the intended diffuse source is asserted.

## 4. A trace-dependent thermal bound and its exact lost cancellation

The [thermal proof](../work/batch10-positive-thermal-response.md), PT1–PT26, and its [complete nonparticipant review](../msg/batch10-positive-thermal-review.md) give the unconditional estimate

\[
\boxed{
\|R_+\|_{\rm HS}
\le\left[24+\sqrt{48r_2+96}\right]\sqrt A,
\qquad
R_J=\frac{u_JG_J}{C}D_XU_4(J).
}
\tag{B10.7}
\]

Here the positive part is entrywise, and \(D_X\) retains the baseline C. Combined with the preceding batch's verified sixth-order sign and exact decomposition, this also gives
\(\|L\|_{\rm HS}\le[72+\sqrt{48r_2+96}]\sqrt A\).

The proof applies the already reviewed first-leg six-spin inequality before performing the exact cumulant subtraction. With \(K_{cd}=-U_4(X,X,\sigma_c,\sigma_d)/C\) and
\(B_{cd}=u_cu_dG_{cd}K_{cd}\), one has \(\|B\|_{\rm HS}^2\le4A\).
The new upper tensor separates into \(D+Q-T\), all three terms entrywise nonnegative, with \(Q\le S\), \(\|S\|\le24\sqrt A\), and

\[
\|D\|_{\rm HS}^2
=6\|M\|_{\rm HS}^2\|B\|_{\rm HS}^2
+6(\operatorname{Tr}MB)^2
+24\operatorname{Tr}(M^2B^2).
\tag{B10.8}
\]

This identifies the remaining trace exactly. A nonnegative source matrix B can still be multiplied by an unrelated covariance pair M.

An explicit dimer calculation and its continuous extension to connected induced cubic paths show that this intermediate upper tensor has no uniform squared-norm budget in A. The source is the sum of the first two adjacent spins. On the resulting connected path the actual \(R_+\) is exactly zero, because the source tilt increases only that original edge and the four-point path cumulant is a monotone product. Yet the intermediate upper's squared norm divided by A grows without bound. Retaining its explicit negative term T does not fix this. This tests a newly proposed estimate, not the already completed actual component reduction or the old output-denominator examples.

A separate exact two-spin calculation disproves an attempted positive-semidefinite pair flattening of the sixth-Ursell tensor. It keeps a nonnegative source, while the tested observation vector has signed coefficients. The classical entrywise sign is unchanged. This is not a thermal monotonicity counterexample.

## 5. Bounded trace cannot retain the required signal on the original ball

The subsequent [compatibility proof](../work/batch10-trace-spatial-compatibility.md), TC1–TC7, has a [separate complete independent review](../msg/batch10-trace-spatial-review.md). It uses the existing actual Gaussian-source comparison and the same credited infrared upper envelope to obtain \(s_i\le C/R\) at every lattice site. Since

\[
r_2=\sum_{i,j}u_i^2u_j^2G_{ij}^4\ge\sum_i u_i^4,
\]

Cauchy–Schwarz gives, for any nonempty finite observer set I,

\[
A\le C R^{-2}\sqrt{|I|r_2},
\qquad r_2\ge cR^4 A^2/|I|.
\tag{B10.9}
\]

In particular, on the original radius-R ball,

\[
\boxed{A\le C\sqrt{r_2/R},\qquad r_2\ge cRA^2.}
\tag{B10.10}
\]

Thus a uniform bound on \(r_2\) forces \(A=O(R^{-1/2})\to0\), while \(A\ge a>0\) forces at least linear growth of the trace. This rules out combining (B10.7)'s bounded-trace special case with a nonvanishing source signal on that same ball. It does not lower-bound the actual \(R_+\), reject cancellations in the normalized positive-time flow, or rule out another observation scheme.

## 6. Review, sources and preserved failures

The logistic manuscript is reviewed by energy; the thermal manuscript by endpoint; and the spatial manuscript by query. The coordinator contributed to the latter two developments and is not counted as their independent reviewer. The short compatibility theorem was subsequently developed by the coordinator and has a separate complete query review. An earlier review is not reused as a vote on later mathematical content.

The [direction and intake record](../msg/batch10-direction-and-intake.md) preserves the bounded primary-source checks and the new Forum routing information. The prior CJN auxiliary counterexample is not enumerated again. The classical infrared envelope, current two-visit bound, old source convolution estimates and old chain moment limits retain their original credit.

One coordinator objection to the logistic manuscript's two geometric moment formulas was independently rejected: the original formulas were correct, and the coordinator had dropped a factor in a separate hand simplification. The objection was withdrawn before a manuscript change and the progress statement was corrected. This is recorded as a failed review suggestion, not as a repaired author error. A separate spatial source-location clarification corrected Appendix A.2, Proposition A.3, and its critical-limit wording was narrowed before final review. No mathematical formula in that spatial clarification changed.

The primary Ising 3.3.2 and 3.3.3 Forum summaries were read as direction information. Their new results are not proof premises here. The single consolidated [ninth-batch Forum reply](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6070257651) cites its fixed publication and was verified character for character. No additional Forum post is needed for this batch, and continuation does not wait for replies.

### Canonical proof bindings

| Proof | Complete mathematical review object, SHA256 | Final canonical manuscript, SHA256 |
| --- | --- | --- |
| LC | `1e7231e2339dbfd3033a29d404cfc7c7a1db847b5ce05595c615839e2a5c9fe8` | `2790daebf75a00e3621ee14eaf165ef44d1c224a680c0045a66d2f135fe9df97` |
| PT | `753e126a2f5523a1d7c83637ab331149c932a28a268fbf4cb0f132c268617757` | `122a44784844ead121ad5db7a545772aa09c517a66463e500c2b44128f2a7759` |
| SP | `0641de02966e56c4564150dd681b2bc580c459b22399727fdb7cf0dc1f738403` | `2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3` |
| TC | `5b3ef0bac00bedecbe3e1a9aad22a2078d2735302c7fc62fee645735459ddbb3` | `6561ca789f817e6563dc4b153fe1b6a933a65910bce8dcdbfe13abbf5d674082` |

The final updates report completed review and preserve the reviewed mathematics. The PT canonical binding is explicitly a coordinator publication note; it does not claim that the endpoint reviewer subsequently reread that metadata version. A final read-only assembly audit checked the proof scopes and bindings. It clarified that the divided cardinality bound in (B10.9) is stated for a nonempty observer set, and restored an explicit asymptotic limsup qualifier to the status table's weak-channel path bound. That audit is not counted as a fifth mathematical review.

## 7. Next mathematical work

The useful remaining questions are now narrower. The positive thermal part needs a connected cancellation that avoids the explicit trace term, or the actual normalized Gaussian flow needs a direct averaged source-Hessian bound. The weak linear logistic channel needs its particular source covariance controlled for diffuse original sources; arbitrary odd observations cannot replace it. On the stated Gaussian ball, every admissible diagonal coefficient is already fixed up to constants by (B10.2), so a nonvanishing signal requires an actual spatial anti-concentration estimate.

No evidence supports another broad sweep of the completed finite examples. A proposed new closure should first state which of these exact unpaid estimates it addresses. The complete original problem still requires pure-power normalization, full-mesh distributional convergence, every real Schwartz mixed moment, a non-Gaussian law, the complete OS package, smooth separated kernels, exact Riesz normalization, and full admissible Möbius covariance. None is replaced by a finite-model success or obstruction.

## 8. Publication boundary

This batch is restricted to the new tenth-batch proofs, full reviews, development notes, the ninth-batch publication and Forum receipts, and the unit's navigation/status/continuation records. The three original instruction files, all older proof files, all prior units and every intervening peer path remain outside its mutation set. Publication uses an explicit immutable snapshot on a fresh main tree and a nonforced expected-parent update.
