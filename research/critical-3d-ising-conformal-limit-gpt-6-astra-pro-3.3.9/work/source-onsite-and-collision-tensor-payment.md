# Actual cumulative payment for source-onsite and source-collision tensor terms

Ising **3.3.9**, 2026-10-13 UTC. Sole mathematical author:
**/root/repeated_sector_bounds**. Candidate **SCT-author-v1**.
There are zero completed reviews and no adoption or publication claim.
Root supplied an original signed-budget target, not a proof step or
repair. No future complete reviewer has been selected or consulted.

This finite result pays the entire **source-onsite matrix** in TCI25
in the original actual time integral. Permutation then pays the part
of the three-distinct-observation tensor whose source endpoint equals
one of those observations. The complete source, original rates,
complete original T0, original current law, one Gram weight and the
common actual output are retained.

This differs from ROT's repeated-observation mask. The remaining term
has four distinct physical labels: the source endpoint and the three
observations. Its square and its signed cross term remain unpaid.
No nonvanishing retained fraction, general M1 bound, or complete
relative moving-tensor budget is asserted.

## 1. Original finite experiment

Use the finite free zero-field pair-Ising ferromagnet with finite
couplings J_e>=0, full source X=sum_x w_x sigma_x with w>=0, and
G_xy=E_0 sigma_x sigma_y, F=Gw. Keep fixed finite q>=0 with
q_x F_x<=w_x. On the entire observed space I={q_i>0}, set
\[
s_i=\sqrt{q_i}\sigma_i,\quad A=\operatorname{Cov}_0(s),\quad
0<\rho=\|A\|_{\rm op}\le1,\quad f_k=\sqrt{q_k}F_k .
\tag{SCT1}
\]
The spectral cap includes unrelated observed source-free blocks.
Source terms at unobserved sites remain in X. Define, only for i in I,
theta_i=w_i/sqrt(q_i); no inverse of a zero rate is formed.
There is no assumption on sum q or the size of theta_i.

For active roots f_k>0, retain the exact original sourced-plus-vacuum
complete-current component law Q_k of RP/ROT, with source endpoint
weight omega_ak=w_a G_ak/F_k. All integer counts, positive even
occupancies and the physically marked repeated endpoint remain.
With zero extension after deletion, use
\[
B_C=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s),\quad
B_k^0=E_{Q_k}B_C,\quad g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
\[
T_0=4\sum_k f_k^2\|B_k^0\|_{\rm HS}^2,\qquad
d\Pi_0=\frac{4f_k^2}{T_0}g_k(C,D)dQ_k(C)dQ_k(D).
\tag{SCT2}
\]
All tensor sums are ordered and include every observation coincidence.
When there is an active root, T0>0 and g>=q_k² on supported pairs.
With no active root, the raw source tensor is zero and no normalized
quantity is formed. Individual B_C are not assumed PSD.

The actual observation is O_t=ts+B_t^raw, using one original spin
sample and independent Brownian noise. At z=O_t, let
\[
m=E_hs,\quad C=\operatorname{Cov}_h(s),\quad
h_i=\sqrt{q_i}z_i,\qquad
K_{ijk}=\kappa_{3,h}(s_i,s_j,s_k).
\tag{SCT3}
\]
The posterior is precisely the original signed-field tilt because
||s||²=sum q_i is constant. Its innovation generator is
L=Delta/2+m dot grad. The scoped DSS comparison and ferromagnetic
association give the already used RP/ROT bounds
\[
0\le C_{ij}(z)\le A_{ij},\qquad 0\preceq C(z)\preceq\rho I.
\tag{SCT4}
\]
The second assertion follows from the first and A's operator cap;
it is not the generally stronger Loewner assertion C<=A.

Keep the full original tensor, not separate absolute TCI pieces:
\[
\mathcal T_{ijk}(z)=-\kappa_{4,h}(X,s_i,s_j,s_k),
\qquad \sum_{ijk}|\mathcal T_{ijk}(0)|^2=T_0.
\tag{SCT5}
\]
RP supplies this equality and the complete current representation.
At zero every coefficient -kappa_4(sigma_x,s_i,s_j,s_k) is
nonnegative. This also follows directly from RP1 at zero with
the point source sigma_x and entrywise nonnegative deletion matrix.
That algebra does not require point-source adaptation.

## 2. An actual posterior row energy identity

Fix i in I. Write v_i=C_{i dot} as a column vector,
K_i=(K_ijk)_jk, and a_i=||A_{i dot}||. Here a_i is a
deterministic row norm, unrelated to the former root likelihood a_k.
The complete actual innovation equations are
\[
dm_i=v_i\cdot dW,\qquad
dv_i=K_i\,dW-Cv_i\,dt,\qquad m_i(0)=0.
\tag{SCT6}
\]
For completeness, each posterior moment E_h f(s) is a martingale
with coefficient Cov_h(f,s). Apply this to s_i and s_i s_j,
and subtract the Itô product m_i m_j. The noise becomes K_ijl
and the covariance drift is -(C²)_ij, proving SCT6.
This derivation uses the actual innovation, not an auxiliary output.

The entrywise bound and the mean martingale give
\[
\|v_i\|\le a_i,\quad
E_{P_t}m_i(O_t)^2=\int_0^t E\|v_i\|^2du\le t a_i^2,\quad
0\le v_i^{\mathsf T}Cv_i\le\rho a_i^2.
\tag{SCT7}
\]
These are inherited elementary consequences, not new claims.

Set Z_i=m_i²||v_i||². A full Itô product calculation yields
\[
\begin{split}
LZ_i={}&m_i^2\|K_i\|_{\rm HS}^2
+4m_i v_i^{\mathsf T}K_i v_i+\|v_i\|^4
-2m_i^2v_i^{\mathsf T}Cv_i\\
={}&\|m_iK_i+2v_iv_i^{\mathsf T}\|_{\rm HS}^2
-3\|v_i\|^4-2m_i^2v_i^{\mathsf T}Cv_i.
\end{split}
\tag{SCT8}
\]
The coefficient four is the quadratic covariation between m_i²
and ||v_i||². No sign is assumed for v_i^T K_i v_i.
The last line retains that entire cross term inside a square.
All finite-spin posterior cumulants in this calculation are bounded
for each fixed finite model, uniformly over real fields. Therefore
the stochastic integrals have zero mean on every finite time interval;
the constants need not be uniform before the following estimates.

Since Z_i(0)=0, taking expectation gives the exact nonnegative identity
and its subsequent bound
\[
\begin{split}
\int_0^T E\|m_iK_i+2v_iv_i^{\mathsf T}\|_{\rm HS}^2dt
={}&E[m_i(O_T)^2\|v_i(O_T)\|^2]\\
+&\int_0^T E[3\|v_i\|^4+2m_i^2v_i^{\mathsf T}Cv_i]dt\\
\le{}&(4T+\rho T^2)a_i^4,\qquad T\ge0.
\end{split}
\tag{SCT9}
\]
Indeed the terminal term is at most T a_i^4, the first integral
is at most 3T a_i^4, and the second is at most rho T² a_i^4.

Let J_i=v_iv_i^T+m_i K_i. Minkowski in the Hilbert space of
matrix-valued functions on the same actual path and time interval
applied to J_i=(m_iK_i+2v_iv_i^T)-v_iv_i^T gives
\[
\boxed{\quad
\int_0^T E\|J_i\|_{\rm HS}^2dt
\le T(1+\sqrt{4+\rho T})^2a_i^4 .
\quad}
\tag{SCT10}
\]
This includes T=0 by the zero integral; no division by T is used
in the proof. It holds for all finite times, not only t rho<1.

## 3. Source-onsite payment with the full original denominator

The repeated-spin identity s_i²=q_i gives exactly the old TCI24
\[
-\kappa_{4,h}(s_i,s_i,s_j,s_k)
=2[C_{ij}C_{ik}+m_iK_{ijk}]=2(J_i)_{jk}.
\tag{SCT11}
\]
Define the actual source-onsite tensor contribution at root i by
\[
\mathcal U_{ijk}=-w_i\kappa_{4,h}(\sigma_i,s_i,s_j,s_k)
=2\theta_i(J_i)_{jk}.
\tag{SCT12}
\]
This is the complete first term in TCI25's N_i, including its
third-cumulant part. It is not the full source tensor and need
not have the same sign as the full tensor at positive time.

At zero, the nonnegative original source expansion and SCT11 give
\(\mathcal T_{ijk}(0)\ge2\theta_iA_{ij}A_{ik}\) for every ordered i,j,k.
Consequently the original deterministic fraction obeys
\[
\zeta_{\rm src}:=\frac{4\sum_{i\in I}\theta_i^2a_i^4}{T_0}
=\frac{\sum_{ijk}|\mathcal U_{ijk}(0)|^2}{T_0}\in[0,1].
\tag{SCT13}
\]
The inequality squares nonnegative entries before summing. It does
not replace T0 by a diagonal-source denominator, and does not divide
by f_i on inactive roots. If theta_i=0 that row contributes zero.

Combining SCT10 with precisely the original source weights gives
\[
\boxed{\quad
\int_0^T\frac1{T_0}\sum_{ijk}E_{P_t}|\mathcal U_{ijk}|^2dt
\le \zeta_{\rm src}\,T(1+\sqrt{4+\rho T})^2
\le T(1+\sqrt{4+T})^2 .
\quad}
\tag{SCT14}
\]
This is a dimension-independent actual cumulative payment of the
source-onsite term left unpaid in the cited TCI interface, not a static sufficient fee.
No optimality is claimed for its constants.

## 4. The source-collision part of three distinct observations

For i,j,k pairwise distinct define the original source-collision sum
\[
\mathcal S_{ijk}
=-\sum_{x\in\{i,j,k\}}w_x\kappa_{4,h}(\sigma_x,s_i,s_j,s_k)
=\mathcal U_{ijk}+\mathcal U_{jik}+\mathcal U_{kij}.
\tag{SCT15}
\]
Set S=0 outside the distinct-observation set. The equality uses
four-cumulant symmetry with its exact weights theta_x; there is no
factorial or extra q multiplier. Onsite source terms are counted
once per actual endpoint, and here the three endpoints are distinct.

Minkowski, or the three-term square inequality and relabelling of
the ordered observations, now gives
\[
\boxed{\quad
\int_0^T\frac1{T_0}\sum_{i,j,k\ {\rm distinct}}E|\mathcal S_{ijk}|^2dt
\le9\zeta_{\rm src}T(1+\sqrt{4+\rho T})^2 .
\quad}
\tag{SCT16}
\]
The unrestricted sum in SCT14 bounds each restricted permuted term.
There is no reweighting of the original root distribution in that
unnormalized tensor permutation.

Retain the exact complementary tensor
\[
\mathcal F_{ijk}
=-\sum_{x\notin\{i,j,k\}}w_x
\kappa_{4,h}(\sigma_x,s_i,s_j,s_k),
\qquad i,j,k\ {\rm distinct}.
\tag{SCT17}
\]
Unobserved source sites occur in this complement and are not removed.
On the distinct set, \(\mathcal T=\mathcal S+\mathcal F\) exactly. Thus its complete square
is ||S||²+2<S,F>+||F||², with the cross term's actual sign unchanged.
If B_S(T), B_F(T) denote the corresponding actual time-integrated
normalized squares, Cauchy--Schwarz only gives
\[
\left|\frac2{T_0}\int_0^T E\langle\mathcal S,\mathcal F\rangle dt\right|
\le2\sqrt{B_S(T)B_F(T)}.
\tag{SCT18}
\]
B_F(T) is unpaid. In particular, for every epsilon>0,
\[
\int_0^T\frac{E\|\mathcal T\|^2}{T_0}dt
\le B_{\rm rep}(T)+(1+\epsilon)B_F(T)
 +(1+\epsilon^{-1})B_S(T),
\tag{SCT19}
\]
where B_rep is the old ROT18 payment and B_S has SCT16.
This isolates a genuinely four-distinct physical-label remainder;
it does not prove the full bound or claim a nonvanishing paid share.

## 5. Exact original record and signed placement

On active roots resolve Q_k into its original endpoints:
Q_k=sum_a omega_ak Q_ak, omega_ak=w_a G_ak/F_k.
Zero channels retain raw weight zero, without forming an inverse.
The same once-Gram probability on the endpoint extension is
\[
d\bar\Pi_0=\frac{4f_k^2}{T_0}g_k(C,D)
\omega_{ak}\omega_{bk}\,dQ_{ak}(C)dQ_{bk}(D).
\tag{SCT20}
\]
This is exactly TCI26–29's disintegration, not a substituted law.
Set \(\zeta_U(z)=E_{0,U}e^{z\cdot s_U}\),
\(R_C=\zeta_{C^c}/\zeta_V\), and
\(d_C=m-\widetilde E_{C^c,h}s\).
Let \(H_C=C-\widetilde{\operatorname{Cov}}_{C^c,h}(s)-2d_Cd_C^{\mathsf T}\)
be the full original RP mark, with zero extension.
RP1 with the actual source endpoint retained gives
\[
\mathcal U_{kij}
=2f_k E_{\omega_{ak}Q_{ak}}
 [\,1_{\{a=k\}}R_C^2(H_C)_{ij}\,].
\tag{SCT21}
\]
In particular the square in SCT14 is exactly the original
bar-Pi expectation of
1_{a=k,b=k} R_C²R_D² <H_C,H_D>/g, before time integration.
The endpoint event is not conditioned or renormalized.

For the collision tensor define the deterministic entry mask
(P_{a,k}H)_{ij}=1_{k,i,j distinct}1_{a in {k,i,j}}H_ij.
Then its normalized actual square is exactly
\[
\frac1{T_0}\sum_{kij}E|\mathcal S_{kij}|^2
=E_{\bar\Pi_0}E_{P_t}
\left[\frac{R_C^2R_D^2}{g_k(C,D)}
\langle P_{a,k}H_C,P_{b,k}H_D\rangle_{\rm HS}\right].
\tag{SCT22}
\]
One g cancels inside the unchanged complete root sum.
With q(C)=sum_{i in C cap I}q_i, at t>0,
p_t R_C²R_D²=e^{-t(q(C)+q(D))}(p^0_{C,t})²(p^0_{D,t})²p_t^{-3}
on the same full space. At zero the actual output is a point mass.
No density power, complement signal, endpoint mixture, or source is
changed. The resulting kernel may be signed; its full sum is the
specified nonnegative tensor square.

Substituting the TCI decomposition H=Z+Y retains ZZ, ZY, YZ and YY,
with all original endpoint coefficients and the exact masks.
For source-onsite records Z=0 but the entire Y=H remains.
The record forms establish where the new payments occur; they do
not claim individual absolute bounds on any of those four terms.

## 6. Original Gaussian application and scope

For every finite free induced critical cubic graph, use the original
w_R(x)=exp(-|x|²/(2R²)), infinite free lambda_R, and q_x=w_R(x)/lambda_R
at every site, all real R>=1. The old GM5 bound F_x^V<=lambda_R and
its weighted Schur comparison give the same adaptation and rho<=1
as ROT's application. No positive rate is dropped.
Hence SCT14/16 hold with common constants on every such finite model.
The finite fraction zeta_src is positive in this full-positive case;
no scale-uniform lower bound or limiting fraction is established.

There is no construction of an infinite Pi0 or output process,
no passage of a random component law to infinity, and no all-real
convergence theorem here. The remaining B_F(T), general actual M1,
full TCI29/MC9/RNI/RSM closure, positive normalized fourth amplitude,
and original all-real-Schwartz conformal scaling-limit problem
remain OPEN.

## 7. Sources, bounded deduplication and formation

RP owns the full source/current law, actual fourth tensor, original
T0, one-Gram probability and common density. TCI24–27 owns the
source-onsite identity and source-endpoint disintegration.
ROT owns the repeated-observation payment, its original normalization
and finite Gaussian application. Elementary posterior martingale and
covariance innovation formulas have earlier RDE/TSD provenance.
DSS owns the arbitrary-real-field comparison; no new covariance
comparison or higher-cumulant sign theorem is claimed.

The new step is the complete-square actual row identity SCT8–10,
followed by the zero-field full-source normalization SCT13 and the
actual cumulative payments SCT14/16. The old source-onsite algebra
alone did not supply those payments. ROT's repeated-observation
mask is different from SCT15's three distinct observations.
The precise signed remainder and unchanged original-record placement
are retained, not renamed as a solved budget.

In this formation stage I freshly read ROT full360, MOP1–190,
TCI400–495, TSD1–150, and RP1–145. My actual earlier full TCI
formation/reception and ROT formation/reception reads are historical
personal reads, not newly repeated here. The necessary DSS primary
setup/Cor1.3 and derivative proof were personally read in the earlier
TSD review; this stage reuses that scoped input through ROT.
The separate post-ROT THC66 intake records complete seven-file peer
reading, RSC2 full437, and CDF's limited ranges; this stage additionally
read CDF167–235 for the point-source CF11 convention.

THC's zero-field uniform-two-hub compensation is not a premise of
SCT8–22. Its different current-derivative slot law supplies no
positive-time transfer. Its result and the RSC2/CDF predecessors
retain their authorship and single-review histories. Their public
reading motivated careful slot separation, not a new borrowed
positive-time proof.

Bounded searches of the named frozen ROT/TCI/MOP/RP/TSD/CCS neighborhood
did not locate SCT8–16 as an already stated payment. This is not a
whole-repository or global priority claim. One attempted CCS filename
was absent; no result was inferred from that missing path.
Root received only scope-status updates and supplied no formula
or repair. No prospective reviewer received forming mathematics.
All mathematics was hand analysis. Python, if used, is uv-only
text/JSON/path/time/identity administration, not mathematical checking.
No numerical/CAS/simulation/enumeration/received checker, AGENTS2,
forming peer proof/review, or frozen-file/repository/remote mutation
was used. Final complete author reads, identity binding and guard
must precede formal handoff and separate reviewer designation.

