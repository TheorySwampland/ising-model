# Independent review: root-source Palm calculus and spatial response

## 0. Verdict and provenance

**Pass for the displayed finite identities, the IIC consequences, and the stated route-specific obstructions.** I read the complete peer proof and its complete root review, checked their local bytes against the published Git blobs, and reconstructed the one-edge normalizers, exterior density, IIC limiting argument, multifactorial transport, subset second moments and marked-root detailed balance. The peer root review discloses participation in the derivation; it is inspected here, not used as an independent premise.

The peer snapshot is commit `c882646881acb955432c44993722077877b489c8`, whose parent is the retained batch-12 head `e9edc94d1622c33f8b807ad1bb9c20044298184e`.

- Main proof: blob `6d118aa7610a2a4f8d37f95a08ef354e192cf4c8`, 23,786 bytes, SHA256 `d9e88536079f7fd62348cb11a9613c42abaafba20b80977b4acc694da029d48d`.
- Peer root review: blob `f4e399abb2678d63758d6dd152713e724d20333e`, 14,223 bytes, SHA256 `fe61b06862a8c8fcdbb6fdd28f7917bd58f87d17373469b462a16c259af68acb`.

Several results are already present in this unit. In particular the source-edge Poisson law and its exact TV coefficient are **not new additions to unit 3.3.2**. Section 1 records the overlap before discussing the formulas. The additional explicit exterior density, subset expansion and marked-root calculation are useful diagnostics, but furnish no first-order signed spatial asymptotic or fixed-amplitude Cauchy estimate.

This review uses finite positive couplings when a division by an edge coupling or source partition is made. Its actual-model IIC statements concern the homogeneous critical nearest-neighbor free state in dimension three. It does not extend Panis's \(d\ge4\) nonlocal IIC assertions to dimension three.

## 1. Existing results and the precise additional content

The complete own proof `work/local-odd-field-projection.md` and its complete independent review were read again for this audit. Their existing conclusions include:

| Statement in the new peer manuscript | Retained own result or earlier source | Adoption status here |
| --- | --- | --- |
| Finite multifactorial expectation changes the source by its parity boundary | Own Section 3, (3.1); plain-unit current source transport for one edge; 3.3.3 endpoint response (5)–(6) for walks | Existing algebra, retained |
| Every fixed local odd monomial has a far-source amplitude; a fixed translation has ratio tending to one | Own Section 4, (4.1)–(4.4) | Existing native theorem |
| IIC root-edge marginal is \(\operatorname{Pois}(\beta_c)\) | Own Section 5, (5.1)–(5.2) | Existing exact IIC marginal |
| Exact one-edge TV distance to that Poisson law | Own (5.3), coefficient \(\sinh J\cosh J=t/(1-t^2)\) | Same formula in different notation |
| A fixed positive bond perturbation has a positive microscopic amplitude ratio | Own Section 6, (6.1)–(6.3) | Existing microscopic amplitude result |
| Long prescribed path tilts lack a uniform second moment when \(J<1\) | Earlier 3.3.3 endpoint response Section 5, (16)–(17) | Existing obstruction |
| Arbitrary nonnegative path mixtures keep a common endpoint support obstruction | Earlier endpoint response Section 5b, (19)–(24) | Existing obstruction |
| Complete law with just one edge forgotten has a bounded two-value density, and IIC root transport has exact TV \(e^{-2J}\) | General-\(r\) exterior formula and its actual IIC specialization are explicit in the new manuscript; the finite two-terminal special case already appears in the earlier odd-source total-current note | Useful explicit refinement |
| Exact subset formula for path second moments and its all-positive-coupling product lower bound | Displayed and proved in the new manuscript | Useful explicit refinement; not a new smallness estimate |
| Fully normalized marked-root ensemble, detailed balance and bondwise flux cancellation | Displayed and proved in the new manuscript | Exact finite diagnostic; no extra equation for the source partition |

The peer manuscript correctly credits the older one-edge and walk transport algebra and the older path obstruction. Its final list calls the IIC one-edge law an “addition” relative to its own route. This unit's research record must keep the earlier own Section 5 visible and must not relabel that already established law as a batch-13 discovery.

The earlier strong normalized projection theorem for every fixed local odd spin field is also strictly broader than merely identifying the one-edge Poisson marginal. Neither is a theorem about supports growing at source scale. The new review does not replace or reannounce that projection.

## 2. Exact edge marginal and the law after forgetting that edge

Take a finite connected graph with positive finite couplings and even source set \(A\). For \(e=\{u,w\}\), put
\[
 A'=A\triangle\{u,w\},\quad
 r=Z_{A'}/Z_A,\quad J=J_e,\quad t=\tanh J.
\]
If \(a=Z_A(G\setminus e)\) and \(b=Z_{A'}(G\setminus e)\), then
\[
 Z_A=\cosh J\,a+\sinh J\,b,\qquad
 Z_{A'}=\sinh J\,a+\cosh J\,b.
 \tag{PR1}
\]
The deleted graph may be disconnected, so \(a\) or \(b\) may vanish, but they are nonnegative and not both zero. Hence \(t\le r\le t^{-1}\).

Conditional on all other edge counts, the required parity \(q\) of \(n_e\) is determined by the source constraint at \(u\). Its complete count law is
\[
 \rho_q(j)=\frac{J^j}{j!s_q}1_{\{j\bmod2=q\}},
 \qquad s_0=\cosh J,\quad s_1=\sinh J.
 \tag{PR2}
\]
The same exterior configuration requires parity \(1-q\) for the changed source set. The exterior normalizer ratio is consequently
\[
 \frac{d\bar\mu_{A'}}{d\bar\mu_A}
 =\frac{\Psi_e}{r},\qquad
 \Psi_e=\frac{s_{1-q}}{s_q}=t^{1-2q},
 \qquad \mathbb E_{\mu_A}\Psi_e=r.
 \tag{PR3}
\]
Here a bar means that **only** edge \(e\) has been forgotten. The density is a measurable function of the exterior counts, because \(q\) can be recovered from finitely many other counts incident to \(u\), using the old source constraint.

Solving (PR1) gives
\[
 p_0=\mu_A(n_e\ {\rm even})=\frac{1-tr}{1-t^2},\qquad
 p_1=\mu_A(n_e\ {\rm odd})=\frac{t(r-t)}{1-t^2}.
 \tag{PR4}
\]
With \(\pi_J(j)=e^{-J}J^j/j!\), combine these masses with (PR2):
\[
 \mu_A(n_e=j)=\pi_J(j)[1+(r-1)h_t(j)],
\]
where \(h_t=-t/(1-t)\) on even integers and \(h_t=1/(1-t)\) on odd integers. This also holds at \(r=t\) and \(r=t^{-1}\); the corresponding absent parity gets coefficient zero.

Under \(\pi_J\), even and odd probabilities are \(1/(1+t)\) and \(t/(1+t)\). Therefore
\[
 \operatorname{TV}(\mathcal L_{\mu_A}n_e,\pi_J)
   =\frac{t}{1-t^2}|r-1|.
 \tag{PR5}
\]
This agrees exactly with the already retained \(\sinh J\cosh J\) coefficient.

The exterior density instead takes values \(t/r\le1\) and \(1/(tr)\ge1\). Its negative-part mass is
\[
 \operatorname{TV}(\bar\mu_A,\bar\mu_{A'})
 =p_0(1-t/r)
 =\frac{(1-tr)(r-t)}{r(1-t^2)}.
 \tag{PR6}
\]
The conventions and signs are correct. Both endpoint cases give zero exterior distance, as can happen when a bridge completely determines the edge parity. Smallness of (PR5) does not imply smallness of (PR6).

The full changed-source law is obtained by first tilting the old exterior law by \(\Psi_e/r\), then sampling the missing count from the opposite-parity kernel \(\rho_{1-q}\). It is not obtained by using (PR3) as a density between full source sectors. Those full laws are mutually singular at \(u,w\). An unweighted map \(n_e\mapsto n_e\pm1\) likewise misses the factorial weights.

## 3. IIC limits and the nonzero exterior root-change cost

The local IIC input needed for the displayed IIC formulas can be the already retained **single distant endpoint** theorem. The stronger fixed-odd-port result supplies the manuscript's additional uniformity in that port ensemble, but is not needed to establish a property of the same limiting \(\mu_{u\infty}\).

The own local odd amplitude theorem gives, for a fixed adjacent \(u,w\),
\[
 r_p=\frac{G(w,p)}{G(u,p)}\longrightarrow1
 \quad\text{as }|p|\to\infty.
\]
The direction-independent conclusion follows from the positive translation character and inversion symmetry, as in own (4.4). It does not identify the full current laws with different fixed roots.

Uniform integrability is available independently from the parity kernel:
\[
 \mathbb E_{\mu_A}e^{\lambda n_e}
 \le\max\left\{
  \frac{\cosh(J_e e^\lambda)}{\cosh J_e},
  \frac{\sinh(J_e e^\lambda)}{\sinh J_e}\right\}.
 \tag{PR7}
\]
For a fixed finite edge set, Hölder gives the manuscript's bound (15). A stronger product bound is also available by conditioning on its parity vector, but is not needed. Bounds at twice a positive exponent give uniform integrability, so local IIC convergence applies to each fixed factorial polynomial. No constant uniform over growing supports is inferred.

Now (PR5) proves the existing IIC Poisson law. For \(\xi_e=\Psi_e-1\), the two parity values yield
\[
 \mathbb E_{\mu_{u\infty}}\xi_e=0,\qquad
 \operatorname{Var}_{\mu_{u\infty}}\xi_e
 =\frac{(1-t)^2}{t}.
 \tag{PR8}
\]
This is a centered nondegenerate random variable, not a random variable becoming uniformly small.

For a bounded cylinder \(F\) involving only edges other than \(e\), (PR3) at finite sources passes to
\[
 \mathbb E_{\mu_{w\infty}}F
 =\mathbb E_{\mu_{u\infty}}[\Psi_e F].
 \tag{PR9}
\]
The multiplier remains a bounded finite-coordinate exterior function. Agreement of the two finite measures on the cylinder algebra extends (PR9) to the entire sigma field of counts off \(e\). Computing the distance in those **limiting measures** gives
\[
 \frac{d\bar\mu_{w\infty}}{d\bar\mu_{u\infty}}=\Psi_e,\qquad
 \operatorname{TV}(\bar\mu_{u\infty},\bar\mu_{w\infty})
 =\frac{1-t}{1+t}=e^{-2J}>0.
 \tag{PR10}
\]
There is no passage of an arbitrary full-space TV limit under weak convergence. This finite-measure extension is sufficient and sound.

At every fixed vertex the source parity is a finite-coordinate event. Passing to IIC and then taking the countable intersection over vertices yields
\(\partial n=\{u\}\), \(\mu_{u\infty}\)-almost surely. Thus the **full** laws at \(u\) and \(w\) remain singular. This parity statement does not claim that the IIC component is finite; indeed the source component must be infinite.

Translation covariance says that translating the root and every edge coordinate translates the IIC measure. It does not equate unshifted \(\mu_{u\infty}\) with unshifted \(\mu_{w\infty}\). The new positive distance is fully consistent with the translated-center limit used in this unit's complete Taylor-source theorem.

## 4. Palm transport and its measure-theoretic scope

For a finite nonnegative integer edge vector \(k\), set
\[
 W_k(n)=\prod_e\frac{(n_e)_{k_e}}{J_e^{k_e}}.
\]
Multiplication by \(W_k\) and the change of variables \(m=n-k\) give
\[
 \mathbb E_{\mu_A}[W_k(n)F(n-k)]
 =\frac{Z_{A\triangle\partial k}}{Z_A}
   \mathbb E_{\mu_{A\triangle\partial k}}F.
 \tag{PR11}
\]
Terms with \(n_e<k_e\) are zero. The equality is a weight reindexing over all integer currents, not a claim about bijectively changing one observed parity count without a likelihood.

For one edge, the probability tilt is
\(n_e/[J_e(Z_{A'}/Z_A)]\), followed by removing one quantum. An untransformed density on the changed full source sector would be meaningless. For repeated edges, falling factorials are essential.

With \(k\) the fixed traversal vector of a walk from \(u\) to \(w\), the ratio in (PR11) tends to one in the single-endpoint IIC limit. Local convergence and (PR7) first prove, for bounded cylinders,
\[
 \mathbb E_{\mu_{u\infty}}[W_k(n)F(n-k)]
 =\mathbb E_{\mu_{w\infty}}F.
 \tag{PR12}
\]
Taking \(F=1\) shows that the pushforward on the left is a probability measure. Equality on the cylinder algebra therefore extends to every bounded measurable \(F\). This is a valid way to obtain a global transformed identity from local convergence. It does not assert direct convergence of a nonlocal component event.

For a general finite \(k\), the first-moment identity is
\[
 \mathbb E_{\mu_{u\infty}}W_k
 =\ell(\{u\}\triangle\partial k).
 \tag{PR13}
\]
The set is odd and hence nonempty. It is enough to use the old local odd-spin amplitude. An unproved full IIC law with an arbitrary local odd source cluster is not introduced.

For walks with the same endpoints the first moments agree; for closed walks they equal one even before the IIC limit. These are inherited algebraic cancellations. They say nothing by themselves about second moments of growing walks.

## 5. Exact subset expansion and the long-path estimate

For an edge-simple finite path or cycle \(\gamma\),
\(W_\gamma=\prod_{e\in\gamma}n_e/J_e\). Expand
\(n_e^2=(n_e)_2+n_e\), selecting the latter term on \(S\subseteq\gamma\). After dividing by \(J_e^2\), that choice contributes \(J_e^{-1}\) times the order-one factorial factor. Edges in the complement contribute an order-two factor and have even parity boundary. Thus (PR11) yields exactly
\[
 \mathbb E_{\mu_A}W_\gamma^2
 =\sum_{S\subseteq\gamma}
   \left(\prod_{e\in S}J_e^{-1}\right)
   \frac{g_{A\triangle\partial S}}{g_A}.
 \tag{PR14}
\]
Every subset occurs once; \(S=\varnothing\) gives one.

GKS applies to overlapping spin monomials as well as disjoint ones:
\[
 \frac{g_{A\triangle\partial S}}{g_A}\ge g_{\partial S},
 \qquad
 g_{\partial S}
 =\left\langle\prod_{e=ab\in S}\sigma_a\sigma_b\right\rangle
 \ge\prod_{e=ab\in S}G_{ab}.
\]
Summing the product expansion gives
\[
 \mathbb E_{\mu_A}W_\gamma^2
 \ge\prod_{e=ab\in\gamma}\left(1+\frac{G_{ab}}{J_e}\right).
 \tag{PR15}
\]
This holds at every positive finite coupling. For nonconstant couplings there is no single uniform exponential base unless a uniform positive lower bound on \(G_{ab}/J_e\) is supplied. The homogeneous critical application has exactly such a fixed base.

At a critical IIC rooted at the initial endpoint \(u\), each fixed path has mean one. The same finite subset sum passes through the limit, with
\(g_{A\triangle\partial S}/g_A\) replaced by
\(\ell(\{u\}\triangle\partial S)\). Its GKS lower bound is \(g_{\partial S}\). Therefore
\[
 \operatorname{Var}_{\mu_{u\infty}}W_\gamma
 \ge\left(1+\frac{g_{\rm nn}}{J}\right)^{|\gamma|}-1.
 \tag{PR16}
\]
For a cycle the mean is one already in any finite source sector. For a general open path in a general finite sector, the mean is the source-partition ratio, so the variance bound must subtract its square, as the manuscript states.

Every path is finite before either limiting step. The result is then valid separately for every such path, so it rules out a uniform \(L^2\) bound on this family of individual growing-path weights. It does not require taking an infinite-path limit inside an expectation.

The older path-support estimate already gave
\(\mathbb E(W_\gamma/r)^2\ge r^{-1}J^{-|\gamma|}\) for \(J<1\). The new product formula must not be presented as discovering the path obstruction. It supplies an exact subset decomposition and a lower bound without that coupling restriction; it need not be the numerically stronger lower bound at the actual critical coupling. Neither lower bound excludes cancellation in a signed combination or decorrelation against a particular connection event.

## 6. Marked root: exact reversibility and absence of a new spatial equation

For finite odd \(P\), include **all** roots \(x\in V\), even \(x\in P\), and define
\[
 A_x=P\triangle\{x\},\qquad
 \pi_P(x,n)=
 \frac{w(n)1_{\{\partial n=A_x\}}}
      {\mathcal Z_P},\qquad
 \mathcal Z_P=\sum_x Z_{A_x}.
 \tag{PR17}
\]
The normalizer is finite. Omitting colliding roots would alter the process and its balance.

On an incident edge \(e=\{x,w\}\), with current parity \(q\), move the root and sample the new edge count \(b\) from \(\rho_{1-q}\) at rate
\[
 c_e(q)=\frac{s_{1-q}}{s_0+s_1}
       =\frac{\Psi_e(q)}{1+\Psi_e(q)}.
 \tag{PR18}
\]
All other counts remain fixed. The source constraint changes by the edge boundary and is preserved in the marked state space. For old count \(a\) and new opposite-parity count \(b\), the forward joint stationary mass times rate is
\[
 \frac{w_{E\setminus e}(n)(J_e^a/a!)(J_e^b/b!)}
      {\mathcal Z_P(s_0+s_1)}.
 \tag{PR19}
\]
It is symmetric in the two states. This proves detailed balance over the complete integer counts, with no missing conditional partition. The total exit rate is bounded by the finite graph degree.

Set \(\chi_e=t_e/(1+t_e)^2\). For both parity values,
\(c_e=\chi_e(1+\Psi_e)\). By (PR3),
\[
 Z_{A_x}\mathbb E_{\mu_{A_x}}c_e
   =\chi_e(Z_{A_x}+Z_{A_w})
   =Z_{A_w}\mathbb E_{\mu_{A_w}}c_e.
 \tag{PR20}
\]
The flux cancels on each bond before any sum. The averaged rates themselves depend on the unknown source ratio. Hence summing stationarity cannot produce an additional harmonic equation, signed gradient bound, or independent spatial constraint on \(x\mapsto Z_{A_x}\).

One may define an auxiliary root chain with those averaged rates, but its rates already contain the unknown partition function. That construction does not show that the root coordinate of the full retained-current process is Markov. The next jump can depend on more than the root through the parity environment. No dynamical homogenization theorem or spatial energy estimate has been supplied.

The invariant \(\partial n\triangle\{x\}=P\) also distinguishes these finite-tail sectors from the IIC sector, where it is empty. This is an exact finite-vertex parity invariant; calling it a “tail source set” should not be confused with a claim that it is measurable in the probabilistic tail sigma field. The parity obstruction alone proves singularity of the full finite-source and IIC laws. Local comparison after the remote sources are forgotten does not supply a global density or an \(L^2\) reference measure for the marked-root process.

## 7. First-order signed response and the original normalization target

For a fixed edge and a fixed odd remote source set,
\[
 \frac{f_w-f_u}{f_u}
 =\mathbb E_{\mu_{A_u}}\xi_e
 =\int\xi_e\,d(\mu_{A_u}-\mu_{u\infty}).
 \tag{PR21}
\]
The IIC mean is exactly zero, but its variance in (PR8) is a fixed positive number. The local source-colored theorem gives an \(o(1)\) mean for each fixed port count as those ports escape. Neither the variance nor the off-edge TV lower bound provides a nonzero lower bound on this particular mean. Conversely, neither permits treating the score itself as a vanishing random variable.

At mesh \(a\), the spatial first-order question contains
\[
 a^{-1}\mathbb E_{\mu_{A_u(P_a)}}\xi_e.
 \tag{PR22}
\]
The desired signed asymptotic could be nonzero. A derivative of a nonconstant continuum correlation is not generally zero. Qualitative local convergence does not control (PR22), and the exact Poisson marginal has precisely the same ratio content by (PR5), so it does not improve that rate.

A signed conformal or Ward combination needs an estimate for its specific expectation, after subtraction of the intended limiting derivative where appropriate. The individual path lower bounds and global singularity statements exclude certain small-likelihood arguments. They do not prove that every signed spatial cancellation is impossible. Similarly, the marked-root stationary identity supplies no missing spatial equation because of (PR20).

For fixed pure-power normalization, own Section 5 already identifies the backward axial deficiency
\[
 h_n=1-\frac{q(n+1)}{q(n)}.
\]
Its vanishing, or even an eventual leading asymptotic \(h_n\sim p/n\), would not settle a slowly varying amplitude. An additional logarithmic factor changes the next term at order \(1/(n\log n)\). Nothing in (PR10), (PR16) or (PR20) makes the centered amplitude primitive Cauchy. The new note leaves that original obstruction intact.

## 8. Primary sources and exact limits of this audit

I freshly re-opened Panis v1, Theorem 2.4, (2.8)–(2.10), its dimensional scope discussion, and Theorem 3.1 with its full Section 3.1 construction proof. The local endpoint Cauchy argument and its use of fixed local windows were checked. The more remote-source colored theorem is a separate peer input inspected by the root/source branch; this review does not substitute Panis's two-source theorem for that stronger claim. Its quantitative or qualitative modulus is not improved here.

For the properties of the limiting IIC measure in Sections 3–5, the old single-endpoint IIC and own fixed local odd amplitude suffice, as reconstructed above. Thus those adopted conclusions do not rest on an uninspected general-port extension. The uniform \(o(1)\) version of (PR21) over a fixed odd number of ports retains the separate colored theorem as its explicit antecedent.

The complete proof of Panis's mixing Theorem 2.4 in Section 5 was already a retained named input in the own local odd note and its review; it was not newly reconstructed in full in this focused audit. In particular neither a three-dimensional polynomial mixing rate nor Proposition 3.2's stronger nonlocal IIC conclusions is adopted. ADC's finite current definitions and normalizers were also checked directly; the new finite calculations are fully reproduced above rather than inferred from a review label.

No mathematical executable, old checker, simulation or asymptotic fit was run. The verification consists of exact algebra, source-scope checks, measure extension arguments and byte-level provenance. The peer files and every other unit remained read-only.

### References

- Peer proof and review at [commit c882646](https://github.com/TheorySwampland/ising-model/tree/c882646881acb955432c44993722077877b489c8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work), exact blobs in Section 0.
- Own `work/local-odd-field-projection.md` and `work/review-local-odd-field-projection.md`, read completely for overlap and the already established native input.
- Plain-unit [current-source-transport.md at 34b8d279](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/current-source-transport.md), finite current section (1)–(4), freshly retrieved and read; later conditional spatial sections are not inputs here.
- 3.3.3 [current-endpoint-response.md at e9edc94](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/current-endpoint-response.md), read completely, especially Sections 2, 5 and 5b.
- 3.3.3 `odd-source-total-current-mixing.md`, Section 7's two-terminal diagnostic (29) read for the older exterior-observation special case; the entire older mixing proof was not reread in this audit.
- C. Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorems 2.4 and 3.1 with the explicit scope above.
- M. Aizenman and H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.1 for the finite integer-current normalization.

