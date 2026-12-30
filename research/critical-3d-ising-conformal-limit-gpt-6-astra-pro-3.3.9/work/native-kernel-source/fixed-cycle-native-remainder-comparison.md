# Fixed-cycle insertion and the native single-even remainder

Research date: 2026-10-08. Unit Ising 3.3.2. New author manuscript by branch_energy_audit; the coordinating investigator root supplied author-side checks of the cycle weight ratio, the separate-vertex summation and the interior-observer limit order. This is a separate sequel to the frozen NT manuscript, not an amendment to it. Complete nonauthor review is pending. This paragraph retains the companion's author-freeze history. Its complete proof and the [NT manuscript](native-thermal-response-and-even-remainder.md) received a joint [non-author review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-thermal-and-cycle-remainder.md) as two separately frozen inputs. No LC mathematical correction was requested.

## 1. Scope and original laws

A fixed short cycle through every observed vertex makes the single-even remainder comparable to the original native mean. The conclusion is a comparison, not a positive critical lower bound. It does not substitute a double-current positive component for a first-current odd component.

Let H be a finite simple graph with free zero-field ferromagnetic Ising couplings 0<=J_e<infinity. Put t_e=tanh J_e and
\[
 {\cal P}_H=\sum_{\partial\eta=\varnothing}\prod_{e\in\eta}t_e,
 \qquad
 V_f(A)=E_A\left(\sum_{x\in A}f_x\sigma_x\right)^2,
 \qquad V=V_f(H)>0 .
 \tag{LC1}
\]
The nonzero source f is nonnegative and is restricted unchanged on induced domains A. An arbitrary nonnegative vertex observer g is separate from f. The original native law samples ordered physical marks (a,b) and a parity graph by
\[
 Q_f^{\rm odd}(a,b,\eta)
  =\frac{f_af_b}{{\cal P}_H V}
       {\bf1}_{\{\partial\eta=a\triangle b\}}\prod_{e\in\eta}t_e .
 \tag{LC2}
\]
This is the first-current marginal of the original sourced-plus-vacuum experiment. Its rooted odd component C=C_a(eta) contains both physical marks. If a=b cancels from the parity boundary, the physical root is retained; its component may be a singleton. Zero-weight choices cause no division by zero.

Independently let eta_0 have the original SINGLE sourceless parity law, with mass product(t_e)/P_H. Its complete components D include all isolated vertices. Define
\[
 N_g(C)=\sum_{z\in C}g_z,\qquad
 \ell_f(D)=1-\frac{V_f(H\setminus D)}V,\qquad
 a_{uv}=\frac{g_u+g_v}{2},\qquad
 W_a(D)=\sum_{e\in\eta_0\cap E(D)}a_e .
 \tag{LC3}
\]
Nonnegative source coefficients and GKS imply 0<=ell_f(D)<=1 and ell_f(D)<=ell_f(D') for D subset D'. The variances belong to fresh induced free models, not masked original spins. All components used below belong to eta_0 or the explicitly distinguished native eta; there is no conditional collision law.

## 2. Credited identities and the remainder

The old unit2 native vacancy identity gives
\[
 E_{Q_f^{\rm odd}}N_g
   =E_H^{\rm ev}\sum_D g(D)\ell_f(D),
 \qquad g(D)=\sum_{z\in D}g_z .
 \tag{LC4}
\]
For completeness, expose all full even components meeting a deterministic set B, with vertex union S and internal-edge weight w. Their crossing parity edges are absent. Their original even mass is w P_{H\setminus S}/P_H. On the event that the native component avoids B, BOTH physical marks must lie outside S, including coincident marks. The corresponding sourced mass is w P_{H\setminus S} V_f(H\setminus S)/(P_H V). Summing over this same data proves the old vacancy formula. Take B={z} and sum with g_z to obtain LC4. This is the previously published one-parity identity, not a new switching claim.

Write rho_a(A)=E_A^{ev} sum_{e in eta_0} a_e, with the original edge coefficients restricted to A. NT's single-even-component formula is
\[
 R_{f,g}(H):=\rho_a(H)-E_{Q_f^{\rm odd}}\rho_a(H\setminus C)
   =E_H^{\rm ev}\sum_D W_a(D)\ell_f(D)
   =E_H^{\rm ev}\sum_z\frac{g_z\deg_{\eta_0}(z)}2\ell_f(C_z).
 \tag{LC5}
\]
Here C_z denotes the complete eta_0 component of z. One direct verification keeps the original normalizer V throughout. For an occupied edge e outside the marked native component, expose its full unmarked component D and its occupied internal edges of weight w. This component is even and both physical marks lie in H\D. Its native summed weight is w P_{H\setminus D}V_f(H\setminus D)/(P_H V); the corresponding original even weight is w P_{H\setminus D}/P_H. Conditional on the complete native C, its exterior is an unrestricted even graph on H\C. Thus
\[
 E_{Q_f^{\rm odd}}p_{H\setminus C}(e)
 =E_H^{\rm ev}\left[
    {\bf1}_{\{e\in\eta_0\}}
       \frac{V_f(H\setminus C_e)}V\right],
 \quad p_A(e)=P_A^{\rm ev}(e\in\eta_0),
 \tag{LC6}
\]
where C_e is the component of the occupied edge and p_A(e)=0 for an absent edge. Subtract from p_H(e), multiply by a_e and sum. This proves LC5, including repeated marks, disconnected H and zero remaining source. It is also a full finite proof of the representation adopted from NT; no claim about NT's independent-review status is needed for this argument.

The scalar R is nonnegative by LC5. The new point is to compare it from below with the entire native mean, including the contribution from isolated even vertices.

## 3. Fixed-cycle injection

Suppose every z with g_z>0 is supplied with ONE deterministic simple cycle gamma_z in H containing z. Require t_e>0 on these cycles and put kappa_z=product_{e in gamma_z} t_e. A uniform version assumes their lengths at most ell and t_e>=tau>0, with tau<1; then kappa_z>=tau^ell. Cycles assigned to different vertices may overlap arbitrarily. Set kappa_z=0 at unobserved vertices without an assigned cycle; their terms below vanish.

Fix one observed z. On the set of even parity records in which z is isolated, apply the map eta_0 -> eta_0 triangle gamma_z. This map preserves even boundary and is injective, since symmetric difference with a fixed cycle is an involution. Both cycle edges incident to z were absent, so the image has degree exactly two at z and is nonisolated. The OTHER cycle edges need not have been absent. Their occupation may be removed by the map, which is harmless here. For every positive-weight input record,
\[
 \frac{P_H^{\rm ev}(\eta_0\triangle\gamma_z)}
      {P_H^{\rm ev}(\eta_0)}
 =\prod_{e\in\gamma_z}t_e^{1-2{\bf1}_{\{e\in\eta_0\}}}
 \ge\prod_{e\in\gamma_z}t_e=\kappa_z .
 \tag{LC7}
\]
Each individual ratio is t_e or 1/t_e, and both are at least t_e. If the cycle length is m<=ell, product t_e>=tau^m>=tau^ell. Records using zero-coupling edges have zero probability and can be omitted; all toggled edges have positive coupling by hypothesis.

For an isolated input C_z={z}. The image component contains z, so deterministic induced-domain monotonicity gives ell_f(C_z^{image})>=ell_f({z}). This comparison does NOT assert that the old nontrivial components remain connected, or that the image component contains the entire cycle. Summing over the injective image proves
\[
 E_H^{\rm ev}\big[
   {\bf1}_{\{\deg_{\eta_0}(z)>0\}}\ell_f(C_z)\big]
 \ge \kappa_z
 E_H^{\rm ev}\big[
   {\bf1}_{\{\deg_{\eta_0}(z)=0\}}\ell_f(\{z\})\big].
 \tag{LC8}
\]
The left side could be restricted to degree exactly two for this step. No parity FKG, positive association, random-domain monotonicity or simultaneous multi-vertex injection is used.

## 4. Native-mean comparison

Define the two nonnegative quantities
\[
 H_g=E_H^{\rm ev}\sum_z g_z
       {\bf1}_{\{\deg_{\eta_0}(z)>0\}}\ell_f(C_z),
 \qquad
 S_g=E_H^{\rm ev}\sum_z g_z
       {\bf1}_{\{\deg_{\eta_0}(z)=0\}}\ell_f(\{z\}).
 \tag{LC9}
\]
These letters are scalar names: H_g is not an interaction graph. LC4 gives E_Q N_g=H_g+S_g. Every vertex of a nontrivial even component has positive even degree, hence degree at least two. LC5 therefore gives R>=H_g. If H has maximum degree d, it also gives R<=d H_g/2.

More precisely, LC8 can be applied separately at each vertex before summation. It yields
\[
 \boxed{
 \sum_z \frac{\kappa_z}{1+\kappa_z}\,
                 g_z Q_f^{\rm odd}(z\in C)
 \le R_{f,g}(H)
 \le\frac d2 E_{Q_f^{\rm odd}}N_g .
 }
 \tag{LC10}
\]
Indeed let h_z and s_z denote the unweighted summands in LC9. Then h_z>=kappa_z s_z, so h_z>=kappa_z(h_z+s_z)/(1+kappa_z). The singleton case of LC4 says h_z+s_z=Q_f^{odd}(z in C). Summing R's local degree density, which is at least h_z, proves the first inequality.

In particular, if kappa_z>=kappa>0 on the observer support, then
\[
 \boxed{
 \frac{\kappa}{1+\kappa}E_{Q_f^{\rm odd}}N_g
 \le R_{f,g}(H)
 \le\frac d2E_{Q_f^{\rm odd}}N_g,
 \qquad \kappa=\tau^\ell\ \hbox{is allowed}.
 }
 \tag{LC11}
\]
If g=0 the statement is trivial without cycles. Vertices with g_z=0 require no cycle, although they can belong to components carrying observer mass. The hypotheses are local to the observer support; in particular no claim is made for arbitrary forest graphs. There R=0 while a nonzero native mean is possible.

This is a comparison under the original averaged law. It is not a pointwise lower bound on each even record: the empty record still has zero R integrand and can contribute to S_g. The fixed-cycle injection is precisely what pays for that contribution in expectation.

## 5. Critical full-lattice passage and the reduced open budget

At the prescribed critical free nearest-neighbor model on Z^3, put t_*=tanh beta_c in (0,1). Fix R first. Take nonnegative summable source f_R, nonzero, and summable observer g_R, for instance the fixed Schwartz sources and observers used by NT. Each lattice vertex has a fixed elementary square of length four. In a finite outer box apply LC11 first to the observer restricted to vertices whose chosen square is wholly inside the box. No incomplete boundary square is used. Then kappa=t_*^4 is independent of the outer box, source cutoff, observer position and R.

Use the actual original-law construction retained in NT: first finite endpoint cutoff, true free outer-box exhaustion and complete marked parity-component localization; then remove the endpoint cutoff by the original mixture total-variation bound. Summable observer tails are separate. For fixed R, N_g<=sum g_R and the degree-form R in LC5 is at most 3 sum g_R. The total omitted observer contribution is bounded by sum_{omitted z}g_R(z) for the native mean and by 3 times that sum for R. The omitted sets escape every fixed lattice site as the outer box grows, so these bounds tend to zero. Deterministic variances on each fixed complete deleted component converge in the actual free state. Complete-record convergence followed by the bounded observer tail therefore passes LC5 and LC11. Equivalently, one may first fix a finite observer support with all its squares, exhaust the outer boxes and then restore g_R by these same nonnegative dominated sums.

This limit uses only single-even records and the original native first-parity records. It is not an infinite-exterior conditional sampling assumption, and no uniform convergence rate in R is asserted. All later R-limits occur after the fixed-R laws have been constructed. One obtains
\[
 \boxed{
 c_* E_{Q_{f_R}^{\rm odd}}N_{g_R}
 \le R_{f_R,g_R}
 \le3 E_{Q_{f_R}^{\rm odd}}N_{g_R},
 \qquad c_*=\frac{t_*^4}{1+t_*^4}>0 .
 }
 \tag{LC12}
\]
Here the infinite-lattice R is the finite-volume limit, equivalently the nonnegative single-even component sum in LC5. The construction and boundedness are the ones justified in NT; no derivative of an infinite-volume partition function is taken in this note.

For any deterministic positive target scale s_R, and any specified sequence of R, LC12 implies
\[
 \liminf_R\frac{E_{Q_{f_R}^{\rm odd}}N_{g_R}}{s_R}>0
 \quad\Longleftrightarrow\quad
 \liminf_R\frac{R_{f_R,g_R}}{s_R}>0 .
 \tag{LC13}
\]
This equivalence needs no vanishing endpoint correction. Taking s_R->infinity is the case relevant to a growing native scale. For the fixed nonnegative Schwartz-profile sources and same-source observer covered by the retained PQ/AF critical estimates, with s_R=chi_R, their matching original-law second-moment upper bound can then convert the mean lower bound to a positive quantile. This additional conclusion is not asserted for arbitrary R-dependent summable source arrays. No such quantile follows at an arbitrary smaller scale without its own moment or Laplace input.

In NT's notation E_Q W_a(C)=T_{f,a}+R_{f,g}, with T a nonnegative weighted local coupling response. Thus, once fixed positive short cycles are available, T is not a separate indispensable unknown budget for a positive native mean: R alone is quantitatively equivalent to that mean. This does not establish any desired lower bound for R. Nor does it make a chi-scale native route necessary for the original conformal-limit problem. Native spatial energy, an unconditioned positive Binder amplitude, non-Gaussianity and full conformal covariance remain unproved.

## 6. Exact sources and role boundary

The old identity LC4 belongs to unit2's msg/native-capacity.md, Proposition 1 / formulas (2)-(3), not to this sequel. Its actual source is research/critical-3d-ising-conformal-limit-2/msg/native-capacity.md at retained inventory pin 73e17fa1bc2d211a5d5a35b440dbb3152821391b, tree 735c3a5ac6154601523de0c39574ebdb42e7879f: blob 32998b974c7a06e130d0c59549b2e682b873f3c8, 19,889 UTF-8 B /325 LF, SHA256 85b57b14a51564b253b1217eab85bc5d6cecf014f7450f01299d13c7d9e4d15b. The complete main was freshly read for NT; its component-factorization proof through the local-response section was reread for this sequel. Its separate review was not freshly read here. The finite proof of the precise adopted vacancy identity is included above.

The immutable NT author manuscript, "Native mass, weighted thermal response and the single-even-component remainder", is actual blob 84d3c943d6a3b0394206d571a302dfd7c60f0487, 25,278 UTF-8 B /255 LF, SHA256 d723c16d5d0076137e4ca94cb346dde0801b5f7b592c3344988c058e40376f67; its whole author text was saved and read back at 2026-10-08 10:35:49 UTC. It is an author-side source, not a completed independent review. LC5 is NT11-NT12, rederived here; fixed-R original-law localization and the bounded observer-tail passage are inherited from its stated AF/PQ inputs. Those ancestors' prior full reads and the author's roles remain as recorded in NT, without claiming new full ancestor audits in this sequel. A loose immutable object is not itself a published path or ref. These statements describe the NT source at the LC freeze. The paired canonical retains its exact numbered mathematics and separately implements the review's coupling-direction and fixed-profile wording requirements; this does not enlarge LC's antecedent reading or replace its own finite rederivation.

The genuinely new comparison in this note is LC7-LC13. Root's author-side input was to require the ratio estimate on every toggled edge rather than assume the whole cycle was empty, to emphasize that the maps are used separately for each z, and to specify the interior-observer then fixed-R summable-tail order. No additional numerical computation, graph enumeration or Monte Carlo check was used. This sequel has not changed NT or any peer text. It is currently a frozen candidate to be handed to a separate reviewer; no claim of independent approval is made in its own body. This final candidate sentence records freeze history. LC was actually saved asc29721337ec0d0d6f5b8feaf12478991f039b67e,14447B/166LF,SHA-256 31fae673c9ba6402d93d4fd00ddf9dd0b9141210e794dc2d2f976c3ed498d7f9, and fully read back at2026-10-08 10:44:45 UTC. The complete combined raw-review prefix was separately saved as5a01a573417e8405f05a934107c9d9c2353b97de and fully read back at10:51:50 UTC. Canonical binding and path/ref publication are subsequent separate actions.
