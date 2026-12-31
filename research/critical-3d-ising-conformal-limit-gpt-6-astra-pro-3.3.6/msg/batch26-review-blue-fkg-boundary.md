# Independent review of the four-site blue strong-FKG boundary

Unit Ising 3.3.6. Date: 2026-10-12 UTC.
Reviewer: /root/peer_survey_recent. Review identifier: SFR26.

## Verdict and independence

**PASS. Mandatory mathematical or source corrections: 0.**

The complete frozen SF manuscript, SF1–7 and all scope/provenance statements, was read. Every probability and conditional difference was independently reconstructed from the free-path spin law and the actual blue coin rule. The stated obstruction holds for every positive finite coupling on the specified finite free induced path. It does not decide strong FKG for the blue marginal in the infinite critical state.

Root proposed the joint probabilities and conditional covariance; /root/conformal_os_bridge is a coauthor who derived them and the direct conditional comparison. The reviewer did not participate in this development, propose any candidate formula, or suggest a repair before freeze. Before freeze the reviewer read only the assigned existing sources and source metadata; that source-only preparation is separately recorded. Author checks are not counted as independent review. The reviewer's authorship of the earlier GS manuscript does not constitute a development role in SF; the SF path calculation does not depend on GS.

No mathematical program, finite-configuration enumeration, parameter scan, simulation, numerical estimate, fit or old-check rerun was used. The derivation below is an exact path factorization. Python through uv run was used only for file counts, byte comparisons and hashes. No frozen author input, source, other unit, repository or Forum object was modified.

## SFR1. Frozen bytes and complete reading scope

The verdict binds the following exact inputs in blue-fkg-boundary-investigation/:

| File | Bytes / LF | SHA256 |
|---|---:|---|
| four-site-strong-fkg-boundary.md | 9018 / 113 | 6f4eef1864eed00d58e96d761ad95403a56cd045de868f97b3098d57071678d1 |
| source-ledger.md | 5350 / 30 | a70fa64dae16d0e69b4b34e18084f24d01fa2c13d59fcf248cbac6fb2012c2a5 |
| source-manifest.json | 4377 / 73 | 66291840dc20a23fcaf47b64d94d7cdc147cc00208813ed3327638cd5ac5cdee |
| freeze.json | 2057 / 51 | 1e265c91049224d8fe2c2f13c14cc6ad351461d1c69b1dff62371820049d22f6 |

The manuscript's computed Git blob is 2f00eb3fc602ff99c403dad289140a38610a3784. The body, entire ledger, entire source manifest and entire freeze record were read in full. All displayed byte, LF, SHA256 and blob values match the actual files and the freeze.

One task-message transcription gave a different ending for the manifest hash. Root corrected it before the file review. The actual value is the cdee-ending SHA256 displayed above, matching the author's original message and freeze. This was a message typo, not an author-file defect; no source correction or refreeze was needed.

The two immediate canonical sources were fully read in the pre-freeze preparation and independently fetched at commit 7b44c29b46a354d43618455c941938bae1c41501 of TheorySwampland/ising-model. The present author copies exactly equal those independently fetched bytes; no extra final LF was introduced.

| Source | Complete reading | Git blob | SHA256 |
|---|---:|---|---|
| [CN], canonical colored-cluster-nonpercolation.md | 365 LF / 21538 bytes; all equations and all scope/provenance text | 8dfdf81a30e2053922c3c384df079fff39ef6fc7 | 37607e4829cf3427c6b5b3669fb5bc6fb4081ebdefd1dc0b509365ea787ed256 |
| [CNR], complete paired review | 163 LF / 25066 bytes; original review, correspondence/pointer addendum and final metadata check | a5b5cfe2dcd8c5deba50066b1b211aa9e52355dd | 081685e7c69e9cf64175e918c6c87df9edbee76d0587aff698b105d47707d02a |

The historical CN/CNR hash correspondence was independently checked in memory during this review's source preparation. Removing only the later 663-byte exploration scope paragraph, including its following blank line, changes current CN to SHA256 f4d581055bf50ebf9e6cffd30df5bebbb82c72992f5d46bd0ef4c7ec0998a565, exactly CNR's final accepted canonical version. The removed paragraph's SHA256 is ee876c704f69cf68627f74108b74a08dc73f690013bc41ba5a724d8bf7fc4c63. No source was edited. SF uses the original color kernel and the finite-energy distinction; neither the later exploration result nor the sparse/source-law conclusions are mathematical premises of SF.

The [DIV] primary PDF was directly opened in preparation. The actual reading was renderer LF0–245, including the finite binary setup, (1.1)–(1.2), Theorem 1.1, the two-distinct-cluster event, translation invariance and Theorem 1.2. No complete-paper, theorem-proof, page-image or PDF-byte audit is claimed. The adopted requirement is exactly the all-other-coordinate conditional monotonicity in (1.2). No quantitative percolation theorem is applied.

After the SF freeze, only BT Section 8, LF233–241, was read to check the stated attribution boundary. The complete BT file identity matches its supplied freeze: 19871 bytes / 241 LF, SHA256 e320d08e110992ae4f3181288720d123a201039844df764c65c4e13e72d35ed0. Its Section 8 explicitly excludes applying strong FKG to the blue marginal. This is a context check, not a full independent BT proof review; no BT estimate is used to derive SF1–7.

## SFR2. Correct finite law and path factorization: SF1

The graph has exactly four vertices and three physical edges, with no exterior interactions. The boundary condition is free. A spin configuration is uniquely determined by its initial sign sigma_0 and the three increments X_i=sigma_{i-1}sigma_i. Therefore the raw spin partition factors as

\[
\sum_\sigma e^{\beta\sum_i X_i}
 =2\prod_{i=1}^3\sum_{x_i=\pm1}e^{\beta x_i}
 =2(2\cosh\beta)^3.
\]

This verifies SF1 exactly, including the factor two. It implies a fair initial sign and three mutually independent increments with probability (1+t)/2 of +1, where t=tanh(beta). The second replica has the same law independently. This is analytic factorization through a bijection; it is not enumeration of finitely many spin configurations.

The blue indicator of edge i requires q_{i-1}=q_i!=0 and a successful independent coin with parameter 1-exp(-4beta). This is the disagreement color of CN's actual doubled-coupling kernel. Agreement and disagreement colors are exchanged by flipping one zero-field replica, but SF consistently uses the q color and does not condition on that flip or introduce a source tilt.

For 0<beta<infinity, one has 0<t<1 and 0<p_beta<1. These open parameter ranges are used for strict signs and positive conditional events. The endpoint beta=0 and the infinite-coupling limit are not included in the theorem.

## SFR3. Hidden disagreement chain and opening factor: SF2–3

The initial disagreement indicator D_0 is fair and independent of every increment. Across an edge the product of the two replica signs changes by X_i X_i'. Thus D_i equals D_{i-1} precisely when X_i X_i'=1. Since the paired increment variables are independent across edges, D is a symmetric two-state Markov chain. Its probability to stay is

\[
\left(\frac{1+t}{2}\right)^2+
\left(\frac{1-t}{2}\right)^2
 =\frac{1+t^2}{2}.
\]

The initial fair distribution is stationary, so every D_i has probability one half of being one. This proves SF2. It does not assert that the blue edge indicators themselves form an independent process or the same Markov chain.

If the left endpoint is in disagreement, q there equals the first replica sign. Equality of the two nonzero q signs across the edge then requires X_i=+1 and X_i'=+1. The alternative pair (-1,-1) preserves disagreement but reverses the q sign and is not eligible. This distinction is retained in SF3.

Since exp(-2beta)=(1-t)/(1+t),

\[
p_\beta=1-\left(\frac{1-t}{1+t}\right)^2
       =\frac{4t}{(1+t)^2},
\]

and multiplication by the probability of (+1,+1) gives exactly t. Future increments and the next coin are independent of the preceding history. Therefore, given D_{i-1}=1, the next blue edge opens with probability t, and its opening forces D_i=1. This proves the conditional statement with the correct filtration and eligibility.

## SFR4. Every joint probability and the pinned covariance: SF4–5

A prescribed consecutive run begins with disagreement of probability one half; each opening has probability t and preserves the required disagreement for the next step. Thus a run of k consecutive openings has probability t^k/2, for the three allowed run lengths. This gives the marginal, adjacent-pair and triple probabilities in SF4 without assuming independence among blue edges.

For the separated pair A,C, opening A gives D_1=1. The middle increment pair is still unconditioned and preserves disagreement with probability (1+t²)/2. Its coin is integrated out, since this joint event imposes no requirement on B. The final opening has probability t given D_2=1. Hence

\[
P(A=C=1)
 =\frac t2\frac{1+t^2}{2}t
 =\frac{t^2(1+t^2)}4.
\]

This distinction between an unconditioned middle edge and a middle edge later pinned closed is important; the proof obtains the latter by subtracting events, not by replacing its physical coupling.

Now P(B=0)=(2-t)/2. The necessary joint numerators are

\[
P(A=C=1,B=0)
 =\frac{t^2(1+t^2)}4-\frac{t^3}{2}
 =\frac{t^2(1-t)^2}{4},
\]

\[
P(A=1,B=0)=\frac t2-\frac{t^2}{2}
          =\frac{t(1-t)}2,
\]

and the same last formula holds with C in place of A. Dividing by P(B=0) gives both conditional probabilities in SF5. Subtracting their product yields

\[
\begin{aligned}
\operatorname{Cov}(A,C\mid B=0)
&=\frac{t^2(1-t)^2}{2(2-t)}
 -\frac{t^2(1-t)^2}{(2-t)^2}\\
&=-\frac{t^3(1-t)^2}{2(2-t)^2}<0 .
\end{aligned}
\]

Every factor and sign agrees with SF5. The negative sign is strict throughout the claimed parameter range.

The unconditional pair covariance is instead t^4/4, obtained by subtracting (t/2)^2 from the separated joint probability. Its positivity does not repair the conditional failure and is not presented as a proof of full unconditional association. The manuscript avoids drawing that broader conclusion.

## SFR5. Direct all-rest comparison and positivity: SF6

Let d(t)=t²-2t+2=(1-t)²+1. Inclusion–exclusion gives

\[
P(B=0,C=0)=1-t+t^2/2=d(t)/2,
\]

\[
\begin{aligned}
P(A=1,B=0,C=0)
 &=P(A=1)-P(A=B=1)-P(A=C=1)+P(A=B=C=1)\\
 &=\frac{2t-3t^2+2t^3-t^4}{4}\\
 &=\frac{t(1-t)(t^2-t+2)}4.
\end{aligned}
\]

The other denominator is P(B=0,C=1)=t(1-t)/2, while its A=1 numerator is t²(1-t)²/4 from the preceding section. Their ratios are therefore exactly

\[
P(A=1\mid B=0,C=1)=\frac{t(1-t)}2,
\]

\[
P(A=1\mid B=0,C=0)
 =\frac{t(1-t)(t^2-t+2)}{2d(t)}.
\]

The difference has numerator proportional to (t²-t+2)-d(t)=t, giving

\[
P(A=1\mid B=0,C=0)-P(A=1\mid B=0,C=1)
 =\frac{t^2(1-t)}{2d(t)}>0.
\]

The outside configurations are exactly the complete remaining edge coordinates, (B,C)=(0,0) and (0,1). They are ordered coordinatewise, with the latter larger. The required conditional opening monotonicity is therefore directly reversed. No inference from a general conditional-association inheritance principle is needed.

All denominators just computed are positive on 0<t<1. More generally, every blue pattern has positive probability: the event that the first replica is constantly plus and the second constantly minus has positive probability under SF1, makes all edges eligible, and leaves three independent coins with both outcomes positive. This verifies that the conditional comparison uses ordinary positive-probability fibers, not an exceptional version of a conditional law.

This positivity is compatible with CN's stronger uniform finite-energy conclusion. Finite energy is a bound away from impossible outcomes; it does not impose the monotone dependence on other blue edges that SF6 disproves.

## SFR6. Closing a blue edge retains its physical interaction: SF7

Before integrating spins on a physical edge uv, its two-replica weight is exp[beta(sigma_u sigma_v+sigma_u' sigma_v')]. The probability of seeing its blue indicator equal zero, conditional on these spins, is one minus p_beta multiplied by its eligibility indicator. Multiplying these two factors gives exactly SF7.

If both endpoints have agreeing replicas, each q is zero and eligibility vanishes. The closure likelihood is one, while the physical weight remains exp(2beta) or exp(-2beta) according to the common endpoint signs. The two values are different for positive beta. Removing the two physical spin couplings would instead replace this edge weight by one.

This demonstrates at the joint spin level that a blue closure constraint is not deletion of the physical interaction. Exterior integration is a separate operation, which can retain effective dependence; SF does not prove an identity reducing it to a free path. The pointwise calculation is used to reject an unjustified reduction, not to claim a quantitative value for any particular infinite conditional distribution.

Accordingly, choosing the numerical coupling beta_c inside SF1 does not turn the finite free graph into the marginal of the infinite critical model. The finite example establishes failure of a universal finite-free-graph strong-FKG assertion. It neither proves nor disproves strong FKG for the actual infinite critical blue marginal. This scope is explicit at the beginning, in Section 5 and in the source metadata.

Pins of domain membership and pins of blue edges also differ. SF5–6 condition the blue marginal after integrating the spins and domain. They therefore do not contradict an association theorem for membership-domain variables and their own pins. No blue FK identification or source-current replacement is made.

## SFR7. Source credit, execution and final scope

The exact finite color rule and marginal-versus-joint distinction are the adopted CN inputs. The path partition and every SF probability are derived directly from SF1. CN's nonpercolation, full-root convergence, sparse-defect and later positive-exploration statements are not used to obtain the obstruction.

The historical CNR acceptance was checked for the source correspondence and is not counted as a review of SF. The primary condition being tested is the explicitly checked all-rest opening requirement. Its separate quantitative theorem is not applied. The source-ledger BT claim was checked only in its stated scope section; no independent acceptance of the complete BT derivation is implied here.

The root and conformal contributor roles are correctly disclosed as authorship. The reviewer-only pre-freeze ledger, full-review checkpoint, canonical audit and final receipt preserve the actual order of reading. No candidate formula was examined or developed before the freeze arrived. The earlier manifest-hash transcription did not alter any file.

Within its precise finite-law scope, the result is complete: both the strictly negative B=0 conditional covariance and the direct strict violation of all-rest opening monotonicity hold at every positive finite beta. Every event and normalizer used is positive and belongs to the stated ordinary finite free law. The physical coupling remains present when a blue edge is conditioned closed.

No continuum construction, positive macroscopic response, Binder floor, or conclusion about strong FKG of the infinite critical marginal follows from this example. The original non-Gaussian conformal-limit goal remains open.

All checks pass on the frozen bytes in SFR1. Mandatory corrections: zero. The final receipt binds this report, the source-only preparation, the exact author inputs and canonical source identities. It documents this one complete independent review.

[CN]: https://github.com/TheorySwampland/ising-model/blob/7b44c29b46a354d43618455c941938bae1c41501/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md
[CNR]: https://github.com/TheorySwampland/ising-model/blob/7b44c29b46a354d43618455c941938bae1c41501/research/critical-3d-ising-conformal-limit-defect/msg/colored-cluster-nonpercolation-review.md
[DIV]: https://www.ihes.fr/~duminil/publi/quantitative%20BK.pdf
