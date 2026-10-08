# Four-charge flow review

Research date: 2026-10-08. Research-lead audit of the complete [canonical theorem](../work/four-charge-flow.md), its [companion derivation](four-charge-flow.md), and the separately authored [flow screen](clock-flow-screening.md). The reviewer did not author those proofs. The earlier source-geometry branch independently reconstructed the fixed-count identity; the flow screen has its own [written independent review](clock-flow-screening-review.md). This record reports the research lead's actual-file reconstruction of the final synthesis, including its disjoint-source and infrared-constant clarifications. It does not attribute a completed synthesis review to the earlier requested child reviewer.

## Verdict

Pass. The complete undirected count law, critical internal-record lift, spatial response, residue-two-cycle bounds, and reflected two-arm calibration hold with the stated scopes. The four original smearings have pairwise disjoint supports, so every marked tuple has four distinct vertices. The infrared constant is explicitly enlarged for the denominator \(1+\|x-y\|_\infty\).

## Fixed-count identity

For a fixed total multiplicity, the binary incidence matrix of the labeled-copy multigraph has rank \(|V|-c\), including its isolated vertices. The directed-flow equation is meaningful exactly when the count parity equals the four-source parity. On each component its compatibility condition is an even half-source count. With precisely four distinct unit charges, this forces zero or all four marks in each component. The number of compatible orientations is then \(2^{M-|V|+c}\).

Both current-coloring equations have that same number of solutions on the joined event, and total-count parity determines the other current's sources. Each labeled solution carries \(\prod_eJ_e^{k_e}/k_e!\). Regrouping by directed or colored edge counts gives exactly the factorial weights in the companion's (7). This proves equality of the whole total-count array, rather than only equality of connection events. The vacuum version gives \(Z_G^2\), and the charged normalizer is \(D_GZ_G^2/2\), retaining the original independently summed source weights.

## Skeleton and limit

The four residue sums are \((\cosh^2J,\sinh J\cosh J,\sinh^2J,\sinh J\cosh J)\). Given the residue field, multiplicities factor over edges. A zero-residue edge is empty with probability \(\operatorname{sech}^2J\); all other residues are occupied. The Bernoulli decoration description is therefore exact on the full finite graph. It can attach vacuum residue components to the charged skeleton. It is not an independent filling rule after conditioning on the final component.

On a fixed finite filled component, the coefficientwise identity gives intrinsic flow activity equal to half the already defined current activity. Exterior vacuum factorization then reproduces the established component-set probability. The conditional endpoint-and-internal-flow kernel depends only on this finite set. Applying it to component-set laws contracts total variation, so their proved convergence supplies the stated critical internal record. No assertion about a global exterior flow is needed.

## Response

The exterior of a conditioned source skeleton is an unrestricted vacuum flow on the induced complement. Its mean residue degree is at most the full vacuum degree \(a_e=2t_e(G_e-t_e)/(1-t_e^2)\), by ordinary domain monotonicity. Crossing edges have degree zero. The active internal edge event and exterior-edge event are disjoint, giving

\[
\mathbb E_p h(r_e)-a_e\le(2-a_e)\pi_e^{\rm sk}.
\]

Multiplication by the exact derivative factor \((1-t_e^2)/t_e\) produces \(2(\coth J_e-G_e)\pi_e^{\rm sk}\). Positive clock covariance supplies nonnegativity. Mixture weights are the exact charged partition weights, so summing adds no source-count factor. The critical internal-record lift passes the geometric event, while bounded local tilts pass the derivative.

For the remote estimate, the factor-four occupation inequality gives \(4(F_1F_2C_{34}+F_3F_4C_{12})\). The two retained-pair source-star lower bounds cancel the two corresponding source masses and pair correlations separately. This leaves exactly \(4K_{\rm IR}^2/[m_R^2(1+d)^2]\). An active skeleton edge contains both endpoints in the filled component, so the point estimate applies. The credited \(m_RR^2/\log R\to\infty\) makes this upper bound vanish uniformly when \(d\ge R^2/\log R\). It gives no unrestricted sum over response edges. The companion's direct positive-covariance calculation also gives its stated coefficient six without using the skeleton identification.

## Cycle and calibration

Erasing a prescribed all-two simple cycle preserves mod-four divergence: each vertex loses two contributions equal to two, independent of orientation. The erasure is injective on that event and changes weight by precisely \(\prod_{e\in\gamma}t_e^2\). The charge normalizer is unchanged. The same estimate therefore survives the endpoint mixture, including rare four-source conditioning.

The research lead opened the cited primary [Duminil-Copin–Lis–Qian paper, Section 1.2, printed page 3](https://www.ihes.fr/~duminil/publi/2021XORII.pdf#page=3) and verified the square-lattice critical value used here. Plane comparison and the nonbacktracking count give \(\rho=5\tanh^2\beta_c<1\). Finite cycle unions pass through the critical internal-record limit; monotone convergence then gives the vertex tail. On the event \(K\subseteq\Lambda_{R^5}\), there are \(O(R^{15})\) possible cycle vertices. Taking \(A>16/|\log\rho|\) and adding the old \(C/R\) escape error proves the global logarithmic-length claim. It concerns cycles inside the charged skeleton, not vacuum cycles anywhere in the lattice.

In the reflected two-arm example, the vacuum cycle circulation weights are \((1,x^2,x^4,x^2)\). Hence its contact probability is \((2x^2+x^4)/(1+x^2)^2\), while its Ising terminal correlation is \(2x/(1+x^2)\). Integrating the two-terminal blocks gives \(Q_{\rm split}=2t^6g^4\). Substitution yields exactly \(((2+x^2)/(4t))^2\), which diverges as the source arms lengthen. This is a finite reflected-graph obstruction to the proposed universal screen, with a genuine two-arm skeleton excursion. It is not a homogeneous critical cubic counterexample or a lower comparison of contact to response.

No numerical scan or repeated audit of the earlier escape and logarithmic two-point inputs was used. Odd-residue excursions, source-scale tightness, the summed critical response, and a positive normalized fourth deficit remain unproved.
