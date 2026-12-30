# Exact singleton-product transport from a source pair inside the target

Written 2026-10-06. This note proves the exact single-root transport inequality and, by a ghost construction, the centered singleton-versus-product correlation inequality at arbitrary finite nonnegative site fields. The latter holds for every finite list of port occurrences, with either parity and with repetitions. The proof uses a source pair placed inside the connection target and retains every current normalization. It does not assume the unresolved rooted source ordering with remote added sources.

The new conclusion supersedes the unresolved status of this particular spin inequality in [rooted-connection-source-order.md](../../../../../../../work/rooted-connection-source-order.md) and [positive-field-singleton-response.md](../../../../../../../work/positive-field-singleton-response.md). Those frozen notes remain unchanged. Their conditional counterexample and their finite Ellis–Monroe cone obstruction remain valid: the proof here uses a different current comparison. No claim of priority over the existing literature is made.

## 1. Statements and conventions

Consider a finite zero-field Ising model with finite ferromagnetic pair couplings \(J_{xy}\geq0\). Write

\[
g(L)=\left\langle\prod_{i\in L}\sigma_i\right\rangle,\qquad
G_{xy}=\langle\sigma_x\sigma_y\rangle.
\tag{1}
\]

A list \(L\) consists of marked occurrences. Coincident physical labels are retained in sums over occurrences, while spin products are reduced by \(\sigma_x^2=1\). Removing an occurrence removes exactly one copy. In particular \(G_{xx}=1\).

For an odd list \(P=(p_1,\ldots,p_k)\), define

\[
f_x=g(xP),\qquad
h_i=g(P\setminus i),\qquad
S_x=\sum_{i=1}^kG_{xp_i}h_i,\qquad
D(x;P)=S_x-f_x.
\tag{2}
\]

**Theorem 1: exact spin transport.** For every such finite graph, every odd list \(P\), and every two vertices \(u,w\),

\[
\boxed{D(u;P)\geq G_{uw}D(w;P).}
\tag{3}
\]

The ports may repeat or coincide with either root. When \(u=w\), (3) is an equality. For three distinct ports, \(D(x;P)=-U_4(x,P)\).

The current proof first treats a connected graph with positive couplings on its edges, distinct \(u,w\), and a set of distinct ports disjoint from both roots. In that geometry it yields the stronger positive remainder in (14) below. Section 5 extends the pure-spin inequality to all the stated degeneracies by finite pendant clones and continuity in finite couplings; it does not silently assign the distinct-source remainder to a different current law.

**Theorem 2: nonnegative-field singleton-product inequality.** On any finite ferromagnetic graph with arbitrary finite site fields \(h_x\geq0\), for every vertex \(u\) and every finite list \(P=(p_1,\ldots,p_k)\), including the empty list,

\[
\boxed{
0\leq\operatorname{Cov}_h\!\left(\sigma_u,\prod_{i=1}^k\sigma_{p_i}\right)
\leq
\sum_{i=1}^k
\operatorname{Cov}_h(\sigma_u,\sigma_{p_i})
\left\langle\prod_{j\ne i}\sigma_{p_j}\right\rangle_h.
}
\tag{4}
\]

The lower bound is the usual second Griffiths inequality. The upper bound is proved in Section 6 from (3). At one port it is equality; at two ports it is exactly GHS after expanding the third cumulant. At three ports it is the coefficient-one bound investigated in the preceding notes.

## 2. A component comparison that allows shared sources

For the current proof, assume the graph \(G=(V,E)\) is finite and connected, with \(0<J_e<\infty\) on every edge. For every even source set \(A\), use

\[
w(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
Z_A(G)=\sum_{\partial n=A}w(n),\qquad
\mu_A(n)=\frac{w(n)}{Z_A(G)},\qquad
Q^{A,B}=\mu_A\otimes\mu_B.
\tag{5}
\]

All even source partition functions on \(G\) are positive. Components refer to the positive support of the actual integer total current. No parity-support approximation or current-count truncation is used.

The relevant published source comparison is Duminil-Copin–Lis–Qian, [arXiv:2107.12880v2, Section 3.2, Lemma 3.3](https://arxiv.org/html/2107.12880v2#S3.SS2), version dated 22 November 2021. Its condition puts the newly added sources inside one target of the connection event; the other current's source set is arbitrary. The displayed statement and component proof in that primary version were checked directly for this note. The following complete finite proof fixes the exploration orientation and supplies the arbitrary-coupling generality used here.

**Lemma 3: hitting the added pair.** Let \(T\) be any even source set, let \(B=\{u,w\}\) with \(u\ne w\), and let \(p\) be any vertex. Then

\[
Q^{T,B}(p\longleftrightarrow B)
\geq Q^{T,0}(p\longleftrightarrow B).
\tag{6}
\]

No disjointness between \(T\) and \(B\) is required.

**Proof.** If \(p\in B\), both events are certain. Otherwise, fix a possible component \(C_p=S\) with \(p\in S\) and \(S\cap B=\varnothing\). Every crossing edge between \(S\) and \(V\setminus S\) has count zero in both colors and therefore weight one. Let \(I_{T\cap S}(S;p)\) be the sum of the two inside-current weights, with first sources \(T\cap S\), second sources empty, and with the entire induced inside vertex set \(S\) equal to the component of \(p\). The first inside source set may be nonempty. This constrained inside sum is exactly the same under the two laws being compared.

Complete factorization gives

\[
\begin{aligned}
Q^{T,B}(C_p=S)
&=
\frac{I_{T\cap S}(S;p)\,
Z_{T\setminus S}(G\setminus S)\,
Z_B(G\setminus S)}
{Z_T(G)Z_B(G)},\\
Q^{T,0}(C_p=S)
&=
\frac{I_{T\cap S}(S;p)\,
Z_{T\setminus S}(G\setminus S)\,
Z_0(G\setminus S)}
{Z_T(G)Z_0(G)}.
\end{aligned}
\tag{7}
\]

Here \(G\setminus S\) is the induced graph outside \(S\), which still contains both vertices of \(B\). Thus, whenever the second record has positive probability, their ratio is

\[
\frac{Q^{T,B}(C_p=S)}{Q^{T,0}(C_p=S)}
=\frac{g_B(G\setminus S)}{g_B(G)}
\leq1.
\tag{8}
\]

The inequality is GKS domain monotonicity: delete the couplings incident to \(S\), keeping the outside marked vertices, and compare their two-point correlation with the original one. If a constrained inside or first-current outside partition vanishes, both records in (7) vanish. If \(Z_B(G\setminus S)=0\), the first record vanishes. Hence (7) proves the record inequality also in every case where writing a quotient of record probabilities would be inappropriate.

Summing over \(S\) disjoint from \(B\) bounds the probability of missing \(B\), and taking complements proves (6). In particular, allowing \(w\in T\cap B\) changes neither the common inside factor nor the cancellation of the complete first-current outside partition. QED.

## 3. Root multiplicity increases under the target-pair augmentation

For now, let \(P\) be an odd set of distinct vertices, with \(u,w\notin P\) distinct. Set

\[
A_x=\{x\}\cup P,\qquad Q_x=Q^{0,A_x},\qquad
K_x(N)=|P\cap C_x(N)|,\qquad
\Omega_x=E_{Q_x}K_x.
\tag{9}
\]

Every component contains an even number of \(A_x\)-sources. The root component therefore contains an odd number of ports, so \(1\leq K_x\leq k\) and \(K_x-1\geq0\) configuration by configuration.

Switching \(x,p\) gives \(G_{xp}g(P\setminus p)=f_xQ_x(x\leftrightarrow p)\). Summing over \(p\) proves

\[
S_x=f_x\Omega_x,\qquad
D(x;P)=f_xE_{Q_x}(K_x-1).
\tag{10}
\]

This is the same multiplicity identity as [source-multiplicity-response.md, (3)](../../../../../../../work/source-multiplicity-response.md).

Now use the augmented law

\[
\widetilde Q_w=Q^{A_w,\{u,w\}},
\qquad
\widetilde\Omega_w=E_{\widetilde Q_w}K_w.
\tag{11}
\]

The newly added pair lies in the target \(B=\{u,w\}\). The other current has sources \(A_w\), which share the vertex \(w\) with \(B\). Lemma 3 explicitly permits this overlap.

For every \(p\in P\), apply (6) with \(T=A_w\). Under \(\widetilde Q_w\), the pair current itself connects \(u,w\), so \(p\leftrightarrow B\) is exactly \(p\leftrightarrow w\). The total-current law under \(Q^{A_w,0}\) agrees with that under \(Q_w=Q^{0,A_w}\) after exchanging the two colors. Under this common total law, the number of ports reaching \(B\) is exactly

\[
K_w+M_u^{w,P},\qquad
M_u^{w,P}=|P\cap C_u|\,\mathbf1_{\{w\notin C_u\}}.
\]

Indeed, if the two roots are connected, their port sets agree. If they are disconnected, the two port sets are disjoint. Summing the individual inequalities (6) therefore gives the fully normalized bound

\[
\boxed{
\widetilde\Omega_w\geq
\Omega_w+E_{Q_w}M_u^{w,P}.
}
\tag{12}
\]

The gain has a further exact positive decomposition. For \(p\in P\), set

\[
\begin{aligned}
\Gamma_p
&=\widetilde Q_w(p\leftrightarrow B)-Q_w(p\leftrightarrow B)\\
&=\sum_{\substack{S\ni p\\S\cap B=\varnothing}}
Q_w(C_p=S)
\left[1-\frac{G_{uw}(G\setminus S)}{G_{uw}(G)}\right]
\geq0.
\end{aligned}
\tag{12a}
\]

Equation (8) proves the component-record formula, including zero-probability records by (7). Thus

\[
\widetilde\Omega_w-\Omega_w
=E_{Q_w}M_u^{w,P}+\sum_{p\in P}\Gamma_p.
\tag{12b}
\]

This is an expectation inequality for one particular root multiplicity. It does not assert support domination of the new current, or a comparison after freezing the first current, or the earlier proposed ordering \(Q^{up,B}(u\leftrightarrow w)\geq Q^{up,0}(u\leftrightarrow w)\) with remote \(B\).

## 4. Exact switching and a positive transport remainder

Let \(I=\mathbf1_{\{u\leftrightarrow w\}}\) under \(Q_u\). Switching \(u,w\), while retaining a function of the total current, changes the source sectors \((0,A_u)\) to \((\{u,w\},A_w)\). Exchanging the colors then gives \(\widetilde Q_w=Q^{A_w,\{u,w\}}\); this exchange preserves every total-current observable used below. The pair current on the latter side forces the connection, and

\[
Q_u(u\leftrightarrow w)
=\frac{G_{uw}f_w}{f_u}=:q_u.
\]

For a total-current function \(F\), the source-exact equality is

\[
f_uE_{Q_u}[F I]
=G_{uw}f_wE_{\widetilde Q_w}F.
\tag{13}
\]

Both sides have current normalization \(Z_0(G)^2\) after multiplication by the displayed spin factors. More explicitly, \(f_u=Z_{A_u}/Z_0\), whereas \(G_{uw}f_w=Z_{\{u,w\}}Z_{A_w}/Z_0^2\); the switching identity identifies their two unnormalized current sums. The source symmetric difference is \(\{u,w\}\mathbin\triangle A_w=A_u\), including the cancellation of the shared source \(w\).

On the augmented law, \(K_u=K_w\) because \(u,w\) are connected. Apply (13) with \(F=K_u-1\), and separate the connected and disconnected events under \(Q_u\). Equations (10) and (12) give the exact decomposition and its positive lower bound:

\[
\boxed{
\begin{aligned}
D(u;P)-G_{uw}D(w;P)
={}&f_uE_{Q_u}[(K_u-1)(1-I)]
+G_{uw}f_w(\widetilde\Omega_w-\Omega_w)\\
={}&f_uE_{Q_u}[(K_u-1)\mathbf1_{\{u\not\leftrightarrow w\}}]
+G_{uw}f_wE_{Q_w}M_u^{w,P}
+G_{uw}f_w\sum_{p\in P}\Gamma_p\\
\geq{}&
f_uE_{Q_u}[(K_u-1)\mathbf1_{\{u\not\leftrightarrow w\}}]
+G_{uw}f_wE_{Q_w}M_u^{w,P}\\
\geq{}&0.
\end{aligned}
}
\tag{14}
\]

All three terms in the second line are nonnegative. The first uses the parity fact \(K_u\geq1\); the other two come from the legitimate pair-in-target augmentation. This proves Theorem 1 in the distinct-source positive-coupling geometry.

The observation is stronger than merely setting the previously estimated nonroot-hit error to zero. It changes which current receives the added sources and which target is explored, producing a different comparison with its own positive remainder.

## 5. Nonnegative couplings and repeated physical marks

The pure-spin conclusion (3) is a finite sum of products of finite-volume spin correlations. Each such correlation is continuous in every finite coupling, with a strictly positive Ising partition function. For any graph with nonnegative couplings, add \(\epsilon>0\) to the edges of a complete graph on the same finite vertex set, prove (3) there, and let \(\epsilon\downarrow0\). This handles zero couplings, disconnected graphs, and cases where the source partition functions used during the current proof would vanish. No normalized current law with zero denominator is invoked in this extension.

There is also a completely finite extension to repeated port occurrences. Given an odd list \(P=(p_1,\ldots,p_k)\), attach a separate new pendant vertex \(p_i'\) to \(p_i\) with one coupling \(L>0\), for every occurrence \(i\). The vertices \(p_i'\) are distinct and avoid both original roots, even if several \(p_i\)'s coincide with one another or with a root. Put \(t=\tanh L>0\).

Summing a pendant spin gives \(2\cosh L\), independent of its neighboring original spin. Integrating all pendant spins therefore leaves exactly the original normalized spin law. Conditional on the original spins, the pendant spins are independent and satisfy

\[
E[\sigma_{p_i'}\mid\sigma]=t\,\sigma_{p_i}.
\tag{15}
\]

Consequently, on the enlarged finite graph,

\[
\begin{aligned}
G_{uw}^{\rm clone}&=G_{uw},\\
g_{\rm clone}(x p_1'\cdots p_k')&=t^k f_x,\\
G^{\rm clone}_{xp_i'}\,
g_{\rm clone}(P'\setminus i)&=
t^kG_{xp_i}g(P\setminus i),\\
D_{\rm clone}(x;P')&=t^kD(x;P).
\end{aligned}
\tag{16}
\]

Apply the proved distinct-port inequality to \(P'=(p_1',\ldots,p_k')\), and divide by \(t^k\). This proves (3) for the original repeated list, including occurrences at \(u\) or \(w\). All clone couplings are finite; no infinite-coupling identification or limiting coincidence of vertices is needed. The case \(u=w\) is the identity \(D(u;P)=G_{uu}D(u;P)\).

Equation (10) gives \(D_{\rm clone}(x;P')\geq0\); equation (16) and the same finite-coupling continuity also transmit \(D(x;P)\geq0\) to every odd occurrence list. This is the positivity used again in (23).

This argument establishes the pure-spin extension. Formula (14), with its specified native-current remainder, has been stated and proved only in the distinct-port geometry of Sections 3–4.

## 6. The ghost gives arbitrary nonnegative fields and every port parity

Let the original finite model have site fields \(h_x\geq0\). Add a new ghost vertex \(w\), put zero field on the enlarged graph, and add edges with couplings \(J_{wx}=h_x\). Conditioning \(\sigma_w=+1\) gives exactly the original field model. The zero-field enlarged law is invariant under global spin flip, so the ghost is uniform and

\[
\langle\sigma_L\rangle_h=
\begin{cases}
g(L),& |L|\ \text{even},\\
g(wL),& |L|\ \text{odd}.
\end{cases}
\tag{17}
\]

These identities use the length of the marked list; repeated pairs cancel consistently on both sides. In particular \(m_x=G_{wx}\).

### Odd lists

If \(P\) is odd, set \(f_x=g(xP)\) and \(h_i=g(P\setminus i)\) on the enlarged zero-field graph. Equation (17) gives

\[
\begin{aligned}
\operatorname{Cov}_h(\sigma_u,\sigma_P)
&=f_u-G_{uw}f_w,\\
\operatorname{Cov}_h(\sigma_u,\sigma_{p_i})
&=G_{up_i}-G_{uw}G_{wp_i},\\
\langle\sigma_{P\setminus i}\rangle_h&=h_i.
\end{aligned}
\tag{18}
\]

Therefore the desired upper-bound slack is exactly

\[
\sum_i\operatorname{Cov}_h(\sigma_u,\sigma_{p_i})
\langle\sigma_{P\setminus i}\rangle_h
-\operatorname{Cov}_h(\sigma_u,\sigma_P)
=D(u;P)-G_{uw}D(w;P)\geq0.
\tag{19}
\]

Every finite nonnegative field is realized by this ghost graph. Zero field values and disconnected enlarged graphs are covered by Section 5.

### Even lists, including the empty list

For even \(P\), apply the odd-list transport theorem to \(P^\sharp=(P,w)\) on the same ghost graph. The ghost is now one of the marked port occurrences, which is legitimate by the finite-clone extension. In the conditioned law \(\sigma_w=+1\), the product \(\sigma_{P^\sharp}\) equals \(\sigma_P\). The additional port contributes zero to the right side because

\[
G_{uw}-G_{uw}G_{ww}=0.
\tag{20}
\]

For each original occurrence \(p_i\), its remaining zero-field moment is

\[
g(P^\sharp\setminus i)
=g(w(P\setminus i))
=\langle\sigma_{P\setminus i}\rangle_h.
\tag{21}
\]

Equations (19)–(21) prove the upper bound in (4) also for even lists. For the empty list, both covariance and the sum vanish. The lower bound in (4) follows from the second Griffiths inequality for the singleton and the port spin product at nonnegative couplings and fields.

For \(P=(a,b,c)\), the exact cumulant expansion from the preceding field note now yields the established inequality

\[
\kappa_{4,h}(u,a,b,c)
\leq-\sum_{p\in P}m_p\,\kappa_{3,h}(u,P\setminus p).
\tag{22}
\]

This coefficient-one statement is compatible with the earlier degree-six cone separation. The current proof is not a nonnegative linear combination of the restricted six-slot Ellis–Monroe generators.

## 7. Critical passage and the remaining finite-difference question

The pure-spin inequality (3) passes directly through free-box exhaustion, with all marks fixed first, to the prescribed critical nearest-neighbor free state on \(\mathbb Z^3\). Only finite products and sums of spin correlations occur. This step requires neither a three-current infinite-volume construction nor a rate for component diameters. If the native positive remainder is to be interpreted in that state, (13) identifies the total law of \(\widetilde Q_w\) exactly with the total law of \(Q_u\) conditioned on \(u\leftrightarrow w\). Thus the previously audited fixed-source component passage can be used through this conditional law; no general finiteness theorem for an arbitrary augmented current union is asserted. That interpretation is unnecessary for the spin inequality itself.

For the artificial single-matching-edge geometry already reduced in [reflected-multipoint-response.md](../../../../../../../work/reflected-multipoint-response.md), the possible extra bridge factor \(t\in[0,1]\) is harmless:

\[
D(u;P)-tG_{uw}D(w;P)
=(1-t)D(u;P)+t[D(u;P)-G_{uw}D(w;P)]
\geq0.
\tag{23}
\]

Thus the exact single-bridge sign and its nonnegative-field covariance formulation are settled by this argument. A general mirror graph with many matching cross-bonds has not been reduced to (23) here. The unconditioned remote-source rooted comparison from the preceding note also remains a separate statement.

The original motivation for the new argument was to test whether transport plus two-point regularity gives a multipoint relative finite-difference rate. The exact sign alone still does not supply that rate. For distinct roots and ports in the critical geometry, put

\[
\theta_x=\frac{f_x}{S_x}=\frac1{\Omega_x},\qquad
a_x=\frac{D(x;P)}{S_x}=1-\theta_x,\qquad
\lambda=\frac{S_w}{S_u},\qquad g=G_{uw}.
\tag{24}
\]

The two-point relative modulus controls \(\lambda=1+O_\kappa(m^{-\kappa})\) for a fixed local displacement and ports at distance at least \(m\). Indeed, \(S_x\) is a positive sum with the same nonnegative spectator weights at both roots, so a uniform relative bound for each \(G_{wp}/G_{up}\) passes to this sum. The exact transport inequality and its root-swapped version say precisely

\[
\boxed{g\,a_u\leq\lambda a_w\leq g^{-1}a_u.}
\tag{25}
\]

For fixed distinct neighboring roots, \(0<g<1\) is a fixed lattice number. It does not approach one when the ports escape. Even the idealized input \(\lambda=1\) leaves the interval \([ga_u,g^{-1}a_u]\) of fixed width when \(a_u\) stays positive.

For example, as an algebraic test of these scalar inputs only, take \(k\geq3\), \(a_u=1/2\), and \(a_w=1/2+\eta_m\), where \(\eta_m>0\) tends to zero arbitrarily slowly. Once \(\eta_m\) is smaller than \(1/6\), \((1-g)/(2g)\), and \((1-g)/2\), these values obey (25), \(1\leq\Omega_u,\Omega_w\leq k\), and the elementary source-ratio bound \(g\leq f_w/f_u\leq g^{-1}\). Yet

\[
\frac{f_w}{f_u}=1-2\eta_m,\qquad
\Omega_w-\Omega_u=\frac{4\eta_m}{1-2\eta_m}
\tag{26}
\]

when \(\lambda=1\). The example is not an Ising moment assignment. It shows exactly why the two transport inequalities, even supplemented by qualitative source-ratio convergence and a perfect two-point sum ratio, do not force a prescribed relative modulus.

The positive remainder also has a useful exact covariance form. Define, under \(Q_u\),

\[
\delta_u=\operatorname{Cov}_{Q_u}(K_u-1,I),\qquad
\alpha_u=\widetilde\Omega_w-\Omega_w
\geq E_{Q_w}M_u^{w,P}\geq0.
\]

Since \(q_u=E_{Q_u}I=G_{uw}f_w/f_u\), equation (13) gives

\[
\boxed{
\Omega_w-\Omega_u=\frac{\delta_u}{q_u}-\alpha_u.
}
\tag{27}
\]

Interchanging the roots gives the corresponding other-sided formula. Thus retaining the positive transport remainder cancels the fixed root factor algebraically at the cost of a root-multiplicity/connection covariance. It does not bound that covariance. The event \(u\leftrightarrow w\) is a total-current connection event, even when the marked vertices are neighbors; it is not automatically a cylinder observable on their connecting edge.

For a fixed window containing the two roots, the explicit wired exterior observable from [source-multiplicity-response.md, Section 4](../../../../../../../work/source-multiplicity-response.md) satisfies \(\widehat K_W=K_u+M_W^{u,P}\). Consequently

\[
\left|
\operatorname{Cov}_{Q_u}(\widehat K_W,I)-\delta_u
\right|
\leq E_{Q_u}M_W^{u,P},
\tag{28}
\]

and the right side has the previously established critical \(m^{-\kappa}\) bound. Formula (28) localizes the multiplicity part of this new covariance. It supplies no new estimate for its remaining connection/exterior covariance, nor for the bounded local parity-score/exterior covariance in the earlier note.

## 8. Scope and verification

The proof is finite and source-exact. Its ingredients are GKS domain monotonicity, component factorization with the full first-current source partition retained, ordinary switching with the indicated normalizers, and positivity of \(K_u-1\). Repeated marks and both field parities have separate finite algebraic proofs.

The new [exact checker](../../../../../../../code/check_exact_singleton_product_transport.py) and [report](../../../../../../../output/exact-singleton-product-transport-checks.json) use one fixed five-cycle with nonuniform positive couplings. Each single-current edge count is analytically summed into zero, positive even, and odd classes; each double-current edge is summed into five union-support/parity classes. Exhausting all \(3^5=243\) single-current and \(5^5=3125\) double-current compressed configurations therefore sums all native integer counts without a cutoff. The checker verifies every source partition product, the source-pair target comparison, four exact deleted-component ratios with nonempty fixed inside sources, the weighted switch in (13), and the three positive terms of (14). Its zero-field moments are independently matched against a direct spin sum.

On the same physical graph, direct enumeration of all spin configurations is performed once at zero field and once at a fixed nonuniform nonnegative field. At each field, all 32 port subsets are checked for every root, together with three selected repeated occurrence lists. These are 350 exact covariance comparisons in total, covering both parities and root-port coincidences. Separate direct sums on the corresponding ghost graph verify every physical moment correspondence and the exact equality of the upper-bound slack with the ghost transport polynomial. The checker uses only integer and rational arithmetic. Its single author execution via uv completed successfully; no generic graph search was added.

The component comparison and transport chain were independently checked by the root, reflected-response, and peer-capacity agents. The frozen final proof, new checker, and report are to receive a separate full review. The preceding executable certificates are unchanged and are not represented as tests of this new general theorem. The finite checks here certify the stated normalization and parity calculations; the theorem for arbitrary graphs and arbitrary lists rests on the written proof.

The new result establishes (3), its distinct-source positive remainder (14), and the full finite nonnegative-field bound (4). It does not establish the general multiple-cross-bond reflection bound, a quantitative odd-source spatial modulus, a conformal Ward cancellation, pure-power normalization, or a non-Gaussian full-sequence conformal scaling limit for the actual critical three-dimensional model.
