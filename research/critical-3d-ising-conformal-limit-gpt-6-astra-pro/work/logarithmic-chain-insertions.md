# Logarithmic chains, self-adjoint insertions, and the Coulomb obstruction

Research date: 2026-10-04. Read-only starting main: `20caae81753241a53313d372760d599ee0392680`. This is a bounded R3 challenger investigation of original obligation O4. No O1--O5 obligation is completed. The predecessor, its proof bodies, and the concurrent O3 work are unchanged.

## 1. What the takeover established and what this note changes

The fixed target is the critical free nearest-neighbour Ising state on Z^3, a single normalization `c a^(3-Delta)` with `1/2 < Delta < 1`, a full S' limit and all Schwartz moments, non-Gaussianity, the specified OS axioms, and the entire smooth Moebius-covariant separated hierarchy. A susceptibility-normalized tangent does not discharge this conjunction.

The read-only `normalization-flow.md` already proves that uniqueness of the normalized covariance would give regular variation; it also identifies a convergent logarithmic scale-error series as the extra constant-amplitude requirement. Neither uniqueness nor that series is proved for the lattice. Repeating that conditional criterion would not advance O1 or O2. The read-only `contact-rotation-extension.md` instead exposes a precise O4 analytic restriction: its bounded-insertion construction requires an integrable one-dimensional covariance tail. The universal Coulomb bound alone leaves a logarithmically growing chain row.

This note proves an analytic theorem with its hypotheses displayed below: logarithmic chain growth gives entire analytic vectors, a uniquely self-adjoint point insertion, and strong-resolvent convergence from mollified insertions. The proof also identifies exactly why this does not yet remove the rotation restriction. In the Coulomb Gaussian example the insertion is genuinely unbounded. More generally the old summability condition is necessary as well as sufficient for bounded heat-sandwiched insertions in the Gaussian class.

Novelty within this batch is the explicit logarithmic estimate, canonical point-domain construction, and the sharp Gaussian obstruction joined to the existing rotation route. Essential self-adjointness alone is a standard analytic-vector consequence and follows even from a cruder factorial Wick estimate. No claim of literature novelty or independent-agent review is made.

## 2. Hypotheses and dependency boundary

Work first with a regular moment functional L0 in three dimensions. Assume stationarity, spin-flip symmetry, polynomial reflection positivity for a chosen coordinate time, continuous moment forms on compact smooth tests, and nonnegative locally integrable moment densities s_(2m) with

\[
 0\le s_{2m}(x)\le\sum_{\pi\in\mathcal P_2(2m)}
           \prod_{\{i,j\}\in\pi} C_0(x_i-x_j).                 \tag{1}
\]

Assume that each s_n has a continuous representative at every configuration of distinct points. Analyticity is more than is needed here. Assume that C0 is radial and nonincreasing, locally integrable, and

\[
 A_0=\int_0^1 r^2 C_0(r)\,dr<\infty,
 \qquad C_0(r)\le A_\infty/r\quad(r\ge1).                    \tag{2}
\]

There is no assumption that its one-dimensional tail is integrable. There is no spectral cone assumption, no scale covariance, no non-Gaussianity assumption, and no cumulant coupling-monotonicity input.

The theorem below is proved from (1)--(2), separated continuity, and OS positivity. Its application to every Ising tangent uses the predecessor's radial-covariance and separated-hierarchy results as explicitly inherited inputs, not as a new audit of their entire analytic dependency chains. The elementary compactness/Wick argument, the contact normal-order reduction, and the insertion combinatorics are checked here. Consequently the registry separates the proved analytic theorem from its inherited all-tangent application.

For a full hierarchy with covariance `c delta_0 + C0 dx`, the same conclusions transfer provided its moments obey the Gaussian partial-contact expansion. The required OS reduction is rechecked in Section 7; ordinary probabilistic positivity of the regular hierarchy is unnecessary.

Let D be the polynomial algebra in compact smooth tests supported strictly in positive time, modulo its OS null space, and H0 its Hilbert completion. Use the inner product antilinear in the first slot. Let eta be a nonnegative radial smooth unit-integral mollifier supported in the unit ball. For `t>0`, `0<epsilon<t/8`, initially on D set

\[
 T_{t,\epsilon}P=X(\eta_\epsilon(\cdot-t e_1/2))\,\tau_tP.
                                                                  \tag{3}
\]

Stationarity and reflection give symmetry. In particular

\[
 \|T_{t,\epsilon}P\|_0^2
 =\langle P,T_{t,\epsilon}^2P\rangle_0
 \le\|P\|_0\,\|T_{t,\epsilon}^2P\|_0.                       \tag{4}
\]

This proves null descent before any boundedness or self-adjointness assertion. Translations and each fixed smeared polynomial keep all quantities finite.

## 3. A logarithmic chain bound

The algebraic power identity is

\[
 T_{t,\epsilon}^{N}P
 =\prod_{j=0}^{N-1}X(\eta_\epsilon(\cdot-(j+1/2)t e_1))
             \,\tau_{Nt}P.                                  \tag{5}
\]

In its squared OS norm the 2N special centers form a line with spacing t. Covariances of special mollifiers k steps apart are at most `C0(kt/2)`, since `2 epsilon<t/4`. For `0<t<=1`, a row of that finite chain is at most

\[
 \begin{split}
 K_{t,N}&=2\sum_{k=1}^{2N}C_0(kt/2)\\
 &\le 96A_0t^{-3}+4A_\infty t^{-1}H_{2N},
 \qquad H_m=\sum_{k=1}^m k^{-1}.                              \tag{6}
 \end{split}
\]

Indeed radial monotonicity gives `C0(r)<=3 A0 r^(-3)` for `r<=1`. Split the sum at `kt/2=1`, extend the two resulting positive sums separately, and use `sum k^(-3)<2`. This does not claim that `r^(-3)` is locally integrable: local integrability is the distinct assumption defining A0. When `t>1`, comparison with `t=1` gives a finite bound of the same logarithmic-in-N form. Choose a finite B_t so that

\[
 1\le \widehat K_{t,N}:=1+K_{t,N}
       \le B_t\log(e+N).                                    \tag{7}
\]

For a nonnegative symmetric weight matrix, the hafnian of an even subset of 2r indices is at most the r-th power of an upper bound on its row sums. Pair one chosen vertex, sum its partner weight, and induct. This works for each remaining subset, not only for the full chain.

If P has degree at most d, there are at most 2d endpoint factors in the norm of (5). Endpoint--chain covariances are uniformly bounded in N and epsilon because the endpoint tests stay a fixed positive distance beyond the chain. Endpoint--endpoint integrals are uniformly finite: for displacements in a bounded ball use local integrability of C0 and compact bounded envelopes, and outside that ball use (2) and boundedness away from zero. Every pairing has disjoint variable pairs, so these integrals factor. At most 2d endpoints select a chain partner; their choices cost at most a constant times `(1+N)^(2d)`. The remaining chain hafnian is controlled by (7). The added 1 in (7) permits a bounded number of removed chain vertices without dividing by a small row bound.

Expanding the finitely many monomials, taking absolute values with nonnegative test envelopes, and applying (1) therefore gives

\[
 \boxed{\displaystyle
 \|T_{t,\epsilon}^{N}P\|_0^2
 \le C_{P,t}(1+N)^{2d}
       [B_t\log(e+N)]^N.}                                  \tag{8}
\]

Constants are independent of `epsilon<t/8`, but may depend on P and t. In particular they are not uniform on the Hilbert unit ball.

For every complex z the series

\[
 \sum_{N\ge0}\frac{|z|^N}{N!}\,
                \|T_{t,\epsilon}^{N}P\|_0                  \tag{9}
\]

converges, uniformly in epsilon and in z on compact sets. For example `N! >= (N/e)^N` makes the N-th root of the summand in (9) at most a constant times `sqrt(log(e+N))/N`, apart from factors tending to one. Thus P is an entire analytic vector.

## 4. Removing the mollifier and constructing an invariant point domain

For fixed m,P define

\[
 v_{m,P}=\lim_{\epsilon\downarrow0}T_{t,\epsilon}^{m}P
                         \quad\hbox{in }H_0.               \tag{10}
\]

Here is the Cauchy argument, including the mixed-mollifier products. In the inner product of `T_(t,epsilon)^m P` and `T_(t,epsilon')^n Q`, all special centers on both sides of the OS plane remain distinct, with uniformly positive mutual separations. They also remain separated from the shifted endpoint tests. For almost every choice of endpoint integration variables all coordinates are distinct. The continuous representative of the appropriate s_n makes its mollifications converge there. In each dominating Wick term special pairs are uniformly bounded; each remaining endpoint pair is integrated against the actual locally integrable C0. Different pairs use disjoint variables, so their product is an integrable majorant. Dominated convergence applies to the two norm terms and the cross term of the squared difference in (10). The case m=0 is just P.

Set `D_t=span{v_(m,P):m>=0,P in D}` and formally set

\[
 T_t v_{m,P}=v_{m+1,P}.                                    \tag{11}
\]

For a common epsilon, symmetry gives

\[
 \langle T_{t,\epsilon}^mP,T_{t,\epsilon}^nQ\rangle_0
       =\langle P,T_{t,\epsilon}^{m+n}Q\rangle_0.
\]

Passing to (10) proves symmetry of the formal shift (11). For a finite formal combination v it also proves `||T_t v||^2=<v,T_t^2 v>`. If v represents zero in H0, the latter identity is zero, so its shifted combination represents zero as well. Thus (11) is well-defined on the actual Hilbert-space span. The domain is dense, since it contains D, and is invariant under T_t.

Bound (8) passes to all v_(m,P), replacing N by N+m. Finite sums and the triangle inequality show that every vector of D_t is entire analytic for T_t. This domain step is essential: the raw polynomial domain D need not be invariant under an unsmeared point insertion.

## 5. Unique self-adjoint closure and convergence

For completeness the entire-vector argument for self-adjointness can be proved here without importing a reconstruction theorem. Let A be a densely defined symmetric operator with a dense invariant domain of entire analytic vectors. For such a vector v the series `U(s)v=sum (is)^n A^n v/n!` and its termwise A-image converge for every real s. Closedness of the closure of A gives differentiability and `d U(s)v/ds=i closure(A) U(s)v`. Symmetry then gives `||U(s)v||=||v||` for real s. If `A* g=+i g` or `A* g=-i g`, termwise pairing gives `<g,U(s)v>=exp(+s)<g,v>` or `exp(-s)<g,v>`. Boundedness in both real directions forces `<g,v>=0`. Density annihilates both deficiency spaces, so A is essentially self-adjoint. All termwise operations are justified by the entire-vector bounds, including the series with one extra A factor.

Apply this argument to (3) on D and (11) on D_t. Denote their unique self-adjoint closures by A_(t,epsilon) and A_t. Then

\[
 \boxed{A_{t,\epsilon}\longrightarrow A_t
                      \quad\hbox{in strong resolvent sense}.}       \tag{12}
\]

A direct proof avoids incorrectly treating D as an asserted core for A_t. For `v=sum_j v_(m_j,P_j)` in D_t choose `v_epsilon=sum_j T_(t,epsilon)^(m_j)P_j`. By (10), both `v_epsilon -> v` and `A_(t,epsilon)v_epsilon -> T_t v`. The resolvent norm is at most one at i, so

\[
 \|(A_{t,\epsilon}+i)^{-1}(A_t+i)v-v_\epsilon\|
 \le\|(A_t+i)v-(A_{t,\epsilon}+i)v_\epsilon\|\to0.
\]

Because D_t is a core, `(A_t+i)D_t` is dense. Uniform resolvent boundedness extends convergence to all of H0, proving (12).

A useful quantitative conclusion is that each fixed polynomial vector has a much lighter spectral tail than an arbitrary Hilbert-space unit vector. From (8) and spectral Markov, for all sufficiently large R (with threshold depending on P,t),

\[
 \|1_{\{|A_t|>R\}}P\|_0^2
 \le \exp\left[-{\log2\over2}
                    \exp\left({R^2\over8B_t}\right)\right].       \tag{12a}
\]

Choose `N=floor(exp(R^2/(8 B_t)))`. For R large, `B_t log(e+N)/R^2<=1/4`; the fixed factor `C_(P,t)(1+N)^(2d)` is eventually at most `2^N`, and `N>=exp(R^2/(8 B_t))/2`. This proves (12a). The same estimate holds uniformly for A_(t,epsilon) at that fixed P. It gives no uniform threshold for arbitrary or complexly translated vectors.

There is also strong convergence of the unitary groups, uniformly on compact real s-intervals:

\[
 e^{isA_{t,\epsilon}}\longrightarrow e^{isA_t}.              \tag{13}
\]

On P in D use (10) term by term in its exponential series and the common majorant (9); unitary norm one and density extend it to H0. Complex-s exponentials are defined on these analytic vectors, but no bounded entire operator-valued continuation is asserted.

When the time-translation contraction is available, the algebraic heat-sandwich identity passes to vectors P in D:

\[
 e^{-sH_0} A_t e^{-sH_0}P=A_{t+2s}P,\qquad s\ge0.           \tag{14}
\]

This statement includes the specified domain. Equality of closed unbounded operators with their maximal domains does not follow merely by writing (14).

## 6. Why this is not the missing bounded insertion theorem

In a Gaussian OS realization let h be the positive one-particle energy, H=dGamma(h), and let v be a point-field one-particle vector, with `v_t=exp(-t h/2)v` well-defined for t>0. Write the temporal covariance as

\[
 C(s)=\langle v,e^{-s h}v\rangle
     =\int_{(0,\infty)}e^{-sE}\,d\rho(E),\qquad s>0.         \tag{15}
\]

All identities below can first be checked with a compact spectral cutoff. Put q=exp(-t h). On finite-particle vectors the heat-sandwiched field is

\[
 T_t=a^*(v_t)\Gamma(q)+\Gamma(q)a(v_t).                      \tag{16}
\]

For the normalized coherent vector `e(z)=exp(-||z||^2/2) exp(a*(z)) Omega`, the coherent-state identity gives

\[
 \langle e(z),T_t e(z)\rangle
 =2\operatorname{Re}\langle v_t,z\rangle
             \exp[-\langle z,(1-q)z\rangle].                \tag{17}
\]

For a finite spectral band I let

\[
 L_I=\|1_I(1-q)^{-1/2}v_t\|^2,
 \qquad z_I={1_I(1-q)^{-1}v_t\over\sqrt{2L_I}}.
\]

Then the last quadratic form equals 1/2, and (17) equals `sqrt(2 L_I/e)`. This conclusion also follows using finite particle-number approximants to e(z_I): at a fixed band, exponential vectors and the relevant a(v_t)-image are limits of their truncations. Thus a hypothetical uniform bounded extension of T_t would have norm at least `sqrt(2 L_I/e)` for every band. Monotone convergence gives

\[
 L:=\int {e^{-tE}\over1-e^{-tE}}\,d\rho(E)
    =\sum_{k\ge1}C(kt).                                    \tag{18}
\]

If L is infinite, T_t has no bounded extension. There is also a direct Fock proof of sufficiency, so it need not be borrowed from the earlier rotation argument. Put

\[
 L_2=\|(1-q^2)^{-1/2}v_t\|^2\le L.
\]

In a spectral representation of h, apply Cauchy--Schwarz to the annihilated variable of `Gamma(q)a(v_t)`, with weight `1-q^2`. On its n-particle sector the remaining integral is bounded by the expectation of

\[
 \sum_{i=1}^{n}(1-q_i^2)\prod_{j\ne i}q_j^2\le1.
\]

This is the probability of exactly one failure in independent trials with success probabilities q_j^2. Hence `||Gamma(q)a(v_t)||<=sqrt(L2)` on the algebraic finite-particle domain. Taking its adjoint controls `a*(v_t)Gamma(q)` as well, giving

\[
 \sqrt{2L/e}\ \le\ \|T_t\|\ \le\ 2\sqrt{L_2}\ \le\ 2\sqrt L
 \quad\hbox{when }L<\infty.                                \tag{18a}
\]

Spectral cutoffs and monotone convergence justify the weighted estimate when the spectral representation has multiplicity or an unbounded point vector. The expression (16) preserves the finite-particle domain and is essentially self-adjoint there by the simpler factorial creation/annihilation estimate. The Gaussian OS realization agrees with (16) on the generated chain domain D_t by Wick's rule and the separated point limits. Its canonical closure from Section 5 therefore agrees with this Fock realization; a hidden choice of extension is not being used in the obstruction.

Since C is nonincreasing and finite at each positive time, the integral test identifies finiteness of (18) with the one-dimensional tail integral. Thus, for this Gaussian class,

\[
 \boxed{T_t\text{ bounded}\quad\Longleftrightarrow\quad
          \int_1^\infty C(s)\,ds<\infty.}                   \tag{19}
\]

In particular the three-dimensional Coulomb Gaussian field has `C(s)=a/s`, equivalently `d rho(E)=a dE`, with a>0. The integral in (18) diverges logarithmically at zero. Its canonical heat-sandwiched point insertion is therefore unbounded, although the Gaussian field is Euclidean invariant. This is a counterexample to extending the old BOUNDED-insertion lemma using only the Coulomb tail. It is not a counterexample to Ising non-Gaussianity, to all-tangent rotations, or to the original fixed-lattice CFT proposition.

The logarithmic chain estimate is consistent with this result. It controls the spectral moments of each fixed polynomial vector; the constants depend on that vector. Letting the vector vary through the soft coherent states above is not permitted in (8). The old dyadic-root proof gives a factor of order `sqrt(log N)` here, not a uniform norm bound.

## 7. Contact reduction and the exact inherited scope

The needed contact reduction is algebraic once the limiting moment-measure sandwich is available. For labelled coordinates, GKS and the switching pairing recursion give

\[
 0\le S_n-S_2^{12}S_{n-2}^{\widehat{12}}
 \le\sum_{j=3}^n S_2^{1j}S_{n-2}^{\widehat{1j}}.             \tag{20}
\]

Repeated labels cause no exception: if label 1 repeats, its corresponding right-hand recursion summand equals the whole moment; otherwise remove repeated pairs among the other labels and retain a subset of nonnegative summands. The inequalities first pass to limiting measures on disjoint variable blocks, using the Wick moment bounds. They are only then restricted to a diagonal.

On `x1=x2` every term on the right of (20) has zero measure: after Wick domination, coordinates 1 and 2 are in different covariance factors, whose anchor marginals are diffuse. Thus `S_n|_(x1=x2)=c delta_12 S_(n-2)`. Triple collisions similarly have zero measure. Iterating over exact disjoint-pair equality strata yields the Gaussian partial-contact expansion. The regular densities satisfy (1).

For compact tests f_i define the finite triangular normal-order map

\[
 W_c=\exp\left[-{c\over2}\sum_{i,j}\left(\int f_if_j\right)
                                \partial_i\partial_j\right].       \tag{21}
\]

Reflected and unreflected strict-half-space tests have no cross contacts, so

\[
 L_0((\Theta P)Q)=L((\Theta W_cP)(W_cQ)).                   \tag{22}
\]

The map is invertible on polynomials and preserves the OS norm, hence induces a unitary between regular and full OS completions. It intertwines the insertion (3): its special mollifier is disjoint from all the tests in tau_t P, so no contact is contracted between the new factor and the old polynomial. It also intertwines translations. Sections 3--5 therefore transfer through this unitary. No Gibbs deconvolution or positivity of an ordinary residual probability law is required.

Read-only dependency locators at the pinned commit:

* `work/compactness-route.md`: Wick bounds, polynomial OS space, moment convergence. The finite recursion and compact-smear estimates used here are reconstructed above.
* `work/contact-moment-decomposition.md`: limiting contact expansion and normal ordering. The specific reduction used here is reconstructed in (20)--(22); higher cumulant and FK consequences are not used.
* `work/arbitrary-tangent-covariance.md` and `work/radial-mass-representation.md`: radial nonincreasing C0 and the Coulomb outer bound (2). The full finite-mirror spectral proof is an inherited input, not re-certified here.
* `work/lattice-higher-point-convergence.md` and its `higher-point-analyticity.md` dependency: the separated continuous representatives. Their full analytic proofs are not re-certified here.
* `work/point-operator-rotation.md` and `work/contact-rotation-extension.md`: the earlier bounded-insertion method being tested; its summable-row and null-descent steps were read and independently reconstructed. No angular continuation or all-tangent rotation result is claimed by reference to those notes.

These are relative to the predecessor unit, which remains read-only. The new general analytic theorem does not depend on the truth of the inherited all-tangent application. No quarantined CJN input occurs in either construction.

## 8. Route verdict and the next precise obstruction

The scale-flow read did not produce a native-lattice covariance contraction or a summable normalization error. The distinct analytic challenger produces a canonical unbounded insertion under the explicitly inherited tangent hypotheses and a sharp obstruction to a proposed bounded extension. None of this proves a positive critical fourth defect or special conformal covariance.

The remaining O4 analytic job is a domain- and growth-controlled ordered product such as

\[
 \langle\Omega,A_t e^{-z_1H+i y_1\cdot P}A_t\cdots
                         e^{-z_rH+i y_r\cdot P}A_t\Omega\rangle
\]

throughout the round tube, with estimates adequate for the angular induction. Strong-resolvent convergence, real unitary convergence, and analyticity of each fixed polynomial vector do not imply that these contractions preserve the required unbounded domains. A spectral cutoff makes the factors bounded, but its norm bound grows with the cutoff; no uniform tube bound follows from that substitution alone.

A concrete continuation would need uniform spectral-tail control on the COMPLEXLY TRANSLATED endpoint-vector families used in the existing two-middle-insertion argument. The bound (8) is only for fixed real polynomial vectors. Its constants cannot be silently made uniform on those moving families. Another general self-adjointness lemma, a better logarithmic constant, or an arbitrary unrelated operator counterexample is not the next success criterion. R2's actual source-scale meeting lower bound remains a separate active obstacle; the existing source quarantine remains in force.

## 9. Checks and limits of verification

The accompanying standard-library checker evaluates exact rational hafnians of Coulomb and faster-decaying chains, their endpoint-decorated variants, and the recursive row bounds. It checks the finite one-mode coherent identity by two independent matrix constructions, the soft-mode occupation lower-bound mechanism with rational parameters, the Fock exactly-one-failure upper bound, and rejection of an omitted harmonic tail term. Floating coherent truncations are diagnostics with explicit tolerances; exact rational checks are labelled separately. The functional-analytic conclusions rest on the written proof, not on finite matrices. The report does not certify every old source, prove the critical limit, or assert independent-agent or proof-assistant review.
