# Absolute even-overlap information on a star

Date: 2026-10-02. This is a finite-model auxiliary theorem for the unchanged [critical-lattice target](../input/problem.md). The proof is self-contained. It does not assume any unverified continuum construction in the predecessor.

The predecessor's [path-information note at the inherited commit](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/overlap-path-information.md) covers arbitrary probes when the observation set is on one geodesic, and geodesic probes with observations throughout a tree. A star with three or more occupied arms can have both source and observation supports outside every geodesic. The theorem below covers that case, uniformly in the number of arms, without asserting the general-tree or lattice estimate.

## 1. Statement

Let the core graph be a finite star with center 0 and leaves 1,...,m. Use zero field, free boundary, and finite ferromagnetic couplings K_i. Write t_i=tanh K_i in [0,1). Let sigma and sigma' be independent replicas and set rho_u=sigma_u sigma'_u. For nonnegative weights w_u and an arbitrary observation set D in the star, define

\[
M=\sum_{u=0}^m w_u\sigma_u,\qquad
G(u,v)=\mathbb E[\sigma_u\sigma_v],\qquad
F_u=\mathbb E[M\sigma_u],
\]

\[
R_D(0)=\frac14\sum_{u\in D}F_u^4,\qquad
\mathcal B_D=\max_{u\in D}\sum_{v\in D}G(u,v)^2.
\tag{1}
\]

The empty observed set is understood separately and gives zero information. Independently retain each site of D with probability s in [0,1], and reveal both the mask S_s and the retained overlaps. Set

\[
\mathcal J_D(s)=\mathbb E_{S_s}\operatorname{Var}\bigl(\mathbb E[M^2\mid\rho_{S_s}]\bigr).
\tag{2}
\]

**Theorem.** For every such star, probe, observation set, and s,

\[
\boxed{\mathcal J_D(s)\le32s^2\mathcal B_D R_D(0).}
\tag{3}
\]

There is no smallness condition on s B_D. The constant is not claimed optimal. The center may belong to D, and weights need not be supported on D.

More generally, replace perfect reveals by conditionally independent binary memoryless symmetric channels at sites in D. If each channel's uniform-input explained fraction is at most p in [0,1], then

\[
\boxed{\operatorname{Var}\bigl(\mathbb E[M^2\mid Y_D]\bigr)\le32p^2\mathcal B_D R_D(0).}
\tag{4}
\]

The same conclusion applies to finite graphs attached at single core vertices, with observations on the core and arbitrary nonnegative probes on the entire graph, as specified in Section 7.

## 2. A hidden-sign lemma

Let Z_1,...,Z_k be independent signs with means b_i in (-1,1), let v_i=1-b_i^2, and let R be an independent fair sign. Observe Y_i=R Z_i. For arbitrary real coefficients a_i, put

\[
L=\sum_i a_i(Z_i-b_i),\qquad B_{-i}=\sum_{j\ne i}b_j^2.
\]

**Lemma.**

\[
\boxed{\operatorname{Var}(\mathbb E[L\mid Y])\le8\sum_i a_i^2v_iB_{-i}.}
\tag{5}
\]

In particular, one observation supplies no information about L. The bound is uniform as any b_i approaches either endpoint, although the proof is stated for |b_i|<1.

### 2.1 A single distinguished coordinate

First bound the prediction of Z_h-b_h. Conditional on Y_{-h}, write m=E[R|Y_{-h}]. Independence of Z_h from Y_{-h} and binary regression give

\[
\mathbb E[Z_h-b_h\mid Y]=\frac{v_hmY_h}{1+b_hmY_h},
\]

\[
\mathbb E\bigl[(\mathbb E[Z_h-b_h\mid Y])^2\mid Y_{-h}\bigr]
=\frac{v_h^2m^2}{1-b_h^2m^2}\le v_hm^2.
\tag{6}
\]

The conditional mean before observing Y_h is zero. To control E[m^2], reveal the other binary symmetric channels one at a time. A channel of reliability b, applied with current posterior root mean z, increases the expected squared root mean by

\[
\frac{b^2(1-z^2)^2}{1-b^2z^2}\le b^2.
\tag{7}
\]

The root initially has mean zero. The martingale variance decomposition therefore implies E[m^2] <= B_{-h}, and

\[
\operatorname{Var}(\mathbb E[Z_h-b_h\mid Y])\le v_hB_{-h}.
\tag{8}
\]

This elementary subadditivity is proved here; no graph-level information theorem is being imported.

### 2.2 Weak aggregate bias

Suppose B=sum_i b_i^2 <= 1/2. Relative to the uniform law on y in {+1,-1}^k, the observation density is

\[
Z(y)=\tfrac12\left[\prod_i(1+b_i y_i)+\prod_i(1-b_i y_i)\right]
\ge\sqrt{\prod_i(1-b_i^2)}\ge\sqrt{1-B}\ge2^{-1/2}.
\tag{9}
\]

The numerator N(y)=Z(y)E[L|Y=y] has the Walsh expansion

\[
N(y)=\sum_{\substack{A\subset[k]\\ |A|\ge2\text{ even}}}
\left(\sum_{i\in A}a_iv_i\prod_{j\in A\setminus\{i\}}b_j\right)y_A.
\tag{10}
\]

Indeed, a centered insertion at i changes the i-th product factor to v_i y_i, and averaging the hidden sign retains precisely the even subsets. Parseval and Cauchy-Schwarz within each coefficient yield

\[
\begin{aligned}
\mathbb E_{\rm unif}N^2
&\le\sum_i a_i^2v_i^2
\sum_{\varnothing\ne A\subset[k]\setminus\{i\}}(1+|A|)\prod_{j\in A}b_j^2\\
&\le 2e^{1/2}\sum_i a_i^2v_i^2B_{-i}.
\end{aligned}
\tag{11}
\]

For the last step, set q_j=b_j^2. The inner sum equals

\[
\prod_{j\ne i}(1+q_j)-1+
\sum_{j\ne i}q_j\prod_{\ell\ne i,j}(1+q_\ell)
\le2B_{-i}e^{B_{-i}}.
\]

Since E L=0, (9)-(11) show

\[
\operatorname{Var}(\mathbb E[L\mid Y])
=\mathbb E_{\rm unif}\frac{N^2}{Z}
\le2\sqrt2e^{1/2}\sum_i a_i^2v_iB_{-i}
\le8\sum_i a_i^2v_iB_{-i}.
\tag{12}
\]

### 2.3 Strong aggregate bias

Suppose B>1/2. If every B_{-i}>=1/4, conditional-expectation contraction immediately gives

\[
\operatorname{Var}(\mathbb E[L\mid Y])\le\sum_i a_i^2v_i
\le4\sum_i a_i^2v_iB_{-i}.
\tag{13}
\]

Otherwise choose h with B_{-h}<1/4. Then b_h^2>1/4, so B_{-i}>1/4 for every i != h. Split L=a_h(Z_h-b_h)+L_{-h}. The squared norm of a sum is at most twice the sum of squared norms; apply (8) to the first summand and contraction to the second:

\[
\operatorname{Var}(\mathbb E[L\mid Y])
\le2a_h^2v_hB_{-h}+2\sum_{i\ne h}a_i^2v_i
\le8\sum_i a_i^2v_iB_{-i}.
\tag{14}
\]

This proves (5), including the empty and singleton cases.

## 3. Exact degree-two reduction of the star target

The edge spins eta_i=sigma_0 sigma_i are independent with means t_i. Their independent replica copies have the same law. Set

\[
Z_i=\eta_i\eta'_i,\quad b_i=t_i^2,\quad v_i=1-b_i^2,\quad R=\rho_0.
\]

Then the Z_i are independent, R is an independent fair sign, and rho_i=R Z_i. The target M^2 is independent of the root spin. Binary regression gives

\[
\mathbb E[\eta_i\mid Z_i]=\frac{t_i(1+Z_i)}{1+b_i}
=t_i+\frac{t_i}{1+b_i}(Z_i-b_i).
\tag{15}
\]

Put V=E M^2 and d_i=t_i/(1+b_i). Expanding the original square, using eta_i^2=1 before taking conditional expectation, gives

\[
\mathbb E[M^2\mid R,Z]-V
=\sum_i a_i(Z_i-b_i)+\sum_{i<j}a_{ij}(Z_i-b_i)(Z_j-b_j),
\tag{16}
\]

\[
a_i=2w_i d_i\left(w_0+\sum_{j\ne i}w_jt_j\right),\qquad
a_{ij}=2w_iw_jd_id_j.
\tag{17}
\]

Equation (16) is an exact identity. In particular, replacing the conditional expectation of M^2 by the square of the conditional expectation of M would be wrong.

Let E=D\{0} be the observed leaves. Terms involving an unobserved Z_i integrate to zero, because that Z_i is independent of R and all observed edge signs. For a retained leaf set S, write the remaining linear and quadratic parts as L_S and Q_S.

If R is not observed, (5) bounds the linear projection by

\[
8\sum_{i\in S}a_i^2v_i\sum_{j\in S\setminus\{i\}}b_j^2.
\tag{18}
\]

For the quadratic part it is safe to reveal R: this only increases explained variance. With R known, every retained Z_i is known. Independence and centering make the distinct degree-two monomials orthogonal, so

\[
\operatorname{Var}(\mathbb E[Q_S\mid\rho_S])
\le\sum_{i<j\in S}a_{ij}^2v_iv_j.
\tag{19}
\]

Averaging the squared-norm bound for L_S+Q_S over the Bernoulli mask gives, when the root is unobserved,

\[
\mathcal J_E(s)\le
16s^2\sum_{i\in E}a_i^2v_i\sum_{j\in E\setminus\{i\}}b_j^2
+2s^2\sum_{i<j\in E}a_{ij}^2v_iv_j.
\tag{20}
\]

The second-order factor is retained even with arbitrarily strong couplings.

## 4. Recovering the actual bubble and source profiles

For a leaf i,

\[
F_i=w_i+t_i\left(w_0+\sum_{j\ne i}w_jt_j\right)=w_i+u_i,\qquad u_i\ge0.
\]

Consequently

\[
a_i^2v_i
=4w_i^2u_i^2\frac{1-b_i}{1+b_i}
\le\frac14F_i^4.
\tag{21}
\]

For the observed leaf set E, let B_E=max_i(1+b_i sum_{j != i}b_j). Choosing an index of maximal b shows

\[
\sum_{j\in E}b_j^2\le\mathcal B_E.
\tag{22}
\]

This also holds when E is a singleton. For an empty E all sums vanish. The off-diagonal nonnegative symmetric matrix H_ij=b_i b_j (and H_ii=0) has row sums at most B_E-1. Taking x_i=w_i^2, (17) gives

\[
\begin{aligned}
\sum_{i<j\in E}a_{ij}^2v_iv_j
&\le4\sum_{i<j\in E}w_i^2w_j^2b_i b_j\\
&=2x^{\mathsf T}Hx
\le2(\mathcal B_E-1)\sum_{i\in E}w_i^4
\le8(\mathcal B_E-1)R_E(0).
\end{aligned}
\tag{23}
\]

The norm bound uses symmetry and the row-sum bound, not positive semidefiniteness of H. Equations (20)-(23) imply

\[
\mathcal J_E(s)\le16s^2\mathcal B_E R_E(0)
+16s^2(\mathcal B_E-1)R_E(0)
\le32s^2\mathcal B_E R_E(0).
\tag{24}
\]

### A root that is itself sampled

Suppose 0 belongs to D. If the root is retained, the degree-one and degree-two parts in (16) are orthogonal after revealing the retained edge signs. Conditional on retaining the root, their averaged information is exactly

\[
s\sum_{i\in E}a_i^2v_i+s^2\sum_{i<j\in E}a_{ij}^2v_iv_j.
\tag{25}
\]

Combine the root-retained case, of probability s, with the root-absent estimate (20), of probability 1-s. The result is at most

\[
s^2\sum_{i\in E}a_i^2v_i\left[16(1-s)\sum_{j\in E\setminus\{i\}}b_j^2+1\right]
+(2-s)s^2\sum_{i<j\in E}a_{ij}^2v_iv_j.
\tag{26}
\]

Now B_D >= 1+sum_{j in E} b_j >= 1+sum_{j in E\{i}}b_j^2. The bracket in (26) is at most 16 B_D. Also B_E<=B_D and R_E(0)<=R_D(0). Applying (21) and (23) proves (3), with the same constant 32. If E is empty, M^2 is independent of the observed fair root and the information is zero.

## 5. General symmetric channels and Gaussian observations

For completeness, the arbitrary-target channel comparison used in the predecessor is rederived here. Let X be any binary input, with two output densities k_+,k_-. Define

\[
h=(k_++k_-)/2,\qquad \delta=(k_+-k_-)/(k_++k_-),\qquad r=\int h\delta^2.
\]

For a binary memoryless symmetric channel, the distribution of delta under h is symmetric. Condition on all other observations O and write m=E[X|O]. For |m|<1, the fraction of the perfect-reveal prediction gain supplied by this channel is

\[
(1-m^2)\int\frac{h\delta^2}{1+m\delta}
=\int h\frac{(1-m^2)\delta^2}{1-m^2\delta^2}\le r.
\tag{27}
\]

For any square-integrable target, the same fraction applies, because its conditional mean given the binary input and O is affine in that input. If |m|=1, both gains are zero. Channel noise must be independent of the target and other outputs conditional on the complete input vector; this holds here.

An independent erasure channel revealing X with probability r supplies exactly r times the perfect-reveal gain, for every conditional prior. Replacing channels successively and using total variance proves that the noisy experiment is dominated in explained variance by independent reveals of respective probabilities r_i. If all r_i<=p, further reveal coupling dominates them by homogeneous probability p. Equation (3) therefore proves (4).

For Y_u=sqrt(lambda) rho_u+N_u, with independent standard Gaussian N_u, the uniform-input fraction is

\[
r(\lambda)=\mathbb E\tanh^2(\lambda+\sqrt\lambda N)
=\mathbb E\tanh(\lambda+\sqrt\lambda N)\le\min\{\lambda,1\}.
\tag{28}
\]

The equality is the posterior identity E[X E(X|Y)]=E[E(X|Y)^2]. The inequality follows by subtracting E tanh(sqrt(lambda)N)=0 and using the one-Lipschitz property of tanh; the bound by one is immediate. Thus

\[
\operatorname{Var}(\mathbb E[M^2\mid Y_D])
\le32\min\{\lambda,1\}^2\mathcal B_D R_D(0),\qquad \lambda\ge0.
\tag{29}
\]

## 6. Why revealing the center for free is invalid

Take one edge with t=1/2, weights w_0=w_1=1, and observe only the leaf. A single overlap is independent of the even target, so J_{\{1\}}(s)=0. If the root overlap is artificially supplied, the information becomes (3/5)s. If root and leaf are both genuinely sampled at rate s, it is (3/5)s^2. These are exact values.

The proof reveals the root only for the quadratic term, whose information already requires two retained leaves, or when accounting for an actual root observation. It never uses that shortcut for the linear part.

## 7. Attached components and subdivided arms

Suppose deleting the star's core edges partitions a finite ferromagnetic graph into components H_v, each containing exactly one core vertex v. Cycles within a component are allowed, but no component may connect two distinct core vertices. Observations must lie on the core; probe weights may lie anywhere.

Let U_v=sum_{x in H_v}w_x sigma_x. Conditional on core spins, these variables are independent. Zero-field spin-flip symmetry gives

\[
\mathbb E[U_v\mid\sigma_{\rm core}]=\beta_v\sigma_v,\qquad
\beta_v=\sum_{x\in H_v}w_xG(x,v)\ge0,\qquad
\mathbb E[U_v^2\mid\sigma_{\rm core}]=c_v.
\]

Nonnegativity of the correlations follows directly from the positive-weight high-temperature expansion. The component partition function with its attachment spin fixed does not depend on that spin's sign, so the core marginal is exactly the free star. Consequently, with M_tilde=sum_v beta_v sigma_v,

\[
\mathbb E[M^2\mid\sigma_{\rm core}]
=\sum_v(c_v-\beta_v^2)+\widetilde M^2.
\tag{30}
\]

Condition on both replica core configurations before conditioning on overlap observations. The same identity then transfers prediction variances to the core probe. For every observed u, E[M sigma_u]=E[M_tilde sigma_u], and observed-site correlations are unchanged. Hence the actual B_D and R_D(0), and inequalities (3)-(4), are preserved exactly.

A separate consequence allows each core edge to be replaced by a path with no source or observation in its interior. Integrating the internal spins gives effective t_i equal to the product of edge tanh couplings on that arm. The theorem applies unchanged to the hub and terminal vertices. This does not allow arbitrary internal observations or sources on a subdivided arm without an additional argument.

## 8. Scope and the next missing estimate

This proof covers arbitrarily many simultaneously occupied branches at a single junction. It is not a proof for arbitrary trees, nor for cubic-lattice boxes. On a general tree, the conditional square of a probe expands into monomials along source-to-source paths of unbounded degree in independent edge overlaps. Eliminating several hidden junctions also produces coupled source-response terms. The degree-two reduction (16) and the single-hidden-sign estimate (5) therefore cannot simply be iterated with the same constant.

A useful next target is a version of (5) for these path-supported multilinear source polynomials, with a bound in the *original* observed-site bubble and source profiles, without a factor growing with depth or number of junctions. Even that general-tree result would require a separate cycle-sensitive argument for the critical cubic lattice. No Gaussian endpoint or conformal-limit obligation has been settled by (3).

## 9. Evidence and external context

[check_star_information.py](../checks/check_star_information.py) enumerates the original two spin replicas and independently constructs the reduced edge-overlap polynomial; their complete observation probabilities and target masses must agree exactly. It also checks (5), every observation subset for the chosen finite stars, and the arbitrary-prior BSC-to-erasure comparison. [The stored report](../output/star-information-checks.json) records exact rational arithmetic and the script hash. Finite checks are regression tests, not a replacement for Sections 2-5.

The proof was derived and then self-reviewed in this session; no independent subagent or proof assistant was available or used. No claim of literature-wide novelty is made. Information subadditivity and erasure comparison have established literature: [Abbe–Boix-Adsera, arXiv:1902.02431v1, Sections 2 and Appendix A](https://arxiv.org/html/1902.02431v1), and [Polyanskiy–Wu, arXiv:1806.04195v2](https://arxiv.org/html/1806.04195v2). These are methodological context, not citations asserting the particular weighted even-target star bound proved here.
