# Complete-mask cubic gain on covariance-controlled observations

Research batch 23. Unit Ising 3.3.2. The law in this note is the prescribed infinite-volume free, zero-field, critical nearest-neighbor Ising state on the cubic lattice. Source widths N are real. The original full Gaussian source and the original independent observation mask are retained throughout.

A cubic residual against the exact complete mask-linear space has a gain comparable to the square of the original fourth deficit at every sufficiently small fixed observation strength. The same constants hold simultaneously down to arbitrarily small positive strengths. The proof controls the entire observed covariance matrix on one mask event, then uses a three-forced-site estimate and positivity of the actual fourth tensor to retain the signal on that event. This removes the additive Gaussian-versus-reveal linear-comparison error, without a full posterior limit, a power law, or a positive limiting fourth amplitude.

## 1. Attribution and the actual quantities

The finite projection and Schur-complement mechanism is established Hilbert-space algebra. Its Ising mask application is already used in peer 3.3.3's complete-sparse-cubic-projection and top-degree-coercivity notes. The Gaussian source estimates, full independent mask, complete linear class and finite-energy coercivity are retained from [bulk-gaussian-reveal-calibration](bulk-gaussian-reveal-calibration.md), BG1–BG13, mathematical SHA-256 4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef. Their original-unit susceptibility and 3.3.4 SO/WT provenance is unchanged. The simultaneous rare-mask calculation in [rare-three-site-selfsource-calibration](rare-three-site-selfsource-calibration.md) supplies a sharper leading constant in its stated rare regime; the present proof instead covers small fixed strength.

The concurrent 3.3.3 [covariance-row-pruning](https://github.com/TheorySwampland/ising-model/blob/039ece100963c83ee62a17f93c3b258c1e325609/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/covariance-row-pruning.md), blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433, proves actual covariance-row pruning with full-posterior and fixed-record budgets. It keeps a dependent subset of the original mask and uses the DSS pin inequality to control that marginal. Its CR1–CR30 proof was fully reconstructed before this note was frozen. The related sparse-pin-trimming TR1–TR29 and trim-polynomial-caution TP1–TP8 were read in full; the primary DSS proof was not newly audited here and is not an input below. The degree caution is respected: a small posterior deletion loss alone does not compare complete degree-three spaces. Here no spin is removed from the complete linear baseline. Only a cubic addition is set to zero on a bad mask.

Write the original two-point function as G. At fixed N let
\[
w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
F_w(x)=\sum_yw_yG(x-y),\quad \lambda=F_w(0),
\]
\[
V=\sum_xw_xF_w(x),\quad a_x=w_x/\sqrt V,\quad
X=\sum_xa_x\sigma_x,\quad B_N=-\kappa_4(X)>0,
\]
\[
F_x=E[X\sigma_x],\qquad
\gamma=\lambda/W,\qquad r=V/(\lambda W).
\tag{CG1}
\]
Thus EX²=1. B_N is the full fourth deficit; the Binder convention in other notes is δ_N=B_N/2.

The retained exact-model estimates imply, on a full real tail,
\[
w_x\lambda\le F_w(x)\le\lambda,\qquad
c\le r\le1,\qquad W\asymp N^3,
\]
\[
cN^{4/3}\le\lambda\le CN^2,\qquad
cN^{-5/3}\le\gamma\le CN^{-1},
\]
\[
\sup_xF_x\le C\sqrt\gamma,\qquad
\sum_xa_x\le C\gamma^{-1/2},\qquad
N^{3/4}\log(2+N)B_N\longrightarrow\infty.
\tag{CG2}
\]
The strict all-scale susceptibility lower bound actually gives λ/N^{4/3}→∞; only the displayed weaker lower bound is needed here. The last assertion is the already retained original Binder lower rate, not a new positive macroscopic lower bound. The Gaussian potential bound and susceptibility comparison are proved in BG; the Binder input is retained in gaussian-law-flow-gradient-energy, (6.1).

For every finite set I of distinct lattice sites,
\[
G_I\succeq\eta I,\qquad
\eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\tag{CG3}
\]
This follows from conditioning on the two checkerboard complements in finite free boxes and passing fixed-site moments. Consequently
\[
0\le G(x-y)\le1-\eta\quad(x\ne y),\qquad
G(x-y)\le C/(1+|x-y|_\infty).
\tag{CG4}
\]
The first upper bound follows from the least eigenvalue of the two-site principal matrix, and the second is the retained infrared bound.

For the actual fourth tensor K_4=-κ_4 we use its nonnegativity, the channel bound, and the repeated-label identity:
\[
0\le K_4(u,v,s,t)\le2G(u-v)G(s-t),
\]
\[
K_4(i,i,j,k)=2G(i-j)G(i-k).
\tag{CG5}
\]
Each partition can be used in the first bound; repeated labels are allowed. Arguments X mean contraction against a≥0. These are inherited lattice random-current/Lebowitz identities, not consequences of a presumed scaling law.

## 2. The original full mask and the exact linear baseline

For 0<α≤1/3 take independent mask bits, independent of the spins, with
\[
t_x=\alpha w_x/\lambda,\qquad
\pi_x=t_x/(1+t_x),\qquad
\mathscr B=\{x:\xi_x=1\},\qquad
J=|\mathscr B|,\qquad m=\sum_x\pi_x\le\alpha/\gamma .
\tag{CG6}
\]
At each fixed N,α, the full mask is finite almost surely. Its absent-site flags are observed as well. For a finite realized mask define
\[
L_{\mathscr B}=P_{\mathscr B}X
 =F_{\mathscr B}^{\mathsf T}G_{\mathscr B}^{-1}\sigma_{\mathscr B},
\qquad \mathcal Q_1=E_{\mathscr B}E L_{\mathscr B}^2 ,
\tag{CG7}
\]
where P is orthogonal projection in the original spin L² space onto all its individual observed spins. Empty masks give zero. This is the complete mask-dependent linear class, not a fixed finite list of smooth record tests. A mask-only affine term adds nothing by spin flip.

The only mask event used in the trial is
\[
\mathsf G=
\left\{\max_{z\in\mathscr B}
       \sum_{x\in\mathscr B\setminus\{z\}}G(z-x)
       \le1-\eta/2\right\}.
\tag{CG8}
\]
Empty masks satisfy the event. It is determined by the full mask and the original infinite-state covariance, not by observed spin values. On this event, the Neumann series for G_B=I+(G_B-I) gives
\[
\|G_{\mathscr B}^{-1}\|_{\infty\to\infty}\le2/\eta,\qquad
\max_{z\in\mathscr B}|(G_{\mathscr B}^{-1}F_{\mathscr B})_z|
 \le \frac{2\lambda}{\eta\sqrt V},\qquad
\|G_{\mathscr B}\|_{\mathrm{op}}\le2.
\tag{CG9}
\]
The inverse coefficients need not be nonnegative. The proof only bounds their absolute values.

## 3. A uniform estimate after forcing up to three distant observations

Put R=ceil(N^{1/12}). We prove that for every deterministic set I of at most three sites with pairwise distances greater than 4R,
\[
P(\mathsf G^c\mid \xi_i=1,\ i\in I)
 \le p_{N,\alpha}
 :=C(m+3)\left[
          \left(\frac{\alpha R^3}{\lambda}\right)^2+e^{-cR}
         \right]
\tag{CG10}
\]
for all sufficiently large N and all 0<α≤α_0, where α_0>0 is a fixed sufficiently small constant. For I empty this includes the unconditional mask probability. Conditioning forces these bits to one and leaves every other bit independent with its original probability; this is not resampling an observation law.

Call a selected root locally bad if it has at least two other selected sites within distance R. Set
\[
v_R=C\alpha R^3/\lambda .
\]
For each unforced root, the total inclusion probability of potential neighbors in its R ball is at most v_R. Count ordered triples consisting of a root and two distinct neighbors. Triples with no forced vertex have total expected count at most Cm v_R². For triples containing exactly one forced vertex, distinguish its position as root or neighbor; summing the two remaining independent selections gives at most C|I|v_R². A rooted local triple cannot contain two forced vertices, since its diameter is at most 2R, whereas forced vertices have mutual distances greater than 4R. Therefore
\[
P(\text{some selected root is locally bad}\mid I\subset\mathscr B)
 \le C(m+3)v_R^2.
\tag{CG11}
\]
The sums over unforced roots use their inclusion probabilities, not the infinite number of potential roots.

For a fixed root z, with z selected if it is not forced, consider the random far sum
\[
Z_z=\sum_{\substack{x\notin I\\|x-z|_\infty>R}}
                  \xi_xG(z-x).
\]
Its mean is at most αF_w(z)/λ≤α. Every summand has size at most C/R. If s=R/C with C sufficiently large, then sG≤1 and
\[
\log E e^{sZ_z}
 \le\sum_x\pi_x(e^{sG(z-x)}-1)
 \le(e-1)s\,EZ_z
 \le(e-1)s\alpha.
\tag{CG12}
\]
Taking α_0≤η/[16(e-1)] and applying Markov's inequality gives
\[
P(Z_z>\eta/4\mid I\subset\mathscr B,\ z\in\mathscr B)
 \le e^{-cR}.
\tag{CG13}
\]
If z is forced its extra conditioning is redundant. Otherwise its bit does not enter Z_z, so the estimate is unchanged after selection. The deterministic contribution of forced far sites is at most 3C/R≤η/8 for large N. On the complement of the local-bad event there is at most one near neighbor, contributing at most 1−η by CG4. Thus every selected row is at most
\[
(1-\eta)+\eta/4+\eta/8
 =1-5\eta/8<1-\eta/2
\]
unless its random far sum fails CG13. Summing over forced roots and over unforced roots with their inclusion probabilities gives (m+3)e^{-cR}. Together with CG11 this proves CG10.

The estimates are uniform in α, including α depending on N or approaching zero at fixed N. Using CG2,
\[
p_{N,\alpha}
 \le C N^{-1/2}+C N^{5/3}e^{-cN^{1/12}}
 \longrightarrow0
\quad(0<\alpha\le\alpha_0).
\tag{CG14}
\]
Indeed the near term is at most
C[α³N³R⁶/λ³+α²R⁶/λ²]. The first summand is O(N^{-1/2}) and the second O(N^{-13/6}). This proof permits a single near neighbor; demanding that no two observed sites ever be near would unnecessarily discard typical masks at these strengths.

## 4. A cubic in the complete original observation class

Let
\[
c_i=\frac{a_i}{\pi_i}
    =\frac{\lambda}{\alpha\sqrt V}(1+t_i),\qquad
Z_{\mathscr B}=\sum_{i\in\mathscr B}c_i\sigma_i,
\qquad U_{\mathscr B}=(I-P_{\mathscr B})Z_{\mathscr B}^3.
\tag{CG15}
\]
Repeated labels in Z_B³ reduce to linear monomials, so U is equally the residual of its ordered distinct-site cubic. Subtracting the mask-conditional normal cubic term 3v_BZ_B, where v_B=EZ_B², also leaves U unchanged. Neither observation makes the spin law Gaussian.

Define
\[
b=E_{\mathscr B}E[
       \mathbf1_{\mathsf G}(X-L_{\mathscr B})Z_{\mathscr B}^3],
\qquad
S=E_{\mathscr B}E[\mathbf1_{\mathsf G}U_{\mathscr B}^2].
\tag{CG16}
\]
For S>0 the particular trial
\[
\widehat X=L_{\mathscr B}
 +(b/S)\mathbf1_{\mathsf G}U_{\mathscr B}
\]
has exact gain over the entire original mask-linear class
\[
\mathfrak G_{N,\alpha}
 :=2E[X\widehat X]-E\widehat X^2-\mathcal Q_1
 =b^2/S.
\tag{CG17}
\]
This follows from conditional-on-mask orthogonality; the event is a mask-only coefficient. On a bad mask the trial is exactly L_B. Its degree in the observed spin values is at most three on every mask. Arbitrary dependence of its coefficients on the complete mask is part of the stated original complete polynomial class.

This is a specific one-direction gain. The complete degree-three optimizer may improve more. No upper bound for that optimizer or for the full nonlinear posterior is asserted by CG17.

## 5. Relative retention of the original fourth signal

For distinct observed i,j,k and l_{B,z}=(G_B^{-1}F_B)_z, orthogonality of X−L_B to each observed spin cancels all three disconnected pairings, giving
\[
E[(X-L_{\mathscr B})\sigma_i\sigma_j\sigma_k]
=-K_4(X,i,j,k)
 +\sum_{z\in\mathscr B}l_{\mathscr B,z}K_4(z,i,j,k).
\tag{CG18}
\]
This is an actual cumulant identity in the original law. It is used only after conditioning on the full mask.

First estimate the positive signal lost by restricting the three source slots to mutual distances greater than 4R. The channel bound in CG5 gives, for a designated near pair j,k,
\[
\begin{split}
\sum_{\substack{i,j,k\\|j-k|_\infty\le4R}}
 a_i a_j a_k K_4(X,i,j,k)
&\le
2\sum_j a_j F_j
        \sum_{|k-j|_\infty\le4R}a_kF_k\\
&\le C R^3/N^3.
\end{split}
\tag{CG19}
\]
Here Σ_j a_jF_j=EX²=1 and sup_k a_kF_k≤λ/V≤C/W. Unioning the three possible near pairs also covers repeated source indices. Thus the total distant-triple mass lies between B_N−CR³/N³ and B_N.

For each such triple, the inverse inclusion weights in CG15 cancel its three original selection probabilities. The remaining mask expectation of 1_G is at least 1−p_{N,α} by CG10. Nonnegativity of K_4 permits this estimate inside the original weighted tensor sum. If A denotes the retained positive first term in CG18, then
\[
0\le A\le B_N,\qquad
B_N-A\le p_{N,\alpha}B_N+CR^3/N^3.
\tag{CG20}
\]
No unconditional bad-mask probability is multiplied by an uncontrolled signed inverse or used to discard a signed projection.

For the compensating linear leg z outside {i,j,k}, apply CG9 on the good event, then drop the event in the resulting nonnegative upper sum. Independence cancels the three cubic inclusion probabilities and leaves π_z. Since
\[
\frac{2\lambda}{\eta\sqrt V}\pi_z
 \le \frac{2\alpha}{\eta}a_z,
\]
the absolute total of all these fourth legs is at most
\[
(2\alpha/\eta)
 \sum_{z,i,j,k}a_za_ia_ja_kK_4(z,i,j,k)
=(2\alpha/\eta)B_N.
\tag{CG21}
\]
All restrictions on distinctness can be dropped for this upper bound.

For z equal to one of i,j,k use the exact identity in CG5. The three possibilities have absolute total at most
\[
C\frac{\lambda}{\sqrt V}
       \sum_i a_i\left(\sum_j a_jG(i-j)\right)^2
 \le C\frac{\lambda^3W}{V^2}
 \le C\gamma .
\tag{CG22}
\]
This is a real repeated-label correction, rather than an independently assumed positive mixed amplitude.

Combining CG18–CG22 proves
\[
\boxed{\quad
|b+B_N|
 \le \left(p_{N,\alpha}+\frac{2\alpha}{\eta}\right)B_N
       +C\gamma+CR^3/N^3 .
\quad}
\tag{CG23}
\]
The global inverse may have either sign; all such signs are covered by the absolute estimates. The principal signal is negative.

The inherited Binder lower rate implies
\[
\frac{\gamma+R^3/N^3}{B_N}
 \le C N^{-1/4}\log(2+N)
\tag{CG24}
\]
after increasing a fixed scale threshold. Choose α_0 smaller, if necessary, so 2α_0/η≤1/8. Then CG14 and CG24 show that for every sufficiently large real N, uniformly over 0<α≤α_0,
\[
-\tfrac32B_N\le b\le-\tfrac12B_N.
\tag{CG25}
\]
In particular the target correlation has a strict sign even when B_N may tend to zero.

## 6. Variance bounds uniform down to arbitrarily small strength

The upper bound requires care in the rare regime. On a good mask CG9 and CG15 give
\[
v_{\mathscr B}=EZ_{\mathscr B}^2
 \le C\gamma\alpha^{-2}J.
\tag{CG26}
\]
The coefficients c_i are nonnegative. The actual even pairing upper bound therefore gives EZ_B⁶≤15v_B³. Since EZ_B⁴≥0,
\[
E(Z_{\mathscr B}^3-3v_{\mathscr B}Z_{\mathscr B})^2
=EZ_{\mathscr B}^6-6v_{\mathscr B}EZ_{\mathscr B}^4
 +9v_{\mathscr B}^3
\le24v_{\mathscr B}^3.
\]
Projection decreases this norm. Moreover U_B is exactly zero when J≤2: after σ_i²=1 every odd monomial in at most two spins is linear. Thus
\[
S\le C\gamma^3\alpha^{-6}E[J^3;J\ge3]
 \le C\gamma^3\alpha^{-6}E(J)_3
 \le C\gamma^3\alpha^{-6}m^3
 \le C\alpha^{-3}.
\tag{CG27}
\]
The integer inequality is j³1_{j≥3}≤(9/2)(j)_3, and independent Bernoulli factorial moments obey E(J)_3≤m³. This avoids introducing a false requirement α≥γ through lower count moments.

For the lower bound use the finite highest-degree coercivity proved in peer 3.3.3 top-degree-coercivity, TC1–TC14, at fixed 18cfbfb38e5737cf6ed73278376a59634ab1a7a2, Git blob be7bca1c15dbf8e7068a0b2c58477f6137893e6f. Those proof paragraphs were independently reconstructed in full for this application. In the prescribed infinite free state it says, for every finite observed set and deterministic cubic coefficients,
\[
\inf_{\ell\ \mathrm{linear}}
 E\left(\ell+\sum_{|I|=3}u_I\sigma_I\right)^2
 \ge c_3\sum_{|I|=3}u_I^2,\qquad
 c_3=2^{-21}e^{-108\beta_c}>0.
\tag{CG28}
\]
The finite proof uses conditional connected blocks of at most three sites, a lower density relative to their uniform spin laws, tensor products of highest-degree quotient spaces, and an independent auxiliary block cover. Fixed-site free-box exhaustion passes it to this original state. It is not a lower bound for the full raw linear-plus-cubic Gram matrix.

In Z_B³ the coefficient of an unordered distinct triple is 6c_i c_j c_k. Applying CG28 inside each full mask, multiplying by 1_G, and averaging yields
\[
S\ge36c_3\sum_{i<j<k}
 \prod_{x\in\{i,j,k\}}\frac{a_x^2}{\pi_x}
 P(\mathsf G\mid i,j,k\in\mathscr B).
\tag{CG29}
\]
The ordering is any fixed ordering of the lattice. Restrict this nonnegative sum to mutual distances greater than 4R. There
\[
\frac{a_x^2}{\pi_x}
 =\frac{\lambda}{\alpha V}w_x(1+t_x)
 \ge\frac{\lambda}{\alpha V}w_x.
\]
The ordered full Gaussian triple sum is W³, while a designated near pair has weighted sum at most CR³W and hence contributes at most CR³W² after the third index. Distant triples are distinct and have six orders. Consequently
\[
S\ge6c_3r^{-3}\alpha^{-3}
 (1-p_{N,\alpha})\left(1-C R^3/N^3\right)
 \ge c\alpha^{-3}
\tag{CG30}
\]
for all large real N, uniformly over the same full strength interval. Both factors before the last bound can be taken positive. This uses the original independent mask only before conditioning; the mask restricted to the good event is never declared independent.

## 7. Complete-mask gain theorem and a nonrare schedule

There exist constants c,C>0, α_0>0 and N_0<∞, depending only on retained model constants, such that for every real N≥N_0 and every 0<α≤α_0,
\[
\boxed{\quad
c\alpha^3B_N^2\le
\mathfrak G_{N,\alpha}
=\frac{b^2}{S}
\le C\alpha^3B_N^2 .
\quad}
\tag{CG31}
\]
The constants and N_0 are independent of α. This follows directly from CG25, CG27 and CG30. It is a two-sided comparison for the stated particular predictor; only its lower bound transfers automatically to the larger complete degree-three and full posterior classes. The original full mask-linear optimum remains the baseline for both sides.

For a deterministic strength α_N=N^{-1/4}, which lies below α_0 eventually, CG23 gives the finer relative signal statement
\[
\left|\frac{b_{N,\alpha_N}}{B_N}+1\right|
 \le C N^{-1/4}\log(2+N).
\tag{CG32}
\]
The right side is logarithmically integrable. The variance result in this note remains a two-sided comparison, not a relative asymptotic with limiting constant 6r^{-3}. That exact leading constant in a much rarer regime is the separate result RT28–RT31.

For this nonrare schedule the expected number of selected sites and the largest coefficient of the raw unbiased record satisfy
\[
cN^{3/4}\le m_N\le CN^{17/12},\qquad
\sup_i c_i\le C N^{-1/4}\longrightarrow0.
\tag{CG33}
\]
The first estimate uses m comparable to α/γ once sup t_i≤1. Thus the improvement is not confined to events with exactly three observations or to inverse-probability jumps diverging with N. No central limit theorem or Gaussian observation law is inferred from the jump bound.

## 8. Full infinite support and limiting order

All preceding quantities exist directly in the prescribed infinite-state experiment. At fixed N,α the mask has exponential count moments:
\[
Ee^{uJ}\le\exp[(e^u-1)m]\qquad(u\ge0).
\tag{CG34}
\]
The deterministic coefficient bound sup_i c_i≤C_{N,\alpha}<∞ gives |Z_B³|≤C_{N,\alpha}J³ and hence sixth-count domination for all the squared norms used above. The source X has bounded absolute value Σa_i<∞. Each mask projection is a finite matrix operation; its inverse is bounded by η^{-1} in operator norm. Projection contracts the L² norm before mask averaging. These facts make b,S and the complete direct-sum mask-linear projection finite.

For a deterministic expanding observation window K, couple its mask to the full one. Since the realized full mask is finite almost surely, eventually B∩K=B and the good indicator agrees exactly. This eventual equality also holds for every residual and matrix using the infinite-state F and G. Count-moment domination and projection contraction give the L² and score passages. More explicitly, polynomial count bounds times the event that a tail site is selected converge to zero by dominated convergence; its probability tends to zero because Σ_{x outside K}π_x→0. Finite a.s. support alone, without these moment bounds, would not justify the score limit.

One can realize the same experiment by finite free-box calculations. First fix N,α and a finite observation window. Keep the original V, λ and π throughout. Free-box exhaustion passes each finite spin covariance matrix and its inverse, and all target covariances; if the source is first truncated, its deterministic ℓ¹ tail is removed at fixed N with the same normalization V. The good event is defined by the original infinite covariance on the fixed mask, so no threshold-continuity assertion for finite-box row sums is needed. Then enlarge the observation window as above. All infinite-support identities and bounds were obtained in this order; no simultaneous outer-volume/mesh limit or new finite-box variance normalization is substituted.

The inherited current inequalities and TC lower bound pass through their fixed finite source/site limits. All nonnegative sums in CG19–CG22 and CG29 permit monotone passage, while absolute bounds already displayed control signed expressions. After these fixed-scale definitions, the uniform estimates yield all-real-scale N→∞ conclusions.

## 9. What this advances and what remains open

The new interface is the actual positive self-source fourth tensor with the exact full-mask linear inverse on a high-probability covariance event, using a conditional three-site estimate to keep the original source weights. Its signal estimate is relative to B_N and valid at fixed small strength, avoiding a Gaussian linear-comparison remainder which could overwhelm B_N². The method needs neither the posterior-preserving deletion theorem of CR nor an identification of heat-bath spectral modes with polynomial degree. The concurrent covariance-row result is a relevant antecedent and a distinct route to posterior control; no claim of a repository-wide or literature-wide priority is made.

CG31 still allows B_N→0. It turns an existing original fourth amplitude into a comparable observation gain and does not independently lower-bound that amplitude. There is no new positive macroscopic spatial heat gap, sign of the radial GS12 compensation, pure-power field normalization, uniqueness of the full law, or special conformal covariance. The complete cubic upper gap, all-degree posterior approximation, and transfer from the original microscopic mask class to a hypothetical continuum Gaussian record remain separate questions. Those gaps cannot be removed by renaming the retained mask, the good event, or a heat-bath cutoff as the original full polynomial observation law.
