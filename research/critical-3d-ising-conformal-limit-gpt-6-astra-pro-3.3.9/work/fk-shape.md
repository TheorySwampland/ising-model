# Spatial FK shape and the limit of one-cluster projection

Ising 3.3.9, batch 05. Date: 2026-10-09, Asia/Shanghai. Author branch: `fk_shape`. Read-only remote checkpoint: `205d2deda8d003773817f2ba3f8a9941df5731fd`. The root repository guide and the complete own `ENTRY.md`, `input/problem.md`, and `input/README.md` were read. The [complete non-Gaussian conformal-limit problem](../input/problem.md) remains the target.

## 1. Result and role

There is a fixed nonnegative smooth compactly supported four-lobed source for which no single ordinary physical FK cluster carries arbitrarily close to all the source variance. More precisely, choose one fixed bump and four sufficiently separated, lattice-symmetric physical translates as in Section 5. For every sufficiently large **real** source scale \(N\), in the original critical infinite free state, and also uniformly in sufficiently deep actual finite free cubes,
\[
\boxed{
 1-E_\phi\max_C
 \frac{\big(\sum_{x\in C}f_D(x/N)\big)^2}
      {E_\mu\big(\sum_x f_D(x/N)\sigma_x\big)^2}
 >\frac1{1024}.
}
\tag{FS1}
\]
The FK law is the ordinary one-replica zero-field law at edge parameter \(1-e^{-2\beta_c}\). Both expectations and the variance denominator belong to the same finite or infinite free model. This is an unconditional original-model shape restriction, rather than a statement about a complete graph, a tree, or a source chosen after the FK configuration.

The proof combines three ingredients. A common physical cluster gives nonnegative spatial mass profiles with one common random sign. Mixed fourth moments of those profiles obey a Cauchy–Schwarz constraint. Separately, the already established sliding infrared comparison gives uniformly small correlation between sufficiently separated fixed smooth bumps, at all real scales. Their combination prevents a one-cluster projection from exhausting the variance. The numerical constant is deliberately conservative.

A two-lobed version gives a useful conditional positive-amplitude certificate, Section 4. It needs a sufficiently small one-cluster residual in that **two-lobed** source. No such upper bound is proved here. The unconditional four-lobed theorem has the opposite direction: it excludes very small residuals for its stated source. It does not establish a non-Gaussian amplitude, a fixed pure-power normalization, a full field limit, or conformal covariance.

## 2. Finite common-cluster projection and mixed moment payment

Let \(H\) be a finite zero-field ferromagnetic Ising graph, with finite nonnegative pair couplings and free boundary. Take \(m\ge2\) nonzero nonnegative source vectors \(w^{(i)}\), and put
\[
 M_i=\sum_xw_x^{(i)}\sigma_x,
 \qquad X_i=M_i/\sqrt{E M_i^2},
 \qquad E X_i^2=1,
 \qquad \rho_{ij}=E X_iX_j\in[0,1].
\tag{FS2}
\]
The vectors may overlap. Their coefficients after the individual variance normalizations are still nonnegative. Define
\[
 S=\sum_{i=1}^m X_i,\qquad
 v=E S^2=m+2\sum_{i<j}\rho_{ij},\qquad
 K=3-E(S/\sqrt v)^4\in[0,2].
\tag{FS3}
\]
This \(v\) is the variance of the sum of the individually normalized probes. It is not assumed to equal \(m\).

Under ordinary Edwards–Sokal coloring, for each physical cluster \(C\) put
\[
 a_{i,C}=\frac{\sum_{x\in C}w_x^{(i)}}{\sqrt{E M_i^2}},
 \qquad X_i=\sum_C a_{i,C}\epsilon_C,
\tag{FS4}
\]
where the \(\epsilon_C\) are conditionally independent fair signs given the physical FK edges. Choose **one and the same physical cluster** \(C_*(\omega)\) for all \(i\), measurably from those edges alone. Ties may be settled by a fixed vertex order. Set
\[
 A_i=a_{i,C_*}\ge0,\quad
 Z_i=A_i\epsilon_{C_*},\quad
 Z=\sum_i Z_i,\quad
 r=1-\frac{E Z^2}{v}
   =\frac1v E_\phi\sum_{C\ne C_*}
                  \left(\sum_i a_{i,C}\right)^2.
\tag{FS5}
\]
Thus \(0\le r\le1\). Selecting a different largest cluster for each individual probe would generally give different signs, and would not justify the proof below.

### Conditional positivity of every fourth-moment difference

For every multi-index \(\alpha=(\alpha_1,\ldots,\alpha_m)\) with nonnegative integer entries and \(|\alpha|=4\),
\[
 \Delta_\alpha:=
 E\prod_i X_i^{\alpha_i}-E\prod_i Z_i^{\alpha_i}\ge0.
\tag{FS6}
\]
To prove this, expand the product in the conditionally independent cluster signs, at a fixed edge configuration. Every coefficient is nonnegative. A sign monomial has conditional expectation zero unless every cluster label appears an even number of times, in which case its expectation is one. The retained product keeps exactly the terms whose cluster labels are all \(C_*\); all its surviving terms also occur in the full product. Subtraction therefore leaves a nonnegative sum. This proof permits repeated physical sites, overlapping sources, zero weights, and edge-dependent selection. It does not use a claim that the projected vector has an Ising or Lee–Yang law.

In particular, writing \(\Delta_{iijj}=E X_i^2X_j^2-E Z_i^2Z_j^2\), expansion of the total source gives the **single** error payment
\[
 6\sum_{i<j}\Delta_{iijj}
 \le E S^4-E Z^4.
\tag{FS7}
\]
All other multinomial terms omitted from the right-hand side have nonnegative differences by FS6. The error is not charged independently for each pair.

The retained-cluster martingale of [zero-geometry.md](zero-geometry.md), ZG5–ZG8, applies to \(S/\sqrt v\) and \(Z/\sqrt v\). Therefore
\[
 0\le E S^4-E Z^4\le v^2\Psi(r),
 \qquad
 \Psi(u)=12u[1+\log(2/u)],\quad \Psi(0)=0.
\tag{FS8}
\]
The larger variable is an actual positive-source Ising observable, so its Gaussian exponential envelope supplies the required stop-loss tail. This is the already proved martingale estimate, used with the total source and its actual variance.

## 3. A spatial fourth-moment constraint

The zero-field four-spin Lebowitz inequality, contracted with nonnegative source weights, gives
\[
 E X_i^3X_j\le3\rho_{ij},\qquad
 E X_iX_j^3\le3\rho_{ij},
\tag{FS9}
\]
and every mixed fourth cumulant of the \(X_i\) is nonpositive. This is only the ordinary fourth-spin inequality already adopted in this unit. No sign theorem for all higher Ursell functions, or monotonicity in couplings, is required.

Because the same cluster sign appears in both retained variables,
\[
 E Z_i^2Z_j^2=E A_i^2A_j^2
 \le\sqrt{E A_i^3A_j\;E A_iA_j^3}
 =\sqrt{E Z_i^3Z_j\;E Z_iZ_j^3}
 \le3\rho_{ij}.
\tag{FS10}
\]
The first inequality is Cauchy–Schwarz applied to the nonnegative variables
\(A_i^{3/2}A_j^{1/2}\) and \(A_i^{1/2}A_j^{3/2}\). The final inequality uses FS6 followed by FS9.

Define the mixed Wick deficit
\[
 d_{ij}:=-\kappa_4(X_i,X_i,X_j,X_j)
       =1+2\rho_{ij}^2-E X_i^2X_j^2\ge0.
\]
Then FS10 gives
\[
 d_{ij}\ge (1-\rho_{ij})(1-2\rho_{ij})-\Delta_{iijj}.
\tag{FS11}
\]
Expanding \(-\kappa_4(S,S,S,S)\), and retaining the six permutations of every \(i,i,j,j\) term, yields
\[
 v^2 K\ge6\sum_{i<j}d_{ij}.
\]
Using FS7–FS8 proves the finite shape theorem
\[
\boxed{
 K\ge
 \frac{6}{v^2}\sum_{i<j}(1-\rho_{ij})(1-2\rho_{ij})
 -\Psi(r).
}
\tag{FS12}
\]
It is harmless to take the maximum of this right-hand side and zero. The displayed form also remains a valid inequality if some correlations exceed \(1/2\), although those pair contributions no longer provide a positive lower bound.

If every \(\rho_{ij}\le\rho<1/2\), the function \((1-u)(1-2u)\) decreases on \([0,1/2]\), and \(v\le m[1+(m-1)\rho]\). Thus
\[
\boxed{
 K\ge c_m(\rho)-\Psi(r),\qquad
 c_m(\rho)=
 \frac{3(m-1)}m
 \frac{(1-\rho)(1-2\rho)}{[1+(m-1)\rho]^2}.
}
\tag{FS13}
\]
No projection is renormalized to variance one separately. Its discarded variance is paid through the original total variance in FS5.

### Four probes give unconditional non-dominance

For \(m=4\) and \(\rho=1/1000\),
\[
 c_4(1/1000)
 =\frac{9\cdot999\cdot998}{4\cdot1003^2}
 =\frac{8973018}{4024036}>\frac{17}{8}.
\tag{FS14}
\]
The last strict inequality follows from
\(8\cdot8973018-17\cdot4024036=3375532>0\).
Since \(K\le2\), FS13 forces
\[
 \Psi(r)\ge c_4(1/1000)-2>\frac18.
\tag{FS15}
\]
The function \(\Psi\) is increasing on \((0,1]\). Moreover,
\[
 \Psi(1/1024)
 =\frac3{256}(1+11\log2)
 <\frac{27}{256}<\frac18,
\tag{FS16}
\]
where \(\log2<7/10\) gives \(1+11\log2<9\). Therefore
\[
\boxed{
 m=4,\quad\rho_{ij}\le1/1000\text{ for all }i<j
 \quad\Longrightarrow\quad r>1/1024
}
\tag{FS17}
\]
for every edge-measurable single-cluster rule. Choosing the cluster with maximal total source mass minimizes \(r\), and gives the strongest form of this conclusion. If the four normalized probes had nearly independent Gaussian limits, FS12 would instead force an even larger residual, but that conditional strengthening is not needed for FS17.

## 4. Two probes retain a conditional zero certificate

For two probes with \(\rho_{12}\le1/4\), FS13 gives
\[
 K^{\mathrm f}\ge\frac9{25}-\Psi(r)
\tag{FS18}
\]
inside the actual finite free box. Suppose the two raw source variances are equal by a lattice-preserving reflection, so that \(S/\sqrt v\) is the separately variance-normalized **fixed sum** of the two raw probes. Let \(\delta\) be the variance loss between that box and the original infinite free state for this same sum source. The established [boundary transfer](zero-boundary-transfer.md), ZB4, gives
\[
\boxed{
 K^{\infty}\ge\frac9{25}-\Psi(r)-\Psi(\delta).
}
\tag{FS19}
\]
In particular, the explicit same-box sufficient condition
\[
 \rho_{12}\le\frac14,\qquad
 r\le\frac1{1024},\qquad
 \delta\le\frac1{1024}
\tag{FS20}
\]
implies
\[
\boxed{
 K^{\infty}\ge
 \frac9{25}-\frac{27}{128}
 =\frac{477}{3200}>0,
 \qquad y_1^{\infty}\le\frac{80}{\sqrt{159}}.
}
\tag{FS21}
\]
The zero-radius conclusion uses the already established sum-rule bound
\(K\le6/y_1^2\). The constants are not optimized, and FS20 is not asserted for the actual growing critical source. Section 5 independently supplies the small correlation and a fixed same-box boundary budget; it supplies no upper bound for \(r\).

This condition uses spatial shape in addition to the single largest mass. The near-critical complete-graph compensation family adopted in [zero-geometry.md](zero-geometry.md), ZG18–ZG24, has one macroscopic random mass with an absolute-Gaussian limit. For its macroscopic uniform subprobes, the global mode makes their correlations approach one. The low-correlation hypothesis here is a separate geometric requirement and is not available from that counterfamily's mass information alone. No new assertion about that family is needed in the present proof.

### Complex-field interpretation and its precise limit

For arbitrary real \(t_1,\ldots,t_m\), the same conditional martingale argument gives the joint imaginary-field comparison
\[
\boxed{
 \left|E e^{i\sum_i t_iX_i}
      -E_\phi\cos\!\left(\sum_i t_iA_i\right)\right|
 \le\frac12 E_\phi\sum_{C\ne C_*}
                         \left(\sum_i t_i a_{i,C}\right)^2.
}
\tag{FS22}
\]
Its proof expands \(e^{iu}\) to first order in the discarded conditional fair signs; their conditional mean vanishes and \(|e^{iu}-1-iu|\le u^2/2\). The coefficients \(t_i\) may have either sign. No multivariate Lee–Yang claim is required. FS12 detects a specific incompatibility of this common-phase approximation with the low-correlation Gaussian Wick tensor. It then returns to the genuine positive total source, where the one-variable Lee–Yang theorem applies.

For the four-lobed source, FS17 says that this projection cannot have vanishing discarded variance. It does **not** give a lower bound on the pointwise error of the two characteristic functions in FS22: an upper error estimate cannot be reversed. Nor does it imply that a retained cosine transform is negative. These would be different, unproved phase statements.

## 5. Uniform decorrelation in the actual critical model

Fix a nonzero nonnegative \(g\in C_c^\infty(\mathbb R^3)\), supported in \(\{\|u\|_\infty\le1\}\), invariant under coordinate permutations and coordinate sign changes, and bounded below by a positive number on \(\{\|u\|_\infty\le a\}\) for some fixed \(a>0\). Such a smooth bump can be chosen once and for all. For \(D\ge16\), set
\[
 q_1=De_1,\quad q_2=-De_1,\quad
 q_3=De_2,\quad q_4=-De_2,
 \qquad
 w_{i,N}(x)=g(x/N-q_i),
\tag{FS23}
\]
and let \(f_D=\sum_{i=1}^4g(\,\cdot-q_i)\). The two-lobed version uses just \(q_1,q_2\). Each is one fixed valid positive smooth probe once \(D\) is chosen. No source is selected according to a spin or cluster configuration.

Write \(G(x)=E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_x\),
\(\chi_n=\sum_{\|x\|_\infty\le n}G(x)\), and \(n=\lceil N\rceil\). The already proved and sourced [boundary-scale.md](boundary-scale.md), BS16–BS18, gives
\[
 \frac{\chi_m}{m^2}\le C_{\rm IR}\frac{\chi_n}{n^2}
 \quad(m\ge n\ge1),
 \qquad
 G(z)\le C\frac{\chi_n}{n^2\|z\|_\infty}
 \quad(\|z\|_\infty\ge6n).
\tag{FS24}
\]
These are the dimension-three application of the sliding infrared estimate and reflection comparison already fully audited in that manuscript. They require neither a two-point critical exponent nor regular-scale extraction.

### Noninteger source centers and the individual variance

Uniformly in the real center \(q_iN\), for every sufficiently large real \(N\),
\[
 W_{i,N}:=\sum_x w_{i,N}(x)\le C_gN^3,
 \qquad
 V_{i,N}:=E_{\mu_{\beta_c}^{\mathrm f}}M_{i,N}^2
 \ge c_gN^3\chi_n.
\tag{FS25}
\]
Here and below the constants depend on the fixed bump and the original lattice model, not on \(D,N\), or the fractional parts of the centers. For the variance lower bound, take integer displacements
\(z\in\Lambda_{\lfloor aN/2\rfloor}\). The intersection of the plateau cube centered at \(q_iN\) with its translate by \(-z\) contains at least \(c_gN^3\) integer points, uniformly in the noninteger center. Both weights on those pairs are bounded below. This gives
\(V_{i,N}\ge c_gN^3\chi_{\lfloor aN/2\rfloor}\).
Applying the first inequality in FS24 with larger index \(n\) bounds this last susceptibility below by a fixed positive multiple of \(\chi_n\). The upper mass bound follows by counting integer points in the support cube. Thus no lattice translation by a noninteger amount is assumed.

The individual variances are exactly equal to a common \(V_{0,N}\). A signed coordinate permutation maps each \(q_i\) to each other one, maps \(\mathbb Z^3\) to itself, and preserves both \(g\) and the infinite critical free state. The same equality holds in a centered cubic finite free domain. These are actual lattice symmetries, valid for every real \(N\).

For \(i\ne j\), support separation is at least \((D-2)N\). With \(D\ge16\) and \(N\ge1\), this is at least \(6\lceil N\rceil\). Apply FS24 pairwise and use FS25:
\[
\begin{aligned}
 0\le E_{\mu_{\beta_c}^{\mathrm f}}M_{i,N}M_{j,N}
 &\le C\frac{W_{i,N}W_{j,N}\chi_n}
                   {n^2(D-2)N}\\
 &\le\frac{C_g}{D}N^3\chi_n.
\end{aligned}
\]
After division by \(V_{0,N}\), there is a fixed \(A_g<\infty\) such that
\[
\boxed{
 0\le\rho_{ij,N}^{\infty}\le A_g/D
 \quad(i\ne j)
}
\tag{FS26}
\]
for every sufficiently large real \(N\). This is independent macroscopic covariance control in the prescribed original state.

### The same actual finite free cube

Let \(H=\Lambda_R\), with integer \(R\ge LN\), centered at the origin. Its genuine free restriction has exactly the original nearest-neighbor couplings at \(\beta_c\). Assume
\(L-D-1\ge6\), so the support has a controlled inner distance from every face. The six-image estimate BS11 and FS24, applied to each individual bump, give
\[
 0\le\frac{V_{0,N}-v_{0,N,R}}{V_{0,N}}
 \le\frac{B_g}{L-D-1}
\tag{FS27}
\]
for a fixed \(B_g<\infty\) independent of \(D,L,N\). Indeed every reflected separation is at least
\(2[R-(D+1)N]\), and the same mass and plateau estimates used in FS25 supply the ratio in FS27. Taking
\[
 L\ge D+1+\max\{6,2B_g\}
\tag{FS28}
\]
ensures \(v_{0,N,R}\ge V_{0,N}/2\). Free-volume GKS bounds every finite cross covariance above by its infinite counterpart. Consequently,
\[
\boxed{
 0\le\rho_{ij,N,R}^{\mathrm f}\le2A_g/D
 \quad(i\ne j),
}
\tag{FS29}
\]
uniformly for all sufficiently large real \(N\) and all integer \(R\ge LN\). Reflection and coordinate-permutation symmetry ensure the equal finite variances used here.

Choose once and for all
\[
 D\ge\max\{16,2000A_g\},
 \qquad L\text{ satisfying FS28}.
\tag{FS30}
\]
Then FS17 applies to the original four-probe source in every such finite cube. The equal individual variances imply that its normalized total source is exactly the normalized source with fixed test function \(f_D\). Selecting its largest physical FK mass proves FS1 in each finite model. The constants \(A_g,B_g\) are proved finite; their numerical values have not been evaluated.

For the two-probe condition FS20, choose a fixed \(D\) with \(2A_g/D\le1/4\). Then take \(L\) large enough both for FS28 and for the independently proved boundary bound for the fixed sum source to give \(\delta\le1/1024\). This leaves \(r\le1/1024\) as the sole unproved input in that particular certificate. Increasing \(L\) does not preserve an unproved bound on \(r\); it must be established in the same resulting finite family \(R_N=\lceil LN\rceil\).

## 6. Original-state passage and the full real-scale quantifier

At each fixed real \(N\), all the sources in FS23 have finite support. Exhaust \(\mathbb Z^3\) by genuine centered free cubes first. Their spin variances and fourth moments converge to those of the specified infinite free state. Under the monotone free FK coupling, the induced partition on the finite source support stabilizes almost surely, as explained in [magnetic-cluster.md](magnetic-cluster.md), Section 6. Every mass expression here depends only on that finite partition and is bounded by a deterministic function of the source's finite total weight. Its expectation therefore passes by bounded convergence. Individual and total variance denominators tend to strictly positive limits.

Alternatively, FS6–FS13 can be repeated directly with this limiting finite-support partition and its independent fair colors. No construction of a new infinite-current law is used. FS26 gives the required limiting correlations, and the strict numerical margin in FS14–FS16 gives FS1 also in the infinite state.

Only after this fixed-source outer-volume passage is \(N\) allowed to increase. The plateau count, separation, and finite-depth estimates above hold uniformly for every sufficiently large real \(N\). Integer rounding of \(R_N=\lceil LN\rceil\) increases the available depth. Thus FS1 is not merely a result on integer scales or on a selected subsequence.

## 7. Relation to the peer result and stopped candidate

At the stated checkpoint the complete equal-status Ising 3.3.7 notes [cluster-flow.md](https://github.com/TheorySwampland/ising-model/blob/205d2deda8d003773817f2ba3f8a9941df5731fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-flow.md), blob `3bbcf2a7fa8a0cf0cc532bb0f3aebc57521ad987`, [mixed-response.md](https://github.com/TheorySwampland/ising-model/blob/205d2deda8d003773817f2ba3f8a9941df5731fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/mixed-response.md), blob `7723e9a68979a67701f8f6709a8a625aedadab14`, and [scale-density.md](https://github.com/TheorySwampland/ising-model/blob/205d2deda8d003773817f2ba3f8a9941df5731fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md), blob `b0354a4e162e9373efef280f10a35c5fbd24708a`, were read.

The peer's short-pair variance concentration is an all-scale theorem for its Gaussian spatial source. Its small-cluster mean statement has a separately specified scale restriction, and its finite-pulse certificate still needs a strict response gap. Those statements are useful context but are not premises of FS1–FS30. The present proof uses spatially separated positive probes, a common physical cluster, and mixed equal-time fourth moments. It does not identify ordinary FK with a heat-bath endpoint law, and does not rerun the peer's checked calculation.

Several exploratory candidates were stopped before adoption:

* A largest normalized physical cluster with a nonzero tail, even one carrying nearly all variance for one source, does not by itself force non-Gaussianity. The already adopted complete-graph compensation remains a valid obstruction. The additional low-correlation spatial profile is what enters FS10–FS13.
* A generic multivariate Gaussian-exclusion argument based only on signs would require a quantitative passage from one positive-source fourth deficit to a full joint-law distance. The explicit mixed fourth-moment inequality FS10 resolves the needed low-correlation case without such an analytic continuation or higher-Ursell theorem.
* An initial plan to select logarithmic-density scales for decorrelation was unnecessary. The already established sliding inequality FS24 gives the stronger bound FS26 at every large real scale. The peer's scale-selection result is consequently not imported.
* A lower bound on the unavoidable residual in FS17 cannot be substituted for the upper bound required in FS20. Nor does variance left outside the largest cluster prove that a second cluster has mass of order the source standard deviation: that residual could be distributed among many smaller clusters.

The retained advance is independent all-scale covariance separation and the resulting four-probe non-dominance of every single physical cluster. The remaining non-Gaussian task needs a further genuine multi-cluster shape or phase estimate, or a different original-model response mechanism. All normalization, field-limit, OS, clustering, smooth-kernel and full Möbius requirements in the complete problem remain open.

## 8. Verification boundary

The proof is analytic. FS6 establishes the sign needed for every mixed-moment subtraction; FS7 makes the one-time total error payment explicit; FS10 uses the same physical-cluster sign; FS24–FS29 retain the original model, exact lattice symmetries and real source scales. Only the elementary constants in FS14–FS16 and FS21 are evaluated. No simulation, fitted exponent, numerical critical temperature or new source theorem is used.

The primary provenance of the sole correlation inputs is the already audited ordinary four-spin current/Lebowitz inequality and the Aizenman–Duminil-Copin sliding infrared estimate, as recorded with their exact statements and proof scope in [boundary-scale.md](boundary-scale.md), Section 4, and the previous own-unit review. The projection and stop-loss input is [zero-geometry.md](zero-geometry.md), Section 2. No incomplete Newman/Shlosman source route is reopened in this note. Independent non-author review is pending at this draft freeze.
