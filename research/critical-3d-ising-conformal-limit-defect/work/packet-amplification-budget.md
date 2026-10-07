# A scale budget for positive packet amplification

Research date: 2026-10-08. All four sources remain fixed nonzero nonnegative smooth functions with pairwise disjoint compact supports. The background remains the homogeneous three-dimensional nearest-neighbor critical free state. Packet sizes, packet counts, hierarchy depth, and auxiliary hub locations may depend on the mesh, but the original source weights are counted at most once.

## Result

Write

\[
w_{a,i}(x)=b_a f_i(ax),\qquad
M_{a,i}=\sum_xw_{a,i}(x)\sigma_x,\qquad
V_{a,i}=\langle M_{a,i}^2\rangle,\qquad
\mathcal V_a=\sqrt{\prod_{i=1}^4V_{a,i}},
\]

where \(b_a>0\) is arbitrary. Let \(\mathfrak D_a=-\kappa(M_{a,1},M_{a,2},M_{a,3},M_{a,4})\). The strongest positive packet certificate formed from source-root stars is

\[
\mathcal S_a^*
=2\sum_{\mathbf x}\left(\prod_iw_{a,i}(x_i)\right)
\max_{1\le i\le4}\prod_{j\ne i}G(x_i,x_j).
\tag{1}
\]

Allowing an arbitrary auxiliary lattice hub gives the larger exact envelope

\[
\mathcal H_a^*
=2\sum_{\mathbf x}\left(\prod_iw_{a,i}(x_i)\right)
\sup_{z\in\mathbb Z^3}\prod_{i=1}^4G(x_i,z).
\tag{2}
\]

Both are valid lower certificates, and

\[
\mathfrak D_a\ge\mathcal H_a^*\ge\mathcal S_a^*\ge0.
\tag{3}
\]

Their actual critical-state yields satisfy

\[
\boxed{
\frac{\mathcal S_a^*}{\mathcal V_a}\le Ca,
\qquad
\frac{\mathcal H_a^*}{\mathcal V_a}
\le C\frac{\chi_R}{R^3}
\le Ca,\qquad R\asymp a^{-1},
}
\tag{4}
\]

Here \(\chi_R=\sum_{\|x\|_\infty\le R}G(0,x)\) is the truncated susceptibility of the infinite critical state. The hub estimate uses MMS comparison and the ordinary infrared upper bound; no susceptibility lower estimate is needed. No critical exponent, pure-power normalization, field tightness, or unique scaling limit is assumed in (4).

Thus arbitrary positive packet refinement and arbitrary hub selection cannot make these certificates stay positive after standardization. If the proposed field has uniformly bounded probe variances along a candidate subsequence, their absolute values also vanish there. Equation (4) upper-bounds the two displayed certificates, not the actual fourth deficit.

The newly proved source-window response lower bound has the same limitation even if its dilution error is discarded entirely: every optimized lower output that uses only that response seed lies below the corresponding source-star budget. This is proved below, without estimating an unknown critical response by its lower bound from above.

## Exact packet budget

For a source tuple \(\mathbf x\), put

\[
W_a(\mathbf x)=\prod_iw_{a,i}(x_i),\qquad
Q(\mathbf x)=-U_4(\mathbf x),\qquad
L_z(\mathbf x)=2\prod_iG(x_i,z).
\]

The finite hub inequality is

\[
Q(\mathbf x)\ge L_z(\mathbf x)\quad\hbox{for every }z.
\tag{5}
\]

Its proof is given in the next section. A general positive use of these seeds has the form

\[
\mathcal C_a(q)=\sum_{\mathbf x,z}q_z(\mathbf x)L_z(\mathbf x),
\qquad q_z(\mathbf x)\ge0,\qquad
\sum_zq_z(\mathbf x)\le W_a(\mathbf x).
\tag{6}
\]

Equation (5) and nonnegativity imply \(\mathfrak D_a\ge\mathcal C_a(q)\). Pointwise maximization of (6) gives exactly \(\sup_q\mathcal C_a(q)=\mathcal H_a^*\). Restricting the hub to the four source sites gives \(\mathcal S_a^*\). Singleton packets realize the maximizing choices; an approximating maximizer would also suffice. The infrared bound makes the hub product tend to zero at spatial infinity, so a maximum exists for each fixed tuple with a nonzero product.

Every nonnegative source partition \(w_{a,i}=\sum_\alpha w_{a,i,\alpha}\) satisfies

\[
\sum_{\alpha_1,\ldots,\alpha_4}
\prod_iw_{a,i,\alpha_i}(x_i)=W_a(\mathbf x).
\tag{7}
\]

Choosing a hub independently for each packet therefore produces a budget of the form (6). A hierarchy of positive refinements also does: at each node, child source mass must sum pointwise to at most the parent mass. Induction preserves (6), and monotone convergence handles countably many leaves. Hub selection may use the original correlation functions or external randomness, provided the same mass bound holds.

Normalizing a small packet does not change this accounting. Multilinearity restores the product of the four packet normalization factors when its cumulant is inserted into the original four-source cumulant. Adding full parent and child certificates without reducing their coefficients counts the same tuple more than once. A random partition depending on sampled spins or currents needs a separate conditional identity; deterministic packet linearity does not authorize that additional operation.

This specifies the entire method class controlled by (4). It does not exclude new inequalities that exploit simultaneous hub occupations, signed cancellations, or a different collective event.

The subsequent [current-localization theorem](current-localization.md) supplies such a simultaneous-occupation inequality. It bounds the probability that the physical two-current collision component contains a specified hub, then permits summation over hubs. Converting its occupation first moment into the collision probability retains the expected occupation conditional on collision as a divisor. This is an additional identity beyond the positive packet budget; no critical-scale bound on that divisor is inferred from (4).

## The arbitrary-hub seed

For hubs distinct from the four source sites, (5) also follows directly from the previously reviewed [one-pivot allocation inequality, equation (14)](allocation-collective-lower.md), using four point-source profiles. At a source site it reduces to the credited source-root inequality. The following independent positive-field derivation records the classical correlation input explicitly.

For a finite zero-field ferromagnetic graph, introduce a nonnegative magnetic field only at \(z\). The positive-field four-replica inequality is

\[
\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle_h
-\sum_{\mathrm{pairings}}\langle\sigma_i\sigma_j\rangle_h
                              \langle\sigma_k\sigma_\ell\rangle_h
+2\prod_{i\in\{a,b,c,d\}}\langle\sigma_i\rangle_h
\le0.
\tag{8}
\]

A direct finite proof, including the coefficients and repeated-coordinate convention, is reconstructed in [hub-current-bound.md](../msg/hub-current-bound.md). It uses the Hadamard transform of four spin replicas. The one-site transformed monomials vanish unless their four coordinate parities agree. Their expectation is nonnegative when all exponents are even and nonpositive when all are odd. In the expansion relevant to one insertion of each transformed coordinate, the total number of odd sites is odd. Ferromagnetic edge coefficients and the nonnegative magnetic-field coefficients then give the sign in (8). This is a credited four-replica correlation inequality, rather than a claim of a new general positive-field theorem.

At zero field, global spin-flip symmetry gives, for a field \(h\ge0\) at the single site \(z\),

\[
\langle F_{\mathrm{even}}\rangle_h
=\langle F_{\mathrm{even}}\rangle_0,
\qquad
\langle\sigma_i\rangle_h=\tanh(h)G(i,z).
\tag{9}
\]

Thus all even moments in (8) are exactly those of the unchanged zero-field model. Letting \(h\to\infty\) proves (5). The field is an auxiliary finite identity; the lower certificate concerns the original critical state. Fixed-source finite spin inequalities pass to that state through free outer boxes before the mesh limit. No inequality comparing fourth cumulants at different thermal couplings is used.

Taking \(z=x_i\) in (5) recovers the source-root seed because \(G(x_i,x_i)=1\). Its independent current proof and prior provenance remain in [collective-response-transfer.md](collective-response-transfer.md).

## A normalized local covariance estimate

For every fixed nonzero nonnegative compact test,

\[
F_{a,i}(z)=\langle M_{a,i}\sigma_z\rangle
\quad\hbox{satisfies}\quad
\boxed{\ \|F_{a,i}\|_\infty^2\le C_i aV_{a,i}.\ }
\tag{10}
\]

The [packet-star proof](../msg/packet-star-budget.md) establishes (10) spatially, using only stationarity, nonnegative correlations, covariance positivity, and the ordinary infrared bound. Its normalization is useful enough to record.

Let \(Q_R=[-R,R]^3\cap\mathbb Z^3\), \(S_R=\sum_{x\in Q_R}\sigma_x\), and \(h_R(v)=|Q_R\cap(Q_R-v)|\). On \(Q_R\), \(h_R(v)\ge(R+1)^3\). For any shift \(z\),

\[
\begin{aligned}
(R+1)^3\sum_{v\in Q_R}G(z+v)
&\le\operatorname{Cov}(S_R,S_R\circ T_z)\\
&\le\operatorname{Var}(S_R)
\le |Q_R|\chi_{2R}.
\end{aligned}
\tag{11}
\]

The second inequality is covariance Cauchy–Schwarz for two translates with equal variance. Choose \(R\asymp a^{-1}\) so a translated \(Q_R\) lies inside a positive plateau of \(f_i(a\cdot)\), and cover the entire source support by a fixed number of translates of \(Q_{\lfloor R/2\rfloor}\). Equation (11) and positivity give

\[
\|F_{a,i}\|_\infty\le C_i b_a\chi_R,
\qquad
V_{a,i}\ge c_i b_a^2R^3\chi_R.
\tag{12}
\]

The infrared susceptibility bound \(\chi_R\le CR^2\) proves (10). Constants depend on the original fixed tests; they do not depend on the packets into which those tests are later split.

For a root \(i\), choose the remaining labels \(j,k,\ell\). Its full star contraction obeys

\[
\begin{aligned}
\mathcal S_{a,i}
&=2\sum_z w_{a,i}(z)F_{a,j}(z)F_{a,k}(z)F_{a,\ell}(z)\\
&\le2\|F_{a,j}\|_\infty\|F_{a,k}\|_\infty
          \langle M_{a,i}M_{a,\ell}\rangle
\le Ca\mathcal V_a.
\end{aligned}
\tag{13}
\]

Since a maximum of four positive seeds is at most their sum, \(\mathcal S_a^*\le\sum_i\mathcal S_{a,i}\). This proves the first part of (4) after arbitrary packet optimization has already been performed.

## The geometric hub budget

Choose one common \(R\asymp a^{-1}\), small enough compared with the positive plateau size of each of the four fixed tests. Their physical supports have a fixed positive separation. Consequently, for every source tuple and every hub \(z\), at most one source point lies within \(cR\) of \(z\), for a sufficiently small fixed \(c>0\).

The far-leg estimate can retain the actual susceptibility. Write \(q(n)=G(ne_1)\). MMS gives \(q(\|v\|_1)\le G(v)\le q(\|v\|_\infty)\), with \(q\) decreasing. For \(\|v\|_\infty\ge cR\), choose \(r=\lfloor\min\{1/2,c/4\}R\rfloor\). At sufficiently large \(R\), \(r\asymp R\), \(r\le R\), and every \(y\in Q_r\) satisfies \(\|y\|_1\le3r\le cR\). Hence \(G(y)\ge G(v)\). Summing gives the uniform bound

\[
G(v)\le\frac{\chi_r}{|Q_r|}
\le C\frac{\chi_R}{R^3}\qquad(\|v\|_\infty\ge cR).
\tag{13a}
\]

The MMS statement and its actual nearest-neighbor scope are recorded in footnote 1 of [Duminil-Copin–Panis](https://arxiv.org/html/2404.05700v2), alongside the infrared estimate (1.6). No radial covariance hypothesis is being substituted for MMS.

Choose two far source labels, say \(j,k\), and denote their complement by \(i,\ell\). Use (13a) for their two factors, while GKS gives

\[
G(x_i,z)G(x_\ell,z)\le G(x_i,x_\ell).
\]

It follows, uniformly in \(z\), that

\[
\prod_{r=1}^4G(x_r,z)
\le\frac{C\chi_R^2}{R^6}\sum_{i<\ell}G(x_i,x_\ell).
\tag{14}
\]

The sum removes the dependence of the chosen pair on the tuple and hub. Define \(W_{a,j}=\sum_xw_{a,j}(x)\) and \(C_{a,i\ell}=\langle M_{a,i}M_{a,\ell}\rangle\). Summing (14) yields

\[
\mathcal H_a^*
\le \frac{C\chi_R^2}{R^6}
\sum_{\{i,\ell\}\sqcup\{j,k\}=\{1,2,3,4\}}
W_{a,j}W_{a,k}C_{a,i\ell}.
\tag{15}
\]

The finite sum may be taken over all six choices of the first pair. Since \(W_{a,j}\le C_jb_aR^3\), the common positive-plateau variance bound (12) gives

\[
\frac{W_{a,j}W_{a,k}}{\sqrt{V_{a,j}V_{a,k}}}
\le C\frac{R^3}{\chi_R}.
\]

Using \(C_{a,i\ell}\le\sqrt{V_{a,i}V_{a,\ell}}\) in (15) proves the exact susceptibility-sensitive ceiling

\[
\boxed{\quad
\frac{\mathcal H_a^*}{\mathcal V_a}
\le C\frac{\chi_R}{R^3}
\le\frac{C}{R}
\le Ca.
\quad}
\tag{16}
\]

No source normalization or packet coefficient has been changed in this calculation.

At the proposed power normalization, the unconditional variance upper bound \(V_{a,i}\le C_i b_a^2a^{-5}\) only gives

\[
\mathcal H_a^*\le Cb_a^4a^{-9}
=Ca^{3-4\Delta},
\qquad b_a=c_0a^{3-\Delta}.
\tag{17}
\]

This absolute bound need not vanish for \(\Delta\ge3/4\), because bounded target variances have not been proved for that normalization. Equation (16) is unconditional after standardization; bounded variances on any candidate finite-moment subsequence make its absolute certificate \(O(a)\).

## The proved response seed cannot escape the packet budget

Consider any four nonnegative source packets, with labels \(i,j,k,\ell\), and a window containing all edges incident to the \(k\)-th packet. The established local-star estimate supplies the leading-term lower bound

\[
A_{\mathrm{seed}}
=\beta_c c_6(\beta_c)
\left(\min_{z\in\operatorname{end}(\mathcal E)}F_i(z)F_j(z)\right)
C_{k\ell},
\qquad c_6(\beta_c)=\frac{12}{\sinh(12\beta_c)}.
\tag{18}
\]

All source-\(k\) vertices belong to the window endpoints. Therefore

\[
A_{\mathrm{seed}}
\le\beta_c c_6(\beta_c)
\sum_z w_k(z)F_i(z)F_j(z)F_\ell(z)
=\frac{\beta_c c_6(\beta_c)}2\,\mathcal S_k.
\tag{19}
\]

For every nonnegative error upper bound \(B_{\mathrm{up}}\),

\[
\sup_{0\le p\le1}
\bigl(2pA_{\mathrm{seed}}-2p^2B_{\mathrm{up}}\bigr)
\le2A_{\mathrm{seed}}
\le\beta_c c_6(\beta_c)\mathcal S_k
\le\mathcal S_k,
\tag{20}
\]

because \(12\beta_c/\sinh(12\beta_c)<1\). Summing arbitrary packets with the conserved source mass reduces their outputs to (1), hence to the \(Ca\mathcal V_a\) ceiling. This includes vanishing or exactly zero interaction error.

Equation (20) concerns an output computed from the particular proved seed (18). It does not upper-bound the actual \(A_{\mathcal E}\), its response, or a certificate using an independently stronger response lower estimate. It shows precisely that improving the dilution error alone cannot turn this seed into a nonzero standardized continuum witness.

## Occupation normalization

Positive averaging in (6) has unit mass at each source tuple. Replacing it by an unnormalized hub sum changes the required inequality. The exact tree calculation in [hub-current-bound.md](../msg/hub-current-bound.md) shows why a universal local bubble divisor cannot justify that change.

Take a length-\(L\) core path, two source leaves attached at each end, and a fixed edge parameter \(t=\tanh K\in(0,1)\). Its four-point deficit satisfies

\[
\frac{Q}{2}=t^{2L+4},
\qquad
\prod_{i=1}^4G(x_i,u_k)=\frac Q2
\quad(0\le k\le L).
\tag{21}
\]

Every one of the \(L+1\) core hubs saturates the lower seed. Thus a universal bound \(Q\ge(2/B)\sum_k\prod_iG(x_i,u_k)\) must pay \(B\ge L+1\), although \(\sup_z\sum_wG(z,w)^2\) stays bounded at this fixed coupling.

For the actual two sourced currents the joining probability is \(t^{2L}\). Adding an independent vacuum current to each source current changes the component-intersection probability to \(t^{2L}[1+L(1-t^2)]\), and their expected overlap count on the core is \((L+1)t^{2L}\). These exact factors retain the distinction between physical joining, augmented intersection, and occupation. The analogous augmented-current obstruction is already recorded in the neighboring [scale-transfer note, Section 4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-transfer.md); the new use here is the simultaneous saturation of all hub seeds. This finite tree does not model the full critical cubic state. It rules out a graph-uniform shortcut to escaping (6).

This example is consistent with the later [localized theorem](current-localization.md). At each core hub, both the physical all-source-and-hub probability and the decorated overlap probability equal \(t^{2L}\). The physical events at different core hubs are identical, whereas the decorated overlap events are not. Pointwise localization therefore holds with equality even though the reverse comparison of the two union events fails. Its conditional physical occupation is exactly \(L+1\), retaining the divisor required by the example.

The subsequent [actual critical-state theorem](shifted-current-seed.md) needs no tree substitution. For a fixed radial first source and a hub window containing its support, conditional joining-component occupation is at least \(c\chi_R\), whereas the bubble is at most \(CR\). In a window of \(O(R^3)\) sites, the product-seed certificate with the exact conditional divisor is consequently at most \(C/R\) after standardization. This applies to the stated source-containing geometry, not to every possible weighted or source-excluding window.

## Thermal integration and its observable budget

A separately audited [four-leg thermal calculation](../msg/thermal-response-budget.md) examines the other proposed amplification route. Let \(W_R\) consist of the bonds incident to the third source, so \(|W_R|\asymp R^3\). Weaken only these bonds from \(\beta_c\) to \(\beta_c-s\), keeping every source weight fixed. The endpoint-star response gives the exact comparison

\[
\frac{C_{34}(s)}{C_{34}(0)}
\le\frac{\tanh(6(\beta_c-s))}{\tanh(6\beta_c)},
\qquad
L_*(s):=1-\frac{\tanh(6(\beta_c-s))}{\tanh(6\beta_c)}
\asymp s
\quad(0\le s\le\beta_c/2).
\tag{22}
\]

Here \(L_*\) is a lower certificate for the fractional correlation loss. It is not an upper bound on the actual loss.

The literal two-current measure, including its four independently weighted source labels, has total mass and joining probability

\[
\mathcal A(J)=Z_J^2C_{12}(J)C_{34}(J),
\qquad
p(J)=\frac{\mathfrak D(J)}{2C_{12}(J)C_{34}(J)}.
\tag{23}
\]

No same-source variance substitutes for either \(C_{ij}\). At the original critical couplings, the source-root lower bound retains one covariance exactly and yields

\[
p(K_0)\ge cR^{-3},
\qquad
\ell_R:=-\log p(K_0)\le3\log R+C.
\tag{24}
\]

For the geometric current tilt from \(K_0\) to \(K_s\), conditional variance of the current magnitudes gives an endpoint relative entropy at least \(cR^3s^2\). The stronger parity-only comparison has the same floor: the source window contains \(cR^3\) disjoint two-plaquette dominoes, each with a uniformly positive conditional variance of its parity occupation count. These statements retain the positive mixed source-label weights and do not need the disputed coupling monotonicity of a fourth cumulant.

The exact optimization of the inherited Hölder comparison is noninformative once its endpoint entropy reaches \(\ell_R\). Therefore both the full-current and parity-only certificates yield only the probability bound \(p(K_s)\le1\) whenever

\[
\frac{R^3s_R^2}{\log R}\longrightarrow\infty,
\qquad 0<s_R\le\beta_c/2.
\tag{25}
\]

In the range where these comparisons might still be informative, \(s\lesssim R^{-3/2}\sqrt{\log R}\), their available endpoint-star loss certificate satisfies

\[
L_*(s)=O(R^{-3/2}\sqrt{\log R})\longrightarrow0.
\tag{26}
\]

Even a hypothetical logarithmic response lower bound proportional to the number \(R\) of crossed lattice shells, valid uniformly along the weakening interval, would only certify \(1-e^{-cRs}=O(R^{-1/2}\sqrt{\log R})\) within that range. This calculation quantifies the response needed by this particular transport method. It does not upper-bound the true thermal response or show that the comparison is useful throughout its smaller window.

There is an exact local description of what an intermediate star can amplify. For distinct \(x,y,v\), with all bonds incident to \(v\) at the common coupling \(\beta\) and degree at most \(d\),

\[
\sum_{e\ni v}\partial_{K_e}G(x,y)
\ge2c_d(\beta)\,
\phi_K\!\left(x\leftrightarrow y,\
x\not\leftrightarrow y\text{ after deleting }v\right),
\qquad c_d(\beta)=\frac{2d}{\sinh(2d\beta)}.
\tag{27}
\]

Conditioning on the exterior FK clusters proves (27): if \(x,y\) are already connected outside the star, their conditional connection is one; otherwise it is \(\tanh(\beta m_x)\tanh(\beta m_y)\). The same increasing exterior score as in the endpoint proof permits dropping a nonnegative covariance term. Both contact factors then contribute their logarithmic derivative.

Let \(S\subset V\setminus\{x,y\}\), suppose every \(v\in S\) has degree at most \(d\) and all its incident couplings equal \(\beta\), and let \(E(S)\) contain every such incident edge. Summing (27) over \(S\) and counting each edge at most twice gives

\[
\sum_{e\in E(S)}\partial_{K_e}G(x,y)
\ge c_d(\beta)G(x,y)\,
E_{\phi_K}\!\left[N_S^{\rm pivotal}\mid x\leftrightarrow y\right].
\tag{28}
\]

The amplifier is the conditional number of vertex-pivotal sites, not the number of visited sites or crossed shells. Nonnegative source summation preserves this identity's lower bound. No growing critical lower estimate for that pivotal count is supplied here.

## Scope and verification

The actual gain is the scale estimate (4) for fully optimized positive packet methods and the response-seed reduction (20). A method outside this class may use joint current occupation or a new collective response inequality; no general impossibility theorem for critical non-Gaussianity is asserted.

The source-root envelope, exact mass accounting, block covariance estimate, and response-seed comparison were independently checked in [packet-star-budget.md](../msg/packet-star-budget.md). The [written hub review](../msg/hub-packet-review.md) passed the finite inequality, the strengthened \(O(a)\) geometric normalization, and the corresponding final canonical text. The thermal proof received its own independent written audit; its author checked the canonical summary and requested the explicit path-range and common-star hypotheses now included above. The separate [susceptibility-growth audit](../msg/susceptibility-growth-audit.md) verifies stronger neighboring lower bounds, but those are not assumptions of the final packet argument. No numerical experiment, fitted exponent, or different critical state enters these conclusions.
