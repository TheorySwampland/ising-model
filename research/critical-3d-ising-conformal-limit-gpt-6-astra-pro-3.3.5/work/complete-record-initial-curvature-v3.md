# Initial fourth-energy derivatives for the complete original observation

Ising 3.3.5, 2026-10-12 UTC. Author: root. Version 2 adds the explicit derivative-convergence argument in section 4 before review. This companion candidate extends the scope of the separately frozen and reviewed zero-field sixth-tensor calculation to each fixed real scale and the complete original record. It supplies only a fixed-scale Taylor remainder; no remainder uniform relative to the initial fourth energy as the scale grows is proved.

## 1. Statement and retained original quantities

Use the prescribed critical free infinite-volume state. At one fixed real \(R\ge1\), keep

\[
w_i=e^{-|i|^2/(2R^2)},\quad X=\sum_iw_i\sigma_i,\quad
\lambda_R=(G*w)_0,\quad q_i=w_i/\lambda_R,\quad
W_R=\sum_iw_i,\quad S_R=\sum_iq_i.
\tag{CI1}
\]

The inherited Gaussian-source calibration gives \(F_i=E(X\sigma_i)\le\lambda_R\), so \(q_iF_i\le w_i\). The sums of \(w,q,\sqrt q\) are finite at this fixed \(R\). Let \(s_i=\sqrt{q_i}\sigma_i\), and retain the actual observation \(dO_i=s_i\,dt+dB_i\). Its conditional law at time \(t\) is the original state tilted by the summable physical field \(h_i(t)=\sqrt{q_i}O_i(t)\).

Write

\[
U_t=\kappa_{4,h(t)}(X,s,s,s),\qquad
E_R(t)=E\|U_t\|_{\rm HS}^2,\qquad T_0=E_R(0)=6V_RJ_3(R).
\tag{CI2}
\]

The Hilbert–Schmidt sum includes every ordered observation triple and every repeated physical label. This note proves right differentiability twice at zero, with the initial coefficients equal to the complete-record versions of Z17–Z18 in the sixth-tensor manuscript. In particular,

\[
-8T_0\le E_R'(0)\le0,\qquad
0\le E_R''(0)\le148T_0,\qquad
\|\kappa_{6,0}(X,s^5)\|_{\rm HS}^2\le64T_0.
\tag{CI3}
\]

For an explicit universal finite constant \(C\), the complete energy also satisfies

\[
\left|E_R(t)-T_0-tE_R'(0)-\tfrac12t^2E_R''(0)\right|
\le C\,W_R^2 S_R^6\,t^3,\qquad t\ge0.
\tag{CI4}
\]

Thus the initial derivatives in CI3 concern the actual complete original observation, not a limit of coefficients left unidentified with the limiting function. CI4 depends on the fixed scale through \(W_R,S_R\). It gives no common positive-time relative \(T_0\) bound across \(R\).

## 2. A finite observation derivative bound with an explicit constant

First take a genuine finite free spin box \(\Lambda\), the source \(X_\Lambda=\sum_{i\in\Lambda}w_i\sigma_i\), and a finite observation set \(I\subset\Lambda\). Keep exactly the original \(q_i\), with no finite-box recalibration. The posterior functions in the physical fields have the actual innovation generator

\[
\mathscr L_{\Lambda,I}
=\sum_{\ell\in I}q_\ell
\left(\tfrac12\partial_{h_\ell}^2
+ m_\ell(h)\partial_{h_\ell}\right),
\quad m_\ell(h)=E_h\sigma_\ell .
\tag{CI5}
\]

The Ising identity \(\sigma_i^2=1\) makes the quadratic likelihood term a field-independent scalar. Consequently there is no additional explicit time derivative of the posterior functions. Equation CI5 is the actual-field generator; the drift term has not been discarded.

For bounded random variables \(Y_1,\ldots,Y_n\), the moment-partition formula gives

\[
|\kappa(Y_1,\ldots,Y_n)|
\le c_n\prod_j\|Y_j\|_\infty,\qquad
c_n=\sum_{\pi\in\mathcal P_n}(|\pi|-1)!.
\tag{CI6}
\]

Here \(\mathcal P_n\) is the finite set of partitions of \(n\) labelled occurrences. Put \(c_*=\max(1,c_1,\ldots,c_{10})\). These are fixed numerical constants, independent of the box, the fields and the number of observations. The derivative identity
\(\partial_{h_\ell}\kappa_h(Y_1,\ldots,Y_n)
=\kappa_h(Y_1,\ldots,Y_n,\sigma_\ell)\)
holds when the arguments themselves do not depend on \(h\); every argument used below is fixed.

Define the pointwise energy

\[
\mathcal F_{\Lambda,I}(h)
=\sum_{i,j,k\in I}q_iq_jq_k\,
\kappa_{4,h}(X_\Lambda,\sigma_i,\sigma_j,\sigma_k)^2.
\tag{CI7}
\]

After \(r\) generator applications, for \(0\le r\le3\), every expanded term has exactly two occurrences of \(X_\Lambda\), in separate cumulant factors, at most \(2+r\) cumulant factors, cumulant order at most \(4+2r\), and exactly \(3+r\) rate-weighted summation indices. Each generator application contributes one new sum \(\sum_\ell q_\ell\). Its second derivative inserts two occurrences; its drift inserts one occurrence into an existing factor and one occurrence in the new factor \(m_\ell=\kappa_1(\sigma_\ell)\).

The following direct product-rule count bounds the sum of absolute coefficients. A product of \(m\) cumulant factors has \(m^2\) labelled allocations of two derivatives, counting the coefficient two on cross terms, and \(m\) allocations of one derivative in the drift. Thus one application costs at most \(m^2/2+m\). Starting with two factors, the successive coefficient bounds are

\[
B_0=1,\quad B_1=4,\quad
B_2=4(15/2)=30,\quad
B_3=30(12)=360.
\tag{CI8}
\]

This count also applies when physical indices coincide: the occurrences remain labelled, and no term is deleted. Differentiating a factor \(m_\ell\) already created by an earlier drift is included in the same count. There are no derivatives of the constant rates.

Using CI6 on each product, \(\|X_\Lambda\|_\infty\le W_R\), and the nonnegative rate sums gives, at every real field,

\[
\sup_h|\mathscr L_{\Lambda,I}^{\,r}\mathcal F_{\Lambda,I}(h)|
\le B_r c_*^{\,2+r}W_R^2 S_R^{3+r},
\qquad 0\le r\le3.
\tag{CI9}
\]

In particular the third bound is \(360c_*^5W_R^2S_R^6\). This elementary bound does not use the zero-field signed-Ursell premise. It is only a fixed-\(R\), complete summation bound.

## 3. Uniform finite-approximation Taylor formula

For this finite experiment the field diffusion has smooth bounded posterior cumulants and globally Lipschitz drift. The functions in CI9 and the derivatives needed for Itô's rule are bounded for this fixed model. Applying Dynkin's identity three times yields

\[
\begin{split}
E_{\Lambda,I}(t)
={}&\mathcal F_{\Lambda,I}(0)
+t\,\mathscr L_{\Lambda,I}\mathcal F_{\Lambda,I}(0)
+\tfrac12t^2\,\mathscr L_{\Lambda,I}^{\,2}\mathcal F_{\Lambda,I}(0)\\
&+\frac12\int_0^t(t-s)^2
E\!\left[(\mathscr L_{\Lambda,I}^{\,3}
\mathcal F_{\Lambda,I})(h(s))\right]\,ds .
\end{split}
\tag{CI10}
\]

The remainder is bounded by \(60c_*^5 W_R^2S_R^6t^3\). Crucially this bound is uniform over the genuine free boxes and observation cutoffs at this fixed original \(R\), so it can be used to identify derivatives after passing to the full record.

## 4. Passage of the actual energy and its coefficients

First keep \(I\) finite and let the free box increase. Moments of any fixed finite collection of spins converge by the definition of the prescribed free state. The source tail is bounded deterministically by \(\sum_{i\notin\Lambda}w_i\), so mixed moments with one or two \(X_\Lambda\) converge as well.

The initial coefficients of CI10 are finite polynomials in such moments and have finite sums over \(I\). They therefore converge. Their uniformly summable majorants for growing \(I\) are provided by CI9, or directly by its finite expanded products: all source factors are bounded by \(W_R\), each physical spin by one, and each of the \(3+r\) observer sums by \(S_R\). Consequently these coefficients have unique complete-record limits as \(I\) increases. Coincident indices are included in the same absolute majorants.

For the actual positive-time left side, the fixed-\(I\) free-box passage is the already established full-source posterior passage in SD §6/NH §7. It can also be checked directly: probabilities of the finitely many observed spin patterns and their mixed source moments converge; the finite posterior numerator and denominator therefore converge for each finite real field. The actual Gaussian mixture densities are dominated by a fixed integrable envelope since \(I\) is finite and \(X_\Lambda\) is uniformly bounded. The posterior fourth cumulants are globally bounded by \(c_4W_R\).

After the spin-box limit, couple the increasing observation sets under one original spin sample and independent standard Gaussians. At each fixed \(t\),

\[
h_i(t)=tq_i\sigma_i+\sqrt{tq_i}\,Z_i,\qquad
\sum_i |h_i(t)|<\infty\quad\text{almost surely}.
\tag{CI11}
\]

The summability follows from \(\sum q_i,\sum\sqrt q_i<\infty\). Truncating these fields converges in \(\ell^1\). Tilted expectations of bounded spin functions, and of the bounded full source, are continuous in this norm because the exponential weights converge uniformly in the spin configuration on a bounded \(\ell^1\) neighborhood and their normalizers stay positive. Thus every fixed posterior cumulant converges on this actual joint probability space. The bound \(c_4^2W_R^2q_iq_jq_k\) dominates each energy summand, and its sum is finite. Dominated convergence for the spin sample, noise and complete ordered tensor sum proves \(E_I(t)\to E_R(t)\). This step uses the actual output representation, not an independent Gaussian-field substitute.

It is necessary to identify classical time derivatives, not merely Peano coefficients of an expansion. The same fixed-time convergence argument applies to each of the expanded functions in CI9. Define

\[
g_r(t)=\lim_{I\uparrow\mathbb Z^3}\lim_{\Lambda\uparrow\mathbb Z^3}
 E\big[(\mathscr L_{\Lambda,I}^{\,r}\mathcal F_{\Lambda,I})(h(t))\big],
 \qquad 0\le r\le3.
\]

These are limits of the specified finite expressions, not an assumed infinite generator. Each expanded product has the same absolute summable majorant as CI9; its fixed-coordinate cumulants converge by the preceding box and field argument. In particular \(g_0=E_R\). The complete actual fields may be realized with Brownian paths as \(h_i(t)=tq_i\sigma_i+\sqrt{q_i}B_i(t)\). On every compact time interval, \(\sum_i\sqrt{q_i}\sup_{s\le T}|B_i(s)|<\infty\) almost surely, since its expectation is finite. Thus the complete field path is continuous in \(\ell^1\). Continuity of tilted cumulants and dominated summation show that each \(g_r(t)\) is continuous.

Finite Dynkin identities for \(\mathscr L^r\mathcal F\), for \(r=0,1,2\), and the uniform CI9 bounds permit dominated convergence in the time integral. Consequently

\[
g_r(t)=g_r(0)+\int_0^t g_{r+1}(s)\,ds,\qquad r=0,1,2.
\]

In particular \(E_R'(t)=g_1(t)\) and \(E_R''(t)=g_2(t)\), with right derivatives at zero. This supplies classical derivatives rather than inferring them from a Taylor remainder alone. Passing CI10 itself through the limits gives CI4 with \(C=60c_*^5\) and these identified coefficients. No time derivative has been interchanged with an unproved infinite-dimensional SDE.

## 5. Identification with the sharp initial algebra

The separate Z manuscript gives, in every finite approximation under \(qF\le1\cdot w\) and \(\rho\le1\),

\[
\|\kappa_{6,0}(X_\Lambda,s_I^5)\|^2\le64T_{0,\Lambda,I},
\quad -8T_{0,\Lambda,I}\le E'_{\Lambda,I}(0)\le0,
\quad 0\le E''_{\Lambda,I}(0)\le148T_{0,\Lambda,I}.
\tag{CI12}
\]

Finite free-box domain comparison gives \(F_i^\Lambda\le F_i\), preserving the same source adaptation and the same original rates. Restricting observations also preserves it. The original Schur bound gives the needed \(\rho\le1\) in every approximation. There is no separately adapted replacement source.

The sixth-tensor sum converges under the majorant \(c_6^2W_R^2\prod_{\ell=1}^5q_{i_\ell}\), whose complete sum is finite. The initial fourth energy and the first two Taylor coefficients converge by §4. Therefore CI12 passes to CI3.

The exact finite formulas also pass term by term. With the Z notation
\(a=-\kappa_{4,0}(X,s^3)\), \(P=-\kappa_{4,0}(s^4)\), \(f=E_0(Xs)\), \(A=E_0(ss^{\mathsf T})\), \(b=P\mathbin{\lrcorner}f\), \(b_2=P\mathbin{\lrcorner}(Af)\), \(S=\sum_{\text{three legs}}A\), and \(S_2=\sum_{\text{three legs}}A^2\), the complete derivatives are

\[
E_R'(0)=-2\langle a,Sa+b\rangle,
\]

\[
\begin{split}
E_R''(0)={}&\|\kappa_{6,0}(X,s^5)\|^2+4\|Sa\|^2
+8\langle b,Sa\rangle+2\|b\|^2\\
&+2\langle a,S_2a\rangle+4\langle a,b_2\rangle
+6\sum_{ijklm}a_{ijk}a_{ilm}P_{jklm}.
\end{split}
\]

All sums have the same fixed-\(R\) absolute majorants just proved. The six- and four-cumulant sign and coupling-monotonicity premises needed to bound these expressions are exactly those in the Z manuscript; the present note neither strengthens them nor independently re-proves their published combinatorial source.

## 6. Meaning and remaining relative-time gap

The finite-model Z result is now a statement about the complete original experiment at every fixed real \(R\). Its constants 64 and 148 do not grow with \(R\). The explicit third-order remainder has instead the factor \(W_R^2S_R^6\). No estimate comparing this factor with \(T_0(R)\), uniformly as \(R\to\infty\), has been proved here. Therefore CI4 cannot be used as a common fixed-positive-time relative posterior upper bound.

Likewise CI3 does not imply that the energy is decreasing for positive time, that \(E_R''(t)\) keeps its zero-time sign, or that all higher coefficients possess a common analytic radius at the \(T_0\) scale. It identifies and justifies the complete initial algebra. The mixed moving-source/tensor term and the original non-Gaussian conformal full scaling-limit problem remain open.

## 7. Source and execution scope

The Z author body was read in full, as was its complete independent review by review_sixth_curvature. Their exact frozen identities are 20c5131eaf411649f2493b7d18cba01866eadbe2361fac8391fa58f6844c7f08 and 4a4bf8c747ac060cf64053fc1c4fc069c6ec96d6123d048cd39d5fba974d9d51. This candidate adds a limit passage not covered by that earlier review.

The adopted SD body and complete review were read in full, including the finite-box/full-observation construction; they are published in commit db41c1dd0ad1105162147f3440974a4f07b5ae64 at work/source-defect-frozen-tensor.md and work/review-source-defect-frozen-tensor.md in this unit. The inherited NH support is work/nonisolated-root-hessian-payment.md, remote blob 5a80f20f4e0acaf9ce9d592f4369fcf6e47c089f, also read completely in this turn. The local support cache's additional terminal LF is already recorded in batch38-source.json and does not change its mathematical text.

No new external-paper claim is introduced. The proof of CI6 is the displayed finite moment-partition formula; the product-rule count, Dynkin remainder and passages are derived here. No mathematical program, simulation, numerical differentiation or formal theorem prover was used. File creation and freezing do not constitute an independent proof review.
