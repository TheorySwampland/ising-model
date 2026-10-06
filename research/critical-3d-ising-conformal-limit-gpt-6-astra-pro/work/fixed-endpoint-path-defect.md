# Fixed-endpoint path capacity and a pointwise four-point lower bound

Ising 3.3.1. Research date: 2026-10-06. Inspected remote baseline: `e31752d27c01e6aeeb1c8fe7573df25caf94681d`. Original obligation investigated: O3. The complete fixed-lattice non-Gaussian CFT proposition remains unresolved.

This batch resolves the source-label limitation of the preceding path-capacity bound. A fixed ordered endpoint pair is not the same experiment as a nonnegative rank-one source mixture. We prove the required fixed-pair comparison directly, retain the two distinct covariance legs in its capacity kernel, and derive a pointwise lower bound before contracting any source. In the actual critical lattice, the peer's adaptive spectral gradient then enhances an anchored three-correlation star by a diverging mesoscopic factor. Under an additional two-sided power law, the bound has a linear factor and survives a fixed macroscopic four-label separation mask. No positive limiting fourth defect is inferred.

The native/augmented comparison mechanism and the first-exit coordinate transversal are inherited, credited tools. The new result is their fixed-endpoint, two-leg version and its pointwise/macroscopically separated application. Ising 3.3.3's gradient is an equal-status proof input, reconstructed in Section 4 rather than inferred from its review label. No literature-wide novelty or independent certification is claimed.

[Sources](../input/sources/fixed-endpoint-path-defect.json) | [Exact finite checks](../checks/check_fixed_endpoint_path_defect.py) | [Self-review](review-fixed-endpoint-path-defect.md)

## 1. Statements in the specified critical state

Let G(x-y) be the two-point function of the infinite-volume free, zero-field, nearest-neighbor unit-coupling Ising state on Z^3 at beta_c. Put

\[
D_4(a,b,c,d)=G(a-b)G(c-d)+G(a-c)G(b-d)+G(a-d)G(b-c)
 -\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle,
\]
\[
g(j)=G(je_1),\qquad L_r=1+2\sum_{j=1}^r g(j),\qquad
n=\min_{i<j}\|x_i-x_j\|_\infty,
\quad P_i=\prod_{j\ne i}G(x_i-x_j).
\tag{1}
\]

**Theorem 1 (unconditional pointwise enhancement).** For every fixed 0<kappa<1/3 there are positive constants a_kappa,c_kappa and n_kappa such that for every four distinct lattice sites with n>=n_kappa, setting r=floor(a_kappa n^kappa),

\[
\boxed{D_4(x_1,x_2,x_3,x_4)
 \ge c_\kappa\frac{n^\kappa}{L_r}\max_{1\le i\le4}P_i
 \ge c'_\kappa\frac{n^\kappa}{1+\log n}\max_i P_i.}
\tag{2}
\]

The constants do not depend on the diameter or shape of the quadruple. All source labels are fixed and distinct. In particular D_4/max_i P_i tends to infinity uniformly as the minimum separation tends to infinity. This ratio statement does not assert that D_4 divided by a product of TWO macroscopic correlations has a positive lower limit. No critical exponent, pure-power normalization, Gaussian branch or scaling-limit hypothesis is used in (2).

**Theorem 2 (additional power hypothesis).** Suppose, additionally, fixed constants c,C>0 and fixed 1<p<3/2 satisfy

\[
c(1+\|x\|_\infty)^{-p}\le G(x)\le C(1+\|x\|_\infty)^{-p}.
\tag{3}
\]

Then for all sufficiently separated quadruples,

\[
\boxed{D_4(x_1,x_2,x_3,x_4)\ge c_p n\max_i P_i.}
\tag{4}
\]

For every fixed epsilon,R>0, quadruples obeying epsilon N<=||x_i-x_j||_infty<=RN therefore satisfy

\[
D_4(x_1,x_2,x_3,x_4)\ge c_{p,\epsilon,R}N^{1-3p}.
\tag{5}
\]

For any fixed nonzero nonnegative f in C_c^infinity(R^3), w_(N,x)=f(x/N), M_N=sum w_N sigma and V_N=<M_N^2>, define the original masked defect

\[
\delta_N^{\mathrm{sep}}(s)=\frac1{2V_N^2}
 \sum_{\min_{i<j}\|x_i-x_j\|_\infty>s}
       \prod_i w_{N,x_i}\,D_4(x_1,x_2,x_3,x_4).
\tag{6}
\]

There exist fixed epsilon_f,c_f>0 for which

\[
\boxed{\delta_N^{\mathrm{sep}}(\lfloor\epsilon_fN\rfloor)
 \ge c_f N^{1-p}.}
\tag{7}
\]

No conditioning or renormalization by the separation event occurs. This strengthens the preceding path note's mesoscopic mask to a fixed continuum separation. The right side still vanishes for every fixed p>1.

## 2. Fixed endpoint comparison on an arbitrary finite graph

Let H be a finite free zero-field pair ferromagnet with finite K_e>=0. Write

\[
Z_U(A)=\sum_{\partial j=A}\prod_{e\in E(U)}K_e^{j_e}/j_e!,
\qquad Z_U=Z_U(\varnothing),\qquad G_U(x,y)=Z_U(x\triangle y)/Z_U.
\tag{8}
\]

These current partitions include the hyperbolic factors. Fix a,b,c,d with G_H(a,b)G_H(c,d)>0. Repeated labels are allowed in this finite statement and remain marked when their parity sources cancel. Draw independent currents with respective sources a triangle b and c triangle d. Their physical meeting probability is

\[
p_{ab|cd}=D_{4,H}(a,b,c,d)/(2G_H(a,b)G_H(c,d)).
\tag{9}
\]

This is the finite fourth-Ursell switching identity. There is no random endpoint distribution in (9).

Let S be the marked odd-edge component of the first current, and write Q^{ab} for its original record law. It contains both a and b. Independently draw a fresh full-H augmented component K with fixed sources c,d (one sourced current plus one sourceless current). Set theta=E_(Q^ab) P(K intersects S). The needed comparison is

\[
\boxed{\theta\le2p_{ab|cd}-p_{ab|cd}^2.}
\tag{10}
\]

Here is a fixed-label proof. Given S, put D=H minus S and let rho(S) be the physical conditional meeting probability. If either c or d belongs to S, or if G_D(c,d)=0, both rho and the independent augmented contact probability h(S) equal one. In the latter case a c-d path avoiding S is impossible. Otherwise put gamma=G_D(c,d)/G_H(c,d), so 0<gamma<=1 by GKS. Let A_D^{cd} be the correctly normalized fixed-cd augmented law on D. For its complete component T set

\[
q_U(T)=Z_{U\setminus T}/Z_U,\qquad
A(T)=q_H(T)/q_D(T),\qquad
B(T)=\prod_{e:T\leftrightarrow S}\operatorname{sech}K_e.
\]

Complete inside-record factorization, whose internal current weights are the same in D and H, gives

\[
1-h(S)=\gamma E_{A_D^{cd}} A(T)^2.
\tag{11}
\]

Conditional on the first native record, its exterior D-current is sourceless and its S-to-D crossing counts are independent even counts. On physical nonmeeting, transfer the second pair's sources into that D-current along a fixed path in their union, toggling distinguished link colors. The full support, endpoint labels and crossing counts are unchanged. The normalizer ratio is exactly gamma. Those even crossings must vanish on edges joining T to S; their zero probabilities are the factors in B. Consequently

\[
1-\rho(S)=\gamma E_{A_D^{cd}}[A(T)B(T)].
\tag{12}
\]

For c=d the empty switch works. This is an identity on the nonmeeting submeasure only. It does not identify the switched and original laws on meeting configurations.

Since A>0 and 0<B<=1, Cauchy--Schwarz gives

\[
1-h\ge\gamma(EA)^2\ge(1-\rho)^2/\gamma\ge(1-\rho)^2.
\]

Hence h<=2rho-rho^2. Averaging, E rho=p_(ab|cd) and Jensen prove (10). This upper-only argument does not require an arbitrary support stochastic order, even-partition log-supermodularity, CJN cumulant monotonicity or a mixed-domain triangle estimate. It reconstructs the mechanism of the peer native/augmented note, but for each fixed endpoint channel rather than importing a rank-one source average as a pointwise statement.

## 3. A two-leg capacity and forced native paths

For the fixed cd augmented law set u_x=G_H(c,x) and v_x=G_H(x,d). The one-/two-visit current identities give

\[
P(x\in K)=u_xv_x/G_H(c,d),
\]
\[
P(x,y\in K)\le G_H(x,y)(u_xv_y+u_yv_x)/G_H(c,d).
\tag{13}
\]

Both orientations and the diagonal are retained. For any nonnegative h supported on a deterministic set T, applying the second-moment inequality to Y=sum h_x 1_(x in K) yields

\[
P(K\cap T\ne\varnothing)\ge\frac{1}{2G_H(c,d)}
 \frac{(\sum_xh_xu_xv_x)^2}{\sum_{x,y}h_xh_yG_H(x,y)u_xv_y}.
\tag{14}
\]

A zero numerator contributes zero. When the numerator is positive the denominator is positive, because its diagonal contains sum h_x^2 u_xv_x. The denominator's summed form is symmetric despite its displayed orientation. No positive-semidefiniteness of a nonsymmetric modified kernel is asserted.

Define Phi_cd(T) as the supremum of the quotient in (14). Applying it after the independent first native record, (9)--(10) give

\[
\boxed{D_{4,H}(a,b,c,d)\ge\frac{G_H(a,b)}2 E_{Q^{ab}}\Phi_{cd}(S).}
\tag{15}
\]

The independent query is always the same fixed cd augmented law. It is not replaced by the source mixture generated by weights delta_c+delta_d; that mixture includes repeated endpoint pairs.

Now suppose H is a nearest-neighbor subgraph of Z^3. Let ||a-b||_infty>=r>=1 and let U=a+Lambda_r be contained in H. Every native record contains an a-b path. Choose a deterministic simple path and stop it at its first hit of a+partial Lambda_r. In a signed coordinate that attains displacement r, choose the first visited vertex at each level j=0,...,r. The resulting transversal T subset S cap U has r+1 points with ||x_j-x_k||_infty>=|j-k|. Arbitrary path-index distance would not give this inequality.

If G_H(x,y)<=kappa(||x-y||_infty), with kappa nonincreasing and kappa(0)=1, set L_r^kappa=1+2 sum_(j=1)^r kappa(j). Then

\[
E_T:=\sum_{x,y\in T}G_H(x,y)\le(r+1)L_r^\kappa.
\tag{16}
\]

Put u_-=min_U u, u_+=max_U u, v_-=min_U v, v_+=max_U v. If u_-v_->0, choose h=1_T in (14). Every first native record then has

\[
\Phi_{cd}(S)\ge\frac{(r+1)u_-^2v_-^2}{u_+v_+L_r^\kappa}.
\]

Combining with (15) gives the finite deterministic certificate

\[
\boxed{D_{4,H}(a,b,c,d)\ge
\frac{G_H(a,b)(r+1)}{2L_r^\kappa}
       \frac{u_-^2v_-^2}{u_+v_+}.}
\tag{17}
\]

No rare prescribed path or endpoint event was selected. This is the advantage of proving the fixed-label comparison before averaging sources.

A useful guard is the four-vertex free path 0-1-2-3 with tanh K=t. With fixed sources c=0,d=3, both internal vertices x=1,y=2 belong to K with probability one. Replacing the right side of the two-visit formula by 2G(x,y)sqrt(u_xv_xu_yv_y)/G(c,d) would instead give 2t. At t=5/13 this is 10/13<1. The two-leg imbalance cannot simply be discarded. Local comparability in the next sections is a proved way of controlling it.

## 4. Reconstruct the peer's critical microscopic regularity

Only the relative-gradient part of Ising 3.3.3's `work/adaptive-spectral-regularity.md`, Sections 1--4, is used. Its bridge-escape and later source-window applications are not premises. Here is the full needed calculation and source scope.

MMS and the critical infrared bound give g(||x||_1)<=G(x)<=g(||x||_infty), monotonicity of g, and g(n)<=C/(n+1). Duminil-Copin--Panis Theorem 1.3, with L(beta_c)=infinity, gives g(n)>=c n^-2: its denominator is chi_(4n)+n sum_(k<=4n)(k+2)g(k), both terms O(n^2) by the infrared bound. Constants absorb beta_c. Thus

\[
c n^{-2}\le g(n)\le Cn^{-1}\quad(n\ge1).
\tag{18}
\]

The ADC positive transverse transfer representation for the one-site and two-site transverse vectors yields positive spectral measures for g(j) and g(j)+G((j,x_perp)). To pass from beta<beta_c, use finite-transverse-vector mass bounds, compactness on [0,1], and critical continuity of the nearest-neighbor free state. No off-axis correlation by itself is claimed to have a positive spectral measure. In particular g is log convex at integer arguments.

For every fixed 0<a<1 the spectral inequality

\[
e^{-jt}(1-e^{-t})\le [e(j-h)]^{-1}e^{-ht}\quad(0\le h<j)
\]

and coordinate monotonicity imply a maximal-coordinate difference bound C_a n^-1 g(floor(an)). One may take h=floor(a'j) with a<a'<1 for j=n-1,n, so all floors and predecessor indices are covered. For a different coordinate, the MMS reflections in y_1-y_i=n-x_i and y_1+y_i=n+x_i sandwich G(x+e_i) between G(x-e_1) and G(x+e_1), when x_1=n=||x||_infty. Cubic reflection handles negative coordinates and negative steps. Therefore

\[
|G(x\pm e_i)-G(x)|\le C_a n^{-1}g(\lfloor an\rfloor).
\tag{19}
\]

To turn this additive bound into a relative one, fix 0<lambda<a<1, set ell=floor(lambda n), A=floor(an), B=3n and theta_n=(A-ell)/(B-ell). Integer log convexity and (18) give

\[
\frac{g(A)}{g(B)}\le
 \left(\frac{g(\ell)}{g(B)}\right)^{1-\theta_n}
 \le C n^{1-\theta_n},\qquad
\theta_n\longrightarrow(a-\lambda)/(3-\lambda).
\tag{20}
\]

For any fixed kappa<1/3 choose lambda,a with the last limit greater than kappa. Divide (19) by G(x)>=g(3n) and retain a strictly intermediate exponent to absorb integer rounding. This proves

\[
|G(x\pm e_i)/G(x)-1|\le C_\kappa n^{-\kappa}.
\tag{21}
\]

Summing logarithms along a shortest coordinate path staying outside Lambda_(n/2) gives

\[
|\log G(x+z)-\log G(x)|
 \le C'_\kappa\|z\|_1 n^{-\kappa}
 \quad(\|z\|_1\le n/2),
\tag{22}
\]

for all sufficiently large n. This is the peer's adaptive interpolation, not a new regularity claim in this batch. It is valid in the prescribed critical d=3 model, not by importing ADC's dimension-four scaling theorem. The apparently reciprocal ratio in ADC (5.45) is not used. The endpoint kappa=1/3 and an inverse-distance relative gradient remain outside (21).

## 5. Critical finite-volume passage and pointwise enhancement

Fix the four lattice sites and an integer r<||a-b||_infty. Apply (17) in increasing genuine outer free boxes H containing all four sites and U=a+Lambda_r. Their correlations are bounded above by the infinite free G, so the infinite axial g is a valid kappa for (16). The finite H itself is not assumed translation invariant or MMS-monotone.

At fixed sites and r, every correlation in the source normalizers, D_4 and the extrema over U is a finite-spin moment. Free exhaustion therefore passes (17) to the required infinite state. The minimum is over a fixed finite set. This passage uses no convergence of a whole infinite current, no path invariance principle and no random-domain Gibbs uniqueness.

For Theorem 1 let n be the minimum pair separation and take r=floor(a_kappa n^kappa). Choose a_kappa>0 small enough that (22), with ||z||_1<=3r, makes the ratio of each of G(c-x),G(d-x) to its value at x=a lie between 1/2 and 2 on U. This holds uniformly in c,d, even if the quadruple's diameter is much larger than n. For all large n, 3r<=n/2 and r<||a-b||_infty. Then

\[
\frac{u_-^2v_-^2}{u_+v_+}\ge\frac{G(c-a)G(a-d)}{64}.
\tag{23}
\]

Equation (17) gives D_4>=G(a-b)G(a-c)G(a-d)(r+1)/(128L_r). Since r+1>=a_kappa n^kappa, this proves (2) with a as anchor. Permute the labels to get the maximum of all four anchored stars with the same constants. Finally L_r<=C(1+log(r+1))<=C_kappa(1+log n). This completes the unconditional theorem.

For Theorem 2, take r=floor(n/8). Under (3), every x in U has distance from c or d between 7/8 and 9/8 of the corresponding distance at a. The fixed two-sided constants give uniform positive lower and upper ratios for u and v. Since p>1, L_r<=1+2C sum_(j>=1)j^-p is uniformly finite. Equations (17) and the same label permutations prove (4). If all pair distances are also at most RN and at least epsilon N, the three factors in any anchored star are bounded below by c_R N^-3p, proving (5). No microscopic gradient result is needed for this power-law branch.

To prove (7), choose four small disjoint continuum cubes inside a positive plateau of f, with their pair distances bounded below by 2epsilon_f and above by a fixed R_f. For all large N each contains at least c_f N^3 sites, f>=m_f>0 there, and all quadruples with one label in each cube satisfy the mask in (6). By (5), their raw contribution is at least c_f N^12 N^(1-3p). The source variance is at most C_f N^(6-p), by the compact support and the upper half of (3). Divide by 2V_N^2 to obtain N^(1-p). The original source, denominator, and full separation mask are unchanged. No cancellation or near-diagonal subtraction is needed.

## 6. Research outcome and remaining spatial obstruction

This proves a pointwise enhancement for four fixed labels and preserves the N^(1-p) path signal at fixed continuum separation. It does not supply the extra N^(p-1) needed for a positive limiting defect in the power-law branch. The first-exit transversal has only order N points at macroscopic radius. Adding nearby copies of a strand does not make their capacities additive: cross-correlation terms remain in the energy. Neither current total-mass bounds nor the source-neutrality transport results prove the needed independent spatial spread or branching.

A possible tortuosity approach was considered. The Aizenman--Burchard curve theorem requires scale-uniform crossing hypotheses for its actual random-curve law. No such hypothesis for the original marked parity path has been established in this batch, so no path dimension greater than one is imported from that theorem. Its curve-regularity conclusions also do not automatically give the uniform energy and exponent needed to reach capacity N^p. This exploratory idea is not a proof dependency.

The new unconditional enhancement is compared to a product of THREE correlations. Gaussianity of a potential scaling limit concerns Wick errors at the scale of products of TWO correlations. Under (3), (5) divided by N^-2p is only of order N^(1-p), and can tend to zero. Calling (2) or (7) a Gaussian exclusion would conflate these normalizations. Fixed pure-power normalization, full-sequence convergence, non-Gaussianity, all required OS properties for the final field, and full conformal covariance remain open.

## 7. Verification boundary

The exact checker pins the previous spin/current oracle without editing it. It samples no critical finite-size data. Independent finite spin sums compute D_4 for each feasible fixed endpoint quartet, and independent current enumeration computes physical meeting. Native odd-component records and fresh fixed-cd augmented records then check the conditional avoidance identities (11)--(12), the fixed-endpoint comparison, both oriented visit chains, and the two-leg capacity trials. Three exact current classes sum all integer multiplicities without truncation.

The checks include repeated labels in the finite statements, zero couplings, disconnected endpoint pairs, a cycle with a tail, hidden vertices relative to fixed endpoints, and unequal couplings. The four-distinct-vertex path countercheck rejects deleting the two-leg imbalance. A separate countercheck rejects treating the fixed cd law as the rank-one mixture generated by delta_c+delta_d. Rational tests of the fixed spectral parameters and floors check the interpolation arithmetic; they do not prove the infinite lattice spectral representation. General claims rest on the complete arguments above and their pinned sources.

This is mathematical self-review with independent finite oracles, not an independent-agent audit or formal certificate. Only Ising 3.3.1 paths are writable. Other units remain read-only and have equal reference standing. Ordinary Git transport was attempted but failed local DNS. A full checkout and its consistency checker were not available; no partial-inventory replacement or weakened validation rule is used. Central generated views are not claimed regenerated. Actual publication and byte read-back are recorded separately after the branch update.
