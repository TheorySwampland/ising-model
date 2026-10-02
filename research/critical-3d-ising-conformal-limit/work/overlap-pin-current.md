# Overlap pinning, source information, and current intersection

Written 2026-10-02. Arbitrary overlap pins admit a positive current representation, including mixed pin signs. The squared rotated probes correspond to two experiments that force the marked source cluster to opposite colors. Their revealed covariance is exactly the difference between information about that source color and information about the changed current geometry. This identifies a cancellation that a pinning estimate must control. GHS also sharpens the one-pin response to a four-current intersection bound, with a temperature-independent initial decay constant. The stronger several-pin comparison proposed below is now [refuted on a finite homogeneous nearest-neighbor graph](overlap-multipin-obstruction.md); the weaker averaged inverse-bubble estimate remains open.

The subsequent [source occupation theorem](current-source-occupation.md) uses the same positive source-color identity to bound all occupation moments of the full marked component. It also gives an exact auxiliary-root likelihood and deleted-domain observation kernel for the source-geometry term. This controls rare large potentials on the selected quadratic branch, while leaving the retained even information uncontrolled at the required scale. The [path theorem](overlap-path-information.md) proves the weaker absolute even-information estimate for observed paths and single-vertex attachments, with no general-lattice conclusion.

## Positive current law with prescribed colors

Work first in a finite free graph \(G=(V,E)\), with nonnegative finite couplings \(K_e\), no magnetic field, and independent spin replicas \(\sigma,\sigma'\). Write \(G(x,y)=\mathbb E[\sigma_x\sigma_y]\) and \(\rho_x=\sigma_x\sigma'_x\). For a current \(n\in\mathbb N^E\), set

\[
w_K(n)=\prod_{e\in E}\frac{K_e^{n_e}}{n_e!},\qquad
\partial n=\{x:\textstyle\sum_{e\ni x}n_e\text{ is odd}\},
\qquad k(n)=\#\{\text{components of the support of }n\}.
\tag{1}
\]

Isolated vertices count as components. Let \(\mathbb P^{A,B}\) denote two independent \(K\)-currents with the indicated source sets, using symmetric difference for repeated labels.

The total \(n=n_1+n_2\) of two sourceless currents has law

\[
\mathbb P_0(n)\ \propto\
\mathbf1_{\{\partial n=\varnothing\}}w_{2K}(n)2^{k(n)}.
\tag{2}
\]

Indeed, regard the \(n_e\) edge copies as distinguished. The number of allocations to the first current with zero boundary is
\(2^{\sum_en_e-|V|+k(n)}\), by the rank of the incidence matrix over \(\mathbb F_2\). Summing their binomial weights gives (2). More generally the same count holds for the total of currents with sources \((xy,\varnothing)\), now restricted to \(\partial n=xy\); its marked source component contains both labels. If \(x=y\), the source set is empty and the component of that marked vertex is still retained.

Give every component of (2) an independent fair sign and assign that sign to all its vertices. The resulting color field has exactly the law of \(\rho\). One direct proof expands the doubled interaction conditional on \(\rho\): it is \(2K_{xy}\sigma_x\sigma_y\) on a same-color edge and zero on an opposite-color edge. Summing \(\sigma\) forces an even current, and its support must stay inside color classes. Summing compatible colors supplies \(2^{k(n)}\).

For a deterministic pin set \(S\) and pattern \(\eta\in\{-1,1\}^S\), let \(k_S(n)\) count the components meeting \(S\), and let \(\mathcal C_S(n,\eta)\) mean that every component has a constant pin sign on its intersection with \(S\). Conditional on \(n\), the exact pin likelihood is

\[
\ell_{n,S}(\eta)
=2^{-k_S(n)}\mathbf1_{\mathcal C_S(n,\eta)}.
\tag{3}
\]

Thus the posterior current law is

\[
\boxed{\quad
\mathbb P_0(n\mid\rho_S=\eta)
\ \propto\
\mathbf1_{\{\partial n=\varnothing\}}
w_{2K}(n)2^{k(n)-k_S(n)}
\mathbf1_{\mathcal C_S(n,\eta)}.
\quad}
\tag{4}
\]

All weights are nonnegative. The formula includes mixed signs without identifying them with a ferromagnetic pair-spin model having the same unpinned correlations. The compatibility indicator and the factor depending on the number of hit components both change the geometry.

## The two source experiments

Fix nonnegative weights \(w_x\), and put

\[
M=\sum_xw_x\sigma_x,\qquad
V_M=\mathbb EM^2>0,\qquad
F_z=\mathbb E[M\sigma_z],\qquad
A=\frac{(M+M')^2}{4},\quad
B=\frac{(M-M')^2}{4}.
\tag{5}
\]

Here \(M'\) uses the independent replica. Define a probability \(\mathbb Q\) on marked current geometry: first choose ordered endpoints with probability

\[
\nu_M(x,y)=\frac{w_xw_yG(x,y)}{V_M},
\tag{6}
\]

and then sample currents with sources \((xy,\varnothing)\). Terms with zero weight are omitted. Mark the component \(C\) of \(x\) in their union. Define \(\mathbb Q^+\) and \(\mathbb Q^-\) by coloring all other components independently and fairly and forcing \(C\) to the indicated sign. Let \(q_S^\pm\) be their pin-pattern laws, and let \(p_S\) be the original overlap pin-pattern law.

For every retained endpoint pair with \(G(x,y)>0\), the switching identities needed for this construction, for every color test \(f\), are

\[
\begin{aligned}
\mathbb E[\sigma_x\sigma_y f(\rho)]
&=G(x,y)\mathbb E^{xy,\varnothing}[f(\rho)],\\
\mathbb E[\sigma_x\sigma'_y f(\rho)]
&=G(x,y)\mathbb E^{xy,\varnothing}[\rho_Cf(\rho)].
\end{aligned}
\tag{7}
\]

The expectations on the right include fair component coloring. To check (7), it suffices to take \(f(\rho)=\prod_{u\in T}\rho_u\). Color averaging tests even intersection with each component; switching with \(T\) gives the first identity. Multiplication by \(\rho_C=\rho_x\) changes the parity test to \(T\mathbin\triangle\{x\}\), giving the second. These tests span all functions of the finite color field, and symmetric differences cover repeated endpoints.

Expanding (5) and using (7) proves the positive identities

\[
\boxed{\quad
\mathbb E[A f(\rho)]=\frac{V_M}{2}\mathbb Q^+(f),
\qquad
\mathbb E[B f(\rho)]=\frac{V_M}{2}\mathbb Q^-(f).
\quad}
\tag{8}
\]

In particular, the exact posterior means are

\[
\mathbb E[A\mid\rho_S=\eta]
=\frac{V_M}{2}\frac{q_S^+(\eta)}{p_S(\eta)},
\qquad
\mathbb E[B\mid\rho_S=\eta]
=\frac{V_M}{2}\frac{q_S^-(\eta)}{p_S(\eta)}.
\tag{9}
\]

The denominator is positive. If the source component meets the pins, its color must agree with those pins; if it avoids them, the two forced-color likelihoods are identical. Averaging the two experiments gives the unforced coloring of \(\mathbb Q\), so their common geometry still carries the likelihood (3).

## Exact information balance

Write

\[
q_S^0=\frac{q_S^++q_S^-}{2},\qquad
\delta_S=\frac{q_S^+-q_S^-}{2},\qquad
\chi^2(q\Vert p)=\sum_\eta\frac{(q(\eta)-p(\eta))^2}{p(\eta)}.
\tag{10}
\]

The signed quantity \(\delta_S\) has total mass zero. Color inversion makes it odd, while \(q_S^0\) and \(p_S\) are even. The [revelation note](overlap-reveal-response.md#exact-response-under-random-revelation) defines
\(L(S)=-\operatorname{Cov}(\mathbb E[A\mid\rho_S],\mathbb E[B\mid\rho_S])\).
Equation (9) gives the exact difference

\[
\boxed{\quad
8L(S)=2V_M^2\left[
\sum_\eta\frac{\delta_S(\eta)^2}{p_S(\eta)}
-\chi^2(q_S^0\Vert p_S)
\right],
\qquad
0\le8L(S)\le-\kappa_4(M).
\quad}
\tag{11}
\]

Indeed, \(q_S^+q_S^-=(q_S^0)^2-\delta_S^2\), and \(\sum(q_S^0)^2/p_S=1+\chi^2(q_S^0\Vert p_S)\). The inequalities are conditional FKG from the revelation note. Equality in the upper bound holds if all colors are revealed, because \(A\) and \(B\) are independent given those colors.

The first term in brackets measures the distinction between the two source-color experiments. The second measures the change from the original current geometry to the source-weighted geometry. Neither can be dropped. In any Gaussian moment limit with \(V_M\) bounded away from zero, their difference tends to zero uniformly over deterministic pin sets, and also after averaging over independent random pin sets. This does not imply that either information term vanishes separately.

## Two different pin budgets

For the unweighted current law (2), switching gives

\[
\mathbb P_0(z\leftrightarrow u)=G(z,u)^2.
\tag{12}
\]

If \(S_s\) is an independent Bernoulli-\(s\) subset of \(D\setminus\{z\}\), revealing the geometry as well as the pin colors predicts \(\rho_z\) exactly when its component meets a pin, and otherwise predicts zero. Projection therefore gives

\[
\mathbb E_{S_s}\operatorname{Var}\bigl(\mathbb E[\rho_z\mid\rho_{S_s}]\bigr)
\le\mathbb P_0(C_z\cap S_s\ne\varnothing)
\le s\sum_{u\in D\setminus\{z\}}G(z,u)^2.
\tag{13}
\]

The source experiment has a different visitation profile. The sourced-plus-sourceless switching identity gives

\[
\mathbb P^{xy,\varnothing}(z\in C)
=\frac{G(x,z)G(y,z)}{G(x,y)},
\qquad
\boxed{\mathbb Q(z\in C)=\frac{F_z^2}{V_M}.}
\tag{14}
\]

Consequently,

\[
\mathbb Q(C\cap S_s\ne\varnothing)
\le\frac{s}{V_M}\sum_{z\in D}F_z^2.
\tag{15}
\]

For the normalized broad probe \(M_N\) and box \(D_N\) in [the revelation note](overlap-reveal-response.md#infinite-volume-normalization-and-a-sufficient-estimate), \(F_z=\gamma_NH_N(z)\). On the quadratic selector, fixed-factor doubling and \(H_N\ge\chi_N\) on \(D_N\) give

\[
V_{M_N}\asymp1,\qquad
\frac1{V_{M_N}}\sum_{z\in D_N}F_z^2\asymp\chi_N,
\qquad
B_N\asymp\frac{\chi_N^2}{N^3},
\qquad
\frac{B_N}{\chi_N}\le\frac{C}{N}\longrightarrow0.
\tag{16}
\]

The last inequality uses the infrared upper bound \(\chi_N\le CN^2\). Thus the mean-based estimate (15) controls a window of order \(1/\chi_N\), whereas (13) controls a window of order \(1/B_N\). The unweighted root estimate cannot be transferred to the source geometry without addressing this change of law. This distinction does not itself disprove stability at the larger window.

## A GHS improvement and four independent current clusters

Retain the response \(d_z(S)\) from the revelation note, and take distinct \(u,z\) with \(F_z>0\). Put

\[
g=G(u,z),\qquad
K_{uz}=\operatorname{Cov}(M^2,\sigma_u\sigma_z),\qquad
p_z(u)=\frac{gF_u}{F_z}.
\tag{17}
\]

GKS gives \(0\le p_z(u)\le1\). Conditioning \(\sigma_u=+1\) leaves a ferromagnet with nonnegative neighbor fields. The [GHS inequality, Lebowitz (1.8)](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf) applies to the third cumulant of \((M,M,\sigma_z)\), including repeated labels and the constant contribution from \(w_u\sigma_u\). Expanding that conditional cumulant gives

\[
0\ge\kappa_3(M,M,\sigma_z\mid\sigma_u=+1)
=K_{uz}-2F_uF_z+2gF_u^2.
\]

Together with GKS, this proves the stronger bound

\[
0\le K_{uz}\le2F_u(F_z-gF_u).
\tag{18}
\]

Substitute (18) into the exact one-pin response formula. Since \(d_z(\varnothing)=F_z^4/4\),

\[
\boxed{\quad
\frac{d_z(\{u\})}{d_z(\varnothing)}
\ge\frac{(1-p_z(u))^3(1+3p_z(u))}{1-g^4}
\ge(1-p_z(u))^3(1+3p_z(u)).
\quad}
\tag{19}
\]

The denominator is positive for distinct vertices and finite couplings. If \(F_z=0\), then \(d_z(\varnothing)=0\) and no ratio is needed. In particular the one-pin loss obeys

\[
0\le d_z(\varnothing)-d_z(\{u\})
\le d_z(\varnothing)
\left[6p_z(u)^2-8p_z(u)^3+3p_z(u)^4\right]
\le\frac32G(u,z)^2F_u^2F_z^2.
\tag{20}
\]

Summing the last bound proves the improved initial derivative estimate

\[
\boxed{\quad
0\ge R_D'(0)\ge-6\mathcal B_D R_D(0),
\qquad
\mathcal B_D=\max_{z\in D}\sum_{u\in D}G(z,u)^2.
\quad}
\tag{21}
\]

This removes the finite-energy denominator in the earlier constant; it still concerns the derivative at zero.

There is an exact current interpretation of the polynomial in (19). At a fixed root \(z\) with \(F_z>0\), choose an endpoint \(x\) with probability \(w_xG(x,z)/F_z\), omitting zero-weight terms, sample currents with sources \((xz,\varnothing)\), and let \(\mathcal A_z\) be the component of \(z\) in their union. Switching gives

\[
\mathbb P(u\in\mathcal A_z)
=\sum_x\frac{w_xG(x,z)}{F_z}
\frac{G(x,u)G(z,u)}{G(x,z)}
=p_z(u).
\tag{22}
\]

Take four independent copies \(\mathcal A_z^1,\ldots,\mathcal A_z^4\). A site belongs to at most one copy with probability
\((1-p_z(u))^4+4p_z(u)(1-p_z(u))^3\), exactly the final expression in (19). Thus (19) is a genuine one-pin comparison with avoidance of pairwise current-cluster intersections.

Define the union of those intersections, excluding the root,

\[
\mathcal I_z=
\left(\bigcup_{1\le i<j\le4}
\mathcal A_z^i\cap\mathcal A_z^j\right)\cap(D\setminus\{z\}).
\tag{23}
\]

For independent Bernoulli pins, a union bound and independence of the four current samples prove

\[
\mathbb P(S_s\cap\mathcal I_z\ne\varnothing)
\le6s\sum_{u\in D\setminus\{z\}}p_z(u)^2.
\tag{24}
\]

Unlike the whole source cluster in (15), these pairwise intersections have the required weighted bubble budget. The symmetric estimate \(2F_u^2F_z^2\le F_u^4+F_z^4\) gives

\[
\sum_{z\in D}d_z(\varnothing)
\mathbb P(S_s\cap\mathcal I_z\ne\varnothing)
\le6s\mathcal B_D R_D(0).
\tag{25}
\]

## The failed comparison for several pins

The natural extension of the proved one-pin comparison would be

\[
d_z(S)\ \ge\
d_z(\varnothing)\,
\mathbb P(S\cap\mathcal I_z=\varnothing),
\qquad S\subset D\setminus\{z\}.
\tag{26}
\]

Equation (26) is **false in this general finite-graph scope**. The [exact counterexample](overlap-multipin-obstruction.md) uses two pins on an induced nearest-neighbor square with a pendant path and one common positive coupling. It compares the complete posterior response with the complete four-current probability, without truncating a source-weight expansion. The illustrative coupling is not identified with \(\beta_c\), and the finite domain is not a three-dimensional box. A version restricted to the prescribed critical model is therefore not refuted. If such a version held uniformly in the required free boxes, (25) would imply the weaker target

\[
R_D(s)\ge(1-6s\mathcal B_D)R_D(0),
\tag{27}
\]

and hence a fixed positive response on \(0\le s\le1/(12\mathcal B_D)\). Equation (27) remains unproved and is not contradicted by that example. Along the quadratic selector it would contradict the established response collapse. The likelihood tilt (4) and the source-information cancellation (11) remain essential to any proof of this weaker persistence estimate. Conditioning on several overlap colors does not preserve the independent-replica calculation used in (18).

The scalar pin-pattern identities (7)–(11), probe moments, and single-site visitation formulas pass to the prescribed infinite-volume critical state by free-box exhaustion at each fixed probe and pin set: they involve finite spin correlations and positive finite pin-pattern probabilities. This does not assert convergence of the geometric posterior in (4). The geometric estimate (25) is uniform in the outer free box. A proposed critical-model proof of (26) should likewise establish the comparison uniformly in sufficiently large free boxes before exhaustion; no convergence of the four-current geometry in (23) is assumed. Roots with \(F_z=0\) have zero initial response and can be omitted from these weighted statements. The quantitative result is the one-pin comparison and the exact intersection budget; a macroscopic fourth-defect lower bound remains open.

## Review

Two independent complete written reviews passed all 27 equations. They checked the positive current and pin likelihood weights, source parity and repeated marked endpoints, the information-balance factor, the distinct pin budgets, GHS with a fixed plus spin, the improved derivative constant, and the four-current intersection estimate. The source identities were explicitly restricted to retained endpoint pairs with positive two-point correlation. Both reviews retained (26) as an unproved comparison and checked the distinction between scalar exhaustion and convergence of current geometry.

The subsequent several-pin audit refutes the proposed general-graph inequality (26), which was never used as an established input. It leaves the identities, the one-pin theorem, and the intersection budget intact. The original review record above describes their status before that counterexample.
