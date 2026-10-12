# Initial source feasibility under the unchanged Gaussian laws

Ising 3.3.3. Author: foundation_audit. Date: 2026-10-09 UTC. Author candidate for complete nonauthor review. Existing frozen work and all peer units are unchanged. This manuscript is a quantitative initial-law calibration and a limited first-query payment, not an upper bound for the whole adapted NS history.

At the original full Gaussian source scale, the initial nominal source correlation is small under both the original ordered-pair law and N22's actual four-source probability. Its natural size is λ_R/R³. The normalized reciprocal has all fixed moments on the same H/SQ family, whereas a uniform first *positive* moment of that normalization is equivalent to peer336's still-open all-scale spatial growth criterion. These statements distinguish an ordinary small source correlation from an exceptional initial source. They do not make a later source-correlation or information-cost bias into the initial law.

## 1. Original laws, quantities and adopted inputs

Work in the prescribed critical nearest-neighbour, zero-field, unit-coupling free Ising state on the full cubic lattice. The inverse temperature is the fixed β_c and t=tanh β_c∈(0,1). For every fixed real R≥1 retain the complete source

\[
w(a)=e^{-|a|_2^2/(2R^2)},\quad X=\sum_aw(a)\sigma_a,\quad
G_{ab}=E\sigma_a\sigma_b,\quad F_a=EX\sigma_a,
\quad V=EX^2,\quad\lambda=F_0,\quad W=\sum_aw(a).
\tag{IF1}
\]

Let δ=−κ₄(X)/(2V²) and c=3−2δ∈[1,3]. The unchanged pair and endpoint laws are

\[
\pi(a,b)=w_aw_bG_{ab}/V,\qquad
\rho(a)=w_aF_a/V.
\tag{IF2}
\]

All ordered and repeated labels remain. N22's probability Q samples four marks with law

\[
Q_0(a,b,x,y)=\frac{w_aw_bw_xw_y g(ab\triangle xy)}{cV^2}
\tag{IF3}
\]

and currents of sources (ab△xy,0), using the unchanged nominal (ab,0) NS policy and stopping normally or before the first target-separating deletion. This is the common-stop probability Q, not the first-separation measure conditioned on separation. Let ν be its initial generating-pair marginal (a,b). Define on this initial mark space

\[
s_0=G_{ab},\qquad g_R=\lambda/R^3,\qquad Y_R=s_0/g_R.
\tag{IF4}
\]

The name s₀ denotes the nominal source correlation in the undeleted graph, as in SFN. It is not the shifted four-source correlation g(ab△xy), and it is not the residual local correlation s_k after queries. When a=b the nominal rule immediately stops; the initial mark variable is nevertheless defined with s₀=1.

The following reviewed original-lattice inputs retain their attribution. IM4–7 give, for every real R≥1,

\[
w_a\lambda\le F_a\le\lambda,\quad V\asymp R^3\lambda,
\quad W\asymp R^3,\quad \rho(a)\le C R^{-3}w_a.
\tag{IF5}
\]

The ordinary infrared envelope is G(z)≤C/(1+|z|₂). GO7 supplies the fixed-ratio bubble comparison B(2R)≤C B(R), where B(R)=Σ_|z|₂≤R G(z)². Both are inputs explicitly retained in the fully read GO manuscript and its complete review. At every scale in one original H family assume precisely IM-H, with one fixed constant A:

\[
G(z)\le
\begin{cases}
A\lambda R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda R^{-3},&|z|_\infty>R.
\end{cases}
\tag{IF-H}
\]

IM13 proves on that same family

\[
G(z)\ge c_H g_R e^{-C_H|z|_1/R}.
\tag{IF6}
\]

No new scale selection or intersection is made. IF-H holds on the existing SQ list in its stated source normalization. At z=0 it implies λ≥A^-1 R^(3/2); the infrared envelope gives λ≤CR². Constants with a p subscript may depend on the fixed moment p and the one H constant, never on R or δ. IF6 is only an original-lattice bound, not one on a deleted graph.

## 2. Exact marginal comparison, with the source normalizer retained

The initial response in IM8 is Z(a,b)=E(X²σ_aσ_b)/(VG_ab), with comparison density T(a,b)=F_aF_b/(VG_ab). Summing only x,y in IF3 gives the exact identity

\[
\nu(a,b)=\pi(a,b)Z(a,b)/c.
\tag{IF7}
\]

IM9 and IM11, including coincident marks, give πT=ρ⊗ρ and 1≤Z≤1+2T. Hence, as nonnegative measures,

\[
\boxed{\quad \pi/c\le\nu\le[\pi+2\rho\otimes\rho]/c.\quad}
\tag{IF8}
\]

The upper measure need not have mass one; it is a domination bound of total mass 3/c. No mark prior is replaced by it. The lower bound follows from GKS and the upper from the all-label four-point inequality. This is an immediate N22/IM interface, not a new source-change construction. Since IF3 is symmetric in its four ordered coordinates, every one of its six two-coordinate marginals is ν, even when some labels coincide.

## 3. Unnormalized initial feasibility becomes small

The exact Gaussian autocorrelation obeys

\[
K_R(z):=\sum_aw_aw_{a-z}
=e^{-|z|_2^2/(4R^2)}\sum_a e^{-|a-z/2|_2^2/R^2}
\asymp R^3 e^{-|z|_2^2/(4R^2)}.
\tag{IF9}
\]

Both constants are uniform in z and all real R≥1. For each coordinate the shifted lattice Gaussian is bounded above by an integral comparison plus its largest term, and below by summing the lattice points in an interval of length comparable to R centered at the shift. Taking the three products proves the assertion even for half-integer centers. This identity sums the full source; no cutoff is introduced.

By the exact π law and the infrared envelope,

\[
E_\pi s_0^2=\frac1V\sum_z K_R(z)G(z)^3
\le\frac C\lambda\sum_z\frac{e^{-|z|^2/(4R^2)}}{(1+|z|)^3}
\le C\frac{\log(2+R)}\lambda.
\tag{IF10}
\]

The last estimate sums O((1+r)²) sites per unit shell: shells up to R give the logarithm, and the Gaussian tail beyond R gives a bounded remainder. Likewise IF5 and IF9 give

\[
E_{\rho\otimes\rho}s_0^2
\le C R^{-6}\sum_zK_R(z)G(z)^2\le C R^{-2}.
\tag{IF11}
\]

Consequently, at every real scale,

\[
\boxed{\quad
E_{Q_0}s_0^2=E_\nu s_0^2
\le C\{\log(2+R)/\lambda+R^{-2}\}.
\quad}\tag{IF12}
\]

On IF-H this is O(R^-3/2 log(2+R)), and tends to zero. For every fixed κ>0, Q₀(s₀≥κ) therefore tends to zero on that same family. By coordinate symmetry and a union bound, the probability that any of the six initial pair correlations exceeds κ tends to zero as well. These are initial-mark statements, not bounds on the probability of a later high-information query. They do not condition Q on distinct or separated marks.

For example the repeated-pair contribution is retained exactly:

\[
\nu\{a=b\}=\frac{\sum_aw_a^2}{cV}\asymp\lambda^{-1}.
\tag{IF13}
\]

Thus the first-pair diagonal is small along IF-H but has not been discarded from any identity. The all-real estimate IF12 does not assert its right side tends to zero on a scale family for which no requisite lower growth of λ has been supplied.

## 4. The scale of the original reciprocal normalizer

The original pair law has the all-real exact cancellation

\[
E_\pi Y_R^{-1}=g_R\frac{W^2}{V}\asymp1.
\tag{IF14}
\]

On the same IF-H family, for every fixed p>0,

\[
\boxed{\quad E_\pi Y_R^{-p}\asymp_p1,
\qquad E_{Q_0}Y_R^{-p}=E_\nu Y_R^{-p}\asymp_p1.\quad}
\tag{IF15}
\]

Here is the full argument. For p≥1, the exact π expression and IF6 imply

\[
E_\pi Y_R^{-p}
=\frac{g_R^p}{V}\sum_{a,b}w_aw_bG_{ab}^{1-p}
\le\frac{C_p g_R}{V}\sum_{a,b}w_aw_b
 e^{C_p|a-b|_1/R}\le C_p.
\]

The final sum is O_p(R⁶), because a fixed linear exponential is absorbed by each original Gaussian; g_R/V≍R^-6. For 0<p<1, concavity and IF14 give the same upper bound. For independent endpoint marginals, IF6 and IF5 directly give E_(ρ⊗ρ)Y_R^-p≤C_p for every p>0. Domination IF8 proves the ν upper bound.

For all lower bounds, take two fixed positive-volume source-scale boxes at bounded macroscopic locations with all mutual distances larger than R. IF6, Gaussian positivity on those boxes and V≍R³λ give π of their Cartesian product at least a fixed positive constant, for all sufficiently large R in the family. IF-H gives Y_R≤A on that event. Thus EπY_R^-p≥c_p, and ν≥π/c gives the same lower bound for ν. Bounded remaining radii can be covered by one fixed distinct pair of lattice sites: its prior mass, positive correlation and all normalizers have uniform positive finite bounds on that bounded interval. This is the usual fixed initial macro-sector argument, explicitly at the original law; it does not select a new source.

Equivalently E_Q s₀^-p≍_p(R³/λ)^p. These reciprocal factors therefore are not uniformly bounded before normalization; for example their second moment has size R⁶/λ². The Gaussian tails and IM13 pay initial inverse factors after precisely this deterministic scale is extracted. No corresponding later inverse moment is asserted.

## 5. Fractional positive moments and the exact first-moment spatial interface

On IF-H, for every fixed 0<p<1,

\[
\boxed{\quad E_\pi Y_R^p\le C_p,\qquad E_{Q_0}Y_R^p\le C_p.\quad}
\tag{IF16}
\]

Indeed, IF9 and V≍R³λ give

\[
E_\pi Y_R^p\le C R^{-3}\sum_z
e^{-|z|^2/(4R^2)}[G(z)/g_R]^{p+1}.
\]

On |z|∞≤R, IF-H bounds the last power by C_p[R/(1+|z|∞)]^(3(p+1)/2). The shell sum is O(R³) exactly for p<1. The origin is included. Outside the radius-R cube, IF-H bounds G/g_R by A and the remaining Gaussian sum is O(R³). For ρ⊗ρ the same computation uses power p rather than p+1 and is bounded for p<2. IF8 proves the stated Q result. At the endpoint p=1 the inner π sum only gives O(log(2+R)), not a uniform constant.

That endpoint has an exact interpretation for every real R, without assuming IF-H. Bubble doubling and IF9 imply

\[
\sum_z e^{-|z|^2/(4R^2)}G(z)^2\asymp B(R).
\tag{IF17}
\]

The inner radius-R ball gives the lower bound. On each dyadic outer shell use B(2^(j+1)R)≤C_B^(j+1)B(R) and the factor exp(−4^j/4). Their product is summable. Thus no presumed power law is required for the upper bound. Consequently

\[
E_\pi Y_R=\frac{R^3}{\lambda V}\sum_zK_R(z)G(z)^2
\asymp \frac{R^3B(R)}{\lambda^2}.
\tag{IF18}
\]

Also E_(ρ⊗ρ)Y_R≤C: use ρ≤Cw/R³ and the exact identity Σ_ab w_aw_bG_ab=V. By Cauchy–Schwarz and IF14, EπY_R≥1/EπY_R^-1≥c. Hence the additive constant in IF8 can be absorbed, yielding

\[
\boxed{\quad E_{Q_0}Y_R\asymp E_\pi Y_R
\asymp\frac{R^3B(R)}{\lambda^2},\qquad R\ge1.\quad}
\tag{IF19}
\]

Peer336 GO5 identifies the reciprocal of the last expression, up to fixed constants, with the best diagonal signal over all finite observer sets; VO gives its unbudgeted positive-linear interpretation. Peer HG1–16 characterizes uniform positivity of that optimum by the all-pairs relative growth χ(R)/χ(r)≥c(R/r)^(3/2+ε). Therefore **uniform boundedness of the first positive moment in IF19 over all real scales is equivalent to that same currently unproved spatial condition.** This is an interface consequence of GO/HG and the exact original prior, not a newly proved susceptibility lower-growth theorem. On an H/SQ subfamily, IF19 identifies the restricted first-moment question with the restricted spatial ratio; it does not promote boundedness on those selected radii to HG's all-scale conclusion.

Thus IF15–16 give a precise two-sided initial probability scale without claiming an unjustified uniform first positive moment. By Markov, Y_R has uniformly controlled lower tails of every fixed power and upper tails of each fixed power below one on IF-H. These are marginal probability tails, not uniform integrability of an adapted information cost.

## 6. What source-pair averaging does pay at the first query

There is a modest actual-law consequence. On the undeleted infinite cubic lattice, every queried edge e=uv has a surviving three-edge plaquette detour in G−e. Thus γ=G_(G−e)(u,v)≥t³ by path GKS. For any even source A on this connected graph, GKS gives

\[
\gamma\le g(A\triangle uv)/g(A)\le\gamma^{-1}.
\]

Both the nominal and target-shifted first-color parity kernels therefore lie in [ε,1−ε], with ε=t⁴/(1+t⁴). Let D₀ be their Bernoulli KL at the first query, set to zero on immediate normal stop a=b. It is measurable from the initial four marks and the chosen first edge, and

\[
0\le D_0\le K_\beta:=\log(1/\epsilon).
\tag{IF20}
\]

This fixed-edge bound is an elementary initial use of the old GKS odds bound; it is not a assertion that later remaining graphs have the same detour. The fixed policy, actual four marks and original currents are unchanged.

SFN13 pays E_Q s₀²D₀≤C_βδ/c, since the first-query entropy secant is bounded by a fixed C_β. For any fixed p>0 put θ=p/(p+2). Hölder, followed by IF20 and IF15, gives on IF-H

\[
\begin{aligned}
E_QD_0
&=E_Q[(s_0^2D_0)^\theta(s_0^{-p}D_0)^{1-\theta}]\\
&\le(E_Qs_0^2D_0)^\theta
       (K_\beta E_Qs_0^{-p})^{1-\theta}\\
&\le C_{p,\beta,H}(\delta/g_R^2)^\theta.
\end{aligned}
\]

Combining with IF20,

\[
\boxed{\quad E_QD_0\le C_{p,\beta,H}
\min\{1,(\delta/g_R^2)^{p/(p+2)}\}.\quad}
\tag{IF21}
\]

The reciprocal source scale g_R^-2 is explicit. Taking p fixed is essential; the Gaussian-exponential constants are not uniform as p→∞. This removes the small-source restriction only for this one original query at the displayed scale-dependent cost. It supplies neither an O(δ) bound with a scale-independent coefficient nor a bound on the sum over later queries. No δ→0 premise was used to establish IF15, IF16 or IF19; IF21 is a conditional estimate at whatever δ the actual source has.

## 7. The exact remaining history account and unsuccessful extension

For the original Q common-stop experiment let D_k be its actual conditional Bernoulli KL, and let s_k be the *local* source correlation in the actual queried component, as in SFN5. Write f_k=s_k²/C(p_k)>0 at each feasible nonbridge prefix. For a deterministic finite horizon n define the nonnegative cost measure on marked prefixes by

\[
\mathcal J_n(\varphi)=E_Q\sum_{k<T\wedge n,\ e_k\text{ nonbridge}}
\varphi_kD_k.
\tag{IF22}
\]

SFN13 says \(\mathcal J_n(f)\le\delta/c\), uniformly in n. If its mass B_n=\mathcal J_n(f) is positive, normalize the *weighted cost* to a probability Π_n=f\mathcal J_n/B_n. Then the exact identity is

\[
\mathcal J_n(1)=B_n E_{\Pi_n}[C(p_k)/s_k^2].
\tag{IF23}
\]

If B_n=0, strict positivity of f on feasible prefixes implies \(\mathcal J_n(1)=0\); no quotient is taken. Extended values are allowed. Increasing n uses monotone convergence only, not entropy uniform integrability. A uniform expectation bound in IF23 would be a sufficient way to remove the source weight, but no such bound has been proved here.

The attempted extension of IF21 stops at two precise steps. The initial reciprocal moment IF15 is under ν on the undeleted original graph; it does not control E_QΣ s_k^-pD_k or the reciprocal under Π_n. Further, the first plaquette detour giving IF20 may already have been deleted, so its bounded KL constant cannot be attached to every later query. IF6 and the all-real source identities have no deleted-domain interpretation that would repair either step. Hiding target labels would also change the conditional cost and would require accounting for target dispersion; it is not done here.

In particular IF12 shows that fixed s₀≥κ is a small initial event, while IF19 identifies the price of one stronger initial moment. Neither fact proves that low s_k histories have a large or small total information cost. This manuscript gives no actual critical counterexample to a possible averaged repair. The untouched problem is the genuine original-history inverse-weight/odds account, or another comparison that avoids that weight while preserving the source normalizer and the stopping filtration. The positive critical deficit and all continuum/conformal obligations remain open.

## 8. Provenance and execution boundary

IM1–24 and its relevant complete IM review section were read for the original π/ρ/Z identities, source scales and the H-only lower envelope. N22's complete body was inherited from the preceding intake and its definitions and stopped-density section were freshly reread. SFN is the separately reviewed source-weighted payment. GO and HG main/review texts were completely read in the preceding fixed-commit Batch 11 intake. Their proofs, original priors, switching mechanisms, spectral inputs and lower-growth equivalence retain their authorship. VO's linear conclusion is mentioned only through that same completed intake and is not a premise of IF19.

The deductions here are the quantitative initial-feasibility calibration, its first-positive-moment interface and the limited IF21 average. Root requested this continuation after receiving the initial formula and supplied no part of these proofs. No historical priority or whole-repository absence claim is made. The manuscript requires a complete nonauthor review; previous source reviews are not extra votes for it. No numerical, symbolic or graph-checking program was run. Programs only copied immutable sources and prepared identities. All mathematical claims above are analytic, and no unavailable late-history bound is reported as paid.
