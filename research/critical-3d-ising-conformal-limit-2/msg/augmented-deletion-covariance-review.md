# Review of covariance transport under current deletion

Date: 2026-10-06. This is an independent mathematical review of [the covariance transport proof](augmented-deletion-covariance.md), equations (1)–(12), including the source-domination corollary. The stated endpoint estimate passes. The conclusion is an averaged Hilbert–Schmidt comparison of the original and genuinely deleted observation covariances at fixed observation strength. It supplies no raw replica-product limit or occupation-law theorem.

## Finite current law

The experiment keeps the original finite free zero-field ferromagnet. It chooses ordered source marks with probability \(w_aw_bG_H(a,b)/V_H(w)\), then samples an \(a\triangle b\)-sourced current and an independent sourceless current under their usual normalized laws. Its marked component includes the mark when \(a=b\). This is the augmented component, rather than the single-current odd component used in other native-geometry statements.

The two exact inputs have consistent normalizations:

\[
Q_w(x\in C)=\frac{F_x^2}{V_H(w)},\qquad
\mathbb E_{Q_w}\left[1-\frac{V_{H\setminus C}(w)}{V_H(w)}\right]
=\frac{3V_H(w)^2-\mathbb E_H M_w^4}{2V_H(w)^2}.
\]

They are the one-visit switching identity and the source-deletion identity recorded in the inherited [source-cluster collision note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md). In the latter identity, the source is restricted after the free Ising measure has been recomputed on the induced complement. Neither masking a full-graph sample nor conditioning its spins gives the deleted covariance used here.

For the deterministic deletion inequality, let \(T_S\) be the union of sourceless parity components touching \(S\). The fixed-pair specialization of [native vacancy](native-capacity.md#exact-vacancy-identity) is

\[
P_H^{uv,\mathrm{odd}}(C\cap S=\varnothing)
=\mathbb E_H^{\mathrm{even}}
\frac{G_{H\setminus T_S}(u,v)}{G_H(u,v)}
\le \frac{G_{H\setminus S}(u,v)}{G_H(u,v)}.
\]

Thus the direction of the claimed loss comparison is correct. The odd marked component can be coupled inside the marked component of the sourced-plus-sourceless pair. A union bound and the fixed-pair one-visit identity then give

\[
G_H(u,v)-G_{H\setminus S}(u,v)
\le G_H(u,v)P_H^{uv,0}(C\cap S\ne\varnothing)
\le\sum_{x\in S}G_H(u,x)G_H(x,v).
\]

The proof handles all exceptional cases explicitly. If a mark is deleted, its own summand supplies \(G_H(u,v)\). If \(u=v\), the loss is the indicator that \(u\) was deleted. If \(G_H(u,v)=0\), GKS makes the loss zero, so no division is required. Averaging the finite sum against the actual augmented law proves equation (4) without any independence assumption on the geometry.

## Endpoint estimate

The assumptions are sufficient and explicit: a global critical upper bound \(G_{\beta_c}(x,y)\le C(1+|x-y|)^{-3/2}\), a fixed compact nonnegative source \(f\), a positive plateau on the observed region, and the finite-volume lower bound \(V_N\ge vN^{9/2}\). Domain monotonicity transfers the critical upper bound to every finite free graph under consideration. Summing that envelope gives the corresponding variance upper bound and both stated bounds on \(F_x\). No lower bound on every individual finite-volume correlation is used.

For \(u,v\) in the observed region, choose a fixed large multiple of \(N\) containing that region and the source support. Inside it, \(F_x^2/V_N\le CN^{-3/2}\). If \(d=|u-v|\), the lattice convolution satisfies

\[
\sum_{|x|\le KN}(1+|u-x|)^{-3/2}(1+|v-x|)^{-3/2}
\le C\left[1+\log\left(2+\frac{N}{1+d}\right)\right].
\]

The neighborhoods of the two marks contribute a constant, and each larger dyadic annulus contributes a constant. Outside that region, \(F_x^2/V_N\le CN^{3/2}(1+|x|)^{-3}\) and the two covariance factors contribute another \((1+|x|)^{-3}\). The resulting tail sums to \(CN^{-3/2}\). This verifies equation (8), including \(u=v\), uniformly in the outer graph.

The near-diagonal calculation uses only the entrywise inequality \((\Delta G)^2\le G_H\Delta G\). The precisions contribute \(C\alpha^2N^{-3}\), the first vertex contributes \(O(N^3)\) choices, and equation (8) contributes \(N^{-3/2}\). These are exactly the factors in equation (10).

For completeness, set \(m_N=1+\varepsilon N\). The remaining radial sum is bounded by

\[
\begin{aligned}
&\sum_{|z|\le\varepsilon N}(1+|z|)^{-3/2}
\left[1+\log\left(2+\frac{N}{1+|z|}\right)\right]\\
&\hspace{12mm}\le
Cm_N^{3/2}\left[1+\log\left(2+\frac{N}{m_N}\right)\right].
\end{aligned}
\]

One can separate the logarithm using
\(\log(2+N/a)\le\log(2+N/m_N)+\log(m_N/a)\) for \(a\le m_N\); both weighted sums are \(O(m_N^{3/2})\). Consequently the near term has exactly the claimed dependence on \(\rho=\varepsilon+N^{-1}\). The full diagonal is at most \(C\alpha^2N^{-3/2}[1+\log(2+N)]\), which this bound retains even when \(\varepsilon N<1\).

For the far term, the plateau gives

\[
m^2\sum_{i,j\in I_N}\Delta G(i,j)
\le\sum_{i,j}w_iw_j\Delta G(i,j)
=V_N\ell_w(C).
\]

Combining this with \(G_H(i,j)\le C(\varepsilon N)^{-3/2}\), the precision bound, and \(V_N\le CN^{9/2}\) gives \(C\alpha^2\varepsilon^{-3/2}\ell_w(C)\). Averaging supplies exactly the second term of equation (9). This uses entrywise positivity, without asserting a positive-semidefinite order for the covariance difference.

The constants depend on the fixed envelope, source, plateau, observed region, and precision bound. They do not depend on the outer free graph once the stated variance lower bound holds. In particular, all arguments remain finite-volume statements and may be applied along the stipulated accurate finite-box sequence. Taking \(N\to\infty\) at fixed \(\varepsilon\), followed by \(\varepsilon\downarrow0\), proves equation (12) whenever \(\delta_{w_N}\to0\). The observation strength \(\alpha\) is fixed in this conclusion.

## Source domination

If \(0\le v_N\le A w_N\) and \(V_N(v_N)\ge cV_N(w_N)\), the conditional current law at fixed marks is unchanged. The ratio of complete marked-record weights is therefore at most \(A^2/c\). This proves the stated domination \(Q_{v_N}\le(A^2/c)Q_{w_N}\), so every nonnegative covariance-error observable transfers with that factor. No separate fourth-defect hypothesis for \(v_N\) is needed.

For the cross-source version, both endpoint sources must be dominated: if \(0\le a_N\le A w_N\), \(0\le b_N\le B w_N\), and

\[
a_N^{\mathsf T}G_Hb_N\ge cV_N(w_N),
\]

then the ordered cross-source experiment obeys \(Q_{a_N,b_N}\le(AB/c)Q_{w_N}\) recordwise. A comparable cross-covariance normalizer without the endpoint-source domination would not suffice. With these hypotheses explicit, the cross-source corollary passes as well.

## Scope

The result removes the endpoint logarithmic obstruction for this averaged covariance difference by using the actual augmented one-visit law. It does not make the individual covariance Hilbert–Schmidt at \(p=3/2\), and it does not make the unrenormalized independent-replica product locally square-integrable. The final scope paragraph correctly separates covariance-reference transport from control of a likelihood ratio with the actual output density in its denominator. An occupation-law argument would require its own matched-reference comparison and uniform-integrability proof. No screening estimate, positive current-meeting bound, or exclusion of the hypothetical Gaussian branch is established here.
