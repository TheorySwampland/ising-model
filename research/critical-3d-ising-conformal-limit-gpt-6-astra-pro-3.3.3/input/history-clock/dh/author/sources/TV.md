# Original NS total variation: all source odds in the projected payment

2026-10-08 UTC. Ising 3.3.4, audit_native. **Author-frozen analytic manuscript; awaiting a nonauthor review.** This note keeps the original fixed-order NS policy and the two actual stopped laws of frozen N-v2. It does not use the proposed charge-priority policy. No repository file or frozen input is changed.

The new combination uses total variation instead of logarithmic divergence. The local endpoint-projected payment at all positive source odds is adopted from P and audit_scale's frozen T-v2, with the parallel discovery disclosed below. The additional result is that a strict initial-overlap margin and the actual separating event force a nonzero remaining transverse mixed response on a small-deficit H branch. This is an averaged statement in the real original experiment, not a rare-record counterexample. An upper payment for that remaining response is still open.

## 1. Exact unchanged laws and conventions

Use frozen N-v2's connected finite free cubic boxes, and its original infinite critical free cubic state at a fixed real full-Gaussian width. Coupling tangent is the fixed \(t=\tanh\beta_c\in(0,1)\); finite algebra also holds with any fixed homogeneous positive finite coupling. Let \(w\ge0\) be nonzero, summable in the infinite setting, and put
\[
 V=\langle X_w^2\rangle,\quad
 \delta=-\kappa_4(X_w)/(2V^2),\quad
 c=3-2\delta,\quad
 \pi_{ab}=w_aw_bG_G(a,b)/V.
 \tag{TV1}
\]
The original completed NS law is \(\mu\). Its physical pair has prior \(\pi\), its currents have sources \((a\triangle b,0)\), and its fixed vertex/incident-edge policy queries both colors synchronously. Add an independent target pair \((x,y)\sim\pi\) only as an index. This probability is P. Q has four-mark prior
\(\chi_4/c\), where \(\chi_4=w_aw_bw_xw_y g_G(abxy)/V^2\), and the genuine current sources \((a\triangle b\triangle x\triangle y,0)\), with the same nominal query policy.

Both laws stop normally when both nominal sources are empty, or stop before the first queried-edge deletion that would separate x,y, whichever comes first. This is N-v2's common stopping time T. In particular, the separating parity answer is not observed. Its event is \(E_{\rm sep}\). Fixed-source finite lifetime, exact terminal absolute continuity and UI are the adopted N-v2 theorem, with
\[
 \frac{dQ_T}{dP_T}=\frac{r_T^{xy}}{cG_G(x,y)},\quad
 P_T|_{E_{\rm sep}}=L,\quad cQ_T|_{E_{\rm sep}}=K,
\]
\[
 d:=P_T(E_{\rm sep})=L(1)\le l\le\delta,\qquad
 Q_T(E_{\rm sep})=m/c,\quad m=2-2\delta+l.
 \tag{TV2}
\]
Here \(l=E_\mu[1-V_{H_\tau}(w)/V]\), and all residual graphs and sources come from the unchanged original record. Source sets use symmetric difference, physical occurrences are retained, and zero source coefficients are omitted only from zero-mass prior support.

The total-variation convention is \(\operatorname{TV}(P,Q)=\sup_A|P(A)-Q(A)|=\frac12\|P-Q\|_1\). For two Bernoulli laws it equals \(|p-q|\), without an extra factor two.

## 2. A strict overlap already present in the initial laws

Under \(P_0=\pi_{ab}\pi_{xy}\), define
\[
 a_0=\frac{g_G(abxy)}{G_G(a,b)G_G(x,y)},\qquad
 Y=a_0-1\ge0,\qquad
 B=E_{P_0}\min(c-1,Y).
 \tag{TV3}
\]
The sign follows from GKS applied to the two even spin products, including repeated physical labels reduced modulo two. Connectedness makes all initial two-point denominators positive on the source support. Direct source summation gives \(E_{P_0}a_0=c\), hence \(EY=c-1\). The Lebowitz inequality and \(\langle X_w^4\rangle\ge V^2\) give \(0\le\delta\le1\), so \(1\le c\le3\). Since \(dQ_0/dP_0=a_0/c\), the exact initial overlap is
\[
 \begin{aligned}
 1-\operatorname{TV}(Q_0,P_0)
 &=E_{P_0}\min(1,a_0/c)\\
 &=\frac{1+B}{c},\qquad
 \operatorname{TV}(Q_0,P_0)=\frac{c-1-B}{c}.
 \end{aligned}
 \tag{TV4}
\]
This improves the crude overlap \(1/c\) by retaining the nonnegative quantity B. When \(c>1\), \(EY=c-1>0\) makes B strictly positive; when \(c=1\), Y and B vanish almost surely and the initial laws coincide. No independence under Q is used.

Now restrict only the uniform conclusion to the same H family as N5. Fix one \(p\in(1,2)\). N5 gives \(E_{P_0}(a_0/c)^p\le C_p\). Thus, with \(M_p=3^pC_p\),
\[
 E_{P_0}Y^p\le E_{P_0}a_0^p\le M_p.
\]
Assume \(0<\delta\le1/2\), equivalently \(2\le c<3\), so \(EY=c-1\ge1\). The strict positivity at a fixed finite or summable source is the existing N-v2 boundary statement; no scale-uniform deficit is being assumed. Set
\[
 A_p=(2M_p)^{1/(p-1)}\ge1,\qquad
 \beta_H=\frac1{2A_p}>0.
 \tag{TV5}
\]
Here \(C_p\ge1\) because \(E_{P_0}(a_0/c)=1\), so in particular \(A_p\ge1\). Then \(E[Y;Y>A_p]\le M_p/A_p^{p-1}=1/2\). As \(c-1\ge1\), and \(\min(1,y)\ge y/A_p\) for \(0\le y\le A_p\), it follows that
\[
 B\ge E\min(1,Y)
 \ge A_p^{-1}E[Y;Y\le A_p]\ge\beta_H.
 \tag{TV6}
\]
All constants here are uniform on that stated H family. The exact TV4 needs no H hypothesis, but the new scale-uniform positive lower bound TV6 does. This does not assert an intersection of H with an arbitrary Gaussianizing sequence.

## 3. Full-history TV requires an actual local discrepancy

At an allowed nonbridge query, let \(p_k,q_k\) be N7's original and shifted first-color odd probabilities. The second-color kernel is identical, so the two-color answer-kernel TV is \(|q_k-p_k|\). At any allowed bridge the forced answers coincide and its contribution is zero. Define the nonnegative extended expectation
\[
 \mathcal J=E_Q\sum_{k<T,\ e_k\text{ nonbridge}}|q_k-p_k|.
 \tag{TV7}
\]

For a finite horizon, add and subtract the law with Q's existing prefix distribution and P's next kernel. Contraction of TV under a probability kernel gives
\[
 \operatorname{TV}(Q_{0:n+1},P_{0:n+1})
 \le \operatorname{TV}(Q_{0:n},P_{0:n})
      +E_Q\operatorname{TV}(Q_{n+1}(\cdot\mid\mathcal F_n),
                            P_{n+1}(\cdot\mid\mathcal F_n)).
\]
Keep a deterministic empty answer after stopping. Iteration and monotone convergence of the nonnegative right-hand sum show
\[
 \operatorname{TV}(Q_T,P_T)
 \le\operatorname{TV}(Q_0,P_0)+\mathcal J.
 \tag{TV8}
\]
The left-hand limit follows either from TV on increasing sigma fields or directly from the fixed-R UI density in N2: \(E_P|Z_{n\wedge T}-1|\to E_P|Z_T-1|\). No finite mean lifetime is needed. The expectation of the local kernel discrepancy is under Q, not under P. This standard telescoping bound is a probability mechanism, not a novelty claim.

The real separating event in TV2 also gives
\(\operatorname{TV}(Q_T,P_T)\ge m/c-d\). Subtract TV4 and use \(m-(c-1)=l\). Thus
\[
 \boxed{\quad c\mathcal J\ge B+l-cd\ge B-(c-1)l.\quad}
 \tag{TV9}
\]
In particular, on the small-deficit H branch,
\[
 \mathcal J\ge\frac{\beta_H-(c-1)\delta}{c}.
 \tag{TV10}
\]
A negative right side can be replaced by zero. Unlike N10's logarithmic cost, this is a positive constant requirement as \(\delta\to0\). It comes from the excess initial overlap B, not merely from applying a KL lower bound to Pinsker in an invalid direction.

## 4. Endpoint-projected TV is paid without any anchor threshold

Fix an actual nonbridge e=uv and write \(D=H-e\), \(S=S_{1,k}\),
\[
 \gamma=G_D(u,v)>0,\quad a=g_D(S)>0,\quad
 b=g_D(S\triangle uv)>0,\quad p=tb/(a+tb).
\]
For a feasible target pair in the component of e, put
\[
 a_{xy}=g_D(S\triangle xy),\quad
 b_{xy}=g_D(S\triangle uv\triangle xy),\quad
 g=G_D(x,y),\quad h=g_D(uv\triangle xy).
\]
The actual source-weighted one-step TV is
\[
 J_{xy}=r_H^{xy}|q_{xy}-p|
 =\frac{t|a b_{xy}-b a_{xy}|}{(a+tb)^2}.
 \tag{TV11}
\]
This follows by direct common-denominator cancellation from P3. All symbols here refer to the original actual residual graph, not a new source kernel.

Use the canonical endpoint coefficients from frozen P5:
\[
 A=\frac{a-\gamma b}{1-\gamma^2}\ge0,\qquad
 B_* =\frac{b-\gamma a}{1-\gamma^2}\ge0.
 \tag{TV12}
\]
The notation \(B_*\) distinguishes this coefficient from the initial-overlap B in TV3. Define comparison target numerators \(a^0_{xy}=Ag+B_*h\), \(b^0_{xy}=Ah+B_*g\), and let \(J^0_{xy}\) be TV11 with these comparison numerators. They need not equal the actual target numerators.

The following bound is the TV content of P's enhanced-edge calculation and is explicitly proved as T-v2 T9:
\[
 \boxed{\quad J^0_{xy}\le t^{-2}
            [G_H(x,y)-G_D(x,y)]\quad}
 \tag{TV13}
\]
for every feasible S and target, with **no lower bound on \(\gamma\), no source-odds cutoff, and no projection-error assumption**.

For completeness, the direct T-v2 proof uses
\[
 a b^0_{xy}-b a^0_{xy}=(A^2-B_*^2)(h-\gamma g),\qquad
 \Delta_{xy}=\frac{t(h-\gamma g)}{1+t\gamma},
\]
and therefore
\[
 J^0_{xy}=\Lambda\Delta_{xy},\qquad
 \Lambda=\frac{|A^2-B_*^2|(1+t\gamma)}
 {[A(1+t\gamma)+B_*(\gamma+t)]^2}.
\]
If \(A\ge B_*\), then \(\Lambda\le(1+t\gamma)^{-1}\le1\). If \(B_*>A\), then \(\Lambda\le(1+t\gamma)/(\gamma+t)^2\le t^{-2}\); the last function decreases for \(0\le\gamma\le1\), since its derivative has numerator \(t^2-2-t\gamma<0\). The boundaries \(A=0\), \(B_*=0\), and \(A=B_*\) are included, with \(\Lambda=0\) in the last case. The feasible source gives \(A+B_*>0\). This proof uses no auxiliary change to the actual NS graph or query kernel.

In particular, whenever the actual mixed projection identities P7 hold, \(J=J^0\) is paid at **all** source odds. The logarithmic anchor factor in P17 is needed for KL; it is absent from the actual TV identity. This does not assert that source-projection identities hold for all queries.

## 5. Exact conversion into the original ordinary-loss account

For every original nonbridge prefix the N1 density, multiplied by P's independent target prior, cancels the original correlation:
\[
 \frac{r_k^{xy}}{cG_G(x,y)}
 \frac{w_xw_yG_G(x,y)}V
 =\frac{w_xw_y r_k^{xy}}{cV}.
\]
Consequently the unchanged original complete record gives
\[
 c\mathcal J=\frac1V E_\mu\sum_{k<\tau,\ e_k\text{ nonbridge}}
                         \sum_{x,y}w_xw_yJ_{xy,k}.
 \tag{TV14}
\]
Targets in another residual component have the same answer kernel under source toggling, hence zero cost; targets in different components are infeasible and omitted. Diagonal targets have zero cost. A currently connected pair cannot have separated earlier because edges only disappear. These facts justify the exact target restriction in TV14 and the absence of a hidden future-event conditioning.

Define
\[
 \mathfrak U=\frac1V E_\mu
 \sum_{k<\tau,\ e_k\text{ nonbridge}}
 \sum_{x,y\in C(e_k)}w_xw_y[J_{xy,k}-J^0_{xy,k}]_+.
 \tag{TV15}
\]
All terms are nonnegative. From TV13, the ordinary drop telescope and \(l\le\delta\),
\[
 \boxed{\quad
 0\le\mathfrak U\le c\mathcal J
 \le\mathfrak U+t^{-2}l
 \le\mathfrak U+t^{-2}\delta.
 \quad}
 \tag{TV16}
\]
This is an exact ordinary original-law account up to its displayed paid additive bound. It holds at every fixed real Gaussian width, not only on H. No averaging under Q has been replaced by unweighted averaging under P: TV14 contains the necessary source ratio explicitly.

The entire canonical contribution, including extreme source odds, is now paid. The residual \(\mathfrak U\) can still be large at extreme odds through the actual mixed correlations; TV16 does not assert that extreme odds never cause information. It removes the need for a separate cutoff sector or a standalone inverse-anchor budget in this TV comparison.

## 6. A transverse mixed residual, with pure mass errors removed

Let the actual failures of P7 be
\[
 E_{xy}=a_{xy}-a^0_{xy},\qquad
 F_{xy}=b_{xy}-b^0_{xy}.
\]
The reverse triangle inequality in the scalar determinant gives
\[
 [J_{xy}-J^0_{xy}]_+
 \le \frac{t|aF_{xy}-bE_{xy}|}{(a+tb)^2}
 =:\mathcal T_{xy}.
 \tag{TV17}
\]
Equivalently, for the two-coordinate vectors of P22,
\(J(z)=|(1-p)z_1-pz_0|\); the error tests only their component transverse to the base parity vector \((1-p,p)\). If the comparison error is a scalar multiple of that vector, its total mass can be nonzero while \(\mathcal T_{xy}=0\). Thus this bound is more selective than replacing the error by its full \(\ell^1\) mass. No sign of either E or F is assumed.

Set the real original-law functional
\[
 \mathfrak W=\frac1V E_\mu
 \sum_{k<\tau,\ e_k\text{ nonbridge}}
 \sum_{x,y\in C(e_k)}w_xw_y\mathcal T_{xy,k}.
 \tag{TV18}
\]
Then \(0\le\mathfrak U\le\mathfrak W\). Combining TV9 and TV16 yields
\[
 \boxed{\quad
 \mathfrak W\ge\mathfrak U
 \ge B-(t^{-2}-1)l-cd
 \ge B-(t^{-2}+c-1)\delta.
 \quad}
 \tag{TV19}
\]
In particular, on the same small-deficit H family,
\[
 \boxed{\qquad
 \mathfrak W\ge\mathfrak U
 \ge \beta_H-(t^{-2}+2)\delta.
 \qquad}
 \tag{TV20}
\]
One may replace a negative lower bound by zero. The mass normalization in \(\mathfrak U,\mathfrak W\) is \(1/V\), not \(1/(cV)\); this accounts for the absence of c in front of \(\beta_H\).

Therefore every hypothetical \(\delta_R\to0\) sequence within this H family must retain a nonvanishing original-law averaged transverse mixed response. Pure endpoint-projection models, even with arbitrarily extreme source odds, cannot alone account for the required history discrepancy. In contrast with an arbitrary conditional record, this is a necessary annealed statement about the real original history law.

An upper estimate \(\mathfrak W\le C_*\delta\), or the weaker corresponding estimate for \(\mathfrak U\), would now imply
\[
 \delta\ge\frac{\beta_H}{C_*+t^{-2}+2}
 \tag{TV21}
\]
on its \(\delta\le1/2\) portion. For \(\delta>1/2\) the same displayed floor holds trivially because \(\beta_H\le1/2\) and \(C_*+t^{-2}+2>3\), where \(C_*\ge0\). Such an upper estimate is **not proved here**. The assertion is only a sufficient next criterion; it is not claimed equivalent to a deficit floor. H-to-all-real transfer, pure-power normalization, uniqueness and full conformal covariance remain separate open obligations.

## 7. Fixed-source passage and law distinctions

TV3--TV4 and the finite-horizon TV argument are directly statements on the actual countable laws in N-v2. N's finite terminal cylinders and fixed-source UI justify TV8 in the infinite original model, without continuity claims for unbounded entropy. The initial moment bound is invoked only at the point where H-uniform \(\beta_H\) is needed.

For a fixed feasible prefix, the source denominators a,b are positive, correlations are at most one, and the Gaussian target sum is finite. Thus every local target sum in TV11--TV18 is well-defined. All accumulated costs and remainders are nonnegative; they may be infinite. Tonelli, the fixed-source current passage and the ordinary loss telescope give TV14--TV20 without requiring a finite mean stopping time. The comparison coefficient bound TV13 is uniform even when an anchor tends to zero; no limiting inverse anchor is introduced.

The four-source Q used here is the unconditioned N probability with initial \(\chi_4/c\). Peer IP instead calls \(K/m\) its Q, an actual response-selected original-record law supported on separation. IP proves conditional-history entropy and TV after a different initial-mark equalization. Those are useful prior results, but its selected law is not assigned N7's bare changed-current Bernoulli kernel here. No first-separation conditioning is silently inserted into the local TV telescope. The exact law distinction is retained throughout.

## 8. Inputs, parallel work and actual reading scope

The main inputs are frozen N-v2 (`next-batch-native-nonbridge-likelihood-v2.md`, 26982 B, blob `9c0e770c037ee8761b78518038f82f69f725e84b`, SHA256 `2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8`) and its complete root review (blob `3b137dfc89c7c1022a6b9f404083667d23b4bc3b`). Native authored N and read that entire review only as an author transcription check; this is not an independent re-review of N.

P, `next-batch-source-projected-nonbridge-payment.md`, was freshly read in full, P1--P33 and §§1--12: 25340 B, 425 LF, blob `cfec67389d8d896345837722f4c12851c8750f0d`, SHA256 `6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9`. Root reports a completed response review; this branch has not freshly read that review. TV12--TV13 reuse P's exact canonical coefficients and the all-odds TV version of its two source branches. No priority claim is made for those local projection mechanisms.

The adopted local refinement is audit_scale's frozen `next-batch-transverse-nonbridge-payment-v2.md`, blob `de29179386c3c5e8e4a95217817c60acc0351d65`, SHA256 `febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9`. Its complete T1--T25 and §§1--8 were freshly read here, including the explicit finite nonnegative constant in its approximate paid sector. The original T version was also read fully; the retained local T6, T9, T22 and T25 formulas are unchanged. T-v2's exact determinant, direct coefficient proof and original-law transverse interface are inputs, not a new independent proof claim by this note's author. Its nonauthor review was in progress when this note was frozen; this note does not certify or add a review vote for T.

During parallel continuation, audit_scale developed the local source-weighted TV quantity and transverse determinant while working on its sharper mixed-response bound; native independently identified the local TV payment while pursuing a full-history lower bound. The overlap was identified explicitly during those exchanges. This note's additional combination is the strict initial-overlap margin TV4--TV6, its full original-history use TV8--TV10, and the annealed lower consequence TV19--TV21. The local determinant algebra and projected payment are credited to P and T-v2, with the parallel observation disclosed; no competing priority is claimed. Scale has not authored or independently reviewed the full-history argument in this note. Root requested the full history/stopping proof and the exact scope of the initial margin; that was development and scope feedback, not nonauthor review.

For current law and policy checking, the own `work/native-two-parity-stopping-batch14.md` was freshly read in full, NS1--NS23 and its verification appendix (blob `752eb35dc455cb9465d91a05a6bc9d17e31bbd73`). The peer `work/killed-source-critical-passage.md` (KS, blob `4a6364627a0be2342d4c55373f211c8c0470926e`) and `work/single-stop-prediction-budget.md` (SP, blob `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5`) were freshly read in full. Their earlier fixed pins and inherited primary-source scope remain unchanged. No ancestor checker or external critical-current paper was freshly audited or run.

Peer IP, `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-conditional-prefix-information.md`, was freshly read in full from the exact cache pinned to `90deb74b99565ced4f941b29e8a9e9c0ab797f87`: 19400 B, 490 LF, blob `4bfd30235d994c7bf39717ea43abd9be8f0f9048`, SHA256 `c95d057fcb94b351d8d6137bc276bf5fb9b77c7d856ed52b22afcb0b89d740fb`. Its P26 report was read only through LF120; the all-real-capacity main was searched for headings only, and the P26 review was not read in this branch. No result from those unread proof portions is an input to TV1--TV21.

The earlier PR/SL initial moment inputs keep N-v2's documented full-reading and H scope; they were not redone as a new all-source audit. A search and bounded read of other policy references, including RC through LF230, served only to locate NS4 and is not an additional mathematical premise.

No mathematical code, finite enumeration or simulation was written or run. Hash calculations only check byte identity. The current note is an author-frozen analytic manuscript awaiting a nonauthor review. It does not prove the original positive critical fourth-amplitude bound or solve the non-Gaussian conformal-limit problem.
