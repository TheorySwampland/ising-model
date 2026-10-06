# Covariance transport under a current-component deletion

Date: 2026-10-06. At the surviving endpoint \(p=3/2\), deleting an actual sourced-plus-sourceless current component changes the natural observation covariance by a vanishing averaged Hilbert–Schmidt norm whenever the source fourth defect tends to zero. This closes a covariance-reference comparison that does not follow from a small integrated deletion loss alone at that endpoint. It is a finite-first conditional estimate, not a screening theorem or an identification of a replica-product limit.

The marked component in this note is the **augmented** component of one sourced current and one independent sourceless current. It is distinct from the native odd component in [the localized mass theorem](native-localized-mass.md). The proof uses the exact one-visit and source-deletion identities recorded in the inherited [source-cluster collision note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md), together with the native vacancy comparison. No new current law is substituted for the original experiment.

The complete finite argument, endpoint estimate, and dominated-source extension passed an [independent mathematical review](augmented-deletion-covariance-review.md).

## Finite deletion inequality

Let \(H\) be a finite free zero-field Ising ferromagnet. For a deterministic vertex set \(S\), let \(G^{\setminus S}\) be the two-point function of the genuine free model on the induced graph \(H\setminus S\), padded by zero on removed vertices. Then

\[
0\le \Delta^S G(u,v):=G_H(u,v)-G^{\setminus S}(u,v)
\le\sum_{x\in S}G_H(u,x)G_H(x,v).
\tag{1}
\]

Here is the current proof, including its direction. For distinct surviving marks \(u,v\) with \(G_H(u,v)>0\), the fixed-pair version of [native vacancy](native-capacity.md#exact-vacancy-identity) gives

\[
\mathbb P_H^{uv,\mathrm{odd}}(C\cap S=\varnothing)
\le\frac{G^{\setminus S}(u,v)}{G_H(u,v)}.
\tag{2}
\]

Indeed the vacancy identity averages the correlation after deleting all sourceless parity components touching \(S\); every such deleted set contains \(S\), so GKS supplies (2). Equivalently, the complete-record factorization and even-partition domain comparison give the same inside-record inequality. Thus the covariance loss is at most \(G_H(u,v)\) times the native hitting probability. Couple this native component into the component of an independent sourced-plus-sourceless pair. The exact augmented one-visit identity, followed by a union bound, gives

\[
G_H(u,v)\,\mathbb P_H^{uv,0}(C\cap S\ne\varnothing)
\le\sum_{x\in S}G_H(u,x)G_H(x,v),
\]

proving (1). If a mark is removed, its own term in the sum suffices. For \(u=v\), the left side is \(\mathbf1_{\{u\in S\}}\), so the same conclusion is immediate. Zero original correlation causes no division: the left side is then zero.

Now fix nonzero \(w\ge0\), and write

\[
V_H=\mathbb E_H M_w^2,\qquad F_x=\mathbb E_H[M_w\sigma_x].
\]

Let \(Q_w\) choose ordered marks with weights \(w_uw_vG_H(u,v)/V_H\) and take their augmented component \(C\). Repeated marks are retained. The established exact identities are

\[
Q_w(x\in C)=\frac{F_x^2}{V_H},\qquad
\mathbb E_{Q_w}\ell_w(C)=\delta_w,
\tag{3}
\]

where

\[
\ell_w(S)=1-\frac{V_{H\setminus S}(w)}{V_H},\qquad
\delta_w=\frac{3V_H^2-\mathbb E_HM_w^4}{2V_H^2}.
\]

Consequently (1) has the averaged version

\[
\mathbb E_{Q_w}\Delta^C G(u,v)
\le\frac1{V_H}\sum_xF_x^2G_H(u,x)G_H(x,v).
\tag{4}
\]

This averaging uses the actual component law in (3), without an independent approximation to its geometry.

## Endpoint envelope

Work in finite free subgraphs \(H_N\subset\mathbb Z^3\) at \(\beta_c\), containing the source support. Assume the critical power envelope

\[
G_{\beta_c}(x,y)\le C(1+|x-y|)^{-3/2}.
\tag{5}
\]

Let \(w_{N,x}=f(x/N)\), where \(f\) is fixed, smooth, nonnegative, and compactly supported, and assume

\[
V_N\ge vN^{9/2},\qquad v>0.
\tag{6}
\]

The upper bound \(V_N\le CN^{9/2}\) follows from (5). Let the observed vertices \(I_N\) lie in a fixed bounded physical region on which \(f\ge m>0\). All constants below are uniform in the outer free graph. These premises hold along sufficiently accurate finite-box approximations to an endpoint pure-power candidate, but are stated separately from a Gaussian hypothesis.

Summing (5) against the source gives

\[
F_x\le
\begin{cases}
CN^{3/2},&|x|\le C_fN,\\
CN^3(1+|x|)^{-3/2},&|x|>C_fN.
\end{cases}
\]

Increasing the fixed constants if necessary, (3) and (6) therefore imply

\[
Q_w(x\in C)\le CN^{-3/2}(1+|x|/N)^{-3}.
\tag{7}
\]

For \(u,v\in I_N\), insert (7) into (4). The resulting lattice convolution satisfies

\[
\boxed{
\mathbb E_{Q_w}\Delta^C G(u,v)
\le CN^{-3/2}
\left[1+\log\left(2+\frac{N}{1+|u-v|}\right)\right].}
\tag{8}
\]

To verify the logarithm, put \(r=1+|u-v|\). The regions within distance \(r/2\) of either mark contribute a bounded amount to the unweighted convolution: one factor is at most \(Cr^{-3/2}\), while the sum of the other is at most \(Cr^{3/2}\). Between distance comparable to \(r\) and a fixed multiple of \(N\), every dyadic annulus contributes at most a constant. Outside that multiple of \(N\), (7) and the two covariance factors give a summable bound \(CN^{3/2}(1+|x|)^{-6}\), whose total is \(O(N^{-3/2})\). This proves (8), including the coincident-mark case.

## Observation covariance

For any precision profile \(0\le s_i\le C_s\alpha N^{-3/2}\) on \(I_N\), put

\[
K_N=(\sqrt{s_i}G_H(i,j)\sqrt{s_j})_{i,j\in I_N},\qquad
K_N^C=(\sqrt{s_i}G^{\setminus C}(i,j)\sqrt{s_j})_{i,j\in I_N}.
\]

The matrices refer to zero-field spin covariances before observing the Gaussian channel. For every \(0<\varepsilon\le1\), with \(\rho=\varepsilon+N^{-1}\),

\[
\boxed{
\mathbb E_{Q_w}\|K_N-K_N^C\|_{\mathrm{HS}}^2
\le C\alpha^2\left[
\rho^{3/2}\bigl(1+\log(2+\rho^{-1})\bigr)
+\varepsilon^{-3/2}\delta_w\right].}
\tag{9}
\]

Only entrywise positivity is used; no positive-semidefinite order for \(G_H-G^{\setminus C}\) is asserted. In fact \(0\le\Delta^C G\le G_H\), so \((\Delta^C G)^2\le G_H\Delta^C G\) entrywise.

For pairs with \(|i-j|\le\varepsilon N\), this observation, (5), and (8) bound the expected squared norm by

\[
C\alpha^2N^{-3/2}
\sum_{|z|\le\varepsilon N}(1+|z|)^{-3/2}
\left[1+\log\left(2+\frac{N}{1+|z|}\right)\right].
\tag{10}
\]

The factor \(N^{-3/2}\) includes both precisions and the \(O(N^3)\) choices of the first vertex. Summing inward dyadic annuli bounds (10) by the first term of (9); the lattice cutoff is precisely the added \(N^{-1}\) in \(\rho\).

On the remaining pairs, \(G_H(i,j)\le C(\varepsilon N)^{-3/2}\). Moreover, the source plateau and entrywise GKS imply

\[
m^2\sum_{i,j\in I_N}\Delta^C G(i,j)
\le V_N-V_{H_N\setminus C}(w_N)=V_N\ell_w(C).
\tag{11}
\]

Multiply (11) by \(C\alpha^2N^{-3}(\varepsilon N)^{-3/2}\), use \(V_N\le CN^{9/2}\), and average with (3). This gives the second term of (9).

It follows that, whenever \(\delta_{w_N}\to0\),

\[
\boxed{\mathbb E_{Q_{w_N}}\|K_N-K_N^C\|_{\mathrm{HS}}^2\longrightarrow0}
\tag{12}
\]

at every fixed finite \(\alpha\). The order is first \(N\to\infty\) at fixed \(\varepsilon\), then \(\varepsilon\downarrow0\). Vanishing fourth defect is supplied, for example, by the hypothetical full Gaussian moment branch.

The estimate also transfers to dominated source experiments. If \(0\le v_N\le A w_N\) and \(V_N(v_N)\ge cV_N(w_N)\), their complete marked current laws obey \(Q_{v_N}\le(A^2/c)Q_{w_N}\) recordwise. Thus the expectation in (12) may use \(Q_{v_N}\) while the Gaussian-branch hypothesis is checked on the plateau source \(w_N\). For positive cross-source weights, require \(0\le a_N\le A w_N\), \(0\le b_N\le B w_N\), and \(\langle a_N,G_H b_N\rangle\ge cV_N(w_N)\). The same calculation then gives \(Q_{a_N,b_N}\le(AB/c)Q_{w_N}\).

## Scope

Below the endpoint, a deterministic covariance domination and small integrated deletion loss already give a Hilbert–Schmidt comparison because the squared covariance kernel is locally integrable. At \(p=3/2\), that argument has a logarithmic diagonal gap. The actual current one-visit law in (3) supplies the additional averaged bound (8) that removes it.

This is a comparison of Gaussian reference covariances. It does not by itself control a likelihood ratio with the actual output law in the denominator. Nor does it repair the inherited raw replica-product proof: the unrenormalized product covariance remains logarithmically nonintegrable at the endpoint. An occupation-law extension needs a separate matched-reference argument and uniform integrability. No screening, positive current meeting, or Gaussian exclusion follows from (12) alone.
