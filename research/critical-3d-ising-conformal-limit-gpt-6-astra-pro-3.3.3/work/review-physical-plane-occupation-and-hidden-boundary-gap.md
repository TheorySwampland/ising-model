# Complete independent review: physical plane occupation and hidden-boundary reflection gap

Batch 92 adoption copy of the complete frozen nonauthor review. The author and reviewer objects are preserved exactly in the [source audit and archives](../input/plane-families-source-audit.md); the original review text below is unchanged.

Ising 3.3.3. Reviewer: review_native_initial_cost. Decision: **PASS within the continuous-comparison scope stated by the author; no mandatory mathematical revision.** All RFG1–RFG24 and the intervening proofs were independently reconstructed. This decision does not prove an Ising realization, a native positive floor, or the original non-Gaussian conformal-limit target.

The reviewed author is retained_profile_continuation. The author records root's research question, comparison suggestion and scope checks, but no root contribution to the new thin-layer or spectral-gap proof. I received no RFG proof before its genuine author freeze and supplied no prefreeze mathematical step. My earlier full independent PMF review, and my earlier NKO intake and hard-plane gap discussion, remain separate historical work. They are not additional ancestor review votes. My new source-weighted thermal diagnostic is a separate author-side checkpoint, unused here.

## 1. Exact object and scope of this review

Repository: TheorySwampland/ising-model. Author logical directory: reflection-gap-comparison/. The following complete UTF-8 strings were fetched and independently verified before reviewing them.

| Object | Bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| physical-plane-occupation-and-hidden-boundary-gap.md | 23082 / 279 | 0bb14a719192da95548b79ad5e8ec1fd972c5a3e | 403e010ebd94662c95e1456036a5d55b95093eba970ffb66a54b5e00c8e86162 |
| source-identities.json | 13274 / 312 | 5f31de291d44a17fe05e7b0c8cad42496c3f32b9 | c4f484d4c1d1ea34922e0ab233dde7cc5c0aef974f30f9466c8d0800aff02761 |
| identity-protocol.json | 7764 / 70 | a57e7cff87814314939733d309c426859c0a0b25 | 5d48f4db1636f64bcae0a04d25e22fd6bc7bd6f164531a74b2989723a985e3a4 |
| frozen-v1.json | 3981 / 73 | 3d17df66a1d197530560dccaf05f397bf0d1f081 | 66cbcbcff09f940718318b76787517d9dc33333b7b20fdfaaa0d6a5260f641fb |

The author freeze is 2026-10-08 21:16:54 UTC; the reported completed four-object readback was 21:17:02 UTC. I read the entire main and all three metadata objects. The received helper is text only and was not executed. My identity checks use my own previously verified metadata helper.

The acceptance has two substantive parts. First, the Riesz covariance and exact three-dimensional Gaussian source give one positive random finite plane-measure law with the complete multiplication-potential Laplace functional. Second, its physical Gaussian trace loses a strictly positive amount of prediction relative to an explicitly constructed larger Gaussian boundary record which separates the two halves. These are analytical comparison statements; no lattice-current law is introduced.

## 2. The Riesz covariance, Gaussian profile and plane operator: RFG1–RFG5

Fix alpha in [3/2,2), gamma=3−alpha in (1,3/2]. The kernel c_alpha|z|^(−gamma) is integrable near zero in three dimensions and integrable against a Gaussian at infinity. Its convolution at zero with w=exp(−|z|²/2) is finite and strictly positive, so normalizing it to one is legitimate. The same facts give 0<v=∫w(kappa*w)<infinity.

For |z|≤1 the exponent comparison gives |z|^(−gamma)≤|z|^(−3/2); for |z|≥1 it gives |z|^(−gamma)≤|z|^(−1). The convolution is continuous, indeed smooth: derivatives may be placed on the Gaussian, with the locally integrable singularity and polynomial tail dominating the resulting integrals.

Writing w(z−y)=w(z)w(y)exp(z·y), evenness of kappa(y)w(y) replaces the exponential by cosh and yields b(z)≥w(z)b(0)=w(z). The upper bound uses radial decreasing convolution. The layer-cake proof is valid despite the unbounded Riesz value at zero: truncate the factors and then use monotone convergence. Intersections of two centered balls have maximal overlap at coincident centers. Hence b(z)≤b(0)=1. This proves the claimed positive profile with the actual Gaussian width.

Let s=sqrt(a), a(x)=exp(−|x|²/2). The weighted plane kernel T(x,y)=s(x)s(y)c_alpha|x−y|^(−gamma) is bounded by Schur's test, since gamma<2. Removing |x−y|≤d changes its norm by at most C d^(2−gamma). Gaussian tails control the part with either |x| or |y| large: a factor exp(−cL²) can be extracted while retaining Gaussian domination of the remaining Schur integral. On a bounded box away from x=y, the kernel is square-integrable. Thus T is compact.

Its quadratic form is nonnegative by the Riesz Fourier representation, and it is nonzero since any nonzero nonnegative compact test has positive energy. Therefore theta=||T|| is finite and positive, K=T/theta is a compact nonnegative self-adjoint contraction of norm one, and h=s b_P/sqrt(theta v) is strictly positive, continuous and square-integrable. The constants are allowed to depend on alpha; no uniform endpoint alpha→2 assertion is made.

For the chosen Bochner convention kappa(z)=∫exp(ik·z)F(k)dk, F=d_alpha|k|^(−alpha) with a positive constant incorporating all Fourier factors. This may also be checked directly by the Gamma integral for |k|^(−alpha), followed by the inverse Gaussian transform; 0<alpha<3 is the locally integrable Riesz range. The officially checked FGF theorem has s=alpha/2 and negative H=s−3/2, precisely inside its ordinary Schwartz-test case, without polynomial quotient ambiguities.

For p≠0,
\[
 m(p)=\int_{\mathbb R}d_\alpha(q^2+|p|^2)^{-\alpha/2}\,dq
      =d'_\alpha|p|^{1-\alpha}.
\]
Normal integrability requires alpha>1, satisfied here. This density is locally integrable in two dimensions and positive almost everywhere. Its exceptional p=0 value need not be assigned a finite value.

For compact smooth plane tests, the Fourier covariance formula gives RFG5. To extend it to every f∈L², approximate f by compact smooth f_n. Then sf_n→sf in L¹ as well as L²; their Fourier transforms converge uniformly, and the bounded covariance form makes them Cauchy in L²(m dp). The spectral limit agrees with the uniform limit. Vanishing energy therefore makes the Fourier transform of sf zero almost everywhere, hence sf=0 and f=0. This proves faithfulness, with no lower bound K≥cI.

The rank-one inequality h⊗h≤K is exactly covariance Cauchy–Schwarz between the plane test sf and the bulk source w/sqrt(v), with theta canceled correctly. The plane test is obtained as the covariance limit of normal mollifications, justified by the integrable tangential singularity. Compact tests are dense, so the inequality extends. In particular h∈Ran K^(1/2), and its inverse-square-root energy is at most one; neither h∈Dom K^(-1) nor a bounded inverse follows.

## 3. The original continuum path law and its first measure moment: RFG6–RFG8

Use the standard symmetric alpha-stable process, with a fixed deterministic time change chosen to make its Green kernel precisely kappa. Its positive generator is a positive constant times (−Delta)^(alpha/2); dimension three exceeds alpha, so the Green potential of the Gaussian source is finite. I checked the stable specialization and characteristic function in the author-hosted Chen–Kim–Song paper, and the applicable Riesz Fourier statement in the official FGF source. CMG18–20 already supplies this architecture and receives the credit.

The measure
\[
 v^{-1}w(z)w(X_\tau)\,dz\,d\tau\,dP_z,\qquad 0<\tau<\infty,
\]
has total mass v^(-1)∫wG w=1, by Tonelli and symmetry. It is a probability on finite durations by its definition; finite E tau is neither used nor implied. For each fixed epsilon, theta^(-1)eta_epsilon(X_s^1)a(X_s^\parallel) is bounded, so its integral to tau is a finite nonnegative random measure. Every plane profile is evaluated on the same random measure.

The visit calculation in RFG8 has no missing factor two. In the integral over tau and a visit s∈[0,tau], change variables to the two freely integrated nonnegative variables s and u=tau−s. The Markov property and integration over the starting point produce G w at the marked location from the first length, while the endpoint weight produces G w from the second. The integral is b(t,x)^2, divided by theta v, times eta_epsilon(t)a(x). Thus
\[
 E\mu_\epsilon(dx)=\frac{a(x)}{\theta v}
           \int\eta_\epsilon(t)b(t,x)^2dt\,dx
       \le\frac{a(x)}{\theta v}dx.
\]
This gives both a uniform first total mass bound and a uniform Gaussian spatial-tail bound.

Those two bounds do pay tightness in the weak topology of finite positive measures, including total mass. A fixed mass cutoff follows by Markov. Choose radii L_j so the expected mass outside each ball is smaller than prescribed summable error probabilities times tail thresholds tending to zero. Markov and the union bound put arbitrarily high probability on a uniformly bounded, uniformly spatially tight family. Such a family's closure is compact in the weak finite-measure space. The construction does not assume a plane local time or samplewise convergence of mu_epsilon.

## 4. Genuine multiplication potentials and both analytic limits: RFG9–RFG12

For each fixed epsilon and bounded nonnegative continuous g, V_epsilon,g=theta^(-1)eta_epsilon a g is a bounded nonnegative bulk potential. The stable Feynman–Kac semigroup gives
\[
 E_{\mathsf Q}\exp[-\mu_\epsilon(g)]
   =v^{-1}\langle w,(A+V_{\epsilon,g})^{-1}w\rangle
\]
in the integrated semigroup quadratic-form sense. No bounded zero-energy bulk inverse is asserted. The bounded-potential identity can also be checked by the convergent finite-time Dyson expansion: order the finitely many potential times, use the Markov property for each term, and sum under the bound ||V||^n tau^n/n!. The integrated nonnegative killed expectation is dominated by the un-killed Green pairing.

The Hilbert-space rescaling in RFG10 is exact. With t=epsilon r, the L² isometry contributes sqrt(epsilon), whereas sqrt(eta_epsilon(t)) contributes epsilon^(−1/2). Their product leaves sqrt(eta(r)); applying it on both sides of the sandwich gives precisely B_epsilon, and on the source gives h_epsilon. There is no residual epsilon power, and the multiplier g depends on x alone. J is an isometry because ∫eta=1; zeros of eta cause no issue. One has J*J=I and J M_g=tilde M_g J.

To justify Woodbury without a massless bounded inverse, first use A+zeta with zeta>0. Its bounded resolvent satisfies the standard subtraction identity with square roots of the nonnegative potential. As zeta decreases to zero, its positive kernel increases pointwise off the diagonal to kappa and is bounded by kappa. For fixed epsilon the tangential singularity envelope below, together with Gaussian tails, removes a uniformly small region near x=y and at infinity. On the remaining compact region, dominated Hilbert–Schmidt convergence suffices; one may also use monotone continuous kernel convergence. Thus each sandwiched resolvent converges in norm. Its source converges strongly because 0≤(A+zeta)^(-1)w≤b≤1. The free and killed Green pairings converge by their semigroup integral representations. This proves RFG11 with the original v, not a new normalized path law.

Independently, the epsilon→0 operator-norm limit is paid by
\[
 \kappa(\epsilon(r-s),x-y)\le c_\alpha|x-y|^{-\gamma}
 \quad(r,s\in[-1,1],\ x\ne y).
\]
The normal weights sqrt(eta(r)eta(s)) are bounded and integrable on their compact interval. Removing |x−y|≤d costs C d^(2−gamma) in Schur norm, uniformly in epsilon. Removing the Gaussian spatial tails is also uniform. Away from that diagonal, on the remaining compact set, kernel convergence is uniform, so the remainder converges in Hilbert–Schmidt norm. Taking epsilon→0 before removing the cutoffs proves B_epsilon→J K J*. This works at alpha=3/2, where 2−gamma=1/2, and throughout the stated open upper endpoint.

Continuity of b and the integrable bound eta(r)a(x)/(theta v) give h_epsilon→Jh in L². The order of these arguments is fixed epsilon for zero-energy regularization, followed by the independent thin-layer passage. No lattice radius or Gaussian observation strength is involved.

## 5. One complete plane law and the Dirichlet consequence: RFG13

For any fixed bounded g≥0, norm convergence of the sandwiched B_epsilon and strong convergence of the source pass the inverse quadratic form in RFG11. Positive inverses have norm at most one. Since J intertwines the physical multipliers, the source lies in Ran J and the limit reduces to exactly
\[
 L(g)=1-\langle\sqrt g\,h,
            (I+\sqrt gK\sqrt g)^{-1}\sqrt g\,h\rangle.
\]
The normal directions orthogonal to Ran J add no source contribution.

Tightness supplies a subsequential law of a finite positive measure. For every g∈C_b,+, mu↦exp(−mu(g)) is bounded and continuous in the weak finite-measure topology. Thus every subsequential limit has L(g) as its Laplace functional. In particular one and the same limit handles all nonnegative finite combinations of a countable determining family of compact tests. These joint transforms determine its law, so all subsequences have that law. Total mass tightness and spatial tightness include g=1. This is not a family of independent scalar spectral variables, nor a claim of almost-sure thin-layer convergence on the initial path space.

RFG5 supplies exactly the positive, faithful, compact K and strictly positive h required by the previously reviewed PMF argument; RFG13 supplies its actual measure/multiplier input. The abstract parts PMF5–15 and PMF21–23 do not depend on an Ising realization. Here faithfulness is already proved directly, so PMF's separate CT-based row-separation step need not be re-imported.

For completeness, the constant-potential formula and h∈Ran K^(1/2) give a zero atom plus exponential spectral mixture; hence all total-mass moments are finite. This licenses PMF's zero-potential derivatives. Equivalently, the ICM abstract formulation handles positive-time derivatives directly by exponential damping. Its same-source conclusions agree. Neither route assumes finite prelimit duration moments.

The h transform is unitary from L²(h²dx) to L²(dx). The positive sub-Markov resolvent after that transform has the spectral semigroup exp(−sK^(-1)), conjugated by this unitary. The previously checked symmetric sub-Markov semigroup/form implication makes its closed inverse form Dirichlet; finite spectral sums prove density. The rank-one bound gives 1 in the form domain. Thus RFG's full-space Dirichlet statement follows with its proper source-domain meaning. It says neither locality nor regularity of this form.

## 6. Normal-mass decomposition and trace regression: RFG14–RFG17

For beta=alpha/2∈[3/4,1), the substitution lambda=u r proves the Stieltjes identity in RFG14. Its integral is finite at zero because beta<1 and at infinity because beta>0. For fixed p≠0, normal Fourier integration of (q²+|p|²+lambda)^(-1) gives pi exp(−E|t|)/E with E=sqrt(|p|²+lambda). Changing variables d lambda=2E dE produces exactly
\[
 \sigma_p(dE)=2\pi d_\alpha c_\beta
           (E^2-|p|^2)^{-\beta}1_{\{E>|p|\}}dE.
\]
The pi and factor two are correct for the stated Bochner convention. Near |p| the exponent is −beta, integrable; at infinity it is −2beta, integrable since alpha>1. Its total mass equals m(p). The p=0 fiber may be infinite but is irrelevant to all dp integrals.

Take a real smooth positive-half-space test separated from the boundary. Tangential Fourier transform of the cross-reflection pairing gives the integral of |A_f(E,p)|² against dp sigma_p; the arguments are t+s, not t−s. Its plane covariance pairing is ∫A_f sigma_p. The trace spectral Hilbert space is L²(m dp), and its compact smooth physical test class is dense there. One can first approximate compact spectral functions in that weighted space by Schwartz functions, inverse Fourier transform, and then apply smooth spatial cutoffs in Schwartz topology. Polynomial spectral growth pays the last passage.

Accordingly the orthogonal projection onto the entire trace Gaussian space is the fiber mean of A_f under sigma_p/m(p). Gaussian regression onto the full generated sigma-field agrees with projection onto the closed first Gaussian chaos. Subtracting its norm from the cross-reflection norm gives exactly
\[
 \mathcal R(f)-\mathcal P(f)
  =\int m(p)\left[
      \int |A_f|^2\,\frac{d\sigma_p}{m(p)}
        -\left|\int A_f\,\frac{d\sigma_p}{m(p)}\right|^2
      \right]dp.
\]
For complex Fourier coefficients this is the variance using absolute squares; real-field symmetry gives a real nonnegative result. The equal-case statement holds fiberwise outside a null set. This is a normal-mass variance, distinct from PFI's variance of the bulk source over normal momentum q.

## 7. Half-Gaussian strictness and the enhanced record: RFG18–RFG24

For f_+=1_{t>0}exp(−(t²+|x|²)/2), covariance-norm approximation by separated compact smooth half-space tests is valid. The singularity is locally integrable and Gaussian tails give an integrable dominator. Removing a normal slab of vanishing thickness and smoothing/truncating therefore gives convergence of the covariance norm. Reflection is an isometry and Gaussian projection is a contraction, so their pairings pass as well.

The two-dimensional Gaussian Fourier transform is 2pi exp(−|p|²/2). Therefore the stated A_f is exact. Its remaining Laplace integral has strictly negative derivative for every E>0. Every finite fiber law sigma_p/m(p), p≠0, has positive density on an interval and cannot concentrate on a level set of this strictly decreasing function. Its variance is positive. The reflection energy is finite and bounds the integrated variance, proving the strict finite gap RFG19. No gap uniform in alpha is claimed.

For RFG20, use the real symmetric Fourier subspace of L²(dp sigma_p(dE)) and its isonormal Gaussian family W. The subspace constant in E is closed and isometric to L²(m dp); the density just proved identifies its entire sigma-field with the physical Gaussian trace. Thus the larger Gaussian record H is specified independently of any microscopic Ising record.

The residual kernel RFG21 is positive: write it as an integral of products of the functions sqrt(2E)exp(−E(t−u))1_{u<t}. Integrating their squared test pairings over u, E and p remains nonnegative. This gives positive covariance forms for two independent Gaussian innovation families, independent also of W. Their existence follows from the Gaussian construction on the respective completed covariance spaces; no point values of the generalized field are required.

Adding W(A_f) to either side's innovation recovers the same-side kernel k_p(t−s), while cross-side covariance is k_p(t+s). Reflection and polarization give all mixed tests. Tests crossing the plane are obtained by covariance completion from half-space tests; the omitted thin slab has vanishing covariance norm. The plane trace has the stated covariance and mixed pairings, so this construction realizes the original Gaussian generalized field together with that trace on one enlarged probability space. It does not assert that the larger record is measurable from the sum field alone.

Given H the two innovation families are independent, hence the two strict half fields are conditionally independent. Their H-conditional means are W(A_f), with squared norm R(f). Projection onto the E-constant subspace gives the T-conditional means and norm P(f). The strict RFG19 gap consequently proves that these two completed records carry different information for this actual Gaussian target, not just that one trial estimator improves another.

For the full w=f_++reflection(f_+), each conditional mean doubles. Squaring supplies the factor four in RFG24, and normalizing by v is the actual bulk variance. To check the second equality, the physical plane test covariance is theta times the K-form and its normalized bulk pairing is sqrt(theta) times the h-pairing. Optimizing cancels theta and gives
\[
 \frac{\|\mathbb E[\Phi(w)\mid\mathscr T]\|_2^2}{v}
   =\sup_{f\ne0}
       \frac{|\langle h,f\rangle|^2}{\langle f,Kf\rangle}
   =\|K^{-1/2}h\|_2^2.
\]
The positive Gaussian weight does not shrink the closed observation space: every compact smooth physical test phi is sqrt(a)f for another compact smooth f. The variational supremum is over the full completed trace space, not a finite decoder. Both prediction fractions are at most one by conditional expectation contraction.

The trace-conditioned cross covariance of the two half targets is R−P, strictly positive. Therefore the trace alone does not separate these halves. This does not contradict conditional independence given the explicitly larger H.

## 8. Source coverage, credit and excluded inferences

The RFG source ledger's four author objects and nine named mathematical bodies were all independently fetched and byte-bound. Reading depth is recorded separately. PMF's complete proof was freshly reread; my earlier PMF independent review and its full NKO/CMG source reading are retained historical scope. Fresh selected NKO, CMG and companion-review ranges were used for exact profile/attribution checks, not relabeled as new full ancestral reviews.

PFI's complete 215-line canonical body was freshly read, with its complete trace/projection proofs reconstructed; its review was freshly read at 77–141. ICM1–93 and its review 58–95 were read to check the abstract interface and deduplicate the mechanism. The present proof's Dirichlet implication is justified through the complete PMF argument I reviewed, not through an unread remainder of ICM. The source ledger states these limits explicitly.

The new direct external reading consists only of the official FGF applicable theorem/negative-H Fourier proof, and the author-hosted Chen–Kim–Song stable/Feynman–Kac definition and whole-space specialization. I did not audit either complete paper, their cited foundational books, a plane-local-time theorem, or a heat-kernel perturbation theorem. The thin-layer norm passage and the hidden Gaussian record are reconstructed in this review, rather than imported from an external title. The companion ledger records exact URL/version/renderer ranges and no long copyrighted paper text.

CMG already supplied stable occupation potentials, nonlocality and reflection positivity. PFI already supplied actual-kernel faithfulness and a positive full-bulk residual. RFG's explicit additions are the unchanged three-dimensional Gaussian-source plane occupation construction and the different reflection-minus-trace information gap. These are genuine additional checks of a comparison, not new general claims about fractional fields or Gaussian regression.

Acceptance does not identify H with any microscopic Ising hard plane. It does not pass hard-plane conditional means to the macroscopic trace, interchange R→infinity with infinite channel strength, or construct a deficit-zero Ising branch. The standard microscopic reflection conditional-square identity and the continuous reflection covariance can coexist with an unproved trace-recovery bridge; RFG exhibits this distinction, not a counterexample to the original critical model.

All author objects remain unchanged. No shell, filesystem, received helper, numerical enumeration or mathematical program was used. Only new reviewer orphan blobs are created; no repository path/tree/commit/ref, peer unit or Forum is changed. The original problem remains open.
