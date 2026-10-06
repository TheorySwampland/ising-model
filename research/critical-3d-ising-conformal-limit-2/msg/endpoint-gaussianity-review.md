# Endpoint Gaussianity adoption audit

Date: 2026-10-06. This is a fresh independent analytic audit of the following old-pro-unit files at commit \(\texttt{4f7591a97d75f42cfaecf7561740dfea227d8fd7}\), inspected from repository head \(\texttt{de24e2cab4a085f0d1ef0c65f82c70fc41c64ffb}\):

* [Conditional endpoint Gaussianity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/bubble-marginal-endpoint-gaussianity.md), all sections and equations (1)–(31).
* [Lee–Yang fourth-defect repair](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md), all sections and equations (1)–(8).
* [Endpoint tightness and Gaussian alternative](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md), all sections and equations (1)–(22).

**Verdict: pass for adoption with the stated hypotheses.** The separated fourth-point estimate, its repaired all-order consequence, the one-smear characterization, and the Gaussian alternative follow from the written arguments and the scoped primary inputs. A harmless boundary wording issue in the local-annulus argument is clarified below; no estimate or theorem requires correction. This audit does not certify a literature-priority claim.

The main argument was reconstructed independently, with separate reviews of the constrained switch and local-annulus geometry, primary current inputs, Lee–Yang repair, and Schwartz tightness deduction. The old self-reviews and finite computations were not substituted for analytic verification. No historical checker was replayed and no old-unit file was modified.

## Source and state

The state is the prescribed infinite-volume critical free Ising state on \(\mathbb Z^3\), throughout. The hypothesis

\[
 c_-(1+|x|)^{-3/2}\le G(x)\le c_+(1+|x|)^{-3/2}
 \tag{H}
\]

is retained as a condition of the multiscale theorem. The later alternative derives it from an all-scale upper bound; neither note establishes that the actual model satisfies that bound.

The imports from [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) have the needed scope. Appendix A's one- and two-visit statements and deterministic-set source comparison are finite switching and GKS arguments. The backbone is the standard canonically ordered source path in the **odd-current edges**, with its associated exploration depletion; an arbitrary path in the full support cannot replace it. The input used at (4.21)–(4.22), printed page 18, concerns connectivity in the sourced-plus-sourceless union **avoiding the backbone vertices**. Conditional depletion and mixed switching bound that probability by the original two-point function squared. It does not assert that subtracting a backbone leaves an unrestricted ordinary current, or that arbitrary current-support events are monotone. The annular-covering lemma is dimension independent.

The dimension-three estimates are supplied in the project proof. Neither ADC's four-dimensional limiting theorem nor its dimension-restricted mixing theorem is imported. Source changes use only a hit event for a fixed deterministic set, followed by complementation for the corresponding missed-set event.

Whole-component passages are legitimate. For fixed sources \(a,b\), the one-visit formula and (H) bound the probability that the marked augmented component hits a remote sphere of radius \(R\) by \(C_{a,b}R^{-1}\). Hence that component is finite almost surely. A single-current component is contained in an augmented one. Switching identifies the total support of currents with sources \(ux,uy\) with the \(xy,\varnothing\) support conditioned on the positive-probability event that its marked component contains \(u\). This also gives finiteness for the components used after insertion, including coincident source labels.

The proof fixes all source locations and insertion bands before sending the outer free box to infinity. Finite-source correlations converge; positive denominator limits and GKS domination of numerators suffice. It does not impose (H) uniformly on finite-box correlations or exchange a growing-source limit with exhaustion.

## Gradient and source mixing

The additive gradient reconstruction is valid. Applying the positive transfer spectrum to \(\delta_0+\delta_z\) and \(\delta_0-\delta_z\) gives positive moment representations for \(u_n+v_n\) and \(u_n-v_n\), respectively. Their finite masses permit passage to criticality on the compact spectral interval \([0,1]\). Thus

\[
 |v_{n+1}-v_n|\le u_n-u_{n+1}
 \le \frac2n u_{\lfloor n/2\rfloor}.
\]

The MMS two-reflection comparison supplies the other coordinate directions. Telescoping and the lower half of (H) then prove the relative gradient bound (10). This argument does not assume that the individual off-axis sequence \(v_n\) has a positive spectral measure.

The sphere counts in three dimensions give \(Cr^2/R\) for both a wide sourceless crossing and an ordered backbone excursion to radius \(R\) followed by return to \(r\). These are the powers used in the subsequent failure estimates.

For the concentrated insertion \(Z\), the first visit formula gives \(\mathbb EZ=1+O(M/|x|)\). In its second moment, the forward chain for annuli \(j<k-1\) is the product \(G(v)G(w)\) up to the relative-gradient error. The reverse chain has relative size \(O(2^{p(j-k)})\); the other separation error is \(O(2^{j-k})\). The diagonal and adjacent annuli have bounded normalized sums by the susceptibility bound. Summing these errors gives \(\mathbb E(Z-1)^2\le C/\log n\), including repeated visits.

The constrained switch in (17) is an exact link-color involution. At fixed total multigraph, choose a witness subcurrent with boundary \(\{x,v\}\), zero inner record, and full outer record. Toggling its fixed edge copies changes the two source sets correctly, preserves the red inner record, and sends the old red outer record to the new blue current. The witness depends only on the total, so the map is indeed an involution with the same allocation weight.

The sufficient split-source event has an explicit witness: retain complete first-current components meeting the outer region and complete second-current components meeting the insertion-exterior region. Absence of the stated crossings ensures that the first retained part is sourceless, the second retains both sources \(v,x\), and neither part reaches the inner observation cube. Together they contain every outer edge. Conditional on a single current's marked component, its complement is a free sourceless current on the induced complement. This gives the displayed bound

\[
 \mathbb P^{0v,vx}(H_v^c)
 \le C(M^2/R+n^2/m).
\]

The bad-event error is transported with its insertion weight by ordinary switching. No claim that \(H_v\) is typical under an unweighted original source law is needed. Consequently the finite-volume identities pass to the mixture estimate (19) before \(H_v\) itself needs an infinite-volume definition.

Both removal-of-mixture applications satisfy the required power separations. The resulting estimate is uniform in the inner and outer events, so cylinder approximation extends it to the corresponding sigma-fields. Sourceless mixing follows from exchanging colors on total components meeting the inner region. The four-current version requires only rectangle mixing: condition on the other records and replace one current's joint inner/outer law at a time. Each replacement is bounded by the scalar mixing estimate. No total-variation estimate is silently assumed.

## Local intersection and accumulation

For the two independent marked augmented components, the middle-annulus intersection count has mean comparable to \(\log(M/m)\). Squaring the two-chain upper bound and summing gives a second moment bounded by \(CB_MB_{2M}\). The selected powers make these orders comparable, so the second-moment inequality supplies a probability bounded away from zero.

The conversion to a local crossing event is valid. Outside the two backbone return events, every backbone visit with radius between \(n\) and \(N\) belongs to one segment contained in the larger annulus \(\operatorname{Ann}(a,b)\). A path from a counted middle vertex to its first backbone hit cannot attach at a radius strictly below \(n\) or strictly above \(N\), or leave the intermediate annulus before attaching, without producing one of the excluded backbone-avoiding crossings. An attachment exactly on \(\partial\Lambda_n\) or \(\partial\Lambda_N\) is allowed and already joins that same segment. This is the precise interpretation of the source note's sentence “cannot attach inside \(\Lambda_n\) or beyond \(\Lambda_N\).” It leaves the local-crossing conclusion unchanged.

Any additional local crossing component would cross the inner intermediate annulus without meeting that backbone segment, again giving an excluded event. The four failure probabilities have the displayed total

\[
 C(a^{-2}+a^{-8}+a^{-64}+a^{256-4096}),
\]

which tends to zero. Thus the local event is measurable in exactly the annulus used for decoupling, and its probability has the claimed uniform positive lower bound.

For even annulus indices, the smaller events are inner-measurable at \(\ell_{s-1}\), while the final event is outer-measurable at \(\ell_s=\ell_{s-1}^{4096}\). The mixing error is \(O(4096^{-(s-1)/2}/\sqrt{\log\ell_0})\). Since \(s\ge2|S|\), one choice of sufficiently large \(\ell_0\) makes the induction work for every finite index set \(S\).

The source comparison in (25) is applied to the event of missing a deterministic **union** of annuli. Its direction follows by complementing the permitted hit comparison. The entropy bound on missed subsets then proves (26); it does not require stochastic domination of annular counts.

For each inserted \(u\), one endpoint of each original pair is at least \(L/2\) from \(u\), so the far-source hypotheses hold after relabeling. Switching preserves the two total supports and therefore the exact components occurring in \(M_u\). The covering lemma controls small nonempty intersections, while their first moment controls large ones. This proves (28). Since \(k=(\log\log L)/\log4096+O(1)\), both exponentially small factors give a strictly positive logarithmic improvement. The four-propagator sum has an integrable \(|u|^{-6}\) tail.

## Smearing and the all-order repair

At the endpoint, \(V_N\asymp N^{9/2}\), and both the near and far portions of \(\sum_uF_N(u)^4\) are \(O(N^9)\). For a close source pair, using the other pairing in the fourth-point bound gives \(O(N^6\ell^3)\), including repeated labels. Dividing by \(V_N^2\) gives \(O((\ell/N)^3)\). Thus \(\ell=\lfloor\sqrt N\rfloor\) separates the collision error from the logarithmic gain.

The replacement for the literal upper expression ADC (6.44) is valid. Ordinary weighted Ising Lee–Yang is stated in [Newman–Wu, Section 1](https://arxiv.org/html/1708.08820). For a bounded symmetric source, paired Hadamard factorization gives

\[
 L(z)=\prod_j(1+r_jz^2),\qquad
 \sum_jr_j=v/2,\qquad
 \sum_jr_j^2=d/12.
\]

There is no quadratic exponential factor in this bounded case. Telescoping finite products and then passing coefficientwise gives

\[
 0\preceq e^{vz^2/2}-L(z)
 \preceq \frac d{24}z^4e^{vz^2/2}.
\]

The resulting coefficient is exactly \(\binom{2k}{4}(2k-5)!!\,d\,v^{k-2}\). The constant \(1/24\) is fixed by the fourth coefficient. The repeated-spin and distinct-path witnesses against the discarded formula also check, but no part of the repaired proof depends on that formula.

Ordinary pointwise Wick domination has its own valid switching induction. Labelled occurrences are retained even when parity sources cancel. The first marked component contains an even number \(m_C\ge2\) of such labels, giving the factor \(m_C-1\ge1\). Therefore the Wick-deficit kernel has nonnegative entries, and absolute values of signed or complex source coefficients are bounded by a positive envelope. Signed-source Lee–Yang or a sign rule for mixed cumulants is not needed.

Fixed summable sources are uniformly bounded random variables under truncation and free-box exhaustion. Consequently the source inequalities pass by dominated convergence, or by locally uniform convergence of their entire transforms. This covers the polynomial envelopes used in the extension.

## Tightness and the Gaussian alternative

For one fixed nonzero nonnegative compact smooth test, the Wick fourth-moment bound and Paley–Zygmund give probability at least \(1/12\) above the scale \(\sqrt{\operatorname{Var}/2}\). Thus all-integer-scale tightness is equivalent to bounded variance. A positive plateau and MMS give the axial upper bound; susceptibility shell sums give the stated equivalence with \(\sup_n\chi_n/n^{3/2}<\infty\). These arguments do not convert tightness along only one chosen subsequence into an all-scale bound.

The upper bound implies its matching lower bound by the exact critical \(d=3\) specialization of [Duminil-Copin–Panis, Theorem 1.3, equation (1.13)](https://arxiv.org/html/2404.05700v2). Its sharp length is infinite at criticality. Under the upper envelope, both denominator terms are \(O(n^{3/2})\). MMS and positivity at finitely many remaining sites give (H). This use of the theorem neither assumes an existing logarithmic exponent nor substitutes its \(d\ge4\) corollary.

The polynomial-envelope convolution estimate keeps the remote tail and is valid for all real \(N\ge1\). It bounds the envelope variance and every signed Schwartz moment by a continuous Schwartz seminorm. Applying the separated estimate with that envelope, and handling the six collision sets by the other pairing, gives \(d_{N,m}=O((\log N)^{-\gamma})\). The repaired coefficient inequality proves both the fixed mixed-moment estimate and the entire-transform bound (17), with the actual \(N\)-dependent covariance.

The common second-moment seminorm bound gives equicontinuity of the characteristic functionals. [Biermé–Durieu–Wang, Lemma 5.2 and Theorem 2.3](https://arxiv.org/html/1706.09326v1) supply strong-Schwartz-dual tightness and the corresponding Lévy convergence statement. Uniform higher moments justify every covariance and mixed-moment passage along a convergent subsequence. The transform bound identifies each limit as centered Gaussian; the lower envelope gives a positive variance for a fixed positive test, so the endpoint-normalized limit is nonzero.

For arbitrary deterministic positive scalar normalizations, tightness of the same positive test and its lower endpoint variance bound force the relative scalar factors \(a_j=b_jN_j^{9/4}\) to remain bounded. The uniform moments and vanishing Wick errors therefore persist. Every convergent distribution-valued sequence of this form has a Gaussian limit, possibly zero, with convergence of all fixed Schwartz mixed moments. Convergence of the factors \(a_j\) is unnecessary.

The covariance proviso is essential to the stated conclusion: the proofs establish full endpoint field-law convergence if and only if all smeared covariances converge. The positive massive-field mixture in Section 5 of the alternative is a valid diagnostic. Its Gamma integral, positive Fourier multiplier, reflected quadratic form, and two log-periodic subsequences check. It is not asserted to be an Ising example.

## Adopted consequence

The following conclusions can be used in this unit:

* Under (H), the separated fourth-point function has a logarithmic improvement over the tree bound, and fixed endpoint-normalized Schwartz mixed moments approach their Wick expressions.
* For the specified model, an all-scale axial upper bound of order \(n^{-3/2}\), a matching susceptibility upper bound, and all-scale tightness of one fixed nonzero positive compact smear at normalization \(N^{-9/4}\) are equivalent. Each implies (H).
* Under those conditions, the endpoint-normalized field family is tight in the strong Schwartz dual and every subsequential limit is a nonzero centered Gaussian field. Every convergent sequence using any deterministic positive scalar normalization is Gaussian, possibly zero.
* The exact non-Gaussian pure-power target is impossible at \(\Delta_\sigma=3/4\). Together with the inherited bubble obstruction above that value, its necessary interval is
    \[
    \boxed{\frac12<\Delta_\sigma<\frac34.}
    \]

The stronger endpoint contradiction uses full law convergence and non-Gaussianity; it does not need the target's separate moment-convergence or normalized two-point requirements. It does not exclude the original existential target on the remaining interval, establish the upper envelope for the actual model, or prove a non-Gaussian limit there. Unbounded slowly varying factors and bounds valid only on selected scales remain outside the envelope hypothesis.

For reproducibility, the SHA-256 digests of the three inspected files, in the order listed at the start, are \(\texttt{5e98f71f61516741431d23f06ff13fe814970ba8f5846664010e3176f732f6d4}\), \(\texttt{3b2042fcc5e34c81da71d91ca5848ff0041eec268aa414f0c17e3d0f3373683f}\), and \(\texttt{a9c4047f41d5bfa6321a098e151e548379dc43b59cd3f00bea7247517c856ef7}\).
