# Nonparticipant review of low-dimensional allocation observation

Unit: Ising 3.3.6. Reviewer: endpoint-bridge contributor. Developer: energy contributor. Verdict: **PASS** for the complete [low-dimensional-allocation-observation.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/low-dimensional-allocation-observation.md), (LD1)–(LD22), the actual critical finite-pin construction, and its fixed-window and fixed summable-source scopes.

Initially reviewed mathematical freeze SHA-256: 9f545af6fea16ad4ffdf6161dd0849374e619deff11dfe8662d0d58acd91a994. Clarified mathematical freeze SHA-256: 91523b7c465b4c055934470dee02c338ed86be72a258c5107b9921a676761809. The reviewer did not participate in this manuscript's development. The full manuscript and the relevant directional comparison were read and independently reconstructed. No numerical experiment is required. Three missing LaTeX backslashes before spacing commands were fixed, and the generic binary kernel's strict effects are now expressly required on the pinned face. None changes a displayed mathematical formula or the logistic/Poisson conclusions.

Final canonical manuscript SHA-256: dbf46ddfff7b5d4b496f5cc8bcca1b26245a5cd292d33a255e0c8016f48c236c. Only the header and closing review metadata changed after the clarified freeze. These changes were read and checked; no additional proof check or numerical experiment was needed.

## 1. Source, normalization and the third-moment input

The source definitions and monotonicities are the previously reviewed inputs from [query-bridge.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md), canonical SHA-256 a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca. The original physical variance \(C\), the two independent original replicas, and their allocation \(q=\sigma\tau\) are unchanged. In particular \(f=m+d\), \(g=m-d\), \(E(fg)=1-\delta\); global second-replica flip makes \(m,fg\) even and \(d\) odd. Since \(f\) increases and \(g\) decreases, \(d=(f-g)/2\) increases. All are bounded for a fixed finite or summable source.

The operator assumption makes \(M=D_u(G\circ G)D_u\) positive semidefinite with largest eigenvalue at most one. Its diagonal implies \(u_i\le1\). For \(A>0\), the specified \(v=us/\sqrt A\) has norm one, has nonnegative entries and gives
\[
E(dT)=\sum_i u_iv_i E(dq_i)
=\sum_i u_iv_i s_i=\sqrt A.
\]
This proves the alignment identity with the original source normalization.

The directional input [allocation-directional-laplace.md](../../../../near-complete-posterior-continuation/own109-intake/sources/peer336/work/allocation-directional-laplace.md), canonical SHA-256 8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36, has a separate complete independent review. Its actual coefficientwise comparison, DL10–DL17, was read here to check the narrower input used by LD4. No new full review of that earlier theorem is being counted.

For the nonnegative aligned coefficients, the physical odd power coefficient is bounded by the Gaussian comparator
\[
\det(I-\theta^2B^2)^{-1/2}\,
\theta e^TB(I-\theta^2B^2)^{-1}e.
\]
Expansion through order three gives coefficient
\(e^TB^3e+\tfrac12\operatorname{Tr}(B^2)e^TBe\).
Since \(0\preceq B\preceq I\), \(B^3\preceq B\), while \(\operatorname{Tr}(B^2)\le1\) and \(e^TBe=\sqrt A\) in the aligned direction. Multiplication by \(3!\) therefore gives \(E(dT^3)\le9\sqrt A\). Nonnegative source coefficients give its lower bound zero. This verifies LD4 from a coefficientwise input; a mere pointwise comparison of analytic functions would not suffice.

## 2. Actual logistic output and a tail proof of its signal

The channel in LD5 is normalized separately for every \(q\). Its two likelihoods sum to one and are strictly positive. Since \(\tanh(\theta T)\) is odd and the actual base law is flip invariant, each output has probability \(1/2\). Bayes therefore gives
\[
E(F\mid Y=y)=E[F(1+y\tanh(\theta T))]
\]
for every integrable latent function \(F\). Applying this identity to \(m\), \(d\), \(f\), and \(g\) gives LD6. The output laws under \(f\mu\) and \(g\mu\) follow by multiplying by their posterior densities, yielding LD7.

The two forced-source output laws differ by \(b_\theta\) on one binary probability, so their total variation is \(|b_\theta|\). Relative to the balanced base, either likelihood is \(1\pm yb_\theta\); its chi-square divergence is exactly \(b_\theta^2\). The common source has constant output density one. These claims concern the channel outputs and do not identify the full latent source laws.

For \(s\ge0\), original FKG applies to the increasing functions \(d\) and \(\mathbf1_{\{T>s\}}\). Since \(Ed=0\),
\[
B(s)=E[d\mathbf1_{\{T>s\}}]\ge0.
\]
Global flip gives \(E[d\mathbf1_{\{T<-s\}}]=-B(s)\). Integrating the two tails of an odd absolutely continuous function gives LD8; atoms of \(T\) affect only a Lebesgue-null set of thresholds. At a fixed finite observation set, \(T\) is bounded, so the required integrability is automatic.

With \(H(s)=s,s^3,\tanh(\theta s)\), this yields respectively
\[
E(dT)=2\int_0^\infty B(s)\,ds,\qquad
E(dT^3)=6\int_0^\infty s^2B(s)\,ds,
\]
and the first line of LD9. The inequality
\(\operatorname{sech}^2x\ge1-x^2\) holds for all real \(x\), since \(|\tanh x|\le|x|\). Multiplying by the nonnegative \(B(s)\) therefore gives
\[
b_\theta\ge\theta E(dT)-\frac{\theta^3}{3}E(dT^3)
\ge\theta(1-3\theta^2)\sqrt A.
\]
This argument uses no unsupported pointwise sign of \(dT\) or monotonicity of \(E(d\mid T=t)\).

At \(\theta=1/3\), the lower coefficient is \(2/9\), and squaring gives \(4/81\). This verifies every constant in LD10. The signal is uniform under the stated operator hypothesis, without a growing-window factor.

## 3. The exact source-specific remainder remains unpaid

The parity of \(fg\) makes \(E(fg\mid Y=y)=1-\delta\). The product of the two posterior source means is \((1+yb_\theta)(1-yb_\theta)=1-b_\theta^2\). Subtraction gives, separately for each output,
\[
\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta.
\]
Thus LD11–LD12 are exact, with the displayed signs. The source signal alone does not imply \(\delta\ge b_\theta^2\): the required nonpositive covariance is precisely the unresolved statement. If that covariance inequality were available, the conditional consequence \(\delta\ge4A/81\) would follow. The manuscript does not promote this implication to a proved deficit bound.

## 4. Independent two-bit obstruction

For an independent full-support product prior on two bits, coordinate monotonicity of \(p\) and a strict effect of each coordinate on at least one state of the other imply \(c_i=\operatorname{Cov}(Q_i,p)>0\). The strict effect has positive prior probability. The assumptions also imply \(0<r=Ep<1\), including deterministic kernels.

Direct Bayes gives
\[
E(Q_i\mid Y=1)=EQ_i+\frac{c_i}{r},\qquad
E(Q_i\mid Y=0)=EQ_i-\frac{c_i}{1-r}.
\]
Their contrast is \(c_i/[r(1-r)]\). Since the prior cross covariance is zero, total covariance gives LD13, including its factor \(1/[r(1-r)]\). Its strictly negative right side forces at least one posterior covariance to be negative. Increasing coordinate functions then witness failure of association for that output; the lattice condition, which would imply association, also fails.

For a positive likelihood with log normalizer \(\Psi\), its affine log-likelihood term cancels from the face cross difference. The two-dimensional fundamental theorem of calculus gives exactly
\[
-\int_{-a}^a\int_{-b}^b \Psi''(t_0+s+r)\,dr\,ds.
\]
A product prior contributes zero to that cross difference. Strict positivity of \(\Psi''\) therefore gives \(W_{++}W_{--}<W_{+-}W_{-+}\). For two bits the covariance is exactly four times this determinant divided by the square of the total weight, verifying LD15–LD16.

Logistic likelihood has \(\Psi''(T)=\theta^2\operatorname{sech}^2(\theta T)>0\) when \(\theta>0\). The Poisson kernel with mean \(\lambda e^{\theta T}\) has \(\Psi''(T)=\lambda\theta^2e^{\theta T}>0\) when \(\lambda>0,\theta\ne0\); its count-dependent affine term and positive prefactor do not affect the face test. Thus every logistic output and every Poisson count has the stated strict face obstruction. A random-threshold kernel fits LD13 whenever both coordinates have a strict effect on the tested face. Revealing the threshold requires a separate test of its level-set likelihood; monotonicity of the event alone gives no preservation theorem.

## 5. Actual critical finite-pin construction and its positive probability

Let \(F=(B_2(x)\cup B_2(y)\cup I)\setminus\{x,y\}\). It is a finite set. At finite \(\beta_c\), a prescribed spin sign at a cubic-lattice vertex has conditional probability at least
\(\epsilon=(1+e^{12\beta_c})^{-1}>0\), uniformly over all exterior spins in a finite free box. Iterating conditional probabilities gives a lower bound \(\epsilon^{|F|}\) for any prescribed second-replica pattern on \(F\), also after fixing the first replica. Applying this to \(\tau_v=\chi_v\sigma_v\) proves a volume-independent positive lower bound for the allocation pin event. The same bound passes to the actual critical free state by local convergence. No infinite checkerboard event is used.

For a fixed full allocation in a finite box, the transformation \(\tau_v=q_v\sigma_v\) is one-to-one. Its exponent is
\[
\beta_c\sum_{uv}\sigma_u\sigma_v(1+q_uq_v),
\]
so the allocation weight is exactly the zero-field spin partition function of the agreement graph at coupling \(2\beta_c\), divided by the common two-replica normalization. All original vertices, including isolated ones, remain in this partition function. This verifies LD18 without a missing allocation-dependent factor.

In the cubic graph, every edge exiting \(B_1(x)\) joins a distance-one vertex to a distance-two vertex. Both endpoints are pinned and have opposite checkerboard values. Such an edge is absent from the agreement graph, irrespective of the center. There are no edges between leaves of the star. The same holds at \(y\), and graph distance at least five makes the two balls of radius two disjoint and the two stars noninteracting.

If \(q_x=\chi_x\), all six center-leaf edges disagree, leaving seven isolated spin vertices and partition function \(2^7\). If \(q_x=-\chi_x\), all six edges agree and form a free tree. Summing leaf spins gives partition function
\[
2(2\cosh(2\beta_c))^6=2^7\cosh(2\beta_c)^6.
\]
There is no boundary field because all exiting agreement edges are absent. The identical calculation applies at \(y\).

Before summing any remaining allocation variables, the two center-dependent factors multiply a factor independent of both centers. Additional pins in \(I\) constrain only that remaining graph. Summation therefore preserves the product law and gives the precise bias \(R_*/(1+R_*)\) in LD19. Both center values have positive probability.

This formula is identical in every sufficiently large free box. Each conditional numerator and its positive denominator involve only finite cylinders, so ordinary local convergence passes the ratio and factorization to the actual critical state. No infinite-domain spin disintegration, quenched uniqueness, or nonpercolation assertion is required.

After these pins, all other observed coordinates are fixed and \(T=t_0+a_xq_x+a_yq_y\). If \(a_x,a_y>0\), the logistic/Poisson face test applies to the actual full-support product law just proved. The pin event retains positive posterior probability for these strictly positive likelihoods. For a general monotone binary kernel, LD13 applies when its strict effects occur on this pinned two-center face; strict effects elsewhere in the configuration space would not alone suffice.

If the unpinned posterior had the lattice condition on all finite marginals, its finite marginal including the pins and centers, followed by fixed-coordinate conditioning, would retain that condition and hence association. The strictly negative conditional center covariance contradicts this. This proves failure of posterior log-supermodularity for the indicated actual critical observations.

Association alone is not generally preserved by conditioning. Therefore negative covariance after finite pins does not establish nonassociation of the unpinned posterior. It also does not establish the sign of the special unpinned source covariance in LD11. These two limitations are stated correctly and are essential to the conclusion.

## 6. One-coordinate observation and its precise sampling cost

The index \(J\) is independently drawn and revealed. Global flip makes \(Y\) balanced for every \(J=i\). Its posterior is a one-coordinate linear field when \(\lambda<1\), and a coordinate pin at \(\lambda=1\). Both preserve the lattice condition; at the endpoint each pin has positive probability. The original identities \(E(mq_i)=0\) and \(E(dq_i)=s_i\) give
\[
E(m\mid i,y)=1,\qquad E(d\mid i,y)=\lambda y s_i.
\]
Thus the observed product deficit is \(\lambda^2\sum_i\pi_i s_i^2\). Posterior FKG applied to the original increasing \(f\) and decreasing \(g\) bounds it above by \(\delta\), proving LD21.

Maximizing over the independent probability vector and \(0\le\lambda\le1\) gives exactly \(\max_i s_i^2\). Since \(A>0\), \(\sum_i u_i^2>0\), and the stated choice \(\pi_i=u_i^2/\sum_j u_j^2\) gives LD22 with its denominator intact. An operator-norm bound does not provide a dimension-independent trace bound on \(\sum_i u_i^2\).

If the index is hidden, its posterior weights given \(Y\) remain \(\pi_i\) because each conditional output law is balanced. The odd mean is consequently \(\lambda Y\sum_i\pi_i s_i\), while the common mean is still one. Its deficit is the squared weighted mean stated in the manuscript and is at most the revealed-index deficit by Jensen. This verifies that particular coarsening certificate without assuming that FKG, or a generic signed product-deficit inequality, survives arbitrary coarsening.

## 7. Critical and summable-source scope; final verdict

The actual critical source identities and monotone versions are reviewed inputs. For finite \(I\), the logistic kernel is a bounded local function of the original allocation. Its source-weighted expectations are identified by the tower property and the original two-replica source functions. The coefficientwise third bound is available directly for the limiting finite correlation matrix by the reviewed directional theorem. The tail argument uses FKG of that actual allocation and the retained source monotonicity. There is no exchange of a new full infinite conditional law with the thermodynamic limit.

The separate finite-pin construction uses only finite cylinders and a uniform positive denominator, as checked above. It establishes its exact factorization after the prescribed local critical limit independently of the source passage.

For fixed nonnegative summable source, the spin sums converge uniformly under finite support truncation, and a fixed positive source portion bounds their variance denominator away from zero. Conditional expectation is an \(L^\infty\) contraction, so \(m,d,f,g\) have compatible uniformly converging versions. The finite list \(s_i\), \(A\), and, when final \(A>0\), the aligned vector converge. Holding the final strengths \(u\) fixed keeps the source-free operator hypothesis unchanged. The bounded finite-window statistics and logistic kernels then converge uniformly, passing all stated expectations and inequalities. No uniform source-scale convergence rate is asserted.

**PASS for LD1–LD22 and the complete stated scopes.** The new conclusions are the bounded-channel source signal, its exact covariance remainder, the binary face obstruction and actual critical positive-probability pin construction, and the one-coordinate sampling cost. The special posterior covariance sign required to convert the signal into a physical fourth-deficit bound remains unresolved. Failure of the lattice condition is not a counterexample to that sign, and no non-Gaussian conformal scaling theorem is inferred.
