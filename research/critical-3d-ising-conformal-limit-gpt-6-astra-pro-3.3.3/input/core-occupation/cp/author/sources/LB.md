# The compulsory original NS response occurs before large likelihood amplification

2026-10-08 UTC. Ising 3.3.4, audit_native. **Author-frozen analytic manuscript; awaiting nonauthor review.** This note extends the frozen full-history TV manuscript without changing it, the original fixed-order NS policy, or any repository file. It isolates the required transverse occupation on a predictable bounded-likelihood sector. A further energy upper bound is not proved.

## 1. Actual laws and already established inputs

Use exactly N-v2 and TV's connected finite free boxes and original infinite critical cubic state at a fixed full-Gaussian width R. P consists of the original sourced-plus-vacuum NS law mu and its independent indexing target pair. Q has the true four-source prior chi4/c and changed first current, with the unchanged nominal query policy. They stop normally or immediately before first separation of the target pair. This common finite stopping time is T. The Q here is not the terminal response-selected law K/m.

Write b=G_G(x,y)>0, c=3−2delta in [1,3], and
\[
Z_{k\wedge T}=\frac{r_{k\wedge T}^{xy}}{c b},\qquad
d=P(E_{\rm sep})\le l\le\delta,\qquad
Q(E_{\rm sep})=m/c,\quad m=2-2\delta+l\le2.
\tag{LB1}
\]
The density Z is the actual uniformly integrable P likelihood martingale at each fixed source, with terminal Q_T=Z_T P_T. Its initial mean is one. N-v2 proves the common support, almost sure finite lifetime and terminal identity; no new infinite path law is posited here.

The frozen TV note gives
\[
B=E_{P_0}\min(c-1,a_0-1),\quad
a_0=\frac{g_G(abxy)}{G_G(a,b)G_G(x,y)}\ge1,\quad
\operatorname{TV}(Q_0,P_0)=\frac{c-1-B}{c}.
\tag{LB2}
\]
On the same H family as N5 and SL-H, its initial Lp argument gives B>=beta_H>0 whenever 0<delta<=1/2. All constants below using beta_H have exactly that scope. At every fixed width the identities use the true B, without an H hypothesis.

At a nonbridge query retain T-v2's actual and canonical weighted parity variations
\[
J_{xy,k}=r_k^{xy}|q_k-p_k|,\qquad
J^0_{xy,k}\le t^{-2}\Delta_{xy,k},\qquad
[J_{xy,k}-J^0_{xy,k}]_+
\le\frac{t|a_kF_{xy,k}-b_kE_{xy,k}|}{(a_k+tb_k)^2}.
\tag{LB3}
\]
Here the local a_k,b_k are source correlations on H_k−e_k, whereas the b in LB1 is the original target correlation; they are distinct. T-v2 defines all the local residuals. For any predictable prefix sector, N's exact density cancellation converts Q's local cost to the original mu average, and the canonical contribution is at most t^−2 l. There is no anchor or source-odds restriction in LB3.

## 2. A first upper-likelihood barrier

Fix a deterministic M>1. On the padded common history let
\[
\sigma_M=T\wedge\inf\{k\ge0:Z_{k\wedge T}\ge M\},
\qquad H_M=\{Z_{\sigma_M}\ge M\}.
\tag{LB4}
\]
Initial threshold hits are retained. Stopping is a deterministic function of the original observed prefix, its four marks and known correlation ratios. The underlying NS policy and two currents are unchanged. This is an analysis of an initial portion of the old record, not a new NS policy.

The stopped density identity gives
\[
P(H_M)\le M^{-1}Q(H_M).
\tag{LB5}
\]
Also, on separation without an upper hit, Z_T<M. Hence
\[
Q(E_{\rm sep}\setminus H_M)
=E_P[Z_T;E_{\rm sep}\setminus H_M]\le M d,
\qquad Q(H_M)\ge m/c-Md.
\tag{LB6}
\]
Here H_M is read as the corresponding cylinder event on the full T-history when forming the difference in LB6. It is not necessary to condition Q on separation. Applying the event H_M to the stopped total variation gives
\[
\operatorname{TV}(Q_{\sigma_M},P_{\sigma_M})
\ge Q(H_M)-P(H_M)
\ge(1-M^{-1})(m/c-Md).
\tag{LB7}
\]
As usual, a negative lower bound is merely vacuous. LB5 is slightly stronger for this purpose than using the separate maximal bound P(H_M)<=1/M.

Define the original local cost stopped at this barrier,
\[
\mathcal J_M=E_Q\sum_{k<\sigma_M,\ e_k\ {\rm nonbridge}}|q_k-p_k|.
\tag{LB8}
\]
The standard TV history telescope of TV8 applies to this earlier common stopping rule with the same different initial laws. Allowed bridges have identical forced answers and contribute zero. Subtracting LB2 from LB7 gives the exact lower bound
\[
\boxed{c\mathcal J_M\ge
B+l-m/M-c(M-1)d.}
\tag{LB9}
\]
Every counted query has its actual pre-query likelihood Z_k<M. The last counted query can jump above M; its local discrepancy is included. Removing those overshoot queries would invalidate the argument. No bound on an after-query likelihood is asserted.

For the corresponding original-law sector, set
\[
\mathfrak U_M=\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{x,y\in C(e_k)}w_xw_y\,\mathbf1_{\{k<\sigma_M(x,y)\}}
[J_{xy,k}-J^0_{xy,k}]_+.
\tag{LB10}
\]
The target-specific stopping indicator is evaluated along the original record. It is predictable and can depend on the full preceding likelihood history. Define \(\mathfrak W_M\) by replacing the last positive part with the last bound in LB3. The same original-law cancellation and ordinary loss telescope give
\[
0\le\mathfrak U_M\le c\mathcal J_M
\le\mathfrak U_M+t^{-2}l,\qquad
\mathfrak W_M\ge\mathfrak U_M,
\]
\[
\boxed{\mathfrak U_M\ge
B-(t^{-2}-1)l-m/M-c(M-1)d.}
\tag{LB11}
\]
For small-deficit H scales this implies
\[
\mathfrak W_M\ge\mathfrak U_M
\ge\beta_H-2/M-[t^{-2}+3M-4]\delta.
\tag{LB12}
\]
Taking M large but fixed before R varies therefore leaves a nonzero compulsory transverse occupation before pre-query likelihood amplification exceeds M. This is an actual average over mu; it does not replace r_k by an initial source density.

## 3. A lower barrier, initial good marks, and the actual Gaussian clock

The same argument permits a more geometric sector while preserving every original kernel. Fix 0<eta<1/3, M>1, an initial four-mark event A, and s>0. On the full-Gaussian original history, let z_k be the next query origin and let
\[
\mathcal C_{k+1}=\sum_{j=0}^{k}w_R(z_j),\qquad
\lambda_R=\sum_z w_R(z)G_G(0,z),\qquad
h(s)=\min\{24/s,576/s^2\}.
\tag{LB13}
\]
The clock includes the prospective next query. This is predictable because its origin is chosen before its parity answer. At a normal stop there is no next query and the clock exit test is omitted. At a separating terminal prefix the prospective separating edge and origin are known and this clock is the clock including the killing edge in HR22.

The adopted actual response tail of HR22, translated by N's restriction K=c Q|E_sep, is
\[
cQ(E_{\rm sep},\mathcal C_{T+1}>s\lambda_R)
\le l+h(s).
\tag{LB14}
\]
This bounds only the separation response tail. It is not a mean-clock or a uniform clock-tail bound for all of Q. HR's killed last answer is forced in the changed law; omitting it gives N's same pre-separation prefix, while its origin and clock remain predictable. Thus LB14 uses no hidden post-kill geometry.

Put e_A=K(A^c)=cQ(E_sep,A^c). The initial event is evaluated before any query; no conditioning on A changes the two probability laws. Define a further common stopping rule sigma as follows. At each prefix, first stop with a bad-mark flag if A fails. Otherwise, stop with an upper flag if Z>=M, then with a lower flag if Z<=eta. If neither flag applies, stop with a clock flag when a next query exists and its prospective clock exceeds s lambda_R. Otherwise stop if the original T rule has fired, or take the original next answer and continue. This fixes the priority of simultaneous flags. All flags and the retained four marks are part of the stopped observation.

Call the upper-flag event H. Every lower-flag cylinder has density at most eta at its stopping prefix; therefore
\[
Q(\text{lower flag})\le\eta.
\tag{LB15}
\]
There is no initial lower hit because Z_0=a_0/c>=1/3, though LB15 itself does not need this fact. Initial upper hits and bad-mark stops are allowed and charged through the unchanged initial TV term.

If an original Q history eventually separates but does not produce an upper flag, it must either fail A, encounter a lower flag, encounter a clock flag, or reach separation with Z_T<M. In the clock case its full terminal prospective clock is at least the clock at the earlier flag, since weights are nonnegative. Hence LB14 pays that case even though it supplies no unrestricted clock moment. This union argument gives
\[
Q(H)\ge\frac mc-Md-\eta-\frac{e_A+l+h(s)}c.
\tag{LB16}
\]
For a history that stopped earlier with another flag, the full T-history here is used only to establish this probability inequality under the pre-existing law Q. It is not observed or used to select a next query. All local kernels in the cost below remain the unconditioned N kernels.

On H the stopped density is at least M, so P(H)<=Q(H)/M as before. Define J_reg as the Q mean sum of |q−p| over nonbridge k<sigma. Its actual predictable sector is
\[
\mathcal R_k(x,y)=
\{A,\ k<\sigma(x,y),\ e_k\text{ nonbridge}\}.
\tag{LB17}
\]
In particular every retained prefix satisfies eta<Z_k<M and C_(k+1)<=s lambda_R, with no previous exit. This sector is smaller than imposing only the current inequalities: paths that previously left the band and returned are not reintroduced.

The exact total variation argument now gives
\[
\boxed{
c\mathcal J_{\rm reg}\ge
B-\frac{m-l}{M}-c(M-1)d
-(1-M^{-1})[c\eta+e_A+h(s)].
}
\tag{LB18}
\]
Indeed subtract LB2 from (1−1/M) times LB16 and use m=c−1+l. This keeps the exceptional l in HR22 and combines it algebraically, rather than dropping or treating it as a bounded clock moment.

Define \(\mathfrak U_{\rm reg}\) and \(\mathfrak W_{\rm reg}\) exactly as LB10 and its transverse majorant, with indicator R_k in place of k<sigma_M. N's prefix density still yields their exact original mu formulas and
\[
0\le\mathfrak U_{\rm reg}\le c\mathcal J_{\rm reg}
\le\mathfrak U_{\rm reg}+t^{-2}l,
\qquad \mathfrak W_{\rm reg}\ge\mathfrak U_{\rm reg}.
\tag{LB19}
\]
In particular, on the same H family with 0<delta<=1/2,
\[
\boxed{
\mathfrak W_{\rm reg}\ge\mathfrak U_{\rm reg}
\ge\beta_H-2/M-3\eta-e_A-h(s)
-[t^{-2}+3(M-1)]\delta.
}
\tag{LB20}
\]
Every truncation is made on the actual original prefix before its answer. Neither a terminal response-selected conditional query kernel nor an initial-prior surrogate for Z has appeared.

## 4. A nonzero sector with four separated physical marks

Use A=Omega_(K,epsilon,R) from SL14: all four marks lie in Q_(KR) and all six distances are at least epsilon R. Here K>=2 is a window parameter, distinct from the response measure K. SL7 and the Gaussian reference-mark bound, or directly SL15 times m, give
\[
e_A\le C_q[e^{-c_0K^2}+(\epsilon+R^{-1})^3]^{1-1/q},
\qquad 1<q<2,
\tag{LB21}
\]
on the same H family. This is a bound on actual response mass excluded by the initial event. It retains diagonal and repeated labels before exclusion and pays their mass. It does not append a different conditional history kernel to a source prior.

Choose K large and epsilon small, then R_0 finite and large with R_0>=1/epsilon, so e_A<=beta_H/8 for R>=R_0 in H. These choices are made before sending R to infinity. Set
\[
M=16/\beta_H,\qquad \eta=\beta_H/24,
\qquad s\ge\sqrt{4608/\beta_H}.
\tag{LB22}
\]
The TV construction has beta_H<=1/2, hence these are valid thresholds, including eta<1/3. They give 2/M<=beta_H/8, 3eta<=beta_H/8, h(s)<=beta_H/8. Consequently
\[
\boxed{
\mathfrak W_{\rm reg}\ge\mathfrak U_{\rm reg}
\ge\tfrac12\beta_H-[t^{-2}+3(M-1)]\delta
}
\tag{LB23}
\]
for R>=R_0 in that H family. For instance \(\delta\le\beta_H/[4(t^{-2}+3(M-1))]\) gives \(\mathfrak U_{\rm reg}\ge\beta_H/4\).

Thus along any hypothetical small-deficit sequence within that H family, a fixed positive original-law transverse amount must occur with four macroscopically separated initial marks, a bounded prospective Gaussian clock, and an actual pre-query likelihood in a fixed two-sided interval. All those restrictions are simultaneous and predictable. There is no assertion that an arbitrary Gaussianizing sequence meets H.

On A, the adopted SL16 original-lattice bounds also make all initial pair density factors bounded in both directions. Together with eta<Z_k<M they imply r_k/b in (c eta,c M). These are bounds on the real remaining-source ratio relative to the original target correlation. They do not bound the parity source odds b_k/a_k or the vacuum endpoint anchor gamma_k; those are different quantities.

## 5. The resulting payment question, and the overshoot boundary

LB23 is a localization of a compulsory annealed amount, not its upper payment. On this sector the ordinary change of measure satisfies Z_k<M, so nonnegative predictable costs obey
\[
E_Q\sum_{k<\sigma} f_k
=E_P\sum_{k<\sigma} Z_kf_k
\le M E_P\sum_{k<\sigma} f_k.
\tag{LB24}
\]
The equality applies to the common predictable prefixes and does not extend to arbitrary future-conditioned functions. It may help expose a real energy estimate, but neither the number of queries nor the target-dependent transverse residual is controlled by LB24 alone.

In particular the last retained nonbridge answer can move the likelihood from below M to an arbitrarily large value, or from above eta to below eta. It is indispensable in LB18. The asserted pre-query bound cannot be used as an after-query source-denominator bound, and stopping just before every potentially large answer would define a different sector with no proved lower estimate. This overshoot is an explicit remaining difficulty, not a rare-record counterexample.

The finite local C manuscript supplies conditional-covariance and ordinary two-point upper bounds only when the actual first source is a pair and the queried edge is incident to it. Neither this band restriction nor the old NS policy makes every retained prefix belong to that sector. C's disconnected-pair Wick differences also are not fourth connected deficits. No sum over those terms has been paid by delta here. A bound \(\mathfrak W_{\rm reg}\le C\delta\), or even \(\mathfrak U_{\rm reg}=o(1)\) on a small-deficit H sequence, would now contradict LB23; neither bound is established.

## 6. Passage, provenance, and actual reading scope

All stopping times used here are bounded above by the actual finite T, though not by a deterministic query count. N's fixed-source UI gives Q_sigma=Z_sigma P_sigma for each of them. Equivalently, their terminal spaces are countable unions of finite cylinders. Flags are deterministic functions of these actual prefixes. Their values are defined directly in the limiting critical law; the proof does not pass threshold indicators through a weak finite-box limit or require avoidance of equality with M or eta. The stopping priorities above treat equalities explicitly.

At fixed source, every local target sum is finite by summability and strictly positive feasible source denominators. Nonnegative target/query sums pass by Tonelli. All transverse occupation quantities are allowed to be infinite. The bounds use the previously established ordinary loss telescope and HR response tail at that fixed source; no finite mean unweighted lifetime or new uniform outer-box limit is assumed. The H-uniform lower margin and geometric source estimates are invoked only where expressly stated.

The main new proof is the likelihood-band stopping argument LB4–23. The elementary stopped RN and TV mechanisms are standard. N-v2's exact NS law, the frozen TV initial-overlap/full-history comparison, T-v2's local canonical/transverse payment, HR22's response clock, and SL's initial-mark localization are credited inputs. Native authored N, SL and TV, so this continuation is not an independent audit of those works.

* Frozen TV: `next-batch-nonbridge-total-variation-payment.md`, 19691 B, blob `4cfa11e61157c9e18c52e15f885303f439f3e43b`, SHA256 `b9444fba65fd479dca50f98d9466112f2a249ee4a1bf79ca455e871d267d090b`. Its complete author-frozen body was read; audit_scale has reported a completed nonauthor PASS for TV's new global argument, with its prior P/T authorship boundary disclosed. The reported review is `review-next-batch-nonbridge-total-variation-payment.md`, blob `c151f001db9e06f743e9b413070c8b1923eeef29`, SHA256 `1cd628475db7e8b51437194da6b9b40b80fab16342470ef44263d6d6ce101679`; native has not yet read that review. The manuscript remains unchanged, and its review does not cover this new LB note.
* N-v2: `next-batch-native-nonbridge-likelihood-v2.md`, blob `9c0e770c037ee8761b78518038f82f69f725e84b`, SHA256 `2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8`. Its previously recorded complete author/read scope and complete root review are retained; this branch reread Sections 1–3 through N5, not a new full ancestor audit.
* T-v2: `next-batch-transverse-nonbridge-payment-v2.md`, blob `de29179386c3c5e8e4a95217817c60acc0351d65`, SHA256 `febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9`. The full T1–25 body was read during the immediately preceding TV freeze. This note adopts LB3 and the original-law interface; it does not add an independent review vote.
* HR: peer331 `work/ns-extinction-component-clock.md`, 22002 B, blob `5d28d74fb425c7f056fcde63767651c15899e00b`, SHA256 `2398a9fd2c8494251fcaf12338528e18045481334e16302ce5c9f1871d120f99`. Freshly reread in full, HR1–23 and §§1–8. Its bytes match `batch23-preflight.json` at ref `02d5dfbcbc85e22ee6fd5efbf5c3e5af362fdb1c`. The credited complete-component/current ancestry and review were not re-audited here.
* SL: own `work/source-prior-localization-batch21.md`, 22807 B, blob `db2694e4501e952f2ca0040b5a9801267053cbd4`, SHA256 `5e9c90bb3e6d58fd3e76e1b45ace3b028603f59f6a26406e391f4601239a2616`. Prior complete author scope and root review are retained; this branch reread its opening through SL16 and the next section's opening. Bytes also match the same preflight tree. The published ME/SL attribution correction remains in force; no initial response-marginal priority is reclaimed.
* C: `next-batch-two-source-conditional-residual.md`, 18760 B, blob `596220c7b7f9cabc6f5112bc63f3229833c217b6`, SHA256 `727a28b12ce35c98443efb7d5516b6b9fba8d3c0564eb10c6742bf94dc8d25d6`, read fully, C1–19 and §§1–8. It is a separately authored candidate awaiting its review and is used here only to identify the remaining two-source sector limitation, not as a premise for LB4–24. Its external DSS source was not freshly read by native.

For contextual comparison only, peer333's `output/continuation-fk-root-attachment-2026-10-08.md` was fetched and read fully at the same `02d5dfb…` ref: 12148 B, 134 LF, blob `f49590518220e4ab6c011e5bcda97fdd72ddc26c`, SHA256 `994067cb68065299f92a2d69d855896fea2c3a82a3775851de26179ee4a6a28e`; exact cache `native-next-peer333-fra-report.md`. It reports a genuine root-mass FK/single-current attachment identity but leaves its positive attachment quantile open. Its main proof and review were not read, and no FRA theorem is adopted here. Peer331 `work/microscopic-energy-and-wick-square.md` was read in full as background, 17126 B, blob `d0ea7dce2d3a3bc5ee2d6d240b446e25a690bcc9`, SHA256 `d350891564382e6b8387cbdf5417c6a6de048ebcd9a0ff2dfc2fe0ee46950f42`, matching the same preflight tree; its conditional Gaussian-energy results are not premises for this proof and its external ancestry was not re-audited.

No mathematical program, finite graph enumeration or simulation was written or executed. File hashes are identity checks only. Root received the candidate inequalities and requested continuation of the original-law occupation problem; this is research coordination, not an independent review. The original critical non-Gaussian conformal-limit problem, and even an upper payment for this localized transverse amount, remain open.
