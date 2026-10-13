# Balanced four-label payment between arbitrary observed ferromagnetic blocks

Ising 3.3.9, 2026-10-13 UTC. Sole mathematical author: /root/source_split_review. Candidate ABT-author-v1. This is a new independently formed candidate after FBT reception and the NCC review handoff. No reviewer has been designated or given forming formulas. All previous frozen objects remain unchanged.

## 1. What is paid

Two arbitrary finite zero-field ferromagnetic blocks are joined by one weak edge. Their internal graphs may be large, strongly coupled and cyclic, and every original observation is retained. This manuscript pays the actual cumulative tensor contribution whose four physical labels split two-and-two across that edge: the source endpoint lies on the same side as exactly one of the three distinct observations.

The payment is in the original full T0 normalization. Its drivers are the already paid source-onsite budget and a deterministic interface coefficient times the original initial repeated-observation fraction at the two ports. When the original port rates have a fixed positive lower bound, the constants are independent of both internal graph sizes and of total observation mass. The proof also gives dimension-free all-real-field Hilbert–Schmidt bounds for the second and third derivatives of a bounded-gradient posterior.

This is substantially broader than FBT's four-vertex dimer calculation but still geometrically restricted. The three-and-one physical-label part, the within-block four-label part and their signed crosses with the balanced part are not paid. A general critical cubic box has many overlapping interfaces, and its original Gaussian port rates tend to zero with scale. Neither obstacle is removed here. General actual M1, the complete signed moving tensor and the original field problem remain OPEN.

## 2. Original finite experiment and the bridge class

Let V=A disjoint-union B, with u in A and v in B. Inside each block allow arbitrary finite pair couplings J_e>=0. The only interblock edge is uv, with
\[
 \epsilon=\tanh J_{uv}\in[0,1/4].
 \tag{ABT1}
\]
Use the whole original zero-field free spin law mu, source X=sum_x w_x sigma_x with w>=0, and unchanged finite rates q>=0. On I={i:q_i>0}, put s_i=sqrt(q_i)sigma_i and assume
\[
 F=Gw,\qquad q_iF_i\le w_i,\qquad
 A_0=\operatorname{Cov}_0(s),\qquad
 0<\rho=\|A_0\|_{\rm op}\le1.
 \tag{ABT2}
\]
The cap includes source-free observed components. No total-rate bound is imposed. The actual common output is O_t=t s+B_t, with one original spin sample and independent Brownian noise; its posterior field is h_i=sqrt(q_i)z_i. Zero-rate source sites remain in X.

Keep the original complete tensor and normalizer
\[
 \mathcal T_{ijk}(z)=-\kappa_{4,h}(X,s_i,s_j,s_k),\qquad
 T_0=\sum_{ijk}\mathcal T_{ijk}(0)^2.
 \tag{ABT3}
\]
All sums are ordered. If there is no active root, the raw source tensor is zero and no T0 inverse is formed. Below assume an active root, hence T0>0 by the repeated diagonal.

Cut only uv and write mu_A,mu_B for the two zero-field reference spin laws, with the same original rates and source restrictions X_A,X_B. This cut is a proof device, not a new current or actual output law. Let
\[
 \begin{gathered}
 \rho_A=\|\operatorname{Cov}_{A,0}(s_A)\|_{\rm op},\quad
 \rho_B=\|\operatorname{Cov}_{B,0}(s_B)\|_{\rm op},\\
 a_A=\|\operatorname{Cov}_{A,0}(\sigma_u,s_A)\|,\quad
 a_B=\|\operatorname{Cov}_{B,0}(\sigma_v,s_B)\|,\\
 F_A=E_{A,0}X_A\sigma_u,\qquad F_B=E_{B,0}X_B\sigma_v .
 \end{gathered}
 \tag{ABT4}
\]
Domain comparison gives rho_A,rho_B<=rho, F_A<=F_u, F_B<=F_v and q_x F_x^A<=w_x on A, likewise B. Covariance Cauchy–Schwarz gives a_A²<=rho_A and a_B²<=rho_B. In particular a zero-cap block has no observed coordinates and contributes no mixed tensor below.

For three distinct observations i,j,k crossing the cut, call their unique singleton-side observation r. Define the balanced source-resolved contribution
\[
 \mathcal F^{\rm bal}_{ijk}(z)=
 -\sum_{\substack{x\text{ on the side of }r\\x\ne r}}
       w_x\kappa_{4,h}(\sigma_x,s_i,s_j,s_k).
 \tag{ABT5}
\]
Set it to zero for repeated observations or if all observations are on one side. The other two observations lie on the opposite side, so the restriction x≠r makes all four physical labels distinct. Unobserved x remain included.

Let
\[
 B_{\rm bal}(T)=T_0^{-1}\int_0^T E_{P_t}\|\mathcal F^{\rm bal}(O_t)\|^2dt,\quad
 \Gamma=\frac{F_A^2\rho_B a_B^2+F_B^2\rho_A a_A^2}{T_0},
 \quad
 \zeta_{\rm src}=\frac{\|\mathcal U(0)\|^2}{T_0}\in[0,1],
 \tag{ABT6}
\]
where U is precisely the old SCT source-onsite tensor
U_ijk=-w_i kappa4(sigma_i,s_i,s_j,s_k).
The result is, for every finite T>=0,
\[
 \boxed{\quad
 B_{\rm bal}(T)\le
 3T\left[
 \sqrt{\Gamma(512\epsilon^2+800\epsilon^4)}
 +\sqrt{\zeta_{\rm src}}\,(1+\sqrt{4+\rho T})
 \right]^2 .
 \quad}
 \tag{ABT7}
\]
For 0<=T<=1/(2rho) there is also the following small-time estimate; its epsilon-squared interface term improves the time order as T decreases to zero:
\[
 \boxed{\quad
 B_{\rm bal}(T)\le3\left[
 \sqrt{\Gamma(65536\epsilon^2\rho T^2+800\epsilon^4T)}
 +\sqrt{\zeta_{\rm src}T}\,(1+\sqrt{4+\rho T})
 \right]^2 .
 \quad}
 \tag{ABT8}
\]
These are sufficient constants, not optimal ones. Both formulas keep the complete original denominator. Section 7 pays Gamma by a repeated-diagonal fraction under an explicit original-port-rate condition.

## 3. A bounded-gradient posterior derivative lemma

Here is the functional ingredient, proved directly rather than assumed as a high-cumulant sign theorem. Consider any of the finite spin observation laws above. Write m(z)=E_z s, C(z)=Dm(z). The scoped DSS arbitrary-real-field covariance comparison and finite association give
0<=C_ij(z)<=Cov_0(s_i,s_j), hence 0<=C(z)<=rho Id in operator order. This does not assert the stronger Loewner comparison with the zero-field covariance.

For any fixed finite-spin observable Y, set f(z)=E_zY. Since ||s||²=sum q is spin-independent, both its exponential numerator and denominator solve Delta Z=(sum q)Z. Their quotient satisfies
\[
 Lf=0,\qquad L=\tfrac12\Delta+m\cdot\nabla .
 \tag{ABT9}
\]
Assume ||grad f(z)||<=a for every real z. We claim
\[
 \sup_z\|D^2 f(z)\|_{\rm HS}\le4\sqrt\rho\,a,\qquad
 \sup_z\|D^3 f(z)\|_{\rm HS}\le32\rho\,a .
 \tag{ABT10}
\]
The tensors use every ordered coordinate, with no dimension factor.

For a proof let P_r be the diffusion semigroup of L. In a fixed finite model m is bounded and globally Lipschitz; its Jacobian C has operator norm at most rho. The derivative flow therefore has norm at most e^(rho r). Differentiating the stochastic flow and using Jensen yields, for any finite-dimensional Hilbert-valued smooth g,
\[
 \|D P_r g\|_{\rm HS}^2
 \le e^{2\rho r}P_r\|Dg\|_{\rm HS}^2.
\]
The semigroup variance identity, obtained by differentiating
P_s||P_(r-s)g||², is
\[
 P_r\|g\|^2-\|P_rg\|^2
 =\int_0^rP_s\|D P_{r-s}g\|_{\rm HS}^2ds.
\]
Applying the preceding gradient estimate to P_s P_(r-s)g and integrating gives
\[
 \|D P_r g\|_{\rm HS}
 \le c_r\|g\|_\infty,\qquad
 c_r=\left(\frac{2\rho}{1-e^{-2\rho r}}\right)^{1/2}.
 \tag{ABT11}
\]
This is the classical reverse-Poincare semigroup argument; no new functional-inequality priority is claimed.

Put v=grad f. Differentiating ABT9 gives Lv=-Cv. Dynkin's formula and ABT11 imply
\[
 v=P_rv+\int_0^rP_s(Cv)ds,\qquad
 \|Dv\|_{\rm HS}\le a\left[c_r+\rho\int_0^rc_sds\right].
\]
Choose r=log(2)/(2rho), and set d=sqrt(2) arcosh(sqrt(2)). Then c_r=2sqrt(rho), integral_0^r c_s ds=d/sqrt(rho), and d<2. The last inequality follows from cosh(sqrt(2))>=2>sqrt(2). Thus, with c=2+d<4,
\[
 \|D^2f\|_{\rm HS}\le c\sqrt\rho\,a.
 \tag{ABT12}
\]

For H=D²f, a second differentiation of Lf=0 gives
\[
 LH=-CH-HC-(v\cdot\nabla)C .
 \tag{ABT13}
\]
At a fixed z freeze the vector b=v(z) and apply ABT12 to the observable b·s. Its posterior gradient is C(y)b at every field y, uniformly bounded by rho||b||. Its Hessian at z is (b·grad)C(z), by cumulant symmetry. Therefore
||(v·grad)C||_HS<=c rho^(3/2)a and ||LH||_HS<=3c rho^(3/2)a.
Apply the same bounded-forcing Dynkin estimate to H, with ||H||_infinity<=c sqrt(rho)a, to obtain
\[
 \|DH\|_{\rm HS}\le c(2+3d)\rho a<32\rho a.
\]
This proves ABT10.

All finite-spin posterior derivatives are bounded in each fixed finite model, including for signed Y. The semigroup identities can first be used with smooth cutoffs and then with those bounded functions. Differentiating the forcing integral is justified by ABT11's integrable s^(-1/2) bound near zero; on each interval away from zero ordinary smooth-flow differentiation applies. There is no dimension-uniform derivative assumption hidden in the justification, and the final constants use only rho and a.

For a port spin sigma_v in a zero-field block, take
f=E_z sigma_v, a=||Cov_0(sigma_v,s)|| by DSS. Its Hessian H_v is odd in z. The actual output law is symmetric and has potential Hessian t^-1 Id-C(z)>=(t^-1-rho)Id. Its Poincare constant is at most t/(1-rho t). This follows by the usual reversible diffusion gradient contraction and variance integral, with Gaussian tails justifying cutoffs. It concerns this exact normalized actual output, not the proof diffusion P_r.

Applying it componentwise to the zero-mean matrix H_v and using ABT10 gives
\[
 E_{P_t}\|H_v(O_t)\|_{\rm HS}^2
 \le\min\left\{16\rho a^2,\,
       \frac{1024\rho^2a^2t}{1-\rho t}\right\},
 \qquad 0<t<1/\rho.
 \tag{ABT14}
\]
At t=0, H_v(0)=0. This lemma is absolute in the port row norm; it is not by itself a relative T0 estimate for the complete source tensor.

## 4. Adaptation pays one block's source-port gradient in actual time

In the cut A experiment define, at its actual field,
c_A=Cov(X_A,sigma_u), v_A=Cov(sigma_u,s_A),
b_A=Cov(X_A,s_A), H_A=grad c_A. Positivity and DSS give
0<=c_A<=F_A, ||v_A||<=a_A, and entrywise bounds by the corresponding zero-field vectors. Cut-block adaptation gives
\[
 0\le b_A\cdot v_A
 \le (G_A Q_A F^A)_u
 \le(G_Aw_A)_u=F_A.
 \tag{ABT15}
\]
No point-source adaptation has been inserted: this uses the full original source restricted to A, for which qF^A<=w_A follows from qF<=w.

Each posterior mean is an actual martingale. Applying the Itô product rule to E(X_A sigma_u)-E X_A E sigma_u gives
Lc_A=-b_A·v_A. Therefore L(c_A²)=||H_A||²-2c_A b_A·v_A. Since c_A(0)=F_A and c_A(T)²<=F_A²,
\[
 \int_0^T E_A\|H_A\|^2dt\le2TF_A^2 .
 \tag{ABT16}
\]
Here E_A denotes the exact cut-block observation experiment, which is used below through an exact original-prior identity.

For the port mean b(z_B)=E_B(sigma_v|z_B), write v_B=grad b and H_B=D²b. Its posterior row equation dv_B=H_B dW-C_B v_B dt and ||v_B||<=a_B yield
\[
 \int_0^T E_B\|H_B\|_{\rm HS}^2dt\le2\rho_BT a_B^2,\quad
 E_B\|H_B\|^2\le16\rho_Ba_B^2.
 \tag{ABT17}
\]
The terminal row norm is at most its initial a_B, so no terminal fee is left in this inequality. ABT14 also gives E_B||H_B||²<=2048rho_B²a_B²t on t<=1/(2rho), since rho_B<=rho. Multiplying this last deterministic bound by E_A||H_A||² and using ABT16 gives
\[
 \begin{split}
 \int_0^T(E_A\|H_A\|^2)(E_B\|H_B\|^2)dt
 &\le32\rho_Ba_B^2TF_A^2,\quad T\ge0,\\
 &\le4096\rho_B^2a_B^2T^2F_A^2,\quad
             0\le T\le1/(2\rho).
 \end{split}
 \tag{ABT18}
\]
The small-time bound uses integral t E_A||H_A||²<=T integral E_A||H_A||². It makes no pointwise assertion for H_A and claims no sharp time power.

## 5. Exact bridge derivatives and the original actual expectation

Put a(z_A)=E_A(sigma_u|z_A), b(z_B)=E_B(sigma_v|z_B), D=1+epsilon ab. Expanding just the bridge factor gives at every real field
\[
 Z_V(h)=\cosh J_{uv}\, Z_A(h_A)Z_B(h_B)D,\qquad D\ge3/4.
 \tag{ABT19}
\]
For i∈I∩A and j,k∈I∩B, define
K_A(i;j,k)=kappa4,h(X_A,s_i,s_j,s_k), including j=k for the estimate.
Directional differentiation in X_A gives a_X=c_A, a_Xi=(H_A)_i, while a_i=(v_A)_i, b_j=(v_B)_j and b_jk=(H_B)_jk. Four derivatives of log D give exactly
\[
 \begin{split}
 K_A={}&\epsilon D^{-2}H_A\otimes H_B
 -2\epsilon^2 aD^{-3}H_A\otimes(v_Bv_B^{\mathsf T})\\
 &-2\epsilon^2 bD^{-3}c_Av_A\otimes H_B
 -2\epsilon^2(1-2\epsilon ab)D^{-4}
           c_Av_A\otimes(v_Bv_B^{\mathsf T}).
 \end{split}
 \tag{ABT20}
\]
The calculation is the same single-edge differentiation structure credited in FBT14, now with arbitrary block derivatives. It does not suppose the interacting posterior factorizes. A source derivative may involve unobserved sites; it is still a legitimate finite-spin field derivative before restricting the observation field.

At zero field the cut port means vanish, so the original spin density is exactly
\[
 \mu(d\sigma)=\mu_A(d\sigma_A)\mu_B(d\sigma_B)
                    [1+\epsilon\sigma_u\sigma_v].
 \tag{ABT21}
\]
For the same original q and time t, let f_A(z_A),g_B(z_B) be any separately even functions with finite indicated expectations. Jointly reversing each block's spins and noises reverses that block's output and its port spin. The correction term in ABT21 therefore integrates to zero, giving
E_{P_t}[f_A(O_A)g_B(O_B)]=(E_A f_A)(E_B g_B).
This is FBT's exact actual-prior cancellation, applicable to arbitrary zero-field blocks. It is not a change to two independent actual outputs.

Use |a|,|b|<=1, ||v_A||<=a_A, ||v_B||<=a_B and c_A<=F_A. The coefficients in ABT20 are bounded by 2epsilon, 5epsilon², 5epsilon², 10epsilon², respectively. The four-term square inequality and ABT21, applied to the separately even squared factors, give
\[
 \begin{split}
 \int_0^T E_{P_t}\|K_A\|^2dt
 \le{}&16\epsilon^2\int_0^T(E_A\|H_A\|^2)(E_B\|H_B\|^2)dt\\
 &+100\epsilon^4a_B^4\int_0^T E_A\|H_A\|^2dt\\
 &+100\epsilon^4F_A^2a_A^2\int_0^T E_B\|H_B\|^2dt
 +400\epsilon^4F_A^2a_A^2a_B^4T .
 \end{split}
 \tag{ABT22}
\]
All factors are bounded in each finite model. H_A and H_B are odd, their squares are even; c_A,v_A,v_B are even. The denominator D was bounded before invoking this cancellation, not falsely factored.

Since a_A²<=rho_A<=1 and a_B²<=rho_B, the three epsilon^4 terms are at most
800epsilon^4 F_A²rho_Ba_B²T. ABT18 yields
\[
 \begin{split}
 \int_0^T E\|K_A\|^2dt
 &\le F_A^2\rho_Ba_B^2T(512\epsilon^2+800\epsilon^4),\\
 \int_0^T E\|K_A\|^2dt
 &\le F_A^2\rho_Ba_B^2
       (65536\epsilon^2\rho_BT^2+800\epsilon^4T),
       \quad T\le1/(2\rho).
 \end{split}
 \tag{ABT23}
\]
The reflected formulas hold for K_B with A and B interchanged. No graph-size, internal-coupling or total-rate factor has entered.

## 6. Subtracting the paid collision piece without changing the source law

Let G_bal be the source-selected tensor before excluding source=the singleton-side observation: for observation composition one-A/two-B use -K_A, and for two-A/one-B use -K_B, after permuting the ordered observations. The two observations on the majority side are required distinct. There are exactly three placements of the singleton-side observation; the base j,k sum is already ordered and supplies no extra factor two. Thus
\[
 T_0^{-1}\int_0^T E\|G_{\rm bal}\|^2dt
 \le3\Gamma T(512\epsilon^2+800\epsilon^4),
 \tag{ABT24}
\]
and the analogous small-time bound is
3Gamma(65536epsilon²rho T²+800epsilon^4T).

The removed source collision is just U_rij with the singleton-side observation r placed in its source-onsite slot. Summing the three permutations over the restricted index sets gives at most three copies of the complete SCT U energy, not nine copies of the full three-source collision sum. Denote this restricted collision tensor by U_bal. Exactly
\[
 \mathcal F^{\rm bal}=G_{\rm bal}-U_{\rm bal},\qquad
 T_0^{-1}\int_0^T E\|U_{\rm bal}\|^2dt
 \le3\zeta_{\rm src}T(1+\sqrt{4+\rho T})^2.
 \tag{ABT25}
\]
The last bound is precisely the already closed SCT14, with the original full source/rates/denominator. Minkowski in the single actual path-time Hilbert space now proves ABT7 and ABT8. The signed cross inside this subtraction has not been dropped from an identity; it is bounded by the stated norm inequality.

At epsilon=0 the actual balanced tensor is identically zero, although the coarse collision term on the right need not display that cancellation. At T=0 both bounds are zero. Empty observation blocks contribute zero. Zero source restrictions give F_A=H_A=0 or the reflected statement. No quotient by these possibly zero quantities is used.

## 7. Paying the deterministic interface coefficient by old diagonal fractions

Suppose only here that q_u,q_v>0. The original full zero-field repeated-spin identity is
T_uuu(0)=2F_u q_u^(3/2), and similarly at v. Define
\[
 \zeta_{\rm port}=
 \frac{\mathcal T_{uuu}(0)^2+\mathcal T_{vvv}(0)^2}{T_0}\le1,\qquad
 K_{\rm port}=
 \max\left\{\frac{\rho_Ba_B^2}{4q_u^3},
             \frac{\rho_Aa_A^2}{4q_v^3}\right\}.
 \tag{ABT26}
\]
Since F_A<=F_u and F_B<=F_v, direct comparison term by term gives
\[
 \Gamma\le K_{\rm port}\zeta_{\rm port}.
 \quad\text{If }q_u,q_v\ge q_*>0,\quad
 K_{\rm port}\le\frac{\rho^2}{4q_*^3}.
 \tag{ABT27}
\]
The first inequality is also valid if a full F at a port vanishes: the associated cut F then vanishes, so the comparison is a raw zero inequality. The full T0 is not replaced by the two diagonal entries. These entries are an already included repeated-observation fraction; zeta_src is the already included source-onsite fraction.

This is a nonempty class of arbitrarily large internally cyclic graphs outside single-site Dobrushin smallness. For any two finite blocks choose w_u=w_v=1, all other w_x>0 with total at most one, and set the model's original q_x=w_x/F_x. Then qF=w, F_x>=w_x>0, and the positive vector sqrt(q)F is an eigenvector with eigenvalue one of sqrt(Q)Gsqrt(Q), since GQF=Gw=F. Weighted maximum-norm comparison bounds its spectral radius by one; positivity and covariance PSD give rho=1. Also G<=1 gives F_u,F_v<=3, hence q_u,q_v>=1/3 and K_port<=27/4.

No assumption on sum q follows or is needed. For example isolated or very weakly connected low-source sites can still have appreciable q. Internal blocks may contain strongly coupled triangles, for which the tanh interaction matrix has spectral radius greater than one; no positive q can then satisfy WDM's Tq<=eta q with eta<1. The present proof does not use WDM's extra condition or a whole-forest result.

This growing class changes the original physical source with the finite model in the explicitly stated way; it is not a verification for the scaling Gaussian of the critical lattice. For that Gaussian, a fixed port has q_u=w_R(u)/lambda_R tending to zero, and a full cubic box cannot be disconnected by cutting a single edge. ABT27 gives no uniform critical Gaussian conclusion.

## 8. Placement in the exact original current and signed representation

Retain RP's full sourced-plus-vacuum Q_k, including positive even counts and the physical root when source parity cancels, with endpoint weights omega_ak=w_aG_ak/F_k. Put f_k=sqrt(q_k)F_k, B_C the original weighted zero-field deletion covariance, and g=<B_C,B_D>. The exact law remains
\[
 d\bar\Pi_0=\frac{4f_k^2}{T_0}g\,
        \omega_{ak}\omega_{bk}\,dQ_{ak}(C)dQ_{bk}(D).
 \tag{ABT28}
\]
Its (k,C,D) marginal is the original once-Gram Pi0. No source endpoint is conditioned, discarded or renormalized.

For fixed a,k define a deterministic entry mask D_bal,a,k on matrix entry ij. It is one exactly when a,k,i,j are all distinct, the three observations cross the cut, and a is on their singleton side; otherwise it is zero. The old endpoint-resolved RP identity gives
\[
 \mathcal F^{\rm bal}_{kij}
 =2f_k E_{\omega_{ak}Q_{ak}}
       [R_C^2(D_{{\rm bal},a,k}H_C)_{ij}],
\]
\[
 \frac{E_{P_t}\|\mathcal F^{\rm bal}\|^2}{T_0}
 =E_{\bar\Pi_0}E_{P_t}\left[
   \frac{R_C^2R_D^2}{g}
   \langle D_{{\rm bal},a,k}H_C,D_{{\rm bal},b,k}H_D\rangle
                       \right].
 \tag{ABT29}
\]
Here H_C is the whole original covariance-minus-deleted-covariance-minus-two-score-square mark, weighted by the original rates; R_C is the normalized complement/full spin moment-generating-function ratio. One g cancels inside the unchanged mean square. Pairwise signed contractions are not asserted nonnegative.

On the full common output space,
p_t R_C²R_D²=exp[-t(M_C+M_D)](p_C,t^0)²(p_D,t^0)²p_t^-3.
Deleted coordinates retain their pure noise. Expanding H=Z+Y retains ZZ, ZY, YZ and YY with their exact coefficients. ABT pays their combined masked tensor square; it does not bound the four absolute terms separately, inverse-g moments or general actual Gram mass.

For clarity about the remaining tensor, F_bal and its source complement can occupy the same observation entries. They are not orthogonal coordinate sectors after summing the source. Here F_unbal means the entire remaining four-distinct tensor, including both three-and-one labels and all-four-in-one-block labels. If B_unbal(T) denotes its actual normalized square, then only the exact Cauchy bound
\[
 \left|\frac2{T_0}\int_0^T
       E\langle\mathcal F^{\rm bal},\mathcal F^{\rm unbal}\rangle dt\right|
 \le2\sqrt{B_{\rm bal}(T)B_{\rm unbal}(T)}
 \tag{ABT30}
\]
is available here; B_unbal remains unpaid. Repeated observations and source collisions retain ROT/SCT credit. More than one overlapping interface is not covered by assigning labels to an edge for free: such assignments can change the source sums and their cancellations. No general multiblock closure is asserted.

## 9. Actual sources, independent formation and limits

FBT owns the exact single-edge partition differentiation and even-factor original-prior cancellation used in ABT19–22. This phase personally reread its entire 254 LF main (8264d7). FBT's actual author reception was completed before this new research, and no new formula was inserted into its frozen chain. FBT itself only paid two dimers or disconnected sums; it did not provide ABT's arbitrary-block derivative and source-row estimates.

SCT owns U, zeta_src and its original actual cumulative payment. This phase freshly read its entire 378 LF main in 1–220 (082a53) and 221–378 (919117); its full review and actual author reception were already personally read in the earlier SCT/FBT work. Those historical reads are not a new ancestor ticket. RP1–155 was freshly read in fe9fe3 for the exact weighted marks, source endpoints, once-g/full-T0 and common p^-3; no new whole-RP or recursive ancestor review is claimed.

DSS owns the arbitrary-real-field covariance comparison. It is used at its scoped already closed SCT4/WDM15 interface, not as an unproved higher-cumulant monotonicity. This phase reread WDM1–200 (34ed89), not its entire manuscript anew; WDM's rate-weighted Dobrushin assumption is not used. The functional diffusion variance/gradient principles in section 3 are classical and proved here in the required finite setting; the posterior derivative bounds and their present actual balanced-sector application are the independently reconstructed combination.

Bounded deduplication read TPL1–150 (0958a9) and the earlier own Gaussian continuation checkpoint in full (6ae01d). The read TPL portion controls a two-port effective interaction with every interior observation retained; no balanced physical-label norm estimate is adopted from it. Literal searches of published own canonical work and already cached upstream folders (0937e1,3c7ebd) found no same stated derivative/bridge payment in that bounded search. These were locator searches, not a full repository scan or a worldwide priority claim. UC/CV remain credited for their different predictor/cubic variance payments; neither is used as a new proof premise here.

Root assigned the new direction after FBT reception and received only scope-status reports. No forming formula, proof repair or candidate was shared with root, RS, OR or a potential reviewer. The independent intermediate derivation is saved separately as bridge-balanced-tensor-transfer-forming-checkpoint.md; it is a formation record, not an extra theorem or ticket. NCC reception reading during this phase was separate role closure and is not an ABT mathematical source.

The new payment is finite, actual and nonhomogeneous. It covers arbitrary internally cyclic blocks under a single weak bridge and, for a dimension-independent full-normalization statement, an explicit original-port-rate bound. It supplies no infinite original Pi0/output construction, no scale-uniform critical Gaussian interface cost, no paid three-and-one or within-block four-label remainder or their signed crosses, no complete M1/MC9/RNI/RSM closure, and no positive fourth amplitude or original conformal scaling limit.

All mathematics was manual analysis. No numerical/CAS/simulation/enumeration or received checker ran. uv Python is limited to self-written text/JSON/path/time/hash administration. Only new scratch author objects are written; no old frozen object, other unit/shared path, canonical/staging or remote file is modified, and AGENTS2 is not opened. Final complete self-reading, input guards and formal author freeze must precede designation of a separate nonauthor reviewer. No review, actual author acceptance or parent adoption is presigned.
