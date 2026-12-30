# A squared-source budget for the complete odd allocation posterior

Publication navigation: [batch report](../output/continuation-squared-source-odd-allocation-2026-10-09.md) · [complete nonauthor review](review-squared-source-complete-odd-allocation-budget.md) · [exact frozen originals](../../../../squared-source-odd-allocation-intake/frozen-manuscripts.json). Only this navigation was added; the reviewed body and historical author-freeze status remain unchanged.

Unit Ising 3.3.3. Author: retained_profile_continuation. SOA-v1, 2026-10-09 UTC. This is a new author manuscript awaiting complete nonauthor review. Root selected the question of extending the SOC linear ceiling to actual nonlinear odd prediction, but supplied no proof step below. All previous author, reviewer and peer objects remain unchanged.

The full odd source posterior admits a bound retaining \(A_e=\sum_i e_i s_i^2\), under a radius condition on the spin-covariance operator and with an explicit trace cost. The actual output denominator is paid by the existing QNB/PS strong-to-weak bridge. This extends QAB's general \(A_e\) estimate beyond its \(J<1\) summation domain; it does not claim first complete-quotient control or a new natural-plane decay rate. NCS, FQP and QNC already provide those respective results with different source factors. The original non-Gaussian conformal-limit problem remains open.

## 1. Original source, copies and two actual channels

Begin with a finite free zero-field ferromagnetic pair-Ising law. Let \(w\ge0\) be nonzero, use two independent original replicas, and retain
\[
 X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
 V=EX^2>0,\quad q_x=\sigma_x\tau_x,\quad
 d=E(XX'/V\mid q),\quad F_x=E(X\sigma_x),\quad s_x=F_x^2/V.
 \tag{SOA1}
\]
Thus \(Ed=0\) and \(Ed^2\le1\). All expectations below retain this original prior and variance. A finite observation-copy set \(I\) has sites \(x_i\); different copies may have the same physical site and always have independent observation noises.

The theorem applies to either of the following channels, with the same choice made at both precision levels:
\[
 \begin{array}{ll}
 {\rm direct:}&Y_i=\sqrt{r_i}\,q_{x_i}+N_i,\\
 {\rm physical\ quotient:}&
 Z_i=(|\sqrt{r_i}\sigma_{x_i}+N_i|,
       |\sqrt{r_i}\tau_{x_i}+N_i'|,
       \operatorname{sgn}Y_i^{\sigma}\operatorname{sgn}Y_i^{\tau}).
 \end{array}\tag{SOA2}
\]
In the second line \(Y_i^\sigma,Y_i^\tau\) are the two variables inside the absolute values. This is the magnitude-retaining quotient, not the raw ordered pair. Its kernel depends on the original spins only through \(q_{x_i}\). Conditional on the whole original \(q\), the copied kernels in either channel are independent, including at repeated sites. No independence of the latent \(q_i\)'s is assumed.

Fix \(0\le r_i^+\le r_0<1\), put \(c=1-r_0\), and suppose
\[
 0\le r_i^-\le 6^{-1/c}r_i^+.
 \tag{SOA3}
\]
The \(+\) experiment is an auxiliary stronger channel, with unchanged source, copied locations and variance. For a single balanced spin in a scalar Gaussian channel put \(b(r)=E\tanh^2(\sqrt r\,Y)\). Under the product balanced-mixture reference at the strong end, the local statistic is respectively
\[
 T_i=\tanh(\sqrt{r_i^+}Y_i),\quad
 T_i=\tanh(\sqrt{r_i^+}Y_i^\sigma)
       \tanh(\sqrt{r_i^+}Y_i^\tau),
 \qquad e_i=ET_i^2=b(r_i^+)\ \hbox{or}\ b(r_i^+)^2.
 \tag{SOA4}
\]
These are deterministic unconditional reliabilities under the specified references. The original conditional channels are not replaced by their averaged reliabilities. In particular \(b(r)\le\min(r,1)\).

On the copy space let
\[
 G_{ij}=E\sigma_{x_i}\sigma_{x_j},\quad
 K=D_{\sqrt e}GD_{\sqrt e},\quad
 \kappa=\|K\|,\quad J=\operatorname{Tr}K^2,\quad
 a_i=\sqrt{e_i}s_{x_i},\quad A=\|a\|^2.
 \tag{SOA5}
\]
\(K\) is positive semidefinite and entrywise nonnegative. It contains \(G\), not the overlap covariance \(G^2\); consequently \(J=\sum_{ij}e_i e_jG_{ij}^2\), not the overlap Hilbert--Schmidt cost with \(G_{ij}^4\). Set \(x=\kappa^2\), \(h=1-x\), and, for \(x<1,J\ge0\), define
\[
 {\cal P}(x,J)=
 (1+J/h)^2+\frac{2J}{h^2}
 +\frac{4x}{h}(1+J/h)+\frac{4x(1+x)}{h^2}.
 \tag{SOA6}
\]

**Finite complete-posterior theorem.** If \(\kappa<1\), with no requirement \(J<1\), then the full weak output \({\cal O}^-\) satisfies
\[
 \boxed{\quad
 E|E(d\mid{\cal O}^-)|^2
 \le \frac{A}{h}\exp(J/h)\,{\cal P}(x,J),\qquad
 E_{\mu^-}D_-^{-2}\le\exp(J/h).
 \quad}\tag{SOA7}
\]
The first expectation is under the actual spin/noise output law. The second is under its weak product-mixture reference. They are different measures. For every fixed \(\bar\kappa<1\) the first upper bound is at most
\(C_{\bar\kappa}A(1+J)^2\exp[J/(1-\bar\kappa^2)]\) when \(\kappa\le\bar\kappa\). All continuous output functions, all subset sizes and all copied-coordinate interactions are included.

## 2. Exact densities and the inherited denominator payment

For a finite set of copies let \(\mu_r\) be the product of scalar balanced-spin Gaussian mixtures in the direct case, and the product of their paired versions in the quotient case. The respective local statistics of SOA4, at precision \(r\), are independent symmetric variables under \(\mu_r\). Direct kernel division, or local common-orientation averaging in the quotient, gives
\[
 D_r=E_q\prod_{i\in I}(1+q_{x_i}T_i),\quad
 N_r=E_q\!\left[d\prod_{i\in I}(1+q_{x_i}T_i)\right],\quad
 E_{\rm actual}|E(d\mid{\cal O}_r)|^2=\int N_r^2/D_r\,d\mu_r.
 \tag{SOA8}
\]
The quotient formulas are invariant under each simultaneous local sign reversal and therefore are its actual densities. The direct formula is its original scalar Gaussian kernel. Both keep every independent noise attached to its formal copy.

Write
\[
 {\cal B}=\int D_+^2\,d\mu^+,\qquad {\cal S}_d=\int N_+^2\,d\mu^+.
\]
QNB supplies the signed-target moving-reference bridge for the quotient. PS gives the identical direct-channel proof: its relative-density calculus and signed majorant require no special property of its even target, so the same argument applies to (d). At exactly SOA3 these existing arguments give
\[
 E_{\mu^-}D_-^{-2}\le{\cal B}^2,\qquad
 \|N_-\|_{L^4(\mu^-)}\le\|N_+\|_{L^2(\mu^+)},\qquad
 E_{\rm actual}|E(d\mid{\cal O}^-)|^2\le{\cal S}_d{\cal B}.
 \tag{SOA9}
\]
For scope: reference, positive output density and signed output density evolve by the same coordinatewise OU kernel; the reference Hessian is at least \(cI\). Its reverse norm curve goes from \(1/2\) to \(-2\), its forward curve from \(2\) to \(7\), in time \(\log6/(2c)\). Signed numerators use a positive propagated majorant. Further coordinatewise degradation is by the same actual kernel. Thus SOA9 does not discard the denominator, replace the output by a Gaussian field, or apply Ising DSS to the allocation. The last factor in SOA9 is \({\cal B}\), not its square root. These are existing results and are not reproved or recounted as a new theorem here.

Let \(\sigma_S=\prod_{i\in S}\sigma_{x_i}\), \(G_S=E\sigma_S\), \(e_S=\prod_{i\in S}e_i\). Exact product orthogonality and original replica independence yield
\[
 {\cal B}=\sum_{S\subset I}e_SG_S^4,\qquad
 {\cal S}_d=\sum_{\substack{S\subset I\\ |S|\ {\rm odd}}}
 e_S\left[\frac{E(X\sigma_S)^2}{V}\right]^2.
 \tag{SOA10}
\]
The empty source coefficient is zero; even formal subset sizes vanish by spin flip. Repeated physical labels are canceled only inside their spin products, not by deleting independent channel copies.

## 3. A two-mark contraction retaining the squared source

For an odd formal list \(S=(i_1,\ldots,i_n)\), DL's repeated-label first-root inequality gives
\[
 0\le E(X\sigma_S)/\sqrt V
 \le\sum_{\ell=1}^n\sqrt{s_{x_{i_\ell}}}\,G_{S\setminus\ell}.
\]
Every residual spin moment is in \([0,1]\). Cauchy--Schwarz over the \(n\) formal positions, followed by squaring and then \(G^2\le G\), proves
\[
 \left[\frac{E(X\sigma_S)^2}{V}\right]^2
 \le n^2\left(\sum_{\ell=1}^n
               s_{x_{i_\ell}}G_{S\setminus\ell}^2\right)^2
 \le n^2\left(\sum_{\ell=1}^n
               s_{x_{i_\ell}}\operatorname{Wick}_G(S\setminus\ell)\right)^2.
 \tag{SOA11}
\]
The last step uses the ordinary spin Wick bound, after the bounded-correlation contraction. In particular it does not square four unrestricted Gaussian layers or assert their exponential integrability.

For completeness, the inherited first-root inequality follows by a sourced plus vacuum current: the root component must contain another source, and a union bound over its possible partners followed by binary switching gives the recursion. If the source partition function vanishes, the left side is zero; if the root has a repeated physical occurrence, its deterministic self-pair term equals the parity-reduced correlation. Thus the recursion and SOA11 cover all repeated formal labels. Summing nonnegative original source weights supplies the displayed \(X\)-version. No new source tilt is used.

Let \(\xi,\eta\) be independent finite centered Gaussian vectors of covariance \(K\), and use ambient directional derivatives \(\partial_a^\xi,\partial_a^\eta\). These derivatives are applied to ordinary polynomial/exponential functions before evaluating at the Gaussian vectors, so singular covariance causes no difficulty. Define
\[
 {\cal Z}(z)=E e^{z\,\xi\cdot\eta},\qquad
 {\cal F}(z)=E[\partial_a^\xi\partial_a^\eta e^{z\,\xi\cdot\eta}],
 \qquad \Theta=z\partial_z .
 \tag{SOA12}
\]
Each coefficient of \({\cal F}\) is nonnegative. Indeed differentiating the \(n\)-fold product in each independent layer marks one of its \(n\) formal positions with \(a_i\); the remaining even Gaussian moments are Wick sums in entrywise nonnegative \(K\). Odd \(n\) survive, and even \(n\) vanish.

Explicitly the coefficient of \(z^n/n!\) is the unrestricted ordered sum over \(i_1,\ldots,i_n\) of
\[
 \left[
 \sum_{\ell=1}^n a_{i_\ell}
       \operatorname{Wick}_K(i_1,\ldots,\widehat{i_\ell},\ldots,i_n)
 \right]^2.
\]
For distinct copied labels its summand equals
\(e_S[\sum_{\ell}s_{x_{i_\ell}}\operatorname{Wick}_G(S\setminus\ell)]^2\).
The factor \(1/n!\) converts distinct ordered lists to copied subsets. Extending to all ordered lists adds only nonnegative terms, including their repeated physical sites and their new repeated copy labels. Consequently
\[
 {\cal S}_d\le[\Theta^2{\cal F}](1),\qquad
 {\cal B}\le{\cal Z}(1).
 \tag{SOA13}
\]
For the second inequality use \(G_S^4\le G_S^2\le\operatorname{Wick}_G(S)^2\) and the same ordered-list expansion. This density determinant comparison is already present in PS; the new source comparison is SOA11--13.

## 4. Exact marked resolvent and every constant

For \(|z|\kappa<1\), Gaussian integration yields
\[
 {\cal Z}(z)=\det(I-z^2K^2)^{-1/2},\qquad
 {\cal F}(z)=z{\cal Z}(z)R(z),\qquad
 R(z)=a^\top(I-z^2K^2)^{-1}a.
 \tag{SOA14}
\]
To verify the second identity without an inverse of \(K\), direct differentiation gives
\[
 \partial_a^\xi\partial_a^\eta e^{z\xi\cdot\eta}
 =\{z\|a\|^2+z^2(a\cdot\xi)(a\cdot\eta)\}e^{z\xi\cdot\eta}.
\]
The normalized tilted Gaussian cross-covariance is
\(zK^2(I-z^2K^2)^{-1}\). Substitution proves SOA14, using
\(I+z^2K^2(I-z^2K^2)^{-1}=(I-z^2K^2)^{-1}\).
The two-block Gaussian precision can be diagonalized on the support of \(K\); zero modes simply vanish in the Gaussian vectors. Ambient derivative terms remain as displayed. This includes repeated rows and zero reliabilities and requires no new physical Gaussian law or uniform norm of an artificial marked Gaussian variable.

There is an open integrability margin around \(z=1\) because \(\kappa<1\). The absolute bilinear form is bounded by \((\|\xi\|^2+\|\eta\|^2)/2\). Gaussian quadratic exponentials and each fixed polynomial insertion are integrable in this margin. Hence every power series, its first two \(\Theta\) derivatives, and the coefficient summation in SOA13 are justified. The source series is bounded by one analytic Gaussian series; no finite-degree remainder is dropped.

Put \(\ell=\log{\cal Z}\). At \(z=1\), spectral calculus gives
\[
 R\le A/h,\quad \Theta R\le2Ax/h^2,\quad
 \Theta^2R\le4Ax(1+x)/h^3,\quad
 \Theta\ell\le J/h,\quad \Theta^2\ell\le2J/h^2,\quad
 {\cal Z}(1)^2\le e^{J/h}.
 \tag{SOA15}
\]
For example, on an eigenvalue \(\lambda\) of \(K\), write \(u=z^2\lambda^2\).
The first two \(\Theta\) derivatives of \((1-u)^{-1}\) are
\(2u/(1-u)^2\) and \(4u(1+u)/(1-u)^3\).
Those of \(-\frac12\log(1-u)\) are \(u/(1-u)\) and \(2u/(1-u)^2\).
Summing the latter with \(\sum\lambda^2=J\) and using \(u\le x\) proves all derivative bounds. The determinant bound uses \(-\log(1-u)\le u/h\).

Direct product differentiation, without an extra uncounted mark, now gives
\[
 [\Theta^2{\cal F}](1)
 ={\cal Z}(1)\{[(1+\Theta\ell)^2+\Theta^2\ell]R
             +2(1+\Theta\ell)\Theta R+\Theta^2R\}_{z=1}
 \le {\cal Z}(1)\frac A h\,{\cal P}(x,J).
 \tag{SOA16}
\]
Combine SOA9, SOA13 and SOA15--16 to prove SOA7. The inverse bound uses only \({\cal B}\le{\cal Z}(1)\). If \(A=0\), the numerator bound is zero; if \(\kappa=0\), diagonal entries \(K_{ii}=e_i\) force every effective channel to vanish. These cases never require division by \(A\) or \(\kappa\).

## 5. Actual critical state, complete copied records and a direct-channel consequence

For a fixed finite source and copied window, the first-root/Wick and coefficient statements are finite spin-moment inequalities. Pass through genuine free outer boxes to the actual critical free state, and construct the finite Gaussian comparison from that limiting covariance. Restore a fixed nonnegative summable source afterward. The spin sums converge uniformly, \(V\) has an eventual positive lower bound, and all finitely many source coefficients converge. Physical observation rates remain the prescribed rates for the final source throughout this approximation; no tilted or truncated normalization is used for them.

The finite actual posterior passage may equivalently use the QNB/PS exponential lower bound for \(D\) and finite Gaussian tail domination, or apply SOA8--9 directly to the already constructed limiting prior. No convergence of a complete allocation disintegration is presumed. At a fixed \(R\), the original full Gaussian source is summable and supplies a bounded target \(d\); more generally \(d\in L^2\) whenever the two source sums exist with finite variance as specified.

For a countable copied record assume that every finite restriction obeys common bounds
\[
 \kappa_I\le\bar\kappa<1,\qquad
 J_I\le\bar J<\infty,\qquad
 A_I\le\bar A<\infty .
 \tag{SOA17}
\]
The exact nonnegative subset sums in SOA10 increase and remain finite by SOA13--16 with the barred parameters. Therefore the strong density and signed density martingales are \(L^2\)-bounded in their consistent product references. Their limits identify the complete actual output and signed measures. The weak density has the same property by the common reference kernel. Fatou passes its inverse-second-moment bound and forces positivity almost everywhere under its reference.

Independently, actual weak conditional projections of \(d\) converge in \(L^2\) as finite copied observations exhaust the record. SOA7 thus holds for the whole record with \(\bar A,\bar\kappa,\bar J\). These limits occur at a fixed original source and fixed real \(R\), before any scale sequence. There is no infinite Gaussian-noise vector in \(\ell^2\), infinite covariance inverse or assumed infinite determinant. Original independent location metadata may be retained by conditioning on it first and averaging deterministic uniform bounds afterward; observation-adaptive locations are not included.

For the original complete Gaussian source in the nearest-neighbor three-dimensional critical free state, the already paid SOC source bound is
\[
 s_*:=\sup_xF_R(x)^2/V_R\le C/R,\qquad R\ge1.
 \tag{SOA18}
\]
Its assumptions are all-real \(R\) and the original source, not the same-SQ deficit-zero branch. To recall its payment, \(F_R\) is positive definite and hence \(F_R(x)\le F_R(0)=\lambda_R\); pairing \(z,-z\) in the exact Gaussian source convolution gives
\(F_R(x)\ge w_R(x)\lambda_R\). Thus \(V_R\ge\lambda_R\sum_xw_R(x)^2\ge c\lambda_R R^3\). The critical infrared upper bound gives \(\lambda_R\le CR^2\). No allocation random-field comparison enters.

For deterministic copied weights \(u_i\ge0\), let
\(K_0=D_uGD_u,\ \rho=\|K_0\|,\ \Xi=\operatorname{Tr}K_0^2,\ A_0=\sum_i u_i^2s_i^2\).
Original covariance positivity gives
\[
 \sum_i u_i^2s_i\le\rho,\qquad A_0\le s_*\rho.
 \tag{SOA19}
\]
Indeed the joint covariance of \(X/\sqrt V\) and \((u_i\sigma_{x_i})_i\) is positive semidefinite; its off-diagonal vector is \(v_i=u_iF_{x_i}/\sqrt V\), so \(vv^\top\preceq K_0\) and \(\|v\|^2\le\rho\). This is the already proved SOC inequality and includes physical repetitions.

Consider the direct original allocation channel at time \(t>0\), with weak precision \(r_i^-=tu_i^2\). Use \(r_i^+=36tu_i^2\), and assume
\[
 36t\sup_i u_i^2\le\tfrac12,\qquad 36t\rho\le\bar\kappa<1,\qquad
 Y=(36t)^2\Xi<\infty .
 \tag{SOA20}
\]
Here \(r_0=1/2\) makes the exact bridge factor \(1/36\). Since \(e_i=b(r_i^+)\le36tu_i^2\), entrywise nonnegative operator comparison and the trace sums give
\(A_e\le36tA_0,\ \kappa\le36t\rho,\ J\le Y\).
The functions in SOA6--7 are increasing in \(x,J\), so
\[
 E|E(d\mid Y_{t,\rm all})|^2
 \le C_{\bar\kappa}\,tA_0(1+Y)^2e^{Y/(1-\bar\kappa^2)}
 \le C_{\bar\kappa}\frac{t\rho}{R}(1+Y)^2e^{Y/(1-\bar\kappa^2)}.
 \tag{SOA21}
\]
The fixed factor 36 is absorbed only in these constants. At \(\rho=0\) all active weights vanish, and the statement has its zero interpretation. Finite or countable observers obey the same bound if the displayed costs are finite.

Consequently bounded \(Y\) gives an \(O(R^{-1})\) ceiling for the complete nonlinear odd posterior throughout the stated spin-operator domain. More generally \(Y_R=o(\log R)\), together with one fixed \(\bar\kappa<1\), gives \(R^{-1+o(1)}\). These are genuine whole-posterior upper bounds, not just linear projection bounds. They cover only their displayed trace/dose regime; the SOC linear ceiling itself did not require this extra trace condition. They do not rule out nonlinear information at larger trace cost.

## 6. Credit, de-duplication and the remaining amplitude gap

DL owns the repeated-label first-root/Wick comparison and its original source identities. QAB already retains \(A_e\) by an all-degree factorial sum when \(J<1\). NCS and FQP already control complete physical quotients with a determinant and a different source factor. QNC already combines that mechanism with QNB, uses the degree-sensitive cap and the source factor \(s_*a\), and gives the complete natural-plane odd rate \(R^{-2+o(1)}\). BQ further organizes its inherited plane budget. Those are existing paid results; none of those spatial rates is claimed anew here.

PS already retains \(A_e\) for the complete even posterior under a spin-operator radius condition and trace cost. Its exact density determinant and the direct-channel denominator bridge are used here. The addition is the two-mark odd contraction SOA11--16, which retains \(A_e\) for arbitrary nonnegative original sources while allowing \(J\) to exceed one, followed by the actual full odd bound SOA7 and the properly restricted nonlinear extension of SOC in SOA21. No claim is made that \(s_*a=A_e\). Keeping the source-square marks distinguishes this from merely applying QNC's diffuse source envelope.

This theorem does not supply a uniform \(C t^2A\) even budget for every overlap-normalized observation, replace its spin-operator condition by an overlap-operator condition, pay an unbounded trace cost, or control raw paired-spin observations by their quotient. The Gaussian comparisons are coefficient majorants only; the allocation prior is never treated as a pair-Ising model, and no DSS inequality for a q-posterior is invoked. A positive native-information floor, a positive mean of the actual one-pin third response, and the original non-Gaussian amplitude remain unproved. In particular an upper bound tending to zero does not create the required positive response.

The author previously authored QNB/QAB and reviewed PAI/QPI/RLS and SOC. Those roles do not add an independent review to this manuscript or to its sources. NI supplied only a bounded existing-source scope answer after being asked not to provide a proof or repair; root supplied only the research direction and immutable source navigation. No new external-primary theorem, mathematical program, received helper, numerical or symbolic test, filesystem operation, ref change or Forum action was used. Only the new main and companion metadata orphan blobs are to be frozen after author self-reading.
