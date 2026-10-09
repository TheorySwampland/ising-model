# Actual NS source information: articulation cancellation and detour bounds

Ising 3.3.1, P27. Author: root. Author-stage manuscript; a complete
independent nonauthor review is required before adoption. This note concerns
the actual remaining graph and original source weights of P26 IP. It proves
local cancellations and explicit upper comparisons for the predictable
information functional. It does not prove that this functional is bounded
or sublogarithmic at criticality. All original O1–O5 remain open.

## 1. The precise local object

Initially take a finite connected loopless free zero-field Ising graph with positive
homogeneous coupling \(J\), and write \(t=\tanh J\in(0,1)\).
Every deletion retains all vertices and the original nonnegative source
coefficients. For a finite even set \(A\), let

\[
 Z_A(H)=\sum_{\partial\eta=A}t^{|\eta|},\qquad
 g_H(A)=Z_A(H)/Z_\varnothing(H).
 \tag{AD1}
\]

The original NS generating pair is \((a,b)\), its two initial parity sources
are \((a\triangle b,\varnothing)\), and its query order is fixed before
sampling. A separate pair \((x,y)\) is drawn from the same original physical
pair prior, exactly as in IP2–3; no extra currents are sampled under that
reference law \(P\). All four physical labels are retained; only source
boundaries use symmetric difference.

Stop the ordinary record immediately before its first query whose deletion
separates \(x,y\), or at the ordinary NS completion if this never occurs.
Call this prefix time \(T\). At a step \(k<T\), let \(H=H_k\), let \(A=S_{1,k}\)
be its first-color residual source, and let \(e=uv\) be the actual next edge.
Both \(A\) and \(A\triangle x\triangle y\) are feasible on \(H\), since the
original source is feasible and \(x,y\) are connected. Define

\[
 r_k=\frac{Z_{A\triangle x\triangle y}(H)}{Z_A(H)},\quad
 p_k=P(\eta_1(e)=1\mid\mathcal F_k),\quad
 \widehat p_k=P_H^{A\triangle x\triangle y}(\eta(e)=1).
 \tag{AD2}
\]

The hat in AD2 specifies just this feasible changed-source conditional
parity law. It does not condition on future separation. Under the ordinary
two-color cylinder law the second bit is independent of the first given the
prefix; changing only the first source leaves its conditional kernel
unchanged. The local information cost is consequently

\[
 d_k=d_{\rm Ber}(\widehat p_k\Vert p_k),\qquad
 d_{\rm Ber}(q\Vert p)
 =q\log(q/p)+(1-q)\log((1-q)/(1-p)).
 \tag{AD3}
\]

For a common deterministic bit use \(d_{\rm Ber}(0\Vert0)
=d_{\rm Ber}(1\Vert1)=0\). This note will show that these are the only
degenerate possibilities before \(T\). The separate P27 prefix-chain proof
is responsible for identifying the integrated quantity below with an
unconditioned changed-prefix relative entropy; no stopped-martingale
uniform integrability is assumed here.

For the original Gaussian source \(w_R(z)=e^{-|z|_2^2/(2R^2)}\) at a fixed
real scale, write \(G_{xy}\) for the original-lattice two-point function and
\(V=\sum_{z,z'}w_R(z)w_R(z')G_{zz'}\). Thus the four-mark prior of \(P\) is
\(\pi(a,b)\pi(x,y)\), where \(\pi(v,v')=w_R(v)w_R(v')G_{vv'}/V\). Put

\[
 \mathcal C_R
 =E_P\sum_{k<T}\frac{r_k}{G_{xy}}d_k\in[0,\infty].
 \tag{AD4}
\]

This is the original reference law, with the displayed late response weight
still present. None of the following bounds removes that weight or replaces
it by an initial likelihood. The summands are nonnegative, so the definition
does not require a mean bound for \(T\).

## 2. An exact four-normalizer formula

Suppose \(e\) is a nonbridge of its component in \(H\). Put \(H'=H\setminus e\)
and

\[
 a=Z_A(H'),\quad b=Z_{A\triangle u\triangle v}(H'),\quad
 c=Z_{A\triangle x\triangle y}(H'),\quad
 d=Z_{A\triangle u\triangle v\triangle x\triangle y}(H').
 \tag{AD5}
\]

The letters \(a,b,c,d\) in AD5–6 and AD18 denote these four scalar
normalizers, not the physical generating marks.

All four quantities are positive: deleting a nonbridge keeps the component
partition, and each displayed source changes an even number of marks in
each component. The ordinary edge recurrence gives

\[
 p=\frac{tb}{a+tb},\qquad
 \widehat p=\frac{td}{c+td},\qquad
 \widehat p-p=\frac{t(ad-bc)}{(a+tb)(c+td)}.
 \tag{AD6}
\]

In particular the sign of \(ad-bc\) is not discarded or assigned a GKS sign
for a general residual source \(A\). If \(A=\varnothing\), this determinant
is the usual nonnegative spin-product covariance times a common vacuum
normalizer squared. That special case supplies no such sign for arbitrary
feasible \(A\).

When \(e\) is a bridge and \(k<T\), its deletion does not separate \(x,y\).
The parity on this edge is forced by the number of original source marks
on either side. Adding both test marks on the same side leaves that parity
unchanged. Thus \(p=\widehat p\in\{0,1\}\), and

\[
 d_k=0\qquad\text{on every nonseparating bridge step.}
 \tag{AD7}
\]

The separating bridge itself is excluded by the definition of \(T\).
Continuing through its answer instead would introduce a forbidden original
branch, so AD7 is not a claim about the unstopped source-ratio process.

## 3. One-vertex separation cancels an entire off-route contribution

Here is a stronger local cancellation, applicable even to a nonbridge query.
Suppose the component containing \(e\) is a union \(H_1\cup H_2\), with

\[
 V(H_1)\cap V(H_2)=\{z\},\qquad
 E(H_1)\cap E(H_2)=\varnothing,
 \tag{AD8}
\]

there are no other edges between the two sides, \(e\in E(H_1)\), and both
\(x,y\in V(H_2)\). Either test mark may equal \(z\). For a feasible even
source \(S\) on this component set

\[
 S_i^\circ=S\cap(V(H_i)\setminus\{z\}),\qquad
 S_i=S_i^\circ\triangle
       (|S_i^\circ|\bmod2)\{z\},\quad i=1,2.
 \tag{AD9}
\]

The restrictions of a parity configuration of boundary \(S\) to the two
edge sets have boundaries exactly \(S_1,S_2\). Indeed the parity sum over
all vertices of a side is even, which fixes its parity at \(z\); the two
parities at \(z\) sum to the required original charge because \(|S|\) is
even. Conversely any two configurations with these boundaries paste to one
of boundary \(S\). Hence their positive weights factor, giving

\[
 Z_S(H)=Z_{S_1}(H_1)Z_{S_2}(H_2),
 \tag{AD10}
\]

up to the identical factors of untouched connected components.

Replacing \(S\) by \(S\triangle x\triangle y\) leaves \(S_1^\circ\), and
therefore \(S_1\), unchanged. The entire first-side marginal parity law is
thus unchanged. In particular

\[
 \widehat p_k=p_k,\qquad d_k=0
 \quad\text{whenever AD8 holds with both test marks on the other side.}
 \tag{AD11}
\]

If the query edge is in a different connected component from \(x,y\), the
same conclusion follows from ordinary component factorization. These are
conditional statements at the actual prefix. The fact that the algorithm
chose the edge using earlier answers does not change the cylinder kernel
already conditioned on that prefix.

For a finite connected graph, the standard block-cut decomposition makes
AD11 particularly explicit. Its blocks are maximal subgraphs without a
separating vertex, with bridges included as two-vertex blocks. The incidence
graph of blocks and separating vertices is a tree: a cycle of blocks would
join them into a larger block. For each block \(B\), deleting its internal
edges leaves attached components meeting \(B\) in exactly one vertex each;
otherwise an external path between two block vertices again enlarges the
block. Thus each original vertex has a unique projection \(\pi_B(v)\) onto
that block. The source induced in \(B\) is

\[
 S_B=\{z\in V(B): |S\cap\pi_B^{-1}(z)|\text{ is odd}\}.
 \tag{AD12}
\]

Repeatedly applying AD10 proves the product of the parity laws in these
blocks. A change \(S\mapsto S\triangle x\triangle y\) changes \(S_B\)
by exactly \(\pi_B(x)\triangle\pi_B(y)\). It follows that only blocks on
the block-cut route from \(x\) to \(y\) can affect AD3. Route bridges are
the excluded first-separation queries; all queried positive information is
therefore confined to the nontrivial route blocks. When \(x=y\), the source
change and every information cost vanish.

The infinite critical statement used below is AD7 and AD11 for the actual
finite-edge-deleted graph. It does not require selecting or normalizing an
infinite block tree. The finite block description is an exact way to compute
which queries contribute in each finite approximation.

## 4. A paid local comparison using a genuine alternate path

For a nonbridge edge \(e=uv\), let \(\ell_e\) be the length of a shortest
path from \(u\) to \(v\) in \(H\setminus e\). This is a finite integer and is
measurable from the actual graph. It is not the original ambient distance.
Choose one such simple path \(P_e\). Toggling the cycle \(P_e\cup\{e\}\)
is a bijection from even-edge-bit to odd-edge-bit configurations with the
same boundary \(A\). For an input having bit zero on \(e\), its weight ratio
after this toggle is

\[
 t\prod_{f\in P_e}t^{1-2\eta_f}
 \in[t^{\ell_e+1},t^{1-\ell_e}].
 \tag{AD13}
\]

Summing positive weights and using the same argument for the changed source
therefore gives, for both \(s=p_k\) and \(s=\widehat p_k\),

\[
 t^{\ell_e+1}\le\frac{s}{1-s}\le t^{1-\ell_e}.
 \tag{AD14}
\]

There is no source-independent lower probability bound unless the alternate
path length is itself bounded. The critical homogeneous coupling is fixed,
but the graph in AD14 is the evolving deleted graph.

Write \(b_t=\log(1/t)>0\) and \(\Delta p=\widehat p-p\). The log-odds
interval in AD14 has width \(2\ell_e b_t\). The exact Jeffreys identity

\[
 d_{\rm Ber}(q\Vert p)+d_{\rm Ber}(p\Vert q)
 =(q-p)\left[\log\frac{q}{1-q}-\log\frac{p}{1-p}\right]
 \tag{AD15}
\]

and nonnegativity of each entropy imply a first bound. The elementary
\(\log u\le u-1\) bound implies a second:

\[
 d_{\rm Ber}(q\Vert p)
 \le\frac{(q-p)^2}{p(1-p)}.
 \tag{AD16}
\]

On the interval AD14, \(p(1-p)\ge
t^{\ell_e+1}/(1+t^{\ell_e+1})^2\). This follows because \(s(1-s)\)
increases up to \(1/2\) and decreases thereafter, and the lower-probability
endpoint in AD14 is at least as far from \(1/2\) as the upper endpoint.
Finally cross-entropy bounds \(d_{\rm Ber}(q\Vert p)\) by
\(-\log\min(p,1-p)\). Combining the three estimates proves

\[
 \boxed{
 d_k\le\min\left\{
 2\ell_e b_t|\Delta p_k|,
 \frac{(1+t^{\ell_e+1})^2}{t^{\ell_e+1}}(\Delta p_k)^2,
 \log(1+t^{\ell_e+1})+(\ell_e+1)b_t
 \right\}.}
 \tag{AD17}
\]

The second expression is at most
\(4t^{-(\ell_e+1)}(\Delta p_k)^2\). If an actual undeleted plaquette
contains \(e\), then \(\ell_e=3\) on the cubic lattice and the second
bound is at most \(4t^{-4}(\Delta p_k)^2\). A plaquette in the original
lattice which contains another already queried edge does not qualify.

The exact squared-influence term, if desired for random-current algebra, is

\[
 \frac{r_k}{G_{xy}}\frac{(\widehat p_k-p_k)^2}{p_k(1-p_k)}
 =\frac{t(ad-bc)^2}{G_{xy}(a+tb)(c+td)ab}.
 \tag{AD18}
\]

This follows directly from AD5–6 and is invariant under the common vacuum
normalizer. It leaves all residual source denominators visible. In
particular it is not asserted to be controlled by the ordinary variance
decrement \(V_{H_k}(w)-V_{H_{k+1}}(w)\).

## 5. The actual integrated upper functional and its remaining payment

Let \(I_k\) be zero on nonseparating bridges, on components not containing
the target marks, and on any prefix admitting AD8 with \(e\in H_1\) and
\(x,y\in H_2\); set \(I_k=1\) on the remaining nonbridge steps before \(T\).
For finite graphs this indicator can equivalently be reduced to the
nontrivial block-cut route. For the infinite graph the stated separation
criterion defines it without using an infinite decomposition theorem.

Let \(U_k\) denote the minimum in AD17, evaluated only when \(I_k=1\).
Set it to zero when \(I_k=0\). Then

\[
 \boxed{
 \mathcal C_R\le\mathcal J_R:=
 E_P\sum_{k<T}\frac{r_k}{G_{xy}}I_k U_k.}
 \tag{AD19}
\]

This is a nonnegative termwise inequality; it includes extended infinite
expectations and needs neither entropy continuity in an outer-box limit nor
an exchange of \(R\) with a stopping-time limit.

For a fixed deterministic detour cutoff \(L\ge1\), a less sharp but useful
split is

\[
 \begin{split}
 \mathcal C_R\le{}&4t^{-(L+1)}
 E_P\sum_{k<T}\frac{r_k}{G_{xy}}I_k
             \mathbf1_{\{\ell_{e_k}\le L\}}(\Delta p_k)^2\\
 &+E_P\sum_{k<T}\frac{r_k}{G_{xy}}I_k
   \mathbf1_{\{\ell_{e_k}>L\}}
       [\log2+(\ell_{e_k}+1)b_t].
 \end{split}
 \tag{AD20}
\]

The remaining task is quantitative: control these actual late weighted
influences and detours on the original critical experiment. For example a
sublogarithmic upper bound for AD19 on a hypothetical 
\(\delta_R\downarrow0\) branch, in exactly the H family of IP, would contradict
the conditional-prefix entropy lower cost once combined with the companion
prefix chain and its initial-mark payment, after those statements have been
proved separately. No such bound is supplied by AD19–20 themselves.

AD18 shows explicitly why simply substituting the ordinary deletion budget
is unjustified. That budget uses vacuum two-point covariances in the actual
remaining graph. The displayed numerator and its four source normalizers
depend on the evolving first-color boundary. Cycle toggling pays the local
probability denominators through the actual alternate path; it does not
control the number of contributing queries, their late response weights,
or the weighted detour tail. The initial four-mark \(L^p\) bounds also leave
these quantities unpaid.

This local functional follows the existing primary NS route. It is not a
new graph-family obstruction or an additional competing research route.
Its intended use is to state a precise possible payment for the original
history cost and to exclude exactly irrelevant query regions.

## 6. Genuine critical finite-deletion passage

Fix the actual critical nearest-neighbor free state on \(\mathbb Z^3\),
\(t=\tanh\beta_c\), a fixed four-mark tuple, and a finite original prefix.
Its graph is \(H=\mathbb Z^3\setminus F\) for a finite queried edge set.
The already proved KS2–3 finite-perturbation construction defines its actual
free correlations and proves positivity exactly for feasible finite source
sets. Its positive finite local tilt also gives convergence of these
correlations from genuine free outer boxes with the same deletions.

Every feasible source pairing uses finitely many paths; every present
nonbridge has a finite alternate path. Consequently AD5–6 hold in sufficiently
large boxes and pass to \(H\), after replacing their four partition sums by
the four correlations in \(H\setminus e\). The common vacuum normalizer
cancels in every formula. All relevant denominators have positive limits.
For AD13–17 use one actual finite alternate path contained in the boxes.
If it has shortest length \(\ell_e\) in \(H\setminus e\), no smaller length
can occur in a subgraph, so the same value holds once this path is included.

For a genuine one-vertex separation AD8 in \(H\), its restriction to each
outer box still has no cross-side edges away from \(z\). The finite parity
factorization remains valid even if a truncated side is disconnected;
zero factors are permitted before all source-connecting paths are included.
For all sufficiently large boxes the required original and changed sources
are feasible. The edge marginal cancellation AD11 then passes through the
positive limiting ratios. A bridge in \(H\) remains a bridge in every
subgraph containing it, and the forced-bit argument proves AD7 directly.

Thus all local statements hold at every feasible finite original critical
prefix. The original and changed fixed-source lifetimes are finite almost
surely by the inherited rooted-current and KS construction; this note does
not assert a finite expected lifetime. The actual countable original record
law is therefore available at each fixed tuple. Summing AD19 over all its
prefixes, and then over the full Gaussian four-mark weights at one fixed
real \(R\), is legitimate by Tonelli. This proves the stated infinite
critical inequality without claiming that finite-box entropy expectations
converge or that any bound is uniform as \(R\) grows.

## 7. Inputs and attribution

The original law, first-separation stop and source weights are P26
`work/ns-conditional-prefix-information.md`, IP1–6 and IP10–11. The exact
source-bit recurrence and the zero-normalizer caveat are the earlier
`work/ns-two-color-source-extinction.md`, SE1–5 and SE9–14. The actual
critical correlation, feasibility and fixed-source lifetime inputs are
`work/killed-source-critical-passage.md`, KS1–7 with its complete proof.
Their exact committed versions are to be bound in the P27 source ledger.
The separate P27 prefix entropy theorem is a companion result, not an
unpublished fact silently attributed to P26.

The cycle-toggle comparison, one-vertex parity factorization, elementary
Bernoulli inequalities and the integrated composition are proved here in
full; no literature-wide novelty claim is made for those elementary
mechanisms. No new mathematical computer test is used. Root authors this
manuscript; its own inspection cannot serve as independent review. The
eventual nonauthor review must check actual versus ambient paths, parity
feasibility, the one-vertex source projection, AD18's normalizers, and the
nonnegative infinite-record passage.
