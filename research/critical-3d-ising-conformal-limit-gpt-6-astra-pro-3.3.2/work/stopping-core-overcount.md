# Actual stopping-record overcount on a finite complete graph

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New finite-graph contribution by branch_energy_audit. Root checked the query-order argument and contributed the conditional-mean diagnostic; this disclosed mathematical feedback is separate from the [complete non-author review](review-stopping-core-overcount.md). The [source index](../input/batch42-source-index.json) records the exact objects and source scope. CK's same-source stopping-kernel manuscript is unchanged. No numerical experiment is used, and the original critical cubic problem remains open.

The example below has the original same source and observer \(f=\mathbf1_a+\mathbf1_b\). Its true component mass is bounded by two and its spectral parameter by two, whereas the actual collision-conditioned average of CK's squared core potential diverges at least quadratically in the number of vertices. The corresponding proposed mixed cost also diverges at least linearly. Thus overcounting is an actual averaged obstruction on general finite graphs, not only a bad deterministic seed configuration. The graph degree and couplings vary with its size; this is not a counterexample on the fixed critical cubic lattice.

## 1. Statement and exact original law

Let \(n\ge2\), let \(W\) have \(n\) vertices, choose \(a\in W\), and add one vertex \(b\notin W\). The graph is \(\mathcal G_n=K_{n+1}\) on \(W\cup\{b\}\). Give every edge the same finite coupling \(J_n>0\), where
\[
 t_n=\tanh J_n=\exp(-1/n^2),\qquad
 f_n=\mathbf1_a+\mathbf1_b.
 \tag{CO1}
\]
Use the original two independent ordered source pairs, currents, physical joining event \(E_4\), and law \(\widehat Q_{f_n}=Q_{f_n}(\,\cdot\mid E_4)\) from CK. Retain every repeated mark. Lift this same law through CK's total-multiplicity/residue coupling and stopping rule.

Choose a deterministic vertex order placing every vertex of \(W\) before \(b\). At each \(u\in W\), order all edges inside \(W\) before its edge \(\{u,b\}\). The internal order is arbitrary and fixed. The incident-edge order at \(b\) will not matter. For the resulting complete stopping record \(\alpha\), let \(F,A,U,H=\mathcal G_n\setminus F\) have exactly CK's definitions, including its singleton convention. Put
\[
 \begin{split}
 B_f^H(u)&=\sum_z f_zG_H(u,z)^2,\\
 \overline S_f(\alpha)&=\sum_{u\in A}B_f^H(u)
       +\sum_{u\in U\setminus A}\pi_u B_f^H(u),\\
 \Lambda_f(\alpha)&=\|\operatorname{diag}(\sqrt f)\,
                   G_H\operatorname{diag}(\sqrt f)\|,\qquad
 \mu_\alpha={\mathbb E}_{\widehat Q_f}[M_f(K)\mid\alpha].
 \end{split}
 \tag{CO2}
\]
All expectations involving \(\alpha\) use that actual residue lift; no alternative sampling of cores is introduced. Here and below \(f=f_n\).

There exist an absolute \(n_0\) and \(c>0\) such that, for every \(n\ge n_0\),
\[
 \begin{gathered}
 0\le M_f(K)\le2,\qquad 0\le\Lambda_f(\alpha)\le2,\\
 {\mathbb E}_{\widehat Q_f}\overline S_f(\alpha)^2\ge c n^2,\qquad
 {\mathbb E}_{\widehat Q_f}\overline S_f(\alpha)\ge c n,\qquad
 {\mathbb E}_{\widehat Q_f}[\overline S_f(\alpha)\mu_\alpha]\ge c n.
 \end{gathered}
 \tag{CO3}
\]
Thus \({\mathbb E}M_f(K)^2\le4\) throughout the sequence, while both the squared seed-union cost and the suggested mixed cost can grow without bound. No converse equivalence with CK's sufficient budget is valid uniformly on arbitrary finite graphs.

## 2. A fixed repeated tuple with nonvanishing original weight

Consider the single ordered physical tuple
\[
 (x_1,x_2,x_3,x_4)=(a,a,b,b).
 \tag{CO4}
\]
Its two original parity source sets are both empty. Conditional on this tuple before \(E_4\), the currents are the two original vacuum currents. Physical joining is still the event \(a\leftrightarrow b\) in their positive union, and its probability is \(G_{\mathcal G_n}(a,b)^2\). It is not automatic merely because both parity source sets are empty.

Write \(g=G_{\mathcal G_n}(a,b)\). For \(X_f=\sigma_a+\sigma_b\),
\[
 V_f=2+2g,\quad
 \langle X_f^4\rangle=8+8g,\quad
 D_f=3V_f^2-\langle X_f^4\rangle
     =4(1+g)(1+3g)\le32.
\]
Since the unconditioned tuple has weight \(1/V_f^2\) and \(Q_f(E_4)=D_f/(2V_f^2)\), its exact mass under the original conditioned law is
\[
 \widehat Q_f((a,a,b,b))
   =\frac{2g^2}{D_f}\ge\frac1{32}.
 \tag{CO5}
\]
Indeed the single direct edge and GKS give \(g\ge t_n\), while \(t_n^2\ge e^{-1/2}>1/2\) for \(n\ge2\). All denominators and the joining factor in (CO5) are the original ones.

On this tuple the charge multiplicities are \(p_a=p_b=2\) and all other \(p_u=0\), modulo four. CK's coefficientwise coupling says that the complete residue field, conditional on this tuple in \(\widehat Q_f\), has law
\[
 \rho_n(r)=\frac{t_n^{\sum_e h(r_e)}}
                   {\sum_{\operatorname{div}s=-p}t_n^{\sum_e h(s_e)}},
 \qquad
 \operatorname{div}r=-p\pmod4,\qquad h=(0,1,2,1).
 \tag{CO6}
\]
This equality preserves the original physical marks and total current. We use no identification of the original individual current colors after the auxiliary residue field is sampled.

## 3. Uniform charged flows and a simultaneous row estimate

Orient each edge incident to \(b\) from \(u\in W\) to \(b\), and orient the internal edges of \(K_n\) arbitrarily. Let \(\mathsf U_n\) be the uniform law on the affine set \(\operatorname{div}r=-p\pmod4\). Under this law all internal-edge residues are independent uniform elements of \(\mathbb Z/4\mathbb Z\). They determine the remaining residues uniquely by
\[
 r_{ub}=-p_u-\operatorname{div}_{K_n}r(u)\pmod4,\qquad u\in W.
 \tag{CO7}
\]
The equation at \(b\) is automatic: summing the right side over \(W\) gives \(-2\equiv2=p_b\pmod4\). Thus (CO7) is a bijection from the freely chosen internal residues to the full admissible charged flows. This elementary parametrization proves the asserted product law.

For \(v\in W\), define
\[
 N_v=\#\{u\in W\setminus\{v\}: r_{\{v,u\}}\ne0,\ r_{ub}=0\}.
 \tag{CO8}
\]
The first condition is independent of the chosen orientation sign. Under \(\mathsf U_n\), expose the complete internal star at \(v\), and let \(I_v\) be the subset on which these \(n-1\) independent residues are nonzero. Thus \(|I_v|\) is binomial with parameters \(n-1\) and \(3/4\).

Conditional on that star, the remaining internal edges form an independent uniform flow array on the complete graph with vertex set \(W\setminus\{v\}\), without prescribing its divergences. The divergence homomorphism from edge arrays to vertex arrays has image exactly the zero-sum subgroup of \((\mathbb Z/4\mathbb Z)^{n-1}\). Surjectivity follows by prescribing edge values on any spanning star to produce an arbitrary zero-sum divergence; all fibers of this finite group homomorphism have the same size. Therefore the vector
\((r_{ub}:u\in W\setminus\{v\})\), conditional on the exposed star, is uniform over the vectors with one prescribed coordinate sum.

Fix one deterministic \(u_0(v)\in W\setminus\{v\}\). Projection of a vector with prescribed total sum onto the coordinates other than \(u_0(v)\) is a bijection onto \((\mathbb Z/4\mathbb Z)^{n-2}\). Hence these \(n-2\) coordinates are conditionally independent uniform residues. This remains true after restricting to the now deterministic subset \(I_v\setminus\{u_0(v)\}\). If \(m=|I_v\setminus\{u_0(v)\}|\), its count of zero \(b\)-edge residues is binomial with parameters \(m\) and \(1/4\), and is bounded above by \(N_v\).

The elementary lower-tail Chernoff inequalities give
\[
 \begin{split}
 \mathsf U_n\bigl(|I_v|<(n-1)/2\bigr)
       &\le e^{-(n-1)/24},\\
 \mathsf U_n\bigl(Y_v<m/8\mid\text{internal star at }v\bigr)
       &\le e^{-m/32},
 \end{split}
\]
where \(Y_v\) is that binomial zero count. On the first complementary event \(m\ge(n-3)/2\). For \(n\ge6\), \(m/8\ge n/32\). Consequently a union bound over all \(n\) vertices proves
\[
 \begin{split}
 \mathsf U_n(\mathcal E_n)&\ge1-\eta_n,\qquad
 \mathcal E_n=\{N_v\ge n/32\text{ for every }v\in W\},\\
 \eta_n&=n\left[e^{-(n-1)/24}+e^{-(n-3)/64}\right]
          \longrightarrow0.
 \end{split}
 \tag{CO9}
\]
We used conditional independence after deleting one coordinate, not independence of the full constrained \(b\)-edge vector, nor independence between the events for different \(v\). In particular there is an absolute \(n_0\ge6\) with \(\mathsf U_n(\mathcal E_n)\ge1/2\) for \(n\ge n_0\).

Transfer this estimate to the finite positive coupling in (CO1). There are \(n(n+1)/2\) edges and \(0\le h(r_e)\le2\), so on every admissible residue field
\[
 t_n^{2|E|}\le t_n^{\sum_eh(r_e)}\le1,\qquad
 \frac{d\rho_n}{d\mathsf U_n}(r)
 =\frac{t_n^{\sum_eh(r_e)}}{\mathbb E_{\mathsf U_n}t_n^{\sum_eh(r_e)}}
 \ge e^{-(n+1)/n}\ge e^{-2}.
\]
Therefore
\[
 \rho_n(\mathcal E_n)\ge e^{-2}/2\qquad(n\ge n_0).
 \tag{CO10}
\]
The argument does not interchange \(n\) with an infinite-coupling limit; every graph uses the explicit finite \(J_n=\operatorname{artanh}(e^{-1/n^2})\).

## 4. The actual query rule leaves many strongly connected redundant seeds

Run CK's deterministic exploration with the orders of Section 1 and the repeated tuple (CO4). Its residual charge vector always has coordinate sum zero modulo four. Vertex \(b\) is never a query origin. If another vertex is unbalanced it is earlier in the vertex order; if every other vertex is balanced, the zero total charge forces \(b\) to be balanced as well.

No zero-residue edge \(ub\) is ever queried. It cannot be queried from \(b\). To be queried from \(u\), all its internal incident edges must already have been read, because \(ub\) is last in that incident order. But then (CO7) gives the current residual charge at \(u\) as \(-r_{ub}=0\), contradicting the choice of an unbalanced query origin.

At least one edge incident to \(b\) is queried: the final active core spans both physical sites \(a,b\), since their multiplicities are two rather than zero modulo four. Consider the first such query. Its origin is some \(v\in W\), and all internal edges incident to \(v\) have already been queried. Every \(u\) counted by \(N_v\) is consequently attached to an exposed nonzero edge \(vu\) and lies in final \(A\). Its edge \(ub\) has residue zero and is never queried, so it remains in the final edge-deleted graph \(H=\mathcal G_n\setminus F\).

Thus on \(\mathcal E_n\), at least \(n/32\) different vertices of \(A\) retain a direct edge of coupling \(J_n\) to \(b\) in \(H\). Ordinary GKS compared with that one-edge subgraph yields \(G_H(u,b)\ge t_n\). Since \(f_b=1\) and the optional-seed contribution is nonnegative,
\[
 \overline S_f(\alpha)\ge
       \sum_{\substack{u\text{ counted}\\\text{by }N_v}}G_H(u,b)^2
       \ge\frac{n t_n^2}{32}\ge\frac n{64}.
 \tag{CO11}
\]
There is no appeal to an arbitrary graph-event monotonicity or a reweighted seed law. The complete record still uses the original CK exploration. The event \(\mathcal E_n\) may depend on unqueried residues and need not be measurable in \(\alpha\). That causes no problem: its occurrence implies the \(\alpha\)-measurable event consisting of tuple (CO4) and the lower bound (CO11).

Combining (CO5), (CO10) and (CO11), the actual original lifted law gives
\[
 \widehat Q_f^{\,\mathrm{lift}}
   \bigl((a,a,b,b),\ \overline S_f(\alpha)\ge n/64\bigr)
 \ge e^{-2}/64.
 \tag{CO12}
\]
This is an averaged positive-probability statement, not merely an admissible record with an unspecified small weight.

## 5. Bounded true mass and failure of the two proposed overcount budgets

Because the observer has only two unit coefficients, \(M_f(K)\le2\) on every record. The weighted covariance matrix defining \(\Lambda_f(H)\) is supported on \(\{a,b\}\) and is
\[
 \begin{pmatrix}1&G_H(a,b)\\G_H(a,b)&1\end{pmatrix}.
\]
Its largest eigenvalue is \(1+G_H(a,b)\le2\). On every stopping record carrying tuple (CO4), \(A\) contains both \(a,b\), so \(M_f(K)=2\) for every completion of the remainder, and \(\mu_\alpha=2\).

Consequently (CO12) supplies the explicit bounds
\[
 \begin{gathered}
 {\mathbb E}\overline S_f^2\ge
           \frac{e^{-2}}{262144}\,n^2,\qquad
 {\mathbb E}\overline S_f\ge\frac{e^{-2}}{4096}\,n,\\
 {\mathbb E}[\overline S_f\mu_\alpha]
          \ge\frac{e^{-2}}{2048}\,n,\qquad
 {\mathbb E}M_f(K)^2\le4.
 \end{gathered}
 \tag{CO13}
\]
These prove (CO3). In particular the suggested sharper conditional bound with right side
\(\overline S_f\mu_\alpha+3\Lambda_f\overline S_f\), if used, still has an averaged cost diverging at least linearly on this example. This statement concerns the mixed expression itself and needs no new mixed-moment theorem as a premise. Even replacing the squared potential by that expression would not generally remove seed redundancy.

The actual finite kernel has not failed. On tuple (CO4), all observed source sites are compulsory seeds, so the true observer mass is exactly two even when many other compulsory seeds are strongly linked to them in the residual graph. The union-bound potential counts those links many times. This isolates the source of the loss.

The theorem rules out any universal bound for these potential costs solely in terms of the true mass second moment and a bounded spectral parameter on all finite free ferromagnetic graphs. It does not assert that CK25 is false in the prescribed critical cubic model: this construction has degree \(n\), coupling \(J_n\to\infty\), and a source supported on two fixed vertices rather than a fixed smooth profile dilated on \(\mathbb Z^3\). No conclusion about a native component, native energy, a positive collision amplitude, or a non-Gaussian scaling limit follows.

## 6. Sources, role record and freezing scope

The precise adopted kernel is the unchanged CK author text, actual blob **dda72f757a2659023f0577d434d61e2b2ad7109c**, 35,246 ASCII/UTF-8 bytes / 352 LF, SHA-256 **d177f6690c0438cdd74edbb6798217af034a755069ddae588fbfda182eaf0ec5**. The writer authored and read that text completely. CK1--CK22 give the finite original law, coefficientwise repeated-mark flow identity, query rule, exact residual kernel and potential definitions used here. The present proof does not change CK's frozen author text or its canonical integration. Its earlier peer inputs and source-reading scope remain as explicitly recorded in CK; no fresh primary-paper or whole-peer proof review is claimed for this example.

The original idea, uniform-flow parametrization, simultaneous row estimate, finite-\(t_n\) density comparison and actual averaging calculation above were derived analytically for this new contribution. Root checked the proposed geometric/query logic and pointed out the additional diagnostic \(\mu_\alpha=2\) on the chosen tuple. That mathematical feedback is credited. Separate complete non-author review was pending at the historical author freeze and is recorded by the linked reconstruction review.

The probability calculation uses exact finite current/residue identities, an elementary finite-group incidence argument and the stated binomial tail inequality. At the author-draft freeze no Monte Carlo simulation, symbolic finite-graph enumeration, numerical test, local file or repository edit, Forum action, or remote write had been performed for this manuscript. Its complete frozen raw was subsequently preserved exactly as actual Git blob 74607dce4fb2567706733220a5ce37b2b4ddc3cd (15,239 bytes /192 LF; SHA-256 b347d0a6582e0cfdcdc9ac80ad2457278211ccd51a7575c621565a8b36e33e80). This canonical version changes only three role/navigation/history paragraphs. All 17 complete mathematical displays, all CO1--CO13 tags and every proof step remain unchanged; the exact reversible binding preserves both full texts. Actual publication and committed readback are separate later records. The original critical cubic problem remains open.
