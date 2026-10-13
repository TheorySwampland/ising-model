# Full moving-root operator and initial spectral payment

Ising **3.3.9**, 2026-10-13 UTC. Sole mathematical author:
**/root/repeated_sector_bounds**. This is **MOP-author-v1**, awaiting
a separately designated complete nonauthor review: **0 completed votes**.
Root supplied the original signed-budget target and boundaries, not a
formula, proof step or repair. No prospective reviewer received forming
mathematics or was preselected. All predecessors remain frozen.

The new finite conclusion is a uniform operator bound for the **whole**
moving root matrix, followed by an actual original-Gram bound for its
contraction with the fixed initial root matrix. This pays a deterministic
initial spectral sector of the original tensor energy. It retains all
four TCI29 signed terms inside that sector, without separately bounding
the two-port reciprocal coefficients. It does **not** pay the complementary
small-initial-spectrum sector, the general actual first mass, or the
complete RNI21/RSM signed cumulative remainder.

## 1. Original finite experiment and exact normalizations

Use the finite free zero-field pair-Ising ferromagnet with finite
couplings J_e>=0, source X=sum_x w_x sigma_x, w>=0, and F=Gw.
Retain the fixed rates q_i>=0 satisfying q_i F_i<=w_i. On the full
observed space I={i:q_i>0}, set s_i=sqrt(q_i) sigma_i and
\[
A=\operatorname{Cov}_0(s),\qquad
0<\rho=\|A\|_{\rm op}\le1,\qquad f_k=\sqrt{q_k}F_k.
\tag{MOP1}
\]
The cap is on the entire observed space, including unrelated observed
blocks. Normalized statements use active roots f_k>0. With none, the
raw tensor is zero and no T0 inverse or normalized law is defined.

Keep RP's complete sourced-plus-vacuum law, not an odd-only current:
\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{C^c}(0)}{Z_V(0)}\right]^2,
\quad R_C(z)=\frac{\zeta_{C^c}(z)}{\zeta_V(z)},
\quad\zeta_U(z)=\frac{Z_U(\sqrt q\,z)}{Z_U(0)}.
\tag{MOP2}
\]
Here Z_U is normalized by 2^{-|U|}; Z_empty=1. W sums both integer
factorial current weights with sources (x triangle k,empty) and
complete connected positive union C, including positive even counts.
Both physical endpoints remain in C when they coincide; in particular
W_kk({k})=1. Deletion means and covariances are extended by zero.

At any real output z, with h=sqrt(q)z, write
\[
\begin{gathered}
\mathsf C=\operatorname{Cov}_h(s),\quad
\mathsf K_C=\widetilde{\operatorname{Cov}}_{C^c,h}(s),\quad
d_C=E_hs-\widetilde E_{C^c,h}s,\\
B_C=A-\mathsf K_C(0),\quad B_k^0=E_{Q_k}B_C,\quad
H_C=\mathsf C-\mathsf K_C-2d_Cd_C^{\mathsf T}.
\end{gathered}
\tag{MOP3}
\]
The matrices B_C are symmetric and entrywise nonnegative at zero, but
are not assumed PSD. The true source-root moving matrix and its original
initial energy, with all ordered derivative labels including onsite, are
\[
\begin{gathered}
T_k(z)=-\kappa_{4,h}(X,s_k,s,s)
       =2f_kE_{Q_k}[R_C^2H_C],\\
T_0=4\sum_k f_k^2\|B_k^0\|_{\rm HS}^2>0,\qquad
\beta_k=4f_k^2/T_0,\qquad
\sum_k\beta_k\|B_k^0\|_{\rm HS}^2=1.
\end{gathered}
\tag{MOP4}
\]
T_0 denotes the scalar normalization, not the root matrix at time zero.
The beta_k are not probability weights. RP1--3 own these identities.
Set g_k(C,D)=<B_C,B_D>_HS. The original root supplies g>=q_k^2>0,
and the unchanged probability is
\[
d\Pi_0=\beta_k g_k(C,D)\,dQ_k(C)\,dQ_k(D).
\tag{MOP5}
\]

The actual output is O_t=t s+B_t^{raw} from one original spin sample.
Here phi_t is the centered N(0,t Id) density and q(C)=sum_{i in C cap I}q_i.
For t>0 its density in z coordinates, and its common pair factor, are
\[
\begin{gathered}
p_t(z)=\varphi_t(z)e^{-t\sum_Iq_i/2}\zeta_V(z),\quad S_{CD}=R_C^2R_D^2,\\
p_tS_{CD}=\varphi_t e^{-t\sum_Iq_i/2}
             \zeta_{C^c}^{2}\zeta_{D^c}^{2}\zeta_V^{-3}
=e^{-t(q(C)+q(D))}\frac{(p_{C,t}^0)^2(p_{D,t}^0)^2}{p_t^3}.
\end{gathered}
\tag{MOP6}
\]
The last densities are the same-coordinate deleted signals of RP5.
No replacement output law or upper bound on sum q is introduced.
At t=0 use the actual point mass at zero.

## 2. A pointwise bound for the complete moving root

Use the finite sum normalization, solely inside the original law,
\[
a_k(z)=E_{Q_k}R_C^2\in(0,1],\quad
Y_k=-\log a_k\ge0,\quad
\pi_{k,z}(C)=Q_k(C)R_C^2/a_k.
\tag{MOP7}
\]
The all-real-field ceiling a_k<=1 is the old RP/RNI input. The scoped
DSS covariance theorem and zero-field domain comparison give
0<=C,K_C<=rho Id. This is a scalar spectral cap, not C<=A or a
PSD deletion order at mixed fields.

For completeness, the precise old CCS4--5 argument used here is short.
Hess log R_C^2=-2(C-K_C)>=-2rho Id, so integration along z to z+u,
then summation under Q_k and a_k(z+u)<=1, gives
\[
E_{\pi_{k,z}}e^{v\cdot d_C(z)}
\le e^{Y_k(z)+\rho\|v\|^2/4}.
\tag{MOP8}
\]
For each unit e, one-dimensional Gaussian completion and Tonelli give
E_pi exp(eta(e.d_C)^2)<=exp(Y_k)(1-rho eta)^(-1/2) for 0<=eta<1/rho.
Jensen at eta=1/(2rho), for every e, therefore gives exactly the old
\[
0\preceq E_\pi[d_Cd_C^{\mathsf T}]
\preceq\rho(\log2+2Y_k)\operatorname{Id}.
\tag{MOP9}
\]
This proof integral is not another physical observation. There is no
dimension-dependent net or trace replacement. MOP8--9 are credited to
CCS, not new inequalities here.

Now keep the whole signed RP mark through its root sum. Define
\[
\mathsf J_k=E_\pi H_C
=\mathsf C-E_\pi\mathsf K_C-2E_\pi d_Cd_C^{\mathsf T},
\qquad \mathsf M_k=\frac{T_k}{2f_k}=a_k\mathsf J_k.
\tag{MOP10}
\]
The new combination of MOP9 with the two covariance caps yields
\[
-\rho(c_0+4Y_k)\operatorname{Id}
\preceq\mathsf J_k\preceq\rho\operatorname{Id},
\qquad c_0=1+2\log2<4.
\tag{MOP11}
\]
Indeed, the upper bound drops two PSD matrices; the lower bound retains
the negative complement covariance and the full noncentered score square.
Multiplication by a_k=e^{-Y_k} is essential. Since
c_0+4Y<=4(1+Y)<=4e^Y for Y>=0, this proves for every real output
\[
\boxed{-4\rho\operatorname{Id}\preceq\mathsf M_k(z)
\preceq\rho\operatorname{Id},\qquad
\|\mathsf M_k(z)\|_{\rm op}\le4\rho,\qquad
\|T_k(z)\|_{\rm op}\le8\rho f_k.}
\tag{MOP12}
\]
This bound is for the full actual moving tensor root, not for frozen
B_C times a scalar estimate, and not for an individual H_C. It uses
neither an inverse-a moment nor the actual first-mass input. Consequently
there is no positive-time restriction in MOP12.

At zero, a_k has its global maximum one. Differentiation gives
Hess a_k(0)=-2B_k^0, whence the old RNI24 fact B_k^0>=0. Also
B_k^0=A-E_Q K_C(0)<=A<=rho Id. Thus
\[
0\preceq B_k^0\preceq\rho\operatorname{Id},\qquad
\mathsf M_k(0)=B_k^0.
\tag{MOP13}
\]
Neither statement asserts B_C>=0 in PSD order at individual C.

## 3. A paid original signed contraction

Consider the fixed-initial-matrix contraction
\[
\mathcal I_{\rm init}(z)
=\frac1{T_0}\sum_k\|T_k(z)B_k^0\|_{\rm HS}^2
=\sum_k\beta_k\|\mathsf M_k(z)B_k^0\|_{\rm HS}^2.
\tag{MOP14}
\]
It uses the original root weights and full T_0; no normalization is
recomputed after matrix insertion. The elementary operator--HS inequality
and MOP4/12 immediately prove
\[
\boxed{0\le\mathcal I_{\rm init}(z)\le16\rho^2,
\quad E_{P_t}\mathcal I_{\rm init}(O_t)\le16\rho^2,
\quad\int_0^T E_{P_t}\mathcal I_{\rm init}(O_t)dt\le16\rho^2T.}
\tag{MOP15}
\]
Every finite t,T>=0 is allowed. At zero the stronger bound
I_init(0)=sum beta_k||(B_k^0)^2||_HS^2<=rho^2 follows from MOP13.

To record exactly which original signed object was paid, expansion of
the finite root square before estimation gives
\[
E_{P_t}\mathcal I_{\rm init}(O_t)
=E_{\Pi_0}E_{P_t}\left[
\frac{S_{CD}}{g_k(C,D)}
\langle H_CB_k^0,H_DB_k^0\rangle_{\rm HS}\right].
\tag{MOP16}
\]
The right kernel can have either sign. The proof did not put absolute
values on its individual records, discard cross terms, square g, or
change the outer actual law. Its common density is exactly MOP6.
All integrals are legitimate in each finite model: finitely many
component sets and spin atoms give finite exponential-linear envelopes,
and the aggregate has the stronger uniform bound MOP15.

## 4. A genuine projected part of the original full tensor budget

Fix any deterministic threshold epsilon>0. At every active root let
\[
P_{k,\epsilon}=\mathbf1_{[\epsilon,\infty)}(B_k^0),\qquad
J_{k,\epsilon}=(B_k^0)^{-1}P_{k,\epsilon}.
\tag{MOP17}
\]
The inverse here is spectral inverse only on this range and zero on its
orthogonal complement. Thus P=B_k^0 J and ||J||_op<=epsilon^{-1};
no inverse is assigned to a zero eigenvalue. These projections depend on
the fixed finite model, not the output, a selected current, or an event.
If epsilon>rho, all these projections are zero and every assertion below
still holds with its displayed upper bound.

Define the actual projected original tensor energy
\[
\mathcal E_\epsilon(t)
=\frac1{T_0}\sum_kE_{P_t}\|T_k(O_t)P_{k,\epsilon}\|_{\rm HS}^2.
\tag{MOP18}
\]
Since T_kP=(T_kB_k^0)J, the paid bound is
\[
\boxed{0\le\mathcal E_\epsilon(t)\le
\epsilon^{-2}E_{P_t}\mathcal I_{\rm init}(O_t)
\le16\rho^2\epsilon^{-2},\qquad
\int_0^T\mathcal E_\epsilon(t)dt\le16\rho^2T\epsilon^{-2}.}
\tag{MOP19}
\]
This is a subspace of the original tensor, not a new sampling law.
In particular its initial value is at most the original total value one.
Projection need not commute with T_k. Orthogonality and cyclicity of
trace, rather than commutation, give the exact decomposition
\[
\frac{\sum_kE_{P_t}\|T_k\|_{\rm HS}^2}{T_0}
=\mathcal E_\epsilon(t)+
\frac{\sum_kE_{P_t}\|T_k(\operatorname{Id}-P_{k,\epsilon})\|_{\rm HS}^2}{T_0}.
\tag{MOP20}
\]
Both terms are nonnegative. The second is **unpaid**. MOP19 is a real
payment of the first, not an estimate of that missing term under a
different name. No fixed epsilon is proved to retain a nonvanishing
fraction in the original scaling problem; the projection can be zero.
Its epsilon^{-2} cost does not allow epsilon to decrease to zero for free.

The exact original-Pi_0 representation of E_epsilon is MOP16 with
B_k^0 in both matrix slots replaced by P_{k,epsilon}. More explicitly,
for the following TCI endpoint representation assume q_i>0 on V, as in
its stated scope and the original Gaussian application below. Then
resolve each Q_k into its original source endpoint, as TCI26, and use
the unchanged endpoint extension bar Pi_0. On supported records set
H_C=Z_C+Y_C exactly as TCI28 (Y_C here is the **matrix mark**, not
the scalar Y_k=-log a_k). For either L_k=B_k^0 or P_{k,epsilon},
\[
\begin{split}
\frac{\sum_kE_{P_t}\|T_kL_k\|_{\rm HS}^2}{T_0}
=E_{\bar\Pi_0}E_{P_t}\frac{S_{CD}}g\bigl(
&\langle Z_CL_k,Z_DL_k\rangle+\langle Z_CL_k,Y_DL_k\rangle\\
&+\langle Y_CL_k,Z_DL_k\rangle+\langle Y_CL_k,Y_DL_k\rangle\bigr).
\end{split}
\tag{MOP21}
\]
Onsite records have Z=0 and retain the full Y=H contribution.
The bound is on the displayed sum, not on the four separate positive
parts. No inverse G_ak or R_C^2 is removed from TCI's component marks;
the proof works after their exact original root sum, MOP10.

## 5. Original Gaussian probe and exact stopping point

On each finite free induced cubic subgraph at critical internal coupling,
keep the full strictly positive source and rates
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_{y\in\mathbb Z^3}w_R(y)G_{\rm crit}(0,y),\quad
q_x=w_R(x)/\lambda_R,\qquad R\ge1\text{ real}.
\tag{MOP22}
\]
The already closed GM5/TCI30 argument gives F_x^V<=lambda_R and
qF<=w. Explicitly, nonnegative covariance comparison and GM5 give
this convolution bound; with the strictly positive Schur vector
u_x=sqrt(w_R(x)), A^V u<=u, hence the full rho<=1. No rate, source
normalizer, or boundary law is adjusted. MOP15 and MOP19 therefore
have constants 16T and 16T/epsilon^2 uniformly on these finite graphs
and all real R>=1. This assertion is about the full finite Gaussian
source, not a compactly truncated replacement within that finite graph.

There is no construction or convergence of an infinite Pi_0 or actual
infinite observation process here. The finite model-dependent spectral
projections have not been passed to any infinite or scaling limit.
Even in finite models the unprojected HS energy can involve arbitrarily
many directions; an operator bound alone supplies no dimension-free
trace bound. The general actual M1, the weak sector in MOP20, the full
TCI29 integral and RNI21/RSM marked-covariance closure remain open.
The full Gaussian is one probe, not a reduction of the original
all-real-Schwartz target. No positive fourth amplitude, uniqueness,
non-Gaussian conformal limit, or full original problem is proved.

## 6. Source precision, bounded comparison and formation

RP owns the original law, full moving identity, one-g normalization and
common p^{-3}. RNI records the inherited DSS root ceiling and the
initial PSD argument.
CCS owns MOP8--9. The new result is their explicit whole-root combination
MOP10--12 and its original normalized payments MOP14--21. The
operator--HS inequality and spectral projection are elementary linear
algebra, not new general principles. TCI owns the two-port decomposition
and all endpoint/onsite coefficients; nothing here claims to improve
its individual curvature or reciprocal-coefficient bounds.

During this stage I personally read all TCI631, RSM311 and CCS167 LF;
CCS's final review205 and actual acceptance82 were newly read in full.
RNI30--180 and210--401 were actually reread, including RNI24.
RP1--165, AC-v2 265--299, MC180--240 and GM1--100 were directly read.
PTC's old 179-LF private curvature checkpoint was fully reread only as
route history, not an adopted prerequisite. Current depths and exact
identities, including metadata-only closure carriers, are in the freeze.
Personal historical authorship/reception of RNI/RSM/TCI/CCS is not a
new ancestor vote; another person's reading is never substituted.

The bounded comparison found AC18's preexisting use of U_k^2 as a PSD
matrix after the original pair sum, and CCS's conditional-score operator
bound. Neither cited interval states the present full moving-root bound
or pays this deterministic initial spectral sector. This is only the
named read scope, not an assertion of whole-repository or global priority.
No latest-remote completeness claim is made. The scoped DSS covariance
input is inherited through the closed CCS/RNI chain; no fresh whole-paper
primary reading or new proof of that theorem is claimed in this stage.

The separate CGMI review/reception-source correction completed during
this stage concerns source bookkeeping only and is not a premise.
In particular RP was identity-only in that CGMI review; the later
RP1--165 semantic reading here does not retroactively change its scope.
No RDE or other forming candidate/review was opened. Root received only
status during formation, no new formula or draft, and supplied no
mathematical feedback. Older cross-review relationships remain as their
own records; no reviewer has yet been assigned to MOP.

All mathematics is analytic. No numerical, symbolic, enumeration or
simulation program ran. uv Python managed only text, JSON, paths,
timestamps and exact byte identities. Only new scratch author records
were written; all frozen predecessors, repository, remote, peer and
shared paths remain unchanged. AGENTS2 was not read. Full author
self-reading, exact freeze and terminal input guard must precede formal
handoff; actual nonauthor review, reception and publication are future
separate acts. The original problem remains **OPEN**.
