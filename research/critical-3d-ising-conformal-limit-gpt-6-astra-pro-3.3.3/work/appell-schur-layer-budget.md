# Appell representatives and dimension-free finite-layer Schur budgets

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): adopted after the [complete coordinating proof review](review-appell-quintic-and-degree-response.md), with the [exact source audit](../input/quintic-chain-source-audit.md). Changes are limited to this banner and the explicitly recorded character repair, if any; scratch no-write statements and earlier research status describe the original frozen checkpoint. AP has a separate [complete non-author review](review-appell-schur-layer-budget.md). Its finite-layer factorial bound applies to every original q<1 class and all permitted internal pins; it does not prove a full degree tail.

2026-10-07 UTC. Ising 3.3.3. Scratch author: native/reflection investigator. This note gives a weaker, proved answer to the actual all-pinned mixed-block question: each fixed raw layer has an explicit dimension-independent upper bound. Its factorial growth does not give the reciprocal-series divergence needed for a Jackson tail. The finite upper argument is elementary and is written in full; it is not an application of DSS to a polynomial-squared change of measure.

## 1. Finite law, Poincaré input, and actual retained class

Let ν be a full-support law on {−1,1}ⁿ. For functions of spins, ∂ᵥ denotes the exact half difference with the other spins fixed:

\[
\partial_v f(\sigma_{-v})
=\frac{f(\sigma_v=1,\sigma_{-v})-f(\sigma_v=-1,\sigma_{-v})}{2}.
\tag{AP1}
\]

The rate-one-per-coordinate heat-bath Dirichlet form is

\[
\mathcal E_\nu(f)=\sum_vE_\nu\operatorname{Var}_\nu(f\mid\sigma_{-v})
=\sum_vE_\nu[(1-m_v^2)(\partial_vf)^2],
\qquad m_v=E_\nu[\sigma_v\mid\sigma_{-v}].
\tag{AP2}
\]

Assume a gap g>0, meaning Var_ν(f)≤g⁻¹𝔈_ν(f). Since 1−mᵥ²≤1, it follows that

\[
\operatorname{Var}_\nu(f)\le g^{-1}\sum_v\|\partial_vf\|_\nu^2.
\tag{AP3}
\]

For the application, fix a retained set T in the original finite zero-field nearest-neighbor Ising graph, or its fixed-site infinite-volume marginal, with original covariance majorant K and Σ_{j∈T\i}Kᵢⱼ≤q<1. The mask defining T is independent of the spins. Further pins may fix any subset of T with arbitrary signs. CR5–CR8 give a one-site TV-influence matrix bounded by the corresponding submatrix of K; both its row and column sums are at most q. The conditional mean bound still uses the original whole T row, including already pinned coordinates.

For clarity, the gap consequence used here can be recovered in finite dimension without a higher-order theorem. Couple two rate-one heat-bath chains by the same coordinate clocks and maximal couplings at updates. If their disagreement vector has coordinates dⱼ, an update at i creates a disagreement with probability at most Σⱼcᵢⱼdⱼ. Thus the expected Hamming distance contracts at rate at least 1−q by the column bound. The transition semigroup contracts the Hamming-Lipschitz seminorm by e^(−(1−q)t). Every nonconstant eigenfunction has a nonzero finite such seminorm, so every nonzero eigenvalue of the reversible heat-bath generator is at least 1−q. Its spectral decomposition proves AP3 with

\[
g=g_0=1-q,
\tag{AP4}
\]

uniformly for all those further pinned marginals. Full support makes the finite chain irreducible. This does not say its generator preserves raw degree.

## 2. Formal squarefree Appell coefficients

Introduce formal commuting variables z₁,…,zₙ and the power series

\[
Z(z)=E_\nu\prod_{v=1}^n(1+z_v\sigma_v),\qquad
\mathcal A(z,\sigma)=\frac{\prod_{v=1}^n(1+z_v\sigma_v)}{Z(z)},\qquad
A_S(\sigma)=[z_S]\mathcal A(z,\sigma),
\tag{AP5}
\]

where z_S=∏_{v∈S}zᵥ and [z_S] extracts its squarefree coefficient. Since Z(0)=1, its formal inverse exists. No analytic zero-free neighborhood, convergence radius, external-field inequality, or continuous-spin derivative is assumed. Powers zᵥ² that occur in the formal inverse cannot contribute to a squarefree coefficient.

Each A_S is a multilinear raw spin polynomial of degree at most |S| with leading monomial σ_S and all other terms of smaller degree. Also

\[
A_\varnothing=1,\qquad E_\nu A_S=0\quad(S\ne\varnothing),\qquad
\partial_v A_S=
\begin{cases}A_{S\setminus\{v\}},&v\in S,\\0,&v\notin S.\end{cases}
\tag{AP6}
\]

The expectation identity follows from E𝒜=1 as a formal series. For the difference identity, the numerator half difference at v is zᵥ∏_{u≠v}(1+zᵤσᵤ), while the denominator is independent of the spin argument. In its squarefree z_S coefficient, the explicit zᵥ forces every remaining factor to have zᵥ exponent zero. Setting zᵥ=0 then leaves exactly the coefficient defining A_{S\v}, for the same law ν. This is the exact discrete calculation; the denominator is not varied with the spin configuration.

These polynomials are centered, but are not asserted to be orthogonal across degrees or to minimize their raw coefficient classes.

For arbitrary real coefficients on distinct unordered d-subsets set

\[
p_b=\sum_{|S|=d}b_SA_S.
\tag{AP7}
\]

For d≥1 this is centered. AP3 and AP6 imply the recursion

\[
\begin{split}
\|p_b\|_\nu^2
&\le g^{-1}\sum_v\left\|\sum_{\substack{|S|=d\\v\in S}}
b_S A_{S\setminus\{v\}}\right\|_\nu^2\\
&\le g^{-1}u_{d-1}\sum_v\sum_{\substack{|S|=d\\v\in S}}b_S^2
=d g^{-1}u_{d-1}\sum_{|S|=d}b_S^2.
\end{split}
\tag{AP8}
\]

The induction starts with u₀=1 for constants; coefficients with missing labels are simply zero. This proves for every d≤n

\[
\boxed{\quad \|p_b\|_\nu^2\le u_d\sum_{|S|=d}b_S^2,
\qquad u_d=d!g^{-d}.\quad}
\tag{AP9}
\]

There is no dependence on n or the locations of observed spins. Only the same law's Poincaré constant is used at each induction step; no new conditional law or unknown higher gap is invoked inside this proof.

## 3. Complete highest-coefficient Schur upper bound

Let V_d be all raw spin polynomials of degree at most d and E_d=V_d⊖V_{d−1}. For each |S|=d define q_S=(I−P_{V_{d−1}})σ_S. The map

\[
Q_db=\sum_{|S|=d}b_Sq_S
\tag{AP10}
\]

is an isomorphism from the coefficient space onto E_d, by full support and uniqueness of multilinear expansion. Its Gram matrix is exactly the complete highest-degree Schur complement 𝕊_d after eliminating all lower raw degrees. The Appell p_b has the same top coefficient class as Σb_Sσ_S, so

\[
b^{\mathsf T}\mathbb S_db
=\inf_{L\in V_{d-1}}\left\|\sum_{|S|=d}b_S\sigma_S+L\right\|_\nu^2
\le\|p_b\|_\nu^2\le d!g^{-d}\|b\|_2^2.
\tag{AP11}
\]

This is a coefficient-Gram upper bound. It is not a lower bound for a heat-bath Dirichlet form on the whole raw flag.

For actual bounded-degree pair Ising graphs the previously proved DS theorem supplies the complementary lower bound, including observed marginals and arbitrary original spin pins. With original maximum degree D, couplings bounded by J_* and θ=1/2, its constant is

\[
c=2^{-(D+1)}e^{-2DJ_*},\qquad
c^dI\preceq\mathbb S_d\preceq d!g^{-d}I.
\tag{AP12}
\]

In the critical nearest-neighbor application D=6 and J_*=β_c, hence c=2⁻⁷e^(−12β_c). Pinning spins does not change the original degree or the bound on couplings. DS conditions on all hidden spins outside its finite auxiliary blocks, so its lower bound does not assume a sparse effective interaction graph for the observed marginal. This is the same allowed pin class as AP4.

## 4. From the coefficient metric to the exact drop frame

For each v define the coordinate index set I_v={S:|S|=d,v∈S}. Under Q_d, the span of these coefficient coordinates is precisely

\[
D_{v,d}=(V_{d-1}+M_vV_{d-1})\cap E_d,
\qquad M_vf=\sigma_vf.
\tag{AP13}
\]

Indeed a degree-d term of M_v times a degree-(d−1) raw polynomial must contain v; terms already containing v lose one degree. Conversely every σ_S with v∈S is M_vσ_{S\v}. Projection to E_d eliminates all the lower terms. This is the actual RA/DU drop subspace, not an arbitrary coordinate copy.

Take f=Q_dx. Orthogonal projection onto D_{v,d} solves the corresponding coefficient normal equations. Its exact energy and upper bound are

\[
\|P_{D_{v,d}}f\|_\nu^2
=(\mathbb S_dx)_{I_v}^{\mathsf T}
(\mathbb S_d)_{I_v,I_v}^{-1}(\mathbb S_dx)_{I_v}
\le c^{-d}\|(\mathbb S_dx)_{I_v}\|_2^2.
\tag{AP14}
\]

Every d-subset belongs to exactly d of the I_v. Summing AP14 and using 𝕊_d²≤u_d𝕊_d proves

\[
\boxed{\quad
\sum_vP_{D_{v,d}}\preceq a_d I_{E_d},\qquad
a_d=\min\left\{n,\frac{d\,d!}{(cg)^d}\right\}.
\quad}
\tag{AP15}
\]

The minimum with n uses only that each summand is an orthogonal projection. The dimension-independent alternative d·d!/(cg)^d is uniform over the retained class and all its permitted pins. In particular, on its second layer,

\[
\sum_vP_{D_{v,2}}\preceq\min\{n,4/(c^2g_0^2)\}I.
\tag{AP16}
\]

This finite all-pins statement does not replace the sharper already published unpinned ferromagnetic estimate 2(1+q)I from the paired-defect contraction.

One modest actual refinement is available. DSS's normalized pin bound implies, after arbitrary allowed pins, 0≤Cov_ν(σᵢ,σⱼ)≤Kᵢⱼ for i≠j; the diagonal variances are at most one. Indeed covariance equals the variance of σⱼ times its normalized half jump. Thus the covariance operator has norm at most 1+q. The d=1 Appell norm is consequently at most (1+q)∥b∥². Starting AP8 with this sharper first layer yields

\[
\mathbb S_d\preceq \widetilde u_d I,
\qquad \widetilde u_d=d!g_0^{-(d-1)}(1+q)\quad(d\ge1).
\tag{AP17}
\]

The same proof replaces AP15 by min{n,d·ũ_d/c^d}; for d=2 this gives min{n,4(1+q)/(c²g₀)}. Since (1+q)g₀=1−q²≤1, it is no larger than AP16. We do not use an entrywise comparison as a Loewner comparison: the scalar nonnegative majorant bounds the operator by applying the quadratic form to the coordinatewise absolute value of a vector.

## 5. A proved but rapidly growing mixed-block budget

Use the RA/RY operators Cᵥ=ΣᵢPᵢMᵥPᵢ₋₁, Bᵥ=ΣᵢPᵢMᵥPᵢ, Kᵤᵥ=[Cᵤ*,Cᵥ], and Nᵢ=ΣᵥCᵥCᵥ*|_{Eᵢ}. Multiplication remains tridiagonal under arbitrary pins. Since each CᵥCᵥ* is a contraction supported on Dᵥ,ᵢ, AP15 implies Nᵢ≤aᵢI. Put a₀=aₙ₊₁=0 for the zero spaces when they arise.

For h=(hᵥ)∈⊕ᵥEᵣ, the full creation Gram obeys
Σᵤ,ᵥ⟨hᵤ,Cᵤ*Cᵥhᵥ⟩≤aᵣ₊₁Σᵥ∥hᵥ∥². The reordered quadratic form has absolute value at most aᵣΣᵥ∥hᵥ∥², by the same two-term Cauchy bound as RY13. Finally
Kᵥᵥ=Cᵥ*Cᵥ−CᵥCᵥ* has operator norm at most one because the two positive terms sum with Bᵥ² to I. Subtracting its diagonal therefore gives

\[
\boxed{\quad
\sum_{u\ne v}\langle h_u,K_{uv}h_v\rangle
\le (a_{r+1}+a_r+1)\sum_v\|h_v\|^2.
\quad}
\tag{AP18}
\]

The total block matrix is self-adjoint even when the individual off-diagonal blocks are not. No Bᵥ term is silently removed after pins. One may also take the smaller of this bound and 2(n−1), since ∥Kᵤᵥ∥≤2. For r=0 the actual covariance majorant separately gives the much sharper L₀≤q.

Thus there is a proved nontrivial dimension-independent finite-layer RY8 input. It is factorial in r and is far too large for the desired all-layer conclusion. It does not prove an entrywise pair bound ∥Kᵤᵥ∥≤C Kᵤᵥ^(majorant), nor an O(log(r+2)) coordinate-block bound.

## 6. Why the argument stops short of the original tail requirement

The actual drop-frame budget with no n in its constant is
dᵢ=i·i!/(cg₀)^i (or its AP17 refinement). Its reciprocal series converges. Therefore the harmonic conditional induction from RY18 gives only a bounded limiting degree weight, and the product induction from RY19 does likewise. The finite-dimensional cap n in AP15 is useful near the last layer but supplies no dimension-independent divergence as n grows. This proof has not yielded a raw-degree Jackson tail or CP17.

The precise loss is visible in AP8: the ordinary Poincaré constant is used afresh at every degree, and each d-subset is differentiated d times. There is no justified division by d at that step. For a product law a true degree-d orthogonal polynomial has gap d, but that is additional flag structure absent from the present argument. The Appell polynomials are only convenient representatives, not that structure.

A small actual ferromagnetic example makes the nonorthogonality explicit. Take a center with three nearest-neighbor leaves, all edge couplings J>0, and observe the leaves. This is a finite induced nearest-neighbor star graph in Z³; it is only a finite algebraic check, not a critical infinite-model counterexample. Set t=tanh J. Leaf pair correlations equal t², so

\[
A_{123}=\sigma_1\sigma_2\sigma_3-t^2(\sigma_1+\sigma_2+\sigma_3),
\qquad E[A_{123}\sigma_1]=-2t^4\ne0.
\tag{AP19}
\]

The observed DSS majorant has off-diagonal entries t² and row 2t²; choosing 2t²<1/2 places it within the weak-dependence regime. Thus even there A₁₂₃ is not in E₃. Treating the Appell representatives as already raw-orthogonal, or inserting a degree-dependent heat-bath gap for them, would be unjustified. AP11 is valid precisely because it takes an infimum instead of making that identification.

Another rejected route was to use the HF field Hessian on p_h²ν_h as though it were the original Ising law with only a linear magnetic perturbation. Its optimizing polynomial changes with h, and its squared weight need not preserve that class. Nothing in AP5–AP18 uses that shortcut, or a presumed perfect-update algorithm with small expected reading depth.

## 7. Pins, random masks, exhaustion, and source boundary

All formulas AP5–AP18 are finite-dimensional and hold for each deterministic law with the displayed Poincaré and highest-Schur bounds. In the actual CR application, fix the spin-independent retained mask first, then any signs on any further subset of that same retained set. The unpinned coordinates inherit both the Dobrushin gap g₀ and DS's original bounded-degree c. No external hidden pin set is added to the CR class without separately verifying its row/gap hypothesis.

For fixed finite observed and pinned sets, free-box moments and pin-conditioned moments converge, with positive probabilities preserved by finite energy. Formal coefficients in AP5 involve only finitely many such moments. All fixed raw Gram matrices, their inverses, and projections converge. The inequalities and their constants therefore pass to the prescribed infinite-volume law on those fixed sets. This is not an assertion that arbitrary growing optimizers converge in a simultaneous volume/degree limit. For random spin-independent masks, fix each realized finite mask before applying the estimates; their constants do not depend on its size. Spin-dependent polynomial coefficients are not allowed by this convention.

The source record is:

- Own all-degree-top-schur.md, fixed commit 124453281b0ab0f722675717893e5a2ae3d5ed6f, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9, 12,242 bytes / 226 lines. This author reread the complete adopted proof immediately before this continuation. DS3 and DS13–DS15 give AP12 including all original pins and marginalization. Its complete prior non-author review retains its authorship; this reread is not an independent review of my earlier theorem.
- Own covariance-row-pruning.md at the recorded source checkpoint 73ca70965e348c913d0c0a171b408850c8f5e9bb, blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433, 22,312 bytes / 418 lines. Direct lines 1–185 were reread, including all CR1–CR13 and their proofs; only CR5–CR8 are premises here. The original DSS arbitrary-background normalized pin inequality retains its historical primary audit. No new full DSS proof audit is claimed.
- Frozen single-coordinate-raising-certificate.md, SHA256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c, blob 69a97935846aab190f7358c29a066ba088aaea87, all 165 lines reread. RA5 identifies the range used in AP13 and RA20 supplies the upper raising comparison. These elementary facts are also explained at their use here.
- Frozen raising-reordering-reduction.md, SHA256 b8e5d58fd52b6b596574d7261494824346bdf5ab4bfdbc67216a9fbf0011d5e7, blob af4189eb18131f8afc080ee3d5d43c4a230fc33a, all 287 lines reread. RY3–RY14 and RY18–RY20 fix the mixed-block identities and the actual reciprocal-series criterion. AP18 is explicitly rederived, not treated as a new form of the same conditional reduction.
- Frozen schur-field-hessian.md, SHA256 c4bed2d0cf1207b16ce042489adea2ff5a023648af9f38b2517e2e6ac299b9cb, blob a6cbd7654161569aa0bba18468a1538de6cf9610, all 119 lines reread. Its p_h² warning is scope context only, not an input to AP9 or AP15.

No numerical experiment is a premise. A preliminary unrelated numerical probe of quadratic Wick domination did not lead to a theorem and is not used here. The exact Appell recursion, coefficient metric projection and factorial powers carry the proof.

The new established finite outputs are AP9, AP11, AP15–AP18 and their all-pins actual application. The needed improvement from factorial degree growth to a frame whose reciprocal series diverges remains open. There is no positive critical fourth amplitude, full posterior sufficiency, fixed-power field law F, or special conformal conclusion in this note.
