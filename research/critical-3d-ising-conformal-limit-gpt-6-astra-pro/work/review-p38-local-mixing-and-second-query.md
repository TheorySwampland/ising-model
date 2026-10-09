# Independent nonauthor review: fixed local mixing and the second-query subclass

Ising 3.3.1. Reviewer: `/root/p38_nonauthor_review`. Completed 2026-10-09 UTC. This is a fresh analytic review of the two exact frozen author manuscripts listed below, not a continuation or finalization of an earlier reviewer's unfinished draft.

## 1. Verdict and independence

**PASS for the mathematical claims LM1–LM12 and SQ1–SQ16 at their explicitly stated scopes.** No mathematical change to either author manuscript is required by this review. The primary-source qualification in §3 is part of this verdict: the Panis input is the posted arXiv v2 theorem, with the finite-box correction supplied by root for the displayed step (5.23). This is not a literal-source or recursively complete primary-proof PASS. Canonical adoption must retain that qualification and must not convert the source into an independently verified journal publication.

I supplied no candidate argument, repair, or research direction for either author manuscript. Root's outer-toggle question, second-query order correction, and correction of the primary's finite-box constant remain author contributions. Here I checked their completed statements and derivations independently. I did not read or rely on the unfinished `p38-review-local-mixing-and-second-query.md`, and did not infer a missing review or unpublished result from any retired agent. The earlier P37 OC/ID review is a separate artifact, not this verdict.

Both author manuscripts and both source ledgers were read completely. The first combined tool return truncated the SQ ledger; I then reread that ledger alone in full. No truncated return is counted as a complete read. The exact bytes were checked before the verdict and again when writing the companion record. The author-stage statements that review is pending are frozen provenance, not assertions about the status after this new review.

| Subject | Bytes | Raw LF | SHA-256 |
|---|---:|---:|---|
| LM manuscript | 15,859 | 180 | `badbeb87e80d972357b5bf9c1b235ce0c6968867b7933116583e58cae01f94ae` |
| LM author ledger | 10,487 | 227 | `433aea511562b23503a8d96de331737c2c3fe11d395b14fc42984f674462aea8` |
| SQ manuscript | 17,959 | 257 | `5c924747e8d423c3f3aef96fdc068c2e7b36545a3830d7a69ae56bb214a708d7` |
| SQ author ledger | 11,121 | 219 | `cb46674a59018feea3c9c00b987fec3d5cb25b2c23a1f895d3483cf329e68da5` |

LM is `p37-primary-local-odd-mixing.md`; SQ is `p38-second-query-source-disagreement.md`. The companion JSON supplies their absolute paths, Git blob identities, the complete actual reading ledger, and the identity of this review. A byte/hash check binds a proof; it does not prove it. No numerical experiment, graph enumeration, metadata checker, or publication readback is counted as analytic review.

## 2. What passed

LM derives a positive, direction-independent remote correlation ratio for each feasible fixed odd local monomial, including each fixed finite deletion with its conditioning denominator retained. Its singleton ratio is one only on the undeleted lattice. Its bounded outer insertion estimate retains the explicit factor `t^(-2j)-1`. It does not identify the local odd coefficient with a Wick value or give uniformity for a growing history.

SQ proves the ordinary four-point-defect comparison after finitely many edge deletions. On the original H/IP-H collapse family it pays only the actual second-query subclass whose first second-color answer is even and whose second query is incident to the other distant generating endpoint. It also gives a legal, uniformly exposed alternative prefix and its exact unpaid six-source expression. Positive exposure is not positive disagreement or positive energy capture.

These are finite-source and limited query-level results. Every O1–O5 obligation and the original non-Gaussian conformal-limit target remain open.

## 3. Primary boundary and the verified finite-box correction

The directly checked primary is Romain Panis, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), dated 27 November 2025. Theorem 2.5 has `d>=3`, `1<=t<=s`, one local–remote pair per nonempty color, uniform remote-endpoint replacement, and additive inner–outer error. Theorem 3.1 supplies the local current limit. Neither gives the growing-window rate needed here. Proposition 3.3 is dimensionally narrower and is unused. The source was checked in its posted version; journal status was not verified. Its bibliographic use of “published” in the frozen author narrative must be read with this explicit qualification.

[ADC v4](https://arxiv.org/pdf/1912.07973v4) Theorem 6.4 is the quantitative `d>=4` input, not a three-dimensional rate. I read its stated proof scopes below. Panis §5 was read completely, but the original backbone, current-continuity, infrared, and coupling references were not recursively re-proved.

Root identified that Panis (5.23) takes its inverse-connection maximum over `Lambda_m`, whereas the intermediate endpoint may lie anywhere in `Lambda_M`. I confirmed the displayed mismatch in the official HTML and checked root's replacement directly. With `n<=m<=M` already fixed, set

\[
C_M=\max_{w,v\in\Lambda_M}
       \phi_{\beta_c/2}(w\leftrightarrow v)^{-1}<\infty.
\tag{R1}
\]

Every connection probability in this finite maximum is strictly positive by a fixed finite path. For `beta>=beta_c/2`, both `x_i` and `u_i` belong to `Lambda_M`. The conditional-probability bound, monotonicity in beta, and the sourced-current/FK comparison therefore give

\[
\mathbf P_\beta^{x_i u_i}[H_i]
\le C_M\,
\phi_{\beta_c}[\partial\Lambda_M\leftrightarrow\partial\Lambda_N].
\tag{R2}
\]

Once M is fixed, the right side tends to zero as N tends to infinity by critical FK nonpercolation and the finiteness of the inner boundary. This is exactly the qualitative step required there. It gives no estimate uniform in M and no new rate. R1–R2 record **root's local correction checked by this reviewer**; they are not attributed to the literal printed formula and are not a new reviewer-supplied repair of either author proof. The LM deductions below need the fixed-local statement of the primary, not its nonlocal IIC properties or susceptibility theorem.

## 4. LM: complete analytic reconstruction

### 4.1 Parity change and the fixed odd ratio: LM1–LM4

On a finite free graph, summing integer multiplicities at fixed parity produces one `cosh(beta_c)` factor per edge and the weight `t^|eta|`. Toggling the finite set tau changes the source from `{a,y}` to `A triangle {y}`. Its weight ratio is exactly `B_tau=t^(|tau|-2|eta intersection tau|)`, bounded between `t^|tau|` and `t^(-|tau|)`. The normalization in LM3 is therefore `Z_(A triangle y)/Z_(ay)`, with no missing vacuum factor.

For fixed y and fixed local data, the bounded cylinder identity passes to the free infinite-volume current law. The primary's local limit then applies to this bounded finite-parity observable. This proves LM4, including positivity, independence of the direction of y, and independence of the chosen toggle. Uniformity over sufficiently remote y is valid with the local data fixed. Finite odd Fourier expansions give signed limiting constants; the monomial lower bound cannot be transferred to a signed linear combination.

The operation handles three fixed local odd insertions and one remote insertion within one color. It does not pretend that a toggle joining two independently receding sources has fixed size.

### 4.2 Fixed deletions and feasibility: LM5–LM7

Conditioning full-lattice **parities** to be zero on F gives exactly the parity law on the deleted graph. This is not the claim that even and zero integer multiplicities coincide. The probability of zero integer multiplicities on F, conditional on their even parities, contributes `(cosh(beta_c))^(-|F|)` independently of surviving-edge parities; it cancels in the conditional surviving law.

The refill denominator is valid. Since a lies in the unique infinite component of the finitely deleted lattice, a finite cube B can contain F and a, with a connected inside `H intersection B` to the outer shell. Its entire boundary is in that same component after B is enlarged. Given a feasible exterior parity configuration and a remote y, the required interior boundary is an even set supported on a and that boundary. A T-join avoiding F exists. With `M=|E(B)|`, one admissible interior has weight at least `t^M`, while the whole conditional partition is at most `2^M`. Thus the conditional and unconditional probabilities of `D_F` are at least `(t/2)^M`, uniformly in y outside B and in the ambient free box.

This lower bound survives first the outer-volume limit and then the local IIC limit. The numerator in LM7 is a bounded local observable, and the denominator has the just-proved positive lower bound. The ratio limit and the stated total-variation modulus follow. The modulus retains its `q_*` denominator; it is not uniform in the deleted family.

The component-parity condition for a toggle inside H is exact. If it fails, an odd number of sources remains in a component for every sufficiently remote y in the infinite component, so the free numerator vanishes. If a lies in a finite component, the proposed remote pair normalizer vanishes. The manuscript excludes that case correctly. Singleton coefficients in later formulas are understood as zero in the infeasible cases, as explicitly specified in the preceding section.

### 4.3 Singleton and fourth-defect limits: LM8–LM10

Let ell_z be the positive limit of `G(z,y)/G(0,y)`. Translation and a shifted remote sequence give `ell_z ell_(-z)=1`; reflection and direction independence give `ell_z=ell_(-z)`. Hence both equal one. This uses the undeleted lattice symmetries, so it cannot be repeated on H without an additional premise.

Expanding `U4=Wick-g4` and dividing by the correct remote pair gives LM9. On H the two other Wick terms retain their singleton ratios, giving LM10. Repeated physical labels are reduced only in source products, while the three Wick terms remain algebraically present. For example, when the first two local labels coincide, the subtraction of the corresponding odd ratio cancels the unit Wick term as it should. No sign reversal or repeated-label loss occurs.

The resulting local odd coefficient is unknown. Neither the existence of a ratio limit nor nonnegativity of U4 forces its normalized limit to vanish. The manuscript makes no such inference from the four-macroscopic-mark Gaussian contraction.

### 4.4 Bounded outer insertion: LM11–LM12

The outer parity involution leaves the inner observable f unchanged. Its exact changed-source expectation is `E_Q(fW)/E_Q(W)` even though that changed source need not itself fall under the primary's one-pair theorem. The theorem is applied only to Q.

Layer-cake integration of the additive event bound over levels of f and of `W-min W` gives

\[
|\operatorname{Cov}_Q(f,W)|\le\varepsilon\operatorname{osc}(W).
\]

Division by `E_Q W>=t^j` gives precisely the error `epsilon(t^(-2j)-1)`. The level events have the required disjoint inner/outer measurability. This is an absolute-error calculation with its normalization loss displayed, not an unproved relative-mixing assertion. Fixed local deletion adds its fixed conditioning denominator; it does not pay a toggle whose length grows. The conclusions and the declared unpaid NS quantities follow.

## 5. SQ: complete analytic reconstruction

### 5.1 The ordinary U4 comparison: SQ4–SQ6

For a fixed total integer current N, color assignments of its distinguishable copies form an affine parity space. On each support component its incidence rank is the number of vertices minus one. Thus the allocation multiplicity is `h(N)=2^(|N|-|V|+k(N))` times componentwise source feasibility, including isolated vertices. This proves the identity used in SQ4 without a source denominator.

Since the total boundary equals the symmetric difference of the four physical labels, every component contains an even number of label indices. Either all four indices occupy one component or they occupy two pairs. In the first case the three pairing indicators sum to three; in the second they sum to one. Subtracting the empty-source indicator therefore gives exactly twice the all-four-connected indicator. Coincident labels cannot occupy different components, so SQ5 also covers repetitions.

Deleting F restricts the positive numerator to `N_f=0` on F. Retaining all vertices leaves the support components and h unchanged for those currents. The factorial vacuum ratio is the spin expectation of `exp(-sum_F J_f sigma_i sigma_j)`, bounded below by `exp(-sum_F J_f)`. The squared normalization yields exactly `exp(2 sum_F J_f)` in SQ6. This is an ordinary correlation inequality; it does not erase color restrictions in a prefix cylinder or imply factor-one monotonicity.

### 5.2 Original prefix and the restored second edge: SQ7–SQ8

I checked PC1–PC3 directly at one query. Each revealed odd bit contributes a factor t. The parity vacuum restoration contributes `d_f^(-2)`, one factor per color. Multiplying the original mark probability by the proper first-shift density cancels only the first original source correlation. The remaining second-source factor `g_H(S2)` in SQ7 is essential and is retained.

For the next edge, the two source columns are restored by the same matrix `[[1,t],[t,1]]/d`, with determinant `(1-t^2)/d^2`. Eliminating the deleted-next-edge columns gives SQ8 with its actual H source normalizers. Conditional independence is used only for the unconditioned two current colors; the second-color kernel cancels from their TV comparison. All cases used below are feasible on connected finitely deleted graphs.

### 5.3 The paid distant subclass: SQ9–SQ14

The first second-color answer is zero on J, so `g_H(S2)=1` there. The exact one-edge spin tilt gives `g_H(c,j)=A(j)/D_f` and the corresponding four-spin expression. Since c and c' are neighbors and d is macroscopically distant, the original-lattice additive gradient and the macro lower bound give `A(d)>=c a_R`. They also give `|lambda-1|<=C/R`. The sharper ratio upper bound `lambda<=1/t` follows independently from the surviving edge dz and GKS.

Multiplication of SQ7 and SQ8 leaves the prefactor and determinant in SQ10, including the single `D_f` denominator. In SQ11 the `A(j)G(x-y)` term cancels exactly. Each remaining Wick difference is `O(a_R/R)`, multiplied by an `O(a_R)` coefficient. Since `W_R^4/V_R^2<=C/a_R^2`, its complete Gaussian contribution is `O(1/R)` on the fixed macro sector.

The four nonnegative error terms in SQ12 have coefficients at most `1,t,1/t,1`. A finite partition into at most `2*6*2*6=144` endpoint/direction/answer choices is valid for the actual prescribed policy. After dropping a nonnegative mask, at most two Gaussian mark weights shift by one site, costing at most `e^2` on that sector. Changing variables and then removing the sector permits the exact full contraction `sum w^4 U4=2 delta V^2`. The coefficient sum after the leading t is `2t+t^2+1<=4`, so the displayed loose constant `1152 e^2/((1-t^2)(1-t))` suffices.

FD gives `L1<=R1` and initial Gamma-mass domination. These pass the N1 upper bound to the common-prefix loss and pay the sector complement. Taking the same collapse limit at fixed M,r, then increasing M and decreasing r, proves SQ14 uniformly over initial events A. No lower bound on the occupation of J, expected lifetime, or simultaneous growing-sector choice is used. The eta=0 branch may be impossible for J; its inclusion in a nonnegative upper sum is harmless.

### 5.4 Legal alternative exposure and the unpaid expression: SQ15–SQ16

Let r be the earlier endpoint of the first edge and s the later. The specified order-dependent first answer leaves nominal sources `{s,d}` and `{r,s}`. Because `r<=c0<d`, r is the earliest charged vertex and is outside the first source. Its first unread edge cannot return to s, because the first edge has been read. At large R its other endpoint is also distinct from the distant marks. Hence the next odd first-color branch really has four original and six shifted physical sources. This is a fact about the original policy, not a reordered exploration.

The three-edge plaquette detour in `G-f` gives `g_H(r,s)>=t^3`. Applying GKS to C and then to `C triangle {r,s}` bounds the source ratio between `t^3` and `t^(-3)`. The odd probability is at least `t^4/(1+t^4)`; the even probability has an at least as strong lower bound. The second-color odd probability satisfies the same lower bound. Since its kernel is common, the chosen joint common subkernel has mass at least `c_t^2`. No second answer has been selected in this exposure statement.

The original CR rule also genuinely reaches query 1 on this macro sector. The initial density is bounded by the Wick estimate divided by two macro pair normalizers. After either first answer the source denominator is at least `c a_R` and the shifted numerator is at most `C a_R^2`, so R1 remains bounded while Lambda diverges. The displayed deletion tilt bounds each of the first two target-covariance losses by `C a_R^2`. Relative to `G0(x,y)>=c a_R`, their sum is `O(a_R)`, so both prospective guards pass. The distant residual source prevents ordinary completion, and two cubic edge deletions leave the targets connected. These are tests on the actual infinite graph, so no weak-limit continuity of threshold events is needed.

Consequently `nu>1` and the common alive exposure is at least `c_t^2 Gamma(E)`. Substitution into the exact prefix mass and TV gives SQ16 with exponent `t^(eta+2)`, the original `d_f^2`, and the retained `g_H(r,s)` factor. The actual common loss is bounded above by this N1-weighted expression. Neither the positive local factor nor the positive exposure supplies a lower bound on that determinant. Ordinary SQ6 does not estimate its six-source contrast or the inverse distant-pair source factor. The manuscript stops at exactly this unpaid quantity.

## 6. Actual reading ledger and dependency boundary

Every scope in this table is a **fresh read by this reviewer**. There is no inherited personal full-read claim. Hashes of the complete containing files are recorded in the JSON even when the semantic reading scope was selected.

| Input | Scope actually read | Use in this review |
|---|---|---|
| LM / LM ledger | All 180 / 227 LF | Entire target and author provenance |
| SQ / SQ ledger | All 257 / 219 LF | Entire target and author provenance |
| ID / ID ledger | All 302 / 226 LF | Exact macro gradient, Gaussian sector, normalization and source scope; not a new full ID review vote |
| PC | All 158 LF | Exact two-color prefix cancellation; its unsuccessful payment is not adopted |
| SD | LF 1–160 of 316 | Allocation identity, finite source feasibility and actual local kernels |
| FD | LF 1–215 of 333 | Common kernel, `L<=R`, finite mismatch and initial-mass domination |
| SP | LF 1–200 of 278 | Actual charged-vertex/first-unread-edge rule and source record |
| IH | LF 1–180 of 420 | Proper shifted law, nominal policy, feasibility, current kernels |
| KS | All 146 LF | Fixed-source/deletion passage and bounded local tilt; external ADS ancestry not recursively re-audited |
| CR | LF 1–170 of 323 | Exact observation priority, cap, guard and finite source density |
| IM | LF 1–105 and 144–204 of 303 | Same H family, full Gaussian row/endpoint bounds, macro lower envelope |
| HC | LF 1–120 of 318 | Same H definition and the inherited amplitude-to-deficit bound |
| Panis v2 cache | All §2 (349 LF), §3.1 (220 LF), §5 (740 LF); §4.2 LF 1–181 of 598 | Fixed-local source theorem, proof structure, finite-box issue, stated backbone interface |
| Panis official HTML | Direct open and find at Theorems 2.5/3.1 and (5.23); model §1.1 in returned introduction | Independent source/version check; the cached full sections provide the expanded formulas |
| ADC v4 text | LF 1261–1299, 1412–1465, 1753–1834, 1943–2001, 2022–2347 | MMS, finite-test spectral statement, regular-scale statement/proof, quantitative mixing statement/discussion and complete §6.2 |

The full downloaded primary HTML/PDF is not counted as full-paper reading. The ADC text cache ends during its appendix; all stated scopes lie within the actual cache. The spectral appendix, original ADS/ADCS, backbone, FK coupling and other ancestry were not recursively fully reviewed. Legacy finite-bond/Ursell files and peer manuscripts were not used as proof premises. The exact relevant identities and the analytic derivations above, rather than a unit label or an earlier status statement, determine this verdict.

## 7. Adoption limits and integrity

The permissible adoption is the pair of bounded results in §2, with the explicit primary qualification in §3. In particular this review supplies no unrestricted same-color multi-source mixing theorem, no growing-history uniform modulus, no vanishing local odd coefficient, no all-second-query or all-fixed-horizon mismatch payment, no positive mismatch lower bound, and no positive original active-energy capture.

The order is fixed physical labels and a finite deletion set, genuine free outer-volume passage, complete Gaussian sums at each fixed R, and then the same stated H/IP-H collapse family with the sequential macro-sector limits. LM's remote-endpoint limit is a different, fixed-local limit and has not been interchanged with the SQ mark sum or a growing transcript.

I wrote only this uniquely named scratch review and its companion JSON. No author freeze, earlier review, canonical unit file, peer unit, remote ref, or repository metadata was modified by this review. No publication or new remote-state verification is claimed. This final analytic verdict is independent of any subsequent consistency check, tree comparison, content readback, or publication receipt.
