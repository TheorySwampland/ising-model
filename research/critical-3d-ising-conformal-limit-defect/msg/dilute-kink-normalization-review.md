# Independent review of isolated-excursion normalization

Review date: 2026-10-08. The research lead independently read and reconstructed the complete actual [source](dilute-kink-normalization.md), equations (1)–(26). **Verdict: PASS; no mathematical correction required.** The reviewer did not develop this proof. This audit uses the accepted canonical pressure, finite transfer representation, and signed packet comparison at their stated interfaces; it does not repeat their earlier proofs or computations.

The result has three distinct scopes: a two-block transfer monotonicity, a quantitative dilute-period extraction of a finite isolated self-cost, and a many-excursion finite ratio after those specified self-costs are removed. None presumes a finite individual-corner limit.

## Transfer and pressure normalization

The source defines both directions of the plateau change. If \(p=\log\Lambda_1-\log\Lambda_0\) at finite width, the isolated costs are \(-\log H_n^{(0)}+np\) and \(-\log H_m^{(1)}-mp\). These are exactly the negative logarithms of the normalized positive transfer scalars in (8).

For a period with \(n\) rows of plateau one and \(m\) of plateau zero, extracting the factors \(\Lambda_1^n\Lambda_0^m\) from the physical period matrix gives
\[
C_W(n,m)=-\log\rho(B^nA^m).
\]
The product is similar to each positive definite symmetric congruence in (9). Its Perron eigenvalue is consequently their largest eigenvalue and their operator norm. Increasing \(m\) decreases \(A^m\) in positive-semidefinite order; increasing \(n\) decreases \(B^n\). Using the appropriate congruence separately proves the two monotonicities. It does not assert an order between arbitrary nonsymmetric word products.

The normalized \(A\) has one-dimensional top eigenspace and positive remaining eigenvalues at most one. Therefore \(A^m\ge\Pi_0\). The rank-one congruence has nonzero eigenvalue \(\langle u_0,B^nu_0\rangle\), which proves \(C_W(n,m)\le c_{n,W}^{(0)}\). The exchanged argument gives the second upper bound. Contractivity gives \(C_W\ge0\). It also gives \(c_{n,W}^{(i)}\ge0\), and positive powers show that each self-cost is nondecreasing in its length.

At fixed \(n,m\), the accepted packet endpoint estimate supplies convergence of the physical periodic pressure under transverse exhaustion. Fixed finite insertions and the separately established plateau pressure limit supply the two self-cost limits. Thus all inequalities pass to the canonical full-space state in the required order.

For a row change with coefficient norm \(b\), both crossed propagator products are bounded by \(K^2/j^2\). The accepted packet kernel is therefore at most \(2b^2K^2/j^2\), and its weighted endpoint sum is at most \(2b^2K^2(H_n^{\rm harm}+1)\). This verifies (6) and the logarithmic upper bound in (7), for each direction. The extra positive lower bound is invoked only for the literal one-bond full flip, where the earlier strict-contraction theorem applies.

## Dilute interaction and sine product

The \(n\) consecutive rows are a finite packet repeated with translation \(T=n+m>n\). No two packet edges overlap, and no two rows of that packet lie in the same translation orbit. The accepted packet theorem at packet length one bounds its pressure minus isolated log insertion by the interaction with positive copies. This gives (13) with coefficient \(2b^2K^2\), without a second factor from negative copies. The sign is supplied independently by \(C(n,m)\le c_n^{(0)}\).

For \(D>n\), the function \((D+y-x)^{-2}\) is jointly convex on the displayed square. Integrating over the unit cells centered at the lattice pairs bounds every lattice value by its cell average. Those cells tile a common translate of \([0,n]^2\), and their difference coordinate is unchanged by that translation. Direct integration gives
\[
\int_0^n\int_0^n(D+y-x)^{-2}\,dx\,dy
=\log\frac{D^2}{D^2-n^2}.
\]
Thus the integral bound and indexing in (14) are correct. Summing at \(D=jT\) gives \(\sum_{j\ge1}-\log(1-\theta^2/j^2)\), with \(0<\theta<1\). The Euler sine product identifies this sum with \(\log[\pi\theta/\sin(\pi\theta)]\). The direct upper bound
\[
-\log(1-x)\le\frac{x}{1-x}
\]
gives the factor \(\theta^2\zeta(2)/(1-\theta^2)=\zeta(2)n^2/[m(2n+m)]\). This checks every coefficient and both inequalities in (12).

Viewing the same cyclic word relative to plateau one changes its physical pressure by \(-Tp\). Its reverse excess is therefore
\[
-mp-[P(n,m)-Tp]=np-P(n,m)=C(n,m).
\]
This verifies the pressure sign in (11); the reversed packet has length \(m\) and occupied fraction \(1-\theta\).

The error in (12) tends to zero as \(m\to\infty\) at fixed \(n\), and uniformly when \(n/m\to0\), even with \(n\) growing. Transfer monotonicity makes this an increasing approach of \(C(n,m)\) to \(c_n^{(0)}\). Reversing the roles gives the other limit in (16). Formula (17) is the exponential of precisely \(P(n,m)-\log H_n^{(0)}=c_n^{(0)}-C(n,m)\), so it describes an actual renormalized per-period value with no suppressed bulk factor.

Finally,
\[
\sup_n c_n^{(0)}=\sup_n\sup_m C(n,m)
=\sup_m\sup_n C(n,m)=\sup_m c_m^{(1)}.
\]
Monotonicity in each argument gives convergence along every cofinal two-length sequence to this common extended value. The value may be \(+\infty\); the source never replaces it by a finite corner energy or a positive limiting overlap.

## Many-packet count

The general binary word is cut in an unchanged gap, and each finite repeated word has exactly the stated \(Nr\) disjoint excursion packets. Applying the normalized two-source estimate sequentially bounds the difference between their joint logarithm and the sum of their individual logarithms by the sum over unordered pairs of distinct packets. The intermediate couplings stay between the same admissible plateau fields on disjoint rows.

For types \(i,j\) and relative period index \(\ell\), the ordered pair count is \((N-|\ell|)_+\). The identical packet is exactly \(i=j,\ell=0\), and is excluded. Dividing by two converts the remaining ordered count to unordered pairs. This proves the factor one half and the prime convention in (20), and the bound \(N\mathcal B_{\mathcal W}\) in (22). Repeated copies of a packet at nonzero \(\ell\) are retained.

The finite renormalized ratio has denominator \(\prod_i(H_{n_i}^{(0)})^N\). Its pressure is
\[
P_{\mathcal W}-\sum_i\log H_{n_i}^{(0)}
=S_{\mathcal W}-C_{\mathcal W},
\]
with all \(Mp\) terms canceled exactly. Taking its established per-period limit gives (21); no sign for this many-packet remainder is required.

If \(g_*\) counts unchanged rows, the row distance to the \(q\)-th other packet in either direction is at least \(qg_*\). This lower bound is conservative and remains valid with unequal positive run lengths. Each fixed packet \(i\) consequently has a two-direction interaction sum at most
\[
4\zeta(2)b^2K^2 n_i n_*/g_*^2.
\]
Summing \(i\) and applying the half-count in (20) gives exactly the first bound in (23); \(M\le rn_*\) gives its second bound.

For the example \(r=R\), \(n_*\le2R\), \(M\le2R^2\), and \(g_*\ge R^2\), this is \(8\zeta(2)b^2K^2/R\). With \(N_R=\lfloor\sqrt R\rfloor\), the logarithm of the actual finite renormalized ratio is \(O(R^{-1/2})\), proving (25)–(26). All finite insertions are first defined in the canonical state; no simultaneous unbounded-width approximation or replacement by asymptotic Perron projectors is used.

## Scope verdict

The source provides an actual comparison across different periods through two-block positive operators. It does not use the earlier balanced-duty-cycle bound to change a period. Its logarithmic upper cost, dilute extraction, and many-run ratio retain their respective finite or per-period definitions.

The complete sign fields close after each excursion. General backgrounds and finite widths retain their plateau pressures. The literal straight unit shift is the specialization \(b=2\beta\), \(p=0\); only there are the uncorrected isolated costs \(-\log H_n\).

All equations (1)–(26) and the claimed normalization limits pass. The work supplies a finite isolated pair-of-corners counterterm and controlled interaction removal. It does not prove finiteness of its large-length limit, normalize an individual infinite corner, construct an absolute partition function for an infinite array, or establish a continuum defect or bulk conformal limit.

## Joint-exhaustion and canonical audit

The reviewer subsequently read the saved source addition (17a), the complete actual [canonical theorem](../work/dilute-kink-normalization.md), equations (1)–(15), and both pointer diffs in [dense-kink-pressure.md](../work/dense-kink-pressure.md) and [periodic-shape-cost.md](../work/periodic-shape-cost.md). **Canonical and final-source verdict: PASS.** No correction is required.

At fixed \(n\), the triangle inequality separates the error into the width-uniform dilution bound and \(|c_{n,W}^{(0)}-c_n^{(0)}|\). The latter tends to zero by fixed finite-insertion convergence and the plateau-pressure limit. Thus an arbitrary free transverse exhaustion and an arbitrary \(m\to\infty\) may occur together. The source and canonical statement correctly require separate control of that width error if \(n\) also grows; the dilution estimate alone does not provide it.

The canonical text explicitly defines the physical transverse weights and common positive vertical kernel, requires the free cross-section to contain the source endpoints, and retains each cylinder's own pressure. Its condensed proof preserves the two distinct positive congruences, the rank-one lower comparison, the reversed baseline pressure, the sine-product bound, the extended-valued corner-pair limit, and the half-count of distinct packet pairs. The finite and periodic normalizations remain separately defined. Constants in canonical (14)–(15) and the \(N_R=\lfloor\sqrt R\rfloor\) example agree with the fully reviewed source.

The two pointer additions describe only these proved conclusions. They do not modify earlier proofs or turn a regulated excursion self-cost into a finite individual-corner constant. This final audit added no numerical experiment or independent mathematical claim.
