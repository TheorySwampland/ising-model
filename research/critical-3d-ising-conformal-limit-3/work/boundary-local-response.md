# Boundary transfer for a remote quadratic response

Written 2026-10-12 after reading the complete [entry](../ENTRY.md). This is an author proof, without a separate independent review. It supplies the boundary comparison needed to charge all native edges appearing around the all-boundary local insertion to the actual cooled edge set. The original source, original normalizer, actual locally cooled law, and every boundary edge are retained.

## Finite-graph representation

Let \(G=(V,E)\) be a finite graph, with zero-field Ising partition function

\[
Z_J=\sum_{\sigma\in\{-1,1\}^V}
\exp\!\left(\sum_{e=uv}J_e\sigma_u\sigma_v\right),
\qquad 0<j_-\le J_e\le j_+<\infty.
\tag{1}
\]

Take two independent Ising replicas \(\sigma,\tau\), and set \(\eta_x=\sigma_x\tau_x\). The transformation \((\sigma,\tau)\mapsto(\sigma,\eta)\) is bijective, and its exponent is

\[
\sum_{e=uv}J_e\sigma_u\sigma_v(1+\eta_u\eta_v)
=2\sum_{e=uv:\,\eta_u=\eta_v}J_e\sigma_u\sigma_v.
\tag{2}
\]

Conditional on \(\eta\), attach the Edwards–Sokal bond configuration \(\omega\) for this Ising model: only edges with equal endpoint \(\eta\)-values can be open, and their Ising coupling is \(2J_e\). After summing over \(\sigma\), the exact joint probability is

\[
\boxed{
\mathbb P_J(\eta,\omega)
=\frac{2^{k(\omega)}}{Z_J^2}
\prod_{e=uv}
\left[
e^{-2J_e\mathbf1\{\eta_u=\eta_v\}}
(e^{4J_e}-1)^{\omega_e}
\mathbf1\{\omega_e=0\text{ or }\eta_u=\eta_v\}
\right].
}
\tag{3}
\]

Here \(k(\omega)\) counts all connected components, including isolated vertices. Formula (3) follows directly from

\[
e^{2J\sigma_u\sigma_v}
=e^{-2J}\left[1+(e^{4J}-1)\mathbf1\{\sigma_u=\sigma_v\}\right].
\]

Conditional on \((\eta,\omega)\), the \(\sigma\)-spin is an independent uniform sign on each open cluster, and every open cluster has a constant \(\eta\)-value.

For distinct \(a,b\) and an edge \(e=uv\), with \(\{a,b\}\cap\{u,v\}=\varnothing\), define

\[
\mathcal E_e^{a,b}
=\left\{
\eta_a\ne\eta_b,\quad
\bigl(a\leftrightarrow u,\ b\leftrightarrow v\bigr)
\text{ or }
\bigl(a\leftrightarrow v,\ b\leftrightarrow u\bigr)
\right\}.
\tag{4}
\]

All connections in (4) are in \(\omega\). The two source clusters have different \(\eta\)-values and therefore are disjoint. The two alternatives in (4) are mutually exclusive. Replica independence gives

\[
\begin{aligned}
\operatorname{Cov}_J(\sigma_a\sigma_b,\sigma_u\sigma_v)
&=\frac12\mathbb E\left[
(\sigma_a\sigma_b-\tau_a\tau_b)
(\sigma_u\sigma_v-\tau_u\tau_v)\right]\\
&=2\mathbb E\left[
\sigma_a\sigma_b\sigma_u\sigma_v
\mathbf1\{\eta_a\ne\eta_b\}
\mathbf1\{\eta_u\ne\eta_v\}\right]\\
&=2\mathbb P_J(\mathcal E_e^{a,b}).
\end{aligned}
\tag{5}
\]

The last equality uses independent cluster signs: with two marked sites of each of two different \(\eta\)-values, every cluster contains an even number of marked sites exactly when the corresponding equal-colour sites are connected. In particular, (5) is a positive probability representation under one joint measure independent of the marked source pair.

## Local completion bound

Let \(D\subset V\), write \(I(D)\) for the edges with at least one endpoint in \(D\), and put \(L=|I(D)|\). Condition on all \(\eta\)-values off \(D\) and all \(\omega\)-values off \(I(D)\). There are at most

\[
K_D=2^{|D|+L}
\]

local completions. For any two admissible completions, changing the \(L\) bond variables changes \(k(\omega)\) by at most \(L\). Only edges in \(I(D)\) change any of the remaining factors in (3). Hence their weight ratio, in either direction, is at most

\[
R_D=2^L e^{2j_+L} M^L,
\qquad
M=\max\{1,e^{4j_+}-1,(e^{4j_-}-1)^{-1}\}.
\tag{6}
\]

Every admissible completion consequently has conditional probability at least

\[
c_D=(K_D R_D)^{-1}>0.
\tag{7}
\]

This bound does not depend on the volume, the outside configuration, or the marked sources. No independence of local bonds is being assumed. The factor \(2^{k(\omega)}\), including any connectivity through the exterior, was included in (6).

Suppose that the graph induced by \(D\) is 2-vertex-connected, that both endpoints of edges \(e\) and \(f\) belong to \(D\), and that \(a,b\notin D\). For every outside configuration admitting an \(\mathcal E_e^{a,b}\)-completion, there is an admissible \(\mathcal E_f^{a,b}\)-completion:

1. In an \(\mathcal E_e^{a,b}\)-completion choose open simple paths from \(a,b\) to the two endpoints of \(e\), with the appropriate matching. Their opposite \(\eta\)-values make the paths vertex-disjoint.
2. Follow each path from its source to its first entrance into \(D\). Retain the two exterior path portions and their incoming edges. The entrance vertices \(p,q\in D\) are distinct, and the retained exterior portions depend only on the conditioned outside configuration.
3. The vertex version of Menger's theorem supplies two vertex-disjoint paths inside \(D\) from the unordered set \(\{p,q\}\) to the unordered pair of endpoints of \(f\). Indeed, deleting fewer than two vertices cannot separate two sets of size two in a 2-vertex-connected graph; possible common endpoints allow paths of length zero.
4. Open those two paths and the two retained incoming edges. Close every other edge of \(I(D)\). Assign each path its incoming exterior \(\eta\)-value, and assign arbitrary \(\eta\)-values to the remaining vertices of \(D\). The two prescribed colours are different and the paths are disjoint, so these assignments are consistent. Every newly open edge joins equal colours. This is therefore an admissible completion and realizes \(\mathcal E_f^{a,b}\).

For a fixed outside configuration where the first event is possible, (7) gives conditional probability at least \(c_D\) for the second event. If the first event is impossible, its conditional probability is zero. Therefore

\[
\mathbb P_J(\mathcal E_e^{a,b}\mid\mathrm{outside})
\le c_D^{-1}
\mathbb P_J(\mathcal E_f^{a,b}\mid\mathrm{outside}).
\]

Integrating and applying (5) proves

\[
\boxed{
\operatorname{Cov}_J(\sigma_a\sigma_b,\sigma_e)
\le c_D^{-1}
\operatorname{Cov}_J(\sigma_a\sigma_b,\sigma_f).
}
\tag{8}
\]

No relation between the signs of the original source spins is imposed: the opposite colours in the proof are replica overlaps, summed in the exact normalized measure (3).

## Actual boundary shell

Retain the axis-aligned buffered cube \(B_N\), the exact native edge set

\[
F_B=\{e:e\cap B_N\ne\varnothing\},
\qquad
F_B^+=\{e:e\cap V(F_B)\ne\varnothing\},
\]

and

\[
dQ_\theta
=\frac{e^{-\theta E_B}}{\mu e^{-\theta E_B}}d\mu,
\qquad
E_B=\beta_c\sum_{e\in F_B}\sigma_e.
\tag{9}
\]

The native couplings are \((1-\theta)\beta_c\) on \(F_B\) and \(\beta_c\) elsewhere. Fix \(\theta_0<1\); then (1) holds uniformly for \(0\le\theta\le\theta_0\), with \(j_-=(1-\theta_0)\beta_c\) and \(j_+=\beta_c\).

For each \(e\in F_B^+\setminus F_B\), choose an endpoint \(y\in V(F_B)\setminus B_N\). It is a nearest exterior neighbour of the cube. Let \(z(y)\in B_N\) be its unique inward neighbour and put \(f(y)=\{y,z(y)\}\in F_B\). Both endpoints of \(e\) and \(f(y)\) lie in

\[
D_y=y+\{-2,-1,0,1,2\}^3.
\]

The induced \(5\times5\times5\) grid is 2-vertex-connected. It has \(|D_y|=125\), and in a surrounding lattice volume \(|I(D_y)|=450\). These fixed choices give one uniform constant in (8).

Write the original probe as

\[
X=\sum_a c_a\sigma_a,
\qquad c_a=\frac{f(a/N)}{\sqrt{V_N}}\ge0,
\qquad
A_e(\theta)=\operatorname{Cov}_{Q_\theta}(X^2,\sigma_e).
\tag{10}
\]

The positive macroscopic buffer between the support of \(f\) and the cube boundary ensures, for all sufficiently large \(N\), that every source site with \(c_a\ne0\) lies outside every \(D_y\) used above. Thus (8) applies to every distinct source pair. Terms with \(a=b\) have zero covariance on both sides. Contracting (8) with the nonnegative coefficients \(c_ac_b\) gives

\[
A_e(\theta)\le C A_{f(y)}(\theta),
\qquad e\in F_B^+\setminus F_B.
\tag{11}
\]

At most five exterior edges can be assigned to any fixed \(y\), and each inward edge \(f(y)\) has a unique exterior endpoint. Consequently

\[
\boxed{
\sum_{e\in F_B^+}A_e(\theta)
\le (1+5C)\sum_{e\in F_B}A_e(\theta)
=\frac{1+5C}{\beta_c}
\operatorname{Cov}_{Q_\theta}(X^2,E_B),
\quad 0\le\theta\le\theta_0.
}
\tag{12}
\]

The constants are independent of \(N,\theta\), and the original variance normalizer is unchanged. Neither the source-support buffer nor the fixed-size box requires an integrality assumption on the macroscopic scaling parameter \(N\).

For the infinite-state assertion, first take finite free boxes containing the source, \(F_B^+\), and all the finitely many \(D_y\). Apply the preceding proof with the actual cooled couplings. At fixed \(N,\theta\), these laws converge to (9), because the cooling likelihood is a bounded positive cylinder function and its normalizer converges to the prescribed \(\mu e^{-\theta E_B}\). Every covariance in (11)–(12) therefore converges, with the same constant. The scale limit is taken only afterward.

## Scope

Equation (12) removes the extra native boundary shell in comparisons of the all-boundary insertion with the actual quadratic thermal response. The theorem concerns responses of nonnegative quadratic spin sums. It does not, by itself, compare fourth-deficit derivatives or general clock-character covariances; those have different positive representations and require an additional argument.
