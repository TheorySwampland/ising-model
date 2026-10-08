# Original NS confinement under finite hard cuts and source-adapted corridors

2026-10-08 UTC. Ising 3.3.1, P20 research draft. Principal drafter: `p20_thermal_geometry`; mathematical contributions by the root agent and `p20_residual_geometry` are identified in §§7.2–7.4 and the final ledger. Independent non-author review of the complete manuscript has not yet been completed. This draft is written in scratch for integration by the root agent; it makes no claim about a future commit.

The main result is an original-law spatial consequence of P19's parity activity identity. A finite hard cut turns zero queried boundary activity into an exact event about the two **exposed physical cores**, giving a deterministic restricted-domain two-point upper bound on their confinement probability. Source marks may choose a prescribed domain before any parity query, provided the exact-tuple formula is averaged with the unchanged original source weights. A finite bottleneck estimate then excludes explicit families of narrow corridors. A further use of AB's original near-core budget yields single-core corridor exclusion on a hypothetical vanishing-defect branch. The root agent's subsequent original-source cancellation strengthens the zero-width result to all real Gaussian scales, and `p20_residual_geometry` extends it to ambient induced paths with at most one backward step per 32 edges: the probability that either unjoined exposed core belongs to this class is at most a constant times \(\|w_L\|_2^2/V_L\), which tends to zero without a regular-scale or small-defect restriction.

These are confinement and wandering estimates. They do not prove a positive full-kernel capacity, positive actual-residual prediction average, or any original O1–O5 obligation.

## 1. Original law and the finite-cut endpoint

Begin with a finite loopless free zero-field ferromagnetic graph \(G\), all present edge couplings \(J_e\) positive and finite, and \(t_e=\tanh J_e\). The source \(w\ge0\) is fixed. Draw the original two independent ordered source pairs and original sourced currents, and run the one predetermined synchronous NS4 query order. For the complete parity stopping record

\[
\alpha=(a,b,c,d,F,\eta_1,\eta_2),\qquad H_\alpha=G\setminus F,
\]

both parities on every queried edge, including zero values, are retained. The remaining two parities are genuine independent vacuum parities on this same \(H_\alpha\). Write \(Z_q(D)\) for the even high-temperature parity polynomial.

For a fixed physical tuple \(\tau=(a,b,c,d)\) of positive original source mass, cancellation of the pair sampling probabilities in NS6 gives

\[
Q_t^\tau(\alpha)
=\frac{\prod_{e\in F}t_e^{\eta_1(e)+\eta_2(e)}}
 {G_t(a,b)G_t(c,d)}
 \left(\frac{Z_t(H_\alpha)}{Z_t(G)}\right)^2.
\tag{TG1}
\]

Here \(Q_t^\tau\) is the actual original law conditioned only on the four marks. There is no physical-collision conditioning and no fourth-defect denominator.

Let \(B\) be a finite deterministic edge set. Put \(s_e(u)=t_e e^{-u}\) on \(B\), \(s_e(u)=t_e\) elsewhere, and

\[
N_B(\alpha)=\sum_{e\in F\cap B}[\eta_1(e)+\eta_2(e)],\qquad
\rho_u(\alpha)=
\frac{Z_{s(u)}(H_\alpha)/Z_{s(u)}(G)}
     {Z_t(H_\alpha)/Z_t(G)}.
\]

The same cancellation used in AT8 gives the exact-tuple version

\[
E_{Q_t^\tau}\!\left[e^{-uN_B}\rho_u^2\right]
=\frac{G_{s(u)}(a,b)G_{s(u)}(c,d)}{G_t(a,b)G_t(c,d)}.
\tag{TG2}
\]

The GKS/parity-polynomial argument AT9–AT12 gives, for all finite \(u\ge0\),

\[
1\le\rho_u(\alpha)\le c_B^{-1},\qquad
c_B:=\prod_{e\in B}(1+t_e)^{-1}>0.
\tag{TG3}
\]

This bound is independent of \(u\), the record, and the outer box. It may depend on the chosen finite \(B\), and is not a scale-uniform perturbation estimate.

Set \(t^B_e=0\) for \(e\in B\) and \(t^B_e=t_e\) otherwise. Passing \(u\to\infty\) at this fixed finite \(B\) gives

\[
\boxed{
E_{Q_t^\tau}\!\left[\mathbf1_{\{N_B=0\}}\rho_B^2\right]
=\frac{G_{G\setminus B,t}(a,b)G_{G\setminus B,t}(c,d)}
 {G_t(a,b)G_t(c,d)},\qquad 1\le\rho_B\le c_B^{-1}.
}
\tag{TG4}
\]

The cut is a comparison model; \(H_\alpha\) in both partition ratios remains the same actual residual graph of the original record. No record is rerun under a favorable query order.

On a finite graph TG4 follows from finite-polynomial continuity and dominated convergence. In the original infinite critical free state, first fix the real source scale, the exact finite tuple and the finite set \(B\), and use the already adopted AT23–AT25 / NS §6 passage for each finite \(u\). The finite local Gibbs density for taking the changed couplings all the way to zero is

\[
\frac{\exp[-\sum_{e\in B}J_e\sigma_e]}
 {\langle\exp[-\sum_{e\in B}J_e\sigma_e]\rangle_t},
\]

with \(B\setminus F\) in the actual residual state. It is bounded and strictly positive because \(B\) is finite. Thus each local partition quotient has a limit as \(u\to\infty\), and TG3 supplies the uniform record bound for dominated convergence. This proves TG4 directly in that fixed-scale original law. It neither defines an infinite total partition function nor hard-cuts an infinite edge set. There is no exchange of a growing-scale limit with the outer exhaustion or with this fixed-support endpoint limit.

## 2. Exact confinement of exposed physical cores

Let \(S_-,S_+\) be disjoint finite vertex sets with \(a,b\in S_-\), \(c,d\in S_+\). Set

\[
B=\partial_E S_-\cup\partial_E S_+,
\]

where a boundary contains every original edge with one endpoint in the set and one outside. Shared boundary edges are counted once. Let \(\operatorname{Conf}(S_-,S_+)\) mean that the NS exposed odd-union components containing the respective physical pairs are distinct and have vertex sets \(A_-\subseteq S_-\), \(A_+\subseteq S_+\).

The key event identity is

\[
\boxed{\{N_B=0\}=\operatorname{Conf}(S_-,S_+).}
\tag{TG5}
\]

Indeed, NS5–NS8 imply that every positive exposed component contains a physical mark and that both occurrences of each color lie in one such component. If no queried odd edge crosses either boundary, a positive exposed path starting at a mark cannot leave its assigned set; the two assigned sets are disjoint, so the two physical components cannot join. Conversely, if both physical cores remain in their assigned sets, every exposed odd edge belongs to one of those two components and therefore cannot cross \(B\). Exposed marked singletons cause no exception. The argument concerns only the queried odd union. It does not assert that the full unqueried parity components stay in these domains, and it does not add queries after NS has balanced both residual source vectors.

The deterministic hard cut disconnects \(S_-\), \(S_+\), and their complement. Hence TG4 becomes

\[
\boxed{
E_{Q_t^\tau}\!\left[\mathbf1_{\operatorname{Conf}(S_-,S_+)}\rho_B^2\right]
=\frac{G_{G[S_-]}(a,b)G_{G[S_+]}(c,d)}{G_G(a,b)G_G(c,d)}
=:\mathcal R_\tau(S_-,S_+).
}
\tag{TG6}
\]

Every restricted-domain state on the right has free boundary. Therefore

\[
c_B^2\mathcal R_\tau(S_-,S_+)
\le Q_t^\tau(\operatorname{Conf}(S_-,S_+))
\le\mathcal R_\tau(S_-,S_+)\le1.
\tag{TG7}
\]

Only the upper inequality will be useful below; the lower constant can be exponentially small in the domain boundary.

A version with one finite domain \(S\) is equally important. If \(a,b\in S\), \(c,d\notin S\), cut only \(B=\partial_E S\). The event \(N_B=0\) is exactly

\[
\operatorname{SepConf}(S)
=\{A_-\subseteq S,\ A_+\subseteq S^c\}.
\]

The complement may be infinite. It is not being cut into bounded pieces: only the finite boundary of \(S\) is changed. TG4 and GKS give

\[
\boxed{
Q_t^\tau(\operatorname{SepConf}(S))
\le
\frac{G_{G[S]}(a,b)G_{G[S^c]}(c,d)}{G_G(a,b)G_G(c,d)}
\le\frac{G_{G[S]}(a,b)}{G_G(a,b)}.
}
\tag{TG8}
\]

The last inequality is a legitimate deterministic graph-deletion upper comparison. It is not a lower comparison for \(G_{H_\alpha}\).

## 3. Original Gaussian normalization and mark-dependent choices

Use the fixed P18 Gaussian source \(w_L(x)=e^{-|x|^2/(2L^2)}\), the four specified finite windows \(A_{i,L}\), and their event \(E_L\). Put

\[
C_{ij}=\sum_{x\in A_{i,L},\,y\in A_{j,L}}w_L(x)w_L(y)G(x,y),\qquad
Q_L(E_L)=C_{12}C_{34}/V_L^2.
\tag{TG9}
\]

If two deterministic domains contain their entire respective source windows, summing TG6 with the unchanged original tuple weights gives

\[
E_{Q_L}[\mathbf1_{\operatorname{Conf}(S_-,S_+)}\rho_B^2\mid E_L]
=\frac{C_{12}^{G[S_-]}C_{34}^{G[S_+]}}{C_{12}C_{34}}.
\tag{TG10}
\]

No \(V\)-factor remains in this conditional identity. Its original event mass is still TG9.

More generally, prescribe in advance a deterministic function of the four marks that produces finite disjoint domains \(S_-(\tau),S_+(\tau)\) containing the correct pairs. This choice is made without reading any parity or query record. Applying TG6 separately for each fixed tuple is valid. Its conditional Gaussian average is exactly

\[
\frac{1}{C_{12}C_{34}}
\sum_{\tau\in E_L}w_L(a)w_L(b)w_L(c)w_L(d)
 G_{G[S_-(\tau)]}(a,b)G_{G[S_+(\tau)]}(c,d).
\tag{TG11}
\]

The corresponding left side averages the tuple-specific confinement indicator and \(\rho_{B(\tau)}^2\). In general TG11 does not factor into two \(C\)'s from a single softened model. This is a disintegration over the original marks, not record-adaptive selection of a favorable perturbation. At fixed \(L\) there are finitely many tuples in \(E_L\), and every associated support is fixed and finite before the parity law is read.

On the same regular scale class used in P18, \(R=8L\) and NC3–NC6 give

\[
G(a,b),G(c,d)\ge m_R:=a_*\chi_R/R^3,
\quad Q_L(E_L)\ge p_0>0,
\quad m_R\ge a_*/(8L)^3.
\tag{TG12}
\]

The final inequality uses only \(\chi_R\ge G(0)=1\). It is deliberately weak and requires no pure-power correlation hypothesis. All uses of this common \(m_R,p_0\) remain on that same regular class.

For each tuple let \(\mathscr D_L(\tau)\) be a prescribed finite family of admissible domain pairs. If

\[
|\mathscr D_L(\tau)|\le M_L,\qquad
G_{G[S_-]}(a,b)G_{G[S_+]}(c,d)\le e^{-b_L}
\]

uniformly over its members and all \(\tau\in E_L\), then the ordinary union bound and the unchanged conditional tuple law give

\[
\boxed{
Q_L\!\left(\exists(S_-,S_+)\in\mathscr D_L(\tau):
 \operatorname{Conf}(S_-,S_+)\,\middle|\,E_L\right)
\le \min\{1,M_Lm_R^{-2}e^{-b_L}\}.
}
\tag{TG13}
\]

Consequently, the original unconditional probability of the complement within \(E_L\) is at least \(p_0-M_Lm_R^{-2}e^{-b_L}\). The precise sufficient entropy condition is

\[
b_L-\log M_L-2\log(m_R^{-1})\longrightarrow+\infty.
\tag{TG14}
\]

A more explicit sufficient condition is \(b_L-\log M_L-6\log L\to+\infty\), by TG12 and up to a fixed additive constant. No claim is made that all low-capacity random cores admit such a low-entropy domain family.

## 4. A finite bottleneck bound for the restricted two-point function

Here the graph \(D\) is any finite free ferromagnetic graph. For a fixed pair \(x,y\), let \(K_1,\ldots,K_k\) be pairwise edge-disjoint cutsets, each of which must be crossed by every \(x\)-to-\(y\) path in \(D\). Then

\[
\boxed{
G_D(x,y)\le
\prod_{j=1}^k\left(1-\exp[-2\sum_{e\in K_j}J_e]\right).
}
\tag{TG15}
\]

This uses the elementary finite FK representation, whose proof is included to keep the constants and direction explicit. Set \(q_e^{\rm FK}=1-e^{-2J_e}\), which is distinct from the NS padding parameter \(t_e^2\). Expanding the spin weight gives the free random-cluster distribution proportional to

\[
2^{k(\omega)}\prod_e(q_e^{\rm FK})^{\omega_e}(1-q_e^{\rm FK})^{1-\omega_e}.
\]

Given its clusters, independent fair signs on the clusters recover the zero-field Ising law; thus \(G_D(x,y)=P_{\rm FK}(x\leftrightarrow y)\). The conditional probability to open an edge, after all other edges are fixed, is \(q_e^{\rm FK}\) if its endpoints are already connected and \(q_e^{\rm FK}/(2-q_e^{\rm FK})\) otherwise. Both are at most \(q_e^{\rm FK}\). Conditional probabilities after only a preceding subset of edges has been read obey the same upper bound by averaging. Sequential independent uniforms therefore couple this FK configuration below independent Bernoulli edges of parameters \(q_e^{\rm FK}\).

The connection event requires at least one open edge in every \(K_j\). Under the independent comparison law these requirements are independent because the cutsets are edge-disjoint. The all-closed probability of \(K_j\) is exactly \(\prod_{e\in K_j}(1-q_e^{\rm FK})=\exp[-2\sum_{K_j}J_e]\), proving TG15. No association property of random-current total support is used.

At the actual uniform coupling \(\beta_c\), if each cutset has at most \(m\) edges, TG15 implies

\[
G_D(x,y)\le(1-e^{-2\beta_c m})^k
\le\exp[-k e^{-2\beta_c m}].
\tag{TG16}
\]

For a domain pair the two costs add. One may keep the sharper cost
\(-\sum_j\log(1-e^{-2\beta_c|K_j|})\) in TG13–TG14. The estimate is a deterministic finite-domain result; no planar crossing theorem, subcritical infinite-volume estimate, or unproved critical exponent is invoked.

## 5. Mark-adapted monotone tube geometry

For lattice endpoints \(a,b\), let \(\gamma=(\gamma_0=a,\ldots,\gamma_n=b)\) be any coordinate-monotone nearest-neighbor path: each coordinate changes only with its prescribed sign. Then \(n=|a-b|_1\). For an integer \(r\ge0\), define the finite tube

\[
S(\gamma,r)=\{z\in\mathbb Z^3:\operatorname{dist}_\infty(z,\gamma)\le r\}.
\tag{TG17}
\]

The path and the radius are prescribed from the four physical marks before querying. On \(E_L\), every such path for the first pair stays in the coordinate box of the first two windows, while a path for the second pair stays in the distant coordinate box of the last two. If \(r<L\), the two tubes are disjoint and each excludes the other pair's endpoints, for all sufficiently large \(L\). Also \(n\ge4L/5\).

Choose signs \(\epsilon_i\in\{-1,1\}\) for the coordinate changes, assigning either sign to a coordinate that does not change, and define

\[
\ell(z)=\sum_{i=1}^3\epsilon_i(z_i-a_i).
\]

Along \(\gamma\), \(\ell(\gamma_j)=j\). If \(z\in S(\gamma,r)\) has \(\ell(z)=j\in\{0,\ldots,n\}\), select \(\gamma_i\) within sup-distance \(r\). Then \(|i-j|\le3r\), and coordinate monotonicity gives

\[
|z-\gamma_j|_\infty\le4r,\qquad |z-\gamma_j|_1\le6r.
\tag{TG18}
\]

Every \(a\)-to-\(b\) path in the induced tube must cross each level edge set \(K_j=\{uv\in E(G[S]):\ell(u)=j,\ell(v)=j+1\}\), \(0\le j<n\). These cutsets are edge-disjoint. A vertex on level \(j\) lies in the sup-cube of radius \(4r\) about \(\gamma_j\); specifying two coordinates determines the third. Each such vertex has at most three edges pointing to level \(j+1\). Therefore

\[
|K_j|\le m(r):=3(8r+1)^2,
\]

and TG16 yields the completely explicit bound

\[
\boxed{
G_{G[S(\gamma,r)]}(a,b)
\le\exp\{-|a-b|_1e^{-6\beta_c(8r+1)^2}\}.
}
\tag{TG19}
\]

The constants are not optimized. For \(r=0\), Section 7 uses the exact path correlation instead.

A second elementary geometric fact makes TG19 useful for one physical core. If \(P\subseteq S(\gamma,r)\) is any connected set containing \(a,b\), choose an \(a\)-to-\(b\) path inside it. Its integer \(\ell\)-values pass through every \(j=0,\ldots,n\), since every nearest-neighbor step changes \(\ell\) by one in absolute value. TG18 gives a point of \(P\) within graph distance \(6r\) of each \(\gamma_j\). Every point of \(S\) is within graph distance \(3r\) of some \(\gamma_j\). Hence

\[
\boxed{S(\gamma,r)\subseteq\mathcal N_{9r}^{G}(P).}
\tag{TG20}
\]

This conclusion does not say that a random core is close to a chosen tube. It only applies on the event that the core is already entirely confined to that tube.

## 6. Original-law corridor exclusion and the near-core cost

Define

\[
b_r(L):=\frac45L\,e^{-6\beta_c(8r+1)^2}.
\tag{TG21}
\]

For each tuple in \(E_L\), prescribe a family of at most \(M_L\) pairs of coordinate-monotone paths, and use radius \(r<L\) tubes. TG13 and TG19 give, without any vanishing-defect assumption,

\[
\boxed{
Q_L(\text{both physical cores are confined to some prescribed tube pair}\mid E_L)
\le\min\{1,M_Lm_R^{-2}e^{-2b_r(L)}\}.
}
\tag{TG22}
\]

In particular, if for some fixed \(\varepsilon\in(0,1)\),

\[
6\beta_c(8r_L+1)^2\le(1-\varepsilon)\log L,
\qquad \log M_L=o(L^\varepsilon),
\tag{TG23}
\]

then this confinement probability tends to zero along the same regular class. This includes each fixed prescribed path pair and every polynomial-size tuple-indexed family at an admissible order-\(\sqrt{\log L}\) tube radius.

There is a stronger single-core conclusion if the hypothetical small-defect branch is retained. Write \(d_\alpha\) for the original-graph distance of the exposed cores, with \(d_\alpha=0\) on the joined branch. AB5 gives

\[
Q_L(d_\alpha\le q)\le p^{-q}\delta_L,
\qquad p=(\tanh\beta_c)^2,
\tag{TG24}
\]

for every fixed or chosen integer \(q\ge0\), separately at each scale. Consider the event that the physical component containing \(a,b\) is contained in \(S=S(\gamma,r)\). It then excludes \(c,d\), so it is an unjoined \(A_-\). If \(A_+\) enters \(S\), TG20 with \(P=A_-\) implies \(d_\alpha\le9r\). Otherwise the event is \(\operatorname{SepConf}(S)\), which TG8 and TG19 bound. Thus the failure of a one-domain hard cut to control the other core is paid by an explicit original near-core event.

Suppose that at each tuple there are at most \(M_L^-\) prescribed minus paths and \(M_L^+\) prescribed plus paths, all with the same radius \(r<L\). The same near-core event absorbs every unsafe member of the union, so its cost is paid once. Applying TG8 separately at each tuple and using TG12 gives

\[
\boxed{
\begin{aligned}
&Q_L(\text{at least one physical core is confined to one of its prescribed tubes}\mid E_L)\\
&\quad\le\min\left\{1,
(M_L^-+M_L^+)m_R^{-1}e^{-b_r(L)}
 +\frac{\delta_L}{p_0p^{9r}}\right\}.
\end{aligned}
}
\tag{TG25}
\]

Here the conditioning is still only on the original macro marks. In particular no near-core or noncollision conditioning changes the sampling law.

On a sequence within the same regular class with \(\delta_L\to0\), one can choose a deterministic radius \(r_L\to\infty\) satisfying TG23 and

\[
9r_L|\log p|\le\tfrac12\log(1/\delta_L).
\tag{TG26}
\]

For example take the largest nonnegative integer satisfying both displayed upper bounds; it tends to infinity. A zero \(\delta_L\) can be treated by the extended-value convention on the right, though the original positive finite-source diagonal events already give \(\delta_L>0\). If \(\log(M_L^-+M_L^+)=o(L^\varepsilon)\), TG25 tends to zero because its first term is bounded by a polynomial times \(e^{-(4/5)L^\varepsilon+o(L^\varepsilon)}\), and its second term is at most \(p_0^{-1}\sqrt{\delta_L}\).

Consequently both cores leave every member of their prescribed small-entropy corridor family with conditional probability tending to one on such a vanishing-defect branch. This is a genuine original-law spatial consequence. It is not a claim about every possible random tube, and the choice based on the scalar \(\delta_L\) is made before the record at that scale is sampled.

## 7. All coordinate-monotone exposed paths are already negligible

### 7.1 The direct macro-window bound

The zero-width case admits a stronger conclusion with no defect term and with every coordinate-monotone path summed. The induced nearest-neighbor graph on a coordinate-monotone path's vertex set is exactly a path: two vertices separated by \(j\) steps on it have lattice \(\ell^1\)-distance \(j\), so nonconsecutive vertices cannot form an induced chord. The free Ising correlation on this graph is exactly

\[
G_{G[\gamma]}(a,b)=t^{|a-b|_1},\qquad t=\tanh\beta_c.
\tag{TG27}
\]

This follows either by independent zero-field bond variables on a tree or by the unique sourced high-temperature parity and trivial even parity on a tree. If \(A_-\subseteq\gamma\), its connectivity and endpoints force \(A_-=\gamma\). Its disjoint partner automatically avoids \(\gamma\), so TG8 applies without adding the near-core event. At fixed endpoints there are at most \(3^n\) coordinate-monotone paths of length \(n=|a-b|_1\). Hence

\[
Q_t^\tau(A_-\text{ is a coordinate-monotone path})
\le\frac{(3t)^{|a-b|_1}}{G(a,b)}.
\tag{TG28}
\]

The adopted actual-model IP11–IP15 bound \(\beta_c<13/50\), whose precise source interface is recorded below, implies \(3t<39/50<1\). After the original macro source averaging,

\[
\boxed{
Q_L(\text{at least one exposed physical core is a coordinate-monotone path}\mid E_L)
\le2m_R^{-1}(39/50)^{4L/5}\longrightarrow0.
}
\tag{TG29}
\]

This statement uses no \(\delta_L\to0\) premise. On \(E_L\), a joined core cannot be such a path between the endpoints of either pair, since the other pair is far outside their coordinate box. All source tuples retain their original weights. This does not exclude all induced paths, all trees, or all low-branch-density NS cores; the coordinate-monotone restriction is essential to the \(3^n\) count used here.

### 7.2 Original-source cancellation removes the scale selection

The root agent proposed the following stronger averaging argument after reading the hard-cut candidate. The argument was independently checked by this draft's author and is included with that contribution attribution.

Work in the original infinite critical model, now without conditioning on \(E_L\). Let \(w\ge0\) have \(\|w\|_2<\infty\) and

\[
0<V_w:=\sum_{a,b}w_aw_bG(a,b)<\infty.
\]

These assumptions define the original normalized pair mixture; the Gaussian sources satisfy them. Let \(\mathsf M_-\) be the event that the exposed cores are unjoined and that the physical core containing \(a,b\) is a coordinate-monotone path from \(a\) to \(b\). Define \(\mathsf M_+\) for the other pair. Empty-charge pairs with repeated marks are included as zero-length paths. Set

\[
K_t:=\frac{8}{1-3t}<\infty,\qquad t=\tanh\beta_c<13/50.
\tag{TG30}
\]

Fix \(a,b\), and one monotone path \(\gamma:a\to b\) of length \(n\). On the unjoined event that \(A_-=\gamma\), both other marks are outside \(\gamma\), and \(A_+\) avoids it. TG8 before its final GKS step gives

\[
Q_t^{a,b,c,d}(A_-=\gamma,\ \text{unjoined})
\le\frac{t^nG_{G[\gamma^c]}(c,d)}{G_G(a,b)G_G(c,d)}
\quad(c,d\notin\gamma).
\]

Multiply by the original tuple weight \(w_aw_bw_cw_dG_G(a,b)G_G(c,d)/V_w^2\). The two source correlations cancel before any estimate is made. Summing over \(c,d\notin\gamma\), GKS gives

\[
\sum_{c,d\notin\gamma}w_cw_dG_{G[\gamma^c]}(c,d)\le V_w.
\]

Consequently, if \(N_{\rm mon}(a,b)\) is the number of coordinate-monotone paths between these endpoints,

\[
Q_w(\mathsf M_-)
\le\frac{1}{V_w}\sum_{a,b}w_aw_bN_{\rm mon}(a,b)t^{|a-b|_1}.
\tag{TG31}
\]

Translation invariance of this path count gives \(N_{\rm mon}(a,b)=N_{\rm mon}(b-a)\). Every coordinate-monotone path lies in one of the eight signed coordinate octants, where there are at most \(3^n\) step sequences of length \(n\). Paths on coordinate planes and the zero-length path are harmlessly overcounted. Thus

\[
\sum_{z\in\mathbb Z^3}N_{\rm mon}(z)t^{|z|_1}
\le8\sum_{n\ge0}(3t)^n=K_t.
\]

Cauchy–Schwarz gives \(\sum_a w_aw_{a+z}\le\|w\|_2^2\), so

\[
\boxed{
Q_w(\mathsf M_-\cup\mathsf M_+)
\le 2K_t\frac{\|w\|_2^2}{V_w}.
}
\tag{TG32}
\]

The simultaneous event has a quadratic version. For two specified disjoint monotone paths, use TG6: both induced-path correlations are powers of \(t\), and both original source-pair factors cancel after multiplication by the tuple weight. Dropping the disjointness restriction only enlarges the nonnegative sum and makes it a product. This proves

\[
\boxed{
Q_w(\mathsf M_-\cap\mathsf M_+)
\le K_t^2\left(\frac{\|w\|_2^2}{V_w}\right)^2.
}
\tag{TG33}
\]

These bounds concern unjoined **exposed** physical cores. They do not bound the event that a larger core merely contains a monotone path, and no joined record has been assigned an artificial pair of disjoint cores. No term involving \(\delta_w\) is needed for the events as defined.

All hard cuts used in deriving TG31–TG33 are finite and are passed to the actual infinite fixed-source law one at a time. Only afterward are the nonnegative sums over tuples and finite paths taken, by Tonelli. This avoids any uniform bound on \(\rho_B\) over an unbounded family of growing cuts. It also avoids exchanging outer exhaustion with a growing source scale.

For the original complete Gaussian define its lattice autocorrelation

\[
A_L(z)=\sum_x w_L(x)w_L(x+z),\qquad A_L(0)=\|w_L\|_2^2.
\]

Completing the square yields

\[
A_L(z)=e^{-|z|^2/(4L^2)}\sum_xe^{-|x+z/2|^2/L^2},\qquad
\frac{A_L(z)}{A_L(0)}\longrightarrow1
\quad\text{for each fixed }z,
\tag{TG34}
\]

where the last assertion follows from Gaussian Riemann sums as all real \(L\to\infty\). In particular, both sums divided by \(L^3\) tend to \(\pi^{3/2}\). The actual critical susceptibility diverges: for example the adopted Duminil-Copin–Panis Theorem 1.8 gives \(\sum_zG(z)^2=\infty\), and \(0\le G(z)\le1\) implies \(\sum_zG(z)=\infty\). Nonnegative summation and Fatou, or first retaining any fixed finite set of displacements, now show

\[
\boxed{
\frac{V_L}{\|w_L\|_2^2}
=\sum_zG(z)\frac{A_L(z)}{A_L(0)}
\longrightarrow\infty\qquad\text{as all real }L\to\infty.
}
\tag{TG35}
\]

Combining TG32–TG35 proves that the probability of either unjoined exposed physical core being coordinate-monotone tends to zero at **all real Gaussian scales**, and the simultaneous probability has the squared ratio bound. No pointwise power-law asymptotic, regular scale selection, positive macro-window event or vanishing fourth-defect hypothesis enters this final conclusion. It is still a theorem about one particular thin-core class, not a positive-capacity theorem.

### 7.3 The summable domain-family kernel

The root agent also suggested isolating the exact averaging mechanism, which applies beyond paths. For each ordered pair \(a,b\), let \(\mathscr F_{a,b}\) be a prescribed countable family of finite vertex sets containing \(a,b\). Define the nonnegative kernel

\[
K(a,b)=\sum_{S\in\mathscr F_{a,b}}G_{G[S]}(a,b).
\]

Families may contain only connected sets without loss for distinct endpoints; the sum is allowed to be infinite. If \(\mathsf F_-\) means that the two exposed physical cores are unjoined and \(A_-\in\mathscr F_{a,b}\), exactly the source cancellation in TG31 gives

\[
\boxed{
Q_w(\mathsf F_-)\le\frac1{V_w}\sum_{a,b}w_aw_bK(a,b).
}
\tag{TG36}
\]

For each fixed \(S\), the event \(A_-=S\) forces the other component to avoid \(S\), so it is covered by TG8. The \(c,d\) sum is bounded by \(V_w\) before summing \(S\). No component likelihood is renormalized within the family.

If the row sums of \(K\) are at most \(R_K<\infty\) and its column sums at most \(C_K<\infty\), Cauchy–Schwarz applied to the two factors \(\sqrt{K(a,b)}w_a\), \(\sqrt{K(a,b)}w_b\) gives

\[
\sum_{a,b}w_aw_bK(a,b)\le\sqrt{R_KC_K}\,\|w\|_2^2.
\tag{TG37}
\]

In particular a translation-covariant family with \(K(a,b)=k(b-a)\) and \(\sum_zk(z)\le\kappa\) has \(\sqrt{R_KC_K}\le\kappa\). For two potentially different families, write their Schur bounds as \(\kappa_-\), \(\kappa_+\). The two-domain version TG6, followed by dropping the disjoint-set restriction in a nonnegative sum, proves

\[
\boxed{
Q_w(\mathsf F_-\cup\mathsf F_+)\le(\kappa_-+\kappa_+)\frac{\|w\|_2^2}{V_w},\qquad
Q_w(\mathsf F_-\cap\mathsf F_+)\le\kappa_-\kappa_+\left(\frac{\|w\|_2^2}{V_w}\right)^2.
}
\tag{TG38}
\]

This is a quantitative criterion in terms of deterministic restricted-domain correlations. It does not assert that the kernel of all low-capacity domains is summable. TG30 is one explicitly summable instance.

### 7.4 Ambient induced paths with a small backward fraction

The collaborator `p20_residual_geometry` supplied the following extension and its explicit scalar gap, independently verified by the principal drafter. Retain only simple paths whose vertex sets induce exactly that path in the ambient cubic graph. Orient the path from its first physical source to its second and let \(n\) be its number of edges. Require that for at least one signed coordinate orthant at most \(n/32\) steps point against the orthant.

This restriction has an equivalent geometric expression. For signs \(\epsilon_i\in\{-1,1\}\), the number of backward steps is

\[
\frac{n-\epsilon\cdot(b-a)}2.
\]

Maximizing \(\epsilon\cdot(b-a)\) over the eight orthants yields \(|a-b|_1\), so the restriction is precisely \(n\le(16/15)|a-b|_1\). Zero-length paths are included. This equivalence does not allow induced chords to be ignored.

For an unjoined exposed core whose ambient induced graph is a path, the physical endpoints are indeed the graph endpoints. On the first core, the second exposed parity has no sources and must be empty on this tree; the first parity has boundary \(a\triangle b\), so its only possible odd edges form the unique \(a\)-to-\(b\) subpath. Every exposed positive edge in the component is one of these edges. Therefore the entire core is that subpath; a larger ambient induced path with unused tails cannot be its exposed vertex set. The repeated-pair case gives a singleton. The same reasoning applies to the other core.

For a fixed starting point and length \(n\), count all nearest-neighbor walks with the stated backward-step restriction, allowing repetitions and induced chords only in this upper count. Choose an orthant, the positions of the \(k\) backward steps, and one of three directions at every step. The count is at most

\[
8\,3^n\sum_{0\le k\le n/32}{n\choose k}.
\]

Since \(8^{-k}\ge8^{-n/32}\) on this range,

\[
\sum_{0\le k\le n/32}{n\choose k}
\le8^{n/32}\sum_{k=0}^n{n\choose k}8^{-k}
=8^{n/32}(9/8)^n.
\tag{TG39}
\]

Every allowed induced path still has exact restricted correlation \(t^n\). Thus the row sum of its domain-family kernel is bounded by \(8\sum_{n\ge0}\lambda^n\), where

\[
\lambda:=\frac{27t}{8}\,8^{1/32}<1.
\tag{TG40}
\]

The strict gap follows without a numerical critical estimate beyond the adopted IP15 certificate. Indeed, \(t<13/50\) gives

\[
\lambda^{32}<8(351/400)^{32}<8(9/10)^{32}
<\frac{2048}{6561}<\frac12.
\]

For the penultimate inequality use the exact rational inequality \((9/10)^4=6561/10000<2/3\) and take its eighth power. The family is translation covariant and symmetric under reversal, so the column sum has the same bound. Set \(K_*:=8/(1-\lambda)\). If \(\mathsf P_\pm\) are the events that the corresponding unjoined exposed physical cores are ambient induced paths satisfying this backward-step restriction, TG38 yields

\[
\boxed{
Q_w(\mathsf P_-\cup\mathsf P_+)\le2K_*\frac{\|w\|_2^2}{V_w},\qquad
Q_w(\mathsf P_-\cap\mathsf P_+)\le K_*^2\left(\frac{\|w\|_2^2}{V_w}\right)^2.
}
\tag{TG41}
\]

Both probabilities therefore tend to zero for the complete Gaussian at all real scales by TG35. This excludes all such nearly shortest ambient induced path cores, including an unrestricted number and location of their small fraction of backward steps. It does not exclude all induced paths with arbitrary stretch, all trees, or all low-capacity connected sets. If chords are present in the ambient induced graph, its correlation can exceed \(t^n\), and the proof does not apply merely because the exposed odd edges themselves trace a path.

## 8. Capacity boundary and comparison with the existing support budget

The new confinement identity removes the physical-core allocation ambiguity from this use of the activity law. Zero activity across a deterministic finite boundary has an exact geometric meaning for the two exposed cores, including the early-balanced stopping rule. The comparison remains at the original source normalization. The mark-indexed version pays source averaging explicitly, and TG14 / TG23 / TG25 pay the family entropy and the near-core probability explicitly. TG31–TG41 further show that for the explicitly summable path classes the exact original source cancellation pays the entire endpoint sum and removes scale selection altogether.

It still does not establish the missing active-pool mean from AB13 or the NC17 joint capacity-retention lower bound. Escaping a slowly widening prescribed corridor is compatible with a long, folded, or branching thin set. The proof supplies no normalized positive measure on each random core with a full-critical \(G\)-energy of order \(m_R\). There is no covering theorem putting every low-capacity random core inside a family whose entropy obeys TG14. The theorem also supplies no lower comparison for the same record's \(G_{H_\alpha}\) and no control of the covariance-retention factor \(1-\lambda_*\). The restricted correlations in TG6/TG8 are comparison-model upper bounds, not a replacement for the actual residual covariance. Padding-dependent port statistics are absent from this draft; no AT18 Bernoulli likelihood is discarded in a formula that contains one.

The existing [low-branching support budget](low-branching-support-budget.md), especially LB4 and LB21a, already excludes an entire fixed low induced-branch-density family for its original bulk law, including cyclic supports. Its object is a **complete sourced-plus-vacuum component** and its plane-reference/bulk likelihood, with the source and selected-scale conventions written there. The present object is a partially exposed component under the original Gaussian two-sourced-current synchronous NS law. NS7 specifically permits source-free loops of the other color to be absorbed, and does not identify these cores with the complete component in LB. No LB probability statement is transferred merely by renaming the component. The present result does not claim a broader geometric class or historical priority over that budget; it gives a separate, explicitly proved estimate in the law that now appears in AB13, with its all-real-scale monotone-path subcase stated separately from the regular-scale corridor bounds.

The same distinction applies to the earlier thermal mechanism credited by AT to the SH3/SH5 intake. The hard-cut argument is a bounded-support endpoint and geometric application of AT's established reweighting, not a claim of inventing thermal tilting, domain restriction, the FK comparison, or a generic union-bound method.

## 9. Actual reading and proof provenance

The root repository `AGENTS.md` was read; `AGENTS2.md` was not read. No peer unit was modified. No remote write, commit, or publication verification was performed by this author. No numerical test is used in this draft: the finite hard-cut endpoint, event equivalence, FK domination, tube level-set count and entropy sum are proved explicitly above. The inherited IP rational certificate was not rerun here.

The following are the actual reading scope and SHA-256 identities in the materialized snapshot. Historical ancestor audits are inherited only where expressly stated, not claimed as fresh full readings.

| Input | Actual reading this draft | SHA-256 |
|---|---|---|
| `work/ns-parity-activity-tilt.md` | Entire AT1–AT27 manuscript, including finite-support infinite passage, macro normalizer, padding restriction and source ledger | `8fb6a3bdf367bc8689e2da9639869ac67c3805e05854cf4bfe6655c72cb92960` |
| `work/review-ns-parity-activity-tilt.md` | Entire independent review; its earlier primary-paper and finite-checker work is not claimed as this author's execution | `d8301ff1536e7294944c856e4b90d18f3627248e000311e14676ca0362319804` |
| peer 3.3.4 `work/native-two-parity-stopping-batch14.md` | NS1–NS13 including the full common-query cylinder/core/padding proof; complete §6 fixed-source/full-Gaussian passage. NS14–NS20 and their HP/CK ancestor proof chain are not fresh inputs here | `495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911` |
| `work/ns-active-boundary-padding-interface.md` | §§1–7, particularly AB4–AB6 and AB12–AB19; checked §9's finite-record scope. The record-surgery construction is not used | `6b56cdf259e2988d473d0bbc686895bbc18734183407439c5e9dff74f86bc06c` |
| `work/ns-critical-transversal-obstruction.md` | §§1–3, NC1–NC6a, and NC14–NC17 with surrounding qualification; the critical cylinder and full undeleted-line prediction proof were not re-audited for this draft | `62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2` |
| `work/low-branching-support-budget.md` | Entire manuscript, LB1–LB27 and scope/source section, for the law and geometry comparison; its complete-component theorem is not a premise for TG1–TG29 | `0400ba6c94e097961e3ebb8eee61d737e16b59c94549b90291429cff7f7683bc` |
| `work/induced-path-likelihood-budget.md` | §4 and the start of §5, IP11–IP16, including the actual Hamiltonian convention, Gaussian tail and exact rational certificate interface. The primary FSS theorem audit and 1,024-term checker result are adopted from this frozen proof; neither was freshly rerun | `af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac` |

A bounded text scan of the five immediate AT/AB/NC/NS/SH input manuscripts found no matching `confinement`, `hard cut`, `bottleneck`, `cutset` or domain-restriction heading. This was only a local orientation check, not a search establishing priority or absence elsewhere in the repository or literature.

For the finite FK source convention, the primary-author exposition by H. Duminil-Copin and S. Smirnov, [*Conformal invariance of lattice models*](https://www.ihes.fr/~duminil/publi/2011smirnovduminil.pdf), was opened directly: §3.1's finite FK density and §3.2, Proposition 3.8 and Corollary 3.9, including the proof on printed page 230 (PDF page index 17). Only the arbitrary-finite-graph Edwards–Sokal identity is used. No planar duality, planar critical threshold, or planar crossing theorem from that document is transferred to three dimensions. The one-edge conditional bound and independent-edge cutset estimate needed here are directly reconstructed in §4.

For TG35, H. Duminil-Copin and R. Panis, [*New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions*, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), was freshly opened at the model definition (1.1)–(1.3), the statement of Theorem 1.8 and its complete short displayed proof (1.35)–(1.41). The theorem applies to the nearest-neighbor zero-field free-exhaustion state used here. Its main Theorem 1.2 / Theorem 1.3 and their earlier ancestor chains are adopted theorem inputs, not claimed as freshly re-proved in this draft. Only the consequence \(\sum G^2=\infty\Rightarrow\sum G=\infty\) is needed for TG35.

Contribution boundaries: the finite-cut/domain identity, mark-indexed formulation, FK bottleneck calculation, tube geometry and regular-scale bounds TG1–TG29 were developed by this draft's author after discussion with the root agent about admissible mark-dependent choices. The exact original-source cancellation, all-real-scale strengthening and abstract domain-family kernel TG30–TG38 were proposed by the root agent; the author independently checked the cancellation, repeated-source convention, two-core product, Tonelli order, Schur bound and Gaussian argument before writing them above. The small-backward-fraction ambient induced-path extension and explicit constant in TG39–TG41 were proposed by `p20_residual_geometry`; the principal drafter checked those formulas and supplied the short equivalence with path stretch and the physical-endpoint explanation. Both collaborators who supplied these mathematical contributions are contributors to the final paper, even where they also cross-checked other sections. Their cross-checks are not labeled as the final independent non-author review of this entire manuscript.

All original O1–O5 remain open. The next unproved input for this route is an original-law estimate that forces substantial two-core positive capacity, followed by same-record residual covariance retention; the confinement estimates above do not supply those missing assertions.
