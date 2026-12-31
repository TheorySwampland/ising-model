# Occupation Laplace transforms and Dirichlet forms on a measurable factor

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: batch71_recovery and the coordinating investigator root. Root proposed passing from the actual occupation Laplace law to the positive-source resolvent and emphasized the projection range and the source-domain issue. This writer developed the measurable-potential extension, simultaneous pointwise analytic version, positive-cone argument and integration with NKO. The branch markov_fractional_sources contributed the constructive conditional-expectation and normal-contraction proofs and checked the analytic/source-energy argument. These are author/contributor roles, not independent reviews. The canonical links the [complete nonauthor review](review-occupation-laplace-dirichlet-factor.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

This note continues the actual natural-plane operator construction in NKO. It proves that the occupation law obtained under the same hypothetical defect collapse forces an abstract sub-Markov structure: after multiplication by the original strictly positive source, the inverse-covariance form is a Dirichlet form on a precisely identified measurable factor. A nontrivial null space is permitted throughout. A separate argument would be needed to identify that factor with the full geometric plane.

The main proof is self-contained. Positive unital orthogonal projections as conditional expectations, and sub-Markov resolvents as Dirichlet forms, are classical; their exact primary antecedents are recorded below. No priority claim is made for a general complete-monotonicity criterion. The particular connection paid here is from NKO's actual occupation law and original source, through genuine multiplication potentials, to the stated form. This is a separate manuscript: no additional conclusion is inserted into NKO's already frozen text.

## 1. Statement and its original-model input

Work first on the real Hilbert space \(\mathcal H=L^2(\mathbb R^2,dx)\), using the completed Lebesgue sigma-algebra. Let \(K\) be a bounded real self-adjoint operator, and let \(h\) be a real source, with
\[
 0\le K\le I,\qquad h\in\mathcal H,\qquad h>0\quad dx\text{-a.e.}
 \tag{ICM1}
\]
The order on \(K\) in ICM1 means nonnegative quadratic form, not yet preservation of pointwise positivity. Compactness and an integral kernel are not required for the abstract theorem.

For \(g\in C_b(\mathbb R^2)\), \(g\ge0\), let \(M_g\) denote multiplication by \(g\), and suppose that an actual finite positive random Radon measure \(\mu\) has the Laplace functional
\[
 \mathscr L(g):=\mathbb E e^{-\mu(g)}
 =1-\left\langle\sqrt g\,h,
       (I+\sqrt g K\sqrt g)^{-1}\sqrt g\,h\right\rangle .
 \tag{ICM2}
\]
Every test and potential in this note is deterministic. No finite collection of block Gram matrices is substituted for \(M_g\).

**Theorem.** ICM1–ICM2 imply the following. The identity extends to every bounded nonnegative Borel potential. There is a minimal \(s=K^{-1/2}h\perp\ker K\), with \(\|s\|^2\le1\), and
\[
 m(dx):=h(x)^2dx=\mathbb E\mu(dx),\qquad
 p_0:=\mathbb P(\mu=0)=1-\|s\|^2 .
 \tag{ICM3}
\]
For every finite \(t\ge0\), \(h_t=(I+tK)^{-1}h\) is strictly positive almost everywhere; a common version is positive simultaneously for all such \(t\). The operators \(R_t=K(I+tK)^{-1}\), \(t>0\), preserve pointwise positivity. The same positivity holds for \(R_g\) at each bounded nonnegative Borel potential, with \(0<h_g\le h\) almost everywhere; the notation is fixed in Section 3 and the extension is proved in Section 8.

Let \(U:L^2(m)\to\mathcal H\) be the unitary map \(Uf=hf\), and let \(\Pi\) be the orthogonal projection onto \(\mathcal H_0=(\ker K)^\perp\). There is a relatively complete sub-sigma-algebra \(\Sigma_0\) of the original completed sigma-algebra such that
\[
 P:=U^{-1}\Pi U=\mathbb E_m[\cdot\mid\Sigma_0],\qquad
 \mathcal F:=\operatorname{ran}P=L^2(\mathbb R^2,\Sigma_0,m).
 \tag{ICM4}
\]
Normalizing the finite nonzero measure \(m\) to a probability does not change this conditional expectation. On \(\mathcal F\), the form
\[
 \mathcal E(f,k)
   =\left\langle K^{-1/2}(hf),K^{-1/2}(hk)\right\rangle,\qquad
 \mathcal D(\mathcal E)
   =\{f\in\mathcal F:hf\in\operatorname{Ran}K^{1/2}\}
 \tag{ICM5}
\]
is densely defined, closed, and satisfies every real normal contraction. In particular it is a Dirichlet form, with \(\mathcal E(f,f)\ge\|f\|_{L^2(m)}^2\), \(1\in\mathcal D(\mathcal E)\), and \(\mathcal E(1,1)=1-p_0\). Its resolvent is \(U^{-1}R_tU\) restricted to \(\mathcal F\). The original positive source is positive in the energy dual in the precise sense of Section 7; no \(K^{-1}h\in L^2\) assumption is needed.

For the original Ising application, NKO constructs, on a selected subsequence of the prescribed SQ radii, an even off-origin limiting covariance \(\kappa\), its true plane restriction \(\kappa_P\), and positive constants \(\theta,v\). With \(a(x)=e^{-|x|^2/2}\) and \(b=\kappa*w\), its actual limiting operators and source are
\[
 K(x,y)=\frac{\sqrt{a(x)a(y)}}{\theta}\kappa_P(x-y),\qquad
 h(x)=\frac{\sqrt{a(x)}\,b(0,x)}{\sqrt{\theta v}},\qquad
 a(x)\le b(0,x)\le1 .
 \tag{ICM6}
\]
NKO proves operator-norm convergence of the common-space plane covariance, strong convergence of this original source, and \(\|K\|=1\). Only after adding \(\delta_R\to0\) on the same selected subsequence does NKO identify the actual complete marked-component occupation law with ICM2. Thus the Dirichlet conclusion here is conditional on that original-law defect-collapse branch. It does not require a Gaussian spin-field limit; it also does not prove that the branch exists.

All scale definitions retain NKO's original Gaussian normalization. Its uniform packet is on the prescribed SQ radii, and the extraction can be made from any sequence of those radii. This note neither fills the gaps between SQ radii nor obtains a full all-real-mesh limit or uniqueness of \(\kappa\).

## 2. Finite energy, the zero atom, and actual Borel potentials

For a constant potential, spectral calculus gives
\[
 \mathscr L(t)=1-t\langle h,(I+tK)^{-1}h\rangle
 =1-\int_{[0,1]}\frac{t}{1+t\lambda}\,\eta_h(d\lambda),
 \qquad t\ge0,
 \tag{ICM7}
\]
where \(\eta_h\) is the spectral measure of \(K\) at \(h\). Since \(\mathscr L(t)\ge0\), monotone convergence as \(t\to\infty\) shows that \(\eta_h(\{0\})=0\) and \(\int\lambda^{-1}\eta_h(d\lambda)\le1\). The spectral characterization of \(\operatorname{Ran}K^{1/2}\) therefore gives the minimal \(s=K^{-1/2}h\in\mathcal H_0\), with that integral equal to \(\|s\|^2\). The limit of \(\mathbb E e^{-t\mu(1)}\) is \(\mathbb P(\mu(1)=0)\), proving the zero-atom assertion in ICM3. A finite positive measure has zero total mass exactly when it is zero. This argument also shows that the finite-energy premise already supplied by NKO is implied by the actual Laplace law itself.

For \(0\le f\in C_b\), the one-sided derivative of ICM2 at the zero potential is \(-\int f h^2dx\). On the probability side, \((1-e^{-s\mu(f)})/s\) increases to \(\mu(f)\) as \(s\downarrow0\). Monotone convergence therefore gives \(\mathbb E\mu(f)=\int f h^2dx\), including \(f=1\). The mean measure is finite and is identified on all Borel sets by its continuous tests. Thus \(m=h^2dx=\mathbb E\mu\); it is a finite nonzero Radon measure equivalent to Lebesgue measure.

Here is the needed extension of ICM2. Fix a Borel \(g\) with \(0\le g\le M<\infty\). Regularity of the finite measure \(m\), approximation of indicators by continuous cutoffs, simple-function approximation and truncation give \(g_n\in C_b\), \(0\le g_n\le M\), with \(\int|g_n-g|\,dm\le2^{-n}\). The summability implies \(g_n\to g\), \(m\)-a.e., hence also \(dx\)-a.e. Bounded dominated convergence yields strong multiplication convergence for \(g_n\) and \(\sqrt{g_n}\) on \(\mathcal H\).

Put \(B_n=\sqrt{g_n}K\sqrt{g_n}\) and \(B=\sqrt gK\sqrt g\). Then \(B_n\to B\) strongly and all these operators are nonnegative. The identity
\[
 (I+B_n)^{-1}-(I+B)^{-1}
 =(I+B_n)^{-1}(B-B_n)(I+B)^{-1}
 \tag{ICM8}
\]
and \(\|(I+B_n)^{-1}\|\le1\) give strong convergence of the inverses. Since \(\sqrt{g_n}h\to\sqrt g h\) strongly, the scalar expression in ICM2 converges. On the actual-measure side,
\[
 \mathbb E\left|e^{-\mu(g_n)}-e^{-\mu(g)}\right|
 \le\mathbb E\mu(|g_n-g|)
 =\int|g_n-g|\,dm\longrightarrow0.
 \tag{ICM9}
\]
This proves ICM2 for every bounded nonnegative Borel potential. It uses strong multiplier convergence, not a global supremum-norm assertion and not compactness of \(K\).

For a fixed Lebesgue-null Borel set \(N\), \(\mathbb E\mu(N)=0\), so \(\mu(N)=0\) almost surely. Functions measurable for the completed sigma-algebra can consequently be used by choosing bounded Borel representatives. Equalities between such representatives hold for each fixed test, or simultaneously for a specified countable family. There is no claim about an uncountable family of random null sets.

## 3. Tilted intensities and mixed derivatives

For a bounded nonnegative Borel \(g\), define
\[
 h_g=(I+KM_g)^{-1}h,\qquad
 R_g=(I+KM_g)^{-1}K
     =K^{1/2}(I+K^{1/2}M_gK^{1/2})^{-1}K^{1/2}.
 \tag{ICM10}
\]
The last expression is self-adjoint and nonnegative as a Hilbert-space operator. The inverse in the first expression exists by the bounded push-through identity. This is still not a pointwise-positivity assertion.

The expression for \(\mathscr L\) can equivalently be written \(1-\langle h,M_g(I+KM_g)^{-1}h\rangle\). Differentiation in bounded multiplier directions is legitimate in its operator-norm analytic neighborhood. Indeed
\[
 D_f\!\left[M_g(I+KM_g)^{-1}\right]
 =(I+M_gK)^{-1}M_f(I+KM_g)^{-1},\qquad
 D_f h_g=-R_gM_fh_g .
 \tag{ICM11}
\]
It follows, for real bounded Borel directions \(f,b\), that
\[
 D_f\mathscr L(g)=-\int f h_g^2dx,\qquad
 D_bD_f\mathscr L(g)=2\langle f h_g,R_g(bh_g)\rangle.
 \tag{ICM12}
\]
The algebraic derivatives may be viewed through the rational expression above when a signed perturbation is used.

Write \(M=\mu(1)\), \(h_t=(I+tK)^{-1}h\), and \(R_t=K(I+tK)^{-1}\) for constant potentials. Actual differentiation of ICM2, now valid on bounded Borel tests, gives
\[
 \mathbb E[\mu(dx)e^{-tM}]=h_t(x)^2dx\quad(t\ge0),\qquad
 2\langle f h_t,R_t(bh_t)\rangle
   =\mathbb E[\mu(f)\mu(b)e^{-tM}]\ge0
 \tag{ICM13}
\]
for \(t>0\) and bounded Borel \(f,b\ge0\). The first identity uses the finite first moment from Section 2. For the second, small two-sided perturbations of the constant \(t\) leave the potential at least \(t/2\), and \(M^2e^{-(t/2)M}\) is bounded. Thus it requires no unproved second prelimit moment or exchange of a scale limit with differentiation.

The tilted mean measures decrease when \(t\) increases. In particular
\[
 h_t^2\le h_s^2\quad dx\text{-a.e. whenever }t\ge s\ge0.
 \tag{ICM14}
\]
The second part of ICM13 is needed for arbitrary two nonnegative directions. Nonnegativity of the second derivative in only the same direction would give no pointwise-positivity information, since Hilbert-space nonnegativity is already known.

## 4. A common almost-everywhere analytic version is strictly positive

An \(L^2\)-analytic curve alone should not be replaced without proof by pointwise analytic trajectories. We construct the required version explicitly.

For \(j=0,1,2,\ldots\), set \(c_j=j/2\). The complexification of the Hilbert-space resolvent has the Taylor expansion
\[
 h_{c_j+z}=\sum_{n=0}^{\infty}(-z)^nR_{c_j}^{\,n}h_{c_j},
 \qquad |z|<1,\qquad
 \sum_{n=0}^{\infty}(3/4)^n
       \|R_{c_j}^{\,n}h_{c_j}\|_2\le4\|h\|_2.
 \tag{ICM15}
\]
Here \(\|R_{c_j}\|\le1\) and \(\|h_{c_j}\|_2\le\|h\|_2\). The identity follows from \(I+(c_j+z)K=(I+c_jK)(I+zR_{c_j})\).

Choose measurable representatives of this countable collection of Taylor coefficients. Minkowski's inequality for finite partial sums and Fatou's lemma show that
\(\sum_n(3/4)^n|R_{c_j}^{\,n}h_{c_j}(x)|<\infty\) outside a null set, for every \(j\) simultaneously. Each series therefore defines a pointwise complex-analytic function on the disk of radius \(3/4\) about \(c_j\). On compact subdisks its convergence is absolute and uniform.

At each nonnegative rational time lying in such a disk, the weighted absolute sum is an \(L^2\) dominator for the partial sums. Dominated convergence therefore identifies their pointwise sum almost everywhere with the Hilbert-space sum \(h_t\). There are only countably many such rational times and disks. Removing their combined null set, the pointwise series agree on the rational real times in every overlap. The overlap of two disks is connected and, whenever nonempty, contains a nonempty interval of positive real times. The analytic identity theorem therefore patches the series consistently. Their connected union contains all of \([0,\infty)\). The series at the first center agrees with the given \(h\) at zero.

Remove also the countable union of the exceptional sets in ICM14 for rational pairs \(t\ge s\ge0\), and the null set where \(h\le0\). On the remaining common full-measure set, continuity of the patched analytic version extends the square-monotonicity from rational pairs to every pair of nonnegative real times. If this version vanished at some finite \(t_0\), its square would vanish at every \(t\ge t_0\). The analytic identity theorem on the connected chain of disks would then force its value at zero to vanish. This contradicts \(h(x)>0\).

The real coefficients give real values on the real axis. Starting at the positive value \(h(x)\), the analytic curve cannot change sign without vanishing. Thus the same version satisfies
\[
 0<h_t(x)\le h(x)\quad\text{for every finite }t\ge0
 \quad\text{outside one }dx\text{-null set}.
 \tag{ICM16}
\]
This conclusion does not assert a positive lower bound uniform as \(t\to\infty\).

Fix now \(t>0\). For any \(u\in L^2(dx)\), \(u\ge0\), choose Borel versions and set \(f_n=\min\{n,u/h_t\}\). Then \(f_n\) is bounded and nonnegative, and
\[
 f_nh_t=\min\{nh_t,u\}\longrightarrow u
 \quad\text{strongly in }L^2(dx).
 \tag{ICM17}
\]
Apply this approximation separately to the two nonnegative arguments in ICM13. Boundedness of \(R_t\) gives \(\langle u,R_tv\rangle\ge0\) for every \(u,v\in L^2_+\). The self-duality of the positive cone proves that \(R_t\) preserves pointwise positivity. The same is true of \(K\), if needed, by letting \(t\downarrow0\) in operator norm. The density argument is performed after the actual Borel extension; it does not presume that a few continuous block tests were already sufficient.

## 5. The source transform and its measurable factor

Set \(\widehat R_t=U^{-1}R_tU\) on \(L^2(m)\), where \(Uf=hf\). Strict positivity of \(h\) makes \(U\) onto: \(U^{-1}v=v/h\), with exactly the required \(L^2\) norm. Positivity of \(U\), \(U^{-1}\), and \(R_t\) gives positivity of \(\widehat R_t\). Moreover
\[
 tR_th=h-h_t,\qquad
 0\le t\widehat R_t1=1-h_t/h\le1 .
 \tag{ICM18}
\]
Thus \(t\widehat R_t\) is sub-Markov: positivity and the bound on \(1\) imply that it sends every \(0\le f\le1\) to the same interval. Its Hilbert-space norm is at most one.

Spectral calculus gives
\[
 tR_t=\frac{tK}{I+tK}\longrightarrow\Pi
 \quad\text{strongly as }t\to\infty,\qquad
 t\widehat R_t\longrightarrow P:=U^{-1}\Pi U .
 \tag{ICM19}
\]
The positive cone is \(L^2\)-closed, so \(P\) is positive. It is an orthogonal projection. Since \(h\in\mathcal H_0\), \(P1=1\). The limit in ICM19 need not be the identity on ambient \(L^2(m)\).

For completeness, the conditional-expectation identification is proved here. If \(f=Pf\) is real, then \(|f|\le P|f|\). Self-adjointness and \(P1=1\) give \(\int Pv\,dm=\int v\,dm\) for all \(v\in L^2(m)\), since \(m\) is finite. The nonnegative difference \(P|f|-|f|\) consequently has zero integral. Hence \(|f|\) is also fixed by \(P\). The range is a closed vector lattice containing \(1\); it is stable under positive parts, minima, maxima and bounded truncations.

Define \(\Sigma_0=\{A:P1_A=1_A\}\), with the equality in \(L^2(m)\). It contains all original null sets and is stable under complements, finite unions and intersections. Countable unions follow by \(L^2\) convergence of the indicators of the finite unions. Thus it is a relatively complete sub-sigma-algebra. For a measurable representative of \(f=Pf\) and a real \(c\), the fixed functions \(\min\{1,n(f-c)^+\}\) tend in \(L^2\) to \(1_{\{f>c\}}\). All level sets are therefore in \(\Sigma_0\), and \(f\) is \(\Sigma_0\)-measurable. Conversely all \(\Sigma_0\)-simple functions are fixed, and closure gives
\[
 \operatorname{ran}P=L^2(\Sigma_0,m),\qquad
 \int_A Pf\,dm=\langle P1_A,f\rangle=\int_A f\,dm
 \quad(A\in\Sigma_0).
 \tag{ICM20}
\]
These are exactly the range and defining integral identities of \(\mathbb E_m[\cdot\mid\Sigma_0]\), proving ICM4.

This plane \(L^2(m)\) is separable. Choosing a countable dense family of bounded elements in \(\operatorname{ran}P\), and taking the sigma-algebra generated by their measurable versions, shows that \(\Sigma_0\) is countably generated modulo null sets. Indeed its \(L^2\) space contains that dense family and equals the range; indicators then identify the two sigma-algebras modulo null sets. No assertion is made that the completed sigma-algebra is literally countably generated, that its factor map is injective, or that it preserves Euclidean neighborhoods.

For bounded original \(b\) and \(f\in\mathcal F\), the conditional-expectation identity also gives
\[
 P(bf)=(Pb)f,\qquad PM_b|_{\mathcal F}=M_{Pb}.
 \tag{ICM21}
\]
It is first verified for \(\Sigma_0\)-simple bounded \(f\), then extended in \(L^2\) by boundedness of \(b\) and \(Pb\). In particular, actual multiplication potentials compress to actual nonnegative multiplication potentials on this factor. This is an identified conditional-expectation compression, not an arbitrary block Gram construction.

## 6. The original closed form has every normal contraction on its range

On \(\mathcal H_0\) put
\(\mathfrak a(v,w)=\langle K^{-1/2}v,K^{-1/2}w\rangle\), with domain \(\operatorname{Ran}K^{1/2}\). Spectral calculus proves that this is a densely defined closed form, bounded below by the \(L^2\) norm squared. Its operator is \(K^{-1}\) on \(\mathcal H_0\), not an inverse on \(\ker K\). Transport by \(U\) gives the closed form in ICM5 on \(\mathcal F\) and its self-adjoint operator \(\mathcal A\ge I\). In particular
\[
 \widehat R_t|_{\mathcal F}=(\mathcal A+tI)^{-1},\qquad
 \mathcal D(\mathcal E)=\mathcal D(\mathcal A^{1/2}),\qquad
 \mathcal E(1,1)=\|s\|^2 .
 \tag{ICM22}
\]
The ambient extension of this resolvent is zero on \(\mathcal F^\perp\). It has the resolvent identity; on \(\mathcal F\), the normalization \(t\widehat R_t\to I_{\mathcal F}\) is strong. No arbitrary family of positive contractions is being identified as a resolvent.

The normal-contraction property can be proved directly without a kernel or a process. Fix \(t>0\) and set \(S=t\widehat R_t|_{\mathcal F}\). Take a finite \(\Sigma_0\)-partition \(A_1,\ldots,A_N\) of the whole space and a simple real \(f=\sum_i f_i1_{A_i}\). Define
\[
 p_{ij}=\langle1_{A_i},S1_{A_j}\rangle_m
        =p_{ji}\ge0,\qquad
 k_i=m(A_i)-\sum_jp_{ij}
    =\langle1_{A_i},1-S1\rangle_m\ge0 .
 \tag{ICM23}
\]
No division by \(m(A_i)\) occurs, so zero-measure cells cause no exception. A direct expansion gives
\[
 \langle f,(I-S)f\rangle_m
 =\frac12\sum_{i,j}p_{ij}(f_i-f_j)^2+\sum_i k_i f_i^2 .
 \tag{ICM24}
\]
If \(C:\mathbb R\to\mathbb R\) is a normal contraction, meaning \(C(0)=0\) and \(|C(x)-C(y)|\le|x-y|\), each term on the right decreases under \(f_i\mapsto C(f_i)\). Approximate any \(f\in\mathcal F\) by finite \(\Sigma_0\)-simple functions. The Lipschitz property gives convergence of their contractions in \(L^2\); boundedness of \(I-S\) passes the inequality to all of \(\mathcal F\).

For the spectral measure \(\rho_f\) of \(\mathcal A\), the resulting quadratic forms satisfy
\[
 t\langle f,(I-t\widehat R_t)f\rangle_m
   =\int_{[1,\infty)}\frac{t\lambda}{t+\lambda}\,\rho_f(d\lambda)
   \ \uparrow\ \mathcal E(f,f)\quad(t\to\infty),
 \tag{ICM25}
\]
where the last value is allowed to be infinite for \(f\notin\mathcal D(\mathcal E)\). Applying the contraction inequality before this monotone limit proves
\[
 f\in\mathcal D(\mathcal E)
 \ \Longrightarrow\ C(f)\in\mathcal D(\mathcal E),\qquad
 \mathcal E(C(f),C(f))\le\mathcal E(f,f).
 \tag{ICM26}
\]
This proves the claimed Dirichlet form on the stated factor. The terms \(k_i\) retain possible killing; no conservativity is inferred.

If a semigroup is desired, the spectral Euler formula
\[
 e^{-r\mathcal A}
 =\operatorname*{s-lim}_{n\to\infty}
       \left[(n/r)\widehat R_{n/r}|_{\mathcal F}\right]^n,
 \qquad r>0,
 \tag{ICM27}
\]
shows directly that it is self-adjoint and sub-Markov, since the order interval \(0\le f\le1\) is \(L^2(m)\)-closed. It is strongly continuous on \(\mathcal F\). No topology, regularity, quasi-regularity or sample-path realization is part of this conclusion.

## 7. The positive source in the energy dual

The source condition has an exact meaning even when the unbounded operator \(K^{-1}\) cannot be applied to \(h\). Let \(\varphi=K^{1/2}r\ge0\) belong to \(\mathcal D(\mathfrak a)\), choosing the minimal \(r\in\mathcal H_0\), and write \(h=K^{1/2}s\) with the already constructed minimal \(s\in\mathcal H_0\). Then
\[
 \langle t h_t,\varphi\rangle
 =\langle s,tK(I+tK)^{-1}r\rangle
 \longrightarrow\langle s,r\rangle
 =\mathfrak a(h,\varphi)\ge0 .
 \tag{ICM28}
\]
The limit uses the projection \(\Pi\) in ICM19 and the explicit memberships \(s,r\in\mathcal H_0\). Each term before the limit is nonnegative by ICM16 and \(\varphi\ge0\).

Consequently \(\ell(\varphi)=\mathfrak a(h,\varphi)\) is a positive continuous functional on the nonnegative finite-energy cone, with
\(|\ell(\varphi)|\le\sqrt{1-p_0}\,\mathfrak a(\varphi,\varphi)^{1/2}\).
Equivalently \(\mathcal E(1,f)\ge0\) for all nonnegative \(f\in\mathcal D(\mathcal E)\). This is the infinite-dimensional source-positivity statement paid by the actual Laplace law. It does not assert that \(K^{-1}h\) is an \(L^2\) function or that this functional already has a specified Euclidean Radon-measure representation; the latter would require an appropriate test core and regularity.

## 8. Original potentials and the occupation law on the factor

For completeness, positivity also extends to each fixed nonconstant potential. Given \(0\le g\le T<\infty\), the bound \(\|R_T M_{T-g}\|\le T/(1+T)<1\) and the identity \(I+KM_g=(I+TK)(I-R_TM_{T-g})\) give
\[
 R_g=\sum_{n\ge0}(R_TM_{T-g})^nR_T,\qquad
 h_g=\sum_{n\ge0}(R_TM_{T-g})^nh_T .
 \tag{ICM29}
\]
The series converge in operator norm and in \(L^2\), respectively. Each summand preserves or has pointwise positivity; hence \(R_g\) preserves positivity and \(h_g\ge h_T>0\) almost everywhere. The identity \(h-h_g=R_gM_gh\) also gives \(h_g\le h\). This is for each fixed bounded Borel \(g\), without claiming one pointwise version for an uncountable class of spatial potentials. For \(T=0\) the formulas reduce to \(R_0=K\) and \(h_0=h\).

For bounded \(g\ge0\), the inverse of the form \(\mathfrak a(v,v)+\int g|v|^2dx\) on \(\mathcal H_0\), extended by zero on its complement, is \(R_g\) from ICM10. Under \(U\), ICM21 identifies the same perturbation with \(\mathcal E(f,f)+\int(Pg)|f|^2dm\) on \(\mathcal F\). Consequently the actual transformed covariance update is
\[
 U^{-1}R_gU=(\mathcal A+M_{Pg})^{-1}P
 \quad\text{on ambient }L^2(m).
 \tag{ICM30}
\]
The inverse on the right is formed on \(\mathcal F\). All bounded nonnegative \(\Sigma_0\)-potentials occur by taking \(g\) itself \(\Sigma_0\)-measurable.

Completing the same closed quadratic form gives the source formula
\[
 \begin{split}
 \mathscr L(g)
 &=1-\inf_{f\in\mathcal D(\mathcal E)}
       \left\{\mathcal E(f,f)+\int g|1-f|^2\,dm\right\}\\
 &=1-\inf_{f\in\mathcal D(\mathcal E)}
       \left\{\mathcal E(f,f)+\int (Pg)|1-f|^2\,dm\right\}
 =\mathscr L(Pg).
 \end{split}
 \tag{ICM31}
\]
To verify the first equality without an operator-domain assumption on \(h\), the unique minimizer in the original variable is \(v=R_gM_gh\). Subtracting the completed square leaves the minimum
\(\langle h,M_gh\rangle-\langle M_gh,R_gM_gh\rangle\), which is the subtracted term in ICM2. In factor variables the minimizer is \(f=(\mathcal A+M_{Pg})^{-1}Pg\). The second equality follows because \(|1-f|^2\) is \(\Sigma_0\)-measurable and integrable. This is NKO's already established variational pairing with its newly identified factor, not a different source observable.

There is also a precise law-level meaning. Fix a bounded real Borel \(g\), choose a bounded representative of \(Pg\), and set \(d=g-Pg\), so \(Pd=0\). For \(t>0\) and small real \(z\), \(t+zd\ge t/2\), and ICM31 gives \(\mathscr L(t+zd)=\mathscr L(t)\). Its second derivative is therefore
\[
 \mathbb E[\mu(d)^2e^{-t\mu(1)}]=0,\qquad
 \mu(g)=\mu(Pg)\quad\text{almost surely}.
 \tag{ICM32}
\]
The differentiation is justified by the same bounded tilted-moment argument as in Section 3. The conclusion holds for each fixed \(g\), and simultaneously for any specified countable family. It does not turn an arbitrary measurable factor into a Euclidean support statement.

## 9. What the theorem does and does not identify

A proper factor is allowed by the abstract hypotheses. For an explicit comparison on the same plane, choose a strictly positive \(e\in L^2(dx)\) with \(\|e\|_2=1\), set \(K=e\otimes e\), and let \(h=\sqrt{\beta}\,e\), where \(0<\beta\le1\). If \(A_g=\int g e^2dx\), then
\[
 \mathscr L(g)=1-\beta+\frac{\beta}{1+A_g}.
 \tag{ICM33}
\]
This is the actual Laplace law of the zero measure with probability \(1-\beta\), and, with probability \(\beta\), of \(T e^2dx\) where \(T\) is an exponential random variable of mean one. All hypotheses hold, \(K\) is compact and has norm one, and \(h\) is strictly positive. The factor consists of constants; \(P\) is expectation with respect to \(e^2dx\). This is an abstract comparison, not the prescribed critical Ising covariance or a claimed Ising counterexample.

If a separate original-model theorem establishes \(\ker K=\{0\}\), then \(\Pi=I\), \(P=I\), and ICM5 is a Dirichlet form on the entire weighted plane \(L^2(h^2dx)\). The present argument would apply immediately. No unreviewed spectral-faithfulness exploration is used to make that replacement here.

Even a faithful representation and a Dirichlet form do not identify a local Laplacian, strong locality, continuous paths, or a Gaussian-field boundary Markov property. The proved contraction inequalities permit jump interactions. CMG Section 7 already supplies explicit fractional Green/Feynman–Kac comparison models with joint occupation Laplace transforms, nonlocal jump forms, and compatible two-point OS reflection positivity. That comparison is retained as a limit on inference; it is not identified with this Ising kernel. The conditional-expectation argument also supplies no Euclidean regularity or quasi-regularity by itself.

There is a separate order-of-limits boundary concerning optimal microscopic plane prediction. Write \(H_R(t)\) for NKO's finite-scale constant-potential profile on its selected common-space subsequence, and \(H_R(\infty)=\inf_{t>0}H_R(t)\). The covariance/source convergence pays \(H_R(t)\to\mathscr L(t)\) for each fixed \(t\), so only
\[
 \limsup_R H_R(\infty)\le\mathscr L(t)\quad(t>0),\qquad
 \limsup_R H_R(\infty)\le p_0
 \tag{ICM34}
\]
follows by this argument. Equivalently the inverse-square-root source energy is lower semicontinuous in this limit. Equality, convergence of the full microscopic optimum, or interchange of scale with \(t\to\infty\) is not paid by operator-norm covariance convergence and strong source convergence alone. The number \(p_0\) here is the zero atom of the already taken continuum occupation law, not an asserted prelimit hard-plane limit. This theorem adds neither a hard-strength interchange nor a native-boundary lower bound.

For the original research target, the new conclusion is therefore a necessary continuum sub-Markov/Dirichlet structure on every selected NKO kernel branch on which the original fixed-profile defect collapses. It pays that structure with the original positive source and true multiplication potentials. It does not establish a positive Binder/non-Gaussian floor, full all-real-mesh convergence, the fixed pure-power normalization, full Schwartz moments, uniqueness of the spin-field law, or complete conformal covariance.

## 10. Sources, actual read scope and authorship ledger

The repository is TheorySwampland/ising-model. P332 denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. The following are actual complete immutable bodies already fetched and hash-verified by this writer. A proposed or later canonical path is not substituted for an actual identity.

| Source | Actual blob | UTF-8 B / literal LF | SHA-256 |
|---|---|---:|---|
| NKO author raw; proposed P332 work/natural-plane-continuum-operator-compactness.md | 289a30a9b01987abd15db3f4216cf16065d5cbc7 | 34687 / 373 | bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac |
| NPM canonical; P332 work/natural-plane-occupation-measures.md | 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4 | 31057 / 275 | 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 |
| OP; P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 / 313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| CMG author raw; P332 work/positive-potential-resolvents-and-markov-boundary.md | 76ae94e5d2cc2ef6c5aee4f8f9e5e2adbaee161e | 27153 / 270 | a9e5349a8e8ac791363796b05c7011a8ed444f8ae0648c7eb2430fb13b7cbed8 |

NKO's 373-line body was authored and completely read by this writer, frozen at 2026-10-08 19:35:55 UTC, saved by its separately authorized one-object act at 19:40:01, and actually fetched in full with exact-byte/hash equality at 19:40:08. Its NKO11–NKO25 operator, source, actual-law and closed-form statements are the direct original-model inputs here; their displayed formulas and Sections 6–7 were also reread for this new manuscript. This author does not convert those author-side checks into an independent review. NKO's separate nonauthor review and any later canonical binding are distinct records controlled by the coordinator; no future result is inserted into its frozen raw.

NPM's complete 275-line body was read in this writer's earlier binding task and again in the NKO operator task. The former was an exact binding, explicitly not a second mathematical review. OP's exact retained semantic scope is lines 1–110 and 228–281, with lines 1–95 freshly reread in the NKO task; OP5–OP6 are the original noncommuting linear-observation antecedent. Their complete reviews are not represented as newly reread for this manuscript. CMG's full author body and Section 7's fractional comparison are retained author knowledge; its finite matrix criterion is motivation, not a premise of this infinite-dimensional proof. Its mixed-field and block-compression diagnostics are not reinterpreted as a zero-field NPM failure.

NKO's own source ledger identifies the original SQ packet, actual coordinate/diagonal reflection gradient, and older occupation/linear-observation inputs. This note relies on that explicitly stated NKO theorem and does not manufacture a new complete primary reading of those ancestors. It also does not use the later, unreviewed exploration of arbitrary tangent spectral densities or plane faithfulness as an input.

For the classical projection step, the primary reference is T. Eisner, B. Farkas, M. Haase and R. Nagel, *Operator Theoretic Aspects of Ergodic Theory*, GTM 272 (2015), [author PDF](https://www.math.uni-leipzig.de/~eisner/book-EFHN.pdf), Section 13.3, Proposition 13.19, Theorem 13.20 and Remark 13.21. The contributor and this writer each actually read the complete selected extracted range 15907–16145, printed pages 241–244, including the range/sub-sigma-algebra proof and conditional-expectation identification. Neither claims a full-book or full-appendix audit. ICM20 is the direct finite-measure \(L^2\) adaptation supplied here.

For the Dirichlet step, the primary reference is Z.-Q. Chen and M. Fukushima, *Symmetric Markov Processes, Time Change, and Boundary Theory*, [official publisher Chapter 1 sample](https://assets.press.princeton.edu/chapters/s9628.pdf), Theorem 1.1.3 and Lemma 1.1.6. The contributor and this writer each read the complete selected extracted range 0–373 / printed pages 1–8, including the topology-free setup, strong resolvent normalization, all clauses and the local proof of Theorem 1.1.3, the statement of Theorem 1.1.5, and the full proof of Lemma 1.1.6. The contributor additionally read 374–474. No full later proof of Theorem 1.1.5 or Appendix A.4 is claimed. ICM23–ICM26 give the needed direction directly on this finite factor, retaining the killing term.

The primary readings just described were completed by the contributor at 2026-10-08 19:44:48 UTC and by this writer by 19:52:06 UTC. The contributor also checked ICM15–ICM17 and ICM28 as author-side mathematics, including the common null set, both mixed directions, and the use of minimal inverse-square-root representatives. The projections and Dirichlet equivalences themselves are classical. No claim of exhaustive priority search is made for the single-source occupation implication.

There was no new simulation, finite-spin enumeration, numerical operator test or executed mathematical program in this note. The proof and the rank-one comparison are analytic. Metadata calculations certify text identity only. All other units remained read-only, and this manuscript has not been used to modify a frozen predecessor.

Author freeze: 2026-10-08 20:02:29 UTC. The complete ICM manuscript is frozen in memory only. Proposed path: P332 work/occupation-laplace-dirichlet-factor.md; proposed separate review path: P332 work/review-occupation-laplace-dirichlet-factor.md. No ICM immutable object, repository path, tree, commit, ref or Forum publication is claimed at this freeze. Preservation and publication require separately recorded actual acts. This manuscript has received author/contributor checking only; a complete nonauthor review remains required. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 3090afa8ba2f47a8a63de578e5bce2103ac4bec3 and fully read back at 2026-10-08 20:04:06 UTC. Its separately actual complete raw-review prefix is 615fee34b0a1daaf73a3e23248c9964ce323f470, 42601 B /227 literal LF, SHA-256 047cfe44f2787e6b4a6c4c10ba733cfbfb219d4090195452065f61bb68b5ce9e, read back at 2026-10-08 20:32:33 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
