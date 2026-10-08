# Independent review of the higher-replica moment bound

Review date: 2026-10-08. This review began only after the complete seventeen-equation [source note](replica-remainder-moment.md) was declared ready. The reviewer did not participate in its development. Every displayed claim was reconstructed from the saved proof and the necessary accepted interfaces: the finite positive allocation law, the raw-spin pairing inequality with repeated labels, the critically dominated propagator bound, and the actual parity-source lift and local-score identity. A separate nonparticipating calculation checked the source-law transport (13)–(17), assuming the moment bound. No old proof, simulation, or verifier was rerun.

**Verdict: equations (1)–(17) pass within the stated original critical and cooled finite-window application.** No sign, coefficient, conditioning, or support defect was found. The proof does not use a centered-energy Wick inequality or an infrared bound at the induced coupling \(2J\). The source-law improvement uses the density ceiling, not merely its entropy consequence. Two scope clarifications requested during review are now explicit in the inspected source: the window estimate assumes \(\sup_R\|a^{(R)}\|_\infty<\infty\), and (16)–(17) retain finitely supported thermal fields. Their revised passages were read back after the narrow edits.

## Symmetrization and allocation

With the two original replicas fixed, the two auxiliary replicas are independent and have the same actual means \(m_e\). Hence

\[
\mathbb E[(Y_e^{(1)}-Y_e^{(1')})(Y_e^{(2)}-Y_e^{(2')})
\mid\sigma^{(1)},\sigma^{(2)}]
=(Y_e^{(1)}-m_e)(Y_e^{(2)}-m_e).
\]

Conditional expectation commutes with the finite weighted sum. Conditional Jensen then gives (4) with no factor loss and for arbitrary signed coefficients.

For one physical pair, the identity

\[
Y_e-Y_e'=2(s_{e_-}d_{e_+}+d_{e_-}s_{e_+})
\]

is exact. The accepted allocation theorem applies on the same finite free graph with arbitrary nonnegative edge couplings \(J_e\) and on-site coupling zero. Conditional color laws have couplings \(2J_e\), but this is used only for conditional independence, nonnegativity, and monotonicity; no critical propagator estimate is applied to those induced laws.

Each orientation term in a product of \(2n\) differences contains \(2n\) factors of each color. Its conditional first-color moment is an increasing nonnegative function of the allocation, and its second-color moment is decreasing and nonnegative. Repeated labels do not invalidate this statement: the occupancy indicator retains every touched vertex, while only the spin powers reduce modulo two. If a vertex is required in both colors, the product is zero. Allocation FKG therefore gives the upper product of marginal color moments, with the correct inequality direction for one increasing and one decreasing function.

Expanding a marginal color product into original spins has total absolute coefficient mass \(2^{2n}2^{-2n}=1\). The physical pair is the zero-field ferromagnet on a disjoint union of two copies, so the accepted raw-spin pairing inequality applies directly. Correlations between different copies are zero; within a copy, monotonicity bounds them by the homogeneous critical propagator. Every selected pair of endpoints belongs to the corresponding pair of edges, and hence is bounded by

\[
k(e,f)=\frac{2K}{1+\operatorname{dist}_\infty(e,f)}.
\]

For positive integer distance this follows from \(K/r\le2K/(1+r)\); for distance zero it follows from \(G\le1\le2K\). Coincident physical spin labels, shared endpoints, and repeated edge labels are all covered by these same bounds and the repeated-label pairing interface.

There are \(2^{2n}\) orientations and the product of the explicit coefficients in the difference identity is \(2^{2n}\). Each orientation is bounded by the square of the labelled pairing sum. Thus (6) has exactly the safe factor \(4^{2n}\), with nonnegativity established before taking any absolute coefficient bound.

## Four matching layers and spatial norm

The two difference fields introduced by symmetrization use disjoint replica pairs and are independent. Expanding the even power and replacing coefficient products by their absolute values gives (7), with prefactor \(4^{4n}\) and four pairing layers.

For one fixed quadruple of pairings, use the finite nonnegative measure on edge tuples having mass \(\prod_r|a_{e_r}|\). Hölder with four exponents equal to four bounds the integral of the product of the four matching kernels by the product of their fourth-power integrals. Each fourth-power integral factors over its disjoint matched pairs and equals \(\mathcal Q_4(a)^n\). Taking four fourth roots proves (8). This step neither requires positive definiteness of the edge kernel nor asserts a Gaussian process with that kernel.

The edge-shell count is safe. At distance zero, the union of the two endpoint incidence sets has at most twelve edges. A sup-norm shell of radius \(r\ge1\) about one vertex contains \(24r^2+2\) vertices. Two endpoint shells and the six incident edges per vertex give the bound \(288r^2+24\). Dividing by \((1+r)^4\) and summing gives

\[
\sup_e\sum_fk(e,f)^4
\le(2K)^4\left[12+312\sum_{r\ge1}(1+r)^{-2}\right]
=\mathcal B.
\]

The symmetric-kernel estimate \(2|a_ea_f|\le a_e^2+a_f^2\) then proves \(\mathcal Q_4(a)\le\mathcal B\|a\|_2^2\), including signed coefficient fields after the stated absolute values.

Summing the four matching labels contributes \([(2n-1)!!]^4\). Taking the \(2n\)-th root gives the constant \(16\), and

\[
[(2n-1)!!]^{2/n}\le(2n)^2.
\]

Thus (10) has the correct \(16p^2\sqrt{\mathcal B}\) constant for even \(p\). The spatial summability comes from \(k^4\), rather than from a presumed concentration theorem for centered energies.

## Replica order, completion, and tail

For a term with \(q\) participating replicas, conditioning on any \(q-2\) of them leaves two independent copies of the original law. Their coefficients can be arbitrary random signed fields, but their pointwise absolute values are bounded by \(2^{q-2}|a_e|\). The uniform deterministic-coefficient estimate therefore applies conditionally and proves (11). The factors \(m_e^{4-q}\) are deterministic and bounded in absolute value by one.

Minkowski costs \(6+4\cdot2+1\cdot4=18\), so the even-order constant is \(16\cdot18=288\). The smallest even integer above a real \(p\ge2\) is at most \(2p\), giving the factor-four extension to \(1152\). Applying this inequality to truncation differences defines the same \(H_a\) for every \(a\in\ell^2\) and gives convergence in every finite \(L^p\); its uniqueness follows from the common \(L^2\) limit.

For the tail statement, apply Markov at the real order \(p=x\ge2\). The real-order bound is \(\|H_a\|_x\le A_ax^2\), so the threshold \(eA_ax^2\) has probability at most \(e^{-x}\), exactly as in (12). It implies an integrable stretched exponential with a sufficiently small universal coefficient. It does not imply a uniform ordinary exponential moment at the \(\|a\|_2\) scale.

All allocation and diagram operations can be completed in finite volume before taking any thermodynamic limit. For each finite edge tuple, local convergence passes the product moments and the actual means \(m_e\). Constants are uniform under free-volume and nonnegative coupling comparison. The subsequent \(\ell^2\) completion therefore does not require conditioning on an infinite allocation field.

## Density ceiling and actual source

For \(p>q\), Hölder and \(L\le e^\eta\), \(\mathbb E L=1\), give

\[
\mathbb E(L|H_a|^q)
\le\|H_a\|_p^q
\bigl(\mathbb E L^{p/(p-q)}\bigr)^{(p-q)/p}
\le\|H_a\|_p^q e^{\eta q/p}.
\]

Taking the \(q\)-th root proves the displayed \(e^{\eta/p}\) factor. The endpoint \(p=q\) follows directly from the ceiling and gives the same formula. The selected even integer satisfies \(p\le3(q+\eta)\) and \(\eta/p\le1\), so (13) permits precisely \(C=2592e\). For the first moment, choosing the smallest even \(p\ge\max\{2,\eta\}\) gives \(p\le\eta+2\) and the sharper displayed coefficient \(288e\). These arguments apply to every real \(q\ge1\), and the same estimate on truncation differences transports the \(\ell^2\) completion of \(H_a\).

The accepted actual parity lift has density \(P_R/\bar c_R\), with \(0\le P_R\le1\) and \(\bar c_R=D_R/(2A_R)>0\). Thus it supplies the density ceiling required here, not merely a relative-entropy upper bound. The accepted critical source lower bound \(\bar c_R(0)\ge cR^{-6}\) gives \(\eta_R(0)\le6\log R+C\). Since the original source weights keep \(A_R\) fixed under cooling,

\[
\eta_R(u)=\eta_R(0)+\log[D_R(0)/D_R(u)]
\]

is exact. No logarithmic upper bound at the cooled endpoint is inferred from a thermal-loss lower bound.

For a uniformly bounded coefficient family on windows containing \(O(R^3)\) edges, \(\|a\|_2=O(R^{3/2})\); (13) proves (15), and \((1+\log R)^2/(\sqrt R\log R)\to0\) gives the claimed little-\(o\) comparison. The constant in this statement includes the uniform coefficient bound and the window-size constant. A family whose coefficient supremum grows with \(R\) must retain that factor explicitly.

## Source-weighted projection identity

The accepted finite-support local-score identity is exactly \(Z_d=T_d+H_{d/m^3}\). Since \(Z_d\) is parity-measurable,

\[
S_d^\pi-Z_d=-\mathbb E_{\mathbb V_J}(H_{d/m^3}\mid p),
\qquad
\operatorname{Var}_{\mathbb V_J}(H_{d/m^3}\mid p)
=\operatorname{Var}_{\mathbb V_J}(T_d\mid p).
\]

The actual source density is parity-measurable, so its lift preserves these vacuum conditional laws. Conditional Jensen proves (16). Conditional second-moment decomposition gives pointwise

\[
\mathbb E_{\mathbb V_J}(H_{d/m^3}^2\mid p)
=(S_d^\pi-Z_d)^2
+\operatorname{Var}_{\mathbb V_J}(T_d\mid p).
\]

Multiplication by the actual parity density gives the exact equality in (17), with its plus sign and no missing source-mean subtraction. Applying (13) at \(q=2\), then squaring, gives its \((1+\eta_R)^4\) bound after changing the universal constant. The conditional variance is the matching-vacuum conditional variance averaged under the source parity law, precisely as the source states.

The uniform positive coupling floor on the original thermal window gives \(m_e\ge\tanh J_->0\), so division by \(m_e^3\) preserves the \(\ell^2\) budget up to a fixed factor. The quoted critical first-moment and squared-error scales follow. Equations (16)–(17) use the finitely supported thermal fields inherited from the local-score theorem; completion of \(H_a\) alone must not be read as construction of the long-range score \(T_d\) for every arbitrary \(\ell^2\) field. The actual original finite-window application meets this requirement.

## Scope

The argument improves the separate higher-replica remainder allowance under the original actual source law. Its allocation step requires nonnegative physical couplings. It neither improves the full one-replica thermal-score allowance by itself nor proves a sign for the conditional-kernel response. The source weights, observation, and cooling background remain those of the accepted parity construction. No new field limit or nonzero bulk fourth amplitude is established by this moment theorem. These boundaries are correctly stated.
