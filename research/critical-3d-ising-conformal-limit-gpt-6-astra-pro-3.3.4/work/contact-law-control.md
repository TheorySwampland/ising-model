# Deterministic contact noise and an exact response-preserving projection

Date: 2026-10-07, research batch 9. Author: bond-law branch. **Status: [passed independent non-author review](review-contact-law-control.md), including CL38a.**

The model is the prescribed zero-field, infinite-volume free, nearest-neighbor critical Ising state on the cubic lattice. This note does not prove uniform integrability of the original contact field's square, a full Gaussian law for that field, or any part of the unresolved non-Gaussian conformal-limit conclusion for the magnetic field.

There is nevertheless an actual probability-and-response improvement. A fixed periodic family of finite double-site conditional projections splits the contact field into a residual and an innovation. The innovation converges along **all real scales**, in the strong Schwartz distribution space and in all finite mixed moments, to a Gaussian white noise with one deterministic positive coefficient. Its prelimit conditional characteristic function converges in L1 uniformly against bounded observables measurable outside the chosen blocks. At a fixed positive reflection gap, the innovation is **exactly null in the actual OS quotient**. Subtracting it therefore preserves every separated linear response and the entire OS class of the original source, while removing a quantified ordinary contact variance.

The square-uniform-integrability question is reduced exactly to the residual conditional mean. A second disjoint translated block family proves that the first residual still has strictly positive prelimit contact variance. No assertion that iterating such projections removes all contact is made.

## 1. Input and source identity

Write
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\tfrac12\{B_i(x)+B_i(x-e_i)\},\qquad
P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3,\qquad Q=PK,
\]
\[
\mathcal Q_N(h)=N^{-3/2}\sum_x h(x/N)^{\mathsf T}Q(x),
\quad h\in\mathcal S(\mathbb R^3;\mathbb R^3),\quad N\ge1.
\tag{CL1}
\]
Here and below N may be real. Cubic symmetry gives EQ=0. For a Schwartz vector h set
\[
p_{r,m}(h)=\max_{|\alpha|\le m}\sup_u(1+|u|)^r
                 |\partial^\alpha h(u)|.
\]

The actual inputs used are finite-set DLR, ferromagnetic FKG, native reflection positivity, and
\[
G(x)\le C(1+|x|)^{-1},\qquad
\operatorname{Var}Q(a)\le C_Q\|Pa\|_{\ell^2}^2.
\tag{CL2}
\]
For the identification of the remaining *prelimit* contact variance, use the already independently audited HQ theorem:
\[
\left|\operatorname{Cov}(Q(a),Q(b))
       -\kappa\langle Pa,Pb\rangle_{\ell^2}\right|
\le C_H D(Pa)^{1/2}D(Pb)^{1/2},
\quad
D(a)=\sum_{x,j}|a(x+e_j)-a(x)|^2.
\tag{CL3}
\]
For Schwartz samples this gives
\[
\mathbb E[\mathcal Q_N(h)\mathcal Q_N(g)]
=\kappa\langle Ph,Pg\rangle_{L^2}+O_{h,g}(N^{-2}).
\tag{CL4}
\]
Finite cutoff, the l2 bound, Dirichlet convergence, and symmetric-cell quadrature justify the Schwartz extension exactly as in peer CN47. Local proofs and their limits are in [hq-audit.md](hq-audit.md) and [bond-source-limit.md](bond-source-limit.md), read here including their failure scope.

The following peer files were read in full at fixed commit [52d694c8b02206c991d8d7483f129b8eeddcbb41](https://github.com/TheorySwampland/ising-model/commit/52d694c8b02206c991d8d7483f129b8eeddcbb41). Their reviews were inspected in addition to, rather than in place of, the main proofs.

| Source | Git blob | Adopted role |
| --- | --- | --- |
| [3.3.5 contact-noise.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/contact-noise.md) | d319652762f371858d590d2e95cde9566a701be0 | Full CN1–CN47. Periodic two-site block geometry, coefficient collection, finite-energy lower bound, conditional characteristic-function expansion, and the previous abstract Gaussian factor are credited here. |
| [3.3.5 review-contact-noise.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-contact-noise.md) | 63a0a8f83becb030f07b82f07c99119bc35a02c3 | Complete review, including its warning that bounded second moments do not pass the covariance equality to a law limit. |
| [3.3.5 energy-descendant.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/energy-descendant.md) | b5a69773b10d975155fff02f5374173393ccc9fd | Full ED1–ED52; exact bond source convention, full energy spectrum, finite-range improvement and response scope. The stronger energy spectrum is not needed in the new proof once (CL2) is supplied by our audited HQ. |
| [3.3.5 review-energy-descendant.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-energy-descendant.md) | 088fcfdf1d162c8dbe673d868ebd4f6215d6e510 | Full independent review. The main file's old conditional-HQ wording in its middle section is read together with its updated header and review. |

The new argument below replaces the possibly random covariance parameter in the previously extracted Gaussian mixture by a deterministic one. It also constructs one common prelimit random field for all Schwartz tests and proves exact separated-response preservation. These are distinct from merely reusing the covariance limit (CL4).

## 2. A local covariance comparison without a sublattice ergodicity assumption

For a real cylinder function f, let
\[
c_x(f)=\tfrac12\operatorname{osc}_x(f),
\]
where the oscillation holds every other spin fixed and takes the largest difference over the two values of spin x. Set
\(L_f=\sum_xc_x(f)\sigma_x\). Both L_f+f and L_f-f are increasing functions of the spins. For another real cylinder g, FKG applied to the two pairs
\[
(L_f+f,L_g-g),\qquad (L_f-f,L_g+g)
\]
and then added gives
\(\operatorname{Cov}(f,g)\le\operatorname{Cov}(L_f,L_g)\).
The two pairs with the same signs give the opposite lower bound. Thus
\[
\boxed{
|\operatorname{Cov}(f,g)|
\le\sum_{x,y}c_x(f)c_y(g)G(x-y).
}
\tag{CL5}
\]
The zero-field mean of each spin is zero. This argument uses no monotonicity of f or g and no association claim for the bond variables themselves.

Finite-volume ferromagnetic Ising weights satisfy the FKG lattice condition; association of increasing cylinder functions passes the free exhaustion. The standard primary theorem is [Fortuin–Kasteleyn–Ginibre, Commun. Math. Phys. 22 (1971), 89–103](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf). Only association and the elementary four-function comparison above are used; no mixing theorem is imported from a summary.

If f and g are translates of fixed bounded local functions, (CL2) and their finite supports give
\[
|\operatorname{Cov}(f\circ\tau_x,g\circ\tau_y)|
\le C_{f,g}(1+|x-y|)^{-1}.
\tag{CL6}
\]
For small separations the bound is absorbed in the constant. This supplies the required mixing on every periodic sublattice directly. It does not infer sublattice ergodicity from ergodicity under all translations. No general even-observable \(r^{-2}\) claim is used.

One weighted consequence will recur. Let T_i be any fixed finite collection of bounded local functions, and let the real deterministic coefficients satisfy
\[
|a_{N,z,i}|\le C N^{-3}(1+|b_{z,i}|/N)^{-8},
\quad b_{z,i}=12z+a_i,
\tag{CL7}
\]
with the three fixed offsets used below. For any finite subset of these centers, (CL6) gives
\[
\operatorname{Var}\sum_{z,i}a_{N,z,i}T_i\circ\tau_{b_{z,i}}
\le C'N^{-1}.
\tag{CL8}
\]
To see the exact dimension factor, replace the finite sublattice sums by full lattice upper bounds. For \(w_N(x)=(1+|x|/N)^{-8}\),
\[
\sum_xw_N(x)\le CN^3,
\qquad
\sup_x\sum_y\frac{w_N(y)}{1+|x-y|}\le CN^2.
\]
The second inequality splits distances at N: the near part is at most
\(\sum_{|r|\le N}(1+|r|)^{-1}\le CN^2\),
and the far part is at most \(N^{-1}\sum_yw_N(y)\).
Multiplication by \(N^{-6}\) proves (CL8). Signed coefficients are retained until this variance estimate.

## 3. One finite projection for every Schwartz test

Use the peer's fixed geometry
\[
a_0=0,\qquad a_1=4e_0,\qquad a_2=8e_0,
\qquad b_{z,i}=12z+a_i,
\qquad E_{z,i}=\{b_{z,i},b_{z,i}+e_i\}.
\tag{CL9}
\]
Different blocks have endpoint distance at least three. In particular no Hamiltonian edge, and no nearest-neighbor observable edge, joins two of them. Define the common finite set
\[
I_N=\{(z,i):|12z|_\infty\le N^2,\ i=0,1,2\},
\qquad S_N=\bigcup_{(z,i)\in I_N}E_{z,i},
\qquad\mathcal F_N=\sigma(\sigma_x:x\notin S_N).
\tag{CL10}
\]
It has \(O(N^6)\) vertices, but is finite at each scale. The enlarging cutoff is chosen once, independently of h. For any fixed compact physical test support, all active periodic blocks lie in I_N at sufficiently large N; Schwartz tails outside this region can be estimated uniformly.

For every Schwartz vector h define on the original probability space
\[
\mathcal M_N(h)=\mathbb E[\mathcal Q_N(h)\mid\mathcal F_N],
\qquad
\mathcal E_N(h)=\mathcal Q_N(h)-\mathcal M_N(h).
\tag{CL11}
\]
These are single random linear distributions, not separately selected conditional means for different tests. For example, one may define their sampled coefficients by conditioning each bounded Q(x) on the same sigma-field; absolute Schwartz summability then interchanges the sum and conditional expectation. The coefficients are uniformly bounded for fixed N, so their sample paths are tempered distributions.

Put k=Ph. The exact coefficient of the physical positive edge from x to x+e_j in (CL1) is
\[
g_{N,j}(x)=\tfrac12N^{-3/2}
     \{k_j(x/N)+k_j((x+e_j)/N)\}.
\tag{CL12}
\]
For a selected block e=E_{z,i}, let P_{N,e}(h) be the sum of these physical edge terms over every edge touching that block, each edge counted once. Every such term involves only the two block spins and their nearest outside neighbors. Collecting all remaining, purely external edges into C_N(h) yields
\[
\mathcal Q_N(h)=C_N(h)+\sum_{e\in I_N}P_{N,e}(h),
\]
\[
\mathcal E_N(h)=\sum_{e\in I_N}\xi_{N,e}(h),
\quad
\xi_{N,e}(h)=P_{N,e}(h)
             -\mathbb E[P_{N,e}(h)\mid\mathcal F_N].
\tag{CL13}
\]
The possibly infinite outside sum C_N is absolutely convergent and F_N-measurable. Every other sum in (CL13) is finite.

Finite-set DLR on S_N gives conditional independence of its double-site blocks. Their conditional law is exactly the corresponding two-site DLR law, depending only on that block's nearest outside neighbors. In particular
\[
\mathbb E[P_{N,e}(h)\mid\mathcal F_N]
=\mathbb E[P_{N,e}(h)\mid\sigma(\sigma_x:x\notin e)].
\tag{CL14}
\]
The right side is a bounded function of a fixed finite neighborhood of e. It is not a nonlocal function of all spins exposed by the conditioning.

For each fixed h, uniformly over the outside configuration and the selected block center b,
\[
|\xi_{N,e}(h)|
\le C p_{4,0}(h)N^{-3/2}(1+|b|/N)^{-4}
=:d_{N,e}(h),
\]
\[
\sum_e d_{N,e}(h)^2\le Cp_{4,0}(h)^2,
\quad
\sum_e d_{N,e}(h)^3\le Cp_{4,0}(h)^3N^{-3/2},
\quad
\sum_e d_{N,e}(h)^4\le Cp_{4,0}(h)^4N^{-3}.
\tag{CL15}
\]
The weighted lattice sums have order \(N^3\) despite the larger set I_N. This is why the common cutoff at spatial radius \(N^2\) is harmless for all Schwartz tests.

## 4. The deterministic conditional covariance

For the reference block E_i={0,e_i}, let
\[
A_{i,j}=\sum_{\substack{e\cap E_i\ne\varnothing\\
                       \operatorname{dir}(e)=j}}B_e,
\qquad
T_{i,j\ell}=
\operatorname{Cov}(A_{i,j},A_{i,\ell}\mid\sigma_{E_i^c}).
\tag{CL16}
\]
There are eleven distinct touching edges: three in direction i and four in each other direction. The matrix T_i is a bounded, positive semidefinite function of the ten outside neighbor spins. Thus its entries are fixed local cylinder functions, to which (CL5)–(CL8) apply.

Define the deterministic matrix
\[
\mathsf C=12^{-3}\sum_{i=0}^2\mathbb E T_i.
\tag{CL17}
\]
It commutes with all permutations of the coordinate labels: a coordinate permutation sends E_i to E_{\pi i} and the physical directional edge sum A_{i,j} to A_{\pi i,\pi j}; the actual state is invariant. Every real symmetric matrix with this permutation invariance is of the form aI+b times the all-ones matrix. Consequently there is one deterministic scalar tau such that
\[
P\mathsf C P=\tau P.
\tag{CL18}
\]
For any nonzero u perpendicular to the all-ones vector,
\[
\tau=
\frac{1}{12^3|u|^2}
\sum_{i=0}^2\mathbb E\operatorname{Var}
 \left(\sum_j u_jA_{i,j}\,\middle|\,\sigma_{E_i^c}\right).
\tag{CL19}
\]
This coefficient is specified by actual finite-cylinder conditional expectations in the fixed critical state, independently of the scale sequence.

The conditional two-site Gibbs density relative to the uniform four-state law is at least \(\eta=e^{-24\beta_c}\). This conservative bound follows because at most twelve Hamiltonian edges touch the two spins. Conditional on their neighbors, the function in (CL19) has the form
\(u_i st+a s+b t\). The three Walsh functions st,s,t are orthogonal under the uniform law. Minimizing over the constant used to center the function gives
\[
\operatorname{Var}\left(\sum_j u_jA_{i,j}\mid\sigma_{E_i^c}\right)
\ge e^{-24\beta_c}u_i^2.
\]
Therefore
\[
\boxed{\quad \tau\ge v_0:=12^{-3}e^{-24\beta_c}>0.\quad}
\tag{CL20}
\]
This lower-bound mechanism is the one already used in peer CN19–CN25. The assertion that the full limiting conditional covariance is deterministic and scalar is the additional conclusion here.

For Schwartz h,g let
\[
V_N(h,g)=\mathbb E[\mathcal E_N(h)\mathcal E_N(g)\mid\mathcal F_N].
\tag{CL21}
\]
By conditional independence it is a sum of the block conditional covariances. Taylor expansion of the exact edge coefficients (CL12) around the block center b gives, with k=Ph and l=Pg,
\[
V_N(h,g)=N^{-3}\sum_{(z,i)\in I_N}
  \sum_{j,\ell}k_j(b_{z,i}/N)l_\ell(b_{z,i}/N)
        T_{i,j\ell}\circ\tau_{b_{z,i}}+R_N(h,g),
\]
\[
\|R_N(h,g)\|_\infty\le C_{h,g}N^{-1}.
\tag{CL22}
\]
Indeed each coefficient differs from \(N^{-3/2}\) times its central profile value by
\(C N^{-5/2}p_{4,1}(h)(1+|b|/N)^{-4}\).
The conditional covariance error for one block is at most
\(C_{h,g}N^{-4}(1+|b|/N)^{-8}\), and its sum is \(O(N^{-1})\). Boundedness of the spins makes this a deterministic bound for every outside configuration.

Taking expectation, the translated sublattice Riemann sums in (CL22) converge with error \(O(N^{-1})\). For the cutoff at \(|12z|_\infty\le N^2\), the missing physical tail begins at radius comparable to N and is smaller than that error by the Schwartz weight. Equations (CL17)–(CL18) identify the limit. The centered part of (CL22) has variance \(O(N^{-1})\) by (CL8). Thus
\[
\boxed{
\|V_N(h,g)-\tau\langle Ph,Pg\rangle_{L^2}\|_{L^2}
\le C_{h,g}N^{-1/2},
}
\]
\[
\mathbb E V_N(h,g)
=\tau\langle Ph,Pg\rangle_{L^2}+O_{h,g}(N^{-1}).
\tag{CL23}
\]
This proves local self-averaging with a sufficient rate. It does not need a stronger even-cylinder covariance theorem or an assumed ergodic theorem on the sublattice.

## 5. Conditional Gaussian approximation and all moments of the innovation

For a real centered variable xi with |xi| at most d, convexity between the endpoints -d,d gives
\(\mathbb E e^{t\xi}\le\cosh(td)\le e^{t^2d^2/2}\).
Apply this conditionally to the independent block terms (CL13). Equation (CL15) yields
\[
\boxed{
\mathbb E[e^{t\mathcal E_N(h)}\mid\mathcal F_N]
\le \exp(Ct^2p_{4,0}(h)^2),\qquad t\in\mathbb R.
}
\tag{CL24}
\]
In particular every fixed moment of every fixed Schwartz test is uniformly bounded, and so are all finite mixed absolute moments by Holder. This estimate applies to the innovation, not to Q_N or its conditional mean.

For a finite family h_1,...,h_d and t in R to the d, apply the block Taylor expansion to their linear combination. The characteristic factors and Gaussian factors all have absolute value at most one, so the difference of the two finite products is bounded by the sum of their individual Taylor remainders. The sums of the third absolute moments and squared variances are controlled by (CL15). Hence
\[
\left|
\mathbb E\left[e^{i\sum_a t_a\mathcal E_N(h_a)}\mid\mathcal F_N\right]
-\exp\left[-\tfrac12\sum_{a,b}t_at_bV_N(h_a,h_b)\right]
\right|\le C_{h,t}N^{-3/2}.
\tag{CL25}
\]
Combining this with (CL23), and using the Lipschitz bound of exp(-x/2) for nonnegative x, gives
\[
\boxed{
\left\|
\mathbb E\left[e^{i\sum_a t_a\mathcal E_N(h_a)}\mid\mathcal F_N\right]
-\exp\left[-\tfrac\tau2
       \left\|\sum_a t_aPh_a\right\|_{L^2}^2\right]
\right\|_{L^1}
\le C_{h,t}N^{-1/2}.
}
\tag{CL26}
\]
Equivalently, the expectation of the difference after multiplication by **any** F_N-measurable complex Z_N with |Z_N| at most one obeys this bound. This is an explicit moving-sigma-field assertion. It does not assume a pre-existing full-field coupling or infer an independent factor merely from a characteristic-function modulus.

Both M_N and E_N have the same type of uniform Schwartz second-moment control as Q_N:
\[
\mathbb E|\mathcal M_N(h)|^2\le\mathbb E|\mathcal Q_N(h)|^2,
\qquad
\mathbb E|\mathcal E_N(h)|^2\le\mathbb E|\mathcal Q_N(h)|^2
\le Cp_{4,0}(h)^2.
\tag{CL27}
\]
Here the second inequality is conditional variance decomposition, not the triangle inequality. The common strong-topology tightness proof can be retained explicitly: for the three-dimensional Hermite operator with eigenvalues \(\lambda_\nu=2|\nu|+4\), the Schwartz seminorm of a Hermite basis function is at most \(C\lambda_\nu^3\). Thus the expected squared norm in the negative fifth Hermite space is bounded by
\(C\sum_{\nu\in\mathbb N^3}\lambda_\nu^{-4}<\infty\).
Its balls are relatively compact in the negative sixth Hermite space, which embeds continuously in strong \(\mathcal S'\). Markov's inequality supplies common compact containment. This is the argument checked in peer CN9–CN11 and its review, applied to the two actual linear fields defined in (CL11).

Equation (CL26) identifies every finite-dimensional subsequential law of E_N as the same centered Gaussian field. Tightness and uniqueness of the Schwartz characteristic functional therefore prove
\[
\boxed{
\mathcal E_N\ \Longrightarrow\ W_\tau
\quad\text{along all real }N\to\infty
\quad\text{in strong }\mathcal S',
}
\qquad
\mathbb E[W_\tau(h)W_\tau(g)]
=\tau\langle Ph,Pg\rangle_{L^2}.
\tag{CL28}
\]
The same holds for **every finite mixed moment** of real Schwartz tests: (CL24) supplies uniform moments of order larger than the product degree, while (CL28) supplies the joint law limit. This full law-and-moment result concerns the constructed innovation field E_N.

For every convergent subsequence of the tight residual field M_N, (CL26) with
\(Z_N=\exp(i\sum_b s_b\mathcal M_N(g_b))\)
proves
\[
(\mathcal M_N,\mathcal E_N)
\Longrightarrow(Y,W_\tau),\qquad W_\tau\ \text{independent of }Y.
\tag{CL29}
\]
Consequently each Q_N law limit has a representation Y+W_tau with **this deterministic coefficient** and with Y itself a law limit of the explicit original-space conditional projection. The construction is stronger than an unspecified Gaussian covariance mixture. It does not identify Y.

## 6. Joint independence from a normalized magnetic law

Consider any normalization lambda_N and magnetic variables
\[
\Phi_N(f)=\lambda_N\sum_xf(x/N)\sigma_x,
\qquad N^3\lambda_N^2\longrightarrow0.
\tag{CL30}
\]
An existing magnetic law subsequence is still a premise whenever a limiting magnetic field is mentioned. The microscopic condition (CL30) includes \(cN^{\Delta-3}\) for \(\Delta<3/2\), and the previously certified block-variance normalization. This same microscopic coefficient budget is already the mechanism of peer CN35–CN38; it is not a new claim of existence of a spin law.

Condition on the common F_N. Only the finite selected blocks remain random. Their independence, bounded spins, and the full Schwartz lattice-square sum give
\[
\mathbb E\left[
|\Phi_N(f)-\mathbb E[\Phi_N(f)\mid\mathcal F_N]|^2
\,\middle|\,\mathcal F_N\right]
\le C\lambda_N^2\sum_x|f(x/N)|^2
\le Cp_{4,0}(f)^2N^3\lambda_N^2.
\tag{CL31}
\]
The total number \(O(N^6)\) of selected sites is not used as a bound for a Schwartz-weighted sum. This avoids losing the desired microscopic coefficient condition.

Replace each finite magnetic test by its F_N-conditional mean inside a joint characteristic function, with error bounded by the square root of (CL31). Then apply (CL26), including any finite residual tests in the F_N-measurable factor. Every joint law subsequence therefore satisfies
\[
(\Phi_N,\mathcal M_N,\mathcal E_N)
\Longrightarrow(\Phi,Y,W_\tau),
\qquad
W_\tau\ \text{independent of the entire pair }(\Phi,Y).
\tag{CL32}
\]
This is a single full-distribution independence statement, obtained from finite joint characteristic functions plus tightness. It is not inferred from zero odd-even covariance. It also does not supply mixed-moment convergence for Y or for the original Q_N without the separate needed uniform integrability.

## 7. Exact separated response and the actual OS quotient

By (CL14), every block innovation satisfies
\[
\boxed{
\mathbb E[\xi_{N,e}(h)H]=0
\quad\text{for every integrable }H
\text{ measurable with respect to }\sigma_{e^c}.
}
\tag{CL33}
\]
For the displayed expectation, bounded xi and integrable H suffice. If H is centered this is also a covariance statement. It holds at every scale, before any limiting argument.

In particular, let h be compactly supported at a fixed positive physical distance from any chosen native reflection plane. For sufficiently large N, every active block in (CL13), and its entire neighbor set used by the conditional mean, lie strictly in the positive lattice half-space. This uses the fixed support of the touching-edge expansion: a block with nonzero coefficient lies only a bounded number of lattice steps from the sampled support. The cutoff S_N, including its many inactive blocks, causes no extra dependence, because of the local identity (CL14).

Thus Q_N(h), M_N(h), and E_N(h) are all actual finite positive-half cylinder functions. They are centered. For any positive-half cylinder F, its reflected observable theta F depends on no spin of an active positive block. Summing (CL33) gives
\[
\mathbb E[(\theta F)\mathcal E_N(h)]=0.
\tag{CL34}
\]
Every constituent function is in the actual reflection-positive algebra. Taking F equal to E_N(h) gives its squared OS norm exactly zero; taking F equal to Q_N(h), M_N(h), or any other positive cylinder gives
\[
\boxed{
[\mathcal M_N(h)]_\theta=[\mathcal Q_N(h)]_\theta,
\quad
\|\mathcal M_N(h)\|_\theta^2
=\|\mathcal Q_N(h)\|_\theta^2,
\quad
(F,\mathcal M_N(h))_\theta=(F,\mathcal Q_N(h))_\theta.
}
\tag{CL35}
\]
Continuity extends this pairing identity to the completed OS space. More directly, (CL33) also gives exact equality of ordinary pairings with any negative-half L2 observable, since it is measurable outside each active block and all functions here have finite second moments.

The selected periodic geometry need not be invariant under the chosen reflection. Reflection is used only after the local conditional orthogonality is established, and the fixed physical gap ensures disjointness of the appropriate block interiors and reflected supports. There is no simultaneous product of different native transfer operators.

The same identities hold for the unnormalized source after multiplying every term by \(N^{3/2}\). Hence this procedure removes an actual microscopic contact noise while keeping the exact source's separated *linear* response. The residual is a weighted sum of bounded local functions of the actual spins; it is generally not itself a linear nearest-neighbor bond source. Exponentiating it would change the coupling model, and (CL33) does not assert equality of finite tilts or of all higher responses. This differs from the peer's exact bond re-anchoring identity, which preserves the entire random variable.

The known raw OS squared norm remains O(N) for symmetric sources: (CL35) preserves it exactly and does not improve that upper bound. It also cannot make a response nonzero if the original source's response is zero. The Gaussian noise just constructed is entirely invisible to the separated reflection pairing, in the prelimit actual model as well as in its white-noise limit.

## 8. The remaining contact variance is explicit and strictly positive

Conditional centering gives ordinary orthogonality for all real Schwartz h,g:
\[
\mathbb E[\mathcal M_N(h)\mathcal E_N(g)]=0.
\tag{CL36}
\]
Together with (CL4) and (CL23), this proves
\[
\mathbb E[\mathcal E_N(h)\mathcal E_N(g)]
=\tau\langle Ph,Pg\rangle+O_{h,g}(N^{-1}),
\]
\[
\boxed{
\mathbb E[\mathcal M_N(h)\mathcal M_N(g)]
=(\kappa-\tau)\langle Ph,Pg\rangle+O_{h,g}(N^{-1}).
}
\tag{CL37}
\]
Initially this only proves tau at most kappa. The following finite second family gives a stronger and useful check.

Translate every selected block by 4e_1, retaining the same finite index set I_N, and define F'_N and E'_N by the analogous conditional projection. Different blocks across the two families still have endpoint distance at least three. To verify this, first consider their second coordinate modulo twelve: the unshifted endpoints have coordinates 0 or 1, while the shifted ones have 4 or 5, with minimum cyclic separation three. All three-dimensional distances are at least this number. Within each family the earlier geometry remains valid.

Conditioning outside their **finite union** therefore leaves all blocks independent, and no touching-edge polynomial involves an interior spin from another block. The innovation for the union is exactly E_N+E'_N. In particular E_N and E'_N are ordinarily orthogonal, and the union conditional mean is orthogonal to both. By translation invariance the second family's conditional-variance limit is the same tau. Consequently
\[
\operatorname{Var}\mathcal Q_N(h)
\ge\operatorname{Var}\mathcal E_N(h)
  +\operatorname{Var}\mathcal E'_N(h).
\]
For a nonzero trace-free h, take the prelimit variance limits to obtain
\[
\boxed{
\kappa\ge2\tau,\qquad
\kappa-\tau\ge\tau\ge12^{-3}e^{-24\beta_c}>0.
}
\tag{CL38}
\]
The same conditional-characteristic-function proof applied to the union shows that (E_N,E'_N) converges to two independent white noises of intensity tau, jointly independent of any limiting union residual. Thus the first residual contains a further actual extractable contact component. This finite observation does not give arbitrarily many disjoint families, nor any justified infinite projection procedure that removes all kappa.

**Corollary for every first-residual law.** Fix any existing subsequence with \(\mathcal M_N\Rightarrow Y\). The union conditional mean is tight by its L2 contraction. On a further subsequence it converges to a field Z jointly with the two innovations; the same conditional characteristic function argument makes the limiting noises independent of the entire Z. Since the exact first residual is the sum of the union conditional mean and the second innovation, its fixed law is
\[
Y\stackrel{\rm law}=Z+W'_\tau,
\qquad W'_\tau\text{ independent of }Z,
\]
\[
\boxed{
\tau\|Ph\|_{L^2}^2
\le\operatorname{Var}Y(h)
\le(\kappa-\tau)\|Ph\|_{L^2}^2,
\qquad h\in\mathcal S(\mathbb R^3;\mathbb R^3).
}
\tag{CL38a}
\]
Uniform L2 bounds pass the zero means by first-moment uniform integrability and pass finite second-moment upper bounds by Portmanteau. These facts, together with independence, give the lower variance bound. They do not assert second-moment equality or square uniform integrability. In particular every first-residual law is nonzero, while the further field Z remains unidentified.

In particular M_N is not yet a purely noncontact stress field. What has been obtained is a *response-preserving* residual with a quantitatively smaller ordinary contact coefficient. Ordinary covariance of a residual law limit Y is only bounded above by (kappa minus tau) times the L2 form unless the missing square uniform integrability is supplied.

## 9. An exact reduction of uniform integrability

For each fixed Schwartz h, (CL24) gives uniform moments of E_N(h) of every finite order. Therefore
\[
\boxed{
\{\mathcal Q_N(h)^2\}_N\text{ is uniformly integrable}
\quad\Longleftrightarrow\quad
\{\mathcal M_N(h)^2\}_N\text{ is uniformly integrable}.
}
\tag{CL39}
\]
One elementary proof uses Q_N=M_N+E_N and the inequality
\[
|x+y|^2\boldsymbol1_{\{|x+y|>R\}}
\le4|x|^2\boldsymbol1_{\{|x|>R/2\}}
   +4|y|^2\boldsymbol1_{\{|y|>R/2\}}.
\]
If one summand is below the threshold and the other is above it, the latter controls both; if both are above it, the displayed estimate follows from the squared triangle bound. Apply it in both directions. Likewise, for each fixed p greater than two,
\[
\sup_N\|\mathcal Q_N(h)\|_p<\infty
\quad\Longleftrightarrow\quad
\sup_N\|\mathcal M_N(h)\|_p<\infty.
\tag{CL40}
\]
Here bounded real-scale intervals cause no problem: absolute summability and bounded spins bound these sampled variables deterministically on every such interval.

For any finite family of tests, square uniform integrability for their individual projections also controls every mixed second product, by uniform absolute continuity and Cauchy–Schwarz. If it is established, (CL4) and (CL37) then pass their respective covariance equalities to each joint law limit. Even that would not identify the entire law of Y or Q. The present note does not establish (CL39)'s right-hand condition.

The missing condition is real. As an abstract calibration, fix \(0<a\le1\), let W be a centered Gaussian of variance tau independent of Z_n, and let Z_n take the values \(\pm n\) with probability \(a/(2n^2)\) each and be zero otherwise. Then
\[
X_n=W+Z_n\Longrightarrow W,\qquad
\mathbb E X_n^2=\tau+a,
\quad
\mathbb E[Z_n^2\boldsymbol1_{\{|Z_n|>R\}}]=a
\quad(n>R).
\tag{CL41}
\]
There is an exact independent Gaussian with deterministic covariance, a uniform characteristic-function modulus bound, and bounded second moments, yet the second moment loses a. This example is not Ising and is not asserted to preserve the DLR, periodic finite-range, or response properties above. It only prevents the logical step from the Gaussian innovation to residual square uniform integrability.

## 10. Screened routes and the next actual input

The quadratic-form route was screened against the primary [Adamczak–Kotowski–Polaczyk–Strzelecki, arXiv:1809.03187v1](https://arxiv.org/html/1809.03187v1), §2.1, assumption (2.3), Theorem 2.2 and its quadratic Example 2.5. Its concentration theorem assumes a strictly contracting Dobrushin row sum. For the nearest-neighbor coupling convention in that paper, the interior row sum is \(6\beta_c\). The elementary high-temperature self-avoiding-path bound gives \(\beta_c\ge\operatorname{arctanh}(1/5)>1/6\). Indeed there are at most \(6\cdot5^{n-1}\) self-avoiding paths of length n from a vertex, so connection to a distant boundary vanishes when \(5\tanh\beta<1\). The cited row-sum hypothesis is therefore unavailable at the actual critical point. This does not disprove a special anisotropic quadratic estimate; it prevents importing that theorem unchanged.

Taking absolute values in a spin-product expansion also loses the directional cancellation already at second order: the ordinary unsigned bond kernel bounded by \(r^{-2}\) has a restricted row sum O(N), giving only O(N) for the normalized quadratic form. An eight-spin Wick expansion without an additional signed cancellation cannot be asserted to preserve the HQ l2 budget. No actual-spectator comparison withdrawn in an earlier batch is reinstated here.

The complete two-site conditional law does provide uniform sub-Gaussian moments, but only for the innovation. The residual conditional mean is a weighted sum of bounded local functions of the exposed exterior, whose collective law remains correlated. Bounded second moments and the new self-averaged conditional variance do not control its rare tails. Finite repeated projections may produce further exact OS-null Gaussian pieces, as (CL38) shows, but a uniform control of the remaining conditional mean or of an admissible large-block iteration is still an additional theorem.

The positive result of this branch is therefore the actual construction (CL10)–(CL13), deterministic conditional covariance (CL23), full-scale Gaussian innovation law with all moments (CL24)–(CL28), joint magnetic independence under the explicit microscopic condition (CL30), exact OS and separated-response preservation (CL33)–(CL35), and the residual variance/UI interface (CL37)–(CL40). All of these retain the original state and finite conditional sets. None proves the original contact field entirely Gaussian, the magnetic field non-Gaussian, a finite stress norm, a Ward identity, or special conformal covariance.
