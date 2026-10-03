# A zero-field-covariance domain for overlap-field stability

Written 2026-10-03. This note proves an unconditional small-field estimate for the actual finite ferromagnetic Ising model, including graphs with arbitrarily many loops. The field domain is explicit in the unperturbed overlap covariance. It is smaller than the field cube required in [the microscopic channel criterion](even-channel-curvature-criterion.md); that gap is computed below, not assumed away.

## 1. Model and theorem

Take a finite zero-field Ising model with finite nonnegative pair couplings, free boundary, and independent matched replicas `sigma,sigma'`. On any selected vertex set `D` of size `n`, write

\[
 G_{ij}=\mathbb E[\sigma_i\sigma_j],\quad
 X_i=\sigma_i\sigma'_i,\quad
 C=G\circ G=\operatorname{Cov}(X),\quad B=\|C\|_{2\to2}.
\tag{1}
\]

The circle means entrywise product. The original graph may contain vertices outside `D`; all quantities use the actual marginal on `D`. Set

\[
 Z_X(z)=\mathbb E e^{z\cdot X},\qquad
 T(z)=|z|^{\mathsf T}C|z|.
\tag{2}
\]

Absolute values are coordinatewise. For real `h`, let `C_h` be the covariance after tilting the law of `X` by `exp(h dot X)`.

**Theorem.** For every real field with `T(h)<1`,

\[
\boxed{\quad
 C_h\preceq
 B\,\frac{1+2T(h)}{(1-T(h))^{5/2}}\,I_n.
\quad}
\tag{3}
\]

In particular,

\[
\boxed{T(h)\le\tfrac14\quad\Longrightarrow\quad C_h\preceq4B I_n.}
\tag{4}
\]

For complex fields there is the independent zero-free conclusion

\[
\boxed{T(z)<\tfrac34\quad\Longrightarrow\quad Z_X(z)\ne0.}
\tag{5}
\]

Neither statement assumes an exponent, a tree representation, posterior FKG, or convergence to a continuum field. Formula (3) is an operator bound, not an entrywise covariance comparison or a Loewner comparison with `C` itself.

## 2. The finite-spin input, including repeated labels

For every list of an even number of spin labels,

\[
 0\le \mathbb E\prod_{a=1}^{2k}\sigma_{i_a}
 \le \sum_{\text{pairings }\pi}\prod_{\{a,b\}\in\pi}G_{i_a i_b}.
\tag{6}
\]

This is the usual Ising upper Wick bound. Its finite-graph content can be seen directly from current switching. For a set `A` of distinct even cardinality, let `Z_A` be its source-current partition sum and fix `i in A`. Switching a pair of sources gives

\[
 \frac{Z_{\{i,j\}}Z_{A\setminus\{i,j\}}}{Z_A Z_\varnothing}
 =\mathbb P^{A,\varnothing}(i\leftrightarrow j).
\tag{7}
\]

Every component of the summed current meets `A` evenly. The component of `i` must therefore contain some other `j in A`. Summing (7) and iterating gives (6). Zero source partitions follow by continuity. Repeated labels cancel in the Ising product; on the Wick side, retain pairings that pair the cancelled duplicate labels with each other, using `G_ii=1`, and use nonnegativity for the remaining pairings. Odd lists vanish by spin reversal. Thus no distinct-point restriction is used in an exponential power series.

For reference, the upper Wick inequality is also the left inequality in Aizenman--Duminil-Copin, arXiv:1912.07973v4, equation (6.44), derived there from the finite switching lemma. Its four-dimensional main result is not used here: [primary source](https://arxiv.org/html/1912.07973v4#S6.SS3).

Let `g,g'` be independent centered Gaussian vectors of covariance `G`, and put `W_i=g_i g'_i`. Replica matching and (6) imply, coefficient by coefficient,

\[
 0\le \mathbb E X_{i_1}\cdots X_{i_m}
 =\left(\mathbb E\sigma_{i_1}\cdots\sigma_{i_m}\right)^2
 \le\mathbb E W_{i_1}\cdots W_{i_m}.
\tag{8}
\]

Odd `m` gives zero on both sides. This is positive-coefficient moment domination; it is not a stochastic coupling and does not compare arbitrary signed polynomial squares termwise.

## 3. The Gaussian majorant

For a nonnegative vector `a`, put `H=diag(a)` and

\[
 K=G^{1/2}HG^{1/2},\qquad
 \kappa=\|K\|,\qquad
 T=\operatorname{tr}K^2=a^{\mathsf T}Ca.
\tag{9}
\]

If `kappa<1`, a Gaussian integral gives

\[
 Z_W(a)=\mathbb E e^{g^{\mathsf T}Hg'}
 =\det(I-K^2)^{-1/2}.
\tag{10}
\]

One derivation changes variables to `(g+g')/sqrt(2)` and `(g-g')/sqrt(2)` and integrates the two resulting Gaussian quadratic forms. Finite Ising marginals have positive-definite `G`; alternatively singular covariances can be handled on their support or by a limit.

Under this Gaussian tilt, denote the same-replica covariance by `P` and the cross-replica covariance by `R`. Completing the square gives

\[
 P=G^{1/2}(I-K^2)^{-1}G^{1/2},\qquad
 R=G^{1/2}K(I-K^2)^{-1}G^{1/2}.
\tag{11}
\]

Both matrices are symmetric and PSD. With `d=diag(R)`, the raw second-moment matrix of `W` is

\[
 \mathbb E_a[WW^{\mathsf T}]=P\circ P+R\circ R+dd^{\mathsf T}.
\tag{12}
\]

The last term is essential: the Gaussian tilted product has nonzero mean. Formula (12) follows by Wick contraction of four jointly Gaussian variables; it does not confuse raw moments with covariances.

Write `c=(1-kappa^2)^{-1}`. Functional calculus gives

\[
 P\preceq cG,\quad R\preceq c\kappa G,\quad R\preceq cGHG.
\tag{13}
\]

If `0<=A<=B` in PSD order, then `A circ A<=B circ B`, since their difference is `(B-A) circ (B+A)` and the Schur product theorem applies. Therefore

\[
 P\circ P+R\circ R\preceq c^2(1+\kappa^2)C.
\tag{14}
\]

Taking diagonals in the last inequality of (13) gives `0<=d<=cCa` coordinatewise. Since `C` is PSD with operator norm `B`,

\[
 \|d\|_2^2\le c^2\|Ca\|_2^2\le c^2B\,a^{\mathsf T}Ca=c^2BT.
\tag{15}
\]

Consequently the operator norm of (12) is at most `c^2 B(1+kappa^2+T)`.

## 4. The real-field covariance bound

For a real test vector `v`, symmetry gives `Z_X(h)>=1`. Expanding the finite Ising numerator, taking the absolute values of its coefficients, and then applying (8) proves

\[
\begin{aligned}
 v^{\mathsf T}C_hv
 &\le\mathbb E_h[(v\cdot X)^2]\\
 &\le\mathbb E[(v\cdot X)^2 e^{h\cdot X}]\\
 &\le\mathbb E[(|v|\cdot W)^2e^{|h|\cdot W}].
\end{aligned}
\tag{16}
\]

The absolute values of `v` in the last line matter. No signed Wick quadratic-form domination is being asserted. The real numerator in the second line is nonnegative, so division by `Z_X(h)>=1` is legitimate even for mixed-sign fields.

Set `a=|h|`. Equations (10)--(15) give the finer bound

\[
 v^{\mathsf T}C_hv\le
 B\|v\|_2^2\,
 \frac{1+\kappa^2+T}{(1-\kappa^2)^2}\det(I-K^2)^{-1/2}.
\tag{17}
\]

When `T<1`, all squared eigenvalues of `K` are nonnegative and have sum `T`. Hence

\[
 \kappa^2\le T,\qquad
 \det(I-K^2)=\prod_j(1-\lambda_j(K)^2)\ge1-T.
\tag{18}
\]

Substituting (18) proves (3). Its scalar factor increases with `T`; at `T=1/4` it equals `16/(3 sqrt(3))<4`, proving (4). This proof did not need nonnegativity of the tilted covariance entries.

## 5. Zero-free complex fields

Absolute convergence and (8) give

\[
 |Z_X(z)-1|\le Z_W(|z|)-1
 \le(1-T(z))^{-1/2}-1\qquad(T(z)<1).
\tag{19}
\]

For `T(z)<3/4`, the right side is less than one, establishing (5). This is a sufficient zero-free region, not a description of all zeros. Real-field covariances follow from the normalized Ising law; the auxiliary Gaussian determinant only majorizes its moments. A pole of the determinant does not imply a pole or a zero of the finite Ising partition function.

## 6. Exact scale comparison with the non-Gaussianity criterion

Let `S=1^T C 1=Var(sum_D X_i)`. The uniform field cube

\[
 \|h\|_\infty\le \frac1{2\sqrt S}
\tag{20}
\]

satisfies `T(h)<=1/4`, and therefore has covariance supremum at most `4B`. A less sharp radius obtainable from `n,B` alone is `1/(2 sqrt(nB))`.

Under the Coulomb-scale hypotheses used in the earlier criterion, `n_N asymp N^3`, `B_N asymp N`, and `S_N asymp n_N B_N asymp N^4`. The proven radius (20) is then of order `N^{-2}`. The earlier sufficient shrinking-field cube has radius `(log N)/sqrt(B_N)`, of order `(log N)N^{-1/2}`. It is larger by order `N^{3/2} log N`.

Thus this theorem supplies actual covariance control on a nontrivial, geometry-independent domain, but it **does not** meet that sufficient criterion. At the proven radius, `R_N^2 B_N` is of order `N^{-3}`, rather than tending to infinity as required by the localized Gaussian-channel tail argument. No non-Gaussian critical tangent is excluded by this substitution.

The difference is structural: a coherent overlap field and the many independent microscopic Gaussian fields needed in the information argument have different budgets. The absolute-coefficient Gaussian majorant discards cancellations in the latter. Recovering that control, or replacing the criterion, remains necessary.

## 7. Checks and evidence limits

The exact checker `checks/check_overlap_determinant.py` verifies finite Ising overlap tables, repeated-label Wick bounds, rational Gaussian block inverses, Schur-order bounds, determinant inequalities, and covariance bounds under positive and mixed-sign rational hyperbolic field parameters. It never accepts an eigenvalue comparison using floating point. The field `h=atanh(u)` is rigorously bounded by `|u|/(1-u^2)` before a rational majorant is evaluated.

The statements for all sizes and all fields in the stated domain follow from Sections 2--5, not the finite tests. This is self-reviewed work with separate formula checks, not independent-agent or proof-assistant certification. No literature-wide novelty is claimed. The full fixed-model conformal-limit target remains unresolved.
