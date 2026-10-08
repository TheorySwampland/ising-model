# Independent review of two-sided original-pair reweighting

2026-10-08 UTC. Reviewer: new_unit_intake. **Verdict: PASS for the complete frozen PR v1 manuscript, within its stated H-envelope scope. No mandatory mathematical, normalization, limit-order or attribution correction was found.** This is one complete nonauthor review of PR1–PR18, not a new review vote for its adopted P25 theorem.

Reviewed author object: source-pair-reweighting-on-h-scales.md, 13845 bytes, 211 raw LF, 0 CR; SHA256 dd15826880b758d6d8239fcc6367b16e1829e8d6b7734324048b3125aee99b56; Git blob b3467f8c0cd1e6358ab90ff813c07cbc6deb561c. The original author's freeze and source manifest were read and independently matched to their actual bytes. Exact copies, provenance, and the reviewer packet freeze are stored alongside this review.

The author is root. Foundation_audit supplied the forward common-kernel lifting observation. I did not derive PR7–13, supply the forward lifting, propose the candidate's formulas, edit its manuscript, or participate in the candidate proof before this review. Immediately before receiving it I performed only the bounded read-only attribution search preserved in pair-contiguity-dedup. Earlier in this continuation I reviewed PL/CI/PC and authored the separate AC allocation obstruction and a critical-passage note. Those historical roles do not constitute an additional independent vote or a claimed independent primary-source reconstruction here.

No numerical, symbolic, enumeration, simulation or proof-assistant mathematical test was needed or run for this review. All mathematical checks below are analytic reconstructions. The small verification program and JSON in this packet check byte identities only and count as zero mathematical tests.

## 1. Exact theorem and unchanged quantities

The result holds for the prescribed infinite critical cubic free state and full Gaussian source at every scale in one family \(\mathcal H\) satisfying the fixed PR-H envelope. The family may be the already admitted H/SQ family, including the own CIC list as verified by P25. It is not every real scale absent that antecedent, and no new intersection with a proposed Gaussianizing sequence is made.

The original pair prior is

\[
\pi_R(a,b)=w_a w_bG(a-b)/V,\qquad
\rho_R(a)=w_a F_a/V,\qquad \nu_R=\rho_R\otimes\rho_R.
\]

Summing the first expression over \(b\) proves the marginal identity exactly. Positivity of \(w\), the finite-coupling path GKS lower bound on \(G(a-b)\), and \(V>0\) make every pair atom positive, including \(a=b\). Hence the two reciprocal densities really exist at every fixed scale:

\[
t_R=\frac{F_aF_b}{VG(a-b)}=\frac{d\nu_R}{d\pi_R},
\qquad r_R=\frac{VG(a-b)}{F_aF_b}=\frac{d\pi_R}{d\nu_R}.
\]

There is no source or endpoint-separation cutoff in this algebra. The auxiliary prior is explicitly different from the original prior; quantities \(G,F,V\) used later for a capacity are still the original deterministic quantities.

The adopted forward estimate is P25's \(E_\pi t^p\le C_p\) for every fixed finite \(p\ge1\). The new reverse estimate is \(E_\nu r^q\le C_q\) for each fixed \(1\le q<2\); the same calculation gives only \(E_\nu r^2\le C(1+\log(2+R))\). Constants may depend on the fixed envelope, model and exponent, and need not remain bounded as \(q\uparrow2\). Neither endpoint divergence nor sharpness is asserted.

## 2. Upstream P25 interface actually checked

The adopted P25 main has blob dcce50b03e3d44554820b73cd6cbe53f2b8e82dd, and its existing complete review has blob d3f1919d789ad76d3a226295dcee45b41470dcda, both at 78f6b73a64659dce9db4ea8d816ecd09305727e4. The complete 303-LF main was read during the immediately preceding read-only intake and retained without change; its applicable argument was reconstructed for this review. The complete 194-LF existing review was read after receiving PR. Both actual byte strings match PR's source manifest, including the IM author's exact identity in the upstream review.

The required mathematical input is the original-lattice scale-relative bound

\[
G(z)\ge c\lambda_R R^{-3}e^{-C|z|_1/R}.
\]

P25 IM13–18 proves this under exactly PR-H. Its inner shell estimate puts at most one quarter of \(\lambda_R\) inside a sufficiently small fixed multiple of \(R\); its Gaussian tail and outer envelope put at most one quarter outside a sufficiently large fixed multiple. Upper MMS calibrates an axial value from the remaining annulus. The backward envelope bounds the axial value at half a comparable integer distance from above. Thus the ratio of those two axial values is bounded independently of the admitted scale.

For the adopted positive axial moment representation, logarithmic convexity gives the secant lower bound for all larger distances, with slope at worst a constant divided by \(R\). Monotonicity handles shorter distances, and lower MMS gives every lattice displacement. The bounded-real-scale remainder is covered separately by the fixed-coupling path GKS bound. This explains why the input is global in displacement but still restricted to the stated scale family; it is not an estimate on a deleted graph.

The other used P25 inputs also have the correct normalization. Its positive spectral Gaussian convolution upper bound and evenness/cosh lower bound give \(\lambda w_a\le F_a\le\lambda\). Summation gives \(V\asymp\lambda R^3\) and the Gaussian upper/lower bounds on \(\rho\). IM9 is the exact density cancellation above. The exponential covariance lower envelope yields \(t_R(a,b)\le C e^{C|a-b|_1/R}\); Gaussian marginals then pay every fixed forward moment in IM19–21.

These are direct checks of the adopted main's applicable proof interface. The P25 review separately identifies its limited fresh ADC primary reading and its inherited fixed-source construction. I did not reopen the ADC article or claim a new entire-paper audit, reconstruct all critical-current existence ancestors, or audit the other two P25 manuscripts anew for PR. Reading their discussion in the existing review is not such an audit.

## 3. PR7: full-space Gaussian-row lower bound

Retain only \(b\in Q_R=[-R,R]^3\cap\mathbb Z^3\) in the nonnegative sum for \(F_R(a)\). For every such \(b\),

\[
w_b\ge e^{-3/2},\quad
|a-b|_1\le |a|_1+3R,\quad
G(a-b)\ge c\lambda_RR^{-3}
              e^{-C|a|_1/R-3C}.
\]

Since \(|Q_R|\ge cR^3\) uniformly for every real \(R\ge1\), the retained sum is at least \(c_1\lambda_R e^{-C_1|a|_1/R}\). This proves PR7 for all \(a\), not merely those near the source center. Its constants are uniform on the same \(\mathcal H\). Restricting a lower-bound sum does not replace the underlying Gaussian source.

The exponential row lower bound is stronger in distant tails than the already available Gaussian-shaped lower bound \(F_a\ge\lambda w_a\). That distinction is needed for the subsequent reverse moment argument; the manuscript uses the correct one.

## 4. PR8: normalization, diagonal and displacement tails

PR3 and PR7 give

\[
\frac{V_R}{F_R(a)F_R(b)}
\le C R^3\lambda_R^{-1}
   e^{C(|a|_1+|b|_1)/R}.
\]

Inside \(|a-b|_\infty\le R\), multiply by the first PR-H branch to obtain \(C R^{3/2}(1+|a-b|_\infty)^{-3/2}\) times that exponential. Outside, the second branch gives just a constant times the exponential. Their sum is the stated PR8.

This checks the cancellation of \(\lambda_R\), the power of \(R\), the exact \(VG/(F_aF_b)\) density direction and both envelope branches. On the diagonal \(G(0)=1\), the first branch of PR-H is still an assumed true bound, and the regularization \(1+|a-b|_\infty\) retains its finite contribution. No covariance estimate at a different radius or in a deleted graph enters.

## 5. PR9–13: complete double sum and endpoint

Multiply PR8 to power \(q\) by the product marginal upper bound. For \(1<q\le2\), the inequality \((1+s)^q\le2^{q-1}(1+s^q)\) gives PR11 with a nonnegative full-space double sum. The constant can depend on \(q\).

For each endpoint separately,

\[
Cq|a|_1/R\le |a|_2^2/(4R^2)+3C^2q^2.
\]

Thus the surviving Gaussian is precisely
\(e^{-(|a|_2^2+|b|_2^2)/(4R^2)}\).
For \(d=a-b\),

\[
|a|_2^2+|a-d|_2^2
=2|a-d/2|_2^2+|d|_2^2/2.
\]

Summing the shifted Gaussian in \(a\) pays one factor \(CR^3\) and leaves the factor \(e^{-|d|_2^2/(8R^2)}\). This proves the prefactor \(R^{-3}\), denominator \(8R^2\), and exponent \(\alpha=3q/2\) in PR12. The one-dimensional shell proof of the shifted-lattice Gaussian estimate is uniform in the shift and all real \(R\ge1\); a half-integer center causes no additional error.

The term one in PR12 sums to a constant. On \(|d|_\infty>R\), the singular factor \([R/(1+|d|_\infty)]^\alpha\) is at most one, so that whole tail has the same constant bound. On the remaining integer shells, including \(d=0\), the contribution is at most

\[
C R^{\alpha-3}
\sum_{k=0}^{\lfloor R\rfloor}(k+1)^{2-\alpha}.
\]

For \(\alpha<3\), a power-sum integral bound gives at most \(C_\alpha R^{3-\alpha}\) for the sum, and the prefactor cancels it. The diagonal alone contributes \(O(R^{\alpha-3})\), uniformly bounded because \(R\ge1\). At \(\alpha=3\) the prefactor is one and the sum is harmonic, hence \(O(1+\log(2+R))\). This proves both claimed estimates without discarding a tail, a diagonal or noninteger radii.

For \(q=1\), no limiting constant from this calculation is needed: \(E_\nu r=1\) exactly. Tonelli justifies the displacement rearrangement before finiteness is known. The q=2 statement remains an upper estimate only. No numerical approximation or finite lattice sum is needed to justify these analytic bounds.

## 6. PR14: entropy directions

Choose any one fixed \(q\in(1,2)\). Since \(r^q\) is integrable under \(\nu\), the positive part of \(r\log r\) is integrable. Its negative part is bounded pointwise under the probability \(\nu\). Thus \(D(\pi\Vert\nu)\) is well-defined, and Jensen under \(\pi\) gives

\[
E_\pi\log r
\le (q-1)^{-1}\log E_\pi r^{q-1}
=(q-1)^{-1}\log E_\nu r^q.
\]

This is PR14 in the correct direction. The same argument using the adopted forward moment proves the other entropy direction. These are endpoint-prior entropies, with no implicit terminal-history response density.

## 7. PR15–17: common kernels and hidden marks

Let \(K_R(a,b;d\omega)\) be the same probability kernel in both definitions of PR15. For any nonnegative joint test \(f\),

\[
\sum_{a,b}\pi_R(a,b)
 \int f(a,b,\omega)t_R(a,b)\,K_R(a,b;d\omega)
=\sum_{a,b}\nu_R(a,b)
 \int f(a,b,\omega)\,K_R(a,b;d\omega).
\]

This proves the first RN identity. Substitution of \(r_R\) gives the reverse one. All pair atoms are positive, so there is no missing source channel. The proof needs only a probability kernel and countable marks; it requires no regularity or inequality for that kernel.

Under the marked original law, the \(p\)-moment of \(t_R(a,b)\) is exactly its endpoint-prior moment because each kernel has mass one. Under the marked auxiliary law the same holds for \(r_R^q\). Hölder therefore proves PR17 for every event of the entire complete record, including a history-dependent event and any retained independent sampling coins.

The condition that the kernel be identical is essential. A changed source pairing, changed exploration convention, different vacuum coupling, or a conditional resampling would need its own comparison. Dependence of the common kernel on the actual marks and on \(R\) is allowed; the density identities still hold.

For clarity, if \(Y\) is a common measurable retained observation, its forward density is the original-law conditional expectation
\(E_{\mathbb P_R}[t_R(a,b)\mid Y]\).
Its reverse density is the auxiliary-law conditional expectation
\(E_{\widetilde{\mathbb P}_R}[r_R(a,b)\mid Y]\).
The conditional expectations are under different measures. Conditional Jensen gives the corresponding positive-moment bounds and convexity of \(x\log x\) gives the entropy contractions. The author correctly avoids identifying a hidden-mark density with the unrevealed endpoint function, or with a conditional expectation under the wrong law.

These facts give the claimed event inequalities on every common measurable pushforward. They do not require that source marks can be reconstructed from the observation, and repeated-source cancellations do not create a support exception.

## 8. Fixed finite products and actual-law passage

For a fixed number \(m\) of pairs, the marked density is \(\prod_{j=1}^m t_R(a_j,b_j)\), with the reverse product likewise. Its moment factors under the product *prior*, regardless of whether the common conditional experiment subsequently couples the different current families. Thus the constants are finite for each fixed \(m,p,q\), with no claimed uniformity for \(m\to\infty\). Coincidences between physical labels of different pairs remain included.

The construction is directly on the already existing fixed-source critical kernels. At fixed \(R\), a countable mixture of probability kernels with the normalized priors \(\pi_R\) or \(\nu_R\) is a probability law. Finite mark cutoffs approximate either mixture with total mass error bounded by its omitted prior mass. In particular \(\nu_R\)'s error is bounded by the sum of the two marginal tails, and PR4 makes those tails summable at every fixed \(R\).

No new uniform-in-source or uniform-in-\(R\) whole-current total-variation exhaustion is needed to justify this mixture. If one starts from finite free graphs, the inherited order remains fixed labels, free outer exhaustion, then full-source mixing at the fixed scale. Only after the actual infinite-state law is identified are the uniform PR-H estimates used along the scale family. This matches the author's stated passage and does not silently strengthen the upstream current convergence.

## 9. PR18 and what the result does not transfer

For a common bounded observable \(0\le U\le1\), Hölder followed by \(U^{p/(p-1)}\le U\) proves the forward PR18 inequality. The reverse uses \(q\) in the same way. Therefore any sequence of bounded observables has expectation tending to zero under one of the two common-kernel ensembles exactly when it does under the other. A fixed positive lower bound in one direction yields a fixed positive lower bound in the other after the indicated power inversion. These are valid quantitative mutual-contiguity statements; they do not pay a positive expectation that is unknown in both ensembles.

In particular, capacities can be used only as the same function of a record with the same original \(G,F_R,V_R\) normalization. No source renormalization after the prior change is licensed. The powers in PR18 need not preserve a linear \(O(\delta_R)\) rate.

Under the auxiliary product prior, re-pairing the \(2m\) independent \(\rho_R\) labels preserves their prior distribution. It does not preserve the kernel sourced at the original pairing. The manuscript explicitly retains that distinction and does not obtain an augmented/native collision or capacity comparison from exchangeability of marks alone.

PR17's whole-record scope is also compatible with P25's late-height warning. Here the RN density is a function of the initial marks alone because the current kernel is unchanged. A response-selected experiment instead inserts an additional history-dependent density or changes the conditional kernel. No estimate for that extra density follows merely from PR6/PR9. Thus the new theorem does not covertly claim P25's unpaid late response moment, retained-energy capture or a positive Binder floor.

## 10. Attribution, exact evidence and conclusion

The mathematical division of credit is accurate: P25 supplies the forward density/moments and exponential covariance lower envelope; root supplies PR7–13; foundation_audit's forward common-kernel observation is an author-side input. PR14–18 are elementary consequences with that contribution retained. The preceding bounded source intake found no already stated reverse or same-kernel contiguity theorem in its explicit scope, but neither the author nor this review claims all-repository or external literature priority.

The reviewer checked the complete candidate, complete author source manifest and freeze, actual source bytes, and the two P25 objects at their stated reading depth. The byte-verification report identifies each object and its origin; the packet preserves the candidate and source text so future migration need not rely on old scratch paths. The author's proof, existing source objects and all earlier frozen AC/PL/CI/PC files were not modified.

**Final verdict: PASS.** The result gives two-sided quantitative comparison of the specified endpoint priors and their common-kernel complete-record ensembles on the same H-envelope scales. It leaves the source-pairing kernel comparison, any actual positive mean capacity/capture input, late response-weighted control, and the original full non-Gaussian conformal-limit problem unresolved.
