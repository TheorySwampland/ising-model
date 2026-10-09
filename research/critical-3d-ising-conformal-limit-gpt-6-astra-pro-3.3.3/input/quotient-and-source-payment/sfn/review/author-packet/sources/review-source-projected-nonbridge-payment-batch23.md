# Independent review: source-projected nonbridge payment

Ising 3.3.4, audit_response, 2026-10-08 UTC. Scratch-only nonauthor review of audit_scale's frozen P1–P33 manuscript. The reviewer did not derive this extension, supply its formulas, or edit the author manuscript. Earlier work on MR/AR and earlier review of SRB do not make the present P extension an author contribution. This review does not modify a repository file, peer unit, frozen manuscript, or publication record.

**Verdict: PASS within the stated scope.** The exact joint target projection, both canonical source branches, effective-anchor covariance payment, original-law cancellation, entropy-continuity estimate, and extended-valued remaining-functional decomposition are correct. No mathematical revision is requested. In particular, this is a partial payment and a precise location of the still-unpaid information. It proves neither positive capture by the paid sector nor a uniform upper bound on the remaining functional. The finite cycle is a genuine local finite-Ising mechanism; it is not an averaged critical construction.

## 1. Frozen identities and actual reading

The author manuscript is:

- Absolute path: /workspace/scratch/8e5a123ef71e/next-batch-source-projected-nonbridge-payment.md
- Size: 25,340 bytes; 425 LF; no CR.
- Git blob: cfec67389d8d896345837722f4c12851c8750f0d.
- SHA256: 6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9.
- Actual review scope: the complete current frozen text, every section 1–12, formulas P1–P33, source/development statement and all limitation paragraphs.

The following upstream files are under /workspace/scratch/8e5a123ef71e/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/.

| File | Exact identity | Fresh reading for this review |
| --- | --- | --- |
| work/stopped-nonbridge-information-batch22.md | 26,982 bytes; blob 9c0e770c037ee8761b78518038f82f69f725e84b; SHA256 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8 | Complete N-v2 manuscript, sections 1–9, N1–N19 and all scope paragraphs. These are the adopted v2 bytes, also identified by P's scratch input record. |
| work/review-stopped-nonbridge-information-batch22.md | 17,757 bytes; blob 3b137dfc89c7c1022a6b9f404083667d23b4bc3b; SHA256 bf6d0bbd23cc7c97d728a31da7611a705de073e0060a4dbd070ce50fdde4fc19 | Complete existing root review, 233 lines. This is read as upstream evidence, not counted as a new review by its author or by this reviewer. |
| work/source-ratio-budget-batch20.md | 29,229 bytes; blob be0db6d13c9b29e838c6ff83a3b2705187bcb5b6; SHA256 10b176a4038dd0bd489ce5354674aa338b29e440bf2b864a51200257d5f77523 | Fresh lines 1–205: complete sections 1–3, then section 4's original NS definitions and variance-loss account through the start of the next displayed material. The fresh reading includes two-terminal source projection, gluing, normalization, feasibility, and the original law. It is not a fresh full reading of every later SRB result. |

The reviewer previously conducted an independent complete SRB review in batch20; that historical work is not relabelled as a second independent proof review here. The present N-v2 and its complete review were read directly, but the historical N-v1-to-v2 diff was not freshly audited. HR, KS, PR and SL ancestor bodies and their entire primary-source chains were not freshly reread for this review. Their adopted results, including the stopped-law construction, fixed-source critical passage and H-family scope, remain the explicitly recorded upstream input. No claim is made to have freshly reviewed all repository files.

No mathematical program, parameter scan, old checker, or simulation was run. All calculations below were independently reconstructed analytically. File reads, hashes and line counts are identity checks only.

## 2. Actual nonbridge correlations and the indispensable joint condition

At a feasible actual prefix, deleting a nonbridge e=uv preserves the connected components. Feasibility of S and S△uv therefore gives a=g_D(S)>0 and b=g_D(S△uv)>0. Finite positive couplings give 0<γ=G_D(u,v)<1. GKS, applied once to σ_S and σ_uσ_v and once to σ_(S△uv) and σ_uσ_v, yields
\[
 a\gamma\le b,\qquad b\gamma\le a.
\]
Thus P2 is correct. Every nonzero target in e's component is feasible after the same deletion. A target lying in another component changes only its independent factor; it has q=p and zero one-step cost. A target with endpoints in different components is infeasible. A diagonal target changes no sources and also has zero cost.

The first-current parity kernel follows by separating even and odd edge occupation, giving exactly p=tb/(a+tb), q=t b_xy/(a_xy+t b_xy), and r_H=(a_xy+t b_xy)/(a+tb). The second current's conditional parity law is common to the two N experiments. Hence its extra conditional KL is zero. No spin finite-energy bound is substituted for these current-source ratios.

The two-endpoint conditional expectation of an even spin product has the form A+Bσ_uσ_v. Solving its ordinary and uv moments gives P5. The same two GKS inequalities prove A,B≥0; a>0 excludes A=B=0. Sources in other components contribute their ordinary even correlation factors. This argument does not treat σ_S times a Gibbs measure as a positive probability measure.

The reviewer specifically checked that P5 by itself does not prove either mixed target identity. Under the stronger condition
\[
 E_D(\sigma_S\mid\sigma_T)=A+B\sigma_u\sigma_v,
 \qquad \{u,v,x,y\}\subset T,
\]
testing against σ_xσ_y and σ_uσ_vσ_xσ_y gives the two identities P7. The edge tilt from D to H is measurable in σ_T, so the same conditional expectation remains valid under H. A source projection only onto u,v is not sufficient when the target also enters an eliminated branch.

The SRB structural sufficient class is correctly restricted. Eliminated source-bearing pieces with boundary contained in {u,v}, together with retained endpoint source factors and total even parity, produce nonnegative coefficients in the even character basis. Their unmarked branch marginal and its effective interactions remain in the actual spin law. For a target sector, target labels must be retained in the certificate; the manuscript explicitly excludes an automatic extension to target labels inside a discarded branch. More generally, using P7 itself as a predictable algebraic test is valid and requires no stronger structural assertion.

## 3. Canonical A/B branches and all boundaries

If A>B, write κ=B/A. Then
\[
 R=\frac{\gamma+\kappa}{1+\kappa\gamma}<1,\qquad
 \zeta=R.
\]
Adding a uv ferromagnetic coupling of tangent κ to D yields exactly this anchor. The source factor A(1+κσ_uσ_v) makes P3 the vacuum-to-xy comparison on the enhanced graph. Both its first-current parity probabilities and its source ratio are the enhanced ordinary quantities. This is an identity of correlations and partition ratios, not a modification of the actual exploration.

If B>A, write κ=A/B. Now R>1 and
\[
 \zeta=R^{-1}=\frac{\gamma+\kappa}{1+\kappa\gamma}.
\]
The factor Bσ_uσ_v(1+κσ_uσ_v) gives the uv-source-to-(uv△xy) comparison on that enhanced graph. The same original p is retained. The signed factor σ_uσ_v is used in a correlation ratio; it is not called a positive Gibbs density.

If B=0, κ=0 gives the pure vacuum branch. If A=0, κ=0 gives the pure uv-source branch. Both are allowed since A,B are not both zero. If A=B>0, then a=b and, on P7, a_xy=b_xy, so p=q=t/(1+t) and I_xy=0. The direct zero-cost argument avoids an infinite-coupling limit. Canonical comparison numerators later in the paper have this same zero-cost boundary even when actual target factorization fails.

Since R∈[γ,γ^-1], ζ=min(R,R^-1) lies in [γ,1]. The condition ζ≥η is precisely η≤R≤η^-1. It is a condition on the actual source odds and can hold with an arbitrarily weak vacuum anchor.

## 4. The deletion-drop factor and uv-source payment

The ordinary single-edge formula is
\[
 \Delta_{xy}=\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
\]
For the added same-endpoint coupling κ,
\[
 g^+=\frac{g+\kappa h}{1+\kappa\gamma},\quad
 h^+=\frac{h+\kappa g}{1+\kappa\gamma},\quad
 \zeta=\frac{\gamma+\kappa}{1+\kappa\gamma}.
\]
Direct subtraction gives
\[
 h^+-\zeta g^+
 =\frac{(1-\kappa^2)(h-\gamma g)}
        {(1+\kappa\gamma)^2}.
\]
Consequently the multiplier in P12 is
\[
 F=\frac{(1-\kappa^2)(1+t\gamma)}
 {(1+\kappa\gamma)[1+t\gamma+\kappa(\gamma+t)]}.
\]
Every denominator is positive, and F∈[0,1]. This is an undivided equality of drops, so it also covers h=γg. The proof uses an additional coupling on the very endpoints of the queried edge. It does not imply general monotonicity of thermal response under changes elsewhere.

The vacuum branch is N's already paid comparison with anchor ζ. The new uv-source branch was reconstructed directly. With temporary anchor z and ordinary pair/four-point functions g,h,
\[
 p_*=\frac t{z+t},\quad q_*=\frac{tg}{h+tg},
 \quad r_*=\frac{h+tg}{z+t}.
\]
GKS gives zg≤h≤g/z. Thus q_*≤p_* and
\[
 0\le\operatorname{logit}p_*-\operatorname{logit}q_*
 =\log\frac h{zg}\le2\log(1/z).
\]
The multiplication by r_* is essential:
\[
 r_*(p_*-q_*)=\frac{t(h-zg)}{(z+t)^2}
 =\frac{1+tz}{(z+t)^2}\Delta^+_{xy}.
\]
The Bernoulli symmetrized-divergence formula and nonnegativity of the reverse divergence yield P16. The multiplier (1+tz)/(z+t)^2 decreases because its derivative has the sign of t²−2−tz<0. It is at most t^-2. This is a factor depending on the physical edge coupling, not an inverse target correlation. Combining with F≤1 proves P17 for both branches and their boundaries.

In particular S=uv has A=0,B=1 and P7 for every target. It is a genuine charged-source class not covered by a requirement that the entire original residual source be empty.

## 5. Original P/Q cancellation and what is actually annealed

The law adoption was checked against complete N-v2. Under P, the original pair ab and record use the original NS law μ, while xy is an independent indexing pair with prior w_xw_yG_G(x,y)/V. Under Q the marks use the normalized four-source law χ4/c and the first current starts with boundary ab△xy, while the second remains sourceless. The nominal policy is the same. The shared record stops before revealing the first target-separating edge answer, or at the nominal stop. N's prefix density is
\[
 Z_k=\frac{r_k^{xy}}{c\,G_G(x,y)},\qquad c=3-2\delta.
\]

The per-step KL is computed under Q conditional on the common known prefix. Multiplication by the independent target prior cancels the initial target correlation:
\[
 \frac{w_xw_yG_G(x,y)}V Z_k\,\mathfrak d_k
 =\frac{w_xw_y}{cV}I_{xy,k}.
\]
This cancels the undeleted initial correlation, not the remaining source ratio. The latter is still exactly present in I_xy.

At a nonbridge query a target now connected cannot have separated earlier, because edges have only been removed. Thus the surviving target condition in the stopped experiment agrees with the currently feasible target condition on the μ record. Other-component feasible targets have zero KL; infeasible targets contribute nothing. This verifies the equality P18 with its stopping indices and normalization. The target sector is predictable, may use the known source and graph and the target labels, and cannot inspect the imminent answer.

The effective anchor ζ_k does not depend on xy, which is needed when summing the pairwise bound. After P17, the right-hand nonnegative ordinary drop sum may be enlarged to every target. One cannot enlarge the left-hand paid sector without its hypotheses. The pathwise ordinary-variance telescope then gives
\[
 E_Q\sum_{\text{paid}}\mathfrak d_k
 \le \frac{2\log(1/\eta)}{ct^2}
 E_\mu\sum_{k<\tau}\frac{\Delta_k}V
 =\frac{2\log(1/\eta)}{ct^2}l
 \le\frac{2\log(1/\eta)}{ct^2}\delta.
\]
Here l is the original variance loss, not the first-cut mass d_cut. Nothing changes either the original physical marks or the current law.

The component-local vacuum extension is correct: if S has no source in e's component, external correlation factors cancel, B=0 and every target with nonzero cost satisfies P7. The claimed conditional sector theorem needs no H-family regularity. It holds at each fixed source for which the inherited critical construction applies. It supplies no lower probability, response mass, or macroscopic frequency for that sector.

No terminal-event conditioning is smuggled into the one-step entropy. Restricting a nonnegative paid total by an event only decreases it; the restricted quantity is not renamed conditional KL under the terminal event. This agrees with the explicit warning in N12.

## 6. The finite-cycle illustration

For the cycle of length 2m, deleting e=uv leaves a path of length 2m−1. With z at distance m−1 from u and S=u△z,
\[
 \gamma=t^{2m-1},\quad a=t^{m-1},\quad b=t^m,
 \quad R=\zeta=t.
\]
For target uv, a_uv=b and b_uv=a. Substitution gives exactly
\[
 p=\frac{t^2}{1+t^2},\quad q=\frac12,\quad
 r_H^{uv}=\frac{2t}{1+t^2}.
\]
For 0<t<1, q≠p and r_H>0, so the KL cost is strictly positive. Because the target is the endpoint pair, the ordinary two-endpoint projection is already a joint certificate for it.

Strictly positive source weights make both physical pair u,z and indexing target u,v have positive prior mass. A legal finite NS ordering can choose u and then e first. Thus this can be an initial actual nonbridge query of the stated finite pair-Ising model. It is not merely an algebraic unattainable state. Nevertheless the even cycle is not the original connected free cubic box. Its embedding as a lattice subgraph gives no frequency statement in the critical cubic experiment. The manuscript makes exactly this distinction.

## 7. Canonical comparator and the actual source-factorization error

For arbitrary feasible S, the canonical A,B still exist. Define a0_xy=Ag+Bh and b0_xy=Ah+Bg even when these are not the actual mixed moments. They obey the same endpoint normalization because a=A+Bγ and b=Aγ+B. Thus z0 in P22 has the same original Bernoulli reference p as z, and it represents the vacuum or uv-source comparison just verified. Its cost I0 is paid on ζ≥η, without asserting that it is the actual source-shift kernel.

The function
\[
 \Phi_p(z)=\sum_i z_i\log\frac{z_i}{p_i|z|}
\]
is a nonnegative convex homogeneous function on the nonnegative cone. It equals |z| times a binary relative entropy. Therefore P23 recovers I and I0, including zero-vector conventions. The positive excess [I−I0]_+ is the smallest nonnegative pairwise additive correction to the particular canonical comparison. Its sum R_k is not declared to be any already-paid variance.

The residual E_xy is the mixed moment of σ_S−E(σ_S|σ_u,σ_v) against σ_xσ_y. F_xy is the analogous mixed moment against σ_uσ_vσ_xσ_y. Their endpoint moments vanish, but arbitrary target moments need not. Dividing their weighted absolute values by the original denominator gives exactly ||z−z0||_1. This identifies the gap in an unjustified replacement of the two-endpoint projection by a target-joint projection.

## 8. Entropy continuity, summation and the ordinary ceiling

On ζ≥η, R∈[η,η^-1]. Hence
\[
 p\ge\frac{t\eta}{1+t\eta},\qquad
 1-p\ge\frac{\eta}{\eta+t}\ge\frac{t\eta}{1+t\eta},
\]
where the last inequality uses t≤1. Thus P26 has the correct common lower bound.

For independent reconstruction of P27, let c be the coordinatewise minimum of z,z0, and write z=c+a', z0=c+b'. Put s_a=|a'|, s_b=|b'|, s0=|z0|, e=s_a+s_b. Convex homogeneity gives
\[
 \Phi_p(c+a')\le\Phi_p(c)+\Phi_p(a')
 \le\Phi_p(c)+s_a L_\eta.
\]
The entropy mixing gap is at most the entropy of the mixing label, so
\[
 \Phi_p(c+b')\ge\Phi_p(c)+\Phi_p(b')
 -s0H(s_b/s0)
 \ge\Phi_p(c)-s0H(s_b/s0).
\]
Subtracting proves the intermediate bound s_aL_eta+s0H(s_b/s0). The elementary inequality
\[
 s0H(s_b/s0)\le s_b[1+\log(1+s0/s_b)]
\]
and monotonicity of x log(1+s0/x) yield P27, since s_b≤e. At e=0 the vectors coincide and the difference is zero. If s0=0, the logarithmic part vanishes and the estimate still holds. All other zero-coordinate cases follow by continuity; no unmentioned positivity of each vector coordinate is required.

For the target sum, the map (e,s)↦e log(1+s/e) is concave and homogeneous. Applying its perspective inequality with the nonnegative weights w_xw_y gives P28. Terms with e=0 contribute zero to the true sum; allowing their comparator mass into M only enlarges the upper bound. At fixed prefix all target sums are finite, since the source is summable and the fixed positive denominator gives a common finite ratio bound. The same inequality follows for a countable target set by finite truncation and nonnegative limits.

The ceiling P29 also checks directly. On H let G=G_H(u,v)≥t. GKS applied to σ_(uv△xy) and σ_uv implies g_H(uv△xy)≤G_H(x,y)/G. Therefore
\[
 |z0_{xy}|
 \le G_H(x,y)\frac{A+B/G}{A+BG}
 \le\frac{G_H(x,y)}{G^2}
 \le t^{-2}G_H(x,y).
\]
The middle inequality is equivalent to A G²≤A and is valid for A,B≥0. Summing over the queried component gives M_k≤t^-2 V_H≤t^-2 V. This ceiling controls the logarithmic mass scale. It does not control the time sum of E_k, which retains actual residual-source denominators.

## 9. The exact remaining functional and extended expectations

The all-target version of the same prior cancellation gives P30. On the weak-effective-anchor sector, U_eta includes the entire actual cost. On the balanced-effective-anchor sector it includes the positive excess above the canonical comparator. For each pair, 0≤[I−I0]_+≤I because I0≥0. Hence 0≤U_eta≤I_total. Conversely, I≤I0+[I−I0]_+, and the comparator is paid by the original ordinary drop at every strong-anchor prefix. This yields
\[
 \mathcal I\le\mathcal U_\eta+
 \frac{2\log(1/\eta)}{ct^2}l.
\]
The argument uses inequalities between nonnegative extended expectations, not subtraction of two infinite quantities. If U_eta is infinite, the upper inequality is an extended-valued statement and the later lower requirement is automatic. If U_eta is finite, the paid term is finite, so I_total is finite and the ordinary finite subtraction is permitted. This establishes P32 without an unproved integrability assumption.

For P33 the H-family qualifier is essential. N10 gives, only under its recorded initial likelihood-moment assumptions and 0<δ<1,
\[
 \mathcal I\ge\frac mc\log(1/\delta)-C,
 \qquad m=2-2\delta+l,\quad c=3-2\delta.
\]
Combining with P32 and l≤δ proves the displayed lower requirement on U_eta. For fixed eta, a hypothetical δ→0 sequence inside that same H family has m/c→2/3. Thus U_eta must diverge along it. This is a necessary cost, not a uniform upper bound. A future upper bound on U_eta could exclude that sequence only within the stated family; no unproved intersection of H with every Gaussianizing sequence or all-real-scale transfer has been added.

## 10. Fixed-source limits and final research boundary

The finite algebra only uses the actual remaining graph, finitely supported residual current source, and the actual local correlation ratios. At a fixed summable Gaussian source, fixed-prefix target sums are finite. All KL-weighted time and target sums used in the payment are nonnegative. The inherited fixed-prefix critical passage, Tonelli, and the original variance-drop telescope therefore suffice; no finite expected query lifetime is used.

A finite eliminated branch certificate for the joint projection can be checked in finite free boxes and passed along the inherited fixed-prefix limit. Alternatively P7 is directly an identity of the actual limiting correlations. This avoids claiming a new general interchange of infinite conditional Gibbs disintegration with thermodynamic limits.

The independently checked gain is a source-active extension of the previously source-free payment, with both possible nonnegative endpoint coefficients retained, together with a quantitative comparison error and an explicit remaining original-law functional. The retained open issue is an averaged bound on the extreme-source-odds part and the nonfactorization excess. Neither a local cycle, endpoint projection alone, nor a bound on the comparator mass supplies that averaged estimate.

Accordingly this review approves the mathematical P1–P33 statements and their stated adoption scope. It does not certify a positive critical non-Gaussian amplitude, a fixed-power all-real-mesh scaling limit, uniqueness of that limit, or full Möbius conformal covariance. No author's frozen bytes or repository files were changed in producing the review.
