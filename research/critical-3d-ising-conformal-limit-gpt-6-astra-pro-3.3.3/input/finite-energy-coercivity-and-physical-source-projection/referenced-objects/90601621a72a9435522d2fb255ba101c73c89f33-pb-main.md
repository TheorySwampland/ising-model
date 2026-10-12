# Positive pins bound actual FK prefix variance and early outside feedback

Unit: **Ising 3.3.8**. Batch 18. Date: 2026-10-12 UTC.
Mathematical authors: **root / Lacia and /root/audit_scale**.
Status: complete author proof; independent review is pending.

## 0. Result and scope

Fix a free, zero-field ferromagnetic Ising model and a nonzero
nonnegative source \(X=\sum_x w_x\sigma_x\). Write
\[
 V=\mu X^2,\qquad F(u)=\mu(\sigma_uX),\qquad
 F_{\max}=\sup_uF(u),\qquad n_{\mathrm{eff}}=\frac{V}{F_{\max}^2}.
 \tag{PB1}
\]
These are quantities in the original state. After \(j\) actual
FK edge observations, let \(B_j\) be the original conditional
cluster-mass second moment, as in PT. For every compatible prefix,
\[
 \boxed{\quad
 \frac{B_j}{V}\le1+\frac{4j^2}{n_{\mathrm{eff}}}.
 \quad}
 \tag{PB2}
\]
The observations may be adaptive, provided that the next edge uses
only the initial data and the bits already observed.

For the actual independent-FK outside experiment of MH/PT, with a
fixed deleted set \(K\), let \(q_j\ge0\) be its genuine predictable
outside response at stage \(j\), before observation \(j+1\).
Then for each integer \(m\ge0\),
\[
 \boxed{\quad
 E_\psi\sum_{j<m}q_j
 \le4m^2F_{\max}^2
 =\frac{4m^2}{n_{\mathrm{eff}}}V .
 \quad}
 \tag{PB3}
\]
The estimate is uniform in \(K\), the edge-selection rule and its
independent seed. It therefore survives the original source/history
average with its original denominator and actual prefix probabilities.

For the actual critical free unit-NN state on \(\mathbb Z^3\), and
the variance-normalized Gaussian source of PT, we prove
\[
 n_{\mathrm{eff},N}
 =\frac{A_N^2}{\Gamma_N^2}
 \ge c\,\frac{N^3}{\Gamma_N}
 \ge c' N,\qquad N\ge4,
 \tag{PB4}
\]
for every real \(N\). The only critical analytic input in this last
step is the actual critical spectral-density/infrared statement
already adopted in HC13; no new critical exponent is used.

These statements pay explicitly for finite FK wiring by its number
of observations. They do not replace the prefix graph by the original
graph without a cost. Their query count is the number of *outside FK
observations after \(K\) is fixed*, not the length of the preceding
parity exploration or \(|K|\). They yield a necessary depth for any
separately assumed positive macroscopic outside response. They supply
neither that positive response nor spatial localization, a pure-power
normalizer, full-sequence field uniqueness, or conformal covariance.

## 1. The finite model and the positive-pin estimate

First let \((U,E)\) be a finite graph. Its actual edge copies have finite
couplings \(J_e>0\), and
\[
 \mu(\sigma)=Z^{-1}\exp\!\left(\sum_{e=\{x,y\}}J_e\sigma_x\sigma_y\right),
 \qquad
 w_x\ge0,\quad \sum_xw_x>0 .
 \tag{PB5}
\]
Zero-coupling edges can be omitted. Parallel edges are allowed. A loop
has constant spin weight and may be retained as an independent FK bit.
All vertices and all source weights are retained under edge deletion.
The original spin mean is zero. In particular \(V>0\), \(F_{\max}>0\),
and Cauchy--Schwarz gives \(F(u)^2\le V\), so \(n_{\mathrm{eff}}\ge1\).

We use the finite-graph GHS theorem in its nonnegative, possibly
inhomogeneous field form. For \(\mathbf h\ge0\),
\[
 \frac{\partial}{\partial h_z}
 \operatorname{Cov}_{\mathbf h}(\sigma_x,\sigma_y)
 =\langle\sigma_x;\sigma_y;\sigma_z\rangle_{\mathbf h}\le0 .
 \tag{PB6}
\]
Repeated vertices are allowed. GKS gives nonnegative single-spin
covariances. Integrating PB6 along the straight path
\(\lambda\mathbf h\), \(0\le\lambda\le1\), gives the entrywise comparison
\[
 0\le \operatorname{Cov}_{\mathbf h}(\sigma_x,\sigma_y)
 \le G(x,y):=\mu(\sigma_x\sigma_y).
 \tag{PB7}
\]
This is an entrywise inequality; no order of covariance matrices for
arbitrary signed test vectors is asserted.

For a finite set \(P\subset U\), let
\(\mu_P^+=\mu(\,\cdot\mid\sigma_z=+1\text{ for all }z\in P)\).
All these events have positive probability. Taking the fields on
\(P\) to \(+\infty\) in PB7, with the other fields zero, yields
\[
 0\le\operatorname{Cov}_{\mu_P^+}(\sigma_x,\sigma_y)\le G(x,y),
 \qquad \operatorname{Var}_{\mu_P^+}(X)\le V .
 \tag{PB8}
\]
Pinned coordinates have zero covariance, and the inequality includes
them. The source inequality follows by summing PB7 with the
nonnegative coefficients \(w_xw_y\).

The mean under these pins has a useful finite bound. List the
distinct elements of \(P\) as \(z_1,\ldots,z_\ell\), and put
\(P_i=\{z_1,\ldots,z_i\}\), \(P_0=\varnothing\). For any integrable
variable \(Y\), the binary-spin conditional identity is
\[
 \mu_{P_{i+1}}^+Y-\mu_{P_i}^+Y
 =\frac{\operatorname{Cov}_{\mu_{P_i}^+}(Y,\sigma_{z_{i+1}})}
        {1+\mu_{P_i}^+\sigma_{z_{i+1}}}.
 \tag{PB9}
\]
Indeed,
\(\mu_{P_i}^+[Y\mid\sigma_z=+]
=(\mu_{P_i}^+Y+\mu_{P_i}^+(Y\sigma_z))/(1+\mu_{P_i}^+\sigma_z)\);
subtracting the old mean proves PB9. GKS, or its positive-field
limit, gives \(\mu_{P_i}^+\sigma_z\ge0\). With \(Y=X\), PB8 gives
\[
 0\le \mu_{P_{i+1}}^+X-\mu_{P_i}^+X
 \le \sum_xw_xG(x,z_{i+1})=F(z_{i+1}).
\]
The initial mean is zero. Thus, on writing
\(M_P=\sum_{z\in P}F(z)\),
\[
 \boxed{\quad
 0\le m_P(X):=\mu_P^+X\le M_P,\qquad
 \mu_P^+X^2\le V+M_P^2 .
 \quad}
 \tag{PB10}
\]
This proof uses the exact binary conditional identity to pass to a
fully pinned spin. It does not integrate a constant covariance bound
over an infinite interval of field strengths.

## 2. Fully wiring the opened endpoints dominates an actual prefix

Let \(\varphi\) be the free FK law with cluster weight two and
\(p_e=1-e^{-2J_e}\). For a cluster \(C\), set
\(M_w(C)=\sum_{x\in C}w_x\), and let
\[
 S(\omega)=\sum_{C\in\mathcal C(\omega)}M_w(C)^2,
 \qquad \varphi S=V .
 \tag{PB11}
\]
Independent symmetric coloring of the clusters gives the identity.

Fix the initial data and any random seed independently of the FK
configuration. A selection rule may then choose each unobserved edge
from the previous labels and bits. A compatible transcript with
\(j\) observations specifies opened edges \(O_j\) and closed edges
\(D_j\). Let
\[
 P_j=\{\text{original endpoints of edges in }O_j\},
 \qquad |P_j|\le2|O_j|\le2j .
 \tag{PB12}
\]
The transcript also contains its labels, but predictability makes
these labels functions of the preceding transcript. Conditional on
the fixed initial data and seed, it imposes precisely the listed
edge bits, with no additional condition on unseen FK edges.

The exact conditional graph deletes \(D_j\), contracts every
component of \(O_j\), and retains every unobserved edge copy with its
original coupling. Source weights add when vertices are identified.
Restore all edges of \(D_j\), and then identify *all* vertices of
\(P_j\) to one class. This yields the original graph with \(P_j\)
fully wired. It is a larger FK connection model than the actual
conditional graph.

For clarity, the comparison is the ordinary finite FK comparison:
an edge whose endpoints are disconnected has conditional open
probability \(p_e/(2-p_e)\), whereas an edge whose endpoints are
already connected has probability \(p_e\). Increasing the wired
partition or adding an edge increases these probabilities in an
ordered heat-bath coupling. Thus the actual conditional cluster
partition is stochastically refined by the fully wired partition.
The deterministic opened edges already identify the same endpoints
in both models; restoring their redundant edge copies only adds
loops and cannot change a cluster partition. Observed closed copies
that become loops have the same harmless property.

Both \(S\) and a two-vertex connection indicator increase when
clusters merge: merging masses \(a,b\ge0\) increases \(S\) by \(2ab\).
Therefore their actual conditional expectations are bounded by
their expectations in this fully wired model.

Its zero-field spin law has an especially useful description. If
\(P\ne\varnothing\), let
\(\mathcal E_P=\{\sigma_z\text{ has the same sign for all }z\in P\}\).
The spin law on the quotient graph is
\[
 \mu(\,\cdot\mid\mathcal E_P)
 =\tfrac12\mu_P^+ +\tfrac12\mu_P^- .
 \tag{PB13}
\]
The equality follows by comparing spin weights on the equality
constraint and using global spin flip. The fused cluster has a
free symmetric color. Treating its FK cluster factor as one
instead of two changes a fixed normalization only. Even spin
observables, including \(X^2\) and \(\sigma_u\sigma_x\), consequently
have the same expectation as under \(\mu_P^+\). For \(P=\varnothing\)
the fully wired comparison means the original free model.

Let \(\mathscr F_j\) be the sigma-field of the actual transcript and
let \(G_j^+(u,x)\) denote its zero-field conditional spin two-point
function, with original vertex labels interpreted in the quotient.
Then PB10--PB13 prove
\[
 \begin{split}
 B_j&:=E_\varphi[S\mid\mathscr F_j]
       \le V+\left(\sum_{z\in P_j}F(z)\right)^2,\\
 G_j^+(u,x)
 &\le \operatorname{Cov}_{\mu_{P_j}^+}(\sigma_u,\sigma_x)
            +m_{P_j}(u)m_{P_j}(x)
 \le G(u,x)+m_{P_j}(x),\\
 F_j^+(u)&:=\sum_xw_xG_j^+(u,x)
       \le F(u)+\sum_{z\in P_j}F(z).
 \end{split}
 \tag{PB14}
\]
Here \(m_P(u):=\mu_P^+\sigma_u\), so \(0\le m_{P_j}(u)\le1\).
When \(P_j=\varnothing\), the second
line uses \(m_\varnothing=0\). A source weight at a pinned or
identified vertex is included in both sums; none is discarded.

Taking the supremum and using PB12 yields the statewise estimates
\[
 \boxed{\quad
 \frac{B_j}{V}\le1+\frac{4j^2}{n_{\mathrm{eff}}},
 \qquad
 \sup_u\frac{F_j^+(u)}{\sqrt V}
 \le\frac{2j+1}{\sqrt{n_{\mathrm{eff}}}} .
 \quad}
 \tag{PB15}
\]
These bounds hold for every compatible prefix. They do not require
a lower bound on that prefix's probability uniform in \(j\).

## 3. Apply the same comparison to the genuinely deleted lower model

Fix a finite \(K\subset E\) and write
\[
 \varphi^-=\varphi^K,\qquad
 \psi=\operatorname{Law}_{\varphi}(\omega|_{E\setminus K}),\qquad
 V_K=\mu^KX^2,\qquad F_K(u)=\mu^K(\sigma_uX).
 \tag{PB16}
\]
The fresh lower law \(\varphi^-\) differs from the clipped upper
marginal \(\psi\). Let \(S^-\) be the cluster-mass square on the
outside graph. The source weights are unchanged. In particular
\(\varphi^-S^-=V_K\). Zero-field ferromagnetic comparison gives
\(0\le F_K(u)\le F(u)\) and \(V_K\le V\).

Use a predictable scan of \(E\setminus K\). At any fixed compatible
prefix, set
\[
 A_j^- = E_{\varphi^-}[S^-\mid\mathscr F_j].
\]
This is the variable called \(A_j\) in PT. Its definition uses the
lower conditional law, even when the prefix is sampled under
\(\psi\). Apply Sections 1--2 with the \(K\)-deleted graph as the
base graph. It gives, for the very same \(P_j\),
\[
 \boxed{\quad
 A_j^-\le V_K+\left(\sum_{z\in P_j}F_K(z)\right)^2
       \le V_K+\left(\sum_{z\in P_j}F(z)\right)^2.
 \quad}
 \tag{PB17}
\]
All edges restored in this comparison are observed closed *outside*
edges. Edges of \(K\) stay absent from the lower base. Further
deleting one unobserved edge before applying the estimate is also
allowed; its base correlations only decrease. The corresponding
lower endpoint fields satisfy
\(F_j^-(u)\le F_K(u)+\sum_{z\in P_j}F_K(z)\le(2j+1)F_{\max}\).

No positive lower comparison with a product of these endpoint
fields is inferred. ER15 and CM16 already show why such products,
including balanced full missing-edge endpoint means, can fail to
control the genuine one-edge response from below.

## 4. Telescope the real outside drift before taking any estimate

At stage \(j\), select the next outside edge \(e_{j+1}\) from
\(\mathscr F_j\). Define
\[
 \begin{split}
 r_j&=\varphi^-(\omega_{e_{j+1}}=1\mid\mathscr F_j),&
 s_j&=\psi(\omega_{e_{j+1}}=1\mid\mathscr F_j),\\
 U_{j,b}&=E_{\varphi^-}[S^-\mid\mathscr F_j,
                           \omega_{e_{j+1}}=b],&
 d_j&=r_j(U_{j,1}-U_{j,0}),\\
 q_j&=(s_j-r_j)(U_{j,1}-U_{j,0})\ge0 .
 \end{split}
 \tag{PB18}
\]
Monotone FK comparison gives \(s_j\ge r_j\) and \(U_{j,1}\ge U_{j,0}\).
For the homogeneous original model,
\[
 q_j=\frac{G_j^+(e_{j+1})-G_j^-(e_{j+1})}
            {1+G_j^-(e_{j+1})}\,d_j,
\]
exactly the MH/PT coefficient with stage indices starting at zero.
The same formula holds with the actual \(p_e\) on an inhomogeneous
edge, because it cancels from
\(r_j=p_e(1+G_j^-)/2\), \(s_j=p_e(1+G_j^+)/2\).
For a loop \(U_{j,1}=U_{j,0}\), so its contribution is zero.

Since \(A_j^-=r_jU_{j,1}+(1-r_j)U_{j,0}\), the upper conditional
expectation of its next increment is exactly
\[
 E_\psi[A_{j+1}^- - A_j^-\mid\mathscr F_j]=q_j .
 \tag{PB19}
\]
This is the already paid MH12/PT drift. A realized increment can
have either sign. At \(j=0\), \(A_0^-=V_K\). For fixed finite \(m\),
telescoping PB19 first and applying PB17 afterward gives
\[
 \begin{split}
 0\le E_\psi\sum_{j<m}q_j
 &=E_\psi A_m^- - V_K\\
 &\le E_\psi\left(\sum_{z\in P_m}F_K(z)\right)^2\\
 &\le E_\psi\left(\sum_{z\in P_m}F(z)\right)^2
 \le4m^2F_{\max}^2 .
 \end{split}
 \tag{PB20}
\]
This proves PB3. It is a bound on the total initial drift, not a sum
of \(m\) separately estimated bounds of order \(j^2F_{\max}^2\).
If a finite graph has fewer than \(m\) edges to reveal, keep the
completed transcript fixed and append zero contributions; then
\(|P_m|\le2m\) and the same statement holds.

The known full budget is
\[
 R_K:=\psi S^- - \varphi^-S^-=
 E_\psi\sum_{j\ge0}q_j,\qquad 0\le R_K\le V .
 \tag{PB21}
\]
In finite volume this is the completed telescope. In the genuine
infinite model it is PT's proved fixed-\(K\), fair-scan identity.
Together with PB20 it gives the optional sharper bound
\(E_\psi\sum_{j<m}q_j\le\min\{R_K,4m^2F_{\max}^2\}\).

## 5. Keep the original history and all actual prefix probabilities

The original ordered source/history prior is
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\,\pi_{x\to y}(h).
 \tag{PB22}
\]
Here \(\pi_{x\to y}\) is the actual terminal parity exploration
law adopted in EX/NI/PT, with every queried edge retained in \(K_h\),
including queries of parity zero. For \(x=y\) use the single empty
history. Pairs with \(G(x,y)=0\) have zero prior mass and need no
terminal law. In integrals written \(\nu(dh)\), the symbol \(h\)
abbreviates the full ordered-pair and terminal-history record.
Its source denominator is exactly \(V\). This manuscript does not
modify or renormalize this law.

First fix \(h\), hence its finite \(K_h\), and an independent
selection seed \(\theta\). The FK configuration is then a fresh
original \(\varphi\) sample. Thus the full initial probability is
\(\nu(dh)\rho(d\theta)\varphi(d\omega)\); deterministic rules are
the point-mass seed case. This is the ordinary single-replica FK
experiment, not an \(S/V\)-biased FK completion.

For a compatible prefix \(\pi_j\) with bits \(b_1,\ldots,b_j\),
its actual upper probability, conditional on \(h,\theta\), is
\[
 \psi_h(\pi_j\mid\theta)
 =\prod_{i=0}^{j-1}
       s_i(\pi_i)^{b_{i+1}}(1-s_i(\pi_i))^{1-b_{i+1}} .
 \tag{PB23}
\]
Predictability includes all selected edge labels. The response
weight at stage \(j\) is
\(\nu(dh)\rho(d\theta)\psi_h(\pi_j\mid\theta)q_j(\pi_j)\).
No rare-prefix factor is removed. The bound PB20 holds for every
fixed \(h,\theta\), with the same original \(F_{\max}\). Averaging
its *unnormalized* quantities therefore gives
\[
 \boxed{\quad
 \mathcal R^{<m}:=
 E_{\nu\otimes\rho\otimes\varphi}\sum_{j<m}q_j
 \le\frac{4m^2}{n_{\mathrm{eff}}}V,\qquad
 0\le\mathcal R^{<m}\le
 \mathcal R:=E_\nu R_{K_H}\le V .
 \quad}
 \tag{PB24}
\]
No expectation of \(|K_H|\), stopping length of the parity history,
or outside completion length appears. There is one history average,
after the fixed-\(K\) statement; no seedwise normalized response
probabilities are averaged.

## 6. The genuine infinite Gaussian source and its effective scale

Let \(\mu_c=\mu_{\beta_c}^{\mathrm f}\) be exactly the original
zero-field unit-NN state on \(\mathbb Z^3\). Write \(G_c(x)\) for its
two-point function. For every real \(N\ge4\), define
\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\mu_c\left(\sum_xg_N(x)\sigma_x\right)^2,\quad
 w_N(x)=g_N(x)/A_N,\quad
 \Gamma_N=\sum_xg_N(x)G_c(x).
 \tag{PB25}
\]
All sums are absolutely convergent because \(g_N\in\ell^1\).
The positive number \(A_N\) is the existing scalar research
normalizer. It is not claimed to equal the pure power required
by the original scaling-limit problem. The normalized variable
\(X_N=\sum_xw_N(x)\sigma_x\) has variance exactly one.

The critical spectral input is stated here in full to fix its scope.
HC13, HC1 and the upper bound in HC3, adopt a density \(\rho_c\) for
this actual covariance, with
\[
 G_c(x)=\int_{[-\pi,\pi]^3}e^{ik\cdot x}\rho_c(k)\,dm(k),
 \qquad
 0\le\rho_c(k)\le\frac{C_{\mathrm{IR}}}{\mathcal E(k)}
 \ \text{a.e.},\quad
 \mathcal E(k)=2\sum_{\ell=1}^3(1-\cos k_\ell),
 \tag{PB26}
\]
where \(dm=(2\pi)^{-3}dk\). The density represents the full actual
covariance, so there is no omitted atom at \(k=0\).
Its critical passage is an adopted source statement, not a new
proof of infrared bounds in this batch.

Poisson summation for the lattice Gaussian gives
\[
 \widehat g_N(k)
 =\pi^{3/2}N^3\sum_{\ell\in\mathbb Z^3}
       e^{-N^2|k+2\pi\ell|^2/4}\ge0 .
 \tag{PB27}
\]
Hence the convolution has a nonnegative spectral density:
\[
 (g_N*G_c)(u)
 =\int e^{ik\cdot u}\widehat g_N(k)\rho_c(k)\,dm(k).
\]
Taking the absolute value in this integral shows
\(|(g_N*G_c)(u)|\le(g_N*G_c)(0)=\Gamma_N\).
Its real-space summands are nonnegative as well. Thus the maximum
is achieved at zero, and
\[
 F_N(u)=\mu_c(\sigma_uX_N)=\frac{(g_N*G_c)(u)}{A_N},
 \qquad
 F_{\max,N}=\frac{\Gamma_N}{A_N},\qquad
 n_{\mathrm{eff},N}=\frac{A_N^2}{\Gamma_N^2}.
 \tag{PB28}
\]
This is the same classical positive-definite Gaussian convolution
mechanism already used in GD11. No pointwise decay estimate for
\(G_c(x)\) has been inferred from the Fourier inequality.

For the lower bound on \(A_N^2\), the exact convolution identity is
\[
 (g_N*g_N)(z)
 =e^{-|z|^2/(2N^2)}
       \sum_{x\in\mathbb Z^3}
       e^{-2|x-z/2|^2/N^2}
 \ge c_0 N^3 g_N(z).
 \tag{PB29}
\]
To verify the uniform inequality directly, restrict the sum to
\(|x_i-z_i/2|\le N/2\) for \(i=1,2,3\). Each term is at least
\(e^{-3/2}\), and the box contains at least \((N-1)^3\ge(3N/4)^3\)
lattice points. Also \(e^{-|z|^2/(2N^2)}\ge g_N(z)\).
For instance \(c_0=e^{-3/2}(3/4)^3\) works for every real \(N\ge4\)
and every integer \(z\). Since \(G_c\ge0\), Tonelli gives
\[
 A_N^2=\sum_z(g_N*g_N)(z)G_c(z)
       \ge c_0N^3\Gamma_N,\qquad
 n_{\mathrm{eff},N}\ge c_0\,\frac{N^3}{\Gamma_N}.
 \tag{PB30}
\]
No comparison between \(\Gamma_{\sqrt2N}\) and \(\Gamma_N\) is
needed. No reverse inequality or comparability in PB30 is claimed.

Finally, for \(k\in[-\pi,\pi]^3\),
\(|k+2\pi\ell|^2\ge\frac12(|k|^2+\pi^2|\ell|^2)\).
Summing PB27 and using \(N\ge4\) yields
\[
 0\le\widehat g_N(k)\le C N^3e^{-N^2|k|^2/8}.
\]
Also \(\mathcal E(k)\ge(4/\pi^2)|k|^2\) on this cube. Combining
these bounds with PB26, and integrating radially in dimension
three, proves
\[
 \begin{split}
 \Gamma_N
 &=\int\widehat g_N(k)\rho_c(k)\,dm(k)\\
 &\le C N^3
       \int_{[-\pi,\pi]^3}\frac{e^{-N^2|k|^2/8}}{|k|^2}\,dk
 \le C' N^2 .
 \end{split}
 \tag{PB31}
\]
Indeed the radial integral is bounded by a constant times
\(\int_0^\infty e^{-N^2r^2/8}\,dr=O(N^{-1})\).
Equations PB28--PB31 prove PB4, with constants independent of real
\(N\ge4\). Susceptibility divergence or a susceptibility exponent
is not required for this bound.

## 7. Infinite-volume, source, prefix and history limits

The finite estimates above concern exactly the laws used in PT.
Here are the limiting steps needed to retain that interpretation.

Fix a real \(N\), a finite \(K\), a finite outside prefix and the
selection seed first. Put the graph in an increasing free box
containing the finitely many specified edges. Every compatible
prefix atom has a positive lower bound depending on these finitely
many bits; for the homogeneous model it can be bounded below by
\(t^{n_1}(1-p)^{n_0}\), where \(t=\tanh\beta_c\), \(p=1-e^{-2\beta_c}\).
The bound is used only for this fixed prefix. The same statement
holds for the \(K\)-deleted law, before any average over \(K\).

The actual free critical FK finite-cluster passage and its
finite-prefix quotient construction are the already established
MH/PT input. First restrict the source to finitely many vertices.
Finite-box conditional cluster connections, and hence its
quadratic mass expectations, converge to the corresponding
conditional expectations in the genuine infinite free state.
The positive-prefix denominator permits conditioning in this
limit. Alternatively the fully wired comparison uses the spin
law conditioned on the finitely many spins in \(P_j\) being equal;
its plus and minus atoms have positive limiting probability.
Indeed FKG and spin flip give probability at least \(2^{-|P_j|}\)
for the all-plus atom in every free box, and the same holds for
the all-minus atom and for the \(K\)-deleted base.
Thus the spin description PB13 and the positive-pin bounds pass
to this same fixed finite prefix. The original free covariance
limits also give \(F_K\le F\).

Now remove the finite source restriction at fixed \(N,K\) and prefix.
With \(W_N=\sum_xw_N(x)<\infty\), every source variable is bounded
by \(W_N\), and every FK cluster-mass square by \(W_N^2\).
If a tail of source mass \(\varepsilon\) is discarded, the change
in a quadratic mass or spin-square observable is at most
\(2W_N\varepsilon\). This deterministic bound holds in every
partition, including a quotient with identified vertices.
The change in an endpoint source field is at most \(\varepsilon\).
Conditional
expectations and positive-pin expectations therefore converge
under the same original normalizer \(A_N\). No bound uniform in
\(N\) on \(W_N\) is asserted or needed.

For any fixed \(m\), PB19--PB20 involve finitely many stages,
although their labels can range over countably many edge sets.
One may apply the established inequality to each actual finite
prefix in the infinite law, and integrate the upper conditional
identity there. Boundedness by \(W_N^2\) pays these finite
telescopes. No global finite-box prefix tree is interchanged
with a growing-source limit.

For an infinite scan, require fairness for each fixed history
and almost every seed: under the upper outside law, almost surely
every outside edge is eventually observed. The fixed-\(K\)
equivalence of the two outside laws gives the same property under
the lower law. A deterministic enumeration
restricted to \(E\setminus K\) is sufficient; a predictable fair
rule is also permitted. PT proves the inclusive future identity
and PB21 for each such fixed \(K\), using the bounded density
between the two outside laws only at that fixed \(K\). Equivalently,
its lower martingale \(A_j^-\) converges to \(S^-\) in lower
\(L^1\), and the fixed-\(K\) bounded density transfers this to
upper \(L^1\). Nonnegative partial sums of \(E_\psi q_j\) then
increase to \(R_K\). Our finite-\(m\) estimate PB20 holds before
this completion and hence on every initial segment of it.

Finally fix the original terminal law in PB22. Every \(K_h\) is
finite under that proper countable law. Apply the proved
infinite-state estimates to each \(h\) and each fixed independent
seed, and average the unnormalized nonnegative response terms.
Tonelli gives PB24 and the countable future sums below. The
uniform bound \(4m^2F_{\max,N}^2\) is independent of \(h\) and
the seed. The fixed-\(K\) density bound used to establish the
infinite identities is never averaged over histories. No moment
of \(|K_H|\) and no exchange of a joint moving-history/source/box
limit occurs.

The statewise bounds PB14--PB17 consequently hold almost surely
at every stage of every such actual countable scan. A countable
intersection retains them simultaneously over all stages.
All of these constructions are made at each real \(N\) before
letting \(N\to\infty\).

## 8. Necessary observation depth and the remaining positive-mass gap

For \(R>1\), let
\(\tau_R=\inf\{j\ge0:B_j>RV\}\), with infinity if it never occurs.
PB15 gives the deterministic restriction on every realized scan
\[
 \tau_R<\infty
 \quad\Longrightarrow\quad
 \tau_R>\frac12\sqrt{(R-1)n_{\mathrm{eff}}}.
 \tag{PB32}
\]
In particular no prefix of integer length at most
\(\frac12\sqrt{(R-1)n_{\mathrm{eff}}}\) can cross the threshold.
At \(R=1\), this nontrivial depth conclusion is not asserted.
This is compatible with PT's separate exponentially small
upper bound on the probability of any crossing.

For the original normalized Gaussian source, \(V_N=1\), PB24 becomes
\[
 0\le \mathcal R_N^{<m}
 \le\frac{4m^2}{n_{\mathrm{eff},N}}
 \le C\frac{m^2}{N}.
 \tag{PB33}
\]
Thus every integer schedule
\(m_N=o(\sqrt{n_{\mathrm{eff},N}})\) captures vanishing expected
outside response; in particular \(m_N=o(\sqrt N)\) is sufficient.
The conclusion holds as real \(N\to\infty\), without a subsequence.

A precise conditional positive-mass consequence is useful. If a
separate argument supplies \(\mathcal R_N\ge\delta>0\) at the scales
under consideration, take
\[
 m_N=\left\lfloor\sqrt{\delta n_{\mathrm{eff},N}/8}\right\rfloor .
\]
Then PB21 and PB33 give, under the same original history, seed and
FK law,
\[
 E_{\nu_N\otimes\rho\otimes\varphi}
        \sum_{j\ge m_N}q_j
 =\mathcal R_N-\mathcal R_N^{<m_N}
 \ge\delta/2 .
 \tag{PB34}
\]
The premise is specifically a positive *outside-law* response.
A positive total deletion loss, which also contains fragmentation,
does not alone supply it. The premise \(\delta>0\) is not proved here.

Nor is PB33 an amplitude-free bound on the normalized full
response-weighted history law: dividing by its mean introduces
\(\mathcal R_N^{-1}\). RT17's second predictable cutoff has a
different, explicitly relative guarantee after the first
variance cutoff. We do not transfer that guarantee to arbitrary
events or to the query-depth estimate without paying its
normalizer. No assertion about how likely a prescribed
deterministic deletion graph is under \(\nu_N\) is used.

The lower bounds on observation depth do not provide an upper
bound on the depth, a spatial diameter bound, a positive
two-cavity response probability, or a lower Binder deficit.
The original non-Gaussian conformal scaling-limit problem
therefore remains open.

## 9. Sources, deduplication and mathematical formation

The new finite argument is the combination of the positive-pin
mean bound, domination by one fully wired class, and the already
proved actual outside drift. The GHS theorem, FK comparison,
binary conditioning, and positive-definite Gaussian convolution
mechanism are not claimed as new general methods.

Actual source coverage for this batch is as follows. Own files
are the existing repository snapshot; hashes below identify the
exact text consulted, without modifying it.

| Source | Exact identity and actual reading | Use and boundary |
|---|---|---|
| FW06, field-weighted-cut-batch-06.md | SHA256 ea4f0546bb27894e20a0d8bab52c0ba035bdf11cecd892d09412582b497dcb02; lines 1--190 and 565--620 | FW2 finite-graph GHS/GKS covariance scope and its primary source identification. Its magnetic edge-response theorem is not reapplied to an unspecified conditional graph. |
| CR08, capacity-record-batch-08.md | SHA256 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b; lines 1--250 | Actual finite spin pinning and adaptive spin-query covariance/information estimates checked for deduplication. That observer reveals spins, whereas PB14/PB20 concern zero-field FK wiring and outside response. |
| GD11, geometric-defect-batch-11.md | SHA256 bee7b15994eb01608b8e98cd5b7925a965a68c18ef9f05bdf17c4f0539ed637a; lines 175--230 | GD9--GD11's Gaussian positive-definite convolution mechanism. Its differently parameterized Gaussian is not silently substituted for PB25. |
| HC13, homogeneous-cooling-window-batch-13.md | SHA256 aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df; lines 19--106 | HC1 and the infrared upper part of HC3 for the full actual critical covariance density, and HC4's original Gaussian normalization. No cooling, axis asymptotic, or homogeneous-ratio conclusion is needed here. |
| PT16, prefix-variance-localization-batch-16.md | Frozen SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621; full manuscript previously authored and full independent review read and accepted | Original history product law, actual prefix kernels, fixed-\(K\) future identity and genuine infinite-state passage. Its new review is not duplicated by this author check. |
| Ising 3.3.10 MH, macroscopic-history-loss.md | Git blob b6c3f672efa74661a22e5d0118b1b03fe135aea2 at e2b23524f92a8807ac1993f75d6ca8f174e81fa8; all 914 LF read in the earlier audit; this batch continuously reread lines 183--366 and 700--809; current-main fetch gave the same blob | Exact physical prefix construction, MH12--MH15 drift/budget, and MH30--MH34 rare-prefix obstruction/empty-prefix scope. Peer file read-only. |
| QZ09, query-zero-batch-09.md | SHA256 d557df5786f9c097eb7af28a15bdd5389e5d278fdbe9feece2cc812de958b909; lines 1--155 read for observer-level deduplication | Its independent-location fixed-count spin sampler and Lee--Yang preservation concern a different experiment. None of that theorem is an input to PB1--PB34. |

The complete PT16 nonauthor review is
msg/review-prefix-variance-localization-batch-16.md, SHA256
07a21139a824291c7b8d38bf38dfbe4c8adeb40bbbb8228f2645cfad15587f0c.
Its 380 LF were read and accepted in full before this manuscript.

The scope comparisons with the author's already frozen ER15, CM16
and RT17 use, respectively, work/edge-response-obstruction-batch-15.md
(SHA256 eb200da721a319a4195ddd176f72db913e97110b028730d2803de1817f063c3d),
work/cavity-mean-obstruction-batch-16.md
(SHA256 7a663b031e74a8ee641bddf315585bc9f3c86f30b4c980a10286d6a11301a308),
and work/response-weighted-tightness-batch-17.md
(SHA256 dfcb8f91cc7256f49278dc768179271b1a2ff846cd72c2d42dbbcd9ec2251552).
Their complete nonauthor reviews were read and accepted. They are
cited only to distinguish their proved conclusions from possible
unpaid lower comparisons or relative-normalization claims here;
PB1--PB34 do not depend on a new claim from those comparisons.

The HC13 density input explicitly traces to
Ising unit 3's native-momentum-response.md, formulas (6)--(18),
at f6a7a55ef8675b83486f9123b1b1ed530279616f. This batch uses the
precisely stated HC13 adopted representation and upper bound;
it does not claim a new complete read or independent certification
of every proof in that ancestor. All units have equal standing;
the dependency is determined by this statement and its scope.

For the classical external inequality, Camia--Garban--Newman,
*Planar Ising magnetization field I. Uniqueness of the critical
scaling limit*, [arXiv:1205.6610v5](https://arxiv.org/pdf/1205.6610),
6 March 2015, Theorem 3.6 on printed page 27, was read in extracted
text and the displayed PDF page. It states GHS for a general finite
graph, pair ferromagnetic couplings, nonnegative inhomogeneous
fields, and arbitrary vertex triples. Only that dimension-free
inequality is adopted. The neighboring positive-pin corollary was
seen; no planar scaling theorem or planar exponent is used.
The earlier HTML endpoint failed and the Rutgers Lebowitz PDF
endpoint failed; those failed retrievals are not represented as
reads of their contents.

Within the inspected material, FW/CR already pay covariance
domination under positive fields or actual spin pins, MH pays
the actual FK drift and gives a long rare-prefix obstruction,
and PT pays the full conditional future budget. None of these
read statements gives PB14's explicit opened-endpoint cost
together with PB20's telescope and PB30--PB33's original Gaussian
depth bound. The MH cycle is consistent with the new estimate:
its long open prefix incurs a growing cost. This is a scoped
deduplication finding, not a repository-wide or literature-wide
priority claim.

Root proposed the positive-pin/fully-wired comparison, the
telescoped early-response bound, and the Gaussian effective-scale
route. /root/audit_scale independently checked those deductions,
completed the written proofs and genuine-limit/observer scopes,
and checked the cited antecedents. Both are mathematical authors.
Neither author's readback supplies an independent review vote.
An independent nonauthor review must cover every PB1--PB34
statement, the wiring-versus-pinning identity, all probability
laws and limits, the infrared normalization, and the source and
unproved-premise boundaries before this manuscript is certified.

