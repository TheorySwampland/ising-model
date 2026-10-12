# MISR026 — complete noncontributor review of the smooth intensity realization

**Ising 3.3.7 / batch 026 / 2026-10-12 UTC. Reviewer: audit_response.**
**Verdict: PASS for the complete frozen object specified below; no required mathematical or scope correction.**
This is one new complete review of MISR026, not a new vote on an older source, a blind review, an author acceptance, or a publication record. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact object, actual reading and independence

I reviewed the entire ten-section author manuscript, including **MISR1–43, every unnumbered proof, all parameter and limit-order qualifications, the source ledger and contribution record**, together with the complete pre-review handoff. The binding identities are:

| Frozen object | Exact identity |
| --- | --- |
| [Main](marked-intensity-smooth-realization.md) | **41,993 B / 487 LF**; Git blob **b21abdbb7d4c9d5d2a195948ec70b415f767122e**; SHA-256 **0174a2378778bdee4ce5d6b22404fb09911daab3718ce05650e958686ec0530d** |
| [Pre-review handoff](../msg/marked-intensity-smooth-realization.md) | **16,270 B / 179 LF**; Git blob **a7b9a8856bccb9766c1abc68ef041f2fa4d9d7cc**; SHA-256 **03d21e6753f84dafb72fda3339c0e2dd17f45222d893ecd73a74bbc464cb7193** |

The main was actually fully displayed and read at **1–130, 131–260, 261–390, 391–487**; the handoff at **1–90, 91–179**. The separate clock after those complete readings returned **2026-10-12 18:39:23 UTC**. I subsequently reread main **379–487** and handoff **1–90** while checking the source-change and provenance boundaries. The two original byte identities were recomputed and still matched. Neither file has been edited by this reviewer.

The authors and mathematical contributors are **root / Lacia and peer032**, with peer032 the actual writer. Before the formal author freeze I had not read this candidate manuscript or handoff and had not supplied its formulas, proof changes or formation advice. I am therefore a noncontributor to **this** object. I coauthored the older MCI024 and FCS019, independently reviewed the older FSC017, and had read MSIL022/MIO022 as sources; these roles are disclosed because MISR uses their interfaces. My separate AMJ025 authorship is not an MISR premise or contribution. Familiarity with the research direction and these older objects means this is **not a blind review**. None of those old roles or votes substitutes for the present full review.

## 2. Sources actually checked and the limits of this source audit

The analytic calculations in MISR are self-contained. I checked their algebra and measure-theoretic steps directly; no external heat-equation, spectral, fractional-Laplacian or numerical result is needed. The old inputs requiring source verification are the precise Riesz intensities, the general MCI construction, the actual complete-component marking, and the original H2 normalization.

| Source | Fixed identity, actual reading and use in this review |
| --- | --- |
| [MCI024 main](marked-continuum-intersection.md) | **36,090 B / 385 LF**, blob **01da6d801aff9e57a05fe68ffae6207a795c1937**, SHA-256 **1f634c558cac53ab8b979f25f72a630ee96dadf3db7933c1fd60c43f105fad2c**. Earlier complete author readings are retained. For this review I freshly read **53–236**, covering the two-sector intensity passage and the complete **MCI11–23** compact-support construction, common event, mollifier and support arguments. Its actual-cluster interpretation and its general analytic lemma are distinguished below. |
| [MCI024 review](review-marked-continuum-intersection.md) and [accepted handoff](../msg/marked-continuum-intersection.md) | Review **36,446 B / 270 LF**, blob **92558c60b3d4b196dc6fc6ee5bb286b00abef4f1**, SHA-256 **0edefdb8d42eee04b4ebc85fe8825df4db24fabe9c670bfdae7de0d3a4156dde**. Final handoff **23,458 B / 127 LF**, blob **3976b8796aada15213b57aee142ca3f34eb5e82c**, SHA-256 **6f0e71e629e950f3f52c0a37f50160f01530dfab808a0d0b9e7d82371d57b5b9**. I actually read the complete review **1–90, 91–180, 181–270** before the older author acceptance, and the actual added acceptance **116–127**; these are retained historical readings, not new review votes. Their identities were freshly recomputed here. |
| [MSIL022 v2 main](marked-source-limit-intensity.md) | **30,560 B / 454 LF**, blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**, SHA-256 **166dd652c6715eb00d6dde460271be5220b5532e93b132692e9f24ad4020cce4**. Freshly read **1–40, 109–233, 234–390**. This checks the original source range, full Borel minus intensity and the complete expected-energy proof through line 380. The earlier whole main, review and accepted handoff were read for MCI formation; I was a source reader, not the MSIL reviewer. |
| [MIO022 main](marked-independent-overlap.md) | **29,990 B / 379 LF**, blob **42c26b53e10d47258a852008b3836532f2900898**, SHA-256 **6c63ba311b4996a3270718cf24fb37a607b947ea7994e62ec0f95e8f7733b178**. Freshly read **1–127**, including all **MIO1–10** and the unnumbered fixed-source passage. Earlier full main/review/final-handoff source readings are retained. The actual complete-component law is used; the separate overlap estimate requiring an envelope is not. |
| [PK013](positive-kernel.md) | **35,888 B / 605 LF**, blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**. Freshly read **32–65**, including PK3–4. This is an H2 normalization check, not a fresh review or use of the Gaussian conditional-kernel theorem. |

The separate clock after these fresh source checks returned **2026-10-12 18:44:22 UTC**. This timestamps the completed reading checkpoint, not each mathematical derivation. Root AGENTS.md had actually been read earlier. AGENTS2.md was not read.

FSC/FCS remain the credited older foundations of the actual physical law used by MIO. Their earlier complete readings and roles are retained; I do not claim a new whole-source review of either here. MSC's capacity theorem is not needed for the new smooth-density dimension proof. The distinct AMJ025 object is not needed for any MISR inference. No report or old review is being substituted for the new manuscript's proofs or the freshly checked source interfaces.

## 3. Parameters, signs and original normalization — MISR1–5

The analytic construction fixes one nonzero nonnegative \(f\in C_c^\infty(H)\), \(H=\{u_1>0\}\), with \(K=\operatorname{supp}f\Subset H\), \(d_0>0\) and \(D_K>0\). Its single-source range is \(1/2<\Delta<1\), with \(p=2\Delta\) and \(\alpha=(3-2\Delta)/2\). In particular \(0<p<3\) and \(\alpha>0\), as needed for the stated integrals.

For \(u,v\in H\), \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\). Hence the minus kernel \(R_-\) is strictly positive off the diagonal, the plus kernel is positive, and the reflected distance on \(K^2\) is at least \(2d_0\). A positive source ball gives strict positivity of both normalizers and their strict ordering. Radial integrability of \(|u-v|^{-p}\) gives \(0<z_-<z_+<\infty\). The definitions \(z_\sigma=\frac12\iint ffR_\sigma\) and \(k_\sigma=ffR_\sigma/(2z_\sigma)\) are consistent: \(k_\sigma\) has total mass one. Its marginal is bounded by a compact radial integral and is positive where \(f>0\).

The comparison with actual Ising marking uses exactly \(\Phi_a(f)=ca^{3-\Delta}\sum f(ax)\sigma_x\), with the same one fixed \(c>0\) and H2 limit \(Q(f,g)=\iint fg|u-v|^{-2\Delta}\). The factor \(1/2\) comes from the \(q/r\) reflection covariance. There is **no extra \(c^2\)** after taking the H2 limit and no slowly varying correction. H2 is conditional in the original model and is not needed to build the analytic latent law.

The manuscript accurately separates MSIL's minus intensity in \(1/2<\Delta<1\), MCI's quoted both-sector scope \(1/2<\Delta<3/4\), and the analytically constructed plus family in the larger single-source range. It does not obtain a new actual \(t\)-sector limit outside the quoted MCI scope. Multiplying \(f\) by a positive scalar multiplies \(W\) by that scalar and \(z\) by its square, leaving the probability law and normalized intensities unchanged; this is not a modification of the original field normalization.

## 4. Heat semigroup and Gamma normalization — MISR6–10

I independently checked the full-space square completion. For \(s,t>0\),
\[
 \frac{|u-\xi|^2}{s}+\frac{|v-\xi|^2}{t}
 =\frac{s+t}{st}\left|\xi-\frac{tu+sv}{s+t}\right|^2
   +\frac{|u-v|^2}{s+t}.
\]
The integrated Gaussian contributes \((4\pi st/(s+t))^{3/2}\), which with the two heat prefactors gives exactly \(p_{s+t}(u-v)\). There is no unaccounted variance or \(2\pi\) factor.

For \(p_t^\sigma(u,\xi)=p_t(u-\xi)+\sigma p_t(u-\theta\xi)\), the product of two kernels with the **same** sign is even under \(\xi\mapsto\theta\xi\). Thus its half-space integral is half its full-space integral. Expanding the four full-space terms gives two direct terms and two \(\sigma\)-reflected terms. The resulting identity is precisely
\[
 \int_H p_s^\sigma(u,\xi)p_t^\sigma(v,\xi)\,d\xi
   =p_{s+t}^\sigma(u,v).
\]
The product on \(H\) is nonnegative even for the minus sign, since each difference kernel is strictly positive. The finite expanded integrals justify the elementary expansion. In particular applying this identity to the two half-time kernels later introduces **no extra factor two**.

For \(r>0\), the substitution \(y=r^2/(4t)\) gives
\[
 \int_0^\infty t^{\alpha-1}p_t(r)\,dt
  =(4\pi)^{-3/2}(r^2/4)^{\alpha-3/2}
       \Gamma(3/2-\alpha)
  =\frac{\Gamma(\Delta)}{4^\alpha\pi^{3/2}}r^{-2\Delta}.
\]
Here \(3/2-\alpha=\Delta>0\); the positive-distance exponential controls small \(t\), and the power at infinity is \(t^{-1-\Delta}\). Therefore the stated \(C_\alpha=4^\alpha\pi^{3/2}/\Gamma(\Delta)\) is correct. The direct and reflected terms are separately finite off the diagonal, so their difference is legal there. At the diagonal the subsequent statements are measure identities or extended integrals with positive kernels, not a subtraction of two infinities. The names of half-space boundary conditions do not import an unproved PDE theorem.

## 5. The entire latent probability and smooth Borel samples — MISR11–16

For every \((t,\xi)\in(0,\infty)\times H\), the heat kernel is positive on the positive source ball, so \(W_\sigma>0\). The bound \(W_\sigma\le2p_{t/2}(0)\|f\|_1\) is finite. Compact source support and derivative bounds on compact latent parameter sets justify differentiating the defining integral and the asserted local smoothness/continuity. No uniform lower bound over all latent parameters is required.

The entire latent density is normalized, not merely locally integrable. Tonelli applies to \(t^{\alpha-1}f(u)f(v)p_{t/2}^\sigma(u,\xi)p_{t/2}^\sigma(v,\xi)\ge0\). Spatial integration gives \(p_t^\sigma\), time integration gives \(R_\sigma/C_\alpha\), and the remaining \(ff\) integral is \(2z_\sigma\). Thus \(\Lambda_\sigma(\mathcal T)=1\). This pays the tails in both \(t\) and \(\xi\); no implicit uniform heat-tail estimate or cutoff remains to be supplied.

Each sample \(g_\sigma=f p_{t/2}^\sigma/W_\sigma\) is a probability density, extends by zero to a \(C_c^\infty(\mathbb R^3)\) function, and has positive set exactly \(\{f>0\}\). Its support is exactly \(K\). Smoothness of the extension uses the original smooth compact source with a gap from the plane. The stated \(L^\infty\) bound is finite at every latent point, but need not be uniform or integrable under \(\Lambda_\sigma\); the paper never uses such an unjustified bound.

A single closed positive source ball works for all samples. For each fixed latent point the continuous strictly positive heat kernel has a positive minimum on that ball, yielding a sample-dependent lower density bound. For every continuous test on \(K\), the sample evaluation is a ratio of continuous latent integrals with positive denominator. This proves weak continuity into \(\mathcal P(K)\), hence measurable sampling, with no unspecified random-measure selection.

## 6. Full ordinary first and second intensities — MISR17–18

The calculation with an arbitrary nonnegative Borel test \(F(u,v)\) is stronger than a smooth-test calculation. Tonelli is valid, the two factors \(W_\sigma^{-1}\) cancel the \(W_\sigma^2\) latent density, and the already checked semigroup/Gamma calculation leaves \(\iint Fk_\sigma\). The equality allows infinity. For the first intensity, the unit mass of each sample permits taking a marginal. Thus the paper obtains the **ordinary** pair measure \(E(\nu^\sigma\otimes\nu^\sigma)\), together with \(E\nu^\sigma\), not a factorial intensity or an identity restricted to disjoint tests.

The repeated-mark convention of MIO is consistent with this ordinary measure statement. In the continuum comparison each sample is atomless, and the expected pair measure assigns zero mass to the diagonal. Infinite pointwise density second moments at diagonal points, if evaluated there, do not insert a six-dimensional diagonal measure. The author explicitly treats the diagonal as a null-set convention and uses positive integrands/extended identities, so the singular representation produces no hidden diagonal term.

## 7. Sample energy and the exact mean threshold — MISR19–26

The energy functional is measurable as the increasing limit of integrals of the bounded continuous kernels \(\min\{N,|u-v|^{-s}\}\), with diagonal value \(N\). For a bounded nonnegative density \(h\) supported on \(K\), integration first in one variable gives
\[
 I_s(h\,du)\le\|h\|_\infty\left(\int h\right)
           \frac{4\pi D_K^{3-s}}{3-s}\qquad(0<s<3).
\]
This requires only a finite bound for the individual density. A positive lower bound on a ball gives an annular lower bound with integral \(\int_\delta^{R_0/2}r^{2-s}\,dr\), divergent at and above \(s=3\), logarithmically at the endpoint. These deterministic facts apply to **every** latent sample, simultaneously for all real orders, without taking an uncountable intersection of almost-sure events.

Consequently each sample probability has finite energy exactly for \(0<s<3\), infinite energy for \(s\ge3\), and support dimension \(3\). The dimension proof is elementary: \(K\) contains a ball, so its positive volume supplies the lower dimension bound, while a grid cover of bounded subsets of \(\mathbb R^3\) supplies the upper one. It does not assume a capacity theorem, an energy upper-dimension implication, or an expected-density bound.

For the mean energy, the full Borel intensity yields the exact extended integral with kernel \(ff|u-v|^{-s}R_\sigma/(2z_\sigma)\). The upper bounds correctly retain \(1/(2z_-)\) for the minus sign and \(1/z_+\) for the plus sign, because \(R_-\le r^{-p}\) and \(R_+\le2r^{-p}\). Radial integration is finite exactly on the stated finite side \(s<d_*=3-2\Delta\). Positivity follows, for instance, from \(I_s(\nu)\ge D_K^{-s}\) for a probability on \(K\).

For the divergent side, a source ball with \(f\ge b_0>0\) and the choice \(\varepsilon\le\min\{R_0/2,\,2d_0\,2^{-1/p}\}\) imply \(R_-\ge\frac12r^{-p}\); the same lower bound holds for \(R_+\). The coefficient \(b_0^2/(4z_\sigma)\) and radial exponent \(2-s-p\) in MISR25 are correct. Cutting out \(r<\delta\) before letting \(\delta\downarrow0\) proves logarithmic divergence at \(s=d_*\) and power divergence above it, without subtracting divergent integrals.

It follows that \(E I_s(\nu^\sigma)\) is finite exactly for \(0<s<3-2\Delta\), even though \(I_s(\nu^\sigma)\) is finite at every latent point for every \(0<s<3\). In particular \(s=2\) is a valid finite-sample/infinite-mean witness throughout \(1/2<\Delta<1\). This is not an inference of almost-sure divergence from infinite expectation; it is an explicit demonstration that such an inference would fail for these data.

## 8. Independent intersection and its identification with the MCI version — MISR27–32

The two latent draws are explicitly independent under \(\Lambda_-\otimes\Lambda_+\). This is an additional choice of comparison law, not a conclusion about simultaneous actual folded sectors. The restriction \(1/2<\Delta<3/4\) gives \(4\Delta<3\), and the pointwise Riesz bounds imply \(k_-,k_+\in L^2(\mathbb R^6)\) on compact support. Thus the hypotheses of the **general** MCI11–23 construction hold. No actual-cluster selection theorem or Gaussian hypothesis is being invoked.

I checked the relevant MCI interface directly. Its second-moment identity for mollified intersection tests is the \(L^2\) pairing of \((h\otimes g)k_-\) with the two-coordinate convolution of \(k_+\). Translation continuity gives the joint smoothing-parameter Cauchy property. The countable dense tests plus mass produce a common measurable finite-measure version, and the general result has weak convergence in probability and each fixed-test \(L^2\) convergence. This is the paid interface used by the new manuscript, not a new expansion of the old vote.

The identification of that version here has an additional direct deterministic proof. For each latent pair, \(g_\pm\) are smooth compact densities and \(h=g_-g_+\) has positive finite integral. For each fixed admissible mollifier,
\[
 \int |g_-(\varphi_\varepsilon*g_+)-g_-g_+|
 \le\|\varphi_\varepsilon*g_+-g_+\|_\infty
 \le\varepsilon\|\nabla g_+\|_\infty\int |y|\varphi(y)\,dy
 \longrightarrow0.
\]
The first inequality uses \(\int g_-=1\). The bound is samplewise and needs no integrability of the gradient under the latent law. It gives convergence in total variation of finite measures for every latent pair as the whole positive parameter tends to zero. Uniqueness of the MCI limit in probability, or its common dense-test version, then identifies \(\tau=g_-g_+\,du\) almost surely. The explicit right side is an everywhere-defined Borel version and is independent of the chosen fixed admissible mollifier.

The product density is positive on the same fixed source ball, so \(0<L=\tau(K)<\infty\) at every latent pair and \(\operatorname{supp}\tau=K\). Measurability follows from the locally continuous latent density formulas/test integrals. This stronger everywhere positivity belongs to this constructed law; it is not substituted for MCI's general positive-probability statement for actual subsequential source laws.

Independence and Tonelli give the ordinary first and second measures
\[
 E\tau(du)=m_-(u)m_+(u)\,du,\qquad
 E(\tau\otimes\tau)(du\,dv)
  =\frac{f(u)^2f(v)^2}{4z_-z_+}
       \bigl(|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}\bigr)\,du\,dv.
\]
The second density is \(k_-k_+\); its integrability follows from the just-paid \(L^2\) bounds. The first density has positive finite integral. Therefore the claimed finite first and second moments of \(L\) and the match to the complete independent MCI intensity data are justified.

## 9. Intersection energy, normalization and expected divergence — MISR33–37

For each latent pair the product density is smooth, bounded and positive on a ball. The same deterministic energy lemma gives finiteness exactly for \(0<s<3\), divergence for \(s\ge3\), and support dimension \(3\). Since \(L>0\) everywhere in this model, \(\widehat\tau=\tau/L\) is a measurable probability measure everywhere, and \(I_s(\widehat\tau)=I_s(\tau)/L^2\) is a valid pathwise identity. The proof uses neither \(E(1/L)\) nor a uniform lower bound on \(L\).

The unnormalized expected energy is exactly the integral of \(|u-v|^{-s}k_-k_+\). The upper bound in MISR35 has the correct coefficient \(\|f\|_\infty^4|K|/(4z_-z_+)\) and radial exponent \(2-s-4\Delta\). On a positive source ball, choosing \(\varepsilon\le\min\{R_0/2,\,2d_0\,2^{-1/(4\Delta)}\}\) makes the difference of the two kernels with exponent \(4\Delta\) at least half the direct kernel. The lower coefficient \(b_0^4/(8z_-z_+)\) is consequently correct.

These positive annular bounds give the exact expectation threshold \(e_*=3-4\Delta\in(0,1)\): finite below it, infinite at and above it, with logarithmic divergence at equality. They allow the fixed witness \(s=1\) throughout the narrow range: each sample has finite energy, while its expectation is infinite. The paper correctly leaves the **expected** energy of the random normalization \(\widehat\tau\) unidentified. Normalizing a random measure does not permit division of its expected pair intensity by a deterministic mean mass.

## 10. Quadratic source change: heat law and actual complete components — MISR38–41

Here \(h\ge0\) is a new smooth multiplier with \(fh\not\equiv0\), distinct from the product density in the preceding sections. It is bounded on the common compact \(K\). With \(\Delta\) and the sign fixed, at every latent point
\(W_{\sigma,fh}=W_{\sigma,f}\nu_{\sigma,f}(h)>0\)
and \(\nu_{\sigma,fh}=T_h\nu_{\sigma,f}\). The first formula follows from inserting \(h\) into the defining source integral; positivity follows from a positive ball for \(fh\). Division gives the second.

The two latent densities at the same point then have ratio
\((z_{\sigma,f}/z_{\sigma,fh})\nu_{\sigma,f}(h)^2\).
All heat/time/space factors cancel, and the two powers of \(W\) produce exactly a **square**. Integrating gives MISR40 for bounded Borel law tests, with total mass verified either by \(F=1\) or by the pair intensity. This is a normalized squared-mass tilt followed by \(T_h\), not an unweighted pushforward. No uniformly positive density ratio is asserted.

The actual finite-mesh comparison was checked against the original complete-component law, rather than justified by resemblance to the heat formula. In MIO, a complete finite component \(C\) has weight \(W_{a,f,C}^2\mathbb B(E_C^\sigma)/z_{a,\sigma,f}\), and the un-tilted physical prior \(\mathbb B\) and event \(E_C^\sigma\) are independent of the choice between these two sources. The algebra \(W_{a,fh,C}=W_{a,f,C}\nu_{a,C}^{\sigma,f}(h)\) therefore gives exactly the same squared tilt.

The zero cases are all covered. If \(W_{a,f,C}=0\), nonnegativity of the multiplier implies \(W_{a,fh,C}=0\). If only the latter vanishes, that component has zero new weight. On the positive new-weight components the new probability mark measure is precisely \(T_h\nu_{a,C}^{\sigma,f}\). Summing over the countable set of complete finite components proves MISR41, including its normalization; bounded Borel law tests are absolutely integrable because the transformed weights sum to a probability. At \(\nu(h)=0\), the weighted expression is defined as zero and no value of \(T_h\nu\) is needed.

This verification retains ordinary repeated-mark activity, the original source weights and the same actual physical law. It does not assume all deterministic folded domains have finite components: the required finiteness is the almost-sure property under the actual physical law already paid by FSC/MIO. The finite-source positivity and outer-volume construction are precisely the fixed-source MIO inputs freshly read here. The proof changes the source observation, not the physical coupling prior, and does not insert a hole, a rung, a source-conditioned arbitrary domain, or an independence assumption.

## 11. Zero-mass continuity and the same base subsequence — MISR42–43

The map \(T_h\) is continuous on the open set \(\{\nu:\nu(h)>0\}\) in \(\mathcal P(K)\), since test evaluations are ratios \(\nu(hj)/\nu(h)\). It need not extend continuously across zero mass. The expression actually passed to weak convergence is instead
\(\Psi_{h,F}(\nu)=\nu(h)^2F(T_h\nu)\),
set to zero at zero mass. For bounded continuous \(F\), it is bounded and continuous on all of \(\mathcal P(K)\): on the zero set, \(|\Psi_{h,F}|\le\|F\|_\infty\nu(h)^2\to0\). Its Borel measurability for bounded Borel \(F\) follows by restricting to the open positive-mass set. This is the necessary weighted continuity, and it is actually proved.

For one fixed base-source sequence with \(\mathscr P_{a_n,\sigma,f}\Rightarrow\mathscr P^\sigma\), H2 and the reflection formula give the positive normalizer limits for both fixed \(f\) and fixed \(fh\). The bounded continuous function \(\nu(h)^2\) passes the finite-mesh normalization to the base-law limit. Thus the tilted base measure has exactly unit mass after multiplying by \(z_{\sigma,f}/z_{\sigma,fh}\). Pushing it forward on its positive-mass set defines an honest probability \(\mathscr Q_h^\sigma\).

For every continuous \(F\), applying weak convergence to \(\Psi_{h,F}\) in MISR41 proves convergence of \(\mathscr P_{a_n,\sigma,fh}\) to this law on the **same** base sequence. No second subsequence, uniform convergence over changing multipliers, or uniqueness of the base law is needed or claimed. The paper states this actual two-sector comparison in the quoted common \(1/2<\Delta<3/4\) range, and keeps the larger analytic range separate.

Finally, in the transformed pair measure the two denominators of \(T_h\nu\) cancel the squared tilt. On the omitted zero-mass set, the positive measure \(h\nu\) itself is zero, so no measure is lost. Tonelli for each nonnegative Borel pair test yields exactly
\[
 E_{\mathscr Q_h^\sigma}(\eta\otimes\eta)
   =\frac{z_{\sigma,f}}{z_{\sigma,fh}}\,h(u)h(v)k_{\sigma,f}(u,v)\,du\,dv
   =k_{\sigma,fh}(u,v)\,du\,dv.
\]
Taking a marginal gives the first intensity. For the heat law the corresponding whole tilted law, not merely these moments, is already identified by MISR40. These facts verify the proposed source consistency; they do not identify a simultaneous original realization for every source, an actual subsequential law with the heat law, or any original joint higher moments.

## 12. Complete scope, handoff and verdict

The table in §9 is correct for the objects and ranges it labels. The single-source sample threshold is \(3\), while the mean threshold is \(3-2\Delta\); the independent intersection sample threshold is \(3\), while the unnormalized mean threshold is \(3-4\Delta\). All sample supports are \(K\) and have dimension \(3\) in this explicit comparison model. The endpoint and above-endpoint divergences concern expectation unless the separate deterministic sample argument says otherwise.

Matching the **entire** first and ordinary second Borel intensities is enough to make this a genuine counterexample to an implication from those data alone to the proposed smaller sample-energy or upper-dimension thresholds. The explicit family also satisfies the stated normalized quadratic source-change rule, so adjoining that particular consistency condition does not restore such an implication. This is compatible with the valid lower-dimension statements in MSIL and MCI, since a lower bound can be strict.

The manuscript and complete handoff preserve all essential limits of this conclusion. The comparison law is not proved to satisfy additional actual Ising/FK joint, spatial Markov, geometry or higher-moment constraints; it is not identified with any actual cluster subsequence. Independence of the two latent draws is imposed. No Gaussian hypothesis is used or contradicted. The latent time is not a mesh cutoff, and its whole law is already normalized; the continuum smoothing limit is not exchanged with a lattice limit. The actual source-change passage fixes \(f,h\) and a chosen base sequence. None of these results bounds the original FCS source-weighted deletion loss minus reflection-rung repair or gives a positive normalized physical response floor.

The source and contribution sections are also consistent with this assessment. The author honestly credits the classical heat representation, proves the constants and integrals locally, and does not claim new priority or enlarge old source reading into a new vote. The pre-review handoff's complete 179 lines accurately describe the proof and its restrictions; its pending-review language is an appropriate historical statement at author freeze. The original fixed pure-power all-real-mesh normalization, full mixed moments and required OS/clustering/conformal conclusions remain unresolved. H2 itself remains conditional.

**Final mathematical verdict: PASS, with no required correction to the specified frozen MISR026 main or pre-review handoff.** The verdict covers all ten sections, MISR1–43 and their unnumbered arguments at the exact identities in §1. It grants no additional vote for MSIL/MIO/MCI/FSC/FCS, no original-model smoothness assertion, no source-law uniqueness, no actual-sector independence, no response lower bound and no solution of the original problem.

Only this new review path is written by the reviewer. All author manuscripts, pre-review handoffs, older sources, other units and administrative records remain untouched. Document operations use ordinary text reads and **uv run** only for byte identities; no mathematical program, CAS, simulation, enumeration, formal checker or test is run. No publication, commit, push, ref change or Forum action is performed. The saved review's actual complete read-back, final byte identity and separate post-check clock will be supplied in the delivery message after those actions occur; no future author acceptance is recorded here.
