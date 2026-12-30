# A nearest-neighbor metric source survives exact checkerboard projection

Date: 2026-10-09, Ising 3.3.10, third batch. Author: /root/weyl_contact.

Status: MP1–MP26 independently reviewed by /root and approved within their stated microscopic scope; see [the review](review-metric-source-projection.md). The nonlinear finite Decimal checks remain non-interval calculations.

This note proves a new quantitative obstruction for an actual coupling deformation of the original Ising law. Eliminating one checkerboard sublattice does not turn any nonzero nearest-neighbor coupling tangent into pure conditional contact noise. Uniformly over all finitely supported bond directions, the retained odd-spin marginal keeps a strictly positive fraction of its Fisher information. The result extends to two finite, nonlinear coupling deformations in a neighborhood of the original coupling: the retained marginal keeps a fixed fraction of their relative entropy, and has an explicit Hellinger separation bound.

This is a statement about complete microscopic odd-spin records. It neither excludes convergence of the corresponding smeared fields to the same limit nor constructs the joint trace/divergence stress tensor. It rules out paying an actual nearest-neighbor metric response merely by discarding the independent conditional noise on one sublattice. A later, stronger coarse observation could lose information that this one-step projection retains.

## 1. Actual model, deformations and retained law

Let β>0 be fixed. The intended application is β=β_c and the prescribed infinite-volume free law μ. Every proof below also works starting from any one fixed nearest-neighbor zero-field Gibbs state at β. No uniqueness or decay assumption is used.

Write E and O for the even and odd vertices of Z³. Every unoriented nearest-neighbor edge has exactly one endpoint in E. Let K=(K_e) be equal to β outside a finite edge set, with K_e>0. Define the actual deformed law, on the original graph and original spin space, by

$$
\frac{d\mu_K}{d\mu}
=\frac{\exp[\sum_e(K_e-\beta)\sigma_{e_-}\sigma_{e_+}]}
       {\mu\exp[\sum_e(K_e-\beta)\sigma_{e_-}\sigma_{e_+}]}.
\tag{MP1}
$$

At every fixed support this is a bounded, strictly positive density. It is also the free outer-box limit of precisely the same finite coupling changes when μ is the prescribed free state. Let ν_K be its marginal on all odd spins. Different infinite-volume phases are not compared: every μ_K here is the finite perturbation of the same fixed reference μ.

For x∈E put

$$
h_{K,x}=\sum_{y\sim x}K_{\{x,y\}}\sigma_y,\qquad
\ell(h)=\log(2\cosh h).
$$

Given all odd spins, the even spins are independent, with conditional means tanh h_{K,x}. The finite-dimensional product statement follows directly from DLR, since there are no even-even edges. It determines the full conditional law without a mixing assumption.

For any two such arrays K,L, their retained likelihood is exactly

$$
\boxed{\quad
\frac{d\nu_L}{d\nu_K}
=\frac{e^{U_{K,L}}}{\nu_K e^{U_{K,L}}},
\qquad
U_{K,L}=\sum_{x\in E}
[\ell(h_{L,x})-\ell(h_{K,x})].
\quad}
\tag{MP2}
$$

Only finitely many stars occur in this sum. To verify it, condition the full RN ratio on the odd record and multiply the independent one-spin cosh ratios.

The conditional odd-spin specification consists of these six-neighbor star factors. For a finite odd set B, condition on its odd complement and integrate the even sites adjacent to B in a finite DLR kernel. The resulting B density is proportional to the product of 2cosh h_{K,x} over the even centers adjacent to B. All other factors are constant. This proves the finite-range retained specification directly, without assuming that a general decimated Gibbs measure is Gibbs.

## 2. Exact tangent, and what is already known

For a finitely supported real bond direction k let

$$
B_k=\sum_e k_e\sigma_{e_-}\sigma_{e_+},\qquad
M_{K,k}=\mu_K(B_k\mid O)
=\sum_{x\in E}\tanh h_{K,x}
       \sum_{y\sim x}k_{\{x,y\}}\sigma_y .
\tag{MP3}
$$

The centered tangent score of ν_{K+sk} at s=0 is
M_{K,k}−μ_KB_k. Its Fisher information is Var_{ν_K}M_{K,k}.
The exact conditional-variance decomposition is

$$
\operatorname{Var}_{\mu_K}B_k
=\operatorname{Var}_{\nu_K}M_{K,k}
+\sum_{x\in E}\mu_K\!\left[
\operatorname{sech}^2h_{K,x}
\left(\sum_{y\sim x}k_{\{x,y\}}\sigma_y\right)^2\right].
\tag{MP4}
$$

In particular the lost conditional variance is at most

$$
6\sum_e k_e^2.
\tag{MP5}
$$

This checkerboard prediction/innovation decomposition is not new. Unit 3.3.5 already uses it in MT2–MT4 and MX2. Its later MX25–MX37 proves a strictly positive second conditional contact for a specified smooth traceless bond source. Its MT29–MT34 compares physical and predictor tilts, with an explicit distinction between retained and complete-configuration laws.

The additional results here are a finite, volume-independent bound for every bond direction, its stability under inhomogeneous finite coupling changes, and a finite nonlinear retained-law entropy comparison. They do not require the critical local-stability, self-averaging, Gaussian-limit or inherited stress-variance hypotheses of those peer results.

## 3. One full star identifies all six bond directions

Use six independent Boolean variables s_1,...,s_6 and uniform Walsh coefficients, purely as a polynomial representation. Set

$$
t=\tanh(2\beta)\in(0,1),\qquad
\gamma_\beta=-\frac{t^3}{4(1+t^2)}<0,\qquad
D_\beta=(1+t^2)(1+3t^2).
$$

The odd symmetric expansion is

$$
\tanh\!\left(\beta\sum_{j=1}^6s_j\right)
=\alpha_1 e_1+\alpha_3e_3+\alpha_5e_5,
\quad
\alpha_3=-\frac{t^3}{4(1+3t^2)},\quad
\alpha_5=\frac{t^5}{2D_\beta},
\quad \alpha_3-\alpha_5=\gamma_\beta.
\tag{MP6}
$$

Here e_j is the jth elementary symmetric spin polynomial. For completeness, the neighbor sums 6,4,2 give the three equations

$$
\begin{aligned}
\tanh(6\beta)&=6\alpha_1+20\alpha_3+6\alpha_5,\\
\tanh(4\beta)&=4\alpha_1-4\alpha_5,\\
\tanh(2\beta)&=2\alpha_1-4\alpha_3+2\alpha_5.
\end{aligned}
$$

Solving them and using the elementary tanh double/triple-angle identities yields MP6. No scaling expansion is involved.

Let Π denote the orthogonal uniform-Walsh projection onto all degree-four and degree-six monomials. For k∈R⁶ define

$$
J_\beta k=
\Pi\left[
\tanh\!\left(\beta\sum_js_j\right)\sum_jk_js_j\right].
$$

Writing K_0=Σ_jk_j and K_A=Σ_{j∈A}k_j, its exact coefficients are

$$
(J_\beta k)_A=\gamma_\beta K_A+\alpha_5K_0
\quad(|A|=4),\qquad
(J_\beta k)_{\{1,\ldots,6\}}=\alpha_5K_0.
\tag{MP7}
$$

### Lemma 3.1: explicit local coercivity

With the Walsh coefficient Euclidean norm,

$$
\boxed{\quad \|J_\beta k\|_2^2
\ge4\gamma_\beta^2\|k\|_2^2.\quad}
\tag{MP8}
$$

Proof. Write k=\bar k\,1+k^\perp, Σk^\perp=0. The four-subset identity
Σ_{|A|=4}(Σ_{j∈A}k^\perp_j)²=4||k^\perp||²
follows because each index occurs in ten subsets and each pair in six.
The perpendicular eigenvalue of J*J is therefore 4γ². On the constant direction the eigenvalue is

$$
\lambda_\parallel
=\frac{t^6(5+3t^4)}{2D_\beta^2}.
$$

It is at least 4γ² since

$$
2(5+3t^4)-(1+3t^2)^2
=3(1-t^2)(3+t^2)>0.
$$

The constant and perpendicular sectors have zero cross term by permutation symmetry, or by summing the four-subset coefficients. This proves MP8.

Thus even a traceless local direction K_0=0 survives in degree four. A pure trace direction also survives. No nonzero direction can have only a constant or quadratic retained polynomial.

### Lemma 3.2: uniform nonlinear version

For v∈R⁶ set
φ(v)=Πℓ(Σ_jv_js_j).
Choose

$$
0<\varepsilon_\beta\le
\min\{\beta/2,\ |\gamma_\beta|/\sqrt{18}\}.
\tag{MP9}
$$

If ||v−β1||_\infty and ||w−β1||_\infty are at most ε_β, then

$$
\boxed{\quad
\|\phi(v)-\phi(w)\|_2\ge
|\gamma_\beta|\|v-w\|_2.
\quad}
\tag{MP10}
$$

The same lower bound holds for Dφ(v)k.

Proof. The derivative Dφ(β1) is J_β. Projection is an L² contraction and ℓ''=sech²≤1. For real d,k,

$$
\|D^2\phi(v)[d,k]\|_2
\le\|(d\cdot s)(k\cdot s)\|_{L^2_{\rm unif}}
\le\sqrt3\,\|d\|_2\|k\|_2.
\tag{MP11}
$$

The last inequality follows by expanding the fourth Rademacher moment:
E(d·s)²(k·s)²
=||d||²||k||²+2(d·k)²−2Σ_jd_j²k_j².
Hence throughout the cube in MP9,
||Dφ(v)−J_β||≤√18 ε_β≤|γ_β|.
Integrating this difference on the straight segment from w to v, and applying MP8 to v−w, proves MP10. This comparison to one fixed derivative avoids the invalid inference that pointwise derivative injectivity alone implies a secant lower bound.

## 4. From local coefficients to actual retained variance

Different complete six-neighbor stars centered at even vertices intersect in at most two odd vertices. Indeed common neighbors imply that the centers differ by 2e_i (one common neighbor) or by ±e_i±e_j (two). Otherwise there is no common neighbor. Consequently a degree-four or degree-six monomial in one star can occur in no other star.

Set

$$
K_*=\beta+\varepsilon_\beta,\qquad
p_*=(1+e^{12K_*})^{-1},\qquad
c_*=\frac{(2p_*)^6\gamma_\beta^2}{108}>0.
\tag{MP12}
$$

Consider any odd-spin law with star potentials

$$
\sum_{x\in E}\left[
(1-s)\ell(h_{K,x})+s\ell(h_{L,x})\right],
\qquad 0\le s\le1,
\tag{MP13}
$$

where all K,L lie in the cube MP9. This includes their actual endpoint marginals and their normalized geometric interpolation. In infinite volume MP13 refers to its finite conditional specifications, or to the finite density interpolation in MP2.

Flipping one odd spin changes each of its six adjacent star potentials by at most 2K_*. Thus every single-spin conditional probability, for either sign, is at least p_*. By repeated conditioning, any prescribed pattern on six retained spins has conditional probability at least p_*^6 when the other retained spins are fixed.

### Lemma 4.1: the 108 block classes

Let

$$
U(\sigma_O)=\sum_{x\in E}u_x(\sigma_{N(x)})
$$

be a finite sum of star functions. Let \widehat u_x^{hi} be its local degree-four/six Walsh coefficient vector. Under any law with specification MP13,

$$
\boxed{\quad
\operatorname{Var}U\ge
\frac{(2p_*)^6}{108}\sum_{x\in E}
\|\widehat u_x^{hi}\|_2^2 .
\quad}
\tag{MP14}
$$

Proof. Partition the even centers into their residue classes modulo 6 in each coordinate. Exactly 108 of the 216 classes have even parity. In one class distinct centers have graph distance at least six. Their neighbor blocks B_x=N(x) are disjoint, and no star N(z) can intersect two such blocks: otherwise the two centers would have distance at most four.

Condition on the complement of the selected blocks. The retained spins in these blocks are conditionally independent under MP13, because each potential involves at most one block. Each observable term u_z also involves at most one block, so U is a constant plus a sum of separate block functions.

In the block B_x, its own u_x retains its displayed high-degree coefficients. Every other star intersects B_x in at most two spins, so after conditioning its contribution has degree at most two in that block and cannot change those coefficients.

For a block function g with conditional probabilities at least p_*^6,

$$
\operatorname{Var}(g\mid{\rm outside})
=\min_b\sum_\eta p(\eta)(g(\eta)-b)^2
\ge(2p_*)^6\operatorname{Var}_{\rm unif}g
\ge(2p_*)^6\|\widehat u_x^{hi}\|_2^2.
$$

Sum the conditional variances over blocks and apply the variance tower. This bounds the sum for one residue class by Var U. Sum the 108 inequalities to obtain MP14. The finite set of centers with nonzero u_x is enough; conditioning does not require a construction on infinitely many blocks.

### Theorem 4.2: every coupling tangent retains information

For K in MP9 and every finitely supported bond direction k,

$$
\boxed{
\operatorname{Var}_{\nu_K}M_{K,k}
\ge c_*\sum_e k_e^2,\qquad
\operatorname{Var}_{\nu_K}M_{K,k}
\ge\frac{c_*}{c_*+6}\operatorname{Var}_{\mu_K}B_k .
}
\tag{MP15}
$$

Apply MP14 to the functions tanh h_{K,x} times the local bond direction, then use the derivative version of MP10. Every edge belongs to exactly one even center, so the local squared norms sum to Σ_ek_e² without an extra factor. The second inequality follows from MP4–MP5. At the isotropic reference one can replace the local γ² in the first inequality by 4γ² and use p_*=(1+e^{12β})^{-1}.

This is a positive lower bound on the norm of the actual conditional projection, not just a pointwise polynomial nonidentity. In particular no nonzero nearest-neighbor coupling tangent can be conditionally invisible on the complete odd record. The constant is not claimed to be sharp.

## 5. Finite nonlinear RN, entropy and Hellinger budgets

Let K,L differ from β on finite edge sets and lie in MP9. Put

$$
Q(K,L)=\sum_e(K_e-L_e)^2.
$$

Define the real interpolation of the retained laws by

$$
\nu_s=\frac{e^{sU_{K,L}}}{\nu_K e^{sU_{K,L}}}\nu_K,\qquad
\Lambda(s)=\log\nu_K e^{sU_{K,L}}.
\tag{MP16}
$$

This is the geometric interpolation of the actual retained endpoints. It need not be the odd marginal of the linearly interpolated pair couplings; no such identification is used. Its conditional potentials are exactly MP13, so the block independence and finite-energy constants remain valid.

Apply MP14 to U_{K,L} and MP10 to each local potential difference:

$$
\boxed{\quad
\Lambda''(s)=\operatorname{Var}_{\nu_s}U_{K,L}
\ge c_*Q(K,L),\qquad 0\le s\le1.
\quad}
\tag{MP17}
$$

All derivatives are derivatives of finite-support bounded densities before any scaling limit.

### Theorem 5.1: retained relative entropy is comparable to full relative entropy

Both directions obey

$$
\boxed{
\begin{aligned}
D(\nu_K\|\nu_L)&\ge\tfrac12c_*Q(K,L),\\
D(\nu_L\|\nu_K)&\ge\tfrac12c_*Q(K,L),\\
\frac{c_*}{c_*+6}D(\mu_K\|\mu_L)
&\le D(\nu_K\|\nu_L)\le D(\mu_K\|\mu_L).
\end{aligned}}
\tag{MP18}
$$

The last line also holds with K,L exchanged.

Proof. The first two relative entropies are
∫_0^1(1-s)Λ''(s)ds and ∫_0^1sΛ''(s)ds, respectively. MP17 gives their lower bounds.

For the third line use the exact chain rule of relative entropy with the retained record. Given that record, the changed even spins are independent Bernoulli spins with fields h_K and h_L. For any two fields h,g their conditional relative entropy is the Bregman divergence of ℓ; since ℓ''≤1, it is at most (h−g)²/2. Therefore

$$
0\le D(\mu_K\|\mu_L)-D(\nu_K\|\nu_L)
\le\frac12\sum_{x\in E}\nu_K(h_{K,x}-h_{L,x})^2
\le3Q(K,L).
\tag{MP19}
$$

There are no field differences at even centers outside the finite perturbation support, so no infinite conditional entropy sum occurs. Combining MP19 with the first inequality in MP18 proves the stated fraction. The upper inequality is the same chain rule. No unknown predictor variance or pressure upper bound is assumed.

### Hellinger and complete-record TV

The retained affinity satisfies

$$
\boxed{
\int\sqrt{d\nu_Kd\nu_L}
=\exp[\Lambda(1/2)-\Lambda(1)/2]
\le e^{-c_*Q(K,L)/8}.
}
\tag{MP20}
$$

Indeed Λ(0)=0 and the midpoint convexity gap of a function with second derivative at least c_*Q is at least c_*Q/8. Since the overlap integral of the minimum of two densities is at most their affinity,

$$
\|\nu_K-\nu_L\|_{\rm TV}
\ge1-e^{-c_*Q(K,L)/8}.
\tag{MP21}
$$

The TV convention is one half of the L¹ density difference. This is a lower bound, not a claimed exact Gaussian TV limit.

For example, take a nonzero fixed compactly supported smooth bond profile k_i(z) and
L_{\{x,x+e_i\}}−K_{\{x,x+e_i\}}
=\epsilon_a k_i(a(x+e_i/2)),
with both arrays in MP9. Riemann sums give

$$
Q(K,L)\sim\epsilon_a^2a^{-3}
\sum_i\int k_i(z)^2\,dz.
\tag{MP22}
$$

If |\epsilon_a|a^{-3/2}→∞, the complete odd-record TV tends to one. At a nonzero finite limit of that ratio, MP21 gives a strictly positive lower bound. If the ratio tends to zero, these lower bounds alone say nothing about convergence of either microscopic or macroscopic laws.

## 6. Consequence for one attempted trace/divergence construction

The original shape/coupling response has a concrete decomposition:

$$
B_k-\mu_KB_k
=\underbrace{B_k-M_{K,k}}_{\text{conditional contact on the even spins}}
+\underbrace{M_{K,k}-\nu_KM_{K,k}}_{\text{actual retained action response}}.
\tag{MP23}
$$

The first term has zero insertion against every odd-spin observable. The second is unavoidable: MP15 bounds it uniformly below for every nonzero finite bond direction, including local trace and traceless directions. MP18–MP21 show that this distinction survives finite nonlinear coupling paths and is not just an infinitesimal ambiguity.

Consequently an actual nearest-neighbor metric source cannot be replaced by its bounded local DLR innovation while claiming the complete odd marginal is unchanged. Any attempt to identify it with only the previously constructed Weyl/translation contacts must still account for the retained source M. Iterating decimation changes the retained factor graph and conditional kernel; the same six-neighbor formula cannot be reapplied without a new proof.

There is also no contradiction with the second batch's exact series decoration. That operation leaves the old marginal unchanged by changing the graph and adding calibrated auxiliary spins while keeping the effective old couplings fixed. Here K and L are different effective couplings on the same original graph, precisely the component that such a conditional auxiliary gauge cannot remove.

These information bounds are microscopic. A source may have large complete-record TV and still have a small effect on fixed normalized spin smears. Such weak invisibility requires the appropriate signed source-insertion estimate; it does not follow from conditional centering or from an entropy calculation. The result therefore does not disprove conformal covariance, produce an Ising stress tensor, establish a fixed exponent, or identify any stress trace with M.

For the joint Ward problem, a genuine Q^a must match the retained metric response together with its linked divergence/source contacts. The conditional contact can be calibrated explicitly, but its removal does not pay that metric response. MP23 and the exact nonlinear budget identify the part that remains after this particular local projection.

### An explicit bounded local probe detects each original coupling

There is a constructive strengthening of the tangent identification. Fix K in MP9 and an even center x. Let

$$
J_x=D\phi((K_{\{x,y\}})_{y\sim x}),\qquad
G_x=J_x^*J_x .
$$

The derivative version of MP10 gives G_x≥γ_β²I. For the jth edge at x, take the high-degree Walsh polynomial χ_{x,j} whose coefficient vector is J_xG_x^{-1}e_j. It satisfies

$$
\mathbb E_{\rm unif}\chi_{x,j}=0,\quad
\mathbb E_{\rm unif}\chi_{x,j}q=0
\quad(\deg q\le2),\qquad
\mathbb E_{\rm unif}\!\left[
\chi_{x,j}\tanh h_{K,x}\sum_{y\sim x}k_{\{x,y\}}\sigma_y
\right]=k_{\{x,y_j\}} .
\tag{MP24}
$$

Its coefficient L² norm is at most |γ_β|^{-1}, so its pointwise norm is at most 4|γ_β|^{-1}, since the high-degree space has 16 basis monomials.

Let p_{K,x}(η|outside) be the actual conditional ν_K probability of the six-spin block N(x), given all other odd spins. Define on the original spin configuration

$$
\boxed{\quad
R_{x,j}(\sigma)
=\frac{\chi_{x,j}(\sigma_{N(x)})}
{64\,p_{K,x}(\sigma_{N(x)}\mid\sigma_{O\setminus N(x)})}.
\quad}
\tag{MP25}
$$

This is a bounded, explicit local spin observable: the conditional kernel uses only stars that meet N(x), hence only odd vertices at graph distance at most three from x. Also
||R_{x,j}||_\infty≤[16p_*^6|γ_β|]^{-1}.
The kernel has the explicit product-of-cosh form from §1; it is not an unknown conditional expectation over a macroscopic region.

Conditionally on the exterior odd record, the density in MP25 cancels the actual six-spin probabilities, leaving uniform Walsh pairing. Thus its conditional mean is zero. For M_{K,k}, every star centered elsewhere intersects N(x) in at most two spins and is killed by MP24. The one remaining star gives exactly the selected bond coefficient. Consequently

$$
\boxed{
\mu_K R_{x,j}=0,\qquad
\operatorname{Cov}_{\nu_K}(R_{x,j},M_{K,k})
=\operatorname{Cov}_{\mu_K}(R_{x,j},B_k)
=k_{\{x,y_j\}} .
}
\tag{MP26}
$$

In particular a single old nearest-neighbor bond response is detected with coefficient one, and all other bond directions with coefficient zero. This constructs finite local witnesses for the surviving metric response. The witness is a bounded higher-spin function obtained from a conditional inverse; it is not a nearest-neighbor pair stress tensor or a solution of the linked Ward divergence/trace problem.

## 7. Sources, verification and continuation

Repository rule AGENTS.md and the unit's ENTRY.md, input/problem.md and input/README.md were read completely at the beginning of this branch. AGENTS2 was not read; no other unit or existing main result was modified.

The following peer files were consulted read-only at commit dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef:

* [metric-pressure-response.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-pressure-response.md), blob fcfc1420c0bf9fe2a6a4f53d795db6b4a767b267. Read its checkerboard conditional formulas, weak-local-stability argument, and actual tilted/retained-law comparison, particularly MT2–MT5 and MT29–MT37. They establish prior scope and are not substituted for the proofs above.
* [metric-predictor-response.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-predictor-response.md), blob 84ebed7ba02a307205b3fb12d39a91d4fc56560d. Read its actual star prediction, MX17, the color conditionalization and strict second-contact bound MX21–MX27, and the scope of MX36–MX43. The special traceless scalar identity in MX17 agrees with MP6–MP7 under Σk=0. This note does not use its FKG, critical uniqueness, self-averaging, Gaussian limits, or inherited static stress bound as premises.

All model estimates in this note are proved above using exact finite conditional laws, Boolean polynomial coefficients, finite energy and elementary convexity. There is no imported exponent, conformal spectrum, operator matching or nonlocal stress primitive.

The completed [independent review](review-metric-source-projection.md) reconstructs the high-degree singular value in MP8; the secant argument in MP10; the 108-class conditional independence and preservation of high-degree coefficients in MP14; geometric interpolation versus physical coupling interpolation in MP16; the orientation and factors 1/2, 3 and 1/8 in MP18–MP20; and the conditional-density cancellation in the local probe MP25–MP26. The constants are deliberately explicit and nonoptimal.

[metric_source_projection.py](../check/metric_source_projection.py) was run successfully; [metric_source_projection.json](../check/metric_source_projection.json) records the result. At e^{2β}=2 it checks the six-spin coefficients and their exact Gram spectrum, and uses a twelve-vertex nearest-neighbor subgraph formed from two complete even stars sharing two odd neighbors. Its 4096 original configurations give 1024 actual retained records. Exact Fraction arithmetic verifies 12 positive LDL pivots after subtracting the stated Fisher lower bound, 13 full variance towers, 192 local-detector conditional centerings and the full 144-entry original-bond duality matrix. Nonlinear endpoint KL, chain rule, affinity and TV inequalities are additionally checked with 80-digit Decimal arithmetic; this portion is not interval certified. No critical coupling value or limiting-field assertion is inferred from the finite graph.
