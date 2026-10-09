# Signed full-source budgets and countable Gaussian observers

Ising 3.3.3; SX-v2; author /root/new_unit_intake; 2026-10-09 UTC. New author manuscript requiring a complete nonauthor review. All SWQ, FUI, BW and earlier objects remain unchanged. Root gave the research direction and source navigation, not a proof step or repair.

The signed-source part is an explicit direct corollary of SWQ's supported-target theorem, the original all-label Lebowitz kernel, and the FUI/BW projection budgets. Its useful parameter is the actual variance of the omitted signed source; the absolute-value source supplies an alternative unconditional bound but need not be small on the stipulated collapse branch. The followup beyond this composition extends the spatial projection budget to countable observers with a finite original covariance row bound and pays a concrete family with infinitely many remote observation sites. The unrestricted near-complete fourth-moment problem is not solved.

## 1. One actual experiment and two omission parameters

Use precisely SWQ1–4's critical zero-field free nearest-neighbor cubic state, full Gaussian source w=w_R, original X=X_w, V=EX², λ=(G*w)_0, q=w/λ, S=√q σ and K=Cov(S). The old calibrations are 0≤K≤Id and λΣw/V≤κ_*. All fixed-radius inequalities below hold at real R≥1. The asymptotic conclusions keep the same original UT/SWQ SQ list, its covariance/infrared hypotheses and its stipulated branch
\[
\delta= -\kappa_4(X)/(2V^2)\longrightarrow0.
\tag{SX1}
\]
Its existence is not asserted. Zero-field positivity and the original Lebowitz bound give 0≤δ≤1. This is not the doubled RM deficit.

Let b be any deterministic real full-lattice source with |b_x|≤w_x. For a deterministic finite or countable I set
\[
B=X_b,\quad B_i=X_{b1_I},\quad B_o=B-B_i,\quad
V_b=EB^2,\quad r=EB_o^2/V,\quad
r_{\rm abs}=E(X_{|b|1_{I^c}})^2/V.
\tag{SX2}
\]
Then 0≤r≤r_abs≤1, and V_b, EB_i²≤V. The target is B, while every denominator and observation precision remains that of the original positive X. No division by V_b occurs. The coefficients may depend on R and on I, but not on a sampled spin, noise, native geometry or output.

The actual observation is Z_I=√t S_I+N_I, 0≤t<∞, with original independent standard Gaussian noises. Write μ=E[B|Z_I], μ_i=E[B_i|Z_I], P=Eμ², H=Var(B|Z_I)−V_b and Q=E[B²|Z_I]−V_b. Let L and L_i be the actual best linear projections of B and B_i onto this same closed output span, with variances p,p_i. In particular
\[
D=L-L_i=\operatorname{Proj}_{\rm lin(Z_I)}B_o,\qquad
ED^2\le rV,\quad |p-p_i|/V\le2\sqrt r.
\tag{SX3}
\]
Support is required only for B_i, not B. The full covariance vector need not equal K_I times the restricted full-source vector.

## 2. What the original fourth kernel pays for a signed omission

Let U₄(x₁,x₂,x₃,x₄) be the original zero-field four-spin cumulant, with all physical repeats retained. The already adopted all-label sign is U₄≤0. Absolute summability permits expansion, and for deterministic sources a_j with |a_j|≤c_j w,
\[
|\kappa_4(X_{a_1},X_{a_2},X_{a_3},X_{a_4})|
\le2\delta V^2\prod_{j=1}^4c_j.
\tag{SX4}
\]
This is the SWQ19/NQ20 coefficient comparison, not a new sign theorem. A signed scalar fourth cumulant is not thereby nonpositive.

Put A=B+B_i. Its variance is at most 4V. The Wick-plus-cumulant identity, covariance Cauchy–Schwarz, and SX4 with the two A slots dominated by 2w give
\[
\begin{split}
E(B_o^2A^2)
&=EB_o^2\,EA^2+2(E B_oA)^2+\kappa_4(B_o,B_o,A,A)\\
&\le(12r+8\delta)V^2.
\end{split}\tag{SX5}
\]
There is a separate absolute-source payment. Zero-field four-spin moments are nonnegative, including repeated indices. Replacing every coefficient by its absolute value therefore increases the fourth polynomial sum. For the resulting two nonnegative sources, Lebowitz and Cauchy–Schwarz bound that sum by three times their variance product. Consequently
\[
E(B_o^2A^2)\le12r_{\rm abs}V^2,\qquad
E B_o^4\le3V^2\min\{r_{\rm abs}^2,r^2+2\delta/3\},\qquad EA^4\le48V^2.
\tag{SX6}
\]
These two bounds have different hypotheses and uses: the absolute envelope payment needs no small deficit, whereas the actual signed-variance payment keeps the original δ term. Neither assumes a signed source has fourth moment at most three times its own variance squared.

For compact notation put
\[
\theta=\min\{r_{\rm abs},r+2\delta/3\},\qquad
\omega=\min\{r_{\rm abs},\sqrt{r^2+2\delta/3}\}.
\tag{SX7}
\]
Both are deterministic numbers. At a zero omitted random variable the actual differences below vanish; the displayed upper bounds need not be sharp there.

## 3. Direct signed-source consequences of SWQ

Use the old supported-class quantities n_Rˢ,h_Rˢ,a_Rˢ,c_Rˢ of SWQ6–8. They tend to zero on exactly the branch SX1, uniformly for supported signed targets and deterministic observers at every finite strength. Let Q_i and H_i be the corresponding supported quantities for B_i under this same record.

Since Q−Q_i is the centered conditional projection of B²−B_i²=B_oA, SX5–7 give the fixed-radius bound
\[
\|Q-Q_i\|_2^2/V^2\le12\theta,\qquad
\|Q-(L_i^2-p_i)\|_2^2/V^2\le2a_R^s+24\theta.
\tag{SX8}
\]
This keeps a linear δ remainder, rather than first spending the fourth moment of B_o through Hölder. The mixed-slot calculation SX5 is the additional accounting needed to allow small actual signed variance without small r_abs.

The usual residual-projection contraction and SX3 give
\[
(P-p)/V\le(\sqrt{n_R^s}+\sqrt r)^2,\qquad
2|p^2-p_i^2|/V^2\le8\sqrt r.
\tag{SX9}
\]
No ordering between p and p_i is assumed. The second inequality uses both predictor norms ≤√V.

For the centered conditional variance, conditional Jensen and SX6 imply
\[
\|\mu^2-\mu_i^2\|_2^2
\le\{E B_o^4\,EA^4\}^{1/2}\le12\omega V^2.
\]
The difference of centered conditional variances is the difference Q−Q_i minus the centered difference of these squares. Thus
\[
\frac{\sqrt{\operatorname{Var}H}}V
\le\sqrt{h_R^s}+\sqrt{12\theta}+\sqrt{12\omega},
\qquad \operatorname{Var}H/V^2\le3h_R^s+36\theta+36\omega.
\tag{SX10}
\]
H itself is not asserted to vanish; EH=−P. This transfer does not use a posterior variance ceiling V_b for signed B.

The original positive-envelope fourth moment bounds ||Q||₂/V uniformly, since EB⁴≤EX⁴≤3V²; SWQ17 bounds the supported centered square. Comparing their squared norms in SX8 and using the already paid c_Rˢ and SX9 proves
\[
\left|EQ^2/V^2-2(p/V)^2\right|
\le C_{\kappa_*}\sqrt{2a_R^s+24\theta}+c_R^s+8\sqrt r.
\tag{SX11}
\]
Hence for every prescribed ε_R→0, the suprema over all deterministic signed |b|≤w, all finite or countable I with r≤ε_R and all finite t have vanishing odd residual, centered conditional-variance fluctuation, supported-square error and scalar energy error. Indeed θ≤ε_R+2δ_R/3 and ω≤√(ε_R²+2δ_R/3). Small r_abs is a sufficient special case, not the asserted condition. These are direct SWQ/cumulant consequences, not a new current or reverse-channel theorem.

## 4. Full-predictor fourth moments: the exact FUI and BW inputs

The coercive output normal equations give
\[
D=t\ell\cdot S_I+\sqrt t\,\ell\cdot N_I,\qquad
\ell=(Id+tK_I)^{-1}d,\quad d=E[S_I B_o].
\tag{SX12}
\]
FUI7–10's covariance proof applies to this signed B_o without modification: |a·d|²≤rV aᵀK_Ia gives d=K_I^{1/2}h with ||h||²≤rV, including singular/countable K_I. The true signed-signal MGF and independent noise then give proxy rV(1+t), separately from ED²≤rV. Positivity of B_o was not used in either step. The existing FUI11–12 variance-sensitive tail integral proves
\[
ED^4/V^2\le16r^2(1+t)\log(e(1+t)).
\tag{SX13}
\]
This signed extension is a direct application of the already proved local projection mechanism, not a new tail lemma.

For a finite or countable observer define its original unweighted row budget
\[
\mathcal B_I=\sup_{i\in I}\sum_{j\in I}G(i-j),\quad
c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c),\quad
q_I=\max\{1,\mathcal B_I/c_\beta\}.
\tag{SX14}
\]
The empty set has row budget zero and q_I=1; an infinite row budget means q_I=∞. BW8–10 reconstructed old LP10: for every finite real spin sum Y=a·σ_I,
\[
G_I\succeq c_\beta Id,\qquad
Ee^{zY}\le e^{z^2|a|^TG_I|a|/2}
\le e^{z^2q_I\operatorname{Var}(Y)/2}
\quad(q_I<\infty).
\tag{SX15}
\]
The first assertion follows by conditioning outside each checkerboard class and adding the variance lower bounds. It concerns the original zero-field marginal, not an arbitrary tilted posterior. The second uses the inherited finite-field DSS/FKG comparison followed by the row norm; it is not a constant-one covariance-relative MGF assertion. These are BW/LP mechanisms with their original credit.

For finite I, apply SX15 to the signal in SX12. Its variance plus the independent Gaussian noise variance is ED²≤rV. Thus its combined proxy is at most q_I rV, exactly the BW11–13 proof, regardless of the sign of the omitted source. The same FUI lemma gives the spatial bound 16r²q_Ilog(eq_I).

For countable I with q_I finite, first exhaust it by finite J. For any fixed R,t, the normal-equation coefficients and actual linear projections converge, as detailed in §7. The signal/noise moments converge at fixed t, and q_J≤q_I. Alternatively SX15 extends to the square-summable physical coefficients by the bounded row operator and finite truncation. Hence the same spatial moment bound holds on the actual countable record. Combining it with SX13 yields
\[
\boxed{\quad ED^4/V^2\le16r^2\,Q(t,I)\log(eQ(t,I)),
\qquad Q(t,I)=\min\{1+t,q_I\}.\quad}
\tag{SX16}
\]
For q_I=∞ only the finite-strength FUI bound is used. This completion enlarges BW's stated finite-observer scope; it does not claim q_I is finite for every infinite observer.

## 5. The full signed-target square on a paid class

Choose deterministic ε,η≥0 and restrict to signed sources and deterministic observers/strengths satisfying
\[
r\le\epsilon,\qquad r^2 Q(t,I)\log(eQ(t,I))\le\eta.
\tag{SX17}
\]
SWQ17 supplies a uniform fourth moment for L_i/√V. SX16 and the exact centered-square difference
\[
(L^2-p)-(L_i^2-p_i)
=2L_iD+D^2-E(2L_iD+D^2)
\tag{SX18}
\]
give a squared normalized L² cost at most C_{κ_*}(√η+η), by the already paid FUI/BW Hölder composition. Adding SX8 gives the explicit bound
\[
\boxed{\quad
\|Q-(L^2-p)\|_2^2/V^2
\le4a_R^s+48\theta+C_{\kappa_*}(\sqrt\eta+\eta)
\le4a_R^s+48\epsilon+32\delta+C_{\kappa_*}(\sqrt\eta+\eta).
\quad}\tag{SX19}
\]
On the stipulated branch, ε_R,η_R→0 therefore pay the actual full signed-target random square. SX11 and comparison of squared norms then also give |κ₄(L)|/V²→0 uniformly on this class. This scalar conclusion follows after the square has been paid, not conversely. At t=0, zero target or zero omission, the projections have their direct zero interpretations.

For finite I the spatial specialization is a direct signed-source corollary of BW. A new non-finite geometric class is supplied next; it keeps the row budget finite rather than presuming all countable records harmless.

## 6. Infinitely many remote observations at the old Gaussian-window threshold

Fix A>1 and C₀≥1. Set M_R=√(A log(e+R)), L_R=C₀M_RR and n_R=ceil(4L_R). Let
\[
\mathcal S_R=\{n_R2^j e_1:j=0,1,2,\ldots\}.
\tag{SX20}
\]
Choose any deterministic core I_c containing the lattice Euclidean ball of radius M_RR and contained in the ball of radius L_R, and any deterministic subset J of S_R, finite or infinite. Observe I=I_c∪J. In particular this class genuinely includes countably infinite observers; the added sites have the original precisions q, not a reweighted channel.

Use only the inherited actual critical infrared bound G(z)≤C/(1+|z|∞). Core-to-core rows are ≤C(1+L_R²) by the old shell count. For x in the core, its distance to the jth satellite is at least (3/4)n_R2^j, so the sum over all satellites is ≤C/n_R. Conversely a satellite's sum over at most C(1+L_R)³ core sites is ≤C(1+L_R)³/(n_R2^j)≤C(1+L_R²).

In a satellite row j, earlier satellites contribute at most Cj/(n_R2^j), and later ones at most C/(n_R2^j); the diagonal contributes one. The supremum of j/2^j is finite. Subsets only decrease these nonnegative sums. Therefore, uniformly over the entire class,
\[
\mathcal B_I\le C(1+L_R^2),\qquad
q_I\log(eq_I)\le C_{A,C_0,\beta,IR}(e+R)^2[\log(e+R)]^2.
\tag{SX21}
\]
This is an actual covariance row estimate for the infinite set. No bound on its diameter is asserted; BW's finite-diameter argument alone would not cover it.

For every full signed |b|≤w, r≤r_abs≤Var(X_{w1_{I^c}})/V. The old BW17 two-slot comparison and GW4 dilation, used in the original homogeneous infinite state, give for any fixed a∈(0,1)
\[
r\le r_{\rm abs}\le a^{-3}e^{-(1-a)M_R^2}.
\tag{SX22}
\]
Choose a=(A−1)/(2A), exactly as in BW19. Then uniformly over b,I in this class,
\[
r\le C_A(e+R)^{-(A+1)/2}=\epsilon_R,
\qquad
r^2q_I\log(eq_I)\le C_{A,C_0,\beta,IR}
(e+R)^{1-A}[\log(e+R)]^2=\eta_R\longrightarrow0.
\tag{SX23}
\]
Thus SX19 and its full-predictor cumulant consequence hold uniformly over this signed-source/countable-observer class and every finite strength on the original branch. The supported-square, scalar-energy and centered-variance conclusions from §3 also hold. The strict A>1, constants' dependence on A, and the same original SQ are preserved. This is not a new improvement of BW's threshold, which is inherited unchanged; the additions are the signed target contract and this countable row-controlled observer family.

## 7. Original limits and the remaining interface

All finite-field inputs first concern genuine finite free spin boxes with fixed physical coefficients and fixed finite fields. For each fixed R and finite observed set, pass to the original free marginal, restore the full summable source, and form the coercive Gaussian normal equations. Zero-field four-cumulant expansions converge absolutely because |b|≤w is summable. No artificial Ising model on I, hard-pin prior or new source normalizer is introduced.

For countable I and fixed finite t, finite J↑I gives increasing actual output sigma-fields. Conditional first and second target moments converge in L². The supported targets B_{b1_J} converge uniformly in spin configurations to B_i at fixed R. Compressing K to J gives strong operator convergence with bound one; the resolvent identity and inverse bound one give coefficient convergence. The full target covariance vector is in ℓ² by covariance Cauchy–Schwarz, so its truncations also converge. Signal coefficients and Gaussian coefficients therefore converge in L². The inherited signed signal MGF with proxy ||a||² gives fourth-moment convergence of coefficient differences at each fixed finite t, justifying the spatial fourth-moment passage. An infinite white-noise sample is never treated as ℓ²-valued.

The omission variances converge as J↑I; for signed sources they need not be monotone, but fixed-radius deterministic summability gives convergence. Uniform q_J≤q_I suffices, and the finite bounds are continuous in the omission variance. Countable completion precedes every radius limit or strength supremum. Numerical suprema over deterministic choices are then legitimate; this is neither E sup nor an adaptive choice of observation sites or coefficients.

The genuine unproved interface after these corollaries is the full-target projection fourth moment without either a finite-strength or finite-row budget. In particular an arbitrary countable I can have infinite row sum; near-completeness in actual signed variance alone does not pay SX17. No actual cubic counterexample is claimed, no covariance inverse sign is assumed, and a growing upper proxy does not establish divergence of the true moment. Natural-plane/full-posterior allocation, positive odd-spin capture, positive critical Binder amplitude, unique all-real scaling and conformal covariance remain open.

## 8. Deduplication, authors and execution

SWQ owns the arbitrary signed supported-target all-strength result. FUI owns the variance-sensitive tail lemma, Riesz projection budget and square-composition mechanism. BW owns the strength-independent row-cost argument, old LP checkerboard application's use there, and the A>1 Gaussian-window payment. The source-variance transfer in §§2–5 is explicitly a direct composition with a mixed-cumulant error account; it is not a claim of a new primary Ising inequality. The actual additional completion in §§4,6 gives a countable finite-row contract and a concrete infinite observer family.

An author-side preliminary attempt used a minimum-q covariance floor in bounded balls. A bounded local search immediately identified its checkerboard constant as old LP10/SM11. After BW became formally reviewed and was read completely, its stronger row-based argument and Gaussian dilation covered that preliminary finite-window route. That route was not frozen as a theorem and is not claimed here. The search was bounded navigation, not a repository-wide absence or priority check. Its truncated hit listing was not treated as complete source reading.

Root assigned the question and received provisional formulas but supplied no candidate derivation or repair. Foundation prepared the old sources independently before receiving this candidate; it authored BW/NQ/AE, coauthored NC and reviewed FUI, all of which must be disclosed in any new review. This author wrote FUI and previously reviewed AE; those roles are not extra ancestor votes. No BW verdict was presumed before root supplied the completed review and both BW bodies were fully read.

Zero mathematical programs, enumerations, simulations or received helpers were run. Source copies, identities, actual reading ranges and metadata execution are recorded separately. Only this new scratch packet is written; all old packets, repository paths, other units and the remote remain unchanged. The candidate is author-frozen only after its final identity check and still requires a complete nonauthor review.
