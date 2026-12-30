# Batch 15 MR: magnetic response on the actual reflected-current domain

**Unit:** Ising 3.3.6. **Status:** author manuscript frozen for a separate complete nonparticipant review. This manuscript proves an unconditional, diverging improvement over a vanishing Binder scale on the same six-face vacuum-current domain. It also gives a quantitative sufficient physical magnetic-response condition for a fixed positive conditional Binder event. That sufficient condition is **not proved**. The boundary payments SD33–SD34 and the full conformal-limit problem remain open.

The new assertion is
\[
 \inf_{\substack{S\subset\mathbb Z^3\ {\rm finite}\\C_{S,R}\ge\eta C_R}}
 \delta_{S,R}\frac{W_R^2}{C_R}\longrightarrow+\infty
 \qquad(0<\eta<1),
\]
where \(W_R=\sum_x e^{-|x|^2/(2R^2)}\), \(C_R\) is the original full-source variance, and the spins on every \(S\) have the ordinary finite free Ising law at \(\beta_c\). Consequently the same ratio diverges in probability on the exact \(S_n\) of SD whenever \(n/R\to\infty\). This conclusion requires no comparison of \(R/n\) with \(C_R/W_R^2\).

The proof combines a finite-source Lee–Yang response identity, proved below for arbitrary strictly positive real weights, with domination by the actual homogeneous critical magnetization and its known continuity at zero field. Zero participation identities themselves are credited prior work, including the peer manuscript RM; the new development here is their physical magnetic-response application to all variance-retaining finite free domains and to the actual SD random domain.

## 1. The objects and retained inputs

Throughout, the underlying model is nearest-neighbor ferromagnetic Ising on \(\mathbb Z^3\) at \(\beta_c\), in its prescribed zero-field free state. For every **real** \(R\ge1\), set
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad W_R=\sum_xw_R(x),\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad C_R=\langle X_R^2\rangle,
\]
\[
 \delta_R=\frac{3C_R^2-\langle X_R^4\rangle}{2C_R^2}.
 \tag{MR1}
\]
The full source belongs to \(\ell^1\), so these variables and moments are well defined without a source cutoff. Norms in \(w_R\) are Euclidean.

Let \(\mathbf P^\varnothing\) denote the same canonical infinite-volume vacuum-current law as SD. For integer \(n\), the six planes, reflections, and folded multigraphs are
\[
 H_n^\zeta=\{x:x\cdot\zeta=n\},\qquad
 \theta_n^\zeta x=x+2(n-x\cdot\zeta)\zeta,\qquad
 \zeta\in\{\pm e_1,\pm e_2,\pm e_3\}.
\]
Each folded multigraph \(M_n^\zeta\) keeps the multiplicities of physical current edges and their reflections on the interior side; edges wholly in the plane are omitted. A plane vertex reaches its plane by a path of length zero. Define
\[
 S_n=\bigcap_\zeta
 \{x\in[-n,n]^3\cap\mathbb Z^3:
          x\not\longleftrightarrow H_n^\zeta
          \text{ in }M_n^\zeta\}
 \subset[-n+1,n-1]^3\cap\mathbb Z^3.
 \tag{MR2}
\]
All six events are functions of **one** physical vacuum current. There is no new outer law or independence assumption.

For an arbitrary finite induced set \(S\), let \(\langle\cdot\rangle_S\) be its ordinary free zero-field Ising law, with original nearest-neighbor coupling \(\beta_c\), and put
\[
 X_{S,R}=\sum_{x\in S}w_R(x)\sigma_x,\quad
 C_{S,R}=\langle X_{S,R}^2\rangle_S,\quad
 r_{S,R}=C_{S,R}/C_R,
\]
\[
 \delta_{S,R}=
 \begin{cases}
 \bigl(3C_{S,R}^2-\langle X_{S,R}^4\rangle_S\bigr)/(2C_{S,R}^2),
        &S\ne\varnothing,\\
 0,&S=\varnothing.
 \end{cases}
 \tag{MR3}
\]
Positive weights imply \(C_{S,R}>0\) for nonempty \(S\). We often write \(r,\delta_S\) when the scales are fixed. GKS volume comparison and the retained Wick inequality give \(0\le r,\delta_S,\delta_R\le1\).

Only the following portions of the already reviewed SD/SF package are needed:
\[
 d_{n,R}:=1-\mathbf E^\varnothing r_{S_n,R}
       \le K\frac Rn
       \quad(n\ge8R),
 \qquad
 \mathbf P^\varnothing(r_{S_n,R}<\eta)
       \le\frac{d_{n,R}}{1-\eta}\quad(0<\eta<1),
\]
\[
 0\le \delta_R-r_{S,R}^2\delta_{S,R}
       \le\frac32(1-r_{S,R}^2)
       \qquad(S\text{ any finite induced set}).
 \tag{MR4}
\]
The first estimate is SD10; its probability consequence is Markov's inequality applied to \(1-r\). The second is the pointwise Wick-remainder comparison used immediately before SF27, with all outside spins and their covariances zero-extended. Its predecessor provenance is retained in SF Section 6 and the B14 intake. We do not rerun field transport, and do not identify the conditional Binder diagnostic with the Binder diagnostic of the mixed law.

For later asymptotics we retain SD13, the critical susceptibility divergence already included in SD, and the infrared upper bound recalled in SF:
\[
 W_R\asymp R^3,\qquad
 C_R\asymp R^3\chi(R),\qquad
 \chi(R)\longrightarrow\infty,\qquad C_R\le K R^5.
 \tag{MR5}
\]
Here \(\chi(R)=\sum_{x\in[-R,R]^3\cap\mathbb Z^3}G(0,x)\). These are all-real-scale estimates. Only susceptibility divergence is needed, not a quantitative bubble lower bound. It also follows from the retained bubble divergence because \(0\le G\le1\) implies \(\sum G\ge\sum G^2\).

We use one additional established physical input. Define
\[
 m_c(h)=\langle\sigma_0\rangle_{\beta_c,h}^{+},
 \qquad h>0,\qquad
 0\le m_c(h)\le1,\qquad \lim_{h\downarrow0}m_c(h)=0.
 \tag{MR6}
\]
The magnetic field here is **dimensionless**: the Gibbs weight has exponent
\(\beta_c\sum_{\{x,y\}}\sigma_x\sigma_y+h\sum_x\sigma_x\).
The state in (MR6) is the infinite-volume homogeneous **plus** state. Critical continuity is the theorem of Aizenman–Duminil-Copin–Sidoravicius, in its nearest-neighbor \(\mathbb Z^3\) scope, together with the usual decreasing-field limit to the zero-field plus state. Their convention puts an additional \(\beta\) in the physical field term; their field parameter is therefore \(h/\beta_c\) when comparing with (MR6). No quantitative modulus for \(m_c\) is assumed.

## 2. Finite positive-source Lee–Yang response

For fixed \(R\) and finite \(S\), define the actual positive-field response by
\[
 L_{S,R}(u)=\left\langle
       \exp\{uX_{S,R}/\sqrt{C_R}\}\right\rangle_S,\qquad
 M_{S,R}(u)=\frac{d}{du}\log L_{S,R}(u),
\]
\[
 A_{S,R}(u)=r_{S,R}-\frac{M_{S,R}(u)}u,\qquad u>0.
 \tag{MR7}
\]
Thus \(M_{S,R}(u)\) is
\(\langle X_{S,R}\rangle_{S,\{h_x=u w_R(x)/\sqrt{C_R}\}}/\sqrt{C_R}\).
The denominator of the field amplitude is always the deterministic original \(\sqrt{C_R}\), not \(\sqrt{C_{S,R}}\). The positive field is only used to evaluate a function of the realized finite domain; the law of the current producing that domain remains the original zero-field \(\mathbf P^\varnothing\).

### Lemma 2.1. Positive real weights and the finite product

For a nonempty finite ferromagnetic Ising graph, let \(X=\sum_{x\in S}b_x\sigma_x\) with arbitrary real \(b_x>0\), and \(L(h)=\langle e^{hX}\rangle_S\). All its zeros are nonzero imaginary numbers. Writing the positive imaginary zeros as \(iy_j\), counted with multiplicity,
\[
 L(h)=\prod_j\left(1+\frac{h^2}{y_j^2}\right),
 \qquad \sum_j y_j^{-2}<\infty.
 \tag{MR8}
\]
There is no quadratic exponential factor in this **finite, bounded-spin** product.

**Proof.** We include a finite disk-contraction proof to avoid any integer-weight qualification.

First suppose a multiaffine polynomial
\(F(z_1,z_2)=a+bz_1+cz_2+dz_1z_2\) is nonzero in the open bidisk. For every fixed \(|z_1|<1\), absence of a zero with \(|z_2|<1\) implies
\[
 |a+bz_1|\ge|c+dz_1|.
\]
Indeed \(a+bz_1\ne0\), and if the coefficient of \(z_2\) is nonzero, the modulus of its root is at least one. Integrating the squared inequality over \(|z_1|=\rho<1\) gives
\[
 |a|^2+\rho^2|b|^2\ge |c|^2+\rho^2|d|^2.
\]
Interchanging the two variables gives
\[
 |a|^2+\rho^2|c|^2\ge |b|^2+\rho^2|d|^2.
\]
Add and let \(\rho\uparrow1\). Then \(|a|\ge|d|\), while \(a\ne0\). Consequently the contracted polynomial \(a+dz\) is nonzero for \(|z|<1\). The same contraction is valid with other variables fixed in their open unit disks, and therefore preserves multivariate disk nonvanishing.

For an edge with coupling \(J\ge0\), set \(t=e^{-2J}\in[0,1]\). Its incidence-variable factor
\[
 1+t(z_1+z_2)+z_1z_2
\]
is nonzero in the bidisk, because
\[
 |1+t z_1|^2-|t+z_1|^2
       =(1-t^2)(1-|z_1|^2)\ge0,
 \qquad 1+t z_1\ne0.
\]
Take the product of these factors, in distinct variables for each edge incidence. At every physical vertex, repeatedly contract its incidence variables. This keeps precisely the terms in which all incidence spins at that vertex agree: in fugacity language either every incidence exponent is zero or every incidence exponent is one. An isolated vertex contributes \(1+z_x\). Up to the positive factor \(\exp(\sum_eJ_e)\), the resulting polynomial is the finite Ising fugacity partition function
\[
 P(\mathbf z)=
 \sum_{\sigma\in\{-1,1\}^S}
 e^{\sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y}
 \prod_{x:\sigma_x=-1}z_x.
\]
It is nonzero when all \(|z_x|<1\). For \(\Re h>0\), put \(z_x=e^{-2hb_x}\). Strict positivity of the real \(b_x\) gives \(|z_x|<1\), and the field partition function is \(e^{h\sum_xb_x}P(\mathbf z)\). It has no zero in that half-plane. Spin-flip symmetry gives the other half-plane. Since \(L(0)=1\), all zeros are nonzero and imaginary.

The finite sum \(L\) is entire with \(|L(h)|\le e^{|h|\sum_xb_x}\), so it has order at most one. Its nonzero zeros satisfy \(\sum_jy_j^{-2}<\infty\). Hadamard factorization with genus-one factors, pairing the zeros \(iy_j\) and \(-iy_j\), yields
\[
 L(h)=e^{a+bh}\prod_j(1+h^2/y_j^2).
\]
The product is locally uniformly convergent. The ratio of this even function at \(h\) and \(-h\) forces \(b=0\), and \(L(0)=1\) removes the constant prefactor. A quadratic exponential is excluded by order at most one. There must be a zero, since otherwise this even function would be constant, contradicting \(\operatorname{Var}(X)>0\). This proves (MR8). \(\square\)

The disk argument is the classical Lee–Yang/Asano method; Hadamard factorization is a standard analytic input. A modern explicit finite-source factorization and logarithmic derivative appear in Borgnia–Chung–Shapiro, Section 2. Its Section 3 already compares a finite-domain Lee–Yang response with homogeneous critical magnetization; that general strategy is also credited. Peer RM already discusses positive real source weights and normalized zero participation. Nothing in Lemma 2.1 makes the Gaussian coefficients integers, approximates them by integers, or replaces them by a hard radial endpoint.

### Lemma 2.2. Response and the Binder diagnostic at every amplitude

Apply (MR8) to \(b_x=w_R(x)\), and set
\(\lambda_j=(C_Ry_j^2)^{-1}\). Then
\[
 L_{S,R}(u)=\prod_j(1+u^2\lambda_j),\qquad
 \sum_j\lambda_j=\frac r2,\qquad
 r^2\delta_S=6\sum_j\lambda_j^2.
 \tag{MR9}
\]
In particular, every \(u>0\) satisfies the exact response formula
\[
 A_{S,R}(u)=
       2u^2\sum_j\frac{\lambda_j^2}{1+u^2\lambda_j}.
 \tag{MR10}
\]
Consequently
\[
 \frac{u^2}{3(1+u^2r/2)}\,r^2\delta_S
       \le A_{S,R}(u)
       \le\frac{u^2}{3}\,r^2\delta_S .
 \tag{MR11}
\]

**Proof.** Coefficients of \(u^2\) and \(u^4\) in \(\log L_{S,R}(u)\) are respectively \(r/2\) and
\[
 \frac{\langle X_{S,R}^4\rangle_S-3C_{S,R}^2}{24C_R^2}
 =-\frac{r^2\delta_S}{12}.
\]
They agree with \(\sum_j\lambda_j\) and \(-\tfrac12\sum_j\lambda_j^2\) in the product logarithm, giving (MR9). Differentiation along the real axis is justified locally uniformly by \(\sum_j\lambda_j<\infty\). Subtracting its derivative divided by \(u\) from \(r=2\sum_j\lambda_j\) proves (MR10). Every \(\lambda_j\le\sum_k\lambda_k=r/2\); bounding each denominator between one and \(1+u^2r/2\) proves (MR11). Empty \(S\) has \(L=1\), \(M=A=r=\delta_S=0\), so the same conclusions hold with an empty sum. \(\square\)

The estimates in (MR10)–(MR11) are **not small-\(u\) expansions**. They hold at growing \(u=u_R\) as well. In a limiting Lee–Yang law, a Gaussian factor may appear; finite exponential type is why it is absent in the finite-domain computation above. The factors and cumulant identities are useful here, but their existence alone gives no fixed positive Binder bound.

## 3. Physical homogeneous-field domination

Since \(0<w_R(x)\le1\), ordinary ferromagnetic comparisons give
\[
 0\le M_{S,R}(u)
 \le \frac{\sum_{x\in S}w_R(x)}{\sqrt{C_R}}\,
                       m_c(u/\sqrt{C_R})
 \le \frac{W_R}{\sqrt{C_R}}\,
                       m_c(u/\sqrt{C_R}).
 \tag{MR12}
\]

Here is the precise boundary and volume comparison. In the finite free graph \(S\), increase every field \(u w_R(x)/\sqrt{C_R}\) to the homogeneous value \(h=u/\sqrt{C_R}\). Magnetizations increase by GKS. Embed \(S\) in a finite larger box, initially leaving all extra couplings zero; adding nonnegative couplings and nonnegative fields also increases each magnetization by GKS. Its free-boundary magnetization is bounded by its plus-boundary magnetization. Taking an increasing box limit gives the homogeneous plus state in (MR6), whose magnetization is independent of the site. Multiply by \(w_R(x)/\sqrt{C_R}\), sum over \(S\), and use \(\sum_Sw_R\le W_R\). This proves (MR12). No equality with a conditioned infinite-volume spin law is being asserted.

Define the deterministic function
\[
 E_R(u)=\frac{W_R}{u\sqrt{C_R}}\,
                         m_c(u/\sqrt{C_R}),\qquad u>0.
 \tag{MR13}
\]
Combining the upper bound in (MR11) with (MR12) yields, for every finite \(S\), every real \(R\ge1\), and every \(u>0\),
\[
 \boxed{\quad
 r_{S,R}^2\delta_{S,R}
    \ge\frac3{u^2}[\,r_{S,R}-E_R(u)\,]_+ .
 \quad}
 \tag{MR14}
\]
Indeed \(A=r-M/u\ge r-E_R(u)\), while (MR10) gives \(A\ge0\). This proves (MR14) with its positive part.

This is the physical-response bridge. Its right side involves the magnetization of the actual critical Ising model, with full positive Gaussian source mass and unchanged original variance. It has no allocation posterior, radial pinning law, modified current measure, or source resampling.

## 4. The exact random-domain event and the ordered full-source limit

Fix \(0<\eta<1\) and \(u>0\) with \(E_R(u)<\eta\). On \(r_{S_n,R}\ge\eta\), (MR14) and \(r^2\le1\) imply
\[
 \delta_{S_n,R}\ge\frac{3(\eta-E_R(u))}{u^2}.
\]
Therefore, on the exact current law from (MR2),
\[
 \boxed{\quad
 \mathbf P^\varnothing\!\left[
   \delta_{S_n,R}\ge\frac{3(\eta-E_R(u))}{u^2}\right]
 \ge 1-\frac{d_{n,R}}{1-\eta}
 \ge 1-\frac{KR}{(1-\eta)n}.
 \quad}
 \tag{MR15}
\]
This is a positive event whenever the displayed response separation is available. The event is not established at a scale-independent Binder threshold merely by writing it.

The pointwise lower Wick-remainder comparison in (MR4), (MR14), and convexity of \(x\mapsto[x-E_R(u)]_+\) give
\[
 \delta_R
 \ge \mathbf E^\varnothing(r_{S_n,R}^2\delta_{S_n,R})
 \ge \frac3{u^2}[\,1-d_{n,R}-E_R(u)\,]_+.
 \tag{MR16}
\]
For **fixed** \(R\) and **fixed** \(u\), take integers \(n\to\infty\) with \(n\ge8R\). Since \(d_{n,R}\to0\),
\[
 \boxed{\quad
 \delta_R\ge\frac3{u^2}[\,1-E_R(u)\,]_+,
 \qquad R\ge1,\quad u>0.
 \quad}
 \tag{MR17}
\]
No limiting law of \(S_n\), no positive-field change to its current, and no interchange of a field limit with the critical volume limit are needed. The latter has already been taken in the definition of \(m_c\) at each fixed positive \(h\). After proving (MR17) for every \(R,u\), it is legitimate to choose \(u\) as a function of \(R\).

## 5. Unconditional diverging improvement over a vanishing scale

Set
\[
 q_R=\frac{C_R}{W_R^2}.
 \quad\text{Then}\quad
 0<q_R\le \frac K R\longrightarrow0,
 \qquad
 \frac{W_R}{C_R}\longrightarrow0
 \tag{MR18}
\]
by (MR5).

### Theorem 5.1. Uniform improvement for every variance-retaining finite domain

For each fixed \(0<\eta<1\),
\[
 \boxed{\quad
 \lim_{\substack{R\to\infty\\R\ {\rm real}}}
 \inf_{\substack{S\subset\mathbb Z^3\ {\rm finite}\\r_{S,R}\ge\eta}}
        \frac{\delta_{S,R}}{q_R}=+\infty.
 \quad}
 \tag{MR19}
\]
The classes in this infimum are nonempty: for each fixed \(R\), finite free boxes exhaust the full free state, and the fixed \(\ell^1\) Gaussian source gives \(C_{S,R}\to C_R\).

In particular, for each \(A>0\) and \(0<\eta<1\), there exists a finite real \(R_{A,\eta}\) such that for every real \(R\ge R_{A,\eta}\) and integer \(n\ge8R\),
\[
 \mathbf P^\varnothing(\delta_{S_n,R}\ge A q_R)
       \ge 1-\frac{KR}{(1-\eta)n}.
\]
Thus every integer-valued choice \(n(R)\ge8R\) with \(n(R)/R\to\infty\) satisfies
\[
 \boxed{\quad
 \frac{\delta_{S_{n(R)},R}}{q_R}
       \xrightarrow[\ R\to\infty\ ]{\mathbf P^\varnothing}+\infty,
 \qquad
 \frac{\delta_R}{q_R}\longrightarrow+\infty.
 \quad}
 \tag{MR20}
\]

**Proof.** Fix \(\varepsilon>0\), and choose
\[
 u_R=\varepsilon\frac{W_R}{\sqrt{C_R}}
       =\frac{\varepsilon}{\sqrt{q_R}},\qquad
 h_R=\frac{u_R}{\sqrt{C_R}}
       =\varepsilon\frac{W_R}{C_R}\longrightarrow0.
\]
Then
\[
 E_R(u_R)=\frac{m_c(h_R)}{\varepsilon}\longrightarrow0.
 \tag{MR21}
\]
Although \(u_R\to\infty\), the physical field \(h_R\to0\). The all-amplitude identity (MR10), rather than a truncated Taylor expansion, is what permits this simultaneous behavior.

For sufficiently large \(R\), depending only on \(\varepsilon,\eta\), one has \(m_c(h_R)/\varepsilon\le\eta/2\). Applying (MR14) on every finite \(S\) with \(r\ge\eta\) gives
\[
 \frac{\delta_{S,R}}{q_R}
 \ge \frac{3}{\varepsilon^2r^2}
             \left(r-\frac{m_c(h_R)}{\varepsilon}\right)
 \ge \frac{3\eta}{2\varepsilon^2}.
 \tag{MR22}
\]
Given \(A>0\), first choose \(\varepsilon>0\) so that the last constant exceeds \(A\), and only then choose \(R\) large enough. This proves the uniform, all-real-scale assertion (MR19). No choice of \(S\) enters the threshold \(R_{A,\eta}\). Combining it with the probability estimate in (MR4) proves the first part of (MR20).

For the full source, (MR17) at \(u_R\) gives
\[
 \frac{\delta_R}{q_R}\ge
 \frac3{\varepsilon^2}
       \left[1-\frac{m_c(h_R)}{\varepsilon}\right]_+.
\]
For every fixed \(\varepsilon>0\), its lower limit is at least \(3/\varepsilon^2\). Letting \(\varepsilon\downarrow0\) proves the second assertion. This last order of limits is: the fixed-\(R,u\) limit \(n\to\infty\) used to obtain (MR17), then \(R\to\infty\) at fixed \(\varepsilon\), then \(\varepsilon\downarrow0\). \(\square\)

The improvement in (MR20) is relative to \(q_R\), which tends to zero. It does **not** prove \(\liminf_R\delta_R>0\), nor a fixed positive conditional Binder event. For example, the purely logical possibility of quantities of order \(\sqrt{q_R}\) shows that divergence after division by \(q_R\) does not imply a positive limit inferior; this is not an asserted asymptotic or counterexample for the Ising model.

There is a useful difference from transferring a vanishing lower bound by an additive error estimate. The event in (MR20) needs only \(d_{n,R}\to0\), equivalently the sufficient choice \(n/R\to\infty\). It does not require \(d_{n,R}=o(q_R)\). The reason is deterministic: (MR22) holds on **every** domain retaining a fixed fraction of variance, so the current loss appears only in the probability of failing that condition.

## 6. A precise sufficient condition for a fixed Binder floor

Here is the additional physical estimate that would close this route. Suppose there are fixed \(u_0\ge2\), \(0\le\theta<\eta<1\), and \(R_0<\infty\) such that
\[
 E_R(u_0)
 =\frac{W_R\,m_c(u_0/\sqrt{C_R})}{u_0\sqrt{C_R}}
 \le\theta
 \quad\text{for every real }R\ge R_0.
\]
Then (MR15) and (MR17) prove
\[
 \mathbf P^\varnothing\!\left(
 \delta_{S_n,R}\ge\frac{3(\eta-\theta)}{u_0^2}\right)
 \ge1-\frac{KR}{(1-\eta)n},
 \qquad
 \delta_R\ge\frac{3(1-\theta)}{u_0^2}.
 \tag{MR23}
\]
For instance \(\theta=1/4,\eta=1/2\) would give a conditional threshold \(3/(4u_0^2)\), with failure probability at most \(2KR/n\), and a full-source lower bound \(9/(4u_0^2)\). These are implications, not established bounds for the model.

One sufficient quantitative equation-of-state hypothesis is the following: for some \(0\le\alpha<1\) and \(K_0<\infty\), every fixed \(u\ge1\) admits \(R_0(u)<\infty\) such that
\[
 \frac{W_R}{\sqrt{C_R}}m_c(u/\sqrt{C_R})
          \le K_0u^\alpha
 \quad\text{for every real }R\ge R_0(u).
 \tag{MR24}
\]
The quantifier may be weakened to eventual validity at the one fixed \(u_0\) selected below. Choosing \(u_0\ge2\) with \(K_0u_0^{\alpha-1}\le1/4\) gives (MR23). As one more concrete but still unproved sufficient pair of inputs, for \(0<\alpha<1\),
\[
 m_c(h)\le K_1 h^\alpha\quad(0<h\le h_0),
 \qquad
 \sup_{R\ge R_0}W_R C_R^{-(1+\alpha)/2}<\infty
 \tag{MR25}
\]
implies (MR24) at every fixed \(u\). No magnetic exponent or variance exponent is assumed or obtained in the unconditional theorem.

Qualitative continuity alone says that \(m_c(u_0/\sqrt{C_R})\to0\). It does not control that quantity relative to \(u_0\sqrt{C_R}/W_R\), which also tends to zero. In contrast, the choice \(u_R=\varepsilon W_R/\sqrt{C_R}\) makes this relative response exactly \(m_c(\varepsilon W_R/C_R)/\varepsilon\), and continuity then suffices. This identifies the unproved upgrade without exchanging limits.

## 7. Claims, gaps, and provenance

The proved addition is (MR14), its same-domain event and fixed-\(R\) limit (MR15)–(MR17), and the unconditional relative improvement (MR19)–(MR20). The finite Lee–Yang machinery is supplied with a proof for the exact real Gaussian coefficients, with its classical and peer provenance explicit.

No theorem here bounds the native boundary quantity \(\Phi_n\) below by a multiple of its retained bubble, either in mean or with fixed positive probability. The sufficient payments SD33–SD34 are unchanged. Neither the six-domain variance retention nor critical magnetic continuity proves the unproved fixed-amplitude condition (MR23). There is no resulting proof of a non-Gaussian continuum limit, full uniqueness of scaling limits, a conformal exponent, or Möbius covariance.

Sources and exact read scopes are recorded in [the development note](../msg/batch15-spatial-development-note.md), [the local and primary-source record](../input/batch15-spatial-source-record.json), and [the immutable peer intake](../input/batch15-spatial-peer-intake.json).

1. **Retained actual-domain source:** [SD, complete B13 manuscript](../work/batch13-spatial-current-domain.md), with [complete review](../msg/batch13-spatial-current-domain-review.md). The domain originates in H. Duminil-Copin and C. Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Section 2.
2. **Retained pointwise Binder comparison:** [SF, final B14 manuscript](../work/batch14-spatial-field-transport.md), with [complete review](../msg/batch14-spatial-field-transport-review.md) and [scope amendment](../msg/batch14-spatial-scope-amendment.md). Its Wick-remainder theorem retains the separately reviewed predecessor attribution in SF Section 6; B15 imports only the pointwise consequence (MR4).
3. **Critical magnetization continuity:** M. Aizenman, H. Duminil-Copin and V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [author PDF dated 20 February 2014](https://www.unige.ch/~duminil/publi/Ising3d.pdf), Theorem 1.2 and the nearest-neighbor application in Corollaries 1.4–1.5, together with the field limit stated in its introduction. The theorem is credited external input; its full paper proof is not claimed re-audited here.
4. **Finite Lee–Yang and magnetic-response context:** Noam Borgnia, Jui-Hui Chung and Jacob Shapiro, *Comparing the Lee–Yang gap with the mass gap in the sub-critical planar Ising model*, [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1), Sections 2–3. Its finite Hadamard product and comparison to critical homogeneous magnetization are credited antecedents. The present all-amplitude Binder remainder, arbitrary weighted critical source, uniform retained-domain conclusion, and exact SD law are different objects from its small-field first-zero comparison. No planar gap theorem, mixing theorem, or critical equation-of-state estimate is imported.
5. **Already existing peer zero algebra:** Ising 3.3.7 [RM at fixed commit 96ba7624f113684ccb593facf70e3261f019304d](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-matching.md), and its complete paired review, archived exactly in the B15 peer intake. Its normalized zero participation, Gaussian-factor caveat, positive real source weights, and different radial-pinning endpoint are credited. Its altered pinned laws and endpoint theorem are not transferred to \(S_n\).

