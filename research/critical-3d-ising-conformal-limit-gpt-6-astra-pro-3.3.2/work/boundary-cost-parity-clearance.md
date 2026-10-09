# Actual FK boundary cost as a middle-current parity event

Ising 3.3.2, proposed batch88. Research date: 2026-10-09 UTC. Authors: batch88_boundary and root. Source checkpoint: 9e3c4db3b879bb5690167c51f7c30336b57948de. This is a new scratch author manuscript; no published own or peer file is modified. The original non-Gaussian conformal scaling-limit problem remains OPEN.

## 1. Result and scope

The actual FBR completion cost, after keeping the direct K-to-exterior edges explicit, is a restricted-switching probability in a specified pair of vacuum currents. The event requires an even K-cut entrance count in every positive-support component of the middle graph. Every offending middle component also has an odd exterior-cut entrance count, and the number of offending components is even. Failure therefore requires at least two such middle channels. This is an exact representation retaining the cancellation within the mixed edge covariance; it does not replace that covariance by a product of original two-point functions.

An immediate sufficient certificate for a bounded actual cost is positive probability of at most one middle component touching both active cut sets, together with a bounded number of direct K-to-exterior edges. The manuscript proves the representation and its source-preserving averaged form. It does not prove a uniform positive probability for this certificate, an original root-mass confinement bound, or a Binder floor. The restricted-switching counting method itself is standard; the claimed addition is its cost-specific three-region event and the explicit two-channel test, with the original FK mass law and common-edge normalization intact.

## 2. Finite graph, actual ratio and the common edge

Let H be a finite induced cubic graph containing the finite induced set A, with zero field, free boundary, and finite nonnegative couplings J_e. Fix a positive-probability root set K contained in A, containing the physical root 0. Put D=A minus K and O=H minus A. Use the normalized spin/vacuum-current partition

\[
Z_F=2^{-|V(F)|}\sum_{\sigma}\exp\!\left(\sum_{e\in E(F)}J_e\sigma_{e_-}\sigma_{e_+}\right)
=\sum_{\partial n=\varnothing}\prod_{e\in E(F)}\frac{J_e^{n_e}}{n_e!}.
\tag{BPC1}
\]

Isolated vertices contribute one; every graph can therefore be placed on the common finite vertex set V(H). There are three disjoint cross-edge sets

\[
\mathsf a=E(K,D),\qquad \mathsf b=E(D,O),\qquad \mathsf c=E(K,O),
\quad
E_0=E(K)\cup E(D)\cup E(O),
\quad
J_{\mathsf c}=\sum_{e\in\mathsf c}J_e.
\tag{BPC2}
\]

Let H^\circ have edge set E_0 union mathsf a union mathsf b: only mathsf c is removed. The graph with edge set E_0 is denoted H_0. It has the three genuine free induced blocks K,D,O. Empty blocks are allowed, with partition one.

Write mu_H(K) and mu_A(K) for the exact physical q=2 FK root-set probabilities. FBR5 gives, on positive mu_A support,

\[
s_A^H(K)=\frac{\mu_H(K)}{\mu_A(K)}
=e^{-J_{\mathsf c}}\frac{Z_AZ_{H\setminus K}}{Z_HZ_D},
\qquad L_A^H(K)=-\log s_A^H(K).
\tag{BPC3}
\]

The exponential is the actual physical-FK factor. It cannot be absorbed into the current partition ratio or omitted. Set

\[
q_H(K)=\frac{Z_AZ_{H\setminus K}}{Z_{H^\circ}Z_D},\qquad
B_H(K)=\log\frac{Z_H}{Z_{H^\circ}}.
\tag{BPC4}
\]

Then, algebraically,

\[
L_A^H(K)=J_{\mathsf c}+B_H(K)-\log q_H(K),
\qquad 0\le B_H(K)\le J_{\mathsf c}.
\tag{BPC5}
\]

The last two bounds follow by interpolating only mathsf c: the derivative is a sum of J_e times genuine two-point correlations in [0,1]. Both inequalities retain the fixed ferromagnetic law; no translated original G is used. The proof below also gives 0<q_H(K)<=1. Thus BPC5 handles common edges first. When mathsf c is empty, B_H=J_mathsf c=0 and the exact cost is simply -log q_H. When common edges exist, that simplification is unavailable.

## 3. The finite restricted-switching identity

Sample independently

\[
n\sim\mathbf P_{H^\circ}^{\varnothing},\qquad
m\sim\mathbf P_{H_0}^{\varnothing},\qquad N=n+m.
\tag{BPC6}
\]

The probability of a current n with empty source is its absolute factorial weight in BPC1 divided by the corresponding Z. Extend each current by zero to absent edges. In particular m is zero on both cross-edge sets. Let mathcal U_D(N) be the connected components of the graph on all vertices of D with edges e internal to D for which N_e>0. Isolated D vertices are components. Write e_D for the unique D endpoint of a cross edge in mathsf a or mathsf b. For U in this finite component list, define

\[
\alpha_U(n)=\sum_{\substack{e\in\mathsf a\\ e_D\in U}}n_e\pmod2,
\qquad
\gamma_U(n)=\sum_{\substack{e\in\mathsf b\\ e_D\in U}}n_e\pmod2,
\quad
\mathcal E_K=\{\alpha_U(n)=0\text{ for every }U\in\mathcal U_D(N)\}.
\tag{BPC7}
\]

Each cross edge has exactly one endpoint in D, so the incidence convention in BPC7 counts it once. The values alpha and gamma are in {0,1}; integer multiplicities enter before reducing modulo two.

The exact identity is

\[
\boxed{
q_H(K)=\mathbf P_{H^\circ,H_0}^{\varnothing,\varnothing}(\mathcal E_K).
}
\tag{BPC8}
\]

Here the first current on D is the restriction of a full H^circ vacuum current. Its D sources are induced by its cut counts. It is not an independent D-vacuum current. The second current does restrict to a genuine D-vacuum current, independently of its K and O blocks. Replacing the first restriction by another D-vacuum would change BPC8.

### 3.1. Counting all integer multiplicities

The following counting proof establishes BPC8 without a finite-current cutoff. For a fixed total current N on H^circ with empty total source, replace every base edge e in E_0 by N_e distinguishable parallel copies. Let L_0=sum_{e in E_0}N_e, and let k_0 be the number of connected components of this base multigraph, including isolated vertices of V(H).

For any prescribed vertex parity S, the number of subsets of these copies with odd-degree set S is zero unless every base component meets S evenly. When that condition holds, the number is

\[
2^{L_0-|V(H)|+k_0}.
\tag{BPC9}
\]

To check the claim, work component by component over the field with two elements. A connected component with v vertices has incidence rank v-1: a spanning tree has that rank, and every incidence column has even total sum. Its incidence image is exactly the even vertex vectors. The kernel therefore has dimension equal to the number of copies minus v plus one. Summing those dimensions over components proves BPC9. Its exponent is nonnegative. Edges with J_e=0 have N_e=0 in every contributing term and cause no exception.

In the product Z_{H^circ}Z_{H_0}, every cross-edge count belongs to the first current. The base copies assigned to the second current must form an even subgraph. This choice always exists, since the empty choice is allowed. Its number is BPC9 with S empty; the first current is then even because the total current is even.

In the product Z_{E_0 union mathsf a}Z_{E_0 union mathsf b}, all mathsf a copies instead belong to the first current and all mathsf b copies to the second. The base copies of the first current must have vertex source

\[
S_{\mathsf a}=\partial(N|_{\mathsf a}).
\tag{BPC10}
\]

Their number is the same BPC9 if each base component meets S_mathsf a evenly, and is zero otherwise. Once the first current is even, the second is even because their total N is even. For each edge, the binomial factor counting copy choices reproduces precisely the factor from splitting its factorial weight:

\[
\frac{J_e^{r}}{r!}\frac{J_e^{N_e-r}}{(N_e-r)!}
=\frac{J_e^{N_e}}{N_e!}\binom{N_e}{r}.
\tag{BPC11}
\]

Consequently the two partition products, at each total N, have equal nonnegative weight when the parity condition holds, while the second product has zero weight otherwise. All totals can be summed by Tonelli.

To localize that condition, every base component lies wholly in K, D, or O. A component in K has only mathsf a cross edges; summing the even total-current degrees over it shows that its mathsf a parity is already even. A component in O has no mathsf a incidence at all. The remaining conditions are exactly alpha_U=0 for the D components in BPC7. Finally

\[
\frac{Z_{E_0\cup\mathsf a}Z_{E_0\cup\mathsf b}}
{Z_{H^\circ}Z_{H_0}}
=\frac{(Z_AZ_O)(Z_KZ_{H\setminus K})}
{Z_{H^\circ}(Z_KZ_DZ_O)}
=q_H(K).
\tag{BPC12}
\]

This proves BPC8, with every factor normalized on the same vertex set. No factor of two from a free block color survives the cancellation.

### 3.2. The exact formula before removing common edges

Alternatively sample n from vacuum(H), retain m from vacuum(H_0), and define the zero-common-edge event Z_mathsf c={n_e=0 for all e in mathsf c}. Conditional on that event, n has exactly vacuum(H^circ), since its absolute current weight factors and the removed counts vanish. Its probability is Z_{H^circ}/Z_H. Therefore

\[
\boxed{
e^{-L_A^H(K)}
=e^{-J_{\mathsf c}}
\mathbf P_{H,H_0}^{\varnothing,\varnothing}
\bigl(\mathcal Z_{\mathsf c}\cap\mathcal E_K\bigr).
}
\tag{BPC13}
\]

The middle components in this formula still use N=n+m restricted to E(D). The parity event is evaluated on the zero-common-edge event. Without that event, the even-number conclusion in the next section need not hold: an odd number of mathsf c current units can supply an odd total mathsf a parity. This is why the common edge is separated explicitly rather than treated as one more middle channel.

## 4. Two middle channels are necessary for failure

Return to BPC6, where mathsf c has been deleted. For every U in mathcal U_D(N), sum the even degrees of N over U. Internal edge counts occur twice, and there is no positive N edge between distinct middle components. Thus

\[
\alpha_U=\gamma_U.
\tag{BPC14}
\]

Every offending U therefore has an odd number of current units on each cut. Let

\[
Q_K(n,m)=\#\{U\in\mathcal U_D(N):\alpha_U=1\}.
\tag{BPC15}
\]

Summing the even degrees of n over all of K shows sum_{e in mathsf a}n_e is even. That sum has parity equal to sum_U alpha_U. Hence Q_K is an even nonnegative integer, and

\[
\mathcal E_K=\{Q_K=0\},\qquad
\mathcal E_K^c=\{Q_K\ge2\}.
\tag{BPC16}
\]

This uses the parity of complete current counts, not the number of geometrically incident cut edges. Define a coarser nonnegative integer

\[
M_K(n,m)=\#\left\{U\in\mathcal U_D(N):
\sum_{\substack{e\in\mathsf a\\e_D\in U}}n_e>0,
\quad
\sum_{\substack{e\in\mathsf b\\e_D\in U}}n_e>0
\right\}.
\tag{BPC17}
\]

The symbol e_D denotes the unique D endpoint. An odd entrance count is positive, so Q_K<=M_K. Consequently

\[
\{M_K\le1\}\subset\mathcal E_K,\qquad
q_H(K)\ge\mathbf P(M_K\le1)
\ge\left[1-\tfrac12E\{M_K(M_K-1)\}\right]_+.
\tag{BPC18}
\]

All expectations in BPC18 use the same pair BPC6. The last step is the elementary inequality 1_{M>=2}<=M(M-1)/2. Another sufficient estimate is q_H>= [1-EQ_K/2]_+, using BPC16. None of these channel moments is estimated here. The event M<=1 is sufficient only; even positive counts may create two or more touching components while every alpha remains zero.

Combining BPC5 and BPC18 gives the true-cost certificate

\[
\boxed{
\mathbf P_{H^\circ,H_0}^{\varnothing,\varnothing}(M_K\le1)\ge\eta>0
\quad\Longrightarrow\quad
L_A^H(K)\le2J_{\mathsf c}-\log\eta.
}
\tag{BPC19}
\]

This is a different certificate from bounding the original-G Lebowitz sum: its current law retains both actual cut geometries and the middle parity. It is also a conditional certificate, not a proved positive-quantile estimate on random K.

## 5. Fixed-domain passage to the original critical model

Now use the prescribed nearest-neighbor critical cubic coupling beta_c and physical FK parameter p=1-exp(-2 beta_c), q=2. For every real s>=0 use B_s={x in Z^3: |x|_infinity<=floor(s)}. First fix finite A=B_T and a supported K. Let H increase through genuine free boxes containing A and all its neighbors. The sets mathsf a, mathsf b, mathsf c and E(D) are fixed and finite once the box is large enough. Every event in BPC7 and BPC13, and the variables Q_K,M_K, depend only on counts on that fixed finite list. The current on O is never explored to its infinite component.

Here is a direct local convergence argument adequate for these vacuum currents. For a fixed finite edge list F in either of the two graphs, put z_e in [0,1]. Its current probability generating function is

\[
E\prod_{e\in F}z_e^{n_e}
=\frac{Z(J_ez_e\text{ on }F; J\text{ elsewhere})}{Z(J)}
=\left\langle\exp\!\left(\sum_{e\in F}(z_e-1)J_e\sigma_{e_-}\sigma_{e_+}\right)\right\rangle_J.
\tag{BPC20}
\]

The right side is a bounded function of finitely many spins. Its free-volume limit exists in the graph with the stated fixed edge deletions. Indeed zero-field even spin moments increase along free volumes by GKS, odd moments vanish, and the finite spin laws are determined by those moments. Also the mean count on e equals J_e times the two-point correlation of its endpoints and is at most J_e, so the vector of finitely many counts is uniformly tight. Every subsequential count limit has the generating function limit in BPC20; probability generating functions determine a probability law on a finite product of nonnegative integers. Thus the local count vector converges to a unique law. On this countable state space, convergence of point masses and total mass yields total variation convergence. Independent products of the two current laws converge locally as well.

It follows that the finite probabilities and bounded channel moments pass to the actual limiting pair. In particular

\[
q_T(K):=\mathbf P_{\mathbb Z^3\setminus\mathsf c,H_0}^{\varnothing,\varnothing}(\mathcal E_K)
=\lim_{H\uparrow\mathbb Z^3}q_H(K).
\tag{BPC21}
\]

The notation H_0 in this infinite formula means the induced K, D and O blocks, each in its actual free state. It does not denote an infinite partition function. Bounds obtained by adding the finite mathsf a edges show q_H>=exp(-sum_{e in mathsf a}J_e): the log partition increment in the coupled D-plus-O graph is at most that sum, while the corresponding increment in the isolated D graph is nonnegative. Together with q_H<=1 from BPC8 this gives a strictly positive fixed-K lower bound and justifies the logarithm in the limit.

The finite B_H also has a limit B_T(K): interpolate only the finitely many mathsf c edges and pass its bounded local correlation integral to the limit. Therefore, using the already established FBR fixed-domain probability ratio,

\[
\boxed{
L_T(K)=\beta_cN_T(K)+B_T(K)-\log q_T(K),
\qquad 0\le B_T(K)\le\beta_cN_T(K),
}
\tag{BPC22}
\]

where N_T(K)=|mathsf c| is exactly FBR/NBB's number of outer edges incident to K. BPC13–19 hold in these local limiting laws. Their passage does not require absence of an infinite component in a sum of currents, whole-current total variation convergence, a moving observation window, or a simultaneous outer-volume/source-scale limit. After this fixed-(T,K) passage, the growing-scale statements below may be formulated.

## 6. The unchanged free root-mass law and its remaining estimate

Let phi and G be the prescribed infinite critical free FK law and spin two-point function. Put chi_R=sum_{x in B_R}G(0,x) and define the original probability nu_R by dnu_R=W_R(K(0))dphi/chi_R. For real R>=1 and T>=R, use the unchanged finite-free FK law from FBR25/NBB2:

\[
W_R(K)=|K\cap B_R|,\quad
\chi_{R,T}^{\rm f}=E_{\phi_{B_T}^{\rm f}}W_R(K_T),\quad
d\nu_{R,T}^{\rm f}=\frac{W_R(K_T)}{\chi_{R,T}^{\rm f}}\,d\phi_{B_T}^{\rm f},
\quad
\delta_{R,T}=1-\chi_{R,T}^{\rm f}/\chi_R.
\tag{BPC23}
\]

Define the probability experiment Pi_{R,T} by first sampling K from this exact nu_free, then sampling the pair of vacuum currents in BPC21 conditional on that K. The first graph has only the direct K-to-exterior edges removed; the second graph has all three cross-edge sets removed. This is a new explicitly specified test experiment for the already existing cost. It is not an assertion that the sampled FK root set is a current component, and not an identification with FRA's sourced-current attachment law or HLE's proper four-source law.

FBR26 and BPC22 give

\[
\begin{split}
\nu_R(K(0)\subset B_T)
&=(1-\delta_{R,T})
E_{\nu_{R,T}^{\rm f}}
\left[e^{-\beta_cN_T(K)-B_T(K)}q_T(K)\right]\\
&\ge(1-\delta_{R,T})
E_{\Pi_{R,T}}
\left[e^{-2\beta_cN_T(K)}1_{\{M_K\le1\}}\right].
\end{split}
\tag{BPC24}
\]

In particular, for every finite n_*>=0 and p_*>0,

\[
\Pi_{R,T}(N_T(K)\le n_*,\ M_K\le1)\ge p_*
\quad\Longrightarrow\quad
\nu_R(K(0)\subset B_T)
\ge(1-\delta_{R,T})e^{-2\beta_cn_*}p_*.
\tag{BPC25}
\]

The event on the left does not condition or renormalize the FK law; its probability is in the full specified experiment. A version isolating a moment budget is

\[
\Pi_{R,T}(N_T\le n_*,M_K\le1)
\ge
\Pi_{R,T}(N_T\le n_*)
-\tfrac12E_{\Pi_{R,T}}
\left[1_{\{N_T\le n_*\}}M_K(M_K-1)\right].
\tag{BPC26}
\]

These are not new abstract Laplace/quantile equivalences; that mechanism is already FBR27. Their additional content is the concrete middle-current channel whose probability or factorial moment would suffice. At fixed sufficiently large c and T=cR, the existing FBR24 bound delta<=C/c pays the deterministic covariance prefactor. No SQ or vanishing Binder premise is needed for BPC24–26 themselves. No uniform positive left side of BPC25, uniform channel moment in BPC26, or positive supported-K sector is proved here.

## 7. Analytic calibration and the entropy limit

Consider the induced four-edge square with vertices k,u,o,v in cyclic order, K={k}, D={u,v}, O={o}, and one coupling J>0 on every edge. The direct set mathsf c is empty and H_0 has no edges. With t=tanh J, the elementary even-subgraph expansion gives

\[
Z_H=(\cosh J)^4(1+t^4),\qquad
Z_A=Z_{H\setminus K}=(\cosh J)^2,
\qquad
q_H(K)=\frac1{1+t^4}.
\tag{BPC27}
\]

Every sourceless current on the square has all four edge parities equal. The all-even sector has total weight (cosh J)^4; the all-odd sector has total weight (sinh J)^4. Its two middle components are the singletons u and v. The all-odd sector has Q_K=2 and fails the event, while the all-even sector has Q_K=0. This reconstructs BPC8 directly and checks its normalization without enumeration or a multiplicity cutoff.

The full current support in the all-odd sector is only one connected component. Counting full-graph components would therefore miss the two distinct middle channels. Conversely the current assigning count two to every square edge has M_K=2 but Q_K=0, with positive weight. It confirms that M<=1 is not equivalent to the exact event.

For the single direct edge k--o, with K=A={k} and D empty, the same formulas reduce to q=1 and

\[
e^{-L}=e^{-J}/\cosh J=1-\tanh J.
\tag{BPC28}
\]

This is the already known FBR31 pendant normalization, used as a check of the common-edge factor, not claimed as a new example. In current terms the remaining probability in BPC13 is exactly the probability of zero count on that edge, 1/cosh J.

Replacing the channel statistic by the number of colors of a fully merged FK cluster, or bounding the interaction by one cluster color's Shannon entropy, would require a further comparison not supplied here. BPC27 identifies the needed middle decomposition. More generally the exact event in BPC8 depends on current parity, and no conditional law making those parities independent or uniformly distributed has been established. A small entropy by itself does not force the all-zero parity vector to have positive mass: the reference atom must be controlled. Accordingly this manuscript supplies no unproved color-entropy bound and does not claim that a fixed number of full-graph components pays the cost.

The pure entropy rewriting of FBR is also insufficient. If P=nu_free and Z=E_P exp(-L), the normalized contained law has density exp(-L)/Z relative to P; hence D(P||P_cont)=E_P L+log Z. This identity alone supplies no bound for either E_P L or -log Z. BPC8 instead gives a different finite event whose actual probability could be estimated, but that new geometric estimate remains open.

## 8. Source, contribution and exact reading scope

All repository sources below were fetched at 9e3c4db3b879bb5690167c51f7c30336b57948de. Their old proofs and reviews were not edited. Current ENTRY was read in its complete current batch87 section, the adjacent batch85/86 continuation, objective, research-direction and work instructions; the very large historical middle was not claimed as a new complete read. Root AGENTS.md was read in full; AGENTS2.md was not read.

| Source | Exact Git blob | Actual reading and use |
| --- | --- | --- |
| own work/fk-root-mass-boundary-remainder.md | b2aac4ce2837e5819dd7662f3d374d09bf049031 | Complete body read. FBR1–7 supplies the exact physical-FK ratio; FBR19–26 supplies the original fixed-domain passage, mass bias and containment identity; FBR24 supplies the already paid covariance prefactor. FBR31's pendant identity is reused explicitly. No new review vote is assigned to the old proof. |
| own work/fk-cut-edge-response-and-boundary-density.md | a7c5b53b65038c8622b00f07b9a0700e39e3014c | Complete body read. NBB7–10 supplies the same actual cut-interpolated cost; NBB27–30 fixes the lost-cumulant issue and the positive-quantile boundary. Its finite-energy majorant theorem is not a premise of BPC8. |
| own work/fk-boundary-majorant-quantile-obstruction.md | 05cdc4bbe256de6bb279d48c01e6a02644386ab2 | Complete body read for method scope and actual-root-support convention. None of its SQ estimates is used in the new switching identity. |
| unit 3.3.3 work/root-mass-fk-moments-and-current-attachment.md | 9a21a9b4703d41a7cdc7432317b9fa58ca84cf5c | Complete body read. Its original FK bias and distinct sourced-current/complement experiment were checked to prevent a law substitution. Its current-to-FK coupling and arm criteria are not new premises. |
| unit 3.3.9 work/boundary-scale.md | 8b43886278ba9d2129945e87e7a6e660b38796e9 | Complete body read, including BS11–19 behind FBR24. The original primary CJN and Aizenman–Duminil-Copin papers were not freshly read; no new whole-primary review is claimed. No BS field-law transfer is adopted in this manuscript. |
| unit 3.3.8 work/contact-mass-batch-03.md | 579875774d753b5961f78855a62c59a88dc896ed | Complete body read. The native spin-grid consequence and the independent geometry remainder remain distinct from BPC24. No new estimate of that remainder is asserted. |
| plain pro work/partition-ratio-second-moment.md | 93a1a215c56a39cb3b3ad189341e85f56cd30c97 | Opening and Sections 1–2 read for deduplication and scope. Its squared induced-partition ratio uses a different source-averaged pair of completed components. It is not adopted as a current-law identity here. |
| unit 3.3.5 work/single-positive-component-capacity.md | 950e634ffc6b50741c7e857a4304aa2934ba6e39 | Opening and Section 2 read for the existing partition-supermodularity/completion mechanism. Its source-capacity and SQ conclusions are not premises. |

The source pin checks show that FBR, BMQ and NBB are the same published bodies carried through the subsequent own batch87. A bounded local text search and a GitHub code search returned no additional cost-specific parity representation; the remote search marked its results incomplete. This is not an exhaustive repository-priority claim. The standard random-current switching count is reconstructed above in full rather than represented as a new general switching theorem.

Batch88_boundary derived the finite constrained-copy count, its localization to D, the even number of offending middle components, the common-edge event, the local generating-function passage and the averaged same-law criterion. Root proposed organizing the actual covariance as a three-block interaction free energy and seeking a cluster-count certificate; root also proposed the four-edge-square calibration and required the explicit first-current restriction/source distinction. Those suggestions contributed to the manuscript and are credited as coauthorship. Neither author supplies an independent review vote. The complete frozen body is to receive a separate full nonauthor review.

No simulation, finite-graph enumeration, symbolic model calculation, critical-value fitting, formal checker or mathematical program was run. The only computations used for publication preparation are file identities, which are not proof checks. All model statements are the finite analytic derivation and its fixed-domain limiting proof above. The unresolved mathematical estimate is the actual moving-K middle-channel probability in BPC25, or a less restrictive bound on the exact parity-clearing probability in BPC8. The original pure-power normalization, full-real-mesh field-law selection, non-Gaussian amplitude and complete OS/Möbius conclusions remain unresolved.
