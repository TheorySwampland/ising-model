# Actual payment of the repeated-observation part of the original tensor

Ising **3.3.9**, 2026-10-13 UTC. Sole mathematical author:
**/root/repeated_sector_bounds**. Candidate **ROT-author-v1**, with
zero completed reviews and no adoption claim. Root supplied the target
of a genuine original signed-budget increment, not a formula, proof
step or repair. No prospective complete reviewer has been selected
or consulted during formation.

This finite result pays the portion of the **unmodified full moving
fourth tensor** in which at least two of its three observation labels
coincide. It preserves the complete source, all source endpoints, the
original current law, the original full T0, one Gram weight and the
one actual output. All finite positive times are allowed.

These coincidences are among observation labels, not a restriction
to equal source endpoints. The complementary three-distinct-observation
sector, the general actual first mass and the full signed closure
remain unpaid. No nonvanishing fraction of the total energy is proved.

## 1. Original finite experiment and inherited identities

Use the finite loopless free zero-field pair-Ising ferromagnet with
finite nonnegative couplings, nonnegative original source
X=sum_x w_x sigma_x, G_ij=E_0 sigma_i sigma_j and F=Gw.
Keep fixed rates q_i>=0 satisfying q_i F_i<=w_i. On the entire
observed space I={q_i>0}, set
\[
s_i=\sqrt{q_i}\sigma_i,\qquad A=E_0ss^{\mathsf T},
\qquad 0<\rho=\|A\|_{\rm op}\le1,\qquad f_k=\sqrt{q_k}F_k.
\tag{ROT1}
\]
The covariance cap includes unrelated source-free observed blocks;
they are not removed by a vacuous adaptation inequality. Source
weights on zero-rate vertices remain in X. Normalized sums require
an active root f_k>0. With none, only the raw-zero convention applies.

For each active root, keep the original complete factorial
sourced-plus-vacuum law Q_k, with endpoint probability w_xG_xk/F_k.
Both full integer currents and their entire positive-support union
root component C are retained, including positive even occupancies
and repeated physical endpoints. In particular every C contains k.
With the same finite normalized partitions as RP/RNI, write
\[
R_C(z)=\frac{\zeta_{C^c}(z)}{\zeta_V(z)},\quad
\zeta_U(z)=E_{0,U}e^{z\cdot s_U},\quad
B_C=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s),\quad
B_k^0=E_{Q_k}B_C.
\tag{ROT2}
\]
Deleted vectors and matrices are extended by zero. Set
\[
g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\quad
T_0=4\sum_k f_k^2\|B_k^0\|_{\rm HS}^2,\quad
\beta_k=\frac{4f_k^2}{T_0},\quad
d\Pi_0=\beta_k g_k(C,D)\,dQ_k(C)dQ_k(D).
\tag{ROT3}
\]
There is one g and the complete original denominator. Each supported
g>=q_k²>0, and T0>0 in the active case. The beta_k do not sum to one;
the identity used below is sum beta_k ||B_k^0||²=1.
All matrix and tensor sums retain ordered physical labels.

The original observation, posterior covariance and root covariance are
\[
O_t=ts+B_t^{\rm raw},\quad m(z)=E_hs,\quad
\mathsf C(z)=\operatorname{Cov}_h(s),\quad
r_k(z)=\operatorname{Cov}_h(X,s_k),\quad h_i=\sqrt{q_i}z_i.
\tag{ROT4}
\]
Here one original spin sample and independent Brownian noise generate
the whole path. Its generator is L=Delta/2+m dot grad.
Because ||s||²=sum q_i is deterministic, the posterior has exactly
the displayed field at every time.

The old RP/RNI identities, in these weighted coordinates, are
\[
\begin{gathered}
a_k=\frac{r_k}{f_k}=E_{Q_k}R_C^2\in(0,1],\quad
Y_k=-\log a_k,\quad
\pi_{k,z}(C)=Q_k(C)R_C^2/a_k,\\
d_C=m-\widetilde E_{C^c,h}s,\quad
\widehat d_k=E_{\pi_{k,z}}d_C,\quad
\nabla\log a_k=-2\widehat d_k,\quad
\|\widehat d_k\|^2\le\rho Y_k.
\end{gathered}
\tag{ROT5}
\]
The finite pi normalization is algebra inside the original root sum,
not a replacement current or observation law. The global score
inequality is RNI9, not a new lemma here.

For clarity about its exact input, the positive numerator
sum_C Q_k(C) zeta_{C^c}² has convex logarithm, so
Hess log a_k >= -2rho Id. Taylor along grad log a_k/(2rho) and
the all-real ceiling a_k<=1 yield
||grad log a_k||²<=4rho Y_k, which proves the last part of ROT5.
The ceiling and the entrywise bound
\[
0\le\mathsf C_{ij}(z)\le A_{ij}
\tag{ROT6}
\]
use the scoped DSS arbitrary-real-field comparison and ferromagnetic
association. This is not the stronger Loewner assertion C<=A.
Neither inverse-a moments nor a restriction t rho<1 is used below.

Keep the genuine full moving tensor and its root matrix:
\[
\mathcal T_{kij}(z)=-\kappa_{4,h}(X,s_k,s_i,s_j)
=[T_k(z)]_{ij},\qquad
T_k=2f_kE_{Q_k}[R_C^2H_C],
\quad H_C=\mathsf C-\widetilde{\mathsf C}_{C^c}-2d_Cd_C^{\mathsf T}.
\tag{ROT7}
\]
The tensor is symmetric in its **three observation labels** k,i,j.
The source X is not interchanged with an observation label.
All derivatives, including repeated ones, are finite exponential-sum
derivatives. At zero, T_k(0)=2f_kB_k^0.

## 2. An exact repeated-root row and its actual time control

Because s_k²=q_k identically, direct differentiation of r_k gives
\[
\partial_k r_k=\kappa_{3,h}(X,s_k,s_k)=-2m_kr_k.
\tag{ROT8}
\]
For example expansion of this third cumulant cancels
q_k E_hX against E_hX E_hs_k²; the remaining two mixed mean
products give exactly -2m_k Cov_h(X,s_k).
Differentiate ROT8 once in j and use grad m_k=C_kdot and ROT5:
\[
\boxed{\quad
\frac{\mathcal T_{kkj}}{2f_k}
=a_k\bigl(\mathsf C_{kj}-2m_k(\widehat d_k)_j\bigr).
\quad}
\tag{ROT9}
\]
The source is still the full X, not only its term at k.
The plus sign in -partial_j(-2m_kr_k) and the factor two
inside the bracket have both been retained.
Equivalently, since every current component contains its root,
the complement covariance row at k is zero and (d_C)_k=m_k;
averaging the full H_C in ROT7 gives the same identity.

The initial row has no posterior or current fluctuation:
\[
(B_C)_{kj}=A_{kj},\qquad
(B_k^0)_{kj}=A_{kj},\qquad
\mathcal T_{kkj}(0)=2f_kA_{kj}.
\tag{ROT10}
\]
This follows directly from zero extension at the physical root,
including the double-vacuum repeated-endpoint channel. It is not
an assertion that individual B_C are PSD.

Under the original innovation, the posterior mean m_k is a bounded
martingale starting at zero, with stochastic differential
dm_k=sum_j C_kj dW_j. One can check this without a filtering
black box: Delta zeta=q_sum zeta and its numerator have the same
eigenvalue, so L m_k=0, while grad m_k=C_kdot.
Finite spins justify the actual Itô isometry at every finite time.
The entrywise field comparison ROT6 then gives
\[
\boxed{\quad
E_{P_t}m_k(O_t)^2
=\int_0^t E_{P_u}\|\mathsf C_{k\cdot}(O_u)\|^2du
\le t\|A_{k\cdot}\|^2 .
\quad}
\tag{ROT11}
\]
No new law is introduced. This inequality is for one physical
posterior spin mean, not the full source mean or a conditioned pair.

The scalar maximum of y e^{-2y} over y>=0 is 1/(2e).
Thus the already paid root-score estimate ROT5 implies
\[
a_k^2\|\widehat d_k\|^2\le\frac{\rho}{2e}.
\tag{ROT12}
\]
This is pointwise in the same actual output. Combined with ROT6/11,
Minkowski in the vector L²(P_t) norm applied to ROT9 proves
\[
\begin{split}
\left(E_{P_t}\left\|\frac{(T_k)_{k\cdot}}{2f_k}\right\|^2\right)^{1/2}
&\le \|A_{k\cdot}\|
 +2\sqrt{\rho/(2e)}\,(E_{P_t}m_k^2)^{1/2}\\
&\le\bigl(1+\sqrt{2\rho t/e}\bigr)\|A_{k\cdot}\|.
\end{split}
\tag{ROT13}
\]
All finite t>=0 are allowed. At zero the exact value is ROT10.
No separate bound on the unsigned pieces of the original four-way
TCI decomposition is being assumed; ROT9 was obtained from their
complete true tensor before estimating this row.

## 3. Original complete normalization and all repeated observations

Define the deterministic original fraction and the repeated-root energy
\[
\eta_0=\sum_k\beta_k\|A_{k\cdot}\|^2,\qquad
\mathcal A(t)=\frac1{T_0}\sum_{k,j}E_{P_t}|\mathcal T_{kkj}|^2.
\tag{ROT14}
\]
By ROT10, 0<eta0<=1 in the active case. In fact A(0)=eta0.
The bound uses ||row_k B_k^0||²<=||B_k^0||_HS² and the original
normalization, never a probability interpretation of beta_k.
Writing c_rho(t)=(1+sqrt(2rho t/e))², ROT13 yields
\[
\boxed{\quad \mathcal A(t)\le c_\rho(t)\eta_0.\quad}
\tag{ROT15}
\]

Let the full repeated-observation sector, with no source-endpoint
restriction, be
\[
\mathcal E_{\rm rep}(t)
=\frac1{T_0}\sum_{k,i,j}
1_{\{k=i\ {\rm or}\ k=j\ {\rm or}\ i=j\}}
E_{P_t}|\mathcal T_{kij}|^2,\qquad
\mathcal D_{\rm diag}(t)=\frac1{T_0}\sum_kE_{P_t}|\mathcal T_{kkk}|^2.
\tag{ROT16}
\]
Permuting the three observation labels is legitimate before any
root division. An inactive observed root belongs to a positive-edge
component with no source; spin factorization makes every corresponding
raw mixed tensor entry zero. Thus all observed labels may be included
in this permutation argument, with inactive entries zero.
Each exactly-two-equal triple has three ordered placements; an
all-equal triple has one. Therefore, exactly,
\[
\mathcal E_{\rm rep}(t)=3\mathcal A(t)-2\mathcal D_{\rm diag}(t)
\le3c_\rho(t)\eta_0\le3c_\rho(t).
\tag{ROT17}
\]
This retains every repeated observation label, including all-equal.
It is distinct from TCI24's equal **source endpoint** a=k, which
still contributes to both repeated and distinct observation sectors.

Integrating the explicit bound, for every finite T>=0,
\[
\boxed{\quad
\int_0^T\mathcal E_{\rm rep}(t)\,dt
\le3\eta_0\left[
T+\frac43\sqrt{\frac{2\rho}{e}}\,T^{3/2}
+\frac{\rho}{e}T^2\right].
\quad}
\tag{ROT18}
\]
These constants are sufficient, not sharp. The exact initial repeated
fraction is 3eta0-2D_diag(0)<=1, rather than the upper bound 3eta0.
If along a specified family eta0 tends to zero, ROT17–18 imply
vanishing repeated energy uniformly on each fixed finite time interval;
this manuscript does not establish that hypothesis for the critical
Gaussian family.

## 4. Exact original Gram and complete signed placement

At each root, let P_rep,k act entrywise on a matrix by keeping entries
ij with i=k or j=k or i=j. This is a deterministic orthogonal mask
in the space of ordered matrix entries, not a vertex subspace
projection and not a new sampled record.
Expanding the complete original Q square in ROT7 gives exactly
\[
\mathcal E_{\rm rep}(t)
=E_{\Pi_0}E_{P_t}\left[
\frac{R_C^2R_D^2}{g_k(C,D)}
\langle P_{{\rm rep},k}H_C,P_{{\rm rep},k}H_D\rangle_{\rm HS}\right].
\tag{ROT19}
\]
One g cancels inside the unchanged original finite sum. The kernel
may be signed; its whole sum is the nonnegative tensor sector.
There is no second sampling of the output. In particular
p_tR_C²R_D²=e^{-t(M_C+M_D)}(p_C,t^0)²(p_D,t^0)²p_t^{-3},
on the same full observation space, exactly as RP/RNI.

In the full-positive-rate domain of TCI26–29, retain its original
endpoint extension bar Pi0 and H_C=Z_C+Y_C. Substituting in ROT19
gives all four terms
<PZ_C,PZ_D>+<PZ_C,PY_D>+<PY_C,PZ_D>+<PY_C,PY_D>,
each with the same original S/g and complete endpoint coefficients.
No individual absolute-value estimate follows. Source onsite Z=0
still keeps Y=H; repeated observation labels do not remove it.

The complementary entry mask keeps k,i,j all distinct, so
\[
\frac1{T_0}\sum_kE_{P_t}\|T_k\|_{\rm HS}^2
=\mathcal E_{\rm rep}(t)+\mathcal E_{\rm distinct}(t).
\tag{ROT20}
\]
Both are parts of the same original tensor. Only the first is paid
here. No initial spectral multiplier is inserted in ROT16–20.

## 5. Original Gaussian rates and remaining limitations

On every finite free induced cubic graph at critical internal coupling
retain the strictly positive w_R(x)=exp(-|x|²/(2R²)),
the original infinite lambda_R=sum_y w_R(y)G_crit(0,y), and
q_x=w_R(x)/lambda_R, for all real R>=1.
The old GM5 convolution bound and free-domain comparison give
F_x^V<=lambda_R. With the positive Schur vector sqrt(w_R),
A^V sqrt(w_R)<=sqrt(w_R), so rho<=1 and the original adaptation holds.
This is the same finite Gaussian contract as MOP22, not a new
normalization or deletion of small positive rates.

Consequently ROT17–18 have common constants on these finite models,
using rho<=1 and eta0<=1. They do not prove that the paid part
retains any nonvanishing fraction, or that eta0 tends to zero.
No infinite Pi0 or infinite observation process, spectral passage,
or all-real-scale convergence is constructed.

The three-distinct-observation tensor, full TCI29, MC9 and the
RNI/RSM signed cumulative closure remain unpaid. General actual
M1 is not bounded by this result. The source X remains full:
the original all-real-Schwartz non-Gaussian conformal-limit problem,
positive normalized fourth amplitude and associated OS/cluster
and conformal transformation requirements remain OPEN.

## 6. Formation, bounded comparison and actual source scope

RP owns the original current/Gram/moving identity and common density.
RNI owns the global root-score ceiling used in ROT12.
The binary repeated-spin cumulant identity and the posterior mean
martingale are elementary; the latter is also explicit in the old
RDE/TSD generator work. Their combination with the immutable physical
root row and the **original** tensor normalization is the finite
payment claimed here. Permutation counting is elementary.

This stage freshly read MOP full352, RSM1–180 of311, RP155–266,
RNI1–145, TCI410–535 and Gaussian-root GM1–110 of201.
It personally received the final MOP review213 and delivery402 and
fully selfread its separate acceptance68 during this stage.
Earlier in the separately completed TSD review, I actually read
RP1–165, RDE main264 and its review223/acceptance78, plus the
specified DSS official finite setup/Cor1.3/derivative sections.
Those are explicitly reused personal readings, not new whole-source
reads or anyone else's inherited reading.

Bounded keyword searches of the named frozen RP/RNI/RSM/GCL/ZMC/TCI/UC
and of the MOP/CCS/AC/initial-GM neighborhood were navigation only.
Direct RP155–266 shows that its diagonal NL6/RP6–8 payments concern
component occupancy/mass, not this positive-time repeated-observation
tensor sector. Direct TCI410–535 distinguishes its source onsite
identity and four-term interface. The observed old passages do not
state ROT15–18. This is no whole-repository or global priority claim.

The earlier post-MOP low-spectrum forming note is only route history,
with no new theorem or adopted premise. The still unproved general
low-spectrum route is not renamed as this repeated-label result.
Root received only scope status during formation and supplied no
formula or repair. No future reviewer received forming mathematics.
The completed TSD review/reception is a separate chain and adds no
vote here. Old authorship and cross-review relationships remain
as recorded, without a claim of independence from every predecessor.

Only hand analysis and new scratch text/identity administration were
used. No numerical mathematics, CAS, enumeration, simulation,
received checker, AGENTS2 body, forming peer proof/review, repository,
stage, remote, other-unit or shared-file mutation occurred.
Complete author selfreading, source identity binding and a final
preservation guard must precede formal handoff of this candidate.
