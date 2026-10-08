# Initial allocation source tensor from the independent fourth clock theorem

Ising 3.3.1, P26 bounded composition. Author: p26_allocation. This manuscript
supplies the isolated fourth-order monotonicity premise in the new 3.3.6 thermal
source calculation. The tensor decomposition, chain budget, constants and
Gaussian derivative identities retain their originating credit. The complete
bounded audit and source identities are recorded separately.

## Model, input and conclusion

Let \(\mu\) be any finite free zero-field pair-interaction Ising law with
finite nonnegative couplings. Let σ,τ be independent original replicas and
\(X=\sum_xw_x\sigma_x\), with w≥0 and \(C=EX^2>0\). Set

\[
 G_{ij}=E(\sigma_i\sigma_j),\quad F_i=E(X\sigma_i),\quad
 s_i=F_i^2/C,\quad q_i=\sigma_i\tau_i,\quad
 m=E(X^2/C\mid q).
\]

For a finite observation set I and nonnegative strengths u, put

\[
 Z_i=u_iq_i,\quad M_{ij}=u_iu_jG_{ij}^2,\quad
 0\preceq M\preceq I,\quad A=\sum_{i\in I}u_i^2s_i^2.
                                                        \tag{QL1}
\]

Define the source covariance and fourth observation source tensor by

\[
 H_{ij}=E[(m-1)Z_iZ_j],\qquad
 L_{ijkl}=\operatorname{cum}(m,Z_i,Z_j,Z_k,Z_l).
\]

All indices are formal positions, including repeated physical labels. Norms
below are Hilbert–Schmidt norms over ordered observation tuples.

**Theorem.** In this setup,

\[
 \boxed{\|L\|_{\rm HS}^2\le2304A.}                       \tag{QL2}
\]

For the actual Gaussian observation \(dO_i=Z_i\,dt+dB_i\), with
\(V_m(t)=\operatorname{Var}(E[m\mid O_{[0,t]}])\),

\[
 \boxed{V_m''''(0)\le2496A.}                            \tag{QL3}
\]

The constants do not depend on the graph, source or observation-set size. Both
conclusions pass to the specified infinite critical free state at each fixed
nonnegative summable source and finite observation set. They are initial-time
statements; no uniform positive-time remainder follows.

The exact external inputs used are:

1. The independent finite fourth clock comparison, defect unit
   signed-energy-product.md (2)–(16), frozen at
   96a3713d1d218cd7ff91208f6275fdaed3a4d859:
   \(|U_{4,K}|\le-U_{4,J}\) for J≥|K|, including repeated arguments.
   Its complete finite-group and mixed-normalizer proof was reconstructed for
   this composition. It is the own registry's CLOCK_FOURTH_COMPARISON.
2. The classical sixth Ursell sign for finite zero-field pair ferromagnets:
   \(U_6(\sigma_{x_1},\ldots,\sigma_{x_6})\ge0\), with arbitrary formal
   positions. The complete relevant Sylvester three-replica coefficient proof,
   including repeated arguments and nonnegative smearing, is reconstructed in
   3.3.6 shlosman-ursell-sign-intake.md SI1–SI13, frozen at
   3a3508a4335e81173eb42b3517cce6b2e4fddad2. The exact finite reconstruction was
   checked here. General all-order Shlosman signs are not needed.
3. Finite GKS/Lebowitz and the four-point switching inequality, in their usual
   zero-field finite positive-source scope.

Neither the disputed CJN auxiliary inequality nor its general coupling
monotonicity theorem is an input.

## The precise thermal sign is supplied independently

Write U4 for the ordinary zero-field single-spin fourth cumulant. Under
\(d\mu_\lambda\propto e^{\lambda X^2}d\mu\), each distinct pair coupling changes
by \(2\lambda w_xw_y\). Include zero baseline edges if necessary; the diagonal
part of X² is constant. The independent clock comparison therefore gives

\[
 \boxed{D_XU_4(i,j,k,l)\le0},\qquad
 D_X=\left.\frac d{d\lambda}\right|_{\lambda=0}.         \tag{QL4}
\]

Finite partition sums are analytic, so the finite comparison implies this
right directional derivative, including zero edges. The variance C and source
w used in the rest of the manuscript are baseline constants. QL4 does not
differentiate a variance-dependent normalization.

For clarity, the normalized comparison itself uses four-state clock variables
\(z_i=e^{-i\pi/4}(\sigma_i+i\tau_i)/\sqrt2\). A matched-parity cover by
\((a,b)\in(\mathbb Z/8)^V\times(\mathbb Z/8)^V\) gives each pair of independent
four-state clocks exactly \(2^{|V|}\) preimages. The uniform integral of any
product of cosine-character sums/differences is a sum of squares; odd numbers
of differences vanish by inversion in each parity class. For J≥|K|, the
two-model exponent is

\[
 \sum_e(J_e+K_e)(g_e(\theta)+g_e(\phi))
       +(J_e-K_e)(g_e(\theta)-g_e(\phi)).
\]

Its coefficients are nonnegative. Expansion retains the mixed normalizer
\(\mathcal Z_J\mathcal Z_K\) and proves
\(|\langle\cos(q\cdot\theta)\rangle_K|
 \le\langle\cos(q\cdot\theta)\rangle_J\).
The identity
\(\langle\cos(\theta_i+\theta_j+\theta_k+\theta_l)\rangle=-U_4/2\)
holds also for repeated labels. Thus QL4 does not omit the vacuum partition
derivative appearing in a normalized current proof.

This is exactly M4 in 3.3.6 TD13. That source's MA8–MA11 isolate a normalized
current comparison for four distinct observations; QL4 proves it by a separate
representation. No current FKG premise is introduced.

## Complete tensor bound

For a pair of formal positions let

\[
 e_{ab}=\operatorname{Cov}(X^2,\sigma_a\sigma_b)/C.
\]

GKS and Lebowitz give

\[
 0\le e_{ab}\le2\sqrt{s_as_b},\qquad
 H_{ab}=u_au_bG_{ab}e_{ab},\qquad\|H\|^2\le4A.          \tag{QL5}
\]

For the norm inequality set x_i=u_is_i. The squared entry bound sums to
4xᵀMx≤4A.

Write J=(i,j,k,l), \(u_J=u_iu_ju_ku_l\), and \(G_J=E\sigma_i\sigma_j\sigma_k\sigma_l\).
Every pair sum below has six terms indexed by unordered pairs of formal
positions ab, with complementary positions cd. The exact cumulant formula is

\[
 L_J=u_JG_J\,\frac{\operatorname{Cov}(X^2,\sigma_J)}C
       -u_J\sum_{ab}e_{ab}G_{ab}G_{cd}^2 .
\]

Differentiating the three paired products in U4 gives
\(D_XU_4(J)=\operatorname{Cov}(X^2,\sigma_J)-C\sum_{ab}e_{ab}G_{cd}\).
Consequently the peer thermal identity is exactly

\[
 \begin{split}
 L_J&=P_J+R_J,\\
 P_J&=u_J\sum_{ab}e_{ab}G_{cd}(G_J-G_{ab}G_{cd}),\\
 R_J&=u_JG_JD_XU_4(J)/C .
 \end{split}                                          \tag{QL6}
\]

There is no subtraction of separate moment upper bounds here.

For an ordered chain define

\[
 T_{ijkl}=u_iu_ju_ku_l\sqrt{s_is_l}\,G_{ij}G_{jk}G_{kl},
 \qquad S_J=\sum_{\pi\in\mathfrak S_4}T_{J_\pi}.
\]

All 24 formal permutations are retained even when physical sites repeat. The
chain norm has the exact expression

\[
 \|T\|^2=x^TM^3x\le A,\qquad \|S\|\le24\sqrt A.         \tag{QL7}
\]

For every split, GKS/Lebowitz give
\(0\le G_J-G_{ab}G_{cd}\le G_{ac}G_{bd}+G_{ad}G_{bc}\).
Combined with QL5, the six endpoint pairs and two orders of their internal pair
give each chain and its reverse, with exactly the coefficient in S. Thus

\[
 0\le P_J\le S_J.                                     \tag{QL8}
\]

The exact cumulant-of-product differentiation identity is

\[
 D_XU_4(J)=U_6(X,X,\sigma_J)
          +2\sum_{a\in J}F_aU_4(X,\sigma_{J\setminus a}).\tag{QL9}
\]

Its coefficient two counts the two formal source legs, kept distinct until
after expansion. The finite sixth sign and nonnegative w imply the first term
is nonnegative. The standard four-point switching bound, with its repeated-label
identities retained, gives

\[
 0\le-U_4(X,\sigma_a,\sigma_b,\sigma_c)
 \le2\min(F_aG_{bc},F_bG_{ac},F_cG_{ab}).              \tag{QL10}
\]

For instance the repeated patterns 4,31,22,211 have −U4 respectively
2, \(2G_{ab}\), \(2G_{ab}^2\), and \(2G_{ab}G_{ac}\); GKS supplies the one
extra comparison required by the minimum in the last pattern. Summing the
three separate source-site bounds then taking their minimum is legitimate.

From QL9–QL10,

\[
 -R_J\le4u_JG_J\sum_{a\in J}\sqrt{s_a}
              \min_{b\ne a}(\sqrt{s_b}G_{J\setminus\{a,b\}}).
\]

Apply the four-spin Wick bound to G_J. In each Wick pairing and for each a,
replace the minimum by the average over the two b in the opposite Wick pair.
Three Wick pairings, four a and two b produce each of the 24 oriented chains
once, with coefficient \(4/2=2\). Hence \(-R_J\le2S_J\). QL4 separately gives
R_J≤0. Together with QL8,

\[
 |L_J|=|P_J-(-R_J)|\le\max(P_J,-R_J)\le2S_J.
\]

Squaring and summing, with QL7, proves QL2. This pays all repeated and distinct
indices together. The separate peer bound for repeated indices is not added
again.

## Fourth Gaussian derivative

The exact initial derivative identity CH13, derived by finite posterior Itô
calculus in 3.3.6 connected-observation-hierarchy.md, is

\[
 V_m''''(0)=\|L\|^2+24\operatorname{tr}(M^2H^2)
    +12\operatorname{tr}(MHMH)-6Q[H,H],                \tag{QL11}
\]

where Q is the original allocation fourth cumulant. This identity was
independently checked from \(db=H\,dW-Rb\,dt\), with R the posterior coordinate
covariance and R at zero equal to M, and the next source-cumulant recursion;
at time zero the odd derivatives vanish.
The elementary quadratic-variance identity gives

\[
 Q[H,H]=\operatorname{Var}(Z^THZ)-2\operatorname{tr}(MHMH).
\]

Since 0≤M≤I, QL11 yields
\(V_m''''(0)\le\|L\|^2+48\|H\|^2\le(2304+192)A\), proving QL3.
The related initial coefficients, with the same convention, are

\[
 V_m(0)=V_m'(0)=0,\quad V_m''(0)=\|H\|^2\le4A,\quad
 V_m'''(0)=-6\operatorname{tr}(MH^2)\in[-24A,0].
                                                        \tag{QL12}
\]

These are derivatives, not Taylor coefficients; the fourth Taylor coefficient
is divided by 24. Constants are not claimed optimal.

## Critical passage and unclosed estimate

First fix finite source and observation supports. Every quantity in QL2 and
QL4–QL12 is a finite polynomial or positive-variance-normalized combination of
bounded spin moments, so free exhaustion passes it to the prescribed critical
state. If the limiting M satisfies QL1, retain the same u in the finite boxes.
GKS gives entrywise \(0\le G_\Lambda\le G\), hence entrywise
\(0\le M_\Lambda\le M\). For symmetric nonnegative matrices this implies the
required operator norm bound by replacing a test vector by its absolute value
in the Rayleigh quotient. No covariance-difference Loewner assertion is needed.
The finite A converges to the limiting A.

For a fixed nonnegative summable source, finite truncations of X converge
uniformly because spins have absolute value one. Their variances converge to
the positive C, and all source cumulants, F values on the fixed observation
set, chain tensors and A converge. Thus the theorem applies to every such
critical source, including a Gaussian source at each fixed real scale. No H/SQ
selection or critical power-law hypothesis is used.

The posterior source and coordinates are bounded in every fixed experiment,
which justifies the initial Itô differentiations and finite Taylor expansion.
Bounds for the higher remainder may depend on that experiment. The theorem
does not establish \(V_m(t)\le Kt^2A\) uniformly on a scale-independent interval.
It also does not provide a uniformly positive spatial A or the original
critical fourth amplitude. The positive-time source-Hessian average and the
original non-Gaussian signal remain separate unclosed estimates.

This is a bounded composition of existing fourth-clock input and the precisely
credited new peer algebra. General CJN monotonicity, arbitrary magnetic-field
posterior signs and normalized Binder monotonicity remain outside its scope.
