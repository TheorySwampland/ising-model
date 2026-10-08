# A nested grid record preserves the field and its amplitude

Research date: 2026-10-08 UTC. Unit **Ising 3.3.8**. This is an unconditional comparison inside the prescribed infinite-volume critical free nearest-neighbor Ising state. It proves a quantitative elimination of finite cell interiors, including arbitrary signed Schwartz probes, every fixed mixed moment, the reference variance, and composition through an arbitrarily long nested grid hierarchy. It does not prove convergence when the physical observation scale changes.

The two scales must remain distinct. **L** is the physical observation scale in lattice units: the mesh in the original problem is `a=1/L`. **r** is the spacing of a deterministic grid of observed spins inside that same lattice state. The proved error is controlled by `chi_r/chi_floor(L)`. In particular, removing the cell interiors at any `r <= L^(2/3-delta)`, with fixed `0<delta<2/3`, changes covariance, normalized mixed moments, and relative normalization by `O(L^(-2delta))`. The field error in mean square has that same order. These are actual model estimates. The unknown dependence of the grid record on **L** retains the physical scale drift.

## 1. Source and scope

All peer files in this note were read from the frozen remote-main snapshot

`27f594bc58edea146ca5e5fe31786d3809807ef5`.

The repository rule and this unit's `ENTRY.md`, `input/problem.md`, and `input/README.md` were read in full before the investigation. No other unit is modified. No priority claim is made for the conditional projection or martingale argument.

The primary finite-model input is Ding--Song--Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3), including the graph/field convention before Theorem 1.1 and the distinction from field monotonicity in Remark 1.4. For any finite ferromagnetic pair-Ising graph `C` and every, possibly signed, external field `h`, it gives

\[
0\le \operatorname{Cov}_{C,h}(\sigma_x,\sigma_y)
\le \langle\sigma_x\sigma_y\rangle_{C,0}^{\mathrm f}.
\tag{1.1}
\]

The first inequality is finite-volume FKG. The second is DSS, not a substitution of a signed direction into GHS. The corollary statement, boundary interpretation, and its deduction from Theorem 1.1 were directly inspected. The full induction proof of Theorem 1.1 is a cited theorem rather than a new proof here. By zero-field domain monotonicity,

\[
\langle\sigma_x\sigma_y\rangle_{C,0}^{\mathrm f}
\le G(x-y),\qquad
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f}.
\tag{1.2}
\]

Here `C` is an induced finite subgraph of the original cubic lattice with the original coupling and temperature. The arbitrary boundary condition after conditioning appears as the signed field in (1.1). There is no replacement by a doubled-temperature or independently rescaled Ising model.

The native susceptibility input is

\[
\chi_n=\sum_{|z|_\infty\le n}G(z),\qquad
c n^{4/3}\le\chi_n\le Cn^2,
\qquad \chi_n/n^{4/3}\longrightarrow\infty.
\tag{1.3}
\]

These concern the covariance of the infinite critical state, not a finite-volume susceptibility. The complete proofs in the following peer files were read and reconstructed, including their exact infinite-state and critical quantifiers:

| Peer path below `research/` | Git blob | Adoption |
| --- | --- | --- |
| `critical-3d-ising-conformal-limit/work/susceptibility-bound.md` | `4e52753101323f8d104c95965d2e9829aebdff97` | MMS shell comparison, fixed-factor comparison, `chi_n >= c n^(4/3)`, and smooth-reference variance comparison |
| `critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md` | `291f4e8547cb2201c2b0be9a8de993ea032d4d8b` | Strict all-scale limit in (1.3), with no asserted rate |
| `critical-3d-ising-conformal-limit/work/compactness-route.md` | `37ad8e9640d4dd480bc642306a370d74bfb3f504` | Equations (1)--(5): repeated-site pairing, signed-test moment bound, and lattice-aligned positive covariance envelope; later symmetry claims are not used here |

Their primary inputs were checked at [Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.3, equation (1.6), and footnote 1](https://arxiv.org/html/2404.05700v2), and [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4). Both apply to the prescribed three-dimensional critical nearest-neighbor free state. The latter theorem explicitly includes `beta=beta_c`; its four-dimensional Gaussian main theorem is not used.

The following complete peer texts were read to locate the increment and avoid confusing this record with an existing boundary or score construction:

| Peer path below `research/` | Git blob | Relevance |
| --- | --- | --- |
| `critical-3d-ising-conformal-limit/work/fk-boundary-prediction.md` | `19f635a35a268a61b60cbf36b5a00fb3a66fc5e6` | Prediction from the exterior of one macroscopic region; its marked FK mass criterion is not supplied by the present result |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/boundary-normalized-variance-capture.md` | `c3269cdcf5c00d8a180ff1f4699b0decccf02a3d` | Capture by internal colored fragments from a small plus-boundary/source ratio; that missing ratio is not proved here |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-structure.md` | `a9fee930b54c4e04a7f174619f420dda6561327b` | Exact single-site score and its nonvanishing amplified contact response; the present record conditions entire growing cells |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md` | `6502f046c222f34dda3718408c8605705b318bc5` | Conditional projection need not pass to a declared continuum boundary without an additional no-loss estimate |
| `critical-3d-ising-conformal-limit/work/normalization-cycle-obstruction.md` | `d70fdfc05f046a195f5a0c245888df666015df76` | Positive spectrum, the unsimplified reflected lower bound, GKS, binary spins, and pairing bounds still permit scale recurrence in other lattice laws |

The initial positive-spectrum/curvature route was stopped after this last overlap check. No repeated counterexample or new convergence assertion is extracted from it. The increment below is the explicit growing grid, a conditional subgaussian bound for its full discarded field, and exact composition of its amplitude correction.

## 2. The deterministic grid and its conditional product structure

For an integer `r>=2`, define

\[
\Sigma_r=\{x\in\mathbb Z^3:\text{at least one }x_i\in r\mathbb Z\},
\qquad
\mathcal F_r=\sigma(\sigma_x:x\in\Sigma_r),
\qquad P_r U=\mathbb E[U\mid\mathcal F_r].
\tag{2.1}
\]

Set `Sigma_1=Z^3` and `P_1=I`. The complement consists of the finite connected cells

\[
C_{r,z}=rz+\{1,\ldots,r-1\}^3,\qquad z\in\mathbb Z^3.
\tag{2.2}
\]

Conditional on `F_r`, the spin configurations in distinct cells are independent. The conditional law in a cell is the original finite Ising model on its internal edges, with external field

\[
h_x(\sigma_{\Sigma_r})
=\beta_c\sum_{\substack{y\sim x\\y\in\Sigma_r}}\sigma_y.
\tag{2.3}
\]

This factorization follows directly from the finite-range DLR equation. For a finite collection of cells, take its union as the DLR region. Its boundary lies in `Sigma_r`, and there are no edges between two of its cells. Its conditional density is a product depending only on `sigma_Sigma_r`. Conditional expectation once more onto `F_r` gives the same product. This proves all finite-dimensional conditional product statements in the infinite critical state; no limiting conditional-independence theorem is invoked.

For an absolutely summable real coefficient family `w`, let

\[
M(w)=\sum_xw_x\sigma_x,\qquad R_r(w)=M(w)-P_rM(w).
\tag{2.4}
\]

The sum defining `M(w)` converges uniformly over spin configurations. The predictor is the explicit linear functional of conditional spin means

\[
P_rM(w)=\sum_{x\in\Sigma_r}w_x\sigma_x
+\sum_z\sum_{x\in C_{r,z}}w_x
\langle\sigma_x\rangle_{C_{r,z},h(\sigma_{\Sigma_r})}.
\tag{2.5}
\]

The conditional spin means are nonlinear functions of the boundary spins. No assertion is made that the marginal on `Sigma_r` is a nearest-neighbor pair model, or that (2.5) is an ordinary convolution.

## 3. A uniform conditional subgaussian estimate

Define the deterministic quadratic majorant

\[
\mathcal A_r(w)=
\sum_z\sum_{x,y\in C_{r,z}}
|w_xw_y|\langle\sigma_x\sigma_y\rangle_{C_{r,z},0}^{\mathrm f}.
\tag{3.1}
\]

Since each cell has sup-norm diameter at most `r-2`, (1.2), followed by `2|w_xw_y|<=w_x^2+w_y^2`, gives

\[
\mathcal A_r(w)
\le\chi_r\sum_{x\notin\Sigma_r}w_x^2
\le\chi_r\|w\|_{\ell^2}^2.
\tag{3.2}
\]

The slightly weaker subscript `r` covers every `r>=2` without a special convention at zero. Put `A_1=0`.

**Conditional concentration theorem.** Almost surely, for every real `t`,

\[
\boxed{
\mathbb E[e^{tR_r(w)}\mid\mathcal F_r]
\le\exp\{t^2\mathcal A_r(w)/2\}.
}
\tag{3.3}
\]

The statement is uniform over every revealed grid configuration. In particular,

\[
\mathbb E[R_r(w)\mid\mathcal F_r]=0,
\quad
\mathbb E[R_r(w)^2\mid\mathcal F_r]\le\mathcal A_r(w),
\quad
\mathbb E[|R_r(w)|^p\mid\mathcal F_r]
\le c_p\mathcal A_r(w)^{p/2}
\tag{3.4}
\]

for every finite `p>=1`, with constants depending only on `p`. The `p=2` bound has constant one.

**Proof.** First take finite support. Conditional product structure reduces the logarithmic moment generating function to a sum over finitely many cells. Tilting its cell by `t sum_x w_x sigma_x` replaces the field in (2.3) by `h+tw`. At every real `t`, this remains within the arbitrary-signed-field scope of DSS. Its second logarithmic derivative is therefore bounded by

\[
\sum_{x,y\in C}w_xw_y\operatorname{Cov}_{C,h+tw}(\sigma_x,\sigma_y)
\le\sum_{x,y\in C}|w_xw_y|
\langle\sigma_x\sigma_y\rangle_{C,0}^{\mathrm f}.
\tag{3.5}
\]

The first inequality uses the nonnegative entries of the conditional covariance before applying DSS. It is not an entrywise-to-Loewner inference. Centering by the conditional mean makes the logarithmic generating function and its first derivative zero at zero. Integrating its second derivative twice proves (3.3), for positive and negative `t` alike. Equivalently the integral remainder is `t^2 integral_0^1 (1-u) K''(ut) du`.

Chernoff's bound gives the conditional tail `P(|R|>v|F_r)<=2 exp[-v^2/(2 A_r)]`; integrating the tail proves the last inequality in (3.4). When `A_r=0`, the variance statement first gives `R=0`. For general `w in ell^1`, truncate the coefficients. Both the spin sum and its conditional mean converge uniformly, and the majorants converge by absolute summability. Apply the inequality on a countable dense set of `t`, then use continuity. This proves the displayed almost-sure assertion for every `t`. The same proof extends by `L^2` completion wherever the spin sum itself is defined and the covariance norm is finite. Only absolutely summable sampled Schwartz coefficients are needed below. Square summability alone is not claimed sufficient to define an arbitrary critical spin sum. ∎

For two real coefficient families `w,v`, the exact residual covariance is

\[
\mathbb E[R_r(w)R_r(v)]
=\mathbb E\operatorname{Cov}(M(w),M(v)\mid\mathcal F_r).
\tag{3.6}
\]

Its kernel vanishes if either site lies on the grid or the two sites lie in different cells. DSS and the Schur bound give

\[
\big|\mathbb E[R_r(w)R_r(v)]\big|
\le\chi_r\|w1_{\Sigma_r^c}\|_2\|v1_{\Sigma_r^c}\|_2.
\tag{3.7}
\]

## 4. The native bound for every real observation scale

Fix a nonnegative compact smooth `psi` with `psi>=1` on a unit cube, as in the established variance normalization. For every real `L>=2`, write

\[
M_L(f)=\sum_x\sigma_x f(x/L),\qquad
\Gamma_L^2=\mathbb E M_L(\psi)^2,\qquad
X_L(f)=\Gamma_L^{-1}M_L(f).
\tag{4.1}
\]

Thus `Gamma_L` in this note is the standard deviation of the smooth reference; it is not the side-`L` sharp-box normalizer used in some peers. The adopted comparison is

\[
c_\psi L^3\chi_{\lfloor L\rfloor}
\le\Gamma_L^2
\le C_\psi L^3\chi_{\lfloor L\rfloor}.
\tag{4.2}
\]

It holds for all large real `L`. Its proof counts overlapping lattice cubes and uses fixed-factor susceptibility comparison, so no integer-only or regular-variation assumption is hidden in it.

For `s>3`, put

\[
p_s(f)=\sup_{u\in\mathbb R^3}(1+|u|)^s|f(u)|,
\qquad
e_{L,r}=\frac{\chi_r}{\chi_{\lfloor L\rfloor}}.
\tag{4.3}
\]

The elementary sampled-square estimate `sum_x |f(x/L)|^2 <= C_s L^3 p_s(f)^2`, (3.2), and (4.2) imply

\[
A_{L,r}(f):=\mathcal A_r(\Gamma_L^{-1}f(\cdot/L))
\le C_{s,\psi} e_{L,r}p_s(f)^2.
\tag{4.4}
\]

Define the predicted and discarded fields at the same observation scale by

\[
X_{L,r}^{\mathrm{pred}}(f)=P_rX_L(f),\qquad
E_{L,r}(f)=X_L(f)-X_{L,r}^{\mathrm{pred}}(f).
\tag{4.5}
\]

Consequently, without any exponent or limit hypothesis,

\[
\boxed{
\|E_{L,r}(f)\|_p
\le C_{p,s,\psi}\sqrt{e_{L,r}}\,p_s(f).
}
\tag{4.6}
\]

The bound is also valid conditionally, with deterministic right side, by (3.4). Every real signed Schwartz test is covered.

By (1.3),

\[
e_{L,r}\le C\frac{r^2}{L^{4/3}}.
\tag{4.7}
\]

Hence for every fixed `0<delta<2/3`, every integer choice `2<=r(L)<=L^(2/3-delta)` gives `e_{L,r(L)}=O(L^(-2delta))`. The strict bound in (1.3) also yields

\[
\sup_{2\le r\le C_0L^{2/3}}e_{L,r}\longrightarrow0
\tag{4.8}
\]

for every fixed finite `C_0`. There is no claimed rate at this last boundary. Floors in `r(L)=max(2,floor(L^(2/3-delta)))`, or divisibility-compatible choices `r(L)=2^floor((2/3-delta)log_2 L)`, leave these bounds valid for the full real sequence `L->infinity`.

For `r(L)->infinity`, the grid has lattice density `1-(1-1/r)^3`, which tends to zero. On any fixed macroscopic bounded region the fraction of observed sites is `O(1/r+1/L)`. At the same time `r/L->0`, so this is a grid of increasingly dense macroscopic walls. It is not the exterior of a fixed macroscopic domain and does not establish reconstruction from one continuum boundary.

## 5. The whole discarded field is small in a concrete Hilbert norm

Take `rho(u)=(1+|u|^2)^(-2)` and `s>3/2`. For a tempered distribution `T` for which the expression is finite, define

\[
\|T\|_{\mathcal H^{-s}}:=\|\rho T\|_{H^{-s}(\mathbb R^3)}.
\tag{5.1}
\]

The sampled fields in (4.5) belong to this space at every fixed `L`: their coefficients are bounded and `sum_x rho(x/L)<infinity`, so multiplication by `rho` gives a finite signed measure. The map from this weighted Hilbert space to strong `S'` is continuous. Indeed, multiplication of a Schwartz test by `rho^(-1)=(1+|u|^2)^2` preserves Schwartz space; its `H^s` norm is bounded uniformly on every bounded subset of Schwartz space.

The row covariance bound (3.7) also applies to complex coefficients by taking their absolute values. For every Fourier frequency `k`,

\[
\mathbb E\big|\widehat{\rho E_{L,r}}(k)\big|^2
\le\Gamma_L^{-2}\chi_r\sum_x\rho(x/L)^2
\le C_\psi e_{L,r}.
\tag{5.2}
\]

Integrating against `(1+|k|^2)^(-s)` gives

\[
\boxed{
\mathbb E\|E_{L,r}\|_{\mathcal H^{-s}}^2
\le C_{s,\psi}e_{L,r}.
}
\tag{5.3}
\]

The integral is finite precisely in the stated range `s>3/2`. Tonelli is legitimate because the integrand is nonnegative. Thus every regime with `e_{L,r(L)}->0` gives convergence of the discarded random distribution to zero in probability in strong `S'`. The original field and its prediction have exactly the same subsequential field laws. This conclusion uses a quantitative norm estimate, not only a countable collection of scalar comparisons.

The original field also has a uniform second moment in this weighted Hilbert norm. Indeed, for each frequency the absolute coefficient envelope is `rho`, whose decay has finite `p_q` for any `3<q<=4`. Apply the established normalized positive covariance-envelope estimate first with compact smooth cutoffs of `rho`, then remove the cutoff by absolute summability at fixed `L`. It bounds `E|X_L(rho exp(-ik dot u))|^2` uniformly in `k,L`; integrating the same Fourier weight gives `sup_L E||X_L||_{Hcal^(-s)}^2<infinity`. Conditional Jensen gives this bound for every predicted field as well. This justifies the scalar-normalization perturbation in Section 8 in the same concrete norm.

## 6. Every fixed mixed moment has the squared-error rate

The adopted Ising pairing and positive-envelope bound give, for every fixed finite `p`,

\[
\|X_L(f)\|_p\le C_{p,s,\psi}p_s(f)
\tag{6.1}
\]

uniformly in `L`. Conditional Jensen gives the same estimate for `P_rX_L(f)`.

**Mixed moment theorem.** For `e=e_{L,r}<=1`, all `n>=1`, and real Schwartz `f_1,...,f_n`,

\[
\boxed{
\left|\mathbb E\prod_{i=1}^nX_L(f_i)
-\mathbb E\prod_{i=1}^nP_rX_L(f_i)\right|
\le C_{n,s,\psi}e\prod_{i=1}^n p_s(f_i).
}
\tag{6.2}
\]

For `n=1` the difference is exactly zero. For `n=2` the difference is the residual covariance (3.6). More generally, write `U_i=P_rX_L(f_i)` and `R_i=E_{L,r}(f_i)`. Expand `prod_i(U_i+R_i)`. Every term with exactly one residual has expectation zero, since all `U_i` are `F_r` measurable and `E[R_i|F_r]=0`. For a subset `S` of residual indices with `m=|S|>=2`, conditional Holder and (3.4)--(4.4) give

\[
\left|\mathbb E\left[\prod_{i\in S}R_i\mid\mathcal F_r\right]\right|
\le C_m e^{m/2}\prod_{i\in S}p_s(f_i).
\tag{6.3}
\]

Unconditional Holder and (6.1) control the product of the remaining predictors. Since `e^(m/2)<=e`, the finite subset expansion proves (6.2). No independent residual assumption, coefficientwise cumulant comparison, or moment-generating-function coefficient inequality is used.

There is also an exact real-source pressure bound. For every real `t`, conditional Jensen and (3.3) give

\[
\boxed{
0\le\log\mathbb E e^{tX_L(f)}
-\log\mathbb E e^{tP_rX_L(f)}
\le\tfrac12t^2A_{L,r}(f).
}
\tag{6.4}
\]

This extends to any real linear combination of finitely many probes by replacing `f` by that combination. For each fixed `L`, all exponential moments exist because the sampled spin sum is bounded. Their uniform real-source bounds also follow from (6.1) and the original Ising envelope bound. Equation (6.4) is not used to infer a sign for each higher cumulant.

For a finite vector `Z=(X_L(f_1),...,X_L(f_m))`, its conditional mean is `P_rZ`, and

\[
\mathbb E W_2^2\big(\operatorname{Law}(Z\mid\mathcal F_r),
\delta_{P_rZ}\big)
=\sum_i\mathbb E|Z_i-P_rZ_i|^2
\le C e\sum_i p_s(f_i)^2.
\tag{6.5}
\]

This supplies conditional concentration for every fixed bounded Lipschitz function of the vector as well. It does not identify its random conditional center with a function of a declared limiting grid coordinate system; the no-loss issue in the cited conditional-projection note remains relevant to such a further passage.

## 7. Exact nested composition without a loss per scale

If `r` divides `s`, then `Sigma_s subset Sigma_r`, hence

\[
\mathcal F_s\subset\mathcal F_r,
\qquad P_sP_r=P_s=P_rP_s.
\tag{7.1}
\]

These are exact projections on the original probability space. For any square-integrable real `M`,

\[
M-P_sM=(M-P_rM)+(P_rM-P_sM),
\tag{7.2}
\]

and the two terms on the right are orthogonal. For the lattice sums here this yields

\[
\|P_rM(w)-P_sM(w)\|_2^2
=\|R_s(w)\|_2^2-\|R_r(w)\|_2^2
\le\mathcal A_s(w).
\tag{7.3}
\]

For clarity, `A_s-A_r` is not asserted to be the right side or necessarily the sharp increment bound. The **actual** residual variances are ordered by (7.3); the deterministic majorants are just bounds.

For `1=r_0|r_1|...|r_J`, set

\[
I_j(w)=P_{r_{j-1}}M(w)-P_{r_j}M(w).
\]

The `I_j` are mutually orthogonal. Indeed, if `j<k`, then `I_k` is `F_{r_j}` measurable and `E[I_j|F_{r_j}]=0`. Therefore

\[
\boxed{
\sum_{j=1}^J\|I_j(w)\|_2^2
=\|M(w)-P_{r_J}M(w)\|_2^2
\le\mathcal A_{r_J}(w).
}
\tag{7.4}
\]

The complete variance cost is charged once, at the largest cell size. No factor `J` or `log r_J` appears.

An increment also inherits a conditional concentration bound at its coarser level. For `r|s`, conditional Jensen and (3.3) give

\[
\mathbb E[e^{t(P_rM-P_sM)}\mid\mathcal F_s]
\le\mathbb E[e^{t(M-P_sM)}\mid\mathcal F_s]
\le e^{t^2\mathcal A_s(w)/2}.
\tag{7.5}
\]

This uses `P_r(M-P_sM)=P_rM-P_sM`. It does not require independence between successive increments.

There is uniform control of the entire field hierarchy. Regard the fixed-`L` field `X_L` as a random element of the weighted Hilbert space in Section 5. In reverse order,

\[
N_k=P_{r_{J-k}}X_L-P_{r_J}X_L,
\qquad 0\le k\le J,
\]

is a Hilbert-valued martingale with terminal value `N_J=X_L-P_{r_J}X_L`. Its conditional expectations commute with evaluation and with multiplication by the deterministic weight; this follows from Bochner conditional expectation, since the weighted norm is bounded at fixed `L`. Doob's `L^2` inequality gives `E max_k ||N_k||^2 <=4 E||N_J||^2`. By the squared triangle inequality,

\[
\boxed{
\mathbb E\max_{0\le j\le J}
\|X_L-P_{r_j}X_L\|_{\mathcal H^{-s}}^2
\le10\,\mathbb E\|X_L-P_{r_J}X_L\|_{\mathcal H^{-s}}^2
\le C_{s,\psi}e_{L,r_J}.
}
\tag{7.6}
\]

The harmless factor ten is `2+2*4`. Thus `J` may grow with `L`, and the same one-scale error bound controls every level simultaneously. The tower relation and its rate are a genuine cross-scale composition in the **record spacing**.

## 8. Covariance and reference amplitude

Define the predicted covariance and reference variance by

\[
Q_{L,r}^{\mathrm{pred}}(f,g)=
\mathbb E[P_rX_L(f)P_rX_L(g)],
\qquad
\Gamma_{L,r}'{}^2=\mathbb E[(P_rM_L(\psi))^2].
\tag{8.1}
\]

All these variables are centered because the original state has spin-flip symmetry. Orthogonal projection gives the exact identity

\[
Q_L(f,g)-Q_{L,r}^{\mathrm{pred}}(f,g)
=\mathbb E[E_{L,r}(f)E_{L,r}(g)].
\tag{8.2}
\]

Consequently `Q_L-Q_pred` is a positive semidefinite bilinear form, now for a justified Hilbert-space reason. By (3.7)--(4.4), its value at `f,g` has absolute value at most `C e p_s(f)p_s(g)`.

Put

\[
d_{L,r}=\mathbb E E_{L,r}(\psi)^2.
\]

Then

\[
\boxed{
\Gamma_{L,r}'{}^2=\Gamma_L^2(1-d_{L,r}),
\qquad 0\le d_{L,r}\le\min\{1,C_\psi e_{L,r}\}.
}
\tag{8.3}
\]

For `C_psi e<=1/2`, the predicted reference is nonzero and

\[
\left|\log\frac{\Gamma_{L,r}'}{\Gamma_L}\right|
=-\tfrac12\log(1-d_{L,r})\le d_{L,r}
\le C_\psi e_{L,r}.
\tag{8.4}
\]

Thus the relative correction to the standard deviation, or its inverse normalizer, is `O(e)`, rather than `O(sqrt(e))`.

For an exact hierarchy, write `V_j=||P_{r_j}M_L(psi)||_2^2`. Equations (7.3)--(7.4) imply

\[
V_{j-1}-V_j=\|I_j(\psi(\cdot/L))\|_2^2\ge0,
\]

and hence, whenever `V_J>0`, the following equality holds; its final upper bound additionally assumes `C_psi e_{L,r_J}<=1/2`:

\[
\sum_{j=1}^J\left|\log\frac{\sqrt{V_j}}{\sqrt{V_{j-1}}}\right|
=\log\frac{\Gamma_L}{\Gamma_{L,r_J}'}
\le C_\psi e_{L,r_J}.
\tag{8.5}
\]

This is the amplitude counterpart of the one-budget martingale identity. It concerns repeated conditioning of the same reference spin sum.

Normalize the predicted field by its own reference:

\[
\widehat X_{L,r}^{\mathrm{pred}}(f)
=\Gamma_{L,r}'{}^{-1}P_rM_L(f)
=(1-d_{L,r})^{-1/2}P_rX_L(f).
\tag{8.6}
\]

For `C_psi e<=1/2`, equations (4.6), (6.1), and (8.4) give its `L^p` distance from `X_L(f)` bounded by `C sqrt(e) p_s(f)`. Its fixed mixed moment distance is `O(e)`, by (6.2) and the scalar factor in (8.6). Equation (5.3) and the same scalar correction give field-law transfer in strong `S'`. In particular the original and predicted variance-normalized families have full law convergence simultaneously, with identical limits and identical limits for all fixed mixed moments.

## 9. The correction to physical scale drift is an exact coboundary

Choose any deterministic integer spacing `r(L)` for every sufficiently large real `L`, subject only to `e_{L,r(L)}->0`. Let

\[
\Gamma_L'=\Gamma_{L,r(L)}',\qquad
d_L=d_{L,r(L)},\qquad
u_L=\tfrac12\log(1-d_L).
\tag{9.1}
\]

For all large `L`,

\[
\log\Gamma_L'=\log\Gamma_L+u_L,
\qquad u_L\longrightarrow0,
\qquad |u_L|\le C_\psi e_{L,r(L)}.
\tag{9.2}
\]

For every fixed physical dilation `b>1`, one has **exactly**

\[
\boxed{
\log\frac{\Gamma_{bL}'}{\Gamma_L'}
-\log\frac{\Gamma_{bL}}{\Gamma_L}
=u_{bL}-u_L.
}
\tag{9.3}
\]

No divisibility relation between `r(L)` and `r(bL)` is needed for this identity. Along `L_j=b^j L_0`, the cumulative difference is

\[
\sum_{j=0}^{n-1}
\left[
\log\frac{\Gamma_{L_{j+1}}'}{\Gamma_{L_j}'}
-\log\frac{\Gamma_{L_{j+1}}}{\Gamma_{L_j}}
\right]
=u_{L_n}-u_{L_0}.
\tag{9.4}
\]

The correction telescopes to its two endpoints. The condition `u_L->0` is enough; absolute summability of the one-step corrections is not a prerequisite for this conclusion. The power regime in (4.7) does additionally give absolute summability, since `|u_{bL}-u_L|<=C L^(-2delta)`, but that is stronger than required for amplitude equivalence.

For any fixed real `kappa` and any `gamma in (0,infinity)`,

\[
\boxed{
\Gamma_L/L^\kappa\longrightarrow\gamma
\quad\Longleftrightarrow\quad
\Gamma_L'/L^\kappa\longrightarrow\gamma.
}
\tag{9.5}
\]

The same exponent and the same limiting amplitude occur. Regular variation and its ratio limits are equivalent for the two positive normalizers as well, by (9.2). These equivalences follow because `Gamma_L'/Gamma_L->1`, not because either side has been proved to converge.

The physical residual remains

\[
\log(\Gamma_{bL}/\Gamma_L)-\kappa\log b.
\]

Equation (9.3) transfers it to a concrete grid record up to a proved small coboundary. It gives no sign, cancellation estimate, or Cauchy property for that residual itself. After cell elimination, the marginal law of the revealed grid and its nonlinear conditional predictor still carry the original critical correlations. The tower identity compares `P_rM_L` and `P_sM_L` for a fixed `L`; it cannot replace `M_L` by `M_{bL}` inside that identity.

## 10. Relation to the original target and next missing estimate

This pass supplies a true critical-lattice approximation with a prescribed growing cell size, a uniform conditional exponential bound, all signed mixed moments, and an amplitude correction that composes exactly. It goes beyond an assumption that a proposed scale error is summable: the discarded-interior error and its rate have been proved from finite-range DLR, the DSS arbitrary-field inequality, and native susceptibility bounds.

The result does not determine a scaling dimension, prove physical scale-ratio convergence, select a tangent field, remove a slowly varying amplitude from the original normalizer, or establish a nonzero fourth defect. No additional rotation or special-conformal identity is derived. Any original pure-power/non-Gaussian/conformal limit proved for the predicted normalized family with its reference amplitude would transfer to the original family, and conversely, since the comparison preserves both the field law and its normalization. An independent limit theorem for the grid record remains necessary.

The next useful estimate must compare the marginal grid laws and the conditional predictor when **L changes**, at grid spacings already inside the proved approximation range. Repeated cell elimination alone cannot supply it: (7.4) exhausts its genuinely small variance budget while leaving a predictor with essentially the full original variance. A proposed next step should state which new constraint on that remaining record forces the physical covariance ratio or its higher-moment shape to become Cauchy.

## 11. Verification record

The proof uses no numerical experiment as an input. Source scope, conditional factorization, signed tilts, all mixed-moment cancellations, and the two-scale distinction are displayed explicitly. Root independently reconstructed the argument, including the susceptibility lower bound and its strict refinement, conditional concentration, all mixed-moment cancellations, the weighted Hilbert estimate, the tower decomposition, and the endpoint coboundary; no mathematical defect was found in that review.

As a separate finite calibration, root's `check/check_projection.py`, with output `check/projection-result.json`, used exact integer high-temperature weights and rational arithmetic on a free `3 x 2 x 2` cubic Ising graph with `tanh(K)=1/3`. All 21 projection/tower assertions and all 36,864 signed-field conditional-covariance comparisons passed. These checks support the finite identities and inequalities only. The graph is not at the three-dimensional critical point, and the check does not establish the infinite-volume susceptibility rate or any scaling-limit assertion; those conclusions use the displayed analytic proof and its audited sources.
