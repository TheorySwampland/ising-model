# Batch 10 independent audit: source couplings and vacuum return flux

This audit is by the source-audit agent for the independent `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2` unit. All peer inputs were read-only. The five complete files below were read, their finite proofs rederived, and their critical/infinite-volume quantifiers checked. Their analytic conclusions pass with the dependency boundaries stated below. No claim here resolves fixed pure-power normalization, the full-sequence law, or the positive macroscopic non-Gaussian anchor.

## 1. Immutable input record and review depth

Repository: `TheorySwampland/ising-model`. Commit: `498cd1dce9df633c6e676987932835ecd6cf58b2`. Every path below has prefix `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/`. The local manifest is `source-audit-batch10-input/manifest.json`. I independently recomputed Git blob SHA-1, SHA-256 and byte count for all five files; all match that manifest.

| File | Git blob | SHA-256 | Bytes |
|---|---|---|---:|
| parity-discrepancy-source-coupling.md | fc96af578140a27dcb39ea2384160880bfb849fe | 529d33a3a323f2da595dac711bb90bcb325af4c800dafb5540754df7198ddc01 | 19289 |
| multiple-remote-source-records.md | f39f109fa6aa50c2a3b8025eeff7e31d53ff47cf | 11432a3e8edbbd4b4f7026c74080ee67581e94ca99f18f622344a08361202662 | 8427 |
| review-source-switching-couplings.md | 83c2c3a593327dbcd450fa4b3eb9eb54bd79ef87 | 8d675a7a74a901be0d79e425670640a460453ef33d910de3cecc7eae587b8b32 | 9992 |
| review-vacuum-return-flux.md | f9806bd294e3e0810c0002cadb1228bfa85ffa43 | d89a688de55cdcdae11e86f0eea5f9c87f34ac46b1403111f2b7a3b02af62c0c | 9807 |
| review-vacuum-return-flux-independent.md | dac0d644aa8f65c5d6778659252e90ea596cf189 | 568ef53c06c5a633adc53cc782439591dc9d5eb2ef5f4104313dba1db5c22fb1 | 12590 |

Pinned links are obtained by appending each displayed path to `https://github.com/TheorySwampland/ising-model/blob/498cd1dce9df633c6e676987932835ecd6cf58b2/`. The six other manifest entries were not proof-reviewed by this agent in this refresh; the parent reviewed the fixed-endpoint and contact branches. The finite regression programs referenced by the peer files were not rerun here. Source-code or numeric regression is not the basis of the analytic verdict.

Retained previous inputs are zero-field GKS, the finite switching/color-fiber identities, critical finite-component localization for finitely many fixed sources, and the previously reviewed bridge bound with each fixed exponent \(\kappa<1/3\). These are not being asserted anew from a local IIC limit. In particular, complete records require a separate finite-component localization argument.

## 2. Exact finite source interchange

Use finite positive-coupling graphs, \(Q_{A,A'}=\mu_A\otimes\mu_{A'}\), even source sets, \(D=A\triangle A'\), and total current \(N=n_1+n_2\). For \(A=\{u,r\}\), \(A'=\{v,r\}\), the total source set is \(\{u,v\}\).

The parity-path involution is valid: choose a path from the unchanged odd-edge support of \(N\), then swap the two full counts on every path edge. Opposite parities toggle each current's sources at the endpoints. The product factorial weight and the pair partition-function product are unchanged. The stronger positive-support construction is also valid and is the useful improvement. Choose the path from \(N\), independently of its allocation between colors, and on each path edge transfer one unit from the first current with probability \(n_1(e)/N(e)\), otherwise from the second. For counts \(a,b\), the essential balance identity is

\[
\frac{J^{a+b}}{a!b!}\frac a{a+b}
=
\frac{J^{a+b}}{(a-1)!(b+1)!}\frac{b+1}{a+b}.
\]

Products over distinct path edges, reverse row sums, and equality of the source-swapped partition-function products prove the exact target law, not just target parity. A color-dependent rule for choosing the path would not be covered by this proof.

If the rule selects a path inside an internal window whenever one exists, the two first-current configurations agree on every edge outside that window, including crossing edges. Hence total variation on the entire exterior sigma field is bounded by failure of a local connection in the positive total support. The positive-support event dominates the parity-path event and gives the sharper sufficient criterion.

For fixed finite sources at criticality, the infinite construction can be localized on the exact finite total-current component containing the moved marks. Specifying that component, its internal connectivity, and its zero boundary is a cylinder event on a locally finite lattice. On each such event the path and transition kernel are finite. One first passes the finite identities, then sums over finite components of total probability one. This is the necessary justification for the whole-configuration coupling; weak convergence alone would not suffice for exterior events.

## 3. The rare conditional law is indispensable

The labeled-unit color-fiber count yields the exact finite identity

\[
\mathcal L_{A,A'}(N)
=
\mathcal L_{\varnothing,D}(N\mid\mathcal F_A),
\qquad
Q_{\varnothing,D}(\mathcal F_A)
=\frac{g_Ag_{A'}}{g_D},
\]

where \(\mathcal F_A\) requires an even number of \(A\)-marks in each total-support component. Each admissible color fiber has size \(2^{L-|V|+c(N)}\), where \(L\) is the total number of labeled units. In the common-remote-source case,

\[
\mathcal F_{ur}=\{r\in C_u(N)\},\qquad
q_r^{uv}=\frac{G(r,u)G(r,v)}{G(u,v)}.
\]

Thus the source-swapped total-current law is conditioned by a probability that can be very small. No unconditional escape estimate may simply be substituted for the conditional one. The parity-marginal formula retains precisely this factor: its density is the conditional probability of \(\mathcal F_A\) given total parity, divided by the same normalizer. The auxiliary finite contracted Ising interpretation is consistent: odd edges have effective \(\tanh J=1\), other edges have \(\tanh J_{\mathrm{eff}}=\tanh^2J\). No infinite hard-contracted Gibbs state is asserted or needed.

The infinite Radon–Nikodym statement again uses localization of the finitely many relevant fixed-source components. The finite fiber count is not itself an infinite product formula.

## 4. Exact native double-IIC obstruction

For fixed near marks \(u,v\), let \(B_R\) denote failure of their connection through the union of two currents restricted to \(\Lambda_R\), and put

\[
\Theta_R=\sup_{r\notin\Lambda_R}
Q_{ur,vr}(B_R).
\]

The local two-current IIC theorem permits the same far endpoint \(r\) in both independent currents; it does not require their remote endpoints to be separated. Its quantifier that every escaping endpoint sequence has the same local limit gives

\[
\lim_{R\to\infty}\Theta_R
=
Q_{u\infty,v\infty}
\bigl(u\not\leftrightarrow v\text{ in the full native union}\bigr).
\]

For the lower bound, first send \(r\) to infinity with \(R\) fixed, then decrease the limiting local-failure events. For the upper bound, fix \(L\), use \(B_R\subseteq B_L\) for \(R\ge L\), send \(R\) to infinity in the supremum of the fixed cylinder probability, and finally send \(L\) to infinity. This is a correct two-limit argument, not a claim that local convergence controls a moving-radius event directly.

The right side concerns two native IIC currents, without an added vacuum current. Its vanishing is a sufficient condition for this coupling's exterior mixing; it is not established here in dimension three and is not a necessary condition for every possible marginal coupling. The high-dimensional comparison in the source is an illustration of this distinction, not a three-dimensional theorem.

## 5. Signed pivotal identity has a bounded total, not an absolute path budget

After adjoining an independent third current, the difference of connection indicators before and after the source move is bounded in absolute value by one. Sequentially revealing the path transfers gives an exact signed expansion. With edge \(e\) removed when testing pivotality, its local coefficient is

\[
a_e=\mathbf1_{\{n_3(e)=0\}}
\left(\mathbf1_{\{n_1(e)=0\}}
-\frac{\mathbf1_{\{n_1(e)=1\}}}{N(e)}\right).
\]

Indeed, adding to an empty first-current edge occurs with probability one, removing its sole unit occurs with probability \(1/N(e)\), larger counts stay positive, and a third-current unit makes the edge status irrelevant. Conditional pivotal probabilities must average earlier transfers while leaving the present transfer unexposed. With this convention the telescoping sum is correct.

The whole conditional signed sum equals a difference of two event probabilities and lies in \([-1,1]\). Therefore the infinite critical expectation is legitimate after finite-component localization without assuming integrable path length. This does not bound the expected sum of absolute pivotal contributions and does not prove macroscopic cancellation. The finite color-fiber diagnostic in the source is appropriately limited to its conditional fiber, not reported as a full Gibbs response.

## 6. Multiple remote even source sets: exact budget and record scope

Let \(B\) be a finite even source set and let \(C_B\) be the union of total-current components meeting \(B\) under \(Q_{\varnothing,B}\). Switching a pair and then recursively pairing the remaining marked points yields

\[
Q_{\varnothing,B}(z\in C_B)
\le
\sum_{\{s,t\}\subset B}\omega_{st}q_z^{st}
\le\sum_{\{s,t\}\subset B}q_z^{st},
\qquad
\omega_{st}=\frac{G(s,t)g_{B\setminus\{s,t\}}}{g_B}\le1.
\]

The factor of two is correct: a component meeting \(B\) has at least two \(B\)-marks, and the half in the mark union bound cancels the ordered-pair duplication. The estimate needs no mutual separation among the points of \(B\).

Swapping the two colors outside \(C_B\) is an exact involution. When \(C_B\) misses a specified root set, it couples the complete root records of the original vacuum and transformed \(B\)-source **single currents**. Incident zero edges are preserved because the boundary of \(C_B\) has zero total count. The critical infinite statement uses the finite-component localization input, not merely local convergence.

The retained bridge estimate consequently gives, for every fixed \(\kappa<1/3\),

\[
\operatorname{TV}\le C_\kappa |S|\binom{|B|}{2}m^{-\kappa}.
\]

For all roots in a box of radius \(r<m\), first hitting its vertex boundary replaces the volume cost by \(O(r^2)\), giving \(C_\kappa r^2\binom{|B|}{2}(m-r)^{-\kappa}\). Thus \(r\asymp m^\alpha\), \(|B|=O(m^\gamma)\) is allowed when \(\alpha+\gamma<1/6\). These strict exponents are inherited from the previously audited spectral estimate.

This is a meaningful uniform strengthening for growing remote even source sets. It does not control a common odd remote source, does not supply uniform constants for arbitrary growing spin-observable expansions, and does not automatically remain true for complete records after adding an independent current that can cross the zero boundary.

## 7. Reconstructed finite return-flux lemma

Both return-flux files contain mathematical proofs, despite their review titles. Their reconstruction is valid. For a finite graph containing \(\Lambda_{2L}\), any \(0\in S\subset\Lambda_{L-1}\), and \(\beta\ge0\), it proves

\[
Q^{\varnothing,\varnothing}_{G,\beta}
(0\leftrightarrow\partial\Lambda_L)
\le
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
\beta\,G_{S,\beta}(0,u)G_{G,\beta}(v,0).
\tag{RF}
\]

I rechecked the following points which are consequential for the proof.

* A backbone stops at its first visit to the target, but may revisit other vertices. Put all edges crossing \(S\) before internal \(S\)-edges in the exploration order. At the first exit \(uv\), the departure vertex \(u\) cannot have been visited earlier: the still odd, unexamined exit edge would then have forced an earlier exit. The prefix therefore is a valid first-target \(0u\) backbone. Without this ordering, arbitrary cuts at repeated vertices are invalid.
* With explored edges \(K\), prefix \(\delta\), and residual graph \(H=G\setminus K\), direct even/odd summation gives
  \[
  \rho_G(\delta)=
  \prod_{e\in\delta}\sinh J_e
  \prod_{e\in K\setminus\delta}\cosh J_e
  \frac{Z_H^{\varnothing}}{Z_G^{\varnothing}}.
  \]
  For a stopped \(0v\) prefix inside a \(0x\)-sourced current, the residual source is \(vx\). The second independently sampled current retains its graph \(G\), although the event is restricted to \(H\).
* Deleting unused edges increases the prefix weight. Differentiation in an unexplored edge gives \(G_H(e)-G_G(e)\le0\); for an explored even edge it gives \(\tanh J_e-G_G(e)\le0\). This proves the needed free-boundary monotonicity directly. The valid first-target concatenation and one-edge factor give a total first-exit weight at most \(\beta G_S(0,u)\).
* The old event excluding later boundary hits implies, rather than equals, the corresponding event from \(v\) restricted to \(H\). Switching in the pair \((H,G)\) leaves the second graph unchanged. The reverse side retains the indicator of a connection in \(H\). Summing last-hit labels yields a boundary-reaching probability at most one; it is not an identity with one.

These checks repair the notation/equality slips visible in the primary HTML around (6.8)–(6.10) and the residual-source label in (5.53). They suffice for (RF). The square-cycle diagnostic correctly explains the first-target issue but is not a counterexample to (RF).

For fixed \(L\), the left event is a cylinder event: stop on the first hit of the boundary. The right side is a finite sum. Thus the free infinite-volume limit of (RF) needs only local current/spin convergence at this fixed scale; it does not need the full-record finite-component theorem used above.

## 8. What (RF) does and does not close in dimension three

Define, at criticality,

\[
J(S)=\sum_{u\in S,v\notin S,u\sim v}
\beta_cG_S(0,u)G(v,0),
\qquad
J_*(L)=\inf_{0\in S\subset\Lambda_{L-1}}J(S).
\]

At fixed integer \(L\) the infimum is over a finite collection of finite sets. One takes the free outer-volume limit for each such set first. Translation, adding an independent vacuum current, and a boundary union bound yield the peer's single-vacuum annulus bound \(C n^2J_*(R-n)\). Combining it with the complete-record coupling gives the stated remote-source annulus bound

\[
\mu_{uy}(\mathcal A(n,m))
\le Cn^2J_*(m-n)
+C_\kappa n^2(m-n)^{-\kappa},
\qquad \kappa<1/3.
\]

A useful quantitative decay estimate for \(J_*\) in dimension three remains missing. Replacing \(G_S\) by the full-space correlation and using only the infrared bound gives an order-one surface estimate. The primary high-dimensional set-selection lemma is stated for \(d>4\), with a separate logarithmic adjustment for \(d=4\). Neither supplies the missing three-dimensional decay. The current identities therefore provide new exact reductions and couplings, but no new macroscopic response contraction or positive Binder anchor follows without an additional estimate.

## 9. Primary source checkpoints and limitations

* D. van Engelenburg, C. Garban, R. Panis, F. Severo, *One-arm exponents of the high-dimensional Ising model*, [arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1), 27 October 2025. Accessed the full relevant text of Definition 5.6, backbone identities (5.13)–(5.17), stopped-prefix passage (5.50)–(5.58), and Lemma 6.1 with (6.3)–(6.10). Lemma 2.17 and Remark 2.18 were checked for dimension restrictions. The finite reconstruction above is independently verified; no whole-paper high-dimensional result is adopted for three dimensions.
* R. Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 3.1, was reopened for the simultaneous escaping-endpoint quantifier; Theorems 1.3–1.4 were checked for the high-dimensional comparison's scope. This refresh does not newly reprove the complete IIC construction or the susceptibility-amplitude theorem. Their use is separated from the direct finite arguments above.
* Metadata correction for the retained DCP input: [arXiv:2404.05700v2](https://arxiv.org/abs/2404.05700v2) lists Hugo Duminil-Copin and **Romain Panis**. A previous source manifest's different first name for Panis must be corrected on integration; its mathematical input is unchanged.

The review approves the finite source transformations, their stated localized infinite extensions, the native double-IIC criterion, the explicit multiple-source budget, and the repaired finite return-flux inequality. It does not promote the missing double-IIC connection, rare-event cancellation, or three-dimensional return-flux decay to established facts.
