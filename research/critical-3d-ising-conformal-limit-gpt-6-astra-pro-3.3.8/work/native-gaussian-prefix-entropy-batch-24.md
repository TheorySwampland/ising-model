# A legal original-history rule with linear prefix entropy in the critical Gaussian model

Unit **Ising 3.3.8**; batch **24**; author **/root/remote_intake**.
Written 2026-10-12. This is a complete candidate manuscript for independent
review. Its formation record records the actual freeze and review status.

## 0. Result and exact quantifier

Work in the original zero-field nearest-neighbor Ising model on
\(\mathbb Z^3\), at its fixed critical coupling \(\beta=\beta_c\), with
the critical free state and the corresponding ordinary free FK law.
Use the full Gaussian source, the original ordered source-pair/history
law \(\nu_N\), and a fresh ordinary FK configuration independent of
that history. The lower law always deletes the actual whole queried
set \(K_h\), including edges whose parity queries were zero.

There exists **one deterministic outside query rule, predetermined by
the terminal history \(h\), independent of \(N\) and the requested
prefix length \(m\), and followed by a fair completion**, for which
the actual upper-to-lower prefix entropy satisfies
\[
 \boxed{\quad
 \overline H_{N,m}
 \ge \kappa_\beta m\,
       \nu_N\bigl(|x-y|_\infty\ge4m\bigr)
 \ge \kappa_\beta m
       \left[1-\frac{C m^2}{\Gamma_N}\right]_+
 \ge \kappa_\beta m
       \left[1-\frac{C' m^2}{N^{4/3}}\right]_+ .
 \quad}
 \tag{NG1}
\]
This holds for every real \(N\ge4\) and integer \(m\ge1\). Here
\[
 \begin{split}
 t&=\tanh\beta,\qquad p=1-e^{-2\beta}=\frac{2t}{1+t},\\
 \delta_\beta
   &=\frac{t^4(1-t)}{1+t}(1-p)^{16},\qquad
 \kappa_\beta=2\delta_\beta^2>0,\\
 \Gamma_N&=\sum_{z\in\mathbb Z^3}
                    e^{-|z|_2^2/N^2}G_c(z).
 \end{split}
 \tag{NG2}
\]
The constants \(C,C'\) depend only on the specified model.
The last inequality uses an explicitly sourced finite-scale
susceptibility theorem; its derivation and exact input are restated
in Section 6. It is not inferred from the word critical.

Consequently, for every integer sequence \(m=m(N)\) with
\(m(N)\to\infty\) and \(m(N)=o(N^{2/3})\), this same rule obeys
\[
 \liminf_{N\to\infty}
       \frac{\overline H_{N,m(N)}}{m(N)}
       \ge\kappa_\beta>0.
 \tag{NG3}
\]
More generally \(m(N)^2=o(\Gamma_N)\) suffices. For every fixed \(m\)
one can first let \(N\to\infty\), with the corresponding lower
limit at least \(\kappa_\beta m\).

The result rules out a rule-uniform \(o(m)\) entropy conclusion
under the original critical Gaussian law over these scales.
It does **not** assert that every legal rule has large entropy,
that no useful low-entropy rule exists, or that the response itself
has this lower bound. In particular it is not a positive
macroscopic-response theorem. The physical scaling-limit problem
remains open.

## 1. The original objects, with no replacement history law

Write \(G_c(y-x)=\mu^f_{\beta_c}(\sigma_x\sigma_y)\), and set
\[
 \begin{split}
 g_N(x)&=e^{-|x|_2^2/N^2},\\
 A_N^2&=\sum_{x,y\in\mathbb Z^3}
                 g_N(x)g_N(y)G_c(y-x),\qquad
 w_N(x)=g_N(x)/A_N .
 \end{split}
 \tag{NG4}
\]
All sums converge for fixed \(N\), since \(0\le G_c\le1\) and
\(g_N\) is summable. Also \(A_N>0\). The spin sum with weights
\(w_N\) has variance \(V_N=1\).

For an ordered pair \((x,y)\), sample the original source parity
law with source boundary \(B=\{x\}\mathbin{\triangle}\{y\}\).
Run exactly the EX incident-edge exploration with its already
fixed neighbor order. Every queried edge enters \(K\); each
queried odd edge also enters \(k\). The active source follows an
odd edge, the residual source set is toggled at its two endpoints,
and the procedure stops when no residual source remains.
No ordering in this history procedure is changed in this note.

We use the precise history-completion statement HC16--HC19,
whose source and read range appear in Section 8: at criticality,
for each fixed source pair, the actual procedure terminates
almost surely, its terminal histories form a countable
probability partition, and
\[
 K_h\ \hbox{is finite},\qquad
 k_h\subset K_h,\qquad
 \partial k_h=\{x\}\mathbin{\triangle}\{y\}.
 \tag{NG5}
\]
For \(x=y\) the sole history is empty. For distinct sources this
statement follows in HC from finite occupied source-parity
components and the bound of six incident queries per visited
vertex. It does not require \(E|K_h|<\infty\), a tail rate, or
vertex self-avoidance. All zero queries and all genuine
excursions remain in \(K_h\).

Let \(\pi_{x,y}(h)\) denote those actual terminal probabilities.
The original normalized law used here is precisely
\[
 \nu_N(x,y,h)
  =\frac{g_N(x)g_N(y)G_c(y-x)}{A_N^2}\,
       \pi_{x,y}(h),\qquad
 \sum_h\pi_{x,y}(h)=1 .
 \tag{NG6}
\]
The diagonal terms are retained. This formula merely disintegrates
the original source/history law; it adds no conditioning or tilt.

After fixing \(h\), draw a fresh independent FK configuration
from the ordinary critical law \(\varphi\). For the same prescribed
outside observer let \(P_m^h\) be its first \(m\) labels and bits
under \(\varphi\), ignoring all \(K_h\) bits. Let \(Q_m^h\) be
the law of the identical observer in the genuinely \(K_h\)-deleted
FK model \(\varphi^{K_h}\), with every vertex retained. Define
\[
 H_{h,m}=D(P_m^h\Vert Q_m^h),\qquad
 \overline H_{N,m}=E_{\nu_N} H_{h,m}.
 \tag{NG7}
\]
These are EP's actual two prefix laws after the history and
selection seed have been fixed. The rule ignores the seed,
so the original independent seed law \(\rho\) can be retained
unchanged: averaging over it gives exactly NG7. A point-mass
seed is an equivalent representation of this deterministic rule,
not a required alteration of the original product experiment.

In a finite free box, and at any common outside prefix, write
\(s_j\) and \(r_j\) for the upper and lower probabilities that
the next outside bit is open. FK comparison and single-edge
finite energy give
\[
 t\le r_j\le s_j\le p<1,\qquad
 H_{h,m}=E_{\varphi}\sum_{j<m}\operatorname{kl}(s_j\Vert r_j).
 \tag{NG8}
\]
The same statements pass to the free infinite-volume limits
at fixed finite \(h,m\); Section 4 specifies that passage.
Labels of a predictable observer are included in both laws.
Our particular labels are fixed by \(h\) alone, so they have no
additional randomness after fixing \(h\).

For later integrability, NG8 also gives \(0\le H_{h,m}\le m\log2\).
Indeed \(s_j/r_j\le p/t=2-p\le2\), while
\((1-s_j)/(1-r_j)\le1\), and hence
\(\operatorname{kl}(s_j\Vert r_j)\le\log2\).
Thus the original history average in NG7 is finite at every
fixed \(N,m\), without any moment assumption on \(K_h\).

## 2. A uniform one-edge entropy gap beside a deleted plaquette edge

First work in a finite free nearest-neighbor box containing a unit
plaquette \(P\), every edge incident to its four corners, and an
arbitrary finite set \(K\). All present edges have the same fixed
coupling \(\beta>0\). Let \(g\) and \(f\) be opposite parallel
edges of \(P\), with
\[
                       g\in K,\qquad f\notin K.
\]
Suppose a compatible prefix has queried only edges outside \(K\)
and has not queried any edge incident to a corner of \(P\).
The prefix may be arbitrary elsewhere, including open edges.
Its two conditional laws have positive probability by finite
energy.

Let \(s_f\) be the conditional open probability of \(f\) in the
original model, and \(r_f\) its conditional probability after
all of \(K\) is deleted. Introduce, only for the comparison,
the law \(Q\) in which **just \(g\)** is deleted, conditioned
on exactly the same prefix. Denote its open probability by
\(r_f^g\). Decreasing the other \(K\)-couplings, while retaining
the fixed common prefix, gives
\[
                         r_f\le r_f^g\le s_f .
 \tag{NG9}
\]
The intermediate law is not used as a history law or as the
law of an actual observation.

### 2.1. Exact restoration density

In the \(g\)-deleted graph write \(X=\omega_f\), and let \(I\)
indicate that the two endpoints of \(g\) are connected without
using \(g\). Summing the FK weight over the missing bit gives
the following factor relative to the \(g\)-deleted weight:
it is \(1\) when \(I=1\), and
\(1-p+p/2=1-p/2=1/(1+t)\) when \(I=0\).
Thus, after normalizing and conditioning on the same prefix,
the marginal of the restored model on all edges other than
\(g\) has density
\[
 \frac{1+tI}{1+tE_Q I}
       \quad\hbox{with respect to }Q,\qquad
 s_f-r_f^g
       =\frac{t\,\operatorname{Cov}_Q(X,I)}
                     {1+tE_Q I}.
 \tag{NG10}
\]
The prefix does not contain \(g\), so conditioning simply
renormalizes this exact density. In particular no factor
depending exponentially on \(|K|\) is introduced.

### 2.2. The two nonnegative terms in the covariance decomposition

Let \(\mathcal B\) expose all edges except the three remaining
internal edges of \(P\); \(g\) is absent. The fixed prefix is
contained in \(\mathcal B\). Under \(Q\),
\[
 \begin{split}
 \operatorname{Cov}_Q(X,I)
  ={}&E_Q\big[\operatorname{Cov}_Q(X,I\mid\mathcal B)\big]\\
    &+\operatorname{Cov}_Q
       \big(E_Q[X\mid\mathcal B],E_Q[I\mid\mathcal B]\big).
 \end{split}
 \tag{NG11}
\]
Both summands are nonnegative. For the first, conditioning on
the outside edges gives an FK law on the three internal edges
with a boundary partition induced by the fixed outside
configuration. It is positively associated. Both \(X\) and
the remaining connectivity event \(I\) are increasing in its
internal bits.

For the second, the two conditional expectations are increasing
functions of the unfixed outside bits. Increasing those bits
can only coarsen the induced boundary partition, which
stochastically increases the conditional internal FK law.
The event \(X=1\) is increasing under that comparison. For \(I\),
the connection event itself also increases when outside edges
are added; combine this pointwise monotonicity with the
same conditional stochastic domination. These statements hold
when any other prefix bits have been fixed open or closed.
The conditional FK law after that fixed prefix is positively
associated, and so is its marginal on the remaining outside
bits. Its covariance of these two increasing functions is
therefore nonnegative.

This pays the sign of the second term in NG11. Merely observing
that the original unconditioned FK law is associated would
not by itself pay this conditional decomposition.

### 2.3. Sixteen outgoing edges and the strictly positive local term

Each of the four plaquette corners has six incident lattice
edges, two of them internal. There are therefore exactly
sixteen distinct outgoing edges. Let \(D\) be the event that
all sixteen are closed. None is in the prefix, by the
hypothesis of this lemma. All sixteen are present in \(Q\),
which has deleted only \(g\). Sequential single-edge finite
energy yields
\[
                 Q(D)\ge(1-p)^{16}.
 \tag{NG12}
\]
This remains true with any compatible outside prefix. Even
if an endpoint has already been wired to another vertex,
the conditional open probability is at most \(p\).

On \(D\), the four corners are isolated from the rest of the
box. Since the box is free and contains their entire stars,
there is no external imposed identification of these corners.
The remaining three internal edges are a free path, whose FK
bits are independent Bernoulli variables with parameter
\(t=p/(2-p)\). Calling its other two edges \(a,b\), we have
\[
 I=\omega_a\omega_f\omega_b,\qquad
 \operatorname{Cov}_Q(X,I\mid\mathcal B)
             =t^3(1-t)\quad\hbox{on }D .
 \tag{NG13}
\]
The first term in NG11 is nonnegative on every other
outside configuration, and its second term is nonnegative
as proved above. It follows that
\[
 \operatorname{Cov}_Q(X,I)
             \ge(1-p)^{16}t^3(1-t).
\]
Combining this with NG9--NG10 gives, for every such prefix,
\[
                         s_f-r_f\ge\delta_\beta .
 \tag{NG14}
\]
The probability of isolation has been paid in the original
intermediate covariance calculation. We have not conditioned
the actual upper or lower experiment on \(D\), nor retained
only a favorable set of its prefix outcomes.

Finally, for fixed \(r\in(0,1)\), the function
\(u\mapsto\operatorname{kl}(u\Vert r)\) vanishes with zero
derivative at \(u=r\) and has second derivative
\(1/[u(1-u)]\ge4\). Hence
\[
 \operatorname{kl}(s_f\Vert r_f)
       \ge2(s_f-r_f)^2
       \ge2\delta_\beta^2=\kappa_\beta .
 \tag{NG15}
\]
This proves the finite local lemma with a constant independent
of \(K\), the box, the source pair, and every compatible
remote prefix.

## 3. Protected plaquettes from every actual terminal history

Fix any finite terminal history satisfying NG5. Put
\(D_h=|x-y|_\infty\). If \(D_h=0\), choose no protected
plaquettes. Otherwise choose the smallest coordinate index
\(i\) for which \(|x_i-y_i|=D_h\), and set
\(a=\min(x_i,y_i)\), \(b=\max(x_i,y_i)\). Fix once and for
all a choice of transverse coordinate \(j\ne i\), for example
the smallest such index; use the remaining coordinate for
tie breaking.

For each integer \(q\) with \(a\le q\le b-1\), sum the
degree parity of the finite edge set \(k_h\) in the half-space
\(\{v:v_i\le q\}\). Internal edges contribute twice; crossing
edges contribute once. Exactly one of the two sources is in
the half-space. Consequently
\[
 \#\{e\in k_h:e\hbox{ crosses from }v_i=q
                      \hbox{ to }v_i=q+1\}
                 =1\pmod2 .
 \tag{NG16}
\]
This argument is finite because \(k_h\) is finite, even though
the half-space is infinite. Thus the set of \(K_h\)-edges
crossing this layer is finite and nonempty.

Parametrize those edges by their lower endpoint \(v\), with
\(v_i=q\). Among **all** such edges in \(K_h\), choose one
whose \(v_j\) is maximal; break a remaining tie by the third
coordinate. Call it \(g_q=\{v,v+e_i\}\). Its parallel neighbor
\[
                      f_q=\{v+e_j,v+e_i+e_j\}
 \tag{NG17}
\]
does not belong to \(K_h\): if it did, its lower endpoint
would have the strictly larger transverse coordinate \(v_j+1\).
Together \(g_q,f_q\) are opposite edges of a unit plaquette
\(P_q\).

It is essential that the maximum is taken over the full
queried set \(K_h\), including zero parity queries. A maximum
over odd edges alone would not establish \(f_q\notin K_h\).
The cut identity uses \(k_h\) only to certify that the full
crossing set is nonempty. No assumption about how far \(K_h\)
wanders transversely has been made.

Select the layers
\[
 q=a,a+4,a+8,\ldots\le b-1,\qquad
 L_h=\left\lceil\frac{D_h}{4}\right\rceil .
 \tag{NG18}
\]
For \(D_h=0\) put \(L_h=0\). The corners of \(P_q\) have
\(i\)-coordinates \(q\) or \(q+1\). Every edge incident to
these corners has endpoints with \(i\)-coordinates in
\([q-1,q+2]\). For a different selected layer \(q'\), the
edge \(f_{q'}\) has endpoint coordinates \(q',q'+1\), at
least four layers apart. Therefore no previously selected
edge \(f_{q'}\) is any internal or outgoing edge of \(P_q\).
In particular every earlier selected query avoids all twenty
edges incident to its four corners. This argument does not
need any bound on the transverse displacement of the chosen
plaquettes.

The promised rule is now fixed. Given \(h\), first query all
\(L_h\) edges \(f_q\) in increasing order of their selected
layers. Then follow a fixed countable enumeration of all
nearest-neighbor lattice edges, skipping \(K_h\) and edges
already queried. One can take the enumeration by increasing
maximum endpoint \(\ell^\infty\) norm and a fixed lexicographic
tie break. Every outside edge is eventually queried, because
the protected first segment is finite and the completion
enumerates all other edges. Thus the rule is fair.

The entire rule is determined by the actual terminal record,
including its ordered source pair and \(K_h\). It uses neither
unqueried parity bits nor fresh FK bits to choose its initial
segment; it does not depend on \(N\) or \(m\). In particular
it is a valid predictable rule for both prefix laws in NG7.
All branches and all zero queries of the original history
algorithm are covered through NG5 and the maximum over its
actual whole \(K_h\). For a null nonterminal record, an
arbitrary fair enumeration can be assigned without changing
the law.

At the \(r\)-th protected query, the deleted edge \(g_q\) is
in \(K_h\), its opposite edge \(f_q\) is outside \(K_h\), and
every prior queried edge avoids the current plaquette stars.
The local lemma therefore applies at **every** possible bit
prefix, with no averaging loss. The chain rule NG8 gives
\[
 H_{h,m}\ge
    \kappa_\beta\min(m,L_h)
 \ge \kappa_\beta m\,1_{\{D_h\ge4m\}} .
 \tag{NG19}
\]
After the protected segment, any additional entropy
increments remain nonnegative. The same bound also covers
the empty history and a zero-length prefix by its zero
right-hand side.

## 4. Infinite-volume passage and the actual history average

There are three distinct limits or averages; they are not
interchanged without their own justification.

First fix one actual finite \(h\) and an integer \(m\).
Its first \(m\) labels under the rule above are a finite list.
Take free boxes large enough to contain \(K_h\), this entire
list, and the stars of the plaquettes used among its first
\(\min(m,L_h)\) queries. The finite lemma and NG19 apply
in each such box. Both ordinary free FK measures and their
fixed finite-\(K_h\) deletions have free infinite-volume
limits. Every one of the finitely many bit cylinders at
depth at most \(m\) has probability at least
\(\min(t,1-p)^m>0\) under both finite laws.

Their joint prefix probabilities and conditional one-bit
probabilities consequently converge, and relative entropy
of these two finite transcript distributions converges by
continuity on positive probabilities. This passes NG8,
NG14--NG15 for the relevant steps, and NG19 to the genuine
infinite laws in NG7. No infinite connection event in
NG10 is passed through this limit: the uniform finite
one-bit inequality has already been proved before taking
it. A particular infinite terminal history need not be
resampled in the finite box for this comparison; at this
stage it specifies only the finite set \(K_h\) and the
fixed observer.

Second use the already constructed infinite-volume history
law, whose countable terminal probabilities sum to one by
HC. Average the pointwise infinite-volume NG19 directly
under NG6:
\[
 \overline H_{N,m}\ge
       \kappa_\beta m
       \sum_{x,y}
        \frac{g_N(x)g_N(y)G_c(y-x)}{A_N^2}
                1_{\{|x-y|_\infty\ge4m\}} .
 \tag{NG20}
\]
The sum over \(h\) for each pair is exactly one; it has not
been replaced by the probability of a favorable history.
The bound \(H_{h,m}\le m\log2\) also ensures the average is
well defined. No bound on \(E_{\nu_N}|K_h|\) and no
factor \(e^{c|K_h|}\) is used.

Finally, Sections 5--6 estimate the original pair marginal
as \(N\) increases. The finite \(h,m\) limiting argument
above precedes that estimate. Once NG20 is established for
every \(N,m\), it can be evaluated along a specified
integer sequence \(m(N)\); this is an application of
uniform inequalities, not an exchange of a history
limit with an unbounded stopping time.

## 5. Gaussian pair escape with the original normalizer

Define the exact discrete convolution
\[
 C_N(r)=\sum_{x\in\mathbb Z^3}g_N(x)g_N(x+r).
\]
Translation invariance gives
\[
 A_N^2=\sum_r C_N(r)G_c(r),\qquad
 \nu_N(|x-y|_\infty<R)
    =\frac{\sum_{|r|_\infty<R}C_N(r)G_c(r)}{A_N^2}.
 \tag{NG21}
\]
These are identities for the full Gaussian, not a source
truncation or a conditional pair law.

Cauchy--Schwarz gives \(C_N(r)\le C_N(0)\), and the
one-dimensional integral bound gives, for \(N\ge1\),
\[
 C_N(0)
  =\left(\sum_{n\in\mathbb Z}e^{-2n^2/N^2}\right)^3
  \le(1+N\sqrt{\pi/2})^3
  \le c_1N^3,\qquad c_1=(1+\sqrt{\pi/2})^3 .
 \tag{NG22}
\]
For the lower bound complete the square:
\[
 C_N(r)=e^{-|r|_2^2/(2N^2)}
          \sum_x e^{-2|x+r/2|_2^2/N^2}.
\]
For each coordinate, the interval
\(|x_i+r_i/2|\le N/2\) contains at least \(N-1\ge3N/4\)
integers when \(N\ge4\). Restricting the sum to their product
gives at least \((3N/4)^3\) terms, each at least \(e^{-3/2}\).
Since \(e^{-|r|_2^2/(2N^2)}\ge g_N(r)\), we obtain
\[
 C_N(r)\ge c_0N^3g_N(r),\qquad
 A_N^2\ge c_0N^3\Gamma_N,\qquad
 c_0=e^{-3/2}(3/4)^3.
 \tag{NG23}
\]
The estimate is uniform in every lattice \(r\), including
its parity and large translations.

Let \(\chi_R=\sum_{|z|_\infty\le R}G_c(z)\), for integer
\(R\ge1\). From NG21--NG23,
\[
 \nu_N(|x-y|_\infty<4m)
    \le\frac{c_1}{c_0}\frac{\chi_{4m}}{\Gamma_N}
    \le \frac{C m^2}{\Gamma_N}.
 \tag{NG24}
\]
The final inequality is the infrared/MMS susceptibility
upper bound justified below. The complement of this event
is exactly the event used in NG20. If the right-hand side
exceeds one, the resulting lower bound is simply replaced
by zero. This proves the first two inequalities of NG1,
retaining both the original ordered pair weights and
their exact normalization \(A_N^2\).

## 6. The sourced susceptibility input and the explicit scale range

This section restates the previously established repository
derivation of
\[
                  cR^{4/3}\le\chi_R\le CR^2
                       \qquad(R\in\mathbb N,\ R\ge1).
 \tag{NG25}
\]
The source is the complete 202-LF note identified in Section 8.
It treats the infinite-volume critical free correlation
summed over a box, as required here. It is not the susceptibility
of a finite box Gibbs measure. We claim no novelty for NG25.

For completeness, its specified primary inputs and the
short derivation are given next. Set \(q(k)=G_c(ke_1)\).
MMS and the infrared inequality for the original model give
\[
 q(|z|_1)\le G_c(z)\le q(|z|_\infty),\quad
 q(k+1)\le q(k),\quad
 q(k)\le C/(k+1).
 \tag{NG26}
\]
The critical specialization of Duminil-Copin--Panis,
Theorem 1.3 of the fixed v2 source, gives, for all sufficiently
large integers \(n\),
\[
 q(n)\ge
  \frac{c}{\chi_{4n}
               +n\sum_{k=0}^{4n}(k+2)q(k)} .
 \tag{NG27}
\]
The constant coupling factor is absorbed into \(c>0\).
The theorem applies at all these scales at criticality,
where its sharp length is infinite. The actual primary
read range includes that definition, theorem statement,
and its displayed proof; it does not include a complete
read of the entire paper.

Define
\[
 F_R=\sum_{k=0}^R(k+1)^2q(k),\qquad
 B_R=\sum_{k=0}^R(k+2)q(k).
\]
The number of points on either an \(\ell^1\) shell or an
\(\ell^\infty\) shell of radius \(k\) is comparable to
\((k+1)^2\). The lower MMS bound summed over the
\(\ell^1\) shells contained in the box, and the upper
MMS bound summed over its \(\ell^\infty\) shells, give
\[
                    cF_R\le\chi_R\le CF_R .
 \tag{NG28}
\]
The infrared bound immediately yields \(\chi_R\le CR^2\).
Monotonicity also gives \(R^3q(R)\le C\chi_R\).

For \(1\le r\le R\), split \(B_R\) at \(r\). The first
part is at most \(Cr\) by the infrared bound. In the
remaining part, \(k+2\le C(k+1)^2/r\), so
\[
                         B_R\le C(r+\chi_R/r).
\]
Taking \(r=\lceil\sqrt{\chi_R}\rceil\) when it is at most
\(R\) gives \(B_R\le C\sqrt{\chi_R}\). If this cutoff
exceeds \(R\), the direct bound \(B_R\le C(R+1)\)
gives the same result, adjusting constants for small
\(R\). Thus
\[
                         B_R\le C\sqrt{\chi_R}.
 \tag{NG29}
\]

Set \(X=\chi_{4n}\). Combine
\(q(n)\le CX/n^3\), NG27, and NG29 to obtain
\[
                n^3\le C(X^2+nX^{3/2}).
\]
Since \(X\le Cn^2\), its term \(X^2\) is at most a
constant times \(nX^{3/2}\). Therefore
\(X\ge cn^{4/3}\). Taking \(n=\lfloor R/4\rfloor\),
using monotonicity, and adjusting the positive constant
for finitely many small \(R\), proves NG25.

For the Gaussian sum, restrict to
\(|z|_\infty\le\lfloor N\rfloor\). On this box
\(g_N(z)\ge e^{-3}\), and so for \(N\ge4\),
\[
                  \Gamma_N
                    \ge e^{-3}\chi_{\lfloor N\rfloor}
                    \ge cN^{4/3}.
 \tag{NG30}
\]
Using NG30 in NG24 proves the last inequality of NG1
and the simultaneous scale assertion NG3. No sharp
critical exponent, strict refinement of NG25, or
regular-variation assertion is used.

## 7. Consequences for the entropy interfaces and their limits

B22 gave three upper costs for these same actual prefix
entropies: a count of queried open edges in FK clusters
touching open \(K\)-edges, an outside partition rank on
the endpoints of \(K\), and a mixed-pin spatial potential
cost. Each remains an upper bound for the observer
constructed here. NG1 consequently shows that no upper
cost valid uniformly over **all** legal original observers
can automatically be \(o(m)\) throughout the displayed
native Gaussian scale range.

This improves the scope of B22's finite cactus example:
the graph, coupling, full Gaussian source, and original
history law here are the requested physical ones. The
quantifier still concerns the existence of a particular
observer. B22's complete nonauthor review arrived after
this lower-bound proof was formed and before this manuscript
was frozen; the author read and accepted that review in full.
This later review does not supply an independent review of
the new native lower bound. Its finite local lemma,
parity-cut geometry and Gaussian pair estimates are all
given here without requiring one of B22's geometric
upper bounds.

For the EP application, the distinction between entropy
and response is essential. At one edge the actual
response is
\[
             q_j=(s_j-r_j)(U_{j,1}-U_{j,0}).
\]
Our argument makes \(s_j-r_j\) uniformly positive for
selected queries and hence pays a positive relative
entropy contribution. It has not bounded the
source-weighted lower posterior difference
\(U_{j,1}-U_{j,0}\) from below. The selected extremal
plaquettes can lie far from the main source region if
the actual history wanders far. There is no justified
passage from NG1 to an order-\(m\) early response or
to a positive macroscopic response.

The viable next obligations are therefore specific.
A successful entropy route may choose a different
legal observer and prove its **actual** averaged
entropy or its genuinely response-weighted entropy
cost small. Alternatively it may bound the early
response directly while retaining small influence
factors where entropy is expensive. It cannot use
the proposed low-entropy property as a theorem
uniform over all legal observers. No such favorable
rule or weighted control is proved in this batch.

Neither the lower bound here nor the sourced
susceptibility estimates establish pure-power
normalization, uniqueness of the full scaling field,
non-Gaussianity of a limiting field, or Möbius
covariance. Those are still separate missing
requirements of the original research target.

## 8. Exact source boundary and execution status

The following are the actual dependency reads, not
new independent-review votes. All units are evaluated
by their arguments and explicit assumptions. No
report label is used as a substitute for a proof.

| Object | Fixed identity | Actual reading and use |
|---|---|---|
| PB, own unit, work/pinned-prefix-budget-batch-18.md | SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406; 746 LF | Previously read completely, including recovery of an earlier clipped display; original normalization and history/observer setting |
| EP, own unit, work/entropy-paid-early-response-batch-20.md | SHA256 af0c39901bc15684b2a4c3fb1aac3f6cd8f3e720efa0a6d97a09fd96b8404428; 519 LF | Complete frozen text read; actual upper-to-true-deleted prefix entropy and response scope; no new EP review vote |
| B22, own unit, work/prefix-entropy-geometry-batch-22.md | Corrected SHA256 35abddb6c6f028f0f4fe8c7f12358c858a0ed286ecc59486fb82508f82790fa0; 826 LF | Author complete reread after the single CR correction, with 403–498 recovered after a clipped combined display; comparison of what its three costs can claim |
| B22 complete independent review, own unit, msg/review-prefix-entropy-geometry-batch-22.md | SHA256 b4b8c58c75c48ff3d852fdea391ff51da8a99b696d6a7719038c6d6be9cc80ac; 565 LF | Arrived after the native proof was formed; continuous 1–190, 191–380, 381–565 fully read and accepted by this author before B24 freeze; no new vote for B22 or B24 |
| EX, Ising 3.3.10, work/source-exterior-response.md | Commit f448e5b75fcc51c72009b23e40c09a26c3532a05; blob 47926f3cab0b801b346a5d53af03e1f469566a99 | Continuous 1–300; exact parity history algorithm and inclusion of all zero queries; not the whole manuscript |
| HC, Ising 3.3.10, work/source-completion-response.md | Same f448e5b75fcc51c72009b23e40c09a26c3532a05; blob de235532c1b5d48235e7fd14d65fe9a983cb76ff | Continuous 55–425, including HC3–HC19; source-parity construction, actual almost-sure completion, and full terminal mass; not the whole manuscript or its review |
| MH, Ising 3.3.10, work/macroscopic-history-loss.md | Same f448e5b75fcc51c72009b23e40c09a26c3532a05; blob b6c3f672efa74661a22e5d0118b1b03fe135aea2 | Continuous 1–184 and 810–914; original law and source navigation; not a complete manuscript read |
| Susceptibility note, research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md | Commit 27f594bc58edea146ca5e5fe31786d3809807ef5; blob 4e52753101323f8d104c95965d2e9829aebdff97; 202 LF | Complete text read; specified infinite-volume critical free-state proof of cR^(4/3) ≤ chi_R ≤ CR^2; Section 6 restates the proof and does not claim novelty |
| Duminil-Copin–Panis, arXiv:2404.05700v2 | Fixed v2 HTML, 2025-01-10; URL below | Direct displayed continuous lines 0–158 of the 696-line retrieval: model/free limit, MMS footnote 1, infrared (1.6), sharp length, Theorem 1.3 and its full displayed proof; not the full paper or the full proof of Theorem 1.2 |

The primary source is
[Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2).
The immutable complete susceptibility note is
[susceptibility-bound.md at 27f594bc58edea146ca5e5fe31786d3809807ef5](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md).
HC's use of zero critical magnetization for the specified
nearest-neighbor three-dimensional model is adopted through
its explicitly read construction. This author has not
newly read the full ADCS primary. No magnetization rate
is inferred. The repository's stronger susceptibility
refinement was seen as a navigation entry but was not
newly read or used here.

Root AGENTS.md was read completely; AGENTS2 was not read.
All remote accesses for this work were read only at
specified immutable pins. No other unit was modified.

Mathematical program executions in this batch: **0**.
There was no enumeration, simulation, symbolic computation,
or numerical estimate used as evidence. All local
FK calculations, history geometry, and Gaussian estimates
above are hand proofs. Document identity and control-byte
checks use uv run and are recorded separately in the
formation record. That record also gives the actual
complete author-read ranges, final frozen identity,
and independent-review state without assuming acceptance.
