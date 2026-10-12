# Fair low-prefix-entropy observers and the common completed entropy

Unit: **Ising 3.3.8**. Batch 27. Date: 2026-10-12 UTC.
Mathematical author: **/root/remote_intake**.
Status: complete author manuscript; nonauthor complete review pending.

## 0. The result and the order it concerns

This batch concerns the actual prefix relative entropy of EP20 and
PG22. The original terminal-history distribution, original independent
selection seed, original fresh upper FK law, and genuinely deleted
lower FK law are unchanged. Only the allowed order of outside FK
queries is chosen.

There exists a single observer, determined by the completed history
h before fresh FK sampling, independent of both the source scale N
and the requested prefix length m, and fair on every configuration,
such that
\[
 \boxed{\quad
 \overline H^{\rm low}_{N,m}
 \le \min\left\{m\log2,\
  \frac8s\bigl(1+\lfloor\log_2m\rfloor\bigr)+\frac4s\right\},
 \qquad N\ge4,\quad m\in\mathbb N,\quad
 s=\operatorname{sech}^2(6\beta_c)>0 .
 \quad}
 \tag{LE1}
\]
N ranges over all real scales. For m=0 the entropy is zero.
More generally an arbitrary infinite increasing calendar of forced
queries can be used. Its counting function, not physical distance,
determines the first term of the spatial entropy cost.

The previously proved NG24 observer is also h-preplanned,
independent of N,m, and fair. In contrast to LE1, it satisfies
\[
 \overline H^{\rm high}_{N,m}
 \ge \kappa m\left[1-C_{\rm NG}m^2/\Gamma_N\right]_+,\qquad
 \Gamma_N\ge c_\Gamma N^{4/3}.
 \tag{LE2}
\]
Thus no uniform-in-N, observer-independent sublinear prefix bound
follows.
These two observers nonetheless have the same completed entropy
at each fixed N, with the full outside-coordinate sigma-field and
the original history and seed retained. That common value may be
infinite. We prove
\[
 \mathcal D_N^\infty\ge c_\infty\sqrt{\Gamma_N}
                 \ge c_\infty' N^{2/3}
 \quad\hbox{for all sufficiently large real }N .
 \tag{LE3}
\]
The constants in LE2 come from NG; no novelty is claimed for them.
The integer choice and constants proving LE3 are supplied below.

None of these statements identify query index with spatial scale,
give a response lower bound, or prove the original conformal-field
target. The low-entropy observer deliberately permits very delayed
coverage of the fixed edge enumeration.

## 1. Original experiment and adopted spatial estimate

Let E be the unoriented nearest-neighbor edges of \(\mathbb Z^3\).
Set \(\beta=\beta_c\), \(t=\tanh\beta\), and let \(\varphi\) and
\(\mu\) be the original critical free FK and spin laws. Write
\[
 g_N(x)=e^{-|x|_2^2/N^2},\quad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_c(y-x),\quad
 \Gamma_N=\sum_zg_N(z)G_c(z).
 \tag{LE4}
\]
The normalization is the actual variance normalization, not a
new assertion of pure-power asymptotics. Use the original prior
\[
 \nu_N(x,y,h)=\frac{g_N(x)g_N(y)G_c(y-x)}{A_N^2}
                   \,\pi_{x\to y}(h).
 \tag{LE5}
\]
Every terminal history, all its zero queries, and the diagonal empty
history are retained. The adopted completion theorem gives total
terminal mass one and a finite queried set \(K_h\) almost surely.
The abbreviated h includes the ordered pair. This is the same
history law in both experiments; the lower experiment does not
redraw a history from the deleted graph.

At fixed h put \(K=K_h\), \(F=E\setminus K\), and
\[
 \psi_h=\operatorname{Law}_{\varphi}(\omega|_F),\qquad
 \phi_h=\varphi^{K}\quad\hbox{on }\{0,1\}^{F}.
 \tag{LE6}
\]
The latter law really deletes every edge of K and retains all
vertices. An observer is applied with the same original independent
seed \(\theta\sim\rho\) in both laws. Our constructed observer ignores
the seed; it remains present with its original law. For the first
m edge labels and bits, write
\[
 H^{\mathcal O}_{h,\theta,m}
   =D(P^{\mathcal O}_{h,\theta,m}\Vert
             Q^{\mathcal O}_{h,\theta,m}),\qquad
 \overline H^{\mathcal O}_{N,m}
   =E_{\nu_N\otimes\rho}H^{\mathcal O}_{h,\theta,m}.
 \tag{LE7}
\]
These are actual prefix laws. The upper expectation is not replaced
by the lower expectation or a source-tilted fresh FK law.

We use the fully reviewed PG27--PG32 spatial estimate. Define
\[
 T_K(z)=\beta\sum_{\{u,v\}\in K}
                  [G_c(z-u)+G_c(z-v)].
 \tag{LE8}
\]
If \(\mathcal T_m\) is the set of distinct endpoint spins first
revealed in the ordinary Edwards--Sokal realization of the first
m queries, that estimate states
\[
 H^{\mathcal O}_{h,\theta,m}
 \le \frac1s E_{\mu\otimes U}
          \sum_{z\in\mathcal T_m}\min\{4,T_K(z)^2\},
 \qquad s=\operatorname{sech}^2(6\beta).
 \tag{LE9}
\]
There are at most 2m fresh endpoints. The uniforms have the same
independent distribution in both models. They are added only in
the proof and forgotten with the endpoint spins by data processing.

For clarity, the input's conditioning is essential. After any actual
mixed-spin pin assignment, interpolation of the K couplings and the
arbitrary-field covariance comparison give a difference of the two
conditional spin means at z at most \(T_K(z)\). The lower conditional
variance is at least s. The conditional Bernoulli entropy is therefore
at most \(s^{-1}\min\{4,T_K(z)^2\}\). In the enhanced transcript,
previously generated FK bits and labels impose no further constraint
on unseen spins once the revealed spins and the independent uniforms
are fixed. The chain rule is evaluated under the original upper spin
law. Thus LE9 does not assert a cross-law equality of posterior square
norms. The complete proof and its signed-pin source boundary remain
PG Section 6; this batch uses that proved result.

For the original model we also use the MMS/infrared pointwise bound
already displayed and sourced in NG26:
\[
 0\le G_c(z)\le \frac{C_G}{1+|z|_\infty}.
 \tag{LE10}
\]
This is not inferred merely by taking the absolute value of a
Fourier-density bound. NG26 obtains it from
\(G_c(z)\le G_c(|z|_\infty e_1)\) and the axis infrared upper bound.
No lower correlation exponent is needed for the construction.

## 2. A fixed calendar and distant fresh edges

Fix once and for all a countable enumeration
\[
                       b_1,b_2,\ldots
 \tag{LE11}
\]
of E, for example increasing maximum endpoint sup norm followed by
a fixed lexicographic tie break. Every finite norm shell contains
finitely many edges. At fixed K, remove its members from this list;
the resulting list \(b^K_1,b^K_2,\ldots\) enumerates F.

Independently choose an infinite strictly increasing sequence of
positive integers \(n_1<n_2<\cdots\). These are forced query times.
Write
\[
 a_{\mathcal C}(m)=\#\{k:n_k\le m\},\qquad
 \varepsilon_j=1/j,\qquad j\ge1 .
 \tag{LE12}
\]
The calendar is fixed before N,h or fresh configurations are chosen.

For nonempty K let \(V_K\) be its finite endpoint set and define
\[
 R_{K,j}=\left\lceil2\beta C_G|K|j\right\rceil,\qquad
 d_K(z)=\min_{u\in V_K}|z-u|_\infty.
 \tag{LE13}
\]
Any z with \(d_K(z)\ge R_{K,j}\) satisfies
\[
 T_K(z)\le\frac{2\beta C_G|K|}{1+R_{K,j}}\le \frac1j .
 \tag{LE14}
\]
For K empty, \(T_K=0\) and no distance condition is imposed.
The occurrence of \(|K|\) in the required geometric distance is
explicit. It has not been bounded in the original history average.

Construct the successive query labels recursively, using only K
and already selected labels:

* At time \(j=n_k\), select the first edge in LE11 which is outside
  K and has not already been queried.
* At any other time j, select the first edge in LE11 which is
  outside K, has not already been queried, and whose two endpoints
  satisfy LE13's distance condition. For empty K use simply the
  first still unqueried edge outside K.

At each finite time this prescription is defined. Only finitely
many edges have been queried. The finite union of radius
\(R_{K,j}\) balls about \(V_K\) is finite, and infinitely many
nearest-neighbor edges have both endpoints outside it. Removing
K and the previously selected edges still leaves an eligible edge.
The first such edge in a countable enumeration therefore exists
and has a finite enumeration index.

No FK bit is inspected while making this choice. In particular,
searching the geometric list is not an unrecorded edge observation.
The selected edge is fresh and belongs to F under both laws.
The algorithm is a deterministic function of the finite record h
and the current query index; it does not use N, m, the seed, or
any unqueried parity or fresh FK bits. The dependence of the
distribution of h on N does not make this fixed mapping
\(h\mapsto\mathcal O_h\) depend on N.

This gives a legal predictable observer in the original experiment.
For a null nonterminal record, assign a fixed fair enumeration,
without changing either probability law.

### 2.1 Fairness with arbitrary sparsity

After the kth forced time, every one of
\(b^K_1,\ldots,b^K_k\) has been queried. This follows by induction.
It holds vacuously before the first forced time. If the first
k edges have not all been queried at time \(n_k\), the induction
hypothesis shows that \(b^K_k\) is the earliest possible missing
edge among them, and the forced query selects it. If they are
already all present, the claim remains true. Queries made at
other times can only help this statement.

Consequently, for any \(e=b^K_\ell\),
\[
                 \tau_e\le n_\ell<\infty
 \tag{LE15}
\]
on every fresh configuration. Thus the observer is fair, regardless
of how sparse the forced calendar is. The list has no repetitions
and covers every outside edge. This is a proof of eventual coverage;
the arbitrary number \(n_\ell\) is not a useful physical or
response-efficiency estimate.

The same entire infinite rule is used when any requested prefix m
is read. Fairness is not supplied by an m-dependent restart or an
observer chosen after the requested horizon.

## 3. Entropy paid by this exact rule

Assign each distinct revealed endpoint to its first query time.
A forced time contributes at most two fresh endpoints, each with
\(\min\{4,T_K^2\}\le4\). A nonforced time j contributes at most two
fresh endpoints satisfying LE14, so its contribution is at most
\(2/j^2\). An endpoint already exposed contributes nothing a
second time. This proves, at every fixed finite K,
\[
 \sum_{z\in\mathcal T_m}\min\{4,T_K(z)^2\}
 \le 8a_{\mathcal C}(m)+2\sum_{\substack{j\le m\\j\notin\mathcal C}}
                                            j^{-2}
 \le 8a_{\mathcal C}(m)+4.
 \tag{LE16}
\]
The last inequality uses
\(\sum_{j\ge1}j^{-2}\le1+\int_1^\infty x^{-2}\,dx=2\).
The bound is deterministic: our labels do not depend on spins or
uniforms. It applies to every spin and FK branch, not an event
selected with a changed probability.

Combining LE9 with the general EP20 bound and its fixed-K EP21
bound yields
\[
 \boxed{\quad
 0\le H^{\mathcal C}_{h,\theta,m}
 \le\min\left\{m\log2,\ |K_h|\log(1+t),\
                  \frac{8a_{\mathcal C}(m)+4}{s}\right\}.
 \quad}
 \tag{LE17}
\]
The terms containing K remain available pointwise; neither an
expectation of \(|K_h|\) nor its exponential has been discarded.
The third bound is paid instead by the explicit, possibly very
large h-dependent query distances in LE13.

At fixed h and m, only finitely many labels are involved.
Take free boxes containing K and those labels first. The finite
free correlation is at most the original infinite free \(G_c\),
so the same distance choices pay the finite version of LE16.
The actual upper and deleted lower prefix probabilities converge,
and finite energy keeps all finite compatible bit probabilities
positive. The finite-dimensional relative entropy therefore
converges. This is also exactly PG Section 7's fixed-K passage.

Only after that fixed-history statement do we average the original
\(\nu_N\otimes\rho\). LE17 is bounded by \(m\log2\) independently
of h. Dominated integration needs no history-length moment and
gives, without changing either original law,
\[
 0\le\overline H^{\mathcal C}_{N,m}
 \le E_{\nu_N}\min\left\{m\log2,\ |K_h|\log(1+t),\
                  \frac{8a_{\mathcal C}(m)+4}{s}\right\}
 \le\min\left\{m\log2,\frac{8a_{\mathcal C}(m)+4}{s}\right\}.
 \tag{LE18}
\]
All real source scales \(N\ge4\) use the same constant and observer.
No moving source/history/box limit is taken.

For \(n_k=2^{k-1}\), the counting function is
\(a_{\mathcal C}(m)=1+\lfloor\log_2m\rfloor\) for \(m\ge1\).
This proves LE1.

### 3.1 Any prescribed slowly diverging envelope

Let \(a:\mathbb N\to\mathbb N_0\) be nondecreasing and tend to
infinity. Define \(n_0=0\) and recursively
\[
 n_k=\min\{n>n_{k-1}:a(n)\ge k\}.
 \tag{LE19}
\]
Each minimum exists because a tends to infinity. This gives a
strictly increasing infinite calendar. If
\(a_{\mathcal C}(m)=k>0\), then \(n_k\le m\), and monotonicity gives
\(a(m)\ge a(n_k)\ge k\). The case k=0 is immediate. Hence
\[
 \boxed{\quad
 \overline H^{\mathcal C}_{N,m}
       \le\min\{m\log2,\ (8a(m)+4)/s\}.
 \quad}
 \tag{LE20}
\]
The calendar and the associated observer are fixed from this
chosen envelope once and for all. They are not reselected for
different N or m. If \(a(m)=o(m)\), this proves
\[
 \lim_{m\to\infty}\ \sup_{N\ge4}
             \overline H^{\mathcal C}_{N,m}/m=0 .
 \tag{LE21}
\]
This statement exploits the permitted lack of a quantitative
fairness rate. It does not bound the query locations, the cost of
the preceding parity history, or the time needed to reveal an
edge that contributes appreciably to response.

## 4. Fixed-history completed entropy

The relevant completed sigma-field contains all **outside** fresh
FK coordinates. It does not contain fresh FK bits on K. Comparing
the full upper configuration including those bits with an FK law
that forces them closed would be a different comparison and need
not have the finite density below. The parity-query bits already
stored in h belong to the common prior; they are not those fresh
upper FK bits.

Here is the fixed-K density from EP21, with the argument included
to specify exactly its full sigma-field. Under the lower
Edwards--Sokal law define
\[
 B_K(\sigma)=\prod_{\{u,v\}\in K}(1+t\sigma_u\sigma_v),\quad
 D_K(\omega_F)=E_{\rm lower}[B_K(\sigma)\mid\omega_F],\quad
 C_K=(1+t)^{|K|}.
 \tag{LE22}
\]
Conditionally on the lower free FK clusters, the cluster spins
are independent fair signs. Expanding the finite product shows
that each monomial's conditional expectation is zero or one:
every cluster must receive an even number of spin factors.
All coefficients are nonnegative and the constant term is one.
Pointwise each factor is at most \(1+t\). Thus
\[
 1\le D_K\le C_K,\qquad
 r_h:=\frac{d\psi_h}{d\phi_h}
     =\frac{D_K}{E_{\phi_h}D_K},\qquad
 C_K^{-1}\le r_h\le C_K .
 \tag{LE23}
\]
In a finite box the density identity follows by multiplying the
lower spin weight by \(B_K\), which restores exactly the K
interactions after their \(\cosh\beta\) constants have cancelled.
The Edwards--Sokal kernel on F has the same edge parameters
under the two spin laws. Integrating the spin tilt through that
kernel proves LE23 on every outside FK cylinder.

For the infinite free model, K is fixed and \(B_K\) is a bounded
function of finitely many spins. Free-box spin limits therefore
preserve the tilt on every finite spin cylinder. Applying the
same kernel to any finite collection of outside FK coordinates
preserves that identity. These cylinders determine the countable
outside product law, proving LE23 on its full sigma-field.
This is the fixed-K limit used in EP/PT, not an average of
\(C_K\). The original critical completion/Edwards--Sokal inputs
are retained as in PG/NG.

In particular, at each finite history,
\[
 d_\infty(h):=D(\psi_h\Vert\phi_h)
  =E_{\phi_h}[r_h\log r_h],\qquad
 0\le d_\infty(h)\le |K_h|\log(1+t)<\infty .
 \tag{LE24}
\]
For K empty, both laws coincide and every entropy is zero.

### 4.1 Prefix sigma-fields and the exact limit

First fix h and the seed. Let \(\mathscr F_m^{\mathcal O}\) be the
sigma-field of the first m outside labels and bits, realized on
\(\{0,1\}^{F}\) under the lower law. For a common predictable rule,
the labels are measurable functions of the known seed and previous
labels and outcomes. Thus no new external random law is being
introduced by observing a label. The prefix likelihood ratio is
\[
 r_{h,m}=E_{\phi_h}[r_h\mid\mathscr F_m^{\mathcal O}],\qquad
 H^{\mathcal O}_{h,\theta,m}
       =E_{\phi_h}[r_{h,m}\log r_{h,m}] .
 \tag{LE25}
\]
It lies in \([C_K^{-1},C_K]\). Conditional Jensen shows the entropy
is nondecreasing with m.

For either observer in this batch, the deterministic query order
is a bijective enumeration of F. Every outside coordinate is
therefore in some finite prefix, and
\[
 \sigma\!\left(\bigcup_m\mathscr F_m^{\mathcal O}\right)
                      =\sigma(\omega_e:e\in F).
 \tag{LE26}
\]
To verify the entropy limit without hiding an integrability
assumption, approximate the bounded density \(r_h\) in
\(L^1(\phi_h)\) by a bounded finite-coordinate function f.
Such functions are dense because finite-coordinate cylinder
sets form an algebra generating the product sigma-field;
approximability of sets in probability is closed under monotone
limits, and then bounded simple functions approximate \(r_h\).
At a sufficiently late finite prefix all coordinates used by f
have been observed. Conditional expectation is an \(L^1\)
contraction, so
\[
 \limsup_{m\to\infty}\|r_{h,m}-r_h\|_{L^1(\phi_h)}
          \le 2\|f-r_h\|_{L^1(\phi_h)} .
 \tag{LE27}
\]
Letting the approximation error decrease to zero proves the
claimed \(L^1\) convergence.
The function \(u\mapsto u\log u\) is Lipschitz on the fixed compact
interval \([C_K^{-1},C_K]\). LE25--LE27 therefore prove
\[
       H^{\mathcal O}_{h,\theta,m}
                    \uparrow d_\infty(h).
 \tag{LE28}
\]
The Lipschitz constant may depend on K. It is used only at a fixed
history and is not inserted into an unproved averaged estimate.

The same conclusion holds for any common predictable observer
whose full labelled transcript generates the outside-coordinate
sigma-field up to both laws' null sets. In particular, fairness
on each outside edge under both laws suffices when the complete
seed and edge labels are retained: \(\omega_e\) is recovered at
its finite query time. Predictability gives the reverse
measurability. With an adaptive rule, the generating union of
prefix sigma-fields replaces the deterministic finite-coordinate
argument in LE27; bounded functions measurable in that union
are \(L^1\)-dense in its generated sigma-field by the same
algebra approximation argument. The two observers actually used
here are fair on every configuration, so no exceptional-set
qualification is needed for them.

If the seed or h is hidden, labels are discarded, different rules
are used in the two laws, or the observer is not complete, LE26
need not hold for the displayed record. Data processing may then
give a smaller entropy. No equality with the full outside law
is asserted in those different experiments.

## 5. The common original average, including an infinite value

The complete joint laws are on the common measurable space of
\((h,\theta,\omega_{F(h)})\):
\[
 \begin{split}
 \mathbb P_N(dh,d\theta,d\omega_F)
             &=\nu_N(dh)\rho(d\theta)\psi_h(d\omega_F),\\
 \mathbb Q_N(dh,d\theta,d\omega_F)
             &=\nu_N(dh)\rho(d\theta)\phi_h(d\omega_F).
 \end{split}
 \tag{LE29}
\]
This is a countable family of outside product spaces indexed by
the finite terminal records, with the original seed retained.
Equivalently, fill coordinates on K with a common deterministic
placeholder; h specifies that they are not fresh observations.
The conditional density is \(r_h\), so the chain rule gives
\[
 \mathcal D_N^\infty
  :=D(\mathbb P_N\Vert\mathbb Q_N)
   =E_{\nu_N}d_\infty(h)\in[0,+\infty].
 \tag{LE30}
\]
For the extended-valued identity, \(r\log r\ge-1/e\) bounds the
negative part under the probability law \(\mathbb Q_N\).
Conditional integration therefore yields LE30 even if the
positive part is infinite. It does not require
\(E_{\nu_N}|K_h|<\infty\).

The same conditional chain rule for each finite prefix gives
its joint entropy exactly \(\overline H_{N,m}^{\mathcal O}\).
Each conditional prefix entropy is nonnegative and increases
to LE24. Monotone convergence in the original history and seed,
at this fixed N, therefore gives
\[
 \boxed{\quad
 \lim_{m\to\infty}\overline H_{N,m}^{\rm low}
   =\lim_{m\to\infty}\overline H_{N,m}^{\rm high}
   =\mathcal D_N^\infty .
 \quad}
 \tag{LE31}
\]
An infinite average is allowed despite the finite value for each
finite h. We do not interchange completion with a growing N.
The low-entropy bound in LE1 is compatible with any such eventual
value, because its right side still tends to infinity.

At a fixed N, there is also a general sublinear statement that does
not require fairness. For any common predictable observer, EP gives
\[
 0\le \frac{H^{\mathcal O}_{h,\theta,m}}m
 \le\min\{\log2,\ |K_h|\log(1+t)/m\}\longrightarrow0
\]
at each finite h. Dominated convergence in the fixed original
\(\nu_N\otimes\rho\) gives
\(\overline H^{\mathcal O}_{N,m}/m\to0\).
No moment of K is needed, and the possible infinity in LE30 does
not contradict sublinear divergence. This argument gives no
uniformity over growing N. LE21 pays that uniformity for the
chosen low-entropy rule; NG prevents claiming it for every rule.

## 6. What NG implies for the common completed entropy

NG's protected-plaquette observer meets LE26: its initial segment
is finite for each terminal h, and it then follows a fixed fair
enumeration of all remaining outside edges. Its all-branch,
all-zero-query construction is retained unchanged. Applying
LE31 and monotonicity, at each fixed N and every integer m,
\[
 \mathcal D_N^\infty
  \ge \overline H_{N,m}^{\rm high}
  \ge\kappa m[1-C_{\rm NG}m^2/\Gamma_N]_+ .
 \tag{LE32}
\]

Here is an explicit integer choice. Let
\[
 C_*=\max\{1,C_{\rm NG}\},\qquad
 m_N=\left\lfloor\frac{\sqrt{\Gamma_N}}{2\sqrt{C_*}}\right\rfloor .
 \tag{LE33}
\]
When \(\Gamma_N\ge16C_*\), the quantity being floored is at least
two. Hence
\[
 m_N\ge\frac{\sqrt{\Gamma_N}}{4\sqrt{C_*}}\ge1,\qquad
 \frac{C_{\rm NG}m_N^2}{\Gamma_N}\le\frac14 .
 \tag{LE34}
\]
Substitution into LE32 proves
\[
 \boxed{\quad
 \mathcal D_N^\infty
       \ge\frac{3\kappa}{16\sqrt{C_*}}\sqrt{\Gamma_N}
       \ge\frac{3\kappa\sqrt{c_\Gamma}}{16\sqrt{C_*}}N^{2/3},
 \quad
 N\ge N_0:=\max\{4,(16C_*/c_\Gamma)^{3/4}\}.
 \quad}
 \tag{LE35}
\]
This proves LE3, including the integer and threshold issues.
If the left side is infinite the inequality has its ordinary
extended-value meaning. The observer itself has not been made
N-dependent: \(m_N\) only selects which prefix inequality of the
single fixed high-entropy rule is evaluated at a given N.

The construction also yields a direct contrast at shorter
diagonal horizons. For any integer sequence \(m(N)\to\infty\)
with \(m(N)^2=o(\Gamma_N)\), NG and LE1 give
\[
 \liminf_{N\to\infty}
       \frac{\overline H_{N,m(N)}^{\rm high}}{m(N)}\ge\kappa,
 \qquad
 \lim_{N\to\infty}
       \frac{\overline H_{N,m(N)}^{\rm low}}{m(N)}=0 .
 \tag{LE36}
\]
For example \(m(N)=\lfloor N^\alpha\rfloor\) works for any
\(0<\alpha<2/3\), by the already sourced lower bound on \(\Gamma_N\).
This comparison concerns two prefix sigma-fields at the same
number of queries under the same pair of joint laws. Their
complete sigma-fields and completed entropy coincide.

The completed lower bound is therefore independent of the
particular fair observer with the stated complete-record
conditions. The finite-prefix lower bound in NG remains an
existence statement about its specific observer. These are
different quantifiers.

## 7. Actual early response and the unpaid efficiency requirement

There is a legitimate upper-response consequence, with the same
original conditional-future response as EP and the same observer.
Let \(c_0=\frac12\log2\). EP5 and LE18 give
\[
 \mathcal R_N^{<m,\mathcal C}
 \le\min\left\{\mathcal R_N,\
      \frac{4m^2}{n_{{\rm eff},N}},\
      \frac{8m}{s^2n_{{\rm eff},N}}
             \left(\frac{8a_{\mathcal C}(m)+4}{s}+c_0\right)
             \right\},\qquad n_{{\rm eff},N}\ge cN .
 \tag{LE37}
\]
For the power-of-two calendar the last term is
\(O_\beta(m(1+\log m)/N)\). This is an upper bound on the response
accumulated by that chosen query index. It does not
show that a useful fraction of the complete response is captured
there. The complete response and its original source/history law
are unchanged by a genuinely fair continuation.

The construction supplies no simultaneous lower bound on
\(\mathcal R_N^{<m,\mathcal C}\), no control of the remaining
conditional-future jump \(U_{j,1}-U_{j,0}\), and no uniform positive
macroscopic response. A very late forced calendar can push
information from a fixed collection of relevant edges to very
large indices. The locations of nonforced queries can depend
on the full \(|K_h|\) through LE13 and may lie far outside the
region carrying the Gaussian source. Neither the parity-history
work needed before fresh sampling nor the geometry of these
query locations is charged by m.

Thus a useful remaining interface must couple an entropy estimate
to a quantitative requirement that the chosen early observer
actually covers response-relevant information at a specified
spatial and source scale. Eventual fairness alone does not do
this. The existential construction in LE20 cannot be read as
a free entropy bound for a separately prescribed efficient rule.

The original problem in input/problem.md remains open: a fixed
normalization with a genuine pure power, convergence at every
positive real mesh to one non-Gaussian field with all real
Schwartz mixed moments, full OS including clustering, smooth
separated kernels, and the stated full finite-image Mobius/SCT
covariance have not been established here.

## 8. Sources, formation, and execution boundary

The following are source dependencies, not extra independent
review votes. Full past reading is distinguished from the new
targeted reads used while forming this manuscript.

| Source | Frozen identity and actual read scope | Role here |
|---|---|---|
| EP20, work/entropy-paid-early-response-batch-20.md | SHA256 af0c39901bc15684b2a4c3fb1aac3f6cd8f3e720efa0a6d97a09fd96b8404428; 519 LF previously read completely; new continuous LF1-145 and LF268-380 | Actual two prefix laws, \(m\log2\), fixed-K density and original average, early-response bound. |
| PG22, work/prefix-entropy-geometry-batch-22.md | Final corrected SHA256 35abddb6c6f028f0f4fe8c7f12358c858a0ed286ecc59486fb82508f82790fa0; complete 826-LF content previously read, with a clipped combined Section 5.2 display recovered at LF403-498; new complete LF545-738 | Already proved spatial bound PG32 and its fixed-history passage. PG is jointly authored with /root/linear_response. |
| PG complete nonauthor review, msg/review-prefix-entropy-geometry-batch-22.md | SHA256 b4b8c58c75c48ff3d852fdea391ff51da8a99b696d6a7719038c6d6be9cc80ac; complete 565 LF previously read and accepted | Full prior review and exact corrected-source status; no new PG vote. |
| NG24, work/native-gaussian-prefix-entropy-batch-24.md | SHA256 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c; author read complete final 732 LF; new LF365-405 and LF540-610 | Original all-terminal Gaussian law, high-entropy fair rule, \(\Gamma_N\) lower estimate, pointwise MMS/infrared input. |
| NG complete nonauthor review, msg/review-native-gaussian-prefix-entropy-batch-24.md | SHA256 b7b7893fb128a23ebcbc8455ecee118e0c8b95c20a72bba17885146d80706580; complete 305 LF previously read and accepted | Existing complete NG1-NG30 PASS; no new NG independent review. |
| PB18, work/pinned-prefix-budget-batch-18.md | SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406; complete 746 LF previously read with its earlier display gap recovered | Original Gaussian/observer framework, adopted through EP/PG here; no fresh complete PB read in this batch. |
| input/problem.md | SHA256 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634; complete 18 LF read during the immediately preceding reporting task | Original target, unchanged. |

The critical completion, arbitrary-field DSS, and primary
MMS/infrared inputs keep their recorded PG/NG source boundaries.
In NG's formation, the author directly read the full 202-LF
susceptibility note at pin
27f594bc58edea146ca5e5fe31786d3809807ef5, blob
4e52753101323f8d104c95965d2e9829aebdff97, and the fixed primary
https://arxiv.org/html/2404.05700v2 only at continuous HTML
lines 0-158 of 696. That was not a full primary-paper read.
The HC55-425, EX1-300 and MH1-184/810-914 scopes remain as
specified in NG; there is no new full peer manuscript or
ADCS/DSS primary-proof read in B27.

The sparse-calendar construction, its proof and the completed
entropy deductions were supplied by /root/remote_intake.
Root selected B27 and requested the scope and complete-record
qualifications after receiving the candidate. Root supplied no
proof step. /root/b18_report was contacted only to arrange a
later complete nonauthor review after this manuscript and its
formation record freeze; no construction or repair advice was
requested from that reviewer before freeze.

Mathematical programs: **zero**. There was no model enumeration,
simulation, symbolic computation, theorem prover, or diagnostic
rerun. Python was used only through uv run for document metadata.
Only this unit's assigned new manuscript and formation record
are authored for B27; frozen manuscripts, other units and shared
files are not modified. No commit, forum post or remote-ref
write is performed by this author.

