# Independent nonauthor review of the spin-operator certificate ceiling
Publication navigation: [batch report](../../../../../all-strength-even-continuation/own106-107-intake/sources/output/continuation-spin-operator-and-pin-response-2026-10-09.md) · [reviewed main](spin-operator-ceiling-for-direct-allocation-certificates.md) · exact frozen originals. The nonauthor review discloses prefreeze synopsis exposure without proof contribution; historical freeze statements below retain their original scope. The reviewed mathematical body is unchanged.


Unit: Ising 3.3.3. Reviewer: retained_profile_continuation. Author under review: review_native_initial_cost (NI). Decision: **PASS, no required mathematical or scope revision** of the exact frozen SOC1–14 manuscript and its unnumbered arguments. The original problem remains open.

**Prefreeze exposure and role disclosure.** Before the author freeze, approximately 03:57 UTC on 2026-10-09 (a session-history estimate, not an independently clocked receipt), NI sent me a substantive synopsis: the actual source/spin covariance block gives \(cc^T/C\preceq K_0\), hence \(A\le s_*\rho\); the PS23 time condition then caps the exact linear odd projection by \(s_*/36=O(R^{-1})\). I supplied no construction, feedback, correction or repair. I first retrieved the complete frozen manuscript and its complete metadata at **04:01:20 UTC**, after the author's 03:59:55 UTC full readback. This is a nonauthor reconstruction with disclosed prior synopsis exposure, not a claim that no proof was seen before freeze. Root's original contrary assumption was explicitly corrected before this review was finalized.

I am an earlier author of QNB/QAB, which PS credits as ancestors. NI independently reviewed those earlier manuscripts. Those roles do not make either of us an independent reviewer of our own ancestors or add a second review vote to them. My other historical own-unit authorship/review roles are not premises of SOC. Root provided the present task and navigation, not SOC proof steps. The review below reconstructs the exact new manuscript rather than treating an earlier PASS, the synopsis, or PS's full-posterior theorem as a substitute for the proof.

The author main is blob \(\mathtt{0fcdc6b20bf5dacad42dfcc46b778b000330d9b2}\), 10,248 UTF-8 bytes, 147 LF, SHA-256 \(\mathtt{57eea3819d57ad546c460e993551fc3a26049edaa539e17c527ccc230a045375}\). Its companion is blob \(\mathtt{b06186bf89841e6e29a85038e04fa9f3e9454a5f}\), 11,224 bytes, 169 LF. Both complete texts were read and independently hashed. Eight directly relevant source manuscripts/reviews, 1,797 LF in total, were freshly read in full at fixed commit \(\mathtt{b9057f247df0f5710b1020c1c8bf2b73db043c0a}\). Their exact identities and roles are in the companion review metadata.

## 1. The actual covariance block pays the source factor

Let \(Z_i=\sqrt{a_i}\sigma_{x_i}\). Zero field gives \(EX=EZ_i=0\), and the actual covariance matrix of \((X,Z)\) is
\[
 \begin{pmatrix} C&c^T\\c&K_a\end{pmatrix},\qquad
 c_i=\sqrt{a_i}F_i,\qquad K_a=D_{\sqrt a}GD_{\sqrt a}.
 \tag{RSOC1}
\]
Its positivity and \(C>0\) imply \(K_a-cc^T/C\succeq0\): equivalently expand \(\operatorname{Var}(v\cdot Z-(v\cdot c)X/C)\). This does not require an inverse for \(G\) or positivity of individual off-diagonal entries. If \(c\ne0\), evaluate the inequality at \(c/\|c\|\):
\[
 \sum_i a_i s_i=\|c\|^2/C\le\|K_a\|=\rho_a,\qquad
 A_a=\sum_i a_i s_i^2\le s_I\sum_i a_i s_i\le s_I\rho_a.
 \tag{RSOC2}
\]
If \(c=0\) all displayed source terms are zero; an empty observation set is handled likewise. This proves SOC1–3, retaining physical repetitions and singular matrices. The Schur complement is scalar in the source coordinate, so no unproved inverse-covariance comparison is hidden here.

The distinction from CB is real. CB's earlier \(A_a\le s_I\sqrt{\operatorname{Tr}K_a^2}\) follows by a two-replica Cauchy–Schwarz argument. RSOC2 uses the same original source but its actual one-replica covariance block; \(\rho_a\le\sqrt{\operatorname{Tr}K_a^2}\), and the improved quantity is exactly the one restricting PS23 time. The proof does not assert any posterior spin covariance domination or require a pathwise external-field inequality.

## 2. The odd source and the linear projection use the right law

The two original independent replicas define \(q_x=\sigma_x\tau_x\) and \(d=E[XX'/C\mid q]\). Conditional expectation and independence give
\[
 Ed=0,\quad E(dq_{x_i})=F_i^2/C=s_i,\quad
 E(q_{x_i}q_{x_j})=G_{ij}^2.
 \tag{RSOC3}
\]
No source marks have been resampled, no graph has been deleted, and \(C\) is the original variance. Separate copy labels at the same site have the same latent bit but separate independent noises. Accordingly the direct experiment \(Y_i=\sqrt{a_i}q_{x_i}+N_i\) has covariance
\[
 I+M_a,\qquad M_a=D_{\sqrt a}G^{\circ2}D_{\sqrt a},
 \qquad \operatorname{Cov}(d,Y)_i=\sqrt{a_i}s_i.
 \tag{RSOC4}
\]
The identity matrix is the covariance of the independent copied noises even when physical sites coincide. \(M_a\) is positive semidefinite because it is a covariance of the actual overlap vector. Its inverse after addition of \(I\) therefore exists. Orthogonal projection onto the finite raw linear span gives exactly
\[
 L_a=v^T(I+M_a)^{-1}v\le\|v\|^2=A_a\le s_I\rho_a.
 \tag{RSOC5}
\]
This reconstructs SOC4–6 independently of an inequality for the full posterior. In particular the conditional expectation onto the complete output sigma-field has squared norm **at least** \(L_a\). SOC never reverses that direction.

I also checked the stated deficit certificate against GA1–9 and its complete review. With \(m=E[X^2/C\mid q]\), put the increasing/decreasing allocation densities \(f=m+d\), \(g=m-d\). They have the same original normalization. The existing actual allocation-FKG interface gives
\(\delta_t=1-E(f_tg_t)=E d_t^2-\operatorname{Var}m_t\le\delta\).
This is an inherited theorem about the actual allocation law, not a claim that \(q\) is a family of independent spins or a pair-Ising model in an external field. Hence any genuine nonnegative even-variance upper bound \(U_a\) gives \(\delta\ge L_a-U_a\); together with \(\delta\ge0\), the proposed certificate is \([L_a-U_a]_+\). Its ceiling by \(L_a\) is elementary. A weaker nonnegative linear lower bound yields a still smaller certificate. SOC7 concerns this proof route only.

## 3. The PS23 applicability window cannot evade the ceiling

Under \(a_i=tu_i^2\), the spin matrix is \(tK_0\), so RSOC2–5 yield \(L_{tu^2}\le tA\le t s_I\rho\). PS23's actual hypotheses include both \(36t\max_i u_i^2\le1/2\) and \(x=(36t\rho)^2<1\). SOC uses the second as a necessary condition, without claiming it suffices for PS23. If \(\rho>0\), then \(t\rho<1/36\), and
\[
 L_{tu^2}\le s_I/36.
 \tag{RSOC6}
\]
If \(\rho=0\), the diagonal \(K_{0,ii}=u_i^2\) forces all \(u_i=0\), and the projection vanishes. If \(s_I=0\), the non-strict displayed bound is correct. Thus SOC8 includes every permitted profile and time; it does not optimize, differentiate, or remove the trace-dependent exponential in PS23. Even a family with \(\rho/\sqrt{\Xi}\to0\) remains subject to this bound. PS23 itself is a full even-posterior bound, but the obstruction here is the separate smallness of the available linear odd signal.

## 4. The exact strong/weak direct-channel comparison

SOC9 reproduces PS3's exact constant
\(c_0=6^{-1/(1-r_0)}\), with \(0\le r_i^+\le r_0<1\) and \(r_i^-\le c_0r_i^+\). This exponent is essential; it is not \(6^{-1}/(1-r_0)\).

For a balanced bit \(\varepsilon\) with \(Y=\sqrt r\,\varepsilon+N\), Bayes gives \(E[\varepsilon\mid Y]=\tanh(\sqrt rY)\). The actual scalar output is precisely the balanced reference mixture. Projection onto all functions of \(Y\) dominates projection onto \(Y\) alone, so
\[
 b(r)=E\{E[\varepsilon\mid Y]^2\}
 \ge \frac{\operatorname{Cov}(\varepsilon,Y)^2}{\operatorname{Var}Y}
 =\frac r{1+r}.
 \tag{RSOC7}
\]
At \(r=0\) this is \(0\ge0\). In the direct-channel version of PS, \(e_i=b(r_i^+)\). Thus
\(e_i\ge r_i^+/(1+r_0)\ge r_i^-/[c_0(1+r_0)]\).
If \(e_i=0\), then \(r_i^+=r_i^-=0\); no division at a zero coordinate is needed.

Writing \(z_i=\sqrt{r_i^-/e_i}\) on nonzero coordinates and zero otherwise gives the exact identity \(K_{r^-}=D_zK_eD_z\). Hence
\[
 \rho_{r^-}\le\|D_z\|^2\|K_e\|
 \le c_0(1+r_0)\kappa,\qquad
 L_{r^-}\le s_I c_0(1+r_0)\kappa\le s_I/3.
 \tag{RSOC8}
\]
The final coarse constant uses \(c_0\le1/6\), \(1+r_0\le2\), and \(\kappa<1\). All zero cases and the stated strictness qualifications hold. This is an operator norm estimate for a diagonal congruence; the proof never asserts \(D_zK_eD_z\preceq cK_e\), which would generally be unjustified. The bound is independent of the determinant trace cost \(J\), while applying the PS6 even upper bound still requires all of PS6's hypotheses.

The physical quotient's local reliability is \(b(r)^2\), not \(b(r)\), and its observable is not this raw direct-Gaussian \(Y\). Thus neither the linear-projection formula for these coordinates nor the domination of \(r_i^-\) by \(e_i\) is transferred to that quotient. SOC10–13 preserve this important experimental boundary.

## 5. The original full Gaussian source pays the \(R^{-1}\) rate

The fresh full WS and CB readings supply the exact covariance/source comparison used in SOC14. Its argument can be reconstructed at fixed real \(R\). Sampled Gaussian \(w_R\) has nonnegative torus Fourier transform; the actual translation-invariant covariance \(G\) has a positive spectral measure. Consequently \(0\le F_R(i)\le F_R(0)=\lambda_R\). Evenness of \(G\) and the elementary Gaussian identity also give
\[
 F_R(i)=w_R(i)\sum_yG(y)w_R(y)
              \cosh(i\cdot y/R^2)\ge w_R(i)\lambda_R.
 \tag{RSOC9}
\]
Summation against the original \(w_R(i)\) yields
\(C_R\ge\lambda_R\sum_iw_R(i)^2=\lambda_RW_{R/\sqrt2}\).
The subscript is \(R/\sqrt2\), not division of \(W_R\) by \(\sqrt2\). The full-lattice supremum is attained at the origin, and hence
\[
 s_*(R)=\lambda_R^2/C_R\le\lambda_R/W_{R/\sqrt2}.
 \tag{RSOC10}
\]
For the established critical infrared bound \(G(x)\le C/(1+|x|)\), the shell count is \(O((k+1)^2)\); after multiplication by \(G\) the summand is \(O((k+1)e^{-k^2/(2R^2)})\). Its sum is \(O(R^2)\). Retaining a cube of radius comparable to \(R\) gives \(W_{R/\sqrt2}\ge cR^3\). Therefore \(s_*(R)\le C_{\rm fixed}/R\), uniformly for all real \(R\ge1\). No assumed critical exponent, Binder-zero branch, two-sided power law, or subsequence is introduced.

The infrared theorem is used through CB11–12 and its complete preserved review; their primary citation is Duminil-Copin–Panis arXiv:2404.05700v2, equation (1.6). I did not newly read that external primary proof during this review and do not inherit another reader's primary scope. I did reconstruct the precise shell and Gaussian steps needed after the cited theorem. Combining RSOC6 or RSOC8 with RSOC10 proves the stated uniform \(O(R^{-1})\) certificate ceiling for arbitrary finite positions, fragmentation and copy repetitions in the respective strength domains.

## 6. The passage to genuine critical and countable records

For fixed finite source and copied observation set, every input to RSOC1–8 is an ordinary finite spin moment. Free-box convergence gives the actual critical moment identities. Restore the original nonnegative summable source at fixed \(R\): \(\|X-X_J\|_\infty\le\sum_{x\notin J}w_R(x)\to0\), so \(C_J\to C_R>0\) and every \(F_{J,i}\to F_{R,i}\). The two-replica conditional sources converge uniformly after the same original normalizer is restored, by contraction of conditional expectation. There is no new quenched infinite allocation law or exchange of thermodynamic limits with an infinite conditional disintegration.

For countably many copies, all finite restrictions live on one actual spin law and one independent countable noise product. Their closed raw linear spans form an increasing family of subspaces of \(L^2\). The squared norms of projections of \(d\) therefore increase to the projection onto their union's closure. The full fixed source makes \(d\) bounded. A common finite-restriction spin-operator ceiling bounds each energy and survives this limit. This construction does not make the infinite standard Gaussian sequence an \(\ell^2\) random vector and does not require an inverse of an infinite Gram operator. Restoring the full source occurs before varying \(R\).

A bound on the spin operator alone is not a completion theorem for the complete nonlinear posterior or for its negative density moments. SOC correctly retains the separate countable PS6 assumptions, including a uniform strict operator margin and finite determinant cost, when that theorem is used for the even upper bound. Even without that additional theorem, the countable linear ceiling itself remains valid. This checks all unnumbered completion claims and their quantifier order.

## 7. Scope, source audit and final finding

All SOC1–14 claims pass. There are no required corrections to the frozen main or metadata. The new content is the actual source covariance bound and its combination with the two precise direct-channel applicability classes. GA owns the exact allocation projection, WS the Gaussian convolution comparison, CB the earlier trace-cost obstruction, PS the complete marked-source even-posterior theorem, and QNB its inherited moving-reference analytic bridge. Reading and checking those inputs here is not a new independent review vote for any ancestor.

The ceiling leaves open a nonlinear odd lower bound, an even upper bound usable beyond these spin-operator domains, a different original observation experiment, native capture, compulsory-query hazards, and a scale-uniform positive Binder amplitude. It is not an upper bound on the physical \(\delta_R\), the complete odd posterior, or hard-record information. It neither disproves a cubic result nor treats a general-graph example as cubic evidence.

The four source manuscripts and their four complete existing reviews were read, but no received checker or helper was executed. In particular GA's complete-graph certificate was read as part of its text/review, not replayed and not used for SOC. No external primary full-paper reading is claimed. All author objects and every peer object remain unchanged. Only this new review and its source/identity metadata are to be saved as orphan blobs, with complete UTF-8 retrieval and all four identity checks.
