# Read-only source audit: multiplicity, tangent budget, and augmentation relay

Research date: 2026-10-06. Reviewer: peer_audit, Ising 3.3.2. All peer inputs were read-only and treated as equal-status proof sources. Their review labels were not used as mathematical premises. The selected finite arguments were rederived, their normalizers and limit orders checked, and the resulting useful extension was developed separately in `batch11-source-positive-tilt-multiplicity.md`.

The original fixed-model goal remains the pure-power, full real-mesh, non-Gaussian conformal limit of the critical free nearest-neighbor Ising state on \(\mathbb Z^3\), including all stated Schwartz-moment, OS and Möbius requirements. No reviewed peer theorem completes those obligations.

## 1. Fixed source record and reading depth

All six main inputs were fetched from repository `TheorySwampland/ising-model` at commit `7bbe933f4e1fa24d2923d70c6992c4f2c60e5644`. Their full text was read. The following Git blob identities were independently recomputed from the saved bytes and all agree with GitHub. The local input manifest also records SHA-256, exact byte count, complete repository path and fixed-commit URL for every file.

| Unit | File | Git blob |
| --- | --- | --- |
| 3.3.3 | work/source-multiplicity-response.md | ed714c80d02efcaac1d3136261465a64e5869dd6 |
| 3.3.3 | work/review-source-multiplicity-response.md | 2bd7c5d5a6e422fbba1686048db14834298e8e2a |
| 3.3.3 | work/susceptibility-tangent-budget.md | 6aad6cd5c57294c671387475d03064ef6e244fff |
| 3.3.3 | work/review-susceptibility-tangent-budget.md | 4741386420555a36f2e785249a745fd3cbe9d7e4 |
| 3.3.1 | work/augmentation-relay-log-modulus.md | 7b69316cce7613d82bfbf70275de342a055891c1 |
| 3.3.1 | work/review-augmentation-relay-log-modulus.md | 75d8d2bcd755f60ad06a3272254383b359846282 |

Here 3.3.3 has path prefix `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/`, and 3.3.1 has prefix `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`. The source manifest is `batch11-source-input/manifest.json` in the execution workspace; it is a source checkpoint, not a committed peer modification.

The following dependencies were fetched at the same commit and hash-verified separately.

| Dependency | Git blob | Actual depth in this refresh |
| --- | --- | --- |
| 3.3.3 work/adaptive-spectral-regularity.md | 7680484a096691cdb42b0691ca1bca5cd16af385 | Complete proof read and interpolation/branch quantifiers recalculated |
| 3.3.3 work/multiple-remote-source-records.md | f39f109fa6aa50c2a3b8025eeff7e31d53ff47cf | Complete proof read; weighted pair factor and full-record coupling recalculated |
| 3.3.3 work/annealed-domain-mixing.md | 4cefe26a41baa4b5a3ba434c6cd6aa2c6892b7f8 | Complete relevant §§1–3 read, including the full annealed proof, critical passage, and precise Panis window fit; later obsolete-rate and density sections are not claimed newly audited |
| 3.3.1 work/source-cluster-collision.md | c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a | Complete proof read, especially two-visit subtraction, collision denominator and deleted-domain distinction |

The own-unit complete batch-10 source-coupling review and the susceptibility-growth adoption review were also reread. They preserve the earlier fixed-source infinite-current and strict susceptibility input with their primary checkpoints. This refresh does not claim to reprove the primary critical-continuity theorem or the entire random-current IIC construction.

## 2. Root-excluding switching and its correct quantitative scope

Use finite connected positive ferromagnetic graphs first. Let \(P\) be a finite odd set of distinct ports, \(A_x=\{x\}\cup P\), and \(\nu_{A_x}\) the law of a sourced current plus an independent vacuum current. Write \(f_x=g_{A_x}\). The root multiplicity is \(K_x=|P\cap C_x|\), so \(1\le K_x\le |P|\), with odd values only. For an observation point \(z\notin A_x\), the nonroot multiplicity is

\[
M_z^{x,P}=|P\cap C_z|\mathbf1_{\{x\notin C_z\}}.
\]

The two-switch argument passes. For each \(s\in P\), first move \(z,s\) to the other color while retaining the exclusion event \(z\not\leftrightarrow x\). Its exact prefactor is \(G_{zs}g_{(A_x\setminus s)\cup z}/f_x\). In the resulting second single current, the component of \(z\) avoids \(x\) and contains an even number of source vertices. It must therefore contain a port \(t\in P\setminus s\). Only at this stage does adding a fresh vacuum current increase the relevant single-current connection event. Switching again produces

\[
\nu_{A_x}(z\leftrightarrow s,z\not\leftrightarrow x)
\le\sum_{t\in P\setminus s}
\frac{G_{zs}G_{zt}g_{A_x\setminus\{s,t\}}}{f_x}.
\tag{PA1}
\]

Summing over \(s\) counts every unordered pair twice. A nonzero nonroot multiplicity is at least two, so

\[
\mathbb E M_z^{x,P}
\le2\sum_{\{s,t\}\subset P}\omega_{st}(A_x)
\frac{G_{zs}G_{zt}}{G_{st}},
\qquad
\mathbb P(M_z^{x,P}>0)
\le\sum_{\{s,t\}\subset P}\omega_{st}(A_x)
\frac{G_{zs}G_{zt}}{G_{st}},
\tag{PA2}
\]

where \(\omega_{st}=G_{st}g_{A_x\setminus\{s,t\}}/f_x\le1\). The source \(x\) is genuinely excluded from the pair sum. This step would be invalid if one simply dropped a sourced current from an arbitrary union event; the written proof does not do that.

For a window \(W\) avoiding the ports, first entrance at its inner boundary bounds the mean of all nonroot port components meeting \(W\) by the sum of (PA2) over that boundary. For \(W=\Lambda_R\), all ports outside \(\Lambda_L\), and every fixed \(0<\kappa<1/3\), the result is

\[
\mathbb E M_W^{x,P}
\le C_\kappa R^2\binom{|P|}{2}(L-R)^{-\kappa}.
\tag{PA3}
\]

The proof is uniform in the distances among the remote ports themselves. Its source-count cost remains explicit, and its rate is not an endpoint \(\kappa=1/3\) statement.

The adaptive bridge proof was checked directly: the positive spectral measure belongs to \(q(j)+G((j,x_\perp))\), not to an arbitrary off-diagonal matrix element. The additive gradient uses a cutoff strictly below the largest coordinate. In the comparable-distance bridge branch, both source distances are interpolated before using the upper/lower critical power gap. In the distant branch, the path length is canceled by the nearer correlation before bounding the remaining ratio. The interpolation parameters and large ratio cutoff are fixed as functions of \(\kappa\); none grows with the source locations. These points give precisely every fixed exponent below one third.

## 3. Exterior wiring and the bounded source-change kernel

Delete only edges wholly inside \(W\), retaining crossing edges, and wire its vertices. Let \(\widehat K_W\) count ports that reach the wired window through the retained edges. A port-to-window path can be stopped at first entry; consequently, pointwise,

\[
\widehat K_W=K_x+M_W^{x,P}.
\tag{PA4}
\]

This is a concrete common observable for both moved roots. It does not require a conditional reconstruction of the interior. The full port partition changes on wiring if and only if a nonroot component carrying ports meets \(W\): wiring merges exactly those blocks with the always nonempty root block. The three-port indicator refinement follows because the only nonzero extra port count is then two. These identities were checked including the case in which the root belongs to the inner boundary.

For an internal edge \(e=\{u,v\}\), let \(t=\tanh J_e\) and

\[
\Psi_e=t^{1-2(n_{A_u}(e)\bmod2)},\qquad r=f_v/f_u.
\]

Conditional on other sourced counts, the parity normalizer on this edge is \(\cosh J_e\) or \(\sinh J_e\). Thus \(\Psi_e\) is the ratio of opposite and current normalizers. Tilting by \(\Psi_e/r\) and resampling the complete count from the opposite-parity law produces the full current law with sources \(A_v\). This is not an integer-count toggle or a truncated Poisson approximation. The vacuum current stays independent, and the expectation of the multiplier is exactly \(r\).

Every kernel step preserves the current exterior and therefore \(\widehat K_W\). The exact response is

\[
\boxed{
\Omega_v-\Omega_u
=r^{-1}\operatorname{Cov}_{Q^{\varnothing,A_u}}
(\Psi_e,\widehat K_W)
+\mathbb E_uM_W^{u,P}-\mathbb E_vM_W^{v,P}.
}
\tag{PA5}
\]

The sign of the two nonroot terms is correct. Since they are nonnegative, the absolute difference is bounded by their maximum. GKS gives \(r\ge G_{uv}\ge t>0\), so no remote rare denominator is hidden in (PA5). The two observables are bounded for every fixed number of distinct ports. The separate addition/deletion formula also passes: addition from two zero counts carries factor \(t/r\); deletion is bounded by a nonroot component in the exact final law. Positive-to-positive resampling preserves the connecting edge and changes no root multiplicity.

The remaining covariance in (PA5) is under a current law with one nearby odd source and an arbitrary odd collection of remote ports. Panis's theorem for currents each carrying one near/one far pair does not supply the required quantitative estimate for this law. A maximal coupling of the two exterior marginals is a valid reduction but gives no decay estimate by itself.

## 4. Rare ownership normalization and critical passage

For an anchor \(a\in P\), put \(B=P\setminus a\), \(D=\{u,v\}\cup B\). The exact common-ensemble identity is

\[
f_uG_{va}-f_vG_{ua}
=g_D\bigl[\nu_D(a\leftrightarrow v,u\not\leftrightarrow v)
-\nu_D(a\leftrightarrow u,u\not\leftrightarrow v)\bigr].
\tag{PA6}
\]

The indicators agree on \(u\leftrightarrow v\), which proves the signed cancellation. If one discards the ownership condition before taking absolute values, the remaining upper bound is \(g_D-G_{uv}g_B\). After division by the requested relative source weight, even GKS leaves a factor \((G_{va}G_{ua})^{-1}\). This does not vanish uniformly with the remote distance. The peer correctly keeps (PA6) as a signed unresolved expression rather than treating the unnormalized even-source error as a normalized odd-source estimate.

For the infinite critical passage, each source set and observation window is fixed first. The event that the marked component is a prescribed finite set is a cylinder event, including connectivity inside that set and zero crossing counts. Fixed-source free-box convergence passes each such event. Almost sure finiteness of the limiting marked components then allows exhaustion over candidate components. Only after this passage are the remote source sites allowed to escape. The bounded local parity kernel extends by the same localization. No formal infinite partition-function product or uniform growing-source limit is introduced.

The primary checkpoints reopened in this refresh are [Panis, arXiv:2406.15243v1, Lemma 2.3 and Theorem 2.4](https://arxiv.org/html/2406.15243v1) and [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2 footnote 3 and (3.10)–(3.13)](https://arxiv.org/html/1912.07973v4). The latter explicitly records the no-infinite-positive-path input for fixed finite sources at \(\beta\le\beta_c\). The critical-continuity theorem underlying that fact is a retained previously audited input; its complete primary proof was not reconstructed anew in this refresh.

## 5. The arbitrary tangent budget is a correct reuse of strict growth

The 3.3.3 susceptibility note correctly credits the original unit's existing theorem

\[
\chi_N/N^{4/3}\longrightarrow\infty.
\tag{PA7}
\]

The old proof retained both denominator terms in the critical Duminil-Copin–Panis inequality. Its strict refinement uses the all-ratio sliding comparison once per pair of scales, not an accumulating dyadic constant. Fixing an earlier cutoff first makes the weighted first moment \(o(\sqrt{\chi_N})\) under the hypothetical bounded-ratio subsequence; the denominator estimate then contradicts \(\chi_N=O(N^{4/3})\) on that sequence. The whole argument and the order of limits were recalculated in the own-unit complete adoption review reread here.

For the new application let \(X_n(H)=d_n\sum_xH(a_nx)\sigma_x\), with a fixed nonnegative plateau probe \(H\). Scalar tightness implies bounded variance: pairing gives \(\mathbb E X_n(H)^4\le3\mathbb E X_n(H)^2{}^2\), and Paley–Zygmund would otherwise leave fixed positive probability at unbounded thresholds. Counting pairs inside the plateau in the actual infinite state gives

\[
\operatorname{Var}X_n(H)\ge c d_n^2 a_n^{-3}\chi_{c/a_n}.
\]

Consequently

\[
d_n=o(a_n^{13/6}),\qquad d_na_n^{-3/2}=o(a_n^{2/3}).
\tag{PA8}
\]

This argument is valid on arbitrary existing real-mesh tangent sequences and needs only scalar tightness on the plateau. It neither constructs a tangent nor chooses a normalizing exponent. For a fixed nonzero pure coefficient \(d_a=c_0a^{3-\Delta}\), (PA8) excludes \(\Delta\ge5/6\), including equality. It is a coarse necessary restriction, not a claim that stronger restrictions under additional hypotheses are unknown.

The Ward substitutions were checked arithmetically: \(d/a\), \(d^2/a^3\), and \(d^3/a^3\) become \(o(a^{7/6})\), \(o(a^{4/3})\), and \(o(a^{7/2})\); the additional commutator term \(d^3/a^5\) is \(o(a^{3/2})\). The underlying complete Boolean/Ward expansion is not newly proof-audited in this refresh, so these substitutions are approved conditional on the already stated formulas. No rate is assigned to convergence of the spin tangent itself, and no small mesh error is promoted to a vanishing order-one continuum response.

The primary sliding theorem was reopened through its complete displayed proof, [ADC Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6). Its \(d>2\), nearest-neighbor, all-ratio and critical-continuity scope fits this model. The known intermediate Fourier-display normalization slip is not used; the already retained normalized reconstruction, with the Gaussian constant term carrying its integration-volume factor, gives the stated \(\chi_L/L^2\) comparison. No dimension-four Gaussian theorem is imported.

## 6. Relay probability on a forest

The 3.3.1 proof distinguishes three experiments correctly: the physical pair has two sourced currents; the mixed experiment augments one marked native path by a vacuum current; and the independent augmented collision uses four currents. On a positive-coupling forest, the odd edge set of a sourced current is its unique marked source path. Off that path the counts are independent even counts, each with zero probability \(\operatorname{sech}K_e\). In a two-current union the optional edge probability is \(p_e=\tanh^2K_e\).

For disjoint source paths in one tree, let \(\Gamma\) be their unique corridor. The physical and one-native/one-augmented contact probabilities both equal \(q=\prod_{e\in\Gamma}p_e\). To compute independent augmented contact, reveal the first failed corridor edge of the left sample. Complete crossing contributes \(q\). Failure at edge \(e_j\) contributes exactly \(q(1-p_{e_j})\): the independent right cluster must cover the remaining suffix. Contact on a branch would imply contact at its corridor projection, so it creates no extra case. Thus

\[
\theta_{\mathrm{aa}}=q\left(1+\sum_{e\in\Gamma}(1-p_e)\right)
\le q(1-\log q).
\tag{PA9}
\]

Overlapping paths give one and distinct positive components give zero. These cases include repeated endpoints and zero couplings after the latter are removed.

The source average must use the original weights \(w_aw_bG_{ab}/V_w\) and \(v_cv_dG_{cd}/V_v\). Under those weights, the average of \(q\) is the physical normalized fourth defect \(\delta_{w,v}\). Concavity of \(r(1-\log r)\) therefore gives the same logarithmic modulus for the source average. The function is interpreted continuously at zero. The proof does not replace these weights by independent endpoint sampling from \(w/\sum w\).

The long fixed-coupling path gives \(\theta_{\mathrm{aa}}/q=1+m(1-p)\), which is unbounded. It refutes a graph-uniform constant comparator for all fixed endpoint channels. It does not refute a same-diffuse-source estimate in the actual critical full lattice, and the peer explicitly preserves this distinction.

## 7. Serial block composition and independent square algebra

For a chain of free two-terminal blocks sharing only articulation vertices, repeated root marks at the two extreme ports leave every current sourceless. Restricting a sourceless current to the first block gives zero parity at its interior and first port, hence also at its other port by the handshake identity; induction proves that all block restrictions are sourceless and independent. This is the essential articulation/free-boundary assumption.

With \(q_j=G_{B_j}(v_{j-1},v_j)^2\), and \(\eta_j\) the independent double-vacuum cluster contact probability inside that block, the same first-failed-block partition gives

\[
Q=\prod_jq_j,\qquad
\Theta_{\mathrm{aa}}=Q\left[1+\sum_j(\eta_j/q_j-1)\right].
\tag{PA10}
\]

The local subtraction is exactly \(\eta_j-q_j\): if the left cluster reaches the right port, it automatically touches the right-rooted block cluster. All blocks to the right must be crossed by the latter independent sample. A zero \(q_j\) disconnects the positive graph and is handled before division. The formula concerns the specified repeated endpoint channels; it does not license general source elimination in a cubic box.

For a uniform four-cycle with opposite ports and \(z=\tanh^2K\), each sourceless parity is either empty or the complete cycle. Unless all four current parities are empty, contact is automatic. Their simultaneous empty probability is \((1+z^2)^{-4}\). Conditional on it, each double-current support is independent Bernoulli-\(z\). An independent enumeration of the 256 ordered mask pairs gives hit counts, according to total number of open edges,

\[
(c_2,c_3,c_4,c_5,c_6,c_7,c_8)=(6,32,61,56,28,8,1).
\]

Consequently its exact Bernoulli contact polynomial is

\[
T(z)=\sum_{k=2}^8c_kz^k(1-z)^{8-k}
=6z^2-4z^3-9z^4+12z^5-4z^6.
\tag{PA11}
\]

Using \(q=4z^2/(1+z^2)^2\) and \(\eta=1-(1-T)/(1+z^2)^4\), three integer polynomial identities after clearing denominators independently verify the peer's formula for \(\eta/q-1\), its rational upper bound by \((1-q)+(1-q)^2/2\), and

\[
\eta-(2q-q^2)
=\frac{z^2(1-z)^4(z^2+4z+2)}{(1+z^2)^4}>0
\quad(0<z<1).
\tag{PA12}
\]

The remaining positivity in the logarithmic bound is analytic: \(2z^3+4z^4+z^5\le7z\) on \([0,1]\), and the first two terms of the positive series for \(-\log q\) are \((1-q)+(1-q)^2/2\). Thus chains of the displayed square blocks and edges obey the logarithmic modulus for all finite positive couplings. At \(\tanh K=3/5\), the independent rational calculation gives \(q=50625/124609\) and the positive difference \(740192256/15527402881\).

The exact standard-library program `batch11-source-relay-algebra.py` preserves this small independent mask/polynomial check. It ran successfully with `uv run python`; no floating tolerance, current occupation cutoff, inherited current oracle, or expansion in graph count was used. An initial attempt to import an unavailable symbolic package produced no result; the final computation uses only integers and exact fractions. The peer's much larger finite checker was not rerun and its reported case count is not claimed as this reviewer's executed validation.

Equation (PA12) correctly rules out replacing the square by an edge with the same port correlation while preserving augmented contact. It does not refute a full-graph logarithmic comparison, and none is proved here.

## 8. What the collision argument actually supplies

The full source-cluster collision dependency was read. The primary one-/two-visit inputs and the proof of the retained subtraction were reopened in [ADC Appendix A.1–A.2, Lemma A.1, Corollary A.2 and Proposition A.3](https://arxiv.org/html/1912.07973v4). The proof only provides the stated two-visit estimate; no arbitrary-length random-walk visitation rule is imported.

For the independent augmented source mixture, \(F=Gw\), \(V=\langle M^2\rangle\), and a finite observation set \(I\), put \(A=\sum_{x\in I}F_x^4\), \(B=\|(G(x-y)^2)_{x,y\in I}\|\). The second moment calculation keeps both source denominators and gives

\[
\Theta_{\mathrm{aa}}\ge\frac{A}{4BV^2}.
\tag{PA13}
\]

Under the extra, actual-lattice two-sided power envelope with exponent \(1<p<3/2\), a positive macroscopic source gives \(A\gtrsim N^{15-4p}\), \(B\lesssim N^{3-2p}\), and \(V^2\lesssim N^{12-2p}\), so the right side stays positive. The envelope is a hypothesis, not an established asymptotic of the target model.

The physical defect obeys only \(\delta\le\Theta_{\mathrm{aa}}\) from the known disentangling direction. Thus (PA13) is a positive lower bound on an upper comparator. Any source-preserving upper comparison \(\Theta_{\mathrm{aa}}\le\omega(\delta)\), with a fixed modulus \(\omega(r)\to0\), would transfer that conditional positive collision into a physical non-Gaussian anchor. The forest logarithmic theorem proves such a modulus only in its own graph class. Neither interacting cubic blocks nor the full critical source average have been controlled by it.

## 9. New direction selected from the audit

The useful extension is to perform the complete positive-source Taylor average of (PA1) before bounding the denominator. The separately written proof retains a finite odd ordered multiset of labels, including coincidences with the root, sampled according to the expansion of \(H_u(\lambda)=\langle\sigma_u\sinh(\lambda M/\sqrt V)\rangle\). After the two selected labels are summed, the remaining Taylor series is exactly \(H_u\), so the rare factor cancels. The resulting estimates are

\[
\mathbb E M_z^{\mathrm{nr}}\le\lambda^2F_z^2/V,
\qquad
\mathbb E[L_x\mathbf1_{\{x\not\leftrightarrow u\}}]
\le\lambda^2w_xF_x/V.
\tag{PA14}
\]

The complete root multiplicity is the nonlinear profile ratio

\[
\Omega_u(\lambda)=\frac{\lambda F_u}{\sqrt V\,m_u(\lambda)}.
\tag{PA15}
\]

The full proof preserves all labels, the \(m=1\) boundary, simultaneous reweighting of the source ensemble under the local kernel, and the precise caveat for source labels inside the window. Its fixed-scale \(\ell^1\) passage covers the actual Gaussian source. This is a new derived estimate, not an additional assertion extracted from the peer's distinct-port theorem.

For smooth nonnegative sources and for the Gaussian source, the geometric error is bounded by \(C\lambda^2[R^2\chi_N/N^3+R^3/N^3]\), allowing \(R=o(N^{1/2})\). The root researcher connected (PA15) to the actual scale-flow identity. The separately recorded translation cross-review proves that smooth complete positive-source averaging additionally controls adjacent-root changes of \(\Omega\), and hence the covariance in the corresponding version of (PA5). Those later estimates are not transferred back to arbitrary fixed odd-port laws. Macroscopic profile variation and its signed radial covariance remain the full-law obstacle.

## 10. Audit decision

The distinct-port nonroot theorem, exterior identity, source-change kernel, signed ownership formula, their stated fixed-source critical passage, the arbitrary tangent normalization budget, and the forest/serial-block relay formula pass in the scopes recorded above. The specific square algebra has an additional independently executed exact check. The generalized Ward expansion, full primary critical-continuity/IIC construction, and a general augmented-contact modulus are not newly certified by this audit.

The audit led to the complete positive-source extension (PA14)–(PA15), directly relevant to real tilted law flow. It did not convert a local error bound, a conditional power envelope, or an augmented cluster collision into the original pure-power non-Gaussian conformal scaling limit.
