# Boundary pinning and two-vacuum finiteness on arbitrary critical deleted domains

DV-v1; Ising 3.3.3; 2026-10-09 UTC. Author: foundation_audit. This is an author-frozen candidate for complete independent review, not an additional review of its ancestors.

The original three-dimensional non-Gaussian conformal-limit problem remains open. The result below concerns the original critical spin/current law at fixed lattice spacing. It assumes no deficit-collapse sequence, scaling exponent or Gaussian source, and proves no positive Binder amplitude or conformal covariance.

## 1. Statement and exact laws

Let \(H=(V_H,E_H)\) be any deterministic vertex/edge subgraph of the nearest-neighbor lattice \(\mathbb Z^3\). Every retained edge has coupling \(\beta_c\); hole boundaries are free. The graph may be disconnected, finite, have infinitely many holes, or have finite and infinite graph components. Let \(H_N=H\cap\Lambda_N\) with its induced retained edges and free boundary. The two colors are independent sourceless integer currents on \(H_N\). An isolated retained physical root is a singleton component even though its parity source is empty.

The critical spin input is the already adopted UC theorem: the original critical model has zero plus magnetization and every such \(H\) has a unique spin Gibbs state \(\mu_H\), approached by its finite free boxes. Put
\[
m_L(x)=\langle\sigma_x\rangle_{\Lambda_L}^{+}
\quad (x\in\Lambda_L).
\tag{DV1}
\]
Here all ambient nearest-neighbor bonds, including boundary bonds to plus spins, are present. For each fixed \(x\), \(m_L(x)\to0\). There is no rate assertion for this quantity in this note.

**Result.** The finite free integer-current laws have a unique local-count limit on \(H\). For its independent pair \(Q_H^{00}\), and every retained \(x\in\Lambda_L\),
\[
Q_H^{00}\!\left(C_x\not\subset\Lambda_L\right)
\le m_L(x)^2.
\tag{DV2}
\]
The same bound holds in every finite free outer subgraph containing the retained graph on \(\Lambda_{L+1}\). Thus every component of the positive union of the two currents is almost surely finite. For any fixed finite set of physical marks, their complete two-color integer component records in \(H_N\) converge in total variation to the corresponding records under \(Q_H^{00}\).

The finite mechanism is a boundary-set hitting inequality, proved below. It does not assert FKG or stochastic monotonicity of a current support, nor use translation invariance of \(H\), uniqueness of an infinite current cluster, or a passage from fixed-pair connectivity alone.

## 2. A finite boundary-set inequality

Let \(G=(V,E)\) be a finite graph with arbitrary nonnegative finite couplings. Use normalized spin partition functions, so
\[
Z(G)=2^{-|V|}\sum_{\sigma}\exp\!\left(\sum_{e=uv}J_e\sigma_u\sigma_v\right)
=\sum_{\partial n=\varnothing}\prod_e\frac{J_e^{n_e}}{n_e!}.
\tag{DV3}
\]
Deleting isolated vertices has no effect on \(Z\). For \(x\notin B\subset V\), write \(m_G^{B+}(x)\) for the magnetization when all spins of \(B\) are fixed plus. If \(B=\varnothing\), this is zero by finite-volume spin-flip symmetry. Then
\[
Q_G^{00}(x\longleftrightarrow B)\le \bigl(m_G^{B+}(x)\bigr)^2.
\tag{DV4}
\]
If \(x\in B\), both sides are one under the natural convention; if \(B\) is empty, both sides are zero.

For the proof, adjoin a new ghost vertex \(g\). Give each edge \(bg\), \(b\in B\), coupling \(h\ge0\), and call the resulting zero-field graph \(G_h\). A zero-coupling isolated ghost at \(h=0\) does not alter the original two-current law on \(E\).

For each \(S\subset V\setminus B\) containing \(x\), let \(W(S)\) be the sum of the products of the two sourceless current weights on \(G[S]\), restricted to the event that their positive union connects every vertex of \(S\). Set \(W(\{x\})=1\) when there are no internal edges. The coefficients are nonnegative and do not depend on \(h\). Exact component factorization gives
\[
Q_{G_h}^{00}(C_x\cap B=\varnothing)
=\sum_{\substack{S\subset V\setminus B\\x\in S}}
W(S)\left[\frac{Z(G_h\setminus S)}{Z(G_h)}\right]^2.
\tag{DV5}
\]
Indeed all crossing counts are zero on a complete component record. The remaining two colors are arbitrary vacuum currents in the true vertex complement. A component avoiding \(B\) also avoids \(g\), since all edges at \(g\) meet \(B\); hence DV5 has exhausted the event.

For every summand, differentiation along the ghost couplings gives
\[
\frac{d}{dh}\log\frac{Z(G_h\setminus S)}{Z(G_h)}
=\sum_{b\in B}\!
\left(\langle\sigma_b\sigma_g\rangle_{G_h\setminus S}
      -\langle\sigma_b\sigma_g\rangle_{G_h}\right)\le0.
\tag{DV6}
\]
This is the ordinary ferromagnetic spin GKS comparison after replacing the removed vertices and incident couplings by isolated zero-coupling vertices. Both displayed endpoints are retained because \(S\cap B=\varnothing\). All fields are zero. Thus the avoidance probability in DV5 is nonincreasing in \(h\), and
\[
Q_G^{00}(x\longleftrightarrow B)
\le Q_{G_h}^{00}(x\longleftrightarrow B).
\tag{DV7}
\]
Only the ghost edges are increased. DV7 is not monotonicity under arbitrary changes to the current-support law or to its internal couplings.

In \(G_h\), the standard finite switching identity is
\[
Q_{G_h}^{00}(x\longleftrightarrow g)
=\langle\sigma_x\sigma_g\rangle_{G_h}^{\,2}.
\tag{DV8}
\]
For clarity, switching the two identical \(xg\) source pairs into two empty source sets leaves precisely the indicator that \(x\) and \(g\) are connected in the total current; dividing by \(Z(G_h)^2\) proves DV8. This is a finite-graph identity.

There is also a uniform elementary control on a ghost edge being absent in both colors. Let \(G_h^{(b)}\) have only the edge \(bg\) removed. Expansion in this one edge gives
\[
Q_{G_h}^{00}(n^{(1)}_{bg}+n^{(2)}_{bg}=0)
=\left[\frac{Z(G_h^{(b)})}{Z(G_h)}\right]^2
=\frac{1}{\cosh^2h\,
 (1+\tanh h\,\langle\sigma_b\sigma_g\rangle_{G_h^{(b)}})^2}
\le\operatorname{sech}^2h.
\tag{DV9}
\]
The last correlation is nonnegative by GKS. If all the ghost edges are positive in the union, then hitting \(B\) and hitting \(g\) are equivalent. A union bound, DV7 and DV8 yield
\[
Q_G^{00}(x\longleftrightarrow B)
\le \langle\sigma_x\sigma_g\rangle_{G_h}^{\,2}
+|B|\operatorname{sech}^2h.
\tag{DV10}
\]
No independence of the ghost-edge events is claimed.

The graph is finite in this step. As \(h\to\infty\), its spin measure concentrates on \(\sigma_b=\sigma_g\) for all \(b\in B\). Conditioning on \(\sigma_g=+1\), and using global spin-flip symmetry, identifies the limit of \(\langle\sigma_x\sigma_g\rangle\) with \(m_G^{B+}(x)\). Passing DV10 proves DV4. We take no infinite-coupling current-law limit; DV9 and the finite spin sum suffice.

## 3. Arbitrary retained inner geometry

Fix \(L\), put \(D=V_H\cap\Lambda_L\), and let \(B\) be the retained vertices outside \(\Lambda_L\) adjacent in \(H\) to \(D\). This is a finite set contained in \(\Lambda_{L+1}\). In a finite free outer graph \(G\subset H\) containing every retained vertex and edge on \(\Lambda_{L+1}\), a path from \(x\in D\) out of \(\Lambda_L\) first hits \(B\). Hence DV4 applies to the exact escape event.

Once \(B\) is fixed plus, all interactions of \(D\) with the rest of \(G\) are through fixed spins. The spin marginal in \(D\) is therefore precisely the finite Ising model on the retained internal edges of \(D\), with nonnegative boundary fields
\[
h_i^{H,L}=\beta_c\,|\{b\in B:\{i,b\}\in E_H\}|.
\tag{DV11}
\]
This factorization remains valid if \(D\) or \(G\) is disconnected. If \(B=\varnothing\), escape is impossible and the magnetization in each finite unpinned component is zero.

Embed the missing vertices of \(\Lambda_L\) as isolated spins, then increase the missing internal couplings and boundary fields to those of the ambient plus-boundary cube. Every increase is nonnegative. Spin GKS monotonicity gives
\[
0\le m_G^{B+}(x)=m_{D,H}^{+}(x)\le m_L(x).
\tag{DV12}
\]
Combining DV4 and DV12 proves DV2 uniformly in the finite outer graph. In contrast with the inherited FE reflected screen, the retained inner graph here need not contain any complete lattice cube. Its arbitrary missing edges are handled on the spin side after the boundary pinning comparison, not by changing the coefficients \(W(S)\) in DV5.

## 4. Integer-current construction and the infinite event

This section uses UC's actual fixed-domain free-spin limit and the local-count argument already written in FE. The reconstruction is included to specify the law before using the escape estimate.

For a finite set \(F\) of retained edges, and an integer vector \(k\ge0\), finite free-volume current expansion gives
\[
Q_{H_N}^{0}(n_F=k)
=\left(\prod_{e\in F}\frac{\beta_c^{k_e}}{k_e!}\right)
\left\langle \sigma_{\partial k}
\exp\!\left[-\beta_c\sum_{e\in F}\sigma_{u(e)}\sigma_{v(e)}\right]
\right\rangle_{H_N}.
\tag{DV13}
\]
The empty-source normalizer is one; no source ratio is suppressed. The expectation is a bounded spin cylinder function. UC implies convergence of each atom in DV13, independently of the chosen free exhaustion. Moreover
\[
E_{Q_{H_N}^0}n_e=\beta_c\,\langle\sigma_{u(e)}\sigma_{v(e)}\rangle_{H_N}
\le\beta_c.
\tag{DV14}
\]
For any fixed \(F\), this yields tightness of the count vector on \(\mathbb N^F\). The limiting atom masses sum to one, and convergence is in total variation on that countable space. Consistency gives a law on all retained edge counts. The zero parity constraint at each vertex passes by finite-degree locality. Taking the product of the two independent limits constructs \(Q_H^{00}\); independence is preserved. Absent edges may be extended by count zero without changing any assertion.

For each fixed \(L\), the event that the component of \(x\) exits \(\Lambda_L\) is determined by the finite set of retained edges having at least one endpoint in \(\Lambda_L\). Any escape path has a first-exit prefix using only these edges. Local-count total variation therefore passes the finite escape bound to \(Q_H^{00}\), proving DV2 for the infinite law.

For fixed \(x\), the exit events decrease to the event that \(C_x\) is infinite. Since \(m_L(x)\to0\), continuity from above gives \(Q_H^{00}(|C_x|=\infty)=0\). The vertex set is countable, so all components are finite simultaneously almost surely. The countable union is taken separately for each deterministic \(H\); this is not a simultaneous coupling over all masks.

To see the complete-record statement, retain all marks present in \(H\). At a fixed \(L\) containing them, their cemetery-truncated union record is determined by the same finite set of edges and includes both integer colors. It therefore converges in TV by DV13–14. The probability that truncation changes the record is at most
\[
\sum_{x\in M\cap V_H}m_L(x)^2
\tag{DV15}
\]
in both the finite and infinite laws. The full-record space is countable: finite embedded vertex sets, finite colored count vectors and physical mark labels, including repeats and isolated roots. The triangle inequality between a record and its truncation proves full-record TV, first taking the outer free exhaustion at fixed \(L,H,M\), and then \(L\to\infty\). No macroscopically moving source or observer limit has been interchanged.

## 5. Provenance and the remaining boundary

DV5 and its partition-ratio derivative use the same complete-component factorization and GKS mechanism as FE13 and its complete review. The present finite addition is to increase only the boundary-to-ghost edges, pay the finite error DV9, and use the strong-spin pinning limit. UC supplies the arbitrary-domain spin kernel and critical magnetization input. FE supplies the retained local-count/truncation method. ID's finite-hole positive conditioning remains valid in its original scope; the present proof does not condition on infinitely many zero-current edges. AR's unpunctured Gaussian-return screen is old context, not a premise of DV4.

A bounded primary check was made after the independent source preparation. Klausen's arXiv:2006.15897v2 records the fixed-pair square identity and distinguishes it from general connection/support monotonicity. Hansen–Jiang–Klausen arXiv:2506.10765v2 states finite XOR/double-current couplings, including a single current at coupling \(2J\) on an agreement graph. None of these couplings is used as a claimed domination by one original FK configuration here. Hansen–Klausen arXiv:2607.07616v1 states its infinite-cluster/end theorem for transitive amenable graphs; that theorem is not imported to arbitrary \(H\). The adopted reading ranges, failed versioned retrievals and external cache identities are separately recorded. These are bounded checks, not a full-literature absence or priority claim.

The argument gives a positive answer to the stated deterministic-deleted-domain two-vacuum question. It also provides the displayed qualitative uniform-in-domain escape bound. It does not give a rate for \(m_L\), an FK domination of the full double-current support, a statement for three or more independent currents, a uniform estimate for moving sourced currents, or a new original-Gaussian collision/native-response payment. The original conformal-limit problem remains open.
