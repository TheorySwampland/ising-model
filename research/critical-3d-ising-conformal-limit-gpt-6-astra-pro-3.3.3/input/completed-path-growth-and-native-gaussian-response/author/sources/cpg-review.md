# Independent review: two-source path growth in the actual contact law

**Reviewer:** `/root/path_growth_review`, designated nonauthor.  
**Author:** `/root/contact_path_growth`; root also participated in proposing the route and checking the ordered-endpoint factor. Neither participant is counted as this manuscript's independent reviewer.  
**Date:** 2026-10-12 UTC.  
**Verdict:** **PASS for CPG1–CPG24**, with the original model, full Gaussian source, actual current law and quantifiers stated in the manuscript. **No mathematical repair is required.**

The complete author manuscript was read. All displayed identities and estimates were checked analytically, including the source parity, multiplicities, lower and upper uses of the normalizer, endpoint tail, susceptibility escape, path count, rounding and limit order. No mathematical program, enumeration, simulation or previous checker was run. Hash computation served only to identify the text read. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen text and adopted sources

The complete reviewed `contact-path-growth.md` has 15,947 bytes and SHA256

`934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3`.

The following source text was freshly read. Its local bytes were checked by the Git blob hash. These are exact source contracts, not a claim to have independently reproved every primary ancestor.

| Source | Exact Git blob of the bytes read | Fresh reading and used scope |
|---|---|---|
| Own [current-center.md](https://github.com/TheorySwampland/ising-model/blob/c94b34eed60c7b01d820b777b5ba25beab6ed14d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/current-center.md) | `ffcb3017dab219b18c9129e8966cbb0f1262a7d4` | Complete CTR1–CTR16 manuscript and author reception; CPG uses CTR1–CTR4 and CTR14's definition. |
| Own [component-contact.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md) | `346c3ea2404ebf954a6e28aac260766700c41dd2` | Complete §6.1–§6.4 and the remaining scope/source paragraphs. The vacuum coupling, finite parity change, integrability, unique fixed-source law, countable magnetic mixture and complete-component finiteness were read through their proofs. |
| Own [odd-source-gas.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-gas.md) | `49e08922eb59f3782205d2d406f34d19ac55e7ec` | OSG17 and its entire adjacent repeated-label proof. |
| Peer 3.3.3 [gaussian-heat-scale-bridge.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md) | `e6ef035f99f0058436c54cf3563d6a8c9a8a991e` | Complete §§1–3.2 and the opening of §3.3. In particular GHSC2, GHSC4 and GHSC6–GHSC9, including the full Gaussian envelope and variance-widening proofs. Only the variance/two-point parts are premises here. |
| Own [review-real-response.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/review-real-response.md) | `cb2728487986a070a4d599d2ce4efb1b26c2cc58` | Complete §6, plus the directly relevant susceptibility and radius discussion in §§3–4. Section 6 identifies Duminil-Copin–Tassion Proposition 2.2 and ADCS critical uniqueness as the inherited original-state susceptibility-divergence input. |

The scratch `ctr-relative-block-strengthening.md` was also read completely, and the existing `response-relative-review.md` was read for its actual-law and multiplicity checks. CRS is useful provenance for the previous microscopic estimate; no CRB/CRS theorem is needed in the derivation of CPG5–CPG24. The current review does not replace their separate designated review.

## 2. Actual infinite law and the four-occurrence coefficient

For fixed real \(N\ge1\) and fixed \(u>0\), the full source is summable and \(M_N\) is bounded by \(W_{1,N}\). The full occurrence record has finite count almost surely under the exact factorial expansion. The unmarked vacuum coefficient is

\[
\frac{a^j}{j!L_N(u)}\prod_iw_N(x_i)G(S(x)).
\]

Size-biasing by \(J\), dividing by \(E^{\rm vac}J=M_1\), and placing the uniformly marked occurrence first gives

\[
\frac{a^j}{(j-1)!\,L_N(u)M_1}
=\frac{a^j}{(j-1)!\,uL_N'(u)}.
\]

There is no further factor of \(j\) after this marking operation. Deleting the marked ghost occurrence leaves all physical counts unchanged; its reattachment in the complete record is the accepted CTR augmentation of the actual response-root law. Thus CPG10 has the correct normalizer and source law.

For \(X_1=r\) and the residual triple a permutation of \((r,y,z)\), with all three sites distinct, the parity of the full tuple is \(\{y,z\}\). The residual odd set is \(\{r,y,z\}\). Under the original two-source physical current, \(y,z\) lie in the same component almost surely: CC proves all complete components finite, and the finite handshaking identity forces each component to contain an even number of the only two physical sources. This uses the established infinite law after the CC construction. Connectivity is not inferred from finite-edge convergence by itself.

The retained record therefore has contact if and only if \(r\in C_y\). For one root and one unordered pair \(\{y,z\}\), exactly six residual orderings cancel \((4-1)!=6\). Passing to ordered pairs counts the same six-event union twice. The resulting coefficient is exactly

\[
\frac{a^4}{2uL_N'(u)}.
\]

The exclusion \(r\notin\{y,z\}\) is necessary and present. Distinct marked roots give disjoint record events. No factor from a repeated root is dropped. This proves the exact equality for the selected subevent \(I_N(u)\) in CPG11, together with \(q_N(u)\ge I_N(u)\).

## 3. Normalizer and conversion to the genuine pair law

Contracting OSG17 against the complete nonnegative source gives

\[
E M_N^{2k}\le(2k-1)!!\,V_N^k.
\]

Repeated labels are included by the read proof. The bounded spin sum permits the entire even series. Its quadratic term gives \(uL_N'(u)\ge u^2\); the coefficient identity

\[
\frac{(2k-1)!!}{(2k-1)!}
=\frac1{2^{k-1}(k-1)!}
\]

gives \(uL_N'(u)\le u^2e^{u^2/2}\). The proof correctly bounds the differentiated series coefficient by coefficient, rather than differentiating an MGF inequality.

The ordered measure \(\pi_N\) in CPG13 has total mass one because its denominator is exactly the original variance. Its diagonal is retained. Defining \(B_N(y,y)=0\) incorporates the exclusion \(y=z\), and \(0\le B_N\le W_{2,N}\). Substituting \(a^4=u^4/V_N^2\) in CPG11 gives

\[
I_N(u)=\frac{u^4}{2V_NuL_N'(u)}E_{\pi_N}B_N(Y,Z).
\]

Using the upper side of CPG12 proves CPG14 with exactly the factor \(\tfrac12e^{-u^2/2}\). This is an exact positive subseries of the actual contact law. It does not equate the pair law with the full response-root law.

## 4. Single-endpoint localization and separation

Multiplication of only the \(y\) source leg by \(e^{|y|^2/(4N^2)}\) changes it to \(w_{\sqrt2N}(y)\). Therefore the left side of CPG15 is exactly

\[
\frac{E(M_{\sqrt2N}M_N)}{V_N}.
\]

Ordinary Cauchy–Schwarz in the original spin probability space and the read variance bound \(V_{\sqrt2N}\le9V_N\) give the constant three. The source being sampled remains at width \(N\); widening occurs in a mixed-moment insertion. Markov's inequality consequently gives CPG16. A four-defect law or its denominator is not used.

For each displacement, translation is an isometry of \(\ell^2(\mathbb Z^3)\), so

\[
\sum_yw_N(y)w_N(y+d)\le W_{2,N}.
\]

Grouping the exact pair mass by \(d\), including \(d=0\), proves CPG17. The ratio in the result is \(\lambda_N=V_N/W_{2,N}\); replacing \(W_{2,N}\) by the source mass would change this argument and is not done.

The Gaussian identity and evenness of the original two-point function give

\[
F_N(y)=w_N(y)\sum_dG(d)w_N(d)\cosh(y\cdot d/N^2)
\ge w_N(y)F_N(0).
\]

Summation yields \(\lambda_N\ge F_N(0)\). Each summand in \(F_N(0)\) increases with real \(N\), and tends to \(G(d)\). The inherited divergence \(\sum_dG(d)=\infty\) thus forces \(F_N(0)\to\infty\), hence \(\lambda_N\to\infty\), through all real scales. No monotonicity of the ratio \(\lambda_N\) itself is needed or claimed. The susceptibility input belongs to the same infinite critical free state, by the adopted critical uniqueness identification recorded in the read source.

## 5. The path contribution and the parameterized theorem

On \(|y|\le AN\) and \(|y-z|>m\), any simple nearest-neighbor connecting path has more than \(m\) edges. Its first \(m\) vertices after \(y\) are pairwise distinct and cannot equal either endpoint. Each lies within distance \(m\) of \(y\), so its squared source weight is at least

\[
e^{-(A+m/N)^2}.
\]

The physical component contains those vertices in every current realization. This proves CPG20 without selecting a path measurably and without bounding later excursions. In particular the argument does not assume the entire path or component lies in the ball.

The complement of the joint event is contained in the union of the large-single-endpoint event and the small-separation event. CPG16–CPG17 therefore give the positive-part probability bound CPG21. Multiplying it by the pointwise path contribution and applying CPG14 proves CPG5, for every stated real \(N\), every \(u>0\), every \(A>0\) and every integer \(1\le m\le N\). No rescaled endpoint-separation hypothesis is hidden in the proof.

## 6. Explicit radius, rounding, uniformity and the subevent ceiling

The site count gives

\[
\chi^{(2)}(m)\le(2m+1)^3\le27m^3\quad(m\ge1).
\]

The read full-Gaussian sum estimates and \(V_N\le W_{1,N}^2\) give

\[
\lambda_N\le\frac{256}{\pi^{3/2}}N^3<108N^3.
\]

Consequently the explicit floor \(m_N=\lfloor(\lambda_N/108)^{1/3}\rfloor\) is at most \(N\), including noninteger real \(N\). If the floor is zero, the stated lower bound is correctly declared trivial and CPG5 is not applied outside its integer domain. For positive \(m_N\),

\[
\chi^{(2)}(m_N)/\lambda_N\le1/4,
\quad 1-3e^{-4}-1/4>1/2,
\quad (4+m_N/N)^2\le25.
\]

These three estimates yield the coefficient \(\tfrac14e^{-25-u^2/2}\) in CPG7. The all-real-scale divergence of \(\lambda_N\) forces \(m_N\to\infty\). Since the only remaining field dependence is bounded below by \(e^{-U^2/2}\), this proves the infimum over the entire open interval \(0<u\le U\) in CPG8. The endpoint \(u=0\) is never divided by.

When \(\lambda_N\ge864\), the number being floored is at least two and the floor is at least half that number. This proves CPG9 with exactly

\[
c_U=\frac{e^{-25-U^2/2}}{8\,108^{1/3}}.
\]

The identity \(\lambda_N^{1/3}/V_N=V_N^{-2/3}W_{2,N}^{-1/3}\) is correct. The threshold eventually holds on all real scales because a limit to infinity, rather than a subsequence divergence, was proved.

Finally \(B_N\le W_{2,N}\), the pair mass is one, and the *lower* normalizer bound give

\[
I_N(u)\le\frac{u^2W_{2,N}}{2V_N}
=\frac{u^2}{2\lambda_N}.
\]

This verifies CPG24 and its bounded-field uniform limit. The upper bound applies only to the selected \(J=4\) repeated-root subevent. Extending it to the full contact probability would be invalid; the manuscript explicitly retains that distinction.

## 7. Limit order and accepted scope

At each fixed \(N,u\), CC constructs the actual infinite fixed-source currents and the summable magnetic mixture first. Finiteness of complete components is then available for the two-source parity argument. Every occurrence/current sum retained here is nonnegative and its component weight is at most the fixed finite \(W_{2,N}\); Tonelli supplies all rearrangements. There is no moving-source thermodynamic interchange and no inference of a global event from weak convergence of finitely many edges alone.

The accepted result provides an explicit actual-model lower bound and an improvement over the earlier \(u^2/V_N\) lower scale by a factor tending to infinity. It still allows the contact probability to vanish. The used subevent itself does vanish uniformly on bounded fields. No positive macroscopic contact amplitude, normalized first-zero bound, positive Binder limit, fixed-power field normalization, unique full-sequence field limit or complete conformal covariance follows. Initial connecting-path growth has not paid three separated odd-source groups or deletion variance loss.

## 8. Optional infrared extension, separate from the frozen theorem

There is no missing infrared premise in CPG1–CPG24. The following is an additional conditional deduction identifying precisely what a stronger source input would buy; it is not a revision demanded for acceptance.

Suppose one additionally adopts, in this same state, a constant \(K\ge1\) with

\[
\chi^{(2)}(m)\le K(m+1)^2\qquad(m\in\mathbb Z_{\ge0}).
\tag{IR-C1}
\]

The classical truncated-susceptibility infrared bound is already identified in the read own review-real-response discussion; adopting its theorem as a new premise in a follow-up should retain its precise original-state provenance. A sup-norm-ball bound gives IR-C1 because the Euclidean ball is contained in that cube. No fresh complete primary audit of this bound is claimed by the present reviewer.

An explicit deduction is available. Define the real-radius susceptibility by \(\chi^{(2)}(r)=\sum_{|d|_2\le r}G(d)\). The integer-only hypothesis implies

\[
\chi^{(2)}(r)\le\chi^{(2)}(\lceil r\rceil)
\le K(r+2)^2.
\tag{IR-C2}
\]

The ceiling is necessary here: a Euclidean-radius jump need not occur at an integer. Tonelli and the Gaussian layer-cake identity now give

\[
\begin{split}
F_N(0)
&=\int_0^\infty\frac r{N^2}e^{-r^2/(2N^2)}\chi^{(2)}(r)\,dr\\
&\le K\int_0^\infty\frac r{N^2}e^{-r^2/(2N^2)}(r+2)^2\,dr\\
&\le K(4N^2+8)\le12KN^2.
\end{split}
\]

The penultimate step uses \((r+2)^2\le2r^2+8\). Combining this with the upper side of GHSC2 gives

\[
\lambda_N\le (W_{1,N}/W_{2,N})F_N(0)\le36KN^2.
\tag{IR-C3}
\]

The inequality \(W_{1,N}/W_{2,N}\le16/\pi^{3/2}<3\) is uniform in real \(N\ge1\). Therefore the conservative integer-input choice

\[
m_N^{\rm IR}=\left\lfloor\sqrt{\lambda_N/(36K)}\right\rfloor
\tag{IR-C4}
\]

satisfies \(m_N^{\rm IR}\le N\). Whenever it is positive, IR-C1 gives
\(\chi^{(2)}(m_N^{\rm IR})/\lambda_N\le1/9\), so CPG5 with \(A=4\) again gives
\(q_N(u)\ge\tfrac14e^{-25-u^2/2}u^2m_N^{\rm IR}/V_N\).
For \(\lambda_N\ge144K\), the floor is at least half its argument, hence

\[
\boxed{
q_N(u)\ge
\frac{e^{-25-U^2/2}}{48\sqrt K}
\frac{u^2\sqrt{\lambda_N}}{V_N}
=\frac{e^{-25-U^2/2}}{48\sqrt K}
\frac{u^2}{\sqrt{V_NW_{2,N}}},
\qquad 0<u\le U.
}
\tag{IR-C5}
\]

This supplies the possible square-root upgrade once the explicitly stronger classical input is adopted. It still concerns a vanishing repeated-root sector, so it does not alter CPG24's amplitude boundary. The distinction between integer and real Euclidean radii is immaterial for the frozen CPG theorem, whose ball count and chosen radii are integer; it matters only for a follow-up Gaussian layer-cake deduction.

**Acceptance boundary:** the frozen complete CPG1–CPG24 manuscript passes without a requested repair. The optional infrared deduction is separate work by this reviewer, with its additional premise and real-radius rounding stated explicitly; it is not counted as an independently reviewed author theorem.
