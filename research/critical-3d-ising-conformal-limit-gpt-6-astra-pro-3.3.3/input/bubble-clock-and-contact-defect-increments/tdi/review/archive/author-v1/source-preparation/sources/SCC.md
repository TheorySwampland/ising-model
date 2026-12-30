# Source-cluster collisions, the bubble scale, and the deletion-loss distinction

Research date: 2026-10-03. This note changes from a finite-order channel expansion to a geometric question. A known two-visit current inequality gives a source-sensitive second moment and a positive collision probability at the actual bubble scale. An exact deletion identity and a one-edge guard explain why that collision estimate is not already a fourth-defect lower bound.

## 1. Model, marked mixture, and the checked two-visit input

Let H be a finite free zero-field ferromagnetic Ising graph with finite couplings K_e>=0. Write G_xy=E sigma_x sigma_y. Fix nonzero weights w_x>=0 and put

\[
 M=\sum_xw_x\sigma_x,\quad V=\mathbb EM^2,\quad F_i=\mathbb E[M\sigma_i],
 \quad D_4=3V^2-\mathbb EM^4,\quad \delta=D_4/(2V^2).
 \tag{1}
\]

Let P^{xy,0} denote independent K-currents with parity sources {x} triangle {y} and the empty set. Choose ordered endpoints with law w_x w_y G_xy/V, and then choose those two currents. Let C be the component of the MARKED vertex x in their union. This defines Q. When x=y the parity sources cancel, but the marked vertex is retained. Endpoint pairs with zero weight or G_xy=0 are omitted. Q is the source mixture already used in the predecessor; it is not introduced as a new random-current representation.

The primary input is Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition A.3, (A.10)--(A.13). Its proof is finite-volume switching and GKS, valid on a finite ferromagnetic graph; no four-dimensional limiting theorem is used. For G_xy>0,

\[
 P^{xy,0}(i\in C)=\frac{G_{xi}G_{iy}}{G_{xy}},\qquad
 P^{xy,0}(i,j\in C)\le
 \frac{G_{xi}G_{ij}G_{jy}+G_{xj}G_{ji}G_{iy}}{G_{xy}}.
 \tag{2}
\]

The subtraction present in the cited proof can also be kept:

\[
 P^{xy,0}(i,j\in C)\le
 \frac{G_{xi}G_{ij}G_{jy}+G_{xj}G_{ji}G_{iy}
       -G_{xi}G_{iy}G_{ij}^2}{G_{xy}}.
 \tag{3}
\]

Here is a finite proof audit of that subtraction. Switching at i gives the first-visit prefactor G_xi G_iy/G_xy times P^{xi,iy}(i connected to j). Set A=xi, B=iy, E={i not connected to j}, and explore the union component C_j. On E in P^{A,0} that component avoids both marked labels in A. Define R_B(C_j) as the induced-complement correlation of the marked pair B divided by G_iy, taking zero if an endpoint is deleted. Cluster factorization (Lemma A.1) gives P^{A,B}(E)=E^{A,0}[1_E R_B]. The nonnegative function Z=1_E(1-R_B) depends only on C_j; GKS gives 0<=R_B<=1. A second factorization yields E^{A,0}Z=E^{0,0}[Z R_A]<=E^{0,0}Z. Thus

\[
 P^{A,B}(E)\ge P^{A,0}(E)+P^{0,B}(E)-P^{0,0}(E).
\]

Taking complements, inserting the single-visit switching identities and P^{0,0}(i connected to j)=G_ij^2 proves (3). If an intermediate two-point denominator is zero the corresponding visit is impossible; alternatively work inside connected positive-coupling components and take finite-volume continuity limits. Repeated labels are included, with G_ii=1 and the marked-endpoint convention; for i=j the final smeared bound below is equality. This argument does NOT establish an arbitrary-length path visitation inequality.

Smear (2)--(3) against the endpoint law. Interchanging i,j in (3) and taking the smaller upper bound gives

\[
 \boxed{Q(i\in C)=F_i^2/V,\qquad
 Q(i,j\in C)\le
 \frac{2G_{ij}F_iF_j-G_{ij}^2\max(F_i^2,F_j^2)}{V}
 \le\frac{2G_{ij}F_iF_j}{V}.}
 \tag{4}
\]

This retains arbitrary sources outside the observation set. No pointwise critical exponent or graph geometry has entered.

## 2. A source-sensitive collision bound

Take C_1,C_2 independently with law Q. Each component contains one sourced and one sourceless current; together these use FOUR currents. For a nonempty observed set D define

\[
 Z=|C_1\cap C_2\cap D|,\quad C_D=(G_{ij}^2)_{i,j\in D},\quad B=\|C_D\|,
 \quad r_i=F_i^2,\quad A=\sum_{i\in D}F_i^4,\quad R=\frac{A}{BV^2}.
 \tag{5}
\]

Here C_D is a matrix; C_1,C_2 are sets. The letter R denotes a dimensionless source ratio. If A=0, all intersection statements below have zero lower bound and Z=0 almost surely.

Independence and (4) give

\[
 \boxed{EZ=\frac{A}{V^2},\qquad
 EZ^2=\sum_{i,j\in D}Q(i,j\in C)^2
 \le\frac{4}{V^2}r^{\mathsf T}C_Dr
 \le\frac{4BA}{V^2}.}
 \tag{6}
\]

All ordered pairs including i=j remain present. The first inequality is sharper than the operator bound and keeps the complete source vector. C_D is PSD by independent replicas, so the last inequality is the usual operator Rayleigh bound.

Applying the second-moment inequality, for 0<=theta<1,

\[
 \boxed{P(Z>0)\ge R/4,\qquad
 P(Z\ge\theta A/V^2)\ge(1-\theta)^2R/4.}
 \tag{7}
\]

The first statement uses A>0. Formula (7) is an analytic all-graph consequence of the checked primary two-visit inequality, not an independent novelty claim for that inequality. It rules out explaining a nondegenerate mean intersection solely by rare, arbitrarily large intersections.

A weighted version is useful without any inverse-matrix estimate. For h_i>=0 put Z_h=sum_i h_i 1_{i in C_1 intersection C_2}, a_h=sum_i h_i F_i^4, and v_i=h_i F_i^2. Then

\[
 EZ_h=a_h/V^2,\qquad EZ_h^2\le4v^{\mathsf T}C_Dv/V^2,
 \quad P(Z_h>0)\ge\frac{a_h^2}{4V^2v^{\mathsf T}C_Dv}
 \tag{8}
\]

when a_h>0. One may optimize over nonnegative h; replacing that constrained optimization by an arbitrary signed C_D inverse vector is not justified by this nonnegative-variable argument.

Let S_p be independent Bernoulli-p pins on D. This p is a REVELATION PROBABILITY, not binary-channel squared reliability. For W=|S_p intersection C_1 intersection C_2|, conditional binomial moments give EW=pEZ and EW^2=p(1-p)EZ+p^2EZ^2. Therefore

\[
 \boxed{P(W>0)\ge
 \frac{pA^2}{V^2[(1-p)A+4p r^{\mathsf T}C_Dr]}
 \ge\frac{pA}{V^2(1-p+4pB)}.}
 \tag{9}
\]

In particular, for p=alpha/B<=1,

\[
 P(W>0)\ge\frac{\alpha R}{1+4\alpha}.
 \tag{10}
\]

There is no condition that p|D| be small. This is a geometric pin-hit probability, not a formula for source information under pin observations.

## 3. The physical fourth defect is a different event, and an exact deletion loss

Choose TWO endpoint pairs independently with weights w_x w_y G_xy/V and w_z w_t G_zt/V. Now sample only two sourced currents n_1^{xy},n_2^{zt}, without the two auxiliary sourceless currents. Standard switching gives

\[
 \boxed{\delta=P_{\rm bare}(x\longleftrightarrow z\text{ in }n_1+n_2).}
 \tag{11}
\]

This is the normalized fourth-defect identity, (3.11) of the same primary source, summed over all four source labels. It includes repeated endpoints.

There is a precise form that uses just ONE Q component. For a deterministic set C, delete its vertices and all incident edges, retain the original source weights outside C, and let V_{H\setminus C} be that free induced-model source variance. Define

\[
 \ell(C)=1-V_{H\setminus C}/V.
 \tag{12}
\]

Nonnegative weights and GKS imply 0<=ell(C)<=1. Cluster factorization, the first equality of (A.7), says

\[
 P^{xy,zt}(x\not\longleftrightarrow z)=
 E^{xy,0}\left[1_{z,t\notin C_x}
             \frac{G_{H\setminus C_x}(z,t)}{G_H(z,t)}\right].
\]

Smearing the second endpoint pair cancels its correlation denominator, giving V_{H\setminus C_x}/V. Smearing the first pair gives Q. Consequently

\[
 \boxed{E_Q\ell(C)=\delta.}
 \tag{13}
\]

This is a restatement of the source-weighted deletion identity, not a newly asserted stochastic domination for currents. The source variance uses the free DELETED graph, not a spin-conditioned measure or the original graph with its observable simply truncated.

The disentangling inequality, (3.13)--(3.14) or Corollary A.2 of the primary paper, gives only

\[
 \boxed{\delta\le P_{Q\otimes Q}(C_1\cap C_2\ne\varnothing).}
 \tag{14}
\]

Thus (7) is a lower bound on an UPPER COMPARATOR for the fourth defect. Combining those inequalities does not produce a fourth-defect lower bound. No reverse comparison has been proved in this note.

## 4. A one-edge guard, at every positive pin density

Take one Ising edge with tanh K=1/2 and M=sigma_0+sigma_1. Then V=3, delta=5/6, and Q has exactly

\[
 Q(C=\{0\})=Q(C=\{1\})=1/4,\qquad Q(C=\{0,1\})=1/2.
 \tag{15}
\]

Two independent Q components collide with probability 7/8, strictly greater than delta by 1/24. For Bernoulli-p pins on both sites their collision-hit probability is

\[
 P(S_p\cap C_1\cap C_2\ne\varnothing)=\frac98p-\frac14p^2.
 \tag{16}
\]

Let Delta_pin be the actual odd-minus-even source information from the pin set AND its overlap colors, with the pin set independently revealed. Empty observation has normalized contrast zero, either singleton has contrast 9/16, and both sites have contrast 5/6. Averaging these exact values gives

\[
 \frac{\Delta_{\rm pin}(p)}{V^2}=\frac98p-\frac7{24}p^2,
 \qquad
 \boxed{P(\text{collision hit})-\Delta_{\rm pin}(p)/V^2=p^2/24>0.}
 \tag{17}
\]

This disproves coefficient-one transfer from the augmented-cluster hit probability to a lower bound on physical pin contrast, even at arbitrarily small positive density. It does not refute a smaller-constant comparison, an additive error estimate at the appropriate scale, the candidate binary quadratic minorant, or a critical-model-specific result. Pins are not silently identified with binary symmetric output noise.

## 5. A precise necessary geometry on a vanishing-defect branch

Combining (7) at theta=1/2 with (13) and Markov's inequality gives, for every epsilon>0 and A>0,

\[
 \boxed{P\left(Z\ge\frac{A}{2V^2},\ \ell(C_1)\le\varepsilon,
                   \ell(C_2)\le\varepsilon\right)
 \ge\frac{R}{16}-\frac{2\delta}{\varepsilon}.}
 \tag{18}
\]

Only a union bound is used on the two bad deletion events; no independence between a collision and a deletion loss is assumed. Thus if a sequence has R_N bounded away from zero, B_N tending to infinity, and delta_N tending to zero, taking epsilon_N=sqrt(delta_N)+1/N shows that a positive probability remains of a LARGE intersection between two clusters whose individual deletions lose a vanishing fraction of source variance.

The [selected-scale theorem](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/selected-bubble-source-scales.md) supplies R_N>=c>0 under its stated inner susceptibility exponent a>3/2; it does not prove that condition on every critical scale. Under the additional CONDITIONAL Coulomb covariance-tangent input, [the operator/source theorem](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/overlap-operator-tangent.md) constructs ball observations and one fixed smooth nonnegative source with R_N tending to R_*>1/2. On those scales, (7) and (10) yield

\[
 \liminf P(Z>0)\ge R_*/4>1/8,\qquad
 \liminf P(Z\ge B_N/4)\ge R_*/16>1/32,
\]

\[
 \liminf P(S_{1/(6B_N)}\cap C_1\cap C_2\ne\varnothing)
 \ge R_*/10>1/20.
 \tag{19}
\]

If the candidate field additionally has Gaussian fourth moments, so delta_N tends to zero, (18) gives the same positive lower limit R_*/16 for collisions of at least B_N/4 vertices with BOTH deletion losses at most epsilon_N tending to zero. These statements describe a necessary configuration under the candidate branch. No contradiction or impossibility of that configuration is proved.

There is no hidden infinite-current convergence assumption in (19). For each fixed N, first work in a finite outer free box containing the observed region and source. The finite spin correlations, fourth moment, source profiles, and finite-matrix norm converge to their values in the prescribed infinite critical free state as that OUTER box grows. Choose a diagonal sequence of outer boxes making these relative errors tend to zero, and apply the finite inequalities there. In (18) use their actual finite deletion losses and delta values. The probabilities in (19) can be read on this diagonal sequence (or with a corresponding nested lower limit); no limiting probability law for marked random sets is asserted. The larger free boxes are not replaced by the observation windows themselves.

A useful next estimate would relate macroscopic intersection to deletion loss while retaining source weights and the current likelihood. Merely passing the original covariance operator to its tangent does not give a uniform statement on random deleted domains. In particular GKS entrywise comparison of two-point functions is not Loewner domination of their difference, so random or signed tests cannot be inserted into it without another argument. The common-posterior channel criterion remains available as a separate route.

## 6. Verification and scope

The standalone [checker](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_source_cluster_collision.py) independently computes finite spin moments and complete parity-compressed current laws. For t=a/b, the summed 2K-current edge classes zero/positive-even/odd have weights proportional to b^2-a^2, 2a^2, 2ab; multiplying by 2 to the number of union components gives the total-current measure. This sums ALL edge multiplicities, not a truncated current enumeration. Marked repeated endpoints and all isolated vertices are retained.

Nine graphs include hidden source sites, shared-edge squares, strong couplings, disconnected components and zero couplings. Checks cover fixed-endpoint and source-smeared visitation bounds, full marked-component laws, second moments, weighted collisions, Bernoulli thinning, exact induced-graph deletion variance, and a separately organized two-sourced-current interlacement sum. The one-edge pin calculation is independently checked by original two-replica conditioning. The [report](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/source-cluster-collision-checks.json) records all counts and the script hash. Final reruns agree byte for byte.

The primary two-visit and switching inputs are explicitly identified; their applications above are proved by finite sums and second moments. This is written derivation, self-review and exact regression evidence, not independent-agent or proof-assistant certification. No literature-wide novelty claim is made. The physical contrast lower bound, non-Gaussian critical scaling limit, pure-power normalization, uniqueness and special conformal covariance remain unproved.
