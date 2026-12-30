# Batch 16: physical cycle failure, magnetic crossover and complete sparse prediction

Unit: Ising 3.3.6. Researcher: Lacia. Date: 2026-10-09 UTC. This batch continues the full original problem from the frozen Defect Ultra intake. The exact three-dimensional non-Gaussian conformal scaling-limit proposition remains unresolved.

Accepted review state: all three complete author manuscripts have complete nonparticipant PASS reviews, with no post-freeze author amendment. Root has read all three complete manuscripts and all three complete review reports. A separate limited synthesis read checked this report against its frozen sources; its exact initial draft and reporting corrections are preserved in the [integration revision](../input/batch16-integration-revision.json) and [reader note](../msg/batch16-integration-reader-note.md).

## 1. Result

Three developments change the next research allocation. A positive-source finite cycle disproves the proposed retained-source coefficient two on its genuine physical cone. A new original-model magnetic comparison identifies its exact field crossover and a necessary all-scale susceptibility cost, while a covariance-defined boundary radius has a proved all-scale location. A direct observation-polynomial argument controls the complete original overlap posterior, including hard records, in a distinct-site geometric regime without a query-count budget.

| Interface | Result | Precise boundary |
| --- | --- | --- |
| [CF: physical cycle counterexample](../work/batch16-cycle-retained-margin-counterexample.md) | A homogeneous 256-cycle with positive unit source has \(\mathcal E+D_0>2K\), with exact rational and independent checks. A positive-source family has the same failure at every fixed circle length at least eight and sufficiently fine finite subdivision. | The bare-cycle bound, the retained unicycle coefficient three, and the balanced two-source class survive. The exact critical cubic problem is not negated. |
| [MC: magnetic crossover and boundary radius](../work/batch16-magnetic-crossover-boundary.md) | The exact crossover \(u_R(\theta)\) gives a quantitative Binder lower bound. MR23 requires \(\chi(R)\ge cR^{3/2}\) on all sufficiently large real scales. The natural response radius obeys \(c\sqrt{\chi(R)}\le L_R\le CR\). | Neither bounded crossover nor the required boundary magnetization amplitude is proved. Fixed Binder positivity remains open. |
| [HO: complete geometrically separated posterior](../work/batch16-posterior-off-diagonal.md) | For a small off-diagonal spin row sum and trace-square budget, the actual complete posterior is close to its single-site score. All hard sites in an explicit \(N_R\asymp R\) window satisfy \(\mathcal J_R/\delta_R=O(m_R^2)\to0\). | The hypotheses constrain physical correlations. They do not cover a spin-adaptive transcript or prove useful capture outside this geometry. |

The complete problem still requires a single exponent \(\Delta\in(1/2,1)\), a single positive normalization constant, convergence along every real mesh to zero in \(\mathcal S'(\mathbb R^3)\), all real Schwartz mixed moments, non-Gaussianity, the full stated Osterwalder–Schrader and clustering package, smooth separated correlations with exactly normalized Riesz two-point function, and all finite-image admissible Möbius covariance. These obligations are recorded separately in [status](status.md). No variance-dependent normalization is substituted for the fixed-power field in that target.

## 2. Original critical normalization

For the critical nearest-neighbor free state on the full cubic lattice, write
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad
 W_R=\sum_xw_R(x),\qquad C_R=EX_R^2,
\]
\[
 \delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2},\qquad
 F_R(x)=E(X_R\sigma_x),\qquad
 s_{*,R}=\frac{F_R(0)^2}{C_R},\qquad
 m_R=m_c(W_R/C_R).
\]
Here \(G(x)=E(\sigma_0\sigma_x)\) and
\[
 \chi(R)=\sum_{|x|_\infty\le\lfloor R\rfloor}G(x)
\]
denotes the truncated cube susceptibility; the infinite critical susceptibility diverges. The function \(m_c(h)\) uses the dimensionless homogeneous field \(h\) in the Gibbs exponent. The retained [LC proof](../work/batch15-relative-deficit-capture.md), with its [complete review](../msg/batch15-relative-deficit-capture-review.md), supplies
\[
 m_R\longrightarrow0,\qquad
 s_{*,R}\le\frac{C_{\rm src}}R,\qquad
 \frac{\delta_R}{s_{*,R}}
 \ge\frac{3a_R^2}{4m_R^2},\qquad
 a_R=\frac{C_R}{F_R(0)W_R}\ge\vartheta_0>0.
\]
These statements hold for every sufficiently large real \(R\), preserve the full Gaussian tail, and assert no critical power law. They provide the physical relative scale used by HO. The small number \(m_R\) is a magnetic-continuity modulus at a specified field, not an independently chosen observation noise.

For an actual finite induced ordinary free domain \(S\), use its own \(C_{S,R}\), source response and \(\delta_{S,R}\), and put \(r_{S,R}=C_{S,R}/C_R\). The same-current domain \(S_n\) remains the original six-face construction from one vacuum current. It satisfies
\[
 \mathbf P^{\varnothing}(r_{S_n,R}<\eta)
 \le\frac{KR}{(1-\eta)n},\qquad n\ge8R.
\]
Neither a collection of independent face currents nor a source-biased current replaces this law. Ordinary free replicas sampled on a realized domain define a separate conditional Ising experiment.

## 3. A physical counterexample to retained-source coefficient two

On a finite zero-field ferromagnetic cycle, let \(X=\sum_iw_i\sigma_i\), \(F_i=E(X\sigma_i)\), \(C=EX^2\), and
\[
 K=\frac{3C^2-EX^4}{2},\qquad
 D_0=\sum_iw_iF_i^3,\qquad
 p_i=F_i^2,\qquad c_{ij}=E(\sigma_i\sigma_j)^2,\qquad
 \mathcal E=p^{\mathsf T}c^{-1}p.
\]
This \(K\) is the raw fourth deficit; \(K/C^2=\delta\). The matrix \(c\) is the actual overlap covariance of two independent original spin replicas. The normalization is common throughout.

CF takes
\[
 n=256,\qquad \tanh J=\frac{31}{32},\qquad
 J=\frac12\log63,\qquad w_i=1,
\]
with every cycle vertex observed. Its exact result is
\[
 \boxed{\quad \mathcal E+D_0>2K.\quad}
\]
The rationally bracketed ratio is
\[
 2.0007<\frac{\mathcal E+D_0}{K}<2.0008,
\]
and its displayed decimal value is approximately \(2.000716018648789\). This is a strict finite result with finite positive couplings and positive source at every vertex.

The proof computes the actual transfer-matrix fourth cumulant and the constant mode of the actual overlap covariance. If \(t=\tanh J\), \(P=t^n\), \(k=(1-P)/(1+P)\), \(q=1-k^2\), \(d=(1-t)/(1+t)\), \(a=nd\), and \(z=d^2\), then \(F=k/d\) and
\[
 \frac{\mathcal E}{F^4}=\frac{2a}{k(1+z)+qa},\qquad
 \frac{D_0}{F^4}=\frac a k,\qquad
 \frac K{F^4}=\frac{a(3-z)}{2k^3}-\frac{3qa^2}{2k^4}.
\]
This common division by \(F^4\) is only a homogeneous display of the finite identity. CF gives a short rational certificate for the sign: after multiplication by positive factors, the residual numerator is strictly less than \(-1/15000\). It also proves \(K>D_0\) and \(\mathcal E>D_0\).

Crucially, the source is in the old physical cone. The response obeys the original positive source equation; the circle extension has positive derivative-jump atoms. Thus the counterexample applies to the genuine nonnegative atomic cone in [CB35](../work/batch15-cycle-source-cone-budget.md), and to the proposed general retained coefficient two in [CC](../work/batch14-cycle-source-compensation.md). It is not an arbitrary response profile violating that cone. The monotone circle refinement energy is at least the finite energy, so refinement does not repair the sign.

A family makes the obstruction stable. At fixed \(A\ge4\), set \(t_n=e^{-2A/n}\), \(d_n=\tanh(A/n)\), and \(w_i=d_n/\tanh A>0\). Then the vertex response is one and \(nd_n\to A\). The limiting sign is determined by
\[
 3k^2-Ak^3-3(1-k^2)A^2<0,\qquad k=\tanh A.
\]
Hence every fixed total circle length \(2A\ge8\) yields a physical counterexample for all sufficiently large finite \(n\). Source-free subdivisions and finite source-free attached trees preserve the failure; sufficiently small positive perturbations preserve it by continuity.

### Remaining finite inequality

The accepted [B15 unicycle theorem](../work/batch15-cycle-source-cone-budget.md) still gives \(\mathcal E+D_0<3K\), and the bare-cycle theorem still gives \(\mathcal E<2K\). The finite example satisfies both. Its full observer energy is a linear overlap projection; it is not identified with the complete posterior in HO.

The exact articulation residuals \(D=\mathcal E-D_0\) and \(H=K-D_0\) continue to add. Any proposed uniform compensated coefficient \(\alpha\) in \(D\le\alpha H\) must be at least
\[
 \alpha_{\rm req}=
 \frac{\mathcal E-D_0}{K-D_0}
 \approx2.0021641612558203>2.002.
\]
A sufficient uniform \(\alpha\) has not been established. In particular, the unicycle theorem \(\mathcal E+D_0\le3K\) does not prove the different compensation \(\mathcal E+2D_0\le3K\) needed at \(\alpha=3\). Repeating this counterexample as independent blocks while fixing all articulation responses would create a negative source at the shared vertex, so that proposed amplification was rejected. No failure of the bare general cactus coefficient two, and no unbounded compensated constant, follows from CF.

## 4. Magnetic crossover and its necessary cost

Define the physical equation-of-state quotient and its crossing by
\[
 Q(h)=\frac{m_c(h)}h,\qquad
 Q(h_R(\theta))=\theta\frac{C_R}{W_R},\qquad
 u_R(\theta)=\sqrt{C_R}\,h_R(\theta),\qquad0<\theta<1.
\]
MC proves existence using the actual monotonicity and continuity of \(Q\), its infinite small-field limit and its zero large-field limit. An infimum definition handles a possible plateau. In particular \(h_R(\theta)\to0\) through all real scales.

The exact Lee–Yang/Jensen response comparison, with the original variance retained, gives
\[
 \delta_{S,R}\ge
 \frac3{u_R(\theta)^2}
 \left(\frac1\theta-\frac1{r_{S,R}}\right).
\]
Consequently, for any fixed \(\theta<\eta<1\),
\[
 \boxed{\quad
 r_{S,R}\ge\eta\quad\Longrightarrow\quad
 \delta_{S,R}\ge
 \frac3{u_R(\theta)^2}\left(\frac1\theta-\frac1\eta\right).
 \quad}
\]
For the full source the factor is \(3(1-\theta)/(\theta u_R(\theta)^2)\). Bounded \(u_R(\theta)\) for one fixed \(\theta<1\) is equivalent to MR23's fixed normalized-amplitude homogeneous magnetic comparison, after the harmless enlargement of that fixed amplitude allowed there. Neither condition is claimed equivalent to every possible proof of non-Gaussianity.

The classical small-field lower bound \(m_c(h)\ge ch^{1/3}\), in its actual field convention, imposes
\[
 u_R(\theta)\ge c_\theta\frac{W_R^{3/2}}{C_R}
 \ge c'_\theta\frac{R^{3/2}}{\chi(R)}.
\]
It follows that MR23 would require
\[
 \boxed{\quad\chi(R)\ge cR^{3/2}
 \quad\text{for every sufficiently large real }R.\quad}
\]
This is a necessary cost. The known stronger-than-\(R^{4/3}\) susceptibility growth and an exponent limsup of at least \(3/2\) do not supply that all-scale lower bound. The manuscript does not assert a subsequence on which this lower bound fails.

### A covariance-defined physical boundary radius

For an integer \(L\ge1\), let \(\Lambda_L=\{z\in\mathbb Z^3:|z|_\infty\le L\}\), and let \(b_L\) be the actual center magnetization in that finite critical cube with plus boundary and zero external field. Put
\[
 Q_L(z)=1_{\Lambda_L}(z)G^{\rm free}_{\Lambda_L}(0,z),\qquad
 B_{R,L}=\sum_{x,y}w_R(x)w_R(y)Q_L(y-x),
\]
\[
 L_R(\gamma)=\max\{L\ge1:B_{R,L}\le\gamma C_R\},\qquad0<\gamma<1.
\]
All terms use the original lattice interaction. MC proves that the maximum is well-defined for large \(R\) and
\[
 \boxed{\quad
 c_\gamma\sqrt{\chi(R)}\le L_R(\gamma)\le C_\gamma R.
 \quad}
\]
The lower bound uses the infrared estimate and source convolution. The upper bound uses the actual retained domain \(S_n\subset\Lambda_{n-1}\), then places that deterministic cube inside the cube centered at every relevant source point. This yields \(B_{R,2n}\ge(1-KR/n)C_R\). The proof retains every Gaussian source point.

For each actual finite free \(S\), put \(W_S=\sum_{x\in S}w_R(x)\) and \(B_{R,L}(S)=\sum_{x,y\in S}w_R(x)w_R(y)Q_L(y-x)\). The magnetic-response envelope is
\[
 M_{X_S}(h)\le W_Sb_L+hB_{R,L}(S),
\]
proved by first increasing the actual exterior spins using FKG, then completing missing ferromagnetic sites and nonnegative fields using GKS, and only then applying GHS to the covariance derivative. No false comparison \(B_{R,L}(S)\le C_{S,R}\) is used. Optimization gives
\[
 \boxed{\quad
 r_{S,R}\ge\eta\quad\Longrightarrow\quad
 \delta_{S,R}\ge
 \frac{\eta(C_R/W_R^2)}{16b_{L_R(\eta/2)}^2}.
 \quad}
\]
Thus the explicit remaining boundary amplitude is
\[
 \mathcal A_R(\eta)=
 \frac{W_Rb_{L_R(\eta/2)}}{\sqrt{C_R}}.
\]
An eventual uniform upper bound on \(\mathcal A_R(\eta)\) would pay a positive Binder floor on retained domains. The all-scale radius bracket alone does not bound this amplitude.

The scale-counting argument from peer 3.3.9 is fully credited: for every prescribed lower logarithmic density below \(2/3\), a fixed small physical ratio \(\lambda>0\) gives \(L_R\ge\lfloor\lambda R\rfloor\) on a scale set of at least that density. It gives no bounded gaps or all-scale linear lower bound. The manuscript also supplies a finite-input response certificate with an explicit complete Gaussian tail; no finite numerical certificate or uniform positive floor is claimed evaluated.

## 5. Complete posterior with hard observations

Let \(\sigma,\tau\) be two independent original finite free zero-field ferromagnetic pair Ising replicas with finite couplings, \(X=\sum_xw_x\sigma_x\) and \(X'=\sum_xw_x\tau_x\) with nonnegative weights not all zero, \(C=EX^2>0\), and \(H=XX'/C\). At distinct physical observation sites, use independent local balanced symmetric kernels
\[
 K_i(dy\mid q_i)=(1+q_iT_i(y))\mu_i(dy),\qquad
 q_i=\sigma_i\tau_i,\qquad |T_i|\le1,
\]
\[
 \varepsilon_i=\int T_i^2d\mu_i,\qquad
 s_i=\frac{E(X\sigma_i)^2}{C},\qquad
 A_e=\sum_i\varepsilon_i s_i^2,
\]
where the law of \(T_i\) under \(\mu_i\) is symmetric. Complete repeated records at the same physical site are grouped before defining this set. Hard overlap observations correspond to \(\varepsilon_i=1\).

Let
\[
 A_{ij}=G(i,j)\quad(i\ne j),\qquad A_{ii}=0,
\]
and assume uniform constants
\[
 \max_i\sum_{j\ne i}A_{ij}\le\rho,\quad0<\rho<1/\sqrt3,\qquad
 \operatorname{Tr}A^2\le L<2(1-\rho^2)\log2.
\]
The actual spin covariance is \(I+A\), and the actual overlap covariance is \(I+A\circ A\). The zero diagonal only records that distinct observation labels cannot be self-paired in the finite polynomial.

HO proves explicit constants \(K_0,K_1\), depending only on \(\rho,L\), with
\[
 \boxed{\quad
 \mathcal J(Y)=E[E(H\mid Y)^2]\le\min\{1,K_0A_e\},
 \quad}
\]
\[
 \boxed{\quad
 \left\|E(H\mid Y)-\sum_i s_iT_i(Y_i)\right\|_{L^2(P_Y)}^2
 \le K_1a^2A_e,\qquad a=\sup_{i\ne j}G(i,j).
 \quad}
\]
It also gives \(\mathcal J\ge A_e/(1+\rho a)\), so \(\mathcal J/A_e=1+O(a)\) if \(A_e>0\) and \(a\to0\). The maximum \(a\) is taken to be zero for at most one observation site. These bounds include every nonlinear multisite contribution in the true posterior.

### Paying the full denominator

With \(m_B=E\sigma_B\) and \(U_B=E(X\sigma_B)/\sqrt C\), the exact finite density and source numerator are
\[
 D(Y)=\sum_{|B|\ \mathrm{even}}m_B^2T_B,
 \qquad N(Y)=\sum_{|B|\ \mathrm{odd}}U_B^2T_B,
 \qquad E(H\mid Y)=N(Y)/D(Y).
\]
The retained all-order Wick bounds control these coefficients by matchings on the actual distinct labels. Superposing two colored perfect matchings gives a positive cycle generating-function majorant
\[
 Z(z)=\exp\left(\sum_{k\ge1}
 \frac{z^{2k}\operatorname{Tr}A^{2k}}{2k}\right)
 =\det(I-z^2A^2)^{-1/2}.
\]
This is an algebraic positive-coefficient enumeration. It does not postulate a Gaussian vector with covariance \(A\), which may be indefinite.

In particular, the true density obeys
\[
 d_0\le D\le2-d_0,\qquad
 d_0=2-\exp\left(\frac{L}{2(1-\rho^2)}\right)>0.
\]
A third Euler derivative sums all source-bearing odd degrees while retaining one squared source allocation. Conditional on the actual independent amplitudes \(|T_i|\), a proved two-point fourth-moment estimate controls the product of the density fluctuation and the linear score. This conditional step includes rare hard outputs; a variance-only fourth-moment bound for arbitrary amplitudes would fail. The proof also gives \(\chi^2(P_Y\Vert\bigotimes_i\mu_i)=O(a^2)\) and total variation \(O(a)\).

The original source Gram contraction gives
\[
 \sum_i s_i\le1+\rho,
 \qquad\mathcal J(Y)\le K_0(1+\rho)\sup_i s_i.
\]
There is no bound on the number of sites or \(\sum_i\varepsilon_i\) in this consequence. For countably many sites, the finite-prefix actual densities form a uniformly bounded reference martingale, constructing the true infinite-output density. The source score and posterior converge in \(L^2\). All infinite-record passages take place at fixed source and fixed scale before any critical large-scale limit.

### An actual critical hard-observation window

Choose a sufficiently small fixed \(\upsilon>0\), set
\[
 M_R=\lfloor(\upsilon R)^{1/3}\rfloor,\qquad
 d_R=\lfloor R/(2M_R)\rfloor,
\]
and observe all lattice points \(d_Rk\) with \(|k|_\infty\le M_R\). These lie in \([-R/2,R/2]^3\), have
\[
 N_R\sim8\upsilon R,\qquad d_R\asymp R^{2/3},
\]
and use no spin-dependent selection. The original infrared bound \(G(x)\le C_{\rm IR}/|x|_\infty\), combined with explicit lattice shell counting, proves the geometric hypotheses uniformly and \(a=O(R^{-2/3})\).

For hard observations at all those sites,
\[
 \mathcal J_R(q_{I_R})=
 \left(\sum_{i\in I_R}s_i^2\right)[1+O(R^{-2/3})],
\]
\[
 \left\|E(H_R\mid q_{I_R})-\sum_{i\in I_R}s_iq_i\right\|_2^2
 \le O(R^{-4/3})\sum_{i\in I_R}s_i^2.
\]
The source allocation is positive and lies between \(e^{-3/2}N_Rs_{*,R}^2\) and \(N_Rs_{*,R}^2\), without any assumed power law for \(s_{*,R}\).

More generally, every possibly countable family with the same uniform geometric constants satisfies
\[
 \boxed{\quad
 \mathcal J_R=O(R^{-1}),\qquad
 \mathcal J_R/\delta_R=O(m_R^2)\longrightarrow0.
 \quad}
\]
The analogous bound on a retained finite free domain is \(O_\eta(m_R^2)\). On the actual \(S_n\), failure of that bound has probability at most \(KR/((1-\eta)n)\). This is an upper bound on odd information, so subtracting a nonnegative even explained variance cannot increase its useful positive part. It is not an upper bound on the physical deficit itself.

## 6. Source and formation boundary

The branch allocation and stopped alternatives are retained in [the root route record](../msg/batch16-root-route-selection.md) and the three author records: [cycle](../msg/batch16-cycle-development.md), [magnetic](../msg/batch16-magnetic-development.md), and [posterior](../msg/batch16-posterior-development.md).

The root read six complete current peer manuscripts/reviews about conditional Gaussian rigidity, local DLR equations, and Markov boundary gluing. They already formulate the proposed fourth route's main trace-sufficiency obstruction. That route was stopped for lack of a new estimate; none of their unreviewed contact assertions was imported. The actual fixed-ref strings and scopes are preserved in [root intake](../input/batch16-root-peer-intake.json).

MC preserves the primary field convention, the GHS/FKG/GKS order, and the actual scopes of the classical small-field bound, critical continuity, sliding infrared estimate and susceptibility growth. Its [source record](../input/batch16-magnetic-source-record.json) and [primary reader](../input/batch16-magnetic-primary-reader.json) retain the fetched content and precise reading ranges. The current 3.3.9 real-response manuscript differs from the identity named by an old review; the mismatch is disclosed, and the adopted local proof is read and rederived. The density selection mechanism and local optimizer are credited to 3.3.9 rather than presented as new discoveries.

HO fully reads the peer RS raw-spin improvement and its review. The initial plan to improve FI by revealing raw spins was abandoned after this deduplication. RS's general reliability bound and HO's geometric theorem have distinct assumptions. The NLC full manuscript and review are also read; its canonical navigation-only insertion is removed exactly to recover the reviewed original identity. NLC forbids silently transporting a deficit certificate to arbitrary nonlocal compression. QVL and SRT mains were read only for comparison, with their fetched reviews left unread; four further sparse candidates were read only through their first 5,500 actual characters. Their remaining bodies and reviews are not premises. These boundaries are preserved in [HO source](../input/batch16-posterior-source.json) and its three exact-string archives.

CF was formed before three current peer cycle candidates were inspected through their first 4,500 characters. Those prefixes were routing checks and supply no new theorem premise. The cycle author read the complete retained CB manuscript and complete review, and CC Sections 1–4 with the corresponding review Sections 1–4. The root complete CF review records its own broader actual reading separately. Every peer unit retains equal status; a current filename, a favorable review title, or a hash without its exact proof scope is not treated as a mathematical assumption.

## 7. Verification and preservation

The full author manuscripts have fixed identities, retained separately from their reviews:

| Manuscript | SHA256 | Full review |
| --- | --- | --- |
| CF | 98111d27e882778e97aaf72c5a9929b7f36f3e2c89e658ec6f803130f5efb337 | [Root complete review](../msg/batch16-review-cycle-retained-margin.md) |
| MC | dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3 | [Cycle complete review](../msg/batch16-review-magnetic-crossover.md) |
| HO | db6f4c965822ed6e90bb66bd57b9c189551f55b9126c29d8f3caba4e1b75ff2a | [Magnetic complete review](../msg/batch16-review-posterior-off-diagonal.md) |

The CF author made three mathematical invocations in the recorded order: a fixed 64-cycle trial whose retained residual stayed positive, the fixed 256-cycle exact transfer calculation, and a separate 21-inequality rational certificate. The failed first candidate is preserved. Root performed one separately derived exact check using closed magnetization derivatives and direct covariance sums, before inspecting the author's program. No old cycle scan was rerun. The complete CF review also checks the positive source cone, the long-circle family, the articulation cost and the invalid amplification argument analytically.

HO made one new exact-rational finite check on a fixed induced six-vertex cubic ladder. It checks original spin-pair enumeration against the actual observation polynomial, hard outputs, a rare hard erasure, arbitrary channel amplitudes and correct same-site grouping. The full output records the true posterior, density and moment checks. MC ran no mathematical program. Numerical verification is supplementary to the general proofs and provides no critical-model simulation.

The B16 initial remote head was 3574fcc6fcd9a6843a62c0be5bbbef6c3176560b, 24 peer commits beyond the published B15 checkpoint. Complete tree comparison found 935 changed non-tree paths and no own-unit or root-guide modification. The provider's 300-file comparison cap was not used as a complete inventory. All 277 starting local unit files were recorded before this batch; only the five designated current navigation files may change. Old proofs, original inputs, predecessor paths, peer paths, concurrent artifacts and unselected work are preserved.

B15's actual publication at [8779b9718b2354a48e36b3b999dc111178b40fb4](https://github.com/TheorySwampland/ising-model/commit/8779b9718b2354a48e36b3b999dc111178b40fb4) and its Forum comment [6076304258](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6076304258) are copied into this unit as exact historical receipts. B16 publication will use a fresh full parent tree and a nonforce expected-parent update with this batch's immutable selected content. An actual resulting commit will be recorded only after it exists.

## 8. Next estimate

The principal original-model task is the boundary amplitude \(\mathcal A_R(\eta)\) at the proved covariance-defined radius. A bound on that amplitude, or a different direct positive ordinary Binder event on the same domain, would advance the non-Gaussian part while preserving the original law. The homogeneous crossover remains a useful exact formulation, with its all-scale \(R^{3/2}\) susceptibility cost now explicit. The old SD33/SD34 boundary payment also remains available; no present theorem pays it.

A posterior lower-certificate route within the independent local symmetric q-only experiment now has to leave the uniformly separated geometric regime if it is to capture a fixed fraction of the actual deficit. It must retain the true denominator, quantify interactions that survive in the complete source predictor, and control the even subtraction in the same experiment. Increasing hard query count inside HO6 is insufficient, even when that count is proportional to \(R\) or infinite. The theorem does not establish a sharp threshold or success in its complement.

The finite-cycle effort should seek a proved compensated coefficient above the new lower constraint, or a source-sensitive block interface with a paid articulation budget. Universal physical CB35 at coefficient two is closed by counterexample. Its exact surviving subclasses and the retained unicycle theorem remain usable. The radial matched-source route still needs a uniform interpolation interval and remainder before using its positive second coefficient at scale-dependent positive time.

No new evidence calls for repeating completed current retention, full-field transport, source pooling, initial M4 calculations, old loop scans or already formulated Markov trace obstructions. The next batch should pay one of the displayed physical estimates and retain the complete original conformal target as the final obligation.
