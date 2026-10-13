# Actual four-distinct tensor transfer across a weak bridge

Ising 3.3.9. Independent mathematical author: /root/source_split_review.
2026-10-13 UTC. New author candidate, formed after the completed SCT review and actual author reception. No future reviewer has been chosen and no forming formula or proof repair has been exchanged. All earlier frozen objects remain unchanged.

## 1. Result and its deliberately finite scope

This manuscript proves both a positive coupled estimate and an obstruction to a narrower homogeneous estimate for the **actual** four-distinct physical-site remainder isolated by SCT17. The example is a finite ferromagnetic four-vertex path, with the entire nonnegative source, all four observation rates positive, and the original adaptation and whole-space spectral cap. It uses the same full source tensor, complete original current law, once-Gram weight, full T0 and common-output inverse density power three.

Write E_F(t) for the actual squared four-distinct tensor and E_U(0) for the complete source-onsite zero-time tensor square. For the explicit family below, with bridge correlation parameter 0<=epsilon<=1/4, the positive estimate is
\[
 E_F(t)\le1152E_F(0)+3\epsilon^2
       \min\{25t^2/36,1\}\,E_U(0),\qquad t\ge0.                 \tag{FBT1}
\]
In the same original full normalization,
\[
 \int_0^T\frac{E_F(t)}{T_0}\,dt
 \le1152T\frac{E_F(0)}{T_0}
   +\epsilon^2\min\{25T^3/36,3T\}\frac{E_U(0)}{T_0}.          \tag{FBT2}
\]
The second term is a real, explicit forcing from the already identified onsite initial tensor. It cannot in general be replaced by a constant times E_F(0): for each fixed t>0 and each fixed T>0 the corresponding pointwise and cumulative ratios to E_F(0) tend to infinity as epsilon decreases to zero. Precise limits are proved below. The order epsilon squared of this new forcing is necessary, even in a four-site model.

This is neither an actual M1 counterexample nor a failure of the full original tensor estimate. The family is a varying-coupling finite forest, not the fixed-coupling critical Z3 model. The new content is an explicit actual-sector transfer mechanism, its coupled positive estimate and its exact homogeneous-sector obstruction. Existing forest results retain their separate credit. No uniform infinite-lattice estimate or positive amplitude is claimed.

## 2. Full original finite family and normalization

The physical vertices are 1,2,3,4. Put
\[
 \tanh J_{12}=\tanh J_{34}=\theta=\tfrac12,
 \qquad \tanh J_{23}=\epsilon\in[0,\tfrac14],
 \qquad w_i=1,\quad X=\sum_{i=1}^4\sigma_i.                    \tag{FBT3}
\]
All couplings are finite and nonnegative, the field is zero, and boundary conditions are free. There are no hidden or deleted observation coordinates. Use the fixed, time-independent rates of each model
\[
 q_i=q_\epsilon=\frac1{(1+\theta)(1+\epsilon)}
              =\frac2{3(1+\epsilon)}.                         \tag{FBT4}
\]
The zero-field tree correlation is the product of edge correlations on the unique path. One direct proof writes the root spin and the three independent edge products: their means are the displayed tanh couplings. Hence
\[
 F_1=F_4=(1+\theta)(1+\theta\epsilon),\qquad
 F_2=F_3=(1+\theta)(1+\epsilon).                                \tag{FBT5}
\]
Therefore q_i F_i<=w_i at every vertex. A=q_epsilon G is a nonnegative symmetric covariance matrix whose row sums are at most one, so its full spectral norm rho is at most one. In particular source-free blocks are not discarded. All four roots are active, all rates are strictly positive, and epsilon=0 means two independent observed dimers, not an omitted-rate limit.

At strength t the actual common observation can be written
\[
 O_i(t)=t\sqrt{q_\epsilon}\,\sigma_i+\sqrt t\,Z_i,\qquad
 h_i=\sqrt{q_\epsilon}\,O_i(t)
     =tq_\epsilon\sigma_i+\sqrt{tq_\epsilon}\,Z_i,              \tag{FBT6}
\]
where the four Z_i are independent standard normal variables independent of the original spin vector. This is a one-time realization of the original full Gaussian process. It is not an independent resampling for the two current records.

Let s_i=sqrt(q_epsilon)sigma_i and
\[
 \mathcal T_{ijk}(z)=-\kappa_{4,h}(X,s_i,s_j,s_k),\qquad
 T_0=\sum_{ijk}\mathcal T_{ijk}(0)^2.                          \tag{FBT7}
\]
Every sum here and below is ordered. Put f_k=sqrt(q_k)F_k, and let B_C denote the rate-weighted zero-field covariance deletion matrix sqrt(Q)(G-G^{C^c})sqrt(Q), with complement rows and columns extended by zero. Here Q in this matrix notation is diag(q), not a current law. The original RP identity gives exactly
\[
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2Q_k(C)Q_k(D)g(C,D)}{T_0},\quad
 g=\langle B_C,B_D\rangle.                                    \tag{FBT8}
\]
Here Q_k retains the original endpoint mixture w_a G_ak/F_k and the full sourced-plus-vacuum integer currents, including the physical root when parity cancels. No source mixture or observation rate is altered in using FBT8.

Define the source-onsite tensor and the four-distinct complement exactly as in SCT:
\[
 \mathcal U_{ijk}(z)=-w_i\kappa_{4,h}(\sigma_i,s_i,s_j,s_k),
 \quad
 \mathcal F_{ijk}(z)=\mathbf1_{i,j,k\text{ distinct}}
    \sum_{a\notin\{i,j,k\}}-w_a\kappa_{4,h}(\sigma_a,s_i,s_j,s_k).
                                                                    \tag{FBT9}
\]
Set \(E_F(t)=E_{P_t}\|\mathcal F(O_t)\|_{\rm HS}^2\) and \(E_U(0)=\|\mathcal U(0)\|_{\rm HS}^2\). On this four-site graph the sum in FBT9 contains exactly one term whenever its indicator is one. If
\[
 K_\epsilon(h)=\kappa_{4,h}(\sigma_1,\sigma_2,\sigma_3,\sigma_4),
\]
then the four choices of omitted source and six orders of its complement give
\[
 E_F(t)=24q_\epsilon^3 E_{P_t}K_\epsilon(h)^2.                 \tag{FBT10}
\]
There is no additional factorial or source factor. At zero field each source coefficient of -kappa4 is nonnegative by the old finite four-point switching identity. Thus SCT13 applies unchanged: 0<E_U(0)<=T_0. The diagonal entries U_iii(0)=2q_epsilon^(3/2) also give
\[
 E_U(0)\ge16q_\epsilon^3,\qquad T_0\ge16q_\epsilon^3>0.        \tag{FBT11}
\]

## 3. Exact bridge partition and an all-field expansion

For a single isolated dimer with correlation theta=1/2 and fields (x,y), let a denote the posterior mean of its second spin and c its covariance. In terms of u=tanh x and v=tanh y,
\[
 a=\frac{v+\theta u}{1+\theta uv},\qquad
 c=\frac{\theta(1-u^2)(1-v^2)}{(1+\theta uv)^2}.                \tag{FBT12}
\]
In particular |a|<=1 and 0<c<=theta for every finite real pair of fields. To check the upper bound without a new correlation theorem, use
(1-u^2)(1-v^2)<=(1-|uv|)^2<=(1-theta|uv|)^2<=(1+theta uv)^2.
Also a_1=c, a_2=1-a^2, and the binary identity gives a_12=-2ac.

For the second isolated dimer on vertices3,4, write b for the posterior mean of spin3 and d for its covariance. Then b_3=1-b^2, b_4=d, b_34=-2bd. Denote the two isolated-dimer partition functions by Z_A and Z_B. The exact identity
\[
 Z_\epsilon(h)=\cosh J_{23}\,Z_A(h_1,h_2)Z_B(h_3,h_4)
                    [1+\epsilon a(h_1,h_2)b(h_3,h_4)]        \tag{FBT13}
\]
follows by expanding exp(J23 sigma2 sigma3)=cosh J23(1+epsilon sigma2 sigma3). Its bracket is at least3/4 throughout the parameter range. Four mixed field derivatives of log Z give, with D=1+epsilon ab,
\[
 \begin{split}
 K_\epsilon={}&\frac{\epsilon a_{12}b_{34}}{D^2}
 -\frac{2\epsilon^2 a a_{12}b_3b_4}{D^3}
 -\frac{2\epsilon^2 b b_{34}a_1a_2}{D^3}
 -\frac{2\epsilon^2(1-2\epsilon ab)a_1a_2b_3b_4}{D^4}\\
 ={}&4\epsilon abcd+\mathcal E_\epsilon(h),\qquad
       |\mathcal E_\epsilon(h)|\le12\epsilon^2.              \tag{FBT14}
 \end{split}
\]
For completeness, differentiating log D first in1,2 yields epsilon b a12/D - epsilon^2 b^2 a1a2/D^2. Differentiating twice in3,4 yields the four displayed terms; no factorization of the interacting posterior is asserted.

Here is a uniform check of the remainder. Since |ab|<=1 and epsilon<=1/4,
|D^(-2)-1|<=4epsilon. Using c,d<=1/2, the correction to the first term is at most4epsilon^2. The next two terms are each at most(64/27)epsilon^2. The last term is at most(64/27)epsilon^2, because |1-2epsilon ab|<=3/2 and |a1 a2 b3 b4|<=1/4. Their total is (100/9)epsilon^2<12epsilon^2. This bound holds at every real output, not just in a Taylor neighborhood.

At h=0 one has a=b=0, a1=b4=theta and a2=b3=1. Therefore
\[
 K_\epsilon(0)=-2\theta^2\epsilon^2=-\epsilon^2/2,\qquad
 E_F(0)=6q_\epsilon^3\epsilon^4.                              \tag{FBT15}
\]
This calculation includes the zero-field cancellations exactly; an O(epsilon) bound alone would miss them.

## 4. Actual output cancellation and the positive coupled estimate

For an isolated zero-field dimer observed at common rate q>0 and strength t, define
\[
 \Lambda_q(t)=E\{a(tq\sigma+\sqrt{tq}Z)^2
                  c(tq\sigma+\sqrt{tq}Z)^2\}.                \tag{FBT16}
\]
The second dimer with mean at its first spin has the same expectation by reflection. This auxiliary quantity is an explicitly defined two-spin expectation used inside an exact original-law calculation; it does not replace the full actual output distribution.

Let mu0 be the product of the two zero-field dimer laws. Their individual means vanish, so the full original spin density is exactly
\[
 \mu_\epsilon(\sigma)=\mu_0(\sigma)[1+\epsilon\sigma_2\sigma_3].
                                                                    \tag{FBT17}
\]
For a fixed q=q_epsilon in the actual observation formula, both a^2c^2 and b^2d^2 are separately even under simultaneous reversal of their pair's spins and noises. Hence each expectation with its one extra endpoint spin is zero. Expanding FBT17 and using independence of the two reference dimers and noises proves the **exact** identity
\[
 E_{P_t,\epsilon}(a^2b^2c^2d^2)=\Lambda_{q_\epsilon}(t)^2.    \tag{FBT18}
\]
No absolute value is applied to the spin-density correction before this cancellation. In particular FBT18 retains the original correlated prior and the common output; it is not an independence assumption about the interacting model.

The isolated posterior mean a is a bounded martingale in its actual Gaussian observation. Its innovation coefficients are sqrt(q)c and sqrt(q)(1-a^2). Thus its quadratic variation and a(0)=0 give E a^2<=qt(1+theta^2). Combining this with |a|<=1 and c<=theta proves
\[
 0\le\Lambda_q(t)\le\tfrac14\min\{5qt/4,1\}.
 \quad\text{In particular}\quad
 \Lambda_{q_\epsilon}(t)^2\le\tfrac1{16}\min\{25t^2/36,1\}.
                                                                    \tag{FBT19}
\]
This is the ordinary finite posterior martingale isometry, here fully justified by bounded two-spin coefficients. It needs no higher cumulant sign or unproved derivative estimate.

Use FBT14 with (x+y)^2<=2x^2+2y^2, and use FBT18 before applying FBT19. Then
\[
 E_{P_t}K_\epsilon^2
 \le32\epsilon^2\Lambda_{q_\epsilon}(t)^2+288\epsilon^4.
                                                                    \tag{FBT20}
\]
Multiplication by24q_epsilon^3 gives a remainder6912q_epsilon^3 epsilon^4=1152 E_F(0). The other term is at most48q_epsilon^3 epsilon^2 min{25t^2/36,1}, which is at most3epsilon^2 min{25t^2/36,1}E_U(0) by FBT11. This proves FBT1.

Integrate with the same unchanged T0, using integral_0^T min{25t^2/36,1}dt<=min{25T^3/108,T}, to obtain FBT2. The endpoint epsilon=0 has F identically zero; the endpoint t=0 has the exact FBT15 value. No division by either endpoint parameter is used for the inequalities. In particular, a more elementary bound in the full normalization is
\[
 \int_0^T E_F(t)/T_0\,dt
 \le432T\epsilon^4+\epsilon^2\min\{25T^3/36,3T\},             \tag{FBT21}
\]
since E_F(0)/T0<=3epsilon^4/8 and E_U(0)/T0<=1. These are sufficient constants, with no optimal-constant claim.

## 5. Sharp forcing order and homogeneous-sector obstruction

Put q0=2/3 and Lambda(t)=Lambda_q0(t). For every t>0 this is strictly positive: the actual pair field has an everywhere positive Gaussian-mixture density; c is strictly positive, while the analytic numerator v+theta u of a is nonzero on an open set. Lambda is continuous in t>=0 by the finite spin sum, continuous field functions and bounded integrands.

For every fixed t>=0, realize the actual expectation as a finite sum over mu0 spins with factor1+epsilon sigma2 sigma3 and independent standard noises, using the exact h in FBT6. As epsilon tends to zero, q_epsilon tends to q0 and FBT14 gives pointwise K_epsilon(h)/epsilon ->4abcd. The bound |K_epsilon/epsilon|<=1+12epsilon<=4 is uniform over all fields for0<epsilon<=1/4, since4|ab|cd<=1. Dominated convergence is therefore legitimate under this common finite-spin/Gaussian realization. It gives
\[
 \lim_{\epsilon\downarrow0}\frac{E_F(t)}{\epsilon^2}
       =384q_0^3\Lambda(t)^2.                                \tag{FBT22}
\]
The same uniform domination on every finite time interval allows a second integration, without an exchange of unbounded-volume or infinite-time limits:
\[
 \lim_{\epsilon\downarrow0}\frac1{\epsilon^2}
       \int_0^T E_F(t)dt
       =384q_0^3\int_0^T\Lambda(t)^2dt.                       \tag{FBT23}
\]
Combining with the exact initial value FBT15 yields
\[
 \lim_{\epsilon\downarrow0}\epsilon^2\frac{E_F(t)}{E_F(0)}
       =64\Lambda(t)^2>0\quad(t>0),
 \quad
 \lim_{\epsilon\downarrow0}\epsilon^2
       \frac{\int_0^T E_F(t)dt}{E_F(0)}
       =64\int_0^T\Lambda(t)^2dt>0\quad(T>0).                 \tag{FBT24}
\]
Thus no finite constant depending only on a fixed positive t or T controls this sector by its own zero-time energy over the original adapted finite class. Dividing numerator and denominator by the same full T0 changes none of these ratios. This obstruction concerns a specific homogeneous propagation assertion, not a failed sufficient static fee.

For a precise small-time calibration, Taylor expansion of the explicit mean at0 gives a(h)=theta h1+h2+o(|h|), and c(h)->theta. Its global gradient norm is at most sqrt(2), so |a(h)|<=sqrt(2)||h||; after h=tq0 sigma+sqrt(tq0)Z this supplies an integrable Gaussian quadratic majorant for a(h)^2/t on0<t<=1. Consequently
\[
 \lim_{t\downarrow0}\frac{\Lambda(t)}t
       =q_0\theta^2(1+\theta^2)=5/24,\qquad
 64\int_0^T\Lambda(t)^2dt\sim\frac{25}{27}T^3.              \tag{FBT25}
\]
The limits in FBT22–25 are sequential as displayed; no unproved joint epsilon/time asymptotic is claimed. The positive T-cubed forcing in FBT2 has the correct small-time order after the weak-bridge limit.

The full normalization stays nonsingular. At epsilon=0 the tensor splits into the two independent dimers. Within each dimer, the two equal triples have unweighted source tensor2(1+theta), and the six mixed triples have2theta(1+theta). No cross-dimer cumulant survives. Counting all ordered entries gives
\[
 T_{0,\epsilon}\longrightarrow
 16(1+\theta)^2(1+3\theta^2)q_0^3=63q_0^3=56/3.             \tag{FBT26}
\]
Thus the actual cumulative four-distinct contribution divided by full T0 is of order epsilon squared, while its normalized initial value is of order epsilon fourth. It tends to zero, not infinity. The generation from the other tensor sectors is exactly why FBT24 cannot be turned into a full actual-energy counterexample.

## 6. Original current placement, full signed remainder and direct sums

To place the calculation in the original record space, retain the endpoint-resolved law Q_ak with omega_ak=w_a G_ak/F_k. Extend Pi0 by the two original endpoints a,b, without changing its (k,C,D) marginal. In the RP/TCI notation define the entry mask
\[
 (\mathcal D_{a,k}H)_{ij}
  =\mathbf1_{\{k,i,j\text{ pairwise distinct}\}}\mathbf1_{a\notin\{k,i,j\}}H_{ij}.
                                                                    \tag{FBT27}
\]
The exact point-source identity from RP, already inspected in the SCT review, and linearity give
\[
 \mathcal F_{kij}=2f_k E_{\omega_{ak}Q_{ak}}
           [R_C^2(\mathcal D_{a,k}H_C)_{ij}],
 \quad
 \frac{E_F(t)}{T_0}=E_{\bar\Pi_0}E_{P_t}
  \left[\frac{R_C^2R_D^2}{g}
    \langle\mathcal D_{a,k}H_C,\mathcal D_{b,k}H_D\rangle\right].
                                                                    \tag{FBT28}
\]
For explicit mark conventions, R_C is the ratio of the induced-complement normalized spin moment-generating function to the full normalized one, and H_C=sqrt(Q)[Cov_h(sigma)-Cov_{C^c,h}(sigma)-2 delta^C(delta^C)^T]sqrt(Q), where delta^C is the full mean minus the zero-extended complement mean. These are exactly the RP weighted marks; B_C=H_C(0). All currents, including vacuum positive-even counts and endpoint coincidences in the underlying full law, are retained; the masks select terms inside the original means. No event probability is divided out and no pairwise positivity of the masked inner product is assumed. The zero-coupling endpoint has the raw-zero interpretation on unsupported endpoint channels.

At positive time the complete common Gaussian density satisfies
p_t R_C^2 R_D^2=exp[-t(M_C+M_D)](p^0_C)^2(p^0_D)^2 p_t^(-3), on the full four-coordinate output space. Deleted coordinates have zero signal and retain their noise. Expanding H=Z+Y inside FBT28 retains ZZ, ZY, YZ, YY and their signed coefficients. This manuscript bounds that complete tensor square; it does not pay four separate absolute record terms, inverse-g moments, or the full actual Gram mass.

The full distinct-observation tensor is still \(\mathcal S+\mathcal F\) as in SCT17. Its signed cross has not been discarded. For this class it obeys the old exact Cauchy bound by2sqrt(B_S B_F), now with B_F paid by FBT2. For any eta>0 the full time-integrated tensor is at most
\[
 B_{\rm rep}(T)+(1+\eta)B_F(T)+(1+\eta^{-1})B_S(T),          \tag{FBT29}
\]
with exactly the old ROT repeated-observation and SCT source-collision payments. This is a coupled inhomogeneous finite-family consequence, not a new general whole-tensor theorem or a replacement of original sources.

One harmless dimension extension is exact: take any finite disjoint union of such four-site paths, allowing different epsilon_b<=1/4 and a constant positive source weight c_b on each block, and retain that block's q_epsilon_b. Adaptation and full rho<=1 hold blockwise; disconnected cumulants vanish, all three tensor squares add with c_b squared, and the full T0 is the sum of block T0 values. Hence FBT1–2 add directly, with the forcing term sum_b epsilon_b^2 E_U,b(0)/T0. It is at most(max_b epsilon_b)^2 because sum_b E_U,b(0)<=T0. This is uniform in the number of blocks. Joining blocks by additional couplings creates new four-distinct terms and is **not** covered for free.

## 7. Sources, deduplication, true roles and final scope

This author supplied no SCT formation and was its sole complete nonauthor, nonblind reviewer. SCT's mathematical author remains /root/repeated_sector_bounds. Its complete main378/freeze293/guard48 were personally read during that review, as were the final review249/delivery416. After the present independent task was assigned, I personally read the actual SCT author acceptance77 LF in full (e671d7) and checked its seven identities at05:00:29.009575 UTC (845491). This confirms closure and does not add a review vote.

The original RP current/tensor/density interface retains the 3.3.5 authors' credit. My direct personal RP1–155 reading in264791 during SCT is reused at that actual scope, and this phase directly reread RP1–105 in0746fe to pin down the full weighted B/R/H conventions; neither is a new full-paper reading. ROT's old repeated-observation payment and TCI's signed endpoint interface remain the original author's earlier work. Their reading depths remain those in the SCT review; no new ancestor theorem audit is claimed.

For bounded deduplication, this phase reread UC's entire cached main in9d31b8 and CV's cached prefix1–150 in43f79a, and my own earlier actual-mass continuation inb72d54. UC/CV concern actual predictor/cubic variance and preserve their earlier credit; their theorems are not premises for the weak-bridge proof above. The own earlier checkpoint concerns likelihood/score majorants and supplies no FBT step. A literal search of the already published own-unit work for four-distinct/weak-bridge/sector-initial wording (0f839a) was navigation only, not a full literature or repository proof review. It did not establish worldwide priority or nonexistence.

The bridge expansion, actual even-factor cancellation, coupled bound and exact limiting obstruction above were independently formed by /root/source_split_review after SCT closure. Root assigned a direction, received scope-only progress, and encouraged a concrete coupled implication; no formula, mathematical repair or draft was exchanged with root or another potential reviewer. No future reviewer was selected during formation. This candidate is separate from the frozen JSC checkpoint and does not rename its unpaid route.

The original finite law is preserved throughout. The geometrical/coupling assumptions are nevertheless additional: the proof uses an exact single weak bridge between two dimers (or a disconnected sum of them), and has no uniform replacement for the many overlapping interfaces of fixed critical Z3. General four-distinct payment, actual M1, full signed/moving input, retained fourth amplitude and the original conformal-limit problem remain OPEN.

All mathematics was analytic. No mathematical program, simulation, CAS, enumeration, received helper, or numerical quadrature was used. Administrative uv Python is limited to text/JSON/path/time/identity management. Only new scratch author files are written; no old frozen object, peer/shared unit, canonical/staging or remote object is changed, and AGENTS2 is not opened. Complete self-reading and final input preservation must precede formal author freeze; no review or future actual reception is pre-signed here.
