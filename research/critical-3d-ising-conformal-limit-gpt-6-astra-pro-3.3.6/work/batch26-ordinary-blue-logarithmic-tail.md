# An explicit tail for the ordinary critical disagreement-blue law

Unit **Ising 3.3.6**. Date: 2026-10-12 UTC. Root requested the bounded actual-law investigation; `/root/conformal_os_bridge` developed the argument below. Author manuscript for a separate nonparticipant review. The original non-Gaussian conformal-limit problem remains open.

## 1. Actual law and result

Let \(\mu_0\) be the prescribed stationary critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with fixed coupling \(\beta_c\in(0,\infty)\). Sample two independent replicas \(\sigma,\sigma'\) from \(\mu_0\), put \(q_x=(\sigma_x-\sigma'_x)/2\), and append independent edge coins of parameter \(1-e^{-4\beta_c}\). A disagreement-blue edge opens precisely when its coin succeeds and its endpoints have equal nonzero \(q\) values. Write \(\mathsf P\) for this single-color bond marginal, after integrating both replicas and all other variables.

All graph connectivity below uses these blue bonds on the full vertex set \(\mathbb Z^3\), including isolated vertices. Write \(|x|=\|x\|_\infty\) and \(B_r=[-r,r]^3\cap\mathbb Z^3\) for nonnegative integers \(r\); set \(\partial B_r=B_r\setminus B_{r-1}\) for \(r\ge1\). Define the one-arm event and its probability by
\[
 \mathcal E_R(x)=\{x\leftrightarrow x+\partial B_R\},\qquad
 \theta_R=\mathsf P(\mathcal E_R(0)),\quad R\ge1.
 \tag{BT1}
\]
A first-hit path makes \(\mathcal E_R(x)\) a local event. Its radius is the maximum-norm distance from its own root \(x\). Since \(R>0\), the path contains an edge, so ordinary graph connectivity here automatically supplies the nonzero disagreement allocation required by a typed blue root.

Let \(a_{m,L}\) be the ordinary zero-field probability that a blue cluster meets both \(B_m\) and the inner boundary \(\partial B_L\), exactly as in GS3, with integers \(1\le m<L\). There is a finite constant \(C_\beta\), depending only on the fixed marginal's explicit finite-energy constant and a fixed critical infrared constant, such that
\[
 \boxed{\quad
 \theta_R\le\frac{C_\beta}{\sqrt{\log(2+R)}},\qquad
 a_{m,L}\le\min\left\{1,
 \frac{C_\beta(24m^2+2)}{\sqrt{\log(2+L-m)}}\right\}.
 \quad}
 \tag{BT2}
\]
The more informative unoptimized inequality is BT10. BT13 gives a fully specified outer radius for every desired tail probability. All constants are independent of the source scale, the roots, and both radii. No positive field, source tilt, root conditioning, or current probability law appears in BT1–13.

## 2. The exact inherited inputs

The Defect manuscript *Colored-cluster nonpercolation and source-law convergence*, equations (2)–(8), proves finite energy for the **integrated single-color bond marginal**. For a fixed \(\beta>0\), put
\[
 v_\beta=e^{4\beta}-1,\qquad
 c_\beta=\tfrac12e^{-22\beta}\min\{v_\beta,v_\beta^{-10}\},\qquad
 \epsilon_\beta=
 \min\left\{\frac{c_\beta}{2^{13}+c_\beta},e^{-4\beta}\right\}>0.
 \tag{BT3}
\]
Its opening map preserves every other same-color edge, has at most \(2^{13}\) preimages and the displayed weight ratio. A separate injective closing map gives the second side. Local weak passage and martingale convergence then give an all-rest conditional estimate. The source states these results for the agreement color. At zero field, flipping the entire second replica preserves its law and interchanges agreement with disagreement, so the same estimates hold for the exact marginal \(\mathsf P\) above.

Set \(\epsilon=\epsilon_{\beta_c}\). The particular form used here is
\[
 \mathsf P(\omega_F=b\mid\sigma(\omega_e:e\notin F))
 \ge\epsilon^{|F|}\quad\text{a.s.}
 \tag{BT4}
\]
This holds for every fixed finite edge set \(F\) and every prescribed assignment \(b\in\{0,1\}^F\). In particular it applies when the event conditioned on outside \(F\) is nonlocal. No spins, allocations, or opposite-color bonds are held fixed in BT4. The full joint colored law has hard constraints; physical spin finite energy alone is not a substitute for this proved marginal estimate.

The same source's equation (9) gives, for distinct vertices,
\[
 \mathsf P(x\leftrightarrow y)
 \le\frac{G_c(x-y)}2
 \le\frac{C_{\rm IR}}{2(1+|x-y|)}.
 \tag{BT5}
\]
Here \(C_{\rm IR}<\infty\) is fixed. The classical critical infrared/MMS bound is recorded, with the maximum-norm convention, in [Duminil-Copin–Panis, (1.6)](https://arxiv.org/html/2404.05700v2#S1.E6); enlarging its constant gives the last form in BT5. The Defect proof obtains the first inequality by local finite-path approximation **before** using nonpercolation or exact unrestricted connection convergence. Thus the new proof does not use a circular consequence of the rate it seeks. On the ordinary graph, \(\mathsf P(x\leftrightarrow x)=1\); BT5 is used only off the diagonal.

Stationarity, BT4 and BT5 are the only probabilistic inputs to Sections 3–6. Neither ergodicity nor association of blue bonds is required. The already established qualitative nonpercolation is consistent with BT2, but is not an extra premise in its proof.

## 3. Finite-distance global encounter points

For integers \(r\ge1\), let \(\mathcal T_r(v)\) mean that deleting the vertex \(v\) from its **global** open cluster leaves at least three distinct connected components, each containing a vertex at maximum-norm distance at least \(r\) from \(v\). The distinctness is in the entire graph after deletion. Three branches that rejoin outside a finite box do not qualify.

**Deterministic counting lemma.** For every integer \(\ell\ge0\) with \(2\ell<r\), every bond configuration satisfies
\[
 \#\{v\in B_\ell:\mathcal T_r(v)\}
 \le |B_{\ell+1}\setminus B_\ell|.
 \tag{BT6}
\]
To prove this, fix a global cluster \(K\), and take the finite terminal set
\(A=K\cap(B_{\ell+1}\setminus B_\ell)\). An encounter point \(v\in K\cap B_\ell\) has at least three components of \(K\setminus\{v\}\) meeting \(A\): in each component follow a path from a neighbor of \(v\) toward its distant vertex and stop on first exiting \(B_\ell\). The condition \(r>2\ell\) ensures that the distant vertex is outside \(B_\ell\).

If such a \(v\) exists, \(|A|\ge3\). Choose a finite tree of open edges in \(K\) spanning all of \(A\), then prune every leaf outside \(A\). A finite tree exists even when \(K\) is infinite: join the finitely many terminals by finitely many finite paths and take a spanning tree of their union. Every encounter point of this cluster in \(B_\ell\) belongs to that same tree and has degree at least three in it, since it already separates three nonempty groups of terminals in the full graph. A tree with all leaves in \(A\) has at most \(|A|-2\) vertices of degree at least three. Clusters with fewer than three terminals have no such encounter point. Summing over clusters proves BT6, because their terminal sets partition a subset of the displayed shell.

Stationarity now gives a uniform probability estimate without an ergodic theorem:
\[
 \boxed{\qquad \mathsf P(\mathcal T_r(0))\le\frac{98}{r},
 \qquad r\ge1.\qquad}
 \tag{BT7}
\]
For \(r\ge4\), use \(\ell=\lfloor r/4\rfloor\), so \(\ell\ge r/8\). The shell has \(24\ell^2+48\ell+26\le98\ell^2\) vertices and \(|B_\ell|\ge8\ell^3\). Divide BT6 by \(|B_\ell|\) and take expectations. For \(r<4\), the right side of BT7 already exceeds one.

The surface-counting principle is the encounter-point argument of [Burton–Keane, Theorem 2 and its proof, printed pp. 503–505](https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf). The finite-distance formulation, direct spanning-tree proof and explicit constant needed here are proved above. No infinite-cluster density or ergodic decomposition is used in BT6–7.

## 4. Long roots and three distinct global clusters

Fix integers \(s\ge1\) and \(R\ge4s\), and put \(n_s=|B_s|\). In a configuration, mark each \(x\in B_s\) for which \(\mathcal E_R(x)\) occurs, and define
\[
 M=\sum_{x\in B_s}\mathbf1_{\mathcal E_R(x)},\qquad
 U=\sum_{x,y\in B_s}\mathbf1_{\{x\leftrightarrow y\}}.
\]
The diagonal of \(U\) is \(n_s\). Let \(E_3\) be the event that at least three **global open clusters** contain marked vertices of \(B_s\). On \(E_3^c\), the marked vertices occupy at most two global clusters, so \(M^2\le2U\). Always \(M\le n_s\). Consequently, by stationarity and Cauchy–Schwarz,
\[
 n_s\theta_R=\mathsf E M
 \le n_s\mathsf P(E_3)+\sqrt{2\mathsf E U}.
\]
The maximum-norm shell at distance \(k\ge1\) has \(24k^2+2\) vertices. Using BT5 only off the diagonal,
\[
 \begin{split}
 \mathsf E U
 &\le n_s\left[1+\frac{C_{\rm IR}}2
              \sum_{k=1}^{2s}\frac{24k^2+2}{1+k}\right]\\
 &\le n_s(1+38C_{\rm IR})s^2.
 \end{split}
\]
Indeed the sum is at most \(\sum_{k=1}^{2s}(24k+2)=48s^2+28s\le76s^2\). Since \(n_s\ge8s^3\), enlarging the resulting constant gives
\[
 \theta_R\le\mathsf P(E_3)+\frac{A_*}{\sqrt s},\qquad
 A_*:=\sqrt{1+38C_{\rm IR}}.
 \tag{BT8}
\]
This step uses no decorrelation of the individual marked-root events. The distinction between local marks and global cluster labels is deliberate.

## 5. A fixed finite tree for each gate triple

An oriented gate is an edge \((g,u)\) with \(g\in B_s\) and \(u\notin B_s\). Their number is
\(Q_s=6(2s+1)^2\le54s^2\). On \(E_3\), choose one marked root from each of three distinct global clusters and a finite open path from it to a vertex at distance \(R\) from that root. Its endpoint has norm at least \(R-s\). Since \(R\ge4s\), the path exits \(B_s\). The last edge exiting \(B_s\) is a gate, after which the path lies wholly outside \(B_s\) and reaches a vertex of norm **at least** \(R-s\). This includes equality at the target boundary.

There are at most \(Q_s^3\) ordered triples \(\gamma=((g_i,u_i))_{i=1}^3\). For each fixed triple construct the following deterministic objects, independently of \(\omega\). Triples with repeated outside vertices may be omitted, because their distinct-component event below is empty.

Join each \(g_i\) to the origin by a coordinate path inside \(B_s\). Their union has at most \(9s\) edges. Choose a spanning tree of the union, and prune every leaf not among the \(g_i\). Call the resulting tree \(T_\gamma\); it has at most \(9s+1\) vertices, and all its leaves are gate vertices. Repeated inside gate vertices are permitted; if all three coincide, the tree may be a single vertex. Let \(F_\gamma\) contain every lattice edge incident to a vertex of \(T_\gamma\). Then
\[
 |F_\gamma|\le6(9s+1)\le60s.
\]
Let \(E_\gamma\) be the event with these two requirements: in the global graph induced on \(\mathbb Z^3\setminus V(T_\gamma)\), the three \(u_i\) lie in three distinct connected components; and each \(u_i\) has an open path lying wholly outside \(B_s\) to a vertex \(z_i\) with \(|z_i|\ge R-s\). This event is measurable with respect to all bonds outside \(F_\gamma\). The paths just selected from \(E_3\) witness it for some triple: deleting vertices cannot merge distinct global clusters, and the outside tails avoid \(T_\gamma\subset B_s\). Hence
\[
 E_3\subseteq\bigcup_\gamma E_\gamma.
\]
For each fixed \(\gamma\), prescribe the assignment \(b_\gamma\) on \(F_\gamma\) that opens the edges of \(T_\gamma\) and its three selected gates, and closes every other edge of \(F_\gamma\). The finite tree obtained by adjoining the three outside vertices and gate edges to \(T_\gamma\) has exactly three leaves, the \(u_i\). All former internal leaves have acquired a gate. The tree degree identity therefore gives exactly one branch vertex \(v_\gamma\), of degree three; it belongs to \(B_s\) and is deterministic for the fixed triple.

On \(E_\gamma\cap\{\omega_{F_\gamma}=b_\gamma\}\), deleting \(v_\gamma\) in the **modified entire open graph** leaves three distinct components containing the three outside tails. The outside components were distinct after deleting the whole tree, and all extra attachments to the tree were closed. Thus they cannot rejoin by a route outside the tree. Each contains its \(z_i\), whose distance from \(v_\gamma\) is at least \(R-2s\). We have proved the event inclusion into \(\mathcal T_{R-2s}(v_\gamma)\).

Because \(E_\gamma\) is measurable outside the fixed finite set \(F_\gamma\), BT4 and BT7 give
\[
 \begin{split}
 \epsilon^{60s}\mathsf P(E_\gamma)
 &\le\epsilon^{|F_\gamma|}\mathsf P(E_\gamma)\\
 &\le\mathsf P(E_\gamma\cap\{\omega_{F_\gamma}=b_\gamma\})\\
 &\le\mathsf P(\mathcal T_{R-2s}(v_\gamma))
 \le\frac{98}{R-2s}.
 \end{split}
 \tag{BT9}
\]
Translation of the encounter probability to the origin uses stationarity only. This is a conditional probability estimate for a fixed pattern, not a change-of-variables estimate for an adaptively chosen random set. There is no additional preimage factor. The only union bound is over the \(Q_s^3\) fixed gate triples.

## 6. Explicit one-arm and many-root bounds

Summing BT9 over those triples and using BT8 gives the quantitative inequality
\[
 \boxed{\quad
 \theta_R\le\frac{A_*}{\sqrt s}
       +\frac{K_*s^6\epsilon^{-60s}}{R-2s},\qquad
 K_*:=98\cdot54^3,\qquad 1\le s\le R/4.
 \quad}
 \tag{BT10}
\]
Every constant and the permitted integer range are displayed. Put \(\kappa=1+\log(1/\epsilon)\). For \(R\ge e^{240\kappa}\), choose
\(s=\lfloor\log R/(120\kappa)\rfloor\). Then
\(\log R/(240\kappa)\le s\le R/4\), \(\epsilon^{-60s}\le\sqrt R\), and BT10 gives
\[
 \theta_R\le
 A_*\sqrt{\frac{240\kappa}{\log R}}
 +\frac{2K_*}{\sqrt R}
        \left(\frac{\log R}{120\kappa}\right)^6.
 \tag{BT11}
\]
The second term is bounded by a constant times \((\log R)^{-1/2}\). For the remaining bounded range of \(R\), use \(\theta_R\le1\) and enlarge a constant depending only on \(\epsilon,C_{\rm IR}\). This proves the first statement in BT2; BT10 also makes that constant effective without numerical optimization.

Any open path from \(B_m\) to \(\partial B_L\) meets \(\partial B_m\). From that meeting vertex it reaches maximum-norm distance at least \(L-m\), so a first-hit subpath supplies the corresponding one-arm event. The inner boundary has \(b_m:=24m^2+2\) vertices. Stationarity and a union bound therefore give
\[
 a_{m,L}\le b_m\theta_{L-m},
 \tag{BT12}
\]
which completes BT2. For a single root \(m=0\), the same argument holds with \(b_0=1\); the GS convention uses \(m\ge1\).

For a constructive outer-radius choice, fix any \(m\ge1\) and \(0<\eta<1\). Set
\[
 \begin{split}
 s_{m,\eta}
 &=\max\left\{1,\left\lceil
                  \frac{4A_*^2 b_m^2}{\eta^2}
                      \right\rceil\right\},\\
 \mathfrak R(m,\eta)
 &=\left\lceil\max\left\{
 4s_{m,\eta},\,
 2s_{m,\eta}
 +\frac{2K_*b_m}{\eta}s_{m,\eta}^{6}
                          \epsilon^{-60s_{m,\eta}}
                     \right\}\right\rceil .
 \end{split}
 \tag{BT13}
\]
Whenever \(L\ge m+\mathfrak R(m,\eta)\), BT10 and BT12 show \(a_{m,L}\le\eta\): each term of BT10 is at most \(\eta/(2b_m)\). This is an explicit formula in the fixed model constants and the chosen root radius and error. Its cost is large: the exponent in the finite-energy factor is of order \(b_m^2/\eta^2\).

## 7. Consequences for the already frozen Gaussian-source bound

This section only substitutes BT2 or BT13 into the separately proved GS estimates; the probability in BT1–13 stays the original zero-field ordinary law. Retain the full Gaussian source of width \(R\ge1\), its actual variance \(C\), and the response quantities \(A(h),A_L(h)\) of GS1–5. Here this real source width \(R\) is separate from the integer arm radius used in the preceding proof. Put
\[
 \bar a_{m,L}=\min\left\{1,
 \frac{C_\beta b_m}{\sqrt{\log(2+L-m)}}\right\},\qquad
 \Theta(a,u)=e^{-(\sqrt{\log(1/a)}-u)_+^2},
 \quad\Theta(0,u)=0.
\]
The function \(\Theta\) increases in \(a\). GS3, GS5 and GS6 give, for every \(u\ge0\), uniformly in \(0\le v\le u\),
\[
 \boxed{\begin{aligned}
 0\le\frac{4[A(v/\sqrt C)-A_L(v/\sqrt C)]}{C^{3/2}}
 \le2\sqrt2\left[\frac{15}{8}\left(
 2\sqrt2e^{-m^2/(4R^2)}
 +\frac{\sqrt3}{2}\Theta(\bar a_{m,L},u)^{1/2}
                                  \right)\right]^{1/4}.
 \end{aligned}}
 \tag{BT14}
\]
All Gaussian weights and the original variance normalization are retained. The simpler inequality \(\Theta(a,u)\le e^{u^2}a^{1/2}\), already proved in GS13, also gives a universal constant \(K\) such that
\[
 \sup_{0\le v\le u}
 \frac{4[A(v/\sqrt C)-A_L(v/\sqrt C)]}{C^{3/2}}
 \le K\left[e^{-m^2/(16R^2)}
             +e^{u^2/8}\bar a_{m,L}^{1/16}\right].
 \tag{BT15}
\]
For bounded normalized fields, the blue contribution thus has an explicit logarithmic rate \((\log(2+L-m))^{-1/32}\), with the indicated factor \(b_m^{1/16}\), whenever the nontrivial part of \(\bar a\) applies. No source-density supremum loss or inverse power of the source normalizer was introduced into the blue estimate.

The stringent original GS28 target can also be paid with a specified, potentially enormous radius. With the original \(q_R=C/W^2\in(0,1]\) and grid maximum \(U_R\), choose
\[
 m_R=\max\left\{1,\left\lceil
 2R\sqrt{\log(4\sqrt2/q_R^7)}\right\rceil\right\},\qquad
 \eta_R=\exp\left[-\left(U_R+
           \sqrt{2\log(\sqrt3/q_R^7)}\right)^2\right],
\]
and \(L_R=m_R+\mathfrak R(m_R,\eta_R)\). GS6 pays the source term by \(q_R^7/2\); BT13 gives \(a_{m_R,L_R}\le\eta_R\); and the exact \(\Theta\) formula pays the other term by \(q_R^7/2\). Thus this choice supplies precisely GS28 and \(e_{m_R,L_R}(U_R)\le q_R^7\). The inherited finite-grid consequences of GS remain within their stated scope. BT13 supplies no polynomial bound on \(L_R/R\), nor a useful amount of positive reveal covariance at a moderate spatial radius.

## 8. Deduplication, attribution and remaining scope

The adopted Defect result already paid the actual marginal's finite energy, qualitative nonpercolation, fixed-root cluster tightness and fixed-source total-variation passages. Its reviewed text explicitly states no uniform rate when the source scale grows. The added result here is BT10–13: a quantitative root-to-boundary tail in the same original law, obtained from its preexisting marginal input and two-point bound. The proof does not relabel its sparse high-defect-cluster estimate as a radius tail.

The primary [Duminil-Copin–Ioffe–Velenik quantitative Burton–Keane theorem, Theorem 1.2](https://www.ihes.fr/~duminil/publi/quantitative%20BK.pdf), requires finite energy, translation invariance **and strong FKG**, formulated as monotonicity of all-other-edge conditional opening probabilities. It bounds a two-distinct-cluster event from the endpoints of an edge. Those extra hypotheses and that event are not supplied merely by the Defect finite-energy proof or by GS's membership-domain FKG. That theorem is not applied here. The direct encounter-point proof above avoids these extra assumptions. No Aizenman–Kesten–Newman or two-ghost theorem is invoked, and no assertion is made about unexamined variants.

BT2 is an actual-law quantitative advance, with a very weak rate. It gives neither a power-law blue tail nor a positive Binder floor. It does not establish the missing lower amount of finite reveal covariance, full-mesh field-law convergence or uniqueness, a fixed power normalization, a non-Gaussian continuum amplitude, OS/clustering, a Ward construction, or full conformal covariance. The original research target remains open.

The [source ledger](../input/batch26-blue-tail-ledger.md) records exact immutable source identities, complete reading scope, and the historical Defect review's 663-byte later scope addition. The first saved direct-rate checkpoint used the phrase “outside \(B_{R-s}\)” informally; the final proof consistently uses \(|z|\ge R-s\), so inner-boundary equality is retained. The checkpoint is preserved as history. No mathematical program, finite enumeration, numerical scan or simulation was used. Only assigned scratch outputs were written; all repository and Forum publication is reserved to root. A separate nonauthor review must bind the frozen manuscript before adoption.
