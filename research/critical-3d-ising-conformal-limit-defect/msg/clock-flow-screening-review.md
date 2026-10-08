# Clock flow screening review

Research date: 2026-10-08. Independent actual-file audit of [the spatial flow note](clock-flow-screening.md), equations (1)–(9) and its zero-case, source-mixture, and limit statements.

## Verdict

Pass. The conditional exterior factorization is exact, and the active-source-edge probability in the final version has the same sharp local coefficient as the earlier unscreened derivative bound. No signed comparison of flow laws, source association, current-component identification, or infinite-volume flow limit is required.

## Factorization check

The Fourier edge weights \((1,t,t^2,t)\) in (1) are exact on the four-state clock. Reversal preserves their weights and sends charge \(p\) to \(-p\), so the real character expectation is exactly \(\Psi_p/\Psi_0\).

Conditioning on \(K_p=A\) enforces three conditions: zero boundary flow, the prescribed charge inside \(A\), and the requirement that every internal occupied component and vertex of \(A\) belongs to a source-touching component. None constrains the exterior beyond zero divergence. An exterior occupied component cannot reach a source because every boundary edge has zero flow. Thus the exterior has the unrestricted vacuum law on the induced complement, with the partition factor \(\Psi_0(G\setminus A)\) displayed in (3). This remains valid for a disconnected union of source components and for \(p=0\), where the defined source region is empty.

For four distinct positive unit charges, a component's total charge is zero modulo four only if it contains zero or all four marks. This proves the stated connectedness of their source region without adding a connection conditioning.

## Degree and coefficient check

Differentiating the exact vacuum partition identity gives

\[
\mathbb E_0d_e
=a_e
=\frac{2t(G_e-t)}{1-t^2}.
\]

For an edge lying outside the conditioned source region, its coupling \(t\) is unchanged in the induced complement. Ferromagnetic domain monotonicity therefore bounds its conditional vacuum degree mean by \(a_e\). A crossing edge has zero degree.

For an internal edge, its degree is at most twice the indicator of nonzero flow. Writing

\[
\pi=\mathbb P_p(u,v\in K_p,\ r_e\ne0),
\]

the exterior event is disjoint from the event counted by \(\pi\). Since \(a_e\ge0\),

\[
\mathbb E_pd_e
\le2\pi+a_e\,\mathbb P_p(u,v\notin K_p)
\le a_e+(2-a_e)\pi.
\]

This verifies (5) for the active-edge event, rather than only for endpoint inclusion. The normalization derivative in (6) subtracts the same \(a_e\). The exact coefficient conversion is

\[
\frac{1-t^2}{t}(2-a_e)
=2(\coth J_e-G_e).
\]

Together with positive clock covariance, this proves both inequalities in (7). The escape event in (8) contains the active-edge event whenever the source-containing set \(B\) misses at least one endpoint. The bridge cancellation example also follows directly from the charge sum on either side of the bridge.

## Consequence and boundary check

The third energy cumulant is the derivative of the exact difference \(c_{p_-}-c_{p_+}\). Both character derivatives are nonnegative at the positive background, so their absolute difference is bounded by their sum. Applying the undivided form of (7) to each gives exactly (9), including multiplicity when the charges coincide. This step provides no corresponding signed-background theorem.

There is also an exact sharpness check: take a graph consisting of one edge and let all three probe energies equal that edge. With \(t=\tanh J_e\), the zero charge contributes nothing, while the other charge forces flow \(r_e=2\), has \(c_p=t^2\), and has active-edge probability one. The right side of (9) is \(2(\coth J_e-t)t^2=2t(1-t^2)\), exactly the absolute third cumulant of that edge energy.

For \(p=0\), the character is identically one and the source region is empty. For \(c_p=0\) with a positive response coupling, the charge has no admissible flow on the positive-edge support, which is unchanged by a sufficiently small local variation; the derivative is therefore zero. The convention that its undivided contribution vanishes is legitimate. The absent-edge example correctly explains why the relative screening formula excludes \(J_e=0\).

The stated mixture for a fixed finite nonnegative sum uses precisely the weights \(w_pc_p/C\), so summing the undivided inequality and dividing by \(C\) yields the logarithmic bound without a source-count factor.

The final limit paragraph is appropriately restricted. Finite spin moments determine the left side and local coefficient, but they do not by themselves identify the nonlocal source-region probability. A uniform finite-volume escape estimate or a separately established component-law limit is still needed to pass that probability in the asserted geometric form.
