# Periodic shape interaction and endpoint cost

To research lead. Research date: 2026-10-08.

The new normalized signed energy theorem produces a quantitative geometric estimate before separate patch costs are added. The canonical proof is [work/periodic-shape-cost.md](../work/periodic-shape-cost.md).

## Packet theorem

Let a finite admissible bond change repeat in disjoint packets under any nonzero lattice translation \(v\), in a \(v\)-periodic critical signed background. This includes \(v=(1,2,3)\). Define the finite-block logarithm \(\Phi_N\), and let \(A(r)\) be the exact positive crossing-product kernel between packets, weighted by the absolute source increments. The general \(C_1\) theorem gives

\[
A(r)\le \mathcal B/(1+|r|)^2.
\]

The connected logarithm for two disjoint finite packet sets is bounded by their pair sum of \(A\). Thus, for blocks of lengths \(N,M\) with \(g\) unused positions between them,

\[
|\Phi(I\cup J)-\Phi(I)-\Phi(J)|
\le\mathcal B\log\left[
1+\frac{NM}{(g+1)(g+N+M+1)}
\right].
\]

Keeping the exact kernel, put

\[
Q_N=\sum_{r\ge1}\min(N,r)A(r).
\]

Then

\[
\boxed{\quad
p=\lim_N\Phi_N/N\ \hbox{exists},\qquad
|\Phi_N-Np|\le Q_N\le\mathcal B\log(N+1).
\quad}
\]

The proof appends equal blocks using approximate additivity. It needs only summability of \(A\). The remainder uses the bounded-source constant \(\sum_e|\delta_e|\), not the quadratic kernel mass. Along a softening \(t\delta\), the error improves to \(t^2Q_N\), uniformly for \(t\in[0,1]\).

## Full-strength straight-segment translation

The previously established line-shift pressure has \(p(1)=0\); no new pressure differentiability theorem is needed. For its one changed rung,

\[
A(r)\le b/r^2,\qquad b=8\beta_c^2K_{\rm IR}^2.
\]

Therefore the actual finite segment displacement ratio satisfies

\[
0\le-\log H_N
\le b\left(\sum_{r=1}^N\frac1r+1\right),
\qquad
H_N\ge e^{-2b}N^{-b}.
\]

An independent direct proof uses the genuine two-endpoint extensions in the already shifted background:

\[
0<\mathcal E_N
=\log\frac{H_{N+2}H_N}{H_{N+1}^2}
\le\frac b{(N+1)^2}.
\]

The old zero-pressure result gives \(H_{N+1}/H_N\to1\), so

\[
-\log(H_{N+1}/H_N)\le b/N
\]

and summing the tails reproduces the logarithmic cost. This is a finite-amplitude kink-pair estimate, rather than an infinitesimal covariance assertion.

No positive limiting \(H_N\), Perron overlap, exact power law, or vector spectral consequence is claimed.

## Generic rational ribbon

For any finite ribbon-cell sheet \(B\), its translation sum \(B_N=\bigoplus_{j<N}(B+jv)\) has a finite orbit normal form

\[
B=D\oplus C\oplus(C+v),
\]

where \(D\) contains at most one plaquette from each translation orbit. On each orbit this is the elementary Laurent-polynomial divisibility \(b(z)+b(1)=(1+z)c(z)\) over \(\mathbb F_2\). Summing leaves only the two finite endpoint corrections \(C\) and \(C+Nv\).

The packet theorem consequently gives

\[
|F(\partial B_N)-N\tau_B|
\le Q_N+4\beta_c|C|
=O_B(\log(N+1)).
\]

For a concrete generic direction, \(W=XY^2Z^3\) and a fixed width \(M\), the commutator \([W^N,Z^M]\) is spanned by translates of a \(3M\)-plaquette vertical curtain. These translates are disjoint, so \(C=0\), and

\[
0\le F([W^N,Z^M])-N\tau_M
\le Q_{N,M}=O_M(\log(N+1)).
\]

This establishes a controlled endpoint correction and an actual rational-direction strip tension. The width-dependent constants are retained; it does not justify substituting \(M=N\) with a uniform remainder or solve the generic square-sized one-logarithm problem.

Disorder subadditivity and the earlier global bounds additionally give \(\kappa(\beta_c)/2\le\tau_M\le C\log^2(2+M)\). The lower bound uses the two distinct \(x\)-edges in each period; the upper bound tests the subadditive pressure at \(N=M\). These are explicit scope bounds for the width dependence, not a new one-logarithm theorem.

## Review and integration

The pressure investigator independently approved the exact \(Q_N\) argument, the bounded-source remainder, and the gapped Jensen integral. The research lead read the complete canonical note and independently reconstructed the explicit kernel constant, pair count, pressure proof, endpoint indexing and telescoping, Laurent-polynomial orbit normal form, \(4\beta_c|C|\) endpoint cost, and the \(3M\)-plaquette generic curtain. The audit passed without a mathematical correction. The analytic \(C_1\) input has its separate full audit.

The separate pressure-regularity work remains independent: this note does not duplicate its \(C^2\) argument. The new finite-size result uses the older zero endpoint pressure from line-shift.md.

New owned files:

* work/periodic-shape-cost.md
* msg/oblique-interaction-response.md

No navigation edit or commit was made.
