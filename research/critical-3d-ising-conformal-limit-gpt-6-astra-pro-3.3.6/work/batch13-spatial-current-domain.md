# Batch 13: bubble and original-source retention in the reflected current domain

**Unit:** Ising 3.3.6. **Status:** new actual-model manuscript, frozen for a separate complete nonparticipant review. The reflected-flux lower bound on the bubble scale is not proved. All comparisons use the prescribed critical nearest-neighbor zero-field free state on the full cubic lattice.

## 1. Result and the unchanged physical law

Let
\[
G(a,b)=G(b-a)=
\langle\sigma_a\sigma_b\rangle_{\beta_c}^{\mathrm f},
\quad
\chi(r)=\sum_{x\in\Lambda_r}G(x),
\quad
B(r)=\sum_{x\in\Lambda_r}G(x)^2,
\]
\[
\Lambda_r=[-r,r]^3\cap\mathbb Z^3.
\tag{SD1}
\]
Radii \(r\ge1\) may be real. Let \(\mathbf P^\varnothing\) be the canonical infinite-volume sourceless current law at the same coupling. The only random domain used below is the six-direction reflected-current set of Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), (2.8)–(2.9). It is constructed from **one** vacuum current; the six direction events are not made independent.

For an integer \(n\ge1\) and a direction \(\zeta\in\{\pm e_1,\pm e_2,\pm e_3\}\), put
\[
H_n^\zeta=\{x:x\cdot\zeta=n\},\qquad
\theta_n^\zeta x=x+2(n-x\cdot\zeta)\zeta.
\]
Fold the current edges from the exterior side of this plane onto the interior side, keeping both multiplicities. Omit edges lying entirely in the plane. The resulting multigraph on the closed interior half-space is denoted \(M_n^\zeta\). A vertex on the plane is connected to that plane by a zero-length path. Set
\[
S_n^\zeta=\{x\in\Lambda_n:
x\not\longleftrightarrow H_n^\zeta
\text{ in }M_n^\zeta\},
\qquad
S_n=\bigcap_\zeta S_n^\zeta\subset\Lambda_{n-1}.
\tag{SD2}
\]
The set \(S_n\) is finite, though the current determining it lives on the whole lattice.

For \(a,b\in\mathbb Z^3\), define the random finite-domain kernel
\[
K_n(a,b)=
\mathbf1_{\{a,b\in S_n\}}
\langle\sigma_a\sigma_b\rangle_{S_n,\beta_c},
\qquad
g_n(x)=K_n(0,x).
\tag{SD3}
\]
The expectation on the right is the ordinary free Ising measure on the actual induced set \(S_n\), with the original nearest-neighbor coupling. There is no conditioning of its spins on exterior spins. Set
\[
\chi_n^{\rm in}(r)=\sum_{x\in\Lambda_r}g_n(x),
\quad
B_n^{\rm in}(r)=\sum_{x\in\Lambda_r}g_n(x)^2,
\quad
\mathcal B_n=\sum_{x\in S_n}g_n(x)^2.
\tag{SD4}
\]
All three quantities are zero when \(0\notin S_n\).

The following statements are proved here.

* **The original two-source normalization is retained.** For every \(a,b\in\Lambda_{n-1}\),
  \[
  \mathbf E^\varnothing K_n(a,b)
  =
  G(a,b)\,
  \mathbf P^{\{a,b\}}[a,b\in S_n],
  \tag{SD5}
  \]
  where the source set is interpreted by parity, so it is empty if \(a=b\). In particular,
  \[
  0\le G(a,b)-\mathbf E^\varnothing K_n(a,b)
  \le\sum_\zeta G(a,\theta_n^\zeta b).
  \tag{SD6}
  \]
  Also \(0\le K_n(a,b)\le G(a,b)\) for every realized domain.
* **The susceptibility and bubble survive in the same domain.** There is a finite model-dependent constant \(C\), independent of both scales, such that for every integer \(n\ge8\) and every real \(1\le r\le n/4\),
  \[
  0\le\chi(r)-\mathbf E^\varnothing\chi_n^{\rm in}(r)
  \le C\frac rn\,\chi(r),
  \tag{SD7}
  \]
  \[
  0\le B(r)-\mathbf E^\varnothing B_n^{\rm in}(r)
  \le C\frac rn\,B(r).
  \tag{SD8}
  \]
  These imply simultaneous retention of every sufficiently interior dyadic scale, without a logarithmic union-bound loss.
* **The complete Gaussian source keeps its original variance.** For every fixed real \(R\ge1\), put
  \[
  w_R(a)=e^{-|a|^2/(2R^2)},\quad
  X_R=\sum_a w_R(a)\sigma_a,\quad C_R=\mathbf E X_R^2,
  \]
  \[
  C_{n,R}=
  \left\langle
  \left(\sum_{a\in S_n}w_R(a)\sigma_a\right)^2
  \right\rangle_{S_n,\beta_c}.
  \tag{SD9}
  \]
  For every integer \(n\ge8R\),
  \[
  \boxed{
  0\le C_R-\mathbf E^\varnothing C_{n,R}
  \le C\frac Rn\,C_R.
  }
  \tag{SD10}
  \]
  The weights are used exactly as given. The comparison retains \(C_R\); it does not renormalize by the random surviving source mass or by \(C_{n,R}\).

These are retention estimates for a specific physical random domain. They supply no new strict susceptibility growth exponent and no positive-time allocation estimate. Section 7 identifies the separate boundary-response estimate that would turn this retained bubble into the lower bound missing after Batch 12.

## 2. Retained input and finite-current convention

The canonical finite-source current law \(\mathbf P^A\) is the weak limit of finite free current laws on an exhaustion. For a finite graph \(\Lambda\),
\[
Z_\Lambda^A=
\sum_{\partial\mathbf n=A}
\prod_{e\in E(\Lambda)}
\frac{\beta_c^{\mathbf n_e}}{\mathbf n_e!},
\qquad
\langle\sigma_a\sigma_b\rangle_\Lambda
=\frac{Z_\Lambda^{\{a,b\}}}{Z_\Lambda^\varnothing}.
\tag{SD11}
\]
The finite-source existence statement and this normalization are used in the scope stated in Duminil-Copin–Panis v2, Section 2.1. This is also an accepted canonical current input in the predecessor work. No stochastic monotonicity of current configurations in volume is assumed.

The reflected switching lemma of that paper, Lemma 2.3, is used on a finite domain symmetric under one specified reflection. Its complete combinatorial proof was read: conditioned on the folded multigraph, exchanging the ownership of every edge of a fixed path from a vertex to the plane is an involution. It preserves the full multiplicity weight after the binomial edge split and changes the source parity by \(\{b,\theta b\}\). No simultaneous finite-domain symmetry under all six offset reflections is asserted.

The physical estimates retained from [Batch 11 GO6, GO7, GO15–GO18](batch11-spatial-global-observers.md), with the cube/ball comparison already made in [Batch 12 RF6–RF8](batch12-spatial-reflected-flux.md), are
\[
G(z)\le C\frac{\chi(r)}{r^2|z|}
\quad(|z|\ge r\ge1),
\qquad
\chi(L)\le C(L/r)^2\chi(r)\quad(L\ge r\ge1),
\tag{SD12}
\]
\[
\lambda_R:=\sum_a w_R(a)G(a),\qquad
F_R(a):=\sum_b w_R(b)G(a-b)\le\lambda_R,
\]
\[
C_R\asymp R^3\lambda_R,\qquad
\lambda_R\asymp\chi(R).
\tag{SD13}
\]
Here \(|z|\) and the Gaussian norm are Euclidean; \(\chi\) in this manuscript uses cubes. Fixed norm inclusions and the sliding estimate justify (SD12)–(SD13) in this convention. Their spectral and MMS proofs are retained from the reviewed earlier manuscripts and are not rerun here.

We also retain fixed-dilation comparison for the nonnegative positive-definite kernel \(G^2\), [Batch 10 SP4–SP6](batch10-spatial-response-bridge.md):
\[
B(Lr)\le C_L B(r)
\quad(r\ge1,\ L\ge1\text{ fixed}).
\tag{SD14}
\]
Only this fixed-\(L\) statement is used. No bubble anti-concentration, strict relative lower growth, correlation exponent, or quantitative finite-size scaling premise enters the new proof.

## 3. Exact factorization on the common six-direction domain

We first prove (SD5). Keeping all six directions in the same domain matters: a formula for a single half-space survivor set would not suffice.

For an integer \(k\) sufficiently large compared with \(n\), restrict the physical current to \(E(\Lambda_k)\), form the six folded multigraphs from those restricted edges, and define \(S_{n,k}\) by the same rule as (SD2). Choose \(k\ge4n+4\), so all original and reflected edges incident to \(\Lambda_n\) that are needed below are present. Plane vertices are still declared connected to their respective planes. Thus \(S_{n,k}\subset\Lambda_{n-1}\). It is a function of finitely many physical edge counts.

Two deterministic properties hold whenever \(S_{n,k}=S\).

1. Every physical current edge from \(S\) to its complement has count zero. Indeed, if \(u\in S\), \(v\notin S\), and \(u\sim v\), then \(v\in\Lambda_n\). In at least one direction \(\zeta\), the vertex \(v\) reaches \(H_n^\zeta\). Both endpoints are on its closed interior side. A positive physical edge \(uv\) is present in that folded multigraph and would make \(u\) reach the same plane, a contradiction.
2. Once every current count outside \(E(S)\) is fixed, the event \(S_{n,k}=S\) is unchanged by any replacement of the counts on \(E(S)\). To see this for one direction, let \(R_\zeta\) be the set of vertices connected to its plane in the truncated folded multigraph. Every vertex of \(S\) lies outside \(R_\zeta\). Adding or deleting edges whose two endpoints lie in \(S\) cannot change \(R_\zeta\): no pre-existing path from an outside vertex to the plane can enter \(S\), and the added edges join only vertices outside the plane-connected set. Every physical edge of \(E(S)\) lies on the interior side of each of the six planes, so in every fold its two endpoints remain in \(S\). The same argument therefore holds simultaneously in all directions.

The second property includes arbitrary changes of internal parity. It is a statement about the connectivity event before imposing a current source constraint. It avoids an independence assumption about the six removal events.

Now work in any finite free graph \(\Lambda\) containing \(\Lambda_k\), not assumed to have any reflection symmetry. On the event \(S_{n,k}=S\), every cross-edge is zero by property 1. Source constraints therefore split between \(S\) and its complement. Property 2 makes the remaining event depend only on the exterior edge configuration. If \(a,b\in S\), the same nonnegative exterior weight \(W_{\Lambda,k}(S)\) gives
\[
Z_\Lambda^\varnothing[S_{n,k}=S]
=Z_S^\varnothing W_{\Lambda,k}(S),
\]
\[
Z_\Lambda^{\{a,b\}}[S_{n,k}=S]
=Z_S^{\{a,b\}} W_{\Lambda,k}(S).
\tag{SD15}
\]
In particular, the random partition function \(Z_S^\varnothing\) is retained and cancels exactly against the normalized finite-domain correlation. Summing over the finitely many \(S\subset\Lambda_{n-1}\) containing \(a,b\) yields
\[
\mathbf E_\Lambda^\varnothing
\!\left[
\mathbf1_{\{a,b\in S_{n,k}\}}
\langle\sigma_a\sigma_b\rangle_{S_{n,k}}
\right]
=
G_\Lambda(a,b)\,
\mathbf P_\Lambda^{\{a,b\}}[a,b\in S_{n,k}].
\tag{SD16}
\]
If \(a=b\), the same equations hold with an empty source set and the domain correlation equal to one.

For fixed \(n,k\), both observables in (SD16) are bounded functions of finitely many edge counts. Canonical finite-source weak convergence on the discrete finite-coordinate space therefore passes (SD16) to the infinite-volume current laws; \(G_\Lambda(a,b)\to G(a,b)\) on the same exhaustion.

Finally let \(k\to\infty\). Each folded connectivity event increases to its full-lattice event, since every connection to a plane has a finite path witness. Hence \(S_{n,k}\downarrow S_n\). Since all these sets are subsets of the one fixed finite cube \(\Lambda_{n-1}\), they eventually stabilize for every realization: each vertex eventually removed has a finite witness, and there are only finitely many such vertices. Both sides of (SD16) consequently converge by bounded convergence. This proves (SD5).

This two-stage limit first fixes the finite event, then exhausts the free-volume law, and only afterward enlarges the connectivity search. It requires neither continuity of an infinite connection event under weak convergence nor the absence of an infinite current cluster.

## 4. Reflected-source bounds and the two-source kernel loss

Fix \(a,b\in\Lambda_{n-1}\) and one of the six planes, writing \(\theta=\theta_n^\zeta\). Both vertices lie strictly on its interior side. Let \(E^\zeta\) be the event that at least one of \(a,b\) reaches this plane in the folded current.

On a finite graph symmetric under \(\theta\) and containing the relevant vertices, a current with distinct sources \(a,b\) has a path between them. Folding that path shows that \(a\) reaches the plane if and only if \(b\) does: a path remaining inside the half-space joins them directly in the fold, and a path leaving the half-space makes both reach the plane. The reflected switching lemma at \(b\) changes the sources to \(a,\theta b\). Under those sources, a source-connecting path must cross the plane. Therefore
\[
G_\Lambda(a,b)\,
\mathbf P_\Lambda^{\{a,b\}}(E^\zeta)
=G_\Lambda(a,\theta b).
\tag{SD17}
\]
When \(a=b\), use the vacuum-to-\(\{a,\theta a\}\) switch. A path under the switched source set must again reach the plane, so (SD17) holds in that case as well.

For clarity, only the upper inequality inherited from (SD17) is needed in infinite volume. Fix a finite search radius \(k\). The event that one of \(a,b\) reaches the plane using the edges from that finite search is contained in the full folded event for every sufficiently large finite graph symmetric under this one reflection. Pass to the canonical infinite-volume law with \(k\) fixed. Then enlarge \(k\); monotone convergence of the finite-path events gives
\[
G(a,b)\,\mathbf P^{\{a,b\}}(E^\zeta)
\le G(a,\theta b).
\tag{SD18}
\]
Different directions may use different symmetric exhaustions; all yield the same canonical free current laws. No common finite domain invariant under all six reflections is required. In particular, no equality of arbitrary infinite-volume source-connectivity events has been smuggled into (SD18).

The complement of \(\{a,b\in S_n\}\) is the union of these six events. Combining the union bound with (SD5) and (SD18) proves (SD6). Ordinary GKS volume monotonicity gives the deterministic bound \(K_n(a,b)\le G(a,b)\), completing all the assertions concerning the kernel.

As a special case,
\[
\mathbf P^\varnothing(0\notin S_n)
\le 6G(2ne_1).
\tag{SD19}
\]
The familiar origin-survival estimate is thus consistent with, but much weaker than, the two-source result.

## 5. Bubble retention and its simultaneous-scale form

Suppose \(1\le r\le n/4\). For \(x\in\Lambda_r\), every reflected point \(\theta_n^\zeta x\) is at Euclidean distance at least \(n\) from the origin. Applying (SD12) with reference radius \(r\) to (SD6) gives
\[
0\le G(x)-\mathbf E^\varnothing g_n(x)
\le C\frac{\chi(r)}{r^2n}
\quad(x\in\Lambda_r).
\tag{SD20}
\]
There are at most \(Cr^3\) lattice sites in the cube, proving (SD7).

For the bubble, the deterministic order \(0\le g_n(x)\le G(x)\) gives
\[
0\le G(x)^2-g_n(x)^2
=(G(x)-g_n(x))(G(x)+g_n(x))
\le 2G(x)(G(x)-g_n(x)).
\]
Taking expectations, summing, and using (SD20),
\[
0\le B(r)-\mathbf E^\varnothing B_n^{\rm in}(r)
\le C\frac{\chi(r)^2}{r^2n}
\le C\frac rn\,B(r).
\tag{SD21}
\]
The last inequality is ordinary cube Cauchy–Schwarz,
\(\chi(r)^2\le|\Lambda_r|B(r)\le Cr^3B(r)\).
It uses no anti-concentration estimate in the opposite direction. This proves (SD8).

Both losses are nonnegative random variables. Consequently, for \(0<\eta<1\),
\[
\mathbf P^\varnothing\!\left[
\chi_n^{\rm in}(r)<(1-\eta)\chi(r)
\ \text{or}\
B_n^{\rm in}(r)<(1-\eta)B(r)
\right]
\le \frac{Cr}{\eta n}.
\tag{SD22}
\]
The same coupling of all the domains and all scales is retained.

A useful consequence does not lose a factor of \(\log n\). Fix \(L\ge4\), \(n\ge L\), and let \(J\) be the largest nonnegative integer with \(2^J\le n/L\). By summing (SD22),
\[
\mathbf P^\varnothing\!\left[
\begin{array}{l}
\chi_n^{\rm in}(2^j)\ge(1-\eta)\chi(2^j),\\
B_n^{\rm in}(2^j)\ge(1-\eta)B(2^j)
\quad\text{for every }0\le j\le J
\end{array}
\right]
\ge1-\frac{C}{\eta L},
\tag{SD23}
\]
since \(\sum_{j=0}^J2^j/n\le2/L\). Thus the entire interior scale history is retained simultaneously with a controlled probability, rather than only one favorable scale.

In particular, for every \(\varepsilon\in(0,1)\), there are \(c_\varepsilon>0\) and \(n_\varepsilon<\infty\) such that
\[
\boxed{
\mathbf P^\varnothing[
\mathcal B_n\ge c_\varepsilon B(n)]\ge1-\varepsilon
\quad(n\ge n_\varepsilon).
}
\tag{SD24}
\]
Indeed, fix \(\eta=1/2\) and choose \(L\) so that the error in (SD23) is at most \(\varepsilon\). At the largest permitted dyadic radius, \(2^J>n/(2L)\). Fixed-dilation comparison (SD14) gives \(B(2^J)\ge c_LB(n)\), and \(\mathcal B_n\ge B_n^{\rm in}(2^J)\). Enlarging \(n_\varepsilon\) handles the integer starting range.

In particular \(\mathbf E^\varnothing\mathcal B_n\asymp B(n)\), since \(\mathcal B_n\le B(n)\) deterministically and (SD24) with \(\varepsilon=1/2\) gives the opposite mean bound. The already adopted critical divergence of \(B(n)\) implies \(\mathcal B_n\to\infty\) in probability. If the credited logarithmic bound RF11 is included, (SD24) also gives a logarithmically growing lower bound in probability. Those critical bubble facts retain their earlier source attribution; the new assertion is survival in this actual random domain.

There is also an elementary conditional graph interpretation. Given \(S_n\) with \(0\in S_n\), take two independent sourceless currents on the ordinary finite free graph \(S_n\). The usual finite switching identity gives
\[
\mathbf P_{S_n}^{\varnothing,\varnothing}
[0\longleftrightarrow x\text{ in }\mathbf m_1+\mathbf m_2]
=\langle\sigma_0\sigma_x\rangle_{S_n}^2.
\tag{SD25}
\]
Indeed, switching a path from \(0\) to \(x\) changes both empty source sets into \(\{0,x\}\); under the latter pair, the connection is forced. The total weights are \((Z_{S_n}^{\{0,x\}})^2/(Z_{S_n}^\varnothing)^2\). Thus \(\mathcal B_n\) is the conditional expected size of this auxiliary double-vacuum cluster of the origin. This interpretation keeps the random finite-domain partition functions and does not replace those internal currents by independent copies on the full lattice.

## 6. The original full Gaussian source

Extend \(K_n\) by zero outside \(S_n\times S_n\), as in (SD3). All terms are nonnegative and \(K_n\le G\), so Tonelli gives
\[
0\le C_R-\mathbf E^\varnothing C_{n,R}
=
\sum_{a,b}w_R(a)w_R(b)
\bigl[G(a,b)-\mathbf E^\varnothing K_n(a,b)\bigr].
\tag{SD26}
\]
This identity retains the full original \(C_R\), although \(S_n\) is finite.

Let \(D=\Lambda_{n/4}\) and assume \(n\ge8R\). For \(a,b\in D\), every vector \(a-\theta_n^\zeta b\) has Euclidean norm at least \(3n/2\). Apply the source-free tail bound (SD12) at reference radius \(R\), together with \(\chi(R)\asymp\lambda_R\):
\[
G(a,\theta_n^\zeta b)
\le C\frac{\lambda_R}{R^2n}.
\]
The inner part of (SD26), by (SD6), is at most
\[
C\frac{\lambda_R}{R^2n}
\left(\sum_a w_R(a)\right)^2
\le C\frac{\lambda_R R^4}{n}
\le C\frac Rn\,C_R.
\tag{SD27}
\]
Here \(\sum_aw_R(a)\le CR^3\) and (SD13) were used.

For the terms with at least one endpoint outside \(D\), discard \(K_n\) and use \(F_R(a)\le\lambda_R\):
\[
\sum_{\{a\notin D\text{ or }b\notin D\}}
w_R(a)w_R(b)G(a,b)
\le2\lambda_R\sum_{a\notin D}w_R(a).
\tag{SD28}
\]
If \(a\notin D\), then \(|a|>n/4\), so
\[
w_R(a)
\le e^{-n^2/(64R^2)}
e^{-|a|^2/(4R^2)}.
\]
Summing the latter Gaussian gives
\[
\sum_{a\notin D}w_R(a)
\le CR^3e^{-n^2/(64R^2)}.
\tag{SD29}
\]
Thus (SD28) is at most \(CC_Re^{-n^2/(64R^2)}\). The exponential is bounded by a constant times \(R/n\) for \(n/R\ge8\). Together with (SD27), this proves (SD10).

For completeness, a high-probability form follows without any extra tail assumption:
\[
\mathbf P^\varnothing[
C_{n,R}<(1-\eta)C_R]
\le C\frac{R}{\eta n}
\quad(0<\eta<1,\ n\ge8R).
\tag{SD30}
\]
The comparison concerns the ordinary source variance in the random surviving graph. It is not a conditional second moment of the full spin source given the current, and it is not a statement about a Gaussian observation posterior. No such identification is used.

## 7. What remains to turn retention into a reflected-flux lower bound

Define the origin boundary response in the same finite domain:
\[
\Phi_n=
\beta_c\mathbf1_{\{0\in S_n\}}
\sum_{\substack{x\in S_n,\ y\notin S_n\\y\sim x}}
\langle\sigma_0\sigma_x\rangle_{S_n,\beta_c}.
\tag{SD31}
\]
The sum includes physical nearest-neighbor edges, and all its endpoints lie in \(\Lambda_n\) because \(S_n\subset\Lambda_{n-1}\).

The sharpness input in Duminil-Copin–Panis gives
\[
\Phi_n\ge\tfrac12\mathbf1_{\{0\in S_n\}}.
\]
Their boundary decomposition and Lemma 2.5 also give
\[
\mathbf E^\varnothing\Phi_n
\le6\beta_c\mathcal F_n,
\tag{SD32}
\]
where \(\mathcal F_n\) is precisely the ordered internal-edge reflected functional RF2.

To keep the direction and the random domain explicit, each boundary vertex \(y\notin S_n\) fails at least one of the six plane-avoidance conditions. Sum over those directions, enlarge \(S_n\) to \(S_n^\zeta\cap\Lambda_{n-1}\), and use GKS for its ordinary finite-domain correlation. Drop the stronger origin-survival indicator in favor of the enlarged-domain indicator. Lemma 2.5 bounds each resulting expected directional expression by the corresponding \(\mathcal F_n^\zeta\). Cubic symmetry makes the six values equal to \(\mathcal F_n\), proving (SD32). This is the credited Duminil-Copin–Panis comparison, not a newly claimed switching lower bound.

The new retention theorem makes a stronger, concrete sufficient physical target available:
\[
\mathbf E^\varnothing\Phi_n
\ge a\,\mathbf E^\varnothing\mathcal B_n
\quad\text{for all sufficiently large }n,
\qquad a>0.
\tag{SD33}
\]
If (SD33) were proved, (SD24) and (SD32) would give \(\mathcal F_n\ge cB(n)\), and the already reviewed Batch 12 theorem would imply the strict uniform relative susceptibility growth. Equation (SD33) is **not proved** here. The present argument does not provide a reverse comparison in (SD32), so (SD33) is not asserted equivalent to the desired flux bound.

One potentially more geometric sufficient assertion is
\[
\mathbf P^\varnothing[
\Phi_n\ge a\mathcal B_n]\ge p
\quad\text{eventually},
\qquad a,p>0.
\tag{SD34}
\]
Choose \(\varepsilon=p/2\) in (SD24). On an event of probability at least \(p/2\), both \(\Phi_n\ge a\mathcal B_n\) and \(\mathcal B_n\ge c_{p/2}B(n)\) then hold. Hence \(\mathbf E\Phi_n\ge (ap/2)c_{p/2}B(n)\). This proves that (SD34) would also suffice. It is a statement about the boundary response of the one actual current-generated finite domain, with no independent deletion or changed coupling approximation.

Conversely, along any sequence for which
\(\mathcal F_n/B(n)\to0\), the retained-bubble result implies
\[
\frac{\Phi_n}{\mathcal B_n}\longrightarrow0
\quad\text{in }\mathbf P^\varnothing\text{-probability},
\tag{SD35}
\]
where the ratio is defined as zero if \(\mathcal B_n=0\), in which case \(\Phi_n=0\) as well. To prove this, fix \(t,\varepsilon>0\). Equations (SD24), (SD32), and Markov give
\[
\mathbf P^\varnothing[
\Phi_n/\mathcal B_n>t]
\le\varepsilon+
\frac{6\beta_c\mathcal F_n}
{t\,c_\varepsilon B(n)}
\]
for all sufficiently large \(n\). First take the limit along the sequence and then let \(\varepsilon\downarrow0\). Thus any endpoint degeneration through this route must coexist with an unbounded surviving internal double-current cluster mass and a small boundary response per unit of that mass. Loss of most of the bubble under this precise domain erasure cannot explain it.

## 8. Development boundary and remaining obligation

The attempted strengthening began at the actual random-set step of the Duminil-Copin–Panis proof. Reweighting only its sharpness lower bound by a separately sampled full-lattice bubble would change the law and does not yield (SD33). A valid insertion must keep the current determining \(S_n\) and the ordinary partition function inside that domain. Sections 3–6 accomplish that retention, including the common six-direction set, the finite-source normalizer, simultaneous interior scales, and the untruncated Gaussian source.

Three tempting extra steps are not taken. The six plane-connection events are dependent. A lower bound for the internal bubble does not itself strengthen the sharpness boundary response. The internal double-vacuum cluster in (SD25) is sampled on \(S_n\), not on the full lattice; replacing its conditional correlations by unconditional propagators in a product has not been justified.

The source versions and exact read scope are recorded in [the development note](../msg/batch13-spatial-development-note.md). The original reflected-flux equivalence and spectral endpoint calibration remain at their frozen Batch 12 versions and are not reproved. All new assertions SD5–SD10, SD15–SD30, and the stated implications SD33–SD35 require separate full nonparticipant review.

No part of this manuscript proves the original pure-power normalization, all-mesh distributional and Schwartz-moment limit, non-Gaussian continuum law, full OS package, smooth normalized separated kernels, or Möbius covariance. Its physical contribution is quantitative control of what the specific reflected-current random domain retains, together with a sharply separated remaining boundary-response target.

