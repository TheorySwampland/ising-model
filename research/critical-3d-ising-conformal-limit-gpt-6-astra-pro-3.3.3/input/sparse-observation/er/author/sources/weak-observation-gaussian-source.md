# The weak-observation coefficient for the original Gaussian source

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Developer: research coordinator. This manuscript connects the finite-window noisy-allocation coefficient to the prescribed homogeneous critical model. The query contributor completed a full nonparticipant review with verdict **PASS**. No pure-power correlation hypothesis is adopted for the target model.

## 1. Actual source and exact coefficient

Use the prescribed critical free Ising state on the full cubic lattice. Its two-point function
\[
G(x)=E(\sigma_0\sigma_x)
\]
is nonnegative, even and positive definite, with \(G(0)=1\). The positivity is the inherited ferromagnetic correlation inequality; translation invariance, evenness and positive definiteness also follow directly from the actual free critical state and its covariance. No quantitative decay assumption is used in Sections 1–3.

For each fixed real \(R\ge1\), use the full summable source
\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
X_R=\sum_xw_R(x)\sigma_x,\qquad
C_R=EX_R^2.
\]
Multiplication of every source weight by one positive constant leaves the normalized quantities below unchanged. Thus this is the original Gaussian profile with a convenient unnormalized amplitude, not a change of physical source.

Write
\[
W_R=\sum_xw_R(x),\qquad
\lambda_R=\sum_xG(x)w_R(x),\qquad
F_R(i)=E(X_R\sigma_i)=(G*w_R)(i).
\tag{WS1}
\]
The relevant one-coordinate allocation coefficient is
\[
s_i=\frac{F_R(i)^2}{C_R}.
\]
Let the finite observation set be the lattice ball \(I_R=\{i:|i|\le R\}\), with cardinality \(N_R\). On that set put \(c_{ij}=G(i-j)^2\), including \(c_{ii}=1\), and
\[
B_I=\max_{i\in I_R}\sum_{j\in I_R}c_{ij},\qquad
\mathcal B(r)=\sum_{|z|\le r}G(z)^2.
\tag{WS2}
\]
The window bubble is finite. It is not the possibly infinite whole-lattice bubble.

The weak-channel coefficient in the binary and Gaussian observation experiments is
\[
A(u)=\sum_{i\in I_R}u_i^2s_i^2,
\qquad
\|\operatorname{diag}(u)c\operatorname{diag}(u)\|_{\rm op}\le1.
\tag{WS3}
\]
Those experiments keep the original source and its physical deficit. The spatial bounds proved here do not require their unproved even-mode estimate.

## 2. Gaussian convolution bounds without an exponent hypothesis

The following pointwise comparison is exact:
\[
\boxed{\quad
w_R(i)\lambda_R\le F_R(i)\le\lambda_R.
\quad}
\tag{WS4}
\]
For the lower bound, evenness and nonnegativity give
\[
\begin{aligned}
F_R(i)
&=w_R(i)\sum_yG(y)w_R(y)e^{i\cdot y/R^2}\\
&=w_R(i)\sum_yG(y)w_R(y)\cosh(i\cdot y/R^2)
\ge w_R(i)\lambda_R.
\end{aligned}
\]
Absolute convergence follows from \(0\le G\le1\) and Gaussian decay at every fixed \(i,R\).

For the upper bound, first note that the sampled Gaussian \(w_R\) is positive definite on the lattice: it is the characteristic function, evaluated at lattice sites, of a centered Gaussian vector with covariance \(R^{-2}I\). Since \(w_R\) is summable, its torus Fourier transform \(\widehat w_R\) is continuous and nonnegative. The actual covariance \(G\) has a finite positive spectral measure \(\gamma\) on the torus, with total mass \(G(0)=1\). Absolute convergence permits
\[
F_R(i)=\int e^{ik\cdot i}\widehat w_R(k)\,\gamma(dk).
\]
Therefore \(|F_R(i)|\le\int\widehat w_R\,d\gamma=F_R(0)=\lambda_R\). This is a covariance positivity argument; it does not assume radial monotonicity of \(G\).

Summing (WS4) against \(w_R(i)\) yields
\[
\boxed{\quad
\lambda_R W_{R/\sqrt2}\le C_R\le\lambda_R W_R.
\quad}
\tag{WS5}
\]
Here \(w_R(i)^2=w_{R/\sqrt2}(i)\). In particular the variance is comparable to \(R^3\lambda_R\) with numerical constants for every \(R\ge1\), using the elementary lattice Gaussian sums \(W_R\asymp R^3\).

On the observation ball, \(w_R(i)^2\ge e^{-1}\). Hence
\[
\boxed{\quad
\frac{e^{-1}\lambda_R}{W_R}
\le s_i\le
\frac{\lambda_R}{W_{R/\sqrt2}},
\qquad i\in I_R.
\quad}
\tag{WS6}
\]
The constants are uniform in \(R\) and do not depend on an assumed scaling exponent.

## 3. Bubble-normalized information and the separate missing estimates

The uniform choice \(u_i^2=1/B_I\) is admissible: \(c\) is a nonnegative symmetric covariance matrix, so its operator norm is at most its maximum row sum. Also
\[
B_I\le\mathcal B(2R).
\]
Thus the exact coefficient \(A_{\rm unif}\) satisfies
\[
\boxed{\quad
A_{\rm unif}
=\frac{\sum_{i\in I_R}s_i^2}{B_I}
\ge
\frac{e^{-2}N_R\lambda_R^2}{W_R^2\mathcal B(2R)}
\ge c_*\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\quad}
\tag{WS7}
\]
The constant \(c_*>0\) is numerical; only elementary volume and Gaussian-sum bounds enter its last form.

For completeness, the source-adapted choice from the weak binary-channel development can be reconstructed directly here:
\[
u_i^2=\frac{s_i}{(cs)_i},\qquad
A_{\rm ad}=\sum_i\frac{s_i^3}{(cs)_i}.
\tag{WS8}
\]
All \(s_i\) in this actual Gaussian source are strictly positive, since the diagonal \(G(0)=1\) already gives \(F_R(i)>0\). The positive vector \(z_i=\sqrt{s_i(cs)_i}\) has eigenvalue one for \(\operatorname{diag}(u)c\operatorname{diag}(u)\). Conjugating by \(\operatorname{diag}(z)\) gives a stochastic matrix, so its spectral radius is one; positive semidefiniteness then gives the required operator norm. Since \(c_{ii}=1\), also \(u_i\le1\).

The source-adapted coefficient obeys
\[
A_{\rm ad}\ge
\frac{(\sum_i s_i^2)^2}{s^Tcs}
\ge A_{\rm unif}.
\tag{WS9}
\]
The first inequality is Cauchy–Schwarz applied to
\(\sum_i s_i^2=\sum_i[s_i^{3/2}/\sqrt{(cs)_i}]\sqrt{s_i(cs)_i}\);
the second is \(s^Tcs\le B_I\sum_i s_i^2\).
This is a feasible choice, with no optimality claim.

There is also a useful exact ceiling for every admissible diagonal choice:
\[
\boxed{A(u)\le1.}
\tag{WS10}
\]
Indeed the physical odd allocation variable is \(d=E(X_RX_R'/C_R\mid q)\), where \(X_R'\) is the independent original replica. Independence gives \(E(X_RX_R'/C_R)^2=1\), hence \(Ed^2\le1\). Its covariance with \(q_i\) is \(s_i\). For \(v_i=u_is_i\),
\[
\|v\|_2^4
=\left[E\left(d\sum_i u_iv_iq_i\right)\right]^2
\le Ed^2\,v^T\operatorname{diag}(u)c\operatorname{diag}(u)v
\le\|v\|_2^2.
\]
Since \(A=\|v\|_2^2\), this proves (WS10). No source-likelihood moment stronger than the original independent-replica second moment is used.

The already derived Gaussian observation interface is
\[
\delta_R\ge \frac{tA(u)}{1+t}-V_m(t),
\]
where \(V_m(t)\) is the common even posterior variance; the binary channel has the same displayed lower form on its permitted strengths. If a new estimate \(V_m(t)\le K_{\rm ev}t^2A(u)\) held uniformly for the chosen critical sources and windows over a fixed small interval, then a fixed sufficiently small \(t>0\) would give
\[
\delta_R\ge c(K_{\rm ev},t_0)\,
\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\tag{WS11}
\]
Equation (WS11) is a conditional consequence. The required uniform even estimate is not proved here or in the current noisy-channel manuscripts. Furthermore the ratio on its right has not been proved bounded away from zero for the actual critical two-point function. These are two separate missing estimates. The spatial calculation does not merge them.

## 4. A pure-power diagnostic, expressly conditional

This section describes the coefficient if a two-sided power envelope were known. It is not an input to (WS4)–(WS10) and is not a replacement for proving the original exponent or full-mesh limit.

Suppose, only for this calculation, that for some \(0<\alpha<3\) and fixed positive constants,
\[
c_0(1+|x|)^{-\alpha}\le G(x)\le C_0(1+|x|)^{-\alpha}.
\tag{WS12}
\]
Lattice shell sums give \(\lambda_R\asymp R^{3-\alpha}\). They also give
\[
\mathcal B(2R)\asymp
\begin{cases}
R^{3-2\alpha},&\alpha<3/2,\\
\log(2+R),&\alpha=3/2,\\
1,&\alpha>3/2.
\end{cases}
\]
The same orders hold uniformly for the row sums over \(I_R\). One way to see the uniform lower bound, including for a site near the boundary of \(I_R\), is to restrict the displacement to a fixed inward solid cone and radii below a fixed fraction of \(R\). This supplies a fixed fraction of each relevant lattice shell. Finitely many small radii are absorbed by the diagonal term. A detailed elementary argument is given below.

Together with (WS6), these estimates give the actual orders of both admissible coefficients:
\[
\boxed{\quad
A_{\rm ad}\asymp A_{\rm unif}\asymp
\begin{cases}
1,&\alpha<3/2,\\
1/\log(2+R),&\alpha=3/2,\\
R^{3-2\alpha},&\alpha>3/2.
\end{cases}
\quad}
\tag{WS13}
\]
For the adapted choice, use \(s_i\asymp\lambda_R/R^3\) uniformly and the row-sum comparison to get
\((cs)_i\asymp(\lambda_R/R^3)\mathcal B(2R)\). Inserting this into (WS8) proves both directions. A scalar rescaling of the original source cancels throughout.

Here is a lattice version of the row-sum argument that avoids a boundary regularity assumption. If \(|i|\le R/2\), all \(|z|\le R/2\) give \(i+z\in I_R\). If \(|i|>R/2\), let \(e=-i/|i|\). For a displacement \(z\) with \(z\cdot e\ge |z|/2\) and \(|z|\le R/2\),
\[
|i+z|^2\le |i|^2-|i||z|+|z|^2\le |i|^2\le R^2.
\]
Each dyadic annulus of sufficiently large radius contains at least a numerical multiple of its volume in this cone, uniformly in its orientation: for example an interior Euclidean ball of radius a fixed fraction of the annulus radius is contained in the cone/annulus intersection, and its lattice point count is uniformly comparable to its volume once that radius is large. Summing those annuli proves the stated power or logarithmic lower bound. The finitely many remaining radii use \(G(0)=1\).

Thus a proved even-mode estimate would be sufficient for a nonvanishing deficit under a regular power envelope with \(\alpha<3/2\). At the marginal exponent it would still leave the displayed logarithmic loss, and above it a power loss. In spin-scaling notation \(\alpha=2\Delta_\sigma\), the threshold is \(\Delta_\sigma=3/4\). None of these alternatives establishes which behavior occurs in the target model, its exact pure-power amplitude, or any required conformal covariance.

## 5. Provenance, limits and review status

The covariance properties of the prescribed homogeneous critical free state and its fixed summable-source construction are retained from the already reviewed unit inputs. All displayed Gaussian sums are at each fixed real \(R\); no truncation of the physical source is used to define \(\lambda_R,F_R,C_R\). The current/FK source completion and [allocation proof](../../../../allocation-variance/mp/author/sources/query-bridge.md) already justify this fixed summable source in the actual original experiment.

The coefficient and its two noise experiments are developed in [weak-allocation-observation.md](weak-allocation-observation.md) and [gaussian-allocation-observation.md](gaussian-allocation-observation.md). Their abstract source-adapted normalization and odd linear projection are not new contributions of this spatial note. The new content here is the exact Gaussian convolution comparison, its actual critical bubble coefficient, the explicit separation of the two missing estimates, and the carefully conditional marginal-power diagnostic. The common normalization is reconstructed to make the assumptions directly checkable.

The coordinator did not use a peer power hypothesis or a claimed scaling theorem. Sections 1–3 are elementary consequences of the actual covariance and source; Section 4 is an explicitly conditional calculation. The query contributor's [complete nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/weak-observation-gaussian-source-review.md) independently reconstructed WS1–WS13 at mathematical freeze SHA256 8735f08d0ca3db1a63c42fd83cdddb63c62efa6584f5a512af8aef0912fdeb90, including the Gaussian spectral multiplier, exact normalization, coefficient ceiling, boundary cone and the conditional power diagnostic. Verdict: **PASS**, with no mathematical revision. The reviewer's prior development of the abstract noisy-channel input is disclosed and is not counted as another independent review of that input. No numerical experiment was needed; the final edits only record review metadata.
