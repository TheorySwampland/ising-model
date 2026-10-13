# Post-TCI checkpoint: pair log curvature and its signed boundary

Ising **3.3.9**, 2026-10-13 UTC. Sole author:
**/root/repeated_sector_bounds**. This is a narrow analytic checkpoint,
with zero complete reviews and no root adoption claimed. TCI's two
author-frozen objects are unchanged and its sole complete review is
being performed separately. That forming review has not been opened.
No TCI estimate awaiting that review is a premise of this checkpoint:
the algebra needed below is written out from the old finite RP/TPL law.

## 1. A tempting source-aggregate route is already paid

In the original finite free zero-field ferromagnet with finite J_e>=0,
keep q_i>=0, s_i=sqrt(q_i)sigma_i on I={q_i>0}, and the actual
O_t=ts+B_t, with raw Brownian motion independent of the original spin.
Its innovation generator is L=Delta/2+m dot grad. Let
X=sum w_i sigma_i, w_i>=0, F=Gw, q_iF_i<=w_i and
0<||Cov_0(s)||=rho<=1. Root fractions below use only f_k>0;
with no active root no normalized object is formed. The exact quantities
\[
r_k=\operatorname{Cov}_h(X,s_k),\quad f_k=\sqrt{q_k}F_k,\quad
a_k=r_k/f_k=E_{Q_k}R_C^2,\quad
\gamma_k=\frac{(\mathsf C r)_k}{r_k},\qquad
0\le\gamma_k\le1,\quad La_k=-\gamma_ka_k
\tag{PTC1}
\]
are already RNI5--7, not a new observation. Its proof uses q_i c_i<=w_i
for c_i=Cov_h(X,sigma_i), the nonnegative spin covariances, and the
original complete source sum. RNI10--13 already give the logarithmic
SDE, inverse moments, score integral and mean bounds. A conditional
semigroup formulation of the same bounded killing does not pay a new
matrix-mark or full-tensor budget. No fresh theorem is counted for it.

## 2. Exact normalized pair-curvature identity

Now fix different physical a,k with zero-field G_ak>0 and keep the same
original rates and actual output. For clarity take all q_i>0, as in the
original Gaussian route. In the old two-source-plus-vacuum law Q_ak(C),
C is the complete positive union component, containing both physical
marks; positive even counts are retained. Write
\[
a_{ak}(z)=\frac{\operatorname{Cov}_h(\sigma_a,\sigma_k)}{G_{ak}}
=E_{Q_{ak}}R_C^2>0,\qquad
\pi_{ak,z}(C)=Q_{ak}(C)R_C^2/a_{ak}(z).
\tag{PTC2}
\]
Here R_C=zeta_(V\C)/zeta_G, where
zeta_U=E_(U,0)exp(z dot s_U), with deleted coordinates extended by zero.
Q_ak is the original source-(ak), vacuum law on the same graph, not
a projected spin law or an experiment with altered rates.
This is RP's pair-source covariance identity. The normalized pi is only
notation for an algebraic sum, not a replacement for Q, Pi_0 or P_t.
Source adaptation for a single delta_a with all these rates is not
asserted. In particular RNI's adapted inverse-moment theorem is not
applied to this pair normalization.

The positive numerator N_ak=sum_C Q_ak(C)zeta_(V\C)^2 satisfies
a_ak=N_ak/zeta_G^2. Differentiating its log as a finite positive mixture
gives exactly
\[
\tfrac12\nabla^2\log a_{ak}
=E_{\pi_{ak}}\widetilde{\mathsf C}_{V\setminus C}
 +2\operatorname{Cov}_{\pi_{ak}}(\widetilde m_{V\setminus C})
 -\mathsf C.
\tag{PTC3}
\]
Each complement mean/covariance is at the original restricted real
field and zero-extended. This is the algebra underlying old RNI8,
now written for a pair; it does not require its adapted killing bound.
Both terms preceding minus C on the right are PSD.

Let p_e be the four true posterior probabilities of the ports, and
Theta=(1/4)log(p_++p_--/(p_+-p_-+)). With B=V\{a,k}, old TPL gives
Theta=J_ak+K_B and e=Theta(0)-Theta. Put p=grad e and H=Hess e.
Let u_e=E[s|ports=e,z], C_e=Cov(s|ports=e,z) and bar C=(1/4)sum_e C_e;
these are full vectors/matrices including pinned port rows as zero
covariance rows. All C_e are PSD and at most rho Id.

Set c^sharp=(1/2)sum_e log p_e. The pair determinant is
\(D=p_{++}p_{--}-p_{+-}p_{-+}=2e^{c^\sharp}\sinh(2\Theta)\), and
Cov_h(s_a,s_k)=4sqrt(q_aq_k)D. Moreover
Hess c^sharp=2(bar C-C). Taking the Hessian of log D therefore yields
\[
\tfrac12\nabla^2\log a_{ak}
=\bar{\mathsf C}^{ak}-\mathsf C
 -\coth(2\Theta_{ak})H_{ak}
 -2\operatorname{csch}^2(2\Theta_{ak})p_{ak}p_{ak}^T .
\tag{PTC4}
\]
All probabilities are strictly positive. G_ak>0 and the original
positive pair-current sum give positive actual covariance, hence
Theta_ak>0 at every finite output; the hyperbolic denominators are
evaluated only there.

Equating PTC3 and PTC4 gives
\[
\boxed{\begin{split}
\mathsf D_{ak}
&:=\coth(2\Theta_{ak})H_{ak}
   +2\operatorname{csch}^2(2\Theta_{ak})p_{ak}p_{ak}^T\\
&=\bar{\mathsf C}^{ak}
-E_{\pi_{ak}}\widetilde{\mathsf C}_{V\setminus C}
-2\operatorname{Cov}_{\pi_{ak}}(\widetilde m_{V\setminus C})
\preceq\bar{\mathsf C}^{ak}\preceq\rho\,\mathrm{Id}.
\end{split}}
\tag{PTC5}
\]
This is a genuine one-sided comparison, not an HS-square estimate.
It is the old positive log-numerator mechanism expressed in the
two-port coordinates, not an independent new correlation principle.

## 3. Original source aggregation does not close the signed square

Let omega_ak=w_aG_ak/F_k be the original endpoint prior of Q_k, including
a=k. Its exact posterior normalization inside the finite root sum is
\[
\nu_{ak}(z)=\omega_{ak}a_{ak}(z)/a_k(z)
=\frac{w_a\operatorname{Cov}_h(\sigma_a,\sigma_k)}
        {\operatorname{Cov}_h(X,\sigma_k)},\qquad \sum_a\nu_{ak}=1.
\tag{PTC6}
\]
For a=k the covariance is Var_h(sigma_k), with its old repeated-mark
double-vacuum law. All root denominators are taken only for f_k>0.
For G_ak=0 the raw endpoint weight is zero; no inverse or hyperbolic
expression is evaluated. No law is changed by writing this normalization.

The off-diagonal source-averaged block consequently has
\[
\sum_{a\ne k}\nu_{ak}\mathsf D_{ak}
\preceq\sum_{a\ne k}\nu_{ak}\bar{\mathsf C}^{ak}
\preceq\rho\,\mathrm{Id}.
\tag{PTC7}
\]
The two covariance terms subtracted in PTC5, all on-site contributions,
and the complete cross terms in the full moving tensor still remain.
For a PSD test A this comparison permits contraction with A, but the
original fixed B_C and actual U_k are not assumed PSD. Old RNI24--26
already explicitly separates its PSD zero-output mean from an indefinite
actual adapted U_k. No new PSD counterexample is sought or claimed here.
Even with a PSD test, the bound rho tr(A) is not automatically controlled
by the original HS-square normalizer T_0.

In particular PTC5/7 cannot be squared in Loewner order to bound the
original sum of signed HS contractions. The negative covariance block
has no two-sided bound from these calculations. The original full
record weight remains beta_k g_k(C,D)Q_k(C)Q_k(D), with
beta_k=4f_k^2/T_0, one g, and the complete
T_0=4sum_k f_k^2||E_Q B_C||_HS^2. The common actual likelihood is still
p_tR_C^2R_D^2, hence the unchanged original p_C^2p_D^2/p_t^3 factor
with its mass damping. Neither pi_ak nor nu is substituted for that law.
This checkpoint proves no new cumulative bound for the full signed
tensor or its cross remainder.

## 4. Sources and exact status

Current-stage actual reading: RNI main1--240, including its complete
bounded-killing and log-numerator derivations, and 350--401 for its
already published PSD boundary; a named-file locator search through
that frozen main; RSM235--311 for the already retained
signed interface and prior scope. The same author had previously formed
and fully read/review-received RNI/RSM. Those historical acts are not
new tickets. RP1--165 and the complete closed TPL main/review/actual
reception were personally read in the just-completed TCI formation;
the definitions and elementary differentiation used here are restated
explicitly, without adopting a pending TCI inequality.

Root requested this independent continuation and provided no new
formation steps. Source_split_review is independently reviewing frozen
TCI and pursuing actual M1; no forming mathematics was exchanged and
no forming review was opened. This is a bounded old-source placement
plus the explicit one-sided rewrite, not a claim of global novelty.
Original actual M1, general signed/moving cumulative comparison and
the original non-Gaussian conformal problem remain OPEN.

Only this new scratch checkpoint and its identity record are written.
All old frozen objects, peer/shared/repo/remote remain unchanged.
AGENTS2 was not read. Mathematics is analytic; uv Python is confined
to text/JSON/path/time/byte/hash administration. No numerical or symbolic
mathematical program, received helper, enumeration or simulation runs.
