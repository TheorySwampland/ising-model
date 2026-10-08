# Independent review of the reconstructed full-plane Hilbert theorem

Adopted in Ising 3.3.3, batch 70. The complete frozen 329-LF review is unchanged below; it is the one new independent nonauthor review of the new IHR reconstruction. Root and the historical IH author remain author-side. Post-freeze FE/ID attribution is recorded in the [source audit](../input/full-plane-hilbert-source-audit.md), without changing either frozen body. [Exact originals and adoption map](../input/full-plane-hilbert-intake/frozen-manuscripts.json).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **review_native_initial_cost**. Author of the new reconstruction: **current_six_degree_continuation**.

**Verdict: PASS for all IHR1–IHR41 at their stated fixed-source, fixed-target and fixed-profile scope. No mandatory mathematical correction was found.** The actual fixed-source current limit has complete finite-component mass. An averaged inequality under the true squared plane marginal pays the remaining conditional-component tail. This proves the absence of a Hilbert defect, strong convergence with the correct factor two, and the complete original erasure compensator with its two distinct gain terms.

The manuscript does **not** prove IHR42?, a recovery rate uniform in the geometric scale, or the original non-Gaussian conformal-limit theorem. Fixed-\(q\) terminal convergence and an exact integral formula for a residual do not supply a uniform tail of that integral.

## R1. Exact object, reconstruction history and independence

The reviewed new author v1 is **full-plane-hilbert-reconstruction.md**, frozen at **2026-10-08 11:46:54 UTC**: **46,616 bytes / 648 LF**, SHA-256 **fe48a7ea510f2ac3c101e3b2419f519ffd2b8aa3fc3fd61b3f0f3b05efb5559f**, Git blob **d6abb3d63ceca24c83ec5fa5a252e2cb20eb61d7**. Its complete ledger is 21,714 bytes / 500 LF; primary-scope record 4,240 bytes / 110 LF; author retrieval capture 121,708 bytes / 66 LF; freeze 9,093 bytes / 213 LF. All five exact UTF-8 objects were independently fetched and their byte counts, LF counts, SHA-256 and Git blob hashes checked. The accompanying reviewer ledger records every identity.

I did not read this new manuscript or contribute a proof step before its freeze. Root and retained_profile_continuation have author-side roles in the old IH development and reconstruction background; their checks are not this independent review. The present IHR author previously wrote the old IH independent review, and explicitly became an author when writing the new reconstruction. That old review is a historical proof source, not an independent certificate for IHR.

The old 414-LF author body, historical blob c5b66abe578a65d3a458d19bdd7e93aeff9fc5ab, remains unrecovered. I have not recreated it or claimed that IHR restores its bytes. The actually recovered 190-LF review, 347-LF ledger and 351-LF freeze were read in full. I previously independently reviewed D; its published review is my own prior work and is disclosed as such. This neither makes me an IHR author nor creates another independent vote for D. All source units are treated by their hypotheses and proofs, not status or numbering.

## R2. Actual source coverage and its limits

I read the entire new 648-LF author manuscript, full 500-LF ledger, 110-LF scope and 213-LF freeze. I parsed and identity-checked the full author capture, but did not read every escaped byte of its serialization as a separate mathematical text. Instead, the original primary proofs needed here were freshly reopened and read independently.

| Direct source | Exact body freshly read in this review | Use and boundary |
| --- | --- | --- |
| HP, current-hit-prediction.md | 474 LF, all | Normalized coefficients, repeated physical roots, finite signed-field identity and original infinite-event restrictions |
| RS, reflected-current-screen.md | 375 LF, all | Complete finite Eq. (8) Walsh/GKS proof and its actual plane marginal; later scale/torus material is not an IHR premise |
| Published D and its published review | 276 and 264 LF, all | Positive disagreement/coloring, same-spin likelihood, finite Hilbert gains and clock hazard; the review was my previous independent work |
| Published PD and its published review | 236 and 287 LF, all | Uniform arbitrary-plane-pattern kernels, DLR passage, actual records and exact plane normalizer; the prior reviewer is the new IHR author |
| Recovered old IH review, ledger and freeze | 190, 347 and 351 LF, all | Proof architecture and historical scope only; not recovery of the old author body and not independent certification of IHR |

These are the exact immutable texts bound in the reviewer ledger, not a claim to have fetched every historical artifact mentioned inside their ledgers. D's actual published body is used as obtained. Merely removing its two adoption lines does **not** reproduce its recorded old raw identity; no such recovery claim is made. The corresponding banner-removal identity checks for DR, PD and PDR have their narrower, separate meaning.

For [ADS v3](https://arxiv.org/html/1311.1937v3), the fresh displayed coverage is renderer LF 0–246, 260–323 and 339–569, including every line 352–559 of §§2.2, 2.3 and 3.1. I read the finite-current parity interface, mixed free/plus current limit, uniqueness proof for a possible infinite cluster, and the no-percolation interface. The established nearest-neighbor critical-continuity theorem remains an input. This is not a full-paper, Appendix A mixing-proof, or complete critical-continuity proof audit.

For [DSS v3](https://arxiv.org/html/2107.09243v3), fresh coverage is LF 25–80 and 111–296, including the finite setup, complete Theorem 1.1 induction, complete Lemma 2.1 proof, and both Corollary 1.3 proofs through LF 286. I checked the arbitrary signed background and nonnegative perturbation hypotheses. No high-temperature mixing theorem or signed-field-ray monotonicity is used. The pinned versions are ADS v3 of 2014-06-29 and DSS v3 of 2022-03-28; a renderer template date is not a new paper version.

The hashes of primary retrieval records identify those exact tool returns, not complete original HTML or PDF bytes. HJK attribution in D is inherited attribution; no new direct HJK premise is needed because the finite positive-law algebra is reconstructed below. No new numerical experiment, graph search or prior diagnostic was run.

## R3. IHR1–IHR4: finite normalizations and all physical labels

The lattice model is the prescribed nearest-neighbor zero-field critical free state on \(\mathbb Z^3\), with \(P=\{x_1=0\}\), \(D=\{x_1>0\}\), and reflection fixing every point of \(P\). Initially the target \(Z=\sum_{x\in D}b_x\sigma_x\) is a finite nonnegative linear combination. Every finite-graph algebraic formula allows finite nonnegative pair couplings and arbitrary finite common real fields.

The normalized spin partition includes \(2^{-|U|}\), so its zero-field value equals the vacuum-current partition and the partition of an empty or isolated zero-field spin set is one. Current weights remain \(\prod_eJ_e^{n_e}/n_e!\). The coefficient \(W_{xy}(C)\) uses two currents on the entire induced \(C\), boundaries \((\{x\}\triangle\{y\},\varnothing)\), connected union on all of \(C\), and both retained physical labels. Thus \(x=y\) cancels parity but not the root, and \(W_{xx}(\{x\})=1\). Positivity of \(W_Z(C)\) uses only \(b_xb_y\ge0\) and entrywise \(W_{xy}(C)\ge0\); no matrix positivity is assumed.

For two actual replicas with their common signed field, write \(S=\{\sigma\ne\tau\}\), \(d=(\sigma-\tau)/2\) on \(S\), and \(a=(\sigma+\tau)/2\) on its complement. Their doubled energy is
\[
2\sum_eJ_e(a_{e^-}a_{e^+}+d_{e^-}d_{e^+})+2\sum_xh_xa_x.
\]
Edges crossing \(S\) contribute zero. The pair normalization is \(2^{-2|U|}/\mathcal Z_U(J,h)^2\), while summing the two disjoint spin systems contributes \(2^{|U|}\). Therefore the disagreement-set law is exactly IHR4a, including \(2^{-|U|}\). Given \(S\), the \(d\) spins have zero field and couplings \(2J\).

The identity \(\operatorname{Var}_hZ=2E(\sum_{x\in S}b_xd_x)^2\) then gives the unnormalized positive marked weight in IHR4b. Its total is a variance, not one. No normalization by a zero target variance is required, and the source-marked \(S\) law must not be replaced by the unweighted disagreement law.

Fix a connected total current on \(C\), with \(m\) labelled edge copies. The incidence rank is \(|C|-1\); the first-color parity is feasible, and there are \(2^{m-|C|+1}\) allocations. The complement has empty boundary. Including binomial allocation weights gives
\[
W_{xy}(C)=2^{1-|C|}
\sum_{\partial n=A_{xy},\ n\ {\rm connected\ on}\ C}w_{2J,C}(n).
\]
This includes the rooted singleton, zero-coupling edges with forced count zero, and repeated labels.

Extraction of the marked root component forces all crossing occupations to vanish. On \(U\setminus C\), the disagreement normalization gives the complementary factor
\(2^{|U|-|C|}\mathcal Z_{U\setminus C}(J,h)^2\).
Combined with IHR4b, the remaining factor is \(2^{1-|C|}\), precisely the coloring coefficient. The resulting finite variance formula IHR4 has coefficient one. These are absolutely convergent finite-graph sums; no signed ghost-current probability or truncated occupation expansion is substituted.

## R4. IHR5: one local deletion observable under the original law

For a finite vertex set \(C\), \(L_C\) cancels every incident lattice edge exactly once. In a box, isolated spins left after this cancellation contribute normalized factor one, so
\[
E_{\mu_N}L_{C,N}=\mathcal Z_{Q_N\setminus C}/\mathcal Z_{Q_N}.
\]
For fixed \(C\), all incident edges are eventually contained in the box, making \(L_{C,N}=L_C\) from that point onward. Bounded-local-observable convergence then proves \(a_{C,N}\to a_C\).

After actual pins \(B\) disjoint from \(C\), the same cancellation removes the fields induced on \(C\) by edges to those pinned spins. The numerator deletes \(C\) and restricts the remaining fields; it does not replace deleted spins by another boundary pattern. The infinite ratios are conditional expectations of this same original \(L_C\), never ratios of infinite partition functions.

## R5. IHR6–IHR8: the correct vacuum pair and absence of percolation

Critical plus magnetization tending to zero identifies plus and minus spin states by monotone coupling, and sandwiches every Gibbs state. In particular the prescribed free state is unique. In the ADS all-even-count formula IHR6, the local spin expectations for the free and plus conventions consequently agree. Inclusion-exclusion recovers all finite parity probabilities. Conditional on the finite parity vector, the count kernels are independent parity-conditioned Poisson kernels, unchanged by the outer box or boundary convention. Thus the two full local current laws agree. Their finite-edge distributions converge in total variation, not merely at individual support indicators.

This identification is essential: the established ADS cluster-uniqueness input concerns its mixed free/plus pair. Only after identifying the two individual current laws does it apply to two independent free currents here. Nearest-neighbor positive couplings satisfy the stated translation, ferromagnetic, summability and connectivity assumptions. I do not add a current FKG premise.

For distinct fixed \(x,y\), a connection restricted to a fixed path box is a finite-edge event. Finite switching bounds its probability by \(G_N(x,y)^2\). First passing the outer box and then increasing the path box proves IHR7. An unrestricted connection was never treated as a cylinder event.

The correlation decay used next also has the correct uniform meaning. When \(y\) lies outside a growing box about \(x\), condition on that outside configuration. The conditional mean at \(x\) is bounded in absolute value by the plus magnetization of the box. Hence \(G(x,y)\to0\) uniformly as the distance grows.

Let \(N_B\) count vertices of \(B\) in an infinite current component, and \(p=P(0\leftrightarrow\infty)\). Translation invariance gives \(EN_B=p|B|\). Uniqueness of a possible infinite component makes
\(E N_B^2\le\sum_{x,y\in B}P(x\leftrightarrow y)\).
Cauchy–Schwarz and IHR7 yield IHR8. In growing cubes, nearby ordered pairs have vanishing density and the remaining correlations are uniformly small. Thus \(p=0\), and the countable union over lattice roots excludes every infinite component in this actual vacuum pair. This argument uses the original law and fixed-path passage, not an infinitely pinned-domain percolation assertion.

## R6. IHR9–IHR12: normalized fixed-source transfer and uniform integrability

For one fixed finite even source set \(A\), choose fixed finite paths pairing its vertices and take their edge symmetric difference \(F_A\). On those edges the map \(T_A:n_e\mapsto n_e+(-1)^{n_e}\) exchanges \(0\leftrightarrow1,2\leftrightarrow3,\ldots\). It is a nonnegative-count involution and changes boundary parity by exactly \(A\).

A change of variables in the finite vacuum-current sum gives
\[
E_N^0[D_A f(T_A n)]=G_{A,N}E_N^A f,\qquad
E_N^0D_A=G_{A,N}.
\]
The density is \(w(T_A n)/w(n)\) evaluated before the pushforward. Its factors are \(\beta_c/(n_e+1)\) for even \(n_e\) and \(n_e/\beta_c\) for odd \(n_e\). Its normalizer is \(G_{A,N}\), not one. Empty \(A\) gives the identity map and density one.

The fixed polynomial bound \(D_A\le C_A\prod_{e\in F_A}(1+n_e)\) combines with the parity-conditioned exponential moments in IHR11. These are finite for every fixed \(t\), and independent of outer volume. Mixing over the finitely many parity vectors preserves the bound. Consequently a fixed \(L^p\) moment, \(p>1\), is uniformly bounded; there is genuine uniform integrability.

A fixed pairing, GKS and positive finite-path pair lower bounds give \(G_{A,N}\ge c_A>0\) once the paths fit. Local spin convergence yields \(G_A>0\). Truncate the density for a bounded finite-edge test, pass the local limit, and remove truncation by the moment bound. Taking \(f=1\) also checks total mass. This proves the exact normalized pushforward IHR12.

For two fixed even source sets, apply this to the two independent colors. Before the finite modifications their joint law is absolutely continuous with respect to the vacuum pair, which has only finite components. Altering finitely many edges can join only finitely many of those finite components. It cannot create an infinite component. This proves the claimed fixed-source result, with every physical root retained. The paths, density moments and positive source normalizers depend on the fixed sets; no estimate uniform in growing sources is obtained.

## R7. IHR13–IHR17: complete component mass and every finite pin atom

On the locally finite nearest-neighbor graph, the event \(C_x=C\) for a prescribed finite \(C\) is determined by finitely many edges: the internal union must connect \(C\), and every crossing edge must have zero count in both colors. Its probability therefore passes through the fixed-source local total-variation limit. Finite factorization gives
\[
G(x,y)P^{A_{xy},0}(C_x=C)=W_{xy}(C)a_C^2.
\]
Distinct sources must lie in the same finite component, since a finite component cannot contain exactly one odd-degree vertex. A repeated pair still selects its root component. All limiting components are finite by R6, so their probabilities exhaust one. Summing the identity, and then the nonnegative source coefficients, proves both complete identities IHR14.

The nonnegative arrays \(w_N(C)\) converge pointwise to \(w(C)\), and their total masses converge to the same finite variance. Domination of \(\min(w_N,w)\) by \(w\) in the displayed minimum identity proves full \(\ell^1\) convergence. This justifies the ordered tail IHR15: first \(\limsup_N\), then \(K\to\infty\), while the target stays fixed. Local convergence alone would not give that tail.

For a fixed actual finite pin pattern \(\eta\), positivity of \(L_{C,N}\) gives
\[
p_{B,N}(\eta)r_{C,N}^B(\eta)\le a_{C,N}.
\]
Finite energy gives \(p_B(\eta)>0\), and local convergence bounds its reciprocal along the outer limit. Thus each conditional component mass is at most \(p_{B,N}(\eta)^{-2}w_N(C)\). This pays the entire conditional tail by the already proved unconditional tail. On any fixed component, the conditional bounded-local expectation converges through finite joint spin probabilities.

Passing the full finite signed-field sum therefore yields IHR17 at every actual finite pin atom, including records overlapping the original source. Pinned source spins contribute constants; the surviving coefficients are unchanged. Countability of finite pin sets and their finite pattern spaces allows common almost-sure versions whenever subsequently needed. No bound uniform in increasing \(B\), and no percolation theorem for infinitely many signed pins, is inferred.

## R8. IHR18–IHR21: the provisional defect and factor two

For any deterministic finite exhaustion \(I_n\uparrow P\), the bounded likelihood martingales \(r_C^{I_n}\) converge for each fixed \(C\) avoiding \(P\), as do the conditional first and second moments of \(Z\). There are countably many coordinates. Fatou yields only
\[
\kappa_P=\operatorname{Var}(Z\mid\sigma_P)
-\sum_{C\cap P=\varnothing}W_Z(C)(r_C^P)^2\ge0.
\]
This correctly leaves a possible loss of mass.

Embedding all vectors in one \(\mathbb R\oplus\ell^2(\mathscr C)\), with excluded coordinates zero, gives
\[
\|\Psi_n\|^2=E[Z^2\mid\sigma_{I_n}],\qquad
\|\Psi_P\|^2=E[Z^2\mid\sigma_P]-\kappa_P.
\]
Coordinate measurability in a separable space, these finite pointwise norms and their integrable bounds establish genuine Hilbert-valued \(L^2\) random variables before projection is invoked.

For \(B\subset P\) finite, the common original likelihood gives
\(E[r_C^P\mid\sigma_B]=r_C^B\) on \(C\cap P=\varnothing\).
Subtracting the squared conditional mean of \(\Psi_P\) from its conditional second norm, and using IHR17, gives
\[
E[\|\Psi_P-E[\Psi_P\mid\sigma_B]\|^2\mid\sigma_B]
=H_B-E[\kappa_P\mid\sigma_B].
\]
The component set in \(H_B\) is exactly the entire remaining plane \(P\setminus B\), not an arbitrary moving hit set. Conditional Tonelli is justified by nonnegative square terms and the norm bound.

Let \(\Pi_n\Psi_P=E[\Psi_P\mid\sigma_{I_n}]\). The scalar and plane-avoiding coordinates of \(\Psi_n\) and \(\Pi_n\Psi_P\) agree by the tower property. Their difference \(e_n\) occupies only components hitting \(P\) but avoiding \(I_n\), and is pointwise orthogonal to both \(\Psi_P\) and its projections. The total-norm identities and projection theorem give
\[
E\|e_n\|^2=E\kappa_P+E\|\Psi_P-\Pi_n\Psi_P\|^2,\quad
E\|\Psi_n-\Psi_P\|^2=E\kappa_P+2E\|\Psi_P-\Pi_n\Psi_P\|^2.
\]
Both the sign of the defect and the factor \(2\) in IHR21 are correct. Coordinate martingale convergence by itself does not prove \(\kappa_P=0\).

## R9. IHR22–IHR23a: uniform arbitrary-plane kernels and the actual DLR product

The plane field \(g(\tau)\) is allowed to have arbitrary signs. The outer field lies between \(-h_N\) and \(h_N\); plane-neighbor and outside-half-box edges are distinct, including at corners. The two intermediate fields \(g+b\) and \(g\) need not be comparable to each other.

A common-site, common-uniform finite heat-bath coupling keeps both intermediate configurations between those for \(g-h_N\) and \(g+h_N\). Finite-state stationary Cesàro averages provide the required joint Gibbs coupling without any uniform mixing-time assertion. The disagreement probability at an extreme ordered spin pair equals half the magnetization difference. A union bound on fixed \(K\) gives the first line of IHR22.

DSS Theorem 1.1 is used with background \(g\) and nonnegative perturbation \(h_N\), then spin-flip symmetry at zero background. Its hypotheses allow every actual \(\tau\). Only after that comparison do all remaining fields become nonnegative. Embedding \(D_N\) into \(Q_N\), restoring positive couplings and adding the other plus-boundary fields permits GKS. The old \(h_N\) is exactly the restriction of the full-box external-plus field, so the upper bound is \(\sum_{x\in K}m^+_{Q_N}(x)\to0\), uniform in both \(\tau\) and \(b\). Signed-background coupling monotonicity is not assumed.

Conditioning a larger half-box on the exterior of \(D_N\) produces a mixture of precisely these kernels. Thus all fixed finite marginals are uniformly Cauchy in \(\tau\); their compatible limits define a measurable kernel \(\nu^\tau\), since finite kernels depend on finitely many plane spins.

For the original infinite critical state, finite DLR is first applied after conditioning on both the plane and the exterior of \(Q_N\). At that level the two open half-boxes factor, but their exterior boundary patterns may be correlated. The deterministic uniform error permits replacement of each local half-kernel before integrating over those exterior patterns. Products incur the sum of the two total-variation errors. Passing on a countable cylinder algebra gives the actual conditional product IHR23 for \(\mu_P\)-almost every plane pattern.

Consequently \(E[m_P^2]=E[Z\theta Z]\), while the centered identity is
\(\operatorname{Var}(m_P)=\operatorname{Cov}(Z,\theta Z)\).
These conventions give IHR23a. Cylinder approximation and \(L^2\) contraction extend the product identities to \(L^2\) half-space targets. This is the complete microscopic lattice plane, not a conditional law of a limiting macroscopic field.

## R10. IHR24–IHR26: true squared plane weight and fixed-component passage

The full finite plane marginal has weight
\[
q_N(\eta)\mathcal Z_{D_N}(g^\eta)^2/\mathcal Z_{Q_N}.
\]
Multiplication by the squared ratio for deleting \(C\subset D_N\) replaces both half partitions by \(\mathcal Z_{D_N\setminus C}(g^\eta)\). Summation over the same plane pattern deletes \(C\) and \(\theta C\), giving
\[
E_{\mu_N}(r_{C,N}^{P_N})^2
=\mathcal Z_{Q_N\setminus(C\cup\theta C)}/\mathcal Z_{Q_N}.
\]
There is one full-box normalized partition ratio on the right. A free-plane measure, a one-half marginal or an independently sampled pinned graph would give another expression.

For fixed \(C\), the off-plane support \(K_C\) and the finitely many plane coordinates of \(L_C\) are fixed, and \(M_C=\|L_C\|_\infty\) is finite. The uniform local-kernel bound gives
\[
\sup_\tau|r_{C,N}^{P_N}(\tau)-\nu^\tau L_C|
\le2M_Cd_N(K_C).
\]
The factor \(2\) matches the convention \(|Ef-E'f|\le2\|f\|_\infty\|\mu-\mu'\|_{\rm TV}\). The kernel representative equals \(r_C^P\) almost surely under the actual plane law.

To integrate under changing \(\mu_N\), approximate this limit first by the ratio from one fixed large half-box. That is one bounded plane cylinder, so local spin convergence applies. The uniform approximation controls both outer laws and their squared functions. This justifies IHR25a; weak convergence on an unspecified moving nonlocal function is not used.

The alternate product check also passes: \(L_C\) and \(L_{\theta C}\) are conditionally independent with equal means given the plane. There is no edge joining the two open halves, so their product cancels each incident edge of \(C\cup\theta C\) once. It is exactly \(L_{C\cup\theta C}\).

A connected component with a target source in \(D\) that avoids \(P\) stays entirely in \(D\). The preceding identities therefore give precisely the mean-defect formula IHR26. At this point its vanishing is still unproved, as the author correctly states.

## R11. IHR27–IHR29: the averaged reflected inequality and a paid tail

I independently rebuilt the complete finite RS Eq. (8) proof in the normalization used here. For \(U\subset D_N\), expand every \(U\)-to-plane interaction into its \(\cosh\) factor and \(\tanh\) monomial. The resulting Walsh coefficients in IHR27 are nonnegative zero-field spin correlations. In the corresponding expansion for \(D_N\), the same edge subsets remain available, their correlations are larger by zero-field domain GKS, and every extra common \(\cosh\) factor is at least one. All additional terms have nonnegative coefficients. This proves coefficientwise nonnegativity of both \(p_U\) and \(p_{D_N}-p_U\).

Products of Walsh monomials reduce by parity and retain coefficient positivity. Every monomial has nonnegative expectation under the zero-field ferromagnetic plane weight \(q_N\). Hence
\[
\sum_\eta q_Np_U(p_{D_N}-p_U)\ge0.
\]
This is an integrated polynomial comparison, not pointwise positivity of the polynomial on every signed plane pattern.

For \(U=D_N\setminus C\), multiply by \(\mathcal Z_U(0)^2/\mathcal Z_{Q_N}\). The first squared term is \(E(r_{C,N}^{P_N})^2\); the product term is \(r_{C,0}^{D_N}E r_{C,N}^{P_N}\). The tower identity gives the latter mean as \(a_{C,N}\). Thus the exact averaged inequality IHR28 follows, with the original squared plane marginal throughout.

Multiplying by \(W_Z(C)\) and applying Cauchy–Schwarz **on the tail** gives
\[
\sum_{C\not\subset Q_K}u_N(C)
\le
\left(\sum_{C\not\subset Q_K}w_N(C)\right)^{1/2}
\left(\sum_{C\subset D_N}W_Z(C)(r_{C,0}^{D_N})^2\right)^{1/2}.
\]
The first sum may be enlarged from half-box components to all full-box components. The second is exactly the finite free half-box variance by IHR4. Positive source coefficients and zero-field GKS bound it by the full-box variance, hence by \(\|Z\|_\infty^2\). This proves every line of IHR29.

The first factor has already been paid in the ordered limit IHR15. No conditional component tightness, infinite half-space current theorem, current association or uniform control of \(M_C\) as \(C\) grows is used. Large-component constants are bypassed by the tail comparison; only each fixed component was passed using IHR25.

## R12. IHR30–IHR31a: elimination of the defect and both initial contributions

For fixed \(K\), only finitely many \(C\subset Q_K\) occur. Their masses converge, and IHR29 permits passage of the whole nonnegative sum. In the finite box its total is
\[
\operatorname{Var}_{\mu_N}Z-\operatorname{Cov}_{\mu_N}(Z,\theta Z)
\]
by actual finite reflection and the finite variance expansion after all \(P_N\) pins. Both quantities converge at fixed finite target support. Comparing with IHR26 proves \(E\kappa_P=0\). Since \(\kappa_P\ge0\), it vanishes almost surely, giving the complete conditional identity IHR30.

Substitution into IHR20a proves the exact whole-remaining-plane Hilbert residual. Substitution into IHR21 and the Hilbert martingale theorem proves strong \(L^2\) convergence for every deterministic finite exhaustion. The geometric outer boxes used to pay tails need not equal the observation windows.

At the empty record,
\[
H_\varnothing
=\operatorname{Cov}(Z,\theta Z)
+\sum_{C\subset D}W_Z(C)\big(a_{C\cup\theta C}-a_C^2\big)
=\operatorname{Var}(\Psi_P).
\]
Each summand in the likelihood contribution is nonnegative, since it is \(W_Z(C)\operatorname{Var}(r_C^P)\). It cannot be dropped from the equality or silently included in the target's prediction energy. The zero target gives zero throughout and requires no auxiliary division.

## R13. IHR32–IHR34: complete countable clocks, actual flags and terminal projection

For deterministic \(q_i\ge0\) with \(Q=\sum_iq_i<\infty\), the given independent uniforms define exactly the rational clocks. For \(q_i>0\), their survival is \((1+\alpha q_i)^{-1}\), and the conditional hazard while unrevealed is \(q_i/(1+\alpha q_i)\). At \(q_i=0\), the time is infinite and the site never contributes a jump. The hazard is not the marginal probability derivative.

For every finite \(A\), \(E|B_A|\le AQ\), so only finitely many jumps occur on every bounded strength interval almost surely. Countability and continuity exclude simultaneous finite reveal times. If all \(q_i>0\), each individual site is revealed at some finite random time almost surely, and a countable intersection covers every site. This makes no assertion of a common finite completion time.

The full reveal-history filtration contains all current success and failure flags, revealed times and their observed spins. Clock history and order are spin independent before revelation. Conditional on the current mask and values, this extra metadata carries no further spin information. Because the finite-mask family is countable, the right side of IHR33 is precisely the fixed-mask \(\mu\)-predictor evaluated at the actual realized mask. It does not forget the mask or introduce a fresh spin sample.

For hard-record projection identities, adjoining the same independent clocks or flags to \(\sigma_P\) leaves its predictor unchanged and supplies genuine nesting. The flags themselves are not measurable from \(\sigma_P\). The terminal increasing filtration contains the whole plane when every precision is positive. Since \(\Psi_P\) is plane-measurable and in Hilbert \(L^2\), the martingale theorem proves IHR34 at this one fixed \(q,Z\).

Its two coordinate groups give exactly the target residual \(\Delta_Z\) and the likelihood residual \(\mathcal L_Z\). Their sum is \(\mathcal H_q\), and the uncentered energy convention is consistent: constants cancel in an energy difference. If some \(q_i=0\), the same decompositions hold, but the terminal projection reveals only the positive-precision support. The whole-plane zero-limit assertion then need not hold. The manuscript makes this restriction explicit.

## R14. IHR35–IHR38: finite energy, two true gains and the countable compensator

The single-site DLR mean of an unrevealed spin is bounded in absolute value by \(\tanh(6\beta_c)\). Taking its conditional expectation given an actual finite record omitting that site preserves this bound. Therefore
\(v_i(B)=1-E[\sigma_i\mid\sigma_B]^2\ge\nu=\operatorname{sech}^2(6\beta_c)\).
This is a bound on the prior after the other information; it is not a bound after the spin itself has been revealed.

For each binary spin, the conditional predictor of a Hilbert vector is affine in that spin. The scalar-coordinate gain is
\(\operatorname{Cov}(Z,\sigma_i\mid\sigma_B)^2/v_i(B)\),
because \(\sigma_i\) is plane-measurable and the tower identity replaces \(m_P\) by \(Z\) in this covariance. The other coordinates give exactly the conditional second moments of
\(r_C^{B\cup\{i\}}-r_C^B\).
Conditional Hilbert variance decomposition therefore gives every equality in IHR36:
\[
g_i^Z(B)+g_i^L(B)
=H_B-E[H_{B\cup\{i\}}\mid\sigma_B]\in[0,H_B],
\qquad H_B\le\operatorname{Var}(Z\mid\sigma_B)\le\|Z\|_\infty^2.
\]
The next spin value has its true conditional law. This is an averaged decrement, not monotonicity along each realized branch.

Between reveals, only independent clock survival information changes, so the spin predictor remains constant. The total conditional jump intensity is at most \(Q\), and both pre- and post-jump \(H\) are uniformly bounded at the fixed target. Expected absolute total jump size on a finite interval is therefore finite. The actual marked-jump compensator is legitimate and yields IHR37. The predictable version uses \(B_{s-}\); changing it to \(B_s\) affects only a \(ds\)-null set. Tonelli applies to the nonnegative expected gains.

The same argument applies separately to each orthogonal coordinate group, each bounded by the total residual. When all \(q_i>0\), both terminal residuals vanish by IHR34. Monotone convergence of their nonnegative integrated gains gives the two separate infinite integrals IHR38. This proves the integral equalities without differentiating an uncontrolled infinite component sum or commuting a geometric-scale limit with a generator.

At strength zero, the target integral equals \(\operatorname{Cov}(Z,\theta Z)\); the likelihood integral equals the extra nonnegative sum in IHR31a. An inequality absorbing the second into the first is not provided or needed for the stated theorem.

## R15. IHR39: summable sources and real increasing envelopes

For \(b_x\ge0\), \(\sum_xb_x<\infty\), positive finite truncations converge uniformly to bounded \(Z\). First and second conditional moments converge uniformly as well. On every finite \(C\), \(W_{Z_k}(C)\uparrow W_Z(C)\). Monotone convergence therefore passes the complete identities IHR14, IHR17 and IHR30 to the full summable target. Repeating the norm and projection arguments gives the strong Hilbert statement and clock compensator, with bounds depending on this target. No uniformity in an \(R\)-indexed family is created by removing the cutoff.

If \(Z+F\) and \(Z-F\) are increasing, comparison with the all-plus and all-minus configurations bounds the real \(F\). Clamping spins outside a finite \(K\subset D\) to minus changes \(F\) by at most \(2\sum_{x\notin K}b_x\), since the original and clamped configurations are ordered. This supplies a genuine uniform finite-cylinder approximation, including when \(F\) is not itself linear.

The actual finite-pin conditional spin laws are associated: finite signed-field FKG passes through the fixed-atom outer limit. Apply it to the two pairs \(Z+F,\theta Z-\theta F\) and \(Z-F,\theta Z+\theta F\). Their mixed terms cancel on addition, leaving twice the difference of the reflected covariances. The actual conditional product and tower identities identify these covariances with the corresponding hard-minus-\(B\) prediction gaps. Uniform cylinder approximation and then the independent mask average give IHR39. This does not use FKG of disagreement sets or positivity for arbitrary signed current coefficients.

## R16. IHR40: the original full Gaussian record and the local lower comparison

The Gaussian experiment uses exactly \(Y_i=\sqrt{\alpha q_i}\sigma_i+N_i\), with independent standard noises. In a finite hybrid comparison, omit channel \(i\) and condition on all other channels, obtaining background \(\mathcal A\). Those channels depend only on other spins and independent auxiliary randomness. Conditioning further on all spins except \(i\) leaves its original single-site DLR law. The same finite-energy bound therefore gives \(v=\operatorname{Var}(\sigma_i\mid\mathcal A)\ge\nu\), even though the other channel fields may be signed and large.

For any square-integrable spin target in this local comparison, binary regression is
\(E[F\mid\sigma_i,\mathcal A]=c+a\sigma_i\)
with its actual random \(a\). Noise independence makes the Gaussian increment \(a^2\) times the posterior mean variance of \(\sigma_i\). Projection onto the centered linear observation gives
\[
a^2\operatorname{Var}(E[\sigma_i\mid Y_i,\mathcal A]\mid\mathcal A)
\ge a^2\frac{s v^2}{1+s v}
\ge a^2v\,\frac{\nu s}{1+\nu s},\qquad s=\alpha q_i.
\]
The final quantity is exactly the gain for an independent rational erasure with success probability \(\nu s/(1+\nu s)\). The last inequality uses that \(v\mapsto sv/(1+sv)\) is increasing, and it includes \(s=0\).

For each replacement the omitted-channel background has the same actual distribution on both sides. The random \(a^2\) is retained inside that conditional comparison, so correlation with \(v\) is not discarded. Finite hybrid telescoping proves the energy ordering; increasing finite observation windows proves the countable ordering by \(L^2\) martingale convergence. No square-summable Gaussian noise vector is asserted.

To prove the sign of the hard-minus-Gaussian gap, adjoin the hard plane to the Gaussian record and use independent noise to identify its predictor with \(E[F\mid\sigma_P]\). The hard and noisy sigma-fields themselves are not declared nested. Combining this with IHR39 at strength \(\nu\alpha\) proves all of IHR40. The lower comparison needs neither small site precision nor a profile bound uniform in \(R\). Its terminal zero conclusion still requires positivity of every plane precision. The public full-record theorem concerns the envelope targets stated in IHR39; the more general \(L^2\) binary-regression calculation alone does not remove that envelope from the Hilbert upper bound.

## R17. IHR41 and IHR42?: exact calibration and the unproved scale tail

At each fixed real \(R>0\), define \(T e_i=\sqrt{w_R(i)}\sigma_i\) into \(L^2(\mu)\). Since \(\sum_{i\in P}\|Te_i\|_2^2=\sum_{i\in P}w_R(i)<\infty\), \(T\) is Hilbert–Schmidt and \(T^*T\) is the exact positive trace-class plane covariance matrix in IHR41. Its origin diagonal is one, so its norm is positive. Consequently the original \(q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}\) is positive and summable for every such \(R\).

This uses the full Gaussian plane profile and original covariance normalizer. No finite-box, deleted-graph, bulk, compact-patch or retuned normalizer is substituted. The IHR theorem itself needs no SQ power estimate; the same-SQ estimates in PD are background compatible with this definition, not additional inputs to fixed-\(R\) completeness.

The proof fixes \(R\), the source and the precision profile before the outer-volume, source-cutoff and observation-window passages. It then proves the strength terminal statements at that one \(R\). Fixed-source density constants, positive \(G_A\), the component tail, \(K_C,M_C,d_N(K_C)\), target supremum norms and \(Q_R\) have no established bound sufficient for the required scale order.

Thus IHR42? and its Gaussian counterpart remain open. A bound
\[
\lim_{M\to\infty}\limsup_R\mathcal H_{q_R}(M)=0
\]
would be sufficient by IHR39–IHR40; it is not proved by the existence or fixed-profile integrability of IHR38. A hypothetical already specified same-SQ branch \(\delta_R\to0\) does not change that logical distinction. The manuscript neither proves such a branch exists nor derives a Binder floor, original native gate, full-field normalization, uniqueness of a scaling limit, or conformal covariance.

## R18. Coverage, disposition and immutable boundary

| Manuscript range | Complete independent reconstruction |
| --- | --- |
| IHR1–IHR5, including IHR4a–c and IHR5a | Actual finite positive-law expansion, all physical repeats, normalized coloring/complement factors and one local deletion observable |
| IHR6–IHR12 | Mixed-to-free current identification, fixed-path no-percolation argument, exact fixed-source involution with normalization and uniform integrability |
| IHR13–IHR17 | Exhaustive root components, full-box \(\ell^1\) tail and every finite actual pin atom |
| IHR18–IHR21, including IHR19a and IHR20a | Provisional defect, measurable square-summable Hilbert vector, exact residual and factor \(2\) |
| IHR22–IHR26, including IHR23a and IHR25a | Arbitrary-plane uniform kernels, original DLR product, squared plane marginal and fixed-component passage |
| IHR27–IHR31a | Complete Walsh/GKS proof, actual averaged ratio bound, tail Cauchy–Schwarz, vanishing defect and strong convergence |
| IHR32–IHR38, including IHR32a | All flags, correct conditional hazards, fixed-\(q\) terminal projection, finite-energy gain and two countable compensators |
| IHR39–IHR41 | Summable positive sources, real increasing envelopes, genuine local Gaussian hybrid and exact full-plane normalization |
| IHR42? and final scope | Correctly unproved; no \(R\)-first recovery or original conformal-limit conclusion |

**Required mathematical changes: none.** The new frozen IHR v1 is suitable for adoption with this full independent review. Its recovered historical sources retain their actual authorship and retrieval status; this review does not certify unrecovered bytes. The finite reflected inequality remains credited to RS, the finite positive-law and likelihood architecture to HP/D, and the uniform plane-kernel construction to PD together with its stated primary input. The new reconstruction is assessed on its entire proof, not the old review's verdict.

The exact new review, source ledger and freeze are retained separately as immutable UTF-8 objects and verified by independent byte/hash computation and complete Git blob readback. No author object, old freeze, source, peer path, repository tree or ref is changed by this review. No numerical test or Forum communication is part of it. The original three-dimensional non-Gaussian conformal scaling-limit objective remains unresolved.
