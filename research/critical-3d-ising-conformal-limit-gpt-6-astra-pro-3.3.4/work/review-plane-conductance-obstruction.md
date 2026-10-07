# Independent review of the conductance and count obstructions

Date: 2026-10-07, batch 9. Reviewer: root, not the author of [plane-conductance-obstruction.md](plane-conductance-obstruction.md). **Verdict: PASS for PC1–PC17 in their stated source, transform and limit scope.**

The complete 172-line, 12,069-byte main note was read and independently rederived at SHA256 9cf5295dbff792da426f64d4f55dff68e0ffe3924901c122341efeeb7f68936d, Git blob 72b400d030e41cb033e7ff71b59f560d86b6ae1a. A later header linking this review changes no mathematics. No simulation, finite fit or numerical current cutoff was used.

## 1. Source and normalization

The root had read the complete PB1–PB44 source bridge during this batch, and independently reconstructed its original-source component mass, accepted exchange, bounded capture martingale, variance-square drift and packing bound. Its separately written non-author review is [review-plane-clearing-bridge.md](review-plane-clearing-bridge.md). The historical selected-scale contact and critical complete-component-finiteness inputs remain explicitly credited there. This review does not claim a new full proof of those upstream inputs.

For the complete original Gaussian source at a real \(N\), let \(R=\lfloor N\rfloor\). The exact one-visit identity is
\[
 Q_{N,H}(z\in K)=F_{N,H}(z)^2/V_{N,H}.
\]
Both source labels are averaged with the same original weights. Repeated labels retain their marked vertex. This follows by switching the two legs at the marked visit and summing the original ordered source labels; it is not the unaugmented single-current occupation probability.

The covariance overlap comparison can be checked without a susceptibility exponent. A side-\(R\) block has variance at most \(R^3\chi_R\). In a side-\(4R\) block, every displacement in the centered radius-\(R\) cube has at least \((3R)^3\) compatible first points, giving
\(\Gamma_{4R}^2\ge(3R)^3\chi_R\).
Partitioning the larger block into 64 translates of the original block gives \(\Gamma_{4R}\le64\Gamma_R\) by the ordinary \(L^2\) triangle inequality. These prove \(\Gamma_R^2\asymp R^3\chi_R\).

The Gaussian has a uniform positive plateau on that block because \(R/N\in[1/2,1]\). Its tail is controlled by summing the supremum weights on translated \(R\)-blocks; their Gaussian decay has a finite sum independent of \(N\). This proves \(V_N\asymp\Gamma_R^2\), keeping the full magnetic source.

The same block comparison yields \(\chi_{\lceil LR\rceil}\le C(L+1)^3\chi_R\). Shifting a Gaussian centered at zero by a plane or cube point of distance at most \(R\), then summing dyadic shells, gives \(F_N(z)\le C\chi_R\). Hence
\[
 \sup_{z\in\Omega_R}Q_N(z\in K)\le C\chi_R/R^3=Cq_R.
\]
The actual infrared upper bound makes \(q_R\le C/R\). These are all-scale statements, including all real \(N\ge1\) after harmless bounded-scale constants.

At fixed \(N\), the Gaussian is in \(\ell^1\), so its two-point and fourth-moment source sums converge under free exhaustion. In large enough finite boxes, \(F_{N,H}\le F_N\) and \(V_{N,H}\ge V_N/2\), giving the same occupation bound with a fixed extra factor. Thus the geometric conclusions can already be used uniformly on the finite-box tail. Interpreting a limiting full-component law additionally uses the finite-component input stated in PB; no growing-\(N\) exhaustion rate is inferred.

## 2. Conductance normalization and optimal unit budget

The Dirichlet form in PC5 counts each unoriented edge once. A vertical column has \(2R\) edges. For any admissible potential,
\[
 1=\left(\sum_{\text{column edges}}\nabla u\right)^2
 \le 2R\sum_{\text{column edges}}(\nabla u)^2,
\]
so its conductance is \(1/(2R)\). There are \(n_R=(2R+1)^2\) disjoint columns in the cube. The potential \(u(x)=(x_1+R)/(2R)\) has zero transverse gradients and attains their combined lower bound:
\[
 c_R(\Omega_R)=n_R/(2R).
\]
There is no missing factor two.

For disjoint vertex sets, first remove every edge between their separate induced networks and all unused vertices. The result is their parallel union, with the common two terminal faces, so its conductance is the sum of their conductances. Adding the remaining cube edges cannot decrease conductance. This proves \(\sum_i g_R(K_i)\le1\). The full cube, or the family of its individual columns, attains one.

Restrict the linear coordinate potential to a component's induced network. Only vertical edges contribute. Each contributes \((2R)^{-2}\), yielding exactly PC8 after division by \(n_R/(2R)\). The event that both endpoints of such an edge belong to the random component is contained in the event that its lower endpoint belongs. There are precisely \(2Rn_R\) candidate vertical edges. Their actual occupation bounds give
\[
 E g_R\le \frac{2Rn_R\,Cq_R}{2Rn_R}=Cq_R\to0.
\]
This is an upper bound on the actual observable mean in the prescribed state. It is not a comparison graph counterexample.

## 3. Clipped amplification and feasible disjoint families

For \(g_{R,\alpha}=\min(1,\alpha g_R)\), the packing sum is at most \(\alpha\). Every set of positive conductance contains a path between the two faces, hence at least \(2R+1\) vertices. Disjointness therefore permits at most \(n_R\) such sets, giving the second upper bound.

The \(n_R\) parallel columns each have normalized conductance \(1/n_R\), so their transformed sum is
\[
 n_R\min(1,\alpha/n_R)=\min(\alpha,n_R).
\]
Thus the optimal budget in PC10 is exact for every \(\alpha\ge0\).

These are legitimate constraints on the actual component class, not extraneous disconnected abstract sets. Any finite connected set has a spanning tree; setting count two on its tree edges, zero on crossing edges, and using a repeated marked source vertex makes it a positive-weight complete augmented component. The Gaussian source is strictly positive at every vertex. Every displayed finite disjoint family can therefore occur successively with positive probability in a containing finite graph. No lower bound uniform in the family size on this realization probability is needed to force a deterministic packing constraint.

Since \(p_{R,\alpha}\le\alpha E g_R\le C\alpha q_R\), positive \(p_{R,\alpha}\ge p_0\) forces the budget at least
\(\min(cp_0/q_R,n_R)\).
The manuscript's comparison with \(1/q_R\) on the selected sequence correctly uses \(\chi_R\ge cR^{3/2}\), which gives \(q_R^{-1}=o(n_R)\). Its all-scale statement is the minimum bound, as explicitly stated.

## 4. All monotone conductance transforms

A Hamiltonian snake in the \(n_R\)-vertex cross-section exists by traversing alternate rows in opposite directions. Consecutive length-\(m\) chunks are connected, disjoint cross-section sets. Their vertical prisms each contain \(m\) columns; the same column lower bound and coordinate upper bound give exactly \(m/(2R)\), even though transverse edges are present.

Hence any nondecreasing \(\varphi:[0,1]\to[0,1]\), \(\varphi(0)=0\), with packing budget \(k\) obeys
\[
 k\ge\lfloor n_R/m\rfloor\,\varphi(m/n_R).
\]
For \(u\ge1/n_R\), put \(m=\lceil n_Ru\rceil\). Then
\(m\le2n_Ru\) and \(\lfloor n_R/m\rfloor\ge n_R/(2m)\), so
\(\varphi(u)\le4ku\).
For \(u<1/n_R\), monotonicity and the \(m=1\) bound give
\(\varphi(u)\le k/n_R\).
Averaging yields
\[
 p_g\le4k E g_R+k/n_R\le k(Cq_R+n_R^{-1}).
\]
If the transform is concave, \(\varphi(u)/u\) is nonincreasing for positive \(u\); above \(1/n_R\) this replaces the coefficient four by one. No concavity is required for the displayed general bound.

Finally \(p_g\le1\) gives
\[
 \frac{p_g^2}{4k}\le C(q_R+n_R^{-1})\to0.
\]
The zero-budget case forces \(p_g=0\). This proves an all-scale obstruction to the entire stated monotone scalar-transform class, including scale-dependent thresholds, rather than only to a fixed amplification parameter. It bounds the lower-certificate value and does not bound the true fourth deficit from above.

## 5. Arbitrary transforms of plane count

The same plane snake, now without vertical extension, partitions the plane into feasible connected sets of exactly \(m\) vertices. For every function \(f:\{0,\ldots,n_R\}\to[0,1]\) with \(f(0)=0\), its deterministic packing budget must satisfy
\[
 k\ge\lfloor n_R/m\rfloor f(m)\ge\frac{n_R}{2m}f(m)
 \quad(1\le m\le n_R).
\]
This tests each integer argument directly; monotonicity is unnecessary. Thus
\(f(m)\le2km/n_R\).
The actual one-visit sum gives \(E|K\cap\Pi_R|\le Cn_Rq_R\), proving
\[
 p_g\le Ckq_R,\qquad
 \frac{p_g^2}{4k}\le Cq_R\to0.
\]
These statements apply at all real source scales. They do not cover a function that distinguishes two different spatial configurations with the same plane count, nor a functional of the internal current multiplicities.

This also clarifies the logical strength of the conclusion: even if a scalar count transform captures a positive fraction of actual components, its deterministic packing budget must grow at least as \(1/q_R\). Positivity of capture alone cannot produce a nonvanishing PB certificate in this class.

## 6. Random-walk capacity check

The root directly reopened the primary [Lawler–Limic author PDF](https://www.math.uchicago.edu/~lawler/srwbook.pdf), Theorem 4.3.1 and Proposition 6.5.5/(6.33), checking their statements. The dimension is \(d\ge3\), and simple random walk is included. This review does not claim a new proof of the book's Green asymptotic or a full-book audit.

For the standard three-dimensional walk,
\(\mathfrak G(x)\asymp(1+|x|)^{-1}\).
The charge characterization in PC16 requires \(\mathfrak Gf\le1\) at **all** vertices, which is the condition used in the manuscript.

For a vertical column \(L\), for every ambient point \(y\),
\[
 \sum_{z\in L}\mathfrak G(y-z)
 \le C\sum_{j=-R}^{R}\frac1{1+|j-y_1|}
 \le C\log(2+R).
\]
Thus the constant charge \(c/\log(2+R)\) on the column is admissible and has total mass at least \(cR/\log(2+R)\). Conversely, for any admissible charge on the cube, evaluating its potential at the origin gives
\[
 1\ge\mathfrak Gf(0)\ge c(R+1)^{-1}\sum_x f(x),
\]
so \(\operatorname{cap}(\Omega_R)\le CR\). The \(n_R\) disjoint columns force the normalized packing budget at least \(cR^2/\log(2+R)\). On the selected sequence its ratio to \(R^3/\chi_R\) is at least
\(cR^{1/2}/\log(2+R)\to\infty\).
No statement about a positive mean of this capacity observable is required.

This is consistent with the usual subadditivity direction for capacity; subadditivity does not give the reverse sum bound that a unit packing budget would require.

## 7. Final scope

All PC1–PC17 assertions pass with their stated scopes. The note establishes genuine failures of several concrete proposed certificates, within the original Gaussian source law or by feasible deterministic packing configurations. It excludes neither arbitrary geometric capture functions nor interaction estimates between two components. It does not prove a Gaussian magnetic limit or refute the original non-Gaussian conformal target.

The useful surviving question is to find a function sensitive to spatial arrangement or to retained interaction information whose mean and disjoint-history budget avoid these bounds. The scalar count and monotone conductance families themselves no longer warrant parameter tuning as a route to a constant PB fourth certificate.
