# Independent review: transverse nonbridge payment, version 2

Ising 3.3.4, audit_response, 2026-10-08 UTC. Scratch-only complete nonauthor review of audit_scale's T1–T25. The reviewer did not develop the transverse determinant, secant payment, finite illustration or annealed interface. Previous independent review of P is shared input, not participation in the T proof. No repository or author manuscript is edited by this review.

**Final verdict: PASS for the frozen version 2.** The one review-requested clarification is that the approximate payment constant in T19 must satisfy L≥0. The author preserved version 1 and changed only this phrase in version 2. No formula or mechanism was revised. The proof pays a specified actual source/target sector and identifies an unpaid original-law transverse occupation sum. It does not pay that sum or establish critical positive amplitude.

## 1. Exact versions and reading scope

| File in /workspace/scratch/8e5a123ef71e/ | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| next-batch-transverse-nonbridge-payment.md, preserved v1 | 18,645 | c025971dcb82f5e2f23ef312e7626c5b0af48eaf | 41608eb360c437212244382e0d6f41f4e27ff9204e7a8803ee2154ea7dd6bd97 |
| next-batch-transverse-nonbridge-payment-v2.md, adopted final | 18,649 | de29179386c3c5e8e4a95217817c60acc0351d65 | febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9 |
| next-batch-source-projected-nonbridge-payment.md, P input | 25,340 | cfec67389d8d896345837722f4c12851c8750f0d | 6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9 |
| review-next-batch-source-projected-nonbridge-payment.md, earlier complete P review | 20,679 | 5f2be62d4721b267cec08e2abd8eda187b150392 | c38520560dbe153e6dfef4774e090561b71c0a4ce468b51a6e35a5d6563f266b |

Both T versions have 277 LF and no CR. The complete version-1 main was read: all sections 1–8, T1–T25, fixed-source prose, development disclosures and limitations. The exact v1-to-v2 diff was then independently read. It consists solely of replacing “for a fixed finite L,” by “for a fixed finite L≥0,” after T19. This is the complete adopted v2 scope via full v1 plus its entire verified diff, not a claim that only a summary was examined.

The author's separate transverse-nonbridge-payment-version-record.json was also read completely and checked against the actual two files: 1,577 bytes, 32 LF, no CR, blob 36c5f9049b4ea005e1c4d2ba0d3b776713844af4, SHA256 ea9e9a4ec7fa8a0815039269c3b2d7ffd6d2be60e5c98b6d693afb02e84af418. It records the original preserved v1, final v2, sole four-byte replacement, its review origin, and absence of mathematical executions. Its historical “awaiting review” status is retained as author-stage metadata.

P and its complete review were freshly completed in the immediately preceding review task. The following N-v2 main and existing root review were also read completely during that task; sections 1–2 of N-v2 were additionally reopened for the present exact-law/stopping comparison:

- Own unit work/stopped-nonbridge-information-batch22.md: blob 9c0e770c037ee8761b78518038f82f69f725e84b; SHA256 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8; 26,982 bytes.
- Own unit work/review-stopped-nonbridge-information-batch22.md: blob 3b137dfc89c7c1022a6b9f404083667d23b4bc3b; SHA256 bf6d0bbd23cc7c97d728a31da7611a705de073e0060a4dbd070ce50fdde4fc19; 17,757 bytes.

These files are under /workspace/scratch/8e5a123ef71e/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/. No fresh full reread of all HR/KS/SL/PR ancestry, N's historical v1-to-v2 changes, or every SRB result is claimed. The stopped-law and fixed-source inputs remain those explicitly adopted and reviewed upstream.

The peer331 conditional-prefix information manuscript cited by the author was not freshly read by this reviewer and is not a mathematical input to T. In particular its terminal response law K/m is not silently adopted as N's Q. Native's unfinished full-history TV lower bound and proposed different query policy were not read or used. No mathematical program, checker, parameter scan or simulation was run; hash and diff operations only checked file identity.

## 2. Arbitrary feasible sources and target-mass boundaries

The local quantities a,b and the first-current parity kernels agree exactly with P and N. A nonbridge deletion preserves graph components and source feasibility, so a,b>0. GKS supplies gamma≤b/a≤gamma^-1 and therefore the canonical endpoint coefficients A,B are nonnegative. They cannot both vanish. Neither a two-point residual source nor an altered exploration policy is assumed. Feasible sources can have arbitrary even cardinality with componentwise parity respected.

For the actual target sector, repeated labels are reduced by symmetric difference. A target in the queried component is feasible; a target in another component has identical parity kernels and zero cost; a split target is excluded by pre-separation feasibility. Diagonal targets also have zero cost. These conventions are inherited by every target sum in the change-of-measure identity.

The extension to nonnegative target numerators is valid. If their sum is zero, both are zero and the weighted signed difference, determinant and weighted entropy are zero. Any choice of the irrelevant q then yields the same cost. At positive target mass q can reach 0 or 1 in the algebraic extension, while the base p remains in (0,1). The entropy endpoint conventions are finite and unambiguous. Actual positive finite-coupling feasible sectors are interior, but the proof does not need that stronger target property.

## 3. The determinant and the canonical coefficient

Direct expansion gives
\[
 a b^0-b a^0
 =(A+B\gamma)(Ah+Bg)-(A\gamma+B)(Ag+Bh)
 =(A^2-B^2)(h-\gamma g).
\]
Since actual target numerators differ by E and F, the full determinant is
\[
 D=D^0+aF-bE.
\]
No joint projection or target factorization was used to derive this identity.

The weighted parity difference is also exact before taking absolute values:
\[
 r(q-p)=\frac{tb_{xy}}N
 -\frac{tb(a_{xy}+tb_{xy})}{N^2}
 =\frac{t(ab_{xy}-ba_{xy})}{N^2}.
\]
Thus J=r|q−p| is exactly t|D|/N². This is the one-step TV between the first-current Bernoulli kernels multiplied by the actual response ratio. The second-current kernel is identical in both laws, so tensoring it adds no TV difference or conditional KL.

GKS gives the ordinary deletion drop
\[
 \Delta_{xy}=\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
\]
Consequently the canonical J is exactly Lambda times that drop, with Lambda as in T8. The bound Lambda≤t^-2 is valid in every branch:

- If A≥B, the numerator is at most A²(1+tγ) and the denominator at least A²(1+tγ)²; hence Lambda≤1/(1+tγ)≤1.
- If B>A, Lambda≤(1+tγ)/(γ+t)². The derivative in γ has numerator t²−2−tγ<0, so its supremum on [0,1] is t^-2.
- At A=B>0 the numerator vanishes. Pure A=0 or B=0 is included; neither proof divides by a coefficient that can vanish in its branch.

The equality J0=Lambda Delta is undivided in Delta, so zero ordinary drop is covered. Applying the triangle inequality to the determinant gives T10 without any source-anchor threshold. It does not imply an averaged bound until the actual change of measure is made.

## 4. Both entropy secants and the effective-anchor restriction

For fixed 0<p<1, q↦KL(Ber(q)||Ber(p)) is convex, equals zero at p, and has endpoint values log(1/(1−p)) at q=0 and log(1/p) at q=1. A convex function lies below each chord on its corresponding interval. Hence T12 has the correct two coefficients and both directions:
\[
 {\rm KL}(q\|p)\le
 \frac{\log(1/p)}{1-p}(q-p)\quad(q\ge p),
\]
\[
 {\rm KL}(q\|p)\le
 \frac{\log(1/(1-p))}{p}(p-q)\quad(q\le p).
\]
Equality at q=p and the applicable endpoint confirms the secant constants. The result is not a one-sided bound incorrectly applied when the source branch reverses the order of p and q.

The function f(x)=log(1/x)/(1−x) decreases: its derivative has the sign of 1−1/x−log x≤0. Therefore p,1−p≥lambda bounds both secants by f(lambda). On zeta=min(b/a,a/b)≥eta,
\[
 p\ge\lambda_\eta=\frac{t\eta}{1+t\eta},\quad
 1-p\ge\frac{\eta}{t+\eta}\ge\lambda_\eta,
\]
where the last step is equivalent to t²≤1. Also 0<lambda_eta<1/2. This proves T14–16 with the stated simultaneous constant.

The bound depends on the base original parity p, not on any lower bound for the target parity q or its source ratio. There is no lower bound on gamma. Without zeta≥eta the exact C(p) bound remains true, but its lack of a uniform constant is correctly retained.

## 5. What the larger sector means and the one revision

When W=aF−bE=0, one has F=(b/a)E. In vector form,
\[
 \frac{(a_{xy},tb_{xy})-(a^0_{xy},tb^0_{xy})}{N}
 =\frac Ea(1-p,p).
\]
Thus the discrepancy is parallel to the base probability vector. Its scalar can have either sign while the actual vector remains nonnegative. It leaves the determinant and weighted TV unchanged. Actual and canonical masses may differ, so equality of determinants does not imply I≤I0. The manuscript explicitly avoids that false inference and uses the secant bound directly.

P's projection sector E=F=0 is contained in W=0. T18 therefore genuinely extends the algebraically certified payment criterion. Under the approximate criterion t|W|/N²≤L Delta, T16 proves a local coefficient C_eta(t^-2+L).

Version 1 stated only that L was fixed and finite. To enlarge the selected ordinary drop sum to the complete nonnegative telescope using this coefficient, its sign must be controlled. Interpreting L as an upper-bound constant naturally means L≥0, but this needed to be explicit: if arbitrary negative L were allowed, an empty or zero-drop sector would satisfy T19, while a sufficiently negative coefficient could make the claimed final upper bound negative when l>0.

The reviewer reported this exact boundary. The author preserved v1 and made the sole v2 change L≥0. With that condition the local and annealed approximate-sector bounds are correct. No mathematical program or additional example was requested or needed.

## 6. The square-plus-leaf example and its actual scope

For the stated square and pendant leaf, after deleting the queried square edge ou the remaining square is a path. The leaf variable Z=σ_oσ_z is independent of the square spins, by the coordinate change σ_z↦Z, and has mean alpha. Therefore
\[
 a=\alpha,\ b=\alpha\gamma,\ A=\alpha,\ B=0,\quad
 g=\alpha,\ h=\alpha\gamma,\quad
 a_{xy}=1,\ b_{xy}=\gamma.
\]
The residuals are E=1−alpha²>0 and F=γ(1−alpha²), so P's exact target factorization fails. Nevertheless aF−bE=0. The ordinary target covariance is alpha before and after deleting the square edge, so Delta=0. Both parity probabilities are tγ/(1+tγ), hence I=J=0.

Strictly positive original source weights give positive probability to both physical pair (o,z) and independent indexing target (o,z). A legal finite policy can query ou first at charged vertex o. Both current sectors are feasible because the edge is a nonbridge, including the shifted source with repeated labels cancelling. Thus this is a genuine finite initial prefix, not a substitute abstract law.

The example proves strict inclusion of the **E=F=0 projection sector** in the W=0 sector. P's general L1 comparison-error upper bound is positive on this pure mass discrepancy, but P's exact positive-excess residual [I−I0]_+ is itself zero here, since I=I0=0. The new example must not be reported as a counterexample to that exact residual or as proving positive-cost capture beyond P. The author's actual wording attributes the unnecessary charge to P's general L1 bound and correctly states the zero cost.

The graph is a lattice subgraph but not the initial connected free cubic box. It supplies no critical-prefix frequency, no positive macroscopic information and no critical counterexample.

## 7. Original prior cancellation and the complete local-TV interpretation

N's P samples the original physical pair and NS record under mu, plus an independent target with prior w_xw_y G_G(x,y)/V. Its Q samples the normalized initial four-source law chi4/c and the genuine changed first current, with the same nominal policy and pre-separation stop. Its prefix RN density is
\[
 Z_k=\frac{r_H^{xy}}{cG_G(x,y)},\qquad c=3-2\delta.
\]
Q here is not the terminal first-killing response law K/m. Their normalizations and record spaces must not be interchanged.

Multiplying by the unchanged target prior gives the exact cancellation
\[
 \frac{w_xw_yG_G(x,y)}V
 \frac{r_H^{xy}}{cG_G(x,y)}
 {\rm KL}(q\|p)=\frac{w_xw_y}{cV}I_{xy}.
\]
The same calculation replaces KL and I by |q−p| and J. On a nonbridge query, a currently connected target could not have separated at an earlier deletion; its common pre-separation record is still active. Targets in other remaining components have zero query cost, and already split pairs are omitted. This proves T21's equality with the prescribed stopping indices and all feasible predictable target sectors.

The sectors use only the known prefix, original source and target labels. No imminent answer or future terminal event is conditioned on. The coefficient zeta and the queried-edge quantities a,b are independent of the chosen target pair, so they can be taken outside the target sum.

Summing T16 and enlarging only the right-hand ordinary-drop sum yields exactly T24:
\[
 \mathcal I_{\ge\eta}\le
 \frac{C_\eta}{ct^2}l+
 \frac{C_\eta}{cV}E_\mu
   \sum_{\text{nonbridge},\,k<\tau}
      1_{\{\zeta_k\ge\eta\}}\mathcal A_k^\perp.
\]
Here the ordinary telescope is E_mu Σ Delta_k/V=l≤δ. It is not the cut mass d_cut. On W=0 the second term vanishes over the selected sector; under T19 with L≥0 it gives the claimed C_eta(t^-2+L)l/c bound.

Applying T10 before any anchor restriction similarly proves T25:
\[
 E_Q\sum_{\text{nonbridge},\,k<T}|q_k-p_k|
 \le\frac l{ct^2}
   +\frac1{cV}E_\mu\sum_{\text{nonbridge},\,k<\tau}
      \mathcal A_k^\perp.
\]
The left side is the sum of one-step conditional total variations, averaged under Q. It is not the total variation distance of the completed stopped-record laws. No history lower bound or different query policy is required to prove this upper interface, and none has been pre-adopted.

## 8. Fixed-source passage, extended quantities and remaining gap

At each actual fixed prefix, source numerators and A,B are finite, N>0, and bounded spin moments with summable original weights make the target sum finite. No uniform prefix-independent inverse-source lower bound is assumed. The entire expected time sum may still be infinite.

The proof applies pointwise to the actual limiting prefix quantities supplied by N. It does not pass the discontinuous zeta-threshold indicator through weak convergence without justification. Once the actual prefix RN identity is available, the target and time sums are nonnegative. Tonelli and the original telescope prove the bounds as extended inequalities. A finite expected lifetime is unnecessary, and the appearance of a spatially finite target sum at each step does not prove a finite occupation sum.

Every main boundary was checked: zero target mass; q=0 or 1; Delta=0; A=B; A=0 or B=0; target pairs outside the query component; repeated labels; arbitrary feasible source cardinality; and the nonnegative approximate constant. Nothing requires all residual sources to have two points.

The substantive gain is a direct transverse error proportional to |aF−bE|, with no log of target mass divided by error. Its new occupation term still has actual source denominators and has not been bounded by l or δ. The entropy estimate also retains an extreme-source-odds region when a uniform secant constant is desired. Neither disappearance of the pure mass error nor the finite leaf example supplies the missing averaged bound.

Accordingly T-v2 passes complete independent mathematical review within its explicit finite and inherited fixed-source critical scope. The review does not establish the positive critical fourth-deficit floor, an all-real-scale transfer, a fixed-power unique scaling limit or full Möbius covariance. All author-frozen inputs remain unchanged except the separately preserved, explicitly identified v2 clarification.

