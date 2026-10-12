# Batch 024 — a continuous intersection measure for independent source limits

**Ising 3.3.7 / scientific report / 2026-10-12 UTC.** The complete MCI024 manuscript has received one complete new noncontributor review, PASS without required changes, and actual author acceptance. This report summarizes that exact reviewed object. It is written by a mathematical contributor and supplies no additional independent vote. The original problem remains **OPEN**; administrative publication information is not asserted here.

## 1. Original target and the precise conditional advance

The unchanged [original problem](../input/problem.md) asks for the nearest-neighbor, unit-coupling, zero-field critical free Ising state on \(\mathbb Z^3\) to have constants \(c>0\), \(\Delta_\sigma\in(1/2,1)\), and a full, non-Gaussian scaling limit
\[
 \Phi_a(g)=ca^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}g(ax)\sigma_x
 \Longrightarrow\Phi\quad\hbox{in }\mathcal S'(\mathbb R^3)
\]
along every positive real \(a\downarrow0\). All finite products of real Schwartz evaluations must converge to finite limiting moments. The Schwinger functions must satisfy the scalar OS axioms, including regularity, Euclidean invariance, symmetry, reflection positivity and clustering. They must be smooth away from coincidences, have normalized two-point kernel \(|x-y|^{-2\Delta_\sigma}\), and satisfy
\[
 S_n(gx_1,\ldots,gx_n)
 =\prod_i\Omega_g(x_i)^{-\Delta_\sigma}S_n(x_1,\ldots,x_n),
 \qquad g^*\delta=\Omega_g^2\delta ,
\]
for every Möbius transformation whose chosen distinct points and their images are finite, including the special conformal cases. The exponent and fixed normalization are conclusions to be proved, not adjustable subsequential choices.

This batch does not prove that conjunction. It assumes the precise two-point hypothesis **H2**, for one fixed \(c>0\) and one fixed exponent in the narrower window
\[
 \frac12<\Delta<\frac34,\qquad
 \lim_{a\downarrow0}\mu[\Phi_a(g)\Phi_a(h)]
 =Q(g,h):=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv
 \quad(g,h\in C_c^\infty(\mathbb R^3;\mathbb R)),
\]
with \(\Phi_a(g)=ca^{3-\Delta}\sum_xg(ax)\sigma_x\), along all positive real meshes. H2 itself remains unproved for the original model. No Gaussian branch G, pointwise lattice envelope \(E_\Delta\), quantitative mixing rate or lattice-collision convergence is assumed in the new theorem.

Under H2, choose a fixed nonzero nonnegative smooth source supported a positive distance above a reflection plane. Take any respective subsequential laws of the q- and t-marked source probabilities, and **draw independently from their product law**. The complete result constructs a positive finite random measure carried by the intersection of the two continuum supports. Its mass has explicit first and second moments and is bounded below with a common positive probability. Its expected Riesz energy has the exact threshold \(3-4\Delta\); on its positive-mass event, the support intersection has Hausdorff dimension at least \(3-4\Delta\). These statements concern the specified independent continuum experiment.

## 2. The original q/t source laws and their H2-only intensities

Write \(\theta(u_1,u_2,u_3)=(-u_1,u_2,u_3)\), \(H=\{u_1>0\}\), and \(P=\{u_1=0\}\). Fix \(0\ne f\in C_c^\infty(H)\), \(f\ge0\), and put \(K=\operatorname{supp}f\), \(d_0=\operatorname{dist}(K,P)>0\), \(D_K=\operatorname{diam}K>0\), and \(w_{a,x}=ca^{3-\Delta}f(ax)\). A positive source ball shows that the finite set of positively weighted upper sites is nonempty at every sufficiently small real mesh.

The folded variables are \(q_x=(\sigma_x-\sigma_{\theta x})/2\), \(r_x=(\sigma_x+\sigma_{\theta x})/2\). The actual folded FK law \(\mathbb B\), established by FSC/FCS and used in MIO, has the canonical free q/t FK laws conditional on its actual membership set and fair component colors reconstructing the original spins. All active components are finite almost surely for that actual membership law. The t graph contains the plane once: upper-upper and upper-plane exponent couplings are \(2\beta_c\), plane-plane couplings are \(\beta_c\). This is not a homogeneous physical \(2\beta_c\) replacement or a theorem for every deterministic hidden domain.

Use minus for q and plus for t, with \(Q_a(f)=\sum_xw_{a,x}q_x\), \(R_a(f)=\sum_xw_{a,x}r_x\). If \(E_C^\pm\) is the event that \(C\) is an entire active component, set
\[
 z_{a,-}=\mu Q_a(f)^2,\quad z_{a,+}=\mu R_a(f)^2,\quad
 W_{a,C}=\sum_{x\in C}w_{a,x},\quad
 \pi_a^\pm(C)=\frac{W_{a,C}^2\mathbb B(E_C^\pm)}{z_{a,\pm}},\quad
 \nu_{a,C}^\pm=\sum_{x\in C}\frac{w_{a,x}}{W_{a,C}}\delta_{ax}.
\]
The normalizers are positive at each fixed nonempty source. Zero-weight components have zero marked probability and are never divided by zero. Fair colors identify \(z_{a,\pm}\) with the expectation of the sum of squared component source weights, proving that each \(\pi_a^\pm\) is a probability. A t component may contain plane vertices, but its mark probability is supported on the same upper compact \(K\).

These are the actual infinite-state source laws. Their prior fixed-source passage first treats finite complete-component cylinder events in outer free boxes, then passes their positive source normalizers, then uses mass one and finite-atom truncation for the countable component law. It does not pass a growing complete component through local convergence.

Two ordered marks give the exact ordinary second moment measure
\[
 M_{a,\pm}=E_{\pi_a^\pm}[\nu_a^\pm\otimes\nu_a^\pm]
 =\frac1{z_{a,\pm}}\sum_{x,y}w_{a,x}w_{a,y}
    \frac{G(x,y)\pm G(x,\theta y)}2\,\delta_{(ax,ay)}.
\]
Here \(G(x,y)=\mu(\sigma_x\sigma_y)\) is the original spin two-point function. The two mark denominators cancel \(W_{a,C}^2\); after fixing an active connected pair it belongs to exactly one complete finite component. Repeated marks are retained, with diagonal activity \([1\pm G(x,\theta x)]/2\). This is not a factorial moment, nor independence of the two physical sectors after averaging the membership set.

H2 and reflection give
\[
 z_{a,\pm}\to z_\pm=\tfrac12[Q(f,f)\pm Q(f,\theta f)]>0,\qquad
 k_\pm(u,v)=\frac{f(u)f(v)}{2z_\pm}
       [|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta}].
\]
The direct singularity is integrable; the reflected distance is at least \(2d_0\). For upper points, \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\), which pays strict positivity of the minus normalizer. Each displayed density has mass one, is extended by zero outside \(K^2\), and has an arbitrary immaterial value on the Lebesgue-null diagonal. H2 already includes the chosen \(c\); there is no extra \(c^2\) in these intensities.

The q intensity passage is credited to MSIL. MCI supplies the complete t passage from MIO's exact source law: for smooth \(\alpha,\beta\) near \(K\), H2 evaluates \(M_{a,+}(\alpha\otimes\beta)=\mu[R_a(f\alpha)R_a(f\beta)]/z_{a,+}\). A finite smooth partition of unity approximates every \(F\in C(K^2)\) uniformly by product tests. Both measures have mass one, so the approximation errors remain uniformly bounded by the sup-norm error. First pass the real-mesh limit for a fixed finite sum, then let that error tend to zero. Thus
\[
 M_{a,\pm}\Rightarrow k_\pm(u,v)\,du\,dv
 \quad\hbox{along all real meshes}.
\]
For every respective subsequential law \(\lambda^\pm\) of the random probabilities on \({\cal P}(K)\), bounded continuity of \(\xi\mapsto\int F\,d\xi^{\otimes2}\) gives the same Borel pair intensity. Its marginal is \(E\nu^\pm(du)=m_\pm(u)\,du\), where \(m_\pm(u)=\int k_\pm(u,v)\,dv\). This identifies the first two intensities, not a unique full random-measure law.

The strict window supplies \(k_\pm\in L^2(\mathbb R^6)\). Indeed \(k_-\le\|f\|_\infty^2|u-v|^{-2\Delta}/(2z_-)\) and \(k_+\le\|f\|_\infty^2|u-v|^{-2\Delta}/z_+\); the squared radial bound uses \(4\pi |K|D_K^{3-4\Delta}/(3-4\Delta)<\infty\). Row integration also makes \(m_\pm\) bounded and positive where \(f>0\). This is a continuum density estimate; no unbounded lattice collision test has been passed through H2.

## 3. The complete compact-support \(L^2\) theorem

The general theorem takes independent random probabilities \(\nu,\eta\) on one fixed compact \(K\subset\mathbb R^3\), with ordinary pair intensities \(k_\nu,k_\eta\in L^2(\mathbb R^6)\). The densities are extended by zero outside \(K^2\). Their first intensity densities \(m_\nu,m_\eta\) are in \(L^2(\mathbb R^3)\), by marginal integration and Cauchy–Schwarz over a bounded cube containing \(K\). No sample measure is assumed to have a density.

For a fixed nonnegative even \(\phi\in C_c^\infty(\mathbb R^3)\) of integral one, put \(\phi_\epsilon(u)=\epsilon^{-3}\phi(u/\epsilon)\) and
\[
 \tau_\epsilon^\phi(du)=(\phi_\epsilon*\eta)(u)\nu(du).
\]
Each is a positive finite measure, weakly continuously determined by the input pair at fixed \(\epsilon\). For any two fixed admissible kernels and continuous real \(h,g\), independence gives the exact identity
\[
 E[\tau_\epsilon^\phi(h)\tau_\delta^\psi(g)]
 =\iint h(u)g(v)k_\nu(u,v)
       [(\phi_\epsilon\otimes\psi_\delta)*k_\eta](u,v)\,du\,dv.
\]
This is obtained by expanding the two integrals and using ordinary pair moment measures; positive Tonelli and signed decomposition justify it. It is an ordinary \(L^2\) pairing, with no product-of-distributions rule.

Joint translation continuity in six-dimensional \(L^2\) makes the convolution converge strongly to \(k_\eta\) as \(\epsilon,\delta\downarrow0\), with no required relation between the parameters. The norm is at most \(\|k_\eta\|_2\). The three terms in the squared difference consequently prove testwise \(L^2\) Cauchy convergence and the uniform bound
\[
 \sup_{\epsilon>0}E[\tau_\epsilon^\phi(K)^2]
       \le\|k_\nu\|_2\|k_\eta\|_2.
\]
The pointwise bound by \(\|\phi_\epsilon\|_\infty\) alone would diverge; this separate second-moment bound pays the passage.

The proof constructs one positive random measure on a common measurable event. Choose a countable dense unit-ball family in \(C(K)\), including 1, and a deterministic decreasing \(\epsilon_n\) whose first \(n\) squared \(L^2\) errors are at most \(2^{-n}\). Tonelli and countable intersection give almost-sure convergence of every dense evaluation and bounded, convergent masses. Weak compactness of bounded positive measures on \(K\), or the equivalent positive-functional/Riesz argument, gives a unique weak limit on this event. The event has a countable Borel description in the input pair; define the limit there and the zero measure elsewhere. Its dense evaluations show measurability.

Every fixed continuous test has this same limit in \(L^2\), by uniqueness of limits in probability. The countable-evaluation weak metric then yields convergence of the entire \(\epsilon\)-family weakly in probability. Along the chosen deterministic sequence, weak convergence is almost sure on one event and hence holds for every continuous test there. The extraction may depend on the fixed pair law and mollifier; full-family almost-sure convergence is not asserted.

Cross-mollifier second moments give the same limit for each other fixed admissible kernel, and countably many prescribed kernels may share an event. There is no uncountable universal null-set removal. Evenness also gives exchange symmetry: reversing the anchoring of \(\nu,\eta\) changes a continuous test by at most its modulus of continuity at the shrinking kernel radius times the common mass, which vanishes in \(L^2\).

Writing the resulting positive finite random measure as \(\tau\), its exact Borel moments and support are
\[
 E\tau(du)=m_\nu(u)m_\eta(u)\,du,\qquad
 E[\tau\otimes\tau](du,dv)=k_\nu(u,v)k_\eta(u,v)\,du\,dv,\qquad
 \operatorname{supp}\tau\subset\operatorname{supp}\nu\cap\operatorname{supp}\eta
 \quad\hbox{almost surely}.
\]
The first moment uses marginal \(L^2\) convergence; the second uses the cross formula and testwise \(L^2\) convergence, then finite-product approximation to identify finite Borel measures. The product density is in \(L^1\). For support, each approximant is carried by \(\operatorname{supp}\nu\) within the kernel radius of \(\operatorname{supp}\eta\). On the common weak-convergence event, pass each fixed positive rational closed neighborhood and intersect the resulting restrictions. Empty restrictions yield the zero measure. The theorem allows zero mass and does not normalize \(\tau\) as a probability.

## 4. Independent Ising limits and common positive mass constants

Choose any \(\lambda^-\) and any \(\lambda^+\) from the respective subsequential source laws, even if obtained along different real mesh sequences. Work explicitly on \(({\cal P}(K)^2,\lambda^-\otimes\lambda^+)\), with coordinate draws \(\nu^-,\nu^+\). H2 gives the same deterministic \(k_\pm,m_\pm\) for every such choice, and \(4\Delta<3\) verifies the general theorem's \(L^2\) hypotheses.

Its random measure has second density
\[
 b(u,v)=k_-(u,v)k_+(u,v)
 =\frac{f(u)^2f(v)^2}{4z_-z_+}
       [|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}].
\]
The expression is a nonnegative density off the diagonal, not a subtraction of divergent integrals. For \(L=\tau(K)\),
\[
 \ell=EL=\int m_-m_+,\qquad
 b_0=E[L^2]=\iint b,\qquad
 \ell\ge\frac{z_-}{z_+|K|}>0,\qquad
 b_0\ge\ell^2>0,\quad b_0<\infty.
\]
The lower bound follows from \(m_+\ge(z_-/z_+)m_-\), \(\int m_-=1\), and Cauchy–Schwarz on the finite positive-volume support \(K\). Splitting the expectation of \(L\) at \(\ell/2\) and applying Cauchy–Schwarz to the upper part gives the common quantitative statement
\[
 \mathbb P\{L\ge\ell/2\}\ge\frac{\ell^2}{4b_0}>0.
\]
The constants depend only on the fixed source and exponent, not on which two subsequential laws were chosen. The support inclusion makes this a positive-probability intersection of the actual supports of those two continuum measures. It does not imply nonzero mass almost surely or equality of their full laws.

## 5. Exact expected-energy threshold and samplewise dimension consequence

For a finite positive measure define \(I_s(\gamma)=\iint|u-v|^{-s}\gamma(du)\gamma(dv)\), \(s>0\), with infinite diagonal value and zero energy for the zero measure. The Borel pair identity yields the extended equality
\[
 EI_s(\tau)=\frac1{4z_-z_+}\iint_{K^2}
 f(u)^2f(v)^2|u-v|^{-s}
       [|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}]\,du\,dv.
\]
This is justified first with \(\min\{N,|u-v|^{-s}\}\), assigned \(N\) on the diagonal, then by monotone convergence. The same truncations pay energy measurability. Infinity is allowed; no finite-mesh singular test is used.

Set \(s_*=3-4\Delta\in(0,1)\). Below it, radial integration gives the full bound
\[
 0<EI_s(\tau)\le
 \frac{\|f\|_\infty^4|K|}{4z_-z_+}
 \frac{4\pi D_K^{3-s-4\Delta}}{3-s-4\Delta}<\infty
 \qquad(0<s<s_*).
\]
Strict positivity follows from \(I_s(\tau)\ge D_K^{-s}L^2\). For the opposite direction choose \(f\ge\beta_0>0\) on an upper ball \(B(u_0,R_0)\), and \(0<\epsilon_0\le\min\{R_0/2,2d_0\,2^{-1/(4\Delta)}\}\). For \(u\in B(u_0,R_0/2)\), \(0<|u-v|<\epsilon_0\), the source values stay positive and the bracket is at least \(\frac12|u-v|^{-4\Delta}\). Therefore, for every \(0<\delta<\epsilon_0\),
\[
 EI_s(\tau)\ge
 \frac{\beta_0^4}{8z_-z_+}|B(u_0,R_0/2)|\,4\pi
       \int_\delta^{\epsilon_0}r^{2-s-4\Delta}\,dr.
\]
The last integral is \(\log(\epsilon_0/\delta)\) at \(s=s_*\), and \((\delta^{s_*-s}-\epsilon_0^{s_*-s})/(s-s_*)\) above it. Both diverge as \(\delta\downarrow0\), proving **infinite expected energy at and above the exact threshold**. The positive pointwise difference was bounded before integration, so no undefined subtraction occurs. Infinite expectation does not imply almost-sure infinite energy, including on the positive-mass event, and gives no dimension upper bound.

Intersect the almost-sure finite-energy events for all rational \(s\in(0,s_*)\) with the construction/support event. On this one full-probability event, **only if \(L>0\)**, define \(\widehat\tau=\tau/L\). Then \(I_s(\widehat\tau)=I_s(\tau)/L^2<\infty\) samplewise. A larger rational exponent and \(r^{-s}\le1+r^{-t}\) extend finiteness to every real strict exponent. No \(E(L^{-1})\), \(E(L^{-2})\) or normalization at zero mass is used.

Apply the already proved deterministic MSC26–28 energy-to-dimension direction. Finite energy makes the potential finite on a set of positive measure. Restrict to a finite-potential sublevel set; its mass in a closed set of diameter \(r\) is at most a constant times \(r^s\). Covering infima give positive Hausdorff \(s\)-measure and dimension at least \(s\). Applying this for all rational strict exponents gives
\[
 \dim_{\rm H}(\operatorname{supp}\nu^-\cap\operatorname{supp}\nu^+)
 \ge\dim_{\rm H}\operatorname{supp}\tau\ge3-4\Delta
\]
on the explicit measurable event \(\{L\ge\ell/2\}\) intersected with the common full-probability event. Its probability is at least \(\ell^2/(4b_0)\). The statement avoids an additional measurability claim for a random-dimension map. Only the deterministic MSC implication is used; its separate lattice-capacity theorem keeps its own hypotheses.

## 6. Limit order and the original physical gap

The permitted order is: identify the actual fixed-source infinite-state component laws; use H2 to identify continuous pair moment measures along all real meshes; choose any respective law subsequences; impose independence on their product; then construct \(\tau\) by shrinking mollifiers on that fixed continuum probability space. The deterministic almost-sure extraction is a smoothing extraction after the source laws are fixed. No mesh limit is interchanged with a smoothing limit.

The result supplies no limit for MIO's \(L_a=a^{-3}\sum_x\nu_a^q(x)\nu_a^t(x)\), no lattice collision product, no arbitrary simultaneous mesh/smoothing schedule, and no quantitative source-uniform cluster tail. MIO's previous lattice overlap and total-variation bounds retain their H2-plus-envelope scope. They are comparisons of scope here, not analytic premises of the H2-only construction.

The actual simultaneous squared-source law has changed conditional marginal weights and disjoint lattice source portions. It is not the product law used in this theorem, and its continuum identification or independence is not obtained. Weak limits of disjoint atomic supports can have common continuum support; the pointwise \(q_xr_x=0\) relation has not been passed to a continuum product identity. No Gaussian branch is assumed or excluded, and no hidden-geometry independence is inferred from Gaussian spin moments.

The original physical FCS response remains a singly q-source average of deletion loss minus the compensation from its actual positive reflection edges, with the original normalizer. None of the new positive mass, energy or support-dimension bounds controls that compensated difference from below. A positive macroscopic response floor is still unpaid. H2, the original exponent and normalization, full non-Gaussian distributional and Schwartz-moment convergence, OS/clustering and full conformal covariance remain open. No matching dimension upper bound, high-energy almost-sure theorem, marked-law uniqueness or complete FK scaling limit is obtained. The separate AMJ025 candidate is outside this report.

## 7. Reviewed object, completed reception and source credit

| MCI object | Complete frozen identity |
| --- | --- |
| [Main, MCI1–35 and all proofs](../work/marked-continuum-intersection.md) | **36,090 B / 385 LF**; blob **01da6d801aff9e57a05fe68ffae6207a795c1937**; SHA-256 **1f634c558cac53ab8b979f25f72a630ee96dadf3db7933c1fd60c43f105fad2c**. |
| [Complete new review](../work/review-marked-continuum-intersection.md) | **36,446 B / 270 LF**; blob **92558c60b3d4b196dc6fc6ee5bb286b00abef4f1**; SHA-256 **0edefdb8d42eee04b4ebc85fe8825df4db24fabe9c670bfdae7de0d3a4156dde**. Reviewer peer032: PASS, no required correction. |
| [Final accepted handoff](../msg/marked-continuum-intersection.md) | **23,458 B / 127 LF**; blob **3976b8796aada15213b57aee142ca3f34eb5e82c**; SHA-256 **6f0e71e629e950f3f52c0a37f50160f01530dfab808a0d0b9e7d82371d57b5b9**. Its preserved **20,368 B / 115 LF** pre-acceptance prefix is blob **dfd3581233f4fbd497d40df253373cc65c2a7c76**. |

Root and audit_response are mathematical contributors. Peer032's new review covered the complete main and pre-acceptance handoff, including all MCI1–35, the unnumbered proofs, source scopes, constants, measurable construction and every limit restriction. Peer032 reported its actual complete saved-review readback at 1–90, 91–180 and 181–270, with post-read clock **17:52:19 UTC**. Its old MIO authorship and MSIL/MSC/CDG review roles are disclosed; it did not form this new MCI candidate. This is one complete noncontributor vote, not a blind-review claim or extension of an old vote.

Audit_response actually read the entire new review at **1–90, 91–180, 181–270**, with post-read clock **17:53:48 UTC**, then accepted all of it without reservation. Only handoff §9 was appended; its new **116–127** were actually read back before **17:54:41 UTC**, and the old prefix, main and review were verified unchanged. Their historical pending headers were not rewritten. Root separately reported complete review and acceptance reading with post-read clock **18:00:23 UTC**, followed by exact identity/prefix verification and contributor acceptance. These author/coordinator readings add no independent vote.

The q intensity remains credited to [MSIL022 v2](../work/marked-source-limit-intensity.md), blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**; the original t marking and fixed-source source law to [MIO022](../work/marked-independent-overlap.md), blob **42c26b53e10d47258a852008b3836532f2900898**. Their complete mains, complete independent reviews and actual accepted handoffs were actually read before MCI formation, at the exact ranges and identities in MCI main §8 and handoff §2. This report preserves that reading scope and does not create new votes on them.

The deterministic covering direction is [MSC021, MSC26–28](../work/marked-source-capacity.md), blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**. Its full proof was directly read at 250–340 before MCI; no new reading of its classical book source or converse theorem is claimed. The original hypothesis definition is [PK013](../work/positive-kernel.md), blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, at the recorded direct H2 sections. FSC/FCS's prior actual-state roles and reading boundaries are retained in MCI. The compact theorem is a self-contained application of the classical second-moment and approximate-identity method, without a general first-priority claim.

This scientific summary introduces no theorem beyond the reviewed MCI scope. It records no unperformed publication, Forum action or eventual administrative path count. Only this new report is written for the present task; MCI's frozen main, review and accepted handoff, all other mathematical objects, other units, README and administrative files are unchanged. No mathematical program or old test is used. A complete saved-report author readback and exact identity are reported separately after they have occurred.
