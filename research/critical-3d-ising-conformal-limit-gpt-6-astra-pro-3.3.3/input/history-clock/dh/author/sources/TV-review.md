# Review: original NS total variation and the unavoidable transverse remainder

Reviewer: audit_scale, Ising 3.3.4. Author: audit_native. Date: 2026-10-08 UTC.

**PASS, with no mathematical or scope revision requested.** I read the complete frozen TV manuscript, TV1–21 and all eight sections, and independently reconstructed the strict initial-overlap estimate, the original stopped-history total-variation telescope, and their consequence for the ordinary-law remainder. The resulting lower bound is a necessary annealed cost on the stated H family. It supplies no upper payment for that cost and no positive critical amplitude by itself.

The contribution boundary is substantive. I authored P and T-v2, which supply the local determinant, canonical payment and ordinary-law transverse interface. I did not develop this manuscript's new initial-overlap margin or its full-history lower argument. This review independently audits those new arguments and their combination and stated scope. Its examination of TV11–18's local P/T formulas is an author-input transcription/interface check, not an extra nonauthor review vote for my own earlier proofs. Root's involvement described in the manuscript remains development/scope feedback, not an independent-review vote for TV.

No author file, frozen input, repository file or peer file was edited. No mathematical program, old checker, finite enumeration or simulation was executed for this review. Hash and source-byte checks are identity checks only.

## 1. Exact reviewed objects and reading boundary

The reviewed TV object is `next-batch-nonbridge-total-variation-payment.md`: 19,691 bytes, 273 LF, zero CR; Git blob `4cfa11e61157c9e18c52e15f885303f439f3e43b`; SHA-256 `b9444fba65fd479dca50f98d9466112f2a249ee4a1bf79ca455e871d267d090b`.

The following source manuscripts were also read in full for this review:

| Input | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `next-batch-native-nonbridge-likelihood-v2.md` | 26982 | `9c0e770c037ee8761b78518038f82f69f725e84b` | `2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8` |
| `review-next-batch-native-nonbridge-likelihood-v2.md` | 17757 | `3b137dfc89c7c1022a6b9f404083667d23b4bc3b` | `bf6d0bbd23cc7c97d728a31da7611a705de073e0060a4dbd070ce50fdde4fc19` |

The local T-v2 input is `next-batch-transverse-nonbridge-payment-v2.md`, 18,649 bytes, blob `de29179386c3c5e8e4a95217817c60acc0351d65`, SHA-256 `febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9`. Its mathematical body was read and written by me in the preceding author branch; its unique v1-to-v2 change made T19's constant explicitly nonnegative. The cited original P is blob `cfec67389d8d896345837722f4c12851c8750f0d`, SHA-256 `6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9`. These are adopted author inputs, not independently re-audited upstream theorems here.

Earlier in this continuation I read all of the peer331 P26 NS manuscript, `batch23-peer331-p26-NS.md`, pinned to ref `90deb74b99565ced4f941b29e8a9e9c0ab797f87`, blob `4bfd30235d994c7bf39717ea43abd9be8f0f9048`, SHA-256 `c95d057fcb94b351d8d6137bc276bf5fb9b77c7d856ed52b22afcb0b89d740fb`. That read supports the precise law distinction discussed below. Its full review and all-real companion were not read here, and no conditional-information result from that different selected law is needed for TV1–21.

The original NS/KS/SP completed-current construction and PR/SL initial-moment theorems remain adopted inputs through N-v2's explicit statements and the complete existing N review. I did not newly read every one of those ancestor manuscripts, their code or all cited primary papers. The source-boundary audit below checks the exact N interface used by TV, rather than claiming to rebuild the infinite critical current experiment from first principles.

## 2. TV1–2: normalization, absolute continuity and the shared stop

The source is the original nonnegative spin sum X_w and V=EX_w². Lebowitz gives nonnegative fourth-defect summands, while EX_w⁴>=V² is ordinary Cauchy–Schwarz. Hence
\[
0\le\delta=\frac{3V^2-EX_w^4}{2V^2}\le1,
\qquad 1\le c=3-2\delta\le3.
\]
No alternate factor-two definition of delta is introduced. At every fixed nonzero finite or summable source, the already proved diagonal fourth contribution also gives strict delta>0; this does not constitute a uniform lower bound as the source width grows.

The actual connected initial lattice/box makes G_G(a,b) and G_G(x,y) positive on nonzero source support. P's initial prior is the original product of the two correlated physical-pair priors, pi_ab pi_xy. Q's prior is chi_4/c; its changed first current has source ab triangle xy while its second current and nominal query rule are those in N. The same observed prefix determines the next edge under either law. There is no sampling of an independent new pair at later prefixes.

The common stop is before a queried edge would first separate x,y, or at normal nominal-source extinction. Consequently the forbidden separating answer is never included in the compared answer kernels. N's source-feasibility argument gives the same positive prefix support up to that stop. Its terminal cylinder cancellation, finite fixed-source lifetime and terminal absolute continuity give exactly
\[
Q_T=Z_TP_T,\quad Z_T=\frac{r_T^{xy}}{cG_G(x,y)},
\quad E_PZ_T=1,
\]
and the UI martingale Z_{n wedge T}=E_P(Z_T|F_{n wedge T}). This is a probability likelihood, not a killed density with missing terminal mass.

N's cut restrictions give d=P_T(E_sep)<=l<=delta, Q_T(E_sep)=m/c and m=2−2delta+l. In particular m=c−1+l. The distinction d<=l is retained throughout TV; d has not been replaced by l as an equality. These are the correct inputs for the later event lower bound.

## 3. TV3–6: the strict initial overlap and the correct moment measure

Set a_0=g_G(abxy)/(G_G(a,b)G_G(x,y)). GKS applied to the two even spin monomials gives a_0>=1, including repeated physical labels after parity reduction. Under the original P_0,
\[
E_{P_0}a_0
=\sum_{a,b,x,y}\frac{w_aw_bw_xw_y}{V^2}g_G(abxy)
=EX_w^4/V^2=c.
\]
The fixed summable source makes this source expansion legitimate. Thus Y=a_0−1>=0 and EY=c−1, in the measure actually used in TV3.

The initial likelihood is a_0/c, so the overlap formula for two probabilities gives
\[
1-\operatorname{TV}(Q_0,P_0)
=E_{P_0}\min(1,a_0/c)
=\frac{1+E_{P_0}\min(c-1,Y)}c.
\]
This independently verifies TV4 and all its factors. Denote the last expectation by B. Then 0<=B<=c−1; when c>1, positive EY forces positive B. If c=1, nonnegative Y has mean zero and hence vanishes almost surely, so B=0 and Q_0=P_0. Any initially determined stop flag is a deterministic function of the retained marks and does not change this initial TV calculation.

The new uniform claim requires N5, which is an L^p bound for Z_0=a_0/c under **P_0**. To verify that no reference direction was reversed, write N's D_4=dchi_4/dnu_4 and U=dnu_4/dP_0. Then
\[
E_{P_0}Z_0^p=c^{-p}E_{\nu_4}(D_4^pU^{p-1}).
\]
N5 uses a Holder exponent alpha>1 with p alpha<2, the reviewed D_4 moment below order two, and the positive moments of U under nu_4. Thus it supplies precisely the needed P_0 estimate, on the same fixed H family. It is not a moment under Q, a terminal-density estimate, or an assertion of independence under the response-selected law.

Choose any fixed p in (1,2) and let E_{P_0}Z_0^p<=C_p on that family. Since EZ_0=1, one may and indeed must take C_p>=1. With M_p=3^p C_p,
\[
E Y^p\le E a_0^p=c^p E Z_0^p\le M_p.
\]
For 0<delta<=1/2 one has 2<=c<3 and EY=c−1>=1. Put A_p=(2M_p)^{1/(p−1)}>=1. The elementary tail inequality gives
\[
E[Y;Y>A_p]\le\frac{EY^p}{A_p^{p-1}}\le\frac12.
\]
On 0<=y<=A_p, min(1,y)>=y/A_p. Since c−1>=1,
\[
B\ge E\min(1,Y)
\ge A_p^{-1}E[Y;Y\le A_p]
\ge\frac1{2A_p}=\beta_H>0.
\]
This proves TV5–6 without an unproved lower tail or bounded-support hypothesis. The constant is small but is uniform on the stated H family. An arbitrary possible Gaussianizing sequence is not asserted to meet that family. The exact formula TV4 itself has no H assumption.

## 4. TV7–10: the real stopped-history TV telescope

At each retained prefix, Q is absolutely continuous with respect to P by N1. Therefore the P answer kernel is defined on the Q-positive prefix support used in the next step of the proof. The next query edge and stop status are deterministic functions of that same prefix; they introduce no extra conditional discrepancy.

For a nonbridge, the residual colors are independent under each conditional current kernel and the second color has the same law. Taking a product with a common probability factor preserves TV exactly, so the two-color answer discrepancy is the first-color Bernoulli TV |q_k−p_k|, with no missing factor two. At an allowed bridge the target marks are on one side of the cut and their source toggle leaves the forced first parity unchanged; the second parity is unchanged as well. That kernel discrepancy is zero. This confirms the definition of J in TV7 from N's real kernels, without conditioning on eventual separation.

For a finite horizon, insert the intermediate law obtained from Q's existing prefix marginal followed by P's next kernel. The first part of the resulting triangle inequality is the Q-average of the conditional-kernel TV. The second is bounded by the previous prefix TV by contraction. Thus
\[
\operatorname{TV}(Q_{0:n+1},P_{0:n+1})
\le\operatorname{TV}(Q_{0:n},P_{0:n})
+E_Q\operatorname{TV}(Q_{n+1}(\cdot|F_n),P_{n+1}(\cdot|F_n)).
\]
The weighting is Q, as the manuscript states. It cannot be replaced by P without another change of measure.

Append a deterministic empty answer after the common stop. Then the finite-horizon sigma fields increase to the complete stopped record, including all retained marks and stop flags. N's UI likelihood gives
\[
\frac12E_P|Z_{n\wedge T}-1|
\longrightarrow\frac12E_P|Z_T-1|.
\]
The nonnegative sum of one-step costs increases to the possibly infinite J. This proves TV8. No finite mean of T is needed. Equivalently one could use convergence of TV on increasing sigma fields; no continuity of unbounded entropy is involved here.

The same actual E_sep event has P mass d and Q mass m/c, so terminal TV is at least m/c−d. Subtract the exact initial TV4 and use m=c−1+l:
\[
c\mathcal J\ge m-cd-(c-1-B)=B+l-cd.
\]
Since d<=l and c>=1,
\[
B+l-cd\ge B-(c-1)l\ge B-(c-1)\delta.
\]
This reconstructs TV9 and, using B>=beta_H, TV10. The argument does not reverse Pinsker's inequality; the event TV lower bound and strict initial overlap are the actual mechanism. A negative lower expression can safely be replaced by zero because J>=0.

## 5. TV11–18: adopted local interface, actual change of measure, and remainder signs

The local determinant and canonical coefficient are my own earlier P/T inputs. Their transcription here agrees with T-v2:
\[
J_{xy}=\frac{t|a b_{xy}-b a_{xy}|}{(a+tb)^2},
\quad J^0_{xy}=\Lambda\Delta_{xy},\quad
0\le\Lambda\le t^{-2}.
\]
The notation B_* correctly avoids collision with the initial-overlap B. The source may have arbitrary feasible even cardinality. The source-free, pure-uv and equal-coefficient boundaries are included in the inherited local theorem. Neither an anchor cutoff nor zero projection error is needed for the **canonical** J^0 bound; an arbitrary actual J is not thereby paid. I do not count this repetition as an independent audit of my T proof.

The original prior cancellation is essential for the global combination. At a pre-separation prefix,
\[
\frac{r_k^{xy}}{cG_G(x,y)}\,
\frac{w_xw_yG_G(x,y)}V
=\frac{w_xw_y r_k^{xy}}{cV}.
\]
Multiplying the actual parity TV and summing yields TV14, cJ=V^{-1}E_mu sum w_xw_y J_xy. A target pair currently connected cannot have separated earlier, because the graph only loses edges. Targets in another current component have zero query cost, and diagonal targets have zero cost. No future terminal-event conditioning is added in this conversion to the original completed mu record.

For U=V^{-1}E_mu sum w_xw_y[J−J^0]_+, all summands are nonnegative. The pointwise inequalities
\[
[J-J^0]_+\le J,\qquad J\le[J-J^0]_++J^0
\]
and the original canonical-drop telescope give
\[
0\le\mathfrak U\le c\mathcal J
\le\mathfrak U+t^{-2}l.
\]
This is TV16 with exactly the 1/V normalization claimed. Extreme source odds are included in the canonical sum, but the actual residual may still be large at those odds. The manuscript states that limitation correctly.

If D=D^0+aF−bE, the scalar reverse triangle inequality gives
\[
[J-J^0]_+\le\frac{t|aF-bE|}{(a+tb)^2}.
\]
The transverse functional W in TV18 therefore has U<=W and the same 1/V normalization. This is the T interface, not the full L1 error from P. Pure-mass differences can cancel from it. It is also not identical to U: it is an upper bound on the minimal positive TV excess, which is all that TV19 needs.

All these are extended inequalities with nonnegative sums. The total canonical contribution is finite, bounded by t^{-2}l. In particular if cJ is infinite, U must be infinite. The subsequent lower bounds do not involve a subtraction of two infinite quantities.

## 6. TV19–21: independent verification of the new annealed lower consequence

Combine the two established bounds cJ>=B+l−cd and cJ<=U+t^{-2}l. This gives
\[
\mathfrak U\ge B-(t^{-2}-1)l-cd.
\]
Because t in (0,1), the coefficient t^{-2}−1 is positive. Using d<=l<=delta gives
\[
\mathfrak W\ge\mathfrak U
\ge B-(t^{-2}+c-1)\delta.
\]
This checks the sign that would be lost by treating d and l as equal too early. On the H branch B>=beta_H and c<=3, so
\[
\mathfrak W\ge\mathfrak U
\ge\beta_H-(t^{-2}+2)\delta.
\]
There is no missing factor c in beta_H: TV14 and the definitions of U,W multiplied the original Q expectation by c, leaving 1/V rather than 1/(cV). This is the actual original-law average over the complete fixed-policy record, not an isolated conditional-state obstruction.

If delta tends to zero within that same H family, its actual transverse remainder therefore cannot vanish. The statement does not prove that such a sequence exists or that an arbitrary small-deficit sequence intersects H. It also does not upper-bound either U or W. The local projections by themselves, including arbitrarily extreme source odds, cannot account for all required record discrepancy on that hypothetical branch; the remaining original correlations have to contribute.

If a further **uniform** estimate U<=C_* delta, or the stronger W<=C_* delta, were proved on the same H branch with a fixed finite C_*>=0, then
\[
\delta\ge\frac{\beta_H}{C_*+t^{-2}+2}.
\]
This is TV21 and is explicitly conditional. For delta>1/2, the same numerical floor is automatic: beta_H<=1/2 and the denominator is greater than 3. The manuscript does not claim that the upper estimate has been proved or that it is necessary for a deficit floor. Transfer from H to all real scales and the other original conformal-limit requirements are left separate.

## 7. Infinite fixed-source scope and distinct response laws

All density and stopping identities are on N-v2's actual fixed-source laws. The full Gaussian is summable at each fixed width; fixed-prefix source correlations are bounded and feasible source denominators are strictly positive, though they need not have a uniform lower bound over prefixes. Thus each local weighted target sum is finite at a given prefix. Nonnegative target and query sums permit Tonelli; the accumulated transverse quantities can still be infinite. The ordinary loss is the separately paid telescoping account.

N's terminal countable-cylinder identity and UI already provide the infinite fixed-source law on which TV8 is proved. The proof does not pass a large-history TV statement through an unsupported weak thermodynamic limit or assume a uniform lifetime/response bound as the scale grows. The H restriction enters only the uniform initial moment and beta_H. The local original-law upper account holds at every fixed real source width without H.

Peer331 P26 uses the normalized first-killing response K/m, supported on the separating event. This manuscript instead uses N's unconditioned changed-current stopped Q with prior chi_4/c. The selected law K/m does not automatically retain N7's bare Bernoulli kernels. TV's proof correctly keeps the latter law, and the event lower bound uses Q(E_sep)=m/c rather than setting that probability to one. This law distinction is necessary and was preserved.

The proposed charge-priority query policy is absent from the proof. Every mu, P and Q here is the original fixed-order policy's law. My separately authored later two-source conditional-covariance candidate is also not a premise. The full-history lower conclusion therefore applies without supposing the original residual source always contains two sites.

## 8. Final verdict and verification record

**PASS for the new strict initial-overlap margin, original fixed-policy stopped-history total-variation lower argument, and TV19–21's annealed consequence, with the complete manuscript's assumptions and source scopes preserved.** The complete TV1–21 text was examined; its P/T local interface was checked as an adopted author input and is not given an additional nonauthor vote by its own author.

No correction, new checker or repeated numerical test was needed. The mathematical result is that the actual transverse original-law occupation must retain a positive amount on a hypothetical small-deficit H branch. The still-required upper occupation payment remains unproved. The present review does not turn that necessary cost into a positive critical fourth-amplitude theorem or a solution of the full non-Gaussian conformal scaling-limit problem.
