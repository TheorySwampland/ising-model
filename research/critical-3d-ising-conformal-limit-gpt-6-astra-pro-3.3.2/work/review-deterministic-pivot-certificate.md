# Independent review of the deterministic weighted pivot certificate

Unit **Ising 3.3.2**, research continuation 28, 2026-10-07 UTC. This is a non-author review of FI12–FI16 in the frozen frontier intake. The reviewer did not supply that derivation. Only scratch files were written; no unit, remote ref or Forum content was changed.

## 1. Decision and scope

**The deterministic weighted certificate ceiling passes.** With fixed source profiles and one fixed valid constant in the specified two-hub majorant, every nonnegative deterministic pivot vector in the stated class produces a quadratic lower certificate at most

\[
C'\frac{\chi_R^2}{R^6}\le C''R^{-2}.
\]

The constant is uniform over the pivot vector, including its support size, individual weight magnitudes and dependence on the scale or fixed correlation data. This conclusion concerns the output of the specified product-seed/majorant calculation. It is not an upper bound on the actual standardized fourth deficit.

Two scope points should remain explicit in any canonical statement:

1. HU is stated for four fixed nonnegative smooth compactly supported profiles, each positive on a cube, with pairwise disjoint supports. The displayed FI proof does not use their separation, but a full Gaussian-source conclusion is not obtained simply by citing HU.
2. A deterministic vector rho is fixed before sampling the four source marks as well as the currents. A function of the sampled marks is a different object: the four independent source sums no longer factor into the product of four fields in FI12–FI14.

These do not invalidate FI12–FI16 with its literal fixed-vector interpretation. They prevent a silent enlargement of the theorem.

I read the complete intake for context, and completely read CL, TH, HU and the additionally fetched hub-current-bound.md. The review decision covers FI12–FI16, the product seed and two-hub inputs they use, normalization, limiting order and constant uniformity. It does not certify the intake's all-degree Schur or heat-bath discussion; the underlying DS and RJ files were not newly read for this task.

All external repository sources are pinned at 124453281b0ab0f722675717893e5a2ae3d5ed6f. The additional hub-current-bound.md was fetched through the GitHub connector at that exact pin and its complete-byte Git blob agrees with the saved full tree.

| Read file | Bytes | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| Frontier intake, FI12–FI16 target | 17963 | 307e7dadea3ad8b8f74f785e3d684bbc8f521d6d | 0e72fb0db608e1a6b7f46e3a50b6b1067974c5d4df7720fc0c48057001721088 |
| CL: current-localization.md | 12496 | 6474e76899df1989d1ba200a30d3453a69f452e6 | 1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243 |
| TH: two-hub-switching.md | 11475 | 4ef629b37cfe47771fe551b2ddcfe45e24b28e12 | fa17c5e9ef6d673bd6c59c498d3c29c968c33f26a3a94d0a32f8cc851546fa72 |
| HU: hub-occupation-upper.md | 4570 | fcb9f7d4f31434ce450f19203ff104cdba454f5a | 11f1a39e9c52b9cf2437190372181945b56afad211fce9e091c58463013e522d |
| HB: hub-current-bound.md | 15154 | 6e3b71add0248e9dd9e5d5c5da88e7701cd6cdca | 7d89642e74ae7c0990bed2ba2562bc1c10344226964594f584b8c31353804d56 |

The first three sources are in research/critical-3d-ising-conformal-limit-defect/work/current-localization.md and its msg/two-hub-switching.md and msg/hub-occupation-upper.md; HB is msg/hub-current-bound.md in the same unit. Exact local copies and identities are recorded in batch28-weighted-review-bindings.json and batch28-hub-current-bound-source.json.

I additionally reread the own gaussian-dilation-sign-diagnostics.md through its source/covariance estimates (2.3)–(2.6), to identify precisely the retained MMS and sliding susceptibility comparison used below. The native-capacity input read in batch 27 also states their needed direction. No new primary-paper reading is claimed in this review. GHS, the finite zero-field sixth-Ursell sign, MMS and the critical infrared/sliding statements are the named retained inputs. In particular, I do not claim that the frontier intake author's fresh primary readings were performed again by this reviewer.

## 2. Source normalizations and probability law

Fix R first. In a finite free graph containing all supports, let

\[
M_i=\sum_x w_i(x)\sigma_x,\qquad
F_i(z)=\langle M_i\sigma_z\rangle,\qquad
C_{ij}=\langle M_iM_j\rangle,\qquad V_i=C_{ii}.
\]

Each source is nonzero and nonnegative. In the critical scaling application, w_i(x)=b_R f_i(x/R), where b_R>0 and the four profiles are fixed. For sufficiently large R the positive cubes ensure V_i>0. Put

\[
V_*=\sqrt{V_1V_2V_3V_4},\qquad
\mathcal Q=-\kappa(M_1,M_2,M_3,M_4),\qquad
D_s=C_{12}C_{34}.
\]

The Q used by CL samples all four ordered source coordinates with weights proportional to

\[
\prod_{i=1}^4w_i(x_i)\,G(x_1,x_2)G(x_3,x_4),
\]

then two independent currents with sources x_1 triangle x_2 and x_3 triangle x_4. It contains no extra vacuum current. Let E_4 be the event that the four physical source locations lie in one component. Repeated marked occurrences are retained while current source sets cancel modulo two.

When D_s>0 the finite positive collision measure is

\[
\mathfrak m_\Lambda(\cdot)
=D_s^\Lambda Q_\Lambda(\cdot\cap E_4),\qquad
\mathfrak m_\Lambda(1)=\mathcal Q^\Lambda/2.
\tag{WR1}
\]

Its one- and two-pivot occupation masses are exactly the source-smeared quantities \(\mathcal T_z^\Lambda\) and \(\mathcal T_{zw}^\Lambda\). The unnormalized definition also covers degenerate source pairs. In the prescribed connected critical lattice with nonzero nonnegative sources the relevant pair covariances are positive on an outer-box tail.

The standardized deficit in FI12 is

\[
\delta_{\rm hub}=\mathcal Q/V_*.
\tag{WR2}
\]

For four copies of one source this is its Binder deficit \(3-\langle M^4\rangle/\langle M^2\rangle^2\). The physical two-current collision probability for that identical-source experiment is \(\delta_{\rm hub}/2\). The older own notation \(\delta=B/2\) must not be substituted into FI15 without adjusting this factor.

No positive lower comparison for D_s/V_* is needed: D_s cancels through the collision measure before the quadratic constraint is normalized. This is relevant when the distinct source supports are separated.

## 3. Independent reconstruction of the seed and the finite upper input

CL's switching changes the source split to az and bcdz. The first current then forces a-to-z connectivity. The source-monotonicity input is applied only with a target set containing the first source set, namely {a,z}; it is not general monotonicity of increasing double-current events. The complete-component factorization on a nonconnection event has exterior density

\[
G_{az}(H\setminus C)/G_{az}(H)\le1,
\]

or the corresponding canceled-source ratio. GKS gives the direction.

Under either compared ensemble, the component of z contains an even number of the second current's source occurrences. Thus the sum of the three indicators for b,c,d connecting to z is exactly 1+2 times the indicator that they all connect. This identity counts repeated occurrences, including marks that cancel from the source set. Summing the three one-connection comparisons therefore gives the all-four comparison used by CL. It does not invoke double-current FKG.

The conditional GHS step at sigma_z=+ gives

\[
U_4(b,c,d,z)+2G_{bz}G_{cz}G_{dz}\le0.
\]

For repeated labels, a pinned constant has zero third cumulant and a repeated unpinned variable gives \(-2\langle\sigma_v\rangle_+\operatorname{Cov}_+(\sigma_v,\sigma_w)\le0\). Continuity of the unnormalized expression handles zero source partitions. Consequently CL's all-label seed is valid:

\[
\mathcal T_z^\Lambda\ge \prod_{i=1}^4F_i^\Lambda(z).
\tag{WR3}
\]

For a fixed nonnegative pivot vector rho, its contraction is

\[
L_\rho^\Lambda:=\sum_z\rho_z\prod_iF_i^\Lambda(z)
\le\mathfrak m_\Lambda(N_\rho),\qquad
N_\rho=\sum_z\rho_z1_{\{z\leftrightarrow x_1\}}.
\]

Cauchy–Schwarz in the positive finite measure WR1 then gives exactly

\[
2(L_\rho^\Lambda)^2
\le \mathcal Q^\Lambda
\sum_{z,w}\rho_z\rho_w\mathcal T_{zw}^\Lambda.
\tag{WR4}
\]

This establishes the factor two in FI15. The left side uses a lower bound for the true first occupation moment; replacing it by that lower bound is in the correct direction.

TH's upper input, before generic pointwise estimates, is

\[
2\mathcal T_{zw}^\Lambda
\le \sum_{ij\mid k\ell}\mathcal F_{ij}^\Lambda(z,w)
\mathcal F_{k\ell}^\Lambda(z,w)
+(G_{zw}^\Lambda)^2\mathcal Q^\Lambda
+G_{zw}^\Lambda\sum_i
\left[F_i^\Lambda(z)q_{\widehat i}^\Lambda(w)
+F_i^\Lambda(w)q_{\widehat i}^\Lambda(z)\right].
\tag{WR5}
\]

I checked its underlying finite partition identity and response expansion in the complete TH source. The exact identity includes two nonnegative unwanted partition masses, D_{zw} and H_{zw}; discarding them yields an upper bound. The sixth-Ursell sign is used to upper-bound the bond response by the shifted-fourth terms. No derivative sign is assumed. In particular, an upper Wick bound is not inserted into a negatively signed six-point moment.

TH explicitly handles repeated source and hub labels. At z=w, the bond observable is constant, its covariance and response vanish, and T_{zz}=T_z. The term G_{zz}^2 Q/2 supplies the needed diagonal bound. There is no reason to exclude the diagonal in weighted sums.

The elementary finite inequalities used next are

\[
0\le\mathcal F_{ij}(z,w)
\le F_i(z)F_j(w)+F_i(w)F_j(z),\qquad
0\le q_{\widehat i}(w)\le2C_{jk}F_\ell(w)
\tag{WR6}
\]

for any pairing of the three remaining source entries into j,k and ell. They follow from GKS and the four-point switching bound before nonnegative source summation.

## 4. The normalized field bound and uniform constants

HU's normalized input is

\[
\sup_zF_i(z)^2\le K_i^2\alpha_RV_i,\qquad
\alpha_R=\chi_R/R^3,\qquad
C_{ij}\le\sqrt{V_iV_j}.
\tag{WR7}
\]

Here and in the following critical estimates the spin moments are those of the prescribed infinite critical free state. The constants K_i depend on the fixed profiles and model, not on R, b_R, rho or the volume index.

The positive-cube proof can be reconstructed directly. Restrict both source sites to an inner cube of a positive plateau. Every displacement in a smaller cube has at least c_i R^3 permissible starting sites, so

\[
V_i\ge c_i b_R^2R^3\chi_{\lfloor c_i'R\rfloor}.
\]

The retained fixed-ratio instance of
\(\chi_L\le C(L/K)^2\chi_K\) compares the latter susceptibility from below with a constant multiple of chi_R. Only that direction is used.

For the field supremum, enclose the fixed compact support in a cube of diameter C_i R and bound its weights by C_i b_R. If z is within a fixed larger cube, sum the correlation over displacements in a cube of radius C_i'R and use the fixed-ratio susceptibility comparison. If z is outside that larger cube, every relevant displacement has length at least a fixed multiple of R. MMS and axial monotonicity give

\[
\sup_{\|y\|_\infty\ge cR}G(y)\le C_c\chi_R/R^3;
\]

this is proved by comparing G(y) to all correlations in a smaller cube of volume comparable to R^3 and summing. Since the total source mass is at most C_i b_R R^3, the far-pivot contribution is also at most C_i b_R chi_R. Thus

\[
\sup_zF_i(z)\le C_i b_R\chi_R.
\]

Combining the upper field and lower variance bounds proves WR7. The supremum is over all lattice pivots, not merely the observation window. The source separation required in HU's statement is not used in this normalization argument or in WR3–WR6.

For an explicit uniformity check, choose \(K\ge1\) with \(K_i\le K\) for all four profiles. Then every pairing product in WR5 is at most

\[
4K^4\alpha_R^2V_*.
\]

There are three pairings. Every term \(F_i(z)q_{\widehat i}(w)\) is at most \(2K^2\alpha_RV_*\), and there are eight such terms including the exchanged pivots. After division by two, one may therefore take any fixed

\[
C\ge\max\{1/2,\ 6K^4,\ 8K^2\}
\tag{WR8}
\]

in the bound

\[
\limsup_{\Lambda\uparrow\mathbb Z^3}\mathcal T_{zw}^\Lambda
\le C\left[G_{zw}^2\mathcal Q+
(\alpha_R^2+\alpha_RG_{zw})V_*\right]
\tag{WR9}
\]

after the prescribed volume passage. WR9 is a spin-expression upper bound on the finite-volume limsup; it does not assert convergence of an infinite-current two-hub event.

The product seed also has the uniform pointwise bound

\[
\prod_iF_i(z)\le C_0\alpha_R^2V_*,
\qquad C_0=\prod_iK_i.
\tag{WR10}
\]

These explicit choices explain why one C and one C_0 work for every admissible deterministic rho. The C in the certificate is fixed once the majorant is fixed. Choosing a new scale- or weight-dependent smaller bound would require a new estimate and would not be the same certificate.

## 5. Weighted contraction and order of limits

Take a nonzero nonnegative vector rho with finite support. Within FI's stated setting its support lies in a deterministic window of diameter at most K_Omega R, with K_Omega fixed. No normalization such as sum rho=1 and no bound on max rho is needed.

At fixed R, freeze the four finite source supports, this pivot support, and the values of rho before taking a containing free-box exhaustion. The vector may have been chosen using the fixed scale and deterministic critical spin correlations. It is unchanged as the box grows in the stated proof. All finite spin moments on the right of WR5 converge. All sums are finite.

Write, using the limiting critical covariance,

\[
R_\rho=\sum_z\rho_z,\quad
A_\rho=\sum_{z,w}\rho_z\rho_wG_{zw}^2,\quad
B_\rho=\sum_{z,w}\rho_z\rho_wG_{zw},
\]
\[
H_\rho=\alpha_R^2R_\rho^2+\alpha_RB_\rho.
\tag{WR11}
\]

Multiply the finite upper bound by rho_z rho_w, sum, and pass its finite spin expressions. Nonnegativity of every multiplier is essential. WR8–WR9 give

\[
\limsup_{\Lambda\uparrow\mathbb Z^3}
\sum_{z,w}\rho_z\rho_w\mathcal T_{zw}^\Lambda
\le C(A_\rho\mathcal Q+H_\rho V_*).
\tag{WR12}
\]

The finite source moments give \(L_\rho^\Lambda\to L_\rho\), \(\mathcal Q^\Lambda\to\mathcal Q\), and \(V_*^\Lambda\to V_*>0\). Combining WR4 with the nonnegative finite limsup bound proves

\[
2L_\rho^2\le
C\mathcal Q(A_\rho\mathcal Q+H_\rho V_*).
\tag{WR13}
\]

No limit of an individual connectivity event is needed. The construction does not appeal to the one-sourced-plus-vacuum Q_N from batch 27, or identify a canonical infinite adaptive current history.

The R-window assumption gives the unweighted comparison with HU when rho is identically one on the window. However the weighted estimates WR10–WR13 retain A_rho and B_rho exactly and never use a bound on the window's diameter. Thus that assumption causes no hidden dependence of C on the shape or concentration of rho within FI's class. Enlarging the declared pivot class beyond finite support, or changing source cutoffs with the current volume, should be stated and proved separately.

## 6. Root algebra and its ceiling

Let \(\ell_\rho=L_\rho/V_*\) and use delta_hub from WR2. WR10 gives

\[
0\le\ell_\rho\le C_0\alpha_R^2R_\rho.
\tag{WR14}
\]

The diagonal \(G_{zz}=1\) and nonzero rho imply
\[
A_\rho\ge\sum_z\rho_z^2>0,\qquad
H_\rho\ge\alpha_R^2R_\rho^2>0.
\]

Normalization of WR13 yields

\[
C(A_\rho\delta_{\rm hub}^2+H_\rho\delta_{\rm hub})
\ge2\ell_\rho^2.
\tag{WR15}
\]

The left side is increasing for nonnegative delta_hub. The best lower number obtained by solving this one constraint is therefore its nonnegative root,

\[
r_\rho
=\frac{\sqrt{H_\rho^2+8A_\rho\ell_\rho^2/C}-H_\rho}
{2A_\rho}
=\frac{4\ell_\rho^2}
{C\left(\sqrt{H_\rho^2+8A_\rho\ell_\rho^2/C}+H_\rho\right)}.
\tag{WR16}
\]

The rationalization, the factor 8 under the square root and the factor 4 in the numerator are correct. Since the square root is at least H_rho, WR14 gives

\[
0\le r_\rho
\le\frac{2\ell_\rho^2}{CH_\rho}
\le\frac{2C_0^2}{C}\alpha_R^2
=\frac{2C_0^2}{C}\frac{\chi_R^2}{R^6}.
\tag{WR17}
\]

Finally the actual critical infrared bound gives chi_R at most C_IR R^2 for R at least one, hence the R^{-2} upper ceiling. Integer parts in the definition of the susceptibility and positive cubes only change constants. The argument uses all sufficiently large scales, with no selected-radius or pure-power hypothesis.

Multiplying rho by any positive scalar multiplies R_rho and ell_rho linearly and A_rho, B_rho, H_rho quadratically. The root is invariant. This confirms that arbitrarily large individual weights cannot evade WR17. The zero vector is assigned the trivial zero certificate separately; the rationalized expression would otherwise have a zero denominator.

The argument establishes

\[
\delta_{\rm hub}\ge r_\rho,\qquad
\sup_{\rho\text{ in the specified class}}r_\rho
\le C'\alpha_R^2\longrightarrow0.
\]

It does not establish \(\delta_{\rm hub}\le C'\alpha_R^2\). A small guaranteed lower bound leaves a larger actual deficit fully possible. WR12 remains the particular upper majorant for the finite-box two-pivot mass; WR17 does not become an additional bound on that actual mass.

## 7. Precisely excluded extensions

**Full Gaussian sources.** The HU source theorem read here is a compact-source theorem. At each fixed R a full Gaussian is summable, and the own source estimates suggest the analogous normalized field bounds, but one still has to arrange source cutoffs, spin-moment convergence and the ordered limsup argument. Nothing in this review labels that extension as already supplied by HU or silently changes the two-original-current collision measure into an augmented-component law.

**Random or source-mark-dependent weights.** The factorization \(L_\rho=\sum_z\rho_z\prod_iF_i(z)\) requires rho to be a fixed vector for the independent four-source sums. If rho depends on sampled source coordinates, current geometry or spins, it cannot simply be pulled outside those sums and expectations. CL's unconditional fixed-pivot inequality is not a conditional inequality for a revealed current record. A separate valid conditioning or change-of-measure identity would be needed. Independent auxiliary randomness can be considered by conditioning on it, but any strengthening claimed from combining such random certificates requires its own stated calculation.

**Signed weights.** Cauchy–Schwarz itself allows signed observables, but WR3 cannot be contracted with negative coefficients as a lower bound, and WR5 cannot be contracted with negative rho_z rho_w as an upper bound. The nonnegative-weight obstruction cannot be evaded by formally substituting a signed vector into the same formulas.

**Better seeds or retained cancellations.** CL has a stronger shifted-fourth-deficit seed before the product simplification. TH's exact identity contains the subtracted D and H partition masses and the full bond response. Replacing WR10 or WR9 by a sharper proved expression gives a different certificate. FI16 does not rule out that work. It only rules out obtaining a positive limiting amplitude by optimizing the deterministic weights in this unchanged product-seed/pointwise-majorant calculation.

## 8. Verification status

This review used analytic reconstruction, not a numerical critical experiment. Computation was limited to exact content identities, the fetched source's tree binding and scratch file handling. The old source authors' finite checks and primary-paper readings were not rerun or attributed to this reviewer.

There is no defect-model counterexample in this review and no conclusion that the actual Ising fourth deficit vanishes. The physical covariance response, native capacity, fixed power, full-mesh field law and conformal/OS target remain open. FI12–FI16 are accepted as a correctly normalized, uniformly weighted limitation of one specified certificate.
