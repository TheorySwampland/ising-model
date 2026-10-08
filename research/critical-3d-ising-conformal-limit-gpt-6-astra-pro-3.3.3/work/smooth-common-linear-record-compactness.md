# Uniform smooth-record approximation of the original common linear score

Adopted in Ising 3.3.3, batch 47, after the [complete review with its precise participation boundary](review-smooth-common-linear-record-compactness.md). The old-unit reviewer supplied LC25–LC26 before authorship; root rechecked that interface, and its identical CI8 formula also has the separate complete native review. LC1–LC24 are the new nonparticipating spatial-review scope. The spin law in LC1 is on plus/minus-one spins. [CI](cp17-and-matched-posterior-interface.md) now supplies the separately proved finite-record identification. [Exact scope](../input/density-and-record-source-audit.md).

2026-10-08. Ising 3.3.3, audit_current_mixing. New scratch candidate, awaiting independent review. The coordinating root proposed investigating the original common score; the convolution, width comparison and compactness proof below were developed in this branch. The old-unit investigator supplied the exact CP17 location and the finite-noisy-linear-regression observation used in §7.

This proves a spatial compactness statement for the original **bulk Gaussian-source** linear score. Combined with the separately proved MP theorem, it yields a finite-noisy-smooth-record approximation for that same normalized positive spin-linear target, on a Binder-vanishing subsequence of the same SQ list. It does not prove the peer's original CP17 for retained plane/boundary records or for every bounded Lipschitz target function. In particular no such Binder-vanishing subsequence is asserted to exist.

## 1. Assumptions, records, and the main finite-test statement

Let the spin law be a centered, translation-invariant law on the cubic lattice with
\[
G(i,j)=g(i-j),\qquad 0\le g\le1,\qquad g(0)=1,
\tag{LC1}
\]
where g is positive definite. The infinite critical free Ising state is the intended application. The spatial proof through §7 needs no power law, SQ selector, current expansion or Gaussian prior assumption. Let every real R be at least one and set
\[
w_i=e^{-|i|^2/(2R^2)},\quad
W_R=\sum_iw_i,\quad \mu_R(i)=w_i/W_R,\quad
\lambda_R=\sum_iw_i g(i),
\]
\[
X_R=\sum_iw_i\sigma_i,\quad V_R=E X_R^2,\quad
s_i=\alpha w_i/\lambda_R,\quad
\pi_i=s_i/(1+s_i),\qquad 0<\alpha\le\alpha_0<1.
\tag{LC2}
\]
All sums defining X converge absolutely. Observe either
\[
Y_i^G=\sqrt{s_i}\sigma_i+Z_i,\qquad
Y_i^E=\frac{(1+s_i)\xi_i\sigma_i}{\sqrt{s_i}},
\tag{LC3}
\]
where the Z are independent standard Gaussian noises and the mask variables are independent Bernoulli(pi_i), independent of the spins. The erasure record includes its original absence flags; LC3 is a measurable statistic of that record. No trimming or new mask law is introduced.

Both centered records have exactly
\[
\operatorname{Cov}(Y^G)=\operatorname{Cov}(Y^E)=I+A_R,\quad
A_R(i,j)=\sqrt{s_i}G(i,j)\sqrt{s_j},
\quad E[X_RY_i^\bullet]=f_i=\sqrt{s_i}(G*w)_i.
\tag{LC4}
\]
Here and below a linear statistic of the countable record is an L² limit of finite linear combinations, not an inner product with an assumed ell²-valued random vector. Write
\[
b_R=(I+A_R)^{-1}f,\quad
L_R^\bullet=\sum_i b_R(i)Y_i^\bullet,\quad
q_R=E(L_R^\bullet)^2.
\tag{LC5}
\]
These are the complete best linear predictions of X_R and their common energy.

For a real test function h define the genuine smooth macro record
\[
Z_R^\bullet(h)=\sum_i\sqrt{\mu_R(i)}h(i/R)Y_i^\bullet.
\tag{LC6}
\]
There is a single countable real family h_1,h_2,... in C_c^\infty(R³), with nested finite spans, such that if q_(R,k) is the best linear prediction energy from its first k records, then
\[
\lim_{k\to\infty}\ \sup_{R\ge1,\ 0<\alpha\le\alpha_0}
\frac{q_R-q_{R,k}}{\alpha V_R}=0.
\tag{LC7}
\]
The family depends only on alpha_0 and dimension; it need not depend on the correlation function or a chosen limit law. Redundant functions can be removed once and for all. It then also satisfies the noisy version in §7, with the order R first, noise second, number of tests last.

## 2. Exact Gaussian width comparison and potential maximum

By positive definiteness, g is the Fourier transform of a finite positive measure on the torus. The absolutely convergent Fourier series of w_R is strictly positive. Poisson summation gives
\[
\widehat w_R(\theta)
=(2\pi)^{3/2}R^3
\sum_{n\in\mathbb Z^3}e^{-R^2|\theta+2\pi n|^2/2}.
\tag{LC8}
\]
Thus for every c>=1,
\[
0<\widehat w_{cR}\le c^3\widehat w_R,\qquad
\lambda_{cR}\le c^3\lambda_R.
\tag{LC9}
\]
The same integral representation shows G*w_R is positive definite. Its value at any site has absolute value at most its value at zero. Because its terms are nonnegative,
\[
0\le(G*w_R)_i\le\lambda_R
\tag{LC10}
\]
for every site, including sites far outside the central source region. This is the previous GHSC2 potential argument; LC9 is the explicit width comparison needed here. Neither step presupposes summability of g.

W_R is comparable to R³ uniformly for R>=1. The potential maximum gives V_R<=W_R lambda_R. For the converse, changing variables z=i-j yields
\[
V_R=\sum_zg(z)e^{-|z|^2/(4R^2)}
\sum_i e^{-|i-z/2|^2/R^2}.
\tag{LC11}
\]
The inner Gaussian lattice sum is at least cR³ uniformly over all real shifts z/2. For example, in each coordinate an interval of length 2R contains at least R integers for R>=1; the enclosed product box contributes at least e^-3 R³. Since exp(-|z|²/(4R²))>=w_R(z) and R³>=cW_R, LC11 gives
\[
cW_R\lambda_R\le V_R\le W_R\lambda_R.
\tag{LC12}
\]
In particular c_R=(lambda_R W_R/V_R)^(1/2) stays between two fixed positive constants for every real R>=1. No critical susceptibility growth enters this comparison.

## 3. The normalized resolvent profile

On functions on the lattice define
\[
(T_Rh)(i)=\lambda_R^{-1}\sum_jg(i-j)w_jh(j).
\tag{LC13}
\]
This is a positive contraction on ell-infinity by LC10. It is self-adjoint and positive on L²(mu_R). The unitary map U_Rh(i)=sqrt(mu_R(i))h(i) gives
\[
A_R=\alpha U_RT_RU_R^{-1}.
\tag{LC14}
\]
The Schur test with vector sqrt(w) gives ||A_R||<=alpha; equivalently ||T_R||_(L²(mu))<=1. The formula also follows by the contraction's symmetric weighted kernel. The all-site operator is first defined on finite sequences and extended with this bound.

Let
\[
H_R=(I+\alpha T_R)^{-1}T_R1
=\sum_{n=0}^{\infty}(-\alpha)^nT_R^{\,n+1}1.
\tag{LC15}
\]
The series converges uniformly in the lattice variable, and also in L²(mu). Direct substitution using f_i=sqrt(alpha w_i/lambda_R)(G*w)_i gives the exact coefficient identity
\[
\frac{b_R(i)}{\sqrt{V_R}}
=\sqrt{\alpha}\,c_R\sqrt{\mu_R(i)}\,H_R(i).
\tag{LC16}
\]
In particular the normalization is that of the actual source and actual target variance, with no continuum covariance inserted.

## 4. A translation estimate that preserves the full Gaussian tail

For a bounded lattice function h put
\[
\operatorname{Lip}_R(h)
=R\max_{\ell=1,2,3}\sup_i|h(i+e_\ell)-h(i)|.
\]
There is a numerical constant C such that
\[
\operatorname{Lip}_R(T_Rh)
\le \operatorname{Lip}_R(h)+C\|h\|_\infty,
\qquad R\ge1.
\tag{LC17}
\]
To prove it, shift the summation variable, not the correlation kernel:
\[
(T_Rh)(i+e_\ell)-(T_Rh)(i)
=\lambda_R^{-1}\sum_jg(i-j)
[w_{j+e_\ell}h(j+e_\ell)-w_jh(j)].
\]
The second part after adding and subtracting w_jh(j+e_l) is bounded by
Lip_R(h)/R times (G*w)_i/lambda_R. For the first part, the mean value theorem for the Gaussian gives, uniformly in j and R>=1,
\[
|w_{j+e_\ell}-w_j|
\le (C/R)e^{-|j|^2/(4R^2)}=(C/R)w_{\sqrt2R}(j).
\tag{LC18}
\]
For completeness, after setting u=j/R and 0<=t<=1/R, the derivative is bounded by R^-1 |u_l+t|exp(-|u+t e_l|²/2). Multiplication by exp(|u|²/4) is bounded uniformly over u and |t|<=1. This proves LC18. Its convolution with g is at most lambda_(sqrt2 R), which is at most 2^(3/2)lambda_R by LC9–LC10. These two bounds prove LC17.

Starting with the constant one and using the ell-infinity contraction gives
\[
\|T_R^n1\|_\infty\le1,\qquad
\operatorname{Lip}_R(T_R^n1)\le Cn.
\]
The uniformly convergent Neumann series may therefore be differenced term by term:
\[
\|H_R\|_\infty\le(1-\alpha_0)^{-1},\qquad
\operatorname{Lip}_R(H_R)\le C(1-\alpha_0)^{-2}.
\tag{LC19}
\]
Unlike an operator-norm compactness claim, LC19 directly controls translations at the physical scale R. It makes no spatial differentiability assumption about g and applies equally to every real R>=1.

## 5. Fixed smooth tests uniformly approximate the profile

Extend H_R from R^-1 Z³ to a continuous function on R³ by multilinear interpolation on cells of side 1/R. Its sup norm has the same bound and its Euclidean Lipschitz constant is at most sqrt(3) times the second bound in LC19. Denote the extension by tilde H_R.

The Gaussian discrete measures obey
\[
\sup_{R\ge1}\mu_R\{i:|i|/R>L\}\le C e^{-cL^2}.
\tag{LC20}
\]
One proof covers sites by cubes of side 1/R and bounds their Gaussian weights by a wider continuous Gaussian, using W_R>=cR³. Constants can absorb bounded L. No correlation assumption is needed.

Fix an accuracy epsilon>0. On a ball of radius L choose a fixed smooth partition of unity subordinate to balls of diameter at most ell, extend its support to the ball of radius L+1, and denote its finitely many functions by phi_j. At the center z_j choose the coefficient a_(R,j)=tilde H_R(z_j). The usual nonnegative partition construction may include an outer cutoff; on the central ball the functions sum to one, and everywhere their sum is at most one. Thus
\[
\left\|H_R-\sum_j a_{R,j}\phi_j(i/R)\right\|_{L^2(\mu_R)}^2
\le C_{\alpha_0}\{\ell^2+e^{-cL^2}\}.
\tag{LC21}
\]
All coefficients are bounded uniformly in R, alpha and g. On the central ball use the Lipschitz bound; outside use the boundedness of both functions and LC20. Choosing L and then ell makes the right side less than epsilon. Performing this construction at accuracies tending to zero and taking successive unions gives one countable collection of compactly supported smooth tests. Removing linear dependencies does not change any finite approximation space after possibly enlarging its index.

The energy norm of a record statistic with coefficients U_R h is at most (1+alpha)||h||²_(L²(mu)). Consequently LC16 and LC21 give a statistic using these finitely many records whose squared L² distance from L_R^\bullet is at most
\[
C_{\alpha_0}\alpha V_R\epsilon
\tag{LC22}
\]
in either experiment, with the identical deterministic coefficients. The best finite-record linear predictor is at least as good. Orthogonality of X_R-L_R^\bullet to every finite-record linear statistic proves LC7. This proves uniform tightness of the complete linear coefficient profile, rather than assuming it from covariance convergence.

## 6. Original erasures, ordinary smooth count records, and countable limits

LC3 is the exact matched erasure variable, not xi sigma/sqrt(pi). For h in C_c^\infty, LC6 becomes
\[
Z_R^E(h)
=\sqrt{\frac{\lambda_R}{\alpha W_R}}
\sum_i(1+s_i)h(i/R)\xi_i\sigma_i.
\tag{LC23}
\]
For each fixed R its compactly supported sum is finite. If one prefers the unweighted smooth count record
\[
\overline Z_R^E(h)=\sqrt{\frac{\lambda_R}{\alpha W_R}}
\sum_i h(i/R)\xi_i\sigma_i,
\]
the exact relation is
\[
Z_R^E(h)=\overline Z_R^E(h)
+(\alpha/\lambda_R)\overline Z_R^E(e^{-|\cdot|^2/2}h).
\tag{LC24}
\]
Adding the second fixed smooth test to the countable family realizes all these scores without a changing class of probe functions. This is an identity, not a replacement of pi_i by alpha w_i/lambda_R.

At fixed R the original infinite free state is taken first. One may construct it by outer exhaustion at fixed finite source and observation sets, then remove the absolutely summable positive source cutoff, then increase observation windows. The bound I+A>=I and its bounded upper norm show that finitely supported coefficients are dense in the complete linear-score energy norm. The complete score in LC5 is their limit; it is also the orthogonal projection onto the closed full linear span. The full Gaussian record is countable, not ell²-valued. The mask is almost surely finite because sum pi<=alpha W_R/lambda_R<infinity, although the proof only needs the same L² construction. The source weights and lambda in all these passages are the prescribed infinite-state ones.

Translation invariance was used only after this outer limit. I do not claim LC17 for a finite free box as though it had the infinite convolution kernel. No exchange of the scale limit with outer exhaustion is needed.

## 7. Adding a fixed finite amount of noise

Use a real linearly independent enumeration of the tests. For a fixed k the deterministic Gram matrix
\[
M_{R,k}(a,b)=\sum_i\mu_R(i)h_a(i/R)h_b(i/R)
\]
converges by Riemann sums to the strictly positive definite Gram matrix under the normalized continuous Gaussian density. Hence M_(R,k)>=c_k I for all sufficiently large real R. Since I+A>=I,
\[
\operatorname{Cov}(Z_R^\bullet(h_1),\ldots,Z_R^\bullet(h_k))
\succeq M_{R,k}\succeq c_k I.
\tag{LC25}
\]
The joint covariance inequality ff^T<=V_R A and ||A||<=alpha give ||f||²<=alpha V_R. Therefore q_R<=alpha V_R. The coefficients a of the optimal predictor from these k records satisfy
||a||²<=q_(R,k)/c_k<=alpha V_R/c_k.

Let eta be an independent k-dimensional standard Gaussian, independent of everything else, and q_(R,k,epsilon) the best linear energy after observing Z_R^(k)+epsilon eta. Evaluating the old optimal linear predictor on the noisy coordinates raises its mean squared error by epsilon²||a||². Thus
\[
0\le q_{R,k}-q_{R,k,\epsilon}
\le \epsilon^2\alpha V_R/c_k.
\tag{LC26}
\]
This verifies the noise order directly. The coefficients may vary with R; their norm is controlled at each fixed k. The statistic is always measurable with respect to the original record plus independent noise.

## 8. Precisely the bulk linear-target consequence of MP

Now specialize to the actual critical free Ising law and the already fixed SQ sequence. Read MP2–MP3 with its exact original Gaussian source, rational mask and common q_R. Suppose along a subsequence of this same SQ list that delta_R tends to zero. Fix 0<alpha<=alpha_0 small enough for MP. Its already established conclusion is
\[
(P_R^\bullet-q_R)/(\alpha^3V_R)\longrightarrow0,
\qquad \bullet\in\{G,E\}.
\tag{LC27}
\]
This is an imported conditional conclusion, not an assertion that delta_R vanishes.

Let P_(R,k,epsilon) denote the squared norm of the **nonlinear** conditional expectation of X_R from the noisy finite coordinates. Data processing with independent noise gives P_(R,k,epsilon)<=P_R^\bullet. Also P_(R,k,epsilon)>=q_(R,k,epsilon). Therefore
\[
0\le P_R^\bullet-P_{R,k,\epsilon}
\le(P_R^\bullet-q_R)+(q_R-q_{R,k})
+\epsilon^2\alpha V_R/c_k.
\tag{LC28}
\]
Taking R to infinity on that same subsequence, then epsilon down to zero at fixed k, then k to infinity gives
\[
\boxed{\ \lim_{k\to\infty}\lim_{\epsilon\downarrow0}\limsup_R
\frac{P_R^\bullet-P_{R,k,\epsilon}}{\alpha^3V_R}=0.\ }
\tag{LC29}
\]
For the target U_R=X_R/sqrt(V_R), this is exactly its analogous finite-noisy-coordinate energy approximation, with a harmless fixed factor alpha³. At fixed k, replacing its exact matched erasure coordinates by the enlarged ordinary-count family of LC24 is valid without an asymptotic law change.

No diagonal choice of epsilon before R was made. No alpha_R tending to zero is inserted. LC7 is uniform in strengths below alpha_0, but LC29 uses the fixed-strength MP conclusion and the noise factor alpha^-2. It is not asserted uniformly for arbitrarily fast decreasing alpha_R.

## 9. Scope of continuum compatibility

The probes above are fixed C_c^\infty functions on the bulk scale, so they form genuine compatible coordinates whenever their joint continuum laws with the declared target are separately supplied. LC7 and LC29 themselves require no covariance-kernel convergence or identification of such a law.

For orientation, in the Gaussian channel there is the exact decomposition
\[
Z_R^G(h)
=\sqrt{\alpha}\,(\lambda_RW_R)^{-1/2}
\sum_iw_i h(i/R)\sigma_i
+W_R^{-1/2}\sum_i\sqrt{w_i}h(i/R)Z_i.
\tag{LC30}
\]
The second term is independent of the spin field and has a deterministic covariance converging to the continuous Gaussian-weighted L² inner product. This identifies its noise once a joint law for the first terms has been fixed. It does not prove a prescribed continuum field law or uniqueness of one.

Most importantly, the original peer CP17 is broader: it concerns the retained separating boundary record and every bounded Lipschitz target function f(A_R), with specified joint continuum coordinates. The present records observe the bulk; the target treated here is one positive spin-linear variable. A theorem for E[X_R|record] does not imply the same theorem for E[f(X_R)|record] or for all declared bulk observables. Nonlinear hidden information can have zero correlation with X_R. No full-boundary-to-sparse-record comparison is supplied here.

Thus LC29 removes the spatial finite-test gap in the **same bulk linear-target MP interface**. The original plane CP17, the complete boundary Markov transfer, positive critical Binder amplitude, a unique scaling limit and conformal covariance remain outside this result.

## 10. Source record and reading scope

The new spatial estimates LC9 and LC17–LC22 are proved above. The potential maximum LC10 is the exact GHSC2 argument from own work/gaussian-heat-scale-bridge.md, blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e; I am an author of that earlier source. The original experiment and countable-energy conventions are own published EG/GLM, whose full proofs and reviews were previously read; their norms also follow directly from LC4 here.

The complete 344-line root manuscript root-matched-posterior/matched-reference-complete-posterior.md was freshly read in full for the scope and use of MP2–MP3, including its stronger-channel correction, fixed-degree composition and exact order of limits. Its independent old-unit review's identity and scope were read; I do not relabel this use as a new independent full review of every FO input. The root MP is an input only to LC27–LC29, not to the spatial theorem.

The exact CP17 object is peer Ising 3.3.2 at commit 0114906b853b3c24112d5ec7b465352d0a11ee36, work/conditional-boundary-projection-continuity.md. Its §5–§7, especially the precise CP17 display and warning about nonlinear target functions, were freshly read. The old-unit investigator independently located this scope and supplied LC25–LC26's convenient optimal-linear-noise formulation. The actual source identities and fresh reading boundaries are preserved in the adjacent manifest.

No peer or frozen author was edited. This manuscript is a new candidate for independent review, not a claim of completion of the original research goal.
