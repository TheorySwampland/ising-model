# Review of source-normalized return flux and the near-pair tail

Reviewed 2026-10-06. The complete frozen [source-normalized-return-flux.md](source-normalized-return-flux.md) was read: 19,440 bytes, 352 lines, SHA-256 b0ee67e80a59355e88e45967faa373f678f315f2b318b93e3bfacb62227fc93c, Git blob 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7. The local bytes agree with the author's freeze. Equation numbers without an R prefix refer to that manuscript.

**Verdict:** the finite arbitrary-source theorem, the near-pair specialization, the two different outer-tail budgets, and the conditional three-dimensional scale accounting are valid under their stated assumptions. No mandatory mathematical or wording correction remains. The proof supplies a source-normalized finite-domain flux and preserves its denominators; it does not estimate that flux as the source window grows.

This reviewer previously checked the general symmetric-difference source formulation and supplied the leaf-domain exit argument now used in (4). The author independently checked that argument before freezing the manuscript. The present review reconstructs the complete proof and its interfaces from the frozen text. It is a separate full-document check with disclosed collaboration, not an unaided discovery or external mathematical certification.

## 1. Finite assumptions and the counting identity

The finite theorem assumes zero field, free boundary conditions, a finite graph, finite nonnegative edge couplings, an even source set \(A\), and \(Z_A(\Gamma)>0\). It imposes \(a\in S\) and \(B\subset V\setminus S\). These are exactly the assumptions used below. Neither connectivity of the entire graph nor positivity of every coupling is necessary.

All repeated source labels mean symmetric difference. For \(z\in B\) and an outside exit endpoint \(v\), in particular,

\[
P=A\triangle\{a\},\qquad
P\triangle\{z\}=A\triangle\{a,z\},
\qquad
(P\triangle\{z\})\triangle(\{v\}\triangle\{z\})
=P\triangle\{v\}.
\tag{R1}
\]

Thus \(P\) is odd for any \(a\), including \(a\notin A\). Both second-current source sets in (R1) are even. A mark in \(A\cap B\) is removed, rather than inserted twice, by the first switch. These facts verify the broad source conventions in Theorem 1.

For clarity, the switching calculations can be checked without invoking a probability identity with a possibly vanishing normalizer. Fix a total current \(N\), label its \(N_e\) strands on each edge, and put

\[
w(N)=\prod_e\frac{J_e^{N_e}}{N_e!}.
\]

The contribution of a decomposition \(N=n_1+n_2\) to \(w(n_1)w(n_2)\) is \(w(N)\prod_e\binom{N_e}{n_{1,e}}\). The binomial product counts the possible color assignments to these labelled strands. A path selected from the labelled total, independently of its colors, can have all of its strand colors toggled. This is an involution, preserves the total and its weight, and changes each color's source set by the endpoints of the path.

On the same graph, toggling an \(a\)-to-\(z\) path identifies colorings with sources \((0,A)\), restricted to \(a\leftrightarrow z\), with colorings of sources \((az,A\triangle\{a,z\})\). On the latter side the first current forces the required connection. This argument does not require \(a\in A\) or \(z\notin A\).

The same involution works on two domains \(H\subset\Gamma\), provided the switched path lies in the total restricted to \(H\). The second color outside \(H\) is then fixed. This is the exact domain restriction used in manuscript (8).

The vacuum partition sum is always positive. Other zero partition sums represent empty sets of compatible currents. The manuscript correctly retains the unnormalized sum in those cases. A zero-coupling exit has zero weight; the logarithmic derivatives used below need only be taken where the backbone weight is positive, followed by continuity at zero couplings.

## 2. Explored parity weights and the leaf-domain exit

For a consistent complete first-target backbone \(\delta:a\to v\), its traversed edges have odd parity and all other explored edges have even parity. Intermediate vertices of an edge self-avoiding trail can repeat, but their total trail degree is even. The explored current therefore has source set \(av\).

Let \(K=K(\delta)\) be all explored edges and \(H=\Gamma\setminus K\), keeping the same vertex set. The order and trail determine \(K\). Summing the explored multiplicities gives

\[
P_\delta=
\prod_{e\in\delta}\sinh J_e
\prod_{e\in K\setminus\delta}\cosh J_e.
\]

For a complete backbone the unexamined current is vacuum. Consequently

\[
Z_{av}(\Gamma)
\mu_\Gamma^{av}(\operatorname{backbone}=\delta)
=P_\delta Z_0(H).
\tag{R2}
\]

Dividing by \(Z_0(\Gamma)\) proves (3). These are current partition sums, so there is no extra \(2^{|V|}\) factor. Retaining isolated vertices after deletion also makes the graph convention explicit.

The monotonicity used in the exit comparison follows directly from (R2). For an edge not traversed by \(\delta\),

\[
\frac{\partial}{\partial J_e}\log r_\Gamma(\delta)
=
\begin{cases}
G_H(e)-G_\Gamma(e),&e\notin K,\\
\tanh J_e-G_\Gamma(e),&e\in K\setminus\delta.
\end{cases}
\tag{R3}
\]

The first difference is nonpositive by GKS under deletion of ferromagnetic edges. The second is nonpositive because comparison with the graph consisting of that single edge gives \(G_\Gamma(e)\ge\tanh J_e\). The factors on the traversed edges are unchanged in this calculation. Integrating the unused-edge derivatives down to zero proves the needed backbone comparison.

There is also an exploration convention to check at zero coupling. A deleted tested-even edge contributes \(\cosh 0=1\). Removing it from the ordered list leaves all retained choices unchanged. A deleted untested edge had not influenced any earlier choice. Thus the limiting expression in (R3) really is the weight of the same trail with the inherited order in the smaller graph.

Now take a prefix stopped at its first exit edge \(uv\) from \(S\). All previous vertices lie in \(S\), so the outside endpoint \(v\) has not appeared before. The whole prefix \(\delta:a\to v\) is therefore a complete first-target \(a\)-to-\(v\) backbone. This conclusion holds even when the departure vertex \(u\) was visited earlier.

Retain only \(E(\Gamma[S])\) and \(uv\). Every removed edge is unused by \(\delta\), so (R3) gives \(r_\Gamma(\delta)\le r_{\Gamma_{uv}}(\delta)\). The admissible prefixes form a subset of all complete \(a\)-to-\(v\) backbones in \(\Gamma_{uv}\). Hence

\[
\begin{aligned}
\sum_{\delta:\,\text{first exit }uv}r_\Gamma(\delta)
&\le G_{av}^{\Gamma_{uv}}\\
&=\tanh J_{uv}\,G_{au}^{\Gamma[S]}.
\end{aligned}
\tag{R4}
\]

For the last equality, \(v\) is a leaf and \(\langle\sigma_v\mid\sigma_{V\setminus\{v\}}\rangle=\tanh J_{uv}\,\sigma_u\). Summing over that leaf leaves the normalized spin law on \(\Gamma[S]\) unchanged. The case \(u=a\) uses \(G_{aa}^{\Gamma[S]}=1\) and requires no separate path factorization.

This independently verifies all of (4). No cut at a later return to \(u\), no vertex self-avoidance assumption, and no special edge order is used. The earlier crossing-first proof remains a valid alternative; its endpoint qualification has not been silently dropped from the old argument.

## 3. First switch, stopped remainder, and retained sources

For nonempty \(B=\{z_1,\ldots,z_m\}\), partition \(a\leftrightarrow B\) by the largest index connected to \(a\). The exclusion event \(E_\Gamma(\ell;a)\) depends only on the total current. The first labelled path involution from Section 1 gives the raw identity

\[
\begin{aligned}
&Z_0(\Gamma)Z_A(\Gamma)
Q_\Gamma^{0,A}
\big(a\leftrightarrow z_\ell,\ E_\Gamma(\ell;a)\big)\\
&\qquad=
Z_{az_\ell}(\Gamma)
Z_{P\triangle\{z_\ell\}}(\Gamma)
Q_\Gamma^{az_\ell,P\triangle\{z_\ell\}}
\big(E_\Gamma(\ell;a)\big).
\end{aligned}
\tag{R5}
\]

Divide by \(Z_0(\Gamma)^2\), sum over \(\ell\), and exchange the colors in the original total-current event. This gives exactly (5), with one factor \(g_A^\Gamma\) on the left. In particular, the denominator in the theorem is \(g_A^\Gamma\), not its square.

Under the law on the right of (R5), explore only the first color, whose sources are \(a,z_\ell\). All original sources left after the first switch belong to the second color on the full graph. That color is not explored, conditioned to avoid the prefix, or moved to a smaller graph.

For a fixed first-exit prefix \(\delta:a\to v\), the target \(z_\ell\) is outside \(S\). Thus the stopping rule, \(K(\delta)\), and \(H\) are independent of \(\ell\). If \(v=z_\ell\), the stopped prefix is already complete and the remaining first-color source set is empty. If the fixed prefix cannot continue to a particular \(z_\ell\), its remaining source partition sum is zero and the unnormalized summand vanishes.

The explored odd edges connect \(a\) to \(v\) in the original total. Any path from \(v\) to a forbidden later mark using only edges of \(H\) would therefore produce a forbidden original connection from \(a\). This proves the inclusion (6). It is not an equality: deleting explored edges can destroy other connections.

After that inclusion, the tested event reads only the remaining first current and the second current restricted inside \(H\). The explored parity contribution is \(P_\delta\); the residual first law is \(\mu_H^{vz_\ell}\). Before normalizing, the first-current factor is

\[
\frac{P_\delta Z_{vz_\ell}(H)}{Z_{az_\ell}(\Gamma)}.
\tag{R6}
\]

Multiplication by \(G^\Gamma_{az_\ell}\), followed by (R2), changes (R6) into \(r_\Gamma(\delta)G^H_{vz_\ell}\). This proves (7) with all partition sums retained.

This also resolves the near-pair concern: when \(A=ab\) and \(b\in S\), the vertex \(b\) remains in the full-graph second source set. It is not a target of the first backbone. Hitting \(b\) inside \(S\) therefore produces no extra stopping term.

## 4. Mixed-domain switch and the last-hit sum

For fixed \(\delta\) and \(\ell\), the first residual current has sources \(vz_\ell\) on \(H\). It forces \(v\leftrightarrow z_\ell\) using edges of \(H\). Toggle a labelled path with these endpoints using only common edges in \(H\). The new source sets are

\[
(0,\ (P\triangle\{z_\ell\})\triangle(\{v\}\triangle\{z_\ell\}))
=(0,P\triangle\{v\}).
\]

The second color on \(\Gamma\setminus H\) is untouched. The total restricted to \(H\), and hence \(E_H(\ell;v)\), is preserved. Reversing the switch requires exactly the displayed connection in \(H\). If \(v=z_\ell\), the switched path is empty and the connection is reflexive, so the same identity applies. This yields

\[
\begin{aligned}
&Z_{vz_\ell}(H)Z_{P\triangle\{z_\ell\}}(\Gamma)
Q_{H,\Gamma}^{vz_\ell,P\triangle\{z_\ell\}}(E_H(\ell;v))\\
&\quad =
Z_0(H)Z_{P\triangle\{v\}}(\Gamma)
Q_{H,\Gamma}^{0,P\triangle\{v\}}
\big(v\leftrightarrow z_\ell\text{ in }H,\ E_H(\ell;v)\big).
\end{aligned}
\tag{R7}
\]

This is manuscript (8). The connection in this identity cannot be changed to first-color connectivity or unrestricted connectivity in \(\Gamma\). Both would alter the inverse feasibility condition.

Divide (R7) by \(Z_0(H)Z_0(\Gamma)\). The remaining law no longer depends on \(\ell\). Its events

\[
\{v\leftrightarrow z_\ell\text{ in }H,\ E_H(\ell;v)\}
\]

are disjoint and exhaust the event that the \(H\)-restricted component of \(v\) reaches \(B\). Their sum is at most one, not necessarily one. If \(v\) itself is a mark of \(B\), use reflexive connectivity \(v\leftrightarrow v\); the same last-hit partition works.

Consequently (9) follows with the factor \(g_{P\triangle\{v\}}^\Gamma\). Combining it with (R5), (R6), and (R4) gives

\[
g_A^\Gamma Q_\Gamma^{A,0}(a\leftrightarrow B)
\le
\sum_{\substack{u\in S,\ v\notin S\\uv\in E}}
\tanh J_{uv}\,G_{au}^{\Gamma[S]}
g_{P\triangle\{v\}}^\Gamma.
\tag{R8}
\]

Since \(g_A^\Gamma>0\), division proves Theorem 1. The argument uses two currents throughout. It invokes neither arbitrary-source association nor a domination obtained by removing one sourced current.

For \(A=ab\), (R8) is (10), including \(b\in S\). For \(A=0\), it is the earlier vacuum theorem with the sharpened exit coefficient. If \(A\cap S=\{a\}\) and \(A\ne0\), the component of \(a\) in an \(A\)-current contains an even number of sources and thus another member of \(A\). Its connection to \(B=A\setminus\{a\}\) is certain. This proves the pure-spin consequence (11). The terminology “Simon–Lieb-type” accurately describes the form without asserting priority.

## 5. Passage to the actual critical near-pair law

In Sections 5–7 the graph and state change to homogeneous nearest-neighbor \(\mathbb Z^3\) at \(\beta_c\), in the specified infinite free state. Keep \(a,b,M,N,S\) fixed before taking a finite free exhaustion. The pair denominator converges to \(G_{ab}>0\), the finite-domain factor \(G^S_{au}\) is fixed, and only finitely many full-graph correlations appear in the cut sum.

For \(a\in\Lambda_M\) and \(N>M\), the single-current event \(C_a\not\subset\Lambda_N\) is exactly connection from \(a\) to \(\partial\Lambda_{N+1}\). A nearest-neighbor path can be stopped at its first such hit, and the stopped path uses only edges of \(\Lambda_{N+1}\). This is why the event is measurable using finitely many current counts. The corresponding double-current escape event has the same cylinder property.

The coupling which keeps the source current and adds an independent vacuum current preserves an escaping path. Apply the finite theorem to the double law with target \(\partial\Lambda_{N+1}\) and fixed \(a\in S\subset\Lambda_N\). Local convergence then gives all of (13).

No convergence of an infinite backbone or random deleted graph has been invoked. In particular, arbitrary connection between two fixed vertices in the entire infinite graph is not declared a cylinder event. The first-exit argument is specific to the enclosing boundary used here.

For each \(N\), only finitely many subsets \(S\subset\Lambda_N\) occur. Minimize after passing each fixed-\(S\) bound to the limit. This proves the variational statement with \(\mathcal F_{ab}(N)\). It also shows that no exchange of a limiting measure with a random or infinite optimization is needed.

The finite pure-spin inequality (11) passes in the same way for fixed \(A,S\), because it contains only finitely many spin moments. Its passage is separate from any general infinite-target connectivity statement.

## 6. Every denominator in the outer-tail interface

The source manuscript's \(\rho_M(N)\) and \(g_*(M)\) agree exactly with (5) of the frozen [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md), whose SHA-256 is 1d583e82a901b530d883d7ed09029d4cf89e26f8415f766051d39569541a6f0c. That earlier theorem's outer error is \(\rho_M(N)/g_*(M)\).

For a fixed pair, the new result gives

\[
\mu^{ab}(C_a\not\subset\Lambda_N)
\le \frac{\mathcal F_{ab}(N)}{G_{ab}}.
\]

Taking the maximum over the finite set of pairs, and only then inserting the prefactor from the quadratic theorem, gives

\[
\frac{\rho_M(N)}{g_*(M)}
\le
\frac1{g_*(M)}
\max_{a\ne b\in\Lambda_M}
\frac{\mathcal F_{ab}(N)}{G_{ab}}
\le
\frac{\max_{a\ne b\in\Lambda_M}\mathcal F_{ab}(N)}
{g_*(M)^2}.
\tag{R9}
\]

This checks (15). One inverse pair factor comes from the source-normalized flux theorem; the other was already present in the quadratic comparison. No maximum was replaced by a sum, so there is no pair-count or starting-vertex union factor.

The independent route (16) has a different normalization. Adding a second independent \(ab\)-current preserves the root-hit event \(\mathcal H_T\). On the double-source side \(a\leftrightarrow b\) is automatic. Ordinary switching gives the exact finite identity

\[
Z_{ab}(\Gamma)^2
Q_\Gamma^{ab,ab}(\mathcal H_T)
=Z_0(\Gamma)^2
Q_\Gamma^{0,0}(a\leftrightarrow b,\mathcal H_T).
\tag{R10}
\]

The raw ratio is \((G_{ab}^\Gamma)^{-2}\), as in (16). Dropping the additional connection indicator is an upper bound. One is not deleting a sourced color from a fixed union.

For the infinite-volume use, pass the final inequality \(\mu_\Gamma^{ab}(\mathcal H_T)\le Q_\Gamma^{0,0}(\mathcal H_T)/(G_{ab}^\Gamma)^2\). For \(T=\partial\Lambda_{N+1}\), both displayed events are cylinders. There is no need to pass the intermediate unrestricted event \(a\leftrightarrow b\) in (R10).

If \(a\in\Lambda_M\), any path to \(\partial\Lambda_{N+1}\) reaches maximum-norm distance at least \(N+1-M\) from \(a\). Translation invariance and stopping at that first radius give

\[
\mu^{ab}(C_a\not\subset\Lambda_N)
\le \frac{\tau_{00}(N+1-M)}{G_{ab}^2}.
\]

The maximum over pairs and the old outer prefactor therefore yield

\[
\frac{\rho_M(N)}{g_*(M)}
\le\frac{\tau_{00}(N+1-M)}{g_*(M)^3},
\tag{R11}
\]

which is (17). Its third inverse factor cannot be removed by the normalization in (R10). Again no union factor appears. The previously proved inequality \(\tau_{00}\le\mathcal J_*\) can be inserted, but estimating \(\mathcal J_*\) is a separate problem.

## 7. The three-dimensional estimates and their conditional use

The primary pointwise bounds used here, specialized to critical nearest-neighbor Ising in dimension three, are

\[
\frac{c}{(1+|x|)^2}\le G_{0x}\le\frac{C}{1+|x|}.
\tag{R12}
\]

The upper bound is the pointwise infrared estimate. The lower bound follows from ADC Corollary 5.8 with \(\xi(\beta_c)=\infty\). Its proof uses a boundary sum, Simon's inequality, and MMS to extract a pointwise lower bound; it does not assume a pure power law for the actual two-point function.

Only the stated pointwise upper bound is needed from ADC (5.36)–(5.37). It can also be recovered using an inner-box comparison: for \(r=|x|_\infty\), MMS gives \(G_y\ge G_x\) on a box of radius \(\lfloor r/(2d)\rfloor\), while the susceptibility infrared estimate \(\chi_R\le CR^2\) gives \(G_x\le Cr^{-d}\chi_{\lfloor r/(2d)\rfloor}\le Cr^{2-d}\). Small \(r\) is absorbed into the constant. Thus no comparison with a more distant annulus is necessary in applying the input.

Since \(|a-b|_\infty\le2M\), (R12) implies

\[
g_*(M)\ge c'(1+M)^{-2}.
\tag{R13}
\]

This verifies the particular lower bound used in (20). It does not provide a positive lower bound independent of a growing \(M\).

The elementary hit identity in (18) follows from the first pair switch with one mark:
\[
Q^{ab,0}(a\leftrightarrow z)=\frac{G_{az}G_{zb}}{G_{ab}}.
\]
For \(N\ge4M+4\), each leg to \(z\in\partial\Lambda_{N+1}\) is at most \(C/N\), while the boundary has \(O(N^2)\) vertices. The numerator of the boundary sum is only bounded by a constant. The remaining source denominator is still \(G_{ab}^{-1}\). A uniform pointwise bridge bound cannot simply be summed while forgetting this number of possible hits.

For (19), assume \(N\ge8M+8\) and
\[
\Lambda_{\lfloor N/2\rfloor}\subset S
\subset\Lambda_{\lfloor3N/4\rfloor}.
\]
Every outside endpoint \(v\) of a cut edge is a distance at least \(cN\) from any \(b\in\Lambda_M\). Hence \(G_{vb}\le C/N\), uniformly over the roots, and
\[
\mathcal F_{ab}(N)
\le \frac{C}{N}\,
t_c\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}G^S_{au}
=\frac{C}{N}\varphi_a(S).
\tag{R14}
\]

For a cube at a comparable radius, GKS permits \(G^S_{au}\le G_{au}\le C/N\). There are \(O(N^2)\) cut edges, giving only \(\varphi_a(S)\le CN\). This calculation proves that this particular substitution supplies no decay; it does not prove a lower bound on the actual flux or rule out a better domain.

If suitable such domains satisfy the additional uniform estimate \(\varphi_a(S)\le CN^{1-\varepsilon}\), then (R9), (R13), and (R14) give exactly

\[
\frac{\rho_M(N)}{g_*(M)}
\le C(1+M)^4N^{-\varepsilon}.
\tag{R15}
\]

The standing geometry must still hold. Within it, \(M=o(N^{\varepsilon/4})\) is a sufficient scale choice. Neither existence of those domains nor the sublinear estimate is proved by the source theorem. A weighted flux bound for differently shaped domains could also be sufficient; (19) is one stated conditional route.

This review does not replace the earlier qualitative fixed-\(M\) tail input with a quantitative moving-window claim. Nor does it treat an upper bound on a scalar tail as a signed spatial derivative or conformal Ward identity.

## 8. Why the deterministic-window defect is a different event

The manuscript correctly distinguishes
\[
b_W=1-\frac{G_{ab}^W}{G_{ab}}
\]
from a root-component escape probability. The relevant finite raw switch is

\[
Z_{ab}(\Gamma)Z_0(W)
Q_{\Gamma,W}^{ab,0}(a\leftrightarrow b\text{ inside }W)
=Z_0(\Gamma)Z_{ab}(W).
\tag{R16}
\]

It toggles a path inside \(W\), and the switched small-domain \(ab\)-current forces that path. Thus its probability is \(1-b_W\), as stated. The exterior minorization in the earlier window note preserves exterior counts; it does not retain the attachment of every exterior component to the interior root.

A simple finite check makes the event distinction explicit. Let \(W\) consist of one edge \(ab\) with \(J_{ab}>0\), and attach a leaf \(v\) to \(a\) outside \(W\), with \(J_{av}>0\). Integrating the leaf leaves \(G_{ab}\) unchanged, so \(b_W=0\). In an \(ab\)-current the edge \(av\) has even parity and is positive with probability \(1-1/\cosh J_{av}>0\); on that event the source component exits \(W\), while \(a,b\) remain internally connected. This is a finite check of the claimed event distinction, not an infinite critical-lattice counterexample.

Equations (R16) and the exterior minorization are consistent with such an excursion. They therefore supply no missing escape bound in this argument.

## 9. Primary reading, local pins, and final scope

The relevant primary texts were reopened directly:

- [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2): mixed-domain switching (5.5)–(5.6), Definition 5.6, the full Lemma 5.7 proof, the stopped-prefix calculation (5.48)–(5.58), and the complete Lemma 6.1 proof. Its displayed (6.8) last step is an inequality; (6.9) keeps the original second graph; (6.10) keeps the prefixes inside \(S\). The remaining source in the stopped-prefix formula corresponding to (5.53) is \(vb_\ell\).
- In that same v2, Lemma 2.17 explicitly assumes \(d\ge4\), with a logarithmic factor in dimension four. The use in (6.11)–(6.15) retains that restriction. Theorem 1.12 is a conditional three-dimensional lower bound; the following paragraph identifies the polynomial upper FK one-arm bound as unresolved in that version. No high-dimensional estimate is imported into the present three-dimensional flux.
- [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): the pointwise bounds (5.36)–(5.37), Corollary 5.8 and its complete proof (5.39)–(5.43), and the susceptibility bound (5.24) used in the inner-box verification of (R12). The critical specialization retains the correct exponent and denominator.

The full proofs of these cited current manipulations were inspected or reconstructed above. The high-dimensional domain-selection proof and every reference cited by these papers were not independently re-proved here; they are not inputs to Theorem 1 or to an asserted three-dimensional rate.

The complete two earlier vacuum audit files and the quadratic manuscript were read. Their checked local pins are:

- [review-vacuum-return-flux.md](review-vacuum-return-flux.md): SHA-256 d89a688de55cdcdae11e86f0eea5f9c87f34ac46b1403111f2b7a3b02af62c0c, blob f9806bd294e3e0810c0002cadb1228bfa85ffa43.
- [review-vacuum-return-flux-independent.md](review-vacuum-return-flux-independent.md): SHA-256 568ef53c06c5a633adc53cc782439591dc9d5eb2ef5f4104313dba1db5c22fb1, blob dac0d644aa8f65c5d6778659252e90ea596cf189.
- [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md): SHA-256 1d583e82a901b530d883d7ed09029d4cf89e26f8415f766051d39569541a6f0c, blob 69250e88477e475c0659aa22615b92fb5910a8e0.
- The relevant mixed-domain section of [deterministic-window-augmentation-modulus.md](deterministic-window-augmentation-modulus.md) was reopened, at SHA-256 4ad2fd98a452196d1b1aab74090b904edd6e0c92fb0555ce8f01af839fb93ee8, blob 1efb621ca0784cdb0f973642da39c394a940b3ff. This review uses its inside-connection identity and exterior minorization only.

No graph enumeration, mathematical checker, or numerical experiment was run. The only Python execution during this review computed file metadata with standard-library hashes, including the Git-object-format digest; no Git repository operation was performed. No frozen manuscript, prior review, or index was modified.

The accepted conclusion is the finite arbitrary-source flux theorem and its correctly normalized critical near-pair interfaces (15) and (17). Their utility for a growing source window still depends on the displayed flux or vacuum-tail input. The manuscript preserves that distinction and makes no claim to complete the actual three-dimensional conformal mechanism.
