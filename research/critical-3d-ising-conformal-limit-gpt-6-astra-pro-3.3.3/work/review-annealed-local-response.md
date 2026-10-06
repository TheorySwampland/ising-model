# Independent review of annealed local source response

Reviewed 2026-10-06. Inspected [annealed-domain-mixing.md](annealed-domain-mixing.md), including Theorems 1–3, (U1)–(U7), (O1)–(O7), the erasure law, and the actual-model essential-supremum lower bound (27). The reviewed version before the subsequent outside-cluster swap supplement has SHA-256 fd47174c30df8fad02d3c5957831895b9c2fbb770b9873be6589d194c197c417. Section 7 below independently verifies that supplement's mathematical statement and its infinite-volume passage.

**Verdict.** The finite annealed inequality, uniform critical bridge escape, fixed-window source continuity, and the specific global one-edge occupation covariance limit are valid under the stated actual-model hypotheses. The outside-cluster swap also gives quantitative local total variation convergence of a two-source current to the vacuum current. None of these results supplies a first-order response or a conformal Ward identity. No mandatory correction remains in the inspected proofs.

## 1. The window need contain only the moved endpoints

The point requiring care in (6) is that \(r\) need not belong to \(W\). Under the current with sources \(\{u,r\}\), these two sources lie in the same positive-current component. Thus if the union cluster of \(s\) avoids \(W\), it also avoids \(r\), because \(u\in W\). A deterministic cluster \(C\) that avoids \(W\) but contains \(r\) has zero weight on both sides of (6): the left has its explicit source-avoidance indicator, and the right is impossible. The same reasoning applies after moving \(u\) to \(v\).

The finite cluster factorization follows by separating internal, crossing, and exterior edges. Crossing counts are zero. For clusters avoiding the first source pair, the internal sums are identical in the reference and sourced laws, and the exterior partition functions have the displayed quotient. There is no conditional probability normalized by the small vacuum deletion probability at this stage.

For any fixed second current, the event that the \(s\)-cluster hits \(W\) is measurable with respect to first-current edges not wholly in \(W\): stop a witnessing path at its first entry. Integrating the independent second current preserves the exterior total variation bound. Since both \(h_A,h_{A'}\) lie in \([0,1]\), their difference on the exceptional event has absolute value at most one. This verifies the coefficient one in (4), with the stated supremum-over-events convention for total variation.

The rooted switching ratio (8) and first-entry argument then give the boundary sum (9). This is a separator estimate; the proof neither asserts a Markov property of the rooted cluster nor replaces its occupation probability by a wired magnetization.

## 2. Source and infinite-volume audit

The primary inputs were checked in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.2, footnote 3, (3.10)–(3.11); Proposition 5.1; Proposition 5.3; (5.37), Corollary 5.8 and (5.39); and Appendix A.3, Proposition A.6. These supply, respectively, finite-source infinite-current connectivity, MMS, positive axial spectral measures, and the critical two-point bounds used here. The argument uses those dimension-applicable statements, not the paper's four-dimensional Gaussianity theorem.

For each fixed finite cluster \(C\), its exact-cluster event is local. Deletion of its incident edges is a bounded local spin reweighting with a strictly positive denominator. Therefore the finite factorization passes to the free infinite-volume law one \(C\) at a time. The absence of infinite positive paths for the union implies finite components on the locally finite lattice. Summation over finite \(C\) is consequently exhaustive. This order avoids a false interchange involving a growing hole.

Source-pair connectivity in the infinite law follows as well: a finite component cannot contain exactly one source. In particular the argument excluding \(r\) from the cluster remains valid after taking the free-box limit.

[Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, (2.10), is used with a fixed inner window and one near/one far source pair. Its three-dimensional window choice is qualitative. The note correctly applies it only to the first current. The unrelated \(st\)-current is independent randomization of an allowed exterior event; it is not declared to satisfy Panis's source geometry.

For \(W=\Lambda_{N+1}\), any nearest-neighbor edge not wholly in \(W\) has both endpoints outside \(\Lambda_N\). This checks the otherwise easy one-layer mismatch. The order \(n,\epsilon\), then \(N,W\), then escaping sources is essential. No finite-volume-uniform version of Panis's theorem, prescribed power choice of \(N\), or rate of the three-dimensional mixing modulus is introduced.

## 3. Spectral interpolation and the uniform bridge bound

The log-convexity used in (16) applies at all integer separations. Appendix A.3 obtains positivity of the one-step transfer operator from mid-edge reflection positivity. A representation for even separations alone would be insufficient, but that is not the input used here. Alternatively one may prove the inequalities below criticality and pass them to criticality. For fixed free-state correlations, the latter passage follows by commuting the increasing suprema over finite boxes and \(\beta<\beta_c\), using finite-volume continuity.

In (16), \(2\theta-1<0\), so the lower bound on \(f(KR)\) must be inserted in that factor. Doing so gives the exponent \(-2\theta\) exactly. The crude upper and lower critical powers alone would not give this decay; the interpolation inequality is substantive.

The reproduced additive gradient argument (U2)–(U3) is also sound. For the finite two-site transverse test, \(w_j=f(j)+v_j\) has a positive spectral measure. The elementary bound

\[
e^{-ja}(1-e^{-a})\le \frac2j e^{-\lfloor j/2\rfloor a}
\]

gives the displayed estimate on \(w_j-w_{j+1}\). MMS makes both individual differences nonnegative, so it also bounds \(v_j-v_{j+1}\). The two diagonal reflections bracket a transverse neighbor between the longitudinal neighbors. Zero-offset reflection planes give equality by symmetry, and ties among maximal coordinates cause no exception. Applying the longitudinal estimate at \(j=n-1,n\) gives the conservative constant \(16/n\) with the stated floor. Only finitely supported transverse tests are used; no bound on the mass for an arbitrary infinite transverse test is needed. The questionable relative ratio in ADC (5.45) is never used.

For the disparate-scale part of Theorem 3, the coordinate path from \(t\) to \(t-s\) has length at most \(3m\), and every partial displacement has norm at most \(m\). Its distance from zero is thus at least \(M-m\ge M/2\). The factor \(96m/M\) in (U4) follows directly. Multiplication by \(G(s)\le C/m\) cancels that path length before the remaining ratio is estimated.

With \(\ell=\lfloor M/16\rfloor\), the inequalities

\[
\lfloor M/8\rfloor\ge2\ell,\qquad 6M\le192\ell
\]

give the ratio direction in (U6) correctly. The choice \(\theta=1/191\) satisfies

\[
2\ell=(1-\theta)\ell+\theta\,192\ell.
\]

Consequently

\[
\frac{f(2\ell)}{f(192\ell)}
\le f(\ell)^{1-\theta}f(192\ell)^{\theta-1}
\le C\ell^{1-\theta}.
\]

The result is \(q\le C/m+CM^{-\theta}\le C'm^{-\theta}\). The comparable-scale branch uses \(K=18\) and gives the stronger exponent \(2/35\). Bounded small distances are absorbed using the probabilistic bound \(q\le1\). Thus (U1) really is uniform over the ratio of source distances, and is not restricted to comparable configurations or a sequence of regular scales.

## 4. The occupation identity legitimately applies to the global event

The finite factorial identity (O5) has the correct normalization:

\[
\rho=\frac{G(v-r)}{G(u-r)},\qquad L_e=\frac{n_{1,e}}{J\rho},
\qquad \mathbb E L_e=1.
\]

Removing one count on \(e\) toggles the first source pair from \(ur\) to \(vr\), and its partition-function ratio is precisely \(\rho\). The displayed parity-conditioned Poisson moment bound is uniform in volume and source set. Together with the GKS bounds on \(\rho\), it permits passage for bounded cylinder functions by uniform integrability.

After that passage, both sides of (O5) define probability measures. Equality on cylinders extends by the monotone class theorem to bounded measurable functions, including the nonlocal connection indicator. This is stronger and more precise than an unsupported assertion that global connection events converge under weak current convergence with an occupation weight.

Under the target source law, \(v\) and \(r\) are already connected. Adding \(e=\{u,v\}\) creates the cross-connection exactly on \(E^c\cap\{u\in C_s\}\). On this event \(C_s\) avoids the target first source pair, so the cluster factorization and \(h_{vr}\le1\) bound its probability by the reference rooted ratio. This verifies the sign, coefficient, and reference law in (O2)–(O3).

Equation (O7) is therefore an actual-model \(o(1)\) result for this particular global occupation covariance. The generic port-decoder modulus in [the port note](port-buffer-occupation-response.md) is no longer needed for that conclusion. The estimate still gives no \(o(1/L)\) bound.

## 5. Erasure law and essential supremum

Conditional on a finite reference cluster \(C\), the first current outside \(C\) is a vacuum current on the deleted graph. Erasing its internal current therefore gives exactly the deletion-conditioned law, with density \(\mathbf1_{F_C}/\delta_C\) relative to the original vacuum law. Averaging yields (23). The original and erased currents agree on a fixed edge set \(D\) whenever \(C\) avoids its endpoint set, giving (24) with no factor two. In infinite volume, positivity of each fixed-hole probability and Tonelli justify the density normalization.

For (27), each possible cluster contains a path between \(s,t\). Its incident-edge count is at least their graph distance, so the fixed-hole upper bound on \(\delta_C\) makes \(1/\delta_C\) at least the displayed exponential. Almost sure finiteness provides a finite deterministic \(D\) capturing more than half the cluster mass. The vacuum event \(F_D\) has strictly positive probability by bounded local reweighting. On that one event, all terms with \(C\subset D\) contribute their full inverse deletion probability. The lower bound on the essential supremum follows.

The witnessing event may be extremely rare. The note correctly infers neither a lower bound on a finite \(L^p\) norm nor failure of local total variation convergence. The path example independently checks the finite erasure density and its normalization, but is not used as a counterexample to a homogeneous critical-lattice statement.

## 6. Scope of the proved regularity

For a fixed source window the argument proves source-change continuity after the other sources escape. It also permits an unspecified slowly growing window by diagonalization. Dividing a one-step difference by the lattice spacing or summing a macroscopic number of such differences is a new operation requiring an additional estimate. In particular, symmetric differences do not automatically improve an absolute modulus to first order.

The scalar-array example

\[
b_L(k)=\frac12+L^{-1/4}\sin(k/L^{1/4}),\qquad L\ge256,
\]

makes this logical gap explicit. It is uniformly bounded in \([0,1]\), converges uniformly to \(1/2\), and satisfies

\[
\sup_{|k-k'|\le n}|b_L(k)-b_L(k')|
\le nL^{-1/2}\longrightarrow0
\]

for every fixed \(n\). Nevertheless its physical central first difference is

\[
\frac L2\,[b_L(1)-b_L(-1)]
=L^{3/4}\sin(L^{-1/4})\sim L^{1/2}.
\]

This is only a counterexample to a proposed implication from zeroth-order continuity; it is not an Ising observable or a counterexample to conformal covariance. Additional signed transport structure or suitable derivative compactness must be proved in the actual model. Even existence of limiting derivatives would still leave their conformal Ward combination to be identified.

## 7. Independent verification of the outside-cluster swap supplement

There is a stronger local consequence than the erasure statement. Under

\[
Q=\mu_\varnothing\otimes\mu_B,\qquad B=\{s,t\},
\]

let \(C=C_s\). Keep both currents inside \(C\), and exchange them on every edge with both endpoints outside \(C\). Crossing counts are already zero. Denote the transformed pair by \((n'_0,n'_B)\).

In a finite graph, conditional on \(C_s=C\), the internal constraint involves only the internal pair, while the two exterior currents have independent, identical vacuum laws on \(G\setminus C\). Thus the exchange preserves the conditional law, and hence preserves \(Q\). It preserves the union current and its source cluster. The transformed second current still has sources \(B\).

For any deterministic finite edge set \(D\), the variables \(n'_B|_D\) and \(n_0|_D\) agree whenever \(C\cap V(D)=\varnothing\). Their marginals are respectively the sourced and vacuum current restrictions. The coupling inequality gives

\[
\left\|\mu_B|_D-\mu_\varnothing|_D\right\|_{\rm TV}
\le Q(C_s\cap V(D)\ne\varnothing)
\le\sum_{z\in V(D)}\frac{G(z-s)G(z-t)}{G(s-t)}.
\tag{R1}
\]

For a precise infinite-volume passage, fix a finite \(C\) and a bounded cylinder function \(F\) of the pair. The finite identity

\[
\mathbb E_Q[\mathbf1_{\{C_s=C\}}F\circ S_C]
=\mathbb E_Q[\mathbf1_{\{C_s=C\}}F]
\]

passes under free-box convergence: both the exact-cluster event and the relevant coordinates of \(F\circ S_C\) are local. Sum over all finite \(C\), which exhaust probability one. This proves preservation of the infinite pair law first on cylinders and then on all bounded measurable functions. It does not assume continuity of the random-cluster-dependent exchange as a global map.

Applying Theorem 3 to (R1) proves quantitative local vacuum convergence of the full two-source current law whenever both sources recede, uniformly in their relative geometry. For a fixed \(D\), the bound is \(C|V(D)|m_D^{-1/191}\), where \(m_D\) is the minimum distance of either source from \(V(D)\). This conclusion does not use Panis's source-change mixing.

The construction is an elementary exchange of conditionally identical exterior currents. Its prerequisites are the same cluster factorization and finite-component statement already audited above; it is distinct from merely identifying an erased vacuum law. No claim of literature priority is made. Its local estimate does not bound a general observable involving the source cluster itself, nor does it upgrade the global four-source response to first order.

## 8. Final adaptive review: full source law, local insertions, and bond defects

The completed (S1)–(S7) supplement was inspected at SHA-256 ade5509a74be4f5047ea079c38ec7e07ae8e575b0a5c4142fef478f5ce4bbf7a. Its full-count coupling agrees with section 7 above and passes. The direct finite involution preserves individual source sets, product weights, and the union support; the stated fixed-cluster cylinder argument is a valid infinite passage.

For (S4)–(S5), summing each count parity produces its hyperbolic-cosine factor and a parity weight \(t_e^{\eta_e}\). Toggling the fixed edge set \(F\) multiplies that weight by exactly \(\prod_{e\in F}t_e^{1-2\eta_e}\) and changes the boundary by \(\partial F=A\). Hence

\[
\mathbb E_{\mu_B}\Psi_F
=\frac{Z_{A\triangle B}}{Z_B}
=\frac{g_{A\triangle B}}{g_B}.
\]

The insertion is a bounded cylinder function because the support is fixed and the original couplings are strictly positive. Its infinite-volume identity therefore needs no tail argument. The estimate for differences of its expectations is its oscillation times the supremum-over-events total variation; there is no missing factor two. Linearity extends this to every fixed real local even observable, including signed Walsh coefficients. The constant term needs no support and has zero error.

For the positive bond weight \(W\), the perturbed correlation has normalization

\[
\frac{G^{\rm def}_{st}}{G_{st}}
=\frac{\mathbb E_{\mu_B}\Psi_W}{\langle W\rangle},
\qquad
\mathbb E_{\mu_\varnothing}\Psi_W=\langle W\rangle.
\]

Thus (S7) has the correct denominator. It is strictly positive and independent of the remote pair. Bounded local spin reweighting constructs the specified finite-defect free-state limit directly. It does not require uniqueness on arbitrary punctured graphs, or the perturbed couplings to remain ferromagnetic for the algebraic identity.

An explicit insertion confirms the finite Walsh construction. If
\(W=\exp(\sum_{e\in E_0}\delta J_e\sigma_{e^-}\sigma_{e^+})\), then one may take

\[
\Psi_W(\eta)
=\prod_{e\in E_0}
\left[\cosh(\delta J_e)+t_e^{1-2\eta_e}\sinh(\delta J_e)\right].
\tag{R2}
\]

Expanding over subsets of \(E_0\) gives the same parity toggles, including coincident spin monomials. Its even-parity factor is \(\cosh(J_e+\delta J_e)/\cosh J_e\), and its odd-parity factor is \(\sinh(J_e+\delta J_e)/\sinh J_e\). In particular the insertion is nonnegative when the resulting bonds remain ferromagnetic; positivity of the insertion itself is not needed by the oscillation estimate.

The constants in (S7) depend on the number, strengths, and placement of the changed bonds through this insertion and its chosen finite support. Formula (R2) makes that dependence explicit but does not remove it. Theorem 4's bound is applicable to any specified finite observation set and can be used along a growing sequence only if its size times the bridge bound tends to zero. For spin or defect observables, the oscillation and the denominator must also be controlled along that sequence. No claim uniform over arbitrary growing defects, local renormalizations, or random holes follows from the fixed-observable corollary.

**Final verdict.** No mandatory correction was identified in (S1)–(S7). The new local-current and finite-defect conclusions are valid actual-critical-lattice consequences with the stated support restrictions. They retain the distinction between a sufficient pointwise response rate and a possible weak signed Ward argument.

**Final readback.** The completed main note was reread at SHA-256 936bcfd05a55896cc553b6a9917a653469c0f4f0e7fbf7e591d83e43165bd9dc. Its final bond insertion product agrees with (R2), permits the support choice \(D_W=E_0\), and has the stated even/odd parity factors. The saved-checker instructions use the script's actual output argument and distinguish support/parity coupling disagreement from full-count coupling. Equality of projected count-law and parity-class TV is justified because each local class carries the same conditional count kernel in both source ensembles, on disjoint class supports. These amendments introduce no new infinite-volume or growth-support assumption and leave the verdict unchanged.
