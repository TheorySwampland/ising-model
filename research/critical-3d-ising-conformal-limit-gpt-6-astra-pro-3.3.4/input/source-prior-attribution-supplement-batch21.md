# Scratch source correction and strengthening: P23 ME versus batch21 SL

2026-10-08 UTC. audit_native / Ising 3.3.4. This is an additive source note prepared after batch21 SL and its review were frozen and published. It does not change those original bytes or retrospectively enlarge their recorded reading. The task's unit-equality rule is respected: the comparison below depends on exact laws, formulas, proof and source chronology.

## Exact source and reading

Reference: `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`.

- Main: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-marked-extinction-localization.md, **24,179 bytes / 356 LF**, Git blob `f11045beddaf1d943b3d9d513d5c3c92d28e0863`, SHA256 `d030bd204397f08a4d59e4a08c5986859a78fa5f49aaff20aa220757783ba53a`.
- Existing nonauthor review: same unit, work/review-p23-marked-island.md, Git blob `e7fb7e01ec6e2609a7018e42b88c36af1bd2b7c0`. It jointly reviews ME and FI and concludes no mathematical blocker for complete ME within its stated input scope.
- **Actual current read:** the entire ME main, including ME1--ME33 and all prose, and the entire existing review, including its FI sections and exact diagnostic boundary. Both current local blobs were recomputed and matched to the checkpoint tree.
- The source's code and JSON were not opened or run in this read. Reading the existing review's description of that diagnostic is not an independent replay. The main/review full reads do not re-audit all their external ancestors.
- This is the first complete ME read by this contributor in the present continuation. Prior complete HR reading exposed HR's references to ME, but that was not a complete semantic ME read. The original frozen SL source table should stay as an honest record of what had actually been read then.

The local main and review are already available under the paths above inside /workspace/scratch/8e5a123ef71e/ising-model. No other-unit file was written.

## 1. ME already contains the response four-mark marginal and a stronger domination

Use SL's notation \(K_{\rm marks}\) for the four-mark projection of the original first-color response, \(m=2-2\delta+l\), \(\rho\) for the original one-mark marginal, and \(\pi\) for the original ordered pair law.

ME2--ME4 define exactly the same target response and its averaged total drift at each retained physical quadruple. FB's later pathwise first-separation identity reorganizes that same total drift; it does not create a different mark measure. Consequently ME's \(\nu_1\) in ME10 is precisely \(K_{\rm marks}\).

The important earlier result is ME7--ME12:
\[
 K_{\rm marks}=\Xi-\mathfrak D+\nu_2,\qquad
 0\le\nu_2\le\tfrac12\mathfrak D,\qquad
 \Xi(a,b,x,y)=\pi(a,x)\pi(b,y)+\pi(a,y)\pi(b,x),
\]
\[
 \tfrac12\mathfrak D\le\Xi-K_{\rm marks}\le\mathfrak D,
 \qquad
 \|\Xi-K_{\rm marks}\|_{\rm mass}=2\delta-l\in[\delta,2\delta].
 \tag{A1}
\]
Here \(\Xi\) has mass two, and \(\mathfrak D\) has mass \(2\delta\). These are coefficientwise four-mark statements after averaging the actual original history. They do not dominate the joint marked-history law.

The already stated normalized form ME12a is
\[
 d_{\rm TV}(K_{\rm marks}/m,\Xi/2)\le(2\delta-l)/2\le\delta
 \quad(m>0).
 \tag{A2}
\]
ME14 gives the explicit cross-pair product expression for \(\Xi\), and ME15--ME16 give the independent two-mark marginal domination and conditional source response bound.

**These are stronger response-mark inputs than the elementary domination \(K_{\rm marks}\le\chi_4\) used in SL11.** More precisely, both \(\chi_4\) and \(\Xi\) dominate the response marginal, but \(\Xi\) additionally gives a mass-\(O(\delta)\) exact missing measure and the near-exact normalized law A2. There is no need to assert a pointwise order between \(\chi_4\) and \(\Xi\) themselves; neither such order was used.

The old ME17 is also already the exact fixed-quadruple first-killing identity, including every source normalizer. Letting its horizon increase proves the mark identity in SL11:
\[
 K_{\rm marks}(\mathbf u)=\chi_4(\mathbf u)K_{\rm kill}(\mathbf u).
 \tag{A3}
\]
HR5 gives its more general predictable-prefix formulation, which is the source directly read and cited by SL. Therefore **SL11 is not new mathematics, and the first identification or domination of this four-mark response must be attributed to ME/KS, with HR as the directly used predictable interface.**

## 2. ME already supplies all-real Gaussian mark tails and part of the separation

ME19--ME23 prove, for the full original Gaussian and every real source width \(R\ge1\),
\[
 \rho_R(z)\le CR^{-3}w_R(z),
\]
\[
 K_{\rm marks}\{\max_i|u_i|_\infty>MR\}\le Ce^{-M^2/4},
 \tag{A4}
\]
and, writing
\[
 s_R(r)=\pi_R\{|a-b|_\infty\le r\},\quad
 h_R(r)=(\rho_R\otimes\rho_R)\{|a-b|_\infty\le r\},
\]
\[
 s_R(r)\le\chi_r/\lambda_R,\qquad
 h_R(r)\le C(r+1)^3/R^3.
 \tag{A5}
\]
The original-pair and target-pair near-diagonal response marginals each obey
\[
 K_{\rm marks}\{|a-b|_\infty\le r\},
 \quad K_{\rm marks}\{|x-y|_\infty\le r\}
 \le C(r+1)^3/R^3.
 \tag{A6}
\]
Thus bounded-window localization and diffusion of the original and inserted pairs were already actual-law results before SL, without H regularity.

ME26--ME28 additionally turn an early killing into a nearby cross pair and prove the original early-query response bound \(4\chi_{2n}/\lambda_R+C(n+1)^3/R^3\). ME29--ME31 identify late response on a hypothetical vanishing-deficit branch. These are not conclusions first obtained by SL.

## 3. A direct H-scale consequence is stronger than SL15

There is a short consequence of ME plus the exact same H envelope used in SL. It can be recorded additively in the next batch and attributed as a composition of those inputs.

For \(0\le r\le R\), the inner H bound and three-dimensional shell sum give
\[
 \chi_r/\lambda_R
 \le C R^{-3/2}\sum_{j\le r}(j+1)^{1/2}
 \le C\big((r+1)/R\big)^{3/2}.
 \tag{A7}
\]
The origin is included. The bound is uniform for real \(R\in\mathcal H\), with integer shell endpoints rounded in the usual way.

Under either one of the two product measures composing \(\Xi\), two of the six mutual mark distances are paired distances with distribution \(s_R\), and the other four have independent \(\rho_R\) marginals with distribution \(h_R\). Therefore a union bound over the two product measures gives
\[
 \Xi\{\min_{i<j}|u_i-u_j|_\infty\le r\}
 \le4s_R(r)+8h_R(r).
 \tag{A8}
\]
This retains the paired and unpaired marginals correctly; all six distances are not independent.

Taking \(r=\epsilon R\), A4--A8 imply
\[
 \boxed{
 \widehat K(\Omega_{M,\epsilon,R}^{\,c})
 \le\frac C m
 \left[e^{-M^2/4}
       +(\epsilon+R^{-1})^{3/2}
       +(\epsilon+R^{-1})^3\right].
 }
 \tag{A9}
\]
For \(0<\epsilon\le1\), the last cubic term can be absorbed by a constant multiple of the \(3/2\) term. This is an actual response-four-mark estimate on the same H family. It gives the endpoint small-distance power \(3/2\) directly.

SL15's Hölder route gives the weaker power \(3(1-1/q)<3/2\) for each fixed \(q<2\), with an outer Gaussian tail also weakened by Hölder. Thus **A9 strictly improves the stated localization envelope by using the previously available cross-Wick domination.** No PR reverse moment is needed for A9. This is a strengthening of the bound, not proof that the underlying critical behavior saturates either exponent.

The same substitution into the already proved SRB cut budget gives
\[
 \widehat K\{\Omega_{M,\epsilon,R},
                 r_s/b>A,\ g_sb<\eta\}
 \ge1-\frac C m
 [e^{-M^2/4}+(\epsilon+R^{-1})^{3/2}]
       -\frac{A\delta}m-\frac{\delta}{\eta m}.
 \tag{A10}
\]
The HR clock restriction can then be intersected exactly as in the batch21 report. This remains localization of a selected response, not a positive ordinary capture theorem.

## 4. What SL actually contributes, and what it should not claim

The frozen SL proof is mathematically valid. Its source table honestly records that the author used HR/PR/P25/ES/SRB and had not completely read ME at that point. The correction concerns attribution and the availability of a stronger route.

A precise division is:

- **Already ME/KS/HR:** the response four-mark measure; its fixed-tuple first-killing representation; its domination; full Gaussian mark-tail control; independent original/target pair marginals; early-query escape. ME has the stronger cross-Wick sandwich and \(O(\delta)\) missing mass.
- **SL's explicit new prior formulation:** the normalized four-source prior \(\chi_4/c\) is quantitatively comparable to \(\rho^{\otimes4}\) in both directions, with forward every finite moment and reverse \(q<2\). This is a composition of P25/PR and GKS/Lebowitz; the probability measures and their constants are explicit.
- **SL's response \(L^q\) consequence:** valid as written, but it also follows more directly from A1 and PR because \(d\Xi/d\rho^4=r_{ax}r_{by}+r_{ay}r_{bx}\). It is a new composition/application, not the first response-mark domination or localization.
- **SL's retained first-separation region:** the simultaneous macro-separation, bounded initial density factors, and SRB high later amplification/small residual correlation conditions are an explicit useful combination. Its mark-localization part has the stronger ME+H bound A9, and the late amplification part retains SRB/FB attribution.
- **SL's fixed-tuple/common-prior pairing-kernel comparison:** SL20's raw switching and marked sectors come from ES. SL21--SL24 provide the explicit fixed-tuple overlap and its common-prior PR estimate. They do not create the original sector separation or a q-only recovery theorem.

Accordingly a public additive statement should say that batch21 **combined** prior-moment comparison and first-separation constraints, building on the previously proved ME four-mark response law. It should not present four-mark response domination, Gaussian-window localization, or the original/inserted pair diffusion as first obtained by unit 3.3.4. No unit ranking enters this judgment.

## 5. Suggested additive public wording

“补读 Ising 3.3.1 的 P23 ME 全文及其完整独审后，确认 ME7--ME17 已先证明原 first-color response 的四标记边缘、cross-Wick domination 与 \(O(\delta)\) missing mass；ME19--ME23 已给全实尺度 Gaussian 标记尾部及原 pair/target pair 的近邻预算。第21批 SL 使用 HR 的 predictable interface 重新接合该边缘，但不能把这些基础局部化归为新结果。SL 的新增范围应限定为 P25/PR 的双向四源先验矩、与 SRB 同一 first-separation 高放大区域的组合，以及明确同先验配对 kernel 分离。ME+同H包络还把SL15的近邻上界直接加强为 \(C(\epsilon+R^{-1})^{3/2}\)。原冻结稿及独审按原阅读记录保留，此补记追加来源与更强估计，不追改历史字节。”

This proposed wording is a source correction and theorem-composition note, not a retraction of SL's true formulas or a claim of a new independent ME review. The original critical positive-amplitude and conformal-limit gaps remain unchanged.

