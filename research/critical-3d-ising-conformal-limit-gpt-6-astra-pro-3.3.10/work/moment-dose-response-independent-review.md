# Independent complete review of the linear moment-dose argument

**Unit:** Ising 3.3.10.  
**Batch:** 11, 2026-10-09.  
**Reviewer:** /root/source_exterior; not an author or pre-draft contributor to MD.  
**Reviewed author:** /root, Lacia.  
**Reviewed proof:** [moment-dose-response.md](moment-dose-response.md),
Git blob 23a8ae9599cc5fd09a81ded07e7933d913c235df,
16,524 bytes, 404 lines, MD1–MD18.  
**Status:** **PASS on the complete mathematical argument and its stated scope.**
The reviewer-role correction in §8 was applied in the final manuscript;
the exact difference and final approval are recorded in §9.

## 0. Independence, actual reading and scope of this review

I read the complete 404-line frozen MD manuscript and independently
rebuilt MD1–MD18. I had previously read the complete current MI
manuscript and its independent review for integration; I authored EX
and completely independently reviewed SU. These are disclosed
dependencies, not a claim that this review was blind to MD's inputs.
I did not contribute the fixed-endpoint sharpening, the exact
bilinear resolvent integral, or the MD draft.

I deliberately completed the mathematical reconstruction recorded
here before reading the body of the MI author's 363-line MD check.
That check remains useful work. Its author had contributed to two
of MD's central improvements before the draft, as the MD manuscript
itself discloses. It must therefore be described as a complete
collaborator check, separately from this complete nonauthor review.

The actual reading and adoption ranges are:

| Source | Read range and use |
| --- | --- |
| MD, blob 23a8ae9599cc5fd09a81ded07e7933d913c235df | All 404 lines, MD1–MD18; every principal assertion is reconstructed below. |
| MI, final blob 1048c58f1054d35ca7fa11f53f16f655eb085ba7 | All 804 lines read for batch integration. The adopted finite allocation, switching and repeated-label input is §4, especially MI17–MI19; no general high-cumulant sign assertion is adopted. |
| [moment-transfer.md](moment-transfer.md), blob 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | Complete §§3–4, M10–M15, previously read and rebuilt for the SU review: distinguished-source recursion, labeled pairings and fixed-mesh absolute tails. |
| [SU](sparse-upward-response.md), final blob 527dfe5f7158b5b9242a423b6236a9bcdd077fba | All 596 lines of proof freeze c1b08c1fab7a95d4519eb8f46573198ab05bc74b and exact final changes to 597 lines. Adopt SU10–SU21 for entrywise majorants and actual increments; SU22–SU31 for the field envelope and mixture scope; SU32–SU37 only with their two distinct geometric assumptions. |
| [SU independent review](sparse-upward-response-review.md), final blob f1926f596163e06e1e2659a3d244d6d8c813a320 | My full 423-line reconstruction and exact final-difference approval. This prior review does not itself count as review of the new MD improvement. |
| [DS](deletion-stability-response.md), blob 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | All 656 lines previously read. Adopt only its original-mesh M0, envelope, specified free laws and downward comparison framework; MD is checked anew. |
| [EX](source-exterior-response.md), final blob 47926f3cab0b801b346a5d53af03e1f469566a99 | Authored EX1–EX28; MD uses the explicitly sampled mixture EX25 and its actual mean query dose, not a new representation of the signed source functional. |
| [EX nonauthor review](source-exterior-response-review.md), blob 869f063e0776dd3d2f98564595e0a074a68bf30f | All 276 lines read back by the EX author. It independently checks the source experiment used in MD17. |

No new external theorem is imported in this review. In particular,
the critical pointwise line estimates remain SU's separately scoped
inputs; I do not infer them by Fourier inversion of an infrared
bound. No numerical checker was run. Hashes and line counts identify
artifacts and are not mathematical evidence.

## 1. Exact finite allocation and the fixed endpoint: MD2–MD3

Let \(A=\{p,q\}\), with \(p\ne q\), and let \(B\) be the parity
set of the even labeled external list. Set \(C=A\triangle B\).
Use finite current partition sums \(Z_D\), without dividing by
\(Z_A\), \(Z_B\), or any other possibly zero source sum.

Fix a total multigraph \(N\) with boundary \(C\). Label its edge
copies. Red/blue allocations form a vector space over
\(\mathbb F_2\); the boundary map has an image consisting exactly
of the vertex subsets even in each component of \(N\). Every
attainable boundary has the same fiber cardinality. Reinstating
the current weights and summing \(N\) therefore gives
\[
 Z_A Z_B
 =\sum_{\partial n_1=C,\ \partial n_2=\varnothing}
       w(n_1)w(n_2)\,1_{\mathcal F_B(n_1+n_2)}.
\]
The unconstrained sum on the right is \(Z_C Z_\varnothing\).
Subtracting and dividing only by \(Z_\varnothing^2>0\) proves
MD2 and its nonnegativity. This proof continues to hold when
some edge weights vanish.

For every component \(D\) of \(N\),
\[
 |A\cap D|\equiv |B\cap D|\pmod 2,
\]
because the boundary of a multigraph is even in each of its
components. Since \(A\) has exactly two distinct points,
\(\mathcal F_B\) holds precisely when \(p\) and \(q\) belong
to the same component. On the failure event, the component
containing the chosen endpoint \(p\) contains an odd number
of vertices of \(B\), hence at least one external occurrence.

Thus the failure indicator is bounded by
\(\sum_i1_{\{p\leftrightarrow y_i\}}\), with only \(p\)
fixed at the local end. The finite two-source allocation identity
turns the \(i\)-th restricted sum into
\[
 Z_{\{p,y_i\}}\,
 Z_{C\triangle\{p,y_i\}}
 =
 Z_{\{p,y_i\}}\,
 Z_{\{q\}\triangle(B\triangle\{y_i\})},
\]
where braces in a source expression are interpreted modulo two.
After division by \(Z_\varnothing^2\), this is exactly the
\(i\)-th term of MD3. There is no factor two from a second union
over \(q\).

This also verifies all collision cases, rather than assuming
that the displayed external positions are distinct:

- If \(p=y_i\), the connection is the length-zero connection,
  \(G(p,p)=1\), and switching the identical pair does nothing.
  The remaining monomial in MD3 has precisely the correct parity.
- A vertex with repeated external occurrences may appear more
  often in the labeled union than in the parity set. This only
  enlarges the upper bound; it does not alter the current law.
- If \(B=\varnothing\), the failure event is empty. The covariance
  is zero even when the displayed nonnegative bound is not.
- If an external occurrence equals \(q\), the subsequent
  distinguished-\(q\) recursion still has the exact cancelling
  \(G(q,q)=1\) term. No source denominator becomes necessary.

## 2. The second attachment and smearing: MD4–MD5

After selecting \(i\), the remaining monomial in MD3 contains
the distinguished label \(q\) and the odd number \(n-1\) of
remaining external labels. M12 gives
\[
 \nu\!\left(\sigma_q\prod_{j\ne i}\sigma_{y_j}\right)
 \le
 \sum_{j\ne i}G(q,y_j)\,
             \nu\!\left(\prod_{\ell\ne i,j}\sigma_{y_\ell}\right).
\]
If a label coincides with \(q\), cancellation proves the required
inequality directly from that summand and the nonnegativity of
the others. Otherwise M12 is the ordinary finite source-path
union. Applying M13 to the remaining even labeled list proves
MD4. The empty pairing for \(n=2\) has weight one.

This argument uses a two-attachment bound for an exact covariance;
it does not assert that general connected cumulants have the
same sign. In degree two it recovers the two cross-pair terms
of BW26/DS5 with no extra constant.

Expand a product of finite spin sums, take absolute values of
the real source coefficients, and apply MD4 term by term. Each
external index appears in exactly one attachment or one remaining
pair. The sums therefore factor into
\(h_{\nu,i}(p)h_{\nu,j}(q)\) and the displayed \(V_{\nu,kl}\).
This proves MD5 with its ordered pair \(i\ne j\). The use of
\(|b_a|\) in \(h\) also covers a normalization of either sign.

At fixed \(a>0\), a Schwartz spin sum is absolutely bounded by
\(|b_a|\sum_x|f(ax)|<\infty\), deterministically. Products have
the same absolute-tail property. Thus finite-support smearing
may be exhausted after the finite-volume argument, exactly as
stated in MD5, without a uniform-in-mesh tail claim.

## 3. Actual intermediate laws and the exact \(Q\) integral: MD6–MD8

Let \(L=\min(K,\beta)\), and use the actual path
\(J_s=L+s\delta^+\). It stays nonnegative and ends at \(K\).
It is dominated by the upward-only path \(\beta+s\delta^+\).
The SU entrywise majorant uses the original infinite-volume
matrix \(\Gamma\) and the entrywise nonnegative edge matrix \(A\).
For \(\operatorname{spr}(\Gamma A)<1\),
\[
 R_s=(I-s\Gamma A)^{-1}
     =\sum_{m\ge0}s^m(\Gamma A)^m
\]
exists for every \(s\in[0,1]\) and is entrywise nonnegative.

On \(U\), the smeared majorant is
\[
 h_i+s\Gamma A R_s h_i=R_s h_i.
\]
This proves the first assertion of MD7. The two-field budget is
bounded by the upward-only variance and SU's actual integrated
increment, giving \(V_{J_s,ij}\le V_{0,ij}+Q_{ij}\). This is
domination followed by a proved increment, not subtraction of
two unrelated upper bounds. On the path from \(\beta\) down to
\(L\), all two-point correlations and envelope budgets are bounded by the
original ones.

For the bilinear identity, write \(T=\Gamma A\). Then
\[
 R_s'=R_s T R_s,\qquad
 R_s+sR_s T R_s=R_s^2,\qquad R_s^TA=A R_s.
\]
The last equality is a push-through identity for symmetric
\(A,\Gamma\). It requires no positive semidefiniteness of \(A\).
Consequently
\[
 \begin{aligned}
 \frac{d}{ds}\bigl[s h_i^TA R_s h_j\bigr]
 &=h_i^T A R_s^2h_j\\
 &=(R_s h_i)^TA(R_s h_j).
 \end{aligned}
\]
At \(s=0\) the differentiated primitive vanishes, and at \(s=1\)
it equals \(Q_{ij}\). This proves MD8 for different source
vectors as well as on the diagonal.

The entries of \(A R_s\) are nonnegative and this matrix is
symmetric. Therefore \(Q_{ij}\ge0\) for the nonnegative
attachment vectors used here, and \(Q_{ij}=Q_{ji}\).
No claim that \(A R_s\) is positive semidefinite is made or
needed. If \(U\) is empty, the convention \(Q=0\) covers the
whole argument.

## 4. Integrating the physical derivative: MD9–MD10

The exact finite Gibbs derivative is
\[
 \frac{d}{ds}\nu_{J_s}(F)
   =\sum_e\delta_e^+
          \operatorname{Cov}_{\nu_{J_s}}(\sigma_e,F).
\]
Thus the relevant insertion is centered before any estimate is
applied. The source weights may have either sign; MD5 controls
the absolute derivative by nonnegative budgets.

For a fixed unordered external pair \(\{i,j\}\), its two
ordered choices in MD5 combine on the actual unordered edges:
\[
 \sum_{e=\{p,q\}}\delta_e^+
   [h_i(p)h_j(q)+h_j(p)h_i(q)]
   =h_i^T A h_j.
\]
The remaining pairing set depends only on the removed pair,
so it is the same for the two choices. Replace the endpoint
vectors by \(R_s h_i,R_s h_j\) and the remaining pair budgets
by \(V^*\). MD8 then integrates the selected pair with exactly
the cost \(Q_{ij}\), not \(2Q_{ij}\).

On the downward path, each of these two ordered choices costs
at most \(D_-\mathfrak M^2q_a^2W_iW_j\). The triangle inequality
for the two actual paths proves MD10 with
\[
 B_{ij}=2D_-\mathfrak M^2q_a^2W_iW_j+Q_{ij}.
\]
The upper remaining-pair budget \(V^*\) is valid for both paths.
This establishes MD1 as well. Degree two is SU's actual
two-field budget; odd degrees vanish by spin-flip symmetry,
including after the finite modifications.

## 5. All fixed degrees, characteristics and the field envelope: MD11–MD15

For \(2r\) identical tests there are
\(\binom{2r}{2}(2r-3)!!=r(2r-1)!!\) ways to choose the
distinguished pair and pair the remaining labels. This proves
MD11. The ordinary pairing bound gives
\[
 \nu|\Phi_a(f)|^{2r}\le(2r-1)!!(V^*)^r
\]
in either marginal. It justifies the characteristic series;
at each fixed mesh deterministic boundedness provides a second
justification. Summation uses
\[
 \sum_{r\ge1}
 \frac{t^{2r}r(2r-1)!!}{(2r)!}\,B(V^*)^{r-1}
 =\frac{t^2}{2}B e^{t^2V^*/2}.
\]
This is MD12, with no estimate uniform in an arbitrarily
growing frequency. A finite joint characteristic is a single
real test after taking its actual linear combination.

For the SU weighted Sobolev space, point evaluation gives
\(|f_i(z)|\le\|f_i\|_H\rho_H(z)\). Its envelope has a finite
cube majorant and an absolutely summable spin sum at every
mesh; it need not itself be Schwartz. Applying entrywise
positivity to every attachment and pair gives
\[
 B_{ij}\le\|f_i\|_H\|f_j\|_H B_H,\qquad
 V^*_{ij}\le\|f_i\|_H\|f_j\|_H V_H^* .
\]
Every external norm occurs once. Counting pairings proves MD14,
including \(n=2\) with \((-1)!!=1\).

Under M0 on the original mesh set,
\(\mu\Phi_a(\rho_H)^2\) is uniformly bounded. Since
\(0\le Q_a(\rho_H,\rho_H)\le B_H\), the assumption \(B_H\to0\)
makes \(V_H^*\) bounded. All fixed mixed-moment errors are then
\(O(B_H)\). The SU coupling separately gives
\[
 W_2\le
 \sqrt{2D_-}\,\mathfrak M q_a\mathcal W(\rho_H)
       +\sqrt{Q_a(\rho_H,\rho_H)}
 \le\sqrt{2B_H}.
\]
Thus MD has not improved the square-root Wasserstein scale.

If \(\lambda=\|\Gamma A\|_{\infty\to\infty}<1\), then
\[
 Q_{ij}\le
 \frac{2D_+}{1-\lambda}
          \mathfrak M^2q_a^2W_iW_j.
\]
Equivalently, apply the Neumann row bound to \(A R_1\) in the
exact primitive. This proves MD15 with a single denominator
power. A bound using both endpoint suprema at \(s=1\) would
lose this precision. The spectral-radius criterion and the
actual \(Q\) remain valid when this row-sum test fails.

## 6. Downward pairs, explicit mixtures and geometric rates: MD16–MD18

For \(0\le K,L\le\beta\), the straight path
\((1-s)K+sL\) lies below the original law. Its signed edge
derivatives have total absolute weight
\(D_{KL}=\sum_e|K_e-L_e|\). Applying MD5 directly along this
path proves MD16. It requires neither an ordering between the
two states nor a detour through their separate deletion doses.

An explicitly sampled downward law may be averaged because
all its remaining-pair budgets are bounded by the same \(V_0\).
Only its mean dose enters the resulting estimate for every
fixed degree. For EX25 the law is exactly
\[
 \overline\mu_{B,N}
    =\sum_{h\in H_N}\pi_B(h)\mu_{K_h}+q_{B,N}\mu,
 \qquad
 d_{B,N}=\sum_{h\in H_N}\pi_B(h)|K_h|.
\]
The fallback contributes zero; the actual expected deleted
coupling dose is \(\beta d_{B,N}\). This proves MD17.
At finite \(N\) the history mixture is finite; countable
mixtures with finite mean dose follow by ordinary integration.

This is a statement about that auxiliary spin law. Source
completion made the unqueried current vacuum, but it did not
turn the entire original \(\sigma_B\)-inserted spin functional
into this positive law. EX's history-dependent tensor record,
normalizing weights and incomplete-history error remain
necessary. No use of MD17 erases queried zero edges or the
number of queries from the dose.

For \(b_a=ca^{3-\Delta}\), \(q_a^2=c^{-2}a^{2\Delta}\).
A downward dose \(O(a^{-1})\) therefore proves MD18. The same
calculation applies to a uniformly subcritical resolvent
criterion and an upward dose \(O(a^{-1})\).

The two upward examples have different hypotheses:

- Fixed small line strength inherits SU's **additional
  all-small-real-mesh M0 and pure-power normalization**, followed
  by its MMS pointwise estimate and uniform \(\lambda<1\).
- The original-mesh real-space infrared alternative uses strength
  \(O(1/\log(2+a^{-1}))\), giving upward dose
  \(O(a^{-1}/\log(2+a^{-1}))\). With no downward dose this gives
  the logarithmically improved moment rate displayed after MD18.

MD does not supply a new pointwise critical power law or
promote the original mesh set to all meshes.

## 7. Limits and relation to the original problem

The proof first uses finite free boxes containing every
modified edge and finitely many field positions. The original
infinite-volume \(G\) bounds the finite-box majorant uniformly.
At fixed mesh each finite modification is a bounded positive
local density relative to the specified original free law.
Local expectations, covariance integrands and the finite
coupling-path integrals therefore have the prescribed free
limits. Absolute fixed-mesh field tails are taken afterwards.

No infinite-current connectivity event is interchanged with
a mesh limit. No uniformity over arbitrary growing moment
degrees, test functions or characteristic frequencies is
claimed. For a mixture with upward modifications, the higher
variance budgets would require their own integrability; the
mean-dose argument in §6 is specifically downward, where a
single original variance bound applies.

This theorem transfers fixed moments between actual changed
laws if the stated budgets vanish. It does not prove M0, the
existence of \(c,\Delta\), uniqueness of the original field
limit, non-Gaussianity, or any unproved OS/SCT assertion.
In particular, summing an absolute local \(q_a^2\) estimate
over a raw tensor at fixed physical support leaves
\(a^{-3}q_a^2=c^{-2}a^{2\Delta-3}\). A signed stress
cancellation and the Ward/contact estimates remain unpaid.

## 8. Provenance correction and final disposition

The complete mathematical reconstruction found **no defect
requiring a formula, constant, hypothesis or limit-order
change** in the frozen MD proof.

The pre-draft contribution disclosed at MD lines 394–398 is
substantial: the MI author separately obtained the fixed-endpoint
sharpening and proposed retaining the exact \(Q_{ij}\) integral.
Accordingly, its later 363-line complete check must be retained
and accurately labeled as a **complete collaborator check**.
Calling it the sole independent nonauthor review would overstate
the provenance, even though the derivations themselves pass.
The batch report, MD status/source paragraph and source ledger
should distinguish that check from this separate independent
review. Root accepted this correction before this file was
written; no collaborator work is discarded.

The source label relevant to the two-field covariance is
BW26/DS5; BW25 is the different finite-dose exponential
comparison. SU had already corrected this label before MD.
The correction is bibliographic and is not used to change the
content of an older estimate.

**Disposition:** approve MD1–MD18 in blob
23a8ae9599cc5fd09a81ded07e7933d913c235df, conditional only on
its explicitly stated original-mesh and SU hypotheses. Final
status/provenance edits should be checked against this freeze.
This approval is not an approval of the whole batch report or
its as-yet unread final source ledger.

## 9. Exact final-difference approval

Root read this complete independent reconstruction and accepted
the result and the provenance correction. I then compared the
entire final MD manuscript against the actual 404-line proof
freeze, recomputing both Git blob identities:

| Version | Git blob | Size |
| --- | --- | --- |
| Complete reviewed mathematical freeze | 23a8ae9599cc5fd09a81ded07e7933d913c235df | 16,524 bytes; 404 lines |
| Final main | 1f7a15210afb0ae20830bb52c0257b5895e1bf5f | 17,201 bytes; 415 lines |

The full difference consists of the core-contributor label, the
status and links to the two distinctly identified assessments,
and the final provenance paragraph explaining the role correction.
Every equation, constant, mathematical premise, proof step and
limit order is unchanged. The final main is therefore **approved**.

Root also caught a truncated source-range label in §0 of this
review: the geometric reuse reaches SU37, where the logarithmic
dose/rate is displayed, and not just SU36, its real-space input.
I corrected the label to SU32–SU37 and reread that complete final
passage. SU had already been read in full for the independent SU
review; this is an exact citation-range correction, not a newly
assumed estimate or a missing proof check.

The separate collaborator-check body was read only after the
independent reconstruction above had been completed and frozen.
Its corrected final role and mathematical assessment agree with
this review. Whole-batch source-ledger and report approval remain
the separate integration task.
