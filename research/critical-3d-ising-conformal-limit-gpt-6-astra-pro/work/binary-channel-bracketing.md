# Full microscopic Gaussian information bracketed by binary channels

Research date: 2026-10-03. Baseline: `f3a92a41a2f6c7e82b048273637b4cc7bfa094fb`. The preceding polynomial hierarchy proves that unmodified summation of repeated-index cumulants diverges even on one interacting edge. This note replaces the local channel rather than summing that series. The comparison controls all measurable prediction, not just polynomial or finitely many macroscopic predictors. It does not prove the remaining critical-model information estimate.

## 1. Conventions and the all-coordinate result

Write `B_q` for a binary symmetric channel with squared reliability q in [0,1]: its input and output are signs, and

\[
 \mathbb P(B_q(x)=y)=\frac{1+\sqrt q\,xy}{2}.
 \tag{1}
\]

Thus q is NOT the bit-flip probability; that probability is `(1-sqrt(q))/2`. For any sign vector X, any square-integrable target H jointly distributed with X, and a channel E whose independent randomness is conditionally independent of H given X, put

\[
 \mathcal I_H(E)=\operatorname{Var}(\mathbb E[H\mid E(X)]).
\]

No independence, positivity, spin-flip symmetry, or Ising assumption on the law of X is imposed in this section.

**Theorem 1 (complete Gaussian experiment).** Let independent Gaussian coordinate observations have strengths s_i >= 0:

\[
 Y_i=\sqrt{s_i}X_i+Z_i,\qquad Z_i\stackrel{\rm iid}{\sim}N(0,1).
\]

Define

\[
 q_-(s)=\mathbb E\tanh^2(s+\sqrt{s}Z),\qquad
 q_+(s)=\frac{e^{4s}-1}{e^{4s}+3}.
 \tag{2}
\]

For every finite number of coordinates and every such (X,H),

\[
 \boxed{\mathcal I_H(\otimes_i B_{q_-(s_i)})
 \le\mathcal I_H(Y)
 \le\mathcal I_H(\otimes_i B_{q_+(s_i)}).}
 \tag{3}
\]

There is no factor depending on dimension, no discarded tail event, and no small-strength assumption. The same ordering holds for the covariance matrices of the conditional means of a vector-valued square-integrable target, by applying (3) to every real linear combination.

The coefficients in (2) are optimal among binary symmetric lower and upper comparators required to work for every scalar input prior and every square-integrable target. Optimality concerns this universal comparison, not a prescribed Ising prior. This is an explained-variance (chi-squared/less-noisy) order. It is not a claimed deterministic quantization or Blackwell degradation of Gaussian outputs.

## 2. Exact scalar prediction and optimal endpoints

Let k_+, k_- be the output densities of any binary-input symmetric-output channel, relative to a common dominating measure. Put

\[
 \nu=\frac{k_++k_-}{2},\qquad
 \delta=\frac{k_+-k_-}{k_++k_-},\qquad A=\delta^2.
 \tag{4}
\]

The distribution of delta under the probability measure nu is symmetric and |delta| <= 1. Definitions on zero-density sets do not matter. This formulation includes continuous Gaussian outputs and erasures.

Condition on any other observations O. Write m = E[X|O] and c = Cov(H,X|O) for this binary input coordinate. The channel noise is independent of (H,O) given X. For |m| < 1, binary regression gives

\[
 \mathbb E[H\mid O,Y]-\mathbb E[H\mid O]
 =c\frac{\delta(Y)}{1+m\delta(Y)}.
\]

The conditional output density is `(1+m delta) nu`. Pairing opposite values of delta therefore proves that the conditional increase of explained variance is exactly

\[
 \boxed{c^2 F(m^2),\qquad F(u)=\mathbb E_\nu\frac{A}{1-uA},\quad 0\le u<1.}
 \tag{5}
\]

For a deterministic input c=0 and both gains vanish; the formula is used only on nondegenerate conditional priors. A B_q channel has gain `c^2 q/(1-uq)`.

Define

\[
 r(u)=\frac{F(u)}{1+uF(u)}.
\]

For u < 1 differentiation is justified by bounded A, and

\[
 r'(u)=\frac{F'(u)-F(u)^2}{(1+uF(u))^2}
 =\frac{\operatorname{Var}_\nu(A/(1-uA))}{(1+uF(u))^2}\ge0.
 \tag{6}
\]

Thus the optimal squared reliabilities are

\[
 \boxed{r_- = \mathbb E_\nu A,\qquad
 r_+ = \frac{J}{1+J},\qquad
 J=\mathbb E_\nu\frac{A}{1-A}.}
 \tag{7}
\]

Use r_+=1 when J is infinite. Monotonicity of q/(1-uq) in q, together with (6), proves

\[
 \frac{r_-}{1-ur_-}\le F(u)\le\frac{r_+}{1-ur_+}
 \quad(0\le u<1).
 \tag{8}
\]

The uniform prior u=0 forces every lower comparator to have q <= r_-. Letting u increase to one forces every upper comparator to have q >= r_+. A scalar target H=X witnesses a violation whenever one of these conditions fails. Nonzero conditional variance factors in (5) can be arbitrarily small near a point prior, but they are strictly positive and do not change the ordering. A binary symmetric channel has constant A and makes the two endpoints equal. Any informative erasure channel has J=infinity and requires a perfect binary channel for an all-prior upper comparison.

### Tensorization without an independence assumption on the input

Replace coordinate channels one at a time, conditioning on every other output before each replacement. The marginal law of those other outputs is unchanged. Their conditional prior for X_i may be arbitrarily biased and correlated with the target; (5)--(8) were proved for precisely this situation. Total variance shows that each replacement changes the complete prediction variance in the required direction. This proves product-channel comparisons for arbitrary dependent input coordinates and arbitrary targets. It is not a replacement rule for hidden intermediate nodes followed by a general nonlinear channel: all coordinate outputs are retained in the observation.

## 3. Gaussian integration, bounds and scale preservation

For a scalar Gaussian observation, nu has density

\[
 \nu_s(y)=\frac{\varphi(y-\sqrt{s})+\varphi(y+\sqrt{s})}{2},
 \qquad\delta_s(y)=\tanh(\sqrt{s}\,y).
\]

The lower coefficient in (7) is exactly q_-(s) in (2). For the upper coefficient,

\[
 J_s=\mathbb E_{\nu_s}\sinh^2(\sqrt{s}\,Y)
 =\frac{e^{2s}\cosh(2s)-1}{2}
 =\frac{e^{4s}-1}{4}.
 \tag{9}
\]

The integrand is even, so its expectation can be evaluated with Y= sqrt(s)+Z. Only the elementary Gaussian exponential moment is used. Substitution in (7) gives q_+(s), and tensorization proves Theorem 1.

For a fair scalar input, linear regression on Y supplies the lower bound in

\[
 \frac{s}{1+s}\le q_-(s)\le\min\{s,1\}.
 \tag{10}
\]

For the upper bound, the posterior identity gives `q_-(s)=E tanh(s+sqrt(s)Z)`. Subtract `E tanh(sqrt(s)Z)=0` and use the one-Lipschitz property of tanh. In particular

\[
 q_-(s)=s+O(s^2),\qquad
 q_+(s)=s+s^2-\frac{s^3}{3}+O(s^4).
 \tag{11}
\]

For 0 <= s < 1/4, the elementary bound `exp(4s)<=1/(1-4s)` gives

\[
 q_+(s)\le\frac{s}{1-3s}.
 \tag{12}
\]

The exact bracketing (3), not a per-coordinate approximation subsequently summed over sites, is what permits dimension-free use of (11).

For example, let B_N tend to infinity, let s_N=alpha/B_N for fixed alpha>0, and let the number of observed sites grow arbitrarily fast. Then

\[
 B_Nq_\pm(s_N)\longrightarrow\alpha.
 \tag{13}
\]

No assumption such as `log |D_N| = o(B_N)` is needed. For every fixed epsilon in (0,alpha), for all sufficiently large N,

\[
 \mathcal I_{H_N}(B_{(\alpha-\epsilon)/B_N}^{\otimes D_N})
 \le\mathcal I_{H_N}(Y_{\alpha/B_N})
 \le\mathcal I_{H_N}(B_{(\alpha+\epsilon)/B_N}^{\otimes D_N}).
 \tag{14}
\]

An actual limiting information curve transfers at its continuity points, if existence and continuity have separately been established. Neither is assumed here. Uniform information estimates on a strength interval transfer directly via (3), without either limit assumption.

## 4. An exact resummed feature-space identity

There is a complementary reason that binary channels are natural. For independent symmetric coordinate channels, let delta_i be their local statistics (4), and set q_i = E_nu delta_i^2. For a subset S of the coordinates, write delta_S=product_{i in S}delta_i, q_S=product_{i in S}q_i, and X_S=product_{i in S}X_i. All empty products equal one. Then

\[
 \mathbb E[\delta_S\mid X]=q_SX_S,\qquad
 \mathbb E[\delta_S\delta_T]=q_{S\cup T}\mathbb E X_{S\triangle T},
 \qquad
 \operatorname{Cov}(H,\delta_S)=q_S\operatorname{Cov}(H,X_S).
 \tag{15}
\]

Indeed `E[delta_i|X_i]=q_i X_i` and `E[delta_i^2|X_i]=q_i`; the latter uses symmetry to eliminate the third local moment. Conditional independence then proves (15).

These complete Gram matrices and target covariances agree exactly with those of the features `product_{i in S}(sqrt(q_i) B_{q_i}(X_i))`. In the binary experiment these square-free features span all functions of the outputs. Therefore

\[
 \boxed{\|\operatorname{Proj}_{\mathcal V_{\rm sf}}
       (\mathbb E[H\mid Y]-\mathbb EH)\|_2^2
       =\mathcal I_H(\otimes_i B_{q_i}),}
 \tag{16}
\]

where V_sf is the centered linear span of all delta_S, with no repeated coordinate in S. The same Gram argument applies to any specified collection of subsets. Zero q_i may be removed. At degenerate endpoints the statement holds after quotienting null features, or by limits.

For Gaussian outputs, delta_i=tanh(sqrt(s_i)Y_i). These are bounded, nonlinear local responses, so (16) already resums arbitrarily high Taylor powers at each site. It is nevertheless a LINEAR feature projection. It is not conditioning on all delta_i as a sigma algebra, which would retain the full experiment.

### Why the amplitude information cannot simply be dropped

For each channel, its absolute reliability |delta_i| is independent of (X,H); conditional on these independent amplitude flags, the output signs are binary symmetric channels of the realized squared reliabilities. Thus

\[
 \mathcal I_H(Y)=\mathbb E_{R}\mathcal I_H(\otimes_i B_{R_i^2}).
 \tag{17}
\]

This generally exceeds (16). On an Ising edge with tanh coupling 1/2, take M=sigma_1+sigma_2 and H=M^2-E M^2. At each observed overlap use reliability 0 with probability 11/36 and reliability 3/5 with probability 25/36, retaining the amplitude flags. Both local mean squared reliabilities are 1/4. Exact calculation gives

\[
 \mathcal I_H(Y)=\frac{5625}{158704},\qquad
 \mathcal I_H(B_{1/4}\otimes B_{1/4})=\frac3{85},\qquad
 \text{difference}=\frac{2013}{13489840}>0.
 \tag{18}
\]

The upper comparator (7) handles this amplitude information without discarding rare flags. It is this upper comparison, not an assertion of equality in (16), that controls the complete nonlinear Gaussian experiment.

## 5. Relation to the critical Ising task and evidence

The remaining source-information estimate can now be attacked for a finite binary output alphabet with at most one Fourier index per observed site. Equation (3) transfers any suitable all-coordinate binary bound to Gaussian observations at the same leading inverse-bubble scale. It does not itself supply that binary bound, the required source-profile constants, a full even spectral gap, or any continuum/conformal conclusion. Ordering I_e and I_o separately does not order their difference; no such subtraction is made here.

Channel ordering by chi-squared information and its tensorization have established literature. Makur--Polyanskiy, arXiv:1609.06877v3, Section IV, gives the general chi-squared characterization of less-noisy order. Hirche--Shaya, arXiv:2504.16726v2 (20 May 2026), Lemma II.2 and Theorem III.1, gives the binary symmetric lower extremum at fixed contraction coefficient for finite symmetric-output channels. The lower side of (7) is consistent with that known result and is not asserted novel. The all-prior regression proof, continuous-output endpoint computation, upper endpoint optimality, and feature identity needed here are given explicitly above. No literature-wide novelty claim is made; the primary context is recorded in `input/sources/binary-channel-order.json`.

The standalone checker `checks/check_binary_channel_bracketing.py` uses exact rational mixtures of binary channels, arbitrary dependent priors and signed targets. It compares complete empirical feature Gram matrices with (15), optimal feature prediction with direct binary-output information, and full mixture information with both binary comparators. Scalar tests include almost deterministic priors and the necessary perfect upper comparator for an erasure channel. The Gaussian integral (9) is proved analytically; finite rational substitutions only check the subsequent algebra, not a numerical Gaussian quadrature. See its report and the labeled self-review. No independent-agent or proof-assistant certificate is claimed.
