# Two-port coupling loss under the original actual Gram average

Unit **Ising 3.3.9**. Sole mathematical author: **/root/repeated_sector_bounds**.
Candidate **TPL-author-v1**, 2026-10-12 UTC. At author formation this has
zero complete independent reviews. Root assigned the next original
positive-time/multiple-contact question and supplied no formula, proof step
or repair. No future reviewer was selected or consulted during formation.

We prove a dimension-independent actual exponential bound for the decrease
of a two-port effective spin interaction, retaining every original interior
observation. The same potential has an original varying-test multiplier
with an O(t^2) gradient coefficient. Its original once-Gram averages,
including a two-port region selected from the initial current record, have
a cumulative bound involving only an O(T^2) terminal Gram term and the
already named actual first-mass integral. No static boundary-size,
total-observation-mass or worst-block cost occurs in these coefficients.

There is a direct application on every finite cubic box: keep any two
vertices and sum all the other spins. The interaction is that of the
true two-spin posterior marginal; all original outputs remain observed.
This is not a current pushforward. The result does not yet bound the full
signed moving tensor or the general actual first mass.

## 1. Original observation and a genuine two-port region

Let G=(V,E,J) be a finite free zero-field pair Ising ferromagnet, with
finite J_e>=0. Zero couplings are allowed. Keep all physical vertices and
all original finite q_i>=0. On I={i:q_i>0}, put
\[
s_i=\sqrt{q_i}\sigma_i,\quad
A=\operatorname{Cov}_0(s),\quad 0<\rho=\|A\|_{\rm op}\le1,\qquad
O_t=t s+B_t^{\rm raw}.
\tag{TPL1}
\]
No bound on sum q_i is assumed. The actual observation filtration has
innovation drift m(z)=E_z s and generator
L=Delta/2+m dot grad. Here the posterior field is h_i=sqrt(q_i)z_i;
the factor exp(-t sum q_i/2) is spin-independent, so m depends only on z.
Source-free observed blocks, if present, remain in A and in the output.

Fix distinct a,b outside B subset V with every positive edge from B to
V\B ending at a or b. Missing contacts and B empty are allowed.
Let H consist of B,a,b, all original B-interior edges and B-to-port edges,
excluding any original ab edge. Define
\[
 Z_B(z;e)=2^{-|B|}\sum_{\sigma_B}
 e^{\,\sum_{ij\subset B}J_{ij}\sigma_i\sigma_j+
       \sum_{i\in B}(\sqrt{q_i}z_i+\epsilon J_{ia}+\eta J_{ib})\sigma_i}
 =e^{c(z)+\ell_a(z)\epsilon+\ell_b(z)\eta+K(z)\epsilon\eta},
 \quad e=(\epsilon,\eta)\in\{\pm1\}^2 .
\tag{TPL2}
\]
Coordinates with q_i=0 have zero observation field. The four logarithms
uniquely determine c,ell_a,ell_b,K. This spin summation retains positive
interior rates; it defines functions of their actual outputs.

Write
\[
g=E_{H,0}\sigma_a\sigma_b\in[0,1),\quad
K_0=\operatorname{arctanh}g=K(0),\quad
\mathsf e_B(z)=K_0-K(z),\quad
c_i=\frac{G^H(i,a)+G^H(i,b)}{1+g},\quad
\eta_B=\sum_{i\in B}q_i c_i^2 .
\tag{TPL3}
\]
Finite couplings give g<1. Zero-field spin flip gives ell_a(0)=ell_b(0)=0.
The old TS/TCP two-port coefficients give c_i=alpha_i+beta_i in [0,1].
Equivalently c_i=E(sigma_i|sigma_a=sigma_b=+1); summing the two
zero-field correlations proves the displayed formula directly.

Finite ferromagnetic association makes the four-weight cross ratio at
any interior field at least one, so K(z)>=0. Add terminal fields
-ell_a(z),-ell_b(z) on the same H. Its terminal covariance then equals
tanh K(z). DSS Corollary1.3 bounds this by the zero-field g. Consequently
\[
0\le\mathsf e_B(z)\le K_0,\qquad \mathsf e_B(0)=0.
\tag{TPL4}
\]
This endpoint-field comparison is the old FC11 principle. It is not
monotonicity as a signed field is scaled, nor an original-current identity.
When g=0 the potential vanishes identically.

## 2. The actual drift, squared influence and quadratic variation

Let v_e(z_B)=E[s_B|e,z_B] be the conditional mean in the original B law
with the two ports pinned to e and the original interior observations.
Because no other outside spin contacts B, conditioning on e separates
B from all other spins and their observations. Hence the full original
posterior satisfies
\[
 m_B(z)=\sum_e p_e(z)v_e(z_B),\quad p_e(z)\ge0,\quad\sum_ep_e(z)=1,
 \qquad v_{--}\le v_e\le v_{++},\quad v_{--}\le m_B\le v_{++}
 \quad\hbox{coordinatewise},
\tag{TPL5}
\]
The weights p_e include every original exterior
output. No product or auxiliary output distribution replaces them.

On the induced B spin graph set b_i=J_{ia}+J_{ib}>=0. DSS Theorem1.1
at arbitrary interior field u gives
m_i(u+b)-m_i(u-b)<=m_i(b)-m_i(-b).
Finite field-order monotonicity sandwiches each mixed pin between these
extremes. Thus, in original output coordinates,
\[
0\le (v_{++}-v_{--})_i\le2\sqrt{q_i}c_i .
\tag{TPL6}
\]
Both uses concern ordinary spin means, not current-support association.

The covariance matrix of s_B under zero-field H has operator norm at most
rho: domain GKS bounds its nonnegative entries by those of the B principal
submatrix of A, and the absolute-value quadratic-form bound gives the norm.
Put Y=sigma_a+sigma_b in H. Then Var(Y)=2(1+g), while
Cov(s_B,Y)=(1+g)(sqrt(q_i)c_i)_i. Covariance Cauchy-Schwarz, optimized
over unit vectors on B, yields
\[
(1+g)^2\eta_B
=\|\operatorname{Cov}(s_B,Y)\|^2
\le2\rho(1+g),\qquad
0\le\eta_B\le\frac{2\rho}{1+g}\le2\rho .
\tag{TPL7}
\]
This costs the squared original influence profile, not sum q_i.

Each conditional logarithm log Z_B(z;e) has gradient v_e and Hessian
C_e=Cov(s_B|e,z_B). DSS on the induced B, followed by domain comparison,
gives 0<=C_e<=rho Id in quadratic-form order. Therefore
\[
\nabla^2\mathsf e_B
=\tfrac14(C_{+-}+C_{-+}-C_{++}-C_{--})
\preceq\tfrac\rho2\operatorname{Id},\qquad
\|\nabla\mathsf e_B\|^2\le\rho\mathsf e_B .
\tag{TPL8}
\]
For the second statement, the global upper Taylor bound at
z-2 grad(e_B)/rho gives
0<=e_B(z-2 grad(e_B)/rho)<=e_B(z)-||grad(e_B)||^2/rho.
The gradient and Hessian are extended by zero on the other output coordinates.
The proof uses positivity of e_B, not convexity of e_B.

The trace identity tr C_e=sum_{i in B}q_i-||v_e||^2 follows from
sigma_i^2=1. Differentiating the four logarithms in TPL2, the common
sum q_i cancels. With the actual m_B of TPL5 one obtains exactly
\[
\begin{split}
\mathscr L\mathsf e_B
&=\tfrac18\bigl(
 \|v_{++}-m_B\|^2+\|v_{--}-m_B\|^2
-\|v_{+-}-m_B\|^2-\|v_{-+}-m_B\|^2\bigr)\\
&\le\eta_B/2 .
\end{split}
\tag{TPL9}
\]
Indeed for real l<=m<=u,
(l-m)^2+(u-m)^2<=(u-l)^2. Drop the two explicitly subtracted squares,
apply this coordinatewise, and then TPL6. TPL9 does not assert a
nonnegative drift. In particular its negative terms were retained until
their signs justified this upper estimate.

## 3. Actual exponential moments at every finite strength

For T>=0, TPL8–9 imply
\[
 E_{\rm actual}\mathsf e_B(O_T)\le\eta_B T/2,\qquad
 E_{\rm actual}e^{p\mathsf e_B(O_T)}
 \le(1-p\rho T/2)^{-\eta_B/\rho}
 \quad(p>0,\ p\rho T/2<1).
\tag{TPL10}
\]
All quantities are in the original full-output experiment, not a marginal
reference Gaussian. To verify the exponential coefficient, fix admissible
p,T and, for 0<=s<=T, set
\[
 d(s)=1-\tfrac{\rho p}{2}(T-s),\quad
 b(s)=p/d(s),\quad
 a(s)=-\tfrac{\eta_B}{\rho}\log d(s).
\tag{TPL11}
\]
Then b'=-(rho/2)b^2, a'=-(eta_B/2)b, b(T)=p, a(T)=0.
Ito applied to exp(a(s)+b(s)e_B(O_s)) has drift at most zero by TPL8–9.
Its initial value is d(0)^(-eta_B/rho), proving TPL10.
It also proves the corresponding conditional bound at any intermediate s
with right side exp(a(s)+b(s)e_B(O_s)).

There is no localization debt in a fixed finite model: 0<=e_B<=K_0,
all needed first derivatives are bounded, and a,b are bounded on [0,T].
The stochastic integral is square-integrable, so its expectation is zero.
The mean bound follows from ordinary Ito and TPL9. These finite
regularity bounds do not enter the uniform constants.

For t>0 choose p=1/(rho t). Then
\[
 \log E_{\rm actual}e^{\mathsf e_B(O_t)/(\rho t)}
 \le(\eta_B/\rho)\log2\le2\log2,\qquad
 E_{\rm actual}\mathsf e_B(O_t)\le\rho t/(1+g).
\tag{TPL12}
\]
At t=0 use e_B(0)=0, without assigning an infinite p. If B has no active
observation, e_B(O_t)=0 directly. If eta_B=0, TPL10 gives the same
almost-sure zero conclusion. If rho=0, every rate is zero from A_ii=q_i;
all raw observed source tensors vanish and no normalized Gram claim is
formed. No active rho=0 model is invented by taking a formal limit.

## 4. Varying tests and the original once-Gram law

The old RSM6–8 actual-density argument gives, for 0<t rho<1,
\[
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_G(z),\quad
 \nabla^2[-\log p_t]\succeq(t^{-1}-\rho)\operatorname{Id},\quad
 \operatorname{Ent}_{P_t}(\|W\|^2)
 \le\frac{2t}{1-\rho t}E_{P_t}\|\nabla W\|^2 .
\tag{TPL13}
\]
Here zeta_G(z)=E_0 exp(z dot s). This is the classical strong-convexity
log-Sobolev principle specialized in full in RSM, not a new theorem here.
W can be any smooth finite-dimensional tensor with finite value and
gradient square integrals; cutoff approximation gives this usual domain.

Entropy's variational inequality with p=1/(rho t), followed by TPL12–13,
gives the new two-port potential multiplier
\[
\begin{split}
 E_{P_t}[\mathsf e_B\|W\|^2]
 &\le\alpha_\rho(t)E\|\nabla W\|^2
       +\eta_B t(\log2)E\|W\|^2,\\
 \alpha_\rho(t)&=\frac{2\rho t^2}{1-\rho t},\qquad
 \beta_\rho(t)=2\rho t\log2 .
\end{split}
\tag{TPL14}
\]
The second coefficient is at most beta_rho by TPL7. The entropy mechanism
is old RSM; the input TPL8–12 is the new proposed actual coupling estimate.
A zero test has the zero interpretation. The potential is bounded in each
finite model, so the left integral is defined in the stated domain.

Now retain the original source X=sum_x w_x sigma_x, w>=0, F=Gw,
q_iF_i<=w_i, and the full norm hypothesis TPL1. An active root has
f_k=sqrt(q_k)F_k>0. Use the normalized spin partition function
\[
Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{ij\subset U}J_{ij}\sigma_i\sigma_j+
             \sum_{i\in U}h_i\sigma_i\right),\quad
Z_\varnothing=1,\quad \zeta_U=Z_U(h)/Z_U(0).
\]
Its exact sourced-plus-vacuum law is
\[
 Q_k(C)=\frac{\sum_x w_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2 .
\tag{TPL15}
\]
W_xk sums the two original factorial-current weights on induced C,
with boundaries ({x} triangle {k},empty), complete positive union connected
on C, and both physical endpoints. Repeated endpoints retain their root;
W_kk({k})=1. Zero source channels have zero raw weight. Nothing selects
an odd-only component or erases positive even edge counts.

Keep the old RP/GL/RSM notation
\[
\begin{gathered}
 B_C=A-\widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),\quad
 M_C=\sum_{i\in C\cap I}q_i,\quad
 R_C=\zeta_{V\setminus C}/\zeta_G,\quad
 d_C=m-\widetilde m_{V\setminus C},\\
 U_k=E_{Q_k}R_C^2B_C,\quad
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\quad
 \beta_k=4f_k^2/T_0,\quad
 g(C,D)=\langle B_C,B_D\rangle_{\rm HS},\\
 d\Pi_0=\beta_k g(C,D)dQ_k(C)dQ_k(D),\quad
 \mathcal L=\sum_k\beta_kE_{P_t}\|U_k\|^2,\quad
 \mathcal G=\sum_k\beta_kE_{P_t}\|\nabla U_k\|^2,\quad
 \mathcal M_1=E_{\Pi_0}E_{P_t}R_C^2R_D^2(M_C+M_D).
\end{gathered}
\tag{TPL16}
\]
Deleted coordinates are extended by zero. B_C is symmetric and entrywise
nonnegative, not assumed PSD. For each active root,
g(C,D)>=q_k^2>0 and T_0>0. All indices are ordered with coincidences.
The beta_k need not sum to one. With no active root only raw zero is used.

All following averages retain exactly
\[
 p_tR_C^2R_D^2
 =\varphi_t e^{-tq_\Sigma/2}
       \zeta_{V\setminus C}^{\,2}\zeta_{V\setminus D}^{\,2}\zeta_G^{-3}.
\tag{TPL17}
\]
There is one g and the complete original T_0 throughout.

There are two useful versions. First, choose a deterministic valid
two-port potential e_{kij} for each ordered matrix coordinate; setting
some e_{kij}=0 is allowed. Then define
\[
 \mathcal J_{\rm ent}(t)=\sum_{k,i,j}\beta_k
   E_{P_t}[U_k(i,j)^2\mathsf e_{kij}]
 =E_{\Pi_0}E_{P_t}\!\left[
 R_C^2R_D^2\,
 \frac{\sum_{i,j}B_C(i,j)B_D(i,j)\mathsf e_{kij}}{g(C,D)}
 \right].
\tag{TPL18}
\]
This exact identity expands the once-Gram sum; it does not change Pi_0.
It includes a fixed B common to every entry. For the actual two-spin
application below, e_{kij}=e_{ij} for i!=j and e_{kii}=0; this defines a
specific off-diagonal interaction observable, without deleting diagonal
terms from L, G or the original tensor.

Second, for each original finite record (k,C,D), choose a valid two-port
region and potential e_{k,C,D}, or zero. The choice is fixed before seeing
the output and may depend jointly on k,C,D. If it additionally uses
original endpoints or current edge counts, retain their original
conditional law given k,C,D in each displayed average below. This is
the original full-record extension of Pi_0 with the same one-g/T_0
weight, not a new tilt. The proof holds under that extension as well.
Set
\[
 \mathcal J_{\rm rec}(t)=E_{\Pi_0}E_{P_t}
       [R_C^2R_D^2\mathsf e_{k,C,D}],\qquad
 \mathcal P(t)=E_{\Pi_0}E_{P_t}
       [R_C^2R_D^2\|d_C+d_D\|^2]\ge0 .
\tag{TPL19}
\]
No extra root law is introduced. A purported region valid only in the
occupied current support or in a deleted graph does not satisfy TPL2
unless it also has the stipulated contacts in the original physical G.

Apply TPL14 to each U_k(i,j) in TPL18. For TPL19 apply it to the scalar
test R_C R_D and then sum the original nonnegative weights; its gradient
is -R_C R_D(d_C+d_D). Finite partition functions give finite
exponential-linear envelopes for all these tests and derivatives.
Thus each original joint average has the dimension-free bound
\[
 \mathcal J_{\rm ent}\le\alpha_\rho\mathcal G+\beta_\rho\mathcal L,
 \qquad
 \mathcal J_{\rm rec}\le\alpha_\rho\mathcal P+\beta_\rho\mathcal L
 \quad(0<t\rho<1).
\tag{TPL20}
\]
Different potentials for different labels or records cause no extra
count: each inequality uses the same uniform coefficients and preserves
the corresponding original summation weight.

## 5. Cumulative payment with the actual first mass retained

The old exact GL/RSM likelihood balance can also be checked directly.
Differentiating R_C gives grad R_C=-R_C d_C. The induced complement
trace formula gives L R_C^2=R_C^2(-M_C+||d_C||^2).
The product rule, followed by the complete original Gram sum, yields
\[
\begin{gathered}
 \mathcal E_{\rm sc}
 =E_{\Pi_0}E R_C^2R_D^2(\|d_C\|^2+\|d_D\|^2)\ge0,\\
 \mathcal G=4E_{\Pi_0}E R_C^2R_D^2\,d_C\cdot d_D\ge0,\qquad
 \mathcal L'=-\mathcal M_1+\mathcal E_{\rm sc}+\mathcal G,\\
 \mathcal P=\mathcal E_{\rm sc}+\tfrac12\mathcal G
           =\mathcal L'+\mathcal M_1-\tfrac12\mathcal G .
\end{gathered}
\tag{TPL21}
\]
The sign of the mixed contraction follows only after the Gram sum, where
it is a gradient square; no sign for an individual pair is assumed.
Both G and P are therefore at most L'+M_1.

For either one of J_ent or J_rec separately, TPL20–21 and integration by
parts give, for every 0<=T<1/rho,
\[
 \int_0^T\mathcal J_*(t)\,dt
 \le\alpha_\rho(T)\mathcal L(T)
 +\int_0^T\alpha_\rho(t)\mathcal M_1(t)\,dt
 +\int_0^T[\beta_\rho(t)-\alpha_\rho'(t)]\mathcal L(t)\,dt .
\tag{TPL22}
\]
For J_ent an additional nonpositive term
-minus integral alpha E_sc is available; for J_rec it is
-minus one-half integral alpha G. They were dropped only by TPL21's
established signs. Alpha(0)=0 removes the initial boundary term.

A direct derivative gives
\[
 \alpha_\rho'(t)=
 \frac{2\rho t(2-\rho t)}{(1-\rho t)^2}\ge4\rho t
 \ge\beta_\rho(t),\qquad
 \boxed{\ 
 \int_0^T\mathcal J_*
 \le\alpha_\rho(T)\mathcal L(T)
       +\int_0^T\alpha_\rho(t)\mathcal M_1(t)\,dt .\ }
\tag{TPL23}
\]
Every finite-model integral exists on a compact time interval by the
same Gaussian-mixture envelopes. The coefficients contain no graph
size, number of regions, inverse root weight, sum q or static block cost.
This is an actual original weighted cumulative estimate. It retains the
actual first mass; its zero-time bound is not substituted for that input.

## 6. Original Gaussian rates and the true two-spin marginal

Let Lambda be any finite induced subgraph of the critical cubic lattice,
with every original internal coupling beta_c. Use the original
translation-invariant critical free-state two-point function G_crit.
For every real R>=1 keep
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_{x\in\mathbb Z^3}w_R(x)G_{\rm crit}(0,x),\quad
 q_x=w_R(x)/\lambda_R,\quad
 F_x^\Lambda\le(G_{\rm crit}*w_R)(x)\le\lambda_R .
\tag{TPL24}
\]
The last deterministic inequality is old GM5. It follows from the
nonnegative Fourier transform of the lattice Gaussian and the positive
spectral measure of G_crit, while the first comparison is free-domain GKS.
This is not a finite-box Fourier identity. All original rates are strictly
positive; qF<=w and the nonnegative weighted Schur bound give rho<=1.
For a disconnected Lambda, apply this to its blocks with the same original
lambda_R; w is positive on every observed site. No critical exponent is
assumed and no scale subsequence is selected.

For any two distinct sites a,b of this same Lambda take B=V\{a,b}.
It automatically satisfies the physical two-port condition, even when
B has many connected components or cycles. Let P_z^{ab} be the true
two-spin posterior marginal in the full original experiment. Then
\[
 \Theta_{ab}(z):=\tfrac14
 \log\frac{P_z^{ab}(++)P_z^{ab}(--)}
              {P_z^{ab}(+-)P_z^{ab}(-+)}
 =J_{ab}+K(z_B),\qquad
 \mathsf e_{ab}(z)=\Theta_{ab}(0)-\Theta_{ab}(z).
\tag{TPL25}
\]
Original endpoint observation fields cancel from the cross ratio, but
their actual observations are still present in the output law and drift.
The original direct edge J_ab is unchanged. TPL25 is an identity of
posterior spin marginals, not of projected currents, holes or Gram tensors.

TPL10–12 with p=1/t (or their stronger rho-dependent version) give
uniformly in Lambda, all real R>=1, and a!=b,
\[
0\le E_{\rm actual}\mathsf e_{ab}(O_t)\le t,\qquad
E_{\rm actual}e^{\mathsf e_{ab}(O_t)/t}\le4
\quad(t>0).
\tag{TPL26}
\]
For the second assertion rho<=1 permits Jensen from TPL12, or direct
TPL10 at p=1/t; the bound 4 is independent of the terminal correlation.
Thus this unweighted actual conclusion applies to arbitrary finite
cubic boxes, not only the thin pendant examples.

The original once-Gram versions TPL18–23 apply on these boxes as written.
Their actual L(T) and positive-time M_1 still need control. On any class
where old results have already proved L<=L_* and M_1<=M_*, the new
cumulative fee obeys
\[
 \int_0^T\mathcal J_*
 \le\frac{2\rho T^2}{1-\rho T}L_*
       +\frac{2\rho T^3}{3(1-\rho T)}M_*
 \le4L_*T^2+\tfrac43M_*T^3
 \quad(0\le T\le\tfrac12,\ \rho\le1).
\tag{TPL27}
\]
For example the now fully reviewed and actually author-accepted PLM class
has L_*=c_core^2 d_*^8 and M_*=4 c_core^2 d_*^9, independent of its number
of pendant pieces. This application also allows a region selected from
the original current record as in TPL19. The PLM theorem and its constants
are old inputs here; neither its zero-field locality nor its proof is
recounted as a new result.

## 7. Actual sources, formation sequence and remaining gap

The original finite law, one-g normalization, fixed deletion matrices,
actual P^-3 and likelihood balance are old RP/GL/RSM. Classical entropy
and strong-convexity LSI are credited through RSM's complete specialized
coefficient proof. TS/TCP own the zero-field two-port source coefficients;
FC11 owns the endpoint-field maximization principle. The new candidate
is TPL7–12's actual squared-influence/generator payment and its
TPL14/18–23 applications to the unchanged original Gram average.

The [Ding–Song–Sun official v3](https://arxiv.org/html/2107.09243v3)
finite setup, Theorem1.1 and Corollary1.3 were directly opened and read in
this stage, with their warnings against signed-field scaling monotonicity.
The theorem's complete inductive proof was not newly read. No all-order
CJN assertion, current-support FKG or PSD deletion order is a premise.

Actual source reads are recorded exactly in the author-freeze. In this
stage TS main and complete review were fully reread; TCP1–220 and later
1–95, FC1–225, TG1–190, and RSM1–145/175–234 were directly reread.
Their earlier personal authorship or complete accepted readings remain
historical, not additional current-stage full reads. Gaussian-root GM201
and its complete review114 were directly fully read; only its deterministic
GM5 is used, not its IIC mass law or an infinite random-complement theorem.

The newly public peer3.3.2 MP main373 and its full567LF review/reception
reader at fixed cf09d8c9e46da446d1a0f46d942821e50f7dd16e were fully read;
the initially clipped review interval was explicitly reread. MP proves a
zero-field shared cut-normalizer/response inequality for its own original
inverse row. It is not a theorem about this original actual Gaussian
channel and is not a TPL premise. Bounded text checks of the named cached
FC/TS/ALB/joint sources and own CBG/CIG/BIP/SCF/CPH did not locate the
same actual interaction-loss estimate. This is not a whole-repository or
global priority claim and imports no unseen proof.

Two prior private coupling-loss checkpoints were saved independently.
The first used a weaker actual entropy mean bound; the second recorded
the direct generator and preliminary multiplier. Neither was externally
reviewed or adopted. The original NRK review and subsequent PLM actual
author reception were completed in separate roles during this formation
period. On PLM's final ticket arrival, the latter checkpoint was saved
and formation paused for actual whole-ticket reception, then resumed.
No forming TPL formula or repair was supplied to another prospective
reviewer. Root received status only; no proof feedback was requested.

The potential quantifies one interaction coordinate of a true posterior
spin marginal. It does not control all induced one-site fields, identify
zero-field current/deletion laws with a positive-field effective graph,
or dominate the complete moving covariance/Hessian expression. In
particular no bound of the original full signed nonlinear remainder by
these positive interaction-loss averages has been proved here.
Original actual M_1 and the remaining signed cumulative terms are still
unpaid on general cubic boxes. TPL23 preserves those actual quantities;
it does not rename them as a solution.

No infinite-volume Pi_0 construction or exchange of output/current/scale
limits is asserted. Full Gaussian q=w/lambda is the original probe of this
route and does not shrink input/problem.md's requirement for all real
Schwartz tests. Positive fourth amplitude, the all-real-mesh non-Gaussian
field limit and its complete conformal/Schwinger/OS/clustering requirements
remain OPEN. All mathematics was analytic; uv Python was confined to
text, JSON, paths, hashes and time. Only new scratch author objects were
written. Frozen predecessors, repository, peers, shared files and remote
were not modified; their readings were limited to the stated scope.
AGENTS2 was not opened.
