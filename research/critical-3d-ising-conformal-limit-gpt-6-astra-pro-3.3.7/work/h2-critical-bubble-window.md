# H2 exponent window and exact critical bubble asymptotics

Ising **3.3.7**, batch **031**, 2026-10-12 UTC. Contributors: **root + peer032**.

**Author version v1.** The conditional proofs below are complete and await a new full review by a noncontributor. The original three-dimensional critical nearest-neighbor Ising non-Gaussian full conformal scaling-limit problem remains **OPEN**.

Under the original fixed-normalization two-point hypothesis H2, the already proved BS directional limit identifies the full lattice tail of the two-point function. Combining it with the existing critical bubble-divergence theorem of Duminil-Copin and Panis gives the necessary window \(1/2<\Delta\le3/4\). Elementary lattice counting then gives the exact leading critical bubble asymptotics in Euclidean balls, including the logarithmic endpoint. H2 itself is not proved.

## 1. Original law, normalization, and the bubble being measured

Let the finite-volume zero-field law have density proportional to
\[
 \exp\!\left(\beta\sum_{\substack{\{x,y\}\subset\Lambda\\|x-y|_1=1}}
                    \sigma_x\sigma_y\right),
 \qquad \sigma_x\in\{-1,1\},
 \qquad
 \mu=\mu_{\beta_c}^{\mathrm f},\quad
 G(x)=E_\mu[\sigma_0\sigma_x].
 \tag{HBW1}
\]
The sum is over unordered edges, each counted once, and \(\mu\) is its infinite-volume free critical state on \(\mathbb Z^3\). The coupling is the original unit nearest-neighbor coupling. Spin-flip symmetry makes \(G\) the covariance; \(0\le G(x)\le1\) and \(G(0)=1\).

Fix \(c>0\) and \(1/2<\Delta<1\), and define
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \qquad a>0,\quad f\in C_c^\infty(\mathbb R^3;\mathbb R).
 \tag{HBW2}
\]
The sole additional hypothesis of this note is the original two-point convergence
\[
 \mathbf{(H2)}\qquad
 E_\mu[\Phi_a(f)\Phi_a(g)]
 \longrightarrow
 \iint_{\mathbb R^3\times\mathbb R^3}
       f(u)g(v)|u-v|_2^{-2\Delta}\,du\,dv
 \quad\text{as }a\downarrow0
 \tag{HBW3}
\]
for every pair of real compactly supported smooth tests, along **all positive real meshes**, with the same \(c,\Delta\). No Gaussian hypothesis, separately postulated pointwise exponent, or additional envelope is assumed.

Every norm in the following bubble cutoff is Euclidean:
\[
 \mathcal B_R:=\sum_{\substack{x\in\mathbb Z^3\\|x|_2\le R}}G(x)^2,
 \qquad R\ge1.
 \tag{HBW4}
\]
This is the raw physical-spin bubble. The origin contributes exactly \(1\). There is no division by a susceptibility, source variance, volume, or field normalization.

## 2. The two adopted inputs and their scope

**BS input.** [Theorem BS1, equations BS7–8](boundary-screening.md) proves from exactly HBW1–3 that, for every compact \(K\subset\mathbb R^3\setminus\{0\}\),
\[
 \sup_{\substack{x\in\mathbb Z^3\\ax\in K}}
 \left|c^2a^{-2\Delta}G(x)-|ax|_2^{-2\Delta}\right|
 \longrightarrow0 .
 \tag{HBW5}
\]
An empty supremum is zero. The complete necessary BS proof was actually read: positive displacement measures are identified by H2; coordinate MMS comparisons give moving-site convergence in open orthants; diagonal MMS transfers cover zero coordinates; compactness gives HBW5. We use that proved theorem and do not re-prove the trace results or recursively re-review the old manuscript.

**DP input.** For the same nearest-neighbor zero-field critical free Ising correlation in dimension \(3\), Duminil-Copin–Panis, [Theorem 1.8](https://arxiv.org/html/2404.05700v2), gives
\[
 \sum_{x\in\mathbb Z^3}G(x)^2=\infty .
 \tag{HBW6}
\]
This is the only newly adopted deep external theorem. It is unconditional for this physical model; H2 is not a premise of DP. The paper's current representation proves a theorem about the physical two-point function, so no current probability law or changed coupling replaces HBW1.

The classical MMS input inside BS is stated in [Aizenman–Duminil-Copin, Section 5.1](https://arxiv.org/html/1912.07973v4#S5.SS1), for the relevant nearest-neighbor reflection classes. Its use here is entirely through BS and is unrelated to importing a four-dimensional scaling-limit conclusion.

## 3. Conditional theorem

**Theorem HBW.** Assume HBW1–3. Then the full lattice tail satisfies
\[
 \lim_{M\to\infty}
 \sup_{\substack{x\in\mathbb Z^3\\|x|_2\ge M}}
 \left|c^2|x|_2^{2\Delta}G(x)-1\right|=0 .
 \tag{HBW7}
\]
Necessarily,
\[
                         \frac12<\Delta\le\frac34.
 \tag{HBW8}
\]
For the Euclidean bubble HBW4, along every real \(R\to\infty\),
\[
 \boxed{\quad
 \mathcal B_R=
 \begin{cases}
 \displaystyle
 \frac{4\pi c^{-4}}{3-4\Delta}\,
       R^{3-4\Delta}\bigl(1+o(1)\bigr),
       &\frac12<\Delta<\frac34,\\[6pt]
 \displaystyle
 4\pi c^{-4}\log R\,\bigl(1+o(1)\bigr),
       &\Delta=\frac34 .
 \end{cases}
 \quad}
 \tag{HBW9}
\]
The endpoint is permitted by this theorem. In particular, the error in the actual bubble is \(o(R^{3-4\Delta})\) or \(o(\log R)\), respectively; an \(O(1)\) error for the actual bubble is not asserted.

## 4. From the BS compact limit to a uniform lattice tail

Apply HBW5 to the compact Euclidean unit sphere \(K=\{u:|u|_2=1\}\). For an arbitrary nonzero lattice site \(x\), set \(a_x=|x|_2^{-1}\). Then \(a_xx\in K\) and
\[
 c^2a_x^{-2\Delta}G(x)-|a_xx|_2^{-2\Delta}
             =c^2|x|_2^{2\Delta}G(x)-1.
 \tag{HBW10}
\]
Given \(\varepsilon>0\), HBW5 bounds its supremum by \(\varepsilon\) for every sufficiently small real \(a\). Thus it bounds the right side of HBW10 for every sufficiently distant lattice site, proving HBW7. All directions, including coordinate axes and planes, are included. The availability of \(a_x\) uses the full real-mesh hypothesis.

It follows both that
\(G(x)=c^{-2}|x|_2^{-2\Delta}(1+o(1))\) uniformly in the lattice tail and that a global bound \(G(x)\le C(1+|x|_2)^{-2\Delta}\) holds after increasing \(C\) on finitely many sites. This envelope is already BS16; it is not an extra assumption introduced for the bubble calculation.

## 5. Euclidean lattice counting and the pure power sum

Put \(v_3=4\pi/3\), and for real \(t\ge1\) define
\[
 N(t):=\#\{x\in\mathbb Z^3:0<|x|_2\le t\}.
 \qquad
 N(t)=v_3t^3+O(t^2).
 \tag{HBW11}
\]
Here and below the constants may depend on the fixed exponent, but not on the real cutoff.

For completeness, partition \(\mathbb R^3\) into unit cubes centered at the lattice sites and put \(\delta=\sqrt3/2\). Up to boundary sets of volume zero, the union of cubes whose centers satisfy \(|x|_2\le t\) contains the ball of radius \(t-\delta\) and is contained in the ball of radius \(t+\delta\). Since \(t\ge1>\delta\),
\[
 v_3(t-\delta)^3
 \le N(t)+1
 \le v_3(t+\delta)^3.
 \tag{HBW12}
\]
Indeed, a point in the inner ball lies in a cube with center at distance at most \(t\), and every point of an included cube lies in the outer ball. Each cube has volume one. Expanding the two cubic polynomials and subtracting the one origin site proves HBW11 uniformly for every real \(t\ge1\).

For fixed \(p>0\), define
\[
 S_p(R):=\sum_{\substack{x\in\mathbb Z^3\\0<|x|_2\le R}}|x|_2^{-p},
 \qquad R\ge1.
 \tag{HBW13}
\]
For each included radius \(r=|x|_2\ge1\),
\(r^{-p}=R^{-p}+p\int_r^R t^{-p-1}\,dt\). Summing this finite identity and interchanging the finite sum with the integral gives the exact formula
\[
 S_p(R)=R^{-p}N(R)
              +p\int_1^R t^{-p-1}N(t)\,dt.
 \tag{HBW14}
\]
It also holds at \(R=1\). Values at jump endpoints of \(N\) do not change the integral. This proof does not first restrict \(R\) to integers.

If \(2<p<3\), inserting HBW11 gives
\[
 \begin{aligned}
 S_p(R)
 &=v_3R^{3-p}+\frac{pv_3}{3-p}(R^{3-p}-1)+O(1)\\
 &=\frac{4\pi}{3-p}R^{3-p}+O(1).
 \end{aligned}
 \tag{HBW15}
\]
The count-error integral is bounded by a constant times
\(\int_1^R t^{1-p}\,dt\), which is uniformly bounded because \(p>2\); the boundary error is \(O(R^{2-p})=O(1)\). This pays the stated \(O(1)\) remainder without a finer sphere-counting theorem.

At \(p=3\), the same computation gives
\[
 S_3(R)=v_3+3v_3\log R+O(1)
       =4\pi\log R+O(1).
 \tag{HBW16}
\]
Now the count-error integral is bounded by a constant times \(\int_1^\infty t^{-2}\,dt\), and the boundary error is \(O(R^{-1})\).

Finally, if \(p>3\), HBW11 and HBW14 show that \(S_p(R)\) stays bounded: \(R^{3-p}\le1\), and \(\int_1^\infty t^{2-p}\,dt<\infty\). Its increasing limit is therefore finite. These calculations are deterministic hand proofs, with no numerical or symbolic program.

## 6. Proof of the exponent window and the actual bubble asymptotics

Set \(p=4\Delta\), so initially \(2<p<4\). If \(\Delta>3/4\), the tail bound from Section 4 and the \(p>3\) conclusion in Section 5 give \(\sum_xG(x)^2<\infty\), with the finitely many remaining sites harmless. This contradicts HBW6. Therefore HBW8 follows. In particular, no separate assumption that a pointwise exponent exists was required.

It remains to prove HBW9 for \(2<p\le3\). By HBW7 and continuity of squaring,
\[
 e(M):=
 \sup_{\substack{x\in\mathbb Z^3\\|x|_2\ge M}}
 \left|c^4|x|_2^pG(x)^2-1\right|
 \longrightarrow0
 \quad(M\to\infty).
 \tag{HBW17}
\]
For sufficiently large fixed \(M\), \(e(M)\) is finite. Separate the finitely many sites with \(|x|_2<M\), including the origin. For every real \(R\ge M\),
\[
 \left|\mathcal B_R-c^{-4}S_p(R)\right|
       \le C_M+c^{-4}e(M)S_p(R),
 \qquad
 C_M:=1+
 \sum_{\substack{x\in\mathbb Z^3\\0<|x|_2<M}}
       \left|G(x)^2-c^{-4}|x|_2^{-p}\right|<\infty.
 \tag{HBW18}
\]
The initial \(1\) in \(C_M\) is exactly the omitted origin term. The tail estimate uses the absolute uniform error in HBW17, so no exchange of a conditionally convergent series is involved.

By HBW15–16, \(S_p(R)\to\infty\) for \(2<p\le3\). Divide HBW18 by \(S_p(R)\), first let real \(R\to\infty\) at fixed \(M\), and then let \(M\to\infty\). This proves
\[
                 \mathcal B_R=c^{-4}S_p(R)+o(S_p(R)).
 \tag{HBW19}
\]
Combining HBW19 with HBW15 or HBW16 proves HBW9 with the exact constants.

The order of the two limits is material. H2 and BS give no rate for \(e(M)\). The \(O(1)\) error in the pure lattice sum therefore cannot be carried over to the actual bubble by this argument. Only the relative \(o(1)\) conclusion in HBW9 is established. \(\square\)

## 7. Geometry, quantifiers, and relation to the original problem

DP formulates its truncated bubble with a lattice cube. Its untruncated nonnegative sum HBW6 is independent of the exhausting shape. If
\(B_n^\square=\sum_{|x|_\infty\le n}G(x)^2\), then
\[
          \mathcal B_n\le B_n^\square\le\mathcal B_{\sqrt3\,n}.
 \tag{HBW20}
\]
Thus DP's original bubble theorem is applicable without changing the Euclidean definition HBW4. For \(2<p<3\), these comparisons alone do not transfer the exact Euclidean coefficient to a cubic cutoff. The coefficient in HBW9 is explicitly a Euclidean-ball coefficient. At the logarithmic endpoint, the two comparison radii differ only by an additive constant in their logarithms.

The theorem is conditional on a fixed \(c,\Delta\) and H2 along all real meshes. Every bubble conclusion holds along all real radii. There is no further diagonal selection, subsequence, finite-volume interchange, change of state, or source-dependent normalization in the calculation.

The known DP bubble divergence and its related bound on \(\eta\) are credited to DP. The contribution of this note is the explicit connection of the original H2 and the already proved BS directional limit to HBW8–9, including the normalization constant, cutoff geometry and remainder. We do not claim a new unconditional exponent bound or historical priority for elementary power-sum asymptotics.

Neither H2 nor a value of the physical exponent is established here. The endpoint \(\Delta=3/4\) remains compatible with the conclusion. Bubble divergence concerns second moments and supplies no proof of a non-Gaussian field law, the original compensated plane-response lower bound, or the full conformal scaling-limit conjunction. No IIC law, selected-current law, folded replacement law, or later local-odd candidate is a premise. The original target remains **OPEN**.

## 8. Sources, contribution, and review status

The adopted own source is [boundary-screening.md](boundary-screening.md), specifically its original model/H2, MMS moves, and complete BS7–8 proof through BS16. The newly adopted external theorem is [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.8](https://arxiv.org/html/2404.05700v2). The classical reflection-inequality reference checked within the BS dependency is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 5.1](https://arxiv.org/html/1912.07973v4#S5.SS1).

Root proposed the H2/bubble question, the precise candidate constants and the required scope. Peer032 independently checked the necessary BS proof, the primary-source model and theorem, every summation and limiting step, and wrote this manuscript and its [handoff](../msg/h2-critical-bubble-window.md). Exact source identities and each actor's actual reading range are recorded there; another actor's reading is not counted as peer032's own.

No old review or source audit is a new review of HBW031. At this author freeze, a full noncontributor review of this complete object is pending. All other unit manuscripts, peer paths and shared instructions were left unchanged.

