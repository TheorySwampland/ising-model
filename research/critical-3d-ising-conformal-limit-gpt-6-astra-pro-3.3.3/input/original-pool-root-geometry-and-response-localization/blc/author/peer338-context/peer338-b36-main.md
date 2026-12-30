# Parity-conditioned cluster matching and the complete outside response

**Unit:** Ising 3.3.8.
**Batch:** 36, 2026-10-12.
**Author:** /root/linear_response.
**Status:** author proof candidate; complete nonauthor review pending.

## 0. Result and scope

The complete outside-law response has a lower bound paid by the
mass that must be merged when a fresh deleted FK configuration
is conditioned to have even parity on every cluster. For each
parity set, the cost is an explicit minimum matching of all its
odd clusters. The mixture weights are the actual marginal of an
independent original vacuum high-temperature configuration.
Neither a prescribed retained path nor an isolation probability
is required. The source masses belong to the fresh fully deleted
graph, with their actual law.

This is a collective lower bound, including four or more odd
clusters. Its original-history average is integrable without a
moment of the queried-set size. The manuscript does not prove
that this average stays positive at macroscopic scales. The
original non-Gaussian conformal-limit problem remains open.

## 1. Fixed graph, fixed target, and the exact positive mixture

Let E be a finite free graph at homogeneous coupling beta > 0.
All vertices are retained under edge deletion. Parallel edges
may be distinguished copies; loops have empty endpoint parity.
Write

\[
 t=\tanh\beta,\qquad p=1-e^{-2\beta},\qquad
 K\subset E,\qquad H=E\setminus K.
 \tag{PM1}
\]

Let phi_H be the free FK law on H with cluster weight two. Take
nonnegative vertex weights w, put W = sum_x w_x, and define

\[
 M_w(C)=\sum_{x\in C}w_x,\qquad
 S_w^H=\sum_{C\in\mathcal C(H)}M_w(C)^2
       =\sum_{x,y}w_xw_y1_{\{x\leftrightarrow_H y\}}.
 \tag{PM2}
\]

The ordered sum includes the diagonal. In particular 0 <= S <= W^2.
The target in this entire manuscript is the full cluster source
square on the same graph H on which parity is conditioned.

For a finite even parity set A, let

\[
 I_A^H(\omega)=1_{\{|C\cap A|\text{ is even for every H-cluster }C\}},
 \qquad g_A^H=\varphi_H I_A^H.
 \tag{PM3}
\]

Spin lists are reduced modulo two before forming A. Independent
fair coloring of FK clusters gives g_A^H = mu_H(sigma_A).
Merging clusters preserves even parity, so I_A^H is increasing.
This includes A empty, when I_A^H = 1.

For B subset K, put A_B = partial B, with repeated endpoints
cancelled. The exact insertion density and its actual normalizer
are

\[
 D_K=\sum_{B\subset K}t^{|B|}I_{A_B}^H,\qquad
 Z_K=\varphi_HD_K=\sum_{B\subset K}t^{|B|}g_{A_B}^H\ge1,
 \qquad d\psi_K=\frac{D_K}{Z_K}\,d\varphi_H.
 \tag{PM4}
\]

Here psi_K is the H-edge marginal of the original free FK law
phi_E. The last identity is the same exact density as FH3--FH6
and MH6--MH8; no rough bound replaces Z_K. One direct verification
colors the H-clusters independently and expands
product_{e in K}(1+t sigma_{e-} sigma_{e+}). Color averaging gives
D_K; summing the K FK bits gives the same expression times a
configuration-independent factor (1+t)^{-|K|}, which cancels.

Define a probability on subsets of K by

\[
 \mathsf q_K(B)=\frac{t^{|B|}g_{A_B}^H}{Z_K}.
 \tag{PM5}
\]

Terms with g_A^H = 0 have zero weight and are omitted whenever
conditioning on I_A^H is written. Expanding PM4 gives the exact
mixture, for every bounded observable f on H,

\[
 \psi_K f=
 \sum_{\substack{B\subset K\\g_{A_B}^H>0}}
 \mathsf q_K(B)\,\varphi_H(f\mid I_{A_B}^H=1).
 \tag{PM6}
\]

Let Z_A(F) = sum_{eta subset F, partial eta = A} t^{|eta|}
be the finite high-temperature partition sum. Decomposing a
vacuum configuration eta on E according to eta intersect K gives

\[
 \mathbf P_E^\varnothing(\eta\cap K=B)
 =\frac{t^{|B|}Z_{A_B}(H)}{Z_\varnothing(E)}
 =\mathsf q_K(B),\qquad
 Z_K=\frac{Z_\varnothing(E)}{Z_\varnothing(H)}.
 \tag{PM7}
\]

PM7 identifies an actual marginal. PM6 constructs a joint law
of a label B and an H-configuration with the stated marginals.
No assertion is made that this joint law equals the joint law
of those objects in a separately chosen standard HT--FK coupling.

The complete response and loss are

\[
 \begin{split}
 R_K(w)&=\psi_K S_w^H-\varphi_HS_w^H
       =\frac{\operatorname{Cov}_{\varphi_H}(S_w^H,D_K)}{Z_K},\\
 L_K(w)&=\varphi_ES_w^E-\varphi_HS_w^H,\qquad
 V_E(w)=\varphi_ES_w^E,\\
 0&\le R_K(w)\le L_K(w)\le V_E(w).
 \end{split}
 \tag{PM8}
\]

Indeed D_K and S_w^H are increasing, and clipping the K edges
of an original FK configuration can only decrease its source
square. This is the original response, with all of K deleted.

## 2. Conditional domination and the cost of parity repair

We use only association of the unconditioned FK law. If an
increasing event I has probability g > 0, then for every
increasing f, association gives

\[
 \varphi_H(f\mid I=1)\ge\varphi_Hf.
 \tag{PM9}
\]

There is consequently a coupling omega^- <= omega^+ with
marginals phi_H and phi_H(. | I=1). For completeness, the finite
transport argument is as follows. Every increasing set U has
mu^+(U) >= mu^-(U). In a bipartite transport graph join a lower
state x to precisely the upper states y >= x. For any set T of
lower states, its neighbor set is the upward closure up(T), and
mu^-(T) <= mu^-(up(T)) <= mu^+(up(T)). These are the weighted
Hall inequalities. Equivalently, give source-to-lower arcs
capacities mu^-(x), upper-to-sink arcs capacities mu^+(y), and
the permitted lower-to-upper arcs infinite capacity. Every cut
has capacity at least one by the displayed inequalities. A
unit flow supplies the desired coupling. This proof uses no
association property of the conditioned measure itself.

Fix A of even cardinality. In a configuration omega, enumerate
all H-clusters meeting A oddly as C_1,...,C_{2k}. Their number
is even, since the total parity of A is even. Their masses
m_i = M_w(C_i) may be zero. Define

\[
 \mathfrak m_A(\omega;w)=
 \begin{cases}
 2\displaystyle\min_{\mathcal P\text{ a perfect matching of }[2k]}
       \sum_{\{i,j\}\in\mathcal P}m_i m_j,&k>0,\\
 0,&k=0.
 \end{cases}
 \tag{PM10}
\]

All odd clusters are included, irrespective of their mass.
Equivalently, sort the masses as m_(1) <= ... <= m_(2k). Then

\[
 \mathfrak m_A=2\sum_{i=1}^k m_{(i)}m_{(2k+1-i)},
 \qquad 0\le\mathfrak m_A\le W^2.
 \tag{PM11}
\]

To verify the minimum formula, remove the extreme pair if it
is already matched. Otherwise, if the largest mass M is paired
with x and the smallest m with y, replace those two pairs by
(M,m) and (x,y). The old product sum minus the new one is
(M-y)(x-m) >= 0. Repeat after removing the extreme pair.
The bound follows since the matched cross terms form part of
the square of the total nonnegative mass.

Suppose omega^- <= omega^+ and I_A^H(omega^+) = 1. Every upper
cluster is a union of lower clusters and contains an even number
of the lower A-odd clusters. Pair these odd clusters arbitrarily
within each upper cluster. On merging lower clusters D_i, the
source square increases by 2 sum_{i<j} M_w(D_i)M_w(D_j). This
contains every chosen matching product, including its factor
two; the other terms are nonnegative. The selected pairs over
all upper clusters form a perfect matching of all lower odd
clusters. Therefore, pointwise in every such coupling,

\[
 S_w^H(\omega^+)-S_w^H(\omega^-)
 \ge\mathfrak m_A(\omega^-;w).
 \tag{PM12}
\]

Using the coupling from PM9 for I = I_A^H and multiplying the
mean difference by g_A^H proves the complete parity inequality

\[
 \boxed{\quad
 \operatorname{Cov}_{\varphi_H}(S_w^H,I_A^H)
 \ge g_A^H\,\varphi_H[\mathfrak m_A(\cdot;w)].
 \quad}
 \tag{PM13}
\]

If g_A^H = 0, both sides are zero without conditioning. If
g_A^H = 1, there are no odd clusters almost surely and both
sides are again zero. These cases include all empty or cancelled
source lists. No distinctness assumption is made between the
vertices carrying w and those in A.

For A = {u,v} with u != v, precisely two odd clusters occur
when u and v are disconnected. Thus PM13 specializes to

\[
 \operatorname{Cov}_{\varphi_H}(S_w^H,1_{\{u\leftrightarrow_Hv\}})
 \ge2G_H(u,v)\,
 \varphi_H[M_w(C(u))M_w(C(v));\ u\not\leftrightarrow_Hv].
 \tag{PM14}
\]

The retained correlation G_H(u,v) is actual. It is neither
replaced by an original-graph correlation nor asserted to
have a positive lower bound uniform in K,u,v.

## 3. Full response certificate and the single-edge comparison

Sum PM13 with the positive coefficients in PM4. With the actual
q_K of PM5, define

\[
 \mathcal M_K(w)=
 \sum_{B\subset K}\mathsf q_K(B)
           \varphi_H[\mathfrak m_{\partial B}(\cdot;w)].
 \tag{PM15}
\]

Then the full result is

\[
 \boxed{\qquad
 0\le\mathcal M_K(w)\le R_K(w)\le L_K(w)\le V_E(w).
 \qquad}
 \tag{PM16}
\]

Equivalently, draw eta from the original vacuum HT law and,
independently of eta, draw omega from the fresh free law phi_H:

\[
 \mathcal M_K(w)=
 \mathbf E_{\eta\sim\mathbf P_E^\varnothing}
 \mathbf E_{\omega\sim\varphi_H}
       \mathfrak m_{\partial(\eta\cap K)}(\omega;w).
 \tag{PM17}
\]

There is no path-length, packing, boundary-size or isolation
factor. The possibly small probabilities are paid exactly by
the actual q_K and the actual fresh deleted FK expectation.
The bound uses every parity term, not only subsets with two
odd endpoints or configurations with just two odd clusters.

For clarity, PM6 and PM9 also give a coupling construction:
first draw B with law q_K, then use a monotone coupling between
phi_H and phi_H(. | I_{partial B}=1). Its lower marginal is
phi_H independently of B, and its upper marginal is psi_K.
PM12 bounds its source-square increment. This is a valid
coupling of the actual two outside laws. It makes no assertion
about the unrevealed K bits or a source-conditioned completion.

For a single nonloop deleted edge e = {u,v}, put

\[
 g=G_H(u,v),\quad
 \alpha=\varphi_H[M_w(C(u))M_w(C(v));u\not\leftrightarrow_Hv],
 \quad F_e(w)=\varphi_E[S_w^E-S_w^H].
 \tag{PM18}
\]

Here D_e = 1+t I_{uv} and Z_e = 1+tg. Conditional on the H
configuration, a K edge joining two distinct clusters opens
with probability t. The density of that H configuration is
1/Z_e on the disconnection event. Its opening merges exactly
the two clusters and adds 2M_w(C(u))M_w(C(v)). Hence

\[
 F_e(w)=\frac{2t\alpha}{1+tg},\qquad
 R_e(w)=\frac{t}{1+tg}\operatorname{Cov}_{\varphi_H}(S_w^H,I_{uv}).
 \tag{PM19}
\]

Combining PM14 and PM19, with L_e = F_e+R_e, gives

\[
 R_e(w)\ge gF_e(w),\qquad
 R_e(w)\ge\frac{g}{1+g}L_e(w).
 \tag{PM20}
\]

This supplies an actual deleted-correlation coefficient for the
single-edge comparison studied in BP. It does not provide a
multi-edge uniform comparison R_K >= c L_K.
For a bridge g can be zero. For a loop both losses are zero.

## 4. Two exact small-graph checks of indispensable restrictions

First take two disjoint edges {a,b} and {c,d} as H, with weights
w_a = w_c = 1 and w_b = w_d = 0. Let A = {a,b,c,d}. The free FK
bits are independent Bernoulli(t), and I_A = 1 precisely when
both edges are open, so g_A = t^2 > 0. However S_w^H = 2 in
every configuration: no component ever contains both sources.
Its covariance with I_A is zero.

The matching cost is also identically zero. When neither edge
is open the four odd masses are 1,1,0,0, which can be matched
as two (1,0) pairs. If one edge is open, only the other edge's
two endpoint clusters are odd, with masses 1,0. If both are open
there are no odd clusters. Dropping the zero-mass odd clusters
would therefore give a false positive lower cost on a
positive-probability configuration.

Second take H empty on vertices u,v with weights one, and let
J contain one edge between them. Then S_w^H = 2 is constant
under phi_J, while phi_J(u <-> v) = t > 0. A covariance of
S_w^H with I_{uv}^J is zero. A putative substitution of the H
matching cost 2 and the J correlation t in PM13 would give
the false lower bound 2t. The coupled graph, parity event and
full source-square target must be the same H. In particular
PM13 cannot be inserted without further proof into a block
restoration telescope on a larger current graph J with target
S_w^H. These two checks are exact hand calculations, not
program output or counterexamples to the critical model.

## 5. The original infinite critical state and summable sources

Now take E to be the nearest-neighbor edges of Z^3 at the actual
beta_c, with its original critical free state. Fix finite K.
The statements above pass to the corresponding actual free
H-deleted state, not to a substituted temperature or boundary law.

Here are the limits explicitly. First take a finite source
support and the finitely many endpoints of K. Exhaust E by
free boxes containing these vertices and K, with exterior
edges closed. The free FK laws, and separately their fixed
K-deleted laws, admit increasing couplings under edge addition.
A connection in the limiting configuration has a finite path
witness. Consequently the partition of any fixed finite vertex
set stabilizes almost surely in these increasing couplings.
This applies to all I_A, S_w^H and matching costs used above.
They are bounded for the fixed source. Thus their expectations
and covariances converge by bounded convergence.

There are only finitely many subsets B of the fixed K. The
finite sums D_K,Z_K and q_K converge, with Z_K >= 1. The
insertion identity PM4 and mixture PM6 therefore pass first for
cylinder observables by the same finite-sum argument, then for
bounded measurable observables by equality of probability laws.
For psi_K S_w^H, the original full
FK configuration and its H restriction can be coupled along
the same free-box exhaustion; restricted connections also have
finite witnesses. This identifies the limiting response in
PM8 with the original outside marginal. No absence of infinite
FK clusters is required for these arguments.

The finite vacuum laws also have a canonical local limit. For
each fixed finite K, PM7 gives their limiting pattern
probabilities q_K, since all finite sums and correlations on
its right have just been shown to converge. For K subset K',
the finite pattern probabilities obey the usual marginal
consistency; the finite sum over extensions preserves it in
the limit. They therefore define a probability on all edge
bits, denoted again by P_E^empty. This is the original free
vacuum HT local limit. At each lattice vertex, the incident
edge set is finite, so the vacuum parity condition passes as
well. No assertion about completion or finiteness of its
individual components is needed for PM17.

Next let w >= 0 be summable on Z^3. Every cluster, including
an infinite one if present, has mass at most W. For a finite
A there are still only finitely many A-odd clusters. Truncating
w to increasing finite supports gives increasing masses for
each fixed cluster. The minimum in PM10 is over finitely many
matchings; it converges to the minimum of the limiting products.
All matching costs and source squares are bounded by W^2.
This W is a fixed-source bound, not a uniform scaling estimate.
Bounded convergence proves PM13--PM20 for the summable w.

The diagonal source terms are constant under merging and cancel
from each response. Repeated endpoint labels of B cancel before
its odd clusters are formed. Source vertices may equal each
other, lie in A, have zero weight, or occupy an isolated
component; the same formulas cover all these cases.

## 6. Unchanged original histories, far sources, and the remaining mass

Assume now w is not identically zero, so V_E(w) > 0. Use
exactly the original source/history law of SP3 and MH2:

\[
 \nu_w(\xi,\eta,h)=
 \frac{w_\xi w_\eta G_E(\xi,\eta)}{V_E(w)}
       \pi_{\xi\to\eta}(h).
 \tag{PM21}
\]

The directed-neighbor order and the complete first-pair history
are unchanged. K_h contains every query, including zero queries.
For equal endpoints use the single empty history with K_h and
V_h empty. For unequal endpoints V_h includes the root and the
terminal vertex. The original critical HC completion premise
used in SP makes these pair laws proper and K_h finite almost
surely. No new tail or size-moment assertion is made here.

Draw an auxiliary eta^0 with the original vacuum law independently
of the entire source/history draw. Given h, take a fresh
omega_h with law phi_{E\K_h}, independently of eta^0. Applying
PM17 separately at each finite history and then averaging gives

\[
 \boxed{\quad
 \mathbf E_{\nu_w}\mathcal M_{K_h}(w)
 =\mathbf E_{\nu_w}\mathbf E_{\eta^0}\mathbf E_{\omega_h}
      \mathfrak m_{\partial(\eta^0\cap K_h)}(\omega_h;w)
 \le \mathbf E_{\nu_w}R_{K_h}(w)\le V_E(w).
 \quad}
 \tag{PM22}
\]

For the diagonal empty history the integrand is zero. The
expectations in PM22 have their actual laws; eta^0 is not the
source-pair configuration that generated h, and omega_h is
not a clipped original FK configuration. Nonnegativity and
PM16 prove integrability automatically, even if E_nu |K_h|
or an exponential moment of |K_h| is infinite.

More generally, fix any h-dependent nonnegative weights z_h
with 0 <= z_h(x) <= w_x. The original nu_w is kept in place.
For fixed K the kernel

\[
 \rho_K(x,y)=\psi_K1_{\{x\leftrightarrow_Hy\}}-G_H(x,y)\ge0
 \tag{PM23}
\]

is nonnegative by PM4 and association. Thus R_K(z) <= R_K(w),
and the same genuine experiment satisfies

\[
 0\le\mathbf E_{\nu_w}\mathcal M_{K_h}(z_h)
 \le\mathbf E_{\nu_w}R_{K_h}(z_h)
 \le\mathbf E_{\nu_w}R_{K_h}(w)\le V_E(w).
 \tag{PM24}
\]

In particular, take the original Gaussian g_N(x)=exp(-|x|^2/N^2),
A_N^2 = mu_E[(sum_x g_N(x) sigma_x)^2], and w_N=g_N/A_N.
For every real N > 0 these are summable weights with V_E(w_N)=1.
For any specified radius r_N >= 0, set

\[
 z_{h,N}(x)=w_N(x)1_{\{x\notin V_h+B_{r_N}\}},\qquad
 \mathbf E_{\nu_{w_N}}\mathcal M_{K_h}(z_{h,N})
 \le\mathbf E_{\nu_{w_N}}R_{K_h}(z_{h,N})\le1.
 \tag{PM25}
\]

Here B_r is the lattice l1 ball of radius r, including its
boundary. This is the actual far-source response left by MB;
neither the history weights nor their source normalization
are replaced when z_h is used. PM25 asserts no positive lower
limit for its left side. Such a limit, if established, would
pay a corresponding genuine far-response mass. It has not
been established in this manuscript, nor have the fixed-power
normalization, limiting field, or conformal conclusions of the
original problem.

## 7. Inputs, authorship and review boundary

The exact positive density and response definition are read in
[FH/B34](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/full-fk-cluster-response-batch-34.md), and its complete
[independent review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-full-fk-cluster-response-batch-34.md)
has been received. The one-edge accounting and retained-path
comparison are prior results of
[BP/B33](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/retained-bypass-source-mass-batch-33.md).
The unchanged far-source target is from
[MB/B32](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/mesoscopic-history-buffer-batch-32.md).
SP3 supplies the actual history convention and the already
paid HC completion scope; MH supplies the same full density
and distinguishes the original marginal from a fresh deletion.
Their immutable pins, operative reading and old/current review
identity limitations are recorded in the
[formation file](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-parity-cluster-matching-batch-36.md).

The parity-conditioned coupling, complete minimum-matching
inequality, actual vacuum-label average, single-edge coefficient,
and the two restriction checks were independently formed by
/root/linear_response after freezing FH. Root selected the
research scope and requested the complete domain and review;
root supplied no proof step or mathematical repair. A parallel
history-domain result for B35 has convergent formation with
root and is not an input or an extra review vote here.

No mathematical program, simulation, enumeration or CAS was
used. The two finite checks above are hand proofs. Document
identity, link and control-byte checks use uv run only. The
author's self-reading is not a nonauthor review. Complete
independent review is pending; no positive macroscopic mass
or originality beyond the stated read domains is claimed.
