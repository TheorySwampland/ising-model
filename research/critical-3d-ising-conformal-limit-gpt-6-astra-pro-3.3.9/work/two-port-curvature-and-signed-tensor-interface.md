# Two-port curvature in the original actual Gram experiment

Unit **Ising 3.3.9**. Candidate **TCI-author-v1**, 2026-10-13 UTC.
Sole mathematical author: **/root/repeated_sector_bounds**.
At formation there are zero completed reviews and no designated reviewer.
Root requested a signed/moving continuation from the already closed TPL
interface, supplied no formula, proof step or repair, and receives only
status before the final frozen handoff.

We prove an actual cumulative Hilbert--Schmidt bound for the Hessian of
TPL's two-port interaction loss. This is a moving, signed combination of
four conditional covariance matrices. Its two unchanged original Gram
averages have cumulative bounds involving the actual first mass and
Gram likelihood, without graph size, total rate or number of regions
in their coefficients. An additional time-weighted form keeps an
O(T^2) terminal coefficient.

We then differentiate the true two-spin posterior marginal exactly and
place that curvature inside the full original moving fourth tensor.
The resulting original-current representation displays both the
coefficient that still requires control and every signed cross term.
The new positive curvature fees do not by themselves pay this entire
moving tensor, general positive-time first mass, or the original problem.

## 1. Original experiment and the closed two-port input

Let G=(V,E,J) be a finite free zero-field Ising ferromagnet with finite
J_e>=0, original q_i>=0, I={i:q_i>0}, and
\[
s_i=\sqrt{q_i}\sigma_i,\qquad
A=\operatorname{Cov}_0(s),\quad 0<\rho=\|A\|_{\rm op}\le1,\qquad
O_t=ts+B_t^{\rm raw},\quad
\mathscr L=\tfrac12\Delta+m(z)\cdot\nabla,\quad m=E_zs .
\tag{TCI1}
\]
All derivatives are in the original output coordinates z on R^I.
All original positive rates, including interior and source-free observed
coordinates, remain present. The sufficient statistic O_t has posterior
field h_i=sqrt(q_i)z_i. The squared norm sum q_i is spin-independent,
so posterior functions have no explicit time dependence.
Write C(z)=Cov_z(s). DSS Corollary1.3, ferromagnetic association and the
absolute-value quadratic-form bound give 0<=C(z)<=rho Id.

Choose distinct ports a,b outside B, with every positive physical edge
from B to V\B ending at a or b. In the graph H on B,a,b include all
original B-interior and B-to-port edges and exclude the direct ab edge.
TPL defines
\[
\begin{gathered}
Z_B(z;\epsilon,\eta)
 =e^{c(z)+\ell_a(z)\epsilon+\ell_b(z)\eta+K_B(z)\epsilon\eta},\\
g_B=G^H(a,b)<1,\quad K_B(0)=\operatorname{arctanh}g_B,\quad
e_B(z)=K_B(0)-K_B(z)\ge0,\quad e_B(0)=0,\\
c_i^B=\frac{G^H(i,a)+G^H(i,b)}{1+g_B},\qquad
\eta_B=\sum_{i\in B}q_i(c_i^B)^2\le\frac{2\rho}{1+g_B}\le2\rho .
\end{gathered}
\tag{TCI2}
\]
Here Z_B is the sum of the original interior Ising weights with the
ports pinned and all original interior fields retained. Finite couplings
give all four weights positive. A missing contact or empty B is allowed.
The symbol eta_B is this squared influence, not a Dobrushin coefficient.

These are closed TPL inputs. Precisely, FC11 supplies the four-weight
parameterization and terminal-field centering method; the general
K_B(z)<=K_B(0) comparison is TPL's centering plus DSS Corollary1.3.
The final TPL review and actual author reception clarify that attribution.
Neither a current pushforward nor signed-field scaling monotonicity is used.

Let v_e=E[s_B|e,z_B], for e in {++,--,+-,-+}, and extend its derivative
covariance C_e by zero outside B. The original exterior outputs enter
the actual probabilities p_e(z) in m_B=sum_e p_ev_e. The closed TPL
range and derivative bounds are
\[
\begin{gathered}
v_{--}\le v_e,m_B\le v_{++},\qquad
0\le(v_{++}-v_{--})_i\le2\sqrt{q_i}c_i^B,\qquad
0\preceq C_e\preceq\rho\,\mathrm{Id},\\
v:=\nabla e_B=\tfrac14(v_{+-}+v_{-+}-v_{++}-v_{--}),\qquad
H_B:=\nabla^2e_B=\tfrac14(C_{+-}+C_{-+}-C_{++}-C_{--}),\\
\gamma_B:=|v|^2\le\rho e_B,\qquad
b_B:=\mathscr Le_B
=\tfrac18\bigl(|v_{++}-m_B|^2+|v_{--}-m_B|^2
              -|v_{+-}-m_B|^2-|v_{-+}-m_B|^2\bigr)
\le\eta_B/2 .
\end{gathered}
\tag{TCI3}
\]
Pin covariances are those of the induced B with arbitrary real fields.
All vector inequalities in the first line are coordinatewise; the
matrix inequalities are quadratic-form inequalities for the covariances,
not for their signed differences. TPL gives
E_actual e_B(O_T)<=eta_B T/2 at every finite T.

## 2. A derivative payment in the actual innovation process

The same coordinate range yields the additional uniform bounds
\[
\gamma_B\le\eta_B/4,\qquad
-(\rho/2)\mathrm{Id}\preceq H_B\preceq(\rho/2)\mathrm{Id}.
\tag{TCI4}
\]
Indeed the sum of the two mixed means minus the two extreme means lies
coordinatewise between plus and minus their difference. Divide by four
and use its squared norm at most 4eta_B. The two-sided Hessian bound
follows by discarding either two positive covariance terms in TCI3.
It does not assume the Hessian is PSD.

Put u_e=v_e-m_B. Its derivative with respect to the full original
output, including every exterior coordinate, is
\[
\nabla u_e=P_B(\widetilde C_e-C(z)),\qquad
\|\nabla u_e\|_{\rm op}\le\rho,\qquad
|u_e|\le2\sqrt{\eta_B},\qquad
|\nabla b_B|\le2\rho\sqrt{\eta_B}.
\tag{TCI5}
\]
P_B is the coordinate projection; the tilde emphasizes zero extension.
Both full square matrices in the difference are PSD and at most rho Id,
so their difference has norm at most rho, and projection cannot increase
it. Differentiating the four squared norms in TCI3 gives
grad b_B=(1/4)sum_e sign(e)(grad u_e)^T u_e, proving the last bound.
In particular the derivative of the true exterior-dependent mixture
m_B has not been suppressed or replaced by a conditional output law.

The elementary diffusion Bochner identity for TCI1 gives
\[
\mathscr L\gamma_B
=\|H_B\|_{\rm HS}^2+2v\cdot\nabla b_B-2v^TC(z)v
\ge\|H_B\|_{\rm HS}^2-\tfrac52\rho\eta_B .
\tag{TCI6}
\]
The two error bounds are respectively 2rho eta_B and rho eta_B/2,
by TCI4--5. This is the innovation generator with diffusion coefficient
1/2. The classical identity is not new; it is not AC23's different,
fixed-density reversible spatial generator.

Since grad e_B(0)=0 and E gamma_B(O_T)<=rho E e_B(O_T), integration gives
\[
\boxed{\quad
\int_0^T E_{\rm actual}\|H_B(O_t)\|_{\rm HS}^2\,dt
\le3\rho\eta_B T\le6\rho^2T,\qquad T\ge0 .
\quad}
\tag{TCI7}
\]
Thus the full HS norm of the signed four-pin covariance contrast has an
actual cumulative bound, with no number of interior spins in its constant.
There is no small-time restriction in TCI7.

All finite-model expectations used here are legitimate ordinary Ito
expectations: spin means and every finite-order derivative of their
finite log partition functions are bounded at fixed rates; e_B is bounded
by K_B(0). In particular grad gamma_B=2H_B grad e_B is bounded.
The relevant martingales on compact time intervals are square-integrable.
These model-dependent bounds justify operations and do not enter TCI7.
If eta_B=0, TCI4 forces grad e_B=0, whence e_B=H_B=0 everywhere.
If rho=0, all rates vanish from A_ii=q_i; only raw zero is used.

## 3. Keep the original current and once-Gram law

Add the original source X=sum_x w_x sigma_x, w>=0, F=Gw and q_iF_i<=w_i.
Use normalized spin partitions Z_U(h)=2^(-|U|)sum_sigma exp(energy+field)
and zeta_U=Z_U(h)/Z_U(0), with Z_empty=zeta_empty=1. For F_k>0 the old
complete sourced-plus-vacuum root component law is
\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2 .
\tag{TCI8}
\]
W_xk sums original factorial-current weights on induced C, with sources
({x} triangle {k},empty), their full positive union connected on C,
and both physical endpoints in C. Positive even counts remain.
Repeated x=k cancels parity but preserves the root; W_kk({k})=1.
This is RP/TPL's original finite law, not an odd-only component law.

Only roots with f_k=sqrt(q_k)F_k>0 enter the following normalized objects:
\[
\begin{gathered}
B_C=A-\widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),\quad
M_C=\sum_{i\in C\cap I}q_i,\quad
R_C=\zeta_{V\setminus C}/\zeta_G,\quad d_C=m-\widetilde m_{V\setminus C},\\
U_k=E_{Q_k}R_C^2 B_C,\quad
T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\quad
\beta_k=4f_k^2/T_0,\quad g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\\
d\Pi_0=\beta_k g_k(C,D)dQ_k(C)dQ_k(D),\qquad S_{CD}=R_C^2R_D^2,\\
\mathcal L=\sum_k\beta_k E_{P_t}\|U_k\|^2
          =E_{\Pi_0}E_{P_t}S_{CD},\quad
\mathcal M_1=E_{\Pi_0}E_{P_t}S_{CD}(M_C+M_D).
\end{gathered}
\tag{TCI9}
\]
B_C is symmetric and entrywise nonnegative, not assumed PSD.
The original common root gives g_k(C,D)>=q_k^2>0 and hence T_0>0
when any active root exists. Pi_0 is a probability, beta need not be.
All coordinate and root sums are ordered, with coincident labels retained.
With no active root no normalized T_0 ratio is formed.

The actual density and both deletion ratios stay on the same output:
\[
p_tS_{CD}=\varphi_t e^{-t\sum_Iq_i/2}
  \zeta_{V\setminus C}^{\,2}\zeta_{V\setminus D}^{\,2}\zeta_G^{-3}.
\tag{TCI10}
\]
Equivalently it is the original two deleted densities squared divided
by the common actual density cubed, with the original deterministic
mass damping. No denominator is removed in the estimates below.

The old GL/RSM/TPL likelihood balance is
\[
\begin{gathered}
\mathcal G=\sum_k\beta_k E\|\nabla U_k\|^2
 =4E_{\Pi_0}E S_{CD}\,d_C\cdot d_D\ge0,\\
\mathcal E_{\rm sc}=E_{\Pi_0}E S_{CD}(|d_C|^2+|d_D|^2)\ge0,\qquad
\mathcal P=E_{\Pi_0}E S_{CD}|d_C+d_D|^2,\\
\mathcal L'=-\mathcal M_1+\mathcal E_{\rm sc}+\mathcal G,\quad
\mathcal L(0)=1,\qquad
\mathcal P=\mathcal E_{\rm sc}+\tfrac12\mathcal G .
\end{gathered}
\tag{TCI11}
\]
The mixed sign is justified only after the original complete Gram sum.
The needed pointwise generator formulas are
L R_C^2=R_C^2(-M_C+|d_C|^2) and grad R_C=-R_Cd_C.

## 4. Two original weighted curvature fees

For every ordered (k,i,j), select a deterministic valid original-graph
two-port potential e_kij, or zero, before observing output. Alternatively
for each original record (k,C,D) select such a potential e_rec or zero.
The latter may also use the original endpoints or current counts if their
original conditional distribution is retained, exactly as in TPL19.
The selection cannot depend on the output. A region valid only in the
current support or a deleted graph does not satisfy this physical contract.

For all selected regions choose a common eta_* with eta_B<=eta_*<=2rho;
eta_*=2rho always works. Write gamma=|grad e|^2 and H=Hess e for each choice.
Define the two pairs, each with its original weights,
\[
\begin{array}{ll}
\mathcal Q_{\rm ent}=\sum_{kij}\beta_k E[U_k(i,j)^2\gamma_{kij}],&
\mathcal K_{\rm ent}=\sum_{kij}\beta_k E[U_k(i,j)^2\|H_{kij}\|_{\rm HS}^2],\\
\mathcal Q_{\rm rec}=E_{\Pi_0}E[S_{CD}\gamma_{\rm rec}],&
\mathcal K_{\rm rec}=E_{\Pi_0}E[S_{CD}\|H_{\rm rec}\|_{\rm HS}^2].
\end{array}
\tag{TCI12}
\]
For example the entry curvature is exactly
\[
\mathcal K_{\rm ent}
=E_{\Pi_0}E\!\left[
 S_{CD}\frac{\sum_{ij}B_C(i,j)B_D(i,j)\|H_{kij}\|_{\rm HS}^2}
                    {g_k(C,D)}\right].
\tag{TCI13}
\]
The analogous identity holds for Q_ent. It inserts one g/g after
expanding U^2; it does not change Pi_0 or count indices with a new prior.
The record extension similarly has the same single g and complete T_0.

### 4.1 Entry calculation

Fix F=U_k(i,j)>=0 and its selected e. Set
F_M=E_Q[R_C^2M_CB_C(i,j)]>=0 and
F_sc=E_Q[R_C^2|d_C|^2B_C(i,j)]>=0. Then
LF=-F_M+F_sc. The product rule and TCI6 give
\[
\begin{split}
\mathscr L(F^2\gamma)
\ge{}&F^2\|H\|_{\rm HS}^2-\tfrac52\rho\eta_*F^2
-2\gamma FF_M+2\gamma FF_{\rm sc}+\gamma|\nabla F|^2
+4F\,\nabla F\cdot H\nabla e\\
\ge{}&\tfrac12F^2\|H\|_{\rm HS}^2-\tfrac52\rho\eta_*F^2
-2\gamma FF_M-7\gamma|\nabla F|^2 .
\end{split}
\tag{TCI14}
\]
The last line uses 4ab<=a^2/2+8b^2 and retains the existing positive
gamma|grad F|^2 to give seven, while discarding only the nonnegative
2gamma F F_sc. Now sum the original beta and use
sum_kij 2beta E FF_M=M_1 and gamma<=eta_*/4:
\[
\begin{split}
\mathcal Q_{\rm ent}'&\ge
\tfrac12\mathcal K_{\rm ent}-\tfrac52\rho\eta_*\mathcal L
-\tfrac14\eta_*\mathcal M_1-\tfrac74\eta_*\mathcal G,\\
\mathcal K_{\rm ent}&\le
2\mathcal Q_{\rm ent}'+\tfrac72\eta_*\mathcal L'
+4\eta_*\mathcal M_1+5\rho\eta_*\mathcal L
-\tfrac72\eta_*\mathcal E_{\rm sc}.
\end{split}
\tag{TCI15}
\]
The second line uses the full signed balance TCI11.

### 4.2 Record calculation

Put d=d_C+d_D and W=M_C+M_D for a fixed original record. Exactly,
LS_{CD}=S_{CD}[-W+2|d|^2-(|d_C|^2+|d_D|^2)] and
grad S_{CD}=-2S_{CD}d. Therefore
\[
\begin{split}
\mathscr L(S_{CD}\gamma)\ge{}&
\tfrac12S_{CD}\|H\|_{\rm HS}^2-\tfrac52\rho\eta_*S_{CD}\\
&-S_{CD}\gamma W
-S_{CD}\gamma(|d_C|^2+|d_D|^2)-6S_{CD}\gamma|d|^2 .
\end{split}
\tag{TCI16}
\]
Here the cross derivative is -4S_CD d^T H grad e; the same Young
inequality costs 8gamma|d|^2, and the existing +2 leaves six.
After original averaging and gamma<=eta_*/4 this gives
\[
\begin{split}
\mathcal K_{\rm rec}
&\le2\mathcal Q_{\rm rec}'+5\rho\eta_*\mathcal L
+\tfrac12\eta_*\mathcal M_1+\tfrac12\eta_*\mathcal E_{\rm sc}
+3\eta_*\mathcal P\\
&=2\mathcal Q_{\rm rec}'+\tfrac72\eta_*\mathcal L'
+4\eta_*\mathcal M_1+5\rho\eta_*\mathcal L-2\eta_*\mathcal G .
\end{split}
\tag{TCI17}
\]
No individual current-pair inner product was assigned a positive sign.

### 4.3 Cumulative statements and time weights

Q_*(0)=0. For either entry or record choice separately, integration gives
\[
\boxed{
\int_0^T\mathcal K_*(t)\,dt
\le2\mathcal Q_*(T)+\tfrac72\eta_*[\mathcal L(T)-1]
+4\eta_*\int_0^T\mathcal M_1(t)\,dt
+5\rho\eta_*\int_0^T\mathcal L(t)\,dt .}
\tag{TCI18}
\]
This holds for every finite T>=0. The additional nonpositive term is
-(7eta_*/2)integral E_sc for entry, or -2eta_*integral G for record.
The choices are separately bounded; their sum does not cost this
right side just once.
Also Q_*(T)<=eta_* L(T)/4, giving the simpler, less sharp bound
\[
\int_0^T\mathcal K_*
\le4\eta_*\mathcal L(T)-\tfrac72\eta_*
+4\eta_*\int_0^T\mathcal M_1+5\rho\eta_*\int_0^T\mathcal L .
\tag{TCI19}
\]
The coarse terminal replacement in TCI19 does not assert a uniform
small-time vanishing rate.

Let J_* be exactly the corresponding TPL18 or TPL19 potential fee, with
e in place of gamma. TCI3 gives Q_*<=rho J_*.
The old, already proved TPL23 is
integral_0^T J_*<=alpha_rho(T)L(T)+integral_0^T alpha_rho(t)M_1(t)dt,
where alpha_rho(t)=2rho t^2/(1-rho t), for 0<=T<1/rho.
Integrate TCI18 once more in its terminal variable and use that old bound:
\[
\boxed{\begin{split}
\int_0^T(T-t)\mathcal K_*(t)\,dt
\le{}&2\rho\alpha_\rho(T)\mathcal L(T)\\
&+\int_0^T[2\rho\alpha_\rho(t)+4\eta_*(T-t)]\mathcal M_1(t)\,dt\\
&+\int_0^T[\tfrac72\eta_*+5\rho\eta_*(T-t)]\mathcal L(t)\,dt
-\tfrac72\eta_*T .
\end{split}}
\tag{TCI20}
\]
The favorable E_sc or G integral can also be kept with weight T-t.
The terminal coefficient is O(T^2); the left side really has weight
T-t. This estimate is not an unweighted MC9 bound in disguise.

All differentiation and summation here is in a fixed finite model.
There are finitely many physical regions, ports and component sets.
Unbounded integer counts can only mix this finite family through their
original conditional probabilities. Finite partition sums and their
derivatives have exponential-linear envelopes under the actual finite
Gaussian mixture, uniformly on compact time intervals. This justifies
Ito expectations, the original sums, Fubini and integration by parts.
No such finite envelope is promoted to a uniform estimate.

## 5. Exact true-posterior moving-tensor interface

For this section assume all q_i>0 on V, as in the original Gaussian probe.
For distinct a,k take B=V\{a,k}. This is a valid original-graph two-port
region, irrespective of cycles and connectivity. Let p_e^{ak}(z)>0 be
the four actual posterior port probabilities and set
\[
\begin{gathered}
\Theta_{ak}=\tfrac14\log\frac{p_{++}^{ak}p_{--}^{ak}}
                                  {p_{+-}^{ak}p_{-+}^{ak}}
=J_{ak}+K_B(z),\qquad e_{ak}=\Theta_{ak}(0)-\Theta_{ak}(z),\\
\upsilon_{ak}=p_{++}^{ak}p_{--}^{ak}+p_{+-}^{ak}p_{-+}^{ak},
\quad D_{ak}=p_{++}^{ak}p_{--}^{ak}-p_{+-}^{ak}p_{-+}^{ak},\\
C_{ak}(z)=4\sqrt{q_aq_k}\,D_{ak},\qquad
\Lambda_{ak}=8\sqrt{q_aq_k}\,\upsilon_{ak}\le2\sqrt{q_aq_k}.
\end{gathered}
\tag{TCI21}
\]
The last inequality follows from the four probabilities summing to one.
C_ak is the entry of the actual covariance C(z). The port observations
cancel from Theta but remain observed in this same posterior and output.

In this paragraph u_e=E[s|ports=e,z] is a full vector including the
pinned port coordinates. It is different from the B-vector v_e in
TCI3. Its derivative is the full pinned conditional covariance C_e^ak,
zero in pinned rows and columns. Put
\[
\bar u^{ak}=\tfrac14\sum_eu_e,\quad
\bar C^{ak}=\tfrac14\sum_eC_e^{ak},\quad
v_{ak}=\bar u^{ak}-m,\quad
p_{ak}=\nabla e_{ak},\quad H_{ak}=\nabla^2e_{ak}.
\tag{TCI22}
\]
The vector p_ak here is a potential gradient, not a probability density.
All four pin covariances and C are PSD and at most rho Id, but their
differences need not have a sign.

Writing c^sharp=(1/2)sum_e log p_e^ak gives
D_ak=2exp(c^sharp)sinh(2Theta_ak).
Also grad c^sharp=2v_ak and Hess c^sharp=2(bar C^ak-C), because
grad log p_e^ak=u_e-m. Differentiate this scalar identity twice to get
the exact full matrix identity
\[
\boxed{\begin{split}
\nabla^2 C_{ak}
={}&2C_{ak}(\bar C^{ak}-C)
+4C_{ak}(v_{ak}v_{ak}^T+p_{ak}p_{ak}^T)\\
&-\Lambda_{ak}\bigl[
 H_{ak}+2(v_{ak}p_{ak}^T+p_{ak}v_{ak}^T)\bigr],
\qquad a\ne k .
\end{split}}
\tag{TCI23}
\]
For example differentiation of D alone gives
D_ij=D(c_ij+c_ic_j+4Theta_iTheta_j)
+2upsilon(Theta_ij+c_iTheta_j+c_jTheta_i), which checks every factor
in TCI23. Its entries are kappa_4(s_a,s_k,s_i,s_j), including repeated
derivative labels. No two independent observations are introduced.

The on-site source term is retained separately, not represented by
two identical ports:
\[
\nabla^2 C_{kk}
=-2C_{k\cdot}^{\otimes2}
 -2m_k\,\kappa_3(s_k,s,s).
\tag{TCI24}
\]
This is the derivative of C_kk=q_k-m_k^2, with grad m_k=C_kdot.

Let t_a=w_a/sqrt(q_a), so X=sum_a t_as_a. The original full moving
matrix at root k is T_k(z)=-kappa_4(X,s_k,s,s).
Equations TCI23--24 give the exact decomposition
\[
\begin{gathered}
T_k=\mathsf P_k+\mathsf N_k,\qquad
\mathsf P_k=\sum_{a\ne k}t_a\Lambda_{ak}H_{ak},\\
\begin{split}
\mathsf N_k={}&2t_k[C_{k\cdot}^{\otimes2}
                         +m_k\kappa_3(s_k,s,s)]\\
&+\sum_{a\ne k}t_a\bigl[
 2C_{ak}(C-\bar C^{ak})
-4C_{ak}(v_{ak}v_{ak}^T+p_{ak}p_{ak}^T)
+2\Lambda_{ak}(v_{ak}p_{ak}^T+p_{ak}v_{ak}^T)\bigr].
\end{split}
\end{gathered}
\tag{TCI25}
\]
Thus the true tensor contains the paid kind of two-port curvature,
but also conditional-covariance differences, score terms, cross terms
and all original on-site contributions. The unweighted average over
four pins in this algebraic formula is a coefficient calculation,
not a substitute distribution for the actual experiment.

## 6. Exact original-record placement and the remaining fee

To place TCI25 in the original law, resolve Q_k into its actual source
endpoint and full current component:
\[
\omega_{ak}=\frac{w_aG_{ak}}{F_k},\qquad
Q_{ak}(C)=\frac{W_{ak}(C)}{G_{ak}}
       \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2,\qquad
Q_k=\sum_a\omega_{ak}Q_{ak}.
\tag{TCI26}
\]
Use Q_ak only when G_ak>0; G_kk=1 includes repeated endpoints with the
original double-vacuum component. If G_ak=0 its raw endpoint weight
is zero, so no inverse is evaluated. On a finite positive-edge graph
this is a disconnected pair, whose posterior mixed covariance and
two-port loss are identically zero.

The old RP moving mark is
\[
\mathsf H_C=C-\widetilde C_{V\setminus C}-2d_Cd_C^T,\qquad
T_k=2f_kE_{\omega_{ak}Q_{ak}}[R_C^2\mathsf H_C].
\tag{TCI27}
\]
Define only on its original supported records
\[
\begin{gathered}
\mathsf Z_{akC}
=\mathbf1_{\{a\ne k,G_{ak}>0\}}
 \frac{4\upsilon_{ak}}{G_{ak}R_C^2}H_{ak},
\qquad \mathsf Y_{akC}=\mathsf H_C-\mathsf Z_{akC},\\
2f_k E_{\omega Q}[R_C^2\mathsf Z_{akC}]=\mathsf P_k,\qquad
2f_k E_{\omega Q}[R_C^2\mathsf Y_{akC}]=\mathsf N_k .
\end{gathered}
\tag{TCI28}
\]
The first equality uses t_a Lambda_ak=8f_k omega_ak upsilon_ak/G_ak
and sum_C Q_ak(C)=1. The second follows from the exact RP identity,
not a domination. Z=0 for the on-site channel.

Extend Pi_0 only by these same original endpoints and conditional
currents:
d bar Pi_0=beta_k g_k(C,D) omega_ak Q_ak(C) omega_bk Q_bk(D).
It remains a probability, with marginal Pi_0 and one g. Write Z_C,Y_C
and Z_D,Y_D for the corresponding endpoint-dependent marks. Then the
full normalized actual moving energy is exactly
\[
\begin{split}
\frac{\sum_kE_{P_t}\|T_k(O_t)\|_{\rm HS}^2}{T_0}
=E_{\bar\Pi_0}E_{P_t}\frac{S_{CD}}{g_k(C,D)}
\bigl(&\langle Z_C,Z_D\rangle+\langle Z_C,Y_D\rangle\\
&+\langle Y_C,Z_D\rangle+\langle Y_C,Y_D\rangle\bigr).
\end{split}
\tag{TCI29}
\]
All four signs are retained. Equation TCI10 remains the common likelihood
factor in this identity; inverse ratios inside a moving mark cannot be
silently omitted. Integer counts can be retained as their original
conditional law without changing any formula.

This locates a concrete gap between TCI18/20 and the full tensor.
Those proved fees have the unmodified entry or record weights in
TCI12--13. The natural moving mark in TCI28 instead contains
4upsilon_ak/(G_ak R_C^2) and then the full signed contractions and
g_k(C,D)^(-1) in TCI29. TPL's potential estimate supplies no bound on
that complete expression. Even at zero output the displayed coefficient
is (1+G_ak^2)/(2G_ak), when G_ak>0; it has no uniform constant from
the stated hypotheses alone. For the coefficient alone, a single edge
with w=1, q=1/2 and J decreasing to zero satisfies qF<=w and
rho=(1+tanh J)/2<=1, while G_ak=tanh J decreases to zero.
Here B is empty and H_ak=0: this is not a counterexample to a total
tensor bound. In general H_ak and the other terms can shrink or cancel.
We do not replace the required estimate by the unsupported claim that
the positive curvature fee already dominates it.

## 7. Original Gaussian application and precise limits

For any finite free induced cubic subgraph, with original critical
internal couplings, retain every original rate
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_{y\in\mathbb Z^3}w_R(y)G_{\rm crit}(0,y),\quad
q_x=w_R(x)/\lambda_R,\qquad R\ge1\text{ real}.
\tag{TCI30}
\]
Closed TPL24 and its original Gaussian-root GM5 premise give
F_x^V<=lambda_R, qF<=w and the full rho<=1 by weighted Schur.
The same infinite critical lambda_R is used on every finite graph;
no finite-box Fourier identity or rate adjustment is inserted.
For every pair of different vertices take B=V\{a,k}. TCI7 yields
integral_0^T E_actual||H_ak||_HS^2<=6T, uniformly in the finite graph,
real R and pair. TCI18/20 apply with eta_*=2rho<=2 to either original
Gram choice, and TCI21--29 apply to the true original moving tensor.
Neither a Dobrushin inequality nor a bound on sum q is added.

On a class with already proved actual bounds L<=L_* and M_1<=M_*
on [0,T], TCI19 gives a uniform finite cumulative curvature bound
4eta_*L_*-(7/2)eta_*+4eta_*M_*T+5rho eta_*L_*T.
TCI20 gives its stronger time-weighted version under T rho<1.
This is a conditional application to those already paid quantities,
not a new proof of their bounds or of any particular finite class.

No infinite-volume Pi_0, infinite observation law or exchange of
component/output/volume/mesh limits is proved. The uniform unweighted
finite assertion does not construct them. The full Gaussian is this
route's probe; it does not reduce the original all-real-Schwartz target.
General actual M_1, the signed TCI29 cumulative comparison, MC9,
the positive normalized fourth amplitude and the complete three-dimensional
non-Gaussian conformal scaling limit remain OPEN.

## 8. Sources, reading scope and formation

The complete original current law, root normalization, actual common
denominator and moving tensor identity are old RP. GL/RSM own the
likelihood balance and its Gram-summed sign. TPL owns the two-port
potential, squared-influence bounds and original potential multipliers.
The present new finite assertions are the derivative estimate TCI5--7,
its two original weighted versions TCI14--20, and the explicit
TCI23--29 placement with its unpaid coefficients. Elementary
differentiation and the classical diffusion Bochner identity are not
claimed as new general methods or as a global priority result.

The author personally reread the entire TPL main in this stage, then
again 1--220/220--528; its full final review was reread, including an
explicit reread of the output-clipped source-table/FC11 interval.
RP1--165, RSM165--252 and AC360--410 were directly reread here.
The same author had actually fully read RP266, RSM311, AC-v2 431 and
its complete review383 during the immediately preceding closed WDM
review, and read GL1--200 then. These are personal prior reads,
not the WDM author's or root's readings inherited by this candidate.
Exact objects and role-specific source depths are in the author-freeze.

The [DSS official v3](https://arxiv.org/html/2107.09243v3)
was directly reopened in this stage: its finite
setup, Theorem1.1, Corollary1.3 and signed-scaling warnings were read.
The complete inductive proof was not newly read. TPL's closed source
chain is used within its accepted scope; no general CJN assertion,
current-support FKG or deletion PSD is an input.
Gaussian-root GM main1--100 was also directly reread, including GM5;
only that deterministic convolution is used. Its earlier whole main
and whole review readings during TPL formation remain historical.
A bounded text check of the named frozen TPL/RSM/CCS/BIP/SCF/CIG/CBG,
RP and AC sources located AC's old spatial Bochner interface, which
uses a different generator and does not supply the estimates here.
The search is not a claim that the entire repository lacks a related result.

Before this continuation, the author personally read the final WDM
author reception and confirmed its immutable chain with zero new votes.
That review role does not provide WDM's added hypotheses to this proof.
Source_split_review independently studies actual first mass and supplied
no forming TCI formula or repair. Root assigned only the target and
boundaries; no future reviewer was selected or consulted. The old TPL,
RSM and other sources have their own historical authors/reviewers;
their closure does not constitute a TCI ticket.

All mathematics was analytic. uv Python was limited to text, JSON,
paths, timestamps and exact identities. Only new scratch author records
were written. Frozen predecessors, other units, shared files, repository
and remote were not modified. AGENTS2 was not opened. Full author
self-reading and final identity checks must precede the formal handoff;
an independent full review, actual reception, root adoption and any
publication remain separate future acts.
