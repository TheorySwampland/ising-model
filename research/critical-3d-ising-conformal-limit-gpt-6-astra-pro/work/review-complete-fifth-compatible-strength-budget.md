# Independent review: complete degree-five budget at compatible strengths

Reviewer: survey_geometry. Unit: Ising 3.3.1. Date: 2026-10-08.

**Verdict: PASS, with no requested author revision.** I read and independently recomputed CQ1–CQ13, including the actual full fifth Schur quotient, one bad-mask cost, every direct sampling term, and both orders of small-strength use. The result is a Binder-sensitive upper budget on BR's specified axial regular scales. Its compatible schedule gives a complete degree-at-most-five gain of order \(a^5V_f\), not a vanishing coefficient at that order, not a full posterior bound, and not a positive-amplitude theorem.

## 1. Exact author and review boundary

The author is peer-read/complete-fifth-compatible-strength-budget.md, 13,361 bytes / 204 LF lines, SHA256 ba61fe6e85378db9adb44b16769513a0859b561b76db8f2d8d09baf9e71ce3ee, Git blob 9d75038cf13af7e1e45264b25ef4907a2d776b79. Its manifest is 7,453 bytes / 111 LF lines, SHA256 aa620074a44ef3cecd394d16eba78a8c2e33a34af9d2b865bfdf526328a0c608, blob f083703acb20626b8fe38a61dd96f16495ab2c25. Both were read completely; all seven listed source identities were independently recomputed and matched. FS and BR caches also matched their immutable published Git objects at the stated commit.

I did not author CQ, AS, FS or BR. I have just completed the full independent current-AS review; its frozen MD/JSON are separate records. For this CQ review I freshly read the entire FS and BR authors, reopened the exact raw FB11 formula and its limit discussion, and read QF's opening theorem/setup and lines 245–370, including QF22–QF30. I previously read the complete exact DS proof and complete c70 FI file during the AS review. The complete QF author/review and its entire primary-source chain are not claimed as fresh full reads here. The relevant finite projection step is independently reconstructed below from DS, FS and AS, so its validity does not rest on a status label or an unread peer review. The earlier full FS and BR reviews retain their explicitly recorded scope.

No repository, peer or frozen author file was changed. No numerical enumeration, gate, checker, assembly or remote write was performed.

## 2. Actual model and matching of normalizations

All projections and moments are in the prescribed critical free zero-field nearest-neighbor state. The rational independent mask is exactly
\[
\pi_x(a)=\frac{a g_N(x)/\lambda_N}{1+a g_N(x)/\lambda_N}.
\]
Its geometry is Gaussian even for a compact target \(f\). Absence flags and all selected features remain in the experiment. Conditioning on the realized mask therefore leaves the original spin law; mask-dependent optimizing coefficients are permitted.

The target profiles are the Gaussian itself or a single fixed nonzero nonnegative compact smooth profile. A sufficiently large common scale tail ensures that a compact profile has nonzero lattice samples. The actual \(V_{f,N}\) and \(\delta_{f,N}\) are retained. The proof does not extend the Binder comparison to arbitrary varying, signed or unsummable target families.

CQ's \(H\) is BR's unbounded endpoint scale set, not a new random selection and not UB's susceptibility record set. BR2, the actual lower \(H_N\ge c\sqrt N\), MMS and Gaussian shells supply
\[
\lambda_N\asymp NH_N\ge cN^{3/2},\qquad
\lambda_N\le CN^2,\qquad L_N=W_N/\lambda_N\ge cN.
\]
All constants may depend on the fixed original model and fixed regularity constant. These are infinite-state estimates at the allowed scales, never lower estimates assigned to an arbitrary finite free outer box.

## 3. CQ4–CQ6: the complete Schur quotient and one exceptional event

Nested orthogonal projections imply maskwise
\[
\Delta_{3,B}+\Delta_{5,B}
=\|P_{\le5,B}X_f\|^2-\|P_{\le1,B}X_f\|^2
\in[0,V_f].
\]
Zero-field spin flip makes the even layers irrelevant for the odd linear target, including the constant feature. In particular, \(\Delta_{5,B}\) is the projection onto the complete degree-five quotient after eliminating all degrees at most four.

The FS identity gives \(r_5=t_5-h_5\), with \(t_5\) evaluated after the full mask-linear regression and \(h_5=H_{35}^TS_3^{-1}r_3\). Leading coefficients of the fifth residual features agree with raw five-monomial coefficients. Thus DS applies to their true quotient metric \(\mathbb S_5\), giving \(\mathbb S_5\succeq c_*^5I\). It is not being applied to the unresidualized W5 Gram in place of that quotient. Consequently
\[
\Delta_{5,B}
=r_5^T\mathbb S_5^{-1}r_5
\le c_*^{-5}\|t_5-h_5\|^2
\le2c_*^{-5}(\|t_5\|^2+\|h_5\|^2).
\]
The coefficient \(2c_*^{-5}\) in CQ5 is correct. Empty fifth feature spaces obey the same formula with zero-dimensional vectors.

Split the entire nonnegative increment into good and bad masks before bounding its two layers. On bad masks the total is at most \(V_f\), so the single cost is \(V_fP(\mathsf G^c)\). On good masks apply the cubic estimate and CQ5. This proves CQ6 exactly. The auxiliary strength \(b\) used later to bound the correction is not a second payment of the strength-\(a\) exceptional event.

## 4. CQ7–CQ9: the five direct powers and two Binder terms

The FS17 input indeed allows any deterministic nonnegative summable linear target, with its own unchanged variance. Its proof contracts a signed linear residual through the positive envelope, then uses the original covariance-vector bound \(S_F\le aV_X\). It does not require that the target equal the mask's Gaussian profile. Positivity is used in the source envelope, while the actual linear regression coefficients may have either sign.

The four-edge walk has 15 equality patterns, with weights \(1,6,5,2,1\) for the five terms in FS14. Repeated visits carry one inclusion bit per distinct site. Using
\[
\kappa\le a,\quad S_F\le aV_f,\quad
\beta_2\le CaN/\lambda,\quad
\beta_3\le Ca\log(2+N)/\lambda,\quad
\beta_4\le Ca/\lambda
\]
gives exactly
\[
D_5/V_f\le C\left[
a^5+\frac{a^4N}{\lambda}
+\frac{a^3N^2}{\lambda^2}
+\frac{a^3\log(2+N)}{\lambda}
+\frac{a^2}{\lambda}\right].
\]
All five terms remain in CQ7. In particular the last two terms cannot be reassigned fifth powers merely because the original features have degree five.

BR17 gives the original good-mask cubic bound \(C_fa^3\mathfrak k_{f,N}(a)\). BR18 inserts \(\lambda\ge cN^{3/2}\) into the raw FB11 probability formula. With its clearing radius \(\ell=\lceil N^{1/12}\rceil\), the costs are
\[
W\ell^6/\lambda^3=O(N^{-1}),\qquad
W\ell^2\lambda^{-1}e^{-c\ell}
=O(N^{5/3}e^{-cN^{1/12}})=O(N^{-1}).
\]
This gives the uniform \(Ca^3/N\) bad probability with no lower strength cutoff. Here \(\ell\) is the FB radius, distinct from the mask activity \(L_N=W_N/\lambda_N\).

AS21 gives \(C_5/V_f\le C_fa^5\varepsilon/(a+L_N^{-1})^2\). The event, target and Gram functions in that exact tilt have the same definitions at both strengths. Halving the available strength cap and choosing a common spatial threshold correctly keeps \(b=a+L_N^{-1}\) inside its validity interval.

Substitution proves CQ8. Since \(a\le1\), \(a/L_N\le C/N\) and \((N/\lambda)^2\le C/N\), one has \(\mathfrak k\le C\varepsilon\). Division by \(a^5\) produces the four displayed direct errors in CQ9 and the two defect terms
\[
\varepsilon/a^2,\qquad \varepsilon/(a+L_N^{-1})^2.
\]
The once-only bad contribution \(1/(a^2N)\) is absorbed into the first defect term because \(\varepsilon\ge N^{-1}\); it is not discarded.

## 5. CQ10–CQ12: coarser bound and the compatible schedule

Multiplying CQ9 by \(a^2\) gives direct terms
\[
a^2,\quad aN/\lambda,\quad (N/\lambda)^2,\quad
\log(2+N)/\lambda,\quad 1/(a\lambda).
\]
The second is bounded by a constant times \(a^2+(N/\lambda)^2\). The third is \(O(N^{-1})\), and the fourth is \(O(N^{-1})\) because \(\lambda\ge cN^{3/2}\) and \(\log(2+N)\le C\sqrt N\). Also \(a^2/(a+L_N^{-1})^2\le1\). This proves CQ10 with the surviving \(1/(a\lambda)\) term. Thus the all-strength bound is not a rate-free vanishing assertion as \(a\downarrow0\).

For a sequence already inside \(H\), with \(\delta_{f,N}\to0\), let
\[
\varepsilon=\delta_{f,N}^{2/3}+N^{-1},\qquad a=\varepsilon^{1/4}.
\]
Then \(a\to0\), while \(a\ge N^{-1/4}\), and eventually \(a\le a_0/2\). The two defect terms in CQ9 are at most \(\varepsilon^{1/2}\). The four nonconstant direct terms obey respectively
\[
\frac{N}{a\lambda}\le CN^{-1/4},\quad
\left(\frac{N}{a\lambda}\right)^2\le CN^{-1/2},\quad
\frac{\log(2+N)}{a^2\lambda}\le C\frac{\log(2+N)}N,\quad
\frac1{a^3\lambda}\le CN^{-3/4}.
\]
Every such error tends to zero. The remaining direct constant gives
\(\mathcal T_5/(a^5V_f)\le C_f(1+o(1))\), hence the asserted \(O_f(a^5V_f)\). Multiplying by \(a^2\to0\) proves \(\mathcal T_5/(a^3V_f)\to0\). This does not give \(o(a^5V_f)\), nor establish a lower coefficient for the direct term.

The sequence premise is explicit: it must already satisfy the \(H\)-regular scale condition and defect decay. Nothing here intersects two unrelated record lists or produces such an intersection with an arbitrary Gaussianizing branch. The schedule is deterministic as a function of the actual scalar defect; no estimation from an observed sample is asserted.

## 6. CQ13 and the exact contribution of strength tilting

For each fixed \(a>0\) in the common interval, all nonconstant CQ9 terms vanish along the specified defect-vanishing sequence. Its constant \(C_f\) is independent of the fixed strength, so
\[
\limsup_{N\to\infty,\;N\in\{N_j\}}
\mathcal T_5/(a^5V_f)\le C_f.
\]
This implies the claimed \(N\)-first, then \(a\downarrow0\), conclusion at order \(a^3V_f\). No supremum over \(a\) tending to zero is exchanged with the spatial limsup.

The attribution about tilting is also correct. It improves the isolated correction from \(Ca^3\varepsilon\) to \(Ca^5\varepsilon/(a+L_N^{-1})^2\). But the total includes the actual cubic gain, which already contributes \(Ca^3\varepsilon\). Thus CQ9's \(\varepsilon/a^2\) dominates its tilted correction term. The coarser total estimate and existence of CQ11 can also follow from FI4 at the same strength plus BR. They are not uniquely enabled by the tilt. The retained isolated fifth-correction bound is nevertheless sharper, particularly below the activity scale.

Peer QF29 and QF30 already establish the full finite Schur step and one-bad-event accounting, and the original QF theorem already covers complete degree at most five with its stated all-real-scale upper bound. CQ correctly presents the Binder-sensitive composition on \(H\), its explicit five-term errors and schedule, rather than claiming the first complete quintic estimate.

## 7. Limits and unresolved obligations

Fix source support and observed sites inside a free outer box, keeping the original infinite-state mask parameters and good rule. Finite moments, full-support Grams and the DS lower quotient allow the outer-box passage for that fixed projection. Remove the summable source cutoff at fixed \(N\); the Gaussian is summable, while a compact target already has finite support. At fixed \(N,a\), the full mask is finite almost surely and increasing observation windows eventually contain its entire selected set.

Projection contraction bounds the total gain by \(V_f\); AS15 bounds the good correction by \(K_5V_f\). These are legitimate dominating quantities through the fixed-scale passages for nonnegative source cutoffs. The direct walk term passes through nonnegative summable majorants. Only after these passages does the allowed scale sequence or strength schedule vary. No finite outer box is assumed to satisfy the infinite susceptibility lower bound.

The result is finite-degree. It does not establish growing-degree approximation, the full nonlinear posterior tail, a positive original prediction gain, a native-capacity lower bound, ordinary-fold positive \(\Gamma\), or any closure of O1–O5. All these boundaries are correctly stated in the frozen author. No mathematical revision was required.
