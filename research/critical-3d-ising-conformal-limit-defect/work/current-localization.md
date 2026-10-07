# Fixed-pivot current lower bound

Status: proved on 2026-10-08. The argument uses switching, source monotonicity, a parity identity, and GHS. The arbitrary-label formulation includes the coincidences required for four independently summed source coordinates.

## Statement

Consider a finite zero-field ferromagnetic Ising model with couplings \(J_e\ge0\), absorbing inverse temperature into \(J\). Write

\[
G_{uv}=\langle\sigma_u\sigma_v\rangle,
\qquad
Z_A=\sum_{\partial n=A}w(n),
\qquad
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!}.
\]

For a tuple of vertices, its source set is the symmetric difference of its singleton sets; thus \(ab=\{a\}\mathbin\triangle\{b\}\), and \(aa=\varnothing\). Spin moments likewise cancel repeated factors modulo two. Let \(\mathbb P^{A,B}\) denote two independent currents with sources \(A,B\), whenever their partition functions are positive.

For arbitrary vertices \(a,b,c,d,z\), with repetitions permitted, let \(E_z\) be the event that all named physical locations belong to one component of \(n_1+n_2\). Marked locations remain in this event even if their occurrences cancel from the source sets. Define

\[
T_z(a,b,c,d)
=\frac1{Z_\varnothing^2}
\sum_{\substack{\partial n_1=ab\\\partial n_2=cd}}
w(n_1)w(n_2)\mathbf1_{E_z}.
\tag{1}
\]

When the source correlations are positive, this equals

\[
G_{ab}G_{cd}\,\mathbb P^{ab,cd}(E_z).
\]

**Theorem.** For all such vertices,

\[
\boxed{
T_z(a,b,c,d)
\ge-\frac12G_{az}U_4(b,c,d,z)
\ge G_{az}G_{bz}G_{cz}G_{dz}.
}
\tag{2}
\]

Here

\[
U_4(r,s,t,u)
=\langle\sigma_r\sigma_s\sigma_t\sigma_u\rangle
-G_{rs}G_{tu}-G_{rt}G_{su}-G_{ru}G_{st}.
\]

The mass in (1) is unchanged by permuting the source labels, by switching on the all-connected event. Therefore the first lower bound in (2) can be maximized over the four choices of distinguished source label:

\[
T_z(x_1,x_2,x_3,x_4)
\ge\frac12\max_{1\le r\le4}
\left\{-G_{x_rz}\,
U_4(x_1,\ldots,\widehat{x_r},\ldots,x_4,z)\right\}.
\tag{3}
\]

## Source monotonicity

The required input is [§3.2, Lemma 3.3, “Monotonicity in sources,” in Duminil-Copin–Lis–Qian, *Conformal invariance of double random currents II: tightness*](https://www.ihes.fr/~duminil/publi/2021XORII.pdf). For an even source set \(A\subseteq V\) and an arbitrary second source set \(B\),

\[
\mathbb P^{A,B}(U\leftrightarrow V)
\ge
\mathbb P^{\varnothing,B}(U\leftrightarrow V).
\tag{4}
\]

The event means that some vertex of \(U\) connects to some vertex of \(V\) in the union. No connectivity assumption on \(V\) is required.

For completeness, the same-graph case used here has a short direct proof. On \(U\not\leftrightarrow V\), expose the union \(C\) of all union-current components meeting \(U\). Then \(C\cap V=\varnothing\), so \(A\cap C=\varnothing\). For each fixed such \(C\), the ratio of its probability under \(\mathbb P^{A,B}\), versus \(\mathbb P^{\varnothing,B}\), is

\[
\frac{G_A(G\setminus C)}{G_A(G)}\le1,
\qquad G_A(H)=Z_A(H)/Z_\varnothing(H).
\]

The first current has no interior sources in either ensemble. Its interior cluster weight, the second-current factors, and the zero crossing-edge factors cancel. The remaining inequality is Griffiths monotonicity under restoration of the deleted couplings. Summing over \(C\) proves (4). Zero comparison masses can instead be handled in the unnormalized factorization.

## Four-point identity with repeated label

For arbitrary marked labels \(r,s,t,u\), set \(B=rstu\), interpreted modulo two, and let \(F\) mean that all four named physical locations lie in one component. Switching gives

\[
G_{rs}G_{tu}=G_B\,\mathbb P^{\varnothing,B}(r\leftrightarrow s),
\]

and the two analogous formulas with \(s\) replaced by \(t\) or \(u\). If a pair has equal labels, its source set is empty and its connectivity event is certain.

Every union-current component intersects the second-current source set \(B\) evenly. Counting marked occurrences with multiplicity, the component of \(r\) therefore contains either one or three of \(s,t,u\). Consequently,

\[
\mathbf1_{\{r\leftrightarrow s\}}
+\mathbf1_{\{r\leftrightarrow t\}}
+\mathbf1_{\{r\leftrightarrow u\}}
=1+2\mathbf1_F.
\]

Subtracting \(G_B\) from the sum of the three switched identities proves, including repeated labels,

\[
G_B\,\mathbb P^{\varnothing,B}(F)
=-\frac12U_4(r,s,t,u).
\tag{5}
\]

The unnormalized identity covers vanishing \(Z_B\).

## Proof

Set \(A=az\), \(B=bcdz\), and let \(F\) mean that all named physical locations \(b,c,d,z\) belong to one component. The source set \(B\) and the marks defining \(F\) are different objects when labels repeat. Assume first that the source partition functions appearing below are positive. Switching on \(E_z\) gives

\[
T_z(a,b,c,d)=G_{az}G_B\,\mathbb P^{A,B}(F).
\tag{6}
\]

The switch transfers the source pair \(bz\), which is admissible on \(E_z\). Under the new ensemble, the first current connects \(a\) and \(z\) when they are distinct; when they coincide this connection is automatic. Thus \(F\) and \(E_z\) agree in that ensemble.

For each of the three marked entries \(i=b,c,d\), apply (4) with target set \(V=\{a,z\}\), first-current source set \(A=az\subseteq V\), and \(U=\{i\}\). The forced \(a\)-to-\(z\) connection gives

\[
\mathbb P^{A,B}(i\leftrightarrow z)
=\mathbb P^{A,B}(i\leftrightarrow\{a,z\})
\ge\mathbb P^{\varnothing,B}(i\leftrightarrow\{a,z\})
\ge\mathbb P^{\varnothing,B}(i\leftrightarrow z).
\tag{7}
\]

This includes \(a=z\), when \(A=\varnothing\), and entries \(i\) that coincide with \(a\) or \(z\).

In both ensembles, even intersection with the second-current source set \(B=bcdz\) implies that

\[
K=\mathbf1_{\{b\leftrightarrow z\}}
+\mathbf1_{\{c\leftrightarrow z\}}
+\mathbf1_{\{d\leftrightarrow z\}}
\]

is odd: the distinguished marked occurrence of \(z\) already belongs to its component, and \(|B\cap C_z|\equiv1+K\pmod2\). Repeated entries are counted with multiplicity. Since \(K\in\{0,1,2,3\}\),

\[
K=1+2\mathbf1_F.
\tag{8}
\]

For example, if \(b=c=x\) and \(d=y\), then \(B=yz\), but \(F\) still requires \(x\) to connect to \(y,z\). The second current forces \(y\leftrightarrow z\), so \(K=2\mathbf1_{\{x\leftrightarrow z\}}+1=1+2\mathbf1_F\).

Sum (7) over the three entries and use (8):

\[
\mathbb P^{A,B}(F)
\ge\mathbb P^{\varnothing,B}(F).
\tag{9}
\]

Equations (6), (9), and (5) establish

\[
T_z(a,b,c,d)
\ge-\frac12G_{az}U_4(b,c,d,z).
\tag{10}
\]

Conditioning on \(\sigma_z=+1\) leaves a ferromagnet on the graph with \(z\) removed, with nonnegative fields \(h_v=J_{vz}\). Zero-field symmetry gives its means, pair moments, and triple moment as \(G_{iz}\), \(G_{ij}\), and \(G_{bcdz}\), respectively, with repetitions included. Hence

\[
\kappa_3^+(\sigma_b,\sigma_c,\sigma_d)
=U_4(b,c,d,z)+2G_{bz}G_{cz}G_{dz}.
\tag{11}
\]

This third cumulant is nonpositive. For three distinct unpinned labels this is the [GHS inequality](https://doi.org/10.1063/1.1665211). If a label equals \(z\), one variable is constant and the cumulant vanishes. If an unpinned label \(v\) occurs twice, with third label \(w\), then

\[
\kappa_3^+(\sigma_v,\sigma_v,\sigma_w)
=-2\langle\sigma_v\rangle_+
\operatorname{Cov}_+(\sigma_v,\sigma_w)\le0,
\]

by Griffiths inequalities; this also covers \(w=v\). Equation (11) proves the second inequality in (2) for every label pattern.

Zero source partition functions cause no gap. The unnormalized expression (1) and all correlations are continuous in the finitely many nonnegative couplings. Assign absent unordered-pair couplings the value zero and replace every coupling \(J_{uv}\) by \(J_{uv}+\varepsilon\), with \(\varepsilon>0\). Apply the positive-partition-function argument and let \(\varepsilon\downarrow0\). This preserves the complete chain (2), including its sharper intermediate bound.

## Four-smear consequence

Let \(w_1,w_2,w_3,w_4\) be arbitrary nonnegative functions on the finite vertex set, and define

\[
M_r=\sum_xw_r(x)\sigma_x,
\qquad g_r(z)=\langle M_r\sigma_z\rangle.
\]

All four source coordinates in

\[
\mathcal T_z
=\sum_{x_1,x_2,x_3,x_4}
\left(\prod_{r=1}^4w_r(x_r)\right)
T_z(x_1,x_2,x_3,x_4)
\]

are summed independently, retaining all coordinate coincidences. The theorem gives

\[
\boxed{\mathcal T_z\ge\prod_{r=1}^4g_r(z).}
\tag{12}
\]

For every nonnegative pivot weight \(\rho\), write

\[
S_\rho=\sum_z\rho(z)\prod_{r=1}^4g_r(z).
\]

Then the exact occupation-mass lower bound is

\[
\boxed{\sum_z\rho(z)\mathcal T_z\ge S_\rho.}
\tag{13}
\]

To identify its probability normalization, set

\[
D=\sum_{x_1,x_2,x_3,x_4}
\left(\prod_{r=1}^4w_r(x_r)\right)G_{x_1x_2}G_{x_3x_4}
=\langle M_1M_2\rangle\langle M_3M_4\rangle.
\]

When \(D>0\), let \(Q\) sample the ordered source tuple with probability proportional to the summand defining \(D\), then sample two independent currents with sources \(x_1x_2\) and \(x_3x_4\). Let \(E_4\) mean that the four named physical source locations are connected, and let

\[
N_\rho=\sum_z\rho(z)\mathbf1_{\{z\leftrightarrow x_1\}}.
\]

The usual four-point current identity and (13) give

\[
-\kappa(M_1,M_2,M_3,M_4)=2D\,Q(E_4),
\]

\[
D\,\mathbb E_Q[\mathbf1_{E_4}N_\rho]
=\sum_z\rho(z)\mathcal T_z
\ge S_\rho.
\tag{14}
\]

Thus the proved lower bound concerns weighted occupation of the collision component. If \(Q(E_4)>0\) and \(\mathbb E_Q[N_\rho\mid E_4]>0\), its conversion into a cumulant lower bound is exactly

\[
-\kappa(M_1,M_2,M_3,M_4)
\ge
\frac{2S_\rho}{\mathbb E_Q[N_\rho\mid E_4]}.
\tag{15}
\]

A useful upper bound on this conditional occupation is additional work. Equations (13)–(14) do not remove that divisor, and summing the pointwise inequalities does not directly produce the same sum as a cumulant lower bound. Degenerate cases with \(D=0\) remain covered by the unnormalized mass statement (13).

The [two-hub calculation](../msg/two-hub-switching.md) supplies an exact partition identity for the corresponding second moment. Its valid upper bound retains both the original deficit and shifted fourth deficits. The current infrared estimates of those terms do not yet control the conditional occupation at the scale needed in (15). The [tree calibration](packet-amplification-budget.md) shows why the divisor cannot universally be replaced by the ordinary two-point bubble.

The later [shifted-seed theorem](shifted-current-seed.md) proves a susceptibility-scale lower bound for that conditional occupation in the actual critical model when the first fixed smooth source is radial and the hub window contains it. It excludes a bubble-sized upper divisor in this geometry and bounds the product certificate with its exact divisor by a vanishing standardized quantity. The stronger shifted-deficit numerator in (2) remains distinct from that product certificate.

## Volume limit

The theorem and occupation identity are finite-volume statements. Fix finite smear weights and a finite pivot weight before taking a free-box critical exhaustion; in a lattice scaling problem, fix the lattice spacing first. Suppose the local spin moments converge to the chosen critical Gibbs state. The pointwise conclusion that follows directly is

\[
\liminf_{\Lambda\uparrow G}T_z^\Lambda(a,b,c,d)
\ge\prod_{i\in(a,b,c,d)}G^{\mathrm{crit}}_{iz},
\]

with the product retaining multiplicity. Since the smear and pivot sums are finite, the weighted conclusion is

\[
\liminf_{\Lambda\uparrow G}
\sum_z\rho(z)\mathcal T_z^\Lambda
\ge S_{\rho,\mathrm{crit}}.
\tag{16}
\]

Identifying these lower limits with probabilities of infinite-current connectivity events would require a separate convergence argument.

For the exact passage from (15), write

\[
C_\Lambda=\mathbb E_{Q_\Lambda}[N_\rho\mid E_4],
\qquad
C_*=\limsup_{\Lambda\uparrow G}C_\Lambda.
\]

If \(S_{\rho,\mathrm{crit}}>0\), equation (14) ensures that the conditioning event and conditional occupation have positive probability and expectation for all sufficiently large volumes. The cumulant and \(S_\rho^\Lambda\) converge by convergence of fixed local spin moments. Thus, whenever \(0<C_*<\infty\),

\[
-\kappa_{\mathrm{crit}}(M_1,M_2,M_3,M_4)
\ge \frac{2S_{\rho,\mathrm{crit}}}{C_*}.
\tag{17}
\]

Indeed, eventually \(C_\Lambda\le C_*+\varepsilon\); take the volume limit in (15), then let \(\varepsilon\downarrow0\). A quantitative conditional-occupation estimate useful for the subsequent mesh limit remains additional work.

The later [separator-clearing theorem](current-separator-clearing.md) identifies the one- and two-hub masses with exact vacuum-deletion differences of the original mixed fourth deficit. Independent marks give its collision-contact Laplace transform and an explicit relative contraction for a complete separating slab. The mark budget grows with the exterior cross section; a compact source-excluding occupation estimate remains additional work.

## Audit

The canonical proof received independent text audits of the arbitrary-label theorem, switch, normalization, both parity ensembles, conditional GHS, and normalized occupation formulas. The exact primary statement of Lemma 3.3 was inspected. Every repeated-label step is explicit above, including the distinction between physical marks and their source set, pivot coincidences, and zero-partition-function limits.

A stronger coefficientwise four-color inequality was tested separately before this proof was obtained; those finite tests are not used here. No general positive-association property of double currents is assumed.
