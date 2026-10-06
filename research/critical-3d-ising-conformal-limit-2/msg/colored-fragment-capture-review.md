# Review of actual colored-fragment capture

Date: 2026-10-06. Reviewed external commit d3292f8e5292bf2bfe9588d6b737ab631dd12ea4, titled “research(pro): prove actual colored-fragment capture via source-current coupling,” as a bounded read-only adoption audit.

**Verdict: adopt the actual-fragment capture theorem and its stated approximation consequences.** The source-current coupling, normalization, finite missed-connection inequality, and critical passage are correct. This closes a genuine approximation gap for the original two-replica colored geometry. It does not establish a positive original fourth defect or positive native intersection.

The exact added files inspected were the [proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/current-colored-variance-capture.md), its source record and self-review, the finite checker, and the committed checker report. The transport and defect-bracket dependencies were also read and checked in the scope used below. No historical checker was rerun, and no file in the other unit was changed. The already audited native localization theorem remains an inherited input; this review does not repeat that audit. A second agent independently reconstructed Sections 1–4 of the new proof and found no mathematical defect.

## Exact finite coupling

Conditional on the overlap \(q=\sigma\tau\), the first replica is the zero-field Ising model at coupling \(2K\) on the equal-\(q\) edge graph \(H_q\). Its FK bond parameter is \(1-e^{-4K_e}\), and its component signs are independent fair signs. Consequently the unconditioned colored connectivity is \(G_H(a,b)\), rather than its square.

For fixed formal marks \(a,b\), write \(A=\{a\}\triangle\{b\}\). Start with independent original currents of boundaries \(A,\varnothing\) at coupling \(K\). If their total current has \(m\) distinguishable links and \(k\) support components, the feasible link-color fiber has

\[
2^{m-|V|+k}
\]

allocations. Feasibility is automatic from its boundary \(A\); putting every link in the first color is a witness. Multiplying by the total-current weight gives precisely

\[
\mathbb P(n)=
\frac{2^{k(n)-|V|}\,w_{2K}(n)}
     {Z_K(A)Z_K(\varnothing)},\qquad \partial n=A.
\]

Assigning independent fair overlap signs to its support components cancels the factor \(2^k\). Thus, conditional on \(q\), the total is one current at coupling \(2K\) on \(H_q\), with sources \(A\), while

\[
\mathbb P(q)=
\frac{2^{-|V|}Z_{q,2K}(A)}
     {Z_K(A)Z_K(\varnothing)}.
\]

The latter is exactly the overlap marginal of the original colored geometry conditioned on \(a\leftrightarrow b\). All current and spin partition factors agree.

The single-current sprinkling lemma is also correctly normalized. On an open edge, the combined current-plus-Bernoulli weight in either parity is \(\sinh J_e\); on a closed edge it is \(e^{-J_e}\). Counting admissible parity subgraphs therefore gives free FK-Ising at parameter \(1-e^{-2J_e}\), conditioned on even source parity in each component. At \(J=2K\), the added Bernoulli probability must be \(1-e^{-2K_e}\), restricted to equal-overlap edges. This produces the required colored FK parameter \(1-e^{-4K_e}\).

The cited sourced version is explicitly stated in the coupling paragraph before the proof of Lemma 21 of [Duminil-Copin–Garban–Tassion, Long-Range Order for Critical Book-Ising and Book-Percolation](https://pmc.ncbi.nlm.nih.gov/articles/PMC10719209/). Only that finite coupling is relevant here; no book-graph ordering estimate is imported. The new note's direct finite proof also covers unequal nonnegative couplings and parallel edges.

It follows that the coupled colored configuration has the exact required conditional law and contains the entire odd graph of the original first current. Averaging with \(w_aw_bG_H(a,b)/v\) retains the original native source law. The colored marginal after marking is correctly biased by its quadratic full-component source mass \(S(\omega)/v\); an unweighted geometry substitution would invalidate the argument.

Repeated marks cancel only their source boundary. Their marked component is retained and may contain an even loop. The phrase “marked singleton convention” in the new proof should be understood as retaining the mark even when isolated, not as asserting that every repeated-mark component is a singleton. The actual formulas and proof use the correct component.

## Capture and critical passage

For a deterministic queried edge set \(F\), the missing fragment variance is exactly the probability, in the marked source-biased colored law, that the marks fail to connect using only \(F\). Edgewise inclusion gives

\[
0\le\varepsilon_F
\le Q_w(a\not\leftrightarrow b\text{ in }\eta_1\cap F).
\]

For an induced buffer \(B\) containing the source, native component containment is sufficient for internal endpoint connection. Thus

\[
0\le1-\frac{\mathbb E_{\rm col}Q_B}{v}
\le Q_w(C_{\eta_1}(a)\not\subset B).
\]

The direction is correct. The estimate controls a missed internal source connection, not escape of the full colored cluster. It also does not order captured colored variance against the variance of a fresh free model on \(B\).

At fixed source scale and fixed buffer, the restricted colored fragment observable is a function of finitely many original spins and edge uniforms. Native escape is a first-boundary-hit cylinder event. Hence the finite inequality passes through outer free boxes using the previously established local native law. The inherited uniform escape estimate then gives

\[
\varepsilon_{N,LN}(w)\le
\rho_L:=\min\{1,A/(L-1)\},
\]

uniformly over the stated nonzero nonnegative sources. No exchange of outer-volume and growing-source limits is used. At fixed finite source, monotone exhaustion of internal source-pair connectivities recovers the full infinite colored connectivity identity; that identity is not assumed in proving the capture estimate.

## Approximation consequence and remaining target

The invoked defect bracket has the correct original variance normalization. Conditional fair coloring gives

\[
\delta_w=1-\frac{4\mathbb E[S_+S_-]}{v^2}.
\]

With fragment masses \(Q_\pm\), \(S=S_++S_-\), and \(R=S-Q_+-Q_-\), nonnegative source weights give

\[
0\le S_+S_--Q_+Q_-\le SR.
\]

Conditional Jensen and the positive-source Wick bound give \(\mathbb E(S/v)^k\le(2k-1)!!\). Hölder yields exactly the stated modulus \(\Psi\), which is nondecreasing. Substitution of the capture bound is valid and gives

\[
0\le U_{N,L}-\delta_w\le4\Psi(\rho_L)
=O((1+\log L)/L).
\]

The source-biased sign-inheritance coupling in [fragment field transport](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fragment-field-transport.md) has nonnegative error covariance. Its contraction with the source equals the omitted variance, so the two mean-square bounds, fixed-probe Wasserstein bound, and compact \(H^{-s}\) estimate are valid with error \(\rho_L\). The coefficientwise coloring comparison and Hölder bound also give the stated fixed mixed-moment error. These finite-source inequalities pass through outer boxes without assuming uniqueness for every random doubled domain. The reconstructed pair need not itself be an independent Ising pair.

The committed finite checker uses exact sums of all current multiplicities: positive even-even and odd-odd states have weight \(t^2/(1-t^2)\), odd-even and even-odd have weight \(t/(1-t^2)\), and the absent state has weight one. Its static construction agrees with the written coupling and preserves the relevant marks and bias. Its finite report is consistent with that scope; no test count is used as proof of the critical theorem.

The adoption changes the approximation status: actual colored fragments now have a uniform growing-source capture estimate, and the inherited field and defect approximations have their missing hypothesis. It does not change the central positivity target. One still needs either a native meeting lower bound that survives localization, or a positive lower bound for \(U_{N,L}\) exceeding \(4\Psi(\rho_L)\). The new inclusion couples a single marked source experiment and does not supply a lower probability of intersection for two independent native components. The current investigation should therefore retain positive critical meeting or positive geometric deficit as its unresolved task.
