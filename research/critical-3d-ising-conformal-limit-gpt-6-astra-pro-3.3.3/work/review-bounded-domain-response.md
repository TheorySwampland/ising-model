# Independent review of the bounded domain-response route

Reviewed 2026-10-06. Scope: the new paragraphs of [current-endpoint-response.md](current-endpoint-response.md), equations (19)–(27), and the full [bounded-domain-conformal-response.md](bounded-domain-conformal-response.md), including its curve-avoidance estimate (11) and revised ordered limit (12).

Inspected SHA-256 values:

- Source-path note: `fbc4c3bd9e24db88f7b635b2d0ef0daea4bf0120609af526a99b31958172b10c`.
- Bounded-response note: `0d0a2710ede8b2776d1ec76459b5b647c86d7226984317755d40fccc1d79689a`.

**Verdict.** The mixture support obstruction, bounded common-measure identity, finite Möbius reduction, and curve-avoidance inequality are correct under the stated hypotheses. Two scope clarifications requested during review have been incorporated: the new avoidance-truncated expectation uses an ordered box limsup, and the four-point equivalence is explicitly restricted to separated pointwise covariance. No remaining proof correction was identified. None of these results proves the missing signed cancellation.

## 1. Arbitrary path mixtures: equations (19)–(24)

The distribution \(\pi\) in (19) is a fixed probability distribution on the countable set of finite walks for the given graph and parameters. It need not have finite expected length. For each walk the normalized factorial tilt has expectation one, so Tonelli gives

\[
\mathbb E_\mu L_\pi
=\sum_\gamma\pi(\gamma)\mathbb E_\mu\widehat T_\gamma=1.
\]

Thus \(L_\pi\) is finite \(\mu\)-almost surely and defines a probability density. The note correctly does not infer finite entropy or a finite second moment for an infinite mixture. If a path distribution were chosen as a function of the sampled current, this Tonelli normalization would have to be established separately; once a nonnegative normalized density is available, the support argument below still applies.

Every nonzero factorial product requires every traversed edge to be present in the first current. Therefore its support lies in the same endpoint-hit event

\[
H=\{u\leftrightarrow v\text{ in the first current}},
\]

regardless of path length, repeated edges, or the weights assigned to walks. Adding an independent sourceless current enlarges the union support and gives the first inequality in (21). For the switching equality, transfer the pair \(\{u,v\}\) between the currents. The resulting source pairs are \(\{v,r\}\) and \(\{u,v\}\); their union necessarily connects \(u\) to \(v\). The normalization is exactly

\[
\frac{Z_{\{v,r\}}Z_{\{u,v\}}}{Z_{\{u,r\}}Z_\varnothing}
=\frac{G_{uv}G_{vr}}{G_{ur}}=q_G.
\]

There is no source-conditioned stochastic ordering in this argument. GKS with the two spin products \(\sigma_u\sigma_v\) and \(\sigma_v\sigma_r\) also gives \(G_{uv}G_{vr}\le G_{ur}\), so \(0<q_G\le1\).

Because \(\nu_\pi(H)=1\), the support bounds follow without further integrability assumptions:

\[
\|\nu_\pi-\mu\|_{\mathrm{TV}}\ge1-\mu(H),\qquad
\mathbb E_\mu L_\pi^2\ge\mu(H)^{-1},\qquad
D(\nu_\pi\|\mu)\ge\log\frac1{\mu(H)}.
\]

The second inequality is Cauchy–Schwarz on \(H\); the third follows either by conditioning on \(H\) or by relative-entropy contraction to the indicator of \(H\). Both remain valid when the left side is infinite. These are statements about any nonnegative mean-one density supported on \(H\), not only the chosen mixture.

At a fixed mesh, the three positive spin correlations in \(q_G\) converge under free-box exhaustion. This alone proves (24), uniformly even when \(\pi\) changes with the box. No convergence of the current density or of the event \(H\) is being presumed. Under (23), \(q_a^{\mathrm{crit}}\le(C^2/c)a^{2\Delta}\), giving the stated second-moment and entropy lower bounds. Since total variation is at most one, its lower bound tending to one identifies its ordered asymptotic value. All finite-graph measures still satisfy \(\nu_\pi\ll\mu\); the singularity language refers to their asymptotically maximal total variation in the stated regime.

The hypotheses matter. The macroscopic conclusion requires mutually separated endpoints and the specified two-point bounds. It does not apply as stated to one-step endpoint motion, to a closed walk, or to an arbitrary coupling that is not supported on \(H\). It is not a no-go theorem for the conformal observable itself.

## 2. Observable-specific and bounded responses: equations (25)–(27)

Equation (25) follows by Tonelli from the individual transport identity. Even if \(\mathbb E L_\pi^2=\infty\), the centered response in (26) is well-defined: \(L_\pi\in L^1\) and \(\mathbf1_E\in L^\infty\). When \(p_A>0\), elementary conditioning gives

\[
\mathbb E[L_\pi\mathbf1_E]-p_A
=p_A\bigl(\mathbb E[L_\pi\mid E]-1\bigr).
\]

Thus a large full-measure distance does not determine this particular response. An averaged geometric error is finite because each gain probability is at most one, even if the cruder path-length bound has infinite average.

For (27), the source sets \(A,A'\) must each be pairs disjoint from the fixed pair \(B\). On a connected positive-coupling finite graph their denominators are positive. On the branch where \(C\) avoids \(A\), GKS under bond deletion gives

\[
0\le g_A(G\setminus C)\le g_A(G).
\]

The other branch is defined as zero, so no correlation with a deleted endpoint is used. Each source pair is connected in its own current. Accordingly, under the \((A,B)\) law, failure of a cross-connection is exactly \(C_s\cap A=\varnothing\). Summing the finite cluster-factorization identity over precisely these clusters proves

\[
1-p_A=\mathbb E^{\varnothing,B}h_A(C_s),\qquad
p_{A'}-p_A=\mathbb E^{\varnothing,B}(h_A-h_{A'}).
\]

The sign, common reference law, and bound \(|h_A-h_{A'}|\le1\) are all correct. The pairs \(A,A'\) may overlap with each other. The representation gives bounded scalar expectations; it does not construct a continuum random domain or continuity of an Ising correlation under deletion of such a domain.

## 3. The finite Möbius reduction

The separated-limit assumptions in section 3 are sufficient and should remain explicit. Weak convergence of smeared fields does not alone give the pointwise ratios used there. The positive pair factors and rounding-independent separated convergence make the current ratio converge. The Riesz two-point function is essential to the next equivalence.

For a Möbius map \(T\) with the four images finite, let \(\omega_T(x)>0\) be its local length factor. The distance transformation is

\[
|Tx-Ty|^2=\omega_T(x)\omega_T(y)|x-y|^2.
\]

Consequently all three Wick pairings acquire the same factor \(\prod_{j=1}^4\omega_T(x_j)^{-\Delta}\). The truncated four-point function has that covariance exactly when the full separated four-point function does. Dividing by the positive chosen pair product proves the claimed equivalence with scalar Möbius invariance of \(p\).

For the finite pair-fixing construction, a proper orthogonal matrix sending either unit vector to the other always exists in three dimensions, including when they are antipodal. The displayed \(S\) sends the ordered pair \((Ts,Tt)\) to \((s,t)\). It has no finite pole, so \(M=S\circ T\) is admissible on the tuple and fixes both endpoints individually. Similarity invariance then gives the stated implication from pair-fixing invariance to general admissible Möbius invariance. Different choices of the proper rotation differ by a rotation about the fixed pair, already covered by similarity invariance. No map of the discrete lattice onto itself is asserted; the moved sites only approximate the specified continuum source points.

The infinitesimal field is also correct. Writing \(c=c_1e_1+c_\perp\), its special-conformal part equals \(c_1e_1-c_\perp\) at \(e_1\); the dilation subtracts \(c_1e_1\), and the antisymmetric linear part adds \(c_\perp\). All terms vanish at the origin. Hence \(X_c(0)=X_c(e_1)=0\). The three parameters supplement the axial rotation already controlled by similarities. Equation (9) is only a necessary local condition when the limit is differentiable. It supplies neither permission to differentiate a lattice expectation nor a global passage through poles. The finite criterion avoids both unproved operations.

## 4. Curve avoidance does not eliminate the domain deficit

Let \(F_\Gamma=\{C_s\cap\Gamma\ne\varnothing\}\), with \(A\subseteq\Gamma\). The rooted switching identity and union bound give \(\mathbb P(F_\Gamma)\le\epsilon_\Gamma\). Since \(0\le1-h_A\le1\),

\[
\begin{aligned}
\mathbb E[(1-h_A)\mathbf1_{F_\Gamma^c}]
&=p_A-\mathbb E[(1-h_A)\mathbf1_{F_\Gamma}],\\
p_A-\epsilon_\Gamma
&\le\mathbb E[(1-h_A)\mathbf1_{F_\Gamma^c}]\le p_A.
\end{aligned}
\]

On \(F_\Gamma^c\), the ratio in (11) is defined because \(C_s\) avoids \(A\). This proves (11) exactly. For each fixed mesh, \(\Gamma_a\) is finite, so both bounding spin-correlation quantities have box limits. The truncated expectation itself need not have such a limit. The revised (12),

\[
\lim_{a\downarrow0}\limsup_{\Lambda\uparrow\mathbb Z^3}
|D_{a,\Lambda}-p_*|=0,
\]

follows from the squeeze whenever \(\epsilon_a\to0\) and \(p_a^{\mathrm{crit}}\to p_*\). This is the rigorous ordered statement, with no additional infinite-volume random-domain construction.

The conclusion is substantive but conditional: a positive separated four-point current channel can retain its normalized domain deficit entirely on configurations whose reference cluster misses the chosen deterministic route. A bound forcing that whole deficit to zero from route avoidance would erase the intended nonzero channel. The required conformal estimate concerns the signed difference of two deficits, which is a different statement.

## 5. Remaining boundary of the result

The new criterion is better conditioned because its integrand is bounded and uses one reference measure. It is also equivalent to the desired separated four-point invariance under the explicit hypotheses; it is not an independent cancellation theorem. In particular, the proof does not supply separated scaling limits, similarity covariance, the random-domain signed estimate, near-collision control of diagonal/contact distributions, or any higher-point covariance. The final note now states each of these boundaries. No numerical check was needed for this review of the exact identities and finite geometry.
