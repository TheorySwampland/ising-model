# The original complete cubic mask on the square-root contact scales

2026-10-07 UTC. Ising 3.3.3. Author: native/reflection investigator. This is a self-contained continuation of the published SQ scale construction and BCU complete-cubic estimate, with the peer factorial bad-row argument as rederived in FA. Its complete non-author [review](review-square-root-scale-binder-cubic.md) and coordinating [joint review](review-square-root-geometry-and-cubic.md) passed; their labels are not proof premises.

The result keeps the original critical spin law, the full Gaussian bulk source and the original rational independent mask. It improves the Binder exponent to 2/3 and the scale remainder to R^(-1), uniformly over every positive strength up to one fixed constant, on the existing SQ sequence. It does not intersect that sequence with BCU's different strict susceptibility records.

## 1. Exact objects and statement

All spin expectations refer to the prescribed infinite-volume critical free, zero-field nearest-neighbor Ising state on Z³. Write G(x)=Eσ₀σₓ, q(r)=G(re₁), and χᵣ=Σ_{|x|∞≤r}G(x). At a real Gaussian width R≥1 define

\[
\begin{gathered}
w_x=e^{-|x|_2^2/(2R^2)},\qquad W=\sum_xw_x,\qquad X=\sum_xw_x\sigma_x,\\
F_x=E[X\sigma_x],\qquad \lambda=F_0,\qquad V=EX^2,\\
U(x_1,x_2,x_3,x_4)=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4}),\\
U_X(i,j,k)=\sum_xw_xU(x,i,j,k),\qquad D=-\kappa_4(X),\qquad\delta_R=D/(2V^2).
\end{gathered}
\tag{SB1}
\]

The fourth tensor is nonnegative, including repeated marks. In particular D>0 from its all-equal terms, and D≤2V² from EX⁴≥V². Thus 0<δ_R≤1. The full source is summable at every fixed R.

Independently of all spins select sites with the exact probabilities

\[
\pi_x=P(\xi_x=1)=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda},\qquad B=\{x:\xi_x=1\}.
\tag{SB2}
\]

All mask flags, including absence flags, are known. For a deterministic finite mask B let P_{d,B} be the actual spin-L² projection onto all raw monomials of degree at most d on B, reducing repeated spin powers by σᵢ²=1. Put

\[
\Delta_B=\|P_{3,B}X\|_2^2-\|P_{1,B}X\|_2^2,
\qquad \Delta_{R,\alpha}=E_B\Delta_B.
\tag{SB3}
\]

The mask is almost surely finite because Σπₓ≤αW/λ<∞. The annealed projections allow arbitrary measurable mask-dependent coefficients in the complete polynomial spaces. No site or feature is deleted.

**Theorem.** Take the deterministic unbounded sequence Rⱼ=⌊nⱼ/16⌋ supplied by SQ9–SQ14, after removing its finite initial segment and repetitions. There are constants C,α₀>0 and R₀<∞, depending only on the fixed model and the fixed SQ quasirecord constant, such that

\[
\boxed{\quad
0\le\frac{\Delta_{R,\alpha}}{\alpha^3V_R}
\le C\left(\delta_R^{2/3}+R^{-1}\right),
\qquad R\in\{R_j\},\ R\ge R_0,\quad 0<\alpha\le\alpha_0.
\quad}
\tag{SB4}
\]

The threshold R₀ and constant C are independent of α. In particular α=αⱼ may tend to zero arbitrarily fast. The source, its normalization and the complete mask in SB1–SB3 remain unchanged. This is a statement on the SQ radii, not all widths or an arbitrary prescribed subsequence.

## 2. What the SQ construction actually supplies

We restate the relevant derivation to fix its quantifiers. SQ uses the actual logarithmic bubble lower bound, from the already published Hardy argument,

\[
\mathcal B_n:=\sum_{|z|_\infty\le n}G(z)^2\ge c_H\log(2+n).
\tag{SB5}
\]

MMS gives q(|z|₁)≤G(z)≤q(|z|∞), with q nonincreasing. Let A(r)=(r+1)^(3/2)q(r). The shell count 24r²+2 gives
\(\mathcal B_n\le26\sum_{r\le n}A(r)^2/(r+1)\).
Consequently limsup A(r)≥√(c_H/26). Set a₀=½√(c_H/26). SQ chooses unbounded nⱼ and one fixed C_rec≥1 with

\[
A(n_j)\ge a_0,\qquad A(r)\le C_{\rm rec}A(n_j)\quad(0\le r\le n_j).
\tag{SB6}
\]

If A is unbounded, its successive running records work with C_rec=1. If A is bounded by A_*, choose infinitely many indices where A≥a₀ and take C_rec=A_*/a₀. No claim of infinitely increasing records is made in the latter case.

For R=⌊n/16⌋ and h=q(n), one has 16R≤n<16(R+1), and

\[
q(r)\le C_{\rm rec}h\left(\frac{n+1}{r+1}\right)^{3/2} (0\le r\le n),
\qquad h\ge a_0(n+1)^{-3/2}.
\tag{SB7}
\]

For every integer 0≤m≤R, summing the upper MMS shells gives
χ_m≤Ch(R+1)^(3/2)(m+1)^(3/2). On the R-cube, |z|₁≤3R≤n, so G(z)≥h. Thus

\[
\chi_R\asymp (R+1)^3h,\qquad
\frac{\chi_m}{\chi_R}\le C\left(\frac{m+1}{R+1}\right)^{3/2}\ (0\le m\le R),
\qquad \chi_R\ge cR^{3/2}.
\tag{SB8}
\]

These are consequences of SQ5–SQ14 alone. The contact theorem in later SQ sections is not an additional premise here. Neither the construction nor this proof requires these radii to be records for χ_n/n^(4/3).

On the R-cube the Gaussian weight is at least e^(-3/2). For r>R, axial monotonicity and SB7 at R give G(z)≤q(R)≤Ch. Since W≈R³, the inside/outside split proves

\[
\lambda\asymp\chi_R\asymp R^3h,\qquad \lambda\ge cR^{3/2}.
\tag{SB9}
\]

For r≤R, SB7 gives G(z)≤Ch(R/(1+r))^(3/2); this includes r=0 without omitting the onsite spin. For r>R use q(R)≤Ch. Hence the global normalized envelope is

\[
\frac W\lambda G(x-y)\le C k_R(x,y),\qquad
k_R(x,y)=\max\left\{1,\left(\frac R{1+|x-y|_\infty}\right)^{3/2}\right\}.
\tag{SB10}
\]

This envelope stays constant at large separation; it does not discard the tails of the original Gaussian source.

We also retain the actual infrared upper bound G(z)≤K/(1+|z|∞), with K enlarged to include z=0. It implies, uniformly in z,

\[
\lambda\le CR^2,\qquad \sum_xw_xG(z-x)^2\le CR.
\tag{SB11}
\]

Indeed, split at |z−x|∞=R. The inner sums are bounded using w≤1 and shells: Σ_{r≤R}(r+1)²/(r+1)≤CR² or Σ_{r≤R}(r+1)²/(r+1)²≤CR. On the outer part, the respective kernels are at most C/R or C/R², and Σw≤CR³. Take z=0 for λ.

The global Gaussian covariance calculation of GHSC2 gives

\[
0\le F_x\le\lambda,\qquad w_x\lambda\le F_x,\qquad
\lambda\sum_xw_x^2\le V\le\lambda W,\qquad V\asymp W\lambda.
\tag{SB12}
\]

For completeness, the positive finite covariance spectral measure and the positive periodized Gaussian Fourier series imply that F=G*w is positive definite, so |F_x|≤F₀. Evenness of G gives the exact lower formula
F_x=w_xΣ_yG(y)w_y cosh(x·y/R²)≥w_xλ. The two Gaussian sums are comparable to R³. No two-point asymptotic is used.

## 3. The same-source three-point square budget

The inherited finite-current fourth inequality, with repeated marks allowed, is

\[
0\le U(x_1,x_2,x_3,x_4)
\le2\min_{\text{three pairings}}G(x_a-x_b)G(x_c-x_d).
\tag{SB13}
\]

Positive source summation therefore gives U_X(i,j,k)≤2min(FᵢG(j−k),FⱼG(i−k),FₖG(i−j)). Put μₓ=wₓ/W, so μ is a deterministic probability mass with sup μ≤CR^(-3), and set d(i,j,k)=WU_X(i,j,k)/λ². By SB10–SB12,

\[
0\le d(i,j,k)\le C\max\left\{1,
\left(\frac R{1+\operatorname{diam}_\infty\{i,j,k\}}\right)^{3/2}\right\},
\qquad
\int d\,d\mu^{\otimes3}
=\frac D{W^2\lambda^2}
=2\delta_R\left(\frac V{W\lambda}\right)^2\le2\delta_R.
\tag{SB14}
\]

The exact first moment uses the same w on all four source legs. All label coincidences are present; μ-product sums here do not assert independence of spins.

For t above a fixed constant, d>t requires 1+diam<L_t, where L_t=R(C/t)^(2/3). If L_t<1 the event is empty. Otherwise fix i; both j and k lie within distance L_t of i, each with μ mass at most C(L_t/R)³. Consequently

\[
\mu^{\otimes3}(d>t)\le Ct^{-4},\qquad
\int_{d>T}d^2\,d\mu^{\otimes3}
=T^2\mu^{\otimes3}(d>T)+2\int_T^\infty t\mu^{\otimes3}(d>t)\,dt\le CT^{-2}.
\tag{SB15}
\]

This includes the all-coincident atom, whose maximal value has the same counting cutoff. The low part is at most T∫d≤2Tδ_R. Taking T=C₀δ_R^(-1/3), with fixed C₀ large enough, proves

\[
\int d^2\,d\mu^{\otimes3}\le C\delta_R^{2/3},\qquad
A_3:=\sum_{i,j,k}w_iw_jw_kU_X(i,j,k)^2
\le CW\lambda^4\delta_R^{2/3}.
\tag{SB16}
\]

No lower rate for δ_R enters. A formal zero-defect case would follow from positivity and the vanishing first moment.

## 4. Four labels: the repeated regression index remains integrable

We need an additional bound with every label collision retained:

\[
A_4:=\sum_{\ell,i,j,k}w_\ell w_iw_jw_kU(\ell,i,j,k)^2\le C\lambda^4.
\tag{SB17}
\]

Write e=(W²/λ²)U. SB10 and SB13 give e≤Cmin_matchings k_R(x_a,x_b)k_R(x_c,x_d). Take a minimum spanning tree on four labeled vertices with edge lengths 1+|x_a−x_b|∞, ordered t₁≤t₂≤t₃. Equal spatial locations still have different labels, with edge length one. The tree-exchange property says every direct edge has length at least each edge on its tree path.

There is a perfect matching whose two lengths are at least t₂ and t₃. If removal of a largest tree edge splits two/two, choose two cross edges, both of length at least t₃. In the one/three case, remove also a largest remaining edge, of length t₂, in the three-label part. Match its singleton across that second cut to one of the other two labels; match the remaining label to the original outside singleton. Thus, for k(t)=max(1,(R/t)^(3/2)),

\[
e^2\le Ck(t_2)^2k(t_3)^2.
\tag{SB18}
\]

Enumerating the finitely many labeled trees, integrating a root with μ mass one, then each child, proves for 1≤s≤r≤R

\[
\mu^{\otimes4}(t_2\le s,t_3\le r)\le C(s/R)^6(r/R)^3,
\qquad \mu^{\otimes4}(t_2\le s)\le C(s/R)^6.
\tag{SB19}
\]

In the first bound two child edges have length at most s and the third at most r. For the second bound only the two short forest edges are specified; each connected component has one unconstrained root. These counts include coincident labels.

In dyadic bins t₂≈s≤t₃≈r≤R, SB18–SB19 bound the contribution by
\((s/R)^{6-3}(r/R)^{3-3}=(s/R)^3\).
Sum over s≤r first: this is at most C(r/R)³. The remaining dyadic r sum is bounded. In particular the exponent 3−3=0 does not produce a logarithm after the required nested sum. If t₃≥R, use the second forest bound to sum t₂<R; if both are ≥R, the integrand is bounded. The terminal bins at length one cause no exception. Hence ∫e²dμ⁴≤C, and A₄=λ⁴∫e²dμ⁴ proves SB17.

## 5. Complete linear regression, Schur coercivity, and all mask collisions

Start with observations in an arbitrary finite deterministic window I. The good event is defined using the original infinite-state covariance:

\[
\mathsf G=\left\{\max_{i\in B}\sum_{j\in B\setminus\{i\}}G(i-j)\le q_0\right\},
\quad \eta=\tfrac12\operatorname{sech}^2(6\beta_c),\quad q_0=1-\eta/2<1.
\tag{SB20}
\]

Empty masks are good. For distinct sites, G(i−j)≤1−η: the single-site conditional mean has absolute value at most tanh(6β_c), and 1−tanh t≥½sech²t. This also follows from the inherited finite covariance bound.

On a good mask let C_B=G_B−I, b=G_B^(-1)F_B and Y=X−Σ_{ℓ∈B}b_ℓσ_ℓ. Although b may have either sign, |b|≤(I−C_B)^(-1)F_B by the nonnegative Neumann series. Hence |b_ℓ|≤λ/(1−q₀). For an unordered distinct triple S={i,j,k}, orthogonality of Y to all observed spins cancels every Wick pair term and gives

\[
r_S=E[Y\sigma_S]=-U_X(i,j,k)+\sum_{\ell\in B}b_\ell U(\ell,i,j,k).
\tag{SB21}
\]

The actual finite-graph all-degree Schur theorem DS15 at d=3 gives, after eliminating the entire observed linear space, S_{3,B}≥c₃I with c₃=2^(-21)e^(-36β_c). Spin-flip symmetry makes even degrees irrelevant to this odd target. Therefore

\[
\Delta_B=r^{\mathsf T}S_{3,B}^{-1}r\le c_3^{-1}\sum_{|S|=3}r_S^2,
\qquad 0\le\Delta_B\le V.
\tag{SB22}
\]

The Schur bound is for all coefficients simultaneously. It does not assume an optimizer coefficient budget. For fewer than three sites the increment vanishes.

Split the regression sum in SB21 into indices outside S and indices in S. Apply the three-term square bound. Only after the pointwise good-mask bound remove its indicator from the resulting nonnegative deterministic coefficient sums. The following expectations always use the original independent mask, rather than a law conditioned on being good.

First, the source contribution is bounded by

\[
\sum_{i,j,k\ {\rm distinct}}\pi_i\pi_j\pi_k U_X(i,j,k)^2
\le(\alpha/\lambda)^3A_3\le C\alpha^3V\delta_R^{2/3}.
\tag{SB23}
\]

Changing unordered to ordered triples only costs a constant. For each fixed distinct S, the outside bits are independent of the three feature bits, and

\[
E_B\left(\sum_{\ell\in (B\cap I)\setminus S}U(\ell,i,j,k)\right)^2
=\left(\sum_{\ell\in I\setminus S}\pi_\ell U(\ell,i,j,k)\right)^2
+\sum_{\ell\in I\setminus S}\pi_\ell(1-\pi_\ell)U(\ell,i,j,k)^2.
\tag{SB24}
\]

The mean is at most (α/λ)U_X(i,j,k) by the same original positive source. Including the λ² from the regression-coefficient envelope, its square contribution is at most Cα⁵Vδ_R^(2/3). The second term has a genuinely repeated outside index; keeping its single inclusion probability gives

\[
C\lambda^2\sum_{i,j,k\ {\rm distinct}}\pi_i\pi_j\pi_k
\sum_{\ell\in I\setminus S}\pi_\ell U(\ell,i,j,k)^2
\le C\lambda^2(\alpha/\lambda)^4A_4\le C\alpha^4\lambda^2.
\tag{SB25}
\]

The extension to all four-index sums in A₄ is made only after this expansion. In particular π_ℓ is never replaced by π_ℓ² on its repeated-index term.

For an index already inside S the exact spin identity gives U(i,i,j,k)=2G(i−j)G(i−k). Square the sum over its three possibilities using the finite three-term bound. The three selected feature sites keep only their three original probabilities. Using SB11,

\[
\begin{split}
C\lambda^2\sum_{i,j,k\ {\rm distinct}}\pi_i\pi_j\pi_k
\left(\sum_{\ell\in S}U(\ell,i,j,k)\right)^2
&\le\frac{C\alpha^3}{\lambda}\sum_iw_i
\left(\sum_jw_jG(i-j)^2\right)^2\\
&\le C\alpha^3WR^2/\lambda.
\end{split}
\tag{SB26}
\]

Combining SB22–SB26 yields, uniformly in I and every 0<α≤α₀,

\[
\frac{E_B[\mathbf1_{\mathsf G}\Delta_B]}{\alpha^3V}
\le C\left[(1+\alpha^2)\delta_R^{2/3}
+\alpha\frac\lambda W+\left(\frac R\lambda\right)^2\right].
\tag{SB27}
\]

This bound is for the complete original cubic optimum, not a selected cubic trial. There was no lower restriction on α anywhere in this good-mask calculation.

## 6. The factorial bad-row bound at every positive strength

We reproduce peer FB1–FB11, following FA's use in the unchanged Gaussian experiment. Let independent Bernoulli bits have Z=Σaⱼξⱼ with 0≤aⱼ≤1/s, EZ≤α, sh≥3 and α≤h/[2(e−1)]. Put bⱼ=e^(saⱼ)−1 and

\[
H_2=\prod_j(1+\xi_jb_j)-1-\sum_j\xi_jb_j
=e^{sZ}-1-\sum_j\xi_jb_j\ge0.
\tag{SB28}
\]

For finite index sets this is exactly the sum of all distinct-index terms of degree at least two. Since bⱼ≤(e−1)saⱼ, A:=Σpⱼbⱼ≤(e−1)sα. On Z≥h, the inequality 1+(e−1)x≤eˣ/2 for x≥3 gives H₂≥e^(sZ)/2. Independence gives EH₂≤eᴬ−1−A≤A²eᴬ/2. Thus

\[
P(Z\ge h)\le A^2e^{A-sh}\le(e-1)^2(s\alpha)^2e^{-sh/2}.
\tag{SB29}
\]

For countable indices, EZ<∞ implies Z<∞ almost surely. The nonnegative distinct-subset expansion of H₂ increases with finite exhaustions, while A<∞ bounds its first moment. Its limit equals SB28 because Σξⱼbⱼ≤(e−1)sZ<∞. This proves the same bound directly on the limiting threshold event; no incorrect union of finite non-strict threshold events is needed.

Set L=⌈R^(1/12)⌉, h=η/4, s=L/C₀ with C₀≥K fixed, and 0<α₀≤min(1,η/[16(e−1)]). For each potential root z let Z_z=Σ_{|x−z|∞>L}ξₓG(x−z). Its weights are at most 1/s and its mean is at most αF_z/λ≤α. The root bit ξ_z is absent, so it is independent of Z_z. One scale threshold independent of α ensures sh≥3. SB29 then gives P(Z_z>h)≤Cα²L²e^(-cL).

There are m=Σπₓ≤αW/λ expected selected roots. The probability that some selected root has at least two other selected sites in its L-ball is at most
C m(αL³/λ)²: count distinct root-neighbor-neighbor triples with their actual three probabilities. On the complement each selected root has at most one near neighbor, contributing at most 1−η. If also Z_z≤η/4 then its whole row is at most 1−3η/4<q₀. Union over selected roots, retaining ξ_z's factor, proves

\[
P(\mathsf G^c)\le C\alpha^3\left[
\frac{WL^6}{\lambda^3}+\frac{WL^2}{\lambda}e^{-cL}\right],
\qquad 0<\alpha\le\alpha_0.
\tag{SB30}
\]

This is valid for every finite observation window with the original probabilities and for the full mask. It is not a forced-root estimate and does not introduce a +3 prefactor. On bad masks use Δ_B≤V, rather than any regression or Schur-coefficient estimate.

## 7. Combining the budgets and the limit order

SB27 and SB30 prove the unsimplified estimate

\[
\frac{E_B\Delta_B}{\alpha^3V}
\le C\left[(1+\alpha^2)\delta_R^{2/3}
+\alpha\frac\lambda W+\left(\frac R\lambda\right)^2
+\frac{WL^6}{\lambda^3}+\frac{WL^2}{\lambda}e^{-cL}\right].
\tag{SB31}
\]

On the SQ sequence, W≈R³, cR^(3/2)≤λ≤CR² and L≈R^(1/12) give

\[
\alpha\lambda/W\le CR^{-1},\qquad
(R/\lambda)^2\le CR^{-1},\qquad
WL^6/\lambda^3\le CR^{-1},\qquad
\frac{WL^2}{\lambda}e^{-cL}\le CR^{5/3}e^{-cR^{1/12}}\le CR^{-1}
\tag{SB32}
\]

on one fixed tail, uniformly over 0<α≤α₀. This proves SB4 in every finite observation window, with constants independent of that window and of α.

Here is the ordered construction. At fixed R,α first keep magnetic and observation supports finite and take the free outer-volume limit. The finite inequalities SB13 and DS apply before that limit; the infinite-state covariance and probabilities used to define the mask and good event remain fixed. In a finite free box its covariance is entrywise bounded by G, so the original good rule is sufficient. Finite-site spin moments converge and the limiting Gram matrices have full support and are nonsingular. The finite-dimensional Schur and projection identities thus pass on fixed sites. Translation invariance, SQ and the Gaussian spatial estimates are used only in the original infinite state, not asserted for arbitrary finite free boxes.

Next remove the positive magnetic source cutoff at the fixed width. The omitted source is deterministically bounded by its ℓ¹ coefficient tail, so projection contraction passes the complete finite-window projection energies, uniformly in masks. The same source sums and fourth moments converge; all spatial budgets are then applied to the actual full Gaussian source in SB1.

Finally couple increasing observation windows to one full independent mask. Since Σπₓ<∞, the full realized set is finite almost surely and eventually equals its window restriction. Its polynomial spaces and the original-covariance good indicator then agree exactly. The increments are dominated by V, so dominated convergence passes SB31 to the complete full-mask quantity. Equivalently the joint prediction space is the direct sum over countably many finite masks; each maskwise optimal projection has energy at most V, which makes it admissible without any coefficient-moment assumption.

Only after these fixed-R,α passages does R run along the SQ sequence. Because the thresholds in the preceding estimates do not depend on α, the result applies to every schedule 0<α_R≤α₀, including schedules below R/λ_R and schedules tending to zero faster than every power or exponential. No uniform rate of outer-volume convergence or simultaneous box/scale limit is used.

## 8. Exact source attribution, inspection, and scope

The exact read objects are copied without changes in sources/, with hashes and reading ranges in sources/manifest.json. References to a commit below mean the immutable version at that commit, not necessarily its first publication commit.

| Input | Commit / Git blob | Direct inspection and mathematical use |
|---|---|---|
| Own square-root-plane-contacts.md | 995e3259167d8cbda3e8b6b28ae0d73178d0737a / 77a199ed444beac95363118679e9e1748b455c94 | Complete 245 lines; only SQ5–SQ14 used. Its logarithmic bubble/H2, MMS and quasirecord construction retain their original authorship and earlier primary audits. |
| Own review-square-root-plane-contacts.md | same commit / 5d845ba5555fd2cf83a6674e034d99c01c8c61fc | Complete 274 lines. Its source distinctions are retained; no new audit of its whole historical ADC chain is claimed. |
| Own binder-sensitive-full-mask-cubic.md | same commit / fe18197ec4188a365584950d4d4101d1eaa21055 | Complete 311-line fixed object. BCU's bulk three-point interpolation, four-point MST and complete Bernoulli regression expansion are reworked here with the SQ envelope. The later local continuation banner was separately diffed and changes no formulas. |
| Own gaussian-heat-scale-bridge.md | same commit / e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Direct lines 1–105, especially the complete GHSC2 global Gaussian covariance proof. Later heat and signed scale results are not premises. |
| Own full-mask-cubic-upper-budget.md | 84cedfb2533e6e1cd77379dfbbae4afabcc02dd3 / 870dc3eb7f17766d8f3598a15075a69361208fdd | Complete 357 lines. FC2 imports the original repeated-mark current inequality through NK; FC17 and its earlier primary sources supply the infrared upper bound. Full original-mask and ordered-limit conventions retained. |
| Own all-degree-top-schur.md | 124453281b0ab0f722675717893e5a2ae3d5ed6f / e22e910d7f158c69dfa4bef3f0b7822006c440e9 | Complete 226 lines reread by its author. Only the d=3 no-pin full marginal Schur bound is used, with the earlier independent review retained. This reread is not called a new non-author review. |
| Plain-pro Ising 3.3.1 full-mask-far-row-factorial-budget.md and review | 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735 / 9697bc826cd3bc51b40f279da1c8e077bfb47168; review 598be03f9ad443d352e9c6f6755f73c36b0c23da | Complete 277-line main and 168-line review. FB1–FB11's factorial remainder and root factor are fully reproduced in SB28–SB30. These mechanisms belong to that peer. |
| Own frozen strength-uniform-binder-cubic.md, FA | scratch SHA256 1a73639aaa38e07d79a1f6fa18a1f58366df1a799824e7c73087c070b0121d03 / Git blob 1addca65fd23b6675731b0f8ba7598402c1b319d | Complete 211 lines. Its combination of the factorial bound with the unchanged BCU good-mask estimate is explicitly credited; all steps used here are reconstructed, so no unpublished conclusion is assumed merely from its status. |

The exact SQ/GHSC objects were re-fetched read-only at 995e3259; the other published copies were identity-checked against their established pinned manifests. A construction-added terminal LF was removed only from the new scratch cache when required to reproduce the advertised Git blob. No source file, published text or prior frozen object was changed. No broad primary-paper re-audit beyond the ranges above is claimed.

The new combination is SB4 on the pre-existing SQ scales, with its weak-L⁴ exponent and improved scale budget. Its ingredients have the authorship just recorded. The proof does not import or presuppose the separate concurrent SQ spatial-energy manuscript.

If δ_R→0 on these same radii, SB4 forces Δ_{R,α_R}/(α_R³V_R)→0 for every permitted strength schedule. Conversely a separately proved positive lower bound on this normalized complete cubic gain on the same radii would force positive liminf δ_R there. No such lower bound is established here. The known Binder-dependent scalar lower trials remain compatible with this upper bound and with δ_R→0.

This is only the cubic sector above complete linear prediction. It gives no complete-posterior upper bound of cubic order, no raw-degree Jackson tail, no microscopic-boundary sufficiency or CP17, no positive critical fourth amplitude, no full-grid fixed-power spin-field law F, and no special conformal covariance. A prescribed Gaussianizing subsequence need not intersect the SQ sequence. The original non-Gaussian conformal-limit problem remains open.


## Publication and provenance

Ising 3.3.3 batch 40 adopts the complete frozen SB manuscript (375 lines; SHA-256 ae6ae977b07b9664f6d1dcb3377650cdf3ab1795a21e10d586e4f4a1f00a5ae3; Git blob bf436e9ff9c6bb6db0881937822c23a92a3a27cc). Only opening role/status, navigation and this provenance paragraph differ; no displayed formula or proof is changed. The [source audit](../input/sq-energy-source-audit.md), [exact manifest](../input/sq-energy-source-manifest.json) and [coordinating review](review-square-root-geometry-and-cubic.md) distinguish author, non-author and source reading. The historical frozen FA named in the source table has since been published, with only status/provenance changes, in [batch 38](https://github.com/TheorySwampland/ising-model/commit/73ca70965e348c913d0c0a171b408850c8f5e9bb); its same-source factorial proof remains the same. The positive actual amplitude, fixed-power complete field and full conformal covariance remain open.
