# Completed outside entropy and the interface of a finite deleted edge set

Unit **Ising 3.3.8**; batch **30**.
Sole mathematical author: **/root/remote_intake**.
Written 2026-10-12 UTC. This complete candidate is to receive a
complete nonauthor review; its formation record supplies the
actual freeze and subsequent review status.

## 0. Result and scope

Work in the original zero-field nearest-neighbor critical Ising
model on the whole lattice \(\mathbb Z^3\), with its free spin and
FK laws. For a finite deleted edge set \(K\), put
\[
 \mathcal B(K)=\{v:0<\deg_K(v)<6\},\qquad b(K)=|\mathcal B(K)|.
\]
These are the vertices incident to both a deleted edge and a
retained edge. The symbol is an interface vertex set, not the
different cavity geometry quantity called \(B_K\) in AG/BH.

Let \(\psi_K\) be the marginal of the original fresh FK law on
\(F=E\setminus K\), and let \(\phi_K\) be the genuinely K-deleted
free FK law on those coordinates, with all vertices retained.
Their completed outside entropy obeys
\[
 \boxed{\quad
 c_- b(K)\ \le\ d_\infty(K):=D(\psi_K\Vert\phi_K)
 \ \le\ \min\{|K|\log(1+t),\,c_+b(K)\}<\infty .
 \quad}                                                   \tag{IE1}
\]
The constants depend only on the fixed coupling:
\[
 \begin{split}
 t&=\tanh\beta_c,\qquad p=1-e^{-2\beta_c}=\frac{2t}{1+t},\\
 \delta&=\frac{t^4(1-t)}{1+t}(1-p)^{16},\qquad
 \kappa=2\delta^2,\qquad c_-=\frac{\kappa}{180},\\
 q_\beta&=\frac1{1+e^{12\beta_c}},\qquad
 c_+=\log(1/q_\beta)=\log(1+e^{12\beta_c}).
 \end{split}                                             \tag{IE2}
\]
For empty K all quantities in IE1 are zero.

In particular the completed joint entropy under the unchanged
original Gaussian source/history law satisfies, with extended
values allowed,
\[
 c_-E_{\nu_N}b(K_h)
 \ \le\ \mathcal D_N^\infty
 \ \le\ c_+E_{\nu_N}b(K_h),\qquad
 \mathcal D_N^\infty<\infty
 \ \Longleftrightarrow\ E_{\nu_N}b(K_h)<\infty .             \tag{IE3}
\]
This is a reduction to an actual interface moment, not a proof
that this moment is finite or uniformly bounded.

There is also one deterministic, h-preplanned fair observer,
independent of N and the requested horizon, whose prefix entropy
satisfies
\[
 c_- E_{\nu_N}\min\{m,b(K_h)\}
 \ \le\ \overline H_{N,m}^{\rm interface}
 \ \le\ \sup_{\mathcal O}\overline H_{N,m}^{\mathcal O}
 \ \le\ c_+E_{\nu_N}\min\{m,b(K_h)\}.                       \tag{IE4}
\]
Here the supremum is over common predictable outside observers
with the original seed and complete labelled record retained;
the upper bound does not require fairness. The same interface
observer works for all real \(N\ge4\) and all integers \(m\ge0\).
This characterizes the size of the largest permitted prefix
entropy, up to model constants. It does not say that every
observer has comparable prefix entropy: LE constructs fair
observers with much smaller early entropy.

The new ingredients are the interface-spin channel bound, the
extension of NG's local plaquette argument to any retained edge
of a mixed plaquette, and a bounded-degree packing. The optional
isoperimetric consequence is
\[
             d_\infty(K)\ge
          \frac{c_-}{3^{2/3}}\,|K|^{2/3}.                 \tag{IE5}
\]
No actual-history moment, response-capture estimate, or positive
macroscopic response is assumed or obtained. The original
non-Gaussian conformal field-limit problem remains **OPEN**.

## 1. Original laws and the meaning of an observation

Throughout the proof write \(\beta=\beta_c\). Let
\(G_c(y-x)=\mu^f_{\beta_c}(\sigma_x\sigma_y)\), and retain the
full Gaussian and its actual variance normalization:
\[
 g_N(x)=e^{-|x|_2^2/N^2},\qquad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_c(y-x),\qquad w_N=g_N/A_N.
                                                               \tag{IE6}
\]
These sums are finite at every fixed real \(N\ge4\), since
\(0\le G_c\le1\) and the Gaussian is summable; the diagonal makes
\(A_N>0\). No power-law replacement of \(A_N\) is made.

For an ordered pair \((x,y)\), run the already fixed original
source-parity exploration, including its actual neighbor order
and every zero query. The credited HC completion statement,
adopted in the completely reviewed NG/LE sources, gives a
countable terminal probability partition \(\pi_{x,y}(h)\), with
finite \(K_h\) almost surely and the diagonal empty history.
The original prior is
\[
 \nu_N(x,y,h)=
  \frac{g_N(x)g_N(y)G_c(y-x)}{A_N^2}\,\pi_{x,y}(h).         \tag{IE7}
\]
Nothing below resamples this history under deletion, changes its
neighbor order, or conditions it on a favorable event. In fact
the fixed-K arguments hold for every finite K, so all genuine
branches and all zero-query edges are covered without a
geometric hypothesis on the actual history.

After fixing h and the independent original seed \(\theta\),
the upper fresh outside law is \(\psi_{K_h}\), the lower one is
\(\phi_{K_h}\), and a common predictable observer uses the same
rule in these two laws. Labels and the first m fresh outside bits
form the prefix. Denote their conditional relative entropy by
\(H^{\mathcal O}_{h,\theta,m}\), in the upper-to-lower direction,
and average it under exactly \(\nu_N\otimes\rho\).

Fresh FK bits on K are never part of this outside experiment.
The parity bits already in h are a separate common prior.
Comparing a fresh upper K bit against a lower bit forced closed,
hiding h or the seed, discarding edge labels, or changing the
observer between laws would define different experiments.

## 2. Integrating the fully deleted interior: the common channel

For finite K define
\[
 \mathcal A(K)=\{v:\deg_K(v)>0\},\qquad
 \mathcal I(K)=\{v:\deg_K(v)=6\},\qquad
 \mathcal A(K)=\mathcal I(K)\sqcup\mathcal B(K).            \tag{IE8}
\]
Every vertex of \(\mathcal I(K)\) has no incident F edge. All
endpoints of K lie in the finite set \(\mathcal A(K)\).

First take a finite free box \(\Lambda\) containing
\(\mathcal A(K)\) and all its incident edges. In the K-deleted
spin model the spins in \(\mathcal I(K)\) are independent fair
signs and are independent of every other spin and outside FK
bit. Write \(O=\Lambda\setminus\mathcal I(K)\).
Summing those interior spins after restoring K gives the
positive finite function
\[
 W_K(\eta)=2^{-|\mathcal I(K)|}
       \sum_{\tau\in\{-1,1\}^{\mathcal I(K)}}
          \exp\!\left(\beta\sum_{\{u,v\}\in K}
                           s_us_v\right),
 \quad
 s|_{\mathcal I(K)}=\tau,\quad s|_{\mathcal B(K)}=\eta .
                                                               \tag{IE9}
\]
Edges of K with both endpoints in the interface are included.
For empty interior the sum has one term; for empty K,
\(W_K=1\) on the one empty boundary assignment.

Let \(Q_\Lambda\) be the lower joint law of
\((\sigma_O,\omega_{F\cap E_\Lambda})\), and let \(P_\Lambda\)
be the upper joint marginal on the same variables. The Ising
weight factors into the F interactions and the K interactions.
After summing the interior spins, the Edwards--Sokal kernel on
F is identical in the two models. Therefore
\[
 \frac{dP_\Lambda}{dQ_\Lambda}
      =\frac{W_K(\sigma_{\mathcal B})}
             {E_{Q_\Lambda}W_K(\sigma_{\mathcal B})}.       \tag{IE10}
\]
This identity includes all outside FK bits, not just a
conditional spin expectation.

In particular, conditional on any fixed complete assignment
\(\sigma_{\mathcal B}=\eta\), the joint law of the remaining
outside spins and outside FK bits is the same in P and Q.
For its FK marginal denote this common probability channel by
\(\mathscr K_{\Lambda,K}(d\omega_F\mid\eta)\). If \(P_{\mathcal B}\)
and \(Q_{\mathcal B}\) are the boundary-spin marginals, then
\[
 P_\Lambda^{\,F}=P_{\mathcal B}\mathscr K_{\Lambda,K},
 \qquad Q_\Lambda^{\,F}=Q_{\mathcal B}\mathscr K_{\Lambda,K}.
                                                               \tag{IE11}
\]
Their boundary priors differ. This common conditional channel
does not assert equality of the two posterior boundary laws,
or of optimal posterior energies after an outside prefix.
There is no cross-law comparison with a free constant one.

### 2.1 The full boundary assignment has a paid lower probability

In the lower finite spin model, after conditioning every spin
except \(\sigma_v\), the local field has absolute value at most
\(6\beta\). Thus either prescribed sign has conditional
probability at least \(q_\beta\) from IE2. This remains a lower
bound after averaging any of the unconditioned spins.
Enumerate the b interface vertices and prescribe their signs
one at a time. Every previous prescribed event has positive
probability by induction. Multiplication gives
\[
          Q_{\mathcal B}(\eta)\ge q_\beta^{\,b}
           \quad\hbox{for every }\eta\in\{-1,1\}^{\mathcal B}.
                                                               \tag{IE12}
\]
All degrees in the lower graph are at most six. No independence
of interface spins is used.

Relative entropy contracts under a common channel. Alternatively,
apply the chain rule to the joint law of boundary spins and
outside FK bits in IE11; its conditional-channel contribution
is zero. Hence
\[
 \begin{split}
 D(P_\Lambda^{\,F}\Vert Q_\Lambda^{\,F})
  &\le D(P_{\mathcal B}\Vert Q_{\mathcal B})\\
  &=\sum_\eta P_{\mathcal B}(\eta)\log P_{\mathcal B}(\eta)
       -\sum_\eta P_{\mathcal B}(\eta)\log Q_{\mathcal B}(\eta)\\
  &\le b\log(1/q_\beta)=c_+b .
 \end{split}                                             \tag{IE13}
\]
The first sum is nonpositive. The exponentially small
probability in IE12 is used inside this logarithm at fixed K;
no random exponential cost is silently averaged away.

### 2.2 Passage to the entire infinite outside law

The function \(W_K\) is bounded, positive, and depends on finitely
many spins, for this fixed K. Finite free spin limits in IE10
therefore preserve the tilted identity on every finite outside
spin cylinder. The common Edwards--Sokal kernel preserves it
on every finite outside FK cylinder. IE12 also passes to the
finite boundary marginal. Those cylinder identities determine
the countable infinite outside product law.

Let \(P_{\mathcal B},Q_{\mathcal B}\) now denote the infinite
boundary marginals and put
\[
 \ell_K(\eta)=\frac{P_{\mathcal B}(\eta)}{Q_{\mathcal B}(\eta)}
       =\frac{W_K(\eta)}{E_{Q_{\mathcal B}}W_K},\qquad
 r_K(\omega_F)=E_{\mathrm{lower\,ES}}
                          [\ell_K(\sigma_{\mathcal B})\mid\omega_F].
                                                               \tag{IE14}
\]
All the boundary atoms are positive. Thus
\[
 0<\min_\eta\ell_K(\eta)\le r_K
       \le\max_\eta\ell_K(\eta)\le q_\beta^{-b},
 \qquad \frac{d\psi_K}{d\phi_K}=r_K .                     \tag{IE15}
\]
The lower bound can depend on K and is only used at fixed K.
The common boundary channel and IE13 now give
\[
                      0\le d_\infty(K)\le c_+b(K).       \tag{IE16}
\]
This proves a statement on the full outside sigma-field,
rather than just a limit along an unverified family of local
entropies. The independent older upper bound
\(d_\infty(K)\le |K|\log(1+t)\) is LE24, with its complete
finite-product Edwards--Sokal proof in LE22--LE24. Keeping both
proved bounds yields the upper half of IE1.

## 3. A mixed plaquette pays a uniform one-query entropy

Here we extend the completely proved local argument NG9--NG15.
Its target edge may be **any** retained edge of the plaquette,
including an edge adjacent to the deleted edge.

Take a unit plaquette P, distinct edges \(g,f\) of P with
\(g\in K\), \(f\notin K\), and a compatible outside prefix
that has not queried any edge incident to a corner of P.
The rest of K is arbitrary. Work first in a finite free box
containing K and all the stars of P. Write \(s_f,r_f\) for the
upper and genuinely K-deleted conditional probabilities that
f is open. Introduce only for this comparison the intermediate
law \(Q^g\) with g alone deleted, at the identical fixed prefix.
FK monotonicity after this common conditioning gives
\[
                        r_f\le r_f^g\le s_f .            \tag{IE17}
\]
Indeed fixed closed prefix edges are removed, fixed open ones
are contracted, and the remaining couplings are ordered.
The prefix contains no K edge. The intermediate law is not
the law of a resampled history or an actual observation.

Put \(X=\omega_f\) and let I indicate connection of the two
endpoints of g in the g-deleted configuration. Summing the
restored g bit gives, after cancellation of a common factor,
the density and difference
\[
 \frac{1+tI}{1+tE_{Q^g}I},\qquad
 s_f-r_f^g=
       \frac{t\,\operatorname{Cov}_{Q^g}(X,I)}
                    {1+tE_{Q^g}I}.                     \tag{IE18}
\]
For verification, the unnormalized factor is 1 when the
endpoints already connect and \(1-p+p/2=1/(1+t)\) otherwise.
Conditioning the common prefix simply renormalizes this
same density.

Expose every edge except the three internal edges of
\(P\setminus\{g\}\), and denote the resulting sigma-field by
\(\mathscr G\). It includes the fixed prefix. Then
\[
 \operatorname{Cov}_{Q^g}(X,I)
  =E_{Q^g}\operatorname{Cov}_{Q^g}(X,I\mid\mathscr G)
   +\operatorname{Cov}_{Q^g}
       \big(E[X\mid\mathscr G],E[I\mid\mathscr G]\big).    \tag{IE19}
\]
Both terms are nonnegative. Conditional on the exposed edges,
the three internal bits have an FK law with the induced boundary
partition. Their increasing events X and I are positively
associated. For the second term, adding exposed open edges
coarsens that partition and stochastically increases the
internal FK law. X is increasing, and I is also pointwise
increasing when exposed edges are added. Both conditional
expectations are therefore increasing functions of the
unfixed exposed bits. Their marginal, at the same fixed
prefix, is positively associated. This pays the second
covariance rather than omitting it.

There are exactly sixteen distinct outgoing edges at the
four plaquette corners. None belongs to the prefix, and all
are present in \(Q^g\), including any in \(K\setminus\{g\}\).
For the event D that all sixteen are closed, single-edge
finite energy gives \(Q^g(D)\ge(1-p)^{16}\). This follows
sequentially: an FK edge has conditional open probability
p if its endpoints already connect and t otherwise, so it
has conditional closed probability at least \(1-p\).

On D the corners are isolated from the free box and the
remaining three internal edges form a free path. Its bits
are independent Bernoulli(t), and I is their product.
For **each** of the three possible choices of f, not only
the edge opposite g,
\[
 \operatorname{Cov}_{Q^g}(X,I\mid\mathscr G)
       =t^3-t\cdot t^3=t^3(1-t)\quad\hbox{on D}.
\]
On all other exposed outcomes this conditional covariance
is nonnegative. Thus IE17--IE19 give
\[
             s_f-r_f\ge
      \frac{t^4(1-t)}{1+t}(1-p)^{16}=\delta .             \tag{IE20}
\]
The actual experiment was not conditioned on D; its
probability has been paid inside the covariance.

For fixed \(r\in(0,1)\), binary relative entropy as a function
of its first argument has zero value and derivative at r
and second derivative \(1/[u(1-u)]\ge4\). Consequently
\[
                  \operatorname{kl}(s_f\Vert r_f)
                          \ge2(s_f-r_f)^2\ge\kappa .      \tag{IE21}
\]
This holds at every compatible remote prefix, uniformly in K,
the box, and the location or orientation of P.

## 4. Packing the interface into protected queries

Call a plaquette mixed when it contains at least one K edge
and at least one F edge. Let \(\mathcal M(K)\) be their finite
set and \(M(K)\) its cardinality. Each lattice edge belongs
to four unit plaquettes, so \(M(K)\le4|K|\).

Every vertex of \(\mathcal B(K)\) is a corner of a mixed
plaquette. To check this without an orientation assumption,
choose an incident K edge and an incident F edge. If they
are perpendicular, they form a mixed plaquette at that vertex.
If they are collinear, choose a third incident edge perpendicular
to that line. If the third edge is in K, pair it with the F
edge; if it is in F, pair it with the K edge. In either case
a perpendicular mixed pair gives the required unit plaquette.
A plaquette has only four corners. Therefore
\[
                         b(K)\le4M(K).                  \tag{IE22}
\]
This includes K empty. No connectedness, self-avoidance,
source separation, or restriction on zero queries is used.

A vertex belongs to twelve unit plaquettes: choose one of
three coordinate planes and one of four sign choices.
In the graph on \(\mathcal M(K)\) joining two plaquettes
when they share a vertex, each plaquette has degree at most
\(4(12-1)=44\). A deterministic greedy selection, removing
each chosen plaquette and all its neighbors, produces
pairwise vertex-disjoint plaquettes
\(P_1,\ldots,P_L\), where
\[
             L\ge M(K)/45\ge b(K)/180 .                 \tag{IE23}
\]
For empty \(\mathcal M(K)\), put L=0. Each greedy step removes
at most 45 candidates, which proves the estimate for every
finite set, including all integer and small-set cases.

Fix once and for all countable edge and plaquette orders by
maximum endpoint norm with lexicographic ties. Use that
plaquette order in the greedy selection. In each selected
\(P_i\), choose the first K edge \(g_i\) and first F edge
\(f_i\) in the fixed edge order. Query \(f_1,\ldots,f_L\)
first. Then scan the fixed enumeration of all F edges,
skipping the finitely many already queried.

This is one infinite deterministic function of K, hence of
the actual terminal h. It does not depend on N, m, the seed
or fresh outcomes. The whole original seed law may therefore
be retained unchanged while the rule ignores it. The initial
segment is finite and the final enumeration is exhaustive,
so the rule is fair on every configuration. A null nonterminal
history can be assigned any fair enumeration without changing
either original experiment.

The f edges are distinct. At the query of \(f_i\), every
previous queried edge has both endpoints in a plaquette
vertex-disjoint from \(P_i\). It is therefore not incident
to a corner of \(P_i\). This is exactly the prefix protection
needed in Section 3, even when outgoing edges of two
plaquettes meet elsewhere. Consequently every one of the
first L conditional KL increments is at least \(\kappa\).

For an ordinary common prefix, single-edge finite energy and
FK comparison also give \(t\le r_j\le s_j\le p\).
The open-probability ratio is at most \(p/t=2-p\le2\), and
the closed-probability ratio is at most one. The conditional
binary KL is thus at most \(\log2\).
The chain rule, with its expectation under the actual upper
prefix law, gives in finite boxes
\[
 H_{K,m}^{\rm interface}\ge\kappa\min\{m,L\}
       \ge c_-\min\{m,b(K)\},\qquad
           0\le H_{K,m}^{\mathcal O}\le m\log2 .          \tag{IE24}
\]
For the second lower inequality, \(L\ge b/180\) implies
\(\min(m,L)\ge\min(m,b)/180\), by separating \(b\le m\)
and \(b>m\). All later KL increments are nonnegative.

Fix K and m before passing to infinite free boxes. The
selected first m labels and relevant plaquette stars form
a finite set. Under either model each compatible depth-m
bit cylinder has probability at least
\(\min\{t,1-p\}^{m}>0\). The two finite transcript
distributions converge, and their relative entropies
converge by continuity on these positive probabilities.
Thus IE24 holds for the genuine infinite laws. K is fixed
for this comparison; it need not be resampled as a terminal
history of each finite comparison box.

For the general predictable upper bound, fix the seed as
well. There are finitely many possible bit prefixes before
a finite horizon and hence finitely many corresponding
labels. The same finite-box argument pays its one-bit
bound. Independently, data processing of the full outside
law in IE15 pays \(H^{\mathcal O}_{h,\theta,m}\le d_\infty(K_h)\).
Combining all bounds gives, for every common observer,
\[
 0\le H^{\mathcal O}_{h,\theta,m}
 \le\min\{m\log2,\ |K_h|\log(1+t),\ c_+b(K_h)\}.           \tag{IE25}
\]
No fairness is needed for this upper bound.

## 5. Completion, the original average, and the interface tail

### 5.1 Complete labelled observations recover the full entropy

For clarity, retain the exact sigma-field condition proved in
LE25--LE31. At fixed finite h and seed, let \(\mathscr F_m\)
be the common labelled-prefix sigma-field on the lower outside
product space. The conditional density and prefix entropy are
\[
 r_{K,m}=E_{\phi_K}[r_K\mid\mathscr F_m],\qquad
 H_{h,\theta,m}=E_{\phi_K}[r_{K,m}\log r_{K,m}].            \tag{IE26}
\]
Conditional Jensen makes these entropies nondecreasing.
The fixed-K upper and positive lower bounds in IE15 hold
also for \(r_{K,m}\).

If the complete labelled transcript and retained seed generate
all outside coordinates up to the two laws' null sets, bounded
functions measurable in the increasing union of prefix
sigma-fields are dense in the full \(L^1\) space. Approximate
\(r_K\) by such a bounded function f. At all later prefixes,
conditional expectation contracts the approximation error:
\[
 \limsup_m\|r_{K,m}-r_K\|_1\le2\|f-r_K\|_1.
\]
Sending this error to zero gives \(L^1\) convergence.
On the fixed compact positive interval containing the
densities, \(u\log u\) is Lipschitz. Hence
\[
                  H_{h,\theta,m}\uparrow d_\infty(K_h).
                                                               \tag{IE27}
\]
The approximation uses only a fixed history; its density
constants are not averaged.

Any common predictable rule fair on each outside edge under
both laws has the required completeness when h, the complete
seed and labels are kept: each edge bit is recovered at its
finite query time; predictability gives the reverse
measurability. The fixed-K laws are equivalent by IE15.
The interface rule is fair on every configuration, so it
needs no exceptional-set choice. Taking its limit in IE24
proves the lower half of IE1.

The equality IE27 is not asserted for a smaller record that
hides h, seeds or labels, for unequal rules in the two models,
or for an incomplete observation. Those are different
sigma-fields to which only data processing need apply.

### 5.2 Original averaging, with no interface moment assumption

On the common space of \((h,\theta,\omega_{F(h)})\), put
\[
 \mathbb P_N=\nu_N(dh)\rho(d\theta)\psi_{K_h}(d\omega_F),
 \qquad
 \mathbb Q_N=\nu_N(dh)\rho(d\theta)\phi_{K_h}(d\omega_F).
                                                               \tag{IE28}
\]
The histories are a countable family of finite records.
Equivalently, fill K coordinates with a common placeholder;
h identifies which coordinates are outside. The joint
density is \(r_{K_h}\). Since \(r\log r\ge-1/e\), its negative
part is integrable under the lower probability measure and
conditional integration is valid even with infinite positive
part. Thus
\[
 \mathcal D_N^\infty=D(\mathbb P_N\Vert\mathbb Q_N)
       =E_{\nu_N}d_\infty(K_h)\in[0,\infty].              \tag{IE29}
\]
Nonnegative monotone convergence in IE27 gives the same
completed entropy for every complete-record fair observer.
N is fixed in this completion limit; no N/m interchange
has been made.

Integrating IE1 now proves IE3 with extended values. In
particular this is an exact finiteness criterion, not the
claim that either side is finite. One also retains
\[
 \mathcal D_N^\infty
       \le E_{\nu_N}\min\{|K_h|\log(1+t),\,c_+b(K_h)\}.
                                                               \tag{IE30}
\]
No expectation of \(|K_h|\), its exponential, or the
interface size has been discarded.

### 5.3 Prefix entropy is governed by a truncated interface mean

Define the always finite quantity
\[
             T_N(m)=E_{\nu_N}\min\{m,b(K_h)\}.
\]
Averaging IE24--IE25 under the unchanged original prior is
legitimate at every finite m because of the uniform
\(m\log2\) cap. Since \(c_+\ge\log2\),
\[
 \begin{split}
 c_-T_N(m)&\le\overline H_{N,m}^{\rm interface},\\
 \overline H_{N,m}^{\mathcal O}
  &\le E_{\nu_N}\min\{m\log2,\ |K_h|\log(1+t),\,c_+b(K_h)\}\\
  &\le c_+T_N(m) .
 \end{split}                                             \tag{IE31}
\]
This proves IE4, including its simultaneous N/m quantifier.
No optimization under a new history law has been introduced.

For this nonnegative integer interface size the exact tail
identities are
\[
 T_N(m)=\sum_{r=1}^{m}\nu_N(b(K_h)\ge r),\qquad
 E_{\nu_N}b(K_h)=\sum_{r=1}^{\infty}\nu_N(b(K_h)\ge r).
                                                               \tag{IE32}
\]
The infinite equality is monotone convergence and may be
infinite. IE32 names a concrete remaining cost for an actual
prefix or completed calculation.

For any family of the same finite-history priors, a
rule-uniform entropy bound \(o(m)\), uniform over that family,
holds if and only if its interface-size laws are uniformly
tight. Indeed IE31 reduces the assertion to
\(\sup_N T_N(m)/m\to0\). This implies
\(\sup_N\nu_N(b\ge m)\to0\), since
\(1_{\{b\ge m\}}\le\min\{1,b/m\}\). Conversely, for each fixed
integer R,
\[
       \sup_N T_N(m)/m
            \le R/m+\sup_N\nu_N(b>R).
\]
Uniform tightness followed by \(m\to\infty\) proves the reverse
direction. At each fixed N, b is finite almost surely, and
dominated convergence already gives \(T_N(m)/m\to0\),
without a finite mean.

For the original growing Gaussian family, NG independently
proves failure of a rule-uniform sublinear prefix estimate.
Together with IE31, that result identifies a corresponding
failure of uniform tightness of these interface laws. It
does not supply the actual fixed-N tail sum or its finiteness.
LE's chosen low-entropy observers remain fully compatible:
IE31 supplies an upper bound for every rule and a lower bound
for this particular interface rule, not a lower bound for
all rules.

## 6. Optional isoperimetry and a deterministic volume example

Let A be any finite nonempty subset of \(\mathbb Z^3\), and
write \(P_1,P_2,P_3\) for the cardinalities of its projections
on the three coordinate planes. The elementary projection
inequality
\[
                            |A|^2\le P_1P_2P_3           \tag{IE33}
\]
has a short proof. Let f(y,z), g(x,z), h(x,y) be the indicators
of those projections. Every point of A contributes one to
\(S=\sum_{x,y,z}f(y,z)g(x,z)h(x,y)\). For each x,y, apply
Cauchy--Schwarz to the z sum and then to the x,y sum:
\[
 \begin{split}
 |A|\le S
 &\le \sum_{x,y}h(x,y)
          \Big(\sum_z f(y,z)^2\Big)^{1/2}
          \Big(\sum_z g(x,z)^2\Big)^{1/2}\\
 &\le \Big(\sum_{x,y}h(x,y)^2\Big)^{1/2}
       \Big(\sum_{x,y}
          \big(\sum_z f(y,z)^2\big)
          \big(\sum_z g(x,z)^2\big)\Big)^{1/2}\\
 &=\sqrt{P_1P_2P_3}.
 \end{split}
\]
All sums are finite, so this proves IE33 without an external
isoperimetric theorem.

Each nonempty coordinate line through A has a first and a last
point and hence at least two edges from A to its complement.
Counting separately in the three coordinate directions and
using arithmetic-geometric mean and IE33 gives
\[
 |\partial_E A|\ge2(P_1+P_2+P_3)\ge6|A|^{2/3}.
\]
Each vertex in A touches at most six such edges. Therefore the
number of its internal boundary vertices is at least
\(|A|^{2/3}\).

Apply this with \(A=\mathcal A(K)\). Every internal boundary
vertex has an incident K edge, and its edge to outside A
cannot belong to K. It is thus in \(\mathcal B(K)\). Moreover
\(2|K|=\sum_{v\in A}\deg_K(v)\le6|A|\). Hence
\[
            b(K)\ge|\mathcal A(K)|^{2/3}
                    \ge(|K|/3)^{2/3},                 \tag{IE34}
\]
proving IE5. Empty K is handled separately by zero. In
particular finite completed original averaged entropy
requires \(E_{\nu_N}|K_h|^{2/3}<\infty\). No converse for
that fractional volume moment is asserted; IE3 concerns
the interface moment itself.

The distinction from volume is substantial already for
deterministic lattice sets. Let \(n=2R+1\), integer \(R\ge1\),
and let \(K_R\) contain every lattice edge with both endpoints
in the cube \([-R,R]^3\). Then
\[
 |K_R|=3(n-1)n^2,\qquad
 b(K_R)=n^3-(n-2)^3=6n^2-12n+8.                          \tag{IE35}
\]
The interior cube vertices have all six edges in K; exactly
the cube-boundary vertices are partial. IE1 gives completed
entropy bounded above and below by fixed positive multiples
of this area, of order \(|K_R|^{2/3}\), whereas
\(d_\infty(K_R)/|K_R|\to0\).
This is a finite-set geometry example in the whole lattice.
No claim is made that \(K_R\) is an atom of the original
fixed-order history rule or that it has any prescribed
probability under \(\nu_N\).

## 7. What has and has not been paid

The completed entropy cost can be replaced by a genuine
interface cost, with matching model-constant lower and upper
bounds. For finite prefixes the exact unpaid object is the
truncated original interface mean IE32; for completion it is
the full original interface tail sum. This is stronger than
the generic \(|K|\) bound while retaining that bound in each
minimum. It does not provide an upper estimate for these
actual Gaussian tail sums.

The interface rule only spends its protected queries on edges
of mixed plaquettes next to K. Its geometry is fixed from the
already known terminal history. The query index m counts fresh
outside FK bits. It does not count the preceding parity
exploration, a physical radius, geometric search work, or the
time to capture a prescribed share of source response.

The response still contains the lower conditional future
difference \(U_{j,1}-U_{j,0}\) as well as \(s_j-r_j\).
A positive local KL or a completed entropy lower bound does
not pay that difference. No positive limiting normalized
response, all-real pure-power normalization, unique full
field law, non-Gaussian limiting witness, all Schwartz
moments, OS/clustering axioms, smooth separated kernels,
or full finite-image Möbius/SCT covariance follows here.

All finite-K results were proved before original averaging.
No independent replacement history prior, posterior
cross-law norm equality, implicit K moment, or conditioning
on a favorable plaquette event enters the proof.
Both actual upper/lower laws and all original history
branches remain in their original positions.

## 8. Sources, actual read scope, and formation boundary

The actual complete original problem is
[input/problem.md](../input/problem.md), previously read in full.
The following frozen sources are adopted with equal status
according to their proved scope.

| Source | Used content | Author's actual reading |
|---|---|---|
| [NG24 main](native-gaussian-prefix-entropy-batch-24.md) and [complete review](../msg/review-native-gaussian-prefix-entropy-batch-24.md) | Original \(\nu_N\), finite terminal histories, exact plaquette restoration and both covariance signs, NG's separate Gaussian prefix obstruction | Author previously read complete final NG732 and review305. New direct ranges here: NG80--270 and NG270--450, followed by NG1--79, all complete. Their union covers NG1--450; no new full NG732 read is claimed. |
| [LE27 main](fair-low-prefix-entropy-batch-27.md) and [complete review](../msg/review-fair-low-prefix-entropy-batch-27.md) | Fixed-K outside density, old volume upper bound, complete labelled sigma-field and extended original entropy average; comparison with low-prefix rules | Author previously read complete final LE691. Fresh LE250--525 is complete. The author newly read the complete LE review466 at 1--240 and 241--466 and accepted it before this manuscript was formed. The reviewer's source reads are not inherited as author's reads. |
| [EP20 main](entropy-paid-early-response-batch-20.md) | Original upper-to-lower prefix definition and earlier volume bound through LE; response scope only | Complete EP519 previously read; no new EP main range in this batch. |
| [Problem](../input/problem.md) | Original full target and OPEN boundary | Complete 18 LF in the preceding reporting work; no fresh full read claimed here. |

NG's HC, source-parity, Edwards--Sokal and critical-free inputs
remain adopted with their existing precise boundaries.
The author's earlier actual scopes were HC55--425, EX1--300,
MH1--184 and 810--914, the full susceptibility202 note, and
arXiv:2404.05700v2 HTML0--158 of 696. There is no new full
peer manuscript, full primary paper, complete ADCS or DSS
proof read in this batch. The new fixed-K geometry and
interface-spin proofs require no new decay theorem. The
separate inference about the growing Gaussian family's
uniform tightness adopts NG's already reviewed result.

The interface-spin integration, mixed-plaquette extension,
packing, original truncated-tail comparison and optional
elementary isoperimetry were formed by /root/remote_intake.
Root received the concrete candidate, selected batch 30 and
requested complete verification of its stated scope. Root
provided no construction or proof step. The NG and LE local
and completion arguments are credited source dependencies,
not new independent review votes.

Mathematical programs, numerical experiments, symbolic
computations, formal-prover invocations and diagnostic reruns:
**0**. All arguments above are analytic. Python, when used,
runs only through uv run for document identities, LF/control
bytes and source/label bookkeeping. No old diagnostic is
reused as evidence. Only this unit's newly assigned manuscript
and formation record are written by this author; frozen
sources, peer units, shared files and README are not changed.
No forum, commit, ref, plugin-cache action or AGENTS2 read
is performed in this author task.

