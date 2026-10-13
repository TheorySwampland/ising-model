# Absolute two-port rigidity in the original critical Gaussian observation

Ising **3.3.9**, 2026-10-13 UTC. Sole mathematical author:
**/root/repeated_sector_bounds**. Candidate **GTR-author-v1**; zero completed
reviews, no prospective reviewer and no adoption claim at author freeze.
Root supplied the target of an actual original-model improvement, not a
formula, proof step or repair. Only scope/status messages were sent during
formation. No other agent's forming proof or review was opened.

For the prescribed critical state and unchanged Gaussian observation rate,
the absolute two-port coupling loss, its exponential excess and its full
actual curvature integral tend to zero, uniformly over finite free domains,
physical two-port regions and the locations of both ports. The same bounds
hold after selecting a region with the unchanged initial once-Gram law.
The likelihood-weighted potential and curvature interfaces also acquire a
vanishing coefficient, but their remaining actual costs are not paid here.
This distinction is essential: the result does not establish the original
undamped Gram bound, general actual first mass or full signed tensor budget.

## 1. Original state and finite experiments

Let G(x) be the fixed infinite critical free nearest-neighbor two-point
function on Z^3. Retain, for every real R>=1,
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_xw_R(x)G(x),\quad
q_x=w_R(x)/\lambda_R,\quad
B_R=\sum_xw_R(x)G(x)^2,\quad \delta_R=B_R/\lambda_R.
\tag{GTR1}
\]
The previously closed original-state inputs are G(0)=1, 0<=G<=1,
positive definiteness and translation invariance, together with
G(x)<=C/(1+|x|_infty) and lambda_R->infinity. These are the exact inputs
recorded in SFA1–3/10, not a fitted critical exponent. SFA/BQC already own
the qualitative delta_R->0. All sums in GTR1 are the full Gaussians.

Take any nonempty finite free induced domain V of this same lattice, with
the original retained couplings. Set X=sum_{x in V}w_R(x)sigma_x,
s_x=sqrt(q_x)sigma_x, A=Cov_0(s), rho=||A||_op and F=G^V w_R.
Domain comparison and the old Gaussian convolution maximum give
\[
F_x\le\lambda_R,\qquad q_xF_x\le w_R(x),\qquad 0<\rho\le1.
\tag{GTR2}
\]
Every rate on V remains strictly positive, including both ports and the
interior. The same infinite lambda_R is used for every finite V. The
actual process is O_t=ts+B_t^{raw}, with one initial spin sample and
innovation generator L=Delta/2+m dot grad, m=E[s|O_t=z]. There is no
replacement Gaussian output, resampled spin or independent output copy.

Let a!=b be two ports outside B subset V, and require every physical edge
from B to V\B to end at a or b. This is a condition on the original graph,
not merely on current support. The graph H on B,a,b retains its original
interior and port edges but excludes a direct ab edge. With the original
interior observations retained, define its four pin weights by
\[
Z_B(z;\epsilon,\eta)
=e^{c(z)+\ell_a(z)\epsilon+\ell_b(z)\eta+K_B(z)\epsilon\eta},
\quad e_B(z)=K_B(0)-K_B(z),\quad H_B=\nabla_z^2e_B.
\tag{GTR3}
\]
For B=V\{a,b}, e_B is exactly the decrease of the interaction in the
true two-spin posterior marginal. The original direct ab coupling cancels
from that decrease. Empty regions and disconnected port channels are allowed.

## 2. A uniform original-scale influence bound

The square G^2 is positive definite: it is the covariance of the product
of two independent copies of the original spin state. Its finite positive
spectral measure and the nonnegative Fourier transform of the full lattice
Gaussian therefore give, for every lattice a,
\[
\sum_xw_R(x)G(x-a)^2\le B_R.
\tag{GTR4}
\]
Indeed the convolution is the integral of cos(k dot a) times the same
nonnegative Gaussian transform and positive measure as at a=0. Gaussian
absolute summability justifies interchange. This is the same elementary
spectral maximum mechanism as GM5/SFA3, here applied to G^2; it is not a
finite-box Fourier assertion or a new current comparison.

For completeness the original infrared bound yields the elementary rate
\[
B_R\le C\sqrt{\lambda_R},\qquad
0<\delta_R\le1,\qquad
\delta_R\le C\lambda_R^{-1/2}\longrightarrow0.
\tag{GTR5}
\]
To prove it, split at an integer L>=1. On |x|_infty<=L, discard w_R<=1;
shell counting and G^2<=C/(1+|x|)^2 bound the sum by C(L+1).
Outside that cube, G^2<=C G/L, so the remaining weighted sum is at most
C lambda_R/L. Choose L=ceil(sqrt(lambda_R)); lambda_R>=1. The bound
delta_R<=1 follows separately from G^2<=G. No susceptibility exponent
or comparison between independently chosen scales enters this argument.

Use the exact TPL3 influence, without changing it to a boundary count:
\[
g_B=G^H(a,b),\quad
c_i^B=\frac{G^H(i,a)+G^H(i,b)}{1+g_B},\quad
\eta_B=\sum_{i\in B}q_i(c_i^B)^2.
\tag{GTR6}
\]
Finite free domain/edge comparison gives G^H(i,a)<=G(i-a), and similarly
for b. Apply (u+v)^2<=2u^2+2v^2 and GTR4, keeping all q coordinates:
\[
\boxed{\quad \eta_B\le4\delta_R,\qquad
\eta_B\le\eta_*:=\min(2\rho,4\delta_R).\quad}
\tag{GTR7}
\]
The second cap also uses the old TPL7 bound eta_B<=2rho. The ports may
depend on R and may lie arbitrarily far from the Gaussian center. No
pointwise ratio of two Gaussian weights is used. Regions can have
arbitrarily many vertices, cycles or components.

## 3. Genuine actual-time consequences

The already closed TPL8–11 and TCI4–7 give, for each fixed finite model,
\[
e_B\ge0,\ e_B(0)=0,\quad Le_B\le\eta_B/2,\quad
|\nabla e_B|^2\le\rho e_B,\quad
E e^{p e_B(O_t)}\le(1-p\rho t/2)^{-\eta_B/\rho},
\tag{GTR8}
\]
for p>0 and p rho t/2<1, and
\[
\int_0^T E\|H_B(O_t)\|_{HS}^2dt\le3\rho\eta_B T.
\tag{GTR9}
\]
These are inherited actual-innovation statements, including the signed
four-pin covariance contrast in H_B. Their arbitrary-field input is
TPL's centering plus DSS, with FC11 credited for parameterization and
centering, not for the full general comparison. No primary-paper reread
or ancestor review vote is claimed by reusing these closed finite results.

Consequently, uniformly over V,B,a,b and every finite t,T>=0,
\[
E e_B(O_t)\le2t\delta_R,\qquad
E|\nabla e_B(O_t)|^2\le2\rho t\delta_R,\qquad
\int_0^T E\|H_B(O_t)\|_{HS}^2dt\le12\rho T\delta_R.
\tag{GTR10}
\]
All these derivatives use the full original weighted observation space,
not two output coordinates only. In particular the last quantity is a
true positive-time curvature payment tending to zero at fixed T.

For t>0 choose p=1/t in GTR8. Since 0<rho<=1 and
-log(1-rho/2)/rho<=log 2, the exponential excess satisfies
\[
0\le E[e^{e_B(O_t)/t}-1]
\le e^{4(\log2)\delta_R}-1\le15\delta_R.
\tag{GTR11}
\]
The last step is the secant bound for the convex exponential on
0<=delta_R<=1. The middle elementary logarithmic inequality follows
by its nonnegative power series, or its monotonicity in rho. No
uncontrolled exponent eta_B/rho remains as rho tends to zero.
For each integer n>=1 this also gives
E(e_B(O_t)/t)^n<=15 n! delta_R. At t=0 the loss is zero; no infinite
exponential parameter is assigned there.

There is a path statement as well. Stop at the first e_B>=u or at T.
The bounded finite-model potential and its square-integrable stopped
martingale permit ordinary optional stopping in GTR8. Hence
\[
P\{\sup_{0\le t\le T}e_B(O_t)\ge u\}
\le\min\{1,2T\delta_R/u\},\qquad u>0.
\tag{GTR12}
\]
The stopping time is for this selected loss, not a modification of the
observation process. There is no union bound over all possible regions;
GTR12 holds uniformly for any fixed region, including a region selected
independently of the output as below.

## 4. The original initial Gram record is unchanged

For clarity, let Q_k be the original endpoint mixture
w_a G^V(a,k)/F_k with its complete sourced-plus-vacuum integer currents
and complete union root component C. Keep all positive even occupancies,
source coincidences and ordered labels. With zero extension on deletions,
\[
B_C^0=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s),\quad
f_k=\sqrt{q_k}F_k,\quad g_k(C,D)=\langle B_C^0,B_D^0\rangle_{HS},
\quad T_0=4\sum_k f_k^2\|E_{Q_k}B_C^0\|_{HS}^2,
\tag{GTR13}
\]
and dPi_0=(4f_k^2/T_0)g_k(C,D)dQ_k(C)dQ_k(D). This is the original
probability with one g and the complete original T0. The supported
common-root g>=q_k^2 is positive. Original endpoint/count labels can
be retained through their original conditional distribution.

Select a valid physical two-port region, or the zero observable, using
this original record before seeing the output. The original law of the
record remains independent of the actual spin/noise sample. For example
choose B=V\{a,k} from the left source endpoint when a!=k, and choose zero
when a=k. That convention does not set the original onsite tensor to zero.
Every bound GTR10–12 then remains valid after the unchanged Pi_0 average:
\[
E_{\Pi_0}E e_{\rm rec}\le2t\delta_R,\quad
E_{\Pi_0}E[e^{e_{\rm rec}/t}-1]\le15\delta_R,\quad
\int_0^T E_{\Pi_0}E\|H_{\rm rec}\|_{HS}^2dt
\le12\rho T\delta_R.
\tag{GTR14}
\]
Tonelli and the uniform bounds justify this averaging. Infinite integer
counts only mix a finite set of physical region choices in each finite V.
These are actual original-record averages without a likelihood insertion.
They are not identified with the weighted quantities in the next paragraph.

Keep R_C=zeta_{C^c}/zeta_V, S_CD=R_C^2R_D^2 and the old original
L=E_Pi E S_CD, M1=E_Pi E S_CD(M_C+M_D),
M_C=sum_{i in C}q_i. For entry selections keep U_k=E_Q R_C^2B_C^0,
G=sum_k(4f_k^2/T0)E||grad U_k||^2. For record selections keep
P=E_Pi E S_CD||d_C+d_D||^2. The original potential fees of TPL18–19 obey
\[
J_{\rm ent}\le\frac{2\rho t^2}{1-\rho t}G
 +4(\log2)t\delta_R L,\qquad
J_{\rm rec}\le\frac{2\rho t^2}{1-\rho t}P
 +4(\log2)t\delta_R L,
\quad 0<t\rho<1.
\tag{GTR15}
\]
This applies TPL14 before its coarse eta_B<=2rho replacement. It is an
improved original-model coefficient, not a new proof of that multiplier
mechanism. The gradient fee does not tend to zero just because delta_R does.

Let K_ent or K_rec be exactly the likelihood-weighted curvature fees
TCI12–13, separately. Retain Q_* from that same source and eta_* in GTR7.
Its full signed cumulative balance gives
\[
\int_0^T K_*\le2Q_*(T)+\tfrac72\eta_*[L(T)-1]
 +4\eta_*\int_0^T M1+5\rho\eta_*\int_0^T L,
\qquad Q_*(T)\le\eta_*L(T)/4.
\tag{GTR16}
\]
The favorable additional terms remain respectively
-(7 eta_*/2) integral E_sc and -2 eta_* integral G, as in TCI18.
In particular, dropping only these nonpositive terms and the negative
constant gives the actual conditional estimate
\[
\int_0^T K_*\le4\delta_R
 \left[4L(T)+4\int_0^T M1+5\int_0^T L\right].
\tag{GTR17}
\]
Thus costs growing o(delta_R^{-1}) would suffice for this weighted
curvature to vanish. No such estimate for these remaining costs is proved.
The entry and record choices are separate; their sum is not charged once.

All weighted formulas keep, on the same full output,
p_t S_CD=phi_t exp(-t sum q/2) zeta_{C^c}^2 zeta_{D^c}^2 zeta_V^{-3}.
Equivalently this is the same actual p_t^{-3} quotient with the original
mass damping. No independent output or changed current prior enters.

## 5. Precise gain, limits, sources and formation

The gain is the uniform original-scale influence cap GTR7 and its true
actual-time consequences GTR10–14, together with the explicit smaller
coefficient in the unchanged weighted interfaces GTR15–17. TPL/TCI own
the finite generator, exponential, curvature and multiplier mechanisms.
SFA/BQC own qualitative bubble/susceptibility separation. GTR4–5 are
elementary deterministic consequences of their inputs; no general
priority claim about convolution maxima or the split estimate is made.

This is **absolute** two-port rigidity. It does not bound e_B/K_B(0),
H_B/G^V(a,b), the TCI28 inverse factor 1/(G^V(a,k)R_C^2), or any of the
complete four signed terms separately. G^V(a,b) may shrink with distance.
The source sum, its cross terms and original onsite contribution remain
in the full tensor; GTR14 is not an equality for that tensor. Neither
GTR11 nor GTR14 removes S_CD from GTR15–17. General actual M1, L at fixed
positive time, PVU's z=1 tail, full signed moving closure, positive
fourth amplitude and the original conformal scaling-limit problem remain
OPEN. Full Gaussian q is the chosen probe, not a narrowing of the original
request for all real Schwartz tests.

Uniform finite-domain estimates alone construct no infinite observation
or current law. All-real R statements above are deterministic uniform
bounds applied to finite models; no interchange of source/domain/scale
limits or existence of infinite Pi_0 is claimed. Empty V uses raw zero
only. Disconnected ports or empty B have zero coupling loss; no normalized
zero covariance or artificial coincident-port interaction is evaluated.

The exact source and old-chain identities are in the accompanying author
freeze. Fresh operative reading in this stage: TPL1–235,255–339,394–440;
TCI1–170,188–370,370–565; SFA1–235, with overlap of some returned ranges.
The actual output reads are recorded there. Earlier complete self-reads
and actual author receptions of these three closed own-unit sources remain
historical and are not recounted as new ancestor reviews. The new proof
uses those closed finite lemmas, not an unexamined new primary-paper claim.

Bounded navigation read the two new public peer 3.3.5 B72/B73 reports at
1278e93056b733b41e3c0c7e06955df3e2e95f46. Their bodies were not adopted:
the reports concern zero-field cubic closures, not GTR's actual-time claim.
The separately frozen PVU70 full-chain intake is route history. Its gamma
radius cannot be sent to z=1 while changing its p-dependent coefficients;
no new payment was extracted from that route. This manuscript instead uses
the original spatial rate. No OSQ/NCC forming review, SS forming route,
prospective reviewer or mathematical program was used.
