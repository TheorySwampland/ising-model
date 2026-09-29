# Critical three-dimensional Ising limit: research status

Updated 2026-09-30. The [full joint proposition](../input/problem.md) remains unresolved. No proof of its specified non-Gaussian conformal limit, and no strict negation for its exact model and existential quantifiers, has been established in this unit.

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

The [white-tangent domain theorem](../work/white-tangent-domain-transfer.md) now uses the exact local specification and the Ding–Song–Sun external-field inequality. If a normalized spin subsequence converges to white noise, restricting to a macroscopic cube and imposing free boundary conditions gives the same white noise restricted to that cube, with strong-\(\mathcal S'\) law and all moments. Fluctuations of conditional expectations of bounded observations vanish across a separated half-space. For a closed cube boundary, the note supplies an explicit response functional whose vanishing would give the analogous conditional statement; that estimate remains open. The available full-space covariance replacement gives a diverging numerical upper majorant, not a lower bound on the actual response. These conclusions do not contradict a white spin tangent.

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

where \(A_i\) is the expected squared mass of probe \(i\) on boundary-touching clusters. The last term vanishes; \(\sum_iA_i\to0\) would give nonlinear conditional independence from the whole exterior. That marked-mass estimate remains unproved. Small individual cluster masses do not control their diameters or total boundary-attached squared mass.

**Selected Coulomb stability and deletion transfer.** Under \(\limsup\log\chi_N/\log N=2\), the specific quadratic selector has sufficient ultraviolet control to make the local squared-covariance sum scale as \(\chi_N^2/N^3\). The [Coulomb constraint](../work/coulomb-thermal-constraint.md) therefore proves that an order-one variance loss under weakening in a fixed macroscopic box requires

\[
t_N\chi_N\ge c\sqrt{\log(2/u_N)}-C_\varepsilon\longrightarrow\infty,
\]

where \(u_N\) is the normalized critical fourth defect of a fixed positive probe. Every fixed \(T/\chi_N\) local weakening preserves the full Coulomb field law and all moments; a growing window is also available with stated probe quantifiers. Joint limits of centered directional energies normalized by \(\chi_N^{-1}\) are independent of the spin field. These claims use the selector's ultraviolet bound, not just Gaussian convergence on an arbitrary sequence, and do not allow the weakening box to grow after fixing its macroscopic size.

An exact finite-current identity additionally makes deletion of a sourceless root component negligible under the probability law biased by its variance loss. A cross-probe bound and a monotone FK coupling transfer the Gaussian law and conditional moments to a fresh free field on the random complement, with deleted vertices contributing zero. Finite-box exhaustion or an adequate diagonal is explicit; no limiting law of a global current component is assumed. This remains compatible with the Coulomb alternative: the needed lower bound on that deletion's macroscopic effect is not established.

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

The [near-critical comparison](../work/near-critical-normalization.md) gives an unconditional FK coloring coupling: for ordered ferromagnetic couplings, the mean squared difference of a nonnegative smeared spin sum equals its variance deficit; a common nonnegative envelope controls signed tests too. Thus a small normalized thermal covariance deficit transfers the full law and its moments. Assuming \(G_c(x)\le C(1+|x|)^{-p}\), \(1<p\le3/2\), the bubble bound supplies an explicit uniform thermal modulus and a quantitative approximation of the critical field by a nearby subcritical field. The available sufficient approximation window does not overlap the window where the sharp-length upper bound certifies a negligible correlation length. No critical scale-to-scale Cauchy estimate follows.

## Conditional reduction

* [Symmetry reduction](../work/symmetry-reduction.md): full convergence with the prescribed pure power already implies dilation covariance, continuous translation invariance, and uniqueness of a successful exponent and positive normalization. The requested separated two-point function then determines the entire covariance; no two-point contact term can survive its homogeneity.
* [Compactness route](../work/compactness-route.md): a global two-point power upper bound and convergence of the separated correlation hierarchy suffice for full law and moment convergence. Pairing bounds control all collision regions. For a nonzero full pure-power law limit in the target interval, the forced Riesz covariance and association give polynomial clustering, and the endpoint-cluster induction gives full Euclidean invariance. Special conformal identities and a non-Gaussian witness still need proof.
* [Non-Gaussian route](../work/non-gaussian-route.md): for a nonnegative test, the smeared fourth cumulant equals minus twice the squared variance times an averaged sourced-current connection probability. A positive limiting connection probability, with nonzero limiting variance, gives a non-Gaussian witness. Special Ising comparison inequalities make fourth-cumulant detection complete for these moment limits, although it is not complete for arbitrary probability laws.
* [Conformal bridge](../work/conformal-bridge.md): smooth scalar special-conformal Ward identities, together with similarity covariance, imply the full finite Möbius rule on exactly the specified domain. The proof accounts for intermediate poles by choosing paths avoiding a finite set. Establishing those Ward identities for the lattice limit remains open here.
* [Lattice Ward route](../work/lattice-ward-route.md): an exact signed spin-flip identity constructs a local score for rotations and special conformal transformations. Its discretization and product errors vanish for the target exponent range. Vanishing of the score's expectations against the specified smeared products would give the required Ward identities. The rotational inserted cancellation now follows under full nonzero pure-power covariance convergence; the special-conformal cancellation remains an explicit unproved estimate.
* [Correlation measure](../work/correlation-measure.md): once the full covariance is the Riesz kernel, every even limiting moment has a nonnegative density bounded by its Wick sum. This excludes additional contact terms at every order and gives quantitative collision control. Non-Gaussianity can then be witnessed by four nonnegative probes with pairwise disjoint supports; it cannot reside solely at coincident points.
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

**Kelvin-law dichotomy and entropy criterion.** For an existing Euclidean-invariant Ising field whose full law is exactly scale covariant and whose covariance is the target Riesz kernel, the [Kelvin theorem](../work/kelvin-law-dichotomy.md) makes its punctured law and its Kelvin transform either equal or mutually singular. Association and decay of cross-scale covariances give dilation mixing. If the laws differ, one fixed real punctured test, with fixed positive Gaussian observation noise and \(n\) dyadic scales, has relative entropy in either direction at least \(c\sqrt n-C\). Spaced observations and bounded-product association give exponentially small testing errors in \(\sqrt n\). Hence an \(o(\sqrt n)\) entropy bound for every fixed test would prove inversion, and therefore the full finite Möbius statement. The automatic noise-based upper bound remains \(O(n)\). Full law scaling is essential; covariance scaling alone does not establish this hypothesis for a nonunique tangent. Linear spherical kernel positivity also does not supply polynomial spherical positivity, whose reality requirement already contains inversion moment identities.

## Next research target

The most useful next construction step is control of normalization across scale ratios and convergence on two geometric mesh sequences. The new single-ratio criterion settles extremal Gaussian convergence, while strict two-sided doubling would give symmetry of all tangents. Neither statement selects the required non-Gaussian profile. After identifying a normalized limiting shape, the logarithmic scale errors still need a convergent sum. A logarithmic exponent alone does not establish the requested constant times a pure power.

In parallel, the non-Gaussian route should seek a lower bound on the exact sourced-current connection probability, with all four endpoints at macroscopic separations. Its locally uniform continuum limit is now identified on every nonzero contact-free tangent, but positivity remains unproved. The reviewed deletion identity isolates the required response of a free Ising correlation to removing a random current cluster. Its bulk mass and covariance capacity are already controlled under the candidate power law. The missing step is an Ising-specific lower response estimate, rather than another mass second-moment bound. An \(O(n)\)-site path kept a macroscopic distance from the probed endpoints has a vanishing deletion effect in this exponent range, and a Gaussian Schur-complement substitution fails even on a finite nearest-neighbor path. The IIC support identities locate a separate missing control of remote reconnection and ordinary root-volume bias.

The boundary formulations offer two alternative targets: uniform approximation of the interior response by smooth boundary variables, or the matching upper bound on plus-boundary magnetization. The conditional upper bound above advances the second route on part of the exponent interval but does not close it. For the first, the fixed local odd projection is now justified, including the boundary cubic's nonzero coefficient. What remains is uniform control as microscopic supports and polynomial complexity grow with the boundary approximation. Zero-field bulk Wick convergence cannot replace that estimate or the random-sign conditional cumulant bound. The [one-arm source audit](../work/lee-yang-route.md#recent-source-boundary) concerns unconditional bounds and is consistent with this conditional progress.

The repaired thermal inequality makes a positive limiting response of a squared spin smear to the specified local-energy perturbation below \(\Delta=3/4\) a sufficient non-Gaussianity criterion. A Wick-square identification cannot supply this lower bound without proving its normalization and overlap. The stronger independence theorem now separates every limiting energy observable from a hypothetical Gaussian spin field. At the endpoint, a logarithmic loss must also be addressed. A comparison reaching the known variance-collapse schedule needs information beyond the optimized same-event source-mass Hölder certificate; its finite compositions are now excluded as a way to improve that certificate.

The construction route now supplies a Euclidean-invariant tangent unconditionally, and full pure-power covariance convergence still gives all-order rotational Ward cancellation. It remains necessary to identify one law and normalization across every scale and to select the non-Gaussian alternative. In particular, the quadratic upper-growth branch would give a Coulomb Gaussian tangent, not the exponent or law prescribed by the target.

The remaining symmetry target is special conformal covariance. The [imaginary-flow calculation](../work/higher-rotation-bootstrap.md#conformal-flow-limitation) shows that every distinct positive-time pair reaches a parameter where its transformed difference is outside every strict ordered round tube, regardless of the real time axis. The newer [shifted-cut calculation](../work/conformal-cut-defect.md) supplies a second obstruction already inside that tube: a reflected four-point tuple has a positive conformal discriminant, whereas every real Euclidean four-point configuration has a nonpositive one. Scalar primary weights cannot change it. These results block the specified norm-identification steps and global vector transport; they leave other analytic estimates and conformal covariance open. Special-conformal cancellation, together with similarity covariance, would permit the finite Möbius passage. The excluded raw-score norm estimate must not be reused. Assuming the candidate CFT or identifying numerical exponents does not discharge these obligations. The [research ledger](../work/research-ledger.md) tracks each original requirement and the review evidence.
