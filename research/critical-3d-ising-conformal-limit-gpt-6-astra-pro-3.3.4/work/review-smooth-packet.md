# Independent review of the uniform smooth-packet comparison

Date: 2026-10-07. Reviewer: the independent critical-deficit research agent. Scope: [smooth-packet.md](smooth-packet.md), including its inherited two-point derivative estimate in [tangent-constraint.md](tangent-constraint.md), Sections 2--3. This review checks the new analytic argument directly; it does not certify an unproved physical stress response, an entire repository history, or literature priority.

**Verdict:** the uniform covariance regularity, finite common-bump Wick bound, point-reference approximation, response quantifiers, positive-detector conversion, cancellation hierarchy, and finite matrix Gram inequality are mathematically sound. The proof supplies no strictly positive critical four-point amplitude by itself. Two notational/quantifier clarifications were sent to the author and the corrected text was read back: the hierarchy order \(m\) is explicitly a positive integer, and formula (5.6a) specifies the common insertion and common bump error in the conditional two-radius response example. Both pass; neither changes the proved estimate.

## 1. Uniformity over the actual compact field family

The derivative constants can be traced to a single lattice bound, independently of a subsequence:

\[
|\Delta_{Mv}^{j}G(nv+y)|
\le 3j!(2M/n)^jG(\lfloor n/2\rfloor v).
\tag{1.1}
\]

On a fixed off-origin cone, \(n/L\) is bounded above and away from zero. MMS, \(\Gamma_L^2\asymp L^3\chi_L\), and the fixed-scale susceptibility comparisons bound

\[
\frac{L^6G(\lfloor n/2\rfloor v)}{\Gamma_L^2}
\]

by a constant depending only on that cone. For a fixed finite derivative order, the passage to a field subsequence therefore retains constants independent of its limiting law \(P\). This verifies the premise of the author's uniform estimate (1.4). It would be insufficient merely to know that each individual \(k_P\) was smooth; the uniform lattice constants are essential.

The mixed-derivative step also preserves that uniformity. In the three fixed, linearly independent native coordinates near a point, multiply \(k_P\) by one fixed smooth cutoff. The pure weak derivatives through order \(q\) are uniformly \(L^2\), by the cutoff Leibniz rule and the finite volume of its support. The inequality

\[
(1+|\xi|^2)^q\le C_q(1+|\xi_1|^{2q}
                                  +|\xi_2|^{2q}+|\xi_3|^{2q})
\]

then gives a uniform \(H^q\) bound. Taking an integer \(q>m+3/2\) bounds the full \(C^m\) norm on a smaller neighborhood. A finite cover handles any compact set away from zero. No bounds on high derivatives of a lattice interpolation and no mixed analytic estimate are needed.

Here is an explicit way to identify the kernel under \(P_n\to P\), addressing the possible covariance contact. Fix \(\phi\in C_c^\infty(\mathbb R^3\setminus\{0\})\) and a nonnegative smooth approximate identity \(\zeta_\epsilon\) near zero. Choose \(\epsilon\) smaller than the distance of the support of \(\phi\) to zero. Then

\[
\operatorname{Cov}_{P_n}(X(\zeta_\epsilon),X(\phi))
=\int k_{P_n}(z)\,
       (\check\zeta_\epsilon*\phi)(z)\,dz.
\tag{1.2}
\]

The contact contribution is zero because the two tests have disjoint support. Moment continuity supplies the limit of the left side at each fixed \(\epsilon\). The common local covariance-mass bound and uniform approximation of \(\check\zeta_\epsilon*\phi\) by \(\phi\) then let \(\epsilon\downarrow0\), uniformly in \(n\). Thus \(k_{P_n}\to k_P\) in distributions away from zero. Uniform \(C^{m+1}\) bounds on a slightly larger compact set make every subsequence precompact in \(C^m\), and every possible \(C^m\) limit has the just-identified distributional limit. This proves full \(C^\infty_{\rm loc}\) continuity.

This argument applies even if some sequence tends to a pure-contact white-noise law. It does not require or imply continuity of \(P\mapsto c_P\).

## 2. Reflection covariance and the common mollifier

For centers \(z,w\) in the prescribed positive half-space, the reflection covariance is a double integral of

\[
k_P(w-\theta z+\text{two reflected offsets}).
\]

The radial bump is invariant under both reflection and sign reversal. The density of the sum of the two offsets is therefore exactly \(\nu_\delta=\rho_\delta*\rho_\delta\), establishing the author's formula (2.4).

The possible contact covariance is

\[
c_P\,\nu_\delta(w-\theta z).
\]

Its support has radius at most \(2\delta\). The relevant center displacement has first component \(r=2\ell\), so this term is identically zero. The argument uses the separated reflection geometry, not the unproved global positive definiteness of \(k_P\) after contact subtraction.

The same bump radius for every packet position matters. It makes every cross covariance come from one function \(k_{P,\delta}\), independent of which direction or radius is being combined. If the mollifier were scaled separately with each direction or radius, additional Taylor terms would enter and the stated exact cancellations would need a new argument.

For tangential pair displacements \(u,v\), direct enumeration of the two cross pairings gives

\[
\begin{aligned}
&k_{P,\delta}(re_0+v-u)\,k_{P,\delta}(re_0-v+u)\\
&\quad+
k_{P,\delta}(re_0-v-u)\,k_{P,\delta}(re_0+v+u)\\
&=g_{P,\delta}(u-v)+g_{P,\delta}(u+v).
\end{aligned}
\tag{2.1}
\]

Thus the Wick kernel is even separately in \(u\) and \(v\). For the two-direction packet, all derivative arguments and convolution offsets obey

\[
|z|+2\delta\le2s+2\delta
\le\frac58\ell<\ell.
\tag{2.2}
\]

They lie in the stated compact ball centered at \(2\ell e_0\), which is separated from zero. The bound includes entire Taylor segments.

## 3. The fourth-order constant and point-reference error

The fourth derivative of a product has the binomial partition coefficients \(1,4,6,4,1\). Applying the uniform operator-norm bounds for \(D^jk_P\), and allowing the sign changes from \(z\mapsto-z\), gives

\[
\|D^4g_{P,\delta}\|_{\rm op}
\le2c_0c_4+8c_1c_3+6c_2^2=B_\ell.
\tag{3.1}
\]

Convolution preserves each derivative bound because \(\nu_\delta\) is a probability density.

Let \(c_1=1,c_2=-1\). The signed sum

\[
\sum_{\alpha,\beta}c_\alpha c_\beta
\mathcal W(se_\alpha,se_\beta)
\]

kills the constant Taylor term in each variable; separate evenness kills the first derivative in each variable. There are four signed coefficient products. Each second-order integral remainder has total weight \(1/2\), so the two remainder weights have total mass \(1/4\). Also

\[
\|D_u^2D_v^2\mathcal W\|_{\rm op}
\le2\|D^4g\|_{\rm op}.
\]

The resulting constant is exactly

\[
4\cdot\frac14\cdot2B_\ell=2B_\ell.
\tag{3.2}
\]

No extra factor of two is missing. The lower bound \(N_W\ge0\) follows independently from the positive reflection Gram matrix of the four smeared linear fields. The symmetric pair vector

\[
\frac{v_f\otimes v_g+v_g\otimes v_f}{\sqrt2}
\]

has inner products equal to the two cross Wick contractions. This justifies nonnegativity for signed pair coefficients without assigning a sign to the cumulant matrix.

For the optional numerical point reference, \(\nu_\delta\) has zero first moment and support radius \(2\delta\). Taylor's second-order remainder gives

\[
\|D^jk_{P,\delta}-D^jk_P\|_{\rm op}
\le\frac12c_{j+2}\int|z|^2\nu_\delta(z)\,dz
\le2c_{j+2}\delta^2,\qquad 0\le j\le4.
\tag{3.3}
\]

The product rule thus bounds \(D^4(g_{P,\delta}-g_{P,0})\) by \(C_\ell\delta^2\). Applying the same double Taylor cancellation as above retains the factor \(s^4\), yielding

\[
|N_{W,P}(P_{s,\delta})-N_{W,P}(P_{s,0})|
\le C_\ell' a_s^2s^4\delta^2.
\tag{3.4}
\]

It would be weaker and less useful to estimate each Wick entry separately by \(O(\delta^2)\), which loses the cancellation. The author keeps the correct mixed difference.

As a separate coefficient check, cubic symmetry simplifies the unscaled two-direction expression to

\[
2g(0)+2g(2se_1)-4g(s(e_1+e_2)).
\tag{3.5}
\]

Its quadratic terms cancel and its fourth-order coefficient is

\[
\partial_1^4g(0)-\partial_1^2\partial_2^2g(0).
\tag{3.6}
\]

At \(re_0\), the transverse coordinate flips kill the odd derivatives and \(\partial_1\partial_2k\); coordinate exchange gives \(\partial_1^2k=\partial_2^2k\). Differentiating \(g(z)=k(re_0+z)k(re_0-z)\) consequently produces

\[
2k(\partial_1^4k-\partial_1^2\partial_2^2k)
 +4(\partial_1^2k)^2,
\tag{3.7}
\]

as claimed. Derivatives through order six give the uniform \(O_\ell(s^6)\) remainder. Nonnegativity of the coefficient follows by taking \(s\downarrow0\) in the nonnegative Wick norm of the unscaled packet.

## 4. Actual Gram certificate and the limit order

At every finite lattice scale, the packet is made from four fixed smooth tests with support a positive distance from the reflection plane. The reflected quadratic norm of its centered version has the exact decomposition

\[
\|P_L-\mathbb EP_L\|_\theta^2=N_{W,L}(P_L)+K_{4,L}(P_L).
\tag{4.1}
\]

Reflection positivity of the actual Gram matrix with a centered insertion \(A_L\) gives

\[
N_{W,L}+K_{4,L}
\ge\frac{|\operatorname{Cov}(\theta A_L,P_L)|^2}
          {\operatorname{Cov}(\theta A_L,A_L)}.
\tag{4.2}
\]

If the denominator is zero, the numerator is zero by Cauchy--Schwarz in that same form. Defining the ratio to be zero in this case is consistent. No ordinary \(L^2\) bound or continuum limit for \(A_L\) is needed.

For each *fixed* \(s>0\), \(\delta>0\), field-law convergence and common moment bounds give convergence of both \(N_{W,L}\) and \(K_{4,L}\). This verifies the corollary with a strict liminf response margin along that field subsequence. Compactness of the whole actual family additionally gives

\[
\limsup_LN_{W,L}\le C_\ell a_s^2s^4
\tag{4.3}
\]

at those same fixed radii.

The two quantifiers in the author's formula (3.7) are correct:

- A strict **limsup** response margin gives a sequence retaining a fixed positive margin, followed by a field subsubsequence; at least one non-Gaussian accumulation law results.
- A strict **liminf** margin applies to every field-law subsequence and excludes every Gaussian accumulation law.

The scalar response ratio is bounded by (4.1), whose fixed-packet moments have common bounds. Thus extracting a sequence realizing the limsup does not require an unproved compactness property for the insertion itself.

When bounds on \(m_L\) and the absolute response are supplied separately, the lower response bound must be nonnegative before squaring. The author makes this explicit in (3.8)--(3.10). A strict inequality for the chosen \(s\) allows selecting one sufficiently small **positive** common \(\delta\), and then taking \(L\to\infty\) at fixed tests. This avoids using an actual point-pair random variable. None of these arguments licenses a shrinking \(\delta_L\) or \(s_L\) without a separate uniform mesh estimate.

Multiplying the insertion by a nonzero deterministic factor leaves the response ratio unchanged. Multiplying the packet by \(a_s\) multiplies both the squared response and the Wick reference by \(a_s^2\). The comparison with a conditional \(s^3\) tensor response is therefore algebraically correct and does not obtain that response from a freely chosen normalization.

## 5. Signed fourth contraction to the fixed positive detector

For every pair of nonnegative compact positive-half tests, the corresponding entry of the fourth-defect measure is nonnegative. If \(f_j\le F_jh_*\) and \(g_j\le G_jh_*\), entrywise measure domination gives

\[
0\le q_{ij}\le F_iG_iF_jG_j\,d(P).
\tag{5.1}
\]

Since

\[
K_4(Q)=-\sum_{i,j}w_iw_jq_{ij},
\]

the same-sign coefficient pairs are nonpositive and may be dropped in an upper bound. The opposite-sign pairs occur in both orders, giving

\[
K_4(Q)\le
2\left(\sum_{w_i>0}|w_i|F_iG_i\right)
 \left(\sum_{w_j<0}|w_j|F_jG_j\right)d(P).
\tag{5.2}
\]

This verifies the coefficient \(2B_+B_-\) and the resulting lower bound on \(d(P)\) when \(K_4(Q)\) has a strictly positive lower bound. The proof never treats \((q_{ij})\) as positive semidefinite; this is important in view of the exact counterexample in reflection-deficit.md.

For compact supports strictly inside the positive half-space, the comparison constants against \(h_*\) are finite. The packet stays in one fixed compact set with \(h_*>0\), so each constant is bounded by a geometric multiple of \(\delta^{-3}\). This gives a valid strictly positive fixed-test result, but no uniform positive bound if \(\delta\downarrow0\). The author retains this limitation.

Finally expanding \(T_*=h_*+\theta h_*\) in the nonnegative fourth-defect measure and retaining the six terms with two copies on each side proves

\[
-\kappa_4(X(T_*))\ge6d(P).
\tag{5.3}
\]

This conversion preserves the actual field subsequence and does not change its normalization.

## 6. Higher stencil and finite insertion Gram matrix

For a positive integer \(m\), tensor moment cancellation through order \(m-1\) removes the Taylor polynomial in each of the two displacement variables. The integral \(m\)-th remainder has weight

\[
\frac{(1-t)^{m-1}}{(m-1)!},
\qquad
\int_0^1\frac{(1-t)^{m-1}}{(m-1)!}\,dt=\frac1{m!}.
\]

Bounding the two cross contractions by \(2\sup\|D^{2m}g\|_{\rm op}\) gives the author's exact coefficient

\[
\frac{2a_s^2s^{2m}}{(m!)^2}
\left(\sum_j|c_j|\,|v_j|^m\right)^2.
\tag{6.1}
\]

The common radius \(\delta\) again ensures that this is one kernel before cancellation. The condition \(sR\le\ell/4\), together with \(\delta\le\ell/4\), keeps all convolution arguments in the off-origin ball of radius \(\ell\). Pairwise disjoint support within the positive half is not needed for this hierarchy; cross-reflection separation and finite smoothness suffice.

For

\[
F_s-\lambda^{-2}F_{\lambda s},
\]

even symmetrization removes odd moments, the angular difference removes the zeroth moment, and the two radii have cancelling second tensor moments. The order is therefore \(m=4\), and the Wick norm is \(O(a_s^2s^8)\). If a separately proved **signed** response of one common insertion has coefficient \(cs^\alpha\), combining the same two radii multiplies it by \(1-\lambda^{\alpha-2}\). An absolute lower bound at each radius would not justify that subtraction; the author explicitly excludes that inference. The corrected formula (5.6a) controls the two signed mesh-limit responses with one insertion \(A_{L,s,\delta}\), one bump radius, and errors \(e_{0,s,\delta},e_{1,s,\delta}\) that vanish as \(\delta\downarrow0\) at fixed \(s\). Choose \(s\) with a strict leading margin, then a common positive \(\delta\) so that \(e_{0,s,\delta}+\lambda^{-2}e_{1,s,\delta}\) is smaller than a fixed fraction of the signed leading term. The finite-test mesh-limit certificate then applies without a pointwise four-field limit.

For finitely many insertions, the joint actual reflection Gram matrix has block form

\[
\begin{pmatrix}
M&B\\ B^{\mathsf T}&W+J
\end{pmatrix}\succeq0.
\tag{6.2}
\]

Every column of \(B\) is orthogonal to \(\ker M\), since a zero-norm insertion is orthogonal to every vector in the positive form. Thus \(\operatorname{Ran}B\subset\operatorname{Ran}M\). Restricting to the positive eigenspace and completing the square proves

\[
J\succeq B^{\mathsf T}M^+B-W.
\tag{6.3}
\]

This is the valid generalized Schur complement; it does not assume any sign for \(J\) separately. The scalar variational formula and its zero-range convention follow immediately.

If \(M\preceq U\) with \(U\) positive definite, then for \(c=U^{-1}b\) the joint Gram inequality in its completed-square form gives

\[
\|Q\|_\theta^2
\ge2c^{\mathsf T}b-c^{\mathsf T}Mc
\ge b^{\mathsf T}U^{-1}b.
\tag{6.4}
\]

Subtracting the Wick norm proves the proposed matrix-upper-bound version even if \(M\) is singular. This provides an independent verification that no unjustified inverse order involving a singular matrix has entered.

## 7. Accepted scope

The checked result removes the need for a unique radial pure-power covariance in the **Gaussian reference comparison**. It also makes the conversion from a successful signed physical response to the fixed nonnegative fourth detector quantitative.

It does not prove that any actual critical insertion beats that reference. The signed tensor susceptibility, a nonzero response with the required scaling, the original fixed pure-power normalization, full-sequence law, and full conformal covariance remain separate open inputs. Further finite graph enumeration would not verify any of those missing analytic estimates, and none was used for this review.
