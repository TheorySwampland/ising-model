# Thermal integration of the four-leg source response

Date: 2026-10-08. This note addresses the actual four fixed, nonnegative, pairwise disjoint smooth legs in [collective-response-transfer.md](../work/collective-response-transfer.md). It does not replace them by a same-source fourth cumulant. The local star response has an exact integrated consequence, but the full-current and the stronger parity-only Hölder comparisons both exhaust their source-mass budget before this consequence forces a fixed fractional loss. A separate finite lemma identifies vertex pivotality as the quantity needed to repeat the star argument at intermediate sites.

The inherited [current Hölder proof](../../critical-3d-ising-conformal-limit/work/current-holder-transfer.md), [exact tilt-budget audit](../../critical-3d-ising-conformal-limit/work/current-tilt-budget.md), and [parity comparison](../../critical-3d-ising-conformal-limit/work/parity-holder-transfer.md) were read in full. Their general comparison mechanisms are credited reuse. The extension here keeps four different source profiles, derives their actual rarity budget from the source-star estimate, and applies the obstruction to a specified source-window thermal path. The [CJN-free repair](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cjn-free-response-repair.md) and [monotonicity source audit](../../critical-3d-ising-conformal-limit/work/cumulant-monotonicity-audit.md) were also read. No coupling monotonicity of a fourth cumulant is assumed.

## Source-window path

Put \(R=a^{-1}\), \(w_{i,R}(x)=b_Rf_i(x/R)\), and

\[
M_i=\sum_xw_{i,R}(x)\sigma_x,\qquad
C_{ij}(s)=\langle M_iM_j\rangle_{K_s},\qquad
\mathfrak D(s)=-\kappa_{K_s}(M_1,M_2,M_3,M_4).
\tag{1}
\]

All weights, including \(b_R\), are held fixed. Let \(W_R\) contain exactly the bonds incident to the nonzero lattice weights of \(f_3\). Since \(f_3\) is a fixed nonzero nonnegative smooth function with compact support,

\[
|W_R|\asymp R^3.
\tag{2}
\]

There is also a lattice ball of radius \(cR\) entirely inside the scaled positive set \(\{x\in\mathbb Z^3:f_3(x/R)>0\}\). Weaken every bond of \(W_R\) from \(\beta_c\) to \(\beta_c-s\), leaving all other bonds at \(\beta_c\). Write this coupling vector as \(K_s\). Work first in a finite free box containing the weights and the whole window.

For every \(x\) with \(w_{3,R}(x)>0\), all six incident bonds have the same coupling \(\beta_c-s\). The source-star lemma, followed by GKS and separate summation of the source weights, therefore gives

\[
-\frac{d}{ds}C_{34}(s)
\ge \frac{12}{\sinh(12(\beta_c-s))}C_{34}(s),
\qquad 0\le s<\beta_c.
\tag{3}
\]

Integration is exact at the level of the comparison function:

\[
\boxed{
\frac{C_{34}(s)}{C_{34}(0)}
\le \frac{\tanh(6(\beta_c-s))}{\tanh(6\beta_c)}.
}
\tag{4}
\]

Consequently the certified lower bound on the fractional loss is

\[
\frac{C_{34}(0)-C_{34}(s)}{C_{34}(0)}
\ge L_*(s):=
1-\frac{\tanh(6(\beta_c-s))}{\tanh(6\beta_c)}.
\tag{5}
\]

On \(0\le s\le\beta_c/2\), \(L_*(s)\asymp s\), with constants depending only on \(\beta_c\). For example, \(s=\beta_c/2\) certifies the fixed positive fraction \(1-\tanh(3\beta_c)/\tanh(6\beta_c)\). Equation (5) is a lower bound on the actual loss. It is not an upper bound, and it does not show that the actual response is of order \(s\).

## Exact mixed current mass

For a finite free graph and positive couplings, let

\[
w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_J=\sum_{\partial n=\varnothing}w_J(n).
\]

This is the sourceless current partition function, equal to the spin partition function divided by \(2^{|V|}\). Consider the positive measure on four source labels and two currents with weights

\[
\prod_{i=1}^4w_{i,R}(x_i)\,w_J(n)w_J(m),
\qquad \partial n=x_1x_2,\quad\partial m=x_3x_4.
\]

Its total mass and its mass on the event \(\mathcal E=\{x_1\leftrightarrow x_3\text{ in }n+m\}\) are

\[
\mathcal A(J)=Z_J^2C_{12}(J)C_{34}(J),\qquad
I(J)=\frac12Z_J^2\mathfrak D(J).
\tag{6}
\]

The second identity is the standard four-source switching formula. The normalized event probability is therefore exactly

\[
\boxed{p(J)=\frac{\mathfrak D(J)}{2C_{12}(J)C_{34}(J)}.}
\tag{7}
\]

There is no small fixed-source denominator and no extraction of a mixed polynomial coefficient from a same-source estimate. The two source-current sums in (6) factor, with the first using \(w_1w_2\) and the second using \(w_3w_4\).

For comparison, positivity of the coefficients of \(I(J)\) alone gives the elementary multiplicative bound

\[
\mathfrak D(K_s)
\le \left(\frac{Z_{K_0}}{Z_{K_s}}\right)^2\mathfrak D(K_0)
\le e^{2s|W_R|}\mathfrak D(K_0).
\tag{8}
\]

This uses \(I(K_s)\le I(K_0)\), and the partition ratio bound follows from the range of the changed spin energy. Keeping the displayed exponential factor bounded requires \(s=O(R^{-3})\). The inherited Hölder method improves on this crude budget, so (8) is not presented as the strongest available transport.

## Exact Hölder obstruction

Fix \(0<s\le\beta_c/2\), put

\[
\lambda=\log\frac{\beta_c}{\beta_c-s},\qquad
J_e(t)=
\begin{cases}
\beta_ce^{-t\lambda},&e\in W_R,\\
\beta_c,&e\notin W_R,
\end{cases}
\qquad t\ge0,
\tag{9}
\]

and define

\[
B(t)=\log\frac{\mathcal A(J(t))}{\mathcal A(J(0))},
\qquad \ell=-\log p(J(0)).
\]

The endpoint is \(J(1)=K_s\). Under the normalized source-current measure at \(J(t)\), write

\[
T=\lambda\sum_{e\in W_R}(n_e+m_e),\qquad
\nu_t=\mu_{J(t)}/\mathcal A(J(t)).
\]

This is an exponential family, with

\[
B'(t)=-\mathbb E_{\nu_t}T,\qquad
B''(t)=\operatorname{Var}_{\nu_t}(T),\qquad
\mathcal H(t):=D_{\rm KL}(\nu_t\Vert\nu_0)=tB'(t)-B(t).
\tag{10}
\]

In particular, \(\mathcal H'(t)=tB''(t)\ge0\) and \(\mathcal H(1)=\int_0^1tB''(t)\,dt\). Hölder applied to the fixed event \(\mathcal E\) gives, for every \(q>1\),

\[
p(K_s)\le\mathcal C(q):=
\exp\!\left[-\left(1-\frac1q\right)\ell+
\frac{B(q)}q-B(1)\right].
\tag{11}
\]

The exact optimization, before imposing a curvature upper estimate, obeys

\[
\frac{d}{dq}\log\mathcal C(q)
=\frac{\mathcal H(q)-\ell}{q^2}.
\]

Thus

\[
\boxed{\mathcal H(1)\ge\ell
\quad\Longrightarrow\quad
\inf_{q>1}\mathcal C(q)=1.}
\tag{12}
\]

Every bound in (11) is then at least one, and its infimum as \(q\downarrow1\) is one. The only conclusion is the ordinary \(p(K_s)\le1\), or \(\mathfrak D(K_s)\le2C_{12}(s)C_{34}(s)\).

To lower-bound the actual entropy, condition on both full current parity vectors and on the four source labels. All edge magnitudes become independent Poisson-weighted variables conditioned to their prescribed parity. Their variances at coupling \(k>0\) are

\[
v_{\rm even}(k)=k\tanh k+k^2\operatorname{sech}^2k,
\qquad
v_{\rm odd}(k)=k\coth k-k^2\operatorname{csch}^2k.
\tag{13}
\]

Both are strictly positive: their distributions each give positive mass to at least two integers. Let \(v_*>0\) be their common minimum on \([\beta_c/2,\beta_c]\). This interval contains every changed coupling of \(J(t)\), \(0\le t\le1\). Conditional variance, the two currents, and then (10) give

\[
B''(t)\ge2v_*|W_R|\lambda^2,
\qquad
\boxed{\mathcal H(1)\ge v_*|W_R|\lambda^2\ge cR^3s^2.}
\tag{14}
\]

The source-label weights are constant under this conditioning. In particular, this proof applies to (6) without replacing \(M_1M_2\) or \(M_3M_4\) by a square.

## Critical rarity budget

After taking the free-box limit at fixed \(R\), retain the exact source-star contraction from the collective-response note. Put \(F_i(z)=\langle M_i\sigma_z\rangle_{K_0}\) and \(m_{12}=\min_{z:w_{3,R}(z)>0}F_1(z)F_2(z)\). The critical pointwise lower bound gives \(F_i(z)\ge cb_RR\) on this bounded physical region, while the infrared upper bound gives \(C_{12}(0)\le Cb_R^2R^5\). Hence

\[
\mathfrak D(0)\ge2\sum_z w_{3,R}(z)F_1(z)F_2(z)F_4(z)
\ge2m_{12}C_{34}(0),
\qquad
m_{12}\ge cb_R^2R^2.
\tag{15}
\]

Canceling \(C_{34}(0)\) before estimating any remaining factor proves that the actual mixed-source event obeys

\[
\boxed{p(K_0)\ge\frac{m_{12}}{C_{12}(0)}\ge cR^{-3},\qquad
\ell\le3\log R+C.}
\tag{16}
\]

The common field normalization cancels. In particular, (16) holds at the requested \(b_R=c_0R^{\Delta-3}\), without assuming existence of a scaling limit or a critical exponent.

Combining (12), (14), and (16), the exact full-current Hölder certificate is trivial for every sufficiently large \(R\) whenever

\[
\boxed{\frac{R^3s_R^2}{\log R}\longrightarrow\infty,
\qquad 0<s_R\le\beta_c/2.}
\tag{17}
\]

It is already trivial at \(s=\beta_c/2\), where (5) guarantees a fixed fractional loss. Conversely, the range in which the comparison could remain nontrivial satisfies \(s\lesssim R^{-3/2}\sqrt{\log R}\), with a sufficiently large fixed implicit threshold. There the particular lower-loss certificate in (5) is at most

\[
L_*(s)=O(R^{-3/2}\sqrt{\log R})\longrightarrow0.
\tag{18}
\]

This bounds the guaranteed expression \(L_*\), not the actual correlation loss. It also does not assert that the Hölder certificate is useful throughout the smaller range.

Even a hypothetical repeated-shell estimate \(-\partial_s\log C_{34}(s)\ge cR\), uniform over this path, would yield only the guaranteed expression \(1-e^{-cRs}\). Within the potentially nontrivial range just described, that expression is \(O(R^{-1/2}\sqrt{\log R})\to0\). Thus linear distance amplification alone would not repair this pairing of response and transport. For a uniform logarithmic-rate lower estimate \(\Gamma_R\) to guarantee a fixed loss inside this budget, its size would need to be at least order \(R^{3/2}/\sqrt{\log R}\). No such critical lower bound is proved here.

## Parity-only strengthening

The failure in (17) is not only an artifact of independent even current magnitudes. The stronger inherited parity comparison has the same obstruction for these four legs.

Write \(\tau_e=\tanh J_e\), \(Z_J^A=(\prod_e\cosh J_e)\widehat Z_\tau^A\). The positive source-label and two-parity measure now has total mass

\[
\widehat{\mathcal A}(\tau)
=(\widehat Z_\tau^\varnothing)^2C_{12}(J)C_{34}(J).
\tag{19}
\]

The two factors \(\prod_e\cosh J_e\) cancel exactly. Conditional on the parities, an edge is forced into the union support if either parity is odd; if both are even, it is independently present with probability \(\tau_e^2\). Common uniform variables therefore make the connection event decrease under weakening. Hölder after this coupling gives exactly the form (11), with

\[
\widehat\lambda=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},
\quad \tau_e(t)=\tau_e(0)e^{-t\widehat\lambda}\ (e\in W_R),
\quad \widehat B(t)=\log\frac{\widehat{\mathcal A}(\tau(t))}
{\widehat{\mathcal A}(\tau(0))}.
\tag{20}
\]

Here the initial event probability and \(\ell\) are still exactly (7) and (16). The path in (20) differs from (9), but has the same endpoint and \(\widehat\lambda\asymp s\).

For completeness, the required cycle cost can be reconstructed locally. A domino made from two neighboring square plaquettes has seven edges and a two-dimensional cycle space. Condition on the source labels and all exterior parities. Each current has exactly four feasible internal configurations, forming an affine cycle-space coset. Their occupation counts cannot all coincide: if toggling each plaquette separately preserves the count, each has two occupied edges, so their six-edge symmetric difference has either two or four occupied edges; toggling that cycle changes the count by two. Thus two configurations have count difference at least two.

All changed edge parameters along \(0\le t\le1\) satisfy \(\tau_e(t)\ge\tau_{\min}:=\tanh(\beta_c/2)>0\). Each of the four conditional configuration probabilities is at least \(\tau_{\min}^7/4\), so the conditional count variance is at least \(\tau_{\min}^{14}/4\). The ball in the scaled lattice positive set of \(f_3\) contains \(cR^3\) vertex-disjoint dominoes, all of whose edges belong to \(W_R\). Given all exterior parities and labels, their fibers are independent, for each of the two currents. Consequently

\[
\widehat B''(t)\ge cR^3\widehat\lambda^2,
\qquad
\widehat{\mathcal H}(1)=\int_0^1t\widehat B''(t)\,dt
\ge cR^3s^2.
\tag{21}
\]

Equations (12), (16), and (17) therefore apply to this stronger parity-only comparison as well. The exact positive-measure composition argument in the inherited tilt-budget note also applies: finite sequential or nonuniform steps with the same source-mass information cannot beat the optimized direct comparison to this fixed endpoint. Its proof uses joint log-convexity and the affine barycenter of the extrapolated Hölder parameters; in the parity version the weakening events are nested. This does not cover a different endpoint, a random path depending on sampled currents, or an estimate using new information about the connection event.

The separate parity-plus-support entropy floor in the inherited note is not imported. Its displayed even-parity lower bound uses positivity of the same-source spin observable \(M^2\). The corresponding mixed observable \(M_1M_2\) is not pointwise nonnegative, so that specific proof does not automatically apply here. The domino proof above only fixes positive source-label weights and is unaffected by this issue.

## Intermediate star and pivotality

There is a finite extension of the local star calculation which specifies exactly what an intermediate site contributes. Let \(x,y,v\) be distinct vertices of a finite free ferromagnetic graph. All edges incident to \(v\) have coupling \(\beta>0\), and \(\deg(v)\le d\). Other couplings are arbitrary finite and nonnegative. Define the FK event

\[
\mathcal P_v(x,y)=
\{x\leftrightarrow y\text{ in }\omega,
\quad x\not\leftrightarrow y\text{ in }\omega\setminus\{v\}\}.
\]

Then, with \(c_d(\beta)=2d/\sinh(2d\beta)\),

\[
\boxed{
\sum_{e\ni v}\partial_{K_e}G(x,y)
\ge2c_d(\beta)\,\phi_K(\mathcal P_v(x,y)).
}
\tag{22}
\]

To prove it, condition on all FK edges outside the star of \(v\), and write \(m_C\) for the number of its neighbors in exterior cluster \(C\). The actual exterior marginal has density proportional to \(\prod_C\cosh(\beta m_C)\), and its logarithmic score, up to a constant, is \(h_\beta=\sum_Cm_C\tanh(\beta m_C)\). If \(x,y\) lie in the same exterior cluster, their conditional connectivity \(f_\beta\) is one. Otherwise,

\[
f_\beta=\tanh(\beta m_{C_x})\tanh(\beta m_{C_y}).
\tag{23}
\]

These formulas follow by the same collapsed-star FK sum as the endpoint lemma. Both \(f_\beta\) and \(h_\beta\) increase when exterior edges open, including when the \(x\)- and \(y\)-clusters merge. Positive association of the actual FK marginal gives

\[
\partial_\beta G(x,y)
=\mathbb E[\partial_\beta f_\beta]
+\operatorname{Cov}(f_\beta,h_\beta)
\ge\mathbb E[\partial_\beta f_\beta].
\]

On distinct exterior clusters, each nonzero hyperbolic tangent factor has logarithmic derivative at least \(c_d(\beta)\). The derivative in (23) is therefore at least \(2c_d(\beta)f_\beta\); when one contact count is zero, the undivided inequality is zero on both sides. On coincident exterior clusters it is zero. Averaging identifies the remaining term with \(\phi_K(\mathcal P_v(x,y))\), proving (22).

Let \(S\) be any set of intermediate vertices, each of degree at most \(d\), whose incident bonds all have coupling \(\beta\), and let \(E(S)\) contain all those bonds. Each edge belongs to at most two stars. GKS therefore yields

\[
\boxed{
\sum_{e\in E(S)}\partial_{K_e}G(x,y)
\ge c_d(\beta)G(x,y)
\mathbb E_{\phi_K}\!\left[N_S^{\rm piv}\mid x\leftrightarrow y\right],
\quad
N_S^{\rm piv}=\sum_{v\in S}\mathbf1_{\mathcal P_v(x,y)}.
}
\tag{24}
\]

If \(G(x,y)=0\), use the unconditioned sum form of (24). For a distinguished source \(v=x\), deletion removes the endpoint, and the original one-factor star proof yields \(c_dG(x,y)\). At an intermediate site the extra factor is vertex pivotality. Crossing many shells or visiting many sites does not imply many vertex-pivotal sites. Multiplying (24) by the nonnegative separate source weights and summing is valid, but no growing critical lower bound on the resulting conditional pivotal count has been established.

## Limit and scope

All current, parity, and entropy calculations can be kept in finite free boxes. At fixed \(R,s,t\), the partition ratio is a bounded local Gibbs tilt; \(C_{12}\), \(C_{34}\), and \(\mathfrak D\) are finite source sums. Their free-box limits therefore exist. The variance lower constants in (14) and (21) are independent of the outer box. The critical lower estimate in (15) is used only after this limit, not uniformly near finite-volume boundaries. Equivalently, for each fixed \(R\), sufficiently large free boxes have \(\ell\le3\log R+C+1\), which suffices for the strict asymptotic condition (17). Only then is \(R\to\infty\) taken.

The concrete conclusion is a failure of the specified response-plus-Hölder certificate: the star-driven fixed fractional loss lies beyond the available exact mixed-source current and parity budgets. This is neither an upper bound on the actual thermal response nor a non-Gaussianity theorem. Event-dependent current comparison or a sufficiently large critical pivotal response could lie outside this obstruction. The later [clock theorem](../work/signed-energy-product.md) independently proves coupling monotonicity of the fourth deficit; it does not change this calculation for the specified Hölder-transfer mechanism. Response paths using that new monotonicity are a separate available route.

An independent child reconstructed and checked the mixed mass (6), the exact entropy criterion, both conditional-variance floors, the integrated star bound, and the intermediate-pivotal lemma, then read the complete draft. The child separately checked the final sharper \(3\log R\) budget in (16), which cancels \(C_{34}\) before applying the two-point estimates. The coordinating parent independently checked (22)–(24). No numerical calculation or continuum exponent estimate is used as proof evidence.
