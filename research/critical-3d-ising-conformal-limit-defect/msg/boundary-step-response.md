# Folded boundary-step report

The canonical derivation is [work/boundary-step-response.md](../work/boundary-step-response.md). This batch gives a new scale-dependent response estimate for the actual critical folded line and records two tested mechanisms that do not improve the vector exponent.

## Actual response theorem

Write \(\alpha=\sigma\tau=2\mathbf1_A-1\) in the folded half-space \((r,y,z)\), \(r\ge0\), whose boundary rungs have field \(+\beta_c\) for \(y\le0\) and \(-\beta_c\) for \(y\ge1\). Moving the step by one unit increases only the field on the row \((r,y)=(0,1)\). Allocation FKG orders the original and translated laws.

The original profile \(m_r(y)=\mathbb E\alpha_{r,y,0}\) is decreasing, and its limiting values are exactly

\[
m_r(-\infty)=G_c(2r+1,0,0),\qquad
m_r(+\infty)=-G_c(2r+1,0,0).
\]

The identification follows from local stability: far from the field step, constant positive rungs join the two halves into the full critical ferromagnet, while constant negative rungs are removed by reversing one whole layer. Therefore

\[
\sum_y[m_r(y-1)-m_r(y)]=2G_c(2r+1,0,0).
\]

For the softened interpolation \(h^u=h^0+2\beta_cu\mathbf1_{\{r=0,y=1\}}\), the entire plane susceptibility obeys

\[
\boxed{\quad
\int_0^1\sum_{y,z}
\operatorname{Cov}_u(\alpha_{r,y,0},\alpha_{0,1,z})\,du
\le\frac{G_c(2r+1,0,0)}{\beta_c}
\le\frac{K_{\rm IR}}{\beta_c(2r+1)}.
\quad}
\]

Finite partial sums, dominated convergence in \(u\), and allocation positivity justify the limit. A continuous monotone response function \(F_r(u)\) has total mass \(2G_c(2r+1)\), reflection symmetry \(F_r(1-u)=2G_c(2r+1)-F_r(u)\), and dominates the covariance density as \(2\beta_c\mathcal X_r(u)du\le dF_r(u)\).

This is a full plane-summed, depth-dependent estimate; it is not a restatement of the longitudinal \(n^{-2}\) bound. It remains integrated in the softened coupling and does not bound the original endpoint density.

## Exact translation coupling

A monotone coupling of the original and one-step-translated allocation laws satisfies

\[
\mathbb E\sum_y\mathbf1_{\{I^0_{r,y,z}\ne I^1_{r,y,z}\}}
=G_c(2r+1,0,0).
\]

It is optimal for every nonnegative depth-weighted disagreement cost simultaneously. In fact the infimum over all couplings is exactly

\[
\inf\mathbb E\sum_{r,y}w_r|I^1_{r,y,0}-I^0_{r,y,0}|
=\sum_rw_rG_c(2r+1,0,0).
\]

The expected cost through depth \(R\) is at most \(K_{\rm IR}[1+\tfrac12\log(2R+1)]\), and weight \((1+r)^{-\delta}\) gives a finite all-depth cost for every \(\delta>0\). At each fixed depth and longitudinal slice, there are only finitely many disagreements almost surely.

For unweighted all-depth cost, finiteness is exactly equivalent to summability of the bulk axial series \(\sum_rG_c(2r+1)\). The current infrared bound leaves that series at a harmonic endpoint. This diagnoses a precise limitation of a coupling argument based only on counting changed allocations; it is not an equivalence with vector fidelity or its second inverse-gap moment.

## Relative entropy and allocation affinity

The parent's coupling-to-entropy observation gives an additional quantitative corollary, proved in the work note's (19a)–(19d). Flipping one physical \(\tau\) spin toggles one allocation variable and changes at most six interactions, each by at most \(2\beta_c\). Thus every finite allocation marginal has one-site log-odds bounded by \(12\beta_c\), and the difference of the two log densities is \(24\beta_c\)-Lipschitz in Hamming distance.

For allocation marginals \(p_D,q_D\) of the original and translated states in any finite window of a slice with \(0\le r\le R\),

\[
D(p_D\|q_D)+D(q_D\|p_D)
\le24\beta_c\sum_{r=0}^RG_c(2r+1),
\]

\[
A(p_D,q_D)=\sum_\xi\sqrt{p_D(\xi)q_D(\xi)}
\ge e^{-6\beta_c\sum_{r=0}^RG_c(2r+1)}
\ge e^{-6\beta_cK_{\rm IR}}(2R+1)^{-3\beta_cK_{\rm IR}}.
\]

The coefficient \(6\beta_c\) uses the Jensen lower bound for relative entropy in both directions. These bounds are uniform in the finite \(y\) window. At fixed \(R\), uniformly integrable likelihood-ratio martingales extend them to the entire infinite-\(y\) allocation strip, where the two restricted allocation laws are mutually absolutely continuous.

Coarse graining increases affinity. Therefore this polynomial lower bound for allocation affinity does not lower-bound the full-spin or Perron-vector affinity. The result concerns one fixed longitudinal slice and does not assert an affinity bound for the entire infinite line.

## Tested route

* [Allocation deficit](allocation-deficit.md) proves a strict factor \(\rho_*^2<1\) in the actual vector's product-propagator upper bound. An exact two-path model with the same nonzero field step shows why endpoint adjacency and FKG alone cannot make that factor decay with separation. The missing full intervening geometry matters.
* [Free-half-space obstruction](halfspace-gain.md) disproves deleting the signed rungs as an upper comparison, already in a finite critical twist cube. The [tube certificate](halfspace-tube-certificate.md) strengthens this to failure of every finite comparison constant uniform over folded finite boxes at \(\beta_c\). A full infinite-half-space comparison with additional geometric input remains undecided.

These findings redirect the next step toward genuine half-space/interface information or endpoint control of the response measure, rather than deleting the rungs or multiplying a fixed endpoint deficit as though it were a multiscale gain. The second vector inverse-gap endpoint remains unproved.

## Review and artifact

The profile, the \(2\beta_c\) derivative normalization, the thermodynamic limit order, the optimal weighted coupling, and the continuous symmetric response measure received an independent audit. The final written proof and its physical vector identity \(V_y=v(\alpha_{0,0}+\alpha_{0,1})/2\) passed a further complete reading. Two prose clarifications were incorporated. The later entropy corollary received an independent audit and constant cross-check, including the factor \(6\beta_c\), infinite-window mutual absolute continuity, and the direction of coarse-graining inequalities.

The companion agents also completed [the scalar and matrix longitudinal-filter review](longitudinal-filter-review.md) requested by the parent. The tube obstruction has an independently checked exact script, [finite-halfspace-obstruction-check.py](../work/finite-halfspace-obstruction-check.py); its successful check was not rerun here. No Git commits were made by this worker or its children.
