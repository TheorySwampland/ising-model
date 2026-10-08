# Schwartz self-sources and the actual critical mass budget

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New contribution by root. This extends the compact same-source WX/WQ/VC results to fixed nonnegative Schwartz self-sources, without changing the original current experiment or selecting new radii. The [complete non-author review](review-schwartz-self-source-mass-budget.md) and [source index](../input/batch43-source-index.json) record the exact reconstruction, source roles and canonical binding. frontier_intake's prior isolated checks and older input authorship remain disclosed. The original non-Gaussian conformal-limit problem remains open.

## 1. Original law and the claims

Work in the prescribed critical free nearest-neighbor zero-field Ising state on Z3. Let G(x)=E sigma_0 sigma_x and chi_R=sum_{|x|_infinity<=R}G(x), with real radii interpreted literally. Fix a nonzero nonnegative Schwartz function f on R3 and write
\[
 f_R(x)=f(x/R),\quad X_R=\sum_xf_R(x)\sigma_x,\quad
 W_R=\sum_xf_R(x),\quad V_R=E X_R^2,\quad
 D_R=3V_R^2-E X_R^4 .
 \tag{SX1}
\]
At each fixed R these spin sums are bounded by W_R<infinity. For all sufficiently large real R, the source has a positive lattice core, V_R>0 and D_R>0. The original ordered physical tuple has weight product_i f_R(x_i)G(x_1-x_2)G(x_3-x_4)/V_R^2; the two currents have sources x_1 triangle x_2 and x_3 triangle x_4. Condition on all four PHYSICAL marks joining, keeping every repetition and their paired assignment. Denote the law by Qhat_R, its component by K and
\[
 \delta_R=Q_R(E_4)=\frac{D_R}{2V_R^2},\quad
 M_{h,R}=\sum_{z\in K}h(z/R),\quad
 O_{h,R}=\sum_{z\in\mathcal B_K}h(z/R).
 \tag{SX2}
\]
The total-odd set mathcal B_K consists of vertices incident to odd total-current edges inside K, with the convention already fixed in WX/MQ. It is not either individual current's native odd set.

Here are the new scope extensions. For all sufficiently large real R,
\[
 E_{\widehat Q_R}M_{f,R}\asymp_f\chi_R,\qquad
 E_{\widehat Q_R}O_{f,R}\asymp_f\chi_R .
 \tag{SX3}
\]
More generally E_Qhat M_h,R<=C_{f,h}chi_R for every fixed nonnegative h with a polynomial envelope h(u)<=C(1+|u|)^(-N), N>3. Smoothness of this auxiliary observer is not required. For each fixed real finite p>=1,
\[
 \begin{split}
 \|(M_{f,R}-121O_{f,R})_+\|_p
 &\le C_{f,p}\{1+\log R+
                R^{\,1-3/p}\chi_R^{\,1/p}\}=o(\chi_R),\\
 E_{\widehat Q_R}(M_{f,R}-121O_{f,R})_+^2
 &\le C_f\{(1+\log R)^2+\chi_R/R\}.
 \end{split}
 \tag{SX4}
\]
The first expression at p=1 is 1+log R+chi_R/R^2. These are fixed-p statements, not an L-infinity or p-uniform estimate.

The sequential cost mathcal A_R from VC has an actual extension to this same noncompact source law, with
\[
 E\mathcal A_R=E M_{f,R}\asymp_f\chi_R,\qquad
 E(M_{f,R}-\mathcal A_R)^2\le C_f\chi_R^2 .
 \tag{SX5}
\]
Its relative exponential bound also extends. Thus its normalized second-moment budget, the true mass budget and the total-odd budget are equivalent. Each remains OPEN. Section 8 also extends the finite-box negative-part formulation using the retained exact SB identity, without presuming a new sign or an infinite deletion theorem.

## 2. Fixed-scale passage and nonnegative fourth kernels

The finite four-mark switching identity gives
K_4(a,b,c,d)=-kappa_4(sigma_a,sigma_b,sigma_c,sigma_d)>=0
for every ordered tuple, including all coincidences. In particular K_4(x,x,x,x)=2. Therefore source coefficient sums and their nonnegative directional derivatives are monotone on the nonnegative cone, and
\[
 D_R\ge2\sum_x f_R(x)^4\ge c_fR^3,\qquad
 1\le\frac{2E X_R^4}{D_R}\le C_fR^9 .
 \tag{SX6}
\]
The upper inequality uses E X_R^4<=W_R^4<=C_fR^12. The lower ratio is the reciprocal of the original auxiliary joined (four-source,zero-source) probability, not the definition of delta_R. These inequalities also hold uniformly in sufficiently large finite outer boxes, after those boxes contain the positive core.

MQ proves the needed actual fixed-R law: source tuples have summable product weights, finite-source complete component category records converge in total variation, and coefficient tails are uniformly bounded by the corresponding lattice-l1 tails. At fixed R, local spin moments pass by source truncation and ordinary local convergence. The limiting joining probability is positive by SX6. Consequently the entire conditional marked-category mixture converges in total variation, and K is finite almost surely. This is a countable mixture of finite-source laws, not an infinite source set imposed on one current.

For any summable nonnegative source a, write D(a)=-kappa_4(X_a^4) and Q(a)=D(a)^(1/4). We use FM's proved positive-cone Minkowski theorem, its monotonicity from the nonnegative four-mark kernel, and exact lattice translation invariance:
\[
 Q(a+b)\le Q(a)+Q(b),\quad
 a\le b\ \Longrightarrow\ Q(a)\le Q(b),\quad
 Q(\tau_y a)=Q(a)\quad(y\in\mathbb Z^3).
 \tag{SX7}
\]
FM obtains convexity of D on the positive cone from Ding--Song--Sun's arbitrary-real-field covariance domination, then uses four-homogeneity to obtain the Minkowski statement. We retain that theorem with its recorded primary depth; no new signed-source norm property is assumed. Infinite sums in SX7 are justified by l1 convergence of spin sums and moments through degree four.

SC's exact original-law occupation comparison, specialized to a self-source a and a nonnegative observer b, is
\[
 \sum_z b_zF_a(z)q_a(z)
 \le D(a)\,E_{\widehat Q_a}M_b
 \le4\sum_z b_zF_a(z)q_a(z),
 \quad F_a(z)=E(X_a\sigma_z),\
 q_a(z)=-\kappa_4(X_a,X_a,X_a,\sigma_z).
 \tag{SX8}
\]
All q_a(z)>=0 and sum_z a_zq_a(z)=D(a). The finite identity includes repeated physical labels and retains the original joined normalizer. To pass it here, first fix a finite observer set, pass the source/outer limit just described, and then increase the observer set. The sums converge absolutely since q_a(z)<=C||a||_1^3 and F_a(z)<=||a||_1. The observer mass is bounded by ||b||_1. Thus SX8 holds for our fixed-R summable a,b, including the polynomial envelope observers below.

## 3. Translated-box potentials from covariance alone

We record an elementary global potential estimate to avoid assuming that a finite free boundary is translation invariant. All comparisons in this section concern the infinite original state. Let k>=0 be an integer, B_k=[-k,k]^3 intersect Z3, and
\[
 \phi_k(x)=\frac{(\mathbf1_{B_k}*\mathbf1_{-B_k})(x)}{|B_k|}.
\]
Then 0<=phi_k<=1, its support is B_(2k), and phi_k>=1/8 on B_k. Cauchy--Schwarz for the two translated spin sums gives
\[
 \sum_x\phi_k(x)G(z-x)
 =\frac{\operatorname{Cov}(X_{\mathbf1_{B_k}},
                    \tau_zX_{\mathbf1_{B_k}})}{|B_k|}
 \le\frac{\operatorname{Var}(X_{\mathbf1_{B_k}})}{|B_k|}
 \le\chi_{2k}.
\]
Nonnegative correlations therefore imply
\[
 \sup_z\sum_{x\in B_k}G(z-x)\le8\chi_{2k}.
 \tag{SX9}
\]
This also covers k=0 and every integer translate of the box. No event monotonicity or pointwise spatial correlation envelope is used.

We retain MS7: chi_(2m)<=512 chi_m for m>=1. It follows directly by expressing the variance of a cube sum through displacement counts and partitioning the four-times larger cube into 64 translates of the smaller cube before applying the L2 triangle inequality. Iteration and rounding give
\[
 \chi_{cR}\asymp_c\chi_R\quad(c>0\text{ fixed},\ R\text{ sufficiently large and real}).
 \tag{SX10}
\]
Neither a scaling exponent nor a chosen sequence is used.

Choose z_0,r,m with r,m>0 and f>=m on z_0+[-r,r]^3. For large R let b_R be a nearest lattice point to Rz_0, let k_R=floor(rR/4), and put l_R=2k_R+1. The disjoint lattice cubes
\[
 C_j=b_R+l_Rj+[-k_R,k_R]^3,\quad j\in\mathbb Z^3,\qquad
 \psi_R=\mathbf1_{C_0}
\]
partition Z3 exactly. The integer translate psi_R(. - l_Rj) is the indicator of C_j. For sufficiently large R, C_0 lies in the positive core, so f_R>=m psi_R. Also l_R/R is bounded above and below by positive constants.

If h(u)<=C(1+|u|)^(-N) with N>3, put a_j,R=sup_{x in C_j}h(x/R). The bounded core center and l_R/R comparison imply
\[
 0\le a_{j,R}\le C_{h,f}(1+|j|)^{-N},\quad
 \sum_j a_{j,R}\le C_{h,f},\quad
 h_R\le\sum_j a_{j,R}\tau_{l_Rj}\psi_R.
 \tag{SX11}
\]
For example |x/R|>=c|j|-C uniformly on C_j; enlarge the constant for bounded j. This proves the displayed envelope without assuming Rz_0 is integral. At fixed R the right side converges in l1, because its norm is |C_0|sum_j a_j,R.

Apply SX7 to SX11 and then use f_R>=m psi_R. Applying the same argument to h=f gives both sides of
\[
 Q(h_R)\le C_{h,f}Q(\psi_R)\le C'_{h,f}Q(f_R),
 \qquad m^4D(\psi_R)\le D(f_R)\le C_fD(\psi_R).
 \tag{SX12}
\]
All translations are exact integer translations. This comparison never convolves over a different current source law.

The same covering, SX9 and SX10 give
\[
 \sup_zF_{h,R}(z)\le C_{h,f}\chi_R,\qquad
 \sum_xh(x/R)\le C_hR^3 .
 \tag{SX13}
\]
The second inequality follows from the same cell bound. In particular the original f potential is globally controlled even though its support is unbounded. Ordinary GKS only enters later to dominate residual finite-domain covariances by this original infinite covariance.

## 4. Self-source means and polynomial-envelope observers

The right directional derivative of Q(f_R+t h_R)<=Q(f_R)+tQ(h_R), or equivalently differentiation of D at t=0, gives
\[
 \sum_z h_R(z)q_{f,R}(z)
 \le D(f_R)^{3/4}D(h_R)^{1/4}\le C_{h,f}D(f_R).
 \tag{SX14}
\]
Indeed D'(f_R)[h_R]=4sum h_R q_f and Q(f_R)>0. l1 continuity justifies the derivative of the fourth-degree polynomial for the present sequences. This is a positive-cone bound, not a signed multilinear Holder theorem.

SX8, the global f potential from SX13 and SX14 yield E_Qhat M_h,R<=C_{f,h}chi_R, as asserted. In the subcase h=f one may simply use sum f_Rq_f=D_R.

For the lower mean, if z belongs to C_0, the difference set C_0-z contains an axis-aligned octant cube of side k_R: choose in each coordinate the direction toward the more distant face. Coordinate reflection symmetry and G>=0 give F_psi,R(z)>=chi_(k_R)/8>=c_fchi_R. Coefficientwise positivity gives F_f,R>=mF_psi,R and q_f,R>=m^3q_psi,R. Keeping the observer b=f_R only on C_0 in SX8 therefore gives
\[
 \begin{split}
 D_R\,E_{\widehat Q_R}M_{f,R}
 &\ge m^5\sum_{z\in C_0}F_{\psi,R}(z)q_{\psi,R}(z)\\
 &\ge c_f\chi_R D(\psi_R)
 \ge c'_f\chi_RD_R.
 \end{split}
 \tag{SX15}
\]
Here sum_{z in C_0}q_psi,R(z)=D(psi_R), and the last comparison is SX12. This proves the two-sided true-mass mean for every sufficiently large real R. It is a direct same-source proof, not a transfer of a mean from a different compact-source experiment. The same estimates also give V_R asymp_f R^3chi_R: the upper bound uses W_R sup F_f,R; the lower bound keeps the positive-core cube variance and the displacement-count argument behind MS7.

## 5. A full-kernel pointwise Schwartz remainder

Use exactly the six-direction nonbacktracking kernel b_(f,R) of WX/WQ/MQ, with p'=19/100. A path of length ell>=1 has weight (p')^(ell-1); there are 6*5^(ell-1) paths. Thus the total coefficient is
1+6sum_(ell>=1)(5p')^(ell-1)=121.
No finite-length truncation is made.

Fix an integer N>=4 and H(u)=(1+|u|^2)^(-N), H_R(v)=H(v/R). Every second derivative of f is bounded by C_(f,N)H(u), since f is Schwartz. Reflection pairs each complete path displacement u with -u. The central second-difference formula and
H(a+sb)<=C_N H(a)(1+|b|)^(2N), |s|<=1,
give, for R>=1,
\[
 |f((v+u)/R)+f((v-u)/R)-2f(v/R)|
 \le C_{f,N}R^{-2}|u|_1^2
            (1+|u|_1/R)^{2N}H(v/R).
\]
Every such displacement has |u|_1<=ell. The series with weight
(5p')^(ell-1)ell^2(1+ell)^(2N)
is finite. Summing the full reflected kernel proves
\[
 |b_{f,R}(v)-121f_R(v)|
 \le C_fR^{-2}H_R(v)\quad(v\in\mathbb Z^3).
 \tag{SX16}
\]
The envelope has polynomial decay exponent 2N>3, so Section 4 applies even though H is not itself Schwartz. In particular
\[
 E_{\widehat Q_R}M_{H,R}\le C_f\chi_R,\quad
 M_{H,R}\le\sum_vH_R(v)\le CR^3,\quad
 \|M_{H,R}\|_p\le C_{f,p}R^{3(1-1/p)}\chi_R^{1/p}.
 \tag{SX17}
\]
The last inequality is E M_H^p<=||H_R||_1^(p-1) E M_H; it holds for every fixed real finite p>=1.

## 6. Logarithmic joining cost and the stronger odd comparison

Retain the original before-E4 weighted exploration exponential of WX/MQ. Put A_f=||f||_infinity>0, theta=1/4000 and lambda=theta/A_f. Under the unchanged original conditioned law, it yields
\[
 Z_R=M_{f,R}-\sum_{v\in\mathcal B_K}b_{f,R}(v),\qquad
 E_{\widehat Q_R}e^{\lambda Z_R}
 \le e^{24\theta}\frac{2E X_R^4}{D_R}.
 \tag{SX18}
\]
The auxiliary ratio is exactly that in SX6. The finite proof uses 0<=f_R/A_f<=1 and the before-joining even-edge comparison; it does not require compact support. For each fixed R, -121W_R<=Z_R<=W_R, so complete-record TV passes its exponential. Noncompact source endpoints are handled by Section 2. This is the MQ fixed-R passage with its same-source diagonal improvement, not a new parity-conditioned infinite exploration.

SX6 and exponential Markov imply P(Z_R>a_R+t)<=e^(-lambda t), t>=0, where a_R=24A_f+lambda^(-1)log(2E X_R^4/D_R)<=C_f(1+log R). For each fixed finite p, integration of this tail gives ||(Z_R)_+||_p<=C_f,p(1+log R). No bound on its essential supremum at scale chi_R is inferred.

Pointwise, SX16 and mathcal B_K subset K give
\[
 (M_{f,R}-121O_{f,R})_+
 \le(Z_R)_++C_fR^{-2}M_{H,R}.
 \tag{SX19}
\]
SX17 now proves SX4, including its displayed quadratic rate. The retained SG bound chi_R>=cR^(4/3) shows the general fixed-p error is o(chi_R): the ratio of the second term to chi_R is at most a constant times R^(-1/3-5/(3p)), and log R/chi_R tends to zero. It also proves the quadratic error is o(chi_R^2).

Combining SX19 in L1 with the lower true-mass mean SX15 gives E O_f,R>=c_fchi_R for sufficiently large R; the upper bound follows from O_f,R<=M_f,R. This finishes SX3 without assuming a new hard-window theorem for noncompact sources. The Lp triangle inequality gives ||O_f,R||_p<=||M_f,R||_p<=121||O_f,R||_p+o(chi_R). The corresponding normalized moment budgets are therefore equivalent for every fixed finite p. The p=1 case is bounded by the mean theorem; higher budgets are not established.

## 7. Actual noncompact-source predictable cost

We apply VC's proved finite theorem, keeping its exact CK law and every repeated physical mark. In a finite outer box, the complete charge-zero query record alpha includes queried zeros. Its residual total-support kernel on H=G minus F_edges is a fresh vacuum pair together with independent optional seeds and the mandatory core. The all-coincident case keeps its singleton mandatory seed.

After the independent seeds have been drawn, list them in the fixed ambient order and reveal each complete residual component once. A covered later seed contributes zero. For an active seed t_i let D_i be the current induced vertex complement and let
m_i=sum_{z in D_i} f_R(z)G_Di(t_i,z)^2.
Set mathcal A_(R,n)=sum_i m_i. VC's exact finite result is
\[
 E\mathcal A_{R,n}=E M_{f,R,n},\quad
 E(M_{f,R,n}-\mathcal A_{R,n})^2
       \le2L_RE M_{f,R,n},\quad
 E e^{\mathcal A_{R,n}/(4L_R)-M_{f,R,n}/(2L_R)}\le1 ,
 \tag{SX20}
\]
whenever the deterministic L_R bounds every conditional weighted covariance norm. Such a bound is available uniformly in n and all histories:
\[
 \Lambda_{\alpha,n}
 \le\sup_x\sum_zf_R(z)G(x-z)
 \le L_R=C_f\chi_R .
 \tag{SX21}
\]
For a finite remaining graph this is weighted Schur on the positive observer support, followed by ordinary GKS and SX13. Equivalently use entrywise comparison and a nonnegative Rayleigh vector. It is not a Loewner-monotonicity claim. The initial weighted trace is at most W_R even for the finite source restriction.

Here are all additional limiting steps needed for the noncompact source. MQ's countable fixed-R marked-category law converges in TV. CK's compatible residue kernel, conditional on the total categories inside K, is finite and independent of the outer box once the fixed record and its one-step neighborhood are present. As in VC, the complete finite K record determines the core, every activated optional seed, all reached residual components after deleting F_edges, their order and the skipped seeds. No reached residual component can leave K because the original crossing counts are zero.

On each fixed extended record, finitely many edges/vertices are deleted at each of finitely many steps. Ordinary free covariances on that fixed domain converge along the outer boxes. Now each bubble has infinitely many possible observer sites, unlike in VC's compact case. Its tail is nevertheless uniformly bounded by sum_{z outside J} f_R(z), independent of the outer box, deleted graph and active seed. Truncation to finite J followed by its increase proves convergence of each full bubble. Thus mathcal A_(R,n)(record) has a finite nonnegative limit mathcal A_R(record).

The finite VC estimate and trace bound give E mathcal A_(R,n)^2<=6W_R^2. This is uniform at the fixed R only. Countable-atom Fatou gives the same bound for the limit. On the complement of a finite family of records, Cauchy--Schwarz bounds the first cost moment by sqrt(6)W_R times the square root of that complement's probability. TV and finite-family convergence therefore give convergence of the first expectations. The masses, bounded by W_R, converge directly on records. Hence E mathcal A_R=E M_f,R.

Finally nonnegative countable-atom Fatou passes the square error and the exponential in SX20, using the pointwise record limits and the convergent mass means. It proves
\[
 E(M_{f,R}-\mathcal A_R)^2\le2L_R E M_{f,R},\qquad
 E e^{\mathcal A_R/(4L_R)-M_{f,R}/(2L_R)}\le1,\qquad
 \widehat Q_R(\mathcal A_R\ge2M_{f,R}+4L_Ru)\le e^{-u}.
 \tag{SX22}
\]
Markov is applied after passing the exponential, so no moving-threshold event limit is needed. The 6W_R^2 bound supplies first-moment UI, not square UI or exponential UI. The entire construction uses the actual countable marked record; it does not assume an infinite exterior vacuum sampling law.

SX3, SX21 and SX22 prove SX5. The L2 reverse triangle inequality shows that the normalized L2 norms of mathcal A_R and M_f,R differ by at most a fixed constant. Therefore their uniform second-moment budgets, over all sufficiently large real R or any fixed deterministic subsequence, are equivalent. This does not make the difference o(chi_R) and does not bound either budget.

## 8. The finite-box negative-part criterion and the Gaussian interface

The retained SB finite identity applies to every finite nonnegative source, hence to f_R restricted to each outer box. Use its unchanged definitions A_(n,R), B_(n,R), D_(n,R) and the original conditional mass. It states
\[
 D_{n,R}E M_{f,R,n}^2=4A_{n,R}-6B_{n,R},\qquad
 0\le A_{n,R}\le5(F_{n,R}^*)^2D_{n,R}.
\]
SX13 and GKS give F_(n,R)^*<=C_fchi_R. With B^-=max(-B,0), set
\[
 \mathfrak b_R=\limsup_{n\to\infty}
       \frac{B_{n,R}^-}{D_{n,R}\chi_R^2}.
\]
At this fixed R, D_(n,R)->D_R>0 and the full-record law gives E M_(f,R,n)^2->E M_f,R^2, since the mass is bounded by W_R. The two finite inequalities consequently yield
\[
 6\mathfrak b_R
 \le\frac{E_{\widehat Q_R}M_{f,R}^2}{\chi_R^2}
 \le20C_f^2+6\mathfrak b_R .
 \tag{SX23}
\]
No convergence of B itself is needed for this criterion. The source scale is held fixed through the outer limsup. Combining SX4, SX5 and SX23 gives four equivalent uniform second-moment budgets: original mass, total-odd mass, predictable cost and this precise finite-box negative part. They are all open. A peer's separate actual infinite-deletion construction can provide an actual-function realization of the negative part within its hypotheses; that statement is not required by the present proof and is recorded by a separate intake.

For f(u)=exp(-|u|^2/2), this is exactly the full Gaussian self-source used by the other current/information routes. All results here hold for sufficiently large real R. Restricting them to an already fixed peer SQ list changes no source, current pair law, normalizer or subsequence. It does not extend a peer theorem whose own hypotheses are restricted to that SQ list, nor remove an assumption delta_R->0 used elsewhere. The self-source diagonal already supplies the logarithmic auxiliary cost; a stronger vanishing lower bound on delta_R can improve its polynomial ratio but is not needed for that order.

If a second-moment budget were proved later, SX3 and Paley--Zygmund would give a positive conditional lower quantile for O_f,R. Returning to the unconditioned original law still multiplies its probability by delta_R. None of the current-mass statements implies spin-field Schwartz mixed-moment convergence, a positive scale-uniform Binder amplitude, native reserve capacity, a fixed power normalization, the full S-prime limit or the required OS/conformal axioms.

## 9. Sources, roles and preservation boundary

The new work here is the global triangular-window potential argument, the exact positive-core lattice tiling and cone comparison, its same-source lower/upper means, the polynomial-envelope full-kernel estimate, and the noncompact bubble-tail addition to VC's actual limiting construction. Root is the author. frontier_intake's preliminary reconstruction checked the isolated triangular-window and integer-translation proposal; its earlier WX/WQ/SO and scalar/Gram work is retained credit, not independent certification of those inputs. Complete review was pending at the historical author freeze; the linked reconstruction records the subsequent full review and exact binding.

Adopted exact inputs are: FM, blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7, 18060 bytes /307 LF; SC, 440d8d44244fcecfae0be17ece6f5d2b2bf9a54b, 13361 bytes /268 LF; MS, 7561d5417e1bf8fe1140139ada40ab6290694c3d, 13754 bytes /314 LF; WX, b3b0120663fcc0d70052790356d7f9bb1b4e3ac7, 27236 bytes /323 LF; MQ, 8e5fd69b9242b64db58ab03184c484844b20202c, 23540 bytes /259 LF; VC, efe7657d54822b4c6b62abf35a541e13fc6df355, 21238 bytes /240 LF; CK, e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6, 35663 bytes /352 LF; SB, 858e202d49151814556553d45359d31920710184, 19282 bytes /258 LF; and SG, 22771a99697143861cf82558d14db4f56ecc305f, 8468 bytes /164 LF.

For this derivation root freshly read SC lines1--166, FM lines1--88 and253--307, MS lines1--140 and WX lines227--300. Earlier complete MQ/VC/CK mathematical construction and reviews are retained with their author/contributor roles; root does not call rereading its own work a separate non-author review. SB's exact finite identity and SG's non-strict chi_R>=cR^(4/3) are retained proved inputs with their earlier recorded source scopes. FM's cited primary is Ding--Song--Sun, arXiv:2107.09243v3, Corollary1.3 equation1.4; the earlier actual primary theorem check is retained, not represented as a new full proof audit. No general current FKG, arbitrary multi-hit deletion monotonicity or unproved signed restriction theorem is a premise.

At the historical author freeze this complete new text was in memory and had not yet been remotely preserved or independently reviewed. Its entire raw was subsequently preserved as actual Git blob 0738366366564dd7c488f503247f47d7b9be2820 (23,177 bytes /295 LF; SHA-256 df88d4c4f5a39fa48bcf188b76ec225bf9ad916862d999bb8d04e3ad4a0588a3). This canonical changes only three role/navigation/history paragraphs; every proof step, all 29 complete mathematical displays and SX1--SX23 remain byte-identical. No numerical experiment or current-count truncation is a proof input. The exact reversible binding and actual publication/readback history are recorded separately. The original target remains open.
