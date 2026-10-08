# Three-current transport and universal parity corners

Ising 3.3.3, TC continuation, 2026-10-08. Written 2026-10-08 UTC.

## 1. Result and the distinction from the earlier theorem

The finite spin inequality

\[
D(u;P)\ge C_{uw}D(w;P),\qquad
D(x;P)=\sum_{i=1}^{k}C_{xp_i}\,g(P\setminus i)-g(xP),
\tag{TC1}
\]

for an odd list \(P=(p_1,\ldots,p_k)\), was already proved in this unit's
[exact singleton-product transport](exact-singleton-product-transport.md).
Here \(g(L)=\langle\sigma_L\rangle\), \(C_{xy}=g(xy)\), and all products use
physical spin labels, while sums retain marked occurrences. This batch does
not claim (TC1) as a new physical inequality.

The new result is a positive **three-current representation of its
unnormalized slack**. It implies two stronger algebraic statements on every
finite graph:

1. Every multivariate Taylor coefficient in the couplings of the slack
   multiplied by the cube of the current vacuum partition function is
   nonnegative.
2. Every parity Bernstein corner of the associated high-temperature
   numerator is nonnegative, with no vertex-count, cycle-rank or
   elimination hypothesis.

For three ports this settles the general finite corner sign left open in
Ising 3.3.4's
[six-core manuscript](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-source-six-core-batch18.md),
at the source pinned below. Its finite certificates and its flow/corner
identities retain their original attribution. Other units' files are not
modified.

The representation does not provide a scale-uniform positive fourth
amplitude, a quantitative spatial modulus, or a conformal limit. In
particular it does not remove the squared two-point factor in normalized
source transport.

## 2. Current and polynomial conventions

Initially let \(G=(V,E)\) be a finite connected loopless graph with
positive finite couplings \(J_e\). Label parallel edges separately. For an
even source set \(A\), put

\[
w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
\mathcal Z_A(G)=\sum_{\partial n=A}w_J(n),\qquad
\mu_A=\mathcal Z_A^{-1}w_J\,\mathbf1_{\{\partial n=A\}}.
\tag{TC2}
\]

Thus \(g(A)=\mathcal Z_A/\mathcal Z_0\). The usual spin partition function
is \(2^{|V|}\mathcal Z_0\); this factor never enters the formulas below.
Connections and components always use positive integer support.

The high-temperature partition functions have a different notation:

\[
Z_A(t)=\sum_{\substack{F\subset E\\\partial F=A}}\prod_{e\in F}t_e,
\qquad t_e=\tanh J_e,\qquad
\mathcal Z_A(G)=\left(\prod_{e\in E}\cosh J_e\right) Z_A(t).
\tag{TC3}
\]

Set

\[
\mathfrak D_{u,w;P}=D(u;P)-C_{uw}D(w;P),\qquad
\mathcal F(J)=\mathcal Z_0(G)^3\mathfrak D_{u,w;P},\qquad
\mathcal P(t)=Z_0(t)^3\mathfrak D_{u,w;P}.
\tag{TC4}
\]

Both numerators are denominator-free expressions. In particular
\(\mathcal F\) is a finite sum of products of entire current partition
functions, and \(\mathcal P\) is a polynomial of degree at most three in
each individual \(t_e\). Their exact relation is

\[
\mathcal F(J)=\left(\prod_e\cosh^3 J_e\right)
                    \mathcal P(\tanh J).
\tag{TC5}
\]

The standard switching identity used here is the finite identity in
[Aizenman--Duminil-Copin, arXiv:1912.07973v4, §3.1,
Lemma 3.3, (3.6)](https://arxiv.org/html/1912.07973v4#S3.SS1).
Only its finite combinatorial content is needed. The restricted-domain
version required next is proved explicitly.

## 3. A restricted-domain switch

Let \(B=\{u,w\}\), \(u\ne w\), and let \(H\) be an induced subgraph of
\(G\) containing both vertices. A current on \(H\) is extended by zero to
every other edge. Then

\[
\begin{aligned}
&\mathcal Z_B(G)\mathcal Z_0(H)
 -\mathcal Z_0(G)\mathcal Z_B(H)\\
&\quad=
\sum_{\substack{\partial a=B\text{ on }G\\
                 \partial b=0\text{ on }H}}
w_J(a)w_J(b)\,
\mathbf1_{\{u\not\leftrightarrow w\text{ in }(a+b)|_H\}}.
\end{aligned}
\tag{TC6}
\]

To prove this, split the first product by whether \(u,w\) are connected
in the restriction to \(H\). On its connected part, switch a path from
\(u\) to \(w\) wholly inside \(H\). The resulting sectors are a vacuum
current on \(G\) and a \(B\)-current on \(H\). The latter itself forces
the required connection inside \(H\), so the switched connected sum is
exactly the second product.

For a fully explicit weighted argument, fix the total integer
multigraph \(a+b\). Its edges outside \(H\) are all assigned to \(a\).
Inside \(H\), choose one path using a fixed ordering of the labeled
edge copies and exchange their colors. This is an involution on
colorings; its choice depends only on the fixed total multigraph. It
preserves every edge outside \(H\), toggles only the sources \(u,w\)
in each color, and preserves the binomial weights obtained after
summing labeled colorings. Hence the factorial current weights and
both displayed partition functions are exactly those in (TC6).

The restriction is essential: a connection through vertices removed
from \(H\) is counted in the nonnegative remainder, not in the
switched part. No source-disjointness hypothesis is used. The formula
also holds when a source partition vanishes, since its unnormalized
sums remain well defined.

## 4. Reconstructing the earlier positive transport remainder

For this section, the ports are distinct and avoid distinct roots
\(u,w\). Write

\[
A_x=\{x\}\cup P,\quad f_x=g(xP),\quad
Q_x=\mu_{A_x}\otimes\mu_0,\quad
K_x(N)=|P\cap C_x(N)|.
\tag{TC7}
\]

Every component of a total current with boundary \(A_x\) has an even
number of sources. Therefore \(K_x\) is odd and at least one. Switching
the pair \(x,p\), then summing over \(p\in P\), gives

\[
D(x;P)=f_x E_{Q_x}(K_x-1).
\tag{TC8}
\]

For completeness the normalization and the source overlap in the old
argument are retained. Use
\(\widetilde Q_w=\mu_{A_w}\otimes\mu_B\).
The second current forces \(u\leftrightarrow w\). If \(C_p=S\) avoids
\(B\), the common inside weight of the first current and the vacuum
current is denoted by \(I_S\), and \(H=G\setminus S\). Exact component
factorization yields

\[
\begin{aligned}
Q_w(C_p=S)
 &=\frac{I_S\,\mathcal Z_{A_w\setminus S}(H)\mathcal Z_0(H)}
         {\mathcal Z_{A_w}(G)\mathcal Z_0(G)},\\
\widetilde Q_w(C_p=S)
 &=\frac{I_S\,\mathcal Z_{A_w\setminus S}(H)\mathcal Z_B(H)}
         {\mathcal Z_{A_w}(G)\mathcal Z_B(G)}.
\end{aligned}
\tag{TC9}
\]

The first inside source set is \(A_w\cap S\), which need not be empty.
All crossing edges have count zero in both colors. The shared source
\(w\in A_w\cap B\) lies outside \(S\); its complete first-current
outside partition remains in both lines.

In particular

\[
\Gamma_p
 :=\widetilde Q_w(p\leftrightarrow B)-Q_w(p\leftrightarrow B)
 =\sum_{\substack{S\ni p\\S\cap B=\varnothing}}
 Q_w(C_p=S)
 \left(1-\frac{C_{uw}(G\setminus S)}{C_{uw}(G)}\right)\ge0.
\tag{TC10}
\]

The sign follows directly from (TC6), or from GKS domain monotonicity.
Zero-probability records are handled by (TC9), not by division by that
probability.

Let

\[
M_u(N)=|P\cap C_u(N)|\,
                    \mathbf1_{\{w\notin C_u(N)\}}.
\tag{TC11}
\]

The number of ports reaching \(B\) under \(Q_w\) is \(K_w+M_u\).
Under the augmented law it is \(K_w\). Thus

\[
E_{\widetilde Q_w}K_w-E_{Q_w}K_w
       =E_{Q_w}M_u+\sum_{p\in P}\Gamma_p.
\tag{TC12}
\]

Switching \(u,w\) between the sectors \((A_u,0)\) and \((A_w,B)\)
gives, for a function \(F\) of their total current,

\[
f_u E_{Q_u}\!\left[F\mathbf1_{\{u\leftrightarrow w\}}\right]
       =C_{uw}f_w E_{\widetilde Q_w}F.
\tag{TC13}
\]

Both unnormalized sums have denominator \(\mathcal Z_0(G)^2\)
after multiplication by the shown prefactors. On the augmented side
the connection is forced and \(K_u=K_w\). Applying (TC13) to \(K_u-1\)
and using (TC8)--(TC12) gives the old exact decomposition

\[
\begin{aligned}
\mathfrak D_{u,w;P}
={}& f_u E_{Q_u}\!\left[(K_u-1)
                    \mathbf1_{\{u\not\leftrightarrow w\}}\right]\\
 &+C_{uw}f_w E_{Q_w}M_u
  +C_{uw}f_w\sum_{p\in P}\Gamma_p .
\end{aligned}
\tag{TC14}
\]

This is the previous theorem's positive remainder. Positivity of the
normalized quantities alone does not imply positivity of each
polynomial corner. The next step supplies that stronger information.

## 5. Three actual currents, with no partition-ratio remainder

All three currents below are on the original graph \(G\), at the same
couplings. Put \(N_{12}=n_1+n_2\). In the sector
\((A_w,0,B)\), let \(S_p=C_p(N_{12})\), and define

\[
\begin{aligned}
\mathsf A(n_1,n_2)
 &=(K_u(N_{12})-1)
                    \mathbf1_{\{u\not\leftrightarrow w\text{ in }N_{12}\}},\\
\mathsf B(n_1,n_2)
 &=M_u(N_{12}),\\
\mathsf C(n_1,n_2,n_3)
 &=\sum_{p\in P}
   \mathbf1_{\{S_p\cap B=\varnothing\}}
   \mathbf1_{\{u\not\leftrightarrow w
           \text{ in }(n_2+n_3)|_{G\setminus S_p}\}}.
\end{aligned}
\tag{TC15}
\]

The first line is used only in the sector \((A_u,0,0)\), where
\(K_u-1\ge0\). The other two lines are used only in
\((A_w,0,B)\). Every displayed observable is a nonnegative integer.

**Theorem TC.** In this distinct-port geometry,

\[
\boxed{
\begin{aligned}
\mathcal F(J)
={}&\sum_{\substack{\partial n_1=A_u\\
                    \partial n_2=0,\ \partial n_3=0}}
       w_J(n_1)w_J(n_2)w_J(n_3)\,\mathsf A\\
 &+\sum_{\substack{\partial n_1=A_w\\
                    \partial n_2=0,\ \partial n_3=B}}
       w_J(n_1)w_J(n_2)w_J(n_3)\,
                    (\mathsf B+\mathsf C).
\end{aligned}}
\tag{TC16}
\]

**Proof.** Multiply (TC14) by \(\mathcal Z_0(G)^3\).
For its first term the remaining factor is \(\mathcal Z_0(G)\);
insert an independent vacuum current \(n_3\). For its second term
the remaining factor is \(\mathcal Z_B(G)\); insert a \(B\)-current
\(n_3\). These are the first sum and the \(\mathsf B\) part of the
second sum.

For the third term, fix \(p\) and a record \(S=S_p\) avoiding \(B\).
By (TC9)--(TC10), its contribution after multiplication is exactly

\[
I_S\,\mathcal Z_{A_w\setminus S}(H)\,
\left[
\mathcal Z_B(G)\mathcal Z_0(H)
-\mathcal Z_0(G)\mathcal Z_B(H)
\right],\qquad H=G\setminus S.
\tag{TC17}
\]

Apply (TC6) to the bracket. Combine its vacuum current on \(H\) with
the inside vacuum current already present in \(I_S\). Together they
form \(n_2\) on \(G\), with no crossing edge and no sources. Combine
the inside first current in \(I_S\) with the first outside current
of sources \(A_w\setminus S\). Together they form \(n_1\) of sources
\(A_w\), again with no crossing edge. The \(B\)-current from (TC6)
is \(n_3\) on the full \(G\).

This reconstruction is bijective at the level of the specified
component record: \(C_p(n_1+n_2)=S\). The remaining event is precisely
the second indicator in \(\mathsf C\). The restricted switch never
alters an inside current or a crossing edge of \(n_2\), so it does not
change the record being summed. Summing over records and ports proves
(TC16). \(\square\)

In particular (TC17) has three, not four, free current factors:
the two inside pieces are parts of the first two currents, not
additional independent currents. This factor accounting is essential
for the cube in (TC4).

## 6. Taylor coefficients and every parity Bernstein corner

The graph is finite. Each sum in (TC16) is bounded by \(k\) times a
finite product of current partition functions at \(|J_e|\). Therefore
its power series is absolutely convergent on every compact set of
complex couplings. Each coefficient is a sum of nonnegative integer
observable values divided by factorials. Consequently

\[
\boxed{[J^{\mathbf m}]\,\mathcal F(J)\ge0
       \quad\text{for every }\mathbf m\in\mathbb Z_{\ge0}^{E}.}
\tag{TC18}
\]

Equivalently, all mixed derivatives at \(J=0\), with the usual
multi-index factorial convention, are nonnegative. This assertion
concerns the unnormalized slack \(\mathcal F\), not the coupling
derivatives of \(\mathfrak D\).

Decompose the high-temperature numerator uniquely by edge parity:

\[
\mathcal P(t)=\sum_{p\subset E}t^p H_p(t^2).
\tag{TC19}
\]

Since the degree in any \(t_e\) is at most three, each \(H_p(y)\)
is multi-affine. Let \(\mathcal F_p(J)\) be the Taylor subseries of
\(\mathcal F\) whose exponent at each edge has parity \(p_e\).
By (TC18), \(\mathcal F_p(J)\ge0\) for \(J_e>0\). The even factor
\(\prod\cosh^3J_e\) in (TC5) does not mix these parity sectors,
and \(\tanh J_e\) is an odd function of \(J_e\). Hence

\[
\mathcal F_p(J)
  =\left(\prod_e\cosh^3J_e\right)t^p H_p(t^2)\ge0.
\tag{TC20}
\]

Equivalently, the entire subseries is the finite sign projection
\(\mathcal F_p(J)=2^{-|E|}\sum_{\varepsilon\in\{-1,1\}^E}
\varepsilon^p\mathcal F(\varepsilon J)\). Applying that projection to
(TC5) proves (TC20) for every finite real \(J\); no Taylor expansion
of \(\tanh J\) outside its local convergence radius is used.

For strictly positive finite \(J_e\), all prefactors are positive.
The map \(J_e\mapsto \tanh^2J_e\) covers \((0,1)\). Thus
\(H_p(y)\ge0\) on the open unit cube and, by polynomial continuity,
on the closed cube. In particular

\[
\boxed{
B_{p,A}:=H_p(\mathbf1_A)\ge0
\quad\text{for every }p,A\subset E.
}
\tag{TC21}
\]

Exact multi-affine interpolation gives

\[
\mathcal P(t)
 =\sum_{p,A\subset E} B_{p,A}\,t^p
     \prod_{e\in A}t_e^2\prod_{e\notin A}(1-t_e^2).
\tag{TC22}
\]

All coefficients, not merely the physical value of the polynomial,
have now been proved nonnegative. No assertion that the unsigned
monomial coefficients of \(\mathcal P(t)\) are nonnegative is made.

## 7. Repeated marks, disconnected graphs and loops

The following extensions apply to both (TC18) and (TC21).

First suppose \(u\ne w\), but \(P\) is an arbitrary odd occurrence
list. Attach a new pendant vertex \(p_i'\) to \(p_i\) for each
occurrence, with its own finite positive coupling \(L_i\).
All new ports are distinct and avoid the roots. Summing each
pendant spin leaves the original normalized spin law and gives
\(E(\sigma_{p_i'}\mid\sigma)=\tanh L_i\,\sigma_{p_i}\).
It follows exactly that

\[
\begin{aligned}
\mathfrak D^{\rm clone}
 &=\left(\prod_i\tanh L_i\right)\mathfrak D^{\rm original},\\
\mathcal F^{\rm clone}(J,L)
 &=\left(\prod_i\sinh L_i\cosh^2L_i\right)
                                      \mathcal F^{\rm original}(J),\\
\mathcal P^{\rm clone}(t,s)
 &=\left(\prod_i s_i\right)\mathcal P^{\rm original}(t),
\qquad s_i=\tanh L_i.
\end{aligned}
\tag{TC23}
\]

The coefficient of \(\prod_iL_i\) in the middle line is exactly
\(\mathcal F^{\rm original}(J)\). Nonnegative Taylor coefficients
of the clone expression therefore imply the original ones.
For the last line, only odd parity at every pendant edge occurs,
and its residual multi-affine polynomial is independent of their
squares. Every original corner is consequently a clone corner.
This proves the occurrence extension without assigning the
distinct-port observables in (TC15) directly to canceled source sets.
When \(u=w\), the slack and both polynomials vanish identically.

Disconnected graphs and zero couplings are handled by first adding
positive edges on a complete finite graph. Restricting the resulting
power series or polynomial by setting the added edge variables to
zero gives the original graph. Taylor nonnegativity is preserved;
in the parity decomposition only even parity and square variable
zero survive at those edges. No normalized current law with a zero
source partition is introduced.

Parallel edges were already individually labeled throughout the
switching proof. A self-loop contributes the constant interaction
\(J_e\sigma_x^2=J_e\). Removing it does not change any normalized
moment, while
\[
\mathcal F_{\rm loop}=e^{3J_e}\mathcal F_{\rm no\ loop},
\qquad
\mathcal P_{\rm loop}=(1+t_e)^3\mathcal P_{\rm no\ loop}.
\tag{TC24}
\]
The two parity factors of \((1+t)^3\) are \(1+3t^2\) and
\(t(3+t^2)\), whose corners are nonnegative. Thus the theorem covers
finite multigraphs with loops as well.

## 8. A finite nonnegative certificate for the weak-flow deficit

For \(P=(b,c,d)\), set \(u=y,w=x\). Then \(D(z;P)=Q(z,b,c,d)\),
where \(Q=-\kappa_4\), and \(\mathcal P\) is exactly the
eight-term numerator in the peer manuscript's (S6.2).

Let \(W\) be a finite weak multigraph, retaining all physical
occurrences, and assume
\(\partial E(W)=y\mathbin\triangle b\mathbin\triangle c
\mathbin\triangle d\). Define
\[
\begin{aligned}
A_W&=\sum_{\partial F=0}2^{r(E\setminus F)}
  \mathbf1_{\{y,b,c,d\text{ connected in }E\setminus F\}},\\
C_W&=\sum_{\partial F=x\triangle y}2^{r(E\setminus F)}
  \mathbf1_{\{x,b,c,d\text{ connected in }E\setminus F\}},
\qquad r(R)=|R|-|V(W)|+k(R).
\end{aligned}
\tag{TC25}
\]

The peer flow identity is
\[
\Delta_W=2(A_W-C_W)
   =\left[\prod_{e\in E(W)}t_e\right]\mathcal P_W(t).
\tag{TC26}
\]
A direct reconstruction is short. Assign each edge to exactly one
of three replica colors. After the edge set \(F\) of one color is
fixed, a compatible boundary on its complement has
\(2^{r(E\setminus F)}\) realizations. The three pairings minus the
four-source term contribute two when the four physical
occurrences are in one complementary component and zero when they
split into even groups. Compatibility of \(\partial E(W)\) is
what permits this cancellation. For a vacuum \(F\) this is \(2A_W\);
for an \(xy\)-source \(F\) it is \(2C_W\). This also explains why
physical occurrences must not be discarded after boundary
cancellation.

Neither \(\cosh^3J_e\) nor the higher terms in \(\tanh J_e\) can
contribute to a square-free coefficient. Therefore (TC5) gives
\[
\boxed{
\Delta_W
 =\left[\prod_{e\in E(W)}J_e\right]\mathcal F_W(J)\ge0.
}
\tag{TC27}
\]

For distinct marks, (TC16) makes the last coefficient particularly
concrete: distribute every edge of \(W\) into exactly one of three
colors; keep color boundaries \((A_y,0,0)\) for the first sum and
\((A_x,0,xy)\) for the second; sum the nonnegative integer values
\(\mathsf A\) and \(\mathsf B+\mathsf C\). There are no factorial
denominators because every total edge count is one.

For repeated ports use the pendant graph in (TC23) and also extract
the square-free coefficient of every pendant coupling. If \(x=y\)
the answer is zero. Loops and parallel edges remain individually
labeled. This is a finite certificate at arbitrary graph size,
not a search up to a prescribed core size.

Combining (TC27) with the peer identity
\(B_{p,A}=4^{r(A)}\Delta_W\) gives another proof of (TC21) for
three ports. The direct proof in §6 does not depend on that
contraction identity and already covers every odd port count.
The compatibility hypothesis in (TC25) cannot be dropped:
an incompatible graph's standalone \(2(A_W-C_W)\) need not equal
a polynomial coefficient.

## 9. What this closes and what it leaves open

The finite all-graph physical Harnack inequality was already
available in this unit's earlier transport proof. The new result
closes the stronger all-graph parity-corner question, including
all reduced cores that remained beyond the peer six-vertex
enumeration. There is no longer a mathematical reason to enlarge
that finite screen in order to establish this sign.

For positive denominators, the original two-current connection
probability still obeys only the inherited implication
\[
p_{yb\mid cd}
 =\frac{Q(y,b,c,d)}{2C_{yb}C_{cd}}
 \ge C_{xy}^2\,p_{xb\mid cd}.
\tag{TC28}
\]
Indeed (TC1) supplies one factor \(C_{xy}\), and GKS
\(C_{xb}\ge C_{xy}C_{yb}\) supplies the other. Positivity of
(TC16) or (TC22) does not bound either factor away from its
scale-dependent loss, nor the probability mass of the positive
events in the actual critical experiment.

For fixed marks, the spin inequality passes through genuine free
box exhaustion to the prescribed critical state on \(\mathbb Z^3\).
No infinite-volume three-current law is needed for that passage.
The Taylor coefficients and finite corners are finite-graph
objects; no exchange of their series with a critical
thermodynamic or scaling limit is asserted.

The remaining original obligations are fixed pure-power
normalization, full real-mesh convergence of the random
distribution and all Schwartz mixed moments, non-Gaussianity,
and the complete conformal/OS conjunction including special
conformal transformations. This batch proves none of those
missing conclusions by itself.

## 10. Provenance and verification boundary

The earlier same-unit proof, its frozen independent review, and
the peer finite-core and terminal-response notes were reread
at main commit 544dd1b0ef02e31d46094f32e09abb2e2819636d.
The critical input pins are:

| Source | Git blob | Role |
| --- | --- | --- |
| exact-singleton-product-transport.md | d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 | Earlier physical inequality and normalized positive remainder |
| review-exact-singleton-product-transport.md | 9044a2f048005a49d224219b5d9137682ca9caee | Earlier independent review, not a review of this new theorem |
| 3.3.4 even-source-six-core-batch18.md | 7a425908f5f398ee7a691d8102ae9400ac422122 | Parity/corner and weak-flow conventions; finite scope being extended |
| 3.3.4 terminal-response-batch19.md | a363480c6e6c62ad31aa9d6beea3bedc4d41527f | General finite terminal identity; it does not require the new corner theorem |

The new argument is the restricted-domain resolution (TC6),
its insertion into (TC17), the three-current identity (TC16),
and the coefficient consequences. The root investigator
developed that argument; the foundation/source agent checked
and refined its square-free and clone consequences and
authored the exact checker. That participation is mathematical
co-development, not an independent nonauthor review.

The separate [full nonauthor review](review-three-current-transport-and-universal-corners.md)
records its verdict, exact frozen file hashes and actual executable
scope. It is distinct from the co-development just described.
No assertion of priority over the external literature is made.

### Exact finite checks

The new [checker](../code/check_three_current_transport_corners.py)
and [report](../output/three-current-transport-corners-checks.json)
use exact integers and rational numbers. For a fixed nonuniform
five-cycle, every integer edge count in each color is analytically
summed into zero, positive even and odd classes. This retains all
the support and parity information in (TC15), with no current-count
cutoff.

The program evaluates the signed high-temperature numerator
independently of connectivity, and compares it with the three
positive sums separately in all 32 total-edge-parity sectors.
There are 13,068 source-filtered triples in the first sector and
7,128 in the second. All three remainders are nonzero. Four
recorded port/component pairs have a nonempty first-current
inside source, so the shared-source component factor cannot be
silently dropped. Direct spin enumeration independently agrees
with all zero-field moments and the total rational slack.

The complete polynomial identity (TC23) is checked for ports
\(P=(u,b,b)\), using three independent pendant variables. Four
small weak multigraph fixtures compare the binary coset count,
the square-free numerator coefficient and the positive
three-color certificate, obtaining \(\Delta_W=12,6,0,2\).
They include loops, parallel edges, coincident roots, and
root/port repetitions. The last fixture uses the pendant
certificate graph; the coincident-root case uses its zero
identity. The checker never applies (TC15) directly outside
its distinct-port scope.

These tests verify the source, normalization, restriction and
occurrence calculations on the stated finite fixtures. The
proof for arbitrary graphs, all odd port counts and every
corner is (TC6)--(TC24), not finite enumeration. A first checker
draft directly evaluated the repeated-port fixture; although
that sample agreed, the final version uses the proved clone
extension instead. The corrected final version was run once
by its author before independent review.
