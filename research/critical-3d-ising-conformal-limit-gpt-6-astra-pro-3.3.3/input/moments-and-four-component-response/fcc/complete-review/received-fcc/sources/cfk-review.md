# Independent review of current–FK completion

Unit: Ising 3.3.6. Reviewer: endpoint-bridge lane. Reviewed the complete [current–FK manuscript](../../../../mce/review-preparation/received-mpc/prior-selected/sources/peer336/work/current-fk-completion.md), equations (F1)–(F23), including the separate fixed summable-source extension and the final priority/source paragraphs.

**Verdict: PASS.** No mathematical correction was requested. The review establishes the claims in their stated scope, without asserting that the information constants are optimal.

The reviewed versions are:

- Final canonical manuscript SHA-256: 7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5.
- Mathematical freeze including (F21)–(F23): a89b1aab211de69e305dfc4da78c51737ed21282bfbdc97db8680c940d5ab23c.
- Initial mathematical freeze, covering (F1)–(F20): f07c7588d1ccbe406f55b2fb0fbfa843893a781aa7dd17529d2123e1ba88575e.

The final canonical version adds priority/source and review-status text; the mathematical arguments reviewed at the two earlier freezes remain unchanged. The canonical text was read and its hash checked.

The reviewer did not develop the hidden-mark density, its information bounds, the integer-current limit, the tail transfer, complete-component convergence, or the summable-source argument. Before this manuscript existed, the reviewer performed only [the external single-current-to-FK source audit](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/source-variance-literature-note.md), corresponding to the credited input (F4). That earlier source check is disclosed and is not counted as independent development of the new argument.

## 1. Binding and matching the frozen FK input

The exact predecessor object is [colored-cluster-nonpercolation.md](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md), at commit 11f4cb071a9f4fc96087f31676fd34b64c152979, Git blob 8dfdf81a30e2053922c3c384df079fff39ef6fc7. The GitHub plugin returned that exact blob. The local copy in source-query was compared against its complete returned contents: it has one additional terminal newline and otherwise identical text.

The relevant integrated weight, local two-spin/coin construction, finite-energy map, nonpercolation proof, and typed root-cluster total-variation passage were read. The unrelated sparse-defect conclusions were not reused or re-reviewed.

Here is the direct check that the frozen measure is exactly the manuscript's base law. Given the two original spins, write \(q=\sigma\tau\). On an agreement edge, the spin weight is \(e^{2J_e\sigma_u\sigma_v}\). The FK coin is eligible precisely when \(\sigma_u=\sigma_v\), and opens with probability \(1-e^{-4J_e}\). An eligible closed edge and an ineligible agreement edge both have weight \(e^{-2J_e}\). An open edge has weight \(e^{-2J_e}(e^{4J_e}-1)\). Edges with different endpoint allocations contribute one and remain closed.

Consequently a valid pair \((q,\Omega)\), after summing all spin signs, has probability
\[
\frac{2^{k(\Omega)}}{(Z_J^{\rm spin})^2}
\prod_{e\in H(q)}e^{-2J_e}
\prod_{e\in\Omega}(e^{4J_e}-1).
\]
All vertices, including isolated vertices of either allocation, occur in the component count. At \(J_e=\beta_c\) this is precisely frozen equation (1). The plus eligibility condition is equality of the nonzero rotated-plus spins; the minus condition is its rotated-minus counterpart. The two cases are disjoint. Thus neither a different FK bond parameter nor a different allocation marginal has entered.

The frozen proof applies Burton–Keane to the integrated plus-bond marginal, after proving its two-sided finite energy by a bounded local modification. The insertion map changes at most eleven edge indicators and has at most \(2^{13}\) preimages; its component-count loss is at most one. The displayed lower bound and the closing bound therefore have the stated uniform scope. Local expectation inequalities pass to the infinite marginal and then to conditioning on all other edges.

The subsequent argument first bounds finite-path connection events by \(G_c(x,y)/2\), without assuming convergence of an unrestricted connection. Uniqueness of an infinite plus cluster and the spatial second-moment estimate then combine with critical two-point decay to rule it out. Color interchange proves the minus statement. Finally, complete finite typed-cluster events are local and their limiting masses sum to one, giving joint total variation on the countable cluster space.

This proof chain supplies exactly the three inputs listed in manuscript Section 5. Since an open edge cannot change allocation color, a union component is one typed component. No uniqueness theorem is applied to the union, and finiteness of allocation domains is not assumed.

## 2. Integer normalization and the marked FK output

The source constraints and original ordered mark law were kept throughout the reconstruction. For a fixed pair, set \(A=\{x\}\triangle\{y\}\). For a total current \(N\) with \(\partial N=A\), splitting labeled edge copies between \(n_1\) and \(n_2\) gives
\[
\sum_{\substack{n_1+n_2=N\\\partial n_1=A,\ \partial n_2=\varnothing}}
\mathsf w_J(n_1)\mathsf w_J(n_2)
=2^{-|V|+k(N)}\mathsf w_{2J}(N).
\]
Multiplication by the fair component-color probability \(2^{-k(N)}\) leaves a joint weight proportional to
\[
\mathsf w_{2J}(N)\,
\mathbf1_{\{\partial N=A,\ \operatorname{supp}N\subset H(q)\}}.
\]
This verifies (F3) at the level of the total integer current, including its factorial weights. Its conditional law is the single current at \(2J\) on \(H(q)\). The two-source feasibility event is automatic on this conditional current law.

The external augmentation in (F4) was previously checked directly in ADTW, Section 3.2, Theorem 3.2 and proof, with its normalization from Proposition 3.1. The newer HJK v2 equation (4) and Proposition B.32 agree. Substitution \(L=2J\) gives the augmentation probability \(1-e^{-2J_e}\) and target FK parameter \(1-e^{-4J_e}\) in (F5). No additional integer current is sampled.

For a positive-probability original pair, the three factors are
\[
\frac{w_xw_yG_J(x,y)}C,\qquad
\frac{G_{H(q),2J}(x,y)}{G_J(x,y)},\qquad
\frac{\mathbf1_{\{x\leftrightarrow y\text{ in }\Omega\}}}
{G_{H(q),2J}(x,y)}.
\]
Their product is exactly the density in (F7). Conditional zero-correlation fibers have zero source mass. Zero-probability original pairs on disconnected finite graphs are omitted, as in the inherited current-color theorem; the critical boxes themselves are connected.

For repeated marks \(A=\varnothing\), both conditional source-event correlations are one and \(x\leftrightarrow x\) is automatic. The marked vertex and its component remain in the sample. Hence the diagonal contribution is \(w_x^2/C\), not zero.

Summing (F7) over all ordered marks yields \(\rho=C^{-1}\sum_DW_D^2\). Conditioning the marked component's fair sign to be plus or minus inserts \(2\mathbf1_{\{q_x=\pm\}}\), giving \(\rho_\pm\). The augmentation does not change the probability \(1/2\) of that sign: it is a conditional sampling kernel, not a reweighting of the original current-and-mark record. This proves (F8)–(F10) with the stated original normalizers.

## 3. Full FK information and its scope

Given \(q,\Omega\) under the base joint law, the first-replica signs are independent fair signs on the FK components. Thus the conditional second moment of \(X\) is \(\sum_DW_D^2\). Restricting \(X\) to the plus or minus allocation gives the two other conditional moments in (F11).

The claimed second-moment constants follow as
\[
\mathbb E_{\mathcal B}\rho^2
\le\frac{\langle X^4\rangle}{C^2}
=3-2\delta,
\]
and
\[
\mathbb E_{\mathcal B}\rho_\pm^2
\le\frac{4\mathbb EP_\pm^4}{C^2}
=\frac{\langle X^4\rangle+3C^2}{2C^2}
=3-\delta.
\]
The fourth moment of \(P_+\) follows by expanding \((X+Y)^4/16\), using independence of the two original replicas and their vanishing odd moments. Flipping the second replica gives the same formula for \(P_-\).

For any density \(h\) of mean one,
\[
D(h\mathcal B\Vert\mathcal B)
=\mathbb E_{h\mathcal B}\log h
\le\log\mathbb E_{\mathcal B}h^2,
\]
so (F12)–(F13) are valid. The estimate for the coloring marginal \(m\) is not transferred to the finer output merely by projection. The manuscript instead supplies its own valid conditional-moment argument for the constants it claims.

For every integer \(k\), Wick domination applies directly to \(X\). For \(P_+\), it applies on the disjoint union of the two original ferromagnets with nonnegative coefficients \(w_x/2\) and variance \(C/2\). The replica flip handles \(P_-\). Conditional Jensen then gives (F14), including the stated exponential ceiling by a nonnegative power-series sum.

These are likelihood bounds after the marks and the integer record are hidden. The reference measure is the full base allocation/FK law. The statements do not place the original sourced integer record in the vacuum parity sector and do not claim a finite relative entropy for that full integer record.

## 4. The original critical current law is fixed before components

For a finite edge set \(F\), multiplying the current weights by \(\prod_{e\in F}z_e^{n_e}\) replaces \(J_e\) by \(J_ez_e\) on those edges. The current/spin partition identity then gives (F15) exactly; no FK limit is used in this step.

The numerator in (F15) is a bounded local spin observable even though it contains the insertion \(\sigma_A\). The denominator converges and is bounded below. For a distinct fixed source pair, retaining a fixed joining path gives the positive lower bound \(\prod_{e\in\gamma}\tanh J_e\) in all sufficiently large boxes. For the empty source, the denominator is one.

Shifting the count of one edge down by one verifies
\[
\mathbb E n_{uv}
=J_{uv}\frac{\mathcal Z_{A\triangle\{u,v\}}}{\mathcal Z_A},
\]
which is (F16). Each spin correlation in its numerator is at most one. The resulting uniform first-moment bounds give tightness on every finite \(\mathbb N^F\). Every subsequential limit has the generating function prescribed by (F15), which determines its probability mass function uniquely. Thus the full finite-edge law converges, and consistency supplies the prescribed infinite free current law.

On a countable discrete finite-edge state space, this convergence to a probability law also gives total variation of those finite-edge distributions. In particular indicators of positive support, zero boundary counts, and finite-edge exit events can be passed without a continuity ambiguity caused by unbounded multiplicities.

The source constraints pass at each lattice vertex because it has finitely many incident edges. Conditional independence of the two original currents passes to their product laws. Finally the finite original mark mixture passes with its convergent pair probabilities. This establishes the precise \(\mathcal Q_{w,c}\) used later, without having asserted convergence of global component connectivity.

## 5. Tail transfer and complete current records

Every support component of \(N\), not only the marked one, lies in an augmented FK component. If a current component rooted in a fixed finite \(T\) leaves \(B_L\), the corresponding FK exit event therefore occurs. Its augmented marginal has density \(\rho_\Lambda\). Applying Cauchy–Schwarz with the proved full-output second moment gives (F17) in the unchanged original current law.

This is an average over the original mark law before the estimate. Revealing a particular pair and paying its reciprocal correlation would be a different calculation. No such factor is present here.

For fixed \(L\), the exit event is determined by the finitely many edges inside \(B_L\) and its crossing edges: take the first exit of a witnessing path. The same description works for the integer-current support. Therefore both event probabilities in (F17) pass through established local convergence. The fourth spin moment also passes, so the coefficient tends to \(\sqrt{3-2\delta_c}\). This proves (F18) with the order
\[
\Lambda\uparrow\mathbb Z^3
\quad\text{at fixed }w,T,L,
\qquad\text{then }L\to\infty.
\]
The base exit probability vanishes by the credited typed-FK nonpercolation. Taking a countable union over roots excludes every infinite component of the original sourced-plus-vacuum union.

A specified finite complete current component is determined by internal support connectivity and zero total counts on its full ambient edge boundary. This is a finite-edge event. Joint specifications at finitely many roots and fixed original marks remain local. The limiting components are finite almost surely, so these probabilities sum to one on the countable record space. Pointwise mass convergence therefore implies the total-variation statement (F19).

The extension to both original integer currents on every internal edge is valid. The additional count specifications still concern only finitely many edges, and a zero total boundary count forces both original nonnegative current counts there to be zero. Each complete record lies in a countable space, and every limiting internal multiplicity is a finite integer.

One can also append an arbitrary fixed finite set of integer observations by including all their edge endpoints among the roots. An observed edge is then either internal to one of the recorded components or joins distinct components, in which case both counts are zero. This supplies explicitly the joint finite-integer convergence used in Section 9.

These arguments preserve repeated marks, coincident components, complete boundaries, and the two separate integer records. They do not prove full infinite-configuration total variation as the outer volume changes.

## 6. Actual component coloring and the infinite FK density

The independent fair coloring of the actual infinite current sample is a measurable kernel on its countable collection of finite components. For finitely many color observations and the marked sign, the kernel depends only on the connectivity equivalence relation among the observed vertices and original marks. Their complete records converge in total variation by (F19), so this exact kernel passes to the limit, also jointly with finite integer observations.

The two distinct source marks are still in one complete limiting union component. This follows directly from (F19), or from the local source constraints and the even number of boundary sources in a finite component. The marked sign is consequently the same sign used by the finite experiment.

The local spin formulas (CC23) then identify the output of this actual coloring as \(m\mu\), with sign-conditioned outputs \(f\mu\) and \(g\mu\). Cylinder tests determine these full allocation laws. This proves (F20), and justifies using (CC21)–(CC22) for actual infinite occupation and whole-union connection events.

The additional Bernoulli kernel is local in \(q,N\) and the independent edge coins. It therefore passes to the same joint infinite law. To identify its FK output density, the manuscript uses the correct additional step: complete base FK components rooted at the finite source support converge in total variation.

For precision, marginal component total variation alone is not being multiplied by an arbitrary unrelated observable. On a finite family of complete typed-cluster states, each state indicator times a bounded local allocation/FK observable is itself local, so its expectation converges. The discarded states have small total mass; at fixed source, \(\rho_\Lambda\) is uniformly bounded and \(\rho_{\pm,\Lambda}\) have the analogous bound with a factor two. This proves the required product-expectation convergence.

The resulting law is exactly \(\rho\mathcal B_c\), with the two fixed-sign variants. All fixed-source likelihood moments pass by the same finite-state truncation. The entropy integrands use the continuous convention \(u\log u=0\) at zero and are bounded on the relevant compact density interval. Normalization and all claimed information bounds therefore survive.

No statement that the infinite agreement graph has finite components, or that its conditional current law is a monotone domain limit, is needed.

## 7. Independent check of the summable-source extension

Let \(w\ge0\) be nonzero and summable, fix \(A_0\) with \(c_0=\sum_{x\in A_0}w_x^2>0\), and let \(A\supseteq A_0\). In the same background, all omitted terms in the ordered-pair sum for \(C-C_A\) are nonnegative and at most \(w_xw_y\). This proves
\[
0\le C-C_A\le W^2-W_A^2,\qquad C_A\ge c_0,
\]
and \(X_{w^A}\to X_w\) uniformly. No background coupling or domain is changed by this truncation.

The conditional current kernel given \(x,y\) is independent of the choice between \(w\) and \(w^A\). Hence \(\mathcal Q_{w^A}=\mathcal Q_w(\,\cdot\mid x,y\in A)\), and that event has probability \(C_A/C\). On the full marked space its indicator gives the lower bound for total variation, while the density \(\mathbf1_{\{x,y\in A\}}/(C_A/C)\) gives the matching upper bound. Thus (F22) is exact under the manuscript's convention:
\[
\|\mathcal Q_w-\mathcal Q_{w^A}\|_{\rm TV}
=1-C_A/C.
\]
The stated bound remains uniform for finite boxes containing \(A\), after using \(w\mathbf1_\Lambda\) there. It also holds for the complete infinite marked-current record in a fixed background. Appending common coloring or augmentation kernels is legitimate.

For each fixed pair \(x,y\), its original two-current law has finite components: choose any finite nonnegative source giving that pair positive probability and use the already proved finite-source nonpercolation. The resulting countable original-pair mixture therefore has finite components almost surely as well.

For a complete-record observable including random marks, the finite-to-infinite recovery has the rigorous three-term bound
\[
\begin{aligned}
\|L_\Lambda(w)-L_c(w)\|_{\rm TV}
&\le
\|L_\Lambda(w)-L_\Lambda(w^A)\|_{\rm TV}\\
&\quad+\|L_\Lambda(w^A)-L_c(w^A)\|_{\rm TV}
+\|L_c(w^A)-L_c(w)\|_{\rm TV}\\
&\le
2\frac{W^2-W_A^2}{c_0}+o_{\Lambda\to\infty}(1).
\end{aligned}
\]
Here the middle term is (F19), with the finite root set enlarged by \(A\). This covers the marked components, fixed additional roots, and their internal integer records. First take the outer-box limit at fixed \(A\), and then increase \(A\).

For a fixed FK configuration, the numerator difference in (F23) is
\[
\sum_{x,y}w_xw_y
\bigl(1-\mathbf1_{\{x,y\in A\}}\bigr)
\mathbf1_{\{x\leftrightarrow y\}},
\]
which lies between zero and \(W^2-W_A^2\). Each colored version has the stated additional factor two. The denominator bound \(C_A\ge c_0\) and convergence \(C_A\to C\) make the normalized density convergence uniform on the entire configuration space. The densities stay in the compact interval \([0,2W^2/c_0]\) at this fixed source.

Uniform density convergence therefore passes every fixed moment and relative entropy; uniform convergence of the spin sums passes \(C,\delta\) and the conditional-moment densities \(m,f,g\). It also identifies the full source output by the marked-space total-variation approximation.

In this extension, (F18) retains its own definition with fixed finite \(T\). One does not take \(T=\operatorname{supp}w\) when that set is infinite and then infer a vanishing root tail. Random marked-component completion is instead recovered through the finite-\(A\) truncation just described. The manuscript's fixed-source-first order has this scope.

## 8. Priority, adoption boundary, and final assessment

The separately prepared [peer-completion scope record](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-completion-peer-scope.md) was read. Its SHA-256 is 6f91ebfccc17e2e50da25db9d560fb215fcc0510eaf09fe5248ce4d0233415a9. It binds the earlier Ising 3.3.3 FE and ID manuscripts to commit 9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d:

- FE, work/fixed-source-current-exhaustion.md: blob ad7106aa37f4f4c93936551281544bfd02c55d45.
- ID, work/summable-critical-current-deletion.md: blob 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3.

That audit records broader fixed even-source/finite-hole completion scopes, complete internal integer records, and summable marked mixtures. The final manuscript correctly treats its (F19) and (F21)–(F23) as independent reconstructions of existing qualitative conclusions. This review does not issue another review vote on FE/ID, adopt their unreviewed proofs, or claim priority for current nonpercolation or full-record convergence.

The accepted proof here remains the independent route through the bound source-color/FK identity and the exactly matched frozen colored-FK input. The distinct interface consists of the hidden-mark full FK density and information bounds, the original source-averaged tail transfer, and their combination with actual infinite component coloring.

The augmentation preserves the original integers and source law while enlarging support by Bernoulli edges. Its containment is valid for upper-tail transfer; it does not transfer FK geometric lower bounds backwards to original current intersection. The common even fluctuation in the physical fourth-deficit identity remains unpaid. No macroscopic non-Gaussian amplitude, full-mesh scaling limit, exponent identification, or Möbius covariance follows from this completion theorem alone.

The review used independent algebra and limit arguments, exact source binding, and direct reading of the relevant proofs. No new numerical experiment or repeated tree test was needed.
