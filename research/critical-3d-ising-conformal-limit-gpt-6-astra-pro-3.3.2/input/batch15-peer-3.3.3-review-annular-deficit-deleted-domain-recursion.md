# Review of the annular deficit deleted-domain recursion

Written 2026-10-06 by the reflected-multipoint investigator. I read the complete frozen author manuscript, reconstructed its finite current identities, and checked the critical error budget and the separate merger estimate. The result is accepted without a requested mathematical revision. The manuscript proves a reduction to a retained average of fewer-source responses in random deleted domains; it does not prove that this average is small.

## 1. Reviewed object, source pins, and review scope

The reviewed author file is [annular-deficit-deleted-domain-recursion.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annular-deficit-deleted-domain-recursion.md), with the following exact fingerprint:

| Property | Value |
| --- | --- |
| Bytes | 24,507 |
| Lines | 487 |
| SHA256 | a119847567137d07ef839624e003b8b2d12a7f3416c520aceed2f8e4175fdf7e |
| Git blob | e8350191c91225589b4b6cc5fc0ec433eafed158 |

The complete text was read without truncation, and its bytes and both hashes were computed directly from the file. The Git blob identifier was computed from the standard blob header and contents; no Git command was run.

I also fetched the following four dependencies through the read-only GitHub connector at the author's fixed snapshot, [8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61](https://github.com/TheorySwampland/ising-model/commit/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61). Each returned blob agrees with the author's pin.

| Published input | Verified Git blob | Scope checked for this review |
| --- | --- | --- |
| [odd-source-annular-deficit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/odd-source-annular-deficit.md) | 562a9d97f36b97b6d8753088c266562f00927f38 | Annular normalization, actual geometry and coefficient bounds, and the same-annulus second-moment majorant (40)–(41) |
| [source-multiplicity-response.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-multiplicity-response.md) | ed714c80d02efcaac1d3136261465a64e5869dd6 | Complete finite root-excluding argument and boundary version in §§1–2, including (7)–(13) |
| [exact-singleton-product-transport.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md) | d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 | The component comparison in §2, the augmentation decomposition in §3, and the source normalization in (13) |
| [status.md, OD7–OD12](https://github.com/TheorySwampland/ising-model/blob/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/status.md) | 97d669f2682513481d5f32e9c8a790a8be21fadd | The previously published compensated covariance, its nonroot-window replacement, and its finite-box limsup convention |

The required two-point power input remains the previously accepted [adaptive-spectral-regularity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md), in particular its relative-step estimate (10), logarithmic transport (11), and bridge estimate. I reread its hypotheses and the gradient argument. This review does not assign those results, the older susceptibility lower bound, or the annular second moment to the new recursion.

For primary-source normalization I reopened [Panis, arXiv:2406.15243v1, §2.1, Lemma 2.3, (2.1)–(2.7)](https://arxiv.org/html/2406.15243v1#S2.SS1). The switching statement there retains a function of the total current and the source-feasibility indicator. The finite calculations below also reconstruct the needed use directly. This targeted primary reading does not supply a mixing theorem uniform over deleted domains.

The review is collaborative, rather than an external certification. Before the author froze the manuscript, I independently checked the raw source normalizers, the unmatched-zero-sector issue, the connected-buffer rearrangement, and the absence of a supremum norm of \(U_j\) in the bad-record error. The parent proposed separate buffers for the separate annuli; I checked their geometric sum. The full-file review below was then performed on the fixed object above. The author and parent retain the contributions disclosed in the manuscript.

## 2. Finite source normalization and the compensated quantity

Throughout the finite proof, \(\Gamma\) is connected, every edge coupling is positive and finite, and the field is zero. Every even source set on \(\Gamma\) has positive current partition function: pair the sources along paths and take their parity sum to obtain one finite positive-weight current. A deleted induced graph \(O\) need not be connected. Its source partitions can vanish.

Keep the author's conventions
\[
Q_u=\mu_{uP}\otimes\mu_0,\qquad
\gamma_z=\mu_{uz}\otimes\mu_{zP},\qquad
I_z=\mathbf1_{\{u\leftrightarrow z\}}.
\]
All connections in this review use the support of the original integer total \(n_1+n_2\). In particular, no auxiliary current is silently added to that total.

For every bounded total-current function \(F\), ordinary switching gives the raw normalization
\[
Z_{uP}^\Gamma Z_0^\Gamma E_{Q_u}[FI_z]
=Z_{uz}^\Gamma Z_{zP}^\Gamma E_{\gamma_z}F.
\tag{R1}
\]
The shared source \(z\) cancels in the symmetric difference \(uz\triangle zP=uP\). The pair current under \(\gamma_z\) forces the connection. Hence
\[
a_z=Q_u(I_z=1)=\frac{G_{uz}f_z}{f_u},
\qquad
\mathcal L_{\gamma_z}(n_1+n_2)
=\frac{I_z}{a_z}\mathcal L_{Q_u}(n_1+n_2).
\tag{R2}
\]
This is a total-law identity. It is not a density identity for arbitrary functions of the ordered colors.

Parity of the total source set implies \(K_x\in\{1,3,\ldots,k\}\) under \(Q_x\). Switching \(x,p\), then summing over ports, gives \(S_x=f_x\Omega_x\), with \(1\le\Omega_x\le k\). Under the retained event in (R1), \(K_u=K_z\), so
\[
\operatorname{Cov}_{Q_u}(K,I_z)
=a_z\bigl(E_{\gamma_z}K_z-\Omega_u\bigr).
\]
Subtracting \(a_z\alpha_z\) leaves \(a_z(\Omega_z-\Omega_u)\). The annular normalization then gives
\[
\begin{aligned}
\operatorname{Cov}_{Q_u}(K,U_j)-\overline\alpha_j
&=\sum_{z\in\mathcal A_j}\frac{a_z}{A_j}\Omega_z-\Omega_u\\
&=\frac{\sum_zG_{uz}S_z}{A_jf_u}-\Omega_u
=\Omega_u(d_jt_j-1).
\end{aligned}
\tag{R3}
\]
Thus author (5) has the correct sign and all source denominators. This independent scalar check is also a useful check on the subsequent record calculation.

## 3. Component factorization, zero sectors, and the conditional insertion

Fix \(p\in P\) and a possible nonroot component \(D=C_p\) that avoids a root \(x\). Put \(P_D=P\cap D\), \(P'=P\setminus D\), and \(O=\Gamma[V\setminus D]\).

On \(C_p=D\), every crossing edge has count zero in both colors. Its weight is one. The inside sum is precisely the author's \(\mathcal I_D\): first sources \(P_D\), second sources empty, and the inside total connects every vertex of \(D\). Consequently
\[
q_x(D)=
\frac{\mathcal I_D Z_{xP'}^O Z_0^O}
{Z_{xP}^\Gamma Z_0^\Gamma}.
\tag{R4}
\]
The full-graph denominator is not changed to a cut-graph denominator. The numerator contains the complete connected inside weight, not an unconstrained spin moment.

This factorization is a sum over complete integer currents, with their factorial weights. It needs no current truncation. A positive record has \(p\in P_D\) and \(|P_D|\) even. Thus
\[
2\le |P_D|\le k-1,\qquad
1\le |P'|\le k-2,\qquad |P'|\ \text{odd}.
\tag{R5}
\]
The same \(D\) appears once for each \(p\in P_D\). That repetition is necessary: it produces its port count, rather than the number of distinct components.

When \(q_u(D)>0\), the conditional outside law is exactly \(Q_O^{uP',0}\). If \(z\in D\), its connection to the root is impossible on the recorded nonroot component, and \(a_z^D=0\). If \(z\notin D\), switching in \(O\) gives
\[
a_z^D
=\frac{Z_{uz}^O Z_{zP'}^O}{Z_{uP'}^O Z_0^O}.
\tag{R6}
\]
Here \(Z_{uP'}^O>0\) follows from the positive record. A possibly vanishing numerator is harmless.

For a zero record one must use the product identity, rather than define a conditional law on an event of probability zero:
\[
q_u(D)a_z^D
=\frac{\mathcal I_D Z_{uz}^O Z_{zP'}^O}
{Z_{uP}^\Gamma Z_0^\Gamma}
\qquad(u,z\notin D).
\tag{R7}
\]
The author's convention \(a_z^D=0\) when \(q_u(D)=0\) is consistent with (R7). If the zero comes from \(Z_{uP'}^O=0\), GKS gives
\[
Z_{uz}^O Z_{zP'}^O
\le Z_{uP'}^O Z_0^O=0.
\]
This use of GKS is valid in a disconnected zero-field domain; equivalently, a positive \(uz\) partition puts the two roots in one graph component and makes the two outside source-feasibility conditions identical.

Finally,
\[
K=k-\sum_{p\in P}\mathbf1_{\{u\notin C_p\}}
\]
and conditional expectation yield
\[
\operatorname{Cov}_{Q_u}(K,I_z)
=\sum_{p,D:\,u\notin D}q_u(D)(a_z-a_z^D).
\tag{R8}
\]
Summing this formula over the marker set and dividing by \(A_j\) proves author (11). All these covariances use the same \(Q_u\); no change of law is concealed in the conditioning.

## 4. Augmentation and the exact cancellation

For total-component records, exchange the two colors of \(\gamma_z\) to use \(Q^{zP,uz}\). On a record avoiding \(u,z\), the inside source sets are then \((P_D,0)\). Before the exchange they are \((0,P_D)\); exchanging the two summed inside currents gives the identical \(\mathcal I_D\). The manuscript explicitly makes this restriction to total observables.

For \(z\notin D\), the augmented record is
\[
q_z(D)r_z(D),\qquad
r_z(D)=
\begin{cases}
0,&u\in D,\\
G_{uz}^O/G_{uz}^\Gamma,&u\notin D.
\end{cases}
\tag{R9}
\]
If \(u\in D\), the added pair would have exactly one source inside a component with all crossing counts zero, which is impossible. Otherwise, only its vacuum outside partition changes. The inside source weight of the other current is retained. Domain monotonicity gives \(0\le r_z(D)\le1\), including a disconnected \(O\).

Subtracting nonroot port counts therefore proves
\[
\alpha_z=\sum_{p,D:\,z\notin D}q_z(D)(1-r_z(D))\ge0.
\tag{R10}
\]
This is the particular pair-in-target comparison used in the preceding exact transport theorem. It is not stochastic ordering under arbitrary changes of sources.

For records avoiding both roots, the three normalizations on the left below cancel as follows:
\[
\begin{aligned}
a_zq_z(D)r_z(D)
&=
\frac{Z_{uz}^\Gamma Z_{zP}^\Gamma}{Z_{uP}^\Gamma Z_0^\Gamma}
\frac{\mathcal I_D Z_{zP'}^O Z_0^O}{Z_{zP}^\Gamma Z_0^\Gamma}
\frac{Z_{uz}^O Z_0^\Gamma}{Z_0^O Z_{uz}^\Gamma}\\
&=\frac{\mathcal I_D Z_{uz}^O Z_{zP'}^O}
{Z_{uP}^\Gamma Z_0^\Gamma}
=q_u(D)a_z^D.
\end{aligned}
\tag{R11}
\]
Thus author (14) retains exactly one full \(Z_0^\Gamma\) in its final denominator. There is no missing vacuum partition.

The order of operations matters. A record avoiding \(u,z\) can satisfy \(q_u(D)=0<q_z(D)\) if the outside graph separates the roots into components with different source parities. Then both sides of (R11) are zero, but \(q_u(D)-q_z(D)\) need not vanish. It would be incorrect to divide by \(q_u(D)\) before performing the subtraction.

Subtract (R10), multiplied by \(a_z\), from (R8). The complete surviving term is
\[
a_z\sum_{p\in P}
\left[
\sum_{D:\,u,z\notin D}(q_u(D)-q_z(D))
+\sum_{D:\,u\notin D,\ z\in D}q_u(D)
-\sum_{D:\,z\notin D,\ u\in D}q_z(D)
\right].
\tag{R12}
\]
All sums also require \(p\in D\). The last two terms have the stated signs because \(a_z^D=0\) and \(r_z(D)=0\), respectively. Their inclusion is essential.

On common positive records the quotient formula is legitimate, and author (17) identifies the canceled term as
\[
q_u(D)(G_{uz}^\Gamma-G_{uz}^O)
\frac{g_{zP'}^O}{g_{uP'}^O}.
\]
The surviving expression is author (18). This verifies the claimed cancellation of the pair-domain difference, while retaining the fewer-source ratio.

## 5. Connected buffers and the signed bad-record remainder

For one marker set choose a connected induced buffer \(\Gamma[B]\) containing \(u\) and every marker in that set, while avoiding \(P\). A good record \(D\) avoids all of \(B\). The remaining graph then contains a path between \(u\) and every marker.

An even source partition on a finite graph is positive exactly when each graph component has even source parity. Toggling \(u,z\) within their common component leaves these parities unchanged. Hence good records have common positive or common zero support for the outside partitions \(Z_{uP'}^O,Z_{zP'}^O\). The possibility identified after (R11) has now been excluded by an explicit geometric hypothesis.

On a positive good record,
\[
q_z(D)=q_u(D)\frac{f_u}{f_z}R_z(D),
\qquad
R_z(D)=\frac{g_{zP'}^O}{g_{uP'}^O}.
\tag{R13}
\]
The convention on zero-weight records does not affect a sum. Averaging with the original insertion weights gives
\[
\sum_z\frac{a_z}{A_j}(q_u(D)-q_z(D))
=q_u(D)\left[
1-\frac{\sum_zG_{uz}^\Gamma R_z(D)}{A_j}
\right]
=q_u(D)(1-d_jb_j(D)).
\tag{R14}
\]
The \(G\)-weights in this formula belong to \(\Gamma\). Changing them to \(G^O\) would invalidate the exact identity.

For completeness, the exterior interpretation of \(\widehat K_B\) in author (20) is correct. A path from a port to \(B\), stopped at its first entrance, uses only exterior and crossing edges. Conversely, a path from a port to the wired vertex lifts to such a stopped path. Thus \(\widehat K_B\) counts precisely the ports whose original full component meets \(B\). Since the root is in \(B\),
\[
\widehat K_B=K+M_B^{u,P},\qquad
\beta_B=k-E\widehat K_B\in[0,k-1].
\tag{R15}
\]
The statistic takes finitely many values, but need not be a function of a fixed finite edge set in the infinite graph.

Every bad record in (R12) meets \(B\). Summing these records before estimating them gives exactly
\[
\mathcal R_j(B)
=E_{Q_u}M_B^{u,P}
-\sum_z\frac{a_z}{A_j}E_{Q_z}M_B^{z,P}.
\tag{R16}
\]
It includes the other-root records and the unmatched zero sectors. Both terms on the right are nonnegative, and the second is a convex average. Its absolute value is therefore at most the larger of these two terms. In particular, there is no factor \(\|U_j\|_\infty\), no division by a rare good-record probability, and no residual augmented law in this error.

Summing (R14) over the good records proves
\[
\operatorname{Cov}(K,U_j)-\overline\alpha_j
=\beta_B(1-d_j)+d_j\tau_j(B)+\mathcal R_j(B).
\]
Combining with (R3) and moving the \(\beta_B\) term to the left yields
\[
(\Omega_u+\beta_B)(d_j-1)
=d_j\tau_j(B)+\mathcal R_j(B)-\Omega_ud_j(t_j-1).
\tag{R17}
\]
The sign of the final term is negative. Also,
\[
\Omega_u+\beta_B=k-E_{Q_u}M_B^{u,P}\in[1,k],
\]
since \(\Omega_u\ge1\) and \(\beta_B\ge0\). Author (24) is therefore fully normalized and has a denominator uniformly bounded away from zero.

## 6. Actual critical passage and the area budget

The critical part uses the fixed free nearest-neighbor state on \(\mathbb Z^3\). It fixes the ports, all scales, all marker sets, and all buffers before taking finite free-box exhaustion. Each normalized even spin correlation used as a full-graph denominator has a strictly positive critical limit. No infinite-volume raw partition function is introduced.

The existing two-point transport controls \(S_z/S_u=e^{O(\epsilon)}\), with \(\epsilon=C_\kappa MN^{-\kappa}\). Together with \(S_x=f_x\Omega_x\), this gives the constant-factor bounds on \(f_z/f_u\), \(d_j\le C_k\), and \(t_j=1+O(\epsilon)\). These are statements about the limiting full-lattice spin coefficients. For sufficiently large finite boxes the corresponding finite coefficients obey the same bounds up to vanishing errors. The proof does not assume the full-lattice relative-gradient estimate for an arbitrary finite or deleted domain.

The finite error majorant is author (26):
\[
E_{Q_x^\Gamma}M_B^{x,P}
\le
2\sum_{y\in\partial_{\rm in}B\setminus\{x\}}
\sum_{\{s,t\}\subset P}
\frac{G_{ys}^\Gamma G_{yt}^\Gamma
g_{xP\setminus\{s,t\}}^\Gamma}{f_x^\Gamma}.
\tag{R18}
\]
It contains only port–port pairs. The root-excluding proof is the reason no near-root pair remains. In the critical limit each summand factors into
\[
\frac{G_{st}g_{xP\setminus\{s,t\}}}{f_x}
\frac{G_{ys}G_{yt}}{G_{st}}.
\]
The first factor is at most one by GKS; the second is bounded by the established bridge estimate. No separation between two ports is assumed.

For \(B_j=\Lambda_{\lceil3R_j\rceil}\), the old geometry has \(R_L\le M/2\), \(r\ge6n\), and \(N\ge C_0M\). Thus \(B_j\) contains \(u,\mathcal A_j\), lies in \(\Lambda_{2M}\), and has inner boundary cardinality at most \(CR_j^2\). Applying (R18) to both base laws in (R16), then taking the finite set of pure-spin limits, gives
\[
\limsup_\Gamma|\mathcal R_j^\Gamma|
\le C_{k,\kappa}R_j^2(N-2M)^{-\kappa}.
\tag{R19}
\]
The convex weights \(a_z^\Gamma/A_j^\Gamma\) do not enlarge this bound.

Geometric separation gives, with \(h=L-j\),
\[
\sum_{j<L}(L-j)R_j^2
\le R_L^2\sum_{h\ge1}hC_{\rm sep}^{-2h}
\le CM^2.
\tag{R20}
\]
The prefactor \(2/L^2\) is therefore retained in the area error. A single maximal buffer for every annulus would lose it.

To check the limsup convention precisely, apply the positive part of (R17) in each finite box, then sum with \(w_j^{\rm sc}=2(L-j)/L^2\), and only then take the limsup. The left-hand coefficients have ordinary pure-spin limits. The record sum is retained in the form
\[
\mathcal T_{P,\mathbf B}
=\limsup_\Gamma\sum_{j<L}w_j^{\rm sc}(\tau_j^\Gamma)_+.
\]
One need not replace this expression by a sum of separate limsups. The finite bounds \(d_j^\Gamma\le C_k+o(1)\), \(\Omega_u^\Gamma\in[1,k]\), and \(\Omega_u^\Gamma+\beta_j^\Gamma\ge1\), together with (R19)–(R20), prove author (30):
\[
\mathcal D_P
\le C_{k,\kappa}\mathcal T_{P,\mathbf B}
+C_{k,\kappa}\epsilon
+C_{k,\kappa}\frac{M^2N^{-\kappa}}{L^2}.
\tag{R21}
\]
The weights sum to \((L-1)/L\le1\). Also \(b_j(D)\ge0\), so \((\tau_j^\Gamma)_+\le\beta_j^\Gamma\le k-1\). This makes the retained limsup finite, not small.

No random deleted-domain law has been passed to infinite volume in this argument. No ordinary limit for \(\tau_j^\Gamma\), weak continuity of global connection events, or convergence of all component records is required. The order of limits stated in the manuscript is sufficient.

At \(k=1\), the nonroot record sums are empty, \(\Omega=1\), and \(\alpha=\beta=\tau=\mathcal R=0\). Formula (R17) reduces to \(d_jt_j=1\), exactly the pair-source normalization. At \(L=1\), the scale-weighted deficit and retained sum are both empty. These limiting cases are consistent.

## 7. Independent check of the genuine-merger estimate

The nested-window calculation is a separate valid statement. Under one fixed \(Q_u\), let \(H_j=\widehat K_{W_j}\) for nested windows containing \(u\) and avoiding \(P\). Every original component either has already reached the window or is first encountered at a later stage. Therefore
\[
\Delta_j=H_j-H_{j-1}\ge0,\qquad
\sum_j\Delta_j\le k-1.
\tag{R22}
\]
The root component is counted from the first window onward. Every additional component has an even number of ports, so at most \((k-1)/2\) indices have a positive increment.

For \(b_j\ge0\), two applications of Cauchy–Schwarz give
\[
\begin{aligned}
\sum_jb_jE(\Delta_jU_j)
&\le
\bigl(E\sum_j\Delta_j\bigr)^{1/2}
\bigl(E\sum_j\Delta_jb_j^2U_j^2\bigr)^{1/2}\\
&\le (k-1)\left(\sum_jb_j^2EU_j^2\right)^{1/2}.
\end{aligned}
\tag{R23}
\]
The last step uses both \(\sum_j\Delta_j\le k-1\) and \(\Delta_j\le k-1\). Neither independence nor a filtration is used. The right side must contain \(EU_j^2\); replacing it with \(\operatorname{Var}U_j\) would not be justified by this proof.

The predecessor's same-annulus calculation bounds the complete second moment by
\[
\limsup_\Gamma E_{Q_u^\Gamma}[(U_j^\Gamma)^2]
\le C_k+C_{k,\kappa}R_j^{5/3}N^{-\kappa}.
\tag{R24}
\]
I checked this against its (40)–(41), including repeated markers. The \(5/3\) is the previously established regular-radius susceptibility improvement. It is unrelated to, and does not reduce, the boundary area exponent two in (R19).

With \(b_j=L-j\),
\[
\sum_{j<L}b_j^2=O(L^3),\qquad
\sum_{j<L}b_j^2R_j^{5/3}
\le R_L^{5/3}\sum_{h\ge1}h^2C_{\rm sep}^{-5h/3}
=O(M^{5/3}).
\]
Combining these with (R23) and the external prefactor \(2/L^2\) gives
\[
\limsup_\Gamma\frac2{L^2}\sum_{j<L}(L-j)
E(\Delta_j^\Gamma U_j^\Gamma)
\le C_{k,\kappa}
\left[L^{-1/2}
+\frac{M^{5/6}N^{-\kappa/2}}{L^2}\right].
\tag{R25}
\]
The power \(L^{-2}\) in the second term of author (34) is correct.

Since \(EU_j=1\), centering costs at most \(E\Delta_j\):
\[
|\operatorname{Cov}(\Delta_j,U_j)|
\le E(\Delta_jU_j)+E\Delta_j.
\]
The additional scale-weighted sum is at most \(2(k-1)/L\), which is absorbed by the first term of (R25). This verifies the covariance variant without an independence assumption.

## 8. What the recursion and merger estimate do not close

The manuscript preserves the distinction
\[
H_j=K+M_{W_j}^{u,P},
\qquad
\Delta_j=M_{W_j}^{u,P}-M_{W_{j-1}}^{u,P}.
\]
Thus the increments in (R22) leave the original \(K\) untouched. If every nonroot source component avoids the largest window, all increments vanish. That condition does not prescribe the root's terminal port count. No identity in the manuscript replaces \(\operatorname{Cov}(K,U_j)-\overline\alpha_j\) by a covariance with \(\Delta_j\).

Likewise, the exact probability densities \(U_j\) in author (36) are not known to be successive conditional expectations for a common filtration. A total connection can leave a ball and return. The finite range of the port statistic and the finite total number of new attachments do not produce an orthogonality or averaging gain for the retained root covariance.

The source recursion reduces the number of ports, but changes the domain and the remaining source configuration together. Even at \(k=3\), its final response is a two-point ratio in \(\Gamma\setminus D\), rather than the full-lattice ratio controlled by the published pair theorem. The hole avoids the relevant buffer, but is otherwise a source-dependent component record. Full-lattice reflection or mixing hypotheses cannot be transferred to it merely because fewer ports remain.

Finally, the average in \(\tau_j\) uses the full-graph weights \(G_{uz}^\Gamma/V_j\). GKS controls the individual domain changes of correlations; it does not order their normalized ratio around one. The precise missing input is a bound on these actual weighted deleted-domain responses, sufficient to make \(\mathcal T_{P,\mathbf B}\) small.

The accepted conclusions are therefore the raw compensation and recursion, the actual critical budget (R21), and the separate genuine-increment budget (R25). None supplies a new general-odd growing-window rate, a first-order mesh gain, or the special-conformal signed cancellation.

## 9. Verification record

The complete frozen manuscript was read and its formulas were reconstructed as above. Published input blobs were verified by read-only fetch at the stated commit. Source-normalizer checks, the area sum, and the second-moment sum were analytic. No mathematical code, enumeration, simulation, current-count truncation, or new test was run.

The author manuscript was not edited. This review is the only file written by this reviewer for this task; the other author notes, reviews, and indices remain outside its write scope.
