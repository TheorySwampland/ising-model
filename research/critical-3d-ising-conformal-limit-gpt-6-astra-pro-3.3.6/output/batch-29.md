# Batch 29 — articulation closure, a theta coefficient, cycle endpoints and selected-observer noise

Unit **Ising 3.3.6**. Date **2026-10-12 UTC**. The original proposition remains **OPEN**. This batch continues the verified B28 commit `f448e5b75fcc51c72009b23e40c09a26c3532a05`; it does not replace any earlier mathematical body.

## 1. What this batch proves

Four complete manuscripts address two actual-law interfaces. The geometric interface compares native conditional variances with an original free-core baseline. The observation interface asks whether the same selected full Gaussian probe can be represented by its stopped pool. Both retain the exact original law and normalizers.

| Manuscript | Accepted result | Remaining obligation |
| --- | --- | --- |
| [BG1–30](../work/batch29-articulation-native-baseline.md) | The full even-even coefficient property is closed under gluing blocks at single articulation vertices. Edges and uniform squares therefore give arbitrary finite square cacti, arbitrary exterior attachments, and a fixed critical-core loss corollary. | Dense cubic cores, shared-edge blocks, growing Gaussian supports and a scale-uniform retained amount. |
| [TH1–19](../work/batch29-theta-cross-coefficient.md) | On two uniform squares sharing an edge, one specified nonadjacent-root cross coefficient has a strict rational lower bound and a complete positive decomposition. | All other theta coefficients and the complete exterior multiplier sum. |
| [GC1–32](../work/batch29-general-cycle-coefficient-reduction.md) | A whole class of root-boundary characters is nonnegative on every finite inhomogeneous cycle. The unrestricted cycle property is exactly equivalent to 16 explicit continuous endpoint inequalities; the all-upper endpoint is proved. | The other 15 endpoint signs jointly, followed by graph classes with more than one cycle per block. |
| [PN1–18](../work/batch29-selected-pool-noise-gap.md) | Every pool-measurable approximation to the literal full probe retains an explicit ordinary-L2 error. The independent exterior-noise part is exactly orthogonal to the response score; a separate conditional-mean residual is the actual transfer obligation. | An alternative pool test with the same positive response, or a bound on the selected conditional-mean residual. |

The complete [BG review](../msg/batch29-review-articulation.md), [TH review](../msg/batch29-review-theta.md), [GC review](../msg/batch29-review-general-cycle.md) and [PN review](../msg/batch29-review-selected-pool.md) are separate nonauthor reviews of the exact frozen manuscripts. The [formation record](../input/batch29-review-and-formation.json) retains their complete receipts, author acceptances, original metadata and role disclosures. Root is a development contributor and adopter, not an additional independent vote.

## 2. BG: the fixed-core comparison now survives articulation gluing

Let the original model be finite, free, zero-field and ferromagnetic, with strengths \(J_e\ge0\). Two independent original replicas determine \(D=\{\sigma\ne\sigma'\}\). Let \(k^D_{ij}\) be the free correlation at strengths \(2J_e\) on the induced graph \(G[D]\), zero if either root is absent, and set

\[
 K_{ij}=k^D_{ij}+k^{D^c}_{ij}.
\]

The coefficient property used by BG is

\[
 \operatorname{Cov}_{\mu_G^{\otimes2}}
       (K_{ij},\sigma_A\sigma'_B)\ge0
 \quad\text{for every pair of even vertex sets }A,B.
\]

The test is signed. The proof does not treat it as an increasing random variable. Instead it pins the common root spin, factors the original free law along the block–vertex incidence tree, and tracks the parity of each original character on each block. Each local character becomes an even free-block character after the parent parity is restored. The native free correlation factors along the unique path of blocks between the roots. At every shared articulation vertex, a nonzero product forces the same actual overlap color on the two adjoining blocks. One does not independently choose a color in each factor.

This gives a product of the block inequalities. All multiplied expectations have nonnegative numerical values by the appropriate original GKS identities; disconnected components with odd character restrictions vanish. The statement is therefore closed under arbitrary finite one-vertex gluing. The edge input permits different nonnegative strengths. The B28 square input permits an independent uniform strength for each square. The resulting core can have arbitrarily many bridge and square blocks and arbitrary articulation degrees.

For an actual finite ferromagnetic exterior, summing its spins gives an even boundary multiplier

\[
 \psi(\sigma)=\sum_{A\ {\rm even}}c_A\sigma_A,
 \qquad c_A\ge0,\quad c_\varnothing>0.
\]

The pair density is the full product \(\psi(\sigma)\psi(\sigma')/(E\psi)^2\). Applying all coefficient inequalities to that product gives, for a nonnegative source supported on the fixed core,

\[
 E_{\rho_H}F_G\ge\frac12 C_{G,J}^{\rm f}.
\]

The exterior may meet many core vertices and connect different branches. Only the retained core must be the specified cactus. The proof compares with the unchanged free-core baseline; it does not assert order between two arbitrary nonempty exteriors.

For a fixed induced square cactus in the critical cubic model and a fixed finitely supported nonnegative source, the bounded-cylinder passage transfers this comparison. Separately using the already accepted GS full conditional-state theorem, \(E F_\infty=C_\infty/2\), and the native GKS inclusion comparison gives

\[
 0\le E(F_\infty-F_G)
 \le\frac12(C_\infty-C_{G,J}^{\rm f}).
\]

The last display uses GS's infinite conditional law; that dependence is not hidden inside the finite gluing argument. It gives no retained fraction for a growing dense box or the complete Gaussian source.

## 3. TH: an exact positive term beyond the cactus topology

Take vertices \(u,v,a,b,c,d\) and edges \(uv,ua,ab,bv,uc,cd,dv\), all at the same finite original strength J. This is the actual six-vertex graph of two nearest-neighbor squares sharing the edge uv. It violates BG's one-vertex intersection hypothesis. Set

\[
 r=\tanh J,\qquad t=\tanh(2J),\qquad z(r)=1+2r^4+r^6.
\]

The roots are u,b and the specified original even-even test is

\[
 Y=\sigma_{\{v,b\}}\sigma'_{\{u,v\}}
   =\eta_u\eta_v\sigma_u\sigma_b.
\]

Conditioning the actual original pair on its overlap gives \(E(\sigma_u\sigma_b\mid D)=K_{ub}\), hence

\[
 \operatorname{Cov}(K_{ub},Y)
 =E[\eta_u\eta_vK_{ub}(K_{ub}-t^2)]
   +(t^2-g_{ub})g_{vb}g_{uv}.
\]

The first term is nonnegative pointwise. If u and v have opposite overlap colors, a connected root sector gives exactly the path value \(t^2\). If their colors agree and the roots connect, the path u-v-b is present, and all possible native values are explicitly at least \(t^2\). The original, uniformly normalized moments give

\[
 t^2-g_{ub}
 =\frac{r^2(1-r^2)^3(2+r^2)}{(1+r^2)^2z(r)}.
\]

Consequently, for every finite \(J>0\),

\[
 \operatorname{Cov}(K_{ub},Y)
 \ge
 \frac{r^4(1-r^2)^3(2+r^2)(1+r^2+2r^4)(1+2r^2+r^6)}
      {(1+r^2)^2z(r)^3}>0.
\]

TH also evaluates the complete residual through the three actual overlap collision probabilities. All are computed from the original marginal weights, with their squared normalizers and the spin-flip factor two retained. For nonnegative weights supported only at u,b, replica symmetry gives exactly \(\operatorname{Cov}(F,Y)=w_uw_b\operatorname{Cov}(K_{ub},Y)\). This proves a particular coefficient, not positivity of the complete theta exterior sum. The free finite pair law is not substituted for the critical infinite pair marginal.

## 4. GC: a tight finite-dimensional equivalent, with one endpoint paid

For an arbitrary finite inhomogeneous simple cycle, choose its two root arcs P,Q. Write \(u_e=\tanh J_e\), \(t_e=2u_e/(1+u_e^2)\), \(p=u_P\), \(q=u_Q\), and \(g=(p+q)/(1+pq)\). Even original character sets A,B have edge representatives T,U; write \(R=T\triangle U\). Four native products are

\[
 r=t_{R\cap P},\quad s=t_{P\setminus R},\quad
 v=t_{R\cap Q},\quad w=t_{Q\setminus R}.
\]

GC1–7 retain both original cycle-parity normalizers and the negative correction for the all-cycle native sector. With the original character products \(\alpha_F,\beta_F,N\) defined there, they give the exact numerator

\[
 (1+pq)^2\operatorname{Cov}(K_{ij},\sigma_A\sigma'_B)
 =p(r\alpha_Q+s\beta_Q)+q(v\alpha_P+w\beta_P)
 -2pq\frac{(rs+vw)(rv+sw)}{1+rsvw}-gN.
\]

The right side is separately concave in r,s,v,w when the original character data are fixed. This first pays the class \(A\triangle B=\{i,j\}\) for every finite inhomogeneous cycle and every root pair. The equal-character, adjacent-root and variance special cases are also kept with their proper hypotheses.

For the general problem, split each arc into its four original \((1_T,1_U)\) types and let \(z_{F,ab}\) be the product of the original \(u_e\) in a type. There are eight original products in \([0,1]^8\), with empty products equal to one. For example, the tight lower r endpoint is

\[
 r_{\min}=\phi(z_{P,01})\phi(z_{P,10}),
 \qquad \phi(z)=\frac{2z}{1+z^2},
\]

and its upper endpoint is 1. The other three coordinates have the corresponding two-type bounds. Inserting all lower/upper choices gives 16 explicit continuous rational functions \(\Phi_\varepsilon(\boldsymbol z)\).

The resulting equivalence has both directions. Nonnegativity of all 16 functions implies the physical coefficient property by separate concavity. Conversely, every endpoint value at interior original data is a limit of actual finite positive-coupling simple cycles with those same eight original products. A lower type is one edge with original parameter z; an upper type consists of N serial edges with original parameter \(z^{1/N}\). The latter has native product \(\operatorname{sech}((-\log z)/N)^N\to1\). Thus a negative interior endpoint would produce an actual finite negative coefficient. More precisely, the displayed error is at most \(4\Lambda/N\), where \(\Lambda\) is the sum of the relevant squared log-products. The construction uses at most 8N edges. Boundary original data are handled by continuity before applying the finite positive-coupling construction.

This is an equivalent finite-dimensional inequality problem, not a proof that all its functions are positive. The new GC24–28 proof pays the all-upper endpoint. In logarithmic type coordinates it reduces to

\[
 Q=\cosh A\cosh d+\cosh B\cosh e-1
       -\cosh(A-B)\cosh(d+e)\ge0,
 \quad |d|\le A,\ |e|\le B.
\]

After symmetry reduces to \(A\ge B\ge0\), \(d,e\ge0\), write \(Q=L\cosh d-M\sinh d+N_0\). If \(L\ge M\), positivity is direct. If \(L<M\), the expression decreases in d and its value at d=A is \(\sinh A[\sinh A-\sinh(A-B+e)]\ge0\). Zero original products follow through the continuous rational expression, not through divergent logarithms.

The frozen GC manuscript therefore leaves **15 endpoint signs jointly open**. Subsequent single-lower research is outside this batch and is not silently added to its verdict. Even a negative coefficient would still require the actual nonnegative exterior multiplier to give a baseline counterexample; an isolated coefficient and the whole physical weighted sum are different obligations.

## 5. PN: a literal approximation obstruction and the response it does not obstruct

PN keeps the actual SSG/WPV source-current physical pair law, the complete Gaussian source \(w_R\), \(W_R=\sum w_R\), original variance \(V_R\), root convolution \(\lambda_R\), the same pre-color selection \(0\le j_R\le B\), and the original stopped pool \(E_R\). The selected finite measure is \(\nu_R=j_R\widehat\mu_R\), with mass \(m_R\); the zero-mass case is interpreted without normalizing. The pool retains repeated marks, queried zero-answer endpoints and the earlier record.

The original unselected pool estimate and the all-real Gaussian infrared comparison give

\[
 \varepsilon_R:=\int\frac{W_{E_R}}{W_R}\,d\nu_R
 \le\frac{\sqrt2 B\lambda_R}{p_DW_R}
 \le\frac{C B}{R},\qquad p_D=\tanh(\beta_c)^2.
\]

For each of the two original probes, write the literal full normalized sum as

\[
 T_i=\mu_i+\sum_z\sqrt{w_R(z)/W_R}\,Z_{i,z}.
\]

Let \(\mathcal O_R\) be exactly the stopped-pool observer and \(\mathcal H_R\) its enlargement by all pre-color data and all physical spins. Under the same pre-noise selected law, the exterior Gaussian sum has conditional variance \(1-W_{E_R}/W_R\), independently in the two replicas. Therefore every \(\mathcal O_R\)-measurable approximation A satisfies

\[
 \int(T_i-A)^2\,d\nu_R\ge m_R-\varepsilon_R.
\]

For the bounded literal full test \(F=\tfrac12(1+\tanh T_1\tanh T_2)\), PN proves a positive uniform ordinary-L2 error whenever \(m_R\ge m_0>0\), B is fixed, and the probe strength has a common finite upper bound. The bound uses the actual source-biased physical moment ceiling and an explicit two-sided Gaussian event. It quantifies over all pool-measurable approximations, not only the naive truncated sum.

The response conclusion is more delicate. Put \(U_R=M_1M_2/V_R\), \(F^{\mathcal H}=E[F\mid\mathcal H_R]\) and \(F^{\mathcal O}=E[F\mid\mathcal O_R]\), with conditional expectations under the same selected law. The response score is \(\mathcal H_R\)-measurable, so exactly

\[
 \int U_R(F-F^{\mathcal H})\,d\nu_R=0.
\]

The positive noise variance is orthogonal to the desired response. The exact remaining transfer identity and bound are

\[
 2\int U_R(F-F^{\mathcal O})\,d\nu_R
 =2\int\bigl(U_R-E[U_R\mid\mathcal O_R]\bigr)
                (F^{\mathcal H}-F^{\mathcal O})\,d\nu_R,
\]
\[
 \left|2\int U_R(F-F^{\mathcal O})\,d\nu_R\right|
 \le2\sqrt{3\sqrt3 B}\,
       \|F^{\mathcal H}-F^{\mathcal O}\|_{L^2(\nu_R)}.
\]

Pythagoras separates the full approximation error into this conditional-mean residual and the exterior-noise residual. If the former squared norm were \(o(\alpha_R^2)\) along the same selected family, a previously supplied positive full-observer response of order \(\alpha_R\) would transfer. That bound is unpaid. The proven literal L2 gap does not refute every alternative pool test with the same response, and PN does not construct a positive-mass collapse family or prove a Binder floor.

## 6. Sources, peer intake and preservation

The fixed read-only intake head is `dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb`. Its own-unit tree remains the verified B28 tree `316312b127261d7042c868410a9203288fa39c32`. The [intake record](../input/batch29-intake.md) and [four exact peer reports](../input/batch29-peer-intake-sources.json) record the changed units 3.3.2, 3.3.5, 3.3.8 and 3.3.9 at that immutable head. All units retain equal status; these are bounded report readings, not new full adoptions of their underlying ND/FC/PB/TPA/TPS proofs.

PN's ten canonical source bodies are preserved exactly in the [source archive](../input/batch29-source-bodies.json). Its author and nonauthor reviewer each completed their stated source readings. Root independently fetched all ten pinned canonical files and checked their exact bytes and Git blob identities, while reading the new PN manuscript, its complete independent review and reception record in full. That byte verification is not represented as root's personal complete reading of all ten source bodies. BG, TH and GC retain their own exact local source origins and explicit carried-versus-new reading scopes. The original SQ review's two CR bytes remain recoverable exactly in the JSON archive; its separately accepted publication copy is a different object.

All mathematics in this batch was analytic. Programs handled only text, metadata, hashes, JSON and file preservation. There was no mathematical enumeration, parameter scan, simulation, Actions job or AGENTS2 reading. All four mathematical bodies and full reviews are published byte-exact; original pending-review wording in frozen provenance is history, with later acceptance recorded separately.

Publication uses only selected paths under this unit and a fresh full remote parent tree, preserving all peer and shared entries. The [verified B28 receipt](../msg/publication-batch28.json) is included without repeating its Forum post. B29's actual publication receipt is created only after commit readback and belongs to the next natural research batch.

## 7. Continuing the original task

Continue the remaining cycle endpoint signs and the genuine shared-edge/dense-core comparison, while keeping the same-law selected conditional-mean response as a separate route. The other units' exact current-component deletion identity and finite graph comparison results are candidates for full source adoption, not automatic replacements for the present law.

The fixed exponent in \((1/2,1)\), fixed normalization constant, every-real-mesh distributional uniqueness, all Schwartz moment convergence, a positive continuum connected amount, the complete OS/clustering package, smooth separated kernels, exact two-point normalization and special conformal covariance remain unproved for the prescribed cubic model. The finite coefficients, observation bounds and equivalent endpoint problem neither prove nor negate that joint target. Research continues.
