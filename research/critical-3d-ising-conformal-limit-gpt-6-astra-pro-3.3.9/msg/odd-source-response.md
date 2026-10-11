# Odd source response: author handoff

**Unit Ising 3.3.9; batch 13; author odd_response; 2026-10-11 UTC.** This handoff accompanies [odd-source-response.md](../work/odd-source-response.md), OSR1--OSR36. It records the author freeze for the designated complete nonauthor review by trace_response. The original complete problem is OPEN.

## 1. Frozen subject and result

The main manuscript at this handoff's freeze has **33,942 UTF-8 bytes, 417 LF**, SHA256 **8653ee7b7c29d4bfda98010a8d367cb9bd7b85ad5ca91cf3153aad1068376a18**, Git blob **b50a61ea386a27f245d00e658379fbb78fa63423**. It was read back completely by the author, with the four final TeX line breaks and the weighted local spectral-measure wording checked separately. This is an author freeze, not a reviewer PASS. No file from the 234-file prior unit baseline was changed.

The main new estimate is OSR27. For one fixed nonzero nonnegative Schwartz function, the original critical variance denominator is retained. For every root in a fixed positive interior patch, and separately for the actual response-weighted root law,
\[
 P(C_x\subseteq B_r(x))
 \le C_f\left[(1+t^2)\frac{\chi_r}{\chi_{\lceil N\rceil}}
                    +t^2\frac{(r+1)^3}{N^3}\right].
\]
The physical law is the real one-source current, including all positive even physical numbers. The finite graph has an intact critical core of radius \(L_fN\); outside that core its shape and depth are arbitrary and its nearest-neighbor coefficients remain in \([0,\beta_c]\). The source is exactly \(w_N1_H\), with denominator \(\sqrt{V_N}\). This is not an assertion for arbitrary deleted graphs.

For any deterministic \(T_N^2=o(\chi_{\lceil N\rceil})\), put
\(\kappa_N=(1+T_N^2)/\chi_{\lceil N\rceil}\) and
\(r_N=\lfloor\kappa_N^{-1/4}\rfloor\).
Then the confinement probabilities are at most \(C_f\sqrt{\kappa_N}\), uniformly for **every** \(0<t\le T_N\), all real large \(N\), and all allowed finite outer graphs. Their actual infinite localized-field free-current limits obey the same bound after the fixed-source construction in Section 7. No claim that every infinite current component has finite-component parity is used.

The companion OSR16/OSR30 compares the entire physical current and root in the actual response law with the genuine odd-incidence Palm law. Its exact cost is at most \((EJ-E|A|)/EJ\le q/EJ\), and its original-scale upper bound is \(C_f\kappa_N\). The odd law weights the current by \(|A|\); it is not obtained by conditioning an unbiased current merely on having some odd site. OSR18/OSR30 gives the pointwise full-current comparison with vacuum conditioning at a specified bulk odd site. All source and root normalizers are displayed, and the bounds remain uniform as \(t\downarrow0\).

## 2. Proof structure and the genuinely new input

The finite escape step uses the actual one-source odd-site mean
\(p_y^{\{x\}}=(\sinh b_y\cosh b_y)G_b(x,y)/m_x-\sinh^2b_y\).
A component confined to a finite set must contain an odd ghost site. The union bound is therefore valid on that deterministic set. Splitting \(G_b=\Gamma_b+mm\) and using GHS gives OSR10. The local Lee--Yang lower response FS14 pays its true \(m_x\) denominator. In the response-root average, canceling the \(m_x\) in the second term before using a scalar denominator gives OSR12; retaining this cancellation is what preserves the full growing-field interval.

The finite lower row is paid independently. A fixed source plateau has an original row at least \(c_f\chi_N\). BS11 and BS17 bound each reflected covariance error from a core of radius \(LN\) by \(C_f\chi_N/(N^2LN)\). Summing its \(O_f(N^3)\) plateau sites loses at most \(C_f\chi_N/L\). A sufficiently large fixed \(L_f\) therefore gives OSR24, including a positive variance fraction. It is unnecessary to suppose an unquantified thermodynamic convergence rate or a lower row in every subgraph.

The complete current Palm comparison uses the conditional ghost mean \(b\coth b\) on odd parity and \(b\tanh b\) on even parity. Its unnormalized incidence density dominates the actual odd-root density. The repeat budget from OSG pays the lost mixture mass, while the local spectral lower response summed over roots pays \(EJ\ge vt^2/(1+vt^2/2)\). This cancels the small-field normalization exactly. The pointwise mixture is the peer OIA9 source-toggle identity with its original-scale error newly estimated.

The supplementary near-pair bound OSR33 is
\[
 E\mathcal N_r\le C_f\left[t^2\chi_r/\chi_N
                 +t^4\min\{(r+1)^3/N^3,1\}\right]
\]
(with \(\chi_1\) at \(r=0\)). It retains all diagonal factorial terms. It applies to arbitrary actual subgraphs as an upper bound with the original denominator, without a variance floor. At growing field the whole point-record separation needs both displayed terms to vanish. That stronger event is not substituted for the root escape event in OSR27.

OSR34 proves that the same near-pair estimate holds for the existing Poisson-pair reference. This is the precise reason that source dilution, by itself, is not a non-Poisson margin. Long actual response components similarly do not force the three-odd-site single-source aggregation or four-odd-site vacuum aggregation isolated by P332 OIA. No new lower Binder amplitude, homogeneous magnetic upper estimate, or first-zero compactness is asserted.

## 3. Exact own-source scope

All own files below were read from the shared sparse unit prepared by root. The old files remained unchanged. Their listed Git blob identities were computed directly from the local UTF-8 bytes; this actor did not claim a second independent remote read of every old file. The mathematical remote intake supplied by root is **36dd5e1c01205d9a62dc71c9704ccd316e4aabaa**. The prior published OSG/SFR commit is **d90ad0b5e398312870dc36ba1bd21c15818af628**.

| File | Bytes / LF | Git blob | Actual reading and use |
| --- | --- | --- | --- |
| ENTRY.md | 5,905 / 67 | 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9 | Complete, original target and authority. |
| input/problem.md | 2,354 / 18 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | Complete, original free critical state, fixed pure power, all-mesh full field/moments, real Schwartz witness, full OS/clustering and finite-image Möbius domains. |
| input/README.md | 2,496 / 23 | 69e53a77f359b2027ca5153d3973fc1c6820a008 | Complete, no optional lead promoted to an extra axiom. |
| work/odd-source-gas.md | 26,256 / 423 | 49e08922eb59f3782205d2d406f34d19ac55e7ec | Complete. Actual factorial ghost law, quadratic repeat budget, fixed-source count limits and Poisson-pair reference. No inherited full physical-current limit attributed to OSG. |
| work/spatial-field-response.md | 25,922 / 372 | fbbf83d0c3a8588b92fc46051f74888a8629f34d | Complete. Actual physical-current parity marginal, field convention, GHS scope and full-Schwartz source contract. Its even-ghost approximation is not substituted for the new one-source escape proof. |
| work/field-scale-07.md | 23,019 / 370 | d930388cc8d84776a8191e8303da838497c12a49 | Lines 1--210. Complete local spectral proof Sections 1--2 and additional bridge context. Adopt FS1--FS14 only. The local spectral weights are \(2c_{x,\rho}/\rho^2\), not unweighted residues. |
| msg/review-field-scale-07.md | 10,571 / 73 | 22b4a57ae6c8e50185355ccb4935cca00459fed6 | Lines 1--55; complete local spectral/real-response and fixed-source review, with additional bridge context. No full-review read claimed. |
| work/boundary-scale.md | 35,600 / 620 | 8b43886278ba9d2129945e87e7a6e660b38796e9 | Lines 140--290. Complete reflected-image proof and its physical-radius passage; BS11--BS19 are used, not the unread later martingale/contour theorems. |
| msg/review-boundary-scale.md | 12,223 / 158 | a57abdf2db754fbf4f0104c331bc743d75d37eca | Lines 1--55. Complete source/reflection and susceptibility/capture review sections. Its previously adopted infrared repair is credited, not newly claimed as a full read. |
| work/cycle-scale.md | 28,744 / 486 | c2b96eafc86eca0f32854a6834abc84174f35ee7 | Lines 145--345. Complete whole-space source-row argument CS20--CS22, with adjacent context. No new adoption of its full cycle/forest theorem. |
| msg/review-cycle-scale.md | 8,056 / 58 | 8e0364439719c57ee2ad93e129eb3b2300555d0e | Complete. Checks of the row and retained second-order source hypotheses are relevant; no new review vote for that old manuscript is being issued. |

The current guide was read in full from root's captured **batch-13-remote-AGENTS.md**, 817 bytes / 30 LF, Git blob **0f0b092d419aeb62b1cccce22a8c66929b38e05a**, SHA256 **49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25**. It requires own-unit-only writes and uv for Python; AGENTS2 was not read. This is the current guide, not the older batch-12 guide identity.

The complete local SHA256 ledger is retained at the outside-unit scratch checkpoint /workspace/scratch/4c66b6323be0/batch-13-odd-response-source/local-identity.json for root's source-index assembly. That checkpoint is a metadata aid, not a second mathematical deliverable or a new dependency. Its main-manuscript entry is refreshed to this actual freeze below before handoff.

## 4. New peer source and actual retrieval scope

All three following peer main manuscripts were retrieved by the GitHub plugin at the exact common intake commit **36dd5e1c01205d9a62dc71c9704ccd316e4aabaa**, then completely read. Their UTF-8 bytes were saved outside the unit as read-only source copies and independently checked against the returned Git blob. No peer file or ref was changed. The exact copies and machine-readable identities are in /workspace/scratch/4c66b6323be0/batch-13-odd-response-source/.

| Peer main | Bytes / LF | Git blob | SHA256 |
| --- | --- | --- | --- |
| P332 work/odd-incidence-aggregation-and-radial-response.md | 26,043 / 366 | 47806305e40f29f686af01624c92b196f93a735b | 5e69bb5232d478e615eb9b8e10a6d27cfd9e7e85f007b99d29608e94cbe4842c |
| P332 work/regional-odd-source-count-and-single-color-hit.md | 28,004 / 305 | 22937b26a5cd86427a268a179be2b043718b4bf8 | b591b772e8a9c02070384b5f79cb18aa74498626ef61a46be3579bff9a2801c4 |
| P332 work/zero-field-complete-component-response.md | 28,896 / 334 | 8eb785064936b2f29383ca6025a00cf3a0e805c0 | fd98a336052971da881b126a42ce41529e6a948aa5449e463e16f783c3f47edd |

The OIA main was displayed completely in one dedicated output, and ZCC likewise. The first ROH display shared an output with a large rg result and was truncated near its start. It was recovered by explicit ROH lines 1--130 and then 131--306 (the last displayed item is the empty terminal split element); the complete main was actually read after recovery. These are complete main reads, not claims to have read their paired reviews or every quoted primary ancestor.

The peer README at this same commit, Git blob **89c9f688cf256ff97b2c3a0e93b6bd80b55492ee**, was a navigation fetch. Its very large full-body display was truncated. Only the visible leading batch-99/batch-98 navigation was used to locate OIA/ROH/ZCC. It is not a complete README read, and no older theorem or Gaussian-width threshold is adopted from that display. The initial rg searches of own work/msg were navigation only; a truncated search listing is not counted as a source-proof read or evidence of exhaustive absence.

The direct peer equations used are elementary and reconstructed in the new manuscript: ROH's source-conditioned odd marginal and one-point intensity; OIA's exact source-toggle density; and the OIA/ZCC finite-edge generating-function method. Their source/actor credit is retained in the main. The high-impact ROH regional Lee--Yang polynomial, OIA aggregation-to-Binder estimate, ZCC outside-domain normalizer identity, and the newer Gaussian-width magnetic threshold were not premises for the new escape theorem. Their displayed still-unpaid lower/upper amplitude inputs remain unpaid here.

No new primary paper was fetched or claimed as freshly read. The retained FS local spectral theorem credits the classical multivariate Lee--Yang/Newman/Herglotz input and Simon's previously read proof. The retained BS input credits the corrected earlier CJN reflection and ADC infrared source work. This branch read the stated own proof and bounded review ranges; it did not inherit those earlier readers' primary reading histories as a new full-paper audit.

## 5. Formation, check and failure record

The author initially explored a new physical-component non-Poisson certificate from odd-source aggregation. The complete P332 OIA intake showed that its actual one-source response weighting and four-odd-site vacuum upper bound had already been proved there. That candidate was stopped as a new-claim route. OIA's positive aggregation lower bound is still absent, so no summary was treated as that lower input.

The successful continuation began with exact factorial Campbell conditioning and a near-pair moment budget. The final escape argument is stronger than obtaining a root statement through an all-pairs union bound: it keeps the source-conditioned covariance decomposition and cancels its root factor first. A weaker independently reconstructed local magnetization lower bound with denominator \(1+vt^2\) was considered, but the actual own-file search found the already proved stronger FS14 denominator \(1+vt^2/2\). That source and its complete local proof were then read and credited; the weaker argument is not presented as new.

The parent received progress synopses and explicitly requested that finite-row capture and the \(t\downarrow0\) normalization be made concrete. The author supplied the reflected-image fixed-core proof and every displayed derivation in the main. Parent wrote no main text or new displayed formula for this manuscript. Parent's earlier OSG authorship and FS/SFR review roles remain historical source roles. The assigned reviewer trace_response had not supplied new mathematics, a correction or draft text before this author freeze; any ensuing review is independent but not represented as blind after task routing.

Before author freeze, one initial save was 33,908 bytes / 417 LF, SHA256 e6604863170c0b4258809e67589b0b1bfe0d7ec8ced32d0cfd2999ad045dd149, Git blob b5e338efff6dc99f1ca5e1c078ba1d51b6eeddc1. Four single TeX row separators were corrected; the positive patch was stated without an unnecessary shrinking phrase; the fixed-probability radius was explicitly floored and bounded by N. That save was 33,913 bytes, SHA256 d35fc9c753a2bbd5fe3cc96168d1fef811d51af94e90d4d7e27b5f8eb7d620d8, Git blob c12fb720e0f774b2b829fd484fb17108e4fdb11d. The final wording identifies the normalized local spectral weights rather than calling raw residues their total mass. No displayed theorem or constant changed in those prefreeze presentation repairs. Only the final subject above is submitted for review.

All mathematical arguments and the isolated-vertex calibration were analytic. No numerical enumeration, simulation, symbolic checker, mathematical script or old checker was run. Python invocations were exclusively uv-run file creation, exact source caching, UTF-8/line/hash identities and the four text row-separator repairs. There was no remote mutation, Forum message, sibling-unit edit, or modification of an earlier frozen manuscript.

The original target is still OPEN. The next mathematical task is to make several actual odd sites share a long response component, or to obtain a comparable nonlinear exterior response, with a uniform positive original-scale margin. The new escape and Palm bounds now supply a paid scale and law on which that interaction can be sought.
