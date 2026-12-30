# Independent review of arbitrary-range plane-pair coercivity, QR

Unit Ising 3.3.10, batch 17, 2026-10-12 UTC.  
Reviewer: /root/survey_early. Author: /root/survey_recent.

**Verdict:** the complete frozen QR manuscript passes this independent
noncontributor review. No mathematical revision is requested.
QR3 is a valid uniform ordinary-variance lower bound for the specified
finite-coupling NN interaction. The response and scale consequences
hold at the manuscript's explicit original-state and M0/MMS hypotheses.
None of these results proves the original non-Gaussian conformal limit.

## 1. Reviewed freeze and independence

All 449 LF of
[work/plane-pair-coercivity.md](../work/plane-pair-coercivity.md)
were read, including QR1--QR17 and all unnumbered claims,
examples, attribution, and scope statements.

| Frozen identity | Independently computed value |
|---|---|
| Bytes | 17,156 |
| LF count | 449 |
| Git blob | 1ea2687481a17b911654112cdcfec3e5c5fd2c58 |
| SHA256 | f43374140b3814b6ee7300aa1c82845c105c38d77d458784c2b749640ef2e54b |

This reviewer independently reviewed the earlier LP theorem, but
did not contribute to the QR independent-site selection, uniform
coercivity, twelve-color refinement, or its consequences. No
mathematical input was supplied to the new QR proof before its
freeze. The present argument was reconstructed after the complete
frozen file was received. Only this review note was written; no
QR, LP, or peer manuscript was edited.

The prior LP publication was independently fetched through the GitHub
plugin at commit 59193a54b7b9fb042aa778fd6536368c4e1a6759. Its
returned blob a0f2e7c08cca11b35589b43b4904a01f833418d0 matched the
accepted LP identity and the local file. Its mathematical body
therefore remains the one already fully checked in
[batch16-plane-bond-review.md](batch16-plane-bond-review.md).

## 2. Conditional independent-site quadratic components

Fix any deterministic finite independent set \(I\) of the physical
plane NN graph. Since all selected vertices lie in the plane,
there is also no three-dimensional original NN edge between
any two selected vertices. Conditioning on **every** spin in
\(\mathbb Z^3\setminus I\) thus leaves the product law
\[
\prod_{i\in I}\frac{e^{h_i\sigma_i}}{2\cosh h_i},
\qquad |h_i|\le6\beta.
\]
All six physical neighbors, including both normal neighbors, are
included. A shared exterior neighbor can correlate selected
spins before conditioning, but is fixed in this conditional law.
No independence of the plane marginal is asserted.

Writing \(m_i=\tanh h_i\), \(\xi_i=\sigma_i-m_i\), and
\(v_i=E(\xi_i^2\mid\sigma_{I^c})\), the variables \(\xi_i\)
are conditionally independent and centered, with
\(v_i\ge v_\beta=\operatorname{sech}^2(6\beta)>0\).
For two different unordered pairs \(e=\{i,j\}\) and
\(f=\{k,l\}\) inside \(I\),
\[
E(\xi_i\xi_j\xi_k\xi_l\mid\sigma_{I^c})=0.
\]
If they are disjoint there are four independent centered
factors. If they share one endpoint, the two other endpoints
still appear singly; their centered factors force zero.
Distinct unordered pairs cannot share both endpoints.
The products are also orthogonal to constants and all
single-site centered factors. Their squared norms are \(v_iv_j\).

Expand the original observable using
\(\sigma_i=m_i+\xi_i\) only at selected sites.
A pair with two selected endpoints contributes its exact
aggregated coefficient to \(\xi_i\xi_j\). No different pair
produces that same quadratic component. A pair with only one
selected endpoint contributes a linear term; a pair entirely
outside \(I\) is constant under the conditioning.
Thus Bessel's inequality in the actual product conditional law
gives
\[
\operatorname{Var}(W_\alpha\mid\sigma_{I^c})
\ge\sum_{e=\{i,j\}\subset I}\alpha_e^2v_iv_j
\ge v_\beta^2\sum_{e\subset I}\alpha_e^2.
\]
Total variance proves QR5 for every deterministic \(I\).
This proof does not require the selected pair graph itself to
be a matching: shared endpoints of the observable are harmless.

## 3. Random selection and the non-NN constant

Let \(S\) be the finite endpoint set of the original observable.
For independent marks of probability \(p=1/5\), retain a marked
vertex if no plane NN neighbor in \(S\) is marked.
Two adjacent vertices cannot both be retained, so the resulting
set \(I\) is always an independent set.

For a nonadjacent pair \(i,j\), neither endpoint belongs to
\(N_S(i)\cup N_S(j)\). The event that both are selected is
exactly their two positive marks and zero marks throughout that
neighbor union. It has probability
\[
p^2(1-p)^{|N_S(i)\cup N_S(j)|}
\ge p^2(1-p)^8=\frac{4^8}{5^{10}}.
\]
Each plane vertex has at most four such neighbors; overlap of
the two neighborhoods improves this lower bound.
Vertices outside \(S\) cannot be selected and impose no extra
marking condition. They remain part of the conditioned physical
exterior in the preceding calculation.

The unconditional variance lower bound of Section 2 is valid
for every deterministic outcome of these auxiliary marks.
Averaging that inequality leaves its left side unchanged and
gives
\[
\operatorname{Var}(W_\alpha)
\ge\frac{4^8}{5^{10}}v_\beta^2
             \sum_{e\in E_0}\alpha_e^2.
\]
This proves the stated \(c_0\). The marks are independent of the
Ising spins; they neither tilt the state nor select an observable
using its realized spin values. The calculation is finite, so
there is no limit of an auxiliary random graph to justify.

## 4. Twelve NN colors, arbitrary cross-block terms, and combination

For direction \(e_2\), the color records orientation,
anchor coordinate \(z_2\) modulo three, and transverse
coordinate \(z_3\) modulo two. The direction \(e_3\) uses the
interchanged construction. These are twelve classes.
Same-color edges in one row have nonzero anchor separation
at least three along the edge, leaving endpoint separation at
least two. Different rows have transverse separation at least
two. There is therefore no physical NN edge between two
different selected blocks. Edges of different orientations
cannot have the same color.

Conditioning on all other three-dimensional spins gives the
product of the displayed two-spin kernels. Each internal
edge has strength \(\beta\), and each endpoint has at most
five remaining physical neighbors. The exponent bound
\(11\beta\) and minimum state probability \(e^{-22\beta}/4\)
are correct.

For
\(R_e=st-\operatorname{Proj}_{\operatorname{span}\{1,s,t\}}st\),
the counting-measure Walsh identity gives
\[
\|R_e\|_{2,\xi}^2
\ge\frac{e^{-22\beta}}4
       \inf_{a,b,c}4(1+a^2+b^2+c^2)
=e^{-22\beta}.
\]
This does not replace the true conditional Ising measure by
uniform counting measure; its minimum atom probability is
used before the counting sum.

The full observable may contain arbitrarily long non-NN pairs
joining different selected blocks. They are not discarded.
Against \(R_e\), a term meeting block \(e\) in one endpoint
has a factor \(s\) or \(t\). If its other endpoint lies in
another block, conditional independence factors out that
block's expectation; if it lies in the exterior it is fixed.
In either case orthogonality of \(R_e\) to \(s,t\) gives zero.
A term not meeting the block factors against \(E^\xi R_e=0\).
Only the aggregated pair using both endpoints survives, giving
\[
E^\xi(W_\alpha R_e)=\alpha_e\|R_e\|_{2,\xi}^2.
\]
Residuals from different blocks are conditionally orthogonal.
Bessel and total variance therefore give the claimed lower
bound for each color even in the presence of all the other
terms of \(W_\alpha\). Averaging over the twelve colors gives
\(c_1=e^{-22\beta}/12\).

The final constant correctly combines two lower bounds for
the **same full variance**. Put \(S_b=\sum_{E_b}\alpha_e^2\).
Since \(S_0\le\operatorname{Var}(W_\alpha)/c_0\) and
\(S_1\le\operatorname{Var}(W_\alpha)/c_1\),
\[
\operatorname{Var}(W_\alpha)
\ge(c_0^{-1}+c_1^{-1})^{-1}(S_0+S_1).
\]
The argument does not add the two lower bounds without this
harmonic-constant loss or assume that the NN and non-NN parts
of \(W_\alpha\) are uncorrelated.
QR3 is valid for every Gibbs state of the specified uniform
finite-coupling zero-field NN interaction: only its finite-set
DLR kernels were used.

## 5. Signed response and the effective coefficient count

The unchanged LP numerator proof has no pair-range hypothesis.
For a plane observable, reflection identifies
\[
\operatorname{Cov}(A_{UV},W)
=\operatorname{Cov}(UV,W)-\operatorname{Cov}(U\theta V,W).
\]
For a pair \(\sigma_i\sigma_j\), its two disconnected crossing
products cancel because reflection fixes \(i,j\).
The all-label fourth deficit and arbitrary-pair GKS upper
bound then give the same \(T_{ij}\) for real signed sources.
Thus
\[
|\operatorname{Cov}(A_{UV},W_\alpha)|
\le\sum_e|\alpha_e|T_e.
\]
Combining this with
\(\sqrt{\operatorname{Var}(W_\alpha)}
 \ge\sqrt{c_*}\|\alpha\|_2\)
proves both inequalities in QR10. Nonzero aggregated
coefficients ensure the denominator is positive.

The previously checked original-platform/MMS argument
uniformly bounds attachments to **every** plane vertex:
\[
F_{U_a}(i),F_{V_a}(i)\le C M q_a,\qquad
q_a=a^3/|b_a|.
\]
Its constants depend on the fixed compact sources and their
positive normal gap, but not on the pair's length, endpoint
set size, or observable degree. This is the same-mesh LP/GG
input, without a Gaussian law or pointwise power assumption.

Consequently \(T_e\le C M^2q_a^2\), and the first QR10 bound
gives exactly
\[
\frac{|\operatorname{Cov}(A_{U_aV_a},W_\alpha)|}
 {\sqrt{\operatorname{Var}(W_\alpha)}}
\le C M^2q_a^2\,\frac{\|\alpha\|_1}{\|\alpha\|_2}
= C M^2q_a^2\sqrt{N_{\rm eff}(\alpha)}.
\]
The count is unchanged by overall nonzero rescaling of the
coefficients; Cauchy--Schwarz gives
\(N_{\rm eff}\le |E|\). Aggregating repeated pairs and removing
zero coefficients before counting avoids any spurious degree
or cardinality enlargement. No sign of the mixed covariance
or of a source matrix is assumed in QR10--QR13.

## 6. Range, degree, and necessary scales

On the fixed physical patch,
\(N_a\le C_Qa^{-2}\). A vertex has at most
\((2r_a+1)^2-1=4r_a(r_a+1)\) allowed partners, so
\[
|E_a|\le 2N_ar_a(r_a+1)\le4N_ar_a^2,
\qquad
|E_a|\le N_a(N_a-1)/2.
\]
The square roots of these two counts are bounded by
\(Ca^{-1}r_a\) and \(Ca^{-2}\), respectively.
Their minimum proves QR14 with constants independent of
the changing range.

At the target power,
\(q_a^2/a=c_\Phi^{-2}a^{2\Delta-1}\).
Therefore \(r_a=o(a^{-(2\Delta-1)})\) is a sufficient
vanishing condition. The example with
\(r_a\le Ca^{-\gamma}\), \(0\le\gamma<2\Delta-1\),
has exactly the exponent \(2\Delta-1-\gamma\).
The comparison with LP's old \(r_a^2\) loss is also correct:
that earlier bound would give
\(2\Delta-1-2\gamma>0\).
Nothing here turns boundedness at the equality exponent into
vanishing or a positive limit.

For maximum observable degree \(D_a\),
\(|E_a|\le N_aD_a/2\), giving QR16.
Its target-scale factor is
\(a^{2\Delta-1}\sqrt{D_a}\), which tends to zero when
\(D_a=o(a^{-(4\Delta-2)})\).
This argument does not use the lengths of the retained pairs.
It therefore covers bounded-degree graphs with macroscopic
pair lengths, as claimed.

If the normalized response is at least \(\epsilon>0\) along
a subsequence with the fixed source and M0 constants, QR13
implies
\[
N_{\rm eff}(\alpha_a)
\ge C^{-2}\epsilon^2M^{-4}q_a^{-4}.
\]
Since \(|E_a|\ge N_{\rm eff}\), the average observable degree
is at least
\(c\epsilon^2M^{-4}a^2q_a^{-4}\).
This holds whether average degree is computed over all
patch vertices or only the active endpoint set; the latter
has no more vertices. QR14 also implies
\[
\min\{r_a,a^{-1}\}
\ge c\epsilon M^{-2}a q_a^{-2},
\]
and therefore the displayed necessary lower bound on \(r_a\).
The constants absorb only the fixed data, not the mesh.
These are necessary complexity conditions, with no converse
positive-response claim.

## 7. Conditional meaning, limits, and adopted identities

The optional conditional interpretation keeps the exact
half-space conditional-product input separated from the
cylinder estimate. If that input is adopted, then
\(E(A_{UV}\mid\mathcal B)=\operatorname{Cov}(U,V\mid\mathcal B)\),
and the normalized plane-observable response is the intended
conditional-covariance response.
In the nonnegative CC case its finite-reveal sum is bounded
by the full response, so the same upper obstructions apply.
Neither this identity nor its infinite-half-space ancestry
was used to prove QR3 or the literal cylinder upper bounds.

The manuscript correctly restricts QR3 to ordinary variance;
it does not identify it with a separated reflected pair
Gram norm in GG/CS. At range of order \(a^{-1}\), the bound
is \(O(a^{2\Delta-2})\), which is not a vanishing result
for \(\Delta<1\). A divergent upper estimate does not
prove that its actual response diverges. Dense or nonlinear
plane observables, growing physical patches, total
conditional-covariance fluctuations, and the signed
three-dimensional SCT problem remain available unresolved
possibilities.

| Input | Exact identity and actual scope |
|---|---|
| QR | Entire 449-LF freeze identified in Section 1; every new proof and consequence checked above. |
| [Published LP](https://github.com/TheorySwampland/ising-model/blob/59193a54b7b9fb042aa778fd6536368c4e1a6759/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-bond-response-bound.md) | Remote and local blob a0f2e7c08cca11b35589b43b4904a01f833418d0 verified. Reuse this reviewer's complete preceding LP proof review and accepted status-only diff. Its range-free cylinder, signed attachment and source-gap calculations are the operative inherited inputs. |
| [LP review](batch16-plane-bond-review.md) | Blob 0545e122d5481a18cc05f0ef4b67494faffb49c2, including the exact original freeze, all proof reconstructions, dependency scope and final status-only acceptance. |
| [GG](../work/gaussian-gram-response.md) | Blob c76f36b4690670c1ac5b336ea7e867b38ff65cb5 verified unchanged. Reuse LF1--330 actually read during the LP review: arbitrary-pair finite-current GKS and the complete same-mesh GG10 platform/MMS argument. |
| [M](../work/moment-transfer.md) | Blob 7bb8d3ce97680dc8e090ef863e077c9bf85d811e verified unchanged. Reuse LF1--205 actually read during the LP review, including the complete finite-current all-label pairing argument M10--M13 and its free-state passage. |
| Peer CC / conditional product | CC blob 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac at baseline caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c. Same explicitly limited adoption as the preceding LP review, which read the full pinned CC body. Its more distant PK/IF/LS conditional-product ancestry is not claimed as freshly independently audited here. None is a new premise for QR's variance proof. |

No inherited whole-paper review is being invented or repeated
by a status label. The classical MMS inequality retains its
documented GG scope; the present review uses the already
checked attachment application. The new selection, finite
product-space orthogonality, block coloring, constants, and
coefficient counts need no additional external theorem or
numerical test. The complete original scaling-limit problem
remains open, exactly as stated in the manuscript.

## 8. Narrow final status-only identity acceptance

On 2026-10-12 UTC, this reviewer independently compared the final
QR file with the retained reviewed freeze at
/workspace/scratch/b95d938bf448/batch17-freeze/plane-pair-coercivity.md.
The retained freeze matched all Section 1 identities. The only
changed line is LF5: its pending-review status sentence is
replaced by the accepted-review and author-readback sentence,
with review and batch-scope pointers and the explicit open
original-problem status. All other bytes are identical.

| Final QR property | Independently computed value |
|---|---|
| Bytes | 17,386 |
| LF count | 449 |
| Git blob | a9567a4a5df502e379255cda5002241024ddaebe |
| SHA256 | 07b5adf2cfd72d61458ec0ee22689551d40c00aae8f319d15eaf653d087415bb |

The status-only final identity is accepted. The complete review
above applies unchanged to this mathematical body. This was a
narrow freeze-to-final comparison, not a repeated full review
of the unchanged proof. No QR manuscript edit was made by this
reviewer.
