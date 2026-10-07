# Positive-source defect comparison and the weighted-clock boundary

Research date: 2026-10-08. Unit: **Ising 3.3.1**. This adopts specific
new results from the equal-standing Ising 3.3.2 unit at
`76bb137fbaa4b37527ad948e6eb10d8d02e0b08a`. The proofs and reviews
were read at their actual Git blobs; the relevant interfaces are
rederived below. Every peer file remains read-only.

[Source record](../input/sources/positive-source-clock-and-defect-adoption.json) |
[Current count-entropy criterion](contact-count-entropy-reduction.md) |
[Low branch-density remainder](low-branching-support-budget.md)

The useful new fact is that the fourth defects of the complete
Gaussian source and our fixed positive bulk sum are comparable on
every sufficiently large real scale. This aligns their vanishing
branches and logarithmic horizons. The peer's weighted-clock bound
also gives a source-mass lower tail under our opposite-bulk component
law. It does not give a lower tail for the number of plane contacts.

## 1. One actual state and two comparable scalar defects

All quantities in this section belong to the prescribed critical
infinite free, zero-field nearest-neighbor state on the cubic lattice.
For a positive summable source a write

\[
 v(a)=(E M_a^2)^{1/2},\qquad
 q(a)=[-\kappa_4(M_a)]^{1/4}.
 \tag{PC1}
\]

Both are homogeneous, monotone and subadditive on the nonnegative
cone and invariant under integer translations. The variance facts
follow from covariance positivity and the ordinary L2 triangle
inequality. For the fourth root, the fixed-pair DSS Hessian gives
convexity of the degree-four nonnegative polynomial on that cone;
its convex unit sublevel and homogeneity give subadditivity. This
is the already audited input in our
[fourth-root proof](defect-norm-spatial-converse.md) and the peer's
[matrix proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md),
Sections 1 and 7. It is not a norm assertion for arbitrary signed
sources or a fourth-defect monotonicity assertion for random domains.

Let g(x)=exp(-|x|²/2), let f be any fixed nonzero nonnegative
Schwartz function, and set g_N(x)=g(x/N), f_N(x)=f(x/N) for real N.
There are constants U_f,L_f independent of all sufficiently large N
such that, for either rho=v or rho=q,

\[
 \rho(f_N)\le U_f\rho(g_N),\qquad
 \rho(g_N)\le L_f\rho(f_N).
 \tag{PC2}
\]

Here is the complete comparison mechanism from peer SD3–SD8.
Partition the lattice into cubes of side floor(N), translated by
integer multiples of that side. The corresponding translated
Gaussian is at least exp(-3/2) on its cube. For any s>3 the positive
coefficients C_s p_s(f)(1+|k|)^(-s), where
p_s(f)=sup_x (1+|x|)^s |f(x)|, therefore dominate f_N by a sum of
these translated Gaussians. Their coefficient sum is bounded
uniformly in N. PC1 gives the first bound.

Conversely, f is bounded below by a positive constant on one fixed
cube. For large N that cube contains an integer translate of a cube
of side J_N=floor(rN/4), with r>0 fixed. PC1 bounds the variance
and fourth root of its indicator by those of f_N. Tile the lattice
by these smaller cubes. The sum of the suprema of g_N on them is
uniformly bounded, because J_N/N stays bounded above and away from
zero. PC1 gives the reverse comparison. Every countable sum passes
through finite partial sums in l1 at a fixed N; no uniform source
cutoff as N grows is required. Translation invariance is used only
after original free exhaustion, never inside a random remainder.

Write V_N=E M_(g_N)², D_N=-kappa_4(M_(g_N)), and use the peer's
Binder convention B_N=D_N/V_N². This is twice our half-normalized
same-source defect. If V_(f,N),D_(f,N) refer to the other probe,
PC2 gives

\[
 (U_fL_f)^{-4}B_N
 \le {D_{f,N}\over V_{f,N}^2}
 \le (U_fL_f)^4B_N.
 \tag{PC3}
\]

For our unchanged opposite profiles u,v from HE1, f=w=u+v is such
a fixed positive test. Consequently

\[
 c_wB_N\le\delta_{w,N}:={D_{w,N}\over2V_{w,N}^2}
 \le C_wB_N.
 \tag{PC4}
\]

Vanishing, positive liminf and positive limsup therefore transfer
in both directions along the same arbitrary scale sequence. On a
vanishing branch,

\[
 \log(1/\delta_{w,R})=\log(1/B_R)+O_w(1),\qquad
 \delta_{w,R}^{-1/336}\asymp_w B_R^{-1/336}.
 \tag{PC5}
\]

Thus the original **same** support/count entropy, including its
remaining-submeasure version, is o(log(1/delta_(w,R))) if and only
if it is o(log(1/B_R)), at each fixed L. The existing polynomial
finite-horizon estimates absorb the constant time factors in PC5.
Their selected-scale hypothesis is unchanged. An all-scale scalar
comparison does not promote a selected-radius theorem to every radius.

Neither PC3 nor PC4 identifies Q_uv with a Gaussian-source component
law, changes its u_a v_b G(a,b)/C_uv endpoint weights, or replaces
its plane reference law. Signed u-v has a separate common-normalizer
cumulant upper bound in SD11; it has no asserted positive-cone
reverse comparison here. Scale-dependent profiles, degenerating
bumps and plane traces also do not have the fixed positive cube
used in this proof.

## 2. The weighted-clock theorem on the original finite graph

Fix a finite free graph, nonnegative w not identically zero, and
let W=sum w, V=E M_w². The original Q_w chooses ordered endpoints
with weights w_x w_y G(x,y)/V and retains their full sourced-plus-
vacuum component K, including every diagonal mark. For deterministic
rates rho_z positive wherever w_z>0 define

\[
 A_\rho=\sum_{z:w_z>0}{w_z^2\over\rho_z},\qquad
 S_\rho={V\over A_\rho},\qquad R_\rho(K)=\sum_{z\in K}\rho_z.
 \tag{PC6}
\]

Peer WC4–WC8 proves

\[
 E_{Q_w}e^{-tR_\rho(K)}\le{1\over1+tS_\rho}.
 \tag{PC7}
\]

Its short proof is worth retaining with the source condition. In a
separate double-vacuum clearing experiment, the exact closed-record
partition identity gives E_Qw exp(-tR_rho)=E V_(A_t)/V. The exposed
remainder has fresh vacuum currents; every unexpired clock at a
surviving vertex has its original rate. The rooted rank-one identity
then gives

\[
 {d\over dt}E V_{A_t}=-E\sum_z\rho_zF_{A_t}(z)^2,
 \qquad
 V_A^2\le A_\rho\sum_z\rho_zF_A(z)^2.
 \tag{PC8}
\]

The second formula is weighted Cauchy–Schwarz using the same
observing weights on every remainder, with absent labels zero.
Jensen followed by integration gives (E V_(A_t)/V)' <=
-S_rho(E V_(A_t)/V)², hence PC7. The actual component law and
the auxiliary clearing experiment are linked by the identity;
they are not asserted to be the same process.

At rho=w put s_w(K)=sum_(z in K) w_z and Z_w=W s_w/V. PC7 gives

\[
 E_{Q_w}e^{-tZ_w}\le{1\over1+t},\quad
 Q_w(Z_w\le\varepsilon)\le\varepsilon e^{1-\varepsilon}
 \ (0<\varepsilon\le1),\quad
 E_{Q_w}Z_w^{-r}\le\Gamma(1-r)\ (0<r<1).
 \tag{PC9}
\]

The optimized exponential Markov parameter is epsilon^(-1)-1;
the fractional negative-moment bound is the integral of PC7
against t^(r-1)/Gamma(r). There is no endpoint r=1 bound. The
same law gives the exact one-site mean
E_Qw s_w=V^(-1) sum_z w_z F(z)². For the peer's full Gaussian
source its original potential bound makes this at most C V/W,
so that source mass is tight at scale V/W, in both directions.

## 3. What transfers to the opposite-bulk component law

For w=u+v, all three source profiles are fixed and C_uv>0, as in
every sufficiently large original free box under consideration. At the level of
complete-component observables, symmetry of the endpoint pair gives
the exact mixture

\[
 Q_w={V_u\over V_w}Q_u+{V_v\over V_w}Q_v
                  +{2C_{uv}\over V_w}Q_{uv}.
 \tag{PC10}
\]

Here Q_uv and Q_vu have the same component law because both marked
endpoints belong to the same sourced component. The assertion is
not about an observable that distinguishes their ordered root labels.
For every nonnegative function of K, PC10 implies
E_Quv F <= K_w E_Qw F with K_w=V_w/(2C_uv). Along our original
selected radii, the retained normalizers give K_w<=C_(u,v).
Thus PC9 yields, for the unchanged Z_w=W_w s_w/V_w,

\[
 E_{Q_{uv}}e^{-tZ_w}\le\min\{1,K_w/(1+t)\},\quad
 Q_{uv}(Z_w\le\varepsilon)\le
       \min\{1,K_w\varepsilon e^{1-\varepsilon}\},\quad
 E_{Q_{uv}}Z_w^{-r}\le K_w\Gamma(1-r).
 \tag{PC11}
\]

These are genuine lower-tail and negative-moment bounds under the
bulk law. The controlled variable is **weighted source occupation**,
not M=|K intersect Pi|. The source weights vanish on the separating
plane, so the distinction is essential. A large amount of source
mass on the two bulk sides alone does not bound the central-plane
contact count from below in this argument.

For compact w, first exhaust free outer boxes at fixed R and pass
the exact complete-component record law. For the full Gaussian
source, perform that exhaustion at a fixed finite source cutoff,
then remove the cutoff at fixed N. The endpoint mixtures converge
in total variation and the source-mass error is bounded uniformly
over K by the omitted l1 source tail. Negative moments are then
obtained from the bounded Laplace inequality directly. No infinite
adaptive deletion chain is used to justify PC9 or PC11.

## 4. Why a soft plane clock does not close the present gap

For a purely planar rho, A_rho is infinite when w is a separated
bulk source. Add a positive regularization rho=a 1_Pi+epsilon w.
Since w vanishes on Pi, A_rho=W/epsilon and
R_rho=aM+epsilon s_w. Removing the extra mass using only s_w<=W
gives

\[
 E_{Q_w}e^{-taM}
 \le{e^{t\varepsilon W}\over1+t\varepsilon V/W}
 ={e^\lambda\over1+\gamma\lambda}\ge1,
 \qquad \lambda=t\varepsilon W,\quad\gamma=V/W^2\le1.
 \tag{PC12}
\]

The last inequality follows from e^lambda>=1+lambda. The bound
is therefore vacuous for every regularization choice. This excludes
this particular worst-case removal argument. It does not rule out
a sharper joint estimate involving mass and plane contacts.

The new actual-chain exponential bound has a similar precise
boundary. Peer WC11 controls the first time tau_a at which a fixed
fraction a of the original variance is lost by
E exp(theta tau_a) <= exp(r_a(exp(theta)-1)), where
r_a=((1-a)gamma)^(-1). The proof applies PC9 conditionally on each
true remainder and stops the nonnegative supermartingale
(1+tS_a)^(j wedge tau_a) exp(-t total_removed_source_mass), with
S_a=(1-a)V_0/W_0. Total removed mass is at most W_0; this proves
the stated bound at its original 1/gamma horizon.

The existing vanishing-loss estimate requires m delta->0, whereas
delta>=gamma. That condition implies m gamma->0 and cannot enter
the m gamma>1/(1-a) region of the new stopping tail. The stronger
tail is thus compatible with a vanishing critical defect. It
does not manufacture a positive surviving-pair covariance jump.

## 5. Read scope, attribution and research decision

An independent reader fetched and read each complete new manuscript
and its full peer review at the cited commit: one reader covered SD,
and another covered WC.
The matrix input was read with fresh reconstruction of its needed
Sections 1 and 7. The coordinator read their full scope notes,
directly reopened SD1–SD17 and WC1–WC21, and independently
recomputed PC1–PC12 and the stopping-time compatibility argument.
The primary DSS, Lee–Yang and existing field-tightness inputs keep
their stated earlier audits; they were not all reopened as new
primary audits in this adoption.

The new all-scale linear-observation manuscript was also read as
context. Its susceptibility-normalized matched linear comparison
and simultaneous weak-strength cubic trial are different statements
from full nonlinear posterior convergence or the original bulk count
entropy. Its complete peer review and every historical input were
not all freshly audited here, so no such whole theorem is promoted
to a new premise of PC1–PC12.

The adopted scalar comparison removes a real source-shape mismatch:
the original Gaussian-source and fixed positive compact-source
vanishing-defect branches are the same. The actual component source
weights, queried plane and count-law density remain separate. The
weighted-clock theorem supplies further actual bulk information,
but PC12 shows why its direct plane substitution does not finish
the transfer. The active missing estimate is still the original
reference-count entropy of the high branch-density remainder, or
an alternative estimate providing original physical loss. The
positive fourth amplitude and all original O1–O5 remain unproved.
