# A full-sequence auxiliary white-noise limit from the exact DLR score

Research batch 7, 2026-10-06. The original spin-field problem remains open. This note proves a different full-sequence limit for a specified local observable of the **actual critical nearest-neighbor Ising state**, and identifies the first-order contact response which survives its asymptotic independence from the spin field.

The [score structure proof](dlr-score-structure.md) supplies the strictly positive covariance constant used below. The [even-local theorem](even-and-all-local-projection.md) supplies the quantitative self-averaging input. A separate [Stein proof and source audit](review-dlr-score-stein-and-sources.md) derives the same limit directly from the discrete integration-by-parts identity. No spin scaling limit, power law, mixing rate for the Gibbs measure, or Gaussianity premise is assumed.

## 1. Statement and normalization

Work in the prescribed infinite-volume critical free state on \(\mathbb Z^3\), with all six nearest-neighbor couplings equal to \(\beta_c\). Set

\[
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\qquad
D_x=\sigma_x-m_x,\qquad v_x=1-m_x^2,
\]
\[
\kappa=\mathbb E v_0>0,\qquad
K_D(z)=\mathbb E[D_0D_z],\qquad
s_D=\sum_{|z|_1\le1}K_D(z)>0.
\tag{1}
\]

The covariance vanishes for \(|z|_1>1\). The last strict inequality is proved by the finite conditional-chaos argument in the score structure note, rather than inferred from nonnegativity of a spectral density.

Let \(\psi\) be the fixed reference probe of this unit, write

\[
V_N=\mathbb E\left(\sum_x\psi(x/N)\sigma_x\right)^2,
\qquad b_N=V_N^{-1/2},\qquad
X_N(g)=b_N\sum_xg(x/N)\sigma_x,
\]
\[
W_N(f)=N^{-3/2}\sum_xf(x/N)D_x,
\qquad \epsilon_N=b_NN^{3/2}.
\tag{2}
\]

All scale parameters \(N\ge1\) are real. The already audited positive-plateau estimate gives

\[
V_N\ge c_\psi N^3\chi_{\lfloor N/4\rfloor},
\qquad \epsilon_N\le C_\psi\chi_{\lfloor N/4\rfloor}^{-1/2}\longrightarrow0.
\tag{3}
\]

**Theorem.** Along the full real sequence \(N\to\infty\), \(W_N\) converges in law in strong \(\mathcal S'(\mathbb R^3)\) to real white noise \(W\) with covariance

\[
\mathbb E[W(f)W(h)]=s_D\int_{\mathbb R^3} f(u)h(u)\,du.
\tag{4}
\]

Every mixed Schwartz moment converges. Moreover, for any subsequence along which \(X_N\) converges to a field \(U\),

\[
(W_N,X_N)\ \Longrightarrow\ (W,U),\qquad W\ \hbox{independent of }U,
\tag{5}
\]

in the product of the strong distribution spaces, with all mixed Schwartz moments. The limit \(U\) is whatever spin tangent that subsequence produces; (5) proves neither its uniqueness nor its Gaussianity or non-Gaussianity.

There is a quantitative finite-moment version. For fixed real Schwartz functions \(f_1,\ldots,f_m,g\), let \(\mathcal W_m(f_1,\ldots,f_m)\) be the Gaussian Wick moment from (4), equal to zero for odd \(m\). Then

\[
\left|\mathbb E\left[e^{iX_N(g)}\prod_{a=1}^m W_N(f_a)\right]
-\mathcal W_m(f_1,\ldots,f_m)\,\mathbb E e^{iX_N(g)}\right|
\le C_{m,\boldsymbol f,g,\psi}\big(N^{-1}+\epsilon_N\big).
\tag{6}
\]

The constants concern fixed moment order and fixed tests. The first-order contact identity in Section 6 remains nonzero after division by \(\epsilon_N\); leading independence must not erase it.

## 2. Conditional centering and a uniform exponential bound

The single-site DLR specification gives

\[
\mathbb E[D_x\mid\sigma_y:y\ne x]=0.
\tag{7}
\]

Given the opposite parity sublattice, spins in either parity class are independent, with means \(m_x\). For every finite real coefficient family \(a\), the elementary centered range-two exponential inequality therefore gives

\[
\mathbb E\left[\exp\!\left(t\sum_{x\in\mathcal E}a_xD_x\right)
\middle|\sigma_{\mathcal O}\right]
\le \exp\!\left(\frac{t^2}{2}\sum_{x\in\mathcal E}a_x^2\right).
\tag{8}
\]

One proof of that one-spin inequality differentiates its log moment generating function twice: the variance of a variable supported on an interval of length two is at most one under every exponential tilt. Its value and first derivative at zero are zero. Thus no external concentration theorem is needed here.

Cauchy--Schwarz applied to the two parity sums, followed by (8) at \(2t\), yields

\[
\boxed{\quad
\mathbb E\exp\!\left(t\sum_xa_xD_x\right)
\le \exp\!\left(t^2\sum_xa_x^2\right).
\quad}
\tag{9}
\]

For an infinite parity class, the asserted conditional product law is interpreted on each finite selected set: its conditional distribution depends only on opposite-parity spins, so finite-set DLR followed by conditioning proves (8). There is no uniqueness assumption for a conditional infinite system.

For each fixed \(N\), Schwartz coefficients are absolutely summable. Truncation and the boundedness of \(D_x\) extend (9) to them. In particular,

\[
\mathbb E e^{tW_N(f)}\le
\exp\!\left(t^2 N^{-3}\sum_x f(x/N)^2\right)
\le \exp(C_f t^2),
\tag{10}
\]

uniformly in real \(N\ge1\). All fixed moments of every finite collection of score smears are uniformly integrable. The existing linear-spin exponential bound and Cauchy--Schwarz give the same conclusion for joint score and spin smears.

## 3. The pair contraction self-averages

Put \(\mathcal V=\{0,\pm e_1,\pm e_2,\pm e_3\}\), and define the random pair contraction

\[
B_N(f,h)=N^{-3}\sum_x\sum_{v\in\mathcal V}
f(x/N)h((x+v)/N)D_xD_{x+v}.
\tag{11}
\]

For every \(v\), \(P_x^v=D_xD_{x+v}\) is a fixed bounded **even** local observable. The proved even-window estimate and the native infrared bound imply

\[
|\operatorname{Cov}(P_0^v,P_z^w)|
\le C G(z)^2\le C(1+|z|)^{-2},
\tag{12}
\]

after enlarging the constant on the finitely many overlapping windows. The same assertion holds for \(v_x\). For a real Schwartz function \(F\), the weighted lattice sum used in the even-local proof gives

\[
\operatorname{Var}\!\left(N^{-3}\sum_x F(x/N)
(P_x^v-\mathbb EP_0^v)\right)\le C_F N^{-2}.
\tag{13}
\]

For clarity, the kernel double sum is \(O_F(N^4)\). At displacements at most \(N\), bound the inner weighted sum by \(C_FN^3\) and sum \((1+|z|)^{-2}\), obtaining \(C_FN^4\). Beyond \(N\), the kernel is at most \(N^{-2}\), and the product of the two lattice \(\ell^1\) norms is \(O_F(N^6)\). Multiplication by \(N^{-6}\) proves (13).

A first-order Taylor estimate in the fixed shift \(v/N\), an ordinary Schwartz Riemann sum, and (13) now show

\[
\boxed{\quad
\|B_N(f,h)-s_D\!\int fh\|_{L^2}\le C_{f,h}N^{-1}.
\quad}
\tag{14}
\]

Also \(|B_N(f,h)|\le C_{f,h}\) deterministically, since \(|D_x|\le2\) and shifted lattice \(\ell^2\) norms are bounded after division by \(N^3\). Hence any fixed product of such contractions can be replaced by its deterministic limit with \(L^1\) error \(O(N^{-1})\), even when multiplied by \(e^{iX_N(g)}\). No factorization of remote spin variables is being assumed.

## 4. Labeled-component proof of the mixed-moment estimate

Expand the left mixed moment in (6) over labeled positions \(x_1,\ldots,x_m\). On the **labels**, put an edge between distinct labels \(a,b\) whenever \(|x_a-x_b|_1\le1\). Coincident positions are adjacent; a repeated score at one site is not an isolated insertion.

Suppose there are \(i\) singleton components and \(q\) nonsingleton components. Let

\[
r=m-i-2q=\sum_{\text{nonsingleton components }C}(|C|-2)\ge0.
\tag{15}
\]

The sites of the singleton labels are distinct and pairwise nonadjacent. No other score in the product depends on any spin at those sites. Condition on their complement. Their spins are conditionally independent, and the exact one-spin identity is

\[
\mathbb E[(\sigma_x-m_x)e^{iu\sigma_x}\mid\text{complement}]
=i(1-m_x^2)\sin u.
\tag{16}
\]

With \(u=b_Ng(x/N)\), each singleton therefore supplies a factor of absolute value at most \(b_N|g(x/N)|\). All remaining scores have absolute value at most two. This simultaneously conditions all singleton sites; no sequential conditioning introduces new dependence among them.

At fixed \(m\), a connected component has one freely chosen anchor and finitely many relative placements in a ball of radius \(m\). The weighted anchor sum is \(O(N^3)\). Consequently all configurations with this component pattern have total absolute contribution at most

\[
C_{m,\boldsymbol f,g}\,
N^{-3m/2}N^{3(q+i)}b_N^i
=C_{m,\boldsymbol f,g}\,\epsilon_N^i N^{-3r/2}.
\tag{17}
\]

This count applies directly to Schwartz weights. For each component choose one label to retain a decaying factor \((1+|x|/N)^{-s}\), with \(s>3\); all other factors and the fixed shifts are bounded by finitely many Schwartz seminorms. The anchor sum is then \(O(N^3)\), uniformly in real \(N\ge1\). Absolute summability justifies the expansion without a support-dependent limiting exchange.

Since \(\epsilon_N\to0\), all configurations having a singleton or a component of size at least three contribute at most

\[
C_{m,\boldsymbol f,g}\big(\epsilon_N+N^{-3/2}\big).
\tag{18}
\]

For odd \(m\), these are every configuration, proving (6). For \(m=2k\), the remaining configurations consist of exactly \(k\) two-label components. Their component matching is unique. For a fixed perfect matching \(\pi\), dropping the exclusion of additional adjacency between different pairs replaces their sum by

\[
\mathbb E\left[e^{iX_N(g)}
\prod_{\{a,b\}\in\pi} B_N(f_a,f_b)\right].
\tag{19}
\]

The extra configurations in (19) have at most \(k-1\) connected components: each specified pair is already adjacent, and an extra adjacency merges two of them. Their absolute contribution is \(O(N^{-3})\), by the same anchor count. Thus neither an independent-pair assumption nor an uncontrolled Wick approximation enters (19).

Finally apply (14) to each fixed matching, sum the \((2k-1)!!\) matchings, and combine (18). This proves (6), including its dependence on the actual spin normalizer only through \(\epsilon_N\).

## 5. Entire sources, distribution-space convergence, and independence

First take \(g=0\). Formula (6) gives exactly the Gaussian mixed moments (4). Alternatively, for a single real \(f\), the entire functions \(\mathbb E e^{zW_N(f)}\) are uniformly bounded on every complex disk by (10). Their Taylor coefficients converge to those of \(\exp(s_Dz^2\int f^2/2)\). Cauchy's estimate on a larger disk bounds the Taylor tail uniformly, proving local uniform convergence of these entire functions. Linear combinations of tests give the multivariate assertion.

The variance bound from (9), with a common Schwartz seminorm bounding \(N^{-3}\sum f(x/N)^2\), makes the characteristic functionals equicontinuous at zero. Their pointwise Gaussian limit is continuous. The already audited strong-dual Schwartz-space Lévy theorem therefore yields convergence in law in **strong** \(\mathcal S'\), not just convergence of finitely many coordinates. No integer-scale subsequence was used in the estimates.

For independence, fix real \(f,g\). Apply the same entire-function argument in \(z\) to

\[
H_N(z;g)=\mathbb E e^{zW_N(f)+iX_N(g)}
-\exp\!\left(\frac{s_Dz^2}{2}\int f^2\right)
\mathbb E e^{iX_N(g)}.
\tag{20}
\]

Its Taylor coefficients at zero tend to zero by (6), and (10) bounds it on every complex disk. Hence \(H_N\to0\) locally uniformly in \(z\). Replacing \(f,g\) by arbitrary real linear combinations proves the factorization of every finite joint characteristic function. The spin-family tightness already proved in this unit and score tightness give product tightness; every joint limit has these factorized characteristic functionals. Cylinder evaluations determine the Borel law in the audited strong-space framework. This proves (5).

The uniform joint exponential bounds imply uniform integrability of every mixed Schwartz monomial, so all its moments pass to the independent limit. They also imply factorization on compact sets of **complex** finite source parameters along the full sequence, even if the spin marginal has no limit: otherwise choose a violating subsequence, extract a spin tangent by tightness, apply (5) and uniform exponential integrability, and obtain a contradiction. Compact uniformity follows from the same entire bounds. No existence of a single spin tangent law for the whole family is inferred from this argument.

## 6. The contact response persists one order below independence

Define the contact-normalized insertion

\[
J_N(f)=\frac{W_N(f)}{\kappa\epsilon_N}
=\frac1{\kappa b_NN^3}\sum_x f(x/N)D_x.
\tag{21}
\]

For a fixed finite list of real Schwartz probes \(g_1,\ldots,g_r\) and \(h\in C_b^2(\mathbb R^r)\), the exact single-site finite difference gives

\[
\boxed{\quad
\mathbb E[J_N(f)h(\boldsymbol X_N)]
=\sum_{j=1}^r\left(\int fg_j\right)
\mathbb E[\partial_jh(\boldsymbol X_N)]
+O\!\left(N^{-1}\|\nabla h\|_\infty
+b_N\|\nabla^2 h\|_\infty\right).
\quad}
\tag{22}
\]

Constants depend on the fixed tests, \(r\), and the state. To verify (22), write

\[
\mathbb E[D_x F]=\mathbb E[v_x\partial_xF],
\qquad
\partial_xF=\frac{F(\sigma_x=+1)-F(\sigma_x=-1)}2.
\tag{23}
\]

Taylor expansion gives \(\partial_xh(\boldsymbol X_N)
=b_N\sum_jg_j(x/N)\partial_jh(\boldsymbol X_N)
+O(b_N^2\sum_{j,k}|g_jg_k|(x/N)\|\nabla^2h\|_\infty)\), pointwise for either actual value of \(\sigma_x\). Insert this into (23), sum as in (21), and use the analogue of (13) for the centered even observable \(v_x-\kappa\), with weights \(fg_j\). Its weighted average has \(L^2\) norm \(O(N^{-1})\), so it may be replaced by its mean against a bounded derivative of \(h\). The Taylor remainder is \(O(b_N)\) after the displayed normalization. This proves the claimed limit order and error.

In particular,

\[
\epsilon_N^{-1}\mathbb E[W_N(f)e^{iX_N(g)}]
=i\kappa\left(\int fg\right)\mathbb E e^{iX_N(g)}
+O(N^{-1}+b_N).
\tag{24}
\]

On the other hand, (14) and the finite covariance range imply, for nonzero \(f\),

\[
\operatorname{Var}J_N(f)
\sim \frac{s_D\int f^2}{\kappa^2\epsilon_N^2}
\longrightarrow\infty.
\tag{25}
\]

Consequently (22) is a **weak insertion identity**. It does not identify \(J_N(f)\) with \(X_N(f)\), or with a bounded-variance representative of a limiting spin field. The local score disappears at spin normalization, produces independent white noise at volume normalization, and has a divergent variance at contact normalization. These three statements concern different prescribed factors of the same exact observable and are mutually consistent.

The score structure note gives an explicit fixed-local pair \(\sigma_x,m_x\) with the same spin projection but a nonvanishing difference when tested against an amplified score. Thus even the previously proved all-local replacement theorem cannot be passed through (21). Formula (24) records the first-order information that a mere weak independent limit would discard.

## 7. Relation to the original priorities

The theorem establishes an actual auxiliary full-sequence limit and a quantitative decoupling statement. It does not change the normalization of the requested magnetization field. In particular:

* \(s_D\) is a finite-range score covariance constant, not the unknown amplitude of the long-range spin covariance.
* The scale \(\epsilon_N\) in the contact response still contains the unknown \(b_N\). No differential equation for \(b_N\) has been closed.
* Every possible spin tangent can occur in (5) as far as this proof is concerned. Its independence from a separately constructed Gaussian noise does not make it Gaussian or select it uniquely.
* The local Gaussian noise supplies no persistent fourth-cumulant witness for the spin field and no higher Möbius covariance.

The exact-model obstruction is now sharper: a DLR route must estimate a **renormalized conditional score or a corresponding response at the order \(\epsilon_N\)**, rather than infer a spin equation from the leading local projection or the leading independent white-noise limit. The companion score proof preserves the resulting scalar drift identity. The subsequent [Gaussian-smoothing theorem](dlr-score-smoothed-projection.md) controls the conditional projection globally in weighted \(L^2\), even for smoothing radii \(\varepsilon_N\downarrow0\) with \(N\varepsilon_N\to\infty\). Its density denominators are accounted for. What remains missing is convergence and identification of the moving unsmoothed score or contact-dilation response, which would select the spin law and its normalization.
