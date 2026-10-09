# Independent review of SUI-v1: initial likelihood moments on positive-density scales

Reviewer: /root/review_native_initial_cost (NI), Ising 3.3.3. Subject author: /root alone. Verdict: **PASS**, mandatory revisions **0**, unresolved mathematical issues **0**. This is one complete nonauthor review of SUI, with zero new ancestor review votes. The original non-Gaussian conformal-limit problem remains OPEN.

The immutable subject is main Git blob 4799efb01bfae7358963d76dbc23d8c866fe4149, 18,859 B / 250 LF, SHA256 81d136da0475ebafe88b26b8bbd295252b6eba0b967bea6612b82e99d000261d, and metadata 7163e6e7c066011d327b510413e806b769983ad6, 15,728 B / 249 LF, SHA256 e1f521b624b783f17d5abf0c1ce0b21b014b6e18c5f05f1f0fe2ca1b60be0c64. Both complete objects were actually obtained and checked at 2026-10-09 13:25:16 UTC; this was my first exposure to the new SUI proof. Their mathematical text and source metadata were read in full, not inferred from an abstract or PASS label.

## 1. Independence and actual source scope

Before that first exposure I had completed the requested source preparation: SD 358 LF / review 65 LF, IM 303 / review 194, PR 211 / review 173, SL 314 / review 141, and SIE-v1 main 487 / metadata 757. All 3,003 LF were actually read, with the preparation record completed at 13:12:51 UTC. The eight published bodies were independently fetched both by their Git blobs and by paths at bc175f5bff3d515466877fba44e8a886c1953bf3. During this review all eight complete path bodies were also fetched at SUI's actual cutoff f5aa2cacc2449ef140ef65afbbece5e847924a1b and matched byte for byte. I separately checked that commit's returned tree is b7d366c134a8aa385bcbf6afb104110936c9581a; I do not claim a fresh personal traversal of all 14,144 tree entries.

My preceding work includes authorship and reviews of other 3.3.3 results, including the old initial-cost/current interfaces. It supplied no SUI formula, proposed repair, or proof step. Source preparation and navigation did not make me a coauthor. Root's SUI authorship and historical PR role, and the recorded foundation_audit forward common-kernel contribution in PR, remain distinct from this new review. The same label “root” in another unit is not an identity or priority inference.

I additionally fetched the official Aizenman–Duminil-Copin arXiv:1912.07973v4 HTML and personally read Appendix A.3, renderer 1487–1560, including the full Proposition A.6 and its finite-tube proof; the adoption is only its axial delta test. I read the model/MMS discussion and Proposition 5.1 at 621–679, and the retrieved GKS/four-point portion 326–344. This is selected primary reading, not a full-paper review; neither the paper's four-dimensional theorem nor a subcritical mass gap is used. No PDF images were fetched or inspected.

SIE's A1 attribution amendment was pending at SUI formation. Subsequently I fetched SIE-v2 main 46622a1acf6be71d0b5254219edbff829ea23896 and metadata f259c2277b99163fa3d64b3e392853240ea24d4b. I read the v2 changed header and complete attribution/reference section, and the whole new metadata. I independently verified that §§1–9 are exactly the previously fully read v1 string: 23,482 B / 447 LF, SHA256 ddf223b92eba5bdbb2bcc266793ba7a6610f5c6b5ffdc5318d7cd7b2ed19a234. This is retained complete mathematical-body reading plus fresh changed-text/metadata reading, not a claimed second fresh full reading of all 497 v2 lines. The attribution repair does not change SUI's mathematics, supply a SIE final review vote, or backdate later events into SUI. I did not personally read the extra FVR/NMS bodies during this review and do not inherit their author/root reading.

## 2. SUI1–3: model, normalization, repetitions and exact laws

Let G be the covariance of the prescribed free zero-field critical nearest-neighbor Ising state on Z³. Every source sum uses the complete w_R(a)=exp(-|a|²/(2R²)), at each real R≥1, and the original F=Gw, lambda=F(0), V=wGw. Fixed-R absolute summability follows from w in ell¹ and |G|≤1. V≥1, F>0 and G(a-b)≥(tanh beta_c)^{|a-b|_1}>0; there is no null denominator to be discarded. The graph is the original lattice, not a remaining graph after queries.

Direct summation gives sum pi=1 and rho(a)=sum_b pi(a,b). Multiplication gives pi(a,b)T(a,b)=rho(a)rho(b), so T=dnu/dpi and r=dpi/dnu. Thus E_pi T=1; for p>1, E_pi T^p=E_nu T^{p-1} holds even as an identity of extended nonnegative sums. The four-mark prior is precisely the ordered product P_U=pi(ab)pi(xy), not rho to the fourth power, a re-paired current law, or a defect-normalized mark law.

GKS for the pair products yields g4≥G_ab G_xy and also g4≥G_ax G_by. Summing the former and latter against w_xw_y gives Z≥1 and Z≥T. The four-point upper pairing bound gives Z≤1+2T and xi≤1+U+U', with U and U' as in the author's §5. Summing all four coefficients gives c=EX_R^4/V², hence 1≤c≤3. Q_0=(xi/c)P_U is normalized. These algebraic identities hold with every physical coincidence; no distinct-label extension is being assumed without checking its source. In particular a=b gives Z=1 and T=F(a)²/V≤1 by covariance Cauchy–Schwarz.

SD is used only for its deterministic set of scales and covariance bounds. Its heat-bath configuration law is not substituted for either P_U or a random-current conditional law. There is likewise no use of the SIE bounded excess sector in place of the complete xi.

## 3. SUI2 and SUI7: the exact scale set and elementary envelopes

I rechecked SD's record construction rather than inferring a useful scale family from a logarithmic-density statement alone. For s_j=log_2 Xi(2^j), the paid inequalities are 0≤s_j-s_{j-1}≤3 and s_j≥j+O(1). Each strict record of s_j-eta j can increase its running maximum by at most 3-eta. Counting these increases gives lower asymptotic record density at least (1-eta)/(3-eta). The half-open dyadic intervals of these very records produce E_eta and the same lower logarithmic density, including incomplete last intervals.

For i≤j at a record, Xi(2^i)/Xi(2^j)≤2^{-eta(j-i)}. Taking i=ceil(log_2 s) when s≤2^j, and using monotonicity when 2^j<s≤R<2^{j+1}, proves the factor 4^eta in SUI2 for every 1≤s≤R. This is the source's exact selector. No selection based on an unknown Binder-collapse sequence and no intersection with the H/SQ record set is made.

For completeness, the comparisons needed from SIE can be checked without its later overlap results. MMS and monotonicity imply q(n)≤C chi_n/n³: retain the cube of radius floor(n/3), on which G≥q(n), adjusting finitely many n. For m≥n≥1, the part outside Q_n is bounded by C m³ q(n), hence chi_m≤C(m/n)³chi_n. Dyadic Gaussian shells then give Xi(R) and lambda_R comparable to chi_floorR, with uniform constants for all real R≥1. The lower critical growth used here is only the existing finite-set consequence chi_floorR≥cR, already explicit in SD12. I do not claim a new audit of every ancestor of that standard input.

The exact Gaussian Fourier positivity and covariance spectral positivity give F(a)≤F(0). Evenness gives F(a)=w(a)sum_z w(z)G(z)cosh(a·z/R²)≥w(a)lambda. Summing wF and comparing sum w and sum w² to R³ proves V comparable to R³lambda. Consequently rho(a)≤CR^{-3}w(a). These estimates remain all-real and retain the full Gaussian tails; they neither assume a covariance power law nor truncate the target.

## 4. SUI8: the weaker selected-scale envelope, including the origin

For 1≤d=|z|_infinity≤R, upper MMS and q(d)≤C chi_d/d³ give
G(z)≤C Xi(d)/d³≤C_eta lambda_R R^{-eta}d^{eta-3}.
The replacement of d by 1+d only changes a uniform constant. At d=0, G(0)=1≤C lambda_R R^{-eta}, since lambda_R≥cR and eta<1. If d>R, q(d)≤q(floor R)≤C lambda_R/R³; floor R≥R/2. This proves SUI8 at every site with gamma=3-eta. The origin is an essential term, not removed by using continuum shell notation.

This exponent is indeed weaker than the H envelope's 3/2 exponent. It is sufficient for p with gamma p<3. The result does not claim the H envelope itself on a positive-density family.

## 5. SUI9–12: annular calibration, axial propagation and the row bound

Choose c_chi with chi_R≥c_chi Xi(R). The manuscript's fixed epsilon satisfies e^{3/4}4^eta epsilon^eta≤c_chi/2. For large R and n=floor(epsilon R)≥1, chi_n≤e^{3/4}Xi(n), followed by SUI2 and n≤epsilon R, bounds this inner mass by (c_chi/2)Xi(R). The annular remainder is therefore at least (c_chi/2)Xi(R). Every point of Q_R outside Q_n has G(z)≤q(n), and there are at most 27R³ sites for R≥1. It follows that q(n)≥c lambda/R³, with constants fixed after eta.

For m=2 floor(epsilon R/4), R≥8/epsilon ensures epsilon R/4≤m≤epsilon R/2≤n and m/2≥epsilon R/8. Thus q(m)≥q(n), while q(m/2)≤C chi_{m/2}/(m/2)³≤C_epsilon lambda/R³. The ratio q(m/2)/q(m) is bounded by a fixed K≥1. No scale such as m is required to be another record. This matters: otherwise an unproved intersection would enter the argument.

The official primary supplies a positive axial moment measure on [0,1] at the fixed critical parameter. Its finite-tube proof uses a positive transfer operator and squared spin matrix elements, then the tube limits. I checked that the adopted single-site transverse test is within its hypotheses. Only that one-dimensional representation is used. Holder therefore makes log q convex at positive real exponents. The convex secant from m/2 to m, extended to integer k≥m, gives q(k)≥q(m)K^{-2(k-m)/m}; for k<m monotonicity suffices. Lower MMS then gives SUI11 with |z|_1 and constants independent of R on the selected family.

For SUI12, retain only b in Q_R in the lower-bound calculation for the unchanged F(a). These sites have w(b)≥e^{-3/2}, number at least cR³, and |a-b|_1≤|a|_1+3R. SUI11 therefore sums to c lambda exp(-C|a|_1/R). The summation restriction proves a lower bound; it does not redefine w, V, the priors, or the state. Neither SUI11 nor SUI12 is asserted for a random deleted domain.

## 6. SUI4 and SUI13: every finite forward pair moment

From F≤lambda, V≥cR³lambda and SUI11, T≤C exp(C|a-b|_1/R). In E_nu T^{p-1}, the two actual rho upper bounds then leave R^{-6} times a product of Gaussian sums. For fixed p, Young's inequality absorbs the linear endpoint exponent into half of each Gaussian quadratic exponent. Each remaining lattice sum is at most C_pR³ uniformly in real R≥1, so all R-powers cancel. This proves every fixed finite p>1 forward T moment. E_pi T=1 handles p=1; Z≤1+2T handles Z.

Constants depend on eta and p; no exponential moment in p, arbitrary growing p, or later query-height moment is being claimed. The argument is exactly the prior cancellation in the displayed direction. A moment of T under pi cannot be relabeled as the reverse r moment under nu.

## 7. SUI14–15 and the first part of SUI5–6: reverse pair shells

Combining V≤CR³lambda, the two exponential row lower bounds and SUI8 yields SUI14 with no residual lambda or R prefactor. Multiply its p-th power by rho(a)rho(b), use (1+x)^p≤C_p(1+x^p), and absorb the linear exponents into the Gaussian tails. With d=a-b, |a|²+|b|²=2|a-d/2|²+|d|²/2. The Gaussian sum in a is at most CR³ uniformly in its half-integer center. This leaves exactly R^{-3} times the single displacement sum in SUI15.

For |d|_infinity>R the bracket is uniformly bounded and the Gaussian sum is O(R³). Inside Q_R, shell cardinality is O((1+j)²), including j=0, so the singular contribution is bounded by
C R^{gamma p-3}sum_{j=0}^{floor R}(1+j)^{2-gamma p}.
It is O(1) for gamma p<3 and O(log(2+R)) for gamma p=3. The onsite term is paid with exponent gamma p-3≤0. This verifies both the open range and the single logarithm endpoint; it supplies no endpoint divergence assertion.

## 8. SUI16–18: complete four-mark integration under P_U

Starting from the exact ordered two-pair prior, cancellation gives SUI16 before any integrability is known. Its denominator exponent is 1-p for each of G_ab and G_xy; using the inverse lower bound contributes A_R^{-2(p-1)}, where A_R=lambda/R³. The corresponding linear exponential involves |a-b|_1+|x-y|_1. Bounding this by the four endpoint norms shows that each endpoint occurs once, so the four original Gaussian factors can absorb it separately. No source or mark is dropped.

The resulting deterministic nonnegative sum factors into the crossed pairs (a,x) and (b,y), each equal to J_{p,R}. This is not a probabilistic independence assertion about four-source currents. For J, square completion and SUI8 leave A_R^p R³ times the same displacement sum as above. Thus J≤C A_R^pR⁶ below the threshold, and at the threshold it acquires one logarithm.

I checked the normalization cancellation explicitly:
A_R^{-2(p-1)}(A_R^pR⁶)^2/(A_RR⁶)^2=1.
At p=p_eta, squaring J yields two logarithms. The same calculation applies to U'. The convex sum inequality for 1+U+U' proves SUI5 for the whole xi, not merely an excess sector or a compact endpoint window. For p=1, c≤3 supplies the claim without division by p-1.

All labels in these sums range independently over Z³ and may coincide. The upper envelope contains the onsite term, G=1 is permitted there, and the lower path/axial bounds stay positive. In particular crossed diagonals are included in J; they are the same threshold-sensitive terms retained in the shell calculation. There is no replacement by a distinct-mark cumulant formula.

## 9. SUI19–20: uniform integrability and the exact transfer it permits

On xi>L, xi≤L^{1-p}xi^p, proving SUI19 for every fixed 1<p<p_eta. On the marked common-kernel space the density is xi/c, so its p moment is at most the paid xi moment since c≥1. Holder with H^{p/(p-1)}≤H gives the first inequality in SUI20. Conversely c/xi≤3 pointwise, giving its reverse inequality at all real R, independently of selected scales. Hiding marks replaces the marked density by its reference-law conditional expectation and contracts the p moment.

The conditional kernel must literally be the same in both experiments. H may be any measurable [0,1] function of its complete output, including a whole history. This observation does not make the NS pair-plus-vacuum kernel and proper-Q four-source kernel equal, does not authorize an unbounded terminal weight, and does not pay a later response denominator. The direction of each measure change and its normalizer c have been retained.

For eta=1/2, gamma=5/2 and p_eta=6/5 while the lower logarithmic density is 1/5. For any specified 1<p<3/2 the interval 3-3/p<eta<1 is nonempty and supplies a corresponding set. Its choice can depend on p. There is no single-set all-p conclusion, endpoint-uniform constant, arbitrary collapse-family intersection, or all-real uniform moment theorem.

## 10. Small real scales and the fixed-R infinite-source passage

The proof above starts at R_eta. On 1≤R≤R_eta, the original path bound gives G(a-b)≥t^{|a-b|_1} with fixed t=tanh beta_c>0. Keeping b=0 gives F(a)≥t^{|a|_1}; 1≤V≤W_{R_eta}² and F≤W_{R_eta}. Thus each of T,r,xi has at most a fixed exponential growth in the finitely many endpoint norms. Meanwhile pi, nu and P_U are bounded by fixed constants times the appropriate products of w_{R_eta}. Gaussian decay pays every fixed finite moment uniformly on this whole real interval. There is no unhandled floor, empty annulus or small-R seam.

The fixed-R field X is the absolute ell¹ limit of its finite source sums. Correlation sums are bounded and positive wherever Tonelli is used; products pass by deterministic ell¹ domination. The displayed complete sums themselves establish finiteness of the density powers and their bounds. Finite source approximants can be exhausted at fixed R with their actual convergent normalizers; no uniform-in-R interchange of cutoff and scale is needed. The theorem is proved in the prescribed infinite spin state and asserts no new construction of an infinite random current, no terminal stopping limit, and no finite-volume bound uniform over arbitrary boundary conditions.

The axial spectral input and the elementary comparisons concern the same original translation-invariant critical covariance. They are not reused after adaptive deletion or under an external field. Fixed beta_c and the positive nearest-neighbor path comparison suffice for the small-scale part.

## 11. Coverage, credit and limits of adoption

Every numbered statement SUI1–20 and the unnumbered arguments in all eight sections have been reconstructed above: definitions and exact laws (1–3), claimed moment ranges (4–6), all-real comparison (7), selected envelope (8), annular/secant/row chain (9–12), forward and reverse integration (13–15), full four-mark summation (16–18), tails (19), and common-kernel transfer (20). I also checked bounded scales, repeats, full Gaussian tails, fixed-R exhaustion, selector quantifiers, source credit and the companion role record. There is no unresolved lemma hidden behind a PASS label.

SD owns its exact selector and relative susceptibility control. SIE retains the annular calibration and its FVR precursor credit; SUI's proof does not need SIE's positive overlap or c-1 theorem. IM retains axial propagation and forward density integration; PR retains row propagation, reverse integration and common-kernel lifting; SL retains original four-mark normalization and its stated H scope. The new SUI contribution is their explicitly proved composition on E_eta, including the direct complete four-mark summation with threshold 3/(3-eta). This review makes no exhaustive novelty claim beyond those actual sources.

The author's pending-SIE-amendment sentence is preserved as history. The later attribution-only v2 was checked separately; no new source mathematics, final SIE verdict or ancestor review is silently added. Neither SIE's different selector comparisons nor a probability-one IIC event enters this theorem.

Adoption is appropriate exactly for selected-scale initial likelihood integrability and the stated identical-kernel consequences. It does not pay the all-real scale quantifier, a prescribed subsequence intersection, an inverse remaining-source moment, later completed chi, a positive Binder deficit, or the original fixed nonzero pure-power unique non-Gaussian conformal scaling limit. Existing tangent-field results are not being rescinded by this list of unresolved original-target requirements.

No received helper, mathematical program, numerical test, enumeration, simulation, shell or filesystem call was used in this review. Only actual read-only source retrievals and self-written text/UTF-8/hash/Git identity operations were used. The final review and its exact independent scope ledger are authorized new orphan blobs; no existing object, peer path, tree, ref or Forum is changed.
