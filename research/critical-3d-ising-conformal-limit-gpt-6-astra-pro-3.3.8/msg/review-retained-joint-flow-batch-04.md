# Independent review: positive four-point measure and retained physical flow

Unit **Ising 3.3.8**, batch 04. Research date: 2026-10-08 UTC.
Reviewer: source-response branch. **Disposition: PASS within the stated scope;
no mathematical correction required.**

The entire manuscript `work/retained-joint-flow-batch-04.md`, equations
(RF1)--(RF32), was read and independently reconstructed. The reviewed SHA256
is `34dff8a5a753d019c55431fd6dc9ecb555582bdcf1bd956ff6008d143b591d89`.
The exact checker and saved output were also read in full; they were not
rerun because no concrete computational doubt was identified.

**Role disclosure.** I authored the batch-03 source-pressure antecedent and
reviewed the later joint predictor/deficit consequences. I did not author the
positive four-point Laplace transform, its physical-scale propagation and
damping, or the new retained-flow manuscript. This review independently
checks those new arguments and their use of the previously reviewed cell
inputs. It is not a fresh independent review of my own old pressure proof.

## 1. Model and unchanged normalizer

The Gibbs state stays the specified critical free zero-field state. The
reference normalizer stays
\(\Gamma_L^2=\mathbb EM_L(\psi)^2\), where the original compact positive
reference dominates the unit cube. The Gaussian \(g(u)=e^{-|u|^2}\) is an
observed probe, not a replacement reference. In particular
\(v_L=\mathbb EX_L(g)^2\) is not set equal to one anywhere in the proof.

The inherited envelope estimate gives an upper bound on \(v_L\).
Conversely \(\psi\le Cg\) pointwise because \(\psi\) is compactly
supported and \(g\) is strictly positive. Every two-point covariance is
nonnegative, so \(\Gamma_L^2\le C^2\operatorname{Var}M_L(g)\), giving
the asserted positive lower bound. These comparisons preserve the original
normalizer and do not use a susceptibility exponent.

The stated normalization-jet bound follows from differentiating smooth
sampled reference coefficients and applying the same envelope to the finite
list of source jets. It implies bounded \(\partial_{\log L}\log\Gamma_L\)
and the fixed-ratio comparison (RF5). No derivative of a floored
susceptibility is taken. The input is used in its already reviewed scope.

## 2. Positive measure and the physical Hölder direction

The sign \(W=-U_4\ge0\) is the zero-field four-point sign, not an asserted
sixth-order sign or a thermal monotonicity theorem. I independently checked
the repeated-site reductions: multiplicity patterns \(4,31,22,211\) give
\(2,2G_{ab},2G_{ab}^2,2G_{ab}G_{ac}\), respectively. Thus ordered
quadruples, including all repetitions, define a nonnegative measure. Its
coefficients are uniformly bounded, so Gaussian-weighted sums and every
fixed dilation derivative converge absolutely at each positive scale.

The origin quadruple gives \(K(L)\ge2\); the elementary fourth-moment
identity gives \(K(L)\le3\operatorname{Var}(M_L(g))^2\). Hence the
normalized defect is strictly positive at finite scale and uniformly bounded.
As a function of inverse squared scale, \(K\) is the Laplace transform of
one fixed positive measure. This is a source-profile deformation in a fixed
state; it changes no pair coupling.

For \(1<b<B\), solving
\(b^{-2}=\theta+(1-\theta)B^{-2}\) gives
\(\theta=(b^{-2}-B^{-2})/(1-B^{-2})\in(0,1)\).
Hölder is applied to the **entire four-position weight** under this measure:
\[
 K(bL)\le K(L)^\theta K(BL)^{1-\theta}.
\]
The lower bound \(K(L)\le K(bL)\) follows directly from increasing
Gaussian weights. These directions are correct. The proof does not apply
an unsupported mixed-leg Hölder inequality to a positive four-tensor.

The enlarged fixed probe bounds \(K(BL)\le C_B\Gamma_L^4\). Therefore
division by \(\Gamma_{bL}^4\) and the fixed-ratio normalizer bound give
exactly
\(c_b\Delta(L)\le\Delta(bL)\le C_{b,B}\Delta(L)^\theta\).
For \(B=2b\), the simplification is \(\theta=3/(4b^2-1)\).
Applying the same result to the base scale \(bL\) handles \(b<1\).
It follows that a vanishing-defect sequence propagates across every fixed
positive physical ratio, with no auxiliary grid assumption. None of these
steps asserts monotonicity of the normalized defect itself.

## 3. Small-defect damping and the Osgood argument

With the Gaussian four-point weight normalized to \(\nu_L\) and
\(T=R/L^2\), multiplying by \(e^{T/2}\) changes the physical scale to
\(\sqrt2L\). Thus
\[
 \mathbb E_{\nu_L}e^{T/2}
 =K(\sqrt2L)/K(L)\le C_*/\Delta(L).
\]
The actual reference factor cancels in precisely the stated way. No spin
measure is tilted in this auxiliary positive-measure calculation.

Writing \(A=\log(C_*/\Delta)\ge1\), the tail bound is
\(\mathbb P(T>u)\le\min(1,e^{A-u/2})\). Splitting the moment integral at
\(2A\) gives \(\mathbb ET^j\le C_j(1+A)^j\). Retaining this logarithm
is necessary; the crude bound proportional to \(1/\Delta\) would lose the
new damping. The derivative recurrence checks directly from
\(\partial_{\log L}T=-2T\):
\[
 p_{j+1}=2T(p_j-p_j'),\qquad
 \partial_{\log L}^{\,j}e^{-T}=p_j(T)e^{-T}.
\]
Combining its degree bound with the normalized-reference Leibniz expansion
proves (RF18), including all fixed derivative orders.

For the first derivative,
\(\Delta'/\Delta=2\mathbb E_{\nu_L}T-4k\).
Nonnegativity of \(T\) gives the lower bound \(-4k_0\Delta\), while
Jensen gives \(\mathbb ET\le2\log(C_*/\Delta)\) and hence the upper
bound in (RF20). A fixed \(H>eC_0\), enlarged if needed, absorbs the
constant term into \(C\Delta\log(H/\Delta)\).

For \(y=\log(H/\Delta)\), this is \(|y'|\le Cy\). Integrating the two
inequalities gives both sides of (RF21). If \(\Delta(L_n)\to0\), then
the minimum of \(y\) on every fixed compact translated log-scale interval
tends to infinity. This proves uniform vanishing of \(\Delta\) there.
For any fixed \(j\), use
\(z[1+\log(C_*/z)]^j\to0\) and (RF18) to obtain the uniform vanishing
of its \(j\)-th derivative. The result is a compact-interval statement; it
does not assert summability over an infinite physical-scale trajectory.

## 4. The retained joint functional and unrelated grids

The correct deficit variable is \(D=v_L-Q\). Positivity of the Gaussian
probe and entrywise covariance domination give \(0\le Q\le v_L\), and
conditional total variance gives \(\mathbb EP^2=\mathbb ED\).
Expanding the conditional fourth moment and substituting \(Q=v_L-D\)
yields
\[
 \kappa_4(X_L(g))
 =\mathbb E(P^4-6P^2D+3D^2)+4\mathbb E(PT_3)+\mathbb ET_4.
\]
The \(6v_L\) terms cancel by total variance; \(3v_L^2\) cancels against
the fourth-cumulant subtraction. This verifies (RF25), including its signs,
without substituting \(v_L=1\).

The previously established conditional cumulant bounds give
\(|T_3|\le4\sum a_C^{3/2}\),
\(|T_4|\le19\sum a_C^2\), and
\(\mathbb E|P|\le\sqrt{v_L}\le C_g\).
The Gaussian probe is Schwartz, so these sums have the stated error order,
also for its infinite spatial support. This proves (RF26).

The random-covariance Gaussianized scalar has exact variance \(v_L\) and
fourth cumulant \(-\mathcal J\). No averaging of \(Q\) is used. Since
\(\Delta\ge0\), replacing \(\mathcal J\) by its positive part cannot
increase its distance to \(\Delta\).
For the lower comparison, I reconstruct the full chain
\[
 J_+(bL,s)+E_{bL,s}\ge\Delta(bL)
 \ge c_b\Delta(L)
 \ge c_b(J_+(L,r)-E_{L,r})_+.
\]
For the upper comparison substitute
\(\Delta(L)\le J_+(L,r)+E_{L,r}\) into the Hölder upper bound and add
the final error. This proves (RF27) for any admissible endpoint grids; no
nesting, shared record, or joint coupling of their Gaussian replacements is
needed. The common comparison object is the original-state \(\Delta\).

On a fixed physical interval with one fixed grid, the inherited path
replacement preserves the entire second-moment trajectory exactly and
controls fixed fourth-moment jets. Hence it controls the cumulant difference
\(\mathcal J-\Delta\) with the same error, proving (RF28). Combining it
with (RF18) gives (RF29). This differentiates neither an adaptive grid nor a
floored radius. The conclusion controls the signed combination
\(6\mathbb EP^2D-\mathbb EP^4-3\mathbb ED^2\), not its individual terms
or the full joint distribution.

## 5. Scope obstructions

The symmetric measure supported on permutations of \((a,a,a,b)\) has a
positive mixed-leg expression at \(f=1_a,h=1_b\), while its two indicated
diagonal expressions vanish. It correctly refutes a general mixed-leg
Hölder inference from entrywise positivity alone, without claiming an Ising
counterexample.

For the finite star, conditioning on opposite observed spins gives center
mean of absolute value \(1/2\), hence conditional variance \(3/4\).
Inverting the displayed upper block of the unconditional covariance gives
\(A^{-1}b=(3/14,5/7)\) and \(b^TA^{-1}b=19/28\). The residual Schur
complement is \(1/4-19/28=-3/7\), exactly the value on the stated signed
direction. This justifies the warning against general pathwise Loewner
domination; it is not used to negate a special theorem for the critical
cubic grid.

For the final scope example, the density
\(u^{\alpha-1}[1+\eta\cos(\omega\log u)]\) is positive for
\(\alpha>0\), \(0<\eta<1\). Its Laplace integral and every derivative
converge at positive inverse scale. Substituting \(v=au\) gives
\[
 a^{-\alpha}\{\Gamma(\alpha)
 +\eta\operatorname{Re}[a^{-i\omega}\Gamma(\alpha+i\omega)]\}.
\]
Continuity at \(\omega=0\) supplies a nonzero complex amplitude for small
positive \(\omega\). The normalized coefficient is bounded away from zero
and is log-periodic. Thus positive Laplace structure and bounded scale jets
allow persistent positive-defect oscillation. This is explicitly an
abstract positive-measure example. It does not satisfy or purport to satisfy
the original lattice DLR problem, and is not a negative solution of the
full target. The limitation drawn from it is appropriately narrow.

## 6. Recorded verification and final assessment

The inspected check identities are:

- `check/check_retained_joint_flow.py`, SHA256
  `143c67a48b15d101476235746c58eb2719593145dff01aab14729be9cb489f51`;
- `check/retained-joint-flow-result.json`, SHA256
  `24d18f3732e785b5d717c0ca44468057f812cacccd1bf17eae30b04937b49037`.

The saved output records **301 exact rational assertions passed**. Inspection
confirmed the ordered-quadruple enumeration, inclusion of repetitions, exact
source-cumulant transform, inverse-scale log-convexity direction, derivative
polynomial comparison against Stirling coefficients, and the two printed
finite obstructions. The checker tests finite algebra and does not claim
critical exponent evidence. No duplicate execution was needed.

The manuscript proves an actual physical-scale comparison and damping of a
nonnegative-source fourth defect, followed by a controlled transfer to a
bulk retained joint functional. These are stronger than comparing two
representations of the same physical time. They still supply neither a
positive limiting defect nor a contraction selecting one retained law.
The stated remaining gaps—pure-power amplitude, full-sequence convergence,
non-Gaussianity, OS reconstruction and full Möbius covariance—are preserved.
Only this new review file was edited for the review assignment.
