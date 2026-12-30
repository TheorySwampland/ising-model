# Occupied branch mass in a prescribed Gaussian observation window

Research batch 27, **Ising 3.3.2**. This complete proof incorporates the branch-energy contributor and the two-visit auditor, with root reconstruction and integration. Their input audit is [preserved separately](occupied-branch-input-audit.md); it is a contributing record, not an author-independent review. The [separate complete review](review-occupied-source-components.md) examines this proof and its [global activity companion](occupied-branch-activity.md). Other units remain read-only, and the original non-Gaussian conformal-limit proposition remains open.

The new connection is a conditional-parity finite-energy comparison for the **occupied union support**, followed by a local second-moment consequence in the unchanged full Gaussian source law. The augmented one- and two-visit estimates are old inputs, already proved in this unit's work/native-path-capacity-anchor.md, §2, and attributed there to Aizenman--Duminil-Copin, Proposition A.3. No new two-visit theorem is claimed.

The main finite-energy constant below is
\[
p_\beta=\tanh^2\beta,\qquad \vartheta_\beta=p_\beta^3=\tanh^6\beta.
\tag{OL1}
\]
The improvement from the vacuum-only constant \(1-\operatorname{sech}\beta\) to \(p_\beta\) was communicated by the separate two-visit auditor: condition the parity graphs of **both** currents. A later directed source reading found the same exact parity/padding representation already in [unit 3.3.4, GG33–GG37](https://github.com/TheorySwampland/ising-model/blob/124453281b0ab0f722675717893e5a2ae3d5ed6f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md), where it is used for adaptive bridges in two original sourced currents. The representation itself is credited existing input, independently re-derived below for our sourced-plus-vacuum law. The new use here is the occupied-branch comparison and its spatial consequences. There is no promise here after conditioning on the complete first current.

## 1. The source law and the observing weights

Let \(H=(V_H,E_H)\) be a finite simple graph, with free zero-field Ising boundary conditions and the same finite coupling \(\beta>0\) on every present edge. Let \(w\ge0\) be nonzero, and set
\[
G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H,\quad
F_z=\sum_xw_xG_H(x,z),\quad
V_w=\sum_{x,y}w_xw_yG_H(x,y)>0.
\tag{OL2}
\]
Choose ordered endpoints \((a,b)\) with probability
\[
\pi_w(a,b)=\frac{w_aw_bG_H(a,b)}{V_w}.
\tag{OL3}
\]
Zero-weight pairs are omitted. Given the endpoints, take two independent original integer currents \(n_1,n_2\), with boundaries \(a\triangle b\) and \(\varnothing\). Let
\[
\omega_e=\mathbf1_{\{n_{1,e}+n_{2,e}>0\}},\qquad
K=K_a(\omega).
\]
Here \(K\) is the complete component of the first marked endpoint in the occupied union support. When \(a=b\), both current boundaries are empty, and the marked endpoint is retained even if isolated. We call this augmented law \(Q_{w,H}\). This notation is the convention of the weighted-clock note; the native-capacity note uses \(Q_w\) for a different, native record, so its symbol must not be imported without this qualification.

Let \(D\subseteq V_H\) consist of vertices with at least three distinct incident edges in \(H\). For deterministic observing weights \(f\ge0\), supported in \(D\), define
\[
M_f=\sum_zf_z\mathbf1_{\{z\in K\}},\qquad
L_f=\sum_zf_z\mathbf1_{\{z\in K,\ d_\omega(z)\ge3\}},
\quad
d_\omega(z)=\sum_{e\ni z}\omega_e.
\tag{OL4}
\]
These are respectively the observed component mass and the observed **occupied branch** mass. The observing weights \(f\) do not enter (OL3), \(F\), or \(V_w\). In particular, \(f=w\mathbf1_D\) does not replace the original source \(w\) by a source confined to \(D\).

The degree in (OL4) counts occupied edges of \(n_1+n_2\). It is not the degree of the induced ambient graph \(H[K]\). It is also not the odd-edge degree or component of \(n_1\).

## 2. The finite-energy comparison

**Proposition 1.** For every integer \(k\ge1\),
\[
\boxed{
\vartheta_\beta^k E_{Q_{w,H}}M_f^k
\ \le\ E_{Q_{w,H}}L_f^k
\ \le\ E_{Q_{w,H}}M_f^k.}
\tag{OL5}
\]
More generally, the same comparison holds for mixed products \(M_{f_1}\cdots M_{f_k}\) and \(L_{f_1}\cdots L_{f_k}\), for nonnegative deterministic observers satisfying the same incident-edge condition.

### 2.1 Conditional product measure

For a current with boundary \(A\), its finite-graph probability is proportional to
\[
\mathbf1_{\{\partial n=A\}}\prod_{e\in E_H}\frac{\beta^{n_e}}{n_e!}.
\]
Condition on the endpoints and on both complete parity configurations
\(\eta_{i,e}=n_{i,e}\pmod2\). They satisfy their respective boundary constraints. Given these parity configurations, the edge counts are independent over edges and over the two currents. An even count has probabilities proportional to
\(\beta^{2j}/(2j)!\), normalized by \(\cosh\beta\); an odd count has probabilities proportional to
\(\beta^{2j+1}/(2j+1)!\), normalized by \(\sinh\beta\).

Consequently the support indicators \((\omega_e)\) are independent after this conditioning. An edge with at least one odd parity is occupied with probability one. An edge with both parities even is absent with probability
\[
\Pr(n_{1,e}=n_{2,e}=0\mid\eta_1,\eta_2)
=\operatorname{sech}^2\beta,
\]
and hence occupied with probability \(p_\beta\). This is an exact conditional product measure with probabilities in \(\{p_\beta,1\}\). The unconditional current law is not being claimed to satisfy a support FKG inequality.

### 2.2 Connection and the fixed stars

For each \(z\in D\), choose deterministically three distinct incident edges \(T_z\). For a labelled query tuple \((z_1,\ldots,z_k)\), put
\[
A=\{z_1,\ldots,z_k\in K\},\qquad
T=\bigcup_{j=1}^kT_{z_j},\qquad
B=\{\omega_e=1\text{ for every }e\in T\}.
\]
Both \(A\) and \(B\) are increasing in the support indicators. In the conditional product measure of §2.1, Harris' inequality gives
\[
\Pr(A\cap B\mid a,b,\eta_1,\eta_2)
\ge \Pr(A\mid a,b,\eta_1,\eta_2)
     \Pr(B\mid a,b,\eta_1,\eta_2)
\ge p_\beta^{3k}\Pr(A\mid a,b,\eta_1,\eta_2).
\tag{OL6}
\]
Indeed, \(|T|\le3k\), and every factor in the product probability of \(B\) is at least \(p_\beta\). Repeated query vertices and overlapping stars only reduce the number of required random edges. The endpoint pair may also coincide.

For clarity, the product-measure Harris inequality used here can be proved by induction on the number of Bernoulli coordinates. For one coordinate, the covariance of increasing functions is
\(p(1-p)(u(1)-u(0))(v(1)-v(0))\ge0\).
Conditional covariances and the covariance of the conditional means preserve this inequality when another independent coordinate is added. Deterministic coordinates cause no difficulty.

On \(A\cap B\), every queried vertex belongs to \(K\) and has occupied degree at least three. Integrating (OL6) over the conditioned data yields
\[
Q_{w,H}(z_j\in K,\ d_\omega(z_j)\ge3\ \forall j)
\ge\vartheta_\beta^k Q_{w,H}(z_j\in K\ \forall j).
\tag{OL7}
\]
Expanding the nonnegative finite sums in \(M_f^k\) and \(L_f^k\) proves (OL5). The mixed-product assertion uses the same expansion with coefficient \(\prod_jf_j(z_j)\). The upper comparison follows pointwise from \(L_f\le M_f\).

### 2.3 Optional six-neighbor constant

If every observing vertex has six incident edges in \(H\), one may replace \(\vartheta_\beta\) everywhere in (OL5)--(OL7) by
\[
q_\beta
=\Pr\{\operatorname{Binomial}(6,p_\beta)\ge3\}
=\sum_{j=3}^6\binom6j p_\beta^j(1-p_\beta)^{6-j}.
\tag{OL8}
\]
Given the parity graphs, each event \(\{d_\omega(z_j)\ge3\}\) is increasing and has probability at least \(q_\beta\). Apply conditional Harris first to the common connection event and then successively to these degree events. Their dependence through overlapping incident edges is handled by positive association; independence of the degree events is not asserted. Repeated labels also obey the resulting lower bound. The more portable constant (OL1) suffices below.

This is a positive-moment comparison. By itself, it does not compare Laplace transforms with negative arguments, negative moments, or the lower tails of \(L_f/M_f\).

## 3. Old visit estimates and the weighted second moment

The already established augmented one- and two-visit inputs are
\[
Q_{w,H}(z\in K)=\frac{F_z^2}{V_w},\qquad
Q_{w,H}(z,u\in K)\le
\frac{2F_zG_H(z,u)F_u}{V_w}.
\tag{OL9}
\]
Their previously proved stronger subtraction is not needed here. In particular, no higher-step current visitation bound is introduced.

Tonelli, or finite expansion, gives for any nonnegative observer
\[
E M_f=\frac1{V_w}\sum_zf_zF_z^2,\qquad
E M_f^2\le
\frac2{V_w}\sum_{z,u}f_zF_zG_H(z,u)f_uF_u.
\tag{OL10}
\]
Thus, with \(\lambda=\sup_zF_z\), \(W=\sum_zw_z\), and \(S=V_w/W\),
\[
S\le E M_w\le\lambda,\qquad
E M_w^2\le2\lambda^2,
\tag{OL11}
\]
If the positive source vertices all have at least three incident edges in H, Proposition 1 also gives
\[
\vartheta_\beta S\le E L_w\le\lambda,\qquad
E L_w^2\le2\lambda^2.
\tag{OL12}
\]
For the lower first moment in (OL11), weighted Cauchy--Schwarz gives
\((\sum_z w_zF_z)^2\le W\sum_z w_zF_z^2\).
For the second moment, bound both potential factors in (OL10) by \(\lambda\) and retain
\(\sum_{z,u}w_zG_H(z,u)w_u=V_w\).

Equations (OL10)--(OL11) are direct consequences of the old visit theorem; the point of this note is their use with the occupied-branch comparison and an unchanged source in a prescribed spatial window. Whether an earlier unit already displayed the global second-moment corollary does not affect its status as an old-input consequence.

## 4. Passage to the actual infinite current experiment

The argument in §2 is finite. It is not reapplied by conditioning on an infinite parity sigma-field. Occupied degrees require actual edge-support information, so convergence of component vertex sets alone is also insufficient.

Fix a Gaussian width \(N\), and first fix a finite endpoint-source cutoff
\(w_{N,L}=w_N\mathbf1_{\Lambda_L}\). Exhaust induced free outer boxes \(H\). At each finite stage use its own correlations, source field and variance. A finite observer set \(D\) and all its incident stars are inside \(H\) once \(H\) is sufficiently large.

For a larger localization cube \(\Lambda_R\), the already adopted free-graph reflected screen gives
\[
Q_{N,L,H}(K\not\subseteq\Lambda_R)\le C_{N,L}/R
\tag{OL13}
\]
on a sufficiently large outer-box tail. This is the fixed-\(N,L\) estimate established in batch 26 from the original unit's unconditional screen, equations (7)--(11). It applies to coinciding endpoints. No bound uniform in the varying source cutoffs is needed.

At fixed \(R\), a finite component record consists of the marked endpoints, its vertices, the two currents' integer counts on its internal edges, and zero counts on every edge crossing its collar. The already retained finite-pair current convergence concerns these full integer edge records. On any fixed finite edge set, convergence of the countable discrete probability law gives convergence in total variation: choose a finite set of count records carrying all but an arbitrary small limiting mass, pass each of those finitely many atoms, and then bound the two remaining tails.

On the event \(K\subseteq\Lambda_R\), any fixed queried connection and any queried occupied degree are determined by such finite edge data in \(\Lambda_{R+1}\). Errors from the complementary event are bounded by (OL13), in both the finite and the limiting laws. First pass the finite integer record at fixed \(R\), then let \(R\to\infty\). This proves convergence of the bounded indicators in (OL7), and of every bounded function of a finitely supported observer. It also identifies a complete, almost surely finite augmented component under each limiting finite-pair law.

After the outer-box limit, remove the endpoint-source cutoff. With the prescribed infinite kernel \(G\), the endpoint law for \(w_{N,L}\) is exactly the full endpoint law conditioned on both endpoints belonging to \(\Lambda_L\). Therefore
\[
\|\pi_{N,L}-\pi_N\|_{\rm TV}
=1-\frac{V_{N,L}}{V_N}\longrightarrow0,\qquad
\|Q_{N,L}-Q_N\|_{\rm TV}
\le1-\frac{V_{N,L}}{V_N}.
\tag{OL14}
\]
The second inequality uses the same infinite finite-pair current kernel for both mixtures. It applies to bounded functions of the complete record, including queried occupied degrees.

Thus (OL7) and (OL9) hold in the canonical original full-source law \(Q_N\). For a nonnegative summable observer \(f\), take finite observer cutoffs independently of the endpoint-source cutoffs. The deterministic bounds
\[
0\le M_f-M_{f\mathbf1_D}\le\sum_{z\notin D}f_z,\qquad
0\le L_f-L_{f\mathbf1_D}\le\sum_{z\notin D}f_z
\tag{OL15}
\]
pass every fixed positive integer moment, since \(M_f,L_f\le\sum_zf_z<\infty\). Alternatively, the mixed-query expansions and Tonelli give the positive-moment inequalities directly, including extended expectations for nonsummable observers.

The second-moment bounds for \(f\le w_N\) are taken only after the unchanged full source law has been identified. A larger observer is not silently treated as a smaller truncated endpoint source. The order is fixed \(N\), fixed endpoint cutoff, outer-box limit, endpoint-source removal, and only then the large real-\(N\) conclusions below. No infinite adaptive deletion history is constructed.

## 5. Local occupied branching at every real Gaussian width

Use the prescribed critical free nearest-neighbor state on \(\mathbb Z^3\), and set
\[
w_N(z)=e^{-|z|^2/(2N^2)},\quad
F_N=G*w_N,\quad
\lambda_N=F_N(0)=\sup_zF_N(z),\quad
V_N=w_N^{\mathsf T}Gw_N,\quad
\chi_N=\sum_{|z|_\infty\le\lfloor N\rfloor}G(z).
\tag{OL16}
\]
The retained Gaussian comparisons give
\[
\lambda_N\asymp\chi_N,\qquad
V_N\asymp\lambda_NN^3,\qquad
W_N\asymp N^3.
\tag{OL17}
\]
The exact Gaussian lower envelope is
\[
F_N(z)\ge w_N(z)\lambda_N.
\tag{OL18}
\]
Indeed, symmetry \(G(x)=G(-x)\) gives
\[
F_N(z)=w_N(z)\sum_xG(x)w_N(x)
\cosh(z\cdot x/N^2)\ge w_N(z)\lambda_N.
\]
The upper envelope \(F_N\le\lambda_N\) and the comparisons in (OL17) are retained inputs, rather than new exponent assertions.

For any nonempty finite set \(D\), define only an **observer**
\[
f_{N,D}=w_N\mathbf1_D,\quad
L_{N,D}=L_{f_{N,D}},\quad
A_{N,D}=\sum_{z\in D}w_N(z)^3,\quad
V_{N,D}=f_{N,D}^{\mathsf T}Gf_{N,D}.
\tag{OL19}
\]
The experiment remains \(Q_N\), with variance normalizer \(V_N\), not \(V_{N,D}\). Here \(V_{N,D}\) is solely a deterministic upper-bound expression in the observed second moment.

**Proposition 2.** In the original full-source law, with
\(\vartheta=\tanh^6\beta_c>0\),
\[
E L_{N,D}\ge\frac{\vartheta\lambda_N^2}{V_N}A_{N,D},\qquad
E L_{N,D}^2\le\frac{2\lambda_N^2}{V_N}V_{N,D}.
\tag{OL20}
\]
For every \(0<t<1\),
\[
\boxed{
Q_N\!\left\{L_{N,D}\ge
t\,\frac{\vartheta\lambda_N^2A_{N,D}}{V_N}\right\}
\ge
\frac{(1-t)^2\vartheta^2\lambda_N^2A_{N,D}^2}
     {2V_NV_{N,D}}.}
\tag{OL21}
\]

**Proof.** Proposition 1 with \(k=1\), the exact occupation formula, and (OL18) give the first inequality in (OL20). The old two-visit inequality, \(L_f\le M_f\), and \(F_N\le\lambda_N\) give the second. The Paley--Zygmund inequality at \(tE L_{N,D}\), followed by the lower first-moment and upper second-moment bounds, gives (OL21). The displayed threshold is at most \(tE L_{N,D}\), so lowering that threshold preserves the probability bound. Every quantity is finite at this fixed \(N\).

### 5.1 A quantitative cube consequence

Let
\[
D_N(u,r)=\{z\in\mathbb Z^3:|z/N-u|_\infty\le r\}.
\]
For each fixed \(u\in\mathbb R^3\), there are constants \(c_u,C_u>0\) such that, whenever \(0<r\le1/4\), \(rN\ge2\), and the retained all-scale comparisons apply,
\[
\boxed{
Q_N\{L_{N,D_N(u,r)}\ge c_u r^3\chi_N\}
\ge c_u r^3\frac{\chi_N}{\chi_{\lfloor2rN\rfloor}}
\ge c_u r^3.}
\tag{OL22}
\]
In the middle denominator, \(\chi_R=\sum_{|z|_\infty\le R}G(z)\) for integer \(R\). Constants can be reduced to use the same symbol in the threshold and probability. They depend on the model and on \(u\), and are independent of \(r,N\) in the displayed range.

To verify the estimate, on \(D_N(u,r)\) the Gaussian is bounded below by a positive constant depending only on \(u\), uniformly for \(r\le1/4\). The cube contains a comparable number of vertices to \((rN)^3\). Thus
\[
A_{N,D_N(u,r)}\ge c_u(rN)^3.
\]
For each \(z\) in the cube, all other observed vertices are within \(\ell^\infty\) distance \(2rN\); since \(w_N\le1\),
\[
V_{N,D_N(u,r)}
\le |D_N(u,r)|\chi_{\lfloor2rN\rfloor}
\le C(rN)^3\chi_{\lfloor2rN\rfloor}.
\]
Use these bounds and (OL17) in (OL21) with \(t=1/2\). The threshold is bounded below by \(c_u r^3\chi_N\), and the probability is bounded below by the middle expression in (OL22). Finally \(\chi_{\lfloor2rN\rfloor}\le\chi_N\) in the displayed radius range. No small-radius upper susceptibility fraction is assumed.

Every fixed nonempty macroscopic coordinate cube therefore has constants \(c_{u,r},a_{u,r}>0\) such that
\[
\liminf_{N\to\infty,\ N\ {\rm real}}
Q_N\{L_{N,D_N(u,r)}\ge c_{u,r}\chi_N\}
\ge a_{u,r}>0.
\tag{OL23}
\]
For larger \(r\), retain a smaller concentric cube. Since \(w_N\le1\), (OL22)--(OL23) also give the same lower bounds for the **number** of vertices in the observed cube with occupied union degree at least three. The lower count at any fixed cube grows faster than \(N^{4/3}\) on the displayed event, using the already retained strict susceptibility growth. No uniformity as a fixed cube shrinks to a point is asserted beyond the explicit range and constants in (OL22).

## 6. An optional measure compactness consequence

The preceding inequalities also provide an actual-law family of finite random measures, if a spatial object is useful for later work:
\[
\mu_N=\frac1{\chi_N}\sum_{z\in K}w_N(z)\delta_{z/N},\qquad
\ell_N=\frac1{\chi_N}
\sum_{\substack{z\in K\\d_\omega(z)\ge3}}w_N(z)\delta_{z/N}.
\tag{OL24}
\]
These measures satisfy \(\ell_N\le\mu_N\) pointwise. Equations (OL11) and (OL17) give
\[
\sup_{N\ge1} E\mu_N(\mathbb R^3)^2<\infty.
\tag{OL25}
\]
Moreover the exact occupation formula and \(F_N\le\lambda_N\) imply
\[
E\mu_N\{|x|_\infty>R\}
\le C N^{-3}
\sum_{|z|_\infty>RN}e^{-|z|^2/(2N^2)}.
\tag{OL26}
\]
The right side tends to zero as \(R\to\infty\), uniformly for real \(N\ge1\). The elementary Gaussian sum bound gives this uniform integrable tail.

The total-mass and tail estimates imply tightness of the joint laws of \((\mu_N,\ell_N)\) in the space of finite positive measures with weak convergence against bounded continuous functions. One direct construction first bounds the total mass with high probability, then chooses radii \(R_j\) so that the mass outside \(R_j\) is at most \(1/j\) simultaneously with high probability. The resulting deterministic family of measures is bounded and uniformly tight, hence relatively compact. Domination \(\ell_N\le\mu_N\) gives the joint statement.

Every subsequential limit \((\mu,\ell)\) along real widths \(N_j\to\infty\) still satisfies \(0\le\ell\le\mu\). The retained WC19 lower tail, together with \(V_N/W_N\asymp\chi_N\), also implies \(\mu(\mathbb R^3)>0\) almost surely: total mass is continuous for this finite-measure weak topology, and its lower-tail bound is uniform. This argument does not give the same almost-sure assertion for \(\ell\). For such a large-width limit and every nonnegative continuous compactly supported \(g\), its first moments obey
\[
c\int_{\mathbb R^3}g(x)e^{-3|x|^2/2}\,dx
\le E\ell(g)\le E\mu(g)
\le C\int_{\mathbb R^3}g(x)e^{-|x|^2/2}\,dx,
\tag{OL27}
\]
with fixed positive constants. To pass expectations, use (OL25) for uniform integrability of these scalar evaluations; the lattice bounds before passage are (OL18), Proposition 1 with \(k=1\), the occupation identity, and Gaussian Riemann sums. Equation (OL27) is an intensity comparison, not a specified intensity profile or uniqueness theorem.

In particular, some occupied-branch mass survives in probability in any fixed open observation region. The estimates do **not** show that \(\ell\) is almost surely nonzero, that all open regions are charged in a single sample, or that a limiting measure is diffuse. For example, an abstract random atom with a smooth location density can have a smooth strictly positive intensity; this observation only explains the logical gap and is not a counterexample within the Ising law.

## 7. Relation to the unresolved original problem

The results above describe actual occupied branching of the augmented sourced-plus-vacuum component in fixed spatial windows. They strengthen geometric information beyond a count of ambient induced degrees and keep the original source normalization visible.

They give no branching or capacity theorem for the **native odd first-current component**. They also give no lower bound for contact between the two different component laws in the native--augmented collision identity, no positive surviving-pair covariance response, and no control that makes an accepted dense-component interaction bracket positive.

The comparison of positive moments alone does not transfer the weighted-clock lower-tail bound for \(M_w\) to a corresponding lower-tail statement for \(L_w\). The [companion activity proof](occupied-branch-activity.md) supplies such a conditional component argument for the complete unweighted count. Its weighted version still requires a lower bound for induced branch mass in the observer, which has not been proved here. In particular, (OL5) is not promoted to stochastic domination.

No uniform positive Binder defect, fixed critical exponent, full-sequence field law, or conformal covariance follows. The original target remains open.

## Read and attribution record

The contributor directly read:

1. This unit's work/native-path-capacity-anchor.md, §§1--4, including the complete finite one- and two-visit derivation (2.1)--(2.5), source cancellation cases, and the native/augmented distinction. Its primary attribution is Aizenman--Duminil-Copin, arXiv:1912.07973v4, Proposition A.3. This contributor did not independently reopen that primary source during this subtask.
2. This unit's work/weighted-clock-source-mass.md, §§1--4 through (WC20), including its exact ordered source law, Gaussian comparison, and complete-component/source-cutoff passage.
3. The published batch-26 work/source-component-branch-count.md, §5 and the all-scale portion of §6, including (BN20)--(BN23). Its induced branch count is not substituted for occupied degree.
4. The saved exact original-unit source post25-screen-source.json, first 160 lines, with the complete unconditional free-graph screen (7)--(11). The file is pinned in the batch-26 intake to commit 1ceed41df13de010e0050c2f52e16c7a84474de0, blob 61fdeddfa35fc7f014c18f5e737ce4c904ee103a. Only that unconditional screen is used; the white-tangent hypothesis and later white-sequence conclusions are not used.

The Gaussian lower envelope is re-derived in §5. Product-measure Harris is proved in §2.2. The uniform nearest-neighbor coupling and the availability of three (or optionally six) incident edges at the observer are explicit finite-energy hypotheses. This note contains no numerical experiment, no automatic theorem-verification claim, and no independent review of its own new proof.
