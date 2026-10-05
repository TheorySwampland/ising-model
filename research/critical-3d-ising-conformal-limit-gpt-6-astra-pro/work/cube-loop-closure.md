# A nonbridge cube-edge response: an all-source, two-parameter certificate

Research date: 2026-10-06. Starting live main: `2de083ee70f96fe7f17f6098b0f7fa7ea0c3b5e2`. Original obligation investigated: O3. Only the existing pro unit is writable; the predecessor and previous mathematical bodies are unchanged. No original CFT obligation is completed.

The preceding bridge argument cannot close a cycle between vertices already connected in the background. This note certifies such a cycle-closing move on an eight-vertex cube, uniformly over every nonnegative source and TWO independent coupling parameters. Eleven edges have a common tangent t; the distinguished twelfth edge has tangent x. Both vary over the entire physical square. This is not a theorem for twelve independently varying couplings, an arbitrary external environment, or an increasing critical lattice box. The original scale-uniform positive fourth defect is still missing.

The proof uses a finite integer certificate generated from actual Ising/current weights. In particular it does not promote numerical nonviolations, formal root profiles or positivity of an unconstrained contact kernel to a physical inequality. No CJN coupling-monotonicity premise is used. The general one-edge degree reduction is reconstructed, so the checker does not require the still-pending edge-response batch.

## 1. The observable and the two-parameter theorem

Let the vertices of the cube be 0,...,7 in binary coordinates, with edges differing in exactly one bit. Distinguish e0={0,1}. All edges other than e0 have coupling atanh(t); e0 has coupling atanh(x), with 0<=t,x<1. Use the free, zero-field Ising measure on these EIGHT vertices, not the marginal of an infinite lattice. Hidden zero-weight vertices remain in the cube.

For any nonzero w>=0, set

\[
 M_w=\sum_i w_i\sigma_i,\qquad v=E M_w^2,\qquad
 D=3v^2-E M_w^4,\qquad \delta=D/(2v^2).
 \tag{1}
\]

Select an ordered endpoint pair (i,j) with probability w_i w_j G_ij/v; draw a current with parity source i triangle j and an independent sourceless current. Its complete union component at the mark is C. If i=j the mark remains. For two independent samples let A=P(C_1 intersects C_2) and define

\[
 F(t,x;w)=D-v^2A=v^2(2\delta-A).
 \tag{2}
\]

This is direct cross-sample intersection, not connectivity after joining all four currents. The ordinary finite switching/disentangling input gives delta<=A. All variances and endpoint weights in (1)-(2) belong to the actual (t,x) model.

**Computer-assisted Theorem.** For every 0<=t,x<1 and every nonnegative source,

\[
 \boxed{\partial_x F(t,x;w)\ge0,\qquad
 F(t,x;w)\ge F(t,0;w)\ge\sum_iw_i^4.}
 \tag{3}
\]

The unnormalized statement includes the zero source. For nonzero w it gives

\[
 \boxed{\delta\le A\le2\delta-\frac{\sum_iw_i^4}{v^2}<2\delta.}
 \tag{4}
\]

For t>0 the endpoints of the new edge are already connected by several paths, so (3) is a genuinely nonbridge result. No condition on the source at either endpoint is imposed.

Write

\[
 a(t)=1+4t^4+8t^6+3t^8,\qquad
 b(t)=2t^3+8t^5+6t^7,\qquad Z(t,x)=a(t)+b(t)x.
 \tag{5}
\]

These are high-temperature polynomials; a is the empty-source polynomial of the edge-deleted cube and b its {0,1}-source polynomial. Thus

\[
 G_{01}(t,x)=\frac{b(t)+a(t)x}{a(t)+b(t)x}.
 \tag{6}
\]

The certificate also gives the quantitative retained part

\[
 \boxed{\partial_xF(t,x;w)\ge
 4\frac{a(t)^2-b(t)^2}{[a(t)+b(t)x]^2}
 w_0w_1(w_0^2+w_1^2).}
 \tag{7}
\]

Here a>b for t<1: the difference is

\[
 a-b=(1-t)^2(1+t^2)(3t^4+2t^2+2t+1)>0.
\]

Hence strict increase holds when w_0,w_1>0. Integrating (7) gives the same bound with G_01(t,x)-G_01(t,0) in place of its derivative. This does not assert strict increase for every nonzero source: a one-site source has F=w_i^4 identically.

By cube symmetry, (3) also applies at every edge when all edges initially have the same tangent. Summing these partial derivatives proves that the all-source homogeneous-cube F(t,t;w) is nondecreasing in t. This corollary does not authorize sequential changes of different edges away from the two-parameter family.

## 2. Constructing the actual numerator rather than a formal kernel

For an induced vertex set S, let z_S(t,x) be its even-subgraph polynomial. Let

\[
 h_S(w;t,x)=\sum_{i,j\in S}w_iw_j z_{S;i\triangle j}(t,x),
\]

with ordered i,j, and let h_4 be the analogous ordered four-source polynomial on the full cube. Denote by n_t(S) and n_x(S) the numbers of ordinary and distinguished edges inside S; n_x(S) is zero or one. Empty-current normalization and the source second moment are

\[
 W(S)=(Z^0_S)^2=\frac{z_S^2}{(1-t^2)^{n_t(S)}(1-x^2)^{n_x(S)}},
 \qquad v(S)=h_S/z_S.
 \tag{8}
\]

All integer current multiplicities have been summed in these formulas. Let B_w(S) be the unnormalized weight of a source-current/sourceless-current pair whose marked union component spans S. Component factorization gives

\[
 W(S)v(S)=\sum_{\varnothing\ne T\subseteq S}B_w(T)W(S\setminus T).
 \tag{9}
\]

This follows by exposing the complete marked component: crossing edges have zero current in both copies and weight one, and the complement has two empty source sets. Repeated endpoints keep their marked component. Consequently the unnormalized source-cluster measure is

\[
 \mu_w(S):=vQ_w(C=S)=B_w(S)\frac{W(V\setminus S)}{W(V)}.
 \tag{10}
\]

Clear the edge denominators in (9), writing beta_S=B_w(S)(1-t^2)^{n_t(S)}(1-x^2)^{n_x(S)}. This produces the integer polynomial recursion

\[
 \beta_S=z_Sh_S-
 \sum_{\varnothing\ne T\subsetneq S}\beta_T z_{S\setminus T}^2
 (1-t^2)^{n_t(S)-n_t(T)-n_t(S\setminus T)}
 (1-x^2)^{n_x(S)-n_x(T)-n_x(S\setminus T)}.
 \tag{11}
\]

Let c_S be beta_S times the analogous complement square and crossing factors in (11), with S replaced by V and T by S. Then mu_w(S)=c_S/Z^2. Two independent marked components are disjoint precisely when their vertex sets are disjoint. Equations (1)-(2) give

\[
 \boxed{P(t,x;w):=Z^4F
 =2h_V^2Z^2-h_4Z^3+
       \sum_{S\cap T=\varnothing}c_Sc_T.}
 \tag{12}
\]

Every term is derived from the full source experiment. The last sum is ordered. Both the probability normalization and the distinction between direct intersection and union connectivity are retained.

The degree in x is at most four, even if cancellations in (11) initially obscure it. One way to prove this is to single out e0 in each of the four currents. After dividing each pair's edge weights by cosh(atanh x)^2, the five parity/support weights are

\[
 1-x^2,\quad x^2,\quad x,\quad x,\quad x^2.
\]

Each of two pair samples contributes degree at most two. The source mixture cancels the individual sourced partition denominators; the remaining normalizer is Z^4. The spin terms in (12) have the same degree bound. Thus

\[
 P=\sum_{j=0}^4p_j(t;w)x^j,\qquad
 \partial_xF=Q/Z^5,\quad
 Q=(a+bx)\partial_xP-4bP
   =\sum_{j=0}^3[(j+1)ap_{j+1}+(j-4)bp_j]x^j.
 \tag{13}
\]

No sign conclusion is hidden in this algebraic reduction. The required signs are supplied by the explicit integer computation in the next section.

## 3. Complete certificate, including every source monomial

Expand P and Q in the 330 monomials w_iw_jw_kw_l with i<=j<=k<=l. The code constructs (11)-(12) from high-temperature parity enumeration, not by fitting probabilities at a temperature grid.

For efficiency, the distinguished variable x is first specialized algebraically to the integers 0,1,2,3,4. At each such value the code computes full univariate t-polynomials by integer arithmetic. Exact inverse-Vandermonde interpolation then reconstructs the x coefficients. This is justified by the prior degree-four identity, not a numerical approximation. Values x>1 are FORMAL polynomial evaluations and are not treated as physical Ising measures. A sixth integer specialization, not used by the reconstruction, is checked coefficientwise.

The computation proves all of the following identities and finite inequalities.

* Every source coefficient of P has t degree at most 44.
* Every source coefficient of Q is divisible in Z[t,x] by

\[
 4(1-t^2)^2(1+t^2)=4-4t^2-4t^4+4t^6.
\]

  Write the quotient as R. Its t degree is at most 46 and its x degree at most three.
* The four cube automorphisms preserving the undirected edge {0,1} divide the 330 source monomials into exactly 102 orbits. ALL members are explicitly compared; choosing a representative is only a storage reduction.
* For every orbit representative, every coefficient in u,y of

\[
 (1+u)^{46}(1+y)^3
 R\left(\frac{u}{1+u},\frac{y}{1+y};w\right)
 \tag{14}
\]

  is a nonnegative integer. The complete check contains 102*47*4=19176 entries, including zeros.
* For every representative source coefficient, every coefficient of

\[
 (1+u)^{44}
 \left[P\left(\frac{u}{1+u},0;w\right)
       -a\left(\frac{u}{1+u}\right)^4\sum_iw_i^4\right]
 \tag{15}
\]

  is nonnegative. This adds 102*45=4590 entries.

The exact transform of a coefficient r_j t^j at total degree d is r_j binom(d-j,k-j) in u^k; the bivariate transform is the product of the two univariate transforms. Thus (14) proves Q>=0 for every nonnegative source and every physical (t,x), and (15) proves the last inequality in (3). Together they are 26214 integer sign decisions, not a sampling statement. The diagonal coefficient of P is Z^4 and its coefficient in Q is zero, as checked separately.

For source monomials w_0^3w_1 and w_0w_1^3, an additional exact polynomial check gives

\[
 [w_0^3w_1]Q=[w_0w_1^3]Q=4(a^2-b^2)(a+bx)^3.
\]

All other source coefficients are nonnegative by (14), yielding (7). This also checks the factor of four against the independent two-spin moment identity.

The checker writes the COMPLETE arrays, raw polynomials, orbit memberships and variable conventions when invoked with --certificate. The saved report records their SHA-256. Reconstructing and checking these finite arrays is the computer-assisted part of the proof. No independent-agent or proof-assistant certification is claimed.

## 4. Independent checks and a limitation of the coefficient method

At (t,x)=(1/4,2/3) and (2/3,1/5), a separate calculation enumerates integer Gibbs spin weights on every induced vertex subset, computes source moments as rational numbers, and reconstructs the full quadratic component measures. It checks ALL 330 source quartic coefficients at both points against (12). This representation is distinct from the high-temperature edge-parity construction. It is a regression check, not what extends the signs to the continuum parameter square.

On smaller loop-closing triangle and square examples, a further oracle enumerates five states per edge for the two currents; each state sums its infinite multiplicity class exactly. It checks the full source-cluster law and source normalizer, including repeated marks and zero source weights. The new distinguished edge is tested at zero and at positive rational strengths.

The locked x=1 limit is also checked by an independently computed seven-vertex contraction. Identifying 0,1 replaces their weights by w_0+w_1 and preserves the limiting full collision: the closed new-edge state disappears and the four open parity states have equal weight. The finite-coupling theorem itself only uses x<1. At t=0 only the distinguished edge may interact; the construction retains all the independent other spins.

The coefficient technique is NOT universal. On a seven-vertex path 0,...,6, put source variables only at 0,1,5,6. Keep all edge tangents equal to 1/2 except edge {1,2}, whose tangent is x. A direct path parity calculation gives

\[
 [w_0w_1w_5w_6]F(x)=-\frac{x^2}{128}+\frac{x^4}{32},
\]

and therefore

\[
 \boxed{[w_0w_1w_5w_6]\partial_x F\big|_{x=1/4}=-1/512.}
 \tag{16}
\]

For clarity, with four distinct ordered sources on a path, let p,q be their outer gap correlations, r the middle gap correlation and S the sum of 1-t_e^2 over middle-gap edges. The fourth-defect coefficient is 48pqr^2. The three source-current pairings give collision coefficient 8pqr^2(3+S). Their difference is 8pqr^2(3-S), which yields (16). This is the original same-source polynomial coefficient, not a new conditioning on four distinct marks. Repeated marks elsewhere remain part of F.

A negative MIXED coefficient does not imply that the whole derivative is negative at some nonnegative source. In particular (16) is not a physical counterexample to edge monotonicity or factor two. It says that the sufficient coefficientwise sign property used for this cube cannot be asserted for every graph. The prior path/bridge results are not withdrawn.

## 5. Original-target decision and publication boundary

This batch resolves one loop-closing move at all source weights and two continuously varying couplings, rather than another bridge decoration or a list of fixed-source curves. It still does not prove that the response is positive for an arbitrary connected background: after independently changing another cube edge, the eleven-equal-edge premise generally fails. Nor can an external critical lattice be integrated out as free cube boundary data. Its induced boundary law contains additional information not covered by (14).

Thus the batch supplies neither a scale-uniform lower bound on A nor on delta in the prescribed critical infinite-volume model. Even a general factor-two inequality would still need an independent source-scale intersection estimate. Pure-power normalization, convergence without subsequences, the final OS conjunction and special conformal covariance remain open obligations.

The bounded reassessment is to retain this exact nonbridge benchmark, but not to replace the original obstruction by ever larger isolated-box certificates. A next proof mechanism must handle varying source-bearing exterior data or derive a graph-uniform constraint on the coefficients in (13). The generic monotonicity conjecture remains unproved and is not inferred from exploratory nonnegative samples.

The proof and checker use only the standard finite random-current conventions and component decomposition of Aizenman--Duminil-Copin, arXiv:1912.07973v4, Sections 3.1--3.2 and Appendix A.1. The polynomial helper functions and rational current oracle are inherited from the published pro-unit checkers; their current blob versions are recorded in the source file. Neither the earlier rooted-cube theorem nor any conditional coupling-monotonicity assertion is needed as a mathematical premise.
