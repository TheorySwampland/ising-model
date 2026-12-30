# Critical overlap domains and the remaining fourth-defect gap

> 第七批接续：[deletion-transfer.md](deletion-transfer.md) 复核原源权重的 annealed deletion 正矩阵，并建立分数阶偶响应与实际第四缺口的定量桥及热响应饱和判据。本文几乎处处 overlap 唯一性继续有效，但其固定窗口边缘估计不能直接改成该增长源重加权律下的一致速率。

Research date: 2026-10-07. This note concerns the specified infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). Its additional structural conclusion is almost-sure **uniqueness of the zero-field Gibbs state on each of the two overlap-induced graphs at coupling \(2\beta_c\)**. It follows from an exterior-uniform finite comparison and the established vanishing of the original-temperature critical plus magnetization.

The finite comparison is reconstructed from the peer unit's committed proof, with precise attribution below. The peer already proved selected-free full-overlap disintegration, finiteness of the colored FK clusters, and fixed-source saturation of the overlap certificate. Those conclusions are not new results of this note. The extra step here controls the *extremal plus state on the random induced graph itself*, then uses the standard extremal-state squeeze. A peer status warning quarantines a stronger random-domain uniqueness assertion in a recovered historical capsule; that capsule is not available at the pinned tree and is not a premise of this proof.

This does not prove a nonzero limiting fourth defect. Neither almost-sure uniqueness, fixed-source saturation, nor a chosen buffer that eventually resolves each fixed source supplies an estimate uniform in the growing source scale. The original joint fixed-power conformal-limit target remains open. The new extremal-state passage and boundary variation estimate passed [independent review](review-critical-deficit.md).

## 1. The actual overlap and three different boundary objects

Let \(\sigma,\tau\) be independent samples of the actual critical free state. Set

\[
\eta_x=\sigma_x\tau_x,\qquad
S_+(\eta)=\{x:\eta_x=+1\},\qquad S_-(\eta)=S_+(\eta)^c.
\tag{1.1}
\]

Every induced graph below retains all original nearest-neighbor edges with both endpoints in its vertex set. The doubled coupling is \(2\beta_c\); it is not declared to be a critical parameter for either random graph.

For a finite set \(B\subset\mathbb Z^3\), put

\[
h_B(u)=\beta_c\,\#\{v\notin B:v\sim u\},\qquad u\in B,
\tag{1.2}
\]

and let \(m_B^+(x)\) be the original Ising plus-boundary magnetization in \(B\), at coupling \(\beta_c\) and fields \(h_B\). It is defined for \(x\in B\). For \(A\subset B\), define a different finite observable

\[
R_B(A;x)=\mathbf1_{\{x\in A\}}\,
 \big\langle s_x\big\rangle_{A,\,2\beta_c,\,2h_B|_A}.
\tag{1.3}
\]

In (1.3), edges from \(A\) to \(B\setminus A\) are absent. Only neighbors outside \(B\) produce the fields \(2h_B\), regardless of their actual overlap colors. Thus \(R_B\) depends only on the overlap *inside* \(B\). It is nonnegative, bounded by one, and increasing as a function of \(A\), by finite ferromagnetic GKS at nonnegative fields.

Finally fix a deterministic subset \(S\subset\mathbb Z^3\). Its genuine doubled-domain plus-boundary response in \(S\cap B\) is

\[
p_{S,B}(x)=\mathbf1_{\{x\in S\cap B\}}\,
 \big\langle s_x\big\rangle^{+,S}_{S\cap B,\,2\beta_c}.
\tag{1.4}
\]

The fields in (1.4) are

\[
2\beta_c\,\#\{v\in S\setminus B:v\sim u\},
\]

which depend on the active part of the *actual random exterior*. Comparing the nonnegative fields gives the pointwise bound

\[
0\le p_{S,B}(x)\le R_B(S\cap B;x).
\tag{1.5}
\]

This pointwise comparison does not identify the two boundary conditions. In particular, (1.3) is an upper reference response, while (1.4) is the quantity whose monotone infinite-volume limit detects symmetry breaking on the fixed graph \(S\).

## 2. A finite comparison under the original overlap marginal

The key finite statement is

\[
\boxed{\quad
 \mathbb E_{\mu_{\beta_c}^f\otimes\mu_{\beta_c}^f}
       R_B(S_+\cap B;x)\ \le\ m_B^+(x).
\quad}
\tag{2.1}
\]

The same bound holds for \(S_-\). The expectation on the left is with respect to the **actual free-pair overlap marginal**, not the overlap of plus-boundary replicas.

Here is the complete finite argument and its passage to (2.1). It uses no conditional Gibbs-state assertion on an infinite random graph.

### 2.1 Finite overlap association and selective coupling increase

Let \(H=(V,E)\) be a finite free zero-field ferromagnet with finite couplings \(K_e\ge0\), and let \(B\subset V\), \(O=V\setminus B\). At this stage define \(h_B(u)=\sum_{v\in O}K_{uv}\) and use these finite-graph couplings in (1.3).

For independent original replicas the agreement-set law is

\[
\nu_H(S)=
 \frac{Z_{2K}(S)Z_{2K}(V\setminus S)}{Z_K(V)^2}.
\tag{2.2}
\]

These are ordinary, unnormalized spin partitions on free induced graphs. More generally allow different nonnegative couplings \(L^+,L^-\) in the two color domains and overlap fields. The set weight is proportional to

\[
e^{\sum_i a_i\eta_i}Z_{L^+}(S)Z_{L^-}(V\setminus S).
\tag{2.3}
\]

For a finite ferromagnetic graph, \(Z_L(A)\) is log-supermodular as a function of the vertex set. Indeed inserting \(z\notin A\) gives

\[
\frac{Z_L(A\cup\{z\})}{Z_L(A)}
 =
2\prod_{i\in A}\cosh L_{zi}
\sum_{\substack{D\subset A\\ |D|\ {\rm even}}}
 \left(\prod_{i\in D}\tanh L_{zi}\right)
 \langle s_D\rangle_{L,A}.
\tag{2.4}
\]

Every term is nonnegative. Enlarging \(A\) increases the old even correlations by GKS, introduces additional nonnegative terms, and increases the prefactor. Thus the insertion ratios increase. The complement transform is also log-supermodular, so (2.3) obeys the FKG lattice condition, including after any coordinate overlaps are fixed.

Increasing an overlap field reweights this law by an increasing factor. Increasing a *plus-domain only* coupling \(L^+_{uv}\) by \(t\ge0\) has likelihood ratio

\[
\rho(S)=
\begin{cases}
\cosh t\,[1+\tanh t\,\langle s_us_v\rangle_{L^+,S}],
       &u,v\in S,\\
1,&\text{otherwise}.
\end{cases}
\tag{2.5}
\]

It is increasing in \(S\): entrance of the two endpoints gives a factor at least one, and later vertex additions increase the displayed correlation. For any increasing \(F\), FKG gives

\[
\frac{\mathbb E[F\rho]}{\mathbb E\rho}\ge\mathbb EF.
\tag{2.6}
\]

There is no assertion that simultaneously increasing the two color couplings orders the overlap.

### 2.2 The plus reference law and the exact mean

Starting at \(L^+=L^-=2K\), first send the overlap fields at every vertex in \(O\) to \(+\infty\). This fixes \(\eta_O=+1\) and stochastically increases \(S\cap B\). Next add plus-only couplings along a tree connecting all vertices of \(O\), and send those couplings to infinity. Auxiliary edges may be nonlocal and need not have been edges of \(H\); they are finite comparison devices confined to \(O\). Equation (2.5) again makes the overlap increase. If \(O\) is a singleton the tree step is empty; if \(O\) is empty then \(R_B=0\) and the desired statement is immediate.

In the final finite measure all exterior original spins satisfy

\[
\sigma_v=\tau_v=\varepsilon,\qquad v\in O,
\]

where \(\varepsilon\) is one common fair sign. Conditional on \(\varepsilon\), the two interiors are independent original-temperature Ising systems with boundary sign \(\varepsilon\). To check the identification directly, substitute \(\tau_i=\eta_i\sigma_i\) in the weight. After the exterior signs are aligned, the surviving terms inside \(B\) are exactly

\[
\sum_{\{i,j\}\subset B}K_{ij}
   (\sigma_i\sigma_j+\tau_i\tau_j)
+\varepsilon\sum_{i\in B}h_B(i)(\sigma_i+\tau_i).
\tag{2.7}
\]

All tree and original exterior-edge terms are constants independent of the interior configuration. Thus no unexplained partition-function tilt remains. The two choices of \(\varepsilon\) give the same overlap marginal. Let \(\nu_B^{++}\) denote this overlap marginal, equivalently that of two independent original systems on \(B\), each with plus boundary. For every increasing function \(F\) of \(S\cap B\),

\[
\boxed{\quad
\mathbb E_{\nu_H}F(S\cap B)
\le \mathbb E_{\nu_B^{++}}F(A).
\quad}
\tag{2.8}
\]

The reference measure on the right differs from the left and is introduced only through this inequality.

Under the reference \(++\) pair, conditioning on its overlap \(A\) leaves a plus-color Ising system on \(A\) at doubled couplings and fields \(2h_B\), and a minus-color system on \(B\setminus A\) at doubled couplings and **zero** field. Accordingly,

\[
\mathbb E_{++}\left[\frac{\sigma_x+\tau_x}{2}\,\middle|\,A\right]
   =R_B(A;x),
\qquad
\boxed{\mathbb E_{\nu_B^{++}}R_B(A;x)=m_{B,H}^+(x).}
\tag{2.9}
\]

Apply (2.8) to the increasing bounded function (1.3). This proves the finite version of (2.1).

### 2.3 Infinite actual free state

Fix \(B\) and \(x\), and exhaust \(\mathbb Z^3\) by larger free boxes \(H\). Once they include \(B\) and its nearest neighbors, \(h_B\), the finite function \(R_B\), and the reference \(m_B^+\) are fixed. The actual finite overlap marginal on \(B\) converges because it is a function of finitely many spins in the two independent free states. Passing the finite expectation inequality therefore proves (2.1). There is no division by a long-history probability and no interchange between an infinite conditional law and a weak limit.

The transformation \(\tau\mapsto-\tau\) preserves the original free-pair law and exchanges the two colors, proving the \(S_-\) statement.

## 3. Almost-sure uniqueness on the two actual random domains

Choose an increasing box exhaustion \(B_n\uparrow\mathbb Z^3\). For every deterministic \(S\) and \(x\in S\), the plus-boundary magnetizations \(p_{S,B_n}(x)\), once \(x\in B_n\), decrease to the infinite-graph plus magnetization \(p_S^+(x)\). One way to see monotonicity is to condition the larger-volume plus system on the added spins: each induced boundary value is bounded above by the all-plus boundary used in the smaller volume. All graphs are locally finite and every vertex has incident coupling sum at most \(12\beta_c\), so the finite-volume extremal states and their limits are well defined.

Combining (1.5) with (2.1) gives the actual annealed bound

\[
\boxed{
 \mathbb E p_{S_\pm,B_n}(x)\le m_{B_n}^+(x).
}
\tag{3.1}
\]

The critical-continuity theorem of Aizenman--Duminil-Copin--Sidoravicius, Corollaries 1.4--1.5 for the nearest-neighbor reflection-positive model, gives

\[
m_{B_n}^+(x)\longrightarrow0
\quad\text{for each fixed }x.
\tag{3.2}
\]

Bounded convergence, or Fatou followed by nonnegativity, now implies

\[
\mathbb E\big[\mathbf1_{\{x\in S_\pm\}}p_{S_\pm}^+(x)\big]=0.
\tag{3.3}
\]

Hence \(p_{S_\pm}^+(x)=0\) almost surely on the event \(x\in S_\pm\). There are only countably many sites and two colors, so one probability-one event makes this true simultaneously for every site of both induced graphs.

For completeness, the remaining uniqueness implication is valid on each such deterministic graph, without translation invariance or connectedness. Its plus and minus states admit a monotone coupling \(s^+\ge s^-\). Spin-flip symmetry and (3.3) give

\[
\mathbb P(s_x^+\ne s_x^-)
 =\frac{\mathbb Es_x^+-\mathbb Es_x^-}{2}
 =p_S^+(x)=0
\quad(x\in S).
\tag{3.4}
\]

Countability implies equality of the two configurations almost surely in this coupling, hence equality of the extremal states. Every Gibbs state is stochastically squeezed between those two states, and therefore coincides with them. This is also the exact general-graph equivalence recorded in [ADS, Proposition B.1].

We have proved

\[
\boxed{
\text{For almost every actual critical overlap }\eta,\ 
\mathcal G(S_+(\eta),2\beta_c)
\text{ and }\mathcal G(S_-(\eta),2\beta_c)
\text{ are both singletons.}}
\tag{3.5}
\]

Here \(\mathcal G(S,2\beta_c)\) denotes all zero-field DLR Gibbs states on the induced graph \(S\). Neither \(S_+\) nor \(S_-\) is asserted to be a finite site graph. No claim is made for every deterministic overlap configuration: for example the all-plus overlap selects the full lattice at \(2\beta_c\), and is outside the asserted probability-one set.

### 3.1 Boundary choices may depend on the realized overlap

There is a useful form of the extremal comparison before the limit. Let \(W\subset B\) be finite. For each fixed \(S\), any two boundary conditions \(\xi,\zeta\) on \(S\setminus B\) give doubled-domain laws satisfying

\[
\left\|
\mu_{S\cap B}^{\xi}|_{W\cap S}
-\mu_{S\cap B}^{\zeta}|_{W\cap S}
\right\|_{\rm TV}
\le \sum_{x\in W\cap S}p_{S,B}(x).
\tag{3.6}
\]

Indeed a common monotone heat-bath coupling keeps both laws between the extremal plus and minus systems. At each site the disagreement probability of the extremal systems is \(p_{S,B}(x)\); a union bound and the coupling characterization of total variation prove (3.6). Total variation is half the \(l^1\) distance.

The right side is independent of \(\xi,\zeta\), so they may be selected measurably from the complete realized overlap, with arbitrary additional independent randomness. Averaging (3.6) and applying (3.1) gives, for either color,

\[
\boxed{
\mathbb E\sup_{\xi,\zeta}
\left\|\mu_{S_\pm\cap B}^{\xi}|_{W\cap S_\pm}
-\mu_{S_\pm\cap B}^{\zeta}|_{W\cap S_\pm}\right\|_{\rm TV}
\le\sum_{x\in W}m_B^+(x).
}
\tag{3.7}
\]

At finite \(B\) only its finite active boundary matters, so the supremum is over a finite set and is measurable. The two-color product version has the bound \(2\sum_{x\in W}m_B^+(x)\). Equation (3.7) is an **averaged estimate under the actual overlap law**, not a deterministic uniform rate over overlap configurations. Reweighting that law by a rare event need not preserve it.

For fixed \(W\), the right side tends to zero along \(B_n\). The pointwise monotone extremal bound also shows that, on the probability-one event in (3.5), convergence holds for the full exhaustion and all boundary choices, with no subsequence selected separately for a boundary condition.

## 4. Relationship to the existing disintegration and defect certificate

The committed peer note already constructs the selected-free kernel

\[
\Gamma_\infty(\eta)
=\mu^f_{S_+(\eta),\,2\beta_c}
\otimes\mu^f_{S_-(\eta),\,2\beta_c},
\qquad \tau=\eta\sigma,
\tag{4.1}
\]

and proves it equals the actual conditional law of \((\sigma,\tau)\) given all overlap coordinates. It also proves the finite colored-FK clusters and the exact fixed-source revelation series. These are [P1, Sections 5--6], not additional achievements here.

The new statement (3.5) permits replacing “selected free” in (4.1), for almost every overlap, by the unique induced-domain Gibbs state. It does not require reopening or weakening the peer's disintegration proof. Alternatively, after conditioning the onsite bijection \((\sigma,\tau)\leftrightarrow(\sigma,\eta)\), finite DLR kernels have Hamiltonian

\[
-\beta_c\sum_{x\sim y}s_xs_y(1+\eta_x\eta_y).
\tag{4.2}
\]

There are no interactions between the two color domains. Equation (3.5) identifies the unique conditional Gibbs kernel for (4.2) as the product in (4.1). One must establish (3.5) before using this uniqueness argument; finite DLR alone would not exclude a correlated mixture of phases on two infinite disconnected domains.

For a fixed nonnegative finite source \(M=\sum_xw_x\sigma_x\), write \(M'=\sum_xw_x\tau_x\), \(v=\mathbb EM^2\), and

\[
X_\pm=(M\pm M')/2,\qquad
\delta=\frac{3v^2-\mathbb EM^4}{2v^2}.
\tag{4.3}
\]

The coordinate certificate for a finite queried set \(B\) is

\[
c_B=1-\frac4{v^2}
\mathbb E\!\left[
\mathbb E(X_+^2\mid\eta_B)\,
\mathbb E(X_-^2\mid\eta_B)\right].
\tag{4.4}
\]

The peer's earlier finite association proof gives \(0\le c_B\le c_C\le\delta\) for \(B\subset C\), and [P1] already proves \(c_{B_n}\uparrow\delta\). The quenched uniqueness theorem is consistent with and independently supports that infinite conditioning step. It does **not** increase the value of any finite certificate.

For comparison with this unit's physical plane observable, its fixed positive Schwartz source \(h_*\) gives

\[
d_L=2r_L^2-
\operatorname{Var}\big(\mathbb E[M_L^2\mid\hbox{site-plane spins}]\big)\ge0.
\tag{4.5}
\]

The proof in this note concerns agreement/disagreement domains of two replicas. It does not replace the actual site-plane conditional expectation in (4.5) by a replica-overlap posterior or by a boundary law tilted with a new partition function.

## 5. Why the direct collision exploration did not close the strict gap

Before concentrating on (3.5), the following previously committed current and overlap routes were audited. They remain useful, but their missing direction must be retained.

For a finite positive source, let \(Q_w\) be the mixture of a sourced current and an independent sourceless current, with endpoints weighted by \(w_xw_yG(x,y)/v\). Let \(C\) be its marked source cluster. The native physical fourth defect has the exact deletion expression

\[
\delta=\mathbb E_{Q_w}
\left[1-\frac{v_{H\setminus C}}{v_H}\right],
\tag{5.1}
\]

where the numerator is the variance in the free induced *deleted graph*, with the original source restricted there. Two independent augmented clusters obey

\[
\delta\le A_w:=
\mathbb P_{Q_w\otimes Q_w}(C_1\cap C_2\ne\varnothing).
\tag{5.2}
\]

The primary two-visit current estimate [ADC, Proposition A.3] controls the second moment of augmented intersection, not the missing reverse direction of (5.2). More explicitly, for a finite observation set \(D\), \(F_i=\mathbb E[M\sigma_i]\), and

\[
B_D=\|(G(i,j)^2)_{i,j\in D}\|_{2\to2},
\]

the peer's checked source averaging yields

\[
A_w\ge
\frac{\sum_{i\in D}F_i^4}{4B_Dv^2}.
\tag{5.3}
\]

Combining (5.2) and (5.3) provides no positive lower bound on \(\delta\). This remains true if the bubble diverges. The exact all-graph correction in [P3] is

\[
\delta=A_w-
\mathbb E\!\left[
\mathbf1_{\{C_1\cap C_2=\varnothing\}}
\left(
\frac{Z_0(H)^2Z_0(H\setminus(C_1\cup C_2))^2}
{Z_0(H\setminus C_1)^2Z_0(H\setminus C_2)^2}
-1\right)\right].
\tag{5.4}
\]

Here \(Z_0(H)=\sum_{\partial n=\varnothing}w_H(n)=2^{-|V(H)|}Z_{\rm spin}(H)\) is the empty-source current partition function, with edge weights \(K_e^{n_e}/n_e!\). In every disjoint-cluster term the powers of two cancel between numerator and denominator, so the same ratio could be written with ordinary spin partitions. The subtracted term is nonnegative. The forest estimate \(A_w\le2\delta\) cannot be inserted for full cubic boxes; its positive cavity expansion uses absence of loops. The fixed-endpoint path obstruction does not disprove a same-positive-source averaged comparator. No new tree or strip example was pursued here.

The known critical bubble divergence only gives a selected susceptibility growth statement at every exponent strictly below \(3/2\), not a uniform positive value of the source/bubble ratio in (5.3), much less control of (5.4). The source-selection argument in [P5] keeps those quantifiers explicit. No assumption that a critical anomalous exponent exists is made here.

The actual-model contribution (3.5) removes phase-choice ambiguity in random overlap domains. It leaves the loop-sensitive correction (5.4) and the magnitude of the positive overlap-response increments untouched. A uniqueness theorem alone supplies no uniform correlation length or susceptibility estimate on the random induced graphs; at criticality these quantitative questions are precisely consequential.

## 6. Scale quantifier and provenance

There are two different limits:

\[
\text{fixed source }M_N,\quad B\uparrow\mathbb Z^3,
\qquad\text{and}\qquad
N\uparrow\infty,\quad B=B_N.
\tag{6.1}
\]

The first is controlled by (3.2). Nothing here bounds the needed radius of \(B_N\) in the second. Indeed the peer's actual critical theorem [P5] proves that, for every fixed finite dilation \(L\) and diffuse positive source shape,

\[
\limsup_{N\to\infty}
\frac{\big(\langle M_N\rangle_{\Lambda_{LN},\beta_c}^{+}\big)^2}
{\langle M_N^2\rangle_{\beta_c}^{f}}>0.
\tag{6.2}
\]

Thus an attempt to make this particular boundary-ratio criterion vanish on all scales with fixed \(L\) is already ruled out. The ordered large-dilation limit and a direct positive defect mechanism remain separate tasks. This note supplies neither.

All peer reads below are pinned to commit
\(\texttt{3697dfc93bba9aa679522cf7c0ab0f71cb6f657c}\), and other units were read only:

- **[P1]** [overlap-buffer-saturation.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/overlap-buffer-saturation.md), Sections 2--3 for the color-selective finite comparison; Sections 5--6 for already established selected-free disintegration, colored-FK finiteness and exact fixed-source saturation.
- **[P2]** [boundary-normalized-variance-capture.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/boundary-normalized-variance-capture.md), Section 2, especially (5)--(6): the actual overlap is compared with a plus reference law, and the reference mean is exactly the original plus-boundary source mean. Equations (1.3), (2.1) and their finite proof are a single-site specialization/reconstruction of that input, not a newly claimed comparison theorem.
- **[P3]** [source-averaged-current-transfer.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md), Sections 1--2 and 4--5, for the exact augmentation correction and its forest-only control.
- **[P4]** [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md), Sections 1--3, for the audited two-visit input, source-sensitive second moment and physical deletion-loss distinction.
- **[P5]** [fixed-dilation-boundary-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-dilation-boundary-obstruction.md), Sections 1--5, for the actual critical fixed-dilation limsup obstruction and the precise bubble-based record selection.
- **[P6]** [adaptive-overlap-defect-certificates.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/adaptive-overlap-defect-certificates.md), Sections 1--4, for finite monotone/adaptive certificates. Its infinite-conditioning reservation must be read together with its successor [P1].
- **[P7]** [peer status](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/status.md): expressly quarantines a stronger uniqueness assertion in a recovered historical capsule and does not certify it. No such capsule file was found in the pinned repository tree or local snapshot during this investigation. The present derivation is independent of that unavailable text; it does not amend the peer's records or assert the capsule's proof was valid.

Primary inputs checked in this batch:

- **[ADS]** M. Aizenman, H. Duminil-Copin and V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Corollaries 1.4--1.5 and **Proposition B.1**. The former provides (3.2) for the original critical cubic model; the latter explicitly applies to arbitrary locally summable ferromagnetic graphs and identifies zero plus magnetization at all vertices with uniqueness. No decay exponent is obtained from this source.
- **[ADC]** M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), finite switching identities, Appendix A and Proposition A.3. Only dimension-independent current inputs are discussed here; the four-dimensional scaling theorem is not transplanted into dimension three.
- **[DCP]** H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.8 for critical bubble divergence and Theorem 1.5's explicit exponent-existence condition. Neither is a native four-current intersection lower theorem.
- **[EHL]** D. van Engelenburg, L. Heeney and M. Lis, *Double cluster swapping for spin models: Pfaffian relations and sharpness*, [arXiv:2609.01362v1](https://arxiv.org/html/2609.01362v1), Sections 3.2--3.4 for the finite double-color context and classical attribution. It is not cited as a theorem proving (3.5).

No numerical absence of a counterexample, finite enumeration, or fitted critical parameter is a premise of (3.5). The finite comparison with its actual/reference laws clearly separated, the pointwise boundary-field domination (1.5), the extremal-state limit (3.1)--(3.4), and the boundary total-variation bound were all reconstructed in the [independent review](review-critical-deficit.md). No literature-priority claim is made.
