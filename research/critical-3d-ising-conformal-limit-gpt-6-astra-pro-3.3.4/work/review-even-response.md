# Independent review of actual-boundary even response

Date: 2026-10-07. Reviewed artifact: [even-response.md](even-response.md). Reviewer: the scale-transfer research thread. This review adds only the present file; the source note, checkers, previous batch files, and canonical indexes were not edited.

## Verdict and precise scope

The mathematical results pass independent review. The general finite-graph loss decomposition and its explicit odd-to-even response bound are correct. The mixed-sign five-spin example has the claimed positive boundary probability. For an actual reflection plane in the nearest-neighbor critical three-dimensional model, the conditional-kernel construction justifies the exact infinite-half-space reflection identity and hence the quadratic response estimate. The final §6.4 also correctly obtains an all-scale geometric decay estimate for fixed smooth block shapes. The symmetric-tensor argument gives the Gram comparison in the stated direction, so the proof correctly stops before a strict four-point deficit.

One wording clarification was sent to the author and incorporated: the two unproved candidates in §8 are listed as separate candidates, because the note does not establish an ordering between \(\operatorname{Var}(m_1m_2)\) and \(r_1r_2+R^2\). This did not affect any proved statement or calculation. The review below treats neither candidate as an available inequality.

## 1. Actual boundary measure and exact covariance loss

The boundary marginal and replicated weight in (1.2)--(1.3) have the correct factors. Conditional independence of the two interior samples contributes \(Z_D(\tau)^{-2}\), whereas the original boundary marginal contains one \(Z_D(\tau)\). Thus one inverse factor remains in the joint weight. None of the subsequent general-domain proof requires this corrected joint measure to be ferromagnetic.

Given a boundary configuration, the induced model on \(D\) retains its nonnegative pair couplings, but its field can have either sign. Conditional FKG therefore gives \(c(\tau)\ge0\). The actual content of DSS Corollary 1.3 is sufficient for the other direction:

\[
 \operatorname{Cov}_{D,h}(\sigma_x,\sigma_y)
 \le \langle\sigma_x\sigma_y\rangle_{D,0}^{\mathrm{free}}
 \qquad\text{for arbitrary mixed-sign }h.
\]

Multiplication by the nonnegative weights gives \(c(\tau)\le c_0\), including overlapping supports and repeated indices. The graph used on the right is the induced internal graph, with the fixed boundary vertices removed. This is the correct free-boundary interpretation of DSS, rather than a zero-field measure on the original larger graph with those vertices still present.

Adding independent outside spins and then switching on the missing nonnegative couplings proves \(C\ge c_0\) by zero-field GKS. Total covariance gives exactly

\[
 C=c_0-\delta+R,
 \qquad\delta=R-(C-c_0).
\]

In particular \(0\le\delta\le R\); the nonnegativity of \(R\) can already be deduced here and need not be assumed from an unproved property of the boundary marginal. Cauchy--Schwarz gives \(R\le\sqrt{r_1r_2}\) and \(C\le\sqrt{V_1V_2}\).

Writing \(Y=m_1m_2\), direct centering yields

\[
 u=(Y-R)-(d-\delta),\qquad
 \operatorname{Var}d\le\delta(c_0-\delta).
\]

The second assertion follows from \(d^2\le c_0d\). The displayed variance identity and square-root triangle bound in the manuscript therefore have the correct signs and constants. The additional first-moment bound follows from

\[
 \mathbb E|Y-R|\le2\mathbb E|Y|,
 \quad \mathbb E|d-\delta|\le2\delta,
 \quad \delta\le R\le\sqrt{r_1r_2}.
\]

Degenerate cases cause no division problem: if an original \(V_i=0\), its variable vanishes almost surely; if \(c_0=0\), then \(c=d=\delta=0\).

## 2. Explicit theta-log estimate

The unconditional zero-field GHS bound is used only for nonnegative weighted spin sums. Conditional Jensen transfers its exponential-moment bound to each conditional mean \(m_i\), averaged over the actual boundary law. It does not assert a GHS inequality within a mixed-sign conditioned state.

For \(Z=|m_1m_2|/\sqrt{V_1V_2}\), Cauchy--Schwarz gives \(\mathbb EZ\le\theta\). The union bound and the two sub-Gaussian marginal tails give \(\mathbb P(Z>z)\le4e^{-z/2}\), without independence. Independently evaluating the tail integral gives

\[
 \int_L^\infty4(2z-L)e^{-z/2}\,dz
       =(8L+32)e^{-L/2}.
\]

For \(L=2\log(4/\theta)\), the sum of this term and \(L\theta\) is precisely

\[
 \theta\,[6\log(4/\theta)+8].
\]

Thus the constants in (3.5) are correct. Moreover

\[
 \operatorname{Var}d\le c_0\delta
       \le\sqrt{V_1V_2}\,\sqrt{r_1r_2}
       =V_1V_2\theta.
\]

The square-root triangle bound gives the second alternative in (3.2). The first follows separately from conditional Jensen and the original weighted Lebowitz inequality. No comparison of power-series coefficients in an exponential-moment inequality is used.

If \(\theta=0\), one conditional mean vanishes almost surely, hence \(Y=R=0\). Since \(0\le\delta\le R\) and \(d\ge0\), also \(\delta=d=0\), and \(u=0\). This establishes the endpoint rather than merely interpreting a limiting expression.

The stated infinite-volume extension of the general theorem keeps \(D,B\) and the supports fixed. The conditional functions are then bounded functions of finitely many boundary spins and are independent of the surrounding volume. Local weak convergence suffices. This statement does not implicitly extend to an increasing conditioning sigma algebra.

## 3. Exact finite examples

For the chain \(u-a-b-c-v\), introduce independent zero-field edge variables with means \(s,t,t,s\). Conditional on \(\sigma_u=+1,\sigma_v=-1\), their product is \(-1\). For a product \(E_I\) of a subset of edges, its conditional mean is

\[
 \mathbb E[E_I\mid E_{\mathrm{all}}=-1]
   =\frac{\prod_{i\in I}t_i-\prod_{i\notin I}t_i}
          {1-s^2t^2}.
\]

Applying this to the first edge, the first two edges, and the second edge reproduces every mean and correlation in (4.2). The endpoint event has probability \((1-s^2t^2)/4\). At \(s=t=1/2\), the values \(m_a=2/5,m_b=0,c=2/5,d=1/10\) and probability \(15/64\) are exact. This disproves the pointwise loss bound on an event of positive probability, while leaving the proved averaged inequality intact.

The two independent edges in (8.2) give independent fair boundary spins, so \(Q=t^2s^2=r_ar_b\) directly. For the \(N\)-edge example in (8.3), conditional independence yields

\[
 \mathbb E[M^2\mid\tau]
   =N(1-t^2)+t^2\Big(\sum_{j=1}^N\tau_j\Big)^2.
\]

The independent signs satisfy \(\mathbb E(\sum\tau_j)^4=3N^2-2N\). Consequently \(r=Nt^2\) and \(Q=2N(N-1)t^4\), as stated. Both calibrations concern the broader finite ferromagnetic graph class. Neither is a counterexample to a strict gain specific to the full critical cubic model.

## 4. Finite reflection geometry

The hypotheses that the reflection fixes the separator pointwise and that no edge directly connects the two open halves are sufficient. Conditional on the separator, the original finite graph factors into two reflected copies, with boundary weight proportional to \(\psi_BZ_D^2\). This proves (5.1) without adding a replica or changing the marginal boundary law.

Expanding \(M_1M_2\vartheta M_1\vartheta M_2\) with nonnegative coefficients and applying the original graph's Lebowitz inequality gives exactly

\[
 Q\le r_1r_2+R^2\le2r_1r_2.
\]

The subtracted pairing is \(C^2\), because reflection preserves the within-half expectation. The two other pairings are respectively \(r_1r_2\) and \(R^2\). Repeated indices within one half cause no exception to Lebowitz. The resulting normalized bound is \(2\theta^2\), with the manuscript's definition of \(\theta\).

## 5. Infinite half-space: uniform kernels before conditional identities

The crucial extra target input is critical plus magnetization zero. The author PDF of ADS was opened: its Corollaries 1.4--1.5 and the immediately preceding nearest-neighbor example supply this conclusion in dimension three. No exponent or quantitative magnetization rate is supplied or used.

For the finite half-box \(D_N\), the fixed plane contributes an arbitrary field \(g(\tau)\); the remaining all-plus outer boundary contributes a nonnegative field \(h_N\). Every other fixed, partially free, or mixed outer boundary gives a field between \(-h_N\) and \(h_N\). DSS Theorem 1.1 therefore gives the spinwise gap

\[
 m_x(g+h_N)-m_x(g-h_N)\le2m_x(h_N).
\]

To compare the last quantity with the full plus box, start with the half-box at nonnegative field \(h_N\), add the missing vertices independently, and switch on their nonnegative edges and full-box plus boundary fields. On the old half-box vertices the retained outside fields are exactly those of the full plus box. Positive-field GKS thus gives \(m_x(h_N)\le a_N(x)\). For every fixed \(x\), \(a_N(x)\to0\).

The common monotone coupling described in the manuscript is valid even if the two intermediate boundary choices are not ordered with respect to each other. Both are kept between one lower and one upper chain using the same updates. In a stationary coupling, the probability that the extreme chains disagree at \(x\) is half their magnetization difference, hence at most \(a_N(x)\). A union bound on the fixed support \(S\) and the oscillation bound \(2\|F\|_\infty\) give precisely (6.5). There is no extra factor from comparing two separately constructed couplings, and \(F\) need not be increasing.

Conditioning the larger half-box on the exterior of \(D_k\) leaves the same plane configuration and an allowed intermediate boundary on every remaining face. Consequently (6.6) is uniform in the entire plane configuration and in all \(N\ge k\). This proves uniform convergence of the cylinder kernels \(p_N^F\) on the complete plane configuration space.

For the target infinite-volume measure, finite DLR on \(D_k\) yields (6.7). The full plane is contained in \(D_k^c\), so the tower property gives the plane conditional expectation after uniform convergence. For an arbitrary bounded \(H\) measurable outside \(H_+\), \(H\) is measurable outside every \(D_k\); multiplying (6.7) by \(H\) and integrating gives (6.9). Thus the whole-half-space conditional expectation is a function only of the plane. No reverse-martingale identification of a tail sigma algebra and no interchange of growing boundary conditioning with volume limits is needed.

Finally \(\vartheta G\) is outside-half-space measurable. Reflection invariance, together with the fact that every plane spin is fixed by reflection, gives

\[
 \mathbb E[\vartheta G\mid\sigma_B]
       =\mathbb E[G\mid\sigma_B]\quad\text{almost surely}.
\]

This proves (6.10). Local free-volume limits pass Lebowitz to every fixed finite choice of the blocks, completing the quadratic bound. The proof is uniform in all plane configurations for each fixed support, but supplies no decay rate when the support grows with the outer box. The manuscript explicitly preserves that distinction.

### All-scale fixed-shape consequence in the final §6.4

The added quantitative corollary uses the exact reflection identity after it has been established, so it does not need a rate for the half-space kernel convergence. Integer translation invariance moves the block center \(a_i\) to zero. Its reflection then has fixed shape \(f_i^\vartheta(u)=f_i(\vartheta u)\) and relative center

\[
 v_i=(\vartheta a_i-a_i)/\ell,
 \qquad \|v_i\|_\infty=2a_{i,1}/\ell\ge2R/\ell.
\]

This translation and sign of the relative center agree with the convention in the absolute-weight covariance \(B_\ell\). The previously independently reviewed all-translation bound in [clustering.md](clustering.md) therefore yields

\[
 r_i/\Gamma_\ell^2
   \le Cq_5(f_i)q_5(f_i^\vartheta)/(1+\|v_i\|_\infty)
   \le C_{f_i}\ell/R.
\]

Reflection preserves the supremum norm used in \(q_5\), so these constants depend only on the original fixed shapes. The positive-probe variance lower bound in [variance-field.md](variance-field.md) is also independent of the integer block center. Its proof puts an integer cube in a positive core of the smooth probe, then compares that smaller cube's variance with \(\Gamma_\ell^2\) by a fixed finite tiling. Thus it supplies \(V_i/\Gamma_\ell^2\ge c_{f_i}>0\) for every sufficiently large integer \(\ell\), without any regular-scale selection or exponent assumption.

Dividing the preceding two inequalities and applying the exact quadratic reflection estimate proves both statements of (6.12). A fixed sufficiently large support-dependent constant in \(R\ge C_f\ell\) ensures that the sampled supports lie strictly in the open half-space. The stated threshold \(\ell_0\) correctly excludes the possibility that a small observation scale has not sampled the positive smooth core at all.

This is an unconditional upper bound for the actual plane response at all sufficiently large integer block scales. It is compatible with allowing \(\ell/R\to0\). It is neither an all-scale lower bound for correlations of separated blocks nor a strict normalized four-point deficit.

## 6. Gram obstruction and the remaining four-point gap

The form \(K(F,G)=\mathbb E[F\vartheta G]\) is positive semidefinite on real linear observables because it equals the \(L^2\) inner product of their actual plane conditional means. After quotienting its null space, the symmetric tensor vectors

\[
 T_{ij}=\frac{v_i\otimes v_j+v_j\otimes v_i}{\sqrt2}
\]

obey

\[
 \|T_{12}\|^2=r_1r_2+R_{12}^2,
 \qquad \langle T_{12},T_{34}\rangle=W_{AB}.
\]

All factors of two agree. Tensor Cauchy--Schwarz proves \(W_{AB}^2\le W_A^\vartheta W_B^\vartheta\), not the opposite comparison. Therefore the conditional Cauchy--Schwarz and reflection Lebowitz upper bound alone cannot give a strict multiplicative improvement relative to \(W_{AB}\). The ratio in (7.3) is at least one before any genuine reflection deficits are inserted, whenever its denominators are positive.

The statement is an obstruction to this particular inference, not a theorem excluding additional geometric information or a strict target-model deficit. The general-domain quadratic candidates remain unproved. The positive cross-block Wick bounds in [block-correlation.md](block-correlation.md) do not by themselves change this Gram direction or supply the missing numerator gain.

## Sources and verification boundary

- [DSS, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3): Theorem 1.1, equation (1.3), and Corollary 1.3, including its free induced-domain boundary interpretation, were independently opened and checked. Its mixed-sign comparison does not assert monotonicity along a mixed-sign field ray.
- [ADS, author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf): Corollaries 1.4--1.5 and the nearest-neighbor application were independently opened and checked for the needed \(m^+(\beta_c)=0\) input.
- The GHS and weighted Lebowitz input lemmas were independently reviewed in earlier frozen batch reviews. Every new algebraic, conditioning, coupling, and Hilbert-space step used here is checked above.

No numerical checker was run: the finite examples were independently derived exactly from edge variables, and the infinite-volume conclusions require the analytic uniform-kernel argument. Finite sample observations concerning the two unresolved candidates are not treated as evidence for a universal inequality. This review, including the final §6.4 addition, is complete and frozen; no change to a proved assertion was required.
