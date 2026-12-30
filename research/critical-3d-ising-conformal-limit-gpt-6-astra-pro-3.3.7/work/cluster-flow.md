# Spatial concentration of the ordinary FK variance cost

Ising 3.3.7, batch 004. Author: cluster-flow contributor. Repository baseline: `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. The complete `ENTRY.md`, `input/problem.md`, and `input/README.md` were read before this development. This note uses ordinary one-replica Edwards–Sokal FK at the original coupling. It does not identify that law with the two-replica agreement-graph FK law or with the heat-bath endpoint law.

## 1. Result and role in the original problem

The new estimate concerns a spatially local part of the random conditional variance of an actual Ising source. It holds at every real source scale, without choosing a subsequence and without assuming an Ising critical exponent.

In the specified infinite critical free state on \(\mathbb Z^3\), let
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\mathbb E_\mu\Big(\sum_xw_N(x)\sigma_x\Big)^2,
\qquad a_N(x)=w_N(x)/\sqrt{V_N},\qquad N\ge1.
\tag{CF1}
\]
Use ordinary FK, with edge probability \(1-e^{-2\beta_c}\), and write
\[
W_C=\sum_{x\in C}a_N(x),\qquad
S_2=\sum_CW_C^2,\qquad S_4=\sum_CW_C^4.
\]
Thus \(\mathbb ES_2=1\), and the retained exact identity is
\[
D_N:=3-\mathbb E_\mu Y_N^4
=2\mathbb ES_4-3\operatorname{Var}_\phi S_2,
\qquad Y_N=\sum_xa_N(x)\sigma_x.
\tag{CF2}
\]
For \(r\ge1\), define the short-pair statistic
\[
U_{N,r}=\sum_{|x-y|_\infty\le r}
a_N(x)a_N(y)\,\mathbf1_{\{x\leftrightarrow y\}}.
\tag{CF3}
\]
The sum includes ordered pairs and repeated marks. This is not the sum over small clusters: a large cluster also contributes its nearby pairs.

**Theorem.** A numerical constant \(C\), independent of \(N,r\) and of the critical susceptibility, satisfies
\[
\boxed{\quad
\operatorname{Var}_\phi U_{N,r}\le C(r/N)^3,
\qquad N,r\ge1.
\quad}
\tag{CF4}
\]
Consequently, with \(L_{N,r}=S_2-U_{N,r}\),
\[
\boxed{\quad
\left|\operatorname{Var}_\phi S_2-
\operatorname{Var}_\phi L_{N,r}\right|
\le C\big[(r/N)^{3/2}+(r/N)^3\big].
\quad}
\tag{CF5}
\]
In particular the entire fluctuating part of the FK conditional variance can be assigned to source pairs farther apart than any prescribed \(r_N=o(N)\), at every real \(N\to\infty\). The mean of \(U_{N,r_N}\) is not asserted to vanish at every scale. The distinction between concentration and a small mean is essential.

The mechanism is a weighted operator estimate. Under Gaussian spatial localization, the susceptibility appearing in the operator norm also appears in the source normalization and cancels. Short-pair fluctuations are then controlled by the ratio of a pair-resolution volume to the source volume. This proves a spatial restriction on the possible fourth-moment compensation, rather than just rewriting (CF2).

The source remains variance normalized. This theorem does not supply the fixed pure-power normalization, a strictly positive limiting \(D_N\), an all-mesh field limit, or Möbius covariance.

## 2. An FK quadratic-observation inequality

First work with any finite zero-field pair ferromagnet, a nonnegative source vector \(a\), and its ordinary FK law. Let \(G_{xy}=\langle\sigma_x\sigma_y\rangle\). For any symmetric entrywise nonnegative matrix \(K\), put
\[
A=\operatorname{diag}(a)K\operatorname{diag}(a),\qquad
U_K=\sum_{x,y}A_{xy}\mathbf1_{\{x\leftrightarrow y\}}.
\]
Then
\[
\boxed{\quad
\operatorname{Var}_\phi U_K\le2\operatorname{Tr}(AGAG).
\quad}
\tag{CF6}
\]
Neither \(K\) nor \(A\) has to be positive semidefinite. Their entrywise nonnegativity is used and is not replaced by a spectral sign assumption.

To prove this, under the Edwards–Sokal coupling,
\[
\mathbb E(\sigma_x\sigma_y\mid\omega)
=\mathbf1_{\{x\leftrightarrow y\}},\qquad
U_K=\mathbb E(\sigma^TA\sigma\mid\omega).
\]
Conditional expectation contracts centered \(L^2\). The zero-field four-spin Lebowitz inequality therefore gives
\[
\begin{aligned}
\operatorname{Var}U_K
&\le \operatorname{Var}_\mu(\sigma^TA\sigma)\\
&=\sum_{x,y,z,t}A_{xy}A_{zt}
\big[\langle\sigma_x\sigma_y\sigma_z\sigma_t\rangle-G_{xy}G_{zt}\big]\\
&\le\sum_{x,y,z,t}A_{xy}A_{zt}
\big[G_{xz}G_{yt}+G_{xt}G_{yz}\big]
=2\operatorname{Tr}(AGAG).
\end{aligned}
\tag{CF7}
\]
The same bound also follows by observing that the event \(x\leftrightarrow y,\ z\leftrightarrow t\) is contained in the event that every cluster contains an even number of the four formal spin labels. Repeated physical labels obey the same conditional-sign statement. For the Wick bound they can also be checked directly: the four-cumulant patterns \(4,31,22,211\) are respectively \(-2,-2G_{xy},-2G_{xy}^2,-2G_{xy}G_{xz}\).

The sole Ising correlation input in (CF7) is the classical zero-field four-spin Wick upper bound. It is not bondwise monotonicity of the fourth cumulant. A primary current proof is recalled in Section 8.

The finite result passes to the prescribed infinite state for a fixed summable source and a bounded entrywise nonnegative \(K\). The fixed-source Edwards–Sokal identification and conditional fair coloring were proved in [cluster-stein.md](cluster-stein.md), Section 7. First truncate the source. All spin sums and connectivity quadratic sums change by at most the corresponding deterministic difference of squared \(\ell^1\) norms. Restore the summable source by bounded convergence. The nonnegative sums on the right can be passed by monotone convergence. This order makes no claim about a growing-volume FK conditional law.

## 3. Gaussian localization cancels the susceptibility

Let \(G(z)=\langle\sigma_0\sigma_z\rangle\) in the original critical state, and define
\[
\Xi(N)=\sum_{z\in\mathbb Z^3}e^{-|z|^2/(4N^2)}G(z),
\qquad s_N=\sum_xw_N(x)^2.
\tag{CF8}
\]
The following two estimates hold for every real \(N\ge1\):
\[
V_N\ge e^{-3}N^3\Xi(N),\qquad
s_N\le(1+\sqrt\pi)^3N^3.
\tag{CF9}
\]
For the first, write \(z=y-x\) and complete the square:
\[
V_N=\sum_zG(z)e^{-|z|^2/(4N^2)}
\sum_xe^{-|x+z/2|^2/N^2}.
\]
In one coordinate every interval \([u-N,u+N]\) contains at least \(N\) integers when \(N\ge1\). Each corresponding Gaussian term is at least \(e^{-1}\). Taking the product in three coordinates proves the lower bound. The upper bound on \(s_N\) follows from the usual decreasing-Gaussian sum versus integral comparison in each coordinate. No two-point power law enters either estimate.

Consider the infinite matrix
\[
\mathsf C_N=\operatorname{diag}(\sqrt{w_N})\,G\,
\operatorname{diag}(\sqrt{w_N}).
\]
Its entries are nonnegative and it is positive semidefinite. We claim
\[
\boxed{\quad \|\mathsf C_N\|_{\ell^2\to\ell^2}\le\Xi(N).\quad}
\tag{CF10}
\]
Here the unweighted convolution operator \(G\) need not be bounded on \(\ell^2\).

For completeness, positive definiteness of \(G\) follows directly from
\(\sum\overline c_xc_yG(x-y)=\mathbb E|\sum c_x\sigma_x|^2\ge0\).
Its Herglotz measure on the lattice torus is nonnegative. The Fourier transform of the discrete Gaussian \(q_N(x)=\sqrt{w_N(x)}\) is strictly positive: Poisson summation writes it as
\[
\widehat q_N(k)=(2\sqrt\pi N)^3
\sum_{m\in\mathbb Z^3}e^{-N^2|k+2\pi m|^2}>0.
\]
Multiplying the Herglotz measure by \(\widehat q_N\) shows that \(G*q_N\) is positive definite. Since it is real,
\[
0\le(G*q_N)(x)\le(G*q_N)(0)=\Xi(N).
\]
The row sums of \(\mathsf C_N\) are
\(\sqrt{w_N(x)}(G*q_N)(x)\le\Xi(N)\). The Schur bound proves (CF10). All sums converge absolutely because \(0\le G\le1\) and the Gaussian is summable. Alternatively apply the row bound first to finite compressions; their positive quadratic forms define the same bounded operator.

For the short-pair mask \(K_r(x,y)=\mathbf1_{\{|x-y|_\infty\le r\}}\), write
\[
\mathsf B_{N,r}=\operatorname{diag}(\sqrt{w_N})K_r
\operatorname{diag}(\sqrt{w_N}),\qquad
v_r=(2\lfloor r\rfloor+1)^3.
\]
It is Hilbert–Schmidt and
\[
\|\mathsf B_{N,r}\|_{\rm HS}^2
=\sum_{|x-y|_\infty\le r}w_N(x)w_N(y)
\le v_rs_N.
\tag{CF11}
\]
The final step is Cauchy–Schwarz for every spatial translate of the Gaussian. In finite compression, cyclicity of trace gives
\[
\begin{aligned}
\operatorname{Tr}(A G A G)
&=V_N^{-2}\operatorname{Tr}(\mathsf B_{N,r}\mathsf C_N
\mathsf B_{N,r}\mathsf C_N)\\
&=V_N^{-2}\|\mathsf C_N^{1/2}\mathsf B_{N,r}
\mathsf C_N^{1/2}\|_{\rm HS}^2\\
&\le V_N^{-2}\Xi(N)^2v_rs_N.
\end{aligned}
\tag{CF12}
\]
The kernel \(K_r\) is generally spectrally indefinite; the displayed Hilbert–Schmidt step is valid for a self-adjoint \(\mathsf B\) of either spectral sign. Infinite passage can equally be taken through the nonnegative four-index sum from (CF7), with uniformly bounded compressed operators. Combining (CF6), (CF9) and (CF12) proves the explicit version
\[
\operatorname{Var}U_{N,r}
\le 2e^6(1+\sqrt\pi)^3\frac{v_r}{N^3}
\le 54e^6(1+\sqrt\pi)^3(r/N)^3.
\tag{CF13}
\]
Constants are deliberately not optimized.

More generally, (CF13) with \(v_r\) replaced by \(m\) holds for any deterministic symmetric mask \(0\le K(x,y)\le1\) with at most \(m\) nonzero entries per row. Indeed \(\sum w_xw_yK_{xy}^2\le m\sum w_x^2\) by \(2w_xw_y\le w_x^2+w_y^2\) and symmetry. Thus a spatially short observation is one instance of a sparse pair observation. Averaging over an independently randomized mask would add the variance of its conditional mean; no unqualified randomized-mask version is claimed.

## 4. The variance debit comes from long pairs at every scale

Conditional sign averaging and (CF7) give
\[
\mathbb ES_2^2\le\mathbb EY_N^4\le3,
\qquad \operatorname{Var}S_2\le2.
\tag{CF14}
\]
Put \(v=\operatorname{Var}U_{N,r}\) and \(L=S_2-U_{N,r}\). Exactly,
\[
\operatorname{Var}L
=\operatorname{Var}S_2+v-2\operatorname{Cov}(S_2,U_{N,r}).
\]
Hence
\[
|\operatorname{Var}S_2-\operatorname{Var}L|
\le2\sqrt{2v}+v.
\tag{CF15}
\]
This proves (CF5). In fact the two centered random variables themselves satisfy
\[
\|(S_2-1)-(L-\mathbb EL)\|_2=\sqrt v
\le C(r/N)^{3/2}.
\tag{CF16}
\]
Thus short-pair mean mass may remain, but it cannot carry a scale-independent part of the random variance debit when \(r=o(N)\). This conclusion uses no regular scale selection, no four-point deficit lower bound, and no FK spectral-gap estimate.

## 5. Small clusters and both terms of the fourth deficit

Let \(\mathcal C_{\le r}\) be the ordinary FK clusters of \(\ell^\infty\)-diameter at most \(r\). Define
\[
A_r=\sum_{C\in\mathcal C_{\le r}}W_C^2,\quad
B_r=S_2-A_r,\quad
T_r=\sum_{C\in\mathcal C_{\le r}}W_C^4,\quad
Q_r=S_4-T_r.
\]
The inclusion of pairs inside a small cluster gives \(0\le A_r\le U_{N,r}\). If
\[
m=m_{N,r}=\mathbb EU_{N,r},\qquad
q=q_{N,r}=\sqrt{m^2+\operatorname{Var}U_{N,r}},
\tag{CF17}
\]
then
\[
\begin{gathered}
\|A_r\|_2\le q,\qquad
0\le\mathbb ET_r\le\mathbb EA_r^2\le q^2,\\
|\operatorname{Var}S_2-\operatorname{Var}B_r|
\le2\sqrt2\,q+q^2,\\
\boxed{\quad
\left|D_N-\big(2\mathbb EQ_r-3\operatorname{Var}B_r\big)\right|
\le6\sqrt2\,q+5q^2.
\quad}
\end{gathered}
\tag{CF18}
\]
The variance estimate uses \(B_r=S_2-A_r\), (CF14), and \(\operatorname{Var}A_r\le q^2\). Thus both the positive cluster fourth mass and its variance compensation are localized separately, with explicit errors. No sign of the covariance between \(A_r\) and \(B_r\) is assumed.

There is also an actual source-field approximation. Let
\(Y_{\le r}=\sum_{C\in\mathcal C_{\le r}}W_C\varepsilon_C\)
and \(Y_{>r}=Y_N-Y_{\le r}\). Conditional fair signs give
\[
\mathbb EY_{\le r}^2=\mathbb EA_r\le m,
\qquad
\mathbb EY_{\le r}^4=3\mathbb EA_r^2-2\mathbb ET_r\le3q^2.
\tag{CF19}
\]
The two fields are conditionally independent given the uncoloured FK geometry, though they are not asserted to be unconditionally independent or to have Ising laws. If \(\epsilon=\mathbb EA_r<1\), the variance-normalized large-cluster field has fourth deficit
\[
3-\mathbb E\left(\frac{Y_{>r}}{\sqrt{1-\epsilon}}\right)^4
=\frac{2\mathbb EQ_r-3\operatorname{Var}B_r}{(1-\epsilon)^2}.
\tag{CF20}
\]
For \(q\le1/2\), (CF18), \(\epsilon\le q\), and \(0\le D_N\le2\) show that its difference from \(D_N\) is \(O(q)\), with a numerical constant. It is not necessary to assert Lee–Yang preservation under cluster deletion.

The mean has the simple original-model bound
\[
m_{N,r}
\le\chi_{\lfloor r\rfloor}\sum_xa_N(x)^2,
\qquad
\chi_R=\sum_{|z|_\infty\le R}G(z).
\tag{CF21}
\]
This follows from translation invariance and
\(\sum_xa_N(x)a_N(x+z)\le\sum_xa_N(x)^2\).
Therefore
\[
q_{N,r}\le\chi_{\lfloor r\rfloor}\sum_xa_N(x)^2
+C(r/N)^{3/2}.
\tag{CF22}
\]
Along any scale set satisfying \(\chi_r\sum a_N^2\le C_\eta(r/N)^\eta\), \(0<\eta<1\), (CF18) consequently has error \(O((r/N)^\eta)\) for \(1\le r\le N\). The exponent is retained, instead of the weaker square-root loss from a generic moment interpolation. The same-batch [scale-density.md](scale-density.md) supplies such a positive logarithmic-density scale set after its separate review. Only that explicit susceptibility estimate is used in this corollary; (CF4)–(CF16) are independent of it.

## 6. A spatial certificate left by the result

For a fixed \(0<\eta<1\), suppose \(N\) ranges over a set with the susceptibility estimate just stated. Given \(r_N=o(N)\), the remaining quantitative sufficient input is
\[
\liminf_N\big[2\mathbb E Q_{r_N}-3\operatorname{Var}B_{r_N}\big]>0.
\tag{CF23}
\]
By (CF18), it implies a positive lower bound for the original normalized fourth deficit on that same scale set. This is a testable statement about large ordinary FK clusters of the original Gaussian source. The theorem removes microscopic cluster noise from the proposed certificate; it does not prove that the macroscopic positive term exceeds its macroscopic compensation.

At every scale, even without (CF21) becoming small, (CF5) gives the alternative necessary bookkeeping rule
\[
D_N=2\mathbb ES_4-3\operatorname{Var}L_{N,r_N}+o(1).
\tag{CF24}
\]
Thus a proposed mechanism that pays a persistent fourth deficit using only the fluctuating short-pair contribution cannot work. A positive lower bound for \(\mathbb ES_4\) alone still does not suffice, as the batch-003 complete-graph counterexample proves.

The original source marks \(a_xa_yG(x-y)\) agree between the ordinary FK and heat-bath constructions. This permits comparing their mark probabilities. It does not identify \(S_2\), \(L_{N,r}\), their endpoint spin laws, or their configuration-dependent covariance costs across those constructions. The separate time-localization result cannot be attached to an FK geometry by silently identifying the two configuration marginals.

## 7. Merge candidate and a finite failure record

The initial candidate was a cluster-merger control of the variance compensation. A single bridge does have a useful positive raw fourth-deficit identity, but lack of cycles alone does not establish the tempting bound \(D\ge\mathbb ES_4\).

Let two disjoint finite ferromagnets have positive sources \(X,Y\) and distinguished spins \(\sigma_u,\sigma_v\). Join them by one edge with \(t=\tanh J\). Write, in the disconnected laws,
\[
V_X=\mathbb EX^2,\quad m_X=\mathbb E(X\sigma_u),\quad
h_X=3V_Xm_X-\mathbb E(X^3\sigma_u)
=-U_4(X,X,X,\sigma_u)\ge0,
\]
and similarly for \(Y\). Put \(F_X=3V_X^2-\mathbb EX^4\). The joined law has density \(1+t\sigma_u\sigma_v\) against the product law, because both distinguished spins are unbiased. Direct expansion gives
\[
\boxed{\quad
F_{X+Y}=F_X+F_Y+4t(m_Yh_X+m_Xh_Y)
+12t^2m_X^2m_Y^2\ge F_X+F_Y.
\quad}
\tag{CF25}
\]
This concerns the raw deficit, not its normalization by the new squared variance. The nonnegative mixed-fourth sign in the formula is again the classical Wick inequality. On a graph with alternative paths, the density normalization and disconnected factorization in this proof are unavailable. (CF25) is not bondwise fourth-Ursell monotonicity on arbitrary graphs.

For a precise failed strengthening, take the full rooted binary tree of depth four, \(31\) vertices and \(16\) leaves, with every \(\tanh J=3/5\) and source equal to one on each leaf and zero elsewhere. This is a degree-three ferromagnet. Exact recursions below give
\[
\frac{3(\mathbb EM^2)^2-\mathbb EM^4}
{\mathbb E\sum_C|C\cap\partial T|^4}
=\frac{461993758264}{510757876175}<1.
\tag{CF26}
\]
The ratio is unchanged by variance normalization. Thus \(D\ge\mathbb ES_4\) fails even on a homogeneous tree. It is not a counterexample at the specified cubic critical coupling, and it does not disprove every possible positive tree comparison constant.

Here is a short complete recursion certificate, requiring no enumeration of \(2^{31}\) spin configurations. Conditional on the root spin being plus, let \(A_k(n)=\mathbb E M_n^k\) for the leaf sum in a depth-\(n\) binary tree. Set \(A_k(0)=1\). To form depth \(n+1\), take two conditionally independent child variables with moments \(b_k=t^{k\bmod2}A_k(n)\). Thus
\[
\begin{aligned}
A_1'&=2b_1,& A_2'&=2b_2+2b_1^2,\\
A_3'&=2b_3+6b_1b_2,&
A_4'&=2b_4+8b_1b_3+6b_2^2.
\end{aligned}
\tag{CF27}
\]
On a tree ordinary FK edges are independent Bernoulli \(t\), by \(k(\omega)=|V|-|\omega|\). Let \(C_k(n)\) be the \(k\)-th moment of the number of leaves in the root cluster, and \(T(n)\) the expected sum of fourth leaf masses over every cluster. Start all these at one. Apply the same polynomial recursion with \(b_k=tC_k(n)\) for every \(k\ge1\), producing \(C_k(n+1)\), and update
\[
T(n+1)=2T(n)+C_4(n+1)-2tC_4(n).
\tag{CF28}
\]
The subtracted terms are precisely the root clusters of the children whose connecting edges are open; they are replaced by the merged root cluster. Four exact rational iterations prove (CF26). The checker independently enumerates the depth-two tree to calibrate both recursions before using depth four. Exploratory longer-tree numerical scans were not treated as proofs or continued after this exact counterexample was available.

The coalescent analogy therefore remains a local tool. The retained advance instead uses a Hilbert–Schmidt bound on the actual spatial pair observation, where Gaussian localization removes the unknown susceptibility.

## 8. Source, verification, and scope

1. The ordinary Edwards–Sokal formulas, their critical-state identification, the uniform conditional-sign moment bound, and the sharp complete-graph compensation obstruction were already proved in [cluster-stein.md](cluster-stein.md), particularly Sections 1 and 7. That note was read in full. Its fourth-deficit identity is retained with the same convention, not claimed anew.
2. The four-spin Wick upper bound is the classical zero-field Lebowitz inequality; provenance: J. L. Lebowitz, *GHS and other inequalities*, Communications in Mathematical Physics **35** (1974), 87–92, [DOI](https://doi.org/10.1007/BF01646608). The publisher metadata was checked. The legacy author PDF failed retrieval in this batch, so it is not represented as a newly completed reading of that proof.
3. An accessible primary derivation of the exact sign input was checked in M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi-four models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973), Section 3.1–3.2, switching formula (3.6) and four-point formula (3.11). Those formulas concern the finite Ising current expansion and are dimension independent; none of that paper's dimension-four estimates is used. For four distinct labels, switching into a four-source and a sourceless current makes the sum of the three pairing indicators equal to one plus twice the all-four-connected indicator. This gives the nonpositive four-cumulant. Repeated-label reductions were given above. Fixed-source finite-volume limits of the spin moments suffice here; a new infinite-current construction is not required.
4. Read-only peer Ising 3.3.6 [fk-edge-response.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-edge-response.md), blob `0ec370f3f9cd2c0bc065deffa8b817d725206a5d`, Sections 1–6 was checked when assessing the merger candidate. It already records contracted-ferromagnet edge biases and the negative geometry-first variance debit, under its explicitly different two-replica agreement-graph law. No new edge-information telescope is claimed here. No conclusion from its law is used in (CF4)–(CF28).
5. The same-batch [scale-density.md](scale-density.md) is an optional dependency only for the positive-density scale-set sentence following (CF22). Its required estimate is written explicitly, so the unconditional part of this manuscript remains usable independently of that review.

The [exact checker](../check/cluster_flow.py) tests the new quadratic-observation inequality, its trace indexing, the weighted Schur/HS estimate, small-cluster inclusion, and both binary-tree recursions using rational arithmetic. It includes masks that are spectrally indefinite. The [stored result](../check/cluster_flow.json) is computational corroboration of these identities and inequalities on its declared finite graphs; the all-scale infinite-state theorem is proved in Sections 2–4.

The complete [independent review](../msg/cluster-flow-review.md) by the spectral-bridge contributor returned **PASS**. It checked the square-root placement in (CF10)–(CF12), entrywise positivity with an indefinite pair mask, the cutoff and bridge constants, the exact checker, and the distinction between all-scale concentration (CF4) and a small mean only on a controlled scale set. Its only requested repair was a missing plus sign in displayed (CF22), corrected before the mathematical freeze. The optional scale-set dependency has its own [complete review](../msg/scale-density-review.md). The original non-Gaussian conformal scaling limit remains open.
