# Same-source ordinary-fold transport and exact compensation on a line

Scratch mathematical exploration, Ising 3.3.1, 2026-10-07 UTC. Repository files are read only. No assembly or publication script was run in this exploration or in the preceding sixth-batch reviews.

**Outcome.** There is an exact nonnegative decomposition of the same-source original fourth deficit into a reflected mixed deficit, retained connector energy, discarded insertion terms, and conditional-distribution transport. Summing the physical pairings does not cancel the latter terms algebraically. However, the finite-line paired obstruction does have an exact all-pair compensation: one central first reveal and the crossing/nested pairings recover its covariance with an explicit constant. This is a positive, same-original-law calculation, not an all-pair counterexample. The unresolved issue is obtaining one admissible deterministic order that recovers enough of the full source sum in the actual three-dimensional boxes.

No positive critical amplitude, reverse comparison on general graphs, or identification of different source laws is proved here. No numerical tests were needed.

## 1. Inputs and fixed scope

The inputs are the ordinary-fold construction and retained connector from `ordinary-fold-connector-defect-interface.md` (OF1–OF14), the exact finite-line model and reveal identity in `ordinary-fold-direct-insertion-obstruction.md` (DI1–DI12), and the six-partition theorem in the defect unit's `work/smooth-bulk-allocation.md`, at commit `047b2744f581ba861fe41424c559588792a20d72`, blob `48198d0e86364ef8c23ef8ec5c84163752fdbd06`. The latter was read in full in the preceding audit; this note uses its actual finite allocation and connector inequalities, not a conjectured inverse.

The two own frozen scratch inputs have these identities:

| Input | SHA256 | Git blob |
|---|---|---|
| ordinary-fold-connector-defect-interface.md | 99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da | cf5f3169f76b13178e109013523be707ff3a531b |
| ordinary-fold-direct-insertion-obstruction.md | 9768b9bdad3249b5efbf9005003ccead66284682a705e62a1686595fe7d95533 | 41f14ee0e004aabf02eb64871652433b1ee16f66 |

All quantities below first live in one finite reflection-symmetric, free-boundary Ising graph with uniform coupling beta>0 and its ordinary spatial fold. The half-graph is H. Throughout AP1–AP9 assume the OF bounds deg_H(i)<=6 and 0<=h_i with h_i+beta deg_H(i)<=6beta at every pivot; an ordinary fold of an induced symmetric cubic graph satisfies these bounds. These are standing hypotheses for the constants q_6 and kappa_beta below, not consequences of reflection symmetry alone. Let f>=0 be a deterministic source on the half-graph; it is kept fixed throughout every identity. Write X=sum_x f_x sigma_x and Y=sum_x f_x tau_x for the two reflected smears in the same original model. The allocation A has exactly the OF3 law. No independent original-spin replica, current-source change, random-source replacement, or reweighting of f is made.

## 2. Exact same-source decomposition before any inverse estimate

Define the increasing allocation functions

\[
 F(A)=\sum_{x,y\in A} f_xf_yG_{H[A],2\beta}(x,y),
 \qquad H_-(A)=-\sum_{x,y\in A^c}f_xf_yG_{H[A^c],2\beta}(x,y).
 \tag{AP1}
\]

Set D(f)=-kappa_4(X), D_ref(f)=-kappa(X,X,Y,Y), and D_fold=Cov_pi(F,H_-). Original fourth-Ursell negativity gives D_ref>=0. Conditional independence of the two zero-field color systems and reflection symmetry give the inherited exact identity

\[
 D(f)=D_{\rm ref}(f)+8D_{\rm fold}.
 \tag{AP2}
\]

This is OF8 with its signs rearranged, not a new switching theorem. In particular, even complete recovery of D_fold would not by itself establish that it contains a fixed fraction of D(f).

Fix one deterministic reveal permutation eta. At a pivot i, condition on its reveal past, put p=P(i in A | past), and let E_1,E_0 denote the remaining-bit laws after fixing the pivot. For either increasing function U in {F,H_-}, write U_1,U_0 for its fixed-bit functions and define

\[
 a_i(U)=E(\partial_iU\mid\text{past}),\qquad
 r_i(U)=p(E_1U_0-E_0U_0)+(1-p)(E_1U_1-E_0U_1).
 \tag{AP3}
\]

Expanding the two sides directly gives

\[
 E_1U_1-E_0U_0=a_i(U)+r_i(U).
 \tag{AP4}
\]

Here the conditional expectation in a_i is under the mixture pE_1+(1-p)E_0 on the other bits. Conditional allocation FKG implies E_1U_j>=E_0U_j, so r_i(U)>=0. This argument does not assert that the derivative itself is increasing.

Use the OF constants

\[
 \lambda_\beta=\frac{\tanh^2(2\beta)}{q_6},\qquad
 \kappa_\beta=\frac1{4\cosh^2(6\beta)},\qquad
 b_\beta=\kappa_\beta\lambda_\beta^2.
\]

With the original retained C_i^f of OF5, set

\[
 c_i^+=E(C_i^f(A\setminus\{i\})\mid\text{past}),\qquad
 c_i^-=E(C_i^f(A^c\setminus\{i\})\mid\text{past}),
\]
\[
 d_i^\pm=\lambda_\beta c_i^\pm,\qquad
 e_i^+=a_i(F)-d_i^+,\qquad
 e_i^-=a_i(H_-)-d_i^-.
 \tag{AP5}
\]

The inherited finite insertion inequality says e_i^+,e_i^->=0. Its discarded terms include source contacts, higher even star terms, and the part of the two-neighbor FK covariance not retained in C. They are distinct from the conditional-distribution transport r_i.

Doob orthogonality now gives a completely explicit nonnegative decomposition. Put r_i^+=r_i(F), r_i^-=r_i(H_-), and

\[
 W_\eta=\sum_i E[p(1-p)c_i^+c_i^-],
\]
\[
 E_\eta=\sum_i E[p(1-p)
 (d_i^+e_i^-+e_i^+d_i^-+e_i^+e_i^-)],
\]
\[
 T_\eta=\sum_i E[p(1-p)
 ((d_i^++e_i^+)r_i^-+r_i^+(d_i^-+e_i^-)+r_i^+r_i^-)].
 \tag{AP6}
\]

Every summand is nonnegative. Therefore

\[
 \boxed{D(f)=D_{\rm ref}(f)+8\lambda_\beta^2W_\eta
                          +8E_\eta+8T_\eta.}
 \tag{AP7}
\]

There is no conditional factorization in AP7: all products use the same actual reveal past, and r_i uses the actual conditional laws. If I_eta=sum_i E[c_i^+c_i^-] is the unweighted retained certificate, finite energy gives

\[
 \kappa_\beta I_\eta\le W_\eta\le\tfrac14 I_\eta.
 \tag{AP8}
\]

The lower side recovers D(f)>=8b_beta I_eta. Conversely, an explicitly sufficient, still unproved recovery premise is that some admissible eta satisfies

\[
 D_{\rm ref}(f)+8(E_\eta+T_\eta)
       \le(1-\varepsilon)D(f),\qquad \varepsilon>0.
 \tag{AP9}
\]

AP7–AP8 would then imply I_eta>=epsilon D(f)/(2lambda_beta^2). This is a conditional criterion identifying the missing terms, not evidence that AP9 holds in critical boxes. The conditioning, source and normalization in AP9 have not been changed.

For each fixed source pair the conditional second-moment function is increasing; its complementary negative is also increasing. The insertion inequality can be applied pairwise: old endpoints use the star covariance expansion, while an endpoint at the pivot has C=0 and a nonnegative contact increment. Thus AP3–AP6 can also be expanded coefficient by coefficient into the same four source sums. Their nonnegative transport terms do not acquire negative signs when physical pairings are summed. In particular there is no purely algebraic cancellation of those terms. A comparison to another pairing could nevertheless be true for model-specific reasons; the next calculation supplies exactly such a comparison on a line.

## 3. Exact compensation of the paired line obstruction

Use the DI finite induced cubic line {-L,...,L+1} with bond reflection about 1/2. The half-line sites are j=0,...,L. All original bonds have the same beta; the sole ordinary rung is h_0=beta. Put

\[
 t=\tanh\beta,\quad \rho=t^2,\quad
 p_0=(1+\rho)/2,\quad c=\tanh(2\beta)=t/p_0,
 \quad m_j=t\rho^j,\quad h_\beta=(1+\rho^2)/2.
 \tag{AP10}
\]

The exact allocation chain is P(alpha_0=epsilon)=(1+t epsilon)/2 and P(alpha_j=epsilon'|alpha_{j-1}=epsilon)=(1+rho epsilon epsilon')/2. This follows from independent original tree-bond products. A color two-point function over an interval is c to its length times the indicator that the interval has that color.

Choose four distinct half-line marks a<b<c_0<d (the subscript distinguishes the third mark from the coupling variable c), and write

\[
 Q=(c_0-a)+(d-b),\quad
 A_*=\tfrac14t^Q(1+m_a)(1-m_b),\quad
 B_*=\tfrac14t^Q(1-m_a)(1+m_b).
 \tag{AP11}
\]

For a pair xy let F_xy be its plus-color correlation and G_xy its minus-color correlation. The six oriented two-plus/two-minus covariances are exactly

| Pairing xy | zw | -Cov(F_xy,G_zw) |
|---|---|---|
| ab | c_0d | A_* |
| ac_0 | bd | A_* |
| ad | bc_0 | A_* |
| c_0d | ab | B_* |
| bd | ac_0 | B_* |
| bc_0 | ad | B_* |

For the disjoint intervals this is DI6 and its color reversal. For the crossing and nested intervals the two color events are mutually exclusive, so minus the covariance is simply the product of their means. Those means are t^(y-x)(1+m_x)/2 and t^(y-x)(1-m_x)/2. This proves the whole table directly, including the boundary-rung bias. In particular, no complement-invariance assumption has been made.

Suppose c_0-b>=4 and reveal a pivot i in [b+2,c_0-2] **first**. All four connector marks in each retained event are then distinct. For arbitrary endpoints x<=i-2<i+2<=y, the half-line with i removed has two disconnected components, so

\[
 C_i(A\setminus\{i\};x,y)
  =c^{y-x-2}\mathbf1_{\{[x,i-1]\cup[i+1,y]\text{ is plus}\}}.
\]

The only possible neighbor pair is {i-1,i+1}; exactly one of the two connection orientations contributes. The free tree FK connection probabilities multiply on the two components. The omitted pivot gives a two-step allocation transition, with same-sign probability h_beta. Consequently

\[
 E C_i(A\setminus\{i\};x,y)
   =\tfrac12(1+m_x)h_\beta t^{y-x-2},
\]
\[
 E C_i(A^c\setminus\{i\};x,y)
   =\tfrac12(1-m_x)h_\beta t^{y-x-2}.
 \tag{AP12}
\]

These are unconditional expectations only because the chosen pivot is first. No later conditional expectation has been replaced by an unconditional one.

Let J_i(xy|zw) be the product of the two expectations in AP12, namely the contribution of that first reveal to the paired retained energy. The four nonzero pairings are

\[
 J_i(ac_0|bd)=J_i(ad|bc_0)=h_\beta^2t^{-4}A_*,
\]
\[
 J_i(bd|ac_0)=J_i(bc_0|ad)=h_\beta^2t^{-4}B_*.
 \tag{AP13}
\]

The two disjoint pairings contribute zero at this pivot, and in fact have zero retained energy for every order by DI11. Summing the six pairings yields the exact compensation identity

\[
 \boxed{\sum_{|P|=2}J_i(P|P^c)
   =\frac{2h_\beta^2}{3t^4}
       \sum_{|P|=2}[-\operatorname{Cov}(F_P,G_{P^c})].}
 \tag{AP14}
\]

All subsequent reveal contributions are nonnegative. Thus the lost disjoint-pair covariance is genuinely recoverable through the other physical pairings in this example, with no change to the original finite Ising law.

## 4. Correct same-positive-source multiplicity and an explicit criterion

For four distinct original marks on a free Ising line, the original fourth Ursell kernel is

\[
 K_4(a,b,c_0,d)=2t^Q.
 \tag{AP15}
\]

Indeed the four-spin moment equals G_ab G_c0d, while the two remaining Wick pair products are both t^Q. For one fixed nonnegative profile f, the contribution of this unordered quartet to D(f) is 24 f_a f_b f_c0 f_d K_4. Its contribution to the source-expanded first-pivot retained energy is 4 f_a f_b f_c0 f_d times the six-pair sum in AP14. The factor four is the two internal orderings in each source pair; it must not be confused with the 24 full source permutations. Since A_*+B_*=t^Q(1-m_a m_b)/2, their ratio is exactly

\[
 \frac{\text{same-source first-pivot quartet contribution}}
      {\text{original same-source fourth-deficit quartet contribution}}
   =\frac{h_\beta^2}{12t^4}(1-m_a m_b)
   \ge\frac{h_\beta^2(1-t^4)}{12t^4}>0.
 \tag{AP16}
\]

The final bound uses a<b, hence m_a m_b=t^(2a+2b+2)<=t^4. It is uniform in the line length and the four separations for fixed beta. The amplitude of the quartet itself can still decay exponentially in those separations.

For a general same nonnegative source f on this line, define D_bal,i(f) by restricting the original ordered four-source expansion to globally distinct quadruples with exactly two marks in {0,...,i-2} and two in {i+2,...,L}. Summing AP16 over all such unordered quartets is legitimate, since **the same pivot i is first for every one of them**. Other retained contributions are nonnegative. Therefore

\[
 I_\eta(f)\ge
 \frac{h_\beta^2(1-t^4)}{12t^4}\,D_{{\rm bal},i}(f)
 \quad\text{whenever eta starts with i},
\]
\[
 I^*(f)\ge
 \frac{h_\beta^2(1-t^4)}{12t^4}\,
       \max_iD_{{\rm bal},i}(f).
 \tag{AP17}
\]

Thus a fixed-fraction balanced-cut condition would be a sufficient all-pair recovery criterion in this finite line model. AP17 keeps the original source coefficients and full original variance if one chooses to normalize it; it does not renormalize the balanced sub-sum. It makes no assertion that some cut carries a fixed fraction of the entire source deficit for every source and every line.

One cannot instead choose a different first pivot for each quartet and sum the resulting maxima. In general max_eta sum_q J_q,eta <= sum_q max_eta J_q,eta, and the reversed inequality needed for that step is unavailable. In particular AP14–AP16 alone are not a graph-uniform or even an unrestricted global line inverse theorem.

## 5. Consequences for the active route

The finite computation rules out promoting the DI paired example to an all-pair obstruction: crossing and nested pairings repair it exactly, including for arbitrarily separated marks. It also supplies a concrete candidate mechanism to investigate, namely recovery through an order that exposes a sufficient amount of source-balanced geometry. The model used is a finite uniform induced cubic line, so beta may equal the actual cubic critical coupling; the graph and point/sparse sources still differ from the prescribed three-dimensional boxes and fixed smooth profiles.

For the actual OF certificate, AP7 remains the rigorous same-law accounting identity. Establishing either AP9, or an appropriate global compensation of its explicit remainders after all source sums, would require a new estimate. Neither finite FKG nor positive-source permutation symmetry alone supplies it. The mesoscopic separation theorem removes a uniformly small **additive** near-source contribution, and the record-scale theorem improves this to fixed-epsilon separation on its record set; neither estimates the retained fraction of the full Doob energy or licenses a source-dependent adaptive reveal.

All statements here are finite. No infinite allocation law is introduced. To obtain a critical-box comparison one would need an estimate uniform in the outer box and compatible with the existing operation order: fixed physical R and source, deterministic finite maximum, then outer-volume limsup. No such estimate has been proved in this exploration, and no conclusion about a positive liminf of Gamma or the original non-Gaussian conformal scaling limit follows.
