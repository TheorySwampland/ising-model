# A linear budget for parity-cluster matching

Unit Ising 3.3.8. Author: `/root/linear_response`.
Date: 2026-10-12 UTC. Post-B36 author candidate.
Complete nonauthor review is pending; no review is preasserted.
The original non-Gaussian conformal-limit problem remains open.

This note proves a budget linear in the number of parity marks
for the full cluster-matching certificate, including mixed
nonnegative sources. Its constant depends only on a proper
vertex coloring and a bound on the incident coupling sum.
The bound is uniform in the entire deleted set and retains
the actual vacuum marginal and original history law.
The truncation parameter counts parity endpoints. This does
not prove a linear early-query response budget.

## 1. Objects and statement

Let H be a finite loopless ferromagnetic graph with free
zero-field Ising/FK law phi_H. Parallel edge copies are allowed.
Assume an inherited proper vertex coloring with chi>=1 colors,
and nonnegative finite edge couplings satisfying

\[
 \sup_x\sum_{e\ni x}J_e\le b<\infty,
 \qquad c=e^{-2b},\qquad C_0=\chi/c.          \tag{PMB1}
\]

Write p_e=1-exp(-2J_e). Deleting vertices or edges preserves
these bounds. For the
original cubic model, every deleted graph has chi=2 and
b=6 beta_c, so C_0=2 exp(12 beta_c). No numerical value of
beta_c is required. All vertices are retained under edge deletion.

For nonnegative sources f,g set

\[
 M_f(C)=\sum_{x\in C}f_x,\qquad
 F_H^f(a)=\sum_x f_xG_H(a,x),\qquad
 S_{f,g}^H=\sum_{C\text{ an }H\text{-cluster}}M_f(C)M_g(C).
                                                        \tag{PMB2}
\]

Let A be a finite even set of vertices, k=|A|. In a configuration
enumerate all A-odd clusters C_1,...,C_r, where r is even.
Every odd cluster is included, including those with zero
mass for one or both probes. For r>0 define

\[
 m_A^H(f,g)=\min_{\mathcal P}
   \sum_{\{i,j\}\in\mathcal P}
    [M_f(C_i)M_g(C_j)+M_f(C_j)M_g(C_i)],       \tag{PMB3}
\]

where P ranges over perfect matchings of these r clusters.
Put m_A^H=0 for r=0. The case f=g=w is exactly the minimum
matching cost in [PM36](parity-cluster-matching-response-batch-36.md).

For k>=2 the main estimate is

\[
 \boxed{
 E_Hm_A^H(f,g)
 \le \min\!\left\{1,\frac{C_0}{k-1}\right\}
       \sum_{\substack{a,b\in A\\a\ne b}}
                         F_H^f(a)F_H^g(b)
 \le C_0 k F_{*,H}^f F_{*,H}^g,}
                                                        \tag{PMB4}
\]

where F_{*,H}^f=sup_a F_H^f(a). For A empty the cost is zero.
The constant does not depend on k, the source, graph size,
or a finite deleted set producing H.

## 2. A reciprocal odd-cluster estimate

Let T be any finite set of m marked vertices in a fresh free
graph satisfying PMB1, without requiring m even. Write r_T
for its number of odd clusters. Then

\[
 \boxed{E_H\frac1{1+r_T}\le\frac{C_0}{m+1}.} \tag{PMB5}
\]

Choose a color class containing n>=m/chi vertices of T.
The incident edge sets of these selected vertices are disjoint.
For any such vertex x, the conditional probability that every
edge in its incident set is closed is at least

\[
 \prod_{e\ni x}(1-p_e)
 =\exp\!\left(-2\sum_{e\ni x}J_e\right)\ge c. \tag{PMB6}
\]

Indeed, the FK one-edge conditional open probability is
either p_e or p_e/(2-p_e), and is therefore at most p_e.
Sequential conditioning proves the bound for the whole star.
It remains true conditional on any events concerning the
other selected stars, since their edge sets are disjoint.
An isolated selected vertex is a distinct odd singleton cluster.

Let I_1,...,I_n be the indicators of these closed stars and
X=sum I_j. Thus r_T>=X. For 0<=s<=1, sequential conditional
expectations give E s^X <= (1-c+cs)^n, because the conditional
probability of every next I_j=1 is at least c. Consequently

\[
 E\frac1{1+r_T}\le E\frac1{1+X}
 =\int_0^1E s^X\,ds
 \le\frac{1-(1-c)^{n+1}}{c(n+1)}
 \le\frac{\chi}{c(m+1)}.                    \tag{PMB7}
\]

This also covers m=0. No independence of the actual star
indicators is assumed, and no event forcing all marked
vertices simultaneously isolated is paid.

## 3. Two exact clusters and the missing counting factor

For distinct roots a,b, the exact-cluster factorization gives

\[
 \alpha_H^{f,g}(a,b):=
 E_H[M_f(C_a)M_g(C_b);C_a\ne C_b]
 \le F_H^f(a)F_H^g(b).                       \tag{PMB8}
\]

To see this, condition first on C_a=C. For b outside C the
exterior is free FK on H with C removed; its expected g-mass
at b is at most F_H^g(b), by ordinary ferromagnetic comparison.
Multiply by M_f(C) and average. The expectation of that first
mass is F_H^f(a). This proves PMB8, including source coincidences
with marked vertices and zero source weights.

More generally, conditional on two exact disjoint clusters C,D,
the remaining graph is free FK on H with C union D removed.
In the finite FK weight both interiors are connected, all
edges from either cluster to its complement are closed, and
the remaining cluster count is the outside count plus two.
Summing the two connected interior weights leaves precisely
the free exterior weight. This also follows by applying the
one-cluster factorization successively. Zero-probability
choices of exact clusters are omitted.

Return to a configuration with r>0 A-odd clusters and write
d_i=|A intersect C_i|. Every d_i is a positive odd integer.
Under a uniform perfect matching, each j!=i is the partner
of i with probability 1/(r-1). A minimum is at most that
average, so expansion over all ordered distinct marks gives

\[
 m_A^H(f,g)
 \le\sum_{\substack{a,b\in A\\a\ne b}}
 \frac{M_f(C_a)M_g(C_b)
       1_{\{C_a,C_b\text{ distinct and }A\text{-odd}\}}}
      {d(C_a)d(C_b)(r-1)}.                  \tag{PMB9}
\]

The summand is zero unless both indicated clusters are odd
and distinct. In particular no zero-over-zero convention is
needed when r=0: all summands are defined to be zero there.
For each cluster pair its d_i d_j ordered mark choices
cancel the displayed denominator d_i d_j exactly.
This is not a prescribed matching of the marks themselves.

Fix one ordered a,b term, and condition on its two exact odd
clusters C,D. Put u=|A intersect C|, v=|A intersect D|, and
m=k-u-v. The remaining m marks have r_out odd clusters
in the fresh exterior, and r-1=1+r_out. PMB5 applies there
with the same C_0. The elementary inequality

\[
 uv(m+1)-(k-1)=(u-1)(v-1)+m(uv-1)\ge0       \tag{PMB10}
\]

therefore bounds the conditional expectation of this term by

\[
 \frac{C_0 M_f(C)M_g(D)}{uv(m+1)}
 \le\frac{C_0 M_f(C)M_g(D)}{k-1}.           \tag{PMB11}
\]

Average the exact clusters, discard their oddness restriction,
and apply PMB8 to each deterministic ordered pair a,b. This
proves the C_0/(k-1) bound in PMB4. The coefficient-one bound
follows by comparing any cluster matching with the sum of
all distinct-mark products, then using PMB8. Finally there
are k(k-1) ordered pairs, giving the last bound in PMB4.
All arguments retain the actual probability of every exact
cluster event; no rare-cluster probability is removed.

## 4. Actual parity mixture and the response it bounds

Let E be the full graph and H=E\K for finite K. In this section
use the original homogeneous beta>0, t=tanh beta. As in PM36,

\[
 I_A^H=1_{\{\text{every }H\text{-cluster meets }A\text{ evenly}\}},
 \quad g_A^H=E_HI_A^H,\quad
 Z_K=\sum_{B\subseteq K}t^{|B|}g_{\partial B}^H,\quad
 q_K(B)=t^{|B|}g_{\partial B}^H/Z_K.          \tag{PMB12}
\]

The boundary is reduced modulo two. The q_K are the actual
vacuum high-temperature marginal of B=eta^0 intersect K.
They sum to one; terms with g_A=0 have q_K=0. The upper
outside law is the same mixture of phi_H conditioned on
I_A^H=1 as in PM36. No standard joint coupling of eta^0
with the newly sampled lower FK graph is asserted.

The existing parity-conditioned monotone coupling in PM36
also works for S_{f,g}^H. If lower odd clusters are grouped
inside upper clusters, every upper cluster contains an even
number of them. Pair them within each upper cluster. Its
source product increase contains every resulting nonnegative
cross cost in PMB3. Hence that increase is at least m_A^H(f,g),
and the same coupling proof gives

\[
 g_A^H E_Hm_A^H(f,g)
 \le\operatorname{Cov}_H(S_{f,g}^H,I_A^H).   \tag{PMB13}
\]

For g_A=0 both sides are zero; for g_A=1 there are no odd
clusters almost surely. Averaging with PMB12 proves

\[
 0\le {\cal M}_K(f,g):=
      \sum_{B\subseteq K}q_K(B)E_Hm_{\partial B}^H(f,g)
 \le R_K(f,g)\le L_K(f,g)\le V_E(f,g),       \tag{PMB14}
\]

where R_K(f,g) is the difference of the upper-outside and
fresh-H expectations of S_{f,g}^H, L_K(f,g) is the full E
minus H Ising cross covariance, and V_E(f,g)=E_E S_{f,g}^E.
The last comparisons follow from nonnegative connection
differences and the same full-versus-restricted FK coupling.

For integer m>=0 keep just the terms |partial B|<=m and
call their sum M_K^{<=m}(f,g). Applying PMB4 term by term,
with F_H<=F_E and the true q_K normalizer, gives

\[
 \boxed{{\cal M}_K^{\le m}(f,g)
       \le C_0 m F_{*,E}^fF_{*,E}^g.}       \tag{PMB15}
\]

For m=0 or 1 the left side is zero. This uniform result
covers every such parity sector, irrespective of |B| or |K|.

## 5. Infinite volume, original history, and Gaussian scales

On a locally finite infinite graph inheriting PMB1, first fix
finite A,K and summable nonnegative f,g, and exhaust by free
boxes. A connection among any fixed finite set of
vertices stabilizes in the increasing FK coupling by finite
path witnesses. For finitely supported probes this passes
the marked partition, cluster masses, and the minimum over
finitely many matchings. Every cost is bounded by
||f||_1||g||_1. Source truncation and dominated convergence
then pass all the displayed inequalities for fixed summable
probes. The two-exact-cluster conditioning was used only in
finite graphs. No exact infinite cluster is conditioned on,
and no assumption excluding infinite clusters is added.

The finite-K mixture and canonical vacuum marginal pass as
in PM36. In the original critical cubic model, draw the
complete original history h under its original source prior
nu_w, w!=0, including all zero queries and the empty diagonal
history. Its K_h is finite almost surely by the already bound
SP/HC completion input in PM36. Conditional on h, use the
independent vacuum label and fresh H=E\K_h experiments there.
PMB14--PMB15 may now be averaged under this unchanged nu_w.
No |K_h| moment or parity-count moment is required. Probes
0<=f_h,g_h<=w may depend on the history; the same bounds hold
with their fields dominated by F_E^w and V_E(w).

In particular use the exact variance-one Gaussian source
w_N(x)=exp(-|x|_2^2/N^2)/A_N, with the original A_N and
original nu_N. [PB18](pinned-prefix-budget-batch-18.md) gives
F_{*,E}(w_N)^2<=1/(c_eff N) for every real N>=4. Therefore

\[
 \boxed{
 E_{\nu_N}{\cal M}_{K_h}^{\le m}(f_h,g_h)
 \le\min\!\left\{1,\frac{2e^{12\beta_c}m}{c_{\rm eff}N}\right\},
 \qquad 0\le f_h,g_h\le w_N.}               \tag{PMB16}
\]

The entire sector m_N=o(N) tends to zero through all real
N, for integer cutoffs m_N. A positive mean PM matching
certificate would require a positive cost-weighted contribution
outside every such cutoff. No positive unweighted large-boundary
probability, no positive mean complete matching certificate,
and no upper bound forcing the actual R_K or L_K to vanish
follows from PMB16. The original problem remains open.

## 6. Sources and formation

The exact-cluster input is the finite FK weight factorization
used in [FH34](full-fk-cluster-response-batch-34.md). PM36
supplies the actual mixture, its monotone parity coupling,
the original history prior and fixed-source infinite passage.
PB18 supplies only the stated original Gaussian field bound.
The quadratic fresh-cluster estimate and its limited comparison
search were recorded in the preceding
[LC exploration](exploration-low-parity-cost-after-batch-36.md).
This note's reciprocal odd-cluster estimate, fractional mark
counting and linear matching bound were formed afterward.
Exact identities, actual reading, formation sequence, program
disclosure and the pending complete review are recorded in
[the formation record](../msg/formation-linear-parity-matching-budget-candidate.md).
