# Complete nonauthor review of NC: source-normalizer compensation

2026-10-09 UTC. Reviewer: audit_scale, Ising 3.3.4. Author: audit_native. **Complete nonauthor analytic review: PASS for the unchanged NC main adopted together with its frozen scope supplement.** I independently reconstructed NC1–25 and NCS1–11. The exact compensation and stopping formulas are valid, but the application limitation is substantive: the illustrative compatibility rate is impossible for nonnegative compensator thresholds, and on the same H family even the exact capped-prior scalar optimization in NC23 eventually gives only the zero lower bound on a hypothetical deficit-collapse branch. This joint PASS does not certify a positive compensator-exit conclusion.

The reviewer did not form NC's reference law, compensator, source-entropy identities, capped-prior first-hit bound, extra-flag argument or reachable-prefix obstruction. Earlier coordination concerning common-charge origins supplied none of those proof steps. I authored upstream T and separate TC/RT, and previously independently reviewed RA; those roles are not counted as independent reviews of those inputs. NC does not use TC/RT. Root assigned the present review after the main and ledger were frozen.

## 1. Objects, reading and identity scope

| Object | Bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| next-batch-source-normalizer-compensation.md | 21248 / 259 / 0 | 177835cc4115859c7f7500954febe291df8d9202 | 416e0d100a4b7afef5d9cc0e9a44bc3ff4dc0247c9f113e54950fcc1d306a0e0 |
| next-batch-source-normalizer-compensation-sources.json | 9032 / 155 / 0 | 1b2b04e8858d4842b9be240b19cd7e3827e5b0b1 | b3e4ff5924d2c9dc887cb1575652ccd02eaff496e5068e9ac52593a51c1971f4 |
| next-batch-source-normalizer-scope-supplement.md | 11269 / 158 / 0 | ca989a409697e624e2797595d16b2c8e1ccca0dc | 1d2d6de0d4711bf715ad5c8bf567b1255c71e10d8294ada49fa7a63d1833b38a |

These files are in /workspace/scratch/8e5a123ef71e. I read all three complete frozen objects, including all NC1–25 and NCS1–11 proofs, rate restrictions, source records and execution statements. I checked their current bytes, LF, CR, SHA256 and Git blob, and the same fields for all ten source-ledger inputs. No unexpected control byte occurs in the main, ledger or supplement. These are identity operations, not mathematical programs. The supplement was received only after its separate freeze; I contributed none of its new weak-tail or scalar-optimization proof.

The substantive inputs had just been read in the same continuation before NC was assigned. I reuse those actual reads without relabelling them a second new read:

* Complete NS, 266 LF, read in LF1–200 and200–266; complete KS, 146 LF; SP LF1–165 through all required SP1–11 deficit decomposition.
* Complete HR, 271 LF, read in LF1–155 and145–271; complete ES source-extinction main; critical-rooted LF1–160 through the complete rooted-record convergence argument.
* N v2 LF1–115 freshly read for the exact P/Q₁ terminal laws, with an earlier complete UC-audit read retained for other portions. HG LF1–230 and470–507 freshly read, with its earlier whole 534-LF main and complete HG-specific review section retained.
* AF v2 LF54–155 freshly read for the initial overlap and affinity chain; the earlier complete v1 read and exact sole-byte v2 format check remain recorded. Complete RA, 272 LF, freshly read; SL LF105–193 freshly read for its actual mark marginal and macro bound.
* Complete SFN main, 206 LF, and complete SFN review, 117 LF. The main was fully visible in an aggregate read; the review was then read separately after aggregate output truncation. No SFN checker code was read or run.
* Complete BT main, 253 LF, reconstructed with separate missing opening/end displays after aggregate truncation, and its complete source ledger. This was author-input reading for RT, not an independent BT vote. At NC assignment root's BT review was in progress; root subsequently reported its frozen full PASS, blob 900f05796c9712262d293b728d6401a97b592ab6, SHA256 6c6d440fd9226d90542fdd3131fd66afe11e8601da69d959589c8e42ccf27b0c. I have received that identity, not read the complete new root review. BT is contextual motivation in NC, not a necessary new premise of NC6–25.
* T v2 is my own frozen upstream source, previously completely reread in the UC audit. Its local determinant is reconstructed below without calling this a self-review of T.

After the author notified the late rate obstruction during this review, I freshly read scale-transfer.md LF1–51 and151–193: the entire normalization section and entire relevant Section 3. I independently reconstructed its source-cluster/GKS/switching/Jensen bound. After receiving the supplement I reread that complete Section 3, freshly read SL LF1–115 for its exact H envelope, true pair prior and Gaussian row bounds, and AF v2 LF1–120 for the initial-affinity constant. I also reread NC LF140–259, its full ledger and the full draft review. These reads are separate from the author's frozen ledger; their mathematical use is recorded in Section 7 below.

All ten ledger identities match their actual local source bytes:

| Input | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| AF v2 | 21698 | 54e3a1d2726f47e042ea330584c9ddbb4cfefb8c | 26736f4b3fcd97dd3253a33253084f508ae6e8b2af442facef16dc61a9f81ce9 |
| RA | 17549 | 9a6bbbd8666e76a667a86a728da1047ebe5282b5 | a81801bd60b66d22b83eceaa02b2fcb5a231a07039878574ccc01299bd215379 |
| RA review | 25117 | cd48829c9ac527d5d4dba5998e20eefca4174ec2 | 55a2b0f6a4f7b40ebe20d2ab7402b47ab3fc098540b07b55a87b2a1ac6d91196 |
| NS | 29286 | 752eb35dc455cb9465d91a05a6bc9d17e31bbd73 | 495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911 |
| SFN main | 16782 | fe6a21b7b2b3e70f34209037a5b7143f29062bb9 | 31b96f88c71d974737cef32bf3509e7b1360af7df11cc15fcb826a9044ffaf08 |
| SFN review | 18934 | c3244a3321e102617e3805dbb378ccbcd4872503 | 703062319261bb27baa301ca3578bab9bc8931ce2d898c09f01cf2c7017446b0 |
| N v2 | 26982 | 9c0e770c037ee8761b78518038f82f69f725e84b | 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8 |
| T v2 | 18649 | de29179386c3c5e8e4a95217817c60acc0351d65 | febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9 |
| HR | 22002 | 5d28d74fb425c7f056fcde63767651c15899e00b | 2398a9fd2c8494251fcaf12338528e18045481334e16302ce5c9f1871d120f99 |
| BT | 25080 | dd5f7a7b8bbc05138cc5277aae07a08d3b91ca61 | a941533088e684dfe554f5c204eb079b42b0dcab2e3acebb769c510c31e472bd |

The bound ledger supplies their full cache paths. I additionally checked KS at ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md: 17637 B /146 LF, blob 4a6364627a0be2342d4c55373f211c8c0470926e, SHA256 02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb. SP in that same work directory has 19713 B /278 LF, blob 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5, SHA256 b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9.

The cached complete tree at 3ead7f4c655e240d01ef94aed1f01f8525aef24a contains exact matching blobs for NS, SFN, its review, N, T and HR. AF/RA/RA-review/BT are bound as local frozen inputs without inferring publication from that earlier tree. I did not freshly retrieve each older ref asserted by the author's ledger. Matching identities are not treated as proof that their texts were read.

No external primary paper has been freshly reopened. Critical-current existence/nonpercolation retain the precise KS/critical-rooted ancestry. Earlier independent reviews remain immutable, and none is counted again here.

## 2. Actual sources and the feasible reference: NC1–4

At an actual prefix each residual component has even source parity in both colours. Strictly positive couplings and finite connecting-path witnesses make every feasible finite source correlation positive; all are at most one. Factorization gives \(\bar s_1=s u\), \(0<u\le1\), with s the first source in the next query component. Since \(\bar s_2\le1\),
\[
\bar s_1\bar s_2\le s.
\]
Thus small local first source implies small product of full factors, in exactly the direction NC16 needs. Small full product alone would not force the same local conclusion, and no such converse is used.

The one-bond identity on the actual entire residual graph is
\[
g_H(S)=\frac{g_{H-e}(S)+t g_{H-e}(S\triangle uv)}
                 {1+tG_{H-e}(u,v)}.
\]
It includes all other-component factors. If e is a nonbridge, both source choices remain feasible and positive. If it is a bridge, exactly one answer makes the remaining source even in each new piece, and \(\gamma_e=0\). The two colours may have different forced answers.

The auxiliary reference uses \(\rho=t/(1+t)\) only at nonbridges and those same feasible forced answers at bridges. Every reference prefix consequently remains feasible. A charged vertex must have an unread incidence, since otherwise it would be an infeasible isolated odd source. Each query consumes a different edge, so the reference terminates within \(|E(G)|\) on a finite graph and has the same feasible prefix support as the original law.

This is a probability on the record tree, not a physical current law. Independent Bernoulli answers at bridges would lose feasible mass and would not be the normalized reference in NC. The manuscript correctly retains the forced-bridge clause.

## 3. RN direction and exact compensation: NC5–9

For one colour before/after a nonbridge let s and \(s'\) be the full source correlations. For answer \(\xi\),
\[
P_\mu(\xi\mid\mathcal F_k)=\frac{t^\xi s'}{s(1+t\gamma_e)},
\qquad
P_{\mathsf R}(\xi\mid\mathcal F_k)=\frac{t^\xi}{1+t}.
\]
Their quotient is \(s(1+t\gamma_e)/(s'(1+t))\). Multiplying the two independent colours gives
\[
\frac{\bar s_1\bar s_2}{\bar s'_1\bar s'_2}
 \exp\!\left[-2\log\frac{1+t}{1+t\gamma_e}\right].
\]
This is the increment of NC6 with \(\Delta L=2\Delta K\).

At a bridge, \(s'_j=t^{-\xi_j}s_j\), while
\(\Delta L=-b_t(\xi_1+\xi_2)\). The NC6 increment is therefore
\[
e^{-\Delta L}\frac{\bar s_1\bar s_2}{\bar s'_1\bar s'_2}
=t^{-(\xi_1+\xi_2)}t^{\xi_1+\xi_2}=1.
\]
Both transition laws give the same forced answer with probability one. This independently fixes the compensator's sign and its factor two.

Initially \((\bar s_1,\bar s_2)=(G(a,b),1)\), \(L_0=0\). Sequential multiplication proves
\[
M_k=\frac{d\mathsf R^{ab}|_{\mathcal F_k}}
          {d\mu^{ab}|_{\mathcal F_k}}
=G(a,b)\frac{e^{-L_k}}{\bar s_{1,k}\bar s_{2,k}}.
\]
The direction is reference over original. There is no source-prior change in this fixed-pair statement.

On a finite graph both probabilities terminate in a deterministically bounded number of steps. Padding by the same no-query symbol gives a mean-one likelihood martingale and optional stopping proves NC8. At normal extinction both source factors are one, yielding NC9:
\[
E_{\mu^{ab}}e^{b_tB_\tau-2K_\tau}=G(a,b)^{-1}.
\]
The repeated pair a=b gives the empty trace and the identity one equals one. K is nondecreasing but L need not be; NC does not call L a nonnegative clock.

## 4. Entropy and raw-prefix weights: NC10–14

At a nonbridge, \(a=s(1+t\gamma)(1-p)\), \(b=s(1+t\gamma)p/t\). Directly averaging \(-\log s'+\log s\) gives
\[
-\log(1+t\gamma)-(1-p)\log(1-p)-p\log p+p\log t.
\]
Meanwhile
\[
D(\operatorname{Ber}p\Vert\operatorname{Ber}\rho)
=(1-p)\log(1-p)+p\log p-p\log t+\log(1+t).
\]
Their comparison proves NC10. At a forced bridge the source entropy increment is exactly \(-b_t\xi\), proving NC11. The deterministic Bernoulli cases agree with \(0\log0=0\).

Summing both colours at a finite-graph common stop yields
\[
E\sum_{\rm nonbridge}\{D(p_1\Vert\rho)+D(p_2\Vert\rho)\}
=-\log G(a,b)+EL_\sigma-E(F_{1,\sigma}+F_{2,\sigma}).
\]
The signs agree independently with
\(\log(d\mu/d\mathsf R)=-\log G(a,b)+L-F_1-F_2\).
The finite record tree makes all terms integrable. Fixed finite horizons at fixed infinite-volume marks also have finitely many feasible positive source values and hence finite logarithms. An arbitrary critical terminal stop does not inherit separate integrability of every term; NC does not assert that extension of the integrated identity.

In a raw prefix the residual factor is
\(\mathcal Z_{S_1}(H)\mathcal Z_{S_2}(H)=\mathcal Z_0(D)^2N_1N_2\).
Multiplying by \(J=t|a_1b'_1-b_1a'_1|/N_1^2\) leaves \(N_2/N_1\), proving NC14's residual-factor claim. Initial source-prior cancellation and target-prior cancellation do not remove that later ratio. Nor does subtracting the two entropy drifts produce a nonnegative budget: it leaves a signed difference of divergences and a signed bridge discharge.

## 5. First-hit bounds and the true prior: NC15–18

On the stopped event A the next query exists, \(\bar s_1\bar s_2\le s\le\kappa\), and L≤H. Therefore \(M_\sigma\ge G(a,b)e^{-H}/\kappa\). Its finite mean one, or critical mean at most one, gives
\[
\mu^{ab}(A)\le\min(1,\kappa e^H/G(a,b)).
\]
Earlier source values need not stay above κ. This is one stopping-event bound, not a bound on repeated visits or their occupation.

After fixing the independent target pair, the generating law remains \(\mu^{ab}\); targets only determine an allowed stopping rule. The bound is uniform in them. The exact original generating-prior average is
\[
\sum_{a,b}\frac{w_aw_bG(a,b)}V
       \min(1,x/G(a,b))
=\frac1V\sum_{a,b}w_aw_b\min(G(a,b),x),\qquad x=\kappa e^H.
\]
The target prior sums to one. Thus NC17 retains its capped pair sum \(\mathcal I_R(x)\). It is sharper than the coarser \(C_Rx\), without claiming global optimality among all possible probability estimates. Both \(\mathcal I_R(x)\le1\) and \(\mathcal I_R(x)\le C_Rx\), \(C_R=W_R^2/V\), are correct. No uniform-in-R bound for \(C_R\) is supplied.

At a counted RA prefix the actual proper P/Q₁ stopped density satisfies Z<M, so
\(Q_1(A)=E_P[Z_\sigma;A]\le M\mathcal I_R(\kappa e^H)\).
This Q₁ has its original \(\chi_4/c\) prior. It is neither the auxiliary reference nor the response-selected K/m law. The M is a late stopped-likelihood factor, not an initial-prior bound.

## 6. Added stopping flags and NC23

The new tests are applied only after every original RA test would allow another query. First test L>H; then, if it fails, test s≤κ. Thus \(E_s\) has a live query, L≤H and \(\eta<Z<M\), so NC18 applies. Original simultaneous upper hits outrank both new flags. The query producing any exit is still counted before the resulting stopped prefix.

Every counted query before \(\sigma'\) has the actual component-local s>κ. SFN's exact \(s^2J\le\Delta_{xy}\), summed with unchanged nonnegative target weights, proves
\(\mathfrak J^{\sigma'}\le\kappa^{-2}l\).
This is SFN's local source, not the global factor used inside M. On each counted prefix,
\(\sqrt a\,h_1^2\le2a|q_1-p_1|/\sqrt{c\eta}\).
Cancellation of the P target prior against \(a=r_1/b_0\) then gives NC21 with exactly its stated c and V.

A full separating Q₁ history without an upper flag can now also stop at \(E_L\) or \(E_s\). The RA union bound therefore adds at most \(q_L+q_s\) to the probability error, or \(c(q_L+q_s)\) to the a-weighted error. Repeating the terminal Cauchy bound gives NC22. No event mass is multiplied by an unbounded query count, and a future continuation does not choose the current query.

On the inherited RA same-H branch \(0<\delta\le1/2\), the pre-matched-subtraction affinity lower bound is \(\alpha_H-9M\delta\). Combining it with NC21 gives
\[
cq_L\ge\alpha_H-9M\delta-cq_s
-\frac{2}{\sqrt{c\eta}}\kappa^{-2}l.
\]
Using \(2\le c\le3\), \(l\le\delta\), \(q_s\le M\mathcal I_R(\kappa e^H)\), and then the positive-part convention proves precisely
\[
q_L\ge\frac13[\alpha_H-9M\delta
-3M\mathcal I_R(\kappa e^H)
-\sqrt{2/\eta}\,\kappa^{-2}\delta]_+.
\]
No matched-sector subtraction occurred, so no extra HG/BT constant belongs in that formula.

The purely algebraic compatibility example works as a conditional implication for positive δ. Put \(A_R=C_Re^H\). On the uncapped choice \(\kappa=(\delta/A_R)^{1/3}\le1\), both \(A_R\kappa\) and \(\delta/\kappa^2\) equal \((\delta A_R^2)^{1/3}\). On the capped choice κ=1, \(A_R\le\delta\), so both terms tend to zero with δ. At δ=0 the explicit formula must not be assigned κ=0; use the original statements with fixed positive κ. These algebraic facts do not make the example's premise physically achievable. The next section is necessary to its actual scope.

## 7. Late source audit: the illustrative rate is impossible for H≥0

During this review the NC author identified the existing scale-transfer.md Section 3 lower bound. I freshly read the complete required proof and independently checked it. The exact source is

/workspace/scratch/8e5a123ef71e/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-transfer.md,

17314 B /328 LF /0 CR, Git blob 93972c23719bce5dc8696ce1315cd27af403def2, SHA256 f73bf2500ae87b4bc229df997b49621d6bd8bac145552765ab1f7c4f169d4930. Its canonical path is present with that blob in the cached complete 3ead7f4c655e240d01ef94aed1f01f8525aef24a tree. Reading scope: LF1–51 and151–193 only, not the whole later transport/counterexample manuscript or its entire primary-paper ancestry.

The source-cluster complement identity, GKS and switching give
\[
Q(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}.
\]
The cited proof retains repeated labels and uses the undivided formula at zero denominators. Summing all four actual nonnegative source weights, with \(F_x=\sum_yw_yG_{xy}\), gives
\[
\delta\ge\frac{\sum_xw_xF_x^3}{V^2}.
\]
Weighted Jensen under the probability w/W yields
\(\sum_xw_xF_x^3\ge W(V/W)^3=V^3/W^2\).
Consequently
\[
\delta\ge V/W^2=1/C_R.
\]
For the full fixed-R Gaussian, finite-source truncation and genuine free-limit convergence pass this finite correlation inequality. Summability bounds the source moments and nonnegative sums. No scale-uniform exponent is needed.

Therefore for H≥0,
\[
\delta C_R^2e^{2H}\ge C_Re^{2H}\ge C_R\ge1.
\]
On a branch δ→0 it even diverges, since \(C_R\ge1/\delta\). NC23's illustrative sufficient compatibility condition cannot occur in the actual model at nonnegative thresholds. It must not be advertised as an attainable unresolved collapse rate, or as a route that merely awaits an estimate of q_L. NC1–22 and NC23's conditional logical implication are unaffected, but a correct implication with an empty actual premise is not an application theorem.

Equivalently, if \(\delta/\kappa^2\to0\), then the coarse error \(C_R\kappa e^H\) cannot tend to zero for H≥0 under this seed bound. Thus the elementary \(C_Rx\) replacement cannot make both NC23 errors small there. Negative H is allowed in the formal theorem, but L₀=0 may already exceed it, producing an initial energy flag; such a choice supplies no theorem of large positive compensator growth.

The seed alone would not establish the sharper capped-prior obstruction in complete generality. The separately frozen supplement supplies an additional, genuinely same-H estimate, which I independently check next. It does not change any bytes of the original NC main or ledger.

### 7.1. Full-Gaussian weak tail under the original prior: NCS4–8

The source is the actual SL-H envelope in work/source-prior-localization-batch21.md, blob db2694e4501e952f2ca0040b5a9801267053cbd4, SHA256 5e9c90bb3e6d58fd3e76e1b45ace3b028603f59f6a26406e391f4601239a2616, 22807 B /314 LF /0 CR. I freshly read LF1–115; no new adoption of its later response-density theorem is needed. Both this source and scale-transfer have the exact canonical blobs in the cached complete tree at 7f26c865cd76dcfa5f9adc560e96e0fbec01cb76, as well as the earlier identities already recorded. I checked the complete-tree flag and exact blob/path matches locally; I did not freshly fetch that remote tree.

In the following paragraph only, H as a named scale family means \(\mathcal H\); the compensator threshold remains the separate scalar \(H_R\). For \(R\in\mathcal H\), SL-H and the Gaussian row bounds give
\[
G(z)\le A\lambda_R R^{-3/2}(1+|z|_\infty)^{-3/2}
\quad(|z|_\infty\le R),\qquad
G(z)\le A\lambda_R R^{-3}\quad(|z|_\infty>R),
\]
\[
W_R\asymp R^3,\qquad V_R\asymp\lambda_RR^3,\qquad
C_R^{-1}\asymp\lambda_R/R^3.
\]
All constants are fixed on that one family. No H selection is made after choosing a collapse sequence.

Under the unchanged pair law \(\pi(a,b)=w_aw_bG(a-b)/V\), put \(B_R(z)=\sum_aw_aw_{a+z}\). Cauchy–Schwarz and translation of the full lattice sum yield \(B_R(z)\le\sum_aw_a^2\le K R^3\). This bound neither truncates the generating marks nor drops their repeated occurrences.

For \(u>A\lambda_RR^{-3}\), the outer H envelope excludes every \(|z|_\infty>R\) from \(\{G(z)>u\}\). The inner envelope then forces
\[
1+|z|_\infty<L:=(A\lambda_RR^{-3/2}/u)^{2/3}<R.
\]
If \(L\le1\), even the diagonal is excluded. Otherwise the cubic shells, including the onsite shell, obey \(\sum_{1+|z|_\infty<L}(1+|z|_\infty)^{-3/2}\le K L^{3/2}\). In particular, the asserted shell bound is valid at noninteger R and L, and the \(z=0\) term does not require a separate probabilistic estimate. Multiplying the row bound by the H envelope and using the formula for L gives
\[
\pi\{G>u\}
\le\frac{KR^3}{V}A\lambda_RR^{-3/2}L^{3/2}
=\frac{KA^2\lambda_R^2}{uV}
\le\frac{K_A}{uC_R}.
\]
For \(0<u\le A\lambda_RR^{-3}\), the product \(uC_R\) is bounded above by a fixed constant; enlarging \(K_A\) makes the trivial probability bound one imply this same bound. Together these two regimes prove NCS6, including threshold equality, arbitrary positive u and the original full Gaussian source.

The exact complement is
\[
1-\mathcal I_R(u)=
E_\pi(1-u/G(a-b))_+
\le\pi\{G(a-b)>u\}
\le\min(1,K_A/(uC_R)).
\]
This is NCS8. The proof uses a weak tail of the original random variable \(C_RG(a-b)\), not a bounded expectation of that variable. A \(1/v\) tail need not furnish its first moment; no endpoint-moment assertion is needed or justified here. Also \(\mathcal I_R(u)=1\) for \(u\ge1\), since every actual covariance lies in (0,1]. These are statements about the deterministic upper estimate appearing in NC19, not lower probabilities for its stopping event.

The supplement's frontier-only peer report has local cache batch27-peer333-budget-prior-report.md, 12671 B /149 LF, blob 07ae98a771b061fa4984d58f588cd47e78ec1792, SHA256 99ae98960e2b087a9e76f66031e7e99fb58347643a5adf0e52d55abe97c67ff9. I verified these bytes and their exact published path in the same 7f26c865 tree, but did not read that report or its underlying IF main/review in this review. No statement from them is a premise of my verification. This separates identity verification from reading and avoids a claim of priority based on unreviewed peer mathematics.

### 7.2. Uniform scalar optimization and its actual consequence: NCS9–11

On a hypothetical sequence within this same \(\mathcal H\), with \(\delta_R\to0\) and any \(H_R\ge0\), the already verified seed and weak tail imply
\[
1-\mathcal I_R(\kappa e^{H_R})
\le \frac{K_A}{\kappa e^{H_R}C_R}
\le K_A\delta_R/\kappa .
\]
Fix \(a,b>0\). If \(0<\kappa<\delta_R^{2/3}\), the cost \(b\delta_R/\kappa^2>b\delta_R^{-1/3}\). If \(\delta_R^{2/3}\le\kappa\le1\), the other cost \(a\mathcal I_R(\kappa e^{H_R})\ge a(1-K_A\delta_R^{1/3})\). This gives the uniform lower bound
\[
\inf_{0<\kappa\le1}
\{a\mathcal I_R(\kappa e^{H_R})+b\delta_R/\kappa^2\}
\ge \min\{b\delta_R^{-1/3},a(1-K_A\delta_R^{1/3})\}.
\]
Conversely \(\kappa=1\) makes the cost \(a+b\delta_R\). The infimum therefore tends to a, uniformly over every nonnegative threshold choice. Strictly positive \(\delta_R\) is guaranteed at every fixed real R by the seed, so no expression with \(\delta_R=0\) is evaluated in this proof.

AF's actual choice of \(\alpha_H\) is bounded by its initial affinity excess \(A_0\le\sqrt3-1<1\) on the nonempty branch under discussion, while RA fixes \(M\ge1\). Hence with \(a=3M\) and \(b=\sqrt{2/\eta}\), the limiting scalar cost exceeds \(\alpha_H\) by a positive fixed gap. The displayed bracket in NC23 is consequently negative for all \(\kappa\in(0,1]\), for all \(H_R\ge0\), sufficiently far down any such same-H collapse branch. NCS11 and its eventual zero positive part follow, including the exact capped sum rather than just its coarse \(C_R\kappa e^H\) relaxation.

This is an obstruction to that specific scalar composition. It does not establish that the actual compensator exit is rare or common, that the actual source flag has appreciable mass, or that a source-history-aware compensation theorem is impossible. The deterministic bound in NC19 and SFN cost bound in NC20 can both be loose, and their correlations are not retained in this optimization. The all-real result is only the seed-based obstruction NCS3; the sharper tail and scalar conclusion NCS6–11 are restricted to the one fixed H envelope. No intersection with arbitrary bad scales, no original-law change and no deficit floor follow.

## 8. The actual-prefix obstruction NC24

The reachable prefix uses a permitted fixed order with a first, and ab first among its incidences, for a neighbouring generating pair. The initial answer (1,1) has positive probability: the sourced first parity can use ab while the vacuum second can use a finite cycle containing ab. The residual sources are then empty and \(\{a,b\}\), both feasible. Full positive Gaussian pair weights make this a positive event at each fixed R.

The remaining charged origin is a. A different next incidence e is a nonbridge in the cubic graph with ab deleted; finite alternate paths give \(\gamma>0\), and finite energy gives \(\gamma<1\). The first colour is vacuum before that query, with odd probability \(p_0=t\gamma/(1+t\gamma)>0\). Its new correlation is 1 on answer zero and γ on answer one. Thus any finite nonnegative f on feasible positive source values with f(1)=0 and f(γ)>0 has strictly positive next conditional mean and current value zero.

This excludes these uncompensated one-colour potentials as supermartingales on all actual prefixes of that allowed original policy. It does not exclude their compensated versions, imply a failure of an annealed theorem, or provide a large-scale frequency estimate. The second colour's charge is what keeps the original policy running while the first regenerates a source. No arbitrary binary-tree example replaces the real lattice record.

## 9. Critical terminal mass and limits: NC25

For fixed marks and finite horizon, only finitely many prefixes can be reached in the locally finite lattice. Fixed-source KS convergence provides the positive conditional correlations at each feasible finite deletion. An actual nonbridge has a finite alternate path eventually present in boxes; an actual bridge remains a bridge in every containing subgraph, and finitely many source-connecting paths establish the correct eventual feasible branch. Thus NC3–7 pass prefix by prefix.

The reference is defined directly on this actual feasible tree. It may run forever. At every fixed finite horizon it has the same support as the original probability and NC7 has mean one. The original critical stop σ is almost surely finite. Bounded optional stopping gives \(E_\mu M_{\sigma\wedge n}=1\); almost sure convergence to \(M_\sigma\) and Fatou give only \(E_\mu M_\sigma\le1\).

Summing the finite stopped cylinders also identifies this terminal mean as the reference probability of reaching a finite stopped record. Missing reference mass can remain on infinite runs. Equality requires reference termination and is not obtained merely from the original lifetime theorem. No uniform-integrability claim for this new likelihood is smuggled in.

Accordingly NC9 becomes a critical inequality, and the fully integrated entropy identity is not used to subtract infinite terms. NC16–18 need only the valid mean-at-most-one statement. The N/RA P/Q₁ stopped likelihood used separately in NC18 and NC22 retains its independently established mass-one property; these two different likelihoods must not be conflated.

At fixed R the Gaussian is summable. Source mixing and Tonelli apply to the nonnegative quantities; SFN supplies the high-source occupation majorant. No unbounded occupation is passed through outer-box probabilities without its paid bound. Varying R is a later step with the exact same-H and rate qualifications retained.

## 10. Execution and final verdict

No mathematical code, simulation, computer algebra, finite enumeration or old checker was executed. The only programs were file identity, cached-tree membership and text/version operations. One first attempt to save this review failed apply_patch validation because a mathematical line lacked a patch prefix; that failed operation wrote no file and executed no mathematical code. A draft was then saved, completed after receiving the independently read frozen supplement, and read back before this final freeze. The author's main, ledger and supplement were not modified.

**PASS, with mandatory joint adoption of the frozen supplement.** NC1–22, NC24–25 and the displayed scalar inequality NC23 pass with their finite/critical and law qualifications. NCS1–11 also pass: the proposed nonnegative-threshold coarse rate is impossible at every actual scale, and the exact scalar version cannot yield a positive exit lower bound on a same-H deficit-collapse branch. No outstanding change to the frozen objects is requested; their original prospective interpretation must not be repeated without this correction. The source-cluster/GKS/switching/Jensen seed belongs to the earlier scale-transfer result; the new tail and optimized obstruction belong to audit_native's supplement, which I did not help form. Root's topic request is not a proof contribution to these formulas.

This is a single complete nonauthor review of the NC package, not additional independent votes for SFN, RA, T, BT or other inherited inputs. No repository file, frozen predecessor or other unit was altered. The original critical amplitude and non-Gaussian conformal-limit problem remain unresolved.

