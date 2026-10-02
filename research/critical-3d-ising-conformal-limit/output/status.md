# Critical three-dimensional Ising limit: research status

Updated 2026-10-02. The [full joint proposition](../input/problem.md) remains unresolved. No proof of its specified non-Gaussian conformal limit, and no strict negation for its exact model and existential quantifiers, has been established in this unit.

The current batch is complete and reviewed. Research is paused at Owner's request; the [pause handoff](../work/research-ledger.md#pause-handoff) records the completed work and remaining obligations. The goal is not marked complete.

**Source correction and repair.** The [sixth-pass cumulant audit](../work/cumulant-monotonicity-audit.md) confirms a counterexample to an auxiliary lemma in the published CJN monotonicity proof. It does not disprove the monotonicity statement. An independently reviewed [current-component proof](../work/current-hessian-bound.md) restores the weighted thermal inequality with its original constants. Monotone domination of the fourth defect under weakened couplings and the auxiliary-coupling comparison remain conditional; the repaired Hessian bound does not prove those stronger assertions.

## Established partial result

**Necessary exponent restriction.** If the target holds, then

\[
\frac12<\Delta_\sigma\leq\frac34,
\qquad
\lim_{|x|\to\infty}c^2 |x|_2^{2\Delta_\sigma}
\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}=1,
\]

where the second limit is uniform in direction.

The exponent restriction is proved in [exponent obstruction](../work/exponent-obstruction.md). Boundedness of one nonnegative smeared variance, combined with Messager–Miracle-Solé inequalities, forces a global two-point upper bound of exponent \(2\Delta_\sigma\). The critical bubble-divergence theorem of [Duminil-Copin–Panis, Theorem 1.8](https://arxiv.org/html/2404.05700v2) then excludes \(\Delta_\sigma>3/4\). Separated bump tests give the matching lower bound and exact axial amplitude. The source is [archived with checksums](../input/arxiv/2404.05700v2/metadata.json), and the derivation passed independent review. This narrows the allowable interval; it does not refute the original existential claim.

The [two-point regularity argument](../work/two-point-regularity.md) upgrades that axial conclusion to the uniform asymptotic above. It derives an additive gradient estimate directly from reflection positivity and MMS, then identifies all possible off-origin covariance limits from the assumed smeared covariance. The relevant estimates from Aizenman–Duminil-Copin apply in dimension three despite the paper's four-dimensional main theorem; the [inspected version is archived](../input/arxiv/1912.07973v4/metadata.json).

**A full pure-power covariance limit must be isotropic.** More strongly, assume only that the pure-power normalized covariances converge along the full mesh limit to a nonzero covariance, with \(\Delta\in(1/2,1)\), without prescribing its kernel. The [mirror theorem](../work/mirror-radiality.md) and [homogeneous Fourier calculation](../work/homogeneous-spectral-density.md) prove that its kernel is \(B_0|x|^{-2\Delta}\), with \(B_0>0\). A single constant rescaling gives unit amplitude. The lattice gradient bound supplies the needed angular regularity; inherited coordinate and diagonal reflection positivity then force spectral radiality through a joint complex continuation argument. The separate [spectral regularity lemma](../work/spectral-density-regularity.md) gives another density construction directly from a spatial power bound. Thus the two-point isotropy clause adds no separate obligation once such a full pure-power covariance limit exists. This covariance argument does not construct the limit; the endpoint-cluster theorem below derives the higher rotations under the same full covariance convergence hypothesis.

For this Ising field family, convergence in law alone forces the necessary moment bounds: the pairing inequality and Paley–Zygmund rule out diverging variances in a tight family. Consequently law convergence implies all the requested mixed-moment convergence. The moment clause adds no independent obstacle after the specified law limit has been constructed.

**Unconditional Euclidean-invariant field tangent.** The [new selection theorem](../work/euclidean-tangent-field.md) constructs integers \(N_j\to\infty\) such that

\[
Y_j(f)=(N_j^3\chi_{N_j})^{-1/2}
\sum_x\sigma_x f(x/N_j)
\]

converges in strong \(\mathcal S'\), with every mixed Schwartz moment, to a nonzero Euclidean-invariant law. Its covariance kernel \(C\) is radial, nonnegative, locally Lipschitz away from zero, and obeys

\[
\int_{[-1,1]^3}C(x)\,dx=1,\qquad
C(x)\le A
\begin{cases}|x|^{-3/2},&|x|\le1,\\|x|^{-1},&|x|\ge1.\end{cases}
\]

There is no covariance contact term, polynomial reflection positivity holds at every affine plane, and all polynomial Schwartz moments cluster. The construction assumes no critical exponent or regular variation. Put \(\rho=\limsup_N\log\chi_N/\log N\in[3/2,2]\). If \(\rho<2\), an exact two-power selector gives the stronger outer bound \(C(r)\le Ar^{-v}\) for some \(1<v<3/2\). Summable temporal covariance rows extend the bounded point-insertion theorem, and the endpoint-cluster induction gives every rotation. If \(\rho=2\), a different selector and positive mass representation force

\[
C(x)=\frac1{I_Q|x|},\qquad I_Q=\int_{[-1,1]^3}|u|^{-1}\,du.
\]

The latter covariance gives OS null vectors from \(\Phi(\Delta g)\). Reflection positivity and separated analyticity make \(U_4\) harmonic in each insertion; the minimum over the three Ising pairing bounds removes its apparent Coulomb singularities. Decay and Liouville give \(U_4=0\), and the higher Ising Wick-defect inequality identifies the law as the massless Gaussian field. The proof does not decide which branch occurs. It strengthens the earlier [radial tangent construction](../work/radial-tangent-field.md), while leaving uniqueness, a constant pure-power normalization, non-Gaussianity, and special conformal covariance unresolved.

**Gaussian endpoints and scale dynamics.** The [endpoint theorem](../work/gaussian-endpoint-scale-flow.md) proves, for every fixed \(\lambda>1\) and any selected sequence \(N_j\), that

\[
\frac{\chi_{\lfloor\lambda N_j\rfloor}}{\chi_{N_j}}\longrightarrow\lambda^2
\quad\Longleftrightarrow\quad
Y_{N_j}\longrightarrow\mathsf G
\]

in law and every mixed Schwartz moment, where \(\mathsf G\) is the unit-cube Coulomb Gaussian field. The lower equality case, ratio tending to one, similarly identifies Gaussian white noise. Absence of a Coulomb tangent is equivalent to eventual \(\chi_{2N}\le(4-\varepsilon)\chi_N\), and to a uniform relative estimate \(\chi_M/\chi_N\le A(M/N)^{2-\epsilon}\) for \(M\ge N\) sufficiently large. A merely subquadratic absolute growth exponent is not asserted to suffice. For continuum tangents, the positive spectral deficit \(D_\lambda=1-M(\lambda)/\lambda^2\) controls a weighted total-variation covariance distance linearly and strict-cut tested higher-moment Laplacian defects at order \(\sqrt{D_\lambda}\); the lattice version is only a tested estimate.

Together with the white-noise criterion, exclusion of both endpoints is exactly an eventual two-sided strict doubling bound. Every tangent is then Euclidean invariant, and every fixed-order rotational Ward defect vanishes along the full normalized family. The proof extends the summable-tail insertion lemma to ultraviolet exponents \(1<u<3\). More generally, every minimal compact normalized-dilation family consists of Euclidean laws, and every tangent's large-scale orbit closure contains a Euclidean law. These are symmetry and extremal-convergence results, not uniqueness or regular variation. Neither endpoint exclusion is established for the exact model.

The [quantitative Coulomb refinement](../work/quantitative-coulomb-rigidity.md) gives an explicit separated-correlation modulus. For a universal \(\gamma>0\), every compact separated four-point set \(K\) satisfies \(\sup_K|u_4|\le C_{K,\lambda}[\log(e/D_\lambda)]^{-\gamma}\), with value zero at \(D_\lambda=0\). Integrating both OS Laplacians onto the covariance gives a uniform \(O(\sqrt{D_\lambda})\) pointwise Laplacian bound at a strictly isolated insertion. An adaptive analytic continuation through the punctured configuration domain and an explicit harmonic barrier give the logarithmic modulus. The same exponent controls each fixed-order separated hierarchy's distance from Coulomb Wick moments. Locally uniform lattice convergence transfers this to an asymptotic lattice inequality with no finite-mesh error rate. It quantifies the consequence of a separated non-Gaussian witness; it does not provide that witness.

The [overlapping-probe extension](../work/coulomb-probe-modulus.md) gives explicit convergence for every fixed mixed Schwartz moment. With \(J(D)=\log\log(e^e/D)\), its error from the Coulomb moment is \(O(J^{-2})\), improved to \(O(J^{-3})\) for compact probes. An alternate pairing bounds the integrated absolute fourth-cumulant contribution on collision tubes by \(Cd^3\), without a uniform ultraviolet power bound; tracking analytic continuation with separation and radius then yields the modulus. Fixed finite probe vectors also have an explicit bounded-Lipschitz modulus, and adding fixed nondegenerate Gaussian observation noise gives a total-variation modulus. These are tangent estimates with asymptotic lattice consequences, not a finite-mesh rate or an exact-model fourth-defect lower bound.

The [contact-compatible extension](../work/contact-rotation-extension.md) now removes the lower-doubling premise from this symmetry conclusion: **absence of the Coulomb tangent alone makes every tangent Euclidean invariant**, including mixed-contact and white-noise tangents. More generally, it suffices for the radial noncontact covariance \(C_0\) to satisfy \(\int_1^\infty C_0(r)\,dr<\infty\). Local integrability in three dimensions supplies the short-distance insertion bound \(Bt^{-3/2}\), without a power hypothesis; the angular induction closes because \(3<4\). This does not prove the remaining strict upper doubling bound or symmetry of every tangent in a family containing the Coulomb law.

**All moment contacts are Gaussian pair contractions.** The [contact decomposition](../work/contact-moment-decomposition.md) writes every tangent moment with covariance \(c\delta_0+C_0\,dx\) as

\[
S_n=\sum_{\pi\ \mathrm{partial\ matching}}
c^{|\pi|}\delta_\pi s_{R_\pi},
\]

where \(s_j\) is its separated analytic density, and \(\delta_\pi\) includes Lebesgue integration over each coinciding pair's center. GKS and the recursive pairing upper bound identify the exact restriction to each pair diagonal; Wick domination excludes triple and overlapping collisions. Every connected cumulant of order at least four is consequently an ordinary locally integrable density. Any non-Gaussian tangent therefore has a separated four-point witness, even with covariance contact. When \(C_0\ne0\), the analytic original-current connection dichotomy applies unchanged. Contact normal ordering gives a unitary identification of the regular hierarchy's OS space with the original one, providing the extension above. The new Gibbs construction below now also proves ordinary moment positivity and independent white-noise decomposition.

**Independent Gaussian contact for every tangent.** The [Gibbs cell theorem](../work/gibbs-contact-splitting.md) proves, without a cluster-shape premise,

\[
X\stackrel{\rm law}=W_c+Y,\qquad W_c\perp Y,
\qquad \operatorname{Cov}W_c=c\delta_0,\qquad \operatorname{Cov}Y=C_0(x)\,dx.
\]

The residual is an actual random tempered distribution, uniquely determined in law, and its moments are exactly the regular densities \(s_n\). Condition on all spins of a lattice grid, then center the independent finite-cell fluctuations. Reflection screening makes the sum of the individual cell-prediction variances vanish; the GKS–Lebowitz bound makes the sum of cell squares concentrate, and the fourth-moment bound supplies conditional Lindeberg. A slow mesh/physical-cell diagonal gives independent white noise and the residual as joint strong-\(\mathcal S'\) limits, with all moments. The residual inherits association, the regular hierarchy's reflection positivity, and the translations and orthogonal symmetries of \(X\). This proves stochastic positivity after contact removal, but neither contact exclusion nor non-Gaussianity. It does not assert a whole-FK-cluster realization.

The [FK contact refinement](../work/fk-contact-splitting.md) proves unconditionally that every random-measure limit of the conditional FK covariance has deterministic diagonal part \(c\,dx\,\delta_x\). This follows from its first moment and its tensor-square domination by the fourth spin moment. It does not make the diagonal-subtracted quadratic form positive. The additional cluster estimate

\[
\lim_{r\downarrow0}\liminf_j
\frac{\mathbb E_\phi[|C(0)|\mathbf1_{\{\operatorname{diam}_\infty C(0)\le rN_j\}}]}{\chi_{N_j}}=c
\]

does imply an independent splitting \(X=W_c+Y\), with \(Y\)'s moments equal to the regular hierarchy. The contact identities supply both conditional covariance concentration and Lindeberg control for the selected small-diameter clusters. The cluster estimate remains unproved and is only asserted sufficient; necessity is not established. The Gibbs theorem obtains the law decomposition without this geometric estimate.

The [vanishing-cluster-mass refinement](../work/fk-gaussian-dust.md) proves unconditionally that clusters above any fixed normalized weighted-mass threshold contribute no contact. All contact therefore comes from clusters of vanishing mass, although their combined covariance need not be white. Any geometry-measurable whole-cluster selection whose mean covariance captures exactly the contact automatically has concentrated conditional covariance and satisfies Lindeberg, giving stable independent white noise. Equation (16) of that note gives an equivalent shape criterion: at every fixed radius, the contact-weighted fraction of far-apart pairs must vanish. It is weaker than shrinking-diameter capture and independent of the strictly positive Schwartz weight used to formulate it. The criterion remains unproved for mixed-contact tangents; the pure-white case is already known.

The [FK fourth-defect theorem](../work/fk-fourth-defect.md) further proves that every continuum subsequential limit of the mean FK fourth-cluster and conditional-covariance-fluctuation measures has a density with no pair-collision terms. The separate densities need not be uniquely determined by the field tangent. Deterministic diffuse diagonal covariance, positive semidefiniteness, and tensor-square domination establish this without assuming independent contact splitting. For a nonnegative compact probe \(h\), if \(R_j(h)\) is its fourth cluster mass and \(Q_j(h,h)\) its conditional variance, then

\[
-\kappa_4(X_j(h))=2\mathbb ER_j(h)-3\operatorname{Var}Q_j(h,h),\qquad
\limsup_j\mathbb ER_j(h)\le3C_0(h,h)^2,\qquad
\limsup_j\operatorname{Var}Q_j(h,h)\le2C_0(h,h)^2.
\]

Thus only the regular covariance enters these upper bounds. Vanishing fourth mass for every nonnegative compact probe implies a Gaussian tangent and conditional Gaussian convergence given FK geometry. Non-Gaussianity instead needs a positive mass lower bound and a strict fluctuation gap, or another estimate controlling their difference. Rotating two independent spin replicas gives the alternative exact identity \(U_4=8\operatorname{Cov}(\mathbf1_{A^+_{12}},\mathbf1_{A^-_{34}})\). The normalized sourced-current connection probability is precisely the relative negative-association gap of these two active-color connection events. The sign alone supplies no uniform macroscopic gap; finite free-box exhaustion avoids assuming convergence of global connectivity events.

The [contact-positivity benchmark](../work/contact-positivity-benchmark.md) establishes a genuine stationary reflection-positive field on the line whose regular hierarchy has a negative smooth-test polynomial square. Its basic version has exponential clustering and recursive upper pairing, but fails the lower Griffiths and sharp fourth-current inequalities. A constant-field mixture restores those moment inequalities while losing covariance decay and clustering. Neither example has the Gibbs/reflection-screen structure used in the new theorem; positivity after contact subtraction is now established for the actual three-dimensional Ising tangents.

**Source-stable regular field and FK allocation.** The [residual-response theorem](../work/gibbs-residual-response.md) upgrades the Gibbs construction to conditional nonlinear prediction, source derivatives uniform on fixed finite-dimensional compact parameter sets, and an additive split of conditional and grid relative entropy. Under every real Schwartz source \(h\), the tilted regular field remains associated, and its covariance is an ordinary positive measure bounded by \(C_0(x-y)\,dx\,dy\). Consequently, for every fixed real compact smooth \(f\) and \(f_\varepsilon(x)=\varepsilon^{-3/2}f((x-x_0)/\varepsilon)\), centered local observations of the full tilted field \(X^h\) under every continuum background source are uniformly close to \(N(0,c\|f\|_2^2)\) in quadratic Wasserstein distance, with squared error at most \(C_0(|f_\varepsilon|,|f_\varepsilon|)\to0\). Their centered log moment-generating functions obey the corresponding two-sided Gaussian bound for every real parameter. These quantifiers apply after taking the tangent; they do not exchange the lattice limit with a growing magnetic source. A sublinear large-source mean response would exclude \(c>0\), but is unproved.

In the actual Edwards–Sokal coupling, the [allocation theorem](../work/gibbs-fk-allocation.md) splits the grid innovation into signs of clusters avoiding the grid and the extra prediction supplied by bonds after grid spins are known. Every joint limit has a stationary random measure \(0\le A\le c\,dx\). Conditional on \((A,Y)\), the two parts are independent Gaussian fields with covariance \(A\) and \(c\,dx-A\); their sum is intensity-\(c\) white noise independent of \((A,Y)\). The full FK conditional covariance satisfies \(Q-A\delta\succeq0\), with remaining diagonal \((c\,dx-A)\delta\). Writing \(\mathbb EA=\alpha\,dx\), full contact capture by this grid selection is equivalent to \(\alpha=c\). Neither a positive lower bound on \(\alpha\) nor this equality is established. Nested grids alone do not supply the missing bond-information bound.

**Positive overlap pins and hidden source information.** The [pin-current theorem](../work/overlap-pin-current.md) gives a nonnegative current law for arbitrary overlap pin signs. If \(p_S\) is the ordinary pin-pattern law and \(q_S^\pm\) are the laws obtained by forcing a probe-weighted source cluster to either color, then

\[
8L(S)=2V_M^2\left[\sum_\eta\frac{\delta_S(\eta)^2}{p_S(\eta)}-\chi^2(q_S^0\Vert p_S)\right],
\qquad q_S^0=\frac{q_S^++q_S^-}{2},\quad \delta_S=\frac{q_S^+-q_S^-}{2}.
\]

The exact cancellation compares source-color information with source-geometry information. For the broad probe and box used in the reveal-response construction, the mean source-cluster pin budget has order \(\chi_N\), whereas the ordinary overlap-root budget has order \(B_N\asymp\chi_N^2/N^3\) on the quadratic selector; these cannot be interchanged. GHS gives the improved initial estimate \(0\ge R_D'(0)\ge-6\mathcal B_D R_D(0)\) and a one-pin comparison with avoidance of pairwise intersections among four independent rooted source clusters. Those intersections have the required initial-response-weighted bubble budget. The [exact several-pin counterexample](../work/overlap-multipin-obstruction.md), independently certified by [rational enumeration](../work/overlap-multipin-check.py), refutes the stronger extension on a finite induced nearest-neighbor square with a pendant path, all at one coupling. It compares the complete posterior response with the complete intersection probability. The coupling is illustrative, not identified with \(\beta_c\), and the domain is not a full box. The weaker averaged estimate \(R_D(s)\ge(1-6s\mathcal B_D)R_D(0)\) remains unproved and is not refuted by this example.

**Full source-component occupation.** The [source occupation theorem](../work/current-source-occupation.md) controls the entire marked component \(C\) of a sourced-plus-sourceless current, with endpoints sampled with weights \(w_xw_yG(x,y)/v\), where \(w\ge0\), \(M=\sum_xw_x\sigma_x\), and \(v=\mathbb EM^2>0\). Set \(F_z=\sum_xw_xG(x,z)\). For \(h\ge0\), let \(H_C=\sum_{z\in C}h_z\), \(A_h=\sum_z h_zF_z^2\), and \(B_h=\sum_{z,u}h_zh_uG(z,u)^2\). For every odd \(n\),

\[
\mathbb E H_C^n\le\frac{(n!!)^2}{v}A_hB_h^{(n-1)/2}
\le(n!!)^2B_h^{n/2},\qquad
\mathbb E e^{sH_C}\le1+\frac{2s\sqrt{B_h}}{(1-s^2B_h)^{3/2}}
\quad(0\le s\sqrt{B_h}<1).
\]

Forced source coloring and the ordinary Ising pairing bound prove this without an all-order current tour inequality. On the selected quadratic branch, it gives a uniform small exponential moment for the supremum of the covariance potential of \(\chi_N^{-1}\mathbf1_C\), restricted to a fixed bounded observation region. The statement is uniform over finite outer free boxes and nonnegative weighted-smear source laws; it is not a source-uniform fixed-endpoint theorem or a bound under the connection-conditioned four-source law. An exact auxiliary-root construction represents the source and baseline observations through the same deleted-domain kernel with different component weights. The potential tail can be removed with arbitrarily small polynomial error in the observation strength, but the retained mixture's even information remains uncontrolled.

The new likelihood obstruction shows why the observation kernel must remain in this comparison. For a fixed nonzero nonnegative smooth probe supported inside the observation region, use its prescribed broad weights and full outer free critical boxes sufficiently large at each selected scale that \(v\ge v_0>0\). There is a fixed \(L_0\) such that, for every real \(p>1\) and fixed \(L\ge L_0\), the latent source-component likelihood satisfies

\[
\mathbb E_{\mathbb P}\!\left[\mathcal L_w(C)^p\mathbf1_{\{R_{H,N}\le L\}}\right]
\ge c_p\left(\frac{N^3}{\chi_N}\right)^{p-1}
\ge c'_pN^{p-1}.
\]

Even fixed-potential retained geometry therefore has no uniform \(L^p\) likelihood bound. A separate straight-path component gives pointwise unboundedness already on arbitrarily small potential cutoffs, without a uniform probability lower bound for that component. In contrast, the full output likelihood \(r_E(Y)=\mathbb E[\mathcal L_w(C)\mid Y]=\mathbb E[E/v\mid Y]\), with \(E=(M^2+M'^2)/2\), always satisfies \(\mathbb E r_E^2\le2\). Latent divergence supplies no lower bound on retained noisy output information. The missing estimate concerns that projected likelihood after averaging the deleted-domain observation kernel.

**Absolute path information.** On every finite free Ising path, the [path theorem](../work/overlap-path-information.md) proves, with \(b_D=\mathcal B_D-1\),

\[
\mathbb E_{S_s}\operatorname{Var}(\mathbb E[M^2\mid\rho_{S_s}])
\le\frac{8s^2b_D}{1-s^2b_D^2}R_D(0),\qquad sb_D<1.
\]

The bound is uniform in all finite nonnegative couplings, nonnegative probes, and observed subsets. It extends to arbitrary finite ferromagnetic components attached at single vertices of the observed spine. An arbitrary-target binary symmetric channel is dominated, for prediction variance, by independent perfect reveals at each channel's uniform-input explained fraction; for a Gaussian channel of strength \(t\), that fraction is at most \(t\). Thus the same path bound holds with \(s\) replaced by \(t\).

The new tree extension permits arbitrary observed vertices \(D\) anywhere on a finite ferromagnetic tree, provided the nonnegative probe is supported on one geodesic. For independent binary memoryless symmetric channels with uniform-input explained fractions at most \(p\), it proves

\[
\operatorname{Var}(\mathbb E[M^2\mid Y_D])
\le\frac{8p^2\mathcal B_D}{1-p^2\mathcal B_D^2}R_D(0),
\qquad p\mathcal B_D<1,
\quad \mathcal B_D=\max_{d\in D}\sum_{e\in D}G(d,e)^2.
\]

Bernoulli revelation uses \(p=s\); a Gaussian channel can use its exact explained fraction or the upper bound \(p=t\). The sharper spine-only constant \(b_D=\mathcal B_D-1\) is retained in the earlier path theorem. The general tree case with both probes and observations distributed over branches, cycles joining distinct spine vertices, and the cubic lattice remain outside the proof.

**Source atomization on a white sequence.** The [white-source theorem](../work/white-source-occupation.md) assumes only the hypothetical covariance sequence \(\chi_N^{-1}\sum_zG(z)\delta_{z/N}\to\delta_0\). Fix open cubes \(\overline D\subset Q\), a nonzero nonnegative \(f\in C_c^\infty(D)\), and the broad weights \((N^3\chi_N)^{-1/2}f(x/N)\). The conclusions are uniform over all finite free critical subgraphs containing every vertex and bond of \(Q_N\). Under their source law \(\mathbb Q_{H,N}\), the entire marked component satisfies \(\operatorname{diam}_\infty C/N\to0\) in probability. Every joint subsequential limit of its root \(X_N\) and occupation measure \(\mu_N=\chi_N^{-1}\sum_{z\in C\cap D_N}\delta_{z/N}\) has the form

\[
(X,Z\delta_X),\qquad
\mathbb P(X\in dx)=\frac{f(x)^2}{\int f^2}\,dx,
\qquad Z\ge0,\quad \mathbb E[Z\mid X]=1,\quad \mathbb EZ^2\le2.
\]

No independence of \(X,Z\) or almost-sure positivity of \(Z\) is asserted. For the potential \(R_{H,N}=\sup_{u\in D_N}(N^3/\chi_N^2)\sum_{z\in C\cap D_N}G(u-z)\), every finite \(L>0\) satisfies

\[
\liminf_N\inf_H\mathbb Q_{H,N}(R_{H,N}>L)\ge\tfrac12.
\]

The same non-tightness holds with the diagonal removed, whereas a fixed positive macroscopic distance cutoff makes the potential vanish in \(L^2\). A smaller bubble-defined scale \(\ell_N\), with \(c\sqrt{\chi_N}\le\ell_N=o(N)\), still gives uniform exponential occupation bounds for arbitrary nonnegative source weights and all finite free subgraphs. These statements do not exclude the white endpoint or establish an absolute critical-flux contraction.

**Full Gaussian overlap observation.** The [soft-channel theorem](../work/soft-overlap-response.md) observes every overlap spin in \(D\) through an independent Gaussian channel of strength \(t\). Its response satisfies

\[
-\kappa_4(M)\ge8\int_0^T S_D(t)\,dt,\qquad
-6\mathcal B_DS_D(0)\le S_D'(0)\le0,\qquad
0\le S_D''(0)\le66\mathcal B_D^2S_D(0).
\]

The initial curvature identity is a sum of nonnegative tensor and covariance terms. On the hypothetical quadratic selector, the normalized response \(r_N(s)=S_N(s/B_N)/S_N(0)\) has vanishing integral on every fixed initial interval, so \(\min_{[0,\alpha]}r_N'''\to-\infty\) for every \(\alpha>0\). A uniform lower bound for that third derivative, or convexity throughout a fixed inverse-bubble interval, would exclude this branch. Neither is proved. A growing-star argument refutes universal all-time convexity and monotone decrease on finite ferromagnetic graphs; its degrees grow, and it does not control the initial inverse-bubble window or the critical lattice. The conditional sign inequality applies to the full sitewise observation, with no assertion after arbitrary coarsening.

The [full continuum information theorem](../work/continuum-overlap-information.md) resolves the corresponding prediction orders for two independent Coulomb Gaussian fields. For a nonzero nonnegative compact smooth \(f\), let \(E=(\Phi(f)^2+\Phi'(f)^2)/2\), \(O=\Phi(f)\Phi'(f)\), \(a=C*f\), and \(H(x,y)=2a(x)C(x,y)a(y)\). Observing the entire \(Y_\tau=\sqrt\tau\Phi\Phi'+W\) on a fixed bounded region \(D\) of positive volume, with independent white noise \(W\), gives

\[
V_{E,\mathrm{cont}}(\tau)=\frac{\tau^2}{2}\|H\|_{\mathrm{HS}(D)}^2+o(\tau^2),\qquad
V_{O,\mathrm{cont}}(\tau)=\tau\|a^2\|_{L^2(D)}^2+O(\tau^2).
\]

These are full conditional prediction variances, with no fixed limit on observation count or polynomial degree. A positive Brownian occupation insertion, potential truncation, and interpolation of the discarded positive submeasure control the rough signal without assuming a white-noise density for the unsmoothed channel. For bounded open \(D\), the exact microscopic Gaussian channel at \(t_N=\tau N^3/\chi_N^2\) satisfies \(0\le V_{O,N}-V_{E,N}\le-\kappa_4(X_N(f))/2\to0\) on the hypothetical selector. Finite-probe convergence then yields

\[
\liminf_N\bigl[V_{E,N}(\tau)-V_{E,\mathrm{cont}}(\tau)\bigr]
\ge V_{O,\mathrm{cont}}(\tau)-V_{E,\mathrm{cont}}(\tau)
=\tau\|a^2\|_{L^2(D)}^2+o(\tau).
\]

The lattice limit is taken at each fixed \(\tau\), before \(\tau\downarrow0\). This is a difference of optimal variances in two experiments, not a coupled residual variance. Thus the hypothetical branch's full microscopic Gaussian observations retain more even-target information than the continuum experiment. An independent information-sufficiency estimate would be required for a contradiction; none is proved.

Under that branch's ultraviolet envelope, the [replica-product theorem](../work/replica-overlap-channel.md) proves joint strong-\(\mathcal S'\) and all-moment convergence of \(\chi_N^{-1}\sum_xh(x/N)\sigma_x\sigma'_x\) to the product of two independent Coulomb fields, with covariance \(C^2\). Bernoulli sampling at \(s_N\chi_N^2/N^3\to\tau\) adds independent white noise of intensity \(\tau^{-1}\), also with quenched-mask finite-probe convergence. After an additional fixed independent scalar Gaussian smoothing, exact conditional Ginibre and projection give a positive lower bound on the information omitted by the scalar channel. In particular, the even source-geometry likelihood \(\Lambda_N=q_{S_N}^0/p_{S_N}\) obeys

\[
\liminf_N v_{f,N}^2\,\mathbb E\left|\Lambda_N-\mathbb E[\Lambda_N\mid\mathcal C_N]\right|^2
\ge4q_\tau,\qquad q_\tau=\frac{d^2}{\|h\|_2^2}\tau+o(\tau)>0,
\]

for fixed sufficiently small \(\tau>0\), where \(d=\tfrac12\int h(C*f)^2>0\), \(v_{f,N}=\operatorname{Var}X_N(f)\), and \(\mathcal C_N=\sigma((B_{N,x})_x,\Psi_N^s(h)+\eta Z)\), with fixed \(\eta>0\) and independent standard Gaussian \(Z\). Here \(S_N=\{x:x/N\in D,\ B_{N,x}=1\}\) for a fixed bounded observation set \(D\supset\operatorname{supp}h\). The test functions are fixed nonzero nonnegative compact smooth probes. This is a necessary information constraint on the hypothetical branch. It neither applies conditional Ginibre after coarsening nor contradicts single-replica half-space regression saturation.

The [Ginibre deletion calculation](../work/ginibre-cluster-deletion.md) identifies a separate missing compensation. Revealing the complete active plus cluster leaves a two-color exterior with an explicit boundary tilt, equivalently a ferromagnetic bilayer after one replica is flipped. Its minus connectivity is at least half the free-domain correlation. The non-Gaussian current probability is the ordinary deletion loss minus twice this nonnegative enhancement, divided by the original two-point correlation. Thus deletion loss alone gives an upper bound on the desired probability; a positive lower bound requires control of the boundary enhancement. An exact square calculation shows that this term can be substantial.

**Uniform positive-cone exterior screen.** The [new screen](../work/positive-cone-boundary-screen.md) is uniform over all nonzero nonnegative weights supported in an inner cube, including weights depending on \(N\):

\[
\frac{\operatorname{Var}(\mathbb E[M\mid\sigma_{D_N^c}])}{\operatorname{Var}M}
\le C\frac{N^3G(Ne_1)}{\chi_N}\longrightarrow0
\]

along every white tangent. It does not bound maximal correlation over signed linear or nonlinear observables. An exact innovation inequality controls the prediction below by a sum of squared averaged boundary slopes. The critical finite-size criterion and a current-clearing interface identity retain susceptibility factors; neither contradicts this screen. Dropping the pivotal event from the latter identity gives a fourth-defect majorant that necessarily diverges, so that particular simplification cannot exclude the white endpoint.

The [actual boundary-response theorem](../work/actual-boundary-response.md) now integrates the exterior law exactly. The averaged slope \(I_b\) is comparable to \(Q_b=\mathbb E\operatorname{Cov}(M,\sigma_{u_b}\mid\sigma_B)\), with constants independent of the cube. The innovation covariance \(K\) is positive definite with nonpositive off-diagonal entries, hence \(K^{-1}\) is entrywise nonnegative and \(P_M(B)\ge I^{\mathsf T}K^{-1}I\ge d_*^2Q^{\mathsf T}K^{-1}Q\). An exact regression decomposition isolates the nonlinear residual in \(K\); its matrix inequality has the wrong direction for replacing the lower bound by a spin-covariance expression. Positive capacities are \(\operatorname{Cap}_+(I_N)\asymp N^3/\chi_N\) and \(\operatorname{Cap}_+(B_N)\asymp N^2/h_N\), where \(h_N=\sum_{k\le N}(k+2)G(ke_1)\). The existing six-reflection majorant is too large to certify the flux criterion for any nonnegative weight profile. This reflection barrier concerns the majorant; it does not lower-bound the actual predictor or contradict a white tangent.

**Current transport and generic lattice derivatives.** The [source-transport theorem](../work/current-source-transport.md) moves a current source across an edge by occupation size bias followed by deletion of one quantum. Fourth-order connection response is a centered occupation response minus a nonnegative source-separating pivotal loss; the losses on admissible edges incident to one source are mutually exclusive. A matrix Hausdorff interpolation also proves locally uniform convergence of every first lattice difference along any field-convergent sequence, on separated compact sets with no coordinate projection ties. This strengthens value convergence without assuming a scaling exponent or a full-family limit.

Under the retained full-scale Riesz limit hypotheses, every even-order special-conformal Ward identity is equivalent to a weighted cancellation between the directional occupation of one all-source current and a covariance-weighted mixture of pair currents. The response divided by the lattice spacing converges locally uniformly on the generic compacts; weighted weak formulas also hold across projection ties. The required cancellation remains unproved. The [rational certificate](../work/current-source-transport-check.py) checks 144 transport identities and 136,320 compressed pivotal configurations, including competition between incident edges; it verifies the finite algebra, not conformal invariance.

The [bond-defect theorem](../work/source-bond-defect.md) replaces the source-current occupation balance by a genuine coupling derivative of the moment-to-Wick ratio, with a spectator error \(O(a^{2\Delta-1})\) after division by the mesh. This replacement also holds in the weak Ward formula across projection ties. A finite change \(\delta\) in one incident bond displaces that ratio to first order with coefficient \((1-e^{-2\delta})/2\), on coordinate-generic compact sets. It is not a displacement law for the normalized moment itself, which also has a zeroth-order factor. Remote coupling perturbations with a bounded total absolute change affect normalized separated moments and their Wick ratios by \(O(a^{2\Delta})=o(a)\). The absolute linear response bound guarantees a negligible Ward-scaled sum if \(\sum_e|c_e|=o(a^{1-2\Delta})\); it does not control a sheet or volume of bounded coefficients. All these scaling conclusions retain the assumed full Riesz limit, and none cancels the special-conformal response.

**Uniform noisy annular comparison.** The [annular bond theorem](../work/annular-bond-information.md) controls arbitrary signed perturbations with a fixed total absolute coupling budget. The new [weakening theorem](../work/annular-weakening-information.md) gives a stronger finite-vector estimate. For \(J^-\le J^+\), signal \(X=\sum_xb_x\sigma_x\), independent Gaussian noise of covariance \(\Sigma>0\), and \(W_x=\|\Sigma^{-1/2}b_x\|_2\), both output relative entropies obey

\[
D(P_+\Vert P_-),\ D(P_-\Vert P_+)
\le\tfrac12\left[\operatorname{Var}_+(M_W)-\operatorname{Var}_-(M_W)\right]
\le\sum_{e=\{u,v\}}(J_e^+-J_e^-)F_{W,+}(u)F_{W,+}(v).
\]

The FK refinement couples all signed coordinates through one Euclidean coefficient envelope. For outward annular probes, a finite set of bond weakenings with total size \(L_a\) therefore has two-sided entropy at most \(CL_a a^{2\Delta}\) under \(G(x)\le C(1+|x|)^{-2\Delta}\), \(1/2<\Delta<1\), and the power normalizer. No full field-law convergence is needed for this conditional bound. With the same actual baseline variance normalization \(b(q)\) in both models, strict susceptibility growth gives

\[
\omega(a)=\sup_{0<q\le a}b(q)q^{-13/6}\longrightarrow0,
\qquad D(P\Vert\widetilde P),\ D(\widetilde P\Vert P)
\le CL_a\omega(a)^2a^{1/3}.
\]

Thus \(L_a=O(a^{-1/3})\) still gives vanishing entropy unconditionally; the conditional power bound permits \(O(a^{-1})\) complete deletions. Both estimates retain location-dependent covariance weights and are uniform over the full countable outward sequence. They also cover countably many angular probes in one fixed annulus when their coefficients satisfy \(\sum_kc_k^2\|f_k\|_\infty^2<\infty\). Noise is fixed and nondegenerate, with no large-noise condition.

For signed changes \(\delta\), let \(L_\pm=\sum_e\delta_e^\pm\) and \(\eta=\sup_x\sum_{e=\{u,v\}}\delta_e^+[G_0(x,u)+G_0(x,v)]<1\). The supremum versions of the rates hold with \(L_a\) replaced by \((\sqrt{L_+}+\sqrt{L_-})^2/(1-\eta)^2\); a uniform asymptotic corollary needs the corresponding right side to vanish. The spatial weights are asserted directly for weakening. These estimates identify no perturbation equivalent to Kelvin inversion and prove neither normalization convergence nor conformal covariance.

**A fixed raw local vector cannot supply a dimension-two field.** The [local contact theorem](../work/local-vector-contact.md) groups the multilinear monomials of any fixed local spin-flip-even observable by translation orbit. A nonzero nonconstant orbit sum gives \(\operatorname{Var}(a\sum_xf(ax)\overline V_x)\ge c_f/a\) for every nonzero compact smooth \(f\), and characteristic-function modulus at most \(e^{-c_ft^2/a}\) for each fixed \(t\ne0\), excluding every tight scalar subsequence. This alternative uses finite-energy block conditioning only. If every nonconstant orbit sum is zero, the centered observable is a finite sum of local differences. Under the explicit lattice bound \(G(x)\le C(1+|x|)^{-2\Delta}\), \(1/2<\Delta<1\), the current covariance bound for local even observables makes every centered dimension-two smear tend to zero in \(L^2\). Fixed support and coefficients are essential; renormalized, projected, or mesh-dependent virial insertions are not excluded.

**General variance-normalized compactness.** Fix a nonnegative smooth compactly supported \(\psi\geq1\) on \([0,1]^3\), and set

\[
b_a=\left(\mathbb E\left[\sum_x\sigma_x\psi(ax)\right]^2\right)^{-1/2}.
\]

The fields \(X_a(f)=b_a\sum_x\sigma_xf(ax)\) have subsequential limits in the strong space \(\mathcal S'\), with convergence of every mixed Schwartz moment along the same subsequence and \(\mathbb E X(\psi)^2=1\). A lattice block cover bounds all smeared variances by the one chosen variance. The Ising pairing inequality then supplies uniform exponential-moment bounds, tightness, and moment determinacy. The limits inherit translations, cubic symmetry, a fixed-seminorm factorial moment bound, and coordinate reflection positivity. See [compactness route](../work/compactness-route.md) for the independently reviewed proof and precise imported theorems.

This normalization is a partial construction. Neither \(b_a\sim c a^{3-\Delta_\sigma}\) nor equality of different subsequential laws has been proved. The variance-normalized construction is not substituted for the required limit.

**Every normalized covariance tangent is radial and clustering holds.** The stronger [arbitrary-tangent theorem](../work/arbitrary-tangent-covariance.md) now proves that each susceptibility-normalized covariance tangent, and therefore each fixed-smear-normalized tangent, has the radial form \(c_0\delta_0+C_0(x)\,dx\). Here \(c_0\ge0\), \(C_0\) is nonnegative and locally integrable, and \(C_0(x)\le A/|x|\) at infinity. The contact-free part may vanish on an arbitrary sequence. The proof uses the sliding-scale infrared bound, shifted reflection-positive kernels, a consistent spectral resolvent measure, and a vanishing large-momentum bound. It assumes no exponent. In particular all these subsequential field laws have moment clustering, independently of the radiality argument. Local uniform covariance compactness also makes the full family's angular error tend to zero after normalization by \(\chi_N/N^3\); this is an additive statement, not a relative asymptotic for \(G(x)\).

**Positive mass representation and sharp asymptotic scale comparison.** The [radial mass representation](../work/radial-mass-representation.md) identifies the noncontact spectral density as

\[
F(k)=\int_{[0,\infty)}\frac{\nu(dm)}{|k|^2+m^2},
\qquad
C_0(r)=\frac{2\pi^2}{r}\int_{[0,\infty)}e^{-mr}\nu(dm),
\qquad
\int\frac{\nu(dm)}{1+m^2}<\infty.
\]

The convention is \(C_0(x)=\int e^{ik\cdot x}F(k)\,dk\). Thus \(rC_0(r)\) is completely monotone, and a nonzero noncontact part is strictly positive at every positive radius. If \(M(R)\) is the full covariance mass in \(R[-1,1]^3\), then \(M(R)/R^2\), including its contact contribution, is completely monotone. Compactness consequently gives

\[
\limsup_{N\to\infty}\frac{\chi_{\lfloor\lambda N\rfloor}}{\chi_N}
\le\lambda^2\quad(\lambda\ge1),\qquad
\liminf_{N\to\infty}\frac{\chi_{\lfloor\lambda N\rfloor}}{\chi_N}
\ge\lambda^2\quad(0<\lambda\le1).
\]

These bounds do not imply exact finite-scale monotonicity, regular variation, or one limiting profile.

**The separated lattice hierarchy converges and is analytic.** The [lattice higher-point theorem](../work/lattice-higher-point-convergence.md) proves that along any subsequence \(X_j(f)=b_j\sum_x\sigma_xf(a_jx)\) converging in law, the actual lattice functions

\[
\left(\frac{b_j}{a_j^3}\right)^m
\left\langle\prod_{i=1}^m\sigma_{y_i/a_j}\right\rangle
\longrightarrow S_m(y_1,\ldots,y_m)
\]

converge locally uniformly on separated lattice configurations, and so do their floor extensions. This uses a positive matrix Hausdorff-moment representation for discrete strict-cut translations, uniform lattice moment bounds, and a stable-cut passage across projection ties. The limit is the representative already constructed by the [finite-mirror analyticity theorem](../work/higher-point-analyticity.md). The [quantitative refinement](../work/quantitative-higher-analyticity.md) gives a complex neighborhood of radius \(c_m d\), where \(d\) is the minimum pair separation, with factorial derivative bounds controlled by the covariance at distance \(c_m d\). A covariance contact term is allowed. These results require neither a power law nor higher-point rotations.

For a nonzero contact-free tangent, the same lattice convergence identifies the original two-source-pair current connection probability locally uniformly as

\[
p(y)=\frac{-U_4(y)}{2C_0(y_1-y_2)C_0(y_3-y_4)}.
\]

Here \(U_4\) is the fourth truncated correlation. The probability \(p\) is analytic and takes values in \([0,1]\). The field is either Gaussian with \(p\equiv0\), or \(p\) is positive on an open dense set and its zero set has Lebesgue measure zero. The moment-measure bound excludes a fourth defect supported only on collisions in this contact-free setting. No alternative is selected.

**Mixed polynomial reflection constraints.** The [polynomial mirror theorem](../work/polynomial-mirror-compatibility.md) embeds every correlation of one external field with an arbitrary positive-half-space polynomial into the common Hilbert space determined by the radial covariance. These mixed correlations extend to the joint tube \(\Re z_0>|\Im z_\perp|\) and obey simultaneous positive-kernel interpolation bounds across polynomial orders. This is stronger than independent cutwise Laplace estimates, but it controls only the polynomial's projection onto the linear field space. Under the separate contact-free bound \(C(x)\le A|x|^{-p}\), \(1<p<3/2\), it also proves that two centered point-split pairs related by an inherited mirror differ in squared smeared \(L^2\) norm by at most \(C_f r^{3-2p}\) as their separation \(r\downarrow0\). That shrinking-pair argument alone gives no rotation theorem for four fixed separated points.

The subsequent [coordinate cone theorem](../work/polynomial-coordinate-cone.md) controls the entire polynomial OS space, and the [round-cone refinement](../work/polynomial-round-cone.md) strengthens its spectrum to \(H_i\ge\sqrt{P_j^2+P_k^2}\) for coordinate time \(i\). Whole-cluster translations therefore extend to \(\Re z_0>|\Im z_\perp|\), with operator norm at most one, including the even nonlinear sector. Delayed matrix reflection positivity and Yukawa regularization first give a common continuation across both Stieltjes branches. Entire spatial-angle continuation and a two-constants argument then propagate the spectral gap around each momentum circle. This proves spectral support, without assuming or proving invariance of spectral weights under continuous rotations.

**Conditional full Euclidean invariance.** The [point insertion theorem](../work/point-operator-rotation.md) adds the global contact-free covariance bound \(C(x)\le A|x|^{-p}\), \(1<p<2\). Summable covariance rows and the Ising pairing inequality construct a bounded heat-sandwiched point insertion with norm \(O(t^{-p/2})\). Its ordered products extend jointly to the full round point tube. Two coordinate-time axes, with suitable orderings, then cover generic complex rotation angles. The initial angular bound proves rotations at low orders.

The subsequent [endpoint-cluster induction](../work/higher-rotation-bootstrap.md) removes the restriction on moment order. Under an imaginary rotation, a cluster's squared OS norm is exactly the complex rotation of its reflected lower-order moment. Previously established rotations make that norm constant. Absorbing \(k\) points at either end of a \(2k+2\)-point function leaves only two bounded insertions, giving angular growth \(e^{p|\Im\theta|}\), independent of \(k\). Cubic periodicity eliminates every nonconstant mode. Induction proves rotations of all separated functions and full moment distributions, and moment determinacy gives rotational invariance of the field law. Translation and inherited reflection symmetry then give full Euclidean invariance; reflection positivity transports to every affine plane.

Every hypothetical nonzero full pure-power field limit in the target interval therefore has full Euclidean invariance. Full nonzero pure-power covariance convergence alone already forces the full family's finite-rotation moment differences and rotational Ward defects to tend to zero at every fixed order: tightness gives field tangents with the same Riesz covariance, and all such tangents satisfy the theorem. This does not select a unique tangent law or moment limit. The exact [angular response decomposition](../work/rotation-response-route.md) still gives the fourth-order signed current cancellation, without a positive connection-probability lower bound.

The [summable-tail extension](../work/euclidean-tangent-field.md#an-integrable-tail-point-insertion-lemma) replaces the global single power by a decreasing integrable radial tail and a short-distance bound \(Ar^{-u}\). Initially stated for \(1<u<2\), its proof now [extends to \(1<u<3\)](../work/gaussian-endpoint-scale-flow.md#the-point-insertion-lemma-permits-ultraviolet-exponents-below-three): endpoint integrations need only local integrability in dimension three, while angular growth stays below the first cubic Fourier mode. Its point operators obey \(\|T_t\|\le Bt^{-u/2}\) for small \(t\). A generic \(O(1/r)\) tail remains outside this argument; the unconditional selection theorem handles its exact Coulomb branch by the separate Gaussian proof above. These results do not construct the target full limit or a non-Gaussian witness. A separate [algebraic countermodel](../work/rotation-propagation-obstruction.md) shows why low-order rotations, pairing bounds, and angular growth alone would not have sufficed: it retains those properties but has higher anisotropy. It lacks stationarity and reflection positivity, precisely the spatial structure used by the endpoint argument.

**Contact exclusion has an exact susceptibility criterion.** For the compact family of fixed-smear-normalized field limits, the [contact and white-noise theorem](../work/contact-white-noise-criterion.md) proves equivalence of: every covariance has no contact term; normalized Gaussian white noise is absent from the family; and there are \(\epsilon>0,N_0<\infty\) such that \(\chi_{2N}\ge(1+\epsilon)\chi_N\) for all \(N\ge N_0\). A tangent with a positive contact term produces a pure-contact tangent under further dilation; association and the Ising fourth-moment bound force every such tangent to be Gaussian white noise. None of the three equivalent conditions is established. A white-noise sequence would have \(N^{4/3}\ll\chi_N\ll N^2\) and increasingly long susceptibility plateaus, subject to the quantitative restriction proved in the note.

The [fixed lattice mixture benchmark](../work/lattice-mixture-plateau.md) shows why the retained covariance constraints do not exclude these plateaus. One Gaussian lattice field has coordinate and diagonal reflection positivity, MMS comparisons, the sliding infrared bound, bubble divergence, and the original unsimplified reflected lower inequality, with \(\chi_N\ge cN^{14/9}\) at all scales, yet has Gaussian white-noise tangents. Every covariance tangent also has a radial positive-mass representation. This is not an Ising model; contact exclusion must use additional Ising information.

The [white-tangent domain theorem](../work/white-tangent-domain-transfer.md) uses the exact local specification and the Ding–Song–Sun external-field inequality. If a normalized spin subsequence converges to white noise, restricting to a macroscopic cube and imposing free boundary conditions gives the same white noise restricted to that cube, with strong-\(\mathcal S'\) law and all moments. Its earlier closed-boundary response estimate was insufficient by itself; the reflected-current theorem below now proves the desired conditional spin-law conclusion. Neither conclusion excludes a white spin tangent.

**Whole-cube exterior screening.** On every finite ferromagnetic zero-field graph, the [current prediction identity](../work/current-hit-prediction.md) bounds spin prediction by a sourced-current component's hitting mass, with an explicit nonnegative scalar remainder. Clearing all current components that meet the observed set also makes the hitting kernel positive semidefinite and bounded by the covariance kernel. The [reflected-current screen](../work/reflected-current-screen.md) bounds each mirror hitting mass by twice its reflected covariance. A common even-torus exhaustion joins all six faces and gives, in the exact critical state,

\[
\operatorname{Var}\bigl(\mathbb E[M\mid\sigma_{D^c}]\bigr)
\le2\sum_{F\text{ face of }D}\mathbb E[M\,\theta_FM]
\]

for every nonnegative finite spin smear inside a coordinate cube \(D\). An associated monotone envelope extends the estimate to Lipschitz functions of signed probes. Along a white tangent, it yields the conditional white-noise law and every fixed polynomial moment, in every finite \(L^p\), for fixed compact probes a positive macroscopic distance inside the cube, given all exterior spins. The conclusion is stable against uniformly bounded, scale-dependent exterior observables. It concerns the actual exterior law, not uniform imposed boundary conditions. It supplies no absolute flux contraction, endpoint exclusion, or marked FK boundary-mass bound.

The [ordered reveal bound](../work/boundary-reveal-bound.md) gives a new exact whole-set upper estimate by applying the arbitrary-field boundary-influence theorem one spin at a time. It retains the zero-field covariance on the graph with the previously revealed vertices deleted, and extends to Lipschitz functions of signed probes. Its simpler cube-boundary consequence is \(C N^5G(\lfloor cN\rfloor e_1)^2/\chi_N\), removing a boundary covariance row sum from an earlier full-space majorant. On a white sequence this is \((\chi_N/N)\varepsilon_N^2\), where only \(\varepsilon_N\to0\) is known, so this reveal majorant alone does not imply concentration. The separate reflected-current theorem now gives concentration. An exactly enumerated three-spin star disproves comparison of a whole-set predictor variance with its zero-field value in arbitrary mixed fields. A separate changing-degree FK star shows that small spin prediction need not force small boundary-marked cluster mass on general ferromagnetic graphs. These comparisons retain their auxiliary scope.

The [FK prediction bound](../work/fk-boundary-prediction.md) identifies another precise sufficient input. For \(M=\sum_{x\in D}w_x\sigma_x\), \(w_x\ge0\), and the external nearest-neighbor boundary \(B\), prediction from the whole exterior has variance at most

\[
\sum_{x,y\in D}w_xw_y\,
\phi(x\leftrightarrow y,\ C(x)\cap B\ne\varnothing).
\]

Revealing FK edges together with boundary spins proves the bound directly; the general mechanism is recorded in the [archived Galicza–Pete source](../input/arxiv/2406.09232v2/metadata.json). Vanishing of the squared interior mass carried by clusters of macroscopic diameter would suffice. White covariance only controls products of mass in separated regions and does not yet supply this radius bound. Equality of free and full interior covariance does not control the predictor from above, as an exact one-edge example confirms.

The [conditional-white theorem](../work/fk-conditional-white-noise.md) now removes the geometry contribution to nonlinear prediction under the white covariance hypothesis alone. Revealing the entire FK configuration still leaves the conditional law of every fixed finite bulk-probe vector converging in probability to the corresponding fixed Gaussian white-noise law. The proof shows that total fourth cluster mass tends to zero and conditional covariances concentrate in \(L^2\); it does not assume Gaussian field convergence first. This gives asymptotic independence from all uniformly bounded FK observables. For a bounded Lipschitz bulk function \(H\), the exact boundary inequality is

\[
\sqrt{\operatorname{Var}(\mathbb E[H(X)\mid\sigma_B])}
\le \operatorname{Lip}(H)\sqrt{\sum_i A_i}
+\sqrt{\operatorname{Var}_\phi(\mathbb E[H(X)\mid\omega])},
\]

where \(A_i\) is the expected squared mass of probe \(i\) on boundary-touching clusters. The last term vanishes; \(\sum_iA_i\to0\) would give nonlinear conditional independence from the whole exterior. That marked-mass estimate remains unproved. It remains a sufficient route to concentration after jointly revealing FK geometry and exterior spins, stronger than the exterior-spin conclusion now obtained by reflection screening. Small individual cluster masses do not control their diameters or total boundary-attached squared mass.

**Selected Coulomb stability and deletion transfer.** Under \(\limsup\log\chi_N/\log N=2\), the specific quadratic selector has sufficient ultraviolet control to make the local squared-covariance sum scale as \(\chi_N^2/N^3\). The [Coulomb constraint](../work/coulomb-thermal-constraint.md) therefore proves that an order-one variance loss under weakening in a fixed macroscopic box requires

\[
t_N\chi_N\ge c\sqrt{\log(2/u_N)}-C_\varepsilon\longrightarrow\infty,
\]

where \(u_N\) is the normalized critical fourth defect of a fixed positive probe. Every fixed \(T/\chi_N\) local weakening preserves the full Coulomb field law and all moments; a growing window is also available with stated probe quantifiers. Joint limits of centered directional energies normalized by \(\chi_N^{-1}\) are independent of the spin field. These claims use the selector's ultraviolet bound, not just Gaussian convergence on an arbitrary sequence, and do not allow the weakening box to grow after fixing its macroscopic size.

An exact finite-current identity additionally makes deletion of a sourceless root component negligible under the probability law biased by its variance loss. A cross-probe bound and a monotone FK coupling transfer the Gaussian law and conditional moments to a fresh free field on the random complement, with deleted vertices contributing zero. Finite-box exhaustion or an adequate diagonal is explicit; no limiting law of a global current component is assumed. This remains compatible with the Coulomb alternative: the needed lower bound on that deletion's macroscopic effect is not established.

**Every Coulomb tangent saturates half-space prediction.** The [boundary saturation theorem](../work/coulomb-boundary-saturation.md) applies to any Coulomb sequence, with no selected-scale envelope. Exact lattice reflection bounds the \(L^2\) norm of prediction from the entire microscopic opposite closed half-space. Smooth continuum negative-half-space smears attain that bound for the Coulomb Gaussian field, so there is no additional macroscopic predictor hidden in the microscopic boundary. After subtracting the actual microscopic conditional mean, fixed positive-half-space probe vectors have a conditional Dirichlet Gaussian limit in \(L^2\) characteristic functions and polynomial moments, stably against all uniformly bounded, possibly scale-dependent microscopic exterior observables. In particular, the predictor's residual after projection onto the closed linear span of every exterior spin tends to zero. A uniform positive lower bound on that nonlinear residual would exclude all Coulomb tangents; no such bound is established. Conditioning on the exterior is not the same as imposing free boundary conditions.

The [plane-trace theorem](../work/coulomb-plane-trace.md) strengthens this on the selected quadratic-growth sequence, using its additional inner-scale envelope of exponent \(a>1\). Actual plane spin averages converge jointly with the bulk to the Coulomb trace, including all mixed moments. Linear combinations of every individual plane spin are asymptotically sufficient for predicting a fixed linear bulk smear; fixed trace cylinders suffice for polynomial or bounded continuous bulk probes. An independent Bernoulli plane mask retains the full predictor and conditional Dirichlet law when \(p_N\chi_N/N\to\infty\). Conversely, the reveal bound makes every centered Lipschitz bulk-probe predictor from a fixed macroscopic plane patch vanish when \(p_N\chi_N/N\to0\). The latter does not establish necessity for the entire infinite plane. An exact checkerboard calculation also shows that the optimal squared DLR-composite residual after projection onto all individual spins is \(\Theta(\chi_N^{-1})\) at this bulk normalization; the unprojected innovation's opposite-half-space predictor is exactly zero. These local nonlinearities therefore supply no positive macroscopic regression defect.

The [intermediate-density theorem](../work/coulomb-sampling-channel.md) identifies the remaining fixed-probe sampling channel along the same selected Coulomb sequence when \(p_N\chi_N/N\to\tau\in(0,\infty)\): the sampled trace tends jointly with the bulk to \(T+\tau^{-1/2}W_P\), where \(W_P\) is independent plane white noise. Given the full sampling mask, every bounded continuous or polynomial finite-probe expectation converges in mask \(L^2\) to its limiting value. For a fixed bounded open plane patch \(D\) whose boundary has planar measure zero, a nonnegative compact smooth bulk probe \(f\) supported strictly above the plane, and its smooth cross covariance \(v_f\), the actual predictor variance is asymptotically between

\[
\langle v_f,(K_D+\tau^{-1}I)^{-1}v_f\rangle
\quad\text{and}\quad \tau\|v_f\|_{L^2(D)}^2.
\]

Here \(K_D\) is the Coulomb trace covariance operator. Thus prediction divided by \(\tau\) tends to \(\|v_f\|_2^2\) when the lattice limit precedes \(\tau\downarrow0\). The entire-plane Gaussian observation channel instead has leading variance \((2\pi/I_Q^2)(\int f)^2\tau\log(1/\tau)\) for nonzero total integral. Its linear observations give an actual microscopic prediction lower bound; sufficiency at fixed intermediate density and a joint \(\tau_N\downarrow0\) rate remain unproved.

The [ordered-reveal decomposition](../work/ordered-reveal-decomposition.md) separates the squared-influence majorant into free-deletion variance loss and a sum of nonnegative pinning remainders \(\mathcal K_j\). Here \(M\) is a spin smear with finitely supported nonnegative weights, supported away from the revealed vertices. A sourceless double-current component identifies each remainder exactly. If \(F_b=\mathbb E[M\sigma_b]\), \(D_b=-\kappa_4(M,M,M,\sigma_b)\), and \(L_b\) is the incident coupling sum in the current deleted graph, then

\[
\mathcal K_b^2\le\sinh^2L_b\left(\frac23F_bD_b-F_b^4\right).
\]

The root-isolation atom and the current visitation identity give this bound. Summation still costs the number of revealed sites, and the mixed defects belong to successive deleted graphs with a microscopic boundary argument. Vanishing bulk self-cumulants alone do not control that sum. A fixed-coupling nearest-neighbor leaf-boundary construction has zero free-deletion loss but positive reveal cost, so the telescoping loss cannot replace the remainder.

For a single target spin on every finite zero-field ferromagnetic tree, the [tree prediction theorem](../work/tree-boundary-prediction.md) proves \(P_o(A\cup B)\le P_o(A)+P_o(B)-P_o(A)P_o(B)\), where \(P_o(S)=\mathbb E[\mathbb E(\sigma_o\mid\sigma_S)^2]\). The actual joint observation channel is a garbling of the conditionally independent product of its two marginal channels. Exact rational finite examples disprove stronger diminishing returns and a proposed edge-monotonicity shortcut. The theorem does not establish the corresponding general-graph or arbitrary linear-target estimate; adjoining an auxiliary target to several tree vertices creates cycles.

The [overlap reveal response](../work/overlap-reveal-response.md) supplies an exact non-Gaussianity criterion using the same model. For two independent replicas, their overlap has an associated law even after arbitrary coordinate pins. Squared plus/minus spin smears have oppositely monotone conditional means. Bernoulli revelation therefore gives a nonnegative response \(R_N(s)\) with \(-\kappa_4(X_N(f))\ge8\int_0^tR_N(s)\,ds\), and an exact one-pin calculation proves

\[
0\ge R_N'(0)\ge-C_{\beta_c}B_NR_N(0),
\qquad B_N=\sum_{|z|_\infty\le2N}G(z)^2.
\]

For broad positive probes on the selected quadratic branch with inner exponent above \(3/2\), \(B_N\) is comparable to \(\chi_N^2/N^3\), and \(R_N(0)\) is bounded below by a positive constant times that quantity, which diverges along the selector. Persistence of a fixed fraction of the initial response up to density \(\alpha/B_N\) would give a fixed fourth-defect lower bound and exclude the branch. A hypothetical Coulomb selector instead forces the normalized response \(R_N(t/B_N)/R_N(0)\) to have vanishing integral on every fixed positive interval and unbounded negative second derivative somewhere on each such interval. The proved initial slope bound does not control positive pin density; that persistence estimate remains the missing input.

**Fixed local odd observables have the same leading field.** For every fixed local spin-flip-odd observable \(O\), the [local odd projection theorem](../work/local-odd-projection.md) constructs a constant \(\lambda_O\) such that

\[
b_a\sum_x f(ax)\bigl(O_x-\lambda_O\sigma_x\bigr)
\longrightarrow0\quad\text{in every finite }L^r,
\qquad f\in\mathcal S.
\]

This is unconditional. Bounded insertion of current parities, together with Panis's proved three-dimensional mixing theorem, gives the two-cluster ratio limit and a residual covariance \(o(G(x))\); the susceptibility and pairing bounds then give the field statement. The [precise source version is archived](../input/arxiv/2406.15243v2/metadata.json). Under a covariance upper bound of exponent less than two, the same projection holds for plane averages with their natural normalization. In particular, the earlier boundary cubic has a strictly negative, identified spin component. Fixed support and fixed coefficients are essential: this does not establish the growing-boundary approximation required by the Markov route.

The [quantitative extension](../work/quantitative-current-mixing.md), conditional on \(G(x)\asymp(1+|x|)^{-p}\), \(1<p\le3/2\), gives a mixing error \(C_p/\sqrt{\log(N/n)}\) when \(N\ge n^{A_p}\), \(A_p=1728p^2/(p-1)^7\). A growing odd observable still has the same bulk or plane spin projection in \(L^2\) if its bounded current-insertion norm is \(o((\log(1/a))^{1/4})\) and its support satisfies the stated separation condition. This controls a restricted growing family; no uniform higher-moment conclusion or arbitrary microscopic boundary regression is established.

**The DLR innovation has its own independent white-noise limit.** With \(\eta_x=\sigma_x-\tanh(\beta_c\sum_{y\sim x}\sigma_y)\), the [innovation theorem](../work/innovation-white-noise.md) proves, for every real \(N\to\infty\),

\[
N^{-3/2}\sum_x f(x/N)\eta_x
\Longrightarrow W_\eta(f),\qquad
\mathbb E W_\eta(f)W_\eta(g)=m_\eta\int fg,\quad m_\eta>0,
\]

in strong \(\mathcal S'\), with all mixed moments. Jointly with any normalized spin tangent, this noise is independent of the spin limit, without a power-law or Gaussian-spin hypothesis. Conditional centering eliminates isolated innovation sites in moment expansions; ergodicity identifies the surviving pair averages. The result upgrades the earlier divergent amplified variance to actual failure of tightness: Laplacian-scale amplification escapes in absolute value in probability. It supplies no contact exclusion for the spin field.

**Unconditional control across finite scales.** For the truncated infinite-volume susceptibility \(\chi_N=\sum_{|x|_\infty\leq N}\langle\sigma_0\sigma_x\rangle\),

\[
\frac{\chi_N}{N^{4/3}}\longrightarrow\infty,\qquad \chi_N\leq CN^2,
\qquad
c_\psi a^{5/2}\leq b_a,\qquad b_a=o(a^{13/6}).
\]

The [initial susceptibility proof](../work/susceptibility-bound.md) gives the constant lower bound \(cN^{4/3}\). The [strict growth refinement](../work/susceptibility-growth-refinement.md) combines the sliding infrared comparison with a sharper axial interpolation to prove the divergence displayed above. It gives no quantitative divergent rate or improved power. In particular the coefficient \(a^{13/6}\) itself cannot yield a tight nonzero field family. The selected construction above ensures a nonzero radial profile and gives \(cN_j^{3/2}\) on its selected scales. No all-scale \(N^{3/2}\) lower bound or unique profile is inferred.

The further [pointwise and annular refinement](../work/annular-growth-refinement.md) gives

\[
N\sqrt{\chi_N}G(Ne_1)\to\infty,\qquad
\frac{(\chi_{2N}-\chi_N)\sqrt{\chi_N}}{N^2}\to\infty,
\qquad |x|_\infty^2G(x)\to\infty
\]

with the last limit uniform in direction. In particular the absolute annular mass divided by \(N\) diverges, even though its ratio to \(\chi_N\) could tend to zero. A pure-contact sequence would additionally require \(\chi_NH_N/N^2\to\infty\), where \(H_N=\sum_{k\le N}(k+2)G(ke_1)\). No rate, larger pointwise power, uniform strict susceptibility doubling, or near-critical version is inferred.

The [near-critical extension](../work/susceptibility-bound.md#near-critical-extension) gives \(cn^{4/3}\leq\chi_n(\beta)\leq Cn^2\) uniformly for \(\beta\in[\beta_c/2,\beta_c)\) and \(n\leq L(\beta)\), where \(L\) is the source's sharp length with threshold \(1/2\). Hence \(L(\beta)\leq C\chi(\beta)^{3/4}\). This extension uses no critical power-law assumption; \(\chi_n(\beta)\) remains a truncation of the infinite-volume covariance. The new strict critical growth is not claimed uniformly in this near-critical window.

For a fixed nonzero compact smooth nonnegative shape \(f\), the local observable \(S_N=\sum_x f(x/N)\sigma_x\) in the infinite free state has an entire moment-generating function with imaginary zeros. The [Lee–Yang argument](../work/lee-yang-route.md#unconditional-gap-closing) gives an unconditional bound \(\rho_N\le C N^{-4/3}\) on its first positive zero distance. The variance-normalized distance \(R_N=\rho_N\sqrt{\operatorname{Var}S_N}\) is only bounded here by \(CN^{5/6}\). Keeping \(R_N\) bounded would be equivalent to a uniform fourth-cumulant gap; critical pinching of unnormalized zeros alone is insufficient.

## Normalization reduction

The reviewed [normalization-flow theorem](../work/normalization-flow.md) gives a concrete sufficient target: convergence of the variance-normalized laws along both \(a=2^{-n}\) and \(a=3^{-n}\) implies full convergence as \(a\downarrow0\). The two limiting laws need not be assumed equal. The exact normalized dilation action and density of the two logarithmic scales force them to agree.

Even just two scalar variance limits, at dilations two and three of the normalization test, force regular variation

\[
b(a)=a^\kappa\ell(1/a),\qquad
\frac94\leq\kappa\leq\frac52,
\]

with \(\ell\) slowly varying. Covariance uniqueness additionally forces existence of the logarithmic lattice exponent. None of these hypotheses has yet been proved for the exact model. Even if the full normalized law exists, the target still requires \(\ell(L)\) to tend to a positive finite constant. Convergence of a series of logarithmic scale-ratio errors is an explicit sufficient and, under the derived regular variation, necessary amplitude criterion.

The [scale-drift calculation](../work/scale-drift.md) identifies a differentiable lattice observable: with \(t=\log(1/a)\), \(A\psi=-x\cdot\nabla\psi\), and normalized covariance \(Q_t\), set \(k(t)=Q_t(\psi,A\psi)\). Regular variation is equivalent to \(k(t)\to\kappa\); a positive finite amplitude requires convergence of \(\int^\infty(k(t)-\kappa)\,dt\). Integrability of a signed characteristic-functional drift would also prove full law convergence. These critical estimates remain unproved. Exact finite Ising examples show that ferromagnetic inequalities alone do not give universal monotonicity of geometric variance ratios, the drift, or the Binder ratio.

The stronger [binary normalization benchmark](../work/normalization-cycle-obstruction.md) gives fixed stationary sign fields of positive lattice Green mixtures. They retain GKS, every even pairing upper bound, coordinate and diagonal mirror positivity, MMS, axial positive spectrum, infrared bounds, bubble divergence, and the original unsimplified reflected lower inequality. One field has a periodic normalized scaling orbit with uniform gaps from both Gaussian endpoint susceptibility ratios and a nonconvergent drift. Another has a unique normalized Riesz law but needs a \((\log N)^{-1/2}\) correction, with no constant-times-power nonzero limit. An inverse-\(M\)-matrix interpolation proves the sign pairing bound; a summable Hermite remainder transfers the complete Gaussian law and moment limits. These fields have no established scalar nearest-neighbor DLR specification, binary GHS, or Lee–Yang property. A finite sign-Gaussian example explicitly fails GHS. Thus recurrence and amplitude convergence require additional exact-model information beyond the retained class.

The [source-weight Lee–Yang theorem](../work/source-weight-zero-comparison.md) supplies a positive exact-model comparison. For nonzero finitely supported nonnegative weights \(0\le w\le v\) in the same critical free state, every ordered unnormalized zero satisfies \(\rho_j(v)\le\rho_j(w)\). If \(V_w=\mathbb E(\sum w_x\sigma_x)^2\) and each scalar observable is normalized by its own variance, then, for all complex \(z\),

\[
|\widehat M_v(z)-\widehat M_w(z)|
\le e^{|z|^2/2}\min(|z|^2,|z|^4/2)\left(1-\frac{V_w}{V_v}\right).
\]

Every fixed scalar moment and even cumulant has a corresponding linear bound. Strict finite-graph Lee–Yang nonvanishing gives same-sign zero gradients; free-box exhaustion preserves weak zero ordering. The finite-graph velocity decomposition writes covariance weights as a positive average of zero-response weights, but the normalized zero masses have centered velocities of uncontrolled sign. Geometric nesting therefore gives local continuity without the required integrable drift. No arbitrary signed-vector comparison, regular variation, or constant amplitude follows.

The [local Lee–Yang response theorem](../work/local-lee-yang-response.md) strengthens the infinite-state zero statement. For the real characteristic function \(F(\theta)\), every nearest-neighbor edge obeys an all-phase quantitative Rayleigh inequality. Erasing phases along a finite walk visiting their support gives \(F^2+F_x^2\ge(\tanh\beta_c)^{2m}\), uniformly in the enclosing volume, with \(m\) the chosen walk length. Consequently every finite-support real zero in the critical free state has nonzero site derivatives of one sign. Every nonzero nonnegative source has simple, uniformly separated variance-normalized zeros on a fixed support, and increasing at least one source weight strictly decreases every raw positive zero. The variance barycenter and centered zero-velocity formulas hold directly in the infinite state, including smooth source entry. The constants deteriorate with growing support and do not control the total centered velocity over unbounded geometric scales.

The [near-critical comparison](../work/near-critical-normalization.md) gives an unconditional FK coloring coupling: for ordered ferromagnetic couplings, the mean squared difference of a nonnegative smeared spin sum equals its variance deficit; a common nonnegative envelope controls signed tests too. Thus a small normalized thermal covariance deficit transfers the full law and its moments. Assuming \(G_c(x)\le C(1+|x|)^{-p}\), \(1<p\le3/2\), the bubble bound supplies an explicit uniform thermal modulus and a quantitative approximation of the critical field by a nearby subcritical field. The available sufficient approximation window does not overlap the window where the sharp-length upper bound certifies a negligible correlation length. No critical scale-to-scale Cauchy estimate follows.

The [first-zero covariance cone](../work/first-zero-covariance-cone.md), initially proved on trees, now holds on [every finite cactus graph](../work/cactus-zero-response.md): at the first positive zero for a nonnegative source, \((G^{-1}b)_x\ge b_x\sin^2(\rho_1w_x)\ge0\). The extension allows arbitrary positive couplings and cycles of arbitrary length. It uses an imaginary-field endpoint inequality on an open path, a proved closing-edge comparison, and one-vertex gluing. Overlapping cycles in lattice boxes are not covered. On a general graph, the cone property for every source supported on at most three sites is equivalent to \(-G^{-1}U_4(\mathord\cdot,a,b,c)\ge0\), which is unproved there. The cone expresses the first zero's spatial velocity as a positive mixture of covariance profiles, but gives no small scale drift by itself. A three-vertex chain violates it at a later zero, so this argument cannot be summed over all zeros. Neither the general lattice cone nor the required integrable normalization drift is established.

The [exact cube certificate](../work/cube-zero-response.md) covers one finite graph with overlapping cycles: the uniformly coupled free cube \(\{0,1\}^3\). For every positive coupling, \(G^{-1}\) has strictly negative off-diagonal entries, and \(-G^{-1}U_4(\mathord\cdot,a,b,c)\) is strictly positive for every distinct triple. An exact general three-source identity gives the quantitative cone for every source on at most three cube sites, with equality for at most two sites. The [integer checker](../work/cube-zero-response-check.py) verifies all 256 spin configurations, the inverse identity, 448 strict source rows, and 512 repeated-label rows over the entire coupling interval. This is the free eight-site model, not the corresponding infinite-state marginal. No arbitrary-support cube result, larger-box extension, or macroscopic drift bound follows.

## Conditional reduction

* [Symmetry reduction](../work/symmetry-reduction.md): full convergence with the prescribed pure power already implies dilation covariance, continuous translation invariance, and uniqueness of a successful exponent and positive normalization. The requested separated two-point function then determines the entire covariance; no two-point contact term can survive its homogeneity.
* [Compactness route](../work/compactness-route.md): a global two-point power upper bound and convergence of the separated correlation hierarchy suffice for full law and moment convergence. Pairing bounds control all collision regions. For a nonzero full pure-power law limit in the target interval, the forced Riesz covariance and association give polynomial clustering, and the endpoint-cluster induction gives full Euclidean invariance. Special conformal identities and a non-Gaussian witness still need proof.
* [Non-Gaussian route](../work/non-gaussian-route.md): for a nonnegative test, the smeared fourth cumulant equals minus twice the squared variance times an averaged sourced-current connection probability. A positive limiting connection probability, with nonzero limiting variance, gives a non-Gaussian witness. Special Ising comparison inequalities make fourth-cumulant detection complete for these moment limits, although it is not complete for arbitrary probability laws.
* [Conformal bridge](../work/conformal-bridge.md): smooth scalar special-conformal Ward identities, together with similarity covariance, imply the full finite Möbius rule on exactly the specified domain. The proof accounts for intermediate poles by choosing paths avoiding a finite set. Establishing those Ward identities for the lattice limit remains open here.
* [Lattice Ward route](../work/lattice-ward-route.md): an exact signed spin-flip identity constructs a local score for rotations and special conformal transformations. Its discretization and product errors vanish for the target exponent range. Vanishing of the score's expectations against the specified smeared products would give the required Ward identities. The rotational inserted cancellation now follows under full nonzero pure-power covariance convergence; the special-conformal cancellation remains an explicit unproved estimate.
* [Correlation measure](../work/correlation-measure.md): once the full covariance is the Riesz kernel, every even limiting moment has a nonnegative density bounded by its Wick sum, with quantitative collision control. The [new contact decomposition](../work/contact-moment-decomposition.md) identifies all collision terms for arbitrary tangents and proves that connected cumulants of order at least four remain contact-free. The separated non-Gaussian witness therefore no longer requires contact exclusion.
* [Projected Ward score](../work/projected-ward-score.md): observing finitely many smears with fixed positive Gaussian noise removes the raw microscopic divergence under the existing moment bounds. The new rotational corollary combines its strong norm limit with the all-order rotation theorem: under full nonzero pure-power covariance convergence, \(q_a/\sqrt{p_a}\to0\) strongly in \(L^2\), and the projected rotational norm \(\mathcal I_{a,\eta}\to0\), along the full family. The finite compact probe list and \(\eta>0\) stay fixed, and the cutoff equals the rotation generator near those supports. No unique limiting law or observation density is needed. The raw-score norm and the special-conformal projected score remain outside this conclusion.
* [OS regularity reduction](../work/os-regularity-reduction.md): the earlier conditional proof remains a checked route through full Euclidean invariance. The stronger finite-mirror theorem above proves separated analyticity before rotations; the distinct lattice hierarchy argument also proves locally uniform microscopic correlation convergence along every field-convergent sequence. Rotational Ward identities can still be integrated distributionally, and special-conformal identities can then be read pointwise on separated configurations.
* [Boundary Markov route](../work/markov-non-gaussian-route.md): the Riesz covariance asymptotic justifies surface-trace moment convergence. A uniform approximation of microscopic conditional means by polynomials of smooth boundary traces would exclude Gaussian candidates with \(\Delta>1/2\): their two sides retain strictly positive conditional covariance after conditioning on that trace. The approximation estimate remains unproved, and finite-spin counterexamples show why conditional independence cannot be passed using moment convergence alone.
* [Boundary response bound](../work/boundary-regression-bound.md): in the exact nearest-neighbor geometry, Taylor expansion bounds the nonlinear conditional regression by fourth cumulants in half-boxes with random-sign boundary fields. These conditional quantities remain uncontrolled. A separate exact current inequality shows that microscopic collapsed fourth cumulants retain two-point-order contributions; their disappearance does not follow from Gaussian convergence of smooth bulk averages.
* [Current deletion comparison](../work/current-boundary-comparison.md): an established current identity expresses the original four-source connection probability as the expected relative correlation loss after deleting a sourced-plus-sourceless cluster. Under the target two-point power law, its bulk mass and covariance capacity have macroscopic lower bounds with positive probability below \(\Delta=3/4\), with an endpoint logarithmic loss for capacity. A lower bound on the Ising deletion response remains missing. Covariance capacity is not automatically a free Ising deletion formula.
* [Local deletion response](../work/current-deletion-response.md): a positive star expansion and replica inequality make single-vertex correlation loss comparable in both directions to a sum of local pair covariances in the punctured graph. Telescoping treats a finite deletion set. Independently sprinkling removed FK edges gives a positive lower bridge event, and a parity subset of the current cluster permits independent star attempts. These are exact Ising statements, but the needed macroscopic estimate in the free punctured-domain law is still absent. Local degree and a connected deletion complement alone do not supply a Gaussian-product lower bound.
* [Sparse deletion](../work/sparse-deletion.md): a single-hole deficit is comparable to the sum of actual incident-bond responses in the full domain. Independent thinning and the current Hessian bound give a quadratic lower bound on the original four-source connection probability in terms of the normalized sum of these deficits. Thinning can preserve macroscopic covariance capacity and ordinary source-to-neighbor correlations even conditional on a retained hole. The required positive normalized response, or the distinct-cluster FK bridge probability, remains unproved.
* [Rotation response](../work/rotation-response-route.md): positive spectral convexity upgrades an isotropic covariance limit to strong convergence of discrete derivatives away from coincidence. Such isotropy is automatic for a nonzero full pure-power covariance limit in the target interval. An exact fourth-cumulant identity removes the covariance contribution and isolates a weighted angular derivative of the current connection probability. The subsequent point insertion theorem and compactness now prove this signed cancellation from full pure-power covariance convergence, without a unique field-law limit. Without that covariance hypothesis, the derivative argument still applies to the constructed covariance-profile subsequences, but the new rotation theorem need not apply.
* [Thermal response](../work/thermal-response-route.md): a finite-free weighted current inequality bounds the squared response of a spin variance to local energy by its fourth-cumulant defect. Its repaired proof uses an exact current-component Hessian bound and no cumulant monotonicity. Under the candidate two-point power law with \(1<p=2\Delta<3/2\), the estimate survives macroscopic normalization and excludes a nonzero Gaussian Wick-square energy identification under a Gaussian spin limit. The endpoint has a logarithmic loss. The new comparison below transfers a vanishing defect on bounded thermal windows; no positive response lower bound is proved.
* [Current Hölder transfer](../work/current-holder-transfer.md): exact cancellation in the positive source-current sum bounds a weakened fourth defect by a power of the original defect times a partition-curvature factor. Under \(G_c(x)\le C(1+|x|)^{-p}\), \(1\le p\le3/2\), a hypothetical critical Gaussian field limit transfers with the same strong-\(\mathcal S'\) law and every mixed Schwartz moment when \(t_NA_p(N)\) stays bounded, where \(A_p=N^{3-p}\) below the endpoint and \(A_{3/2}=N^{3/2}\sqrt{\log(2+N)}\). For one nonnegative observable, optimization also permits \(t_NA_p=o(\sqrt{\log(1/u_N(0))})\). This uses no fourth-cumulant monotonicity and does not prove the stronger path comparison (P) or establish transfer at the currently available variance-collapse schedule.
* [Energy independence](../work/energy-independence.md): under the same power upper bound, any hypothetical Gaussian spin-field limit is independent of the entire vector of centered directional bond-energy fields in every joint subsequential limit, when those energy sums are divided by \(A_p(N)\). The joint family is tight. Positive local weakening, uniform exponential integrability, and uniqueness of a bilateral Laplace transform prove independence, beyond vanishing covariance with a squared spin smear. No nonzero energy limit, energy variance convergence, or measurability with respect to the limiting spin field is established. For \(1<p<3/2\), the earlier bond isotropization identifies the three energy components; the endpoint is kept separate.
* [Adaptive thermal stability](../work/thermal-stability.md): clipped edge-dependent dilution gives the unconditional finite-graph bound \(R^2\le U(\lambda\sum_e q_e+4Q)\), with no lower bound on a spin profile. Under only a critical two-point upper bound, its integral form forces a quantitative fourth defect somewhere along a locally weakened thermal path. A bound on the critical defect itself requires the explicit additional path comparison (P). With that comparison, the endpoint rate improves to \((\log N)^{-3}(\log\log N)^{-3}\); it still tends to zero.
* [Reflection rigidity](../work/mirror-radiality.md): the full continuous-density theorem now extends the earlier [planar and polynomial argument](../work/reflection-rigidity.md). Cubic symmetry, all inherited mirrors, and the stated global spectral power bound force two-point radiality even without homogeneity. The independently proved density lemmas make the homogeneous theorem applicable to the Ising covariance limit described above. Higher correlation functions remain outside this argument.
* [Local composite mirror](../work/higher-mirror-route.md): a reflection-odd covariance represented by a function bounded by \(C|x|^{-P}\), \(P<3\), must vanish. Applied to the centered directional bond fields under \(G(x)\le C(1+|x|)^{-p}\), \(1<p<3/2\), this proves that differences of their \(a^{3-p}\)-normalized Schwartz averages tend to zero in \(L^2\). It assumes no nonzero energy-field limit. A finite one-dimensional Ising example shows exactly why fixed-size pair observables do not inherit the required full-halfspace positivity; that shrinking-pair argument alone gives no separated four-point rotation theorem.
* [Magnetic-response route](../work/lee-yang-route.md#point-to-set-input-sufficient-to-close-this-route): at a candidate covariance exponent, an upper bound \(b(R)\le CR^{-\Delta}\) for center magnetization with a distant plus boundary would imply \(m_c(h)\le Ch^{\Delta/(3-\Delta)}\), a subquadratic limiting log mgf, and non-Gaussianity. The covariance gives lower response information, which has the opposite direction. The required boundary upper bound is not established.

The [conditional boundary estimate](../work/boundary-magnetization-bound.md) now gives a weaker upper bound from the assumed critical covariance upper power itself. For \(9/14<\Delta<3/4\),

\[
b(R)\le C R^{-(14\Delta-9)/(5-4\Delta)},
\]

while at \(\Delta=3/4\), \(b(R)\le CR^{-3/4}(\log R)^2\). The proof combines real-space bubble interpolation, a susceptibility differential inequality, the near-critical reflected-current estimate, and a finite-size boundary induction. This is conditional on the unproved covariance power bound. Below the endpoint its boundary exponent is smaller than \(\Delta\); at the endpoint the logarithmic factor remains. Under two-sided covariance scaling, the associated Lee–Yang estimate gives \(R_N\le C(\log N)^{3/2}\) and \(-\kappa_4(X_N)\ge c(\log N)^{-6}\) at \(\Delta=3/4\), where \(X_N=S_N/\sqrt{\operatorname{Var}S_N}\). These estimates still allow a Gaussian limit.

The [conditional magnetic mass bound](../work/magnetic-mass-bound.md) refines the archived backbone mechanism in dimension three under \(G_c(x)\le C(1+|x|)^{-p}\). Write \(Q(h)=m_c(h)/h\). It gives \(\tau_h(x)\le C(1+|x|)^{-p}e^{-c|x|/\ell(h)}\), with \(\ell(h)=Q(h)\) throughout \(1<p\le3/2\). Below the endpoint, one can additionally use

\[
\ell(h)=Q(h)^{1/D(p)},\qquad
D(p)=\frac{2p}{5-2p}-(3-2p)>0.
\]

This improves the general bound when \(p>(5-\sqrt5)/2\). The proof retains subcritical correlations in the local Simon–Lieb term and integrates the actual cooling-depth derivative, avoiding a logarithmic loss below the endpoint. At \(p=3/2\), \(\ell(h)\le C[Q(h)\log(e+Q(h))]^{2/3}\). This is a conditional upper bound, not a matching mass exponent, and it does not improve the established boundary magnetization exponent.

## Failed shortcut

The [formulation audit](../work/formulation-audit.md) found no contradiction in the Möbius domains or Schwartz formulation. It constructs Gaussian comparison fields satisfying the normalized continuum covariance, conformal rule, reflection positivity, regularity, and clustering for every requested exponent. These fields show why those continuum properties alone do not force non-Gaussianity; they are neither Ising limits nor counterexamples to the target.

The random-current route also identifies a direction error to avoid: intersection estimates after adding sourceless currents can give an upper bound on the connection event that detects the fourth cumulant. A lower bound on that enlarged event does not supply the needed lower bound on the original one. Marginal Gaussianity theorems for long-range models do not eliminate the endpoint \(\Delta_\sigma=3/4\) for nearest-neighbor coupling.

The [normalization countercheck](../work/normalization-countercheck.md) constructs positive-mass Gaussian lattice comparison fields. One has a unique conformal variance-normalized limit but requires a logarithmic normalization; another has a circle of distinct normalized limits. They preserve the stated positivity, association, moment, and open-half reflection properties, but are not Ising spin systems. Thus the existing broad structural estimates alone do not settle either uniqueness or the constant amplitude.

The [second current audit](../work/current-lower-bound.md) gives exact finite-path counterexamples to a general lower transfer from conditioned FK intersection to current connection. It also derives the identity \(\kappa_4=3\operatorname{Var}(M_2)-2\mathbb E M_4\) for rescaled FK cluster masses: large clusters can be canceled by conditional-variance fluctuations. Mandatory FK separator intersections and a strict mass-fluctuation deficit are valid sufficient routes, but their required bounds on the critical lattice remain unproved.

The [original-current IIC analysis](../work/iic-thermal-response.md) identifies an exact Poisson marginal on an edge incident to the IIC root and the avoidance factor \(\theta_L=e^{-2L}\theta_0\) when only that edge's coupling varies. Local mixing gives a macroscopic response upper bound in terms of \(\theta\), not a lower bound. The available localization argument leaves a volume sum growing as \(N^{3-2p}\), or logarithmically at \(p=3/2\); its surface error terms do decay. Neither divergence of that upper majorant nor the local edge factor determines whether \(\theta>0\) or whether distant reconnections vanish.

The [original-current mass comparison](../work/original-iic-mass.md) separately proves, under the same two-sided power law, \(\limsup_R M(R)/R^p>0\) for \(1<p<3/2\), with denominator \(R^{3/2}/\log R\) at the endpoint. Here \(M\) is the expected mass of the original IIC root component. Its comparison with augmented occupation is compatible with a square-summable original occupation profile, so it does not settle intersection. An exact Palm identity identifies adjacent-root avoidance with a specified infinite pivotal-edge event in a common-root union of two original IICs; its positivity remains unresolved.

The [original-IIC end dichotomy](../work/iic-end-dichotomy.md), under \(G(x)\asymp(1+|x|)^{-p}\), \(1<p\le3/2\), sharpens that last statement. Each original IIC has a unique one-ended infinite component. Every pair has a deterministic total end count \(k\in\{1,2\}\), the same for all root pairs. If \(k=1\), every root pair connects almost surely. If \(k=2\), the common-root union has a unique two-ended infinite component and adjacent-root avoidance is positive. Both directions are proved, but the three-dimensional alternative remains unknown. The recent [Hansen–Klausen theorem](https://arxiv.org/abs/2607.07616v1), [archived with checksums](../input/arxiv/2607.07616v1/metadata.json), concerns ordinary sourceless double currents; its even-subgraph parity step does not transfer to this sourced IIC pair.

The [support mass-transport theorem](../work/iic-mass-transport.md) gives exact additional structure under that same power hypothesis. In the two-end case, removing the doubly infinite separating-bridge chain leaves finite blocks \(S\). With \(K=\beta_c\), root bridge density \(b=6\sinh(2K)\theta\), and endpoint-weighted law \(\nu\), it proves \(\mathbb E_\nu|S|=2/b\) and \(\mathbb E[|C_n\cap C_m|/|S|]\le2\cosh K-1\). These weighted moments do not bound the ordinary root block mean. Before criticality, sampling partners with law \(G_\beta/\chi_\beta\) gives the exact identity \(-d\chi_\beta^{-1}/d\beta=b_\beta/\sinh(2\beta)\), where \(b_\beta\) is the root density of bridges separating the two marks. Local IIC convergence does not prove \(b_\beta\to b\), because remote cycle closures can remove bridges. The spin bubble is encoded by the distinct rare sector where the two partner marks coincide; no estimate of that sector from positive bridge density is proved.

The [IIC occupation and motion theorem](../work/iic-bridge-growth.md) adds \(\gamma(z)\ge G(z)\) for occupation of the infinite root component of the common-root two-current union, under the same two-sided power hypothesis. Two independent such unions consequently have divergent intersection expectation, but they involve four currents and need not intersect infinitely almost surely. In the two-end alternative, the oriented bridge Palm shift is ergodic, its mean block volume is \(2/b\), and its velocity is zero. Each original backbone is subballistic, each original root component has \(|C_n\cap\Lambda_R|/R\to\infty\) almost surely, and the support and current-count networks are recurrent. These facts do not give a displacement rate, a second block-volume moment, or original-current coalescence. An invariant spanning double ray in the nearest-neighbor cubic lattice confirms that zero velocity alone does not exclude two ends.

The [joint occupation countermodel](../work/joint-occupation-countermodel.md) preserves the full retained inequality involving \(\alpha(u)-P(u,z\in C)\), with the actual joint law of a connected, one-ended, cubically symmetric random vertex set and a radial power-asymptotic comparison kernel. It has square-summable occupation at every candidate \(1<p\le3/2\), even with any preassigned \(K>1/6\), hence with the critical Ising coupling. It is not an Ising current and lacks its Palm structure and Panis mixing. Thus the joint inequality and these geometric conditions alone do not close the occupation-bubble argument.

The [thermal tilt budget audit](../work/current-tilt-budget.md) proves a separate obstruction to extending the Hölder route. Finite sequential or deterministic adaptive compositions using the same event and source mass cannot improve the optimized direct Hölder bound. Its exact entropy cost is at least \(cN^3t_N^2\), whereas the available critical defect logarithm is at most \(O(\log N)\) by the diagonal fourth cumulant. At the known uniform variance-collapse schedules, the cost dominates, and every such Hölder certificate is the trivial event-probability bound. This is a limitation of that specified certificate, not a lower bound on the actual weakened defect or an impossibility theorem for all thermal comparisons.

The [parity refinement](../work/parity-holder-transfer.md) integrates out current magnitudes and gives a stronger exact comparison using edge parities and independent support noise. A source-safe two-plaquette calculation still forces an extensive cycle variance. Even after retaining only union support and total parity, the likelihood retains a cost at least \(cN^3t_N^2\), so these specified Hölder certificates also become trivial at the known collapse schedules. This lower bound is not passed through a projection to support alone or to the connection event. A finite Ising articulation example has unchanged event probability while its parity entropy cost grows; further event-dependent control remains open.

The [stopped-exploration likelihood](../work/current-exploration-likelihood.md) now identifies the omitted factors exactly: unvisited edges contribute residual source partition functions. In finite free graphs, exploring the entire connected component on the fourth-defect event removes those residual sources, giving an exact defect-ratio likelihood and a score involving domain response minus current occupation. The resulting upper bound requires a connection-conditioned exponential moment of a covariance potential. A four-cycle shows that a changed but unqueried edge can change the event probability; a nearest-neighbor comb shows that whole-component records can retain extensive irrelevant entropy. Its tree-only visitation appendix is now strengthened by the separate [all-graph visitation identity](../work/current-visitation-identity.md). For a nonnegative spin sum \(M\), write \(F_v=\mathbb E[M\sigma_v]\), \(D_v=-\kappa_4(M,M,M,\sigma_v)\), and let \(\mu_v\) be the unnormalized fourth-defect current mass visiting \(v\). Removing the root component of two sourceless currents leaves a random-domain variance \(\chi_R\), and the exact finite-graph identity is

\[
\mu_v=2F_vD_v-3F_v^4-3\operatorname{Var}_0(\chi_R).
\]

It gives \(E_{Q^{\mathcal E}}\sum_{v:f_v>0}(f_v/F_v)\mathbf1_{\{v\in C\}}\le4\), and the stronger rarity bound \(p_{\mathcal E}\ge3\chi/[4(\sum f)^2]\ge3/(4m)\), where \(\chi=\mathbb E M^2\) and \(m\) is the number of positive test weights. Under broad-smear power scaling this lower bound is still only \(cN^{-p}\). The first-moment bound controls mass where the test is positive; excursions and the conditional exponential moment remain uncontrolled. The infinite-volume statements use uniform finite-box bounds and limsups, without asserting convergence of global component records.

The [occupation and restart audit](../work/current-occupation-restart.md) adds uniform sourceless bounds \(E_0S_r\le1\), \(E_0S_r^2\le2\), using the Perron-normalized covariance matrix and the double-visit inequality. A single count record on a long nearest-neighbor cycle nevertheless forces arbitrarily large remaining normalized occupation; a restart estimate cannot be uniform over all residual source records. In the exact critical \(\mathbb Z^3\) model, the test \(f=\delta_0\) has normalized occupation identically one, while the positive exploration-potential exponential diverges with the critical bubble at fixed weakening. Its actual defect ratio is always one, and the positive domain term and negative count term cancel in expectation. This preserves the need for spatial excursion control or signed cancellation; it does not refute a broad-smear estimate at shrinking weakening.

The [boundary regression obstruction](../work/boundary-regression-obstruction.md) gives an exact nearest-neighbor finite-cell comparison: its nonlinear boundary error stays positive under independent aggregation while every fixed macroscopic fourth cumulant vanishes. All linear boundary species are sampled uniformly; the uniform side average has zero covariance with every nonzero boundary Fourier mode. A local cubic boundary observable carries the information omitted by the Gaussian linear trace. The construction differs from the critical full lattice and its Riesz covariance, so it excludes a generic inference rather than the target itself. The accompanying rational check verifies the cell constants exactly.

The [Ward-score obstruction](../work/lattice-ward-route.md#autocorrelation-obstruction) excludes a proposed heat-bath norm estimate: for every nonzero compactly supported smooth vector field and fixed \(\beta>0\), the raw score has integrated autocorrelation \(\Theta(a^{-5})\), uniformly over sufficiently large free boxes. A six-spin coefficient and conditional variance over separated blocks give the lower bound; the exact signed-generator identity gives the matching upper bound. Each local score summand has zero correlation with spin products avoiding its central site; smearing still sums contact terms. The inserted cancellation needed for conformal symmetry is still possible; a global norm bound on this raw score cannot establish it.

The [local composite calculation](../work/composite-response.md) gives another exact-model limitation. The single-site DLR residual has zero leading spin projection but a strictly positive finite-range covariance mass. Its smeared variance is of order \(a^{3-p}\), so multiplication by \(a^{-2}\) makes its variance diverge. The subsequent [innovation central limit theorem](../work/innovation-white-noise.md) proves that the same amplification is not tight, while the natural innovation white noise is independent of every normalized spin tangent. Separately, all normalized thermal-response contributions within a shrinking physical distance of either external spin vanish. Fixed local amplitude derivatives therefore do not provide a positive macroscopic thermal response.

Published scale-to-conformal arguments require additional control of renormalized local composite operators. The [source audit](../work/conformal-bridge.md) identifies the explicit matching assumption; convergence of fixed smeared magnetization moments does not prove it. The [rigorous frontier](../work/rigorous-frontier.md) records applicable newer lattice results and distinguishes them from numerical, bootstrap, or different-model results.

**Kelvin-law dichotomy and entropy criterion.** For an existing Euclidean-invariant Ising field whose full law is exactly scale covariant and whose covariance is the target Riesz kernel, the [Kelvin theorem](../work/kelvin-law-dichotomy.md) makes its punctured law and its Kelvin transform either equal or mutually singular. The [recursive annular improvement](../work/kelvin-entropy-amplification.md) shows that unequal laws have one fixed real punctured test, with fixed positive Gaussian observation noise and \(n\) dyadic scales, whose relative entropy in either direction is at least \(cn/\log(n+1)-C\). Association controls recursive block splits while a linear number of observations is retained, giving testing errors \(Ce^{-cn/\log(n+1)}\). Hence an \(o(n/\log n)\) entropy bound for every fixed test would prove inversion, and therefore the full finite Möbius statement. The automatic noise-based upper bound remains \(O(n)\); a rate-free sublinear estimate would not yet suffice. Full law scaling is essential; covariance scaling alone does not establish this hypothesis for a nonunique tangent. Linear spherical kernel positivity also does not supply polynomial spherical positivity, whose reality requirement already contains inversion moment identities.

The [radial reversal formulation](../work/kelvin-reversal-route.md) constructs sphere traces in \(L^2\) and all fixed moments for \(\Delta<1\). Their weighted process in logarithmic radius determines the punctured field, and Kelvin inversion is exactly its time reversal. Thick annular probes instead require simultaneous Kelvin transformation of the probe. A stationary scalar process matches the normalized spherical-average covariance at every sampled radial time, retains association, spin flip, upper pairing, and reflection-positive covariance, yet its Gaussian-smoothed reversal entropy is between \(cn-C\) and \(Cn\). No full angular Euclidean-field realization is supplied, and polynomial radial reflection positivity fails. The entropy route therefore needs additional higher-order angular or Euclidean input; the trace construction itself gives no improved upper bound.

The [angular Ward reduction](../work/angular-conformal-ward.md), under the same full-scale and Euclidean hypotheses, conjugates translations into special conformal generators by radial reversal. On a nondegenerate four-point tetrahedron with squared edge lengths \(s_{ij}\), let \(L_i=\sum_{j\ne i}s_{ij}\partial_{s_{ij}}\). Special conformal covariance is exactly \((L_i+\Delta)S_4=0\) for every vertex; scale covariance gives only their sum, leaving three independent equations. Equivalently, the normalized sourced-current probability must satisfy \(L_ip=0\) for all four vertices and locally depend only on cross ratios. A geometric cutoff proves that separated Ward cancellation extends distributionally across collisions, without assuming integrability of derivatives. Real special-conformal orbit correlations are Wick bounded, but the available bounds give no harmonic or entire-function argument forcing constancy.

The [hyperbolic-lift audit](../work/hyperbolic-lift-obstruction.md) constructs the canonical positive fractional-Poisson smearing of the boundary field. Its covariance is invariant under hyperbolic isometries, yet an explicit reflected linear square is negative even when the boundary field is Gaussian and conformal. Smoothness at a bulk point and the Laplacian eigenvalue produce this failure of reflection positivity. The full lifted law is invariant exactly when the boundary law is Möbius covariant, so the lift does not remove the missing symmetry estimate. This excludes this deterministic construction as the proposed positive bulk route, not every possible bulk realization.

The [conformal response theorem](../work/conformal-response-bound.md) obtains quantitative information from this lift under the same exact full-scale and Euclidean Riesz-law hypotheses. Its normalized bulk fourth defect is a positive kernel average of the boundary current probability and obeys an exact drift elliptic equation. One fixed bulk fourth-defect value \(\delta\) controls the boundary Ward defect at every fixed even order on every separated compact set:

\[
\frac{|K S_n|}{G_n}\le C_{K,n}\,\delta\log^{13}(e/\delta).
\]

Here \(G_n\) is the Wick upper bound; odd moments and their Ward defects vanish. Local analytic interpolation transfers the bulk average to four-point values and derivatives in twelve real dimensions, and the Ising higher-defect bound extends the same logarithmic exponent to every fixed order. Constants are not uniform in order, collision distance, or bulk height. Positive \(\delta\) gives response control, not Ward cancellation; no new Kelvin entropy upper bound follows.

Two further audited obstructions have precise auxiliary scope. The [joined-boundary example](../work/joined-boundary-obstruction.md) preserves association, spin-flip symmetry, and Gaussian convergence of every moment, yet separate conditional concentration fails after joining two observation groups. Its statistic is nonlinear and violates finite-scale Ising fourth-moment domination, so it does not refute an exact-model boundary theorem. The [construction handoff audit](../work/handoff-construction-audit.md) rules out homogeneous derivative-free local Wick series over countably many independent positive-dimension Gaussian sectors as non-Gaussian Ising candidates. It also proves quantitative fourth-moment Gaussian stability for the stated weighted-OU class and obstructions to independent multiplicative Yukawa regularization. These restrictions neither provide a representation of the Ising limit nor select its non-Gaussian alternative.

## Open question at pause

The questions below record the unresolved work at Owner's requested pause. No further research is active.

The most useful next construction step is control of normalization across scale ratios and convergence on two geometric mesh sequences. The single-ratio criterion settles extremal Gaussian convergence, while strict upper doubling alone now gives symmetry of all tangents. Neither statement selects the required non-Gaussian profile. The binary periodic example rules out a strict dilation Lyapunov argument based solely on its retained inequalities; a useful argument must use further exact-model information. Source-weight zero ordering now supplies such an Ising-specific comparison, but its normalized velocity still needs signed cancellation or an integrable estimate. After identifying a normalized limiting shape, the logarithmic scale errors still need a convergent sum. The binary logarithmic example keeps this amplitude obligation separate even under full normalized-law convergence.

In parallel, the non-Gaussian route should seek a lower bound on the exact sourced-current connection probability, with all four endpoints at macroscopic separations. Its locally uniform continuum limit and Gaussian/non-Gaussian analytic dichotomy now apply to every tangent with nonzero \(C_0\), including mixed contacts, but positivity remains unproved. The reviewed deletion identity isolates the required response of a free Ising correlation to removing a random current cluster. Its bulk mass and covariance capacity are already controlled under the candidate power law. The missing step is an Ising-specific lower response estimate, rather than another mass second-moment bound. An \(O(n)\)-site path kept a macroscopic distance from the probed endpoints has a vanishing deletion effect in this exponent range, and a Gaussian Schur-complement substitution fails even on a finite nearest-neighbor path. The IIC support identities locate a separate missing control of remote reconnection and ordinary root-volume bias.

The boundary formulations offer two alternative targets: uniform approximation of the interior response by smooth boundary variables, or the matching upper bound on plus-boundary magnetization. The conditional upper bound above advances the second route on part of the exponent interval but does not close it. For the first, the fixed local odd projection is now justified, including the boundary cubic's nonzero coefficient. What remains is uniform control as microscopic supports and polynomial complexity grow with the boundary approximation. Zero-field bulk Wick convergence cannot replace that estimate or the random-sign conditional cumulant bound. The [one-arm source audit](../work/lee-yang-route.md#recent-source-boundary) concerns unconditional bounds and is consistent with this conditional progress.

For the Coulomb endpoint specifically, half-space prediction is saturated and the selected branch has both a sufficient full-plane trace and an identified noisy finite-probe channel. A positive eventual nonlinear regression residual after removing every microscopic linear exterior predictor would exclude it, but fixed local DLR nonlinearity vanishes at bulk normalization. The overlapping-probe modulus makes a fixed-probe fourth-defect lower bound quantitatively useful. The overlap response now identifies another target: extend the initial slope estimate to a fixed fraction of the inverse-bubble pin density, or rule out its required curvature collapse. For a possible white tangent, whole-cube-exterior conditional concentration is proved; an absolute critical flux contraction or another incompatibility with criticality is still needed. Mixed contacts now split into independent white noise and a positive regular field by the Gibbs construction. The FK shape criterion remains a distinct target for a whole-cluster realization. Non-Gaussianity may also follow from a strict gap between FK fourth mass and covariance fluctuations, or the equivalent two-color connection deficit; those gaps remain unproved.

The newest response formulas narrow these targets. The graph-general several-pin comparison with four-current intersections is false; seek the weaker averaged inverse-bubble bound, control the full even source-geometry likelihood, or prevent the soft channel's required third-derivative collapse. The full continuum noisy-product information bound is now proved, but a hypothetical Coulomb sequence must retain additional microscopic even information; finite-probe convergence cannot supply the missing information-sufficiency estimate. The source-biased and ordinary-root budgets must stay distinct. For Ginibre deletion, control the boundary enhancement relative to ordinary deletion damage. For the white endpoint, retain the pivotal event in the exact current-interface flux or lower-bound the actual conditional-response quadratic form; positive weight optimization cannot repair the existing reflection majorant. For mixed contact, show that revealing FK bonds after grid spins contributes vanishing extra variance. The first-zero cone now covers cactus graphs, but overlapping cycles, macroscopic velocity, and later zeros remain to be controlled. For conformality, the source dipole is now a true coupling response with a vanishing spectator error; its signed cancellation is still the missing estimate.

The completed twentieth pass sharpens these gaps. At every fixed sufficiently large potential cutoff, the retained latent geometry likelihood's \(L^p\) moment diverges for every \(p>1\); the needed estimate must average through the actual observation kernel. Geodesic probes on arbitrary trees now allow observations on every branch, while the general case with both probes and observations branched, and cycles joining distinct spine vertices, remain untreated. On a hypothetical white sequence, every subsequential source occupation limit is a random atom and the potential is non-tight, without a criticality contradiction. For the conformal route, growing bond weakenings and signed changes satisfying the positive-part condition are negligible across suitably weighted countable annular observations when their stated budgets vanish, but the required geometric comparison remains unidentified. The finite-cube certificate and fixed-local-vector dichotomy retain their limited scopes, and no new normalization contraction has been established.

The repaired thermal inequality makes a positive limiting response of a squared spin smear to the specified local-energy perturbation below \(\Delta=3/4\) a sufficient non-Gaussianity criterion. A Wick-square identification cannot supply this lower bound without proving its normalization and overlap. The stronger independence theorem now separates every limiting energy observable from a hypothetical Gaussian spin field. At the endpoint, a logarithmic loss must also be addressed. A comparison reaching the known variance-collapse schedule needs information beyond the optimized same-event source-mass Hölder certificate; its finite compositions are now excluded as a way to improve that certificate.

The construction route now supplies a Euclidean-invariant tangent unconditionally, and full pure-power covariance convergence still gives all-order rotational Ward cancellation. It remains necessary to identify one law and normalization across every scale and to select the non-Gaussian alternative. In particular, the quadratic upper-growth branch would give a Coulomb Gaussian tangent, not the exponent or law prescribed by the target.

The remaining symmetry target is special conformal covariance. The [imaginary-flow calculation](../work/higher-rotation-bootstrap.md#conformal-flow-limitation) shows that every distinct positive-time pair reaches a parameter where its transformed difference is outside every strict ordered round tube, regardless of the real time axis. The newer [shifted-cut calculation](../work/conformal-cut-defect.md) supplies a second obstruction already inside that tube: a reflected four-point tuple has a positive conformal discriminant, whereas every real Euclidean four-point configuration has a nonpositive one. Scalar primary weights cannot change it. These results block the specified norm-identification steps and global vector transport; they leave other analytic estimates and conformal covariance open. Special-conformal cancellation, together with similarity covariance, would permit the finite Möbius passage. The excluded raw-score norm estimate must not be reused. Assuming the candidate CFT or identifying numerical exponents does not discharge these obligations. The [research ledger](../work/research-ledger.md) tracks each original requirement and the review evidence.
