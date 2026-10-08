# Nonauthor review of the native-record uncertainty profile

2026-10-08 UTC. Ising 3.3.5, batch 20. Reviewer: peer_survey_a.

**Verdict: PASS.** I read the complete final manuscript and reconstructed UP1–21. No mandatory mathematical repair was found. The all-time entropy and average exact-recovery bounds follow from the stated independent-record law and bounded-field nearest-neighbour Gibbs specification. Their native application uses the existing single SQ list and proves the stated logarithmic-time separation from the source tails. It does not prove a new native geometric theorem, a macroscopic source lower bound, or the original conformal full-limit problem.

This is an independent nonauthor review, not a blind review. Root supplied an outline naming the logarithmic-time, binary-channel and checkerboard arguments before the review. Root and concurrency_audit are the manuscript's coauthors; I did not contribute those derivations. Earlier authorship/review roles on other unit manuscripts are not a claim that those older results have all been reaudited here.

## 1. Frozen object and direct reading boundary

The reviewed object is [native-record-uncertainty-profile.md](native-record-uncertainty-profile.md), with these exact bytes:

| Field | Frozen value |
|---|---|
| Bytes | 17,204 |
| Literal LF count | 382 |
| SHA256 | `ab38c6041fc43438e54e3f3146faf3c7ff3e380c08c3fb285ca4ff4f3b9ad645` |
| Git blob | `2dad74b351d487aa36e1af3d3aa297881b180ce1` |
| Equations | UP1–21 |
| Published input checkpoint | `f947a5041cab0eba0b5badb1c9fd8c1643704978` |

I first read the entire preceding author version, including its complete primary-source attribution, then directly read the final three-line plane-supported-rate addition. I also reread the complete final text. The final addition makes no change to UP1–21: an off-plane site with zero rate contributes \(g(0)=1\), and no lower bound on how many such sites occur is claimed.

For the direct adopted input [NE](native-late-entropy-source-separation.md), I read Sections 1–4, including NE1–17, in full; the read extended slightly into the start of Section 5. Its identity is 22,431 bytes, SHA256 `c5d3187c9ccc389ed6d44b02d894931c7bf576a1986b23da9500dce71ebecd3c`, Git blob `abd0191be522147fce6f2a3a04bdc6153f17d2f0`. The native endpoint event, existing SQ list, fixed-scale construction, entropy-tail identity and source tails are adopted through those explicitly read statements and proofs. The published [NE review](review-native-late-entropy-source-separation.md) remains its certification; this review does not relabel every NP/PC/TI/NPG ancestor as newly read in full.

I independently opened the arXiv v4 abstract/bibliographic record and directly read the HTML model, natural-log convention, definitions around equations (3)–(15), Theorems 1–3 and nearby explanations in [Alvarado et al., arXiv:1212.6526v4](https://arxiv.org/html/1212.6526v4). I did not read its appendices or entire general-constellation/BICM proof. Retrieving the PDF is not counted as a separate full-PDF reading. The manuscript's bounded-field uniform remainder and all-time comparisons are checked below from its self-contained proof.

## 2. Law, metadata and conditioning

UP1 fixes the original spin-flip-symmetric critical free Ising state on nearest-neighbour \(\mathbb Z^3\), independent coordinate Brownian noises, and deterministic summable rates \(q_i\ge0\). The crucial specification is

\[
 P(\sigma_i=x\mid\sigma_{i^c})
 =\frac{e^{h_i^0x}}{2\cosh h_i^0},\qquad
 h_i^0=\beta_c\sum_{j\sim i}\sigma_j,\quad |h_i^0|\le6\beta_c=H_0.
\]

The metadata \(U\), including its random finite set \(A(U)\), is independent of the *entire* fresh spin/noise experiment. Conditional on \(U=u\), the spin law and channels therefore remain the original ones, and the finite desired pattern is deterministic. This is not a statement for records selected by the fresh observations or spins. The conditional entropy and success in UP3–4 average over observation outputs. In particular the upper success bound is not an outputwise bound on a maximum posterior atom.

All other observations are harmless after conditioning on all other spins: their drifts become fixed and their independent noises carry no information about the one remaining spin. For a finite checkerboard set, conditioning on its full complement likewise makes every outside channel independent of the remaining pattern. These assertions can be made directly in the countable generating spin/noise law. Equivalently one first includes finitely many outside channels and then increases their sigma-fields; bounded finite-pattern conditional entropies and posterior probabilities converge. No spatially finite approximation is substituted for the original conditional Gibbs specification.

At fixed \(u\), all entropy calculations concern finitely many spins. The assumption \(E|A|<\infty\) bounds averaged entropy by \(E|A|\log2\) and justifies the subsequent metadata average. The native truncation is in a deterministic finite ball, so this integrability is automatic at each fixed \(R\). No uniform bound in \(R\) is asserted or needed for this passage.

## 3. Binary density, entropy integral and uniform asymptotics

I checked UP5–10 directly. For \(X=\pm1\) with prior \(e^{hX}/(2\cosh h)\), the posterior field is \(L=h+vX+\sqrt vN\). In its two Gaussian densities the cross factor is \(e^{X(\ell-h)}\); multiplying by \(e^{hX}\) leaves \(e^{X\ell}\). Summing over \(X\) produces exactly the numerator \(\cosh\ell\) and the denominator \(\cosh h\sqrt{2\pi v}\) of UP6, with the remaining exponential \(e^{-v/2-(\ell-h)^2/(2v)}\). There is no extra factor two.

The binary entropy at posterior field \(\ell\) is

\[
 b(\ell)=\log(2\cosh\ell)-\ell\tanh\ell,
 \qquad b'(\ell)=-\ell\operatorname{sech}^2\ell.
\]

Thus UP7 is an exact integral of the posterior entropy against the correct marginal density. The function \(k=\cosh\ell\,b(\ell)\) is even, positive and bounded by a constant times \((1+|\ell|)e^{-|\ell|}\). In the first integration by parts, the boundary term \(b(\ell)\sinh\ell\) vanishes. The resulting integral is \(\int\ell\sinh\ell\,\operatorname{sech}^2\ell\,d\ell\); using \(d(\operatorname{sech}\ell)=-\sinh\ell\operatorname{sech}^2\ell\,d\ell\) gives the second integration by parts with the same vanishing-boundary property. Therefore

\[
 \int_{\mathbb R}k(\ell)\,d\ell
 =\int_{\mathbb R}\operatorname{sech}\ell\,d\ell=\pi.
\]

For \(|h|\le H_0\), the absolute difference between the integral in UP7 and \(\pi\) is bounded by

\[
 \frac1{2v}\int k(\ell)(\ell-h)^2\,d\ell
 \le \frac{C_{H_0}}v.
\]

Dividing by the positive constant \(\pi\) makes this a uniform relative error. This gives precisely the entropy coefficient \(\sqrt{\pi/2}\operatorname{sech}h\) in UP9.

The two MAP-error events are \(L<0\) under \(X=+1\) and \(L>0\) under \(X=-1\), with ties of probability zero for \(v>0\). Their weighted tails give the exact first formula in UP10. For bounded \(h\) and sufficiently large \(v\), both arguments \(x_\pm=\sqrt v\pm h/\sqrt v\) are positive. Mills bounds give a relative \(O(1/v)\) error uniformly, while

\[
 e^{\pm h}e^{-x_\pm^2/2}
 =e^{-v/2-h^2/(2v)},\qquad
 x_\pm^{-1}=v^{-1/2}[1+O_{H_0}(v^{-1})].
\]

Consequently the risk coefficient is \(\operatorname{sech}h/\sqrt{2\pi}\). The entropy-to-risk ratio tends uniformly to \(\pi\). The large-\(v\) derivation does not pretend that the Mills arguments remain positive down to \(v=0\).

The primary attribution is accurate. In the cited paper's normalization, the binary constellation has minimum distance \(d=2\) and coefficient \(B_P=2\sqrt{\pi_h(+)\pi_h(-)}=\operatorname{sech}h\). Its Theorems 1 and 3 respectively normalize conditional entropy and MAP symbol error by \(Q(\sqrt v)=\Phi(-\sqrt v)\), with limits \(\pi B_P\) and \(B_P\). Natural logarithms give nats, as in UP. The leading constants are therefore prior results; the manuscript does not claim them as discoveries. The direct integral and tail proofs above pay the compact-\(h\) uniform error required here without asserting a full reproof of that paper.

## 4. Uniform all-time comparisons, including zero

The density comparison in UP12 is valid. For positive arguments, the entropy density

\[
 \Psi(x,y)=(x+y)\log(x+y)-x\log x-y\log y
\]

is homogeneous of degree one and has positive partial derivatives \(\log(1+y/x)\) and \(\log(1+x/y)\). The risk density \(\min(x,y)\) has the same monotonicity and homogeneity. The ratios of either biased prior probability to \(1/2\) lie between

\[
 \alpha=e^{-H_0}/\cosh H_0,
 \qquad \beta=e^{H_0}/\cosh H_0.
\]

Pointwise comparison of the joint input/output densities followed by integration gives exactly UP12. It does not compare posterior probabilities at a fixed output while forgetting the output marginal.

For \(v\ge1\), the integral over \([-1,1]\) in UP7 has a fixed positive lower bound, and the full integral has upper bound \(\pi\). The prefactor is comparable to \(g(v)\). For \(0\le v\le1\), the event \(|N|\le1\) has fixed positive probability and implies \(|vX+\sqrt vN|\le2\); the posterior entropy is then bounded below. Together with entropy at most \(\log2\) this pays the small-\(v\) part.

For \(r_0(v)=\Phi(-\sqrt v)\), the interval of length \((1+v)^{-1/2}\) beginning at \(\sqrt v\) gives a lower bound comparable to \(g(v)\). Its Gaussian exponent increment is at most \(\sqrt{v/(1+v)}+1/[2(1+v)]\le3/2\). The Mills upper bound for \(v\ge1\), and \(r_0\le1/2\) for \(v\le1\), give the opposite inequality. Combining with UP12 proves all of UP11, including \(v=0\), with constants independent of the finite set, time, output and rates.

## 5. Entropy chain with all observations

For any ordering of \(A\), the entropy chain rule writes the joint conditional entropy as a sum conditioned on preceding pattern spins. Conditioning each summand on every other original spin can only decrease it. This is the direction required in UP13. After this extra conditioning, the one-site field is bounded by \(H_0\), and the one-site path likelihood is

\[
 \exp\{\sqrt{q_i}\sigma_iY_i(T)-Tq_i/2\}.
\]

The endpoint is sufficient; if \(Tq_i>0\), dividing it by \(\sqrt T\) gives the scalar channel with \(v=Tq_i\). Averaging conditional entropy over original outside spins therefore gives exactly the average of \(f_{h_i^0}(Tq_i)\), so UP11 supplies the lower sum. At \(Tq_i=0\) it instead gives the prior entropy, already covered by UP11.

Subadditivity and discarding every channel except the site's own give the upper sum in UP14. Spin-flip symmetry makes the one-site marginal fair, and independence of \(U\) preserves it. Hence the upper sum is \(\sum_i f_0(Tq_i)\). Averaging over \(U\) proves both parts of UP3. This proof needs neither independence of the spins in \(A\) nor independence of noise events after posterior conditioning.

## 6. Genie upper bound and constructive lower success bound

At fixed \(u,T\), select the checkerboard parity subset \(I\subset A(u)\) with at least half of the \(g(Tq_i)\) weight. This selection uses \(u,T,q\), not the observations or fresh spins. Revealing *all* spins in \(I^c\) tells the decoder the rest of the desired pattern. The finite-set Gibbs specification has no interaction within \(I\), so conditional on the revealed complement its spin prior is a product of one-site priors with fields bounded by \(H_0\). The observation noises also factor. Its average optimal success is therefore exactly

\[
 \prod_{i\in I}(1-r_{h_i^0}(Tq_i)).
\]

More information increases optimal average success, so the original success is at most the complement-averaged product. Applying the uniform risk lower bound and \(1-x\le e^{-x}\) gives UP15. The factor \(1/2\) in the weight is absorbed in the final positive constant. This is the only product-prior use in this argument; it occurs after a specified genie reveal.

Conversely, the separate sign decoder has conditional error probability \(\Phi(-\sqrt{Tq_i})\) for every value of the entire spin configuration. Its errors are independent conditional on that configuration because its coordinate noises are independent. Since those probabilities do not depend on the spin values, its conditional success product remains the same after the spin average. For \(Tq_i=0\), independent fair guesses give the exact factor \(1/2\). A randomized decoder cannot outperform optimal Bayes decoding, so its success is a valid lower bound. The inequality \(\log(1-x)\ge-2x\) for \(0\le x\le1/2\) gives UP16, and the union bound gives the failure inequality in UP4.

These arguments also cover \(A=\varnothing\), with entropy zero and success one, and \(T=0\). At zero-rate sites even knowing every other spin leaves a uniformly positive one-site uncertainty, because the local Gibbs field is bounded. The plane-supported-rate comment is thus justified, without a claim about how many such sites the native record actually contains.

## 7. Native application and the fixed-scale passage

UP17 correctly preserves NE's original law: Gaussian source \(w_i\), original ordered marked-pair bias \(w_aw_bG(a,b)/V_R\), sourced single-current odd component \(S\), and \(A_R=S\cap B_{b_0R}\). The fresh Ising/noise sample is independent of this metadata. The object is the odd native component, not the complete sourced-plus-vacuum component. Neither inclusion/energy tilting nor a replacement endpoint law appears.

I checked NE's directly used input rather than inferring it from a headline. NE7–8 give, on their specified SQ list, an original metadata event with probability at least a fixed \(\eta>0\) and at least \(c_1R\) sites in the truncated native record. The construction uses the paid endpoint spread and a radial crossing within the same fixed ball. NE also gives \(\lambda_R\ge c_0R^{3/2}\). UP does not turn this supplied list into extraction from every bad-scale sequence and does not claim a dimension-greater-than-one native estimate.

At each fixed \(R\), \(A_R\) is finite and \(q_i=w_i/\lambda_R>0\). NE13 identifies the remaining full microscopic trace with twice the pattern entropy. Positivity of every native observation rate gives eventual recovery of each spin in the finite pattern, so there is no residual terminal entropy in that identity. The zero-rate results in UP Sections 1–4 do not inherit this terminal-zero assertion. This distinction is expressly retained in UP18.

The source bounds adopted from NE15–16 have different quantities: the squared covariance discrepancy in NE3 integrates to at most \(4K_0/T\), and the common-process posterior-mean difference has time-supremum second moment at most \(36K_0/T\). In NE, the first bound follows from the two conditional-variance tails and \((a-c)^2\le2a^2+2c^2\); the second follows from the two own-filtration Doob bounds and the linear-observation estimator. UP does not identify either quantity with the microscopic trace.

At \(T=\lambda_Rs\), the profile uses \(Tq_i=sw_i\). Since \(w_i\le1\) and \(g\) decreases,

\[
 E\sum_{i\in A_R}g(sw_i)
 \ge E|A_R|g(s)\ge\eta c_1R g(s).
\]

This proves the claimed lower part of UP18 while UP3 supplies both comparison directions for the actual weighted sum. All these are original infinite-observation identities at fixed \(R,T\). One may subsequently set any finite \(T_R=\lambda_Rs_R\): the adopted source tails hold for every positive finite time at each fixed \(R\), so this use introduces no unproved interchange of a scaling limit with an infinite-time limit.

## 8. Logarithmic windows and exact quantifiers

For fixed \(0<\varepsilon<2\),

\[
 Rg((2-\varepsilon)\log R)
 =\frac{R^{\varepsilon/2}}
 {\sqrt{1+(2-\varepsilon)\log R}}\longrightarrow\infty.
\]

This proves the UP19 entropy divergence and the UP20 conditional success bound uniformly over the specified event \(\mathcal E_R\). Its probability is only bounded below by \(\eta\), so the unconditional failure lower bound is \(\eta-o(1)\), exactly as stated. A probability-one native recovery obstruction is not proved.

For fixed \(\varepsilon>0\), the UP21 time is positive for all sufficiently large \(R\), and direct substitution gives

\[
 Rg(2\log R-(1+\varepsilon)\log\log R)
 \sim\frac1{\sqrt2}(\log R)^{\varepsilon/2}\longrightarrow\infty.
\]

More generally the profile lower bound requires \(Rg(s_R)\to\infty\), while the source-tail convergence additionally requires \(\lambda_Rs_R\to\infty\). The manuscript explicitly retains this second condition. For the displayed logarithmic windows it follows from \(\lambda_R\ge c_0R^{3/2}\). No use of \(\delta_R\to0\) occurs in UP17–21.

The constants controlling the native entropy lower bound do not make all \(w_i\) equal and do not determine when the actual weighted profile vanishes. UP4 conditionally gives recovery when that realized profile tends to zero; it does not assert that a sharp native recovery threshold has been paid. The distinction between the lower-side logarithmic window, the actual heterogeneous profile and a possible sharp threshold is correct.

## 9. Certification and remaining scope

The review certifies the frozen manuscript's analytic implications under its exact hypotheses. The binary leading constants are correctly attributed to prior work; the self-contained uniform and all-time scalar bounds, original-Gibbs entropy/genie/decoder arguments and the adopted native interfaces justify the research connection claimed here. No numerical or symbolic program was run for this review, and no finite computation is treated as a proof of a critical asymptotic.

There are no mandatory repairs. This review changes neither the author manuscript nor a peer unit, old proof or navigation file. It does not broaden the source-reading boundary stated above, prove a positive macroscopic source-information floor, or resolve the original non-Gaussian conformal full-limit problem.
