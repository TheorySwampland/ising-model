# Independent vertex dilution calibrated by actual coupling attenuation

Unit **Ising 3.3.10**. Authors/contributors: `/root` and `/root/native_response_continuation`, 2026-10-12 UTC. **One complete independent noncontributor review has returned scoped PASS; the present author has fully received it without a mathematical change.** Root supplied the six-half-edge domination coupling and proposed the original-law cardinality interface; the present author supplied the separate normalized-tangent concavity calculation, checked the finite/infinite laws, integrated the consequences and gave the elementary capacity proof of the interlacement boundary. Both are mathematical contributors. The original problem remains **OPEN**.

## 1. Exact independent-dilution conclusion

Let \(E\) be the unordered nearest-neighbor edges of \(\mathbb Z^3\). For \(0\le\beta\le\beta_c\), use the actual infinite free, zero-field Ising state with interaction \(\beta\) on each edge. For any nonnegative summable source \(w\), put
\[
 U_w=\sum_xw_x\sigma_x,\qquad
 V_\beta(w)=\langle U_w^2\rangle_\beta^{\rm f}.
 \tag{IID1}
\]
For a vertex set \(D\), \(V_\beta(D;w)\) means the actual free-state variance of \(\sum_{x\in D}w_x\sigma_x\) on the induced graph \(D\), with zero contribution from removed sites. For an edge set \(\omega\subset E\), \(V_{\beta,\omega}(w)\) is the free-state variance on all lattice vertices with coupling \(\beta\mathbf1_{\{e\in\omega\}}\) and the entire source \(w\), including isolated vertices.

Let \(D_q\) have independent vertex-retention indicators of probability \(q\in[0,1]\), and let \(\omega_p\) have independent edge-retention indicators of probability \(p\). Each externally sampled graph specifies the actual normalized free Ising law in which its variance is evaluated. Then
\[
 \boxed{
 \mathbb E V_\beta(D_q;w)
 \le \mathbb E V_{\beta,\omega_{q^{1/3}}}(w)
 \le V_{\operatorname{atanh}(q^{1/3}\tanh\beta)}(w).
 }
 \tag{IID2}
\]
Each expectation is over already normalized sample Ising laws. It is not a ratio of averaged partition functions. The middle comparison retains the original full source rather than dropping its isolated-site contribution. The endpoints \(q=0,1\) and \(\beta=0\) are allowed. The inverse temperature decreases at the homogeneous endpoint: this is coupling attenuation and physical heating.

For the same full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) at each real \(R\ge1\), fix \(0<\beta_*\le\beta_c\) and write
\[
 V_*=V_{\beta_*}(w_R),\qquad
 D_*=-\kappa_{4,\beta_*}(U_{w_R},U_{w_R},U_{w_R},U_{w_R}),\qquad
 \varepsilon_*=D_*/V_*^2,\qquad
 L_R=\frac{R^5\varepsilon_*^{2/3}}{V_*}.
 \tag{IID3}
\]
The already proved IT theorem gives \(D_*>0\), so \(L_R>0\). Parameterize the retention probability by \(q=e^{-u}\), \(u\ge0\), and put
\[
 A_R^{\rm iid}(u)
 =\frac{\mathbb E V_{\beta_*}(D_{e^{-u}};w_R)}{V_*},\qquad
 h_{\beta_*}(u)=\beta_*-\operatorname{atanh}(e^{-u/3}\tanh\beta_*).
 \tag{IID4}
\]
The constants \(c,\varepsilon_0>0\) are those of IT3. Its direct composition with IID2 is
\[
 \boxed{
 A_R^{\rm iid}(u)
 \le\max\left\{\sqrt{\varepsilon_*/\varepsilon_0},
       \left[1+\frac{c\,h_{\beta_*}(u)}{L_R}\right]^{-3/7}
       \right\}\qquad(u\ge0).
 }
 \tag{IID5}
\]
Also \(0\le A_R^{\rm iid}(u)\le1\) by GKS. There is no extra hypothesis about a random-domain covariance in this theorem: the disorder here is exactly independent vertex dilution.

## 2. A global half-edge coupling with the correct boundary law

For every ordered nearest-neighbor pair \((x,y)\), take independent Bernoulli variables \(H_{x,y}\) of probability \(r=q^{1/6}\). Define
\[
 Z_x=\prod_{y:y\sim x}H_{x,y},\qquad
 B_{\{x,y\}}=H_{x,y}H_{y,x}.
 \tag{IID6}
\]
The collections of six variables defining distinct \(Z_x\) are disjoint, so the \(Z_x\) are independent with success probability \(r^6=q\). The pairs defining distinct unordered-edge variables \(B_e\) are also disjoint, so those variables are independent with success probability \(r^2=q^{1/3}\). These two collections are coupled to each other; independence between the vertex and edge fields is neither asserted nor needed.

If \(Z_x=Z_y=1\), then \(B_{\{x,y\}}=1\). Thus, pathwise,
\[
 E(D_q)\subseteq\{e:B_e=1\}.
 \tag{IID7}
\]
All half-edge variables are sampled on the entire lattice before choosing a finite observation box. In particular, a vertex on a finite box boundary still uses all six of its original half edges; redefining its retention through only interior neighbors would give the wrong law.

Fix a finite free box \(\Lambda\). On all vertices of \(\Lambda\), first set every coupling incident to a deleted vertex to zero and set that vertex's source coefficient to zero. The normalized observable then has exactly the induced law on \(D_q\cap\Lambda\); isolated deleted spins integrate out. Increase the internal edge set to \(\{e\subset\Lambda:B_e=1\}\). GKS increases every two-spin correlation. Next increase the nonnegative source from \(w\mathbf1_{D_q\cap\Lambda}\) to \(w\mathbf1_\Lambda\); nonnegative pair correlations increase its second moment. Therefore
\[
 V_{\beta,D_q\cap\Lambda}(w\mathbf1_{D_q})
 \le V_{\beta,B\cap E(\Lambda)}(w\mathbf1_\Lambda)
 \quad\hbox{for every half-edge outcome.}
 \tag{IID8}
\]
This proves the first inequality of IID2 in finite volume with the exact independent marginals, without a stochastic-order assertion about any Ising current.

## 3. Separate concavity in the bond tangent

Consider any fixed finite zero-field ferromagnetic graph, a fixed nonnegative source \(w\), and one edge \(e=\{i,j\}\). Keep the other interactions fixed. In the measure with this one interaction set to zero, write
\[
 a=\langle U_w^2\rangle_0,\quad
 b=\langle U_w^2\sigma_i\sigma_j\rangle_0,\quad
 r_0=\langle\sigma_i\sigma_j\rangle_0.
 \tag{IID9}
\]
GKS gives \(r_0\ge0\) and \(b-ar_0=\operatorname{Cov}_0(U_w^2,\sigma_i\sigma_j)\ge0\): expand \(U_w^2\) as a nonnegative sum of spin-pair monomials, whose diagonal terms are constants. If \(t=\tanh J_e\in[0,1)\), the normalized Gibbs formula is exactly
\[
 V(t)=\frac{a+tb}{1+tr_0},\qquad
 V'(t)=\frac{b-ar_0}{(1+tr_0)^2}\ge0,\qquad
 V''(t)=\frac{-2r_0(b-ar_0)}{(1+tr_0)^3}\le0.
 \tag{IID10}
\]
The factor \(\cosh J_e\) cancels from this sample's numerator and denominator. The relevant affine parameter is the tangent \(t\), not \(J_e\) itself.

For finitely many independent random tangent coordinates \(T_e\), conditional Jensen may be applied to one coordinate at a time; independence makes its conditional mean the deterministic mean \(\mathbb E T_e\). Repeating gives
\[
 \mathbb E V((T_e)_e)\le V((\mathbb E T_e)_e).
 \tag{IID11}
\]
Every intermediate set of tangents is still nonnegative and below one, so IID10 applies at each step. For independent bond retention of probability \(p\), \(T_e=\tanh\beta\,\mathbf1_{\{e\in\omega_p\}}\), hence its mean corresponds precisely to the homogeneous inverse temperature
\[
 \beta_p=\operatorname{atanh}(p\tanh\beta).
 \tag{IID12}
\]
This proves the second finite-volume inequality. No joint concavity over arbitrarily correlated tangent coordinates follows from IID10.

## 4. Passing the actual infinite free states at fixed source

For each deterministic edge or vertex outcome, restrict the globally sampled graph to increasing free boxes. Every fixed even spin product has a bounded increasing limit by GKS; odd products vanish. In particular, two-point functions have their free-exhaustion limits, including on disconnected graphs. Extending an induced graph by isolated removed vertices and zero source coefficients leaves the normalized observed law unchanged.

For fixed \(w\in\ell^1_+\), all source second moments are bounded by \(\|w\|_1^2\), uniformly in the outcome, box and allowed couplings. Restrict first to any finite source support; its finitely many pair correlations pass to the free limits. Removing the source truncation costs at most \(2\|w\|_1\) times its discarded \(\ell^1\) mass, uniformly in the spin configuration and state. Thus each sample variance converges to the variance in IID1 and its graph variants.

Finite-box sample variances are measurable in finitely many disorder variables. Their pointwise free limits are measurable, and bounded convergence passes the disorder average in both finite-volume inequalities. The homogeneous endpoint has the same fixed-source passage. This proves IID2 on the full lattice. Every operation is at fixed \(w\), and at fixed \(R\) when \(w=w_R\); no approximation uniform in a growing observation scale is presumed.

## 5. The sufficient deletion intensity and the true source scale

For \(t_*=\tanh\beta_*\), integrating the derivative of \(\operatorname{atanh}\) gives, for all \(u\ge0\),
\[
 t_*(1-e^{-u/3})\le h_{\beta_*}(u)
 \le\frac{t_*}{1-t_*^2}(1-e^{-u/3}),\qquad
 0\le h_{\beta_*}(u)<\beta_*\quad(u<\infty).
 \tag{IID13}
\]
In particular
\[
 h_{\beta_*}(u)
 =\frac{t_*}{3(1-t_*^2)}u+O_{\beta_*}(u^2)\quad(u\downarrow0),
 \qquad h_{\beta_*}(u)\ge a_{\beta_*}u\quad(0\le u\le1),
 \quad a_{\beta_*}=t_*e^{-1/3}/3>0.
 \tag{IID14}
\]
The last bound follows by integrating \(e^{-s/3}/3\ge e^{-1/3}/3\) on \([0,u]\). Its constant need not remain positive uniformly as \(\beta_*\downarrow0\).

Given \(0<\theta<1\), choose the IT4 constant \(C_\theta\) and put \(B_{\theta,\beta_*}=C_\theta/a_{\beta_*}\). If
\[
 \varepsilon_*\le\theta^2\varepsilon_0,\qquad
 0<L_R\le B_{\theta,\beta_*}^{-1},\qquad
 u_R=B_{\theta,\beta_*}L_R,
 \tag{IID15}
\]
then \(u_R\in(0,1]\), \(h_{\beta_*}(u_R)\ge C_\theta L_R\), and the allowed inverse-temperature interval is respected by IID13. Hence
\[
 \boxed{A_R^{\rm iid}(u_R)\le\theta.}
 \tag{IID16}
\]
The IT source comparison \(V_*\asymp R^3\lambda_*\), \(\lambda_*=\langle U_{w_R}\sigma_0\rangle_{\beta_*}\), gives \(L_R\asymp(R^2/\lambda_*)\varepsilon_*^{2/3}\). A vanishing deficit alone supplies no rate for the product involving \(R^2/\lambda_*\). Under the additional critical amplitude bound \(\lambda_{\beta_c}\ge aR^2\), the separately assumed \(\varepsilon_{\beta_c}\to0\) does imply the eventual hypotheses of IID15 and \(u_R=O_{\theta,\beta_c,a}(\varepsilon_{\beta_c}^{2/3})\). This is conditional and uses all sufficiently large real \(R\); it is not an Ising exponent or amplitude theorem.

## 6. Original native cardinality, without changing its law

Only in this section set \(\beta_*=\beta_c\). Retain NCO's original ordered source prior
\(w_R(a)w_R(b)G(a,b)/V_R\), the original critical NN current with parity \(\{a\}\triangle\{b\}\), and its complete marked odd-edge component \(S\). Its law is \(Q_R\). Coincident physical marks remain marked, and no positive-current, augmented or FK component is substituted.

The adopted deterministic-domain statement NCO22 is
\[
 Q_R\{S\subset D\}\le V_{\beta_c}(D;w_R)/V_R
 \quad\hbox{for every deterministic }D\subset\mathbb Z^3.
 \tag{IID17}
\]
Its source normalization and fixed-source complete-record limit are already part of that theorem. Sample the independent site-retention set independently of the original \(Q_R\) record. Conditioning on \(S\) gives \(\mathbb P(S\subset D_{e^{-u}}\mid S)=e^{-u|S|}\). For \(u>0\) this remains valid if \(|S|=\infty\), with value zero, by decreasing finite-cylinder events; at \(u=0\) both sides are one. Thus averaging IID17 yields
\[
 \boxed{E_{Q_R}e^{-u|S|}\le A_R^{\rm iid}(u).}
 \tag{IID18}
\]
No law of a current on a random deleted graph was identified with the original current. All randomness introduced for the averaging is an independent probe.

If \(u>0\) and \(A_R^{\rm iid}(u)\le\theta<1\), then
\[
 \boxed{
 Q_R\left\{|S|>\frac{\log(1/\theta)}{2u}\right\}
 \ge1-\sqrt\theta.
 }
 \tag{IID19}
\]
Indeed the event with \(|S|\le\log(1/\theta)/(2u)\) has \(e^{-u|S|}\ge\sqrt\theta\), so IID18 bounds its probability by \(\sqrt\theta\). In particular IID15 gives this quantile at \(u=u_R\), a level proportional to \(V_R/(R^5\varepsilon_R^{2/3})\). This is a cardinality conclusion. It does not supply a fixed positive level for NCO's source-weighted Ising capacity \(c_R(S)\), and is not claimed to improve an existing Binder exponent.

## 7. Why this domination cannot be assigned to interlacement obstacles

Let \(g=(-\Delta)^{-1}\) have jump rate one along each directed NN edge, and let \(\mathcal O^v\) be the obstacle marginal with
\[
 \mathbb P(\mathcal O^v\cap A=\varnothing)
 =e^{-v\operatorname{cap}_g(A)},\qquad 0\le v<\infty.
 \tag{IID20}
\]
It is the NCO6 probe, not the iid vertex field. For every such fixed \(v\), \(\mathcal O^v\) cannot stochastically contain an independent vertex-deletion set of any fixed density \(\rho>0\) on the entire lattice.

Here is the needed capacity bound with its normalization. For nonempty finite \(A\), in a finite killed box \(\Lambda\supset A\), let \(h=1\) on \(A\), \(h=0\) outside \(\Lambda\), and \(-\Delta h=0\) on \(\Lambda\setminus A\). The maximum principle gives \(0\le h\le1\) and \(e=(-\Delta h)|_A\ge0\). The finite Green matrix restricted to \(A\) satisfies \(g_{\Lambda,A}e=\mathbf1\). Writing \(C=\sum_A e>0\), positive-matrix Cauchy–Schwarz shows every probability charge \(\mu\ge0\) has \(\mu^{\mathsf T}g_{\Lambda,A}\mu\ge1/C\), with equality for \(\mu=e/C\). Thus this is precisely the positive-charge capacity \(C\) used in IID20.

Also \(C=h^{\mathsf T}(-\Delta_\Lambda)h\). If \(f=1\) on \(A\), with finite support in \(\Lambda\), then \(f-h\) vanishes on \(A\), so the cross energy is \((f-h)^{\mathsf T}(-\Delta_\Lambda)h=(f-h)\cdot e=0\). Consequently \(C\le f^{\mathsf T}(-\Delta_\Lambda)f\). This energy is the sum of \((f(x)-f(y))^2\) over unordered NN edges, with the function extended as zero, without an extra factor two.

For real \(L\ge1\), write \(Q_L=\{x\in\mathbb Z^3:|x|_\infty\le\lfloor L\rfloor\}\), take \(A=Q_L\) and \(f(x)=(1-\operatorname{dist}_\infty(x,Q_L)/L)_+\). Its edge gradients have magnitude at most \(1/L\), and at most \(CL^3\) edges meet its support. Thus its energy is at most \(CL\). At fixed finite \(A\), \(g_{\Lambda,A}\to g_A\) entrywise; the energy converges uniformly on the finite probability simplex. Its limiting minimum is positive, since \(g\ge0\) and \(\mu^{\mathsf T}g_A\mu\ge g(0)\sum_x\mu_x^2\ge g(0)/|A|>0\). Passing \(\Lambda\uparrow\mathbb Z^3\) gives
\[
 \operatorname{cap}_g(Q_L)\le CL,\qquad |Q_L|\ge cL^3.
 \tag{IID21}
\]
This upper bound needs no matching Green asymptotic.

If a coupling had \(\mathcal O_{\rm iid}^{\rho}\subset\mathcal O^v\) almost surely, avoidance of \(Q_L\) by the latter would imply avoidance by the former. For \(0<\rho<1\) it would follow that
\[
 e^{-v\operatorname{cap}_g(Q_L)}
 \le(1-\rho)^{|Q_L|}.
 \tag{IID22}
\]
IID21 makes the left side at least \(e^{-CvL}\), whereas the right side is at most \(e^{-c[-\log(1-\rho)]L^3}\), a contradiction for sufficiently large \(L\). Density one is ruled out already by positive single-site avoidance. The argument excludes any coupling with this set inclusion, not just an independently sampled pair of obstacle sets. It does not rule out a comparison for a particular source variance without set inclusion, nor a finite-window comparison with separate scale-dependent hypotheses.

Therefore IID2–19 cannot be used as an interlacement response merely by matching a single-site retention probability. The original correlated-obstacle covariance estimate and native-capacity objective remain unpaid.

## 8. Sources, exact role limits, and the original target

The published [IT main](https://github.com/TheorySwampland/ising-model/blob/2fd24faa576655fa8f5a339dbb06c2e4ee870736/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-temperature-response.md) is the source for IID3–5 and IID15–16: 21,602 bytes / 290 LF, blob `45a20db26c280f154ae5a694d0a7eafa8b69ae7d`, SHA256 `2d0bc8657061ade19c0dd61389e19b04e73a9f9d9d1dfffd12c443a29e3e56aa`. The present author formed its temperature integration, personally read its full initial 290 LF, read its entire sole 298-LF independent report, accepted all restrictions, and verified the two reversible status-only changes. Its initial mathematical blob is `e1448a6006978be591865fbd9ecf8d724c61d8a8`. This is a direct adopted theorem with a prior review, not an independent vote for the present manuscript. Its formulas always decrease \(\beta\); root subsequently identified that the words “cooling” and “降温” in its historical prose describe the physical direction incorrectly. Here the unchanged formulas are used as coupling attenuation, a decrease in inverse temperature. The historical fixed blob is not edited. Its DSS/CJN statement-and-applicability dependencies remain at the explicitly recorded read depth; their full proofs are not freshly re-audited here.

The published [NCO main](https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md) is 37,756 bytes / 462 LF, blob `bf5f42cc22f1237ab6aac4946ca192d583b8768f`, SHA256 `ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a`. For this argument the present author freshly read all LF1–100 and LF170–255, including the original full Gaussian/ordered-mark law, exact NCO6 probe normalization, and the entire NCO18–22 finite proof and fixed-source passage. NCO's remaining observer optimizations and the NSR complete-record-TV ancestry were not freshly fully audited for this manuscript. IID17 adopts the published deterministic-domain theorem with that named existing limit input. Root separately reports fresh NCO LF1–41 and LF196–246; that bounded read is not represented as a new full NCO audit.

Both immutable source blobs were freshly checked using read-only GitHub plugin retrieval, and matched the local identities above. Ordinary GKS, finite Gibbs differentiation, Jensen, the free-exhaustion construction, the finite maximum principle and quadratic-energy minimization are the standard background used in the displayed elementary proofs. No numerical or symbolic experiment is mathematical evidence.

After the IT freeze, the present author wrote the separate comparison scratch `native-obstacle-comparison-intake-scratch.md`, including IID10–12's antecedent calculation. Root then supplied IID6–8 and suggested IID18–19. That scratch also discussed peer finite parity matching, but no parity-matching or repaired-environment theorem is used here. A bounded overlap intake read all 283 LF of peer 3.3.7's `work/coupling-downward-gaussian-transfer.md` at `9db468e0d56076985074c8eab732cbdee21574b1`, blob `d79a0f9308011357501dc687887009c14515d17e`. Its Gaussian comparison keeps each actual lower covariance; no such variance loss is supplied. Its CP/WI dependencies and separate review were not freshly audited here, and no CDG theorem is a premise of IID1–22.

This manuscript has two formation contributors and exactly one new independent noncontributor review: [the complete IID report](../msg/batch28-iid-dilution-review.md) by `/root/batch24_integration`, 29,536 bytes / 320 LF, blob `e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8`, SHA256 `059445adb4663b2174c4676ab77038a34aa573c4c7b271c7ffac50264c4ee452`, with scoped PASS and no REQUEST CHANGES. The present author `/root/native_response_continuation` personally read its entire LF1–165 and LF166–320, all Sections 1–14, and accepts its actual normalized laws, six-half-edge boundary convention, independent Jensen, fixed-source free limits, complete-record source dependence, IT amplitude and threshold conditions, original-law cardinality scope, ordinary-probe normalization and global-containment exclusion, together with every stated reading-depth and unpaid-target restriction. The author reception changes only the two status paragraphs; reversing the exact stored replacements reproduces the initial 19,394-byte / 219-LF mathematical freeze, blob `4e21b937639e5907fb565b0855b86d223612b739`, byte for byte. Author reception and subsequent root integration are not additional independent votes; root's separate reception and publication are not claimed here. The original fixed-pure-power, all-real-mesh non-subsequence tempered-field and Schwartz-moment limit, non-Gaussianity, complete scalar OS including clustering, smooth separated kernels and full finite-image Möbius/SCT covariance remain open. The present iid probe theorem and its cardinality consequence do not establish or strictly refute that original conjunction.
