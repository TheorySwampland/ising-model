# The arbitrary-hub bound and its counting cost

Research date: 2026-10-08. The finite inequality below holds for every zero-field ferromagnetic Ising model with finite nonnegative pair couplings. It follows from the positive-field Lebowitz inequality; a complete four-replica proof is included to fix its raw-moment convention and field hypothesis. The subsequent packet ceiling concerns the prescribed homogeneous critical free state on \(\mathbb Z^3\). The final tree calculation scopes what an occupation normalization can establish without additional critical geometry.

## Finite hub inequality

Write

\[
Q(x_1,x_2,x_3,x_4)
=\sum_{\{ij\}\{k\ell\}}G(x_i,x_j)G(x_k,x_\ell)
-\langle\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}\rangle
=-U_4(x_1,x_2,x_3,x_4),
\]

where the sum contains the three pair partitions. For every vertex \(z\), including a source vertex,

\[
\boxed{
Q(x_1,x_2,x_3,x_4)
\ge2\prod_{i=1}^4G(x_i,z).
}
\tag{1}
\]

This is an established correlation-inequality consequence, not an assumption about the coupling monotonicity of \(U_4\). Its positive-field premise is

\[
\langle\sigma_1\sigma_2\sigma_3\sigma_4\rangle_h
-\sum_{\{ij\}\{k\ell\}}
\langle\sigma_i\sigma_j\rangle_h\langle\sigma_k\sigma_\ell\rangle_h
\le-2\prod_{i=1}^4\langle\sigma_i\rangle_h,
\qquad h_v\ge0.
\tag{2}
\]

The expression on the left is the **raw fourth Wick difference**; it is not the fourth cumulant of the nonzero-mean field. The distinction matters. The proof below reconstructs the four-replica transformation in Ellis–Monroe, [*A simple proof of the GHS and further inequalities*, Commun. Math. Phys. 41 (1975), 33–38](https://doi.org/10.1007/BF01608545), Theorem 1 and its proof in Section 3; the [available primary-paper transcription](https://paperzz.com/doc/7001721/a-simple-proof-of-the-ghs-and-further-inequalities) was read. The theorem there is written using a common field; the expansion below explicitly proves the required extension to arbitrary nonnegative site fields.

### Four-replica proof

Take four independent replicas \(s^1,s^2,s^3,s^4\) of the model with fields \(h_v\ge0\). At each vertex set

\[
\begin{pmatrix}\alpha\\\beta\\\gamma\\\delta\end{pmatrix}
=\frac12
\begin{pmatrix}
1&1&1&1\\
-1&1&-1&1\\
-1&-1&1&1\\
1&-1&-1&1
\end{pmatrix}
\begin{pmatrix}s^1\\s^2\\s^3\\s^4\end{pmatrix}.
\tag{3}
\]

The matrix is orthogonal. The sixteen possible local states become the eight coordinate-axis points \(\pm2e_r\), together with the eight corners \((\alpha,\beta,\gamma,\delta)\in\{-1,1\}^4\) satisfying \(\alpha\beta\gamma\delta=-1\). Let \(\nu\) be their uniform measure. For any nonnegative integer exponents \(p_\alpha,p_\beta,p_\gamma,p_\delta\), its local monomial moment has exactly these signs:

* It is nonnegative when all four exponents are even.
* It is negative when all four exponents are odd.
* It is zero in every other parity class.

Indeed, averaging over the corner signs kills every character except the empty character and the product of all four signs; that product is \(-1\). An axis point contributes only when at most one exponent is nonzero, and the average of its two signs kills an odd exponent.

Orthogonality transforms the joint Boltzmann factor into

\[
\exp\!\left[
\sum_{e=uv}K_e
(\alpha_u\alpha_v+\beta_u\beta_v+\gamma_u\gamma_v+\delta_u\delta_v)
+2\sum_vh_v\alpha_v
\right].
\tag{4}
\]

Consider an insertion \(\alpha_{x_1}\beta_{x_2}\gamma_{x_3}\delta_{x_4}\). Expand every exponential in (4). All coefficients are nonnegative. The expansion is absolutely convergent because the graph is finite and all transformed spins are bounded. A nonzero integrated term has, at every vertex, either four even exponents or four odd exponents. The total \(\beta\)-degree is odd: the insertion contributes one, every \(\beta\)-bond contributes two, and fields contribute only \(\alpha\). Therefore an odd number of vertices must have all four exponents odd. The product of their local moments is nonpositive. This proves

\[
\mathbb E_h^{\otimes4}
[\alpha_{x_1}\beta_{x_2}\gamma_{x_3}\delta_{x_4}]
\le0.
\tag{5}
\]

The same argument holds after any assignment of the four transformed coordinates to the four marked sites, and also when sites coincide. Expanding (3), using replica independence, and averaging over the \(24\) coordinate assignments gives the exact algebraic identity

\[
\frac1{24}\sum_{\pi\in S_4}
\mathbb E_h^{\otimes4}
\left[\prod_{i=1}^4r_{\pi(i)}(x_i)\right]
=\frac14\left[
\langle\sigma_1\sigma_2\sigma_3\sigma_4\rangle_h
-\sum_{\{ij\}\{k\ell\}}
\langle\sigma_i\sigma_j\rangle_h\langle\sigma_k\sigma_\ell\rangle_h
+2\prod_i\langle\sigma_i\rangle_h
\right],
\tag{6}
\]

where \((r_1,r_2,r_3,r_4)=(\alpha,\beta,\gamma,\delta)\). The coefficients of a four-mark block, each pair partition, and the four-singleton partition are respectively \(1/4,-1/4,1/2\); those of every \(3+1\) and \(2+1+1\) partition vanish. Thus (5) proves (2). A finite exact enumeration of these coefficients was used only as an algebra check, not as evidence for the inequality.

Now return to the zero-field model and apply a field of strength \(t\ge0\) at \(z\) alone. Spin-flip symmetry and \(e^{t\sigma_z}=\cosh t+\sigma_z\sinh t\) imply

\[
\langle A\rangle_{t\mathbf1_z}=\langle A\rangle_0
\quad\text{for every even spin monomial }A,
\qquad
\langle\sigma_x\rangle_{t\mathbf1_z}
=\tanh(t)G(x,z).
\tag{7}
\]

Substitution into (2) yields \(Q\ge2\tanh^4(t)\prod_iG(x_i,z)\). Letting \(t\to\infty\) proves (1). This passage uses only finite spin moments. It is equivalently conditioning \(\sigma_z=+1\), but does not require working with an infinite external field during the proof.

## Exact positive hub budget

For the four original nonnegative weights \(w_i\), put \(W(\mathbf x)=\prod_iw_i(x_i)\), \(F_i(z)=\sum_xw_i(x)G(x,z)\), and \(\mathfrak D=-\kappa(M_1,M_2,M_3,M_4)\). At any fixed hub,

\[
\mathfrak D\ge2\prod_iF_i(z).
\tag{8}
\]

The strongest envelope obtained by choosing a hub separately for each marked tuple is

\[
\boxed{
\mathcal H^*
=2\sum_{\mathbf x}W(\mathbf x)
\sup_z\prod_iG(x_i,z),
\qquad \mathfrak D\ge\mathcal H^*.
}
\tag{9}
\]

The exact class of positive hub combinations is

\[
\mathcal C(q)
=2\sum_{\mathbf x,z}q(\mathbf x,z)\prod_iG(x_i,z),
\qquad q\ge0,\qquad
\sum_zq(\mathbf x,z)\le W(\mathbf x).
\tag{10}
\]

Every member is at most \(\mathcal H^*\), and its supremum over \(q\) is exactly (9). On a finite graph a maximizing hub realizes it; for countably many possible hubs, approximate maximizers suffice. The positive source-packet and hierarchy bookkeeping in [packet-star-budget.md](packet-star-budget.md) applies with the hub replacing the four-valued source-root label. In particular, normalized hub averaging has total mass at most one **for each tuple**. It cannot acquire an extra volume factor. The hub may depend arbitrarily on the tuple, mesh, or unchanged correlation functions.

The arbitrary-hub class contains the source-star class: selecting \(z=x_i\) in (1) uses \(G(x_i,x_i)=1\). Its envelope can therefore be stronger at a fixed mesh. An occupation-dependent identity could conceivably supply information outside (10); applying the deterministic bound after conditioning a current event does not supply such an identity.

## Critical envelope ceiling

Use \(w_{a,i}(x)=b_af_i(ax)\) for the four fixed nonzero nonnegative smooth tests with pairwise disjoint compact supports. Take a common integer scale \(R\asymp a^{-1}\), small enough in physical units that each test is bounded below on a translate of \(Q_R=[-R,R]^3\cap\mathbb Z^3\). Write

\[
W_{a,i}=\sum_xw_{a,i}(x),\quad
C_{a,i\ell}=\langle M_{a,i}M_{a,\ell}\rangle,\quad
V_{a,i}=C_{a,ii},\quad
\chi_R=\sum_{u\in Q_R}G(u).
\]

The support separation is at least \(\delta R\) for a fixed \(\delta>0\). A useful improvement over the direct infrared bound is

\[
\sup_{\|x\|_\infty\ge\delta R/3}G(x)
\le C_\delta\frac{\chi_R}{R^3}.
\tag{11a}
\]

To prove it, use the Messager–Miracle-Solé comparison and axial monotonicity,

\[
G(\|x\|_1e_1)\le G(x)\le G(\|x\|_\infty e_1),
\qquad k\longmapsto G(ke_1)\text{ decreases}.
\tag{11b}
\]

These precise statements are recorded in Duminil-Copin–Panis, [*New lower bounds for the (near) critical Ising and \(\varphi^4\) models’ two-point functions*](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf), April 9, 2024 version, footnote 1 on page 3. Choose \(r=\lfloor\min\{1,\delta/10\}R\rfloor\). For sufficiently large \(R\), one has \(r\asymp R\), \(r\le R\), and \(3r\le\delta R/3\). Every \(y\in Q_r\) therefore satisfies

\[
G(y)\ge G(\|y\|_1e_1)\ge G(3re_1)
\ge G(\|x\|_\infty e_1)\ge G(x)
\quad\text{if }\|x\|_\infty\ge\delta R/3.
\]

Summing over \(Q_r\subset Q_R\) proves (11a).

For every marked tuple and every hub \(z\), at most one source lies within \(\delta R/3\) of \(z\). Choose any two far sources \(x_j,x_k\), and call the remaining pair \(x_i,x_\ell\). Equation (11a) bounds the two far factors by \(C\chi_R^2/R^6\). GKS applied to \(\sigma_{x_i}\sigma_z\) and \(\sigma_{x_\ell}\sigma_z\) gives

\[
G(x_i,z)G(x_\ell,z)\le G(x_i,x_\ell).
\]

Consequently, uniformly in the hub,

\[
\sup_z\prod_{m=1}^4G(x_m,z)
\le C\frac{\chi_R^2}{R^6}\sum_{i<\ell}G(x_i,x_\ell).
\tag{11}
\]

After summing the four source legs independently,

\[
\boxed{
\mathcal H_a^*
\le C\frac{\chi_R^2}{R^6}\sum_{i<\ell}W_{a,j}W_{a,k}C_{a,i\ell},
\quad \{j,k\}=\{1,2,3,4\}\setminus\{i,\ell\}.
}
\tag{12}
\]

The positive-cube variance argument in [packet-star-budget.md, equation (14)](packet-star-budget.md) gives \(V_{a,i}\ge c_i b_a^2R^3\chi_R\), and \(W_{a,i}\le C_i b_aR^3\). Covariance Cauchy–Schwarz now yields the normalization-independent ceiling

\[
\boxed{
\frac{\mathcal H_a^*}{\sqrt{V_{a,1}V_{a,2}V_{a,3}V_{a,4}}}
\le C\frac{\chi_R}{R^3}\le\frac CR\le Ca.
}
\tag{13}
\]

The second inequality in (13) follows by summing the actual critical infrared estimate \(G(x)\le C/(1+\|x\|_\infty)\), giving \(\chi_R\le CR^2\). Thus the entire arbitrary-hub packet class has standardized yield tending to zero at least linearly in the mesh. No susceptibility lower estimate or critical exponent assumption is required. The constants depend on the four fixed tests, not on the hub choices, packet size, hierarchy depth, or normalization \(b_a\).

Combining (12) with \(\chi_R\le CR^2\) also gives

\[
\mathcal H_a^*\le Cb_a^2a^{-4}\sum_{i<\ell}C_{a,i\ell}.
\tag{14}
\]

At \(b_a=c_0a^{3-\Delta}\), the coefficient is \(Ca^{2-2\Delta}\), so bounded second moments force this envelope to vanish for every \(\Delta<1\). The unconditional infrared variance bound instead gives only \(\mathcal H_a^*\le Cb_a^4a^{-9}\). Every ceiling in this section is an upper bound on a specified lower certificate, never an upper bound on the actual fourth deficit.

## Exact occupation obstruction

Consider a finite tree consisting of a core path \(u_0,u_1,\ldots,u_L\), leaves \(a,b\) attached to \(u_0\), and leaves \(c,d\) attached to \(u_L\). Let \(L\ge1\), set every edge coupling to the same \(K>0\), and write \(s=\tanh K\), \(p=s^2\). The maximum degree is three. Tree edge-spin variables are independent, so

\[
G(a,b)=G(c,d)=s^2,\qquad
G(a,c)=G(a,d)=G(b,c)=G(b,d)=s^{L+2},
\]

\[
\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle=s^4,
\qquad
\frac Q2=s^{2L+4}.
\tag{15}
\]

For every core vertex \(u_k\),

\[
G(a,u_k)=G(b,u_k)=s^{k+1},\qquad
G(c,u_k)=G(d,u_k)=s^{L-k+1},
\]

and hence

\[
\boxed{
\prod_{x\in\{a,b,c,d\}}G(x,u_k)=\frac Q2,
\qquad
\sum_{k=0}^L\prod_xG(x,u_k)=(L+1)\frac Q2.
}
\tag{16}
\]

Every core hub saturates (1). A universal inequality \(Q\ge(2/B)\sum_{k=0}^L\prod_xG(x,u_k)\) must therefore pay \(B\ge L+1\). This remains true for a fixed finite coupling \(K\). In contrast, \(\sup_z\sum_wG(z,w)^2\) stays bounded uniformly in \(L\): the core contributes a geometric series with ratio \(p<1\), and there are only four leaves. Thus a universal reverse tree-diagram estimate with only this bubble as divisor is false on finite ferromagnetic graphs.

The same example identifies the exact current accounting. On a tree the source parity determines each edge-current parity, and the edge occupations are independent Poisson weights conditioned on those parities. Under the true two-current law \(\mathbb P^{ab,cd}\), every core edge has two independent even current occupations. Their union occupies that edge with probability

\[
1-\frac1{\cosh^2K}=p.
\]

The four sources are connected precisely when all \(L\) core edges are occupied, so

\[
\mathbb P^{ab,cd}(a\leftrightarrow c)=p^L,
\qquad G(a,b)G(c,d)p^L=Q/2.
\tag{17}
\]

Now independently augment each sourced current by its own vacuum current and retain only its source component, denoted \(\mathcal C_{ab}\) and \(\mathcal C_{cd}\). Let \(A\) be the number of consecutive core edges reached from \(u_0\) by the first component and \(B\) the analogous reach from \(u_L\) by the second. These are independent truncated geometric variables with \(\mathbb P(A\ge k)=\mathbb P(B\ge k)=p^k\), \(0\le k\le L\). Therefore

\[
\boxed{
\mathbb P(\mathcal C_{ab}\cap\mathcal C_{cd}\ne\varnothing)
=\mathbb P(A+B\ge L)
=p^L[1+L(1-p)].
}
\tag{18}
\]

This exceeds the true probability (17) by an unbounded factor as \(L\to\infty\) at fixed \(K\). A reverse comparison of these two intersection events is therefore invalid even on a degree-three tree. For the overlap occupation restricted to the core,

\[
N=\sum_{k=0}^L
\mathbf1_{\{u_k\in\mathcal C_{ab}\cap\mathcal C_{cd}\}},
\qquad
\mathbb E N=(L+1)p^L.
\tag{19}
\]

Each term in (19) is the exact singleton-switching product

\[
\mathbb P(u_k\in\mathcal C_{ab})
\mathbb P(u_k\in\mathcal C_{cd})
=\frac{G(a,u_k)G(b,u_k)}{G(a,b)}
\frac{G(c,u_k)G(d,u_k)}{G(c,d)}
=p^L.
\]

Equations (16)–(19) exhibit the missing divisor rather than merely naming an unknown criterion. They do not rule out a sharper identity using the particular geometry of the critical cubic lattice. They do rule out obtaining such an identity by reversing the augmented-current comparison or by treating the occupation first moment as a disjoint sum of connection witnesses.

## Passage and scope

At fixed mesh, all four source sums are finite. Prove (1) in finite free boxes and pass through finite spin moments. For a fixed hub this passage is immediate. To justify (9), apply the finite bound to any finite hub set, pass to the critical state, and increase the hub set; the source tuple sum is finite. Translation invariance, the infrared estimate, and the cube variance argument are used only in that infinite-volume critical state.

The established advance is the arbitrary-hub seed with a complete proof, its exact positive mass budget, and the unconditional standardized \(O(a)\) ceiling (13). The finite tree is an exact obstruction to two proposed shortcuts for extending the budget. No nonzero continuum fourth amplitude is proved.

An independent [written-file review](hub-packet-review.md) passed the four-replica sign proof, the raw-moment coefficient identity, the single-hub field reduction, the exact positive mass budget, the strengthened MMS ceiling, and the finite-tree current calculations. No mathematical correction was required.
