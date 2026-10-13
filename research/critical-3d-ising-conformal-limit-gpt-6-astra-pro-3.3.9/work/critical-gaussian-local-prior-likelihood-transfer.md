# Local prior changes under the original critical Gaussian observation

Ising **3.3.9**, 2026-10-13 UTC. Candidate **GPL-author-v1**.
Sole mathematical author: **/root/repeated_sector_bounds**. Root assigned
the larger-set/original-weight question, without supplying formulas or
proof steps. No reviewer has been selected or consulted in formation.

The result is a relative **output-density** estimate for every nonnegative
prior reweighting supported on a finite set of physical spins. Its bound
does not contain the minimum probability of a pin assignment or the
amplitude of the prior reweighting. In the original critical Gaussian
experiment it permits growing pin sets. An application bounds the actual
original Gram mass and its first component-mass insertion on a specified
geometric sector. The complementary actual weighted sector remains unpaid.

## 1. Finite original channel and local perturbations

Let mu be a finite free pair-ferromagnetic Ising prior on V, with finite
nonnegative couplings and arbitrary finite real base fields. Let G^0 be
the same graph's zero-field covariance. Fix deterministic q_i>=0 and put
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad O_t=ts+B_t,
 \qquad d_q(a)=\sum_iq_iG^0(i,a)^2.
 \tag{GPL1}
\]
B is independent standard Brownian noise. Denote the actual output law
by P_t, and retain its own observation filtration. The signal squared norm
is the deterministic sum of rates; no observation coordinates are removed.

Let A be a finite set of distinct physical vertices. Let f>=0 be any
function of sigma_A with E_mu f=1, and define nu=f mu. Zeros of f are
allowed, including conditioning on any nonempty pin event. The posterior
output density ratio is
\[
 D_f(t)=\frac{dP_t^\nu}{dP_t}=E_\mu[f\mid O_t],\qquad
 a_q(A)=\sum_{a\in A}\sqrt{d_q(a)},\qquad H_q(A)=a_q(A)^2.
 \tag{GPL2}
\]
Endpoint sufficiency follows from the independent Brownian bridge, as in
GPI1. All output densities at t>0 are positive finite Gaussian mixtures;
D_f(0)=1. If A is empty, f=1 and every conclusion below is exact equality.

For every p>=1 and finite t>=0 the claims are
\[
 E_{P_t}D_f^p\le e^{2p(p-1)tH_q(A)},\qquad
 E_{P_t}D_f^{-p}\le e^{2p(p+1)tH_q(A)}.
 \tag{GPL3}
\]
The first exponent vanishes for p=1, when E D_f=1 exactly. These are
ratios of output laws; nu is an auxiliary prior used to express a density,
not a replacement of the actual expectation P_t.

### Influence diameter and the actual innovation

The single-pin DSS boundary comparison, used explicitly in GPI4, says
that changing one fixed spin at a while keeping any earlier pins and
arbitrary real fields changes each conditional mean by at most
2G^0(i,a). Previous pins may have mixed signs. The weighted Euclidean
change is at most 2 sqrt(d_q(a)). Telescoping the pins proves, for any
two assignments eta,xi and every actual field,
\[
 \|m^\eta(z)-m^\xi(z)\|\le2a_q(A).
 \tag{GPL4}
\]
This includes observed coordinates at the pins. There is no division by
a conditional spin variance or any assertion of monotonicity along a
mixed-field ray.

Conditioned on sigma_A=eta, mu and nu have identical spin laws whenever
the latter assignment has positive nu mass. Their posterior means m_mu
and m_nu are therefore two convex combinations of the same vectors
m^eta(z). The diameter of their convex hull is at most the diameter of
the vectors. Consequently, with Delta=m_nu-m_mu,
\[
 \|\Delta(t,z)\|\le2a_q(A).
 \tag{GPL5}
\]
This bound is independent of f, even for rare-event conditioning. Neither
ferromagnetism of nu nor a positive lower bound on f is required.

Under the original output law the innovation is
dW_t=dO_t-m_mu(O_t)dt. Finite Bayes calculus gives
\[
 dD_f=D_f\Delta\cdot dW_t,
 \qquad d\log D_f=\Delta\cdot dW_t-\tfrac12\|\Delta\|^2dt.
 \tag{GPL6}
\]
The same spin-independent signal norm used in GPI/CBG gives this identity
also when nu is not an Ising measure. It is equivalently obtained by
differentiating the ratio of its finite Gaussian mixture to the original
mixture. In particular this is the original-law drift, rather than the
three-label drift under a different conditional output in CBG16.

For any real exponent r, separate the exponential martingale with
integrand r Delta in D_f^r. On a finite interval its quadratic variation
is deterministically at most 4r^2tH_q(A), so Novikov holds. For r=p>=1
or r=-p, the remaining drift r(r-1)||Delta||^2/2 is nonnegative and at
most 2r(r-1)H_q(A). This proves both parts of GPL3. Bounded finite
signals also justify the innovation and initial Bayes differentiation;
no formal infinite-dimensional Ito identity enters this proof.

### Relative consequences

Since E D_f=1, GPL3 at p=2 gives
\[
 E_{P_t}(D_f-1)^2\le e^{4tH_q(A)}-1,\qquad
 \operatorname{TV}(P_t^\nu,P_t)
 \le\tfrac12\sqrt{e^{4tH_q(A)}-1}.
 \tag{GPL7}
\]
The full finite output-density process is a martingale, so Doob additionally
gives E sup_{u<=T}|D_f(u)-1|^2<=4(e^{4TH_q(A)}-1). This finite path
statement has no supremum over f or A inside the expectation. Uniformity
of the displayed constants does not license an uncharged adaptive choice.

## 2. Original critical Gaussian application and actual infinite output

Keep the prescribed critical zero-field free state G on Z^3 and, for
every real R>=1, the unchanged full sums
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad q_x=w_R(x)/\lambda_R,
 \quad B_R=\sum_xw_R(x)G(x)^2,\quad\delta_R=B_R/\lambda_R.
 \tag{GPL8}
\]
Use this infinite lambda_R in every finite free domain V. The already
closed SFA/GPI deterministic bounds give
\[
 \sum_xw_R(x)G(x-a)^2\le B_R,
 \quad0<\delta_R\le\min(1,C\lambda_R^{-1/2})\longrightarrow0,
 \quad d_q^V(a)\le\delta_R.
 \tag{GPL9}
\]
The first fact is the Gaussian spectral maximum for the positive-definite
kernel G squared; the rate follows by its infrared shell split. These
deterministic facts are not claimed new. In particular
\[
 H_q^V(A)\le |A|^2\delta_R.
 \tag{GPL10}
\]
All finite conclusions hold uniformly over V, moving pin locations and
arbitrary normalized nonnegative functions f of those pins.

There is a genuine infinite spin/noise version of GPL3 and GPL7 at fixed
R and t. Sample the prescribed infinite state and independent countably
many Brownian motions coordinatewise, exactly as in GPI §4. Let A be
finite, f>=0 be a function of these spins normalized under this infinite
prior, and nu=f mu. Finite-energy positivity makes every pin pattern have
positive prior probability, so f is bounded for this fixed experiment.

First retain only a finite observation set W. In finite free boxes
containing A union W use the same rates on W and zero rates elsewhere,
and normalize the same f by E_muV f. Finite spin marginals converge;
the normalizing constants tend to one. Thus the original and perturbed
output densities are finite mixtures with converging coefficients. Their
positive density ratios converge pointwise. Fatou applied with the
converging original mixture densities passes both moment upper bounds
to the infinite prior observed on W. This does not infer moment
convergence merely from total variation of the mixtures.

Then increase W through all coordinates. Under the infinite original
output, D_{f,W}=E[f|O_{t,W}] is a bounded martingale converging to
D_f=E[f|all O_{t,x}]. Positive powers pass by bounded convergence, and
negative powers by Fatou with value infinity at zero. The finite upper
bound proves D_f>0 almost surely and preserves the inverse moments.
It is the Radon–Nikodym density of the perturbed full output because
conditional expectation gives its integral on every output event.
Countably many Brownian bridges restore endpoint/history equivalence.
No infinite current or Gram probability is asserted.

Consequently, for arbitrary finite pin sets A_R and arbitrary normalized
nonnegative pin functions f_R, if
\[
 t_R |A_R|^2\delta_R\longrightarrow0,
 \tag{GPL11}
\]
then the relative output densities converge to one in L2 under the actual
original output. For each fixed p>=1, both GPL3 moments tend to one:
their lower bound one is Jensen and E D_f=1. This is uniform over f_R,
without a uniform bound on f_R or a minimum pin-event probability. The
fixed-R argument precedes this scalar bound across R. GPI's stronger
first-power cardinality KL bound concerns a different, absolute posterior
quantity and is not replaced by the squared-cardinality relative bound.

## 3. Two local priors on the same output

Let f and g be two such reweightings on sets A and B; overlaps are allowed.
Their ratios are evaluated on the one original output. Cauchy–Schwarz
and GPL3 at p=4 give
\[
 E_{P_t}D_f^2D_g^2
 \le\big(E D_f^4 E D_g^4\big)^{1/2}
 \le e^{12t\{H_q(A)+H_q(B)\}}.
 \tag{GPL12}
\]
This can also be checked from the joint stochastic exponential: its
remaining drift is ||Delta_f||^2+||Delta_g||^2+4Delta_f dot Delta_g,
bounded by three times the sum of the squared norms. The cross term
has not been discarded by assuming its sign or independent outputs.

## 4. Cut priors and the original current Gram mass

Now the finite original prior is zero-field. For a deterministic C subset V,
write V_C(sigma)=sum_{e crossing C,C^c}J_e sigma_e and let
\[
 \nu_C=\mu_C\otimes\mu_{C^c},\qquad
 f_C=\frac{d\nu_C}{d\mu}
 =\frac{Z_V(0)}{Z_C(0)Z_{C^c}(0)}e^{-V_C},
 \quad P_C=\{\hbox{endpoints of positive crossing edges}\}.
 \tag{GPL13}
\]
Normalized Ising partitions use 2^{-|U|} in the spin sum. This is exactly
the old CPH11–13 full-vertex cut prior. All original signal coordinates
and rates remain. The density f_C is a nonnegative function of sigma_{P_C}
with original mean one. It involves no internal edges of C or C^c.

Set zeta_U(z)=E_{U,0}exp(sum_{i in U}sqrt(q_i)z_i sigma_i), and use the
original normalized deletion ratio R_C=zeta_{C^c}/zeta_V. Equal signal
norms give the exact output quotient
\[
 D_{f_C}(t,z)=\frac{\zeta_C(z)\zeta_{C^c}(z)}{\zeta_V(z)},
 \qquad R_C=\frac{D_{f_C}}{\zeta_C}\le D_{f_C}.
 \tag{GPL14}
\]
Here zeta_C>=1 by spin-flip symmetry/Jensen of the free zero-field induced
prior. This last step is not asserted at arbitrary nonzero base fields.
Empty cuts, full cuts and cuts with no positive crossing edge have P_C
empty and D_{f_C}=1; the inequality still applies.

For two arbitrary deletion sets, GPL12 therefore proves the actual bound
\[
 N_{CD}(t):=E_{P_t}R_C^2R_D^2
 \le e^{12t\{H_q(P_C)+H_q(P_D)\}}.
 \tag{GPL15}
\]
This retains the original deleted-output densities on the full observation
space: R_C=e^{-tM_C/2}p^0_{C,t}/p_t, M_C=sum_{i in C}q_i. Hence its
left side is exactly e^{-t(M_C+M_D)} integral (p_C^0)^2(p_D^0)^2/p_t^3.
No auxiliary cut prior replaces the actual expectation or this denominator.

Use the original full nonnegative source w, F=G^Vw, f_k=sqrt(q_k)F_k,
the complete sourced-plus-vacuum root law Q_k, and
\[
 B_C=\sqrt q(G^V-G^{V\setminus C})\sqrt q,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{HS},\quad
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{HS}^2,
 \quad d\Pi_0=\frac{4f_k^2g_k(C,D)}{T_0}dQ_k(C)dQ_k(D).
 \tag{GPL16}
\]
The root sum is part of Pi_0. Q_k retains both source endpoints, repeated
source/root channels and the complete current components. The weight
uses g once; individual B_C are not presumed PSD. The usual active-root
diagonal makes T_0 positive. No normalized law is formed in a raw-zero
channel. These are the old RP definitions, not new probability laws.

Write W=M_C+M_D, and, for any static record event E, define the unnormalized
sector contributions
\[
 L_E(t)=E_{\Pi_0}1_E N_{CD}(t),\qquad
 M_{1,E}(t)=E_{\Pi_0}1_E WN_{CD}(t).
 \tag{GPL17}
\]
No conditioning by Pi_0(E) is made. More generally GPL15 gives, for every
nonnegative static record mark h,
\[
 E_{\Pi_0}hN_{CD}(t)
 \le E_{\Pi_0}h e^{12t\{H_q(P_C)+H_q(P_D)\}}.
 \tag{GPL18}
\]
This includes all original root/source sums and their full normalizer.

## 5. A growing geometric sector with actual positive-time payment

Return to every finite free critical-lattice domain with full Gaussian
w_R and the original q=w_R/lambda_R. Adaptation q_iF_i<=w_i holds, and
the source-active norm is at most one. Let b_R>=0 be deterministic and
select the original-record event
\[
 E_R=\{|P_C|^2+|P_D|^2\le b_R^2\}.
 \tag{GPL19}
\]
From GPL9–10 and GPL15, uniformly over all finite domains and 0<=t<=T,
\[
 L_{E_R}(t)\le e^{12T\delta_Rb_R^2}\Pi_0(E_R),\qquad
 M_{1,E_R}(t)\le e^{12T\delta_Rb_R^2}E_{\Pi_0}1_{E_R}W
                  \le4e^{12T\delta_Rb_R^2}.
 \tag{GPL20}
\]
The final constant uses the old **GM9** original once-g/full-T0 first-mass
bound E_Pi0 W<=4 under qF<=w, not an unweighted root law. The first two
inequalities themselves do not require that extra old mass theorem.
Its exact algebra is useful here: put a_k=2f_k E_Qk B_C and let b be the
negative zero-field fourth tensor with comparison source qF. The old
twice-differentiated current identity is
2f_k E_Qk[M_C B_C+B_C^2]=(A^(1)a)_k+b_k. Zero-field source positivity
gives 0<=b<=a, the adapted norm gives ||A||<=1 on source-active coordinates,
and B_C has nonnegative entries. Contracting with a, restoring the
original root sum and its T_0=||a||^2, and exchanging C,D bounds E_Pi0 W
by 2<a,A^(1)a+b>/T_0<=4 after dropping the two nonnegative matrix costs.
These are GM5–9's existing proof and signs, not a new Gram moment claim.
No restriction on |C|, |D| or their original weighted masses was inserted
into E_R. Thus this is an actual positive-time payment on a geometric
sector, including large interiors, not merely a static pin-information
statement. It does not assert equality or convergence of L_E to Pi_0(E).

One may take b_R tending to infinity with delta_R b_R^2 tending to zero;
for example b_R=delta_R^{-1/4}. The ceilings in GPL20 then tend to their
initial constants for fixed T. More generally delta_R b_R^2<=K gives
uniform ceilings e^{12TK} and 4e^{12TK}. In terms of the exterior physical
boundary r(C), nearest-neighbor degree six gives |P_C|<=7r(C); applying
this deterministic comparison does not introduce an unobserved-spin cut.

The exact decomposition still is
\[
 L=L_{E_R}+L_{E_R^c},\qquad
 M_1=M_{1,E_R}+M_{1,E_R^c}.
 \tag{GPL21}
\]
No positive lower bound on Pi_0(E_R), no vanishing weighted complement,
and no uniform exponential moment of its boundary size are proved here.
Even a small prior probability Pi_0(E_R^c) would not by itself bound the
actual likelihood-weighted complement. Its control requires a genuine
upper estimate with the unchanged N_CD, or another proved domination.
GPL18 gives a sufficient exponential geometric fee, not its payment.

## 6. Credit, source depth and remaining tensor boundary

DSS's single-pin boundary comparison and the old actual innovation
calculus are inputs, not new general inequalities. GPI4 supplies the exact
single-pin statement with mixed earlier pins; GPI10–13/SFA supply the
original Gaussian influence energies. CBG16–17 already compare conditional
label output ratios under a third conditional output. GPL6 keeps the
unconditioned denominator's actual innovation, and uses the convex hull
of all pin-conditioned means for an arbitrary local prior reweighting.
CPH11–13 already give the cut-prior output quotient and R_C<=D_{f_C};
their attribution is retained. GM9 already supplies the initial mass four.
GTR's absolute two-port coupling-loss and curvature estimates are a
different local effect; no GTR curvature claim is a premise here. BIP's
whole-boundary profile may give a smaller constant for particular cuts.
Neither that comparison nor the new geometric sector is a claim to pay
the unknown current-record boundary tail.

The current fresh readings are GPI's entire main314, four author objects,
final review/delivery/guard and role supplement from my completed sole
review; actual author reception46 and its guard50 were fully read afterward.
I authored SFA and freshly read its whole main270, old full review177 and
actual reception69 during GPI review. For bounded overlap checking I
read CBG95–310, BIP1–260, and the direct CPH cut section as specified in
the companion source ledger. Their earlier own authorship and actual
receptions are history, not fresh full reviews. RP1–135 was freshly read
for the original law. GM's current main and complete cached review were
freshly read; the local 245-LF main has exactly the bytes and hashes bound
by that review's historical raw-main entry. This is an exact local binding,
not a fresh public-main retrieval or a newly located author reception.
The GM9 algebra is adopted at its displayed original-law scope, not as
a claim to newly reconstruct every ancestor or a new GM vote.

The increment is the explicit original-Gaussian relative local-prior
output estimate, its legitimate infinite-output passage, and its actual
geometric-sector L/M1 application. No global priority claim is made for
Gaussian likelihood-ratio martingales or a general sensitivity inequality.

Local prior density ratios remain nonnegative. They do not directly
represent the four signed source/endpoint tensor terms. Original inverse
two-point losses, low-spectrum tensor components, mixed signed cumulative
terms, the untruncated M1/L and normalized positive fourth amplitude remain
unpaid. Infinite spin/noise output in §2 is not an infinite current/Pi_0
construction. No box/current/source/scale limit is exchanged in GPL20.
The all-real-Schwartz, pure-power all-mesh field and full conformal/OS
conjunction of the original problem remain OPEN.

Only new scratch files are written. Mathematics is hand analytic; Python
is selfwritten administrative text/JSON/hash work only. No numerical/CAS
program, enumeration, received checker, Git CLI, AGENTS2 or other-unit
edit is used. This candidate and its complete source/freeze record must
be selfread and frozen before a sole complete nonauthor reviewer is chosen.
