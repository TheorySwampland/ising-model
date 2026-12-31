# Original Gaussian off-diagonal Gram fee: a source audit

Unit Ising 3.3.9. Date 2026-10-12 UTC. Sole author: /root/repeated_sector_bounds. Status: SFA-author-v1, a new author source audit with explicit deterministic proofs; no independent review vote at this freeze. This note follows the already frozen OGM-author-v1 and does not alter that manuscript. Its purpose is to test OGM's sufficient fee against exact previously proved original-state bounds. It neither reviews OGM independently nor claims a new general actual-likelihood bound.

The result of this bounded source check is precise. For the original critical three-dimensional Gaussian probe and its original proportional rate, the off-diagonal fee is uniformly bounded if and only if the same-scale Gaussian bubble has the upper bound displayed in SFA7 below. The fully read all-scale inputs give a growing upper bound; the explicitly stated common H/SQ envelope gives a logarithmic upper bound. Neither conclusion is a scale-uniform payment. Moreover, the off-diagonal fee and the full trace of A_R squared have asymptotic ratio one in the original critical state. These statements do not refute a uniform original joint Gram bound.

## 1. Original state, rate, and two different normalizers

Throughout this note, G(x) is the two-point function of the prescribed zero-field critical free nearest-neighbor Ising state on the fixed lattice Z^3. The couplings are the original positive nearest-neighbor couplings, not a graph family or a retuned temperature. Thus G(0)=1, 0<=G<=1, G is even and positive definite, and the lattice symmetries are retained. For every real R>=1 set
\[
\begin{gathered}
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 W_R=\sum_xw_R(x),\qquad W_{2,R}=\sum_xw_R(x)^2,\\
 F_R(x)=\sum_yG(x-y)w_R(y),\qquad
 \lambda_R=F_R(0),\qquad q_R(x)=w_R(x)/\lambda_R,\\
 V_R=\sum_xw_R(x)F_R(x),\qquad
 B_R=\sum_xw_R(x)G(x)^2,\\
 A_R(x,y)=\sqrt{q_R(x)q_R(y)}\,G(x-y),\qquad
 \mathcal S_R=\sum_{x\ne y}A_R(x,y)^2 .
\end{gathered}\tag{SFA1}
\]
The symbol B_R includes the onsite term one. The W_{2,R} in this note is the three-dimensional sum of w_R squared; it is not the two-dimensional plane mass called W_{2,R} inside BQC3. No covariance normalization by V_R or by W_{2,R} is inserted into A_R.

All these sums are finite at fixed R: Gaussian summability and G<=1 suffice. In particular A_R is a Hilbert--Schmidt kernel at fixed R. The exact fee is
\[
 \mathcal S_R
 =\frac1{\lambda_R^2}\sum_{x\ne y}
       w_R(x)w_R(y)G(x-y)^2 .
 \tag{SFA2}
\]
This is the original proportional-rate formula OGM25, with its actual prescribed lambda, not a replacement source law.

For completeness, the original rate satisfies the correct spectral and source contracts. Positive definiteness of G gives a finite positive spectral measure mu_1. The lattice Gaussian transform is nonnegative, so
\[
 F_R(x)=\int e^{ik\cdot x}\widehat w_R(k)\,\mu_1(dk)
       \le F_R(0)=\lambda_R .
\]
The real-space sum is nonnegative. Consequently q_R(x)F_R(x)<=w_R(x). For v_x=sqrt(w_R(x))>0,
\[
 \sum_y A_R(x,y)v_y
       =v_x F_R(x)/\lambda_R\le v_x,\qquad
 \|A_R\|_{\rm op}\le1 .
 \tag{SFA3}
\]
The last statement follows from the weighted Schur test. One can prove it directly on finitely supported vectors by applying 2|u_xu_y|<=u_x^2v_y/v_x+u_y^2v_x/v_y and then complete in l^2. Positivity of the covariance gives a positive semidefinite operator. These are deterministic covariance statements; no infinite observation or current exhaustion is supplied here.

The response/contact papers in this unit also use the different number
\[
 \widetilde\lambda_R=V_R/W_{2,R}.
\]
Evenness of G and the Gaussian cosh identity give F_R(x)>=lambda_R w_R(x), while the spectral maximum above gives F_R(x)<=lambda_R. Thus the exact original-source comparisons, already proved in BQC10, are
\[
 \lambda_R W_{2,R}\le V_R\le\lambda_R W_R,\qquad
 W_R\asymp W_{2,R}\asymp R^3,\qquad
 \lambda_R\le\widetilde\lambda_R\le C\lambda_R .
 \tag{SFA4}
\]
The constants are uniform for real R>=1. Comparable numbers are not equal observation rates. This audit keeps q_R=w_R/lambda_R everywhere. It does not import a contact or vacuum-queue law that used another normalization.

## 2. Exact Gaussian convolution and the off-diagonal criterion

At each displacement z, completing the square gives
\[
\begin{gathered}
 \sum_x w_R(x)w_R(x-z)
    =e^{-|z|_2^2/(4R^2)}\Theta_R(z/2),\\
 \Theta_R(a)=\sum_{x\in\mathbb Z^3}e^{-|x-a|_2^2/R^2},\qquad
 cR^3\le\Theta_R(a)\le CR^3
       \quad(R\ge1,\ a\in\mathbb R^3).
\end{gathered}\tag{SFA5}
\]
The bound is uniform in the real Gaussian center. In one dimension an interval of radius R about the center contains at least cR integers, each with weight at least e^{-1}; this proves the lower bound. Divide the line into shells of unit distance from the center for the upper bound and compare their Gaussian sum with C(1+R)<=C'R. Taking the product of the three one-dimensional bounds proves SFA5.

Tonelli applies because all summands are nonnegative. It gives the exact off-diagonal formula and its two-sided estimate
\[
\begin{gathered}
 \mathcal S_R=\lambda_R^{-2}
       \sum_{z\ne0}e^{-|z|_2^2/(4R^2)}
                        \Theta_R(z/2)G(z)^2,\\
 c\,\frac{R^3}{\lambda_R^2}(B_{\sqrt2 R}-1)
 \le\mathcal S_R
 \le C\,\frac{R^3}{\lambda_R^2}(B_{\sqrt2 R}-1).
\end{gathered}\tag{SFA6}
\]
In particular the diagonal was removed before any comparison. No argument replaces a nonnegative sum with an integral at its singular origin.

The Gaussian width comparison needed here is BQC5--6, whose deterministic proof is short enough to record. Two independent copies of the original spin state give a spin product field with two-point function G(x-y)^2. Hence G^2 has a finite positive spectral measure mu_2. Poisson summation gives
\[
 \widehat w_R(k)=(2\pi)^{3/2}R^3
      \sum_{\ell\in\mathbb Z^3}
          e^{-R^2|k+2\pi\ell|_2^2/2}.
\]
For gamma>=1, termwise comparison yields
widehat(w_{gamma R})<=gamma^3 widehat(w_R). Integrating against mu_2 and using the real-space monotonicity of w_R proves B_R<=B_{gamma R}<=gamma^3 B_R. No density for mu_2, regular variation, or critical exponent is required.

For the fixed positive-coupling state, g_1=G(e_1)>0. Indeed finite free GKS permits deletion of all couplings except one adjacent edge; its two-point function is tanh of the positive original edge coupling. The six adjacent sites then give B_R-1>=6e^{-1/2}g_1^2 for R>=1. Consequently B_R and B_R-1 are uniformly comparable in this fixed model. Applying the width comparison in SFA6 gives
\[
 \boxed{\quad
 \mathcal S_R\asymp\frac{R^3 B_R}{\lambda_R^2},
 \qquad
 \sup_{R\ge1}\mathcal S_R<\infty
 \ \Longleftrightarrow\quad
 B_R\le C\frac{\lambda_R^2}{R^3}
       \ \hbox{for every real }R\ge1 .
 \quad}\tag{SFA7}
\]
Each direction uses only the preceding inequalities. The constants may depend on the fixed original coupling, including g_1, but not on R. Uniformity over arbitrary coupling families is not asserted.

The completion-of-the-square upper estimate and the common-scale logarithmic application are already in NB13. The Gaussian width estimate and the exact normalization comparison are already in BQC6 and BQC10. The present application keeps the omitted onsite term exact, identifies the equivalence for OGM's specific fee, and states what the original source estimates actually pay. No priority claim for Gaussian convolution or for a new bubble mechanism is made.

The elementary weighted Cauchy--Schwarz inequality goes in the other direction:
lambda_R^2<=(sum w_R)(sum w_RG^2)=W_R B_R.
It therefore supplies a lower bound for R^3 B_R/lambda_R^2. It does not prove the upper bound required in SFA7.

## 3. In the original critical state, the full trace has the same order

The exact diagonal contribution and its ratio to the off-diagonal fee are
\[
 \operatorname{tr}(A_R^2)
       =\mathcal S_R+\frac{W_{2,R}}{\lambda_R^2},
 \qquad
 0\le\frac{\operatorname{tr}(A_R^2)}{\mathcal S_R}-1
       \le\frac{C}{B_R-1}.
 \tag{SFA8}
\]
Here the trace is well-defined by the fixed-R Hilbert--Schmidt bound; the denominator is positive by the adjacent-edge observation. Equations SFA4 and SFA6 prove the upper bound.

The original critical bubble diverges. This is Duminil-Copin--Panis Theorem 1.8; BQC Section 6 also records an original-state derivation using its retained common-scale susceptibility lower bound and monotone convergence. Therefore B_R tends to infinity as real R tends to infinity, and SFA8 yields
\[
 \frac{\operatorname{tr}(A_R^2)}{\mathcal S_R}\longrightarrow1 .
 \tag{SFA9}
\]
Thus removing the onsite contribution alone cannot change the asymptotic size of this deterministic fee for this probe. This is compatible with OGM's genuinely uniform finite complete-graph examples, where the onsite term can be the extensive term and the off-diagonal sum stays bounded. Neither comparison concerns the true size of the original actual Gram average unless its other law and limit hypotheses are supplied.

## 4. The fully read all-scale bounds and their actual consequence

Write
\[
 \chi_n=\sum_{|x|_\infty\le n}G(x),\qquad n\in\mathbb N.
\]
These are sums of the original infinite critical free covariance, not susceptibilities of a moving finite-volume state.

For every real R>=1,
lambda_R is comparable to chi_{floor R}. For the lower bound, w_R>=e^{-3/2} on the cube of radius floor R. For the upper bound the interior contribution is at most chi_{floor R}; for |x|_infty>R use the MMS comparison with all sites of a cube of radius floor(R/3) to obtain G(x)<=C R^{-3}chi_{floor R}. The Gaussian mass outside is at most CR^3. Bounded radii are absorbed into the fixed constants. This is also the IR4 Gaussian smoothing comparison, with its exact change of Gaussian width.

The complete baseline susceptibility note and its strict refinement prove, in this same original state,
\[
\begin{gathered}
 c n^{4/3}\le\chi_n\le Cn^2,\qquad
 \chi_n/n^{4/3}\longrightarrow\infty,\\
 \lambda_R\asymp\chi_{\lfloor R\rfloor},\qquad
 \lambda_R/R^{4/3}\longrightarrow\infty,\\
 G(x)\le C(1+|x|_\infty)^{-1},\qquad
 B_{\sqrt2R}\le CR .
\end{gathered}\tag{SFA10}
\]
The strict refinement has no asserted rate and no larger power. Its extra premise is the all-scale sliding inequality, reconstructed for the original critical free state in this unit's IR note, with the repaired Fourier factors and cutoff. It is not a statement about an arbitrary fixed box whose boundary conditions have changed.

For the final bound in SFA10, a shell of radius r has at most C(r+1)^2 sites. Squaring the pointwise infrared bound and multiplying by the Gaussian leaves at most C exp(-r^2/(4R^2)) per shell. The sum is O(R). This proves, through SFA6,
\[
 \mathcal S_R
       \le C\,\frac{R^4}{\lambda_R^2}
       =o(R^{4/3})
       \qquad(R\to\infty,\ R\ {\rm real}).
 \tag{SFA11}
\]
The displayed little-o is a growing-scale upper envelope. It is not O(1).

A different qualitative bound, proved in BQC13, is B_R/lambda_R->0. One can verify it directly from the same state: the pointwise infrared bound gives G(x)->0, and lambda_R->infinity. For epsilon>0 select a fixed finite region outside which G<=epsilon. Split B_R there to get B_R<=C_epsilon+epsilon lambda_R, divide by lambda_R, and then let epsilon decrease to zero. Combined with SFA7 this yields S_R=o(R^3/lambda_R), which again need not be bounded. Neither of these two little-o statements is silently upgraded to an unknown rate.

There is also a useful necessary consequence, not an established stronger susceptibility theorem. If the uniform fee in SFA7 were paid, then
\[
 \frac{\lambda_R}{R^{3/2}}\ge c\sqrt{B_R}
       \longrightarrow\infty .
 \tag{SFA12}
\]
The primary Duminil-Copin--Panis Remark 1.9 supplies the quantitative cube input
(B_{16n}^{cube})^2>=c log n in dimension three, where B_m^{cube}=sum_{|x|_infty<=m}G(x)^2. For n=floor(R/16) and large R, the cube is inside radius R, where w_R>=e^{-3/2}. Thus B_R>=c sqrt(log R). In particular, a uniform fee would imply lambda_R>=c R^{3/2}(log R)^{1/4}. This is only a necessary implication of a still unproved upper bound; it is not claimed as a new unconditional original-state lower bound.

The primary conditional statement about eta<=1/2 assumes existence of that exponent. It cannot replace the exact uniform upper criterion SFA7. This unit's previously published intake-04 Section 3 already rejected both the unsupported all-scale n^{3/2} inference and the inference from bubble divergence to a same-scale bubble upper bound. This audit retains that prior boundary.

## 5. The common H/SQ envelope gives a logarithmic fee

The fully read NB manuscript states the following precise input at its specified common H/SQ radii N, with constants uniform on that selected set:
\[
 \chi_N\ge cN^{3/2},\qquad
 G(z)\le
 \begin{cases}
 C\chi_N N^{-3/2}(1+|z|_\infty)^{-3/2},
                                  & |z|_\infty\le N,\\
 C\chi_N N^{-3},                  & |z|_\infty>N.
 \end{cases}
 \tag{SFA13}
\]
Its H condition is H_m/H_N<=C_H(m/N)^{1/2} for positive integer m<=N, with
H_m=sum_{0<=k<=m}(k+2)G(ke_1); the pointwise envelope separately includes the onsite value. NB explains the relation to its SQ construction. This audit does not infer that an arbitrary scale sequence is H-regular, identify independently prechosen subsequences, or claim a fresh complete audit of all the ancestors that construct those radii. The statement and proof below are expressly conditional on SFA13 at the radius concerned.

NB13 proves the exact full Gaussian bubble estimate from this envelope. Here is the same calculation with the fee identified. SFA5 gives an exterior factor CN^3. For 1<=r<=N, SFA13 squared is at most C chi_N^2 N^{-3}(1+r)^{-3}. The shell cardinality leaves the harmonic sum sum_{r<=N}(1+r)^{-1}. The onsite term is CN^3<=C chi_N^2. Outside N, use G^2<=C chi_N^2 N^{-6} and the full Gaussian displacement sum O(N^3). Thus
\[
 \sum_{x,y}w_N(x)w_N(y)G(x-y)^2
       \le C\chi_N^2[1+\log(2+N)],
 \qquad
 \mathcal S_N\le C[1+\log(2+N)] .
 \tag{SFA14}
\]
The second bound uses the original lambda_N as comparable to chi_N. Dropping the diagonal only decreases the nonnegative first expression. The full endpoint Gaussian and its distant displacement tail are both retained.

The logarithm is exactly the boundary shell sum of the stated exponent 3/2 after squaring in dimension three. The completed NB proof does not remove that sum. Consequently SFA14 by itself does not make OGM's sufficient upper bound independent of scale at any fixed positive observation time. Letting the time shrink with N would change the intended fixed-small-time payment. No actual infinite-law L_N conclusion is asserted by merely writing down this deterministic fee bound.

## 6. Paid inputs, missing input, and scope

The conclusion of this source check is limited to actual statements in the completely read files and the specified primary passages. It is not a claim that no other unit, newer commit, or literature argument could pay SFA7.

| Available statement | Exact setting used | Consequence for the fee |
| --- | --- | --- |
| Gaussian completion and BQC6 width comparison | Every real R>=1, original critical covariance and full Gaussian | Exact equivalence SFA7, retaining the removed diagonal |
| Baseline n^{4/3} bound, strict all-scale refinement, and pointwise infrared bound | Original critical free state, all integer susceptibility radii and hence all real Gaussian radii | SFA11, only o(R^{4/3}) |
| BQC13 qualitative B_R/lambda_R->0 | Same original state, all real R | Only o(R^3/lambda_R) |
| Original bubble divergence | Same original critical state | Full trace/off-diagonal ratio tends to one; conditional necessity SFA12 |
| The explicitly stated NB12 common H/SQ envelope | Only radii satisfying that precise common-scale input | SFA14, only O(1+log R) |
| Required but not proved by these inputs | Original rate lambda_R=F_R(0), every scale to be used | B_R<=C lambda_R^2/R^3 |

The ordinary source-variance comparison V_R as comparable to lambda_R R^3 has already been paid in BQC10 and does not supply the last row. The successful vacuum-component count lower tail in BQC2 is a different random object with a different inference: it cannot substitute for a second-moment upper bound on the covariance kernel. The native mean/capacity implication in NB2 is also not a Gram-likelihood law.

This note proves neither that S_R diverges nor that it stays bounded in the original three-dimensional model. It supplies no genuine joint counterexample. The general all-graph original L(t) question also remains open after OGM's fee-dependent bound and its finite complete-graph applications. Here there is no change of complete-current kernel, no support FKG, no extra vacuum law, no deletion of p^{-3}, no switch to independent observation outputs, and no replacement of the original Gram tilt. There is simply no new random-law argument in this deterministic source audit.

The proofs concern fixed-R infinite-state covariance sums, justified by absolute summability or nonnegative Tonelli. They do not construct a new infinite current or observation experiment, interchange its graph/source/scale limits, or transport a moving tensor. Even if SFA7 is subsequently proved, applying a finite OGM estimate to the original infinite experiment must retain and justify that experiment's exact normalization and limit order. The original request concerns a non-Gaussian conformal scaling field for all real Schwartz tests; no result here narrows that request to the chosen positive Gaussian probe or closes its remaining amplitude and conformal interfaces.

## 7. Exact sources and actual reading scope

The five new peer cache files below were fetched read-only at the fixed main
4df1a13a71a6d8f7d496d51d2186f4be167560b3 of TheorySwampland/ising-model. The author personally read each listed main completely and personally read the complete BQC review, including its final canonical-binding appendix. Source equality of units is retained. These existing records are not independent reviews of SFA or OGM.

The cache directory is /workspace/scratch/8adc72944d9b/peer_off_diagonal_reference/.

| Cache filename | Repository path | Bytes / LF / CR | Git blob |
| --- | --- | ---: | --- |
| susceptibility-bound.md | research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md | 9,815 / 202 / 0 | 4e52753101323f8d104c95965d2e9829aebdff97 |
| susceptibility-growth-refinement.md | research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md | 6,506 / 162 / 0 | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b |
| all-scale-bubble-queue-count.md | research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/all-scale-bubble-queue-count.md | 19,161 / 203 / 0 | bac3238c92d70f00185aec0ae8cc0ab3437396b5 |
| review-all-scale-bubble-queue-count.md | research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-all-scale-bubble-queue-count.md | 31,196 / 239 / 0 | 83c6067e8e5b9e8a4d67ad99c1c64537fd022d99 |
| native-mean-bubble-bridge.md | research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md | 12,758 / 307 / 0 | f0797b11651fb04ea370486565a62f087bd3ea19 |

Their SHA256 values, in the same order, are:

- 8d2b8321f90f1905d38bf985f73ece95c7eceff0cd23596d1ff2683139648ecf
- 2067e547a26e054abc41b6d012f55eefd3288b7fd3d45e988b224ecb6e41181b
- f223ae27120642f56ead402695c55eba03f3fa99ca54efa16c87c3b241f1e349
- f573670bec1c69d34bdc0e2dfb1b3fc08c7b5a0c8e108ac5fc21af64267341a4
- 2666e3efcc6ec5f020ce95a26d53697ad1b32e8e24cfdd303c2f047d97a932d3

The BQC review's initial source-credit qualification is explicitly resolved in its final binding to the canonical bac3238c92d70f00185aec0ae8cc0ab3437396b5. The shorter historical raw-review prefix is not passed off as this complete 239-LF final review. A separate complete BQC author acceptance was not located or read for this audit; no three-object acceptance chain is invented. BQC's reviewed current-exploration ancestors are not newly audited here, and their current conclusions are not premises of SFA's deterministic proof.

No complete independent NB review was read in this source audit. NB12 is used with its displayed common-scale hypothesis, and the short NB13 calculation is explicitly reproduced. No additional review vote for NB, its H/SQ ancestors, or the baseline notes is claimed.

The author also fully read these pre-existing own-unit files in the read-only local repository:

| Path relative to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/ | Bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| msg/infrared-source-reconstruction.md | 10,156 / 206 | e9f4b0cb0af2ae5f489d5f1ab383aef46960e107ee4f9c1b3d872fb217a2ccad | 74be3e4f0ebe1d3653678ce21c3c92c391a4ee83 |
| msg/intake-04.md | 15,517 / 86 | 2119a95967dea1040122fc5166ca5f5c2463592d4f1992cfe65a50081b2a6eca | 6b08162617b402aa98e671355f91bc4fc323bbd9 |
| work/magnetic-scale.md | 9,647 / 216 | 9bae62b5c869115732bcb8f5a3746b87d127b05913b95d12783b03a1cf0fa818 | 2840ecb199fa9f0b4e8c5d84b4e55bf4c5f85095 |

IR reconstructs the original-state sliding input with exact Gaussian factors and a safe cutoff; its warning about the literal printed primary proof remains in force. The author's previously created SSS uses V/W_2 for its own response normalization; selected source verification confirmed that distinction here. A separate full rereading of all SSS sources is not claimed.

The primary [Duminil-Copin--Panis paper, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), version dated 2025-01-10, was read directly in the following exact relevant portions: model/free-state setup; MMS and the pointwise infrared input; Theorem 1.3 with its displayed derivation assuming its main reflected-current theorem; conditional Theorem 1.5 with proof; and Theorem 1.8 with proof plus Remark 1.9. The whole reflected-current theorem proof and the phi-four appendix were not newly fully audited. The quantitative input used in SFA12 is the explicit dimension-three branch of equation (1.42). No empirical value or assumed existence of eta is adopted.

OGM is the separate author candidate /workspace/scratch/8adc72944d9b/off-diagonal-gram-mass-payment.md, frozen before this audit: 33,458 B / 470 LF / 0 CR, SHA256 010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172, Git blob 83b12715ebba64c18abbe823cb5ba09babc3a01c. Its exact author-freeze record is /workspace/scratch/8adc72944d9b/off-diagonal-gram-mass-payment-author-freeze.json, 13,422 B / 273 LF / 0 CR, SHA256 200e99248aee3b004aa482081dd78f9842e0eedd05964a8e6af690f49553eeb1, Git blob 755854128820bfee433f90d61c475c7f7e138bcd. OGM's designated independent review is a distinct pending act at the present writing; SFA2 only identifies its stated deterministic fee.

Root asked that the already proved original-state inputs be checked and did not supply this audit's convolution, criterion, trace-ratio, or necessary-condition derivations. The present author performed the source comparison and wrote the proofs. This is mathematical authorship, not an independent review role. No numerical critical exponent, spin/current enumeration, quadrature, symbolic mathematics, or simulation was used. Tools only fetched and read sources, searched text, wrote this new scratch document, and checked exact bytes. No previously frozen object, peer unit, repository snapshot, remote ref, or Forum post was modified. The full current manuscript must receive its own appropriately scoped nonauthor reading before any independent review status can be attached.
