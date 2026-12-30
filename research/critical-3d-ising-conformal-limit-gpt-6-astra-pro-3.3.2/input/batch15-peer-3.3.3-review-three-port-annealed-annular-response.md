# Review of the three-port annealed annular response

Written 2026-10-06 by the reflected investigator. I read the complete 568-line author manuscript and reconstructed its finite record factors, critical passage, generic-buffer estimate, cut kernel, and remaining exterior-tail coefficients. The mathematical conclusions are accepted within the stated scope. No correction to the frozen author manuscript is requested.

## 1. Reviewed object, attribution, and audit scope

The reviewed object is [three-port-annealed-annular-response.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/three-port-annealed-annular-response.md), with these exact fingerprints:

| Item | Value |
|---|---|
| Bytes | 30,002 |
| Lines | 568 |
| SHA256 | 06d695d8612e8d86da352cab2f0ebc4682f1ccbb54b5ffb2ee5da137c3a68be5 |
| Git blob | fc59796fe4e631397afe94d9ba9c8b37b8a4a2ea |

The author correctly attributes the common reference-cluster identity and the exterior avoidance test to [annealed-domain-mixing.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md), §§1–3. The new application is the exact expression of the three-port annular term with its factor two, the retained full-source coefficients, its ordinary fixed-geometry critical limit, and its use in the preceding deficit recursion. This review does not reassign priority for the older averaging mechanism.

The author, parent, source-multiplicity investigator, and I discussed parts of the argument before the manuscript was written. I had independently checked the raw records, the port multiplicity, zero sectors, exterior measurability, fixed-source passage, and radius hierarchy. The source-multiplicity investigator supplied the cut-kernel and corridor calculation. I reconstructed those calculations when reading the final manuscript. The present full read is an additional mathematical review within that collaboration; it is not external certification.

I verified all eight dependency blobs in the author's table by read-only GitHub fetch at [dd9339ece1da808d4b62cc8e0d4a739f8e8a7ed3](https://github.com/TheorySwampland/ising-model/commit/dd9339ece1da808d4b62cc8e0d4a739f8e8a7ed3). Their local byte hashes also match the author's table.

| Dependency | Git blob at the fixed snapshot | Relevant reading |
|---|---|---|
| [Deleted-domain recursion](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annular-deficit-deleted-domain-recursion.md) | e8350191c91225589b4b6cc5fc0ec433eafed158 | Previously fully read and reviewed; raw records, compensation, and generic buffers rechecked |
| [Older annealed mechanism](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md) | 4cefe26a41baa4b5a3ba434c6cd6aa2c6892b7f8 | §§1–3 reread completely |
| [Odd-source annular deficit](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/odd-source-annular-deficit.md) | 562a9d97f36b97b6d8753088c266562f00927f38 | Adopted annular and source normalizations checked |
| Odd-source total-current mixing | d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4 | Exterior input and crossing-edge convention checked |
| [Quadratic exterior comparison](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-annular-source-comparison.md) | 69250e88477e475c0659aa22615b92fb5910a8e0 | Complete author proof read in this continuation; statement and tail coefficients rechecked |
| [Hardy bubble growth](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md) | fc7b6a9e885b49b49d32bb7dbfece789aa22b1da | Complete author manuscript read; direction of its conclusions checked |
| [Three-dimensional flux budget](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/three-dimensional-flux-input-budget.md) | 08d00f899783503b3b47649dd83276124418fe71 | Complete derivation of the squared-susceptibility and bubble budgets, (6)–(8), reread |
| Source-normalized return flux | 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7 | Previously fully read and reviewed; source denominators and cylinder escape scope checked |

This table records the portions actually used. It does not claim a fresh full audit of every dependency's other sections or every cited primary proof. The present primary rechecks are specified in §9.

## 2. Complete finite records and common support

Use the author's raw current convention

\[
Z_A^\Gamma=\sum_{\partial n=A}\prod_{e\in E(\Gamma)}
\frac{J_e^{n_e}}{n_e!},
\qquad g_A^\Gamma=Z_A^\Gamma/Z_0^\Gamma.
\]

The graph is finite and connected, the field is zero, and each retained coupling is positive and finite. Thus each full-graph even-source partition is positive. For a deleted graph, a pair partition vanishes if an endpoint is deleted or its two endpoints belong to different components. This is a zero sector, not an admissible denominator.

Fix distinct \(u,p,a,b\), with \(P=\{p,a,b\}\). The connected buffer \(B\) contains \(u\) and all markers \(z\) and avoids \(P\). Under \(Q_u=\mu_{uP}\otimes\mu_0\), every total component contains an even number of \(uP\)-sources. A nonroot component meeting \(P\) therefore contains exactly two ports. If those ports are \(a,b\), its unique remaining port is \(p\).

For \(D\supset\{a,b\}\), let \(O=\Gamma\setminus D\) and let \(\mathcal I_{ab}(D)\) be the complete inside weight with sources \((0,ab)\) and connected total support spanning \(D\). On the event that \(D\) is the total component of \(a\), every crossing edge has zero count in both colors. It contributes the exact factor one. The outside partitions are therefore as follows:

| Law and record | Inside sources | Outside sources | Normalized record mass |
|---|---|---|---|
| \(Q^{0,ab}\), \(C_a=D\) | \((0,ab)\) | \((0,0)\) | \(\mathcal I_{ab}(D)(Z_0^O)^2/(Z_0^\Gamma Z_{ab}^\Gamma)\) |
| \(Q^{uP,0}\), nonroot \(D\), \(P\cap D=\{a,b\}\) | \((ab,0)\) | \((up,0)\) | \(\mathcal I_{ab}(D)Z_{up}^O Z_0^O/(Z_{uP}^\Gamma Z_0^\Gamma)\) |
| \(Q^{xp,ab}\), \(C_a=D\), \(D\cap B=\varnothing\) | \((0,ab)\) | \((xp,0)\) | \(\mathcal I_{ab}(D)Z_{xp}^O Z_0^O/(Z_{xp}^\Gamma Z_{ab}^\Gamma)\) |

In the second row, the two inside colors have been exchanged within a complete sum. This preserves all factorial weights and the total connectivity constraint. It provides no equality for a function that distinguishes the two inside colors.

Writing \(q_{ab}(D)=Q^{0,ab}(C_a=D)\) and \(f_u=g_{uP}^\Gamma\), the first two rows give

\[
q_u(D)=\frac{G_{ab}^\Gamma}{f_u}\,
q_{ab}(D)G_{up}^O.
\tag{R1}
\]

For reference records that also contain \(p\), the right side is zero by the deleted-endpoint convention. Such a component has three ports and cannot be a positive nonroot record of \(Q_u\). Reference records separating \(p\) from \(B\) also have zero right side.

If \(D\cap B=\varnothing\), the entire connected buffer remains in \(O\). Therefore \(u,z\) are connected in \(O\), and

\[
G_{up}^O>0\quad\Longleftrightarrow\quad G_{zp}^O>0.
\tag{R2}
\]

This common-support fact is needed when identifying the original ratio in \(\tau\). On positive records, multiply (R1) by \(G_{zp}^O/G_{up}^O\). On zero records, keep the zero contribution without forming that ratio. In both cases the resulting weighted contribution is

\[
\frac{G_{ab}^\Gamma}{f_u}\,q_{ab}(D)G_{zp}^O.
\tag{R3}
\]

Thus the cancellation removes the deleted-domain denominator only after multiplication by its actual source-record mass. It retains the full-graph \(f_u\).

Now define \(K_B^{ab}(x,p)\) by the author's equation (7). The third row of the table is

\[
Q^{xp,ab}(C_a=D)
=q_{ab}(D)\frac{G_{xp}^O}{G_{xp}^\Gamma}
\qquad(D\cap B=\varnothing).
\tag{R4}
\]

Here \(x\in B\), and the \(xp\)-current connects \(x\) and \(p\). If \(D\) contains \(p\), it must also contain \(x\), so the avoidance event has probability zero. This exactly matches the zero-extended correlation. Summing all records proves

\[
K_B^{ab}(x,p)
=G_{xp}^\Gamma\,Q^{xp,ab}(C_a\cap B=\varnothing).
\tag{R5}
\]

Every denominator and zero sector in author (4)–(9) is accounted for. The representation uses the total component in the two specified currents.

## 3. Port multiplicity and the exterior response

Let \(\ell(z)=G_{uz}^\Gamma/V\), with \(V=\sum_{z\in\mathcal A}G_{uz}^\Gamma\). A positive good component containing \(a,b\) appears twice in the original sum over ports: once at \(a\), once at \(b\). It appears once when indexed by its remaining port \(p\). Equations (R1)–(R3) therefore give exactly

\[
\tau_{\mathcal A}(B)
=\frac2{f_u}\sum_{p\in P}G_{ab}
\left[K_B^{ab}(u,p)-\sum_z\ell(z)K_B^{ab}(z,p)\right].
\tag{R6}
\]

There is no additional multiplicity from the order of \(a,b\). Their unordered pair determines the same total reference component and the same law.

The full-graph coefficients satisfy

\[
\omega_p=\frac{G_{up}G_{ab}}{f_u}
=Q^{uP,0}(u\leftrightarrow p)\le1,
\qquad
\sum_p\omega_p=\Omega_u=E_{Q_u}|P\cap C_u|\in[1,3].
\tag{R7}
\]

The first equality with a probability is ordinary switching. The bound also follows from GKS. In particular, these coefficients are not a probability vector. Keeping their sum \(\Omega_u\) is the correct normalization.

Set \(H_x^p=Q^{xp,ab}(C_a\cap B=\varnothing)\) and \(\zeta_p(z)=G_{zp}/G_{up}\). Formula (R5) yields

\[
\tau_{\mathcal A}(B)
=2\sum_p\omega_p
\left[H_u^p-\sum_z\ell(z)\zeta_p(z)H_z^p\right].
\tag{R8}
\]

All \(\ell(z)\) still refer to the full-graph \(G_{uz}\). This proves author (11)–(13).

The exterior is \(E(\Gamma)\setminus E(B)\), including crossing edges. For a fixed second current, a path from \(a\notin B\) to \(B\) can be stopped at its first entrance. Every edge read before that stop is in the exterior. Hence the avoidance indicator depends on the first current only through this exterior restriction.

Averaging over the common independent \(\mu_{ab}\) gives one function \(F\) with \(0\le F\le1\), the same function under \(\mu_{up}\) and \(\mu_{zp}\). Therefore, with the convention \(\operatorname{TV}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|\),

\[
|H_u^p-H_z^p|
\le\operatorname{TV}
\left(\mu_{up}|_{\mathrm{ext}B},\mu_{zp}|_{\mathrm{ext}B}\right).
\tag{R9}
\]

The common spectator has two far sources, but no near-source assumption is needed for this Markov-kernel contraction. It is not an additional sourced current to which the single-pair mixing theorem is being applied.

The useful split is \(H_u-\zeta H_z=(H_u-H_z)+(1-\zeta)H_z\). Since \(H_z\in[0,1]\), (R8) and (R9) give

\[
|\tau_{\mathcal A}(B)|
\le2\Omega_u\left(e_{\mathcal A}(B)+\eta_{\mathcal A}\right)
\le6\left(e_{\mathcal A}(B)+\eta_{\mathcal A}\right),
\tag{R10}
\]

where \(e\) is the maximum pair exterior TV and \(\eta=\max|\zeta-1|\). No factor \(\zeta\) multiplies the TV term in this decomposition. There is also no reference-hit error in (R10), because \(\tau\) already restricts to records avoiding \(B\). The bad-record error belongs to the separate recursion.

## 4. The actual critical limit is taken before exterior mixing

The fixed-source passage in author §4 is valid and is stronger than merely taking a limsup of \(\tau^\Gamma\). Its order is essential: first fix \(P,u,\mathcal A,B\) and the finite number of annuli, then exhaust by free boxes.

The adopted critical input states that a total current under \(Q^{A,C}\), for fixed finite source sets, has no infinite positive path. Thus the component of \(a\) is finite almost surely under each of \(Q^{0,ab}\) and \(Q^{xp,ab}\). On the locally finite cubic graph, an infinite connected component would contain an infinite path, so this is exactly the finiteness needed here.

For each fixed finite \(D\), the event \(C_a=D\) reads finitely many internal and crossing edges. Its probabilities converge under the finite-source current limits. Let \(p_\Gamma(D)\) and \(p(D)\) be these record distributions. Given \(\varepsilon>0\), choose a finite family \(\mathcal F\) with \(p(\mathcal F)>1-\varepsilon\). For sufficiently large \(\Gamma\), pointwise convergence on \(\mathcal F\) gives \(p_\Gamma(\mathcal F)>1-2\varepsilon\). Consequently

\[
\sum_D|p_\Gamma(D)-p(D)|
\le\sum_{D\in\mathcal F}|p_\Gamma(D)-p(D)|+3\varepsilon.
\tag{R11}
\]

This proves total variation convergence of the component-set distributions. It does not assert total variation convergence of the full infinite current configurations.

For fixed \(D\), deleting all bonds incident to \(D\) is the bounded local spin reweighting

\[
\mathcal R_D(\sigma)
=\exp\left[-\beta_c\sum_{e\text{ incident to }D}
\sigma_{e^-}\sigma_{e^+}\right].
\]

Its denominator is bounded below by \(\exp[-\beta_c\,\#\{e:e\text{ incident to }D\}]\). For retained endpoints, the isolated deleted spins cancel from numerator and denominator. Thus the quotient in author (16) has the stated ordinary limit. Deleted endpoints keep value zero.

Since all these deleted correlations lie in \([0,1]\), split the expectation defining \(K\) into \(\mathcal F\) and its complement. On \(\mathcal F\), each correlation and each record probability converges; outside \(\mathcal F\), the error is bounded by the two tail masses. This proves convergence of \(K\). The same record argument under \(Q^{xp,ab}\) passes \(H_x^p\).

The fixed full-source moment has \(f_u^\Gamma\to f_u>0\). A pairing of the four fixed sources and finite positive-coupling paths, followed by GKS, gives a strictly positive lower bound independent of sufficiently large boxes. Equation (R6) therefore proves the ordinary limit of \(\tau_{\mathcal A}^\Gamma(B)\). Positive parts and any fixed finite weighted sum of them also converge. The old limsup-defined quantity can be evaluated by that limit for the three-port geometry.

Only after establishing the actual infinite-law representation do we apply (R9) to those infinite laws. First-entry still defines a bounded exterior-measurable function. No inequality of the form

\[
\limsup_\Gamma\operatorname{TV}(\mu^\Gamma|_{\mathrm{ext}B},
\nu^\Gamma|_{\mathrm{ext}B})
\le\operatorname{TV}(\mu|_{\mathrm{ext}B},\nu|_{\mathrm{ext}B})
\]

is used. Local weak convergence would not justify it. Nor is any finiteness assertion for an IIC component or for an arbitrary three-current union required.

The manuscript correctly gives no uniform component-record convergence when source locations, buffers, or the number of annuli vary with the exhaustion.

## 5. Generic buffers, the constants, and the area budget

The actual geometry in author §5 has three ports outside \(\Lambda_N\), \(u\in\Lambda_n\), \(r\ge6n\), complete separated regular annuli \(\mathcal A_j\subset\Lambda_{2R_j}\), and \(R_j\le M/2\). It also assumes \(N\ge C_0M\) and the small pair-ratio budget \(C_\kappa MN^{-\kappa}\), with fixed \(0<\kappa<1/3\).

The chosen cubes \(B_j=\Lambda_{s_j}\), \(2R_j<s_j\le N/2\), contain \(u\) and every marker in the relevant annulus, are connected, and avoid all ports. Thus all finite identities above apply separately to every \(j\). The buffer need not contain other annuli.

The modulus \(\mathfrak m_h(s)\) in author (20) observes complete integer counts outside \(E(\Lambda_s)\), including crossing edges, and takes the supremum over all near roots in \(\Lambda_h\) and a common far partner outside \(\Lambda_s\). Panis's qualitative exterior comparison gives \(\mathfrak m_h(s)\to0\) for fixed \(h\). To match its convention of edges whose two endpoints are outside its outer box, enlarge that box by one lattice layer before taking the complement of internal edges. This proves the author's convention without suppressing a crossing layer. It supplies no rate as \(h\) grows.

The exact finite recursion is

\[
(\Omega_u+\beta_j)(d_j-1)
=d_j\tau_j+\mathcal R_j-\Omega_ud_j(t_j-1).
\tag{R12}
\]

Here \(\beta_j\ge0\), \(\Omega_u\ge1\), and \(\mathcal R_j\) is the difference of two expected root-excluding port counts. For the critical pair-ratio error \(\eta_j\), each ratio \(G_{zp}/G_{up}\) lies in \([1-\eta_j,1+\eta_j]\). Therefore \(S_z/S_u\) and \(t_j\) lie in this interval as well.

The identity \(f_z/f_u=(S_z/S_u)(\Omega_u/\Omega_z)\), with \(\Omega_z\le3\), gives \(d_j\le3/(1-\eta_j)\). The sharper \(\Omega_u\)-dependent version is unnecessary here. Taking a positive part in the finite (R12) and then passing the spin coefficients and \(\tau_j\) to their limits gives

\[
\begin{aligned}
(d_j-1)_+
&\le \frac{d_j}{\Omega_u}|\tau_j|
+d_j\eta_j+\limsup_\Gamma|\mathcal R_j^\Gamma|\\
&\le 2d_j e_j+3d_j\eta_j
+\limsup_\Gamma|\mathcal R_j^\Gamma|\\
&\le12e_j+18\eta_j
+\limsup_\Gamma|\mathcal R_j^\Gamma|,
\qquad \eta_j\le\tfrac12.
\end{aligned}
\tag{R13}
\]

In the first line, the nonnegative \(\beta_j^\Gamma\) was removed from the denominator using \(\Omega_u^\Gamma+\beta_j^\Gamma\ge\Omega_u^\Gamma\), before taking the limit. No limit of \(\beta_j^\Gamma\) is required. The coefficient on \(\mathcal R_j^\Gamma\) is at most one because \(\Omega_u^\Gamma+\beta_j^\Gamma\ge1\). This verifies the explicit constants in author (23).

For either root \(x=u\) or \(x=z\), the bad term counts ports in nonroot total components meeting \(B_j\). The previously proved finite first-entry bound is applied at \(\partial_{\rm in}B_j\); the full-source coefficients are bounded by GKS before using the actual critical bridge estimate. Its normalized annular average has coefficients \(a_z/A_j\) summing to one. Thus

\[
\limsup_\Gamma|\mathcal R_j^\Gamma|
\le C_\kappa s_j^2(N-s_j)^{-\kappa}.
\tag{R14}
\]

This uses the finite-source pure-spin bound followed by exhaustion. It incurs neither an unnormalized number of markers nor a supremum of \(U_j\).

Summing (R13) with \(w_j^{\rm sc}=2(L-j)/L^2\) gives author (25). Since \(\sum_{j<L}w_j^{\rm sc}=(L-1)/L\le1\), the pair-ratio contribution is at most \(C_\kappa MN^{-\kappa}\).

The distinction between buffers is correct. If \(s_j\asymp R_j\), geometric separation bounds

\[
\sum_{j<L}\frac{2(L-j)}{L^2}s_j^2\le C M^2/L^2.
\tag{R15}
\]

Indeed, writing \(q=L-j\), the left side is bounded by \(CM^2L^{-2}\sum_{q\ge1}q c^{-2q}\) for the fixed separation factor \(c>1\). For a common enlarged \(s\), its coefficient is instead \((L-1)/L\), giving \(Cs^2(N-s)^{-\kappa}\). The earlier \(L^{-2}\) gain cannot be carried over to that different choice of buffers.

## 6. The complete odd cut kernel and the corridor calculation

I independently checked author (26)–(30), including boundary collisions. Let \(O\) contain the complete internal edge set of the positive-coupling cube \(B\). Split a current with sources \(xp\), \(x\in B\), \(p\notin B\), into internal and exterior restrictions. If the exterior has boundary parity \(T\) inside \(B\), then

\[
\partial n_{\rm ext}=T\triangle\{p\},
\qquad
\partial n_{\rm int}=\{x\}\triangle T.
\tag{R16}
\]

The exterior constraint includes all vertices: every exterior vertex other than \(p\) has even parity. The handshake parity rule forces \(T\) odd. Since internal and exterior edge weights multiply, summing the two restrictions gives the raw identity

\[
Z_{xp}^O=\sum_{\substack{T\subset\partial_{\rm in}B\\|T|\ {\rm odd}}}
\mathcal W_{O,p}(T)\,Z_{\{x\}\triangle T}^B.
\tag{R17}
\]

There is no factor \(2^{|B|}\); these are current partitions, and the two edge sets have no overlap. Crossing edges belong to \(\mathcal W\).

Every \(\{x\}\triangle T\) is an even source set on a connected positive graph, so its partition is positive. This remains true when \(x\in T\): the repeated label is removed by symmetric difference. If \(Z_{up}^O>0\), all \(x\in B\) share its positive pair support. Dividing (R17) at \(z\) by its value at \(u\) gives the probability mixture

\[
\frac{G_{zp}^O}{G_{up}^O}
=\sum_T
\frac{\mathcal W_{O,p}(T)Z_{\{u\}\triangle T}^B}{Z_{up}^O}
\frac{Z_{\{z\}\triangle T}^B}{Z_{\{u\}\triangle T}^B}.
\tag{R18}
\]

These weights depend on \(O,p,u\). The formula requires the entire odd cut index space, even though some weights vanish for a given graph. It neither supplies full support in that graph nor permits freely prescribing the weights. The external single source \(p\) determines the parity of \(|T|\), not its cardinality.

For the cube plus a straight outward path of \(\ell\) edges attached only at \(a=(s,0,0)\), every corridor edge has even parity in the vacuum sector. The sum over its count is \(\cosh\beta_c\). In the \(xp\) sector every corridor edge has odd parity and contributes \(\sinh\beta_c\); the source passed to the cube is \(x\triangle a\). Thus

\[
Z_0^O=(\cosh\beta_c)^\ell Z_0^B,\qquad
Z_{xp}^O=(\sinh\beta_c)^\ell Z_{x\triangle a}^B.
\tag{R19}
\]

The induced geometry has no extra cube-corridor edges. The formulas also cover \(x=a\), where the internal source set is empty. Hence

\[
G_{xp}^O=t_c^\ell G_{xa}^B,\qquad
\frac{G_{zp}^O}{G_{up}^O}=\frac{G_{za}^B}{G_{ua}^B}.
\tag{R20}
\]

Summing spins along the path gives the separate factor \((2\cosh\beta_c)^\ell\), independent of the attachment spin, so the statement that the cube spin marginal stays free is consistent with these raw current normalizers.

This check shows why a purely absolute influence estimate can lose the small factor required by a relative ratio. It does not compute the original \(\ell(z)\)-weighted annular mean, its sign, or the probability of the relevant hole under \(Q_u\). The manuscript correctly makes no target-inequality counterexample claim. Nor does (R18) justify using a theorem for a fixed number of remote odd ports uniformly over all odd boundary sets of a growing cube.

## 7. Exterior scale hierarchy and every source denominator

The old quadratic theorem applies with near roots in \(\Lambda_n\), an inner annular radius \(m\ge2dn\), intermediate radius \(H\ge2m\), and observation radius \(s\ge2dH\), in dimension \(d=3\). For the present roots in \(\Lambda_{2R_j}\), this becomes

\[
m_j\ge12R_j,\qquad H_j\ge2m_j,\qquad s_j\ge6H_j.
\tag{R21}
\]

Its separated regular scales and common admissible marker sets must also exist as specified in that theorem. With their number \(\ell_j\ge1\), the theorem is uniform over the common partner \(p\notin\Lambda_{s_j}\) and gives

\[
\mathfrak m_{2R_j}(s_j)
\le C\left[\frac{R_j}{m_j}+\frac1{\ell_j}
+\frac{\rho_{H_j}(s_j)}{g_*(H_j)}\right].
\tag{R22}
\]

The \(R_j/m_j\) term absorbs the maximal distance between two roots in \(\Lambda_{2R_j}\). Here

\[
g_*(H)=\min_{\substack{x,y\in\Lambda_H\\x\ne y}}G_{xy},
\qquad
\rho_H(s)=\max_{\substack{x,y\in\Lambda_H\\x\ne y}}
\mu_{xy}(C_x\not\subset\Lambda_s).
\]

Both extrema range over all distinct near pairs in \(\Lambda_H\). The component in \(\rho\) is the component of the single sourced current. None of those definitions can be replaced by an adjacent-pair constant.

For use in §5 one must satisfy (R21) together with \(s_j\le N/2\). In particular, \(s_j=3R_j\) cannot meet (R21). The old secondary regular-scale hypotheses have not been inferred merely from the existence of the original annuli. The manuscript states the required secondary scales explicitly.

The full exterior discrepancy in (R22) cannot be bounded by the recently proved local pair-IIC discrepancy solely because both are total variations. They observe different sigma-algebras. Adding the independent \(ab\)-current to the exterior test does not alter this observation requirement.

For the FK replacement, source-conditioned current support is dominated by the free FK law conditioned on connecting its two sources. For an increasing exit event this gives, for each pair,

\[
\mu_{xy}(C_x\not\subset\Lambda_s)
\le\frac{\phi(\Lambda_H\leftrightarrow\Lambda_s^c)}{G_{xy}},
\qquad x,y\in\Lambda_H.
\]

Taking the maximum and retaining the already present quadratic denominator gives

\[
\frac{\rho_H(s)}{g_*(H)}
\le\frac{\pi_{\rm FK}(H,s)}{g_*(H)^2}.
\tag{R23}
\]

This is domination followed by a conditioning bound. It is not equality between current and FK crossing probabilities.

I also rechecked the complete sphere proof behind author (34). Write \(q(r)=G(0,re_1)\), \(\chi_s=\sum_{v\in\Lambda_s}G(0,v)\), and \(\mathcal B_s=\sum_{v\in\Lambda_s}G(0,v)^2\). A source-current exit from \(\Lambda_s\) is contained in the event that, after adding one independent vacuum current, its root hits some \(v\in\partial\Lambda_{s+1}\). Switching gives

\[
\mu_{xy}(C_x\not\subset\Lambda_s)
\le\frac1{G_{xy}}
\sum_{v\in\partial\Lambda_{s+1}}G_{xv}G_{vy}.
\tag{R24}
\]

One first proves this in finite graphs and passes the fixed-radius cylinder event and the finite spin sum to the critical state. For \(s\ge8H+16\), MMS bounds the sum by \(Cs^2q(\lfloor3s/4\rfloor)^2\). An inner cube of order \(s^3\) points has correlations at least this axial value. Consequently

\[
q(\lfloor3s/4\rfloor)\le C\chi_s/s^3,\qquad
q(\lfloor3s/4\rfloor)^2\le C\mathcal B_s/s^3.
\]

Taking the maximum in (R24), then dividing by the quadratic theorem's \(g_*(H)\), proves

\[
\frac{\rho_H(s)}{g_*(H)}
\le\frac{C}{g_*(H)^2}\left(\frac{\chi_s}{s^2}\right)^2,
\qquad
\frac{\rho_H(s)}{g_*(H)}
\le\frac{C\mathcal B_s}{s\,g_*(H)^2}.
\tag{R25}
\]

There is no pair-counting factor from the maximum. The established lower bound \(g_*(H)\ge c(1+H)^{-2}\) gives the displayed \(C(1+H)^4\) alternative. This verifies all denominators and powers in author (33)–(34).

## 8. What the result controls and what remains missing

The Hardy manuscript proves lower bounds for the full-space quantity \(\mathcal B_s=\sum_{\Lambda_s}G(x)^2\), including logarithmic global growth and annular growth under its stated \(\gamma>2\) history condition. These are not upper bounds for the right side of (R25). The general infrared upper budgets \(\mathcal B_s\le Cs\) and \(\chi_s\le Cs^2\) do not make the growing-\(H\) expression small.

The lower bubble estimate also does not identify the source-conditioned mixture (R18) with a deterministic electrical kernel having \(G^2\) as Green function. The relevant odd boundary weights and normalization remain explicit. A lower bound on bulk square-correlation mass, without an additional conditional-occupation or source-escape estimate, cannot be substituted into this particular tail upper bound.

The precise usable conclusion is the unconditional three-port estimate

\[
\mathcal D_P\le
C\sum_{j<L}w_j^{\rm sc}
\left[
\mathfrak m_{2R_j}(s_j)+\eta_j
+s_j^2(N-s_j)^{-\kappa}
\right],
\tag{R26}
\]

with all the geometry, fixed-source limiting order, and actual critical state specified above. Inserting (R22) leaves the weighted tails \(\rho_{H_j}(s_j)/g_*(H_j)\) and the actual buffer areas. The finite-source limit does not remove these terms.

The result gives a clean way to test a future exterior-tail input against the annular deficit. It supplies no growing-window rate for that input, no sign of the individual deleted-domain response, and no first-order lattice Ward or special-conformal cancellation. It also leaves open a more direct signed estimate of (R8). The manuscript's scope statements correctly make these distinctions.

## 9. Primary reading and final verification record

For this review I reopened [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.1–3.2. Lemma 3.3, (3.6), verifies the source symmetric-difference convention used in (R7) and (R24). Section 3.2, footnote 3, supplies the stated absence of infinite positive paths for two currents with finite sources at \(\beta\le\beta_c\); (3.10) records infinite-volume switching. The critical continuity result behind that footnote was not newly re-proved or fully reread here. No four-dimensional Gaussianity or quantitative mixing conclusion from this paper is used.

I also reopened [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, (2.8)–(2.10), and the nearby statement of Proposition 2.5. The near-root comparison (2.10) applies in \(d\ge3\); the text explicitly distinguishes its qualitative three-dimensional scope from the older quantitative higher-dimensional result. The crossing-edge adjustment is the one-layer argument in §5 above. The conditional-FK statement supports the domination direction in (R23). I did not claim a new full reread of Panis's entire proof or of its cited coupling theorem.

The final author text was read in full, including its collaboration and non-closure statements. All displayed source factors and the additional finite cut calculation were checked by algebraic and record reasoning. No mathematical program, graph enumeration, current truncation, or simulation was run. File metadata and immutable dependency identities were checked separately. Only this review file was created; the author manuscript, earlier proofs and reviews, and indices were kept unchanged.
