# Batch 17: boundary certificate cost, complete even posterior and endpoint compensation

Unit: Ising 3.3.6. Researcher: Lacia. Date: 2026-10-09 UTC. This batch continues the complete original critical-field problem from the frozen Defect Ultra intake. The requested three-dimensional non-Gaussian conformal scaling limit remains unresolved.

Accepted review state: all three complete author manuscripts have complete nonparticipant PASS reviews, without a required author amendment. Every original author freeze remains unchanged. Root has read all three complete current manuscripts and all three complete review reports. Root's formation contributions to BC and CM are disclosed and do not count as independent reviews. The separate [integration reader note](../msg/batch17-integration-reader-note.md) has its limited synthesis scope; the [revision archive](../input/batch17-integration-revision.json) preserves the initial reporting drafts and exact corrections.

## 1. Result and research decision

The three branches resolve different quantitative interfaces. Their laws, normalizations and remaining assumptions are kept separate.

| Interface | Frozen conclusion | Remaining boundary |
| --- | --- | --- |
| [BC: boundary certificate cost](../work/batch17-boundary-certificate-cost.md) | The finite free center susceptibility satisfies \(\kappa_L\asymp\chi(L)\). Every common-radius affine magnetic certificate is at most \(C\chi(R)^2R^{-3}\min\{1,R/L\}\), including optimization over every radius and source field. | This bounds a particular lower certificate, not the physical Binder deficit. Neither an offending critical susceptibility sequence nor a boundary magnetization upper amplitude is proved. |
| [EE: complete even posterior](../work/batch17-even-posterior-certificate.md) | The centered source-square posterior has energy \(V_m\le K_e aA_e\) at arbitrary local channel strength. A complete local posterior supplies \(0\le\delta_Y=\mathcal J-V_m\le\delta\), with \(\delta_Y\ge3A_e/4\) in an explicit geometry. | On the original separated critical grid, even the full hard-record certificate captures a vanishing fraction of the physical deficit. A source-current record is a different experiment. |
| [CM: endpoint compensation](../work/batch17-cactus-endpoint-margin.md) | The retained coefficient two holds for any two nonnegative source positions, without an arc-balance condition, whenever the full overlap precision is an M-matrix. It assembles on cacti with at most two actual effective source positions per cycle block. | The unrestricted positive-source coefficient two remains false by B16. No uniform sufficient compensated constant for arbitrary effective cycle sources, and no three-position counterexample, is proved. |

The next main effort should address the actual nonlinear boundary response or the paired intercept and slope of an actual retained free domain. Repeating optimization within BC's complete common affine family cannot bypass its necessary susceptibility cost. The finite-cycle branch can next seek compensation between different source monomials for three or more effective positions. EE closes the complete sparse local-posterior calculation in its stated geometry; further progress toward physical capture needs additional geometry or a proved connection to a different physical record.

The original target still requires one fixed \(\Delta_\sigma\in(1/2,1)\) and one \(c>0\), convergence of the prescribed \(c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)\) through every real \(a\downarrow0\) as a law on \(\mathcal S'(\mathbb R^3)\), all real Schwartz mixed moments, non-Gaussianity, the stated OS regularity, Euclidean invariance, symmetry, reflection positivity and clustering, smooth distinct-point kernels with exactly normalized two-point function, and full admissible Möbius covariance. None is replaced by a variance-dependent normalization or by a finite-graph analogue.

## 2. Original critical quantity

In the prescribed infinite-volume free critical nearest-neighbor model, set
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
X_R=\sum_xw_R(x)\sigma_x,\quad
W_R=\sum_xw_R(x),\quad C_R=EX_R^2,
\]
\[
\chi(R)=\sum_{\|z\|_\infty\le\lfloor R\rfloor}G(z),\qquad
q_R=C_R/W_R^2,\qquad
\delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2}.
\]
Every real \(R\) is allowed and the full Gaussian tail is retained. The adopted source comparison is
\[
W_R\asymp R^3,\qquad C_R\asymp R^3\chi(R),\qquad
q_R\asymp\chi(R)/R^3.
\]
The prior same-current domain \(S_n\) and its law remain unchanged. An ordinary free Ising model on a realized \(S_n\), the original two-replica allocation posterior, and a current observation are not identified without an explicit theorem. Each realized ordinary free domain retains its own source variance and fourth deficit.

## 3. What the boundary radius optimization costs

For the finite cube \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), let
\[
b_L=\langle\sigma_0\rangle_{\Lambda_L}^{+},\qquad
Q_L(z)=\mathbf1_{\Lambda_L}(z)
  \langle\sigma_0\sigma_z\rangle_{\Lambda_L}^{\mathrm f},
\]
\[
\kappa_L=\sum_zQ_L(z),\qquad
B_{R,L}=\sum_{x,y}w_R(x)w_R(y)Q_L(y-x),\qquad
\rho_R(L)=B_{R,L}/C_R.
\]
All couplings and temperatures are the original ones. The previously proved comparison, credited to the adopted local-response chain including Ising 3.3.9, is
\[
\frac{C_Rh}{1+\delta_R C_Rh^2/3}
\le M_R(h)\le W_Rb_L+hB_{R,L}.
\]
Its exact scalar optimizer is
\[
H(\rho)=\max_{s\ge0}\left\{\frac{s}{1+s^2}-\rho s\right\},
\qquad
\mathcal D_R(L)=3H(\rho_R(L))^2q_R/b_L^2\le\delta_R.
\]

### A comparison with the actual free susceptibility

BC first proves
\[
\boxed{\kappa_L\asymp\chi(L),\qquad b_L^2\kappa_L\ge c>0.}
\]
For the first statement, take \(n\) of order \(L/2\) and \(R=n/K\) for a sufficiently large fixed \(K\). The already proved same-domain retention gives a free-box source variance at least \(C_R/2\). Every translated row of that smaller box lies in \(\Lambda_L\), and the source weights are at most one, so this variance is at most \(W_R\kappa_L\). The adopted sliding susceptibility estimate then compares the two radii at their fixed ratio. This does not substitute a finite free kernel into an infinite-volume infrared theorem.

For the second statement, boundary monotonicity followed by GHS gives the new homogeneous comparison
\[
m_c(h)\le b_L+h\kappa_L.
\]
The standard original-model lower response \(m_c(h)\ge c_0h^{1/3}\), evaluated at a fixed small multiple of \(\kappa_L^{-3/2}\), forces \(b_L\ge c/\sqrt{\kappa_L}\). This is a lower cost for the boundary intercept and supplies no upper amplitude.

At the B16 retained radius
\[
L_R(\gamma)=\max\{L\ge1:B_{R,L}\le\gamma C_R\},
\qquad 0<\gamma<1,
\]
the Gaussian convolution, maximality and a bounded adjacent susceptibility jump give
\[
\boxed{\kappa_{L_R(\gamma)}
\asymp_\gamma\chi(L_R(\gamma))
\asymp_\gamma\chi(R).}
\]
Thus the radius is an inverse susceptibility level. It is not proved comparable to \(R\) from below. The pending amplitude obeys
\[
A_R(\eta)=\frac{W_Rb_{L_R(\eta/2)}}{\sqrt{C_R}}
\ge c_\eta\,\frac{R^{3/2}}{\chi(R)}.
\]
The B16 sufficient upper bound on \(A_R(\eta)\), if obtained, would therefore require \(\chi(R)\ge cR^{3/2}\) on every sufficiently large real scale.

### All finite radii and all source fields

The same-domain variance estimate also supplies
\[
1-\rho_R(L)\le\min\{1,CR/L\}.
\]
The optimizer satisfies the exact endpoint bound
\[
H(\rho)^2\le(1-\rho)^3/4.
\]
Combining these with \(b_L^{-2}\le C\kappa_L\le C\chi(L)\) and the all-ratio sliding inequality \(\chi(L)\le C(L/R)^2\chi(R)\) for \(L\ge R\) proves
\[
\boxed{\mathcal D_R(L)
\le C\frac{\chi(R)^2}{R^3}
\min\left\{1,\frac RL\right\}.}
\]
The large-radius factor is useful: taking a much larger box cannot improve this family by reducing the boundary intercept alone, because its unused slope fraction decays at the same time.

For \(U_*(h)=\inf_L\{W_Rb_L+hB_{R,L}\}\), rearrangement of the same Jensen lower response gives
\[
\sup_{h>0}3\left[\frac1{hU_*(h)}-\frac1{C_Rh^2}\right]_+
=\sup_{L\ge1}\mathcal D_R(L)
\le C\chi(R)^2/R^3.
\]
This covers any field-dependent choice of radius and probability averages of these scalar upper functions. It does not cover a different spatial choice of radius at each source site or the actual nonlinear plus-box response.

If \(\chi(R_j)=o(R_j^{3/2})\) on an original-model sequence, the entire optimized certificate would vanish along it. No such sequence is established. BC is also not an upper bound on \(\delta_R\). For ordinary free domains retaining at least \(\eta C_R\), it controls only the common conservative certificate built from the full \(W_R,B_{R,L}\). A stronger certificate using both actual \(W_{S,R}\) and \(B_{R,L}(S)\) is explicitly outside that upper bound.

## 4. The complete even posterior and the local deficit certificate

Let \(X,X'\) use two independent original finite free zero-field ferromagnetic spin replicas, with a nonnegative source and \(C=EX^2>0\). At distinct physical sites set \(q_i=\sigma_i\tau_i\). The independent local channels have
\[
K_i(dy\mid q_i)=(1+q_iT_i(y))\mu_i(dy),\qquad
|T_i|\le1,
\]
where the reference amplitude law is symmetric. All records at the same physical site are grouped first. Hard records, arbitrary channel strength and countable site exhaustion are allowed with the order of limits stated in EE.

Put
\[
\varepsilon_i=E_{\mu_i}T_i^2,\quad
F_i=E(X\sigma_i),\quad s_i=F_i^2/C,\quad
A_e=\sum_i\varepsilon_i s_i^2.
\]
The geometric hypothesis concerns the off-diagonal spin matrix \(A_{ii}=0,\ A_{ij}=G_{ij}\), not the full covariance including its diagonal. Assume
\[
\max_i\sum_{j\ne i}G_{ij}\le\rho,\qquad 0<\rho<1,\qquad
\operatorname{Tr}A^2\le L<2(1-\rho^2)\log2,
\]
and let \(a=\max_{i\ne j}G_{ij}\), with value zero for fewer than two sites. The explicit constants in EE depend on \(\rho,L\), not on the number of records or a noise-size budget.

The new even estimate is
\[
\boxed{V_m:=
\operatorname{Var}E(X^2/C\mid Y)\le K_e aA_e.}
\]
Its proof uses a genuinely centered old covariance inequality before pairing. It does not subtract two unrelated Wick upper bounds. Marking one alternating open path and summing the remaining cycles controls every even degree, including all endpoint and normalization factors. The odd energy can also be estimated on the larger domain \(\rho<1\) by conditioning on the actual observation amplitudes and using a fourth moment only for the linear sign score. This enlarged domain concerns energy; it is not a claim that the older posterior-function approximation holds on that whole domain.

Writing
\[
\mathcal J=E\{E(XX'/C\mid Y)^2\},
\]
EE proves
\[
\mathcal J=A_e[1+O(a)],\qquad
0\le\delta_Y:=\mathcal J-V_m\le\delta,\qquad
\delta_Y\ge\left[\frac1{1+a\rho}-K_ea\right]A_e.
\]
The first relative display is understood when \(A_e>0\); zero energy is handled exactly. The signed and hard local posterior preserves the allocation lattice condition because each local likelihood is an external field or a pin. Conditional FKG proves the upper deficit certificate, while monotone one-coordinate revelation proves its nonnegativity. The result is not asserted for arbitrary nonlocal or adaptive cross-site records.

At \(\rho=1/4,\ L=1/8\), the explicit proof gives \(K_e<3/5\), hence
\[
\boxed{\delta_Y\ge\frac34A_e.}
\]
The coefficient follows without a numerical simulation. A growing finite star family proves \(V_m/A_e\ge a/50\), so the general remainder cannot be replaced by a uniform \(O(a^2A_e)\). That diagnostic family has varying couplings and growing degree and is not a counterexample on the fixed cubic model.

### Consequence on the original critical grid

The B16 grid with \(N_R\asymp R\) sites and spacing of order \(R^{2/3}\) meets the displayed geometry. At full hard observation,
\[
\delta_{q_{\rm grid}}=A_e[1+O(R^{-2/3})],
\qquad \delta_R\ge\tfrac34 A_e.
\]
This is a complete posterior certificate, including its even term. Nevertheless the Gram bound gives \(A_e\le(1+\rho)s_{*,R}\), and the previously proved relative physical estimate gives
\[
\boxed{\frac{\delta_{q_{\rm grid}}}{\delta_R}
\le\frac{\mathcal J}{\delta_R}
=O(m_R^2)\longrightarrow0,\qquad
m_R=m_c(W_R/C_R).}
\]
Every source scale remains real. The result explains exactly why many hard records in this separated geometry still fail to capture a fixed fraction of the actual fourth deficit. The same ordinary free-domain treatment retains its own variance and the previous \(S_n\) probability cost; it creates no new source-current observation identity.

## 5. Arbitrary two-position endpoint compensation

For a finite zero-field pair ferromagnet, retain the raw quantities
\[
K=(3C^2-EX^4)/2,\quad D_0=\sum_iw_iF_i^3,\quad
c_{ij}=G_{ij}^2,\quad Q=c^{-1},\quad
\mathcal E= (F^2)^TQF^2.
\]
Assume that the full precision is an M-matrix: \(Q_{ij}\le0\) off the diagonal. This is an accepted theorem on finite cacti and an explicit assumption on other graphs. It is not proved for the critical cubic graph.

For \(X=\alpha\sigma_a+\gamma\sigma_b\), \(\alpha,\gamma\ge0\), put
\[
g=G_{ab},\qquad z_i=G_{ia}G_{ib},\qquad h=Qz.
\]
Weighted Cauchy–Schwarz in the two columns of \(Qc=I\) gives
\[
h\ge0,\qquad h_a\ge g/2,\qquad h_b\ge g/2.
\]
The two endpoint inequalities are strict for finite \(Q\) and \(g>0\). Keeping these charges in the arithmetic–geometric mean comparison gives the exact energy identity
\[
z^TQz=g-\tfrac12\sum_i h_i(G_{ia}-G_{ib})^2.
\]
Define the nonnegative remainder
\[
B_{ab}=(1-g)^2(h_a+h_b-g)
+\sum_{i\notin\{a,b\}}h_i(G_{ia}-G_{ib})^2.
\]
The two-sign source expansion now yields
\[
\boxed{
2K-\mathcal E-D_0
=g(1-g^2)\alpha\gamma(\alpha-\gamma)^2
+2B_{ab}\alpha^2\gamma^2\ge0.}
\]
For a connected pair with two positive weights it is strict. Zero weights, zero source and zero correlation are covered without division. Restricting to any observer window decreases the precision energy, even if source sites lie outside that window.

There is no balance requirement on the two cycle arcs. More generally, at a cycle block \(B\), use its actual effective source
\[
v_i^B=\sum_{x\in T_i}w_xG(i,x),
\]
including every exterior source in its attached component. The accepted exact compensated residual identities assemble the new estimate whenever each cycle has at most two positions with \(v_i^B>0\). The number of cycles and their observer geometry are unrestricted within this class:
\[
\boxed{\mathcal E_I+D_0\le2K.}
\]
The residuals cancel the same articulation insertion; independently prescribed block responses are not glued. Bridge edges and isolated components retain their correct contributions.

The B16 physical all-source cycle counterexample remains valid. A violating cactus must now contain a cycle block with at least three positive effective source positions. This necessary condition does not construct a three-position failure or establish a sufficient constant for arbitrary sources.

CM also retains a positive pinned third-cumulant kernel for the arbitrary-source residual. Its fourth-degree polynomial cannot be compared coefficient by coefficient with the overlap-energy residual: a mixed square coefficient is zero on one side and positive on the other even for a two-position source. Compensation between source monomials is necessary. This is a precise failure of that proof route, while the physical two-source inequality is proved.

## 6. Verification and provenance

The complete original entry, problem and frozen-start README were read before choosing the batch. Initial actual main was \(3f4424e14234e47fa5fc8c49252d5959a7e515cd\), twelve peer commits after the actual B16 publication. All 319 published own-unit blobs matched the local baseline, and three existing unpublished cache files were preserved. The complete initial own-unit tree and immediate root and research tree metadata are in [the intake](../input/batch17-remote-intake.json).

The complete BC, EE and CM manuscripts, author freezes, source identities, developmental corrections and failed routes are retained. [The complete BC review](../msg/batch17-review-boundary-certificate.md) is by the CM author; [the complete EE review](../msg/batch17-review-even-posterior.md) is by the BC author; [the complete CM review](../msg/batch17-review-cactus-two-source.md) is by the EE author. Each passes the entire actual frozen main and all its stated consequences, with no required amendment. Root's shared formation work and complete coordinating reads are recorded separately.

BC reads the relevant actual 3.3.9 response and 3.3.2 obstruction proofs and their available reviews before attribution. The old real-response review names an earlier main hash; this mismatch remains explicit. Routing-only candidates and high-dimensional one-arm papers are not imported as three-dimensional estimates. The all-ratio sliding input retains its actual dimension, temperature, kernel and scale normalization.

CM has three successful new mathematical executions: one exact original-spin enumeration on a fixed seven-vertex two-cycle model; one fixed symbolic two-arc expansion; and one rational upgraded certificate read from the already saved original moments. The symbolic program's first attempt failed on a missing import before doing mathematics and is recorded. No scan, old checker or original enumeration was rerun. BC and EE use analytic proofs and executed no mathematical program. The upgraded finite example has positive full retained remainder about \(28.2127197486\); this diagnostic check is not the theorem.

The exact B16 actual publication receipt and actual Forum communication have been copied byte for byte into new unit paths, with their original scratch artifacts preserved. [The copy identity](../input/batch17-predecessor-receipt-copy.json) separates retrospective receipts from the immutable B16 commit, which cannot contain its own resulting commit hash.

## 7. Next estimate

The priority is an original-model estimate that retains more information than the common affine boundary summary. A promising concrete comparison would keep the full nonlinear plus-box response, or compare the smaller intercept \(W_{S,R}b_L\) and smaller slope \(B_{R,L}(S)\) together on the original variance-retention event. A direct upper bound for \(A_R(\eta)\) remains the precise B16 sufficient amplitude target. A matched estimate \(b_{L_R(\eta/2)}\asymp\chi(R)^{-1/2}\) would still require the unpaid all-scale lower bound \(\chi(R)\ge cR^{3/2}\) to make that amplitude bounded. Each route must retain its actual all-scale and same-domain quantifiers.

For the finite-cycle route, the positive pinned kernel and the endpoint remainder provide explicit algebraic material for at least three effective source positions. Any proposed constant must survive the existing physical B16 counterexample and use actual nonnegative block sources. Independent repeated-block amplification with incompatible articulation responses remains invalid.

For the observation route, the complete sparse local certificate is now quantitatively accounted for. A new branch must identify additional structure outside that geometry and preserve the physical law. More noise expansions or repetitions of the sparse-grid calculation have no present evidence of improving critical capture.

All original field-law, moment, non-Gaussian, OS, separated-kernel and Möbius obligations remain open as recorded in [status](status.md). The batch supplies new precise finite and conditional bridges and new limitations of specific methods; it does not claim the requested conformal scaling limit.
