# Full nonauthor review of NRC: balanced lattice sources and radial row subtraction

Unit **Ising 3.3.2**, batch **85**. Reviewer: **/root/batch85_energy_bridge**. Authors of the reviewed candidate: **/root/batch85_global_frontier and root**.

**Review verdict: PASS within the candidate's stated finite-volume coefficient scope.** This is the complete independent review prefix. Canonical publication and the later raw/prefix/canonical/navigation-map binding are not yet claimed. The original critical three-dimensional Ising non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Identity, complete reading and independence

The exact reviewed raw is immutable Git blob **90f83fb5506b9c7fa458803066d4fd69a4b3ea63**, **21,875 UTF-8 bytes / 295 LF**, SHA256 **864702625362d2d514c00be90fb5dc947862661da4ed8eac9baa03889c62e6be**, zero CR and a terminal LF. I fetched the complete actual blob, independently recomputed its full identity, and read all 295 LF in order. No header-only, excerpt-only or hash-only review is represented as a full proof review.

I also fetched and read the complete direct P337 source, [work/radial-curvature.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-curvature.md), actual blob **37ff7629ee6bbc59519d5ad415e3f85471929c98**, **31,664 bytes / 398 LF**, SHA256 **510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40**. The exact own [input/problem.md](../input/problem.md), blob **f6353098d2c237c8bab5945f08eb0496ab962083**, **2,616 bytes / 18 LF**, SHA256 **21316aa9a66bea60c1372a682ac81416f84fa385c304cf0f89fe33d8a00ca816**, was fetched and read completely to check the target boundary. These sources are at the actual checkpoint **2b63a3ed6ada2947a7ee7d42574695effad34a52**. Root AGENTS.md had already been read completely in this branch; AGENTS2 was not read.

I did not construct or edit NRC. Before this review I received only an author readiness/source-identity notice mentioning the restriction to \(\beta=\beta_c\), followed by root's review assignment listing the claims to check. Neither supplied a proof that I contributed to. My coauthorship of the separate RS and SRT manuscripts concerns different original-spin observation laws and is not an NRC proof role. I began the NRC full mathematical read only after those two author manuscripts were frozen.

The present review covers every NRC theorem and its direct RC dependencies. It does not newly audit the complete PT or GC ancestral manuscripts, their executable checkers, P337's entire batch report or the adjacent radial-matching manuscript. Their source identities in NRC are the authors' source record. I credit the complete immediately read RC proof and independently check below the actual coefficient, Green, cancellation and summability steps that NRC uses. No independent-review vote is inferred from my correspondence with either author.

## 2. Exact model and finite differentiation

The precision is exactly
\[
 Q_L=\beta_c(6I-\mathcal A)_{\Lambda_L\Lambda_L}.
\]
Its diagonal remains \(6\beta_c\) at boundary vertices. This is the killed Gaussian covariance \(G_L=Q_L^{-1}\); it is not the Ising spin covariance, and replacing its boundary diagonal by the internal graph degree would change the model and invalidate the adopted Green estimates.

For each fixed finite \(L\), the candidate has a \(C^2\) path
\[
 d\nu_{L,t}\propto
 \exp\!\left[-\frac12\phi^TQ_L\phi+
 t\sum_x\log|\phi_x|-\frac12\sum_x\tau_{L,x}(t)\phi_x^2\right]d\phi.
\]
At sufficiently small positive and negative \(t\), the quadratic form remains positive and \(t>-1\). Polynomial observables and their two parameter derivatives are dominated by a common finite-dimensional Gaussian tail times locally integrable coordinate logarithms and powers. Thus the two finite derivatives used in NRC exist. The needed neighborhood can shrink with \(L\); no common interval is required or claimed.

The hypotheses \(\tau_{L,x}(0)=0\) and \(\tau'_{L,x}(0)=g_{L,x}^{-1}\) are retained everywhere. The latter is equivalent to stationarity of the complete first covariance matrix, not merely of one source variance. Theorems 3 and 4 additionally require the common absolute bound on all local second jets \(\eta_{L,x}\). The row choice in Theorem 5 is a separately stated, generally unbounded sequence of second jets. No conclusion from the bounded-jet theorem is used for that choice.

The source \(b\) is a fixed finitely supported real lattice function. Its mass, coefficients, support and all constants depending on its moments remain fixed as the containing cube grows. The allowance for negative coefficients is essential for the balanced sector and is legitimate because the response is a Gaussian covariance quadratic form.

## 3. The complete RC coefficient and its diagonal

I reconstructed the direct source formula rather than accepting its theorem label alone. Gaussian regression gives
\[
 C'(0)=G\operatorname{diag}(g_x^{-1}-\tau_x'(0))G.
\]
Under the stationary first jet, the centered score is
\[
 A=\sum_x f(\phi_x/\sqrt{g_x}),\qquad
 f(z)=\log|z|-z^2/2-E\log|Z|+1/2.
\]
Normalized second differentiation gives
\[
 C''(0)_{uv}
 =E[(\phi_u\phi_v-G(u,v))A^2]
       -\sum_x\eta_xG(u,x)G(v,x).
\]
The second term has coefficient one because the Gaussian covariance with \(\phi_x^2/2\) equals \(G(u,x)G(v,x)\).

RC's Hermite calculation has the correct normalization. For \(n\ge2\),
\[
 c_{2n}=\frac{(-1)^{n-1}2^{n-1}(n-1)!}{(2n)!},\qquad
 E[f(X)f(Y)]=\frac12[(\arcsin r)^2-r^2]=F(r).
\]
For example the first surviving coefficient is \(c_4=-1/12\), yielding \(r^4/6\), and differentiation gives
\[
 B(r)=F'(r)=\frac{\arcsin r}{\sqrt{1-r^2}}-r
       =\frac23r^3+\frac8{15}r^5+O(r^7).
\]
These are analytic coefficient checks, not a numerical experiment.

The marked Gaussian pairing in RC10 gives the off-diagonal marked-leg coefficient \(B(r)\) and the same-site marked-leg coefficient \(-rB(r)\). Summing over the two ordered distinct score sites produces
\[
 M_{xy}=\frac{2B(\rho_{xy})}{\sqrt{g_xg_y}}\quad(x\ne y),
 \qquad
 M_{xx}=-\frac2{g_x}\sum_{y\ne x}\rho_{xy}B(\rho_{xy}).
\]
There is no additional coincident-score-site diagonal term: RC11 follows by twice differentiating the exactly constant second moment of
\(|z|^t e^{-(1+t)z^2/2}\), so \(E[(Z^2-1)f(Z)^2]=0\). Substituting \(r=1\) into the distinct-site arcsine formula would be invalid and is not done.

It follows that
\[
 \mathcal K_L(b)=(G_Lb)^T[M_L-\operatorname{diag}\eta_L](G_Lb),
\]
exactly NRC5, with every local diagonal term retained. The formula is valid for arbitrary real source coefficients. The inverse-covariance sign in RC6 is also consistent: \(C'(0)=0\) gives \(P''(0)=-G^{-1}C''(0)G^{-1}=\operatorname{diag}\eta-M\).

For row subtraction, \(\eta_x=\sum_yM_{xy}\) changes the diagonal algebraically to minus the off-diagonal row mass. Consequently
\[
 \mathcal K_L^{\rm row}(b)
 =-\sum_{x<y}w_{L,xy}\{u_L(x)-u_L(y)\}^2.
\]
Each unordered pair occurs once. There is no missing factor two, and this cancellation does not justify dropping the original \(M_{xx}\) in the bounded-jet statements.

## 4. Uniform killed-Green inputs and finite endpoint scope

RC's coefficient bounds have the right domain and normalization. With \(d=6\beta_c\),
\[
 d^{-1}\le g_{L,x}\le g,\qquad
 0\le G_L(x,y)\le G_\infty(x-y)\le C(1+|x-y|)^{-1}.
\]
The killed-walk zero-step term proves the lower diagonal bound. The Fourier normalization for the unrestricted Green is \(\beta_c^{-1}\omega(k)^{-1}\), with
\(\omega(k)=2\sum_j(1-\cos k_j)\). Its singularity is integrable in dimension three. The usual dyadic argument is also immediate here: on a Fourier annulus of radius \(r\), the Green multiplier has \(L^1\) size \(O(r)\), and an order-\(N\) derivative has size \(O(r^{1-N})\); summing the corresponding integrated Fourier coefficients gives the displayed \(O((1+|x|)^{-1})\) bound. This independently confirms the upper estimate that RC traces to GC.

RC supplies an explicit lower bound by integrating its elementary continuous-time walk estimate over times comparable to \((1+|z|)^2\). The exit decomposition
\[
 G_L(x,y)=G_\infty(x-y)-E_xG_\infty(S_{T_L}-y)
\]
uses the same factor \((6\beta_c)^{-1}\) on both terms. If both endpoints lie in a sufficiently small fixed centered fraction of the cube, the exit term is \(O(L^{-1})\) and is at most half the unrestricted lower bound. This verifies precisely the centered interior lower bound used by NRC; it is not a lower bound for arbitrary boundary pairs.

For distinct vertices,
\[
 g_{L,x}(1-\rho_{L,xy}^2)
 =\operatorname{Var}(\phi_x\mid\phi_y)\ge d^{-1}.
\]
Conditioning on all other coordinates has variance exactly \(d^{-1}\), which proves this inequality and the uniform gap \(\rho\le r_*<1\). The expansion and positivity of \(B\) therefore yield \(w_{L,xy}\asymp G_L(x,y)^3\), uniformly, and
\[
 |M_{L,xx}|\le C\sum_y(1+|x-y|)^{-4}\le C.
\]
The fourth power in the local diagonal bound is important; the off-diagonal cubic tail itself has logarithmically divergent row mass.

The assertion that each finite row jet can have the same finite Ising hard endpoint is correctly restricted. RC13 realizes arbitrary fixed finite \(\eta_x\) with a nonnegative radial coefficient having \(\tau'_x(0)=g_x^{-1}\), \(\tau''_x(0)=\eta_x\), and \(\tau_x(t)-t\) bounded as \(t\to\infty\). Its finite radial maximum stays at radius one, where the remaining diagonal weight is sign independent and the original nearest-neighbor sign coupling remains \(\beta_c\). This finite statement gives no volume-uniform hard-endpoint or middle-parameter control for the logarithmically growing row jets, and NRC does not claim it.

## 5. Independent check of Lemma 1

For \(m_b=0\), finite support gives \(\widehat b(0)=0\), \(|\widehat b(k)|\le C_b|k|\), and bounded derivatives of every positive order. The quotient in NRC8 obeys
\[
 \left|\partial^\alpha(\widehat b/\omega)(k)\right|
 \le C_{\alpha,b}|k|^{-1-|\alpha|}.
\]
When no derivative hits \(\widehat b\), its zero supplies the extra \(|k|\). When at least one derivative hits it, the resulting bounded derivative multiplies a weaker reciprocal-\(\omega\) singularity and gives the same upper bound. This accounts for every Leibniz term.

A dyadic piece at radius \(r_j\) has \(L^1\) norm \(O_b(r_j^2)\) and order-\(N\) derivative norm \(O_{N,b}(r_j^{2-N})\), including derivatives of its cutoff. For an integer lattice point \(x\), integrating along a coordinate of size at least \(|x|/\sqrt3\) gives
\[
 C_{N,b}r_j^2\min\{1,(r_j|x|)^{-N}\}.
\]
The compact annular cutoffs create no boundary term; the complementary periodic smooth multiplier has rapidly decaying Fourier coefficients. For \(N>2\), scales below \((1+|x|)^{-1}\) sum geometrically to \(O((1+|x|)^{-2})\), and the larger scales have the same bound. Thus the claimed dipole decay is justified without assuming a pointwise gradient estimate for \(G_\infty\).

Summing the exact killed-walk decomposition against this fixed source gives
\[
 u_L(x)=u_\infty(x)-E_xu_\infty(S_{T_L}).
\]
The exit has max norm \(L+1\), so the correction is uniformly \(O_b((1+L)^{-2})\). On the cube, \(|x|\le\sqrt3L\), which also yields the same uniform pointwise dipole bound on \(u_L\). Outside it the extension is zero. The squared interior error is at most \(O(L^3L^{-4})=O(L^{-1})\); the squared exterior tail is \(O(\sum_{|x|>L}|x|^{-4})=O(L^{-1})\). Hence the full \(\ell^2\) error is \(O(L^{-1/2})\), with the stated powers. All constants may depend on the entire fixed \(b\), as the manuscript says.

## 6. Independent check of Lemma 2 and Theorem 3

With \(f(x)=(1+|x|)^{-2}\) and \(k(x)=(1+|x|)^{-3}\), the four regions in NRC's convolution proof have the stated costs. At \(r=|x|\gg1\), the region near the origin contributes \(r^{-3}\sum_{|y|\le r/2}f(y)=O(r^{-2})\). The region near \(x\) contributes \(r^{-2}\sum_{|z|\le r/2}k(z)=O(r^{-2}\log r)\). The intermediate region contributes \(O(r^3r^{-3}r^{-2})=O(r^{-2})\), and the far tail sums \(O(|y|^{-5})\), again \(O(r^{-2})\). Therefore
\[
 (k*f)(x)\le C(1+|x|)^{-2}\log(2+|x|),
 \qquad \sum_xf(x)(k*f)(x)<\infty.
\]
The final summation is \(\sum_x(1+|x|)^{-4}\log(2+|x|)\), which is finite in three dimensions. The marginal logarithm is retained, not incorrectly absorbed into a bounded convolution norm.

By Lemma 1 and the full coefficient bound, every off-diagonal summand of the balanced curvature is dominated by \(C f(x)k(x-y)f(y)\); the full diagonal, including the bounded local jet, is dominated by \(C_K f(x)^2\). Both full sums are absolutely summable. This proves uniform boundedness without a sign assumption on \(b\).

If the jets additionally converge pointwise, fixed-pair Green convergence and the uniform distinct-site correlation gap give the asserted \(w(x-y)\). For the local diagonal, the dominating fourth-power kernel permits the inner infinite sum to converge first, yielding
\[
 m_0=-\frac2g\sum_{z\ne0}\frac{G_\infty(z)}g
                          B(G_\infty(z)/g).
\]
A second dominated-convergence passage through the full source quadratic form gives NRC14. There is no interchange of a parameter derivative with an infinite-volume measure: it is a limit of coefficients already differentiated in finite volume. Without a pointwise jet limit, only the uniform bound is claimed. The PT example has the displayed second jet \(2(1-g_{L,x}^{-1})\), so its use here is correct.

## 7. Independent check of nonzero mass and the cross term

The decomposition \(b=m_b\delta_0+b^\circ\), with balanced \(b^\circ\), is exact even if the original support omits the origin. The containing boxes are explicitly large enough to include it. Put \(\ell_L=G_L\delta_0\) and \(v_L=G_Lb^\circ\). Then \(|\ell_L(x)|\le C(1+|x|)^{-1}\) and \(|v_L(x)|\le C_bf(x)\). The off-diagonal cross term is bounded by
\[
 C_b\sum_{x\in\Lambda_L}
       (1+|x|)^{-1}(k*f)(x)
 \le C_b\sum_{x\in\Lambda_L}
       \frac{\log(2+|x|)}{(1+|x|)^3}
 =O_b(\log^2(2+L)).
\]
The diagonal cross term costs only \(O_{b,K}(\log(2+L))\), and the balanced quadratic term is uniformly bounded. Thus NRC15 has both its power and its factor \(2m_b\) from the symmetric quadratic expansion.

The direct RC25 proof applies to the very same path: positive off-diagonal weights give an \(O(L\log L)\) upper bound for the singleton response; its local diagonal and bounded jets cost only \(O_K(L)\). In a fixed bulk shell, there are at least \(cL^3\) choices of the first location, each with two Green factors at least \(c/L\) over a displacement family whose weights sum to at least \(c\log L\). This gives a positive \(cL\log L\) lower term before subtracting the \(O_K(L)\) contribution. Hence
\[
 \mathcal K_L(b)=m_b^2\mathcal K_L(\delta_0)+O_b(\log^2L)
\]
has the positive two-sided order and ratio limit stated in NRC16 for every fixed nonzero \(m_b\). The zero-mass classification follows. It is not uniform when the source itself changes with \(L\), particularly when its mass tends to zero.

## 8. Independent check of the negative logarithmic row cost

The exact row identity in Section 3 is a nonnegative energy after negating the curvature. Its upper bound is
\[
 -\mathcal K_L^{\rm row}(b)
 \le2\left(\sup_x\sum_{y\ne x}w_{L,xy}\right)\sum_xu_L(x)^2
 \le C_b\log(2+L),
\]
because the off-diagonal row mass is logarithmic and the balanced \(\ell^2\) norm is uniformly bounded.

For the lower bound, \(b\ne0\) forces \(u_\infty\not\equiv0\): multiplication of its Fourier representation by the lattice symbol gives \(Q_\infty u_\infty=b\). Choose a fixed \(x_0\) at which \(|u_\infty(x_0)|=a_0>0\). The uniform killed correction gives \(|u_L(x_0)|\ge a_0/2\) for large \(L\). The dipole bound permits a fixed \(R_0\), enlarged to include \(x_0\), such that every site with \(|y|_\infty\ge R_0\) has \(|u_L(y)|\le a_0/4\). Thus its difference from \(u_L(x_0)\) has magnitude at least \(a_0/4\).

Restrict the nonnegative energy to the pairs joining \(x_0\) to
\(R_0\le|y|_\infty\le\delta L/2\). Both endpoints lie in RC's required interior for large \(L\), where
\(w_{L,x_0y}\ge c(1+|x_0-y|)^{-3}\). Their shell sum is \(c\log L-O_b(1)\). This proves the positive logarithmic lower bound for the energy and therefore the negative two-sided order in NRC18. The local diagonal cancels by the chosen row jet; its earlier bounded contribution has not been estimated with the wrong sign.

This result states that the particular row counterterm spoils bounded balanced curvature. It does not exclude another scaling of the parameter, another counterterm, or a nonanalytic continuation. The candidate makes precisely that distinction.

## 9. Source overlap, original target and final disposition

The complete immediate RC source already proves the finite quadratic coefficient, its full diagonal, the cubic off-diagonal tail, the singleton \(L\log L\) curvature and the exact finite row identity. NRC credits these results. The complete RC text does not state the fixed balanced-source classification, the uniform killed dipole argument or the negative logarithmic row cost for every nonzero balanced source. The novelty assessment here is confined to that actual direct-source comparison; I did not conduct a repository-wide or literature-wide priority search.

The accepted new conclusions are therefore:

- For the specified stationary-first-jet auxiliary paths with uniformly bounded local second jets, a fixed finite source has uniformly bounded curvature exactly when its total mass is zero.
- A pointwise limit of those bounded jets gives the stated absolutely convergent balanced coefficient.
- A fixed source of nonzero mass has its singleton mass-squared \(L\log L\) term, with an \(O(\log^2L)\) balanced cross correction.
- The exact finite row subtraction instead gives negative \(\Theta(\log L)\) curvature on every fixed nonzero balanced source.

The order remains finite parameter differentiation followed by the containing-box limit. There is no positive-parameter thermodynamic construction, uniform Taylor remainder or derivative/volume interchange. In particular, divergence of the second derivative is not a claim that a fixed positive-parameter variance diverges.

A fixed physical Schwartz test function produces lattice sources whose support and moments change with the mesh; a general Schwartz function is not finitely supported even at a fixed mesh. The constants proved here do not control either extension. NRC correctly does not substitute such sources into its fixed finite-support theorem.

The actual Ising prescription, fixed existential exponent and amplitude, full real-mesh law and every real-Schwartz mixed moment, non-Gaussianity, full scalar OS including clustering, smooth separated-point kernels and every allowed Möbius/SCT domain remain as stated in the original problem. A Gaussian coefficient theorem at the correct nearest-neighbor coupling does not supply those conclusions.

**Final full-prefix decision: PASS, with no mathematical amendment required for this actual raw.** This vote is confined to the four accepted conclusions and the exact hypotheses above. No mathematical program, symbolic checker, enumeration, simulation or numerical approximation was run by this reviewer. JavaScript was used only to fetch actual sources, preserve complete text backups and verify text identities. A later binding must name the actual saved review prefix, raw, canonical main and navigation map, and must preserve this entire prefix unchanged.

## 10. Final binding to the actual canonical manuscript

**Binding verdict: PASS.** At **2026-10-09 08:15:29 UTC**, I completed the independent actual-object binding. I fetched all four complete actual blobs below, verified the raw and review prefix against the complete bodies already read, read all **295 LF** of the canonical and all **94 LF** of the navigation map, and checked their full identities and reversible relation. This section supplements the entire unchanged review prefix above; it does not replace that full proof review.

| Object | Actual Git blob | UTF-8 bytes / LF | SHA256 |
|---|---|---:|---|
| Reviewed raw v2 | 90f83fb5506b9c7fa458803066d4fd69a4b3ea63 | 21,875 / 295 | 864702625362d2d514c00be90fb5dc947862661da4ed8eac9baa03889c62e6be |
| Complete nonauthor review prefix | 71394ae174b810b60733160e0f87978871ae1c60 | 19,462 / 211 | 53c66c29fb17a651f5ff41d9c6c41cb5374e52d51e03b5d9b0d4541597bd861c |
| [Canonical manuscript](balanced-source-radial-curvature.md) | e85006e1a83a67c7b0e62e5c4c97c2a9ef4812e9 | 22,845 / 295 | c5e0b871d58fa9218b898139939f1914e1c0f9c902f95c23f44691b78d6eeec2 |
| Exact raw-to-canonical map | 156b07755cfd4ec320e9aaaa5308b1fa487ca8db | 6,355 / 94 | 15dfdae995aeb8c61952f68085dd650cb9fd455de30f79bfc0a41f733cede364 |

All four complete actual texts have zero CR and a terminal LF. The actual raw is exactly the one on which Sections 1–9 voted; the actual prefix equals that complete independently frozen review. The latter was uniquely created and fully verified by this reviewer at **08:12:15 UTC**; the canonical's **08:14:49 UTC** prefix readback records root's later independent retrieval. These are separate preservation/readback acts.

The map has exactly two replacements: it appends explicit author-freeze history and complete-review navigation to raw LF **3** and **295**. I checked those exact source-line anchors, applied the complete forward replacements, and obtained the entire actual canonical. Applying their inverses to the entire canonical recovered the entire actual raw. Every other line is unchanged. All **26 displayed mathematical blocks** are byte-identical, including NRC1–NRC19. No mathematical, normalization, model, source-attribution or hypothesis correction is hidden in this navigation step.

The appended prose explicitly places the earlier pending-review, in-memory and no-write statements at their author-freeze stage, then records actual later raw preservation and review navigation. It introduces no later theorem as an earlier premise. The author revision from an uncreated v1 to the actual v2 remains separate history, as described in the reviewed raw. Root and global_frontier remain authors; the complete independent mathematical vote belongs to this reviewer.

The canonical therefore inherits the complete PASS decision and every finite-model, stationary-first-jet, fixed-source and derivative-before-volume limitation of Sections 1–9. Its negative logarithmic row cost and balanced-source classification remain auxiliary Gaussian coefficient results, not an original Ising scaling-limit proof. The original target remains **OPEN**.

The intended final review path is **work/review-balanced-source-radial-curvature.md**. This final text consists of the exact actual 19,462-byte review prefix followed only by the present binding section, with a separately preserved complete backup. Immutable storage of this final review and subsequent repository path/tree/commit/ref publication are later distinct operations; no such publication is claimed by this binding.
