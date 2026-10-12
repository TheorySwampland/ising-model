# Independent review of development 53: fourth frame and fixed-source envelope

Reviewer: /root/gram_pair_review40. Unit: Ising 3.3.5. Date: 2026-10-09 UTC.

**PASS for the complete frozen FF1–FF19 package and all its unnumbered arguments, with the finite-model and unpaid-energy boundaries below.** I did not participate in its author derivation. This is one new complete nonauthor FF mathematical assessment; its vote is issued only with the actual final two-artifact handoff after full personal readback. It adds no SE, BU, TF, PM, RV, ET or other ancestor mathematical vote, and does not adopt FF into natural batch 38.

The new mathematical increment is a common-field pure fourth-cumulant operator bound into the full ordered Hilbert–Schmidt cube. The old third-cumulant frame and its exact generator equation are sufficient because the finite diffusion score controls a Hilbert-valued gradient without a dimension factor. Two actual-law variance bounds then pay the fluctuating source leg; a maximum over deterministic sources in the original coefficient cube pays its mean part. The resulting fourth-energy envelope starts exactly at the original \(T_0(w)\), but its fifth-energy integral remains present. The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN.

## 1. Frozen identity, complete reading and delivery setting

| Frozen object | Bytes / LF / CR | SHA256 | Git blob |
| --- | --- | --- | --- |
| batch53-fourth-frame-source-envelope.checkpoint.md | 16047 / 255 / 0 | c192d2f6d916f5d1ad586643409074ff970e7dd40d24547d2d544f54c0a7ecd7 | f64bf9326f5f47a91ac07c22cb0d79fd2008fd48 |
| batch53-fourth-frame-source-envelope.source.json | 20328 / 324 / 0 | 3dffa096ed7b114900eaaa3f80f9e990b222d53d75b82c8a5c89928e1c6c332c | ca934a5e5261994265b82399cf0b7743a7054ff0 |
| batch53-fourth-frame-source-envelope.freeze.json | 13033 / 259 / 0 | 600c5f51f100c48ae169c4239f2bb74bfd07b9f2b8240b50d2fa155cfeb07ab8 | bea8e0d6df743ccccb6c285fc5743ea0c26ba3ee |

I freshly fetched each immutable Git blob, computed its UTF-8 byte count, LF/CR counts, SHA256 and Git blob identity, and personally read every line: main 1–130 / 131–255; author source 1–165 / 166–324; freeze 1–130 / 131–259. All 838 lines were displayed without truncation. A full byte fetch was not treated as a full mathematical reading until those complete displays were read.

My additional fresh bounded readings were PM 429–557; RV 1–135; ET 80–110 and 145–199; and TF 9–125. The ET adoption used the complete ET9–10 statements and the ET15 generic norm-conversion counterexamples within those ranges; the first line of ET11 at the end of the first display was not treated as a complete additional theorem. I do not claim a new full 857-LF PM, 396-LF RV, 199-LF ET or 155-LF TF reading in this task.

I reuse my own earlier complete final SE50, BU51 and TF52 five-piece readings, and my own prior complete PM/RV readings at the unchanged identities recorded in the companion source. The old complete SE/BU/TF reviews remain separate one-vote reviews. Root's and the coauthors' reported reads are records I read, not acts I inherit.

The executor was already disconnected before this FF review. All fresh body access therefore used immutable Git blobs, and all new metadata work used pure V8 text/JSON/UTF-8/hash operations. No offline executor retry or scratch-file read/write is claimed. By the parent's express authorization, the two new FF review artifacts are stored through an unreferenced tree under the own-unit recovery directory's reviews/ subdirectory. This is their first creation, not reconstruction of an alleged old review. Parent alone controls any commit, branch or ref.

## 2. FF1–FF3: unchanged source, effective block and signed inputs

The original finite zero-field ferromagnet, full nonnegative \(w\), observer set \(I\), prescribed \(q\), \(F_i=E_0X_w\sigma_i\), and \(V\) remain fixed. Every auxiliary \(X_b\) uses deterministic \(0\le b\le w\) in that same experiment. There is no adaptation condition against \(F_b\) and no recalibration of rates or normalization.

The active block is \(I_*=\{q_i>0,F_i>0\}\). The covariance \(A\), \(\rho\), and both pure operators in FF2 are on that block. Source-free positive-coupling components factor from each \(X_b\); hence all omitted one-source tensor slots vanish. A pure covariance or pure cumulant on a source-free component need not vanish, and the manuscript does not use it in the active operator. Arbitrarily large source-free rates therefore do not enter this \(\rho\). The full physical records are still retained.

At arbitrary finite mixed fields, the inherited covariance bound is entrywise nonnegativity and domination by the zero-field covariance. For a signed vector \(v\), testing absolute components gives
\(v^{\mathsf T}C_hv\le |v|^{\mathsf T}A|v|\le\rho|v|^2\);
genuine covariance PSD gives the other inequality. This proves \(0\preceq C_h\preceq\rho I\) without the stronger and unused statement \(C_h\preceq A\).

BU11 controls the normalized columns into the full matrix HS norm. Multiplying its input coordinates by the root variances \(v_i(h)\le1\) gives
\(\|\mathsf H_h\|_{\ell^2\to\mathrm{HS}(I_*^2)}\le M=c\rho^{3/2}\).
All inputs may be signed. FF's new \(\mathsf Q\) estimate uses a single common field across its columns. It does not extend BU's varying-field third frame to a varying-field fourth frame.

Repeated physical indices are retained as labelled occurrences throughout. None of the operator or differentiation arguments removes diagonal tensor entries.

## 3. FF4–FF7: adapted score and Hilbert-valued derivative

For each fixed offset \(h^0\), \(m(z)=E_{h^0+\sqrt qz}s\) is a bounded smooth drift with globally bounded derivatives in this fixed finite model, and \(Dm=C\) has norm at most \(\rho\). Additive noise reduces pathwise differentiability in the initial point to the ordinary integral equation. Its derivative flow satisfies
\[
 \dot J_u=C(Z_u)J_u,\qquad \|J_u\|\le e^{\rho u}.
\]
The bound requires no commutation of matrices at distinct times.

The score
\[
 \xi_\tau=\tau^{-1}\int_0^\tau J_u^{\mathsf T}dB_u
\]
is adapted and centered. For every fixed signed direction \(v\), Ito isometry gives
\[
 E\langle\xi_\tau,v\rangle^2
 =\tau^{-2}\int_0^\tau E|J_uv|^2du
 \le K_\rho(\tau)\tau^{-2}|v|^2.
\]
Thus FF5 is an operator covariance bound, not a trace estimate.

For the fixed output Hilbert space, apply Ito's product rule to each coordinate of \(P_{\tau-u}f(Z_u)\) and to the scalar martingale \(\int_0^u\langle J_rv,dB_r\rangle\). The initial scalar martingale is zero. The expected product equals
\(\int_0^\tau E[D P_{\tau-u}f(Z_u)J_uv]du\).
At each \(u\), differentiating \(P_uP_{\tau-u}f=P_\tau f\) through the flow gives \(D P_\tau f(z)v\). Division by \(\tau\) proves FF6. This directly verifies the required finite score identity; no unproved inverse-Jacobian or future-dependent stochastic integrand is used.

To check the HS step, center \(f\) and fix one scalar output coordinate \(g\). For each unit input vector \(v\),
\[
 |\langle E[g\xi_\tau],v\rangle|^2
 \le E g^2\, E\langle\xi_\tau,v\rangle^2
 \le K_\rho(\tau)\tau^{-2}E g^2 .
\]
Taking the supremum over \(v\) gives the Euclidean norm of that coordinate's gradient, without a sum over input coordinates. Summing over an orthonormal output basis then gives precisely
\[
 \|D P_\tau f\|_{\rm HS}^2
 \le K_\rho(\tau)\tau^{-2}E\|f-P_\tau f\|^2
 \le K_\rho(\tau)\tau^{-2}\|f\|_\infty^2 .
\]
No input- or output-dimension multiplier was lost. Finite bounded derivatives justify the flow differentiation, backward semigroup, square integrability and product rule. FF4–FF7, including the unnumbered proof, are correct.

Offset fields and arbitrary initial points serve only this pointwise analytic estimate. At \(h^0=0,z=0\), the constant \(|s(\sigma)|^2=\sum_iq_i\) identifies the diffusion with the original actual observation law. Subsequent energies do not use the auxiliary starting laws.

## 4. FF8–FF10: exact third drift, Duhamel and the fourth frame

Fix \(v\) throughout and let \(H_v=\kappa_3(v\cdot s,s,s)\). Old PM26, freshly read with its occurrence-labelled splits, gives
\[
 L H_v=-C H_v-H_v C-\mathsf H_h(Cv).
\]
The three singleton/pair splits and their complements each contribute once. In particular, the last term is the pointwise contraction of the first observation slot; \(Cv\) is not differentiated as a new random observable.

A separate hand check follows from
\(\Delta\log Z=\sum_iq_i-|m|^2\). Three differentiations of the square give one \(m\)-times-fourth-derivative term, canceled by \(m\cdot\nabla H_v\), and the three covariance-times-third terms above. This confirms the signs and that no naked fifth-order trace remains. It remains valid for repeated slots and signed \(v\).

The old frame gives \(\|H_v\|_\infty\le M\|v\|\), and the three terms give
\(\|L H_v\|_\infty\le3\rho M\|v\|\).
Dynkin's identity is
\[
 H_v=P_\tau H_v-\int_0^\tau P_u L H_v\,du .
\]
Applying FF7 after differentiating, and using \(K_\rho(u)\le u e^{2\rho u}\), yields
\[
 \|D H_v\|_{\rm HS}
 \le M e^{\rho\tau}
       \big(\tau^{-1/2}+6\rho\sqrt{\tau}\big)\|v\|.
\]
The integral estimate is \(\int_0^\tau u^{-1/2}du=2\sqrt{\tau}\). Its integrability and the fixed finite model's bounded cumulant derivatives justify the differentiated integral.

The derivative's extra slot is an ordered observer slot, so \(D H_v=\mathsf Q_hv\) in the full HS cube. At \(\rho>0\), the chosen analytic smoothing time \(\tau=(6\rho)^{-1}\) gives
\[
 \|\mathsf Q_hv\|_{\rm HS}
 \le 2\sqrt6\,e^{1/6}c\rho^2\|v\|
 <6c\rho^2\|v\|.
\]
The elementary bounds \(e^{1/6}\le6/5\) and \(\sqrt6<5/2\) suffice for the last comparison. This \(\tau\) is unrelated to the actual observation time \(t\). At \(\rho=0\), positive rates on the active block would give a positive diagonal of \(A\), so the block is empty and the operators vanish.

FF3 is therefore paid with the stated constant and scope. ET15's holomorphic examples do not satisfy the extra Ising drift relation used here; FF does not perform the generic operator-to-HS conversion that those examples exclude. The old third drift and the standard semigroup technique are correctly credited separately from this combination.

## 5. FF11–FF13: the same-law source fluctuation

For each deterministic \(b\) in the fixed cube, field differentiation under the original posterior gives
\[
 \nabla r_b=\Theta_b,\qquad \nabla\Theta_b=U_b.
\]
Actual spin-flip symmetry makes \(\Theta_b\) odd and the actual field law even, hence \(E\Theta_b=0\). It does not assert \(E r_b=0\); the latter is explicitly centered.

TF's variance proof depends on the original drift and covariance cap, and applies to these bounded functions without a new adaptation inequality for \(b\). Summing its scalar variance estimate over coordinates, twice, gives
\[
 E\|r_b-\bar r_b\|^2
 \le K_\rho E\|\Theta_b\|^2
 \le K_\rho^2 E_{4,b}.
\]
Both expectations use the same actual law from zero and the same \(q\).

Apply the common-field operator bound pointwise to the possibly signed input \(r_b-\bar r_b\), then actual-law Cauchy–Schwarz:
\[
 2E|\langle U_b,\mathsf Q_h(r_b-\bar r_b)\rangle|
 \le12c\rho^2\sqrt{E_{4,b}}\,
              \sqrt{E\|r_b-\bar r_b\|^2}
 \le12c\rho^2K_\rho E_{4,b}.
\]
The operator, its input and \(U_b\) can be correlated; no independence is needed. This pays the expectation of the absolute value at one common field. It does not pay a sum of operators evaluated at different reveal times.

## 6. FF14–FF16: deterministic mean source and original initial energy

For every finite model the coefficient cube is compact. The maxima defining \(\mathfrak F_4\) and \(\mathfrak F_5\) are over deterministic \(b\) after taking each full actual expectation. They are not expectations of a samplewise maximizing source.

At zero field the old negative fourth kernel, including repeated labels, is nonnegative entrywise after sign reversal. Linearity in the physical source gives
\(0\le-\kappa_4(X_b,s,s,s)\le-\kappa_4(X_w,s,s,s)\)
entrywise for \(0\le b\le w\). Squaring and summing proves FF15, with equality attained at \(b=w\). This comparison is used only at zero field, so it does not conflict with the actual positive-time source-order obstruction.

For fixed deterministic \(b,t\), association at all mixed fields and the original covariance cap give
\[
 0\le d_i=q_iE\operatorname{Cov}_{h(t)}(X_b,\sigma_i)
 \le q_iF_i\le\alpha w_i .
\]
Here \(F_i\) is the original full-\(w\) quantity. Outside \(I_*\), either the rate is zero or the physical source covariance is zero by component factorization. A zero rate alone does not force a physical-spin covariance to vanish. The final manuscript's explicit disjunction is correct.

When \(\alpha>0\), \(d/\alpha\) belongs to the original deterministic cube. Since
\(\mathsf Q_h\bar r_b=\kappa_{4,h}(X_d,s,s,s)\), linearity and the envelope definition give
\[
 E\|\mathsf Q_h\bar r_b\|^2\le\alpha^2\mathfrak F_4,\qquad
 2|E\langle U_b,\mathsf Q_h\bar r_b\rangle|
 \le2\alpha\sqrt{E_{4,b}\mathfrak F_4}
 \le2\alpha\mathfrak F_4 .
\]
There is exactly one factor \(\sqrt{q_i}\) converting the mean observer coefficient to a physical source coefficient, hence the stated \(q_iE\operatorname{Cov}\). Although \(d(t,b)\) varies deterministically with \(t\), it is used only for a pointwise-in-time bound and is never differentiated. Each energy identity still concerns one fixed \(b\).

## 7. FF17–FF19: generator balance, Dini derivative and integrated coefficient

The old PM28 identity applies to the fixed \(X_b\) in this unchanged experiment. Its covariance-slot contraction is nonpositive because \(C_h\) is a genuine PSD covariance. The three pair placements carry the factor six in TF4. Paying those placements, FF13's centered source leg and FF16's mean source leg gives exactly
\[
 E'_{4,b}\le E_{5,b}
 +(b_\rho+12c\rho^2K_\rho)E_{4,b}
 +2\alpha\mathfrak F_4,\qquad
 b_\rho=6c\rho^{3/2}\sqrt{K_\rho}.
\]
There is no assumption of PSD for a deleted matrix and no sign assigned to a positive-time source-leg product. The fifth square remains positive.

Joint continuity of \(f(b,t)=E_{4,b}(t)\) and \(\partial_t f(b,t)\) follows from linear dependence of cumulants on \(b\), compactness, bounded finite cumulants and generators, and the common Brownian coupling. It gives a continuous locally Lipschitz maximum. To check the Dini step, choose a maximizing \(b_n\) at \(t+h_n\). Compactness supplies a subsequence with limit \(b_*\), and continuity makes \(b_*\) a maximizer at \(t\). The difference quotient of the maximum is at most the average of \(\partial_u f(b_n,u)\) on \([t,t+h_n]\); joint continuity identifies its limit with \(\partial_t f(b_*,t)\). No derivative of \(b_n\) or of a moving maximizer is taken.

This proves
\[
 D^+\mathfrak F_4
 \le\mathfrak F_5+
     (b_\rho+12c\rho^2K_\rho+2\alpha)\mathfrak F_4 .
\]
The maxima of the fifth energies are also finite and continuous on finite time intervals. The explicit primitive has the right coefficient:
\[
 \frac d{dt}\{3c(e^{2\rho t}-1-2\rho t)\}
 =6c\rho(e^{2\rho t}-1)=12c\rho^2K_\rho(t).
\]
TF's \(\Psi_\rho\) differentiates to \(b_\rho\). Thus the given \(\Lambda_{\alpha,\rho}\), the almost-everywhere derivative bound for the locally Lipschitz envelope, and the integrating factor give FF19 exactly, retaining the full weighted integral of \(\mathfrak F_5\).

At \(t=0\), the variance constants have their continuous values and all assertions have the finite right-derivative interpretation. If \(\alpha=0\), adaptation implies an empty active block; \(\rho=0\) or an empty block also makes the displayed source energies zero. Zero rates, zero source and \(V=0\) require no division. Only when \(V>0\) is the whole inequality divided by the same original \(6V\).

## 8. Source identities, authorship and actual read failures

The author's source has seven current path/hash occurrences over seven targets. The freeze has fourteen occurrences over thirteen targets, and all seven source pointers reproduce the corresponding author-source objects. I checked every applicable byte/LF/CR/SHA256/blob field against either my fresh immutable-byte results or the explicitly time-scoped personal pre-disconnection audit. There are no identity mismatches.

Five targets use the latter evidence only: BU main, BU independent review, BU independent-review source, SE main, and the local 998-byte repository-root AGENTS.md. Their supporting audit was my own exact check at 2026-10-09T14:30:36.626499+00:00, not an inherited root assertion or a new filesystem probe. In this task, fresh BU-main and SE-main fetch_blob requests returned GitHub 404 Not Found. Both errors are preserved in the companion source. They do not establish changed local bytes or erase the earlier complete personal readings. No unsupported server-recovery claim is made for those five targets.

The two earlier 255-LF author versions are unpathed historical identities, not current bindings. The zero-rate clarification and the original-observer clarification happened before the frozen main. The broad author routing search that truncated remains a routing-only event. The final source's earlier unfrozen/pending statements are preserved as historical statuses followed by the explicit root freeze. Root and both named contributors are authors and contribute zero independent FF votes.

The actual coauthor path is /root/complex_strip_author/same_component_moment_check41. I am a nonauthor. The already completed ancestor reviews remain one vote each; this review adds only the FF vote after final delivery. No new external primary fetch or high-order sign theorem was used. The finite stochastic step is proved directly, and the inherited DSS/zero-field-sign lineage remains the old identified one.

Earlier executor-disconnection, natural-38 recovery-draft, metadata-output and actual-publication failures remain separate histories; this FF review does not clear or reassign them. The two FF 404 reads are genuine new failures. No mathematical program, simulation, enumeration, symbolic/numerical checker or old test was run, and AGENTS2's body was not read.

## 9. Disposition and remaining original problem

No required correction to the frozen FF main, author source or freeze was found. The full common-field fourth frame, current-energy source fluctuation payment, deterministic mean-source envelope and finite-time integrated inequality pass the complete hand review.

The integral of \(\mathfrak F_5\) is still unpaid. The initial SE sixth-energy and curvature estimates cannot remove it or give a uniform positive-time Taylor remainder. FF does not prove a relative bound by \(T_0(w)\), a different-field fourth frame, complete-observation or infinite-volume passage, original-scale non-Gaussian amplitude, full lattice scaling limit or conformal invariance. Natural38 excludes FF53 and all development54 work. No development54 version was read or used here.

The companion batch53-independent-review-source.json records the exact inputs, personal ranges, reused evidence, failures and the immutable-artifact delivery method. The final vote is one complete nonauthor FF PASS only after both new artifact bodies have been fully personally read in their final versions and their external identities reported. No source self hash is embedded; no local-file creation or remote commit/ref update is implied by this unreferenced-tree handoff.
