# Independent formation checkpoint: balanced tensor transfer over a bridge

2026-10-13 UTC. Author /root/source_split_review. New independent formation after FBT real author acceptance and the complete NCC review handoff. No future reviewer has been designated, no forming formula has been exchanged, and this file is not a frozen or reviewed theorem. Root assigned only the next original actual four-distinct direction.

The candidate direction is a genuine single bridge between arbitrary finite zero-field ferromagnetic blocks, with every original observation retained. It targets only the source-resolved balanced two-plus-two physical-label sector, not every four-distinct contribution. Internal graphs may be large, strongly coupled and cyclic. A lower bound on the original bridge-port rates would make the resulting complete-T0 bound dimension independent; fixed critical Z3 does not have this geometry or that original Gaussian port-rate condition.

## 1. Functional estimate reconstructed by hand

For a finite constant-norm spin observation, put L=Delta/2+m.grad. Every posterior u(z)=E_z X satisfies Lu=0. Let C=Dm and assume 0<=C<=rho Id at every real field, rho>0. For v=grad u, Lv=-Cv. Suppose sup_z ||v(z)||<=A.

The diffusion semigroup P_r for this L has gradient estimate ||grad P_r f||²<=exp(2rho r) P_r||grad f||², since the derivative flow has operator norm <=exp(rho r). This applies componentwise to any finite-dimensional Hilbert-valued f, summing its squared gradients.

The carré-du-champ identity
P_r||f||²-||P_r f||² = integral_0^r P_s||grad P_(r-s)f||² ds
and the preceding gradient estimate imply
||grad P_r f|| <= c_r ||f||_infinity,
c_r=sqrt(2rho/(1-exp(-2rho r))).
No dimension factor occurs.

From v=P_r v+integral_0^r P_s(Cv)ds, differentiation gives
||Dv||_HS <= A[c_r+rho integral_0^r c_s ds].
At r=log(2)/(2rho), c_r=2sqrt(rho) and rho integral_0^r c_s ds=d sqrt(rho), d=sqrt(2) arcosh(sqrt(2))<2. Thus
sup ||D²u||_HS <=4sqrt(rho) A.

The refined same constant c=2+d<4 is retained for the next derivative. With H=D²u,
LH=-CH-HC-(v.grad)C.
At a fixed z freeze b=v(z), and apply the preceding result to posterior E_z(b.s). Its gradient Cb is uniformly <=rho||b||. Therefore ||(b.grad)C||_HS<=c rho^(3/2)||b||.
Hence ||LH||_HS<=3c rho^(3/2)A. A second bounded-forcing Duhamel estimate gives
sup ||D³u||_HS <=c(2+3d)rho A <32rho A.
All posterior derivatives and drift are bounded in each finite spin model; the semigroup has bounded globally Lipschitz drift. Differentiation/cutoffs have to be written fully in the formal proof.

For X=sigma_v on a zero-field block, write a_v=||Cov_0(sigma_v,s)||. DSS bounds the gradient by a_v at all fields. The Hessian H_v=kappa_3(sigma_v,s,s) is odd under global field reversal. The actual output density has curvature >=t^-1-rho; its Poincare inequality gives
E||H_v(O_t)||² <= min{16rho a_v², 1024rho² a_v² t/(1-rho t)}
for 0<t<1/rho. This is an actual-law estimate, not a new current law.

## 2. Arbitrary two-block bridge and adapted source row

Take disjoint arbitrary zero-field ferro blocks A,B with one coupling J_uv between u in A and v in B. Let epsilon=tanh J_uv in [0,1/4]. Keep the original full q,w, adaptation qF<=w and full rho<=1. Cutting the bridge gives reference priors mu_A,mu_B with the same original observations. Let rho_A,rho_B be their observation covariance caps and a_A,a_B the zero-field row norms at the two ports, in unscaled endpoint convention. Domain comparison gives rho_A,rho_B<=rho; covariance Cauchy-Schwarz gives a_A²<=rho_A and a_B²<=rho_B.

Let X_A be the original source restricted to A, F_A=Cov_0(X_A,sigma_u) in the cut block. At a field, c_A=Cov(X_A,sigma_u), v_A=Cov(sigma_u,s_A), H_A=grad c_A. Positivity and DSS imply 0<=c_A<=F_A. Original adaptation still holds in the cut block. Consequently
0<=Cov(X_A,s_A).v_A <=(G_A Q_A F^A)_u<=F_A.
Since Lc_A=-Cov(X_A,s_A).v_A, the actual Itô identity yields
integral_0^T E||H_A||² dt <=2T F_A².
This uses terminal c_A²<=F_A² and c_A(0)=F_A; no point-source adaptation is assumed.

For the second block put H_B=D² E(sigma_v|z_B), v_B=grad E(sigma_v|z_B).
Its covariance-row energy gives integral E||H_B||²<=2rho_B T a_B².
The functional estimate above additionally gives the pointwise actual expected Hessian bounds.

## 3. Exact mixed derivative and actual averaging

Let a=E_A(sigma_u|z_A), b=E_B(sigma_v|z_B), D=1+epsilon ab. At all real fields
Z_full=cosh J_uv Z_A Z_B D.
For i in A and j,k in B, K_A(i;j,k)=kappa_4,full(X_A,s_i,s_j,s_k) is
epsilon D^-2 H_A(i) H_B(j,k)
-2epsilon² a D^-3 H_A(i) v_B(j)v_B(k)
-2epsilon² b D^-3 c_A v_A(i) H_B(j,k)
-2epsilon²(1-2epsilon ab)D^-4 c_A v_A(i)v_B(j)v_B(k).
The source derivative may include unobserved sites; it is an ordinary finite spin directional field derivative.

The exact original zero-field prior is mu_A mu_B(1+epsilon sigma_u sigma_v), since each cut block has zero port mean. For the same original observation rates and actual strength, any product of separately even functions of the two block outputs has its actual expectation equal to the product of the two reference expectations. The correction with sigma_u sigma_v vanishes by spin/noise reversal in each block. This is an original-prior identity, not resampling current records.

Using D>=3/4 and the four-term squared-norm inequality gives
E integral ||K_A||²
<=16epsilon² integral (E||H_A||²)(E||H_B||²)
 +100epsilon^4 a_B^4 integral E||H_A||²
 +100epsilon^4 F_A² a_A² integral E||H_B||²
 +400epsilon^4 F_A² a_A² a_B^4 T.

The provisional resulting hand bounds are:
B_KA(T)<=F_A² rho_B a_B² T(512epsilon²+800epsilon^4), all T>=0;
B_KA(T)<=F_A² rho_B a_B²(65536epsilon² rho_B T²+800epsilon^4 T), 0<=T<=1/(2rho).
The same holds with A,B exchanged. Constants are deliberately loose and require formal audit before freezing.

## 4. Balanced physical-label sector and full original denominator

For observation composition one-in-A/two-in-B, select source endpoints in A; remove the source=the sole A observation term. Also impose the two B observations distinct. Define the reflected sector similarly. The three placements of the singleton-block observation give exactly three copies of each base mixed derivative norm. The subtracted source-collision pieces give at most three copies of the already paid original source-onsite tensor energy U from SCT14.

This is an endpoint-selected contribution to the actual tensor. It is not an orthogonal coordinate projection of the complete source-summed four-distinct tensor: the unbalanced source part can occupy the same observation entries. Its signed cross with that remaining part is still unpaid.

Write Gamma=(F_A² rho_B a_B²+F_B² rho_A a_A²)/T0, with the original full bridge-model T0. Minkowski gives the intended actual cumulative closure
B_bal(T) <=3T [sqrt(Gamma(512epsilon²+800epsilon^4))
              +sqrt(zeta_src)(1+sqrt(4+rho T))]^2.
For 0<=T<=1/(2rho), replace T Gamma(512epsilon²+800epsilon^4) inside the corresponding square-root form by Gamma(65536epsilon² rho T²+800epsilon^4 T).

If q_u,q_v>0, the original full diagonal entries satisfy T_uuu(0)=2F_full,u q_u^(3/2). Let zeta_port=(T_uuu²+T_vvv²)/T0<=1. Then
Gamma<=max{rho_B a_B²/(4q_u³),rho_A a_A²/(4q_v³)} zeta_port.
Thus the bound is driven by old initial repeated/onsite fractions and an explicit deterministic interface coefficient. If both original port rates >=q_*>0, that coefficient <=rho²/(4q_*³), independent of the internal graph sizes or sum q.

An admissible growing class: arbitrary finite cyclic blocks, w_u=w_v=1, all other weights positive with their total <=1, and canonical q_x=w_x/F_x. Then qF=w, full rho=1 by the positive eigenvector sqrt(q)F, and q_u,q_v>=1/3 because G<=1. No Dobrushin internal smallness is needed. This is not the scaling Gaussian R->infinity and the theorem has only one cut bridge.

The original RP endpoint-resolved representation can use the mask selecting the balanced four physical labels inside the original component means. Squaring gives one g/full T0 and the same common p^-3 output, with the whole signed H=Z+Y contraction. The cut reference spin laws in the proof do not replace Q_k or Pi0.

## 5. Source/dedup status and remaining work

Actual new reads: FBT full254 (8264d7), SCT1–220 (082a53), WDM1–200 (34ed89), TPL1–150 (0958a9); own older original-Gaussian checkpoint full (6ae01d). Search only published own canonical work for reverse-Poincare/third-cumulant Hilbert wording (0937e1); it did not establish global priority. SCT's already closed full-author/reviewer history is separate from this fresh partial read.

The exact single-edge partition algebra and even actual-prior cancellation retain FBT credit. The new intended increment is arbitrary internally cyclic and fully observed blocks, a general functional derivative bound, and an actual cumulative balanced-sector payment in the original full normalization. The old whole-forest theorem is not used.

Need finish source reading/closure checks, write a fully scoped formal proof including semigroup regularity and original current mask, check constants and degenerate cases again, and perform whole final reading and identity freeze. This checkpoint does not assert a new reviewed theorem. No numerical/CAS/mathematical program was used; uv only text/hash administration. All old files, peers/shared/repo/remote remain untouched.
