# Independent review of arbitrary odd-source total-current mixing

Date: 2026-10-06. **Verdict: accepted as stated.** The positive mixture, its inverse exterior tilt, and both finite comparison bounds are correct. They yield the claimed actual critical result for every fixed odd number of distinct distant ports. The complete marked partition extension (27a) follows with the stated constant, and the exact single-current diagnostic (29) is correct. The proof retains a qualitative pair-current exterior modulus and does not imply a first-order or conformal estimate.

The reviewed object is [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), including (27a) and its final addition (29):

| Property | Reviewed value |
| --- | --- |
| Bytes | 22182 |
| SHA256 | 5a104281b49128123dadf5cd230ae96f5a27a9b92dfcad7b31d4bae1fc9765b1 |
| Git blob | d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4 |

I read all seven sections and checked the finite identities before applying any critical input. I had independently checked the proposed mixture mechanism before the complete author draft was available; I subsequently checked its written constants, infinite-volume passage, source geometry, added partition statement, and final two-terminal diagnostic. The primary-source reading and its precise limits are recorded below. No enumeration, current-count cutoff, numerical experiment, or mathematical program was used. The author file, earlier frozen work, and other units were not modified.

## 1. The mixture has exactly the claimed density on total currents

Use the author's finite connected graph, positive finite couplings, odd distinct port set \(P\), and root \(x\notin P\). For a fixed port \(p\), write \(B_p=P\setminus\{p\}\) and \(\gamma_{x,p}=\mathcal L(\mu_{xp}+\mu_{B_p})\). The unnormalized switching identity is

\[
Z_{xp}Z_{B_p}E_{\gamma_{x,p}}F
=Z_0Z_{A_x}
E_{\nu_x}\!\left[F\mathbf1_{\{x\leftrightarrow p\}}\right]
\tag{R1}
\]

for every bounded function of the actual integer total current.

Here the compatibility event really is \(x\leftrightarrow p\). On the \((0,A_x)\) side, every total-current component has even \(A_x\)-parity. Replacing \(A_x\) by \(B_p\) removes exactly \(x,p\): all component parities stay even if these points are in one component, whereas their two different components both become odd if they are disconnected. On the other side, the first current has only \(x,p\) as sources and supplies the required path.

Dividing (R1) by \(Z_0^2\) gives author (8). In particular,

\[
\frac{d\gamma_{x,p}}{d\nu_x}
=\frac{f_x}{G_{xp}h_p}\mathbf1_{\{x\leftrightarrow p\}}.
\]

After multiplying by \(a_{x,p}=G_{xp}h_p/S_x\) and summing over ports,

\[
\frac{d\lambda_x}{d\nu_x}
=\frac{f_x}{S_x}\sum_{p\in P}
\mathbf1_{\{x\leftrightarrow p\}}
=\frac{f_xK_x}{S_x}.
\]

Its integral is one, so \(S_x=f_x\Omega_x\). This proves both identities in (7), with every normalizer in its correct position.

There is no unproved comparison between arbitrary source sectors here. Each summand is a switching identity with one explicit connection indicator. Nor is a port chosen uniformly without bias: summing the indicators produces \(K_x\), and that exact multiplicity bias is retained in \(\lambda_x\).

All statements concern the total integer current. They are stronger than support identities in that the test function in (R1) may inspect counts. They do not identify the two colored laws; no subsequent step needs such an identification.

## 2. The inverse exterior tilt loses only a positive subprobability

The deterministic identity

\[
\widehat K_W=K_x+M_W^x
\]

is valid without any stochastic assumption. A port component meets \(W\) if and only if it has a first-entry path using edges not wholly contained in \(W\). The root component supplies its own ports. All other components meeting \(W\) supply disjoint additional port sets. Retaining crossing edges is essential to this identity.

On the two source laws, \(1\le K_x\le\widehat K_W\le k\). The same support statement holds for the mixture, either directly from its pair current or from its positive density. Thus the author's common exterior function \(h_W=1/\max(1,\widehat K_W)\) agrees almost surely with \(1/\widehat K_W\).

Define a measure on the exterior sigma algebra by

\[
\zeta_x(F)=E_{\nu_x}\!\left[
\frac{M_W^x}{\widehat K_W}\mathbf1_F\right].
\]

This is a positive measure of mass \(e_x\), even though \(M_W^x\) itself need not be exterior measurable. For every exterior event \(F\), the full density gives

\[
\Omega_x\int_Fh_W\,d\lambda_x^{\mathrm{ext}}
=E_{\nu_x}\!\left[\frac{K_x}{\widehat K_W}\mathbf1_F\right]
=\nu_x^{\mathrm{ext}}(F)-\zeta_x(F).
\tag{R2}
\]

Therefore the object on the left is a subprobability dominated by the original exterior law. Its mass is \(1-e_x\), bounded below by \(1/k\). If \(e_x>0\), normalize \(\zeta_x\) to \(\rho_x\); then

\[
\nu_x^{\mathrm{ext}}
=(1-e_x)\widehat\nu_x+e_x\rho_x.
\tag{R3}
\]

When \(e_x=0\), the two probability measures are equal. Equation (R3) proves the exact TV estimate

\[
\operatorname{TV}(\nu_x^{\mathrm{ext}},\widehat\nu_x)
\le e_x\le\beta_x,\qquad
\beta_x=\nu_x(M_W^x>0).
\tag{R4}
\]

There is no factor \(1/(1-e_x)\) in (R4). This is the main normalization advantage of preserving the positive discarded measure.

I also checked Lemma 3 independently through a different formula. For probability measures \(P,Q\), a common \(h\in[m,M]\), and \(q=Q(h\mathbf1_F)/Q(h)\),

\[
\frac{P(h\mathbf1_F)}{P(h)}
-\frac{Q(h\mathbf1_F)}{Q(h)}
=\frac{(P-Q)\bigl(h(\mathbf1_F-q)\bigr)}{P(h)}.
\]

The numerator's test function has oscillation at most \(M\): its values on \(F\) are at most \(M(1-q)\), and those on \(F^c\) are at least \(-Mq\). Since \(P-Q\) has zero mass,

\[
\left|(P-Q)\bigl(h(\mathbf1_F-q)\bigr)\right|
\le M\,\operatorname{TV}(P,Q).
\]

Dividing by \(P(h)\ge m\) and taking the supremum proves the factor \(M/m\). The author's ordered-denominator proof is also correct. Thus the factor is \(k\) in this application; an extra factor two is unnecessary.

## 3. The finite TV and multiplicity constants are correct

For each fixed \(p\), drawing an independent exterior current with law \(\mu_{B_p}\) and adding its counts is one common Markov kernel. It is the same kernel for the \(up\) and \(vp\) input laws. Consequently

\[
\operatorname{TV}(\gamma_{u,p}^{\mathrm{ext}},
\gamma_{v,p}^{\mathrm{ext}})
\le\epsilon_p(W).
\]

Adding and subtracting the mixture with \(u\)-weights and \(v\)-component laws gives exactly

\[
\operatorname{TV}(\lambda_u^{\mathrm{ext}},
\lambda_v^{\mathrm{ext}})
\le \operatorname{TV}(a_u,a_v)
+\sum_pa_{u,p}\epsilon_p(W)
=D_W.
\tag{R5}
\]

The extra current's even source set \(B_p\) may be large or geometrically irregular. Its source positions are not placed under Panis's hypotheses. Independence and a common kernel are the only properties used in (R5).

Applying the common tilt bound and (R4) gives

\[
\operatorname{TV}(\nu_u^{\mathrm{ext}},\nu_v^{\mathrm{ext}})
\le e_u+e_v+kD_W,
\]

which is author (15).

The direct estimate for \(\Omega\) in (16) is valid and avoids another count-expectation error. From (R2),

\[
\lambda_x^{\mathrm{ext}}(h_W)
=\frac{1-e_x}{\Omega_x},
\qquad
\frac1{\Omega_x}
=\lambda_x^{\mathrm{ext}}(h_W)+\frac{e_x}{\Omega_x}.
\]

Since \(\operatorname{osc}(h_W)\le1-1/k\), (R5) yields

\[
\left|\frac1{\Omega_u}-\frac1{\Omega_v}\right|
\le\left(1-\frac1k\right)D_W
+\frac{e_u}{\Omega_u}+\frac{e_v}{\Omega_v}.
\]

Multiplication by \(\Omega_u\Omega_v\) gives the more informative intermediate inequality

\[
|\Omega_u-\Omega_v|
\le
\left(1-\frac1k\right)\Omega_u\Omega_vD_W
+\Omega_ve_u+\Omega_ue_v.
\tag{R6}
\]

Using \(1\le\Omega_x\le k\) produces precisely

\[
|\Omega_u-\Omega_v|
\le k(k-1)D_W+k(e_u+e_v).
\]

No further \(E M_W^x\) term is needed. At \(k=1\), both \(e\)'s vanish and \(\Omega_u=\Omega_v=1\), as these formulas require.

For the weights, let \(r_p=G_{vp}/G_{up}\) and \(\bar r=\sum_pa_{u,p}r_p\). If \(|r_p-1|\le\eta<1\), then

\[
\frac12\sum_p|a_{v,p}-a_{u,p}|
=\frac1{2\bar r}\sum_pa_{u,p}|r_p-\bar r|
\le\frac{\eta}{1-\eta}.
\]

The bound uses only relative pair errors, so no small \(h_p\), \(S_x\), or \(f_x\) is divided into an absolute error. Finally,

\[
\frac{f_v}{f_u}
=\bar r\,\frac{\Omega_u}{\Omega_v}.
\]

The denominator \(\Omega_v\ge1\) verifies author (20) directly from (R6). Both ratio orientation and the \(1+\eta\) factor are correct.

## 4. The full marked partition has the asserted deterministic exterior representation

For clarity, the formal marked set is \(P\cup\{\star\}\). The symbol \(\star\) means \(u\) under \(\nu_u\) and \(v\) under \(\nu_v\). These two physical roots are not retained as two separate marks.

Let \(\Phi_W\) be the measurable map from an exterior total current to the marked partition obtained by wiring all vertices of \(W\) into \(\star\). If \(M_W^x=0\), any component carrying a port and meeting \(W\) must be the root component. All its ports have first-entry exterior paths to the wired vertex. Any component carrying a port and avoiding \(W\) is already entirely exterior. Wiring can neither split that component nor attach it to \(W\).

It follows that

\[
\mathcal R_x=\Phi_W(N^{\mathrm{ext}})
\quad\text{on }\{M_W^x=0\}.
\tag{R7}
\]

The canonical coupling using the same sample \(N\) therefore gives

\[
\operatorname{TV}\!\left(
\mathcal L_{\nu_x}(N^{\mathrm{ext}},\mathcal R_x),
\mathcal L_{\nu_x}(N^{\mathrm{ext}},\Phi_W(N^{\mathrm{ext}}))
\right)\le\beta_x.
\]

The map \(z\mapsto(z,\Phi_W(z))\) is common to both exterior laws. TV contracts under this map; indeed it is preserved because its first coordinate recovers \(z\). The triangle inequality gives

\[
\begin{aligned}
&\operatorname{TV}\!\left(
\mathcal L_{\nu_u}(N^{\mathrm{ext}},\mathcal R_u),
\mathcal L_{\nu_v}(N^{\mathrm{ext}},\mathcal R_v)\right)\\
&\qquad\le\beta_u+\beta_v+
\operatorname{TV}(\nu_u^{\mathrm{ext}},\nu_v^{\mathrm{ext}})\\
&\qquad\le2(\beta_u+\beta_v)+kD_W.
\end{aligned}
\tag{R8}
\]

This proves (27a), including its joint-law form. It controls the distribution of \(K_x\), every connection event among the ports and the root sentinel, and their joint dependence on all exterior total counts.

It does not track the unused near root as a second separate marked vertex. It also does not automatically control the marked partition after an additional current is added to the graph. The author's explicit restriction to the original total-current law is correct.

## 5. Infinite-volume order and the actual uniform estimates

The equality of total-current measures is established before taking an exterior supremum. For each fixed finite \(u,v,P,W\), free-box current laws converge. The relevant marked components of any fixed-source two-current union are almost surely finite in the specified critical state. A record fixing those components to finite vertex sets specifies finitely many internal and crossing-edge conditions. One may therefore pass (R1) multiplied by such a record and a cylinder test function through free exhaustion, sum the finite records, and then apply a monotone-class argument.

This proves the full infinite-volume density identity. All later exterior relations are identities or bounded-measure inequalities on that already defined probability space. In particular, a nonlocal connection event was not silently treated as a cylinder, and finite-volume TV suprema were not exchanged with a box limit. The passage uses fixed-source two-current finiteness, not finiteness of a general three-current union.

The primary pin for this step is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2, footnote 3 and (3.10)](https://arxiv.org/html/1912.07973v4#S3.SS2), reopened for this review. The same local-record passage is spelled out in the previously audited [annealed note, §3](annealed-domain-mixing.md) and [source-multiplicity-response.md, §2](source-multiplicity-response.md).

The author's definition of \(\mathfrak m_n(R)\) includes crossing edges. For a tolerance supplied by Panis at radius \(N\), \(R\ge N+1\) is sufficient: an edge not wholly inside \(\Lambda_R\) has one endpoint outside \(\Lambda_R\), and its nearest neighbor also lies outside \(\Lambda_N\). Its remote source \(p\notin\Lambda_R\) satisfies the theorem's outer-source condition. Increasing \(R\) shrinks both the observed sigma algebra and the source range in the supremum. Thus the monotonicity and limit (22) are correct.

For \(P\cap\Lambda_m=\varnothing\), the existing root-excluding estimate gives

\[
\beta_x\le
\sum_{z\in\partial_{\mathrm{in}}\Lambda_R}
\sum_{\{s,t\}\subset P}
\omega_{st}(A_x)\frac{G_{zs}G_{zt}}{G_{st}}.
\tag{R9}
\]

The root is strictly inside the window here, so every displayed boundary point is distinct from the full source set. The factors \(\omega_{st}\le1\), the boundary has order \(R^2\), and each of the two source distances is at least \(m-R\). The established bridge bound therefore proves (24). It does not insert a pair involving the near root.

The relative two-point estimate may be telescoped along a fixed lattice path within the fixed near-root box. Its length depends only on \(n\), while the distance to every remote port is at least \(m-O(n)\). The product of its one-step ratios is \(1+O_{\kappa,n}(m^{-\kappa})\), proving the orientation used in (25). This argument does not require the ports to be mutually separated or to lie within a common bounded-diameter region.

For large \(m\), \(\eta\le1/2\), so (19), (21), and (25) give

\[
D_{\Lambda_R}
\le\mathfrak m_n(R)+C_{\kappa,n}m^{-\kappa}.
\tag{R10}
\]

Combining (R4), (R6), (R8), and (R9)–(R10) verifies all terms in (26) and the matching qualitative modulus for (27a). With \(R=\lfloor m^{\kappa/4}\rfloor\), eventually \(m-R\ge m/2\), and

\[
R^2(m-R)^{-\kappa}\le C_\kappa m^{-\kappa/2}.
\]

This proves the concrete choice in (27). The resulting convergence is uniform for fixed \(n,k,\kappa\), because neither the primary pair modulus nor the two explicit error bounds depend on the remote ports' directions, mutual distances, or diameter.

The repeated-insertion paragraph has the appropriate scope. Reducing a distant odd spin list modulo two leaves a nonempty odd source set of size bounded by the list length. The spin identity reduces exactly, so taking the maximum over finitely many possible surviving cardinalities is legitimate. Current and marked-partition statements continue to refer to that surviving set; no occurrence-count theorem is inferred without reduction.

## 6. Primary mixing audit and dimensional boundary

I independently reopened [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, Lemma 2.3, and all of §5, including (5.37). The actual input here is (2.10), with one pair current and \(\beta=\beta_c\).

The cited v1 proof needs the following formula-level readings:

| Location | Correct reading used in the audit |
| --- | --- |
| (5.10) | The left event contains \(\mathcal G^c\), matching the right side. |
| (5.23), (5.26) | The displayed vacuum \(H_s,F_s\) bounds are interchanged relative to definitions (5.11)–(5.12). |
| (5.25) | Current crossing is at most conditioned FK crossing; the finite endpoint minimum must cover \(\Lambda_M\). |

More explicitly, the corresponding safe bounds, in the paper's scale notation, are

\[
\begin{aligned}
P^0(F_s)&\le
\phi_{\beta_c}(\partial\Lambda_n\leftrightarrow\partial\Lambda_m),\\
P^0(H_s)&\le
\phi_{\beta_c}(\partial\Lambda_M\leftrightarrow\partial\Lambda_N),\\
P^{xu}(H)&\le
\frac{\phi_{\beta_c}(\partial\Lambda_M\leftrightarrow\partial\Lambda_N)}
{a_M},\qquad
a_M=\min_{z,z'\in\Lambda_M}G_{\beta_c/2}(z,z')>0.
\end{aligned}
\tag{R11}
\]

The last inequality follows by sprinkling and then discarding the conditioning event from the numerator. Its denominator is bounded below because both \(x,u\) lie in \(\Lambda_M\).

The noncircular order is

\[
r\ \longrightarrow\ m\ \longrightarrow\ M\ \longrightarrow\ N,
\qquad M/2\ge m^\gamma,\quad\gamma>2.
\tag{R12}
\]

The inner bound is \(Cr^2/m+\phi_{\beta_c}(\partial\Lambda_n\leftrightarrow\partial\Lambda_r)\). Thus \(r,m\) can be fixed before selecting sufficiently many regular scales through \(M\); \(N\) then makes (R11) small. A fixed ratio \(M/m\) alone would not justify arbitrary abundance.

For (2.10), take the inner event to be the whole space in (5.31). The intermediate weights have the same support for \(x,x'\), because \(\mathbb A_y\) does not depend on the near root. Property P2 gives

\[
\sum_z|\delta(z,x,y)-\delta(z,x',y)|\le Cn/m.
\]

The common outer component laws then give the comparison directly; no regularity assumption on \(y\) is needed.

### What was checked in the concentration reference

I also read [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §6.2, Proposition 6.6 and its complete proof (6.20)–(6.30)](https://arxiv.org/html/1912.07973v4#S6.SS2), including both off-diagonal and diagonal scale cases. Its normalized weighted connection count has mean one by switching. The proof bounds its second moment through regular-scale pair-connection estimates; product currents are then handled by independence. That step precedes the annular decoupling argument.

The applied three-dimensional concentration formulation is Panis Lemma 5.4. This review does not claim a fresh proof of every regular-scale input cited there. In particular, it does not use the quantitative statement of ADC Lemma 6.7, whose stated range is \(d\ge4\), or transfer ADC Theorem 6.4's logarithmic error to \(d=3\). The paper's own discussion following Theorem 6.4 identifies this dimensional boundary. The author note respects it.

These version-specific readings preserve the qualitative critical proof. They supply no polynomial choice of the exterior radius, no rate for \(\mathfrak m_n\), and no uniform finite-volume theorem.

## 7. The exact two-terminal diagnostic retains both source normalizers

The assumptions of author (29) are precise: the only vertices of \(W\) incident to exterior edges are \(u,v\), the single external source is \(p\notin W\), the internal correlation is \(0<\tau=G_{uv}(G[W])<1\), and \(G_{up}(G)=G_{vp}(G)\).

Partition the admissible exterior currents into \(E_u,E_v\) according to their unique odd terminal in \(W\). There is exactly one such terminal because their only source outside \(W\) is \(p\), and only \(u,v\) can be boundary vertices. Write

\[
H_u=\sum_{m\in E_u}w_{\mathrm{ext}}(m),\qquad
H_v=\sum_{m\in E_v}w_{\mathrm{ext}}(m),\qquad
C=Z_0(W).
\]

These are complete count sums. The two global source partitions factor as

\[
Z_{up}(G)=C(H_u+\tau H_v),\qquad
Z_{vp}(G)=C(\tau H_u+H_v).
\tag{R13}
\]

The assumed equality of spin correlations implies equality of these current source partitions, since the global vacuum normalizer is common. Therefore

\[
(1-\tau)(H_u-H_v)=0.
\]

Since \(\tau<1\) and both global source normalizers are positive, \(H_u=H_v>0\). It follows that the first law assigns sector probabilities

\[
\left(\frac1{1+\tau},\frac{\tau}{1+\tau}\right),
\]

and the second law reverses them. In each sector, the remaining conditional exterior distribution is just \(w_{\mathrm{ext}}(m)/H_u\) or \(w_{\mathrm{ext}}(m)/H_v\), common to both source laws. Hence

\[
\operatorname{TV}\!\left(
\mu_{up}|_{\mathcal E_W},\mu_{vp}|_{\mathcal E_W}
\right)
=\frac{1-\tau}{1+\tau}.
\tag{R14}
\]

Equivalently, their density ratio is \(\tau\) on \(E_u\) and \(\tau^{-1}\) on \(E_v\). This derivation verifies the same answer without inferring sector probabilities from a ratio alone.

For the stated application, I separately read the exact pair-matching formulas (8)–(13) and the root-network construction in §6 of [two-point-and-augmentation-obstruction.md](two-point-and-augmentation-obstruction.md). In that note the roots are named \(u,w\), and \(v\) is an exterior hub. Tracing its hub graph gives the displayed \(c_v,c_w\), and its matching parameter is exactly \(x=c_w/c_v\). Attaching the pendant root and restoring the root edge therefore gives equal root-to-port correlations for every port. In the expanded graph, \(W=\{u,w,z_1,z_2\}\) has only the two indicated boundary attachments and has internal correlation \(t_{\mathrm{eff}}(y)\to g_*<1\). These facts justify the use of (R14) and its positive limiting value in author §7.

This is a statement about the exterior marginal of a single pair current. Adding an independent vacuum current is a Markov operation and can reduce TV. Neither the author nor this review assigns the same exact value to that resulting total-current discrepancy.

## 8. The individual normalized covariance and the final scope

The covariance conclusion (28) uses a separate exact identity:

\[
\frac{\delta_u}{q_u}
=\Omega_v-\Omega_u+\alpha_u.
\tag{R15}
\]

Its sign and root order agree with the [exact transport theorem](exact-singleton-product-transport.md) and the [deterministic-window note](deterministic-window-augmentation-modulus.md). The new proof controls the difference of the two \(\Omega\)'s. The already established window bound controls the nonnegative \(\alpha_u\) by the nonroot error and \((k-1)b_R\). Therefore their sum gives (28), in each direction, with \(b_R\downarrow0\) at fixed roots.

This use of (R15) is necessary: the partition record in (27a) contains one root sentinel, not the unused second near vertex appearing in \(\mathbf1_{\{u\leftrightarrow v\}}\). The author does not try to infer this covariance solely from that partition statement.

The finite result requires the exterior pair-law discrepancy \(\epsilon_p(W)\), in addition to scalar pair ratios and nonroot errors. Thus the contextual references in §7 to separate scalar-data obstructions do not contradict the theorem. The new proof does not depend on the validity of those examples, and this review does not replace their own independent full-file reviews.

The additional conclusion within the unit is a comparison of full exterior total-current laws for any fixed odd number of remote sources, and of their complete marked root-port partitions, in the specified actual critical state. The three-port zeroth-order spin consequence was already available and is correctly identified as such. The new comparison also makes the individual normalized rooted covariance vanish qualitatively through (R15).

All limits keep the roots in a fixed lattice box. The displayed error still contains \(\mathfrak m_n\), and the covariance bound additionally contains \(b_R\). Dividing these bounds by the mesh, summing them over a macroscopic path, assigning a finite-distance sign, or adjoining a further current to the marked connectivity graph requires additional work. No rotation, first-order Ward, fixed pure-power normalization, or full conformal scaling-limit claim follows from this review.

The reviewed proof is mathematically accepted with its stated hypotheses and scope. No correction to the author note is required.
