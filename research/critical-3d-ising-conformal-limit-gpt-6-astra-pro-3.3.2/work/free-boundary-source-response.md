# A quantitative free-boundary deficit for the actual source response

Date: 2026-10-06. This note proves a finite mixed-domain switching identity and a quantitative bound for a fixed pair's free-boundary deficit. It then applies that bound to the complete positive Taylor-source response of the prescribed critical free Ising state on the cubic lattice. The bound uses the native susceptibility, with no presumed critical exponent. Logarithmic integrability of the resulting individual rooted covariance is obtained under an explicit additional variance-growth condition.

## 1. Finite mixed domains and the exact switching event

Let \(G=(V,E)\) be a finite graph with finite nonnegative pair couplings. Let \(B\subset V\) contain distinct vertices \(u,v\), and use the induced graph on \(B\), with its inherited couplings. For the normalized-current calculations suppose that \(u,v\) are joined through positive-coupling edges in \(B\). Write

\[
Z_A^D=\sum_{\partial n=A}w_D(n),\qquad
G_D(a,b)=Z_{\{a,b\}}^D/Z_0^D,
\qquad G_D(a,a)=1.
\tag{BD1}
\]

Every source set in this notation is interpreted by symmetric difference. In particular, coincident marks cancel in the current boundary. Couple two independent currents with sources and domains

\[
(n_1,n_2)\sim\mathbb P_G^{\{u,v\}}\otimes\mathbb P_B^{\varnothing}.
\tag{BD2}
\]

For \(a,b\in B\), let \(I_B(a,b)\) denote their connection using only edges of \(B\), in the support of \(n_1|_{E(B)}+n_2\). This is a connection in the common domain of the two currents. The total first current may also have edges outside \(B\).

The exact identities are

\[
\boxed{
\mathbb E I_B(u,v)=\frac{G_B(u,v)}{G_G(u,v)},\qquad
\mathbb E I_B(u,x)=
\frac{G_G(v,x)G_B(u,x)}{G_G(u,v)}\quad(x\in B).
}
\tag{BD3}
\]

Here the same probability law (BD2) is used in both expressions. The second identity is a marked visit inside the common domain; it is not a formula for unrestricted connection through the full graph.

To prove the first equality, fix the total current on \(E(B)\) and every first-current count outside \(B\). Inside \(B\), the product of factorial weights has the usual binomial decomposition into two colors. On the event \(I_B(u,v)=1\), exchange the colors along a path from \(u\) to \(v\) chosen from this fixed total. This changes the source sets from \((\{u,v\},\varnothing)\) to \((\varnothing,\{u,v\})\), with domains still \((G,B)\). The second current in the latter sector contains a path from \(u\) to \(v\) inside \(B\), so no event indicator is needed on that side. Consequently

\[
\sum_{\substack{\partial n_1=\{u,v\}\text{ on }G\\
\partial n_2=\varnothing\text{ on }B}}
w_G(n_1)w_B(n_2)I_B(u,v)
=Z_0^G Z_{\{u,v\}}^B.
\tag{BD4}
\]

Division by \(Z_{\{u,v\}}^G Z_0^B\) proves the ratio. The same exchange along a path from \(u\) to \(x\) changes the boundaries to \((\{v,x\},\{u,x\})\). Its second current again forces the required common-domain connection. The unnormalized right side is \(Z_{\{v,x\}}^G Z_{\{u,x\}}^B\), proving the second identity. For \(x=u\), the connection is the trivial length-zero path and the formula gives one directly. This proof neither recolors exterior edges nor changes the exterior source normalizer.

## 2. First exit gives a boundary sum

Let

\[
\partial_G B=\{x\in B:\exists y\in V\setminus B,\ xy\in E\}.
\tag{BD5}
\]

A current with boundary \(\{u,v\}\) contains an ordinary path between the two vertices: the component of \(u\) must contain the other odd vertex. If this path cannot be chosen entirely in the common-domain support, a path in the first current has a first exit from \(B\). Its last vertex \(x\in B\) belongs to \(\partial_GB\), and the preceding path gives \(I_B(u,x)=1\). Hence, pointwise under (BD2),

\[
1-I_B(u,v)\le\sum_{x\in\partial_GB} I_B(u,x).
\tag{BD6}
\]

Together with (BD3), this proves

\[
\boxed{
0\le1-\frac{G_B(u,v)}{G_G(u,v)}
\le\frac{1}{G_G(u,v)}
\sum_{x\in\partial_GB}G_G(v,x)G_B(u,x).
}
\tag{BD7}
\]

The inequality remains correct when the boundary sum exceeds one. It is also a direct proof of the relevant two-point domain comparison. The outer graph may be much larger than the observation window; no assumption relates those two scales.

## 3. Passage to the critical free state

Now let \(G(x-y)\) be the prescribed infinite-volume, zero-field, free critical nearest-neighbor Ising two-point function on \(\mathbb Z^3\). Fix neighboring sites \(u,v\), and let

\[
B_R(u)=\{x\in\mathbb Z^3:|x-u|_\infty\le\lfloor R\rfloor\},
\qquad R\ge2.
\tag{BD8}
\]

Keep \(R,u,v\) fixed while the outer free boxes tend to the full lattice. Every term in (BD7) is a fixed finite spin correlation. Their convergence gives

\[
\boxed{
b_R:=1-\frac{G_{B_R(u)}(u,v)}{G(u-v)}
\le\frac{1}{G(u-v)}
\sum_{x\in\partial B_R(u)}G(v-x)G_{B_R(u)}(u,x).
}
\tag{BD9}
\]

No infinite-volume mixed-current law is needed for this passage. The quantities on the right still use the actual free-window correlation in their second factor. The neighboring correlation in the denominator satisfies

\[
G(u-v)\ge\tanh\beta_c>0
\tag{BD10}
\]

by retaining its single bond and then increasing the other nonnegative couplings. The critical coupling is fixed and finite.

Set

\[
q(r)=G(\lfloor r\rfloor e_1),\qquad
\chi_R=\sum_{|x|_\infty\le\lfloor R\rfloor}G(x),\qquad
a_R=\frac{\chi_R}{R^2}.
\tag{BD11}
\]

The retained MMS and shell estimates give, for \(R\ge2\),

\[
G(v-x)\le q(\lfloor R\rfloor-1),\qquad
G_{B_R(u)}(u,x)\le G(x-u)\le q(\lfloor R\rfloor),
\]

\[
q(\lfloor R\rfloor-1)\le C\chi_R/R^3,
\qquad |\partial B_R(u)|\le CR^2.
\tag{BD12}
\]

For the third inequality, restrict the susceptibility to an inner cube on which the \(\ell^1\) distance is at most \(\lfloor R\rfloor-1\), then use the MMS lower comparison. Finite rounding cases are absorbed in the constant. Thus no monotone radial-density asymptotic is assumed.

Equations (BD9)–(BD12) imply the quantitative native bound

\[
\boxed{0\le b_R\le\min\{1,Ca_R^2\}.}
\tag{BD13}
\]

The constants are independent of \(R\), the translate \(u\), and the choice among the six neighboring directions. Free-state convergence already gives \(b_R\to0\); (BD13) additionally relates its size to the actual covariance. The native infrared bound only gives \(a_R\le C\). It does not turn (BD13) into an unconditional polynomial rate.

## 4. Complete positive Taylor source and a square-root window

Use the actual Gaussian source and its own infinite-state variance,

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
V_N=\mathbb E(w_N\cdot\sigma)^2,\quad
f_N=V_N^{-1/2}w_N,\quad Y_N=f_N\cdot\sigma.
\tag{BD14}
\]

For \(z>0\), the complete rooted odd Taylor law includes the ordered source list, its multiplicities, its spin-correlation weight, and the two currents. Let \(K_u\) count source occurrences in the root component, and let \(I_{uv}\) be the total-current connection of neighboring roots. Define

\[
\bar q_u(N,z)=\mathbb E_u I_{uv}
=G(u-v)\frac{m_v(N,z)}{m_u(N,z)},
\quad
\bar\delta_u(N,z)=\operatorname{Cov}_u(K_u,I_{uv}),
\tag{BD15}
\]

where \(m_x(N,z)=\mathbb E_{zf_N}\sigma_x>0\). The covariance is taken in the whole source-list/current law. It is not the average of covariances separately normalized for each list.

The companion complete-Taylor proof establishes, for roots in \(|u|,|v|\le AN\), bounded \(0<z\le Z\), and windows contained in a fixed enlarged macroscopic region,

\[
\frac{|\bar\delta_u(N,z)|}{\bar q_u(N,z)}
\le C_{A,Z}z^2\left[
N^{-1}+\frac{R^2\chi_N}{N^3}+\frac{R^3}{N^3}+b_R
\right].
\tag{BD16}
\]

The same statement holds with the two roots interchanged. The derivation retains the common marked normalizer before the Taylor summation, as well as labels inside the window. Its positive augmentation estimate and the native profile theorem are separate inputs; the latter supplies \(O(z^2/N)\).

Choose \(R=\max\{2,\lfloor\sqrt N\rfloor\}\). The fixed-ratio susceptibility comparison handles integer parts. Combining (BD13) with (BD16) yields, for all sufficiently large real \(N\),

\[
\boxed{
\frac{|\bar\delta_u(N,z)|}{\bar q_u(N,z)}
\le C_{A,Z}z^2
\left[N^{-1}+a_N+a_{\sqrt N}^{\,2}\right].
}
\tag{BD17}
\]

This is an actual-model bound in terms of the native susceptibility, valid without regular variation. The \(R^3/N^3\) term has become \(N^{-3/2}\) and is absorbed by \(N^{-1}\). There is no claim that all three terms are unconditionally integrable.

## 5. What fixed power or regular variation would supply

The already proved positive Gaussian comparison is

\[
V_N\asymp N^3\chi_N.
\tag{BD18}
\]

Consequently, if for some \(\alpha<2\) and positive slowly varying \(L\),

\[
V_N=N^{3+\alpha}L(N),
\tag{BD19}
\]

then \(a_N\le C N^{\alpha-2}L(N)\) and \(a_{\sqrt N}^2\le C N^{\alpha-2}L(\sqrt N)^2\). Keeping these slowly varying factors gives

\[
\frac{|\bar\delta_u(N,z)|}{\bar q_u(N,z)z^2}
\le C_{A,Z}\left[
N^{-1}+N^{-(2-\alpha)}\{L(N)+L(\sqrt N)^2\}
\right].
\tag{BD20}
\]

For every \(0<\varepsilon<2-\alpha\), the continuous slowly varying function arising from (BD19) satisfies \(L(N)+L(\sqrt N)^2\le C_\varepsilon N^\varepsilon\) eventually. A short proof uses the defining ratio at two and its uniform bound on \([1,2]\): iterate \(L(2r)/L(r)\le2^{\varepsilon/2}\), and bound the final compact-ratio factor. The same argument applies to \(L(\sqrt N)^2\). Thus the right side of (BD20) is integrable against \(dN/N\).

In the requested pure-power convention, \(3+\alpha=6-2\Delta_\sigma\), so \(2-\alpha=2\Delta_\sigma-1\). Under a fixed finite nonzero Gaussian amplitude and \(\Delta_\sigma>1/2\), the displayed bound is therefore

\[
\boxed{
\sup_{\substack{|u|,|v|\le AN,\ u\sim v\\0<z\le Z}}
\frac{|\bar\delta_u(N,z)|}{\bar q_u(N,z)z^2}
\le C_{A,Z}\left[N^{-1}+N^{-(2\Delta_\sigma-1)}\right].
}
\tag{BD21}
\]

This conclusion does not require a limiting amplitude to be established if the weaker hypothesis (BD19) is available. More generally, the integrability condition \(\int^\infty a_N\,dN/N<\infty\) already suffices in (BD17): \(a_N\) is bounded by the infrared estimate, and the substitution \(r=\sqrt N\) bounds \(\int a_{\sqrt N}^2\,dN/N\) by a constant times \(\int a_r\,dr/r\).

## 6. Remaining macroscopic issue and source record

The exponent in (BD21) is less than one throughout the original range \(1/2<\Delta_\sigma<1\). Summing an absolute adjacent-root bound over a path of order \(N\) therefore does not produce a vanishing macroscopic error. The result closes a local logarithmic summability requirement under the stated normalization hypothesis. It does not prove that hypothesis, give a sign to the individual rooted connection covariance, or prove convergence of the centered radial surplus integral.

The exact native equation remains \(\partial_{\log N}\log M_N(z)=-\nu_{N,z}(q_N-k_N)\). Its source coefficient changes sign. The mixed-domain boundary estimate supplies neither a sign nor a summable bound for that complete radial expression. The fixed centered variance primitive and the persistent non-Gaussian anchor remain separate open requirements.

The switching mechanism is proved in Sections 1–2 by the finite binomial color decomposition, with the two graph domains and all normalizers displayed. It is the usual common-domain form of random-current switching; no new external current-limit theorem is adopted. The local covariance input (BD16) is the separately reviewed batch-12 complete-Taylor response theorem. The MMS, infrared, and Gaussian variance comparisons are the retained proofs recorded in the own unit's source audit, Gaussian variance note, and batch-11 profile note. All infinite-volume passages used for (BD13) involve only finitely many spin correlations at a fixed window. Other units remain read-only and equal-status sources.
