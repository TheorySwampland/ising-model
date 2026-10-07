# Independent review: same-source ordinary-fold transport and line compensation

Unit **Ising 3.3.1**. Reviewer: survey_geometry; author: survey_stress. This is a scratch mathematical review. No author, repository or peer file was edited, and no numerical test is used as mathematical evidence.

**Verdict: PASS for AP1–AP17 and the stated finite-model scope.** The exact nonnegative decomposition, sufficient recovery criterion, biased-allocation six-pair table, first-pivot connector calculation, 24-to-six source multiplicity, and balanced-cut lower bound are correct. The final author text explicitly imposes the degree and rung bounds needed for its constants. No further correction is requested. The result does not prove a reverse comparison in the three-dimensional boxes, a scale-uniform positive connector amplitude, or any original O1–O5 obligation.

## 1. Exact author binding and reading boundary

The complete 245-line author manuscript was read, including all hypotheses, AP1–AP17, and its final limit-order qualifications:

- Path: peer-read/ordinary-fold-all-pair-transport-exploration.md.
- Bytes: **14843**.
- SHA256: 7dedf7639a1f20061fc5ad7a5e7a90cea7e1c3e1a1a45c612f3f5c0d7ddc6e97.
- Git blob: 32e0f99af9b87c52a759c886064760192bfd9526.

The original 14648-byte candidate, SHA256 7f9a51c6b1226f0fe0e5204eef503b4c69280cac253d34c3ea2fda382c30fcb8, had an overly broad introductory graph description for the subsequently fixed constants. The author clarified the standing hypotheses to
\[
 \deg_H(i)\le6,\qquad h_i\ge0,\qquad h_i+\beta\deg_H(i)\le6\beta.
\]
The final text was read with those hypotheses in place; this review binds the final hash above. Reflection symmetry alone would not supply those bounds.

The following input files were also reopened and their bytes hashed directly:

| Input | Read in this review | SHA256 | Git blob |
|---|---|---|---|
| peer-read/ordinary-fold-connector-defect-interface.md | Complete OF1–OF19 and scope; AP uses OF1–OF10 | 99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da | cf5f3169f76b13178e109013523be707ff3a531b |
| peer-read/ordinary-fold-direct-insertion-obstruction.md | Complete DI1–DI12 and scope; line law rederived below | 9768b9bdad3249b5efbf9005003ccead66284682a705e62a1686595fe7d95533 | 41f14ee0e004aabf02eb64871652433b1ee16f66 |
| research/critical-3d-ising-conformal-limit-defect/work/smooth-bulk-allocation.md | Equations (10)–(22), including actual connector, common-past Doob formula and insertion proof | c2a902a6cc4d14651d777945bcb6af95baf6c838b79f14f1d20c6f6fb12a6371 | 48198d0e86364ef8c23ef8ec5c84163752fdbd06 |

The peer input is pinned to 047b2744f581ba861fe41424c559588792a20d72; the local bytes match that declared blob. Its complete manuscript and allocation source had been read in the earlier OF audit. This turn reopens the specified equations rather than claiming a fresh complete audit of every historical primary source. Allocation FKG, the fourth-Ursell sign, GKS and Edwards–Sokal retain the provenance recorded in OF. The reviewer previously authored DI; the present independent non-author review is of AP, and does not relabel DI as independently authored evidence.

## 2. AP1–AP9: exact accounting and the missing reverse estimate

Write \(S=(X+Y)/2\), \(T=(X-Y)/2\). Conditional on the allocation, the two color systems have zero mean and are independent, giving \(\kappa(S,S,T,T)=\operatorname{Cov}_\pi(F,-H_-)\). Reflection makes cumulants with an odd number of \(T\)'s vanish. Direct expansion gives
\[
 \kappa(X,X,Y,Y)-\kappa_4(X)
 =-8\kappa(S,S,T,T)=8\operatorname{Cov}_\pi(F,H_-).
\]
With \(D=-\kappa_4(X)\) and \(D_{\rm ref}=-\kappa(X,X,Y,Y)\), this is exactly AP2. The original fourth-Ursell sign gives \(D_{\rm ref}\ge0\). Recovering the full fold covariance alone therefore need not recover a fixed fraction of \(D\).

At a fixed reveal past, the law of the other unrevealed bits is the mixture \(pE_1+(1-p)E_0\). Hence
\[
 a=pE_1(U_1-U_0)+(1-p)E_0(U_1-U_0),
\]
and cancellation proves
\[
 E_1U_1-E_0U_0-a
 =p(E_1U_0-E_0U_0)+(1-p)(E_1U_1-E_0U_1).
\]
Both fixed-bit functions \(U_0,U_1\) are increasing for \(U=F,H_-\); allocation conditional FKG makes the last expression nonnegative. AP3–AP4 thus require no monotonicity of \(\partial_iU\), of the retained connector, or of a current configuration.

The source insertion bound holds coefficient by coefficient. For old endpoints, expand the even star insertion and retain its two-neighbor terms; the denominator is at most \(q_6\). The two distinct-pair FK events are precisely OF5, with an unordered neighbor pair and ordered source pair. If an endpoint equals the pivot, the retained connector is zero and the contact increment is nonnegative. If the source endpoints coincide, the old diagonal correlation is constant and no negative term arises. Thus repeated labels do not invalidate \(e_i^\pm\ge0\).

Putting \(a^\pm=d^\pm+e^\pm\), expansion of the exact Doob product
\[
 p(1-p)(a^++r^+)(a^-+r^-)
\]
gives exactly \(\lambda_\beta^2p(1-p)c^+c^-\), the three discarded-insertion terms in \(E_\eta\), and the three transport terms in \(T_\eta\). No term is omitted or double counted. Summing and using AP2 proves AP7. All products use the same actual reveal past. Expansion in source labels keeps nonnegative coefficients throughout, so merely summing the physical pairings cannot cancel those residuals algebraically.

The declared degree/rung bounds give full conditional log odds in \([-12\beta,12\beta]\). The resulting probability interval survives partial conditioning. Therefore
\[
 \kappa_\beta I_\eta\le W_\eta\le I_\eta/4.
\]
AP7 yields \(D\ge8b_\beta I_\eta\), where \(b_\beta=\kappa_\beta\lambda_\beta^2\). If the additional premise AP9 holds, then
\[
 \varepsilon D\le8\lambda_\beta^2W_\eta
 \le2\lambda_\beta^2I_\eta,
\]
proving precisely \(I_\eta\ge\varepsilon D/(2\lambda_\beta^2)\). The manuscript correctly leaves AP9 unproved in critical boxes.

## 3. AP10–AP14: direct line-law and six-pair verification

On the original finite free line, physical bond products are independent with mean \(t=\tanh\beta\). The central bond is \(\alpha_0\); successive allocation ratios are products of the two independent reflected side bonds. Thus
\[
 E\alpha_0=t,\quad E(\alpha_j/\alpha_{j-1})=\rho=t^2,
 \quad m_j=t\rho^j.
\]
This gives the biased allocation Markov chain. The identity \(\tanh(2\beta)=t/p_0\), \(p_0=(1+\rho)/2\), converts same-color run probabilities into color-correlation means. No complement invariance is available or used.

For disjoint intervals \([a,b]\), \([c_0,d]\), put \(g=c_0-b\). The joint plus/minus event has bridge factor \((1-\rho^g)/2\), so
\[
 EF_{ab}G_{c_0d}
 =\frac14t^{b-a+d-c_0}(1+m_a)(1-\rho^g).
\]
Subtracting from the product of means and using \(m_{c_0}=m_b\rho^g\) gives
\[
 -\operatorname{Cov}(F_{ab},G_{c_0d})
 =\frac14t^Q(1+m_a)(1-m_b)=A_*.
\]
Color reversal gives \(B_*\). For crossing and nested pairings the plus and minus interval events are disjoint, so the negative covariance is the product of their means. Their interval lengths sum to \(Q\), giving the other four table entries. The six-pair covariance sum is consequently \(3(A_*+B_*)\).

For the first pivot \(i\) with the stated two-site margins, removal of \(i\) disconnects its two path neighbors. Exactly one orientation of the unordered neighbor pair can connect the ordered source endpoints. Free tree FK open probabilities equal \(c=\tanh(2\beta)\), giving connector factor \(c^{y-x-2}\). The allocation run omits two transitions and substitutes a two-step transition of equal-sign probability \(h_\beta=(1+\rho^2)/2\). Its expectation is therefore
\[
 \frac{1\pm m_x}{2}\,p_0^{y-x-2}h_\beta c^{y-x-2}
 =\frac{1\pm m_x}{2}\,h_\beta t^{y-x-2},
\]
which proves AP12. The expectations are unconditional specifically because this pivot is first.

The four crossing/nested products are \(h_\beta^2t^{-4}\) times their table entries. The disjoint pairings vanish for every deterministic order because their permissible pivot intervals are disjoint. Hence
\[
 \sum J_i=2h_\beta^2t^{-4}(A_*+B_*),\qquad
 \sum[-\operatorname{Cov}]=3(A_*+B_*).
\]
This verifies AP14, including its factor \(2/3\). Other physical pairings repair this particular paired line obstruction. That fact neither cancels AP7's residuals nor establishes a general inverse.

## 4. AP15–AP17: source multiplicity and a common balanced cut

For globally distinct ordered positions \(a<b<c_0<d\), the original line four-spin moment equals \(G_{ab}G_{c_0d}\); each other Wick product is \(t^Q\). Thus \(K_4=2t^Q\). An unordered quartet contributes
\[
 24f_af_bf_{c_0}f_dK_4=48f_af_bf_{c_0}f_dt^Q
\]
to the original same-source deficit.

For the connector product, the six choices of the plus pair have two internal orderings in each factor, giving \(6\times4=24\) ordered assignments. Its first-pivot contribution is \(4f_af_bf_{c_0}f_d\sum J_i\), not 24 times that six-pair sum. Since
\[
 A_*+B_*=\frac12t^Q(1-m_am_b),
\]
the exact coefficient ratio is
\[
 \frac{h_\beta^2}{12t^4}(1-m_am_b).
\]
This is a kernel/coefficient ratio, or the ratio for a positive source product. If that product vanishes, the corresponding multiplied inequality is \(0\ge0\). Distinct nonnegative integers \(a<b\) give \(m_am_b=t^{2a+2b+2}\le t^4\), proving AP16 uniformly in the line length and source gaps for each fixed \(\beta>0\).

For one fixed \(i\), every quartet retained in \(D_{{\rm bal},i}\) meets the same connector margins. A single deterministic order starting with \(i\) works for all of them. Nonnegativity permits summation and then maximization over this one pivot, proving AP17. Original source coefficients and variance are retained; the balanced contribution is not separately normalized.

No fixed-fraction balanced-cut theorem for every source is claimed. The author correctly rejects choosing a separately optimal order for each quartet: \(\max_\eta\sum_qJ_{q,\eta}\le\sum_q\max_\eta J_{q,\eta}\) has the wrong direction for that proposed lower bound.

## 5. Final scope and validation

The line is an actual uniformly coupled induced cubic subgraph. Its formulas remain valid when its coupling is assigned the full cubic model's critical value. Its geometry and point/sparse sources do not become statements about the prescribed three-dimensional boxes or smooth macroscopic sources. The quartet amplitude may decay exponentially; AP16 is a ratio assertion.

AP7 is an exact same-law decomposition, AP9 a conditional recovery criterion, and AP17 a finite-line balanced-cut theorem. None establishes a positive lower amplitude for the original-box \(\Gamma_R\). Mesoscopic removal and record-scale separation do not supply a retained-energy fraction. A future critical-box comparison still needs fixed physical scale and source, finite deterministic optimization, then the prescribed outer-volume limsup, with a compatible uniform estimate. No infinite allocation law, future-dependent adaptive order, or exchange of maximum and limit is used here.

Validation consisted of complete author readback, the stated source rereads, independent algebra and tree/Markov derivations, and direct byte/SHA256/Git-blob checks. No numerical search, finite-graph test, new source fetch or repository mutation was performed. The companion JSON binds the final author, inputs and review scope. The original non-Gaussian conformal-limit problem remains open.
