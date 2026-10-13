# Retained derivatives and cumulative coupling-path response budgets — batch 51

**Unit:** Ising 3.3.8. **Date:** 2026-10-13 UTC.
**Mathematical authors:** `/root/global_resume` and `/root`.
**Integrating editor:** `/root/global_resume`.
**Status:** complete author manuscript, prepared for a new independent review.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 0. Result, question and adopted contracts

For the actual full FK law restricted to a fixed retained graph H,
a single-edge all-time heat-bath response A_e obeys the sharp bound
A_e <= (tanh J_e)/2 times the derivative of the retained source-square
expectation. The derivative is of the actual retained observable;
the full Ising source variance is a different observable. An explicit
finite homogeneous graph family has positive A_e while the full
variance derivative vanishes, and saturates the retained bound.
The same family has exact true geometric repair E G=A_e, so that
separation is not caused by slack in a repair certificate.

Along a finite monotone path of retained-edge couplings, the sharp
bound integrates to one half of the retained endpoint gain. Its
fixed-source infinite-free version passes the finite-box integral,
without interchanging a derivative and an infinite-volume limit.
Finite changes of density justify zero-coupling starts. Choosing the
path after an original proper history and before fresh FK samples
gives the same cumulative budget under the unchanged original prior,
without moments of the number of deleted or updated edges. The
finite calibration also rules out replacing the retained endpoint
gain by a constant multiple of the full-variance endpoint gain.

The actual experiment and notation come from
[FU48](finite-update-response-kernels-and-locus-budget-batch-48.md):
S_H is the sum of squared nonnegative source masses of H-clusters,
psi is the H restriction of full FK, and P_infinity^{e} refreshes
one retained edge by the lower-H heat bath while freezing all other
H bits. R=psi S_H-phi_H S_H is the actual response. The exact
single-edge expression is rederived below. The original proper
history and geometric parity-repair law are those of
[GR42](geometric-parity-repair-response-batch-42.md).
[PB18](pinned-prefix-budget-batch-18.md), specifically finite GHS
PB6, supplies the adopted spin inequality; its zero-field right
derivative below proves the four-spin inequality used here.
These sources supply contracts, not a transferred independent-review
vote for this new manuscript. Precise source identities, personal
read scopes and formation attribution are recorded in the
[formation record](../msg/formation-retained-derivative-and-coupling-path-budget-batch-51.md).

All statements about arbitrary finite graphs below concern free,
zero-field ferromagnetic Ising/FK measures. Infinite-volume claims
are confined to fixed finite downward coupling changes of the original
critical nearest-neighbor lattice and a fixed summable nonnegative
source. No positive original-history amplitude is asserted.

## 1. Fixed graph and actual off-edge marginal

Work on a finite free zero-field ferromagnetic graph E. Fix K and
H=E minus K, a retained edge e={u,v}, and a nonnegative source w.
Only the coupling J_e=j>0 varies; all other couplings, the graph K
and source remain fixed. Set
\[
 t=\tanh j,\qquad p=1-e^{-2j}=\frac{2t}{1+t},
 \qquad p-t=t(1-p).
 \tag{RD1}
\]
Let phi_j denote the full q=2 FK law and psi_j its restriction to H.
Let barphi_j be the marginal of phi_j on E minus e. In general this
is not the free FK law on the graph E minus e; no such replacement
is made below. Write theta=1_{u connected to v in E minus e} and
let eta be the corresponding H minus e connection indicator.
For source masses in H minus e, put
\[
 \Delta_H=2M_{H\setminus e}(u)M_{H\setminus e}(v)(1-\eta),
 \qquad S_0=S_{H\setminus e},\qquad
 S_H=S_0+\omega_e\Delta_H.
 \tag{RD2}
\]
Conditional on the full off-e configuration, the edge probability is
\[
 q(\omega')=t+(p-t)\theta(\omega'),
 \qquad m(\omega')=E_{\varphi_j}[S_H\mid\omega']=S_0+q\Delta_H.
 \tag{RD3}
\]
The lower H heat bath instead uses t+(p-t)eta. Therefore its actual
one-edge all-time response, as in FU48, is
\[
 A_e=\psi_j S_H-\psi_j P_\infty^{\{e\}}S_H
     =(p-t)E_{\bar\varphi_j}[\Delta_H\theta].
 \tag{RD4}
\]
Indeed the expected loss conditional on omega' is
[(t+(p-t)theta)-(t+(p-t)eta)]Delta_H. Since eta<=theta and
eta Delta_H=0, this equals the integrand in RD4. It is a full-law
cycle/bypass sector, not the full-E disconnected-cluster sector.

## 2. The retained-observable derivative and its sharp factor

The finite FK weight is proportional to
p^{omega_e}(1-p)^{1-omega_e} times a j-independent weight. Hence
for every fixed edge observable f,
\[
 \frac{d}{dj}\varphi_j f
   =\frac{p'}{p(1-p)}\operatorname{Cov}_{\varphi_j}(f,\omega_e)
   =\frac2p\operatorname{Cov}_{\varphi_j}(f,\omega_e).
 \tag{RD5}
\]
Apply the conditional covariance identity with f=S_H. Conditional
on omega', it is the affine function S_0+omega_e Delta_H, so
\[
 \frac{d}{dj}(\psi_j S_H)
 =\frac2p\left\{
       E_{\bar\varphi_j}[q(1-q)\Delta_H]
       +\operatorname{Cov}_{\bar\varphi_j}(m,q)\right\}.
 \tag{RD6}
\]
Both q and m are increasing functions of the full off-e configuration.
For m, couple the conditional e bits with one uniform random number:
if omega'<=omega'', then q(omega')<=q(omega''), the corresponding
edge bits are ordered, and S_H on the resulting full configurations
is increasing. Taking that conditional expectation proves monotonicity
of m, even though Delta_H alone is not an increasing function.
The FK off-e marginal is associated, being a projection of the
associated full law. Thus the covariance in RD6 is nonnegative.

The first expectation in RD6 is nonnegative. On theta=1, q=p;
discarding only the nonnegative theta=0 contribution gives
\[
 \frac{d}{dj}(\psi_j S_H)
       \ge2(1-p)E_{\bar\varphi_j}[\Delta_H\theta],
 \qquad
 \boxed{\ A_e\le\frac t2\frac{d}{dj}(\psi_j S_H).\ }
 \tag{RD7}
\]
The factor simplifies using p-t=t(1-p). This derivative is taken
of the actual full-law expectation of the retained-connection
observable. The graph defining that observable is held fixed.
It is not the derivative of the full Ising source variance.

If R_j=psi_j S_H-phi_{H,j}S_H, then RD7 is equivalently the valid
bound A_e<=(t/2)(R'_j+V'_{H,j}). The derivative of R need not
be discarded without a separate sign or quantitative estimate.
For a fixed history K_h, these are fixed-history derivative identities;
differentiating a regenerated history prior would be a different task.

## 3. What the existing full-variance inequality actually controls

Let X=sum_x w_x sigma_x, V_E(j)=mu_j X^2, and
F_E(u)=mu_j(sigma_u X). The elementary finite Ising derivative is
\[
 V'_E(j)=\operatorname{Cov}_{\mu_j}(X^2,\sigma_u\sigma_v).
 \tag{RD8}
\]
Conditional ES coloring in the full graph E gives
E(sigma_u sigma_v X^2|omega)=I^E_{uv}S_E when u,v are connected,
and 2M_E(u)M_E(v) when they are distinct. Consequently
\[
 V'_E(j)
 =\operatorname{Cov}_{\varphi_j}(S_E,I^E_{uv})
       +2E_{\varphi_j}[M_E(u)M_E(v);u\not\leftrightarrow_E v].
 \tag{RD9}
\]
FK association makes the first term nonnegative. The existing
Lebowitz four-spin inequality follows here from the adopted finite
GHS theorem PB6: for any possibly repeated labels a,b,c,d, the
third field derivative of log Z at nonnegative field h_d is <=0,
and equals zero at all-zero field by spin flip. Its right derivative
in h_d at zero is therefore the fourth cumulant <=0. Expanding
that cumulant gives the three pair products, including repeated
labels. Summing with the nonnegative source gives the familiar budget
\[
 2E_{\varphi_j}[M_E(u)M_E(v);u\not\leftrightarrow_E v]
          \le V'_E(j)\le2F_E(u)F_E(v).
 \tag{RD10}
\]
This is an existing full-disconnected-sector estimate, not a new
bypass bound. RD9 also contains a connected-sector covariance;
one must not say that the derivative has only a disconnected term.
Neither term directly identifies RD4's H-distinct/full-off-e-connected
mass. In particular, applying RD10 to the retained derivative in
RD7 would substitute two different observables.

## 4. A completely explicit separating family at fixed beta

Fix beta>0 and m>=1. Take vertices u,v,x_1,...,x_m and edges
e={u,v} together with {u,x_i},{x_i,v} for each i. Every coupling
equals beta when the final comparison is made. Retain only e in H;
K consists of the 2m leg edges. All interior vertices remain, with
source zero; put w_u=w_v=1. To calculate derivatives, keep every
leg coupling beta and vary only e to j. Set
\[
 \tau=\tanh\beta,\qquad a=\operatorname{arctanh}(\tau^2),
 \qquad g_m(j)=\tanh(j+ma).
 \tag{RD11}
\]
Summing a single interior spin gives
2cosh(beta(sigma_u+sigma_v)). The ratio of this factor for equal
and unequal endpoint signs is cosh(2beta)=exp(2a), so the m legs
produce exactly the effective endpoint coupling ma. Thus
\[
 \mu_j(\sigma_u\sigma_v)=g_m(j),\qquad
 V_E(j)=2+2g_m(j),\qquad
 V'_E(j)=2\operatorname{sech}^2(j+ma)\longrightarrow0.
 \tag{RD12}
\]
The limit is m->infinity with beta and j fixed. Conditional ES
opens e with probability p when the two spins agree and zero
otherwise, giving
\[
 \psi_j(\omega_e=1)=p(1+g_m(j))/2,\qquad
 \varphi_{H,j}(\omega_e=1)=t.
 \tag{RD13}
\]
Here S_H=2+2omega_e. A single H heat-bath refresh puts its only
nontrivial edge exactly at Bernoulli(t). Therefore
\[
 R_m(j)=A_e(j)=p(1+g_m(j))-2t
          \longrightarrow2(p-t)>0.
 \tag{RD14}
\]
In contrast, the retained derivative is
\[
 \frac d{dj}(\psi_j S_H)
   =p'(1+g_m(j))+p\operatorname{sech}^2(j+ma)
       \longrightarrow4(1-p).
 \tag{RD15}
\]
Thus RD7 is asymptotically sharp: (t/2) times its derivative tends
to 2t(1-p)=2(p-t). At j=beta all present edges have the same fixed
coupling. The endpoint degrees grow with m; this is not a critical
cubic-lattice or original-history example. Nevertheless it rules out
any finite graph-uniform constant C(beta) in A_e<=C(beta)V'_E,
even within finite homogeneous graphs at that beta. Since V_E->4,
the same separation survives division by the full variance.

For completeness, its actual vacuum law and geometric certificate
can also be evaluated without invoking a sampled replacement law.
Each isolated interior H vertex forces a positive-q label to use
either both edges of its leg or neither. If k legs are selected,
the boundary is empty for k even and {u,v} for k odd. Put s=tau^2
and
\[
 C_{\rm even}=\frac{(1+s)^m+(1-s)^m}{2},\qquad
 C_{\rm odd}=\frac{(1+s)^m-(1-s)^m}{2},\qquad
 q_{\rm odd}=\frac{t C_{\rm odd}}{C_{\rm even}+t C_{\rm odd}}.
 \tag{RD16}
\]
The finite weighted HT identity gives precisely this q law. For
odd labels the unique retained parity repair opens e, at cost
2(1-omega_e); even labels cost zero. The actual q times fresh
phi_H expectation is therefore
\[
 E_QG=2(1-t)q_{\rm odd}=R_m(j).
 \tag{RD17}
\]
One may verify the last equality by writing
g_m(j)=(t+b)/(1+tb), b=C_odd/C_even=tanh(ma). It also agrees
with GR42's exact forest equality. This part shows that the
separation is already present when geometric repair equals true
response; it does not require slack in the geometric certificate.

## 5. Finite graph and finite monotone path

Fix a finite free graph E, K subset E, H=E minus K, a nonnegative
source w, and a finite set J subset H. Let s in [a,b]. The coupling
j_e(s) of each e in J is a nondecreasing C1 function, initially
assumed strictly positive. All other couplings, the graphs E,H,K
and the source stay fixed. Write phi_s for actual full FK, psi_s
for its H restriction, and A_e(s) for its actual single-e H
heat-bath response. The H connection observable S_H is fixed as
a function of edge configurations; only its probability law varies.
Set t_e(s)=tanh j_e(s). RD7 and the chain rule give
\[
 \sum_{e\in J}\frac{2j'_e(s)}{t_e(s)}A_e(s)
       \le\sum_{e\in J}j'_e(s)
                  \partial_{j_e}(\psi_s S_H)
       =\frac d{ds}(\psi_s S_H).
 \tag{RD18}
\]
Every term uses the actual full FK law at that same s. Nonnegative
j'_e is needed when summing the inequalities. This does not sum
single-edge responses computed at the original starting law.
Integration yields
\[
 \boxed{\quad
 \int_a^b\sum_{e\in J}\frac{j'_e(s)}{t_e(s)}A_e(s)\,ds
       \le\frac12[\psi_b S_H-\psi_a S_H]
       \le\frac12 V_E(b),
 \quad V_E(b)=\varphi_b S_E.
 \quad}
 \tag{RD19}
\]
The last step uses S_H<=S_E on the actual endpoint full sample,
and psi_a S_H>=0. Both inequalities are compatible with any finite
number of updated edges, but their intermediate laws are essential.

## 6. A bounded nonsingular form of the integrand

For e={u,v}, let Delta_{H,e} be the full source-square increment
when e is added to H minus e, and let theta_e indicate that its
endpoints connect in E minus e. The expectation is under the
actual off-e marginal of phi_s. RD4 gives
\[
 \frac{A_e(s)}{t_e(s)}
       =(1-p_e(s))E_{\bar\varphi_{s,e}}
                         [\Delta_{H,e}\theta_e],
 \qquad p_e(s)=1-e^{-2j_e(s)}.
 \tag{RD20}
\]
If W=sum_x w_x, then the two distinct H-minus-e cluster masses
have total at most W. Thus their increment obeys
\[
 0\le\Delta_{H,e}\le W^2/2,
 \qquad0\le A_e(s)/t_e(s)\le W^2/2.
 \tag{RD21}
\]
This proves integrability along every such finite path using
sum_e integral j'_e= sum_e(j_e(b)-j_e(a))<infinity. It also supplies
the bounded expression used at a zero coupling, rather than 0/0.

## 7. Original infinite-free graph: pass the integral, not derivatives

Now E is the original nearest-neighbor lattice. Fix finite K and
J subset H, a nonnegative summable w, and a specified path that
changes only J downwards from the critical coupling: 0<j_e(s)
<=beta_c with j_e(b)=beta_c. All other edges of E stay at beta_c.
Use the canonical free FK measure at each of these finite changes.
The full source remains fixed while boxes increase.

Take increasing free boxes containing every endpoint of K and J,
truncate w to those boxes, and use the same path on J. For each
fixed s the finite free configurations couple increasingly to the
canonical free infinite configuration. Every fixed connection has
a finite path witness. Therefore its full-minus-e and H-minus-e
connection indicators stabilize to their infinite values in this
coupling. Their complements stabilize as well. Root cluster source
masses converge because w is summable; first approximate the source
by a finite set and then use its deterministic tail bound.
It follows that, for each e and s,
\[
 A^{(\Lambda)}_e(s)/t_e(s)
    \longrightarrow(1-p_e(s))E_{\bar\varphi_{s,e}}
                                  [\Delta_{H,e}\theta_e].
 \tag{RD22}
\]
The left side is the finite-box RD20 expression. The right side
is the actual infinite single-edge formula: its conditional bit
law follows either from the existing retained heat-bath contract
or by passing finite conditional identities against off-e cylinder
tests in the same free monotone coupling. This uses finite path
connectivity, without requiring every cluster to be finite.

The endpoint observables psi_a S_H and psi_b S_H converge by the
same finite-path argument and source truncation. RD21 bounds the
integrand by (W^2/2)sum_e j'_e(s), independent of the box. Dominated
convergence therefore passes the finite-box RD19 inequality to the
infinite law. No derivative is exchanged with an infinite-volume
limit, and no unrestricted infinite-graph boundary-state assertion
is being made. The upper endpoint is the original critical full law,
so its final budget is exactly V_E(w)/2.

## 8. Zero-coupling starts are limits of the same actual experiment

Permit j_e(a)=0, and more generally nonnegative nondecreasing C1
coordinates. Define A_e/t_e at a zero by the right side of RD20.
For clarity this is a continuous extension, not a ratio evaluated
at a zero denominator. Its needed fixed-source continuity can be
checked directly for these finite edge perturbations.

Use the original full critical free FK law as reference. If only
the finite set J changes, its finite-box density multiplier is
\[
 L_{\mathbf j}(\omega_J)=
 \prod_{e\in J}
 \left(\frac{p_e}{p_c}\right)^{\omega_e}
 \left(\frac{1-p_e}{1-p_c}\right)^{1-\omega_e},
 \qquad p_c=1-e^{-2\beta_c}.
 \tag{RD23}
\]
Cluster factors cancel because the underlying graph and vertex
set remain fixed. The normalized multiplier is a bounded cylinder
function for 0<=p_e<=p_c. Its denominator has a strictly positive
uniform lower bound for this fixed J: the all-J-closed event has
positive reference probability, and on it every factor is at least
one. Passing bounded cylinder tests in free boxes identifies the
same normalized density under the infinite reference measure.
That identifies the whole law, not merely a selected observable.

The multiplier is continuous in all finitely many probabilities,
including p_e=0. It follows that the expectation of any bounded
measurable observable is continuous. Apply this to Delta theta
and S_H, both bounded by fixed powers of W. At zero edges the
density simply forces those bits closed, exactly their zero-coupling
law. No uniformity as |J| grows is required for this fixed-J step.

For an explicit integral argument, clip the coordinates below at
epsilon in (0,beta_c), keeping their upper endpoint beta_c. These
paths are nondecreasing and absolutely continuous; the finite chain
rule and RD19 hold almost everywhere. Their derivatives are
j'_e 1_{j_e>epsilon} almost everywhere, bounded by j'_e. On any
interval where j_e=0 its derivative is zero; a possible endpoint
exception has Lebesgue measure zero. RD20--RD21 and the just-proved
continuity give dominated convergence as epsilon decreases to zero.
Both endpoint expectations converge as well. Thus RD19 also holds
for these zero-start paths with the continuous convention RD20.

## 9. Average under the unchanged original proper history law

Return to the original nonzero summable w and fixed V=V_E(w).
Draw h from the original proper nu_w, including all zero queries
and the genuine empty diagonal history. Its finite K_h is unchanged.
Before any fresh FK sample, choose a finite J_h subset H_h and a
measurable monotone path of its couplings, ending at beta_c with
all other original couplings fixed. Choices and their path
coordinates are measurable functions of h. The critical
proper-completion contract makes K_h finite almost surely;
the rule is required to choose finite J_h almost surely.

For each history the preceding fixed-source theorem gives a
nonnegative integral no greater than V/2. Tonelli then proves
\[
 \boxed{\quad
 E_{\nu_w}\int_a^b\sum_{e\in J_h}
      \frac{j'_{h,e}(s)}{t_{h,e}(s)}A_{h,e}(s)\,ds
 \le\frac12 E_{\nu_w}[\psi_{h,b}S_{H_h}-\psi_{h,a}S_{H_h}]
 \le\frac V2.
 \quad}
 \tag{RD24}
\]
Neither an expectation of |K_h| nor of |J_h| is assumed. The finite
coordinate integrability bound RD21 was used separately for each h,
and the final uniform V/2 bound pays the history average. Interchanging
those steps and demanding an averaged cardinality bound is unnecessary.
The actual parameter law phi_{h,s} varies with s, but the history
prior nu_w is never regenerated from that modified model.

If the selection also uses an independent seed z with law lambda,
replace the selection space explicitly by (h,z) with law
nu_w tensor lambda and choose J_{h,z} and paths measurably there.
The same pointwise bound and Tonelli proof hold with E_{nu_w tensor
lambda} throughout RD24. The nu_w marginal stays unchanged; the
notation E_{nu_w} in RD24 itself does not silently integrate a seed.

For the original Gaussian w_N=g_N/A_N with full V=1 at every real
N>0, RD24 gives the budget 1/2 at each real N. This is no positive
physical-scale response lower bound and no all-real-limit claim.
It is a cumulative bound along explicitly changing probability laws.
In particular it cannot justify adding the single-edge certificates
all evaluated at one old law, which FU48 already calibrates as false.

## 10. Exact sharp endpoint budget and failure of a full-variance gain

Use section 4's parallel-leg graph with H={e}, leg coupling beta fixed,
source one at u,v and zero elsewhere, and varying j from0 to beta.
Write p_j=1-exp(-2j), t_j=tanh j and
g_m(j)=tanh(j+m atanh(tanh(beta)^2)). RD14 gives
A_e(j)=p_j(1+g_m(j))-2t_j. For each j>0, as m increases,
A_e(j)/t_j tends to 2(1-p_j). The same result at j=0 is its
continuous RD20 interpretation. RD21 gives a uniform integrable bound.
Consequently
\[
 \int_0^\beta A_e(j)/t_j\,dj
     \longrightarrow\int_0^\beta2e^{-2j}\,dj=p_\beta,
 \qquad
 \frac12[\psi_\beta S_H-\psi_0S_H]
     \longrightarrow p_\beta.
 \tag{RD25}
\]
The refined endpoint inequality is therefore sharp in this family.
At the same time,
\[
 \frac12[V_E(\beta)-V_E(0)]
    =\tanh(\beta+ma)-\tanh(ma)\longrightarrow0,
 \qquad a=\operatorname{arctanh}(\tanh(\beta)^2).
 \tag{RD26}
\]
Thus a graph-uniform constant cannot replace the retained endpoint
gain in RD19 by the full-variance gain. This is an integrated version
of section 4's single-edge derivative separation. It is again a finite
graph calibration with growing degrees, not a cubic-lattice example.

There is also an elementary exact value at every finite m. Put
b_m=tanh(ma) in (0,1) and tau=tanh beta. Substitution of
g_m=(t+b_m)/(1+b_m t) into RD14 gives
A_e/t=2b_m(1-t)/(1+b_m t). With dj=dt/(1-t^2), partial fractions
therefore give
\[
 \int_0^\beta A_e(j)/t_j\,dj
   =\frac{2b_m}{1-b_m}\log\frac{1+\tau}{1+b_m\tau},
 \qquad
 \frac12[V_E(\beta)-V_E(0)]
   =\frac{\tau(1-b_m^2)}{1+b_m\tau}.
 \tag{RD27}
\]
Indeed 1/((1+t)(1+b_m t)) equals
(1/(1-b_m))(1/(1+t)-b_m/(1+b_m t)). Integrating between0 and tau
proves the logarithm directly. Letting b_m increase to1 gives
the same positive limit p_beta for the first expression and zero
for the second. The retained endpoint gain remains
p_beta(1+g_m(beta))/2 and tends to p_beta, as already used in RD25.

## 11. What this resolves and what remains unpaid

The result resolves one precise interface question: the actual retained
observable has the sharp derivative budget RD7 and the cumulative
actual-law path budget RD19. Its full source-variance counterpart
cannot replace either derivative or endpoint gain uniformly over
finite graphs, even with homogeneous positive coupling at the final
comparison and even where true geometric repair equals response.
The counterexamples have growing degrees and triangles. They are
not original critical cubic-lattice histories and do not give a
negative answer to the original non-Gaussian conformal-limit problem.

The single-edge estimates along a path use different actual laws at
different parameter values. They do not license summing all response
certificates at one old law. FU48 already gives a same-law nonadditivity
calibration. RD24 is a bound for an unchanged original history prior
and changing fresh-FK laws conditional on that history; differentiating
or regenerating that history prior would be a different assertion.

The argument also does not disprove the stronger still-unproved
root-product bypass estimate
\[
 E_{\varphi_E}[M_H(u)M_H(v);
      u\leftrightarrow_E v,\ u\not\leftrightarrow_H v]
       \le C F_E(u)F_E(v).
 \tag{RD28}
\]
RD28 is displayed as an **unproved target**, not as a result of this
batch. In the parallel-leg family F_E(u)=F_E(v)=1+g_m tends to 2,
so its proposed right-hand side does not vanish. The proved
full-E-disconnected-sector inequality RD10 cannot be substituted
for this H-distinct/full-E-connected sector.

No estimate here puts positive physical-scale source mass on the
bypass sector under the original nu_{w_N}, nor has the retained
derivative been bounded by another already-paid input that forces
such mass. A useful next input must couple the retained geometry
to actual source mass or control its conditional probability
redistribution. The cumulative budget diagnoses a valid interpolation
route and its limitations; it is not a positive-response theorem.

The fixed-pure-power normalization, all-real meshes and mixed Schwartz
moments, uniqueness of the limiting field, non-Gaussianity, complete
OS and clustering requirements, smooth separated two-point kernel,
and full finite-image Möbius/SCT covariance in the original problem
are not settled by this batch.

All computations here are exact analytic arguments. No simulation,
numerical enumeration, CAS or executable proof checker was used.
Python was used through uv only for manuscript assembly and byte,
reference, tag and text checks. Mathematical formation and subsequent
complete new independent review must remain distinct.
