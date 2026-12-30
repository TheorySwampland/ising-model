# Complex-strip control of posterior cumulants on finite ferromagnetic graphs

Ising 3.3.5. Development manuscript 32, prepared on 2026-10-09 UTC for a separate complete nonauthor review. Authors: root and complex_strip_author. Root proposed the complex-strip, two-replica and finite-observation payment route; complex_strip_author checked its primary input, reconstructed the exact replica normalization and collision handling, and developed the statement and norm-continuity consequences below. Development numbering does not assign the next natural publication batch.

The original three-dimensional critical Ising non-Gaussian conformal scaling-limit problem remains **OPEN**. The theorem here applies to arbitrary finite ferromagnetic pair-Ising graphs, including graphs with cycles. Its constant depends on the number of source-relevant observations. It supplies no observation-count-independent estimate on the full critical lattice and no positive scaling amplitude.

## 1. Model, fixed normalization and statements

Let \(H=(\mathcal V,E)\) be a finite graph with finite couplings \(J_e\ge0\), and let \(\mu_0\) be its zero-field Ising law. Parallel edges may be combined; no graph-theoretic tree assumption is made. For a real or complex physical field \(z\), put
\[
 Z(z)=\sum_{\sigma\in\{\pm1\}^{\mathcal V}}
 \exp\left\{\sum_{\{x,y\}\in E}J_{xy}\sigma_x\sigma_y
                 +\sum_x z_x\sigma_x\right\}.
 \tag{CS1}
\]
At a real field \(h\), expectations and cumulants have the usual probability-law meaning. At complex \(z\) with \(Z(z)\ne0\), they mean the analytic moment and cumulant expressions. In particular, the complex covariance is \(\langle\sigma_x\sigma_i\rangle_z-\langle\sigma_x\rangle_z\langle\sigma_i\rangle_z\), with **no complex conjugation**.

Fix finite nonnegative coefficients \(w\), let \(X_w=\sum_xw_x\sigma_x\), and define
\[
 G_{xi}=E_0\sigma_x\sigma_i,\qquad
 F_i=E_0[X_w\sigma_i]=\sum_xw_xG_{xi},\qquad
 V_w=E_0X_w^2.
 \tag{CS2}
\]
Let \(q_i\ge0\) be finite observation rates, zero off a specified finite set \(I\). Observations retain the marginal of the original graph \(H\); no free law on \(I\) is substituted. Define
\[
 I_*=\{i\in I:q_i>0,\ F_i>0\},\qquad n=|I_*|,
\]
\[
 \mathcal T_q(h;a)=\sum_{i,j,k\in I}q_iq_jq_k
       \kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)^2,
 \qquad 0\le a\le w.
 \tag{CS3}
\]
All three indices are ordered physical occurrences. Repeated vertices, including the fully diagonal triple, are retained. This real-field tensor square has nonnegative summands. The deterministic coefficients \(a\) may depend on a chosen time parameter, but may not depend on the observed record.

When \(V_w>0\), use the original denominator throughout:
\[
 J=\frac{\mathcal T_q(0;w)}{6V_w},\qquad
 \mathcal Q_q(u;a)=\frac{E\,\mathcal T_q(h(u);a)}{6V_w}.
 \tag{CS4}
\]
Here \(Y_i(u)=\sqrt{uq_i}\sigma_i+Z_i\), with independent standard Gaussian \(Z_i\), independent of \(\sigma\sim\mu_0\), and its actual posterior field is
\[
 h_i(u)=\sqrt{uq_i}\,Y_i(u)
       =u q_i\sigma_i+\sqrt{uq_i}\,Z_i\quad(i\in I),
 \qquad h_i(u)=0\quad(i\notin I).
 \tag{CS5}
\]
The expectation in CS4 is under this same spin-plus-noise experiment. The diagonal likelihood correction \(-uq_i\sigma_i^2/2\) is constant in the spins, which verifies CS5 directly from Bayes' formula.

**Theorem A: arbitrary real fields and finite observation count.** Without any source-adaptation or covariance-operator hypothesis, for every real field \(h\) and every deterministic \(0\le a\le w\),
\[
 \boxed{\quad
 \mathcal T_q(h;a)\le\frac{441}{4}\,n^2\,
                         \mathcal T_q(0;w).
 \quad}
 \tag{CS6}
\]
The zero-count case has its literal zero interpretation. Consequently \(\mathcal Q_q(u;a)\le(441/4)n^2J\) for every finite \(u\ge0\) when \(V_w>0\).

**Theorem B: relative small-strength control in the actual experiment.** Assume in addition only the source-adaptation inequalities
\[
 q_iF_i\le w_i\quad(i\in I).
 \tag{CS7}
\]
For all finite \(u\ge0\), put \(\varepsilon_n(u)=(283/2)n^2\sqrt{u+u^2}\). Then
\[
 \boxed{\quad
 E\,\mathcal T_q(h(u);a)
 \le[1+\varepsilon_n(u)]^2\mathcal T_q(0;w).
 \quad}
 \tag{CS8}
\]
For the unchanged source \(a=w\), there is also the two-sided norm consequence
\[
 \boxed{\quad
 [1-\varepsilon_n(u)]_+^2 J
 \le\mathcal Q_q(u;w)
 \le[1+\varepsilon_n(u)]^2J .
 \quad}
 \tag{CS9}
\]
This formula assumes \(V_w>0\), but does not divide by \(J\). Here \([r]_+=\max\{r,0\}\). Neither theorem requires \(\|\sqrt{D_q}G_I\sqrt{D_q}\|_{\rm op}\le1\).

For any fixed integer \(N\), CS9 gives \(\mathcal Q_q(u;w)/J\to1\) as \(u\downarrow0\), uniformly over the entire adapted class with \(n\le N\) and \(J>0\). The graph, couplings, source and rates may vary along that limit, and \(J\) may tend to zero. The result is about the actual fourth-tensor budget. It is not a claim about a fixed limiting field, a universal scaling exponent or conformal covariance.

## 2. The primary real-field input

The sole external correlation theorem adopted here is Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), **Corollary 1.3**, in the finite-graph setup of its Section 1. It gives
\[
 \operatorname{Cov}_h(\sigma_x,\sigma_i)\le G_{xi}
 \quad\text{for every real field }h.
 \tag{CS10}
\]
Finite nonnegative pair couplings and arbitrary inhomogeneous real fields are within its stated hypotheses. The paper even permits infinite boundary fields, but this manuscript needs only finite real fields. The displayed reference is specifically v3, marked 28 March 2022; a different dynamically rendered date on the HTML title page is not used to relabel the version.

CS10 is an entrywise bound. No covariance-matrix order below the zero-field covariance is asserted. No derivative of this inequality, no monotonicity along a mixed-sign field ray, and no extension of a zero-field fourth-cumulant sign to mixed fields is used. The paper's Remarks 1.2 and 1.4 explicitly distinguish such field-ray monotonicity from the available comparison.

## 3. A zero-free strip and an exact positive replica numerator

Write \(z=r+ib\), with \(r,b\) real. If \(\|b\|_1\le1/2\), then
\[
 \frac{Z(z)}{Z(r)}=E_r e^{i b\cdot\sigma},\qquad
 \operatorname{Re}\frac{Z(z)}{Z(r)}
       \ge\cos(1/2)\ge1-\frac{(1/2)^2}{2}=\frac78.
 \tag{CS11}
\]
Indeed \(|b\cdot\sigma|\le1/2\), and \(\cos\) decreases on \([0,1/2]\). Thus \(Z(z)\ne0\) in this closed strip and
\(Z(r)^2/|Z(z)|^2\le64/49\). The real field \(r\) is arbitrary; the bound does not require its norm to be small.

Let \(W_z(\sigma)\) denote the unnormalized weight in CS1, and define the entire numerator
\[
 \begin{aligned}
 N_{xi}(z)
 &:=Z(z)\sum_\sigma\sigma_x\sigma_iW_z(\sigma)
    -\left(\sum_\sigma\sigma_xW_z(\sigma)\right)
     \left(\sum_\tau\tau_iW_z(\tau)\right)\\
 &=\frac12\sum_{\sigma,\tau}
       (\sigma_x-\tau_x)(\sigma_i-\tau_i)
       W_z(\sigma)W_z(\tau).
 \end{aligned}
 \tag{CS12}
\]
The equality follows by expanding the four products and interchanging the two ordered replicas in two of them. In particular, it also holds when \(x=i\).

For each ordered pair \((\sigma,\tau)\), put
\[
 D=\{v:\sigma_v\ne\tau_v\},\qquad
 s=(\sigma+\tau)/2,\qquad t=(\sigma-\tau)/2.
\]
On \(D\), \(t\) takes values \(\pm1\) and \(s=0\); on \(D^c\), \(s\) takes values \(\pm1\) and \(t=0\). Conversely, these choices determine the ordered replicas uniquely by \(\sigma=s+t\), \(\tau=s-t\). There is no additional multiplicity factor. Directly,
\[
 \sum_{\{v,v'\}\in E}J_{vv'}(\sigma_v\sigma_{v'}+\tau_v\tau_{v'})
       +\sum_vz_v(\sigma_v+\tau_v)
 =2\sum_{\{v,v'\}\in E(D)}J_{vv'}t_vt_{v'}
  +2\sum_{\{v,v'\}\in E(D^c)}J_{vv'}s_vs_{v'}
  +2\sum_{v\in D^c}z_vs_v.
 \tag{CS13}
\]
Edges crossing \(D\) and \(D^c\) contribute zero. Let \(Z_C(2J,2z)\) be the free partition function on the induced subgraph \(C\), with the displayed doubled couplings and fields, and define
\[
 K_D(x,i)=\sum_{t\in\{\pm1\}^{D}}t_xt_i
                 \exp\left\{2\sum_{\{v,v'\}\in E(D)}J_{vv'}t_vt_{v'}\right\}
 \quad(x,i\in D).
\]
The factor \((\sigma_x-\tau_x)(\sigma_i-\tau_i)/2\) in CS12 is \(2t_xt_i\) when both vertices belong to \(D\), and is zero otherwise. Hence the exact formula is
\[
 \boxed{\quad
 N_{xi}(z)=2\sum_{D\supset\{x,i\}}
                    K_D(x,i)\,Z_{D^c}(2J,2z).
 \quad}
 \tag{CS14}
\]
The set condition has its usual meaning if \(x=i\); the factor is still two.

For completeness, the required positivity is a finite algebraic expansion, not an assumption at a complex field. Set \(\theta_e=\tanh(2J_e)\ge0\). Expanding each factor as \(e^{2J_et_xt_y}=\cosh(2J_e)(1+\theta_et_xt_y)\) and summing the spins gives
\[
 K_D(x,i)=2^{|D|}\prod_{e\subset D}\cosh(2J_e)
 \sum_{\substack{S\subset E(D)\\\partial S=\{x\}\triangle\{i\}}}
             \prod_{e\in S}\theta_e\ \ge0.
 \tag{CS15}
\]
If \(x=i\), the parity set is empty. If no admissible edge subset exists, the sum is zero. This also proves the zero-field nonnegativity of every \(G_{xi}\).

For every \(D\), triangle inequality in its finite partition sum gives
\(|Z_{D^c}(2J,2z)|\le Z_{D^c}(2J,2r)\). Using CS14--15 first, and only then dividing, yields
\[
 |N_{xi}(z)|\le N_{xi}(r)
          =Z(r)^2\operatorname{Cov}_r(\sigma_x,\sigma_i).
\]
Together with CS10--11, this proves
\[
 \boxed{\quad
 |\operatorname{Cov}_z(\sigma_x,\sigma_i)|
       \le\frac{64}{49}G_{xi}
       \quad(\|\operatorname{Im}z\|_1\le1/2).
 \quad}
 \tag{CS16}
\]
The denominator is \(|Z(z)|^2\), because the analytic covariance has denominator \(Z(z)^2\). Replacing that analytic covariance by a Hermitian covariance would not justify CS14 or CS16.

## 4. Cauchy bounds with repeated physical occurrences

Fix a real base field \(h\), two vertices \(x,i\), and an ordered list \(j_1,\ldots,j_r\), with \(r\ge1\). The auxiliary variables in
\[
 f(\zeta_1,\ldots,\zeta_r)
   =\operatorname{Cov}_{h+\sum_{v=1}^r\zeta_ve_{j_v}}
                         (\sigma_x,\sigma_i)
\]
are distinct even if some physical vertices coincide. On the polydisc \(|\zeta_v|\le1/(2r)\), the imaginary physical-field norm is at most \(1/2\). The finite covariance quotient is holomorphic on a neighborhood of that closed polydisc: CS11 gives a strictly positive margin from zero. Iterated Cauchy integration, with one derivative in each auxiliary variable, therefore gives
\[
 \left|\kappa_{r+2,h}
       (\sigma_x,\sigma_i,\sigma_{j_1},\ldots,\sigma_{j_r})\right|
 \le\frac{64}{49}(2r)^rG_{xi}.
 \tag{CS17}
\]
The derivative is the physical cumulant by finite partition-function differentiation. An auxiliary multi-index with every coordinate equal to one has factorial product one. Consequently repeated physical positions introduce neither an omitted factorial nor a deletion of an occurrence.

Taking \(r=2\) and \(r=3\), respectively, gives the convenient bounds
\[
 |\kappa_{4,h}(\sigma_x,\sigma_i,\sigma_j,\sigma_k)|
 \le\frac{1024}{49}G_{xi}\le21G_{xi},
\]
\[
 |\kappa_{5,h}(\sigma_x,\sigma_i,\sigma_j,\sigma_k,\sigma_\ell)|
 \le\frac{13824}{49}G_{xi}\le283G_{xi}.
 \tag{CS18}
\]
The fractions \(1024/49<21\) and \(13824/49<283\) justify the rounded constants. All displayed bounds remain non-strict at \(G_{xi}=0\) and force the corresponding cumulants to vanish.

Cumulant multilinearity, nonnegative \(a_x\le w_x\), and permutation symmetry of its physical occurrences now imply
\[
 \boxed{\quad
 |\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)|
       \le21\min(F_i,F_j,F_k),
 \quad}
 \tag{CS19}
\]
\[
 \boxed{\quad
 |\kappa_{5,h}(X_a,\sigma_i,\sigma_j,\sigma_k,\sigma_\ell)|
       \le283\min(F_i,F_j,F_k,F_\ell).
 \quad}
 \tag{CS20}
\]
For example, pairing the source occurrence with \(i\) gives \(\sum_x a_xG_{xi}\le F_i\), and each other pairing is equally allowed. These are absolute bounds at every real field. They contain no mixed-field cumulant-sign assertion.

## 5. Diagonal payment and Theorem A

The zero-field sign input needed later for changing the deterministic source is the finite repeated-label switching identity already used in own-unit [CV, Section 1, CV5](cubic-variance-cancellation.md):
\[
 -\kappa_{4,0}(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
 =2G_{xi}G_{jk}\,
 P^{\,x\triangle i,\,j\triangle k}(x\leftrightarrow j)\ge0.
 \tag{CS21}
\]
Its physical source sets use symmetric difference, while all four labelled occurrences remain. A zero current partition has the undivided zero interpretation. This is the prior finite Lebowitz/switching input, not a new sign theorem proved by CS16. Linearity and CS21 give
\[
 0\le-\kappa_{4,0}(X_a,\sigma_i,\sigma_j,\sigma_k)
 \le-\kappa_{4,0}(X_w,\sigma_i,\sigma_j,\sigma_k),
 \qquad\mathcal T_q(0;a)\le\mathcal T_q(0;w).
 \tag{CS22}
\]
No adaptation condition is needed for CS22.

For the original source, the fully repeated entry is exact on every zero-field graph:
\[
 \kappa_{4,0}(X_w,\sigma_i,\sigma_i,\sigma_i)
       =F_i-3F_i=-2F_i.
\]
Indeed the law is invariant under global spin flip and \(\sigma_i^2=1\). Thus, writing
\[
 D=\sum_{i\in I_*}q_i^3F_i^2,
 \qquad \mathcal T_q(0;w)\ge4D,
 \tag{CS23}
\]
retains an explicit part of the complete ordered tensor. It is not a lower bound on a chosen off-diagonal channel.

Any summand containing an index with \(F_i=0\) vanishes by CS19, and any zero-rate summand vanishes by its weight. It remains to sum over \(I_*^3\). If \(n\ge1\),
\[
 \begin{aligned}
 S&:=\sum_{i,j,k\in I_*}q_iq_jq_k
                           \min(F_i,F_j,F_k)^2\\
 &\le\left(\sum_{i\in I_*}q_iF_i^{2/3}\right)^3
 \le n^2\sum_{i\in I_*}q_i^3F_i^2=n^2D.
 \end{aligned}
 \tag{CS24}
\]
The first inequality uses \(\min(F_i,F_j,F_k)^3\le F_iF_jF_k\); the second is the finite \(\ell^1\)-to-\(\ell^3\) Holder inequality. Multiplying CS24 by \(21^2\) and using CS19 and CS23 proves CS6. For \(n=0\), every tensor entry with a nonzero weight already vanishes, so CS6 also holds. This proof does not require CS21--22; those enter Theorem B for \(a\ne w\).

## 6. Source-free observed coordinates and the actual increment

There can be positive rates at vertices with \(F_\ell=0\); CS7 does not bound those rates. They must not be included in a claim that every \(q_\ell\le1\). Instead, for every real field \(h\), CS20 gives
\[
 F_\ell=0\ \Longrightarrow\
 \partial_{h_\ell}\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)
 =\kappa_{5,h}(X_a,\sigma_i,\sigma_j,\sigma_k,\sigma_\ell)=0.
 \tag{CS25}
\]
Finite-model smoothness and integration along this one real coordinate prove that the tensor evaluation function is independent of \(h_\ell\). This argument uses the fourth observable position in the minimum in CS20. The graph, the original observation law and the source are unchanged. It is the evaluated function that ignores the irrelevant coordinate; no new independent spin law is introduced.

For \(i\in I_*\), zero-field nonnegativity and \(G_{ii}=1\) give
\[
 F_i\ge w_i\ge q_iF_i>0,
 \qquad 0<q_i\le1.
 \tag{CS26}
\]
The middle inequalities use CS7 only on the effective observation set. The exact marginal second moment of the actual field CS5 is
\[
 \|h_i(u)\|_{L^2}^2=uq_i+u^2q_i^2\le u+u^2.
\]
The cross term vanishes because the standard Gaussian noise is independent of the spin and centered. The fields at different sites need not be independent. Triangle inequality in this same actual probability space gives
\[
 \left\|\sum_{\ell\in I_*}|h_\ell(u)|\right\|_{L^2}
 \le\sum_{\ell\in I_*}\sqrt{uq_\ell+u^2q_\ell^2}
 \le n\sqrt{u+u^2}.
 \tag{CS27}
\]

By CS25, first replace the irrelevant coordinates in the tensor argument by zero. For any remaining real field \(h\) supported on \(I_*\), the fundamental theorem of calculus and CS20 give
\[
 \begin{aligned}
 &\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)
       -\kappa_{4,0}(X_a,\sigma_i,\sigma_j,\sigma_k)\\
 &=\int_0^1\sum_{\ell\in I_*}h_\ell
   \kappa_{5,vh}(X_a,\sigma_i,\sigma_j,\sigma_k,\sigma_\ell)\,dv,
 \end{aligned}
\]
and hence its absolute value is at most
\(283\min(F_i,F_j,F_k)\sum_{\ell\in I_*}|h_\ell|\).
Write \(K_a(h)\) for the vector with coordinates
\(\sqrt{q_iq_jq_k}\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)\).
Taking the weighted tensor norm and then the actual \(L^2\) norm, CS23--24 and CS27 yield
\[
 \begin{aligned}
 \|K_a(h(u))-K_a(0)\|_{L^2(\ell^2(I^3))}
 &\le283\sqrt S\,n\sqrt{u+u^2}\\
 &\le\frac{283}{2}n^2\sqrt{u+u^2}
                         \sqrt{\mathcal T_q(0;w)}.
 \end{aligned}
 \tag{CS28}
\]
All quantities inside this \(L^2\) norm use the same actual signal and Gaussian noises. No independence between the posterior tensor and its field is assumed: the pointwise bound precedes the expectation.

Minkowski's inequality and CS22 prove CS8. For \(a=w\), the reverse triangle inequality also gives
\[
 \left|\sqrt{E\,\mathcal T_q(h(u);w)}
                -\sqrt{\mathcal T_q(0;w)}\right|
 \le\varepsilon_n(u)\sqrt{\mathcal T_q(0;w)},
 \tag{CS29}
\]
which proves CS9. For \(a=w\), this last step and CS28 do not themselves require the zero-field sign input CS21; the unchanged source starts with exactly its own initial norm.

Before using adaptation in CS27, the same proof gives the data-dependent estimate
\[
 \|K_a(h(u))-K_a(0)\|_{L^2(\ell^2)}
 \le283\sqrt S\sum_{\ell\in I_*}\sqrt{uq_\ell+u^2q_\ell^2}.
 \tag{CS30}
\]
This is valid for arbitrary finite rates; adaptation supplies the simpler model-class bound in CS28.

## 7. Degeneracies, a four-observation consequence and remaining gap

All unnormalized formulas are meaningful for \(V_w=0\): since \(G\) is entrywise nonnegative and \(G_{ii}=1\), one has \(V_w\ge\sum_xw_x^2\), so this case forces \(w=a=0\). Normalized formulas explicitly require \(V_w>0\) and always retain that original variance, also when \(a\ne w\). They never divide by the variance of \(X_a\), by an effective-source variance, by a two-point function, or by an off-diagonal tensor entry.

If \(n\ge1\), every summand defining \(D\) is positive, so CS23 implies \(\mathcal T_q(0;w)>0\). Conversely, \(n=0\) forces all weighted tensors in CS19 to be zero. Therefore, with \(V_w>0\), \(J=0\) is precisely the empty effective-observation case, and both sides of CS6, CS8 and CS9 are zero. At \(u=0\), the original-source actual tensor is its zero-field tensor exactly; CS8 for a smaller source is CS22.

In particular, an arbitrary finite ferromagnetic graph with at most four source-relevant observation vertices satisfies
\[
 E\,\mathcal T_q(h(u);a)\le1764\,\mathcal T_q(0;w)
 \quad(u\ge0),
 \tag{CS31}
\]
without adaptation and without any restriction on hidden graph complexity. This includes a positive-coupling four-cycle with all four physical vertices observed and arbitrary nonnegative sources and rates. The conclusion follows directly from CS6 with \(n\le4\). It uses no binary-tree representation of the observed spin law and no unreviewed ring or cactus result. The absence of such a representation is not a counterexample to CS31.

The two proven upper bounds may of course be combined by taking their minimum when CS7 holds. The coefficient in CS6 grows as \(n^2\), while the small-strength error in CS29 grows as \(n^2\sqrt{u+u^2}\). If \(n\) grows, the latter proves a relative limit only in regimes where \(n^2\sqrt{u+u^2}\to0\), for example \(un^4\to0\) with \(u\downarrow0\). No necessity of that condition is asserted.

This observation-count dependence does not close the original scale-uniform full-observation relative budget. The paper neither passes to the infinite critical lattice nor compares its shrinking-strength regime with previously available lattice bounds. It proves no source amplitude, scale exponent, full-sequence uniqueness, non-Gaussian scaling field, Osterwalder--Schrader completion, or special conformal covariance. Those remain part of the original open target.

## 8. Sources, actual reading and review boundary

The two mathematical inputs are distinguished from the present derivations:

| Input | Scope adopted here | Actual new author reading |
|---|---|---|
| Ding--Song--Sun, *A New Correlation Inequality for Ising models with external fields*, arXiv:2107.09243v3 | Corollary 1.3: arbitrary real-field covariance bounded entrywise by zero-field two-point function, CS10. | Official HTML setup, Theorem 1.1, Corollary 1.3 and Remarks 1.2/1.4, rendered LF 48--84, displayed in full after repairing an initially overlong combined tool result. The induction proof was not read in full. |
| Own [CV](cubic-variance-cancellation.md), Section 1, CV5 | Finite repeated-label zero-field fourth-cumulant sign and its nonnegative source kernel, CS21--22. | Local LF 1--110 displayed in full; exact entire body separately fetched at immutable commit `0e618aac9bc9d9567b46f627d9ea60d309b55c55` for byte identity. An entire-body retrieval does not count as an entire-body mathematical reading. |

The CV immutable source is [this repository file](https://github.com/TheorySwampland/ising-model/blob/0e618aac9bc9d9567b46f627d9ea60d309b55c55/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cubic-variance-cancellation.md). Its exact identity is recorded in the companion source ledger. For context, own FD LF 1--160 were also newly read, including its same finite switching formula and original observation definitions; no additional FD estimate is used. Early `rg` snippets from PM and CV were navigation only. One initially guessed source filename did not exist; the actual CV filename was then read. No theorem was taken from that failed path.

The replica numerator, high-temperature sign of its unnormalized factor, strip normalization, Cauchy bounds, diagonal payment and actual-field norm estimate are proved explicitly in this manuscript. Elementary Cauchy, Holder and Hilbert-space triangle inequalities are used with their displayed arguments. No higher-cumulant sign is assumed. No mathematical program, enumeration, symbolic engine, test grid, simulation, quadrature or legacy checker was run.

An assigned child task, strip_smalltime_audit, performed a conditional local adversarial check of the tensor payment and actual small-time conversion. Its premises were the all-real-field bounds with constants 21 and 283 and the existing zero-field source sign. It did not verify the complex-strip derivation or the primary source and is **not** a complete independent review of this manuscript. Root's proposal and the reconstruction by complex_strip_author are author contributions, not review votes. A new complete nonauthor review must identify this exact frozen manuscript before adoption.

Only new `batch32-*` scratch artifacts were written by this author task. No repository file, another unit, old freeze, remote ref, issue or external-person message was changed. The accompanying source ledger and freeze record identify the actual bodies and the limits of this handoff.
