# Native initial cost and genuine retained-profile information: adoption audit

Ising 3.3.3, batch 49, 2026-10-08 UTC. Coordinator: root. Both complete author manuscripts and both complete nonauthor reviews have been read back. The research contributions are evaluated by their actual laws and quantified statements; another unit's equal status is not a proof input. The original full conformal-limit problem remains open.

## 1. Exact review and contribution boundary

The complete NI author is 19,634 bytes / 258 LF, SHA256 9d8542695cc9831cc29c2fef4255d1bc0c412ec50f0ae0e7bf2180b21217101e, blob e3f4fca7e240278f89d90e18031dabbbbebff26f. The complete independent NI review is 23,928 bytes / 243 LF, SHA256 6b120ff101b2bea6cbd5aec325e42c75619af589a5707f4d63505345ce92290b, blob 5070be6b7026ba67286fafd9b714d5312e031e7c. Root supplied the normalized-DSS/total-covariance seed; old-unit authored the full proof. The new reviewer did not participate in its derivation. Root's readback is a coordinating reconstruction and is not counted as an independent review of root's own seed.

The complete RP author is 36,414 bytes / 558 LF, SHA256 2f0604d093f86114e962b06eb7d7f20fdaaff30e2bea7918876920442b5f7929, blob 490207d1849086f50e55cef649216a51f28a1294. The complete independent RP review is 37,418 bytes / 323 LF, SHA256 5cafcae2f254f76d509d5d042e9e0b9d667d9219e8ce9ab3026cb51c995f65fd, blob b7099f9d184237f26460c4c096b818bffcb9625b. Root transferred the preceding current/mixing unfinished sketch; the retained-profile continuation completed the proof. The reviewer did not supply the sketch, draft or corrections. Its prior independent NI review is a separate role.

Root read both entire manuscripts, both entire reviews, all four complete source ledgers, and the new NR scope note. The publication archive retains their exact original texts and source-specific reading scopes. NI and RP need no mathematical correction. Adoption adds navigation/scope paragraphs and repairs three RP-review navigation targets; the assumptions, proof text and displays remain unchanged.

## 2. NI: the weighted initial-magnetization cost is controlled

For a finite admissible local observation \(O\), let \(m_i=E[\sigma_i\mid O]\), \(r_i=Em_i^2\), and \(R_{ij}=Em_im_j\). Admissibility means that conditional spins have the same pair couplings with real single-site fields and common signed hard pins, while the original spin marginal stays zero-field. Normalized DSS at an unpinned site gives
\[
0\le\operatorname{Cov}_O(\sigma_i,\sigma_j)
\le G_{ij}(1-m_i^2).
\]
Pinned branches have zero conditional covariance. Total covariance then proves
\[
G_{ij}\max(r_i,r_j)\le R_{ij}\le G_{ij}.
\tag{NRP1}
\]
This is entrywise. No inverse covariance matrix or positive semidefinite comparison is inferred.

For a positive source \(w\), \(F_i=(Gw)_i\), \(V=wGw\), \(d_i=F_i/\sqrt V\), the positive sum of NRP1 gives
\[
\sum_iw_iF_i r_i\le E|E[X_w\mid O]|^2.
\]
If \(F_i\le\lambda\) and \(\pi_i\le\alpha w_i/\lambda\), it follows that
\[
\sum_i\pi_i d_i^2r_i
\le\frac{\alpha}{V}E|E[X_w\mid O]|^2.
\tag{NRP2}
\]
This is the weighted budget needed by the original channel telescope. It is not a claim that every site magnetization or the unweighted sum is small.

For a spin-Lipschitz target with nonnegative coordinate envelope \(b\), normalized pinning bounds the binary half jump by \(A_i=(Gb)_i\). After the same initial record, the exact scalar erasure/Gaussian replacement obeys \(-\pi_i s_i\le\pi_i(1-m_i^2)-M(s_i,m_i)\le\pi_i m_i^2\). Revealing other independent channels adds at most \(2\beta_i\) to the expected squared conditional magnetization, where \(\beta_i=\sum_{j\ne i}\pi_jG_{ij}^2\), in the declared \(\pi_i\le1/2\) range. Orthogonal increments give NI's full conditional-energy difference. The common initial projection cancels even if the nonlinear target has nonzero mean.

For the exact native record \(H=(C,\sigma_S)\), the original sourced current geometry is independent of the original spin field, and \(S\) is its first-current odd component with all physical marks retained. The previously proved NP/NPR full-posterior inequality gives
\[
\frac{E|E[X_w\mid H]|^2}{V}
\le\theta_R:=2\delta_R-\delta_R^2.
\]
Consequently NRP2 becomes \(\sum_i\pi_i d_i^2r_i^{native}\le\alpha\theta_R\). For a Lipschitz function of the declared signed finite target vector, with Euclidean envelope constant \(B\), the new increment comparison is
\[
-B^2\sum_i\pi_i s_i d_i^2
\le J_E(H)-J_G(H)
\le B^2\alpha\theta_R+2B^2\sum_i\pi_i d_i^2\beta_i.
\tag{NRP3}
\]
For the actual Gaussian source and \(0<\alpha\le1\), the same-SQ upper error is \(B^2\alpha\theta_R+CB^2\alpha^2\sqrt{1+\log R}/R\). The all-real weaker budget is also retained in NI. If the comparison is divided by \(\alpha_R^3\), one must separately require \(\theta_R/\alpha_R^2\to0\) and \(\alpha_RR/\sqrt{1+\log R}\to\infty\); plain \(\delta_R\to0\) does not supply those moving-strength conditions.

All limits keep one actual infinite native geometry fixed, approximate its pins by finite windows, and use true finite free spin boxes followed by source/pin/observation limits. No new finite-current sample is substituted for that geometry during spin approximation. The conclusion closes the weighted initial-cost issue in the fixed PI section 10 source. It does not bound the gain from adding \(H\) to a complete Gaussian record or prove native-coordinate deletion recovery.

## 3. RP: spatial profiles and exact finite records after the original pruning

RP uses one original Gaussian source, covariance and Binder defect. Its fixed observation profile \(r=r_0\mathbf1_\Omega\) has bounded Lipschitz \(r_0\) and finitely many fixed affine boundary planes. A fixed macroscopic strip is allowed. The profile measure \(r\mu_R\) need not have mass one, and target profiles may be signed or supported outside the observation region.

The endpoint kernel has \(\mu_R(k_R>t)\le Ct^{-2}\), including coincident sites. Layer cake gives \(\int_E k_R\,d\mu_R\le C\sqrt{\mu_R(E)}\). A lattice translation of size \(uR\) changes the hard profile only in finitely many slabs of Gaussian mass \(O(u)\), including the one-lattice-spacing correction and arbitrary plane normals. This proves the one-half Hölder bound for the weighted convolution. No uniform strong square norm is substituted for the actual logarithmic endpoint.

On \(L^2(r\mu_R)\), the covariance operator is positive self-adjoint with spectrum in \([0,L]\). For each fixed upper strength \(M\), RP's explicit geometric polynomial approximates \((1+\alpha t)^{-1}\) uniformly for \(0<\alpha\le M\). Its finite iterates have the preceding spatial modulus. Fixed smooth compact functions therefore approximate the regression coefficients uniformly. Weighted Gram dependencies vanish at every active lattice point and can be removed exactly. The coefficient normalization is \(\sqrt\alpha\sqrt{W\lambda/V}\), and fixed added noise costs \(O(\epsilon^2\alpha/c_J)\).

For a positive compact strength interval, the exact two-output degradation comes from a stronger **bulk** original channel of strength \(4L\alpha\). Its top map is multiplication by \(\sqrt r/(2\sqrt L)\); its target rows involve only the positive bulk source. This avoids division by a zero profile. Choosing the finite target-noise scale makes the full map a contraction, with independent Gaussian complement. Its output is the actual profile record and an independently noised original target vector.

The already adopted FA theorem gives complete-output TV on that bounded strong interval. LP's bounded-frequency deconvolution and finite Fejér approximation give a uniform weak latent-posterior comparison. Common versions under the average of the two output laws suffice; no unjustified absolute continuity at large strength is needed. Gaussian regression, the finite spatial approximation, and a nonlinear Lipschitz trial then control the full-to-finite Gaussian energy.

For the original erasure record, its centered conditional noise has exactly the same finite covariance. On each positive compact strength interval its maximal jump tends to zero uniformly in the spins, giving the same finite joint signal/noise limits. CP's fixed-noise energy continuity, a finite BL net and the exact LG full-energy comparison transfer the result. A separate direct \(\alpha LB_0\) posterior-energy bound covers all smaller strengths. These arguments prove RP8 for every fixed \(M<\infty\), with scale, then noise, then test count.

The retained record uses the original rational flag probabilities and the original one-pass threshold \(Q_i(B)\le1/2\). If \(\alpha L\le1/4\), its row margin stays at least \(1/4\). The independent original mask is sampled once; retained flags are generally dependent. The full-to-retained target loss is controlled by the pin/reveal estimate. More specifically, the full and retained smooth coordinates have the exact deleted difference, with
\[
E|Z_E(h)-Z_T(h)|^2
\le C\alpha L^2\frac{\sqrt{1+\log R}}R\|h\|_\infty^2.
\tag{NRP4}
\]
The estimate uses the individual row variance and its own flag independence, not a union bound over all row maxima.

After fixed \(\epsilon\)-Gaussian noise, a coupled coordinate discrepancy changes the joint target/record law in TV by at most \(C\epsilon^{-1}E|Z_E-Z_T|\). The variational identity
\[
E|E[F(A)\mid Z]|^2
=\sup_{|g|\le1}E[2F(A)g(Z)-g(Z)^2]
\]
turns that TV estimate into an energy error uniform over bounded measurable \(F\). Composing with RP8 proves RP11 for the actual retained finite records. Independent noise is adjoined to full sigma-fields whenever needed, so every claimed projection comparison is a genuine coarsening.

At fixed source scale the original selected mask is finite almost surely. Restricted masks and their row rules eventually agree with the full mask outcome by outcome. The retained windows need not be nested, and RP uses this eventual agreement and countably chosen spin-conditional versions, not a false retained-window martingale. For selected compatible joint subsequential limits, the finite coordinates are measurable from the actual retained record; CP12--14 then identify its posterior energy with that given by the countable limiting record.

## 4. Fixed peer intersection and open research

Peer PI3--5 and NPR4--5 already supplied the scalar nonlinear and signed-vector pin interfaces used upstream. NP/NPR supplied the exact native full-posterior upper bound. NI adds the weighted initial-magnetization estimate and its conditional two-channel use. The separate newly read peer NR theorem at b73bc3004c8e0a60993e2b051d47f9f0af5c899e concerns reserve/contact current exploration. It does not contain the new NRP1--NRP3 spin-posterior formulas in those two completely read NR files. This scoped comparison is documented in the adjacent NR note; no exhaustive priority claim is made.

RP is a spatial and retained-record extension of the explicitly credited FA/LP/LG/SA/LC/CR/BL chain. It does not prove the original microscopic-plane assertion. In that plane's own covariance calibration, the necessary bulk profile height is at least \(c\sqrt R\): its plane covariance scale is at most \(CR\), whereas the SQ bulk scale is at least \(cR^{3/2}\). The bounded fixed profile hypothesis fails. A sparse record in a separating strip also does not inherit the domain Markov property of complete boundary spins.

Thus the complete-boundary-to-sparse recovery, the microscopic separating-plane interface, positive actual Binder amplitude, fixed pure-power all-real-mesh field with all Schwartz moments, and full special conformal covariance remain open. The later WF/UE/current candidates are separate research objects and are not silently adopted by this batch.

The batch includes the actual verified publication receipt for batch 48. Its own new tree and commit will be built on a fresh main, with only this unit's declared leaves changed and complete tree/parent/ref readbacks recorded. No other unit's file is a mutation target.
