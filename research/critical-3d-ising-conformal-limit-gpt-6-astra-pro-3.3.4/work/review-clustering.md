# Independent review of the field-clustering proof

Date: 2026-10-07. Reviewer: the scale-transfer research thread. Reviewed artifact: [clustering.md](clustering.md), in its complete form including full-test Schwinger clustering and the conditional fixed-pure-power consequence. Only this review file was added; the source manuscript and earlier batch files were not edited.

## Verdict and scope

The proof passes independent mathematical review. For every variance-normalized field limit constructed in [variance-field.md](variance-field.md), it proves decay of translated two-point covariances, mixing of all square-integrable field observables, and distributional Schwinger clustering. The prelimit polynomial estimate retains the claimed logarithmic factor and is uniform in the lattice observation scale and the real translation.

The substantive target-model input is ADC's sliding-scale infrared bound together with native MMS monotonicity, both valid in dimension three at the prescribed critical point. The finite covariance comparison is an exact consequence of FKG. Neither a critical exponent nor an all-scale lower comparison is used. The statement concerns large physical separation of observables and does not prove uniqueness between different observation-scale limits, non-Gaussianity, full rotation symmetry, or conformal covariance.

No displayed estimate required correction. One expository clarification was sent to the author: in the conditional pure-power paragraph, after proving the scalar multipliers bounded, stationarity follows from the same lattice-rounding estimate, or by extracting a convergent scalar subsequence. The detailed justification is recorded in §7 below.

## 1. Susceptibility and the exact block normalization

Let \(G\ge0\) be translation invariant, and let \(\Gamma_L\) and \(\chi_L\) have the definitions in the source note. The elementary upper bound is

\[
 \Gamma_L^2\le L^3\chi_L.
\]

For every \(\|z\|_\infty\le L\), the number of ordered pairs of displacement \(z\) in \(Q_{2L}\) is

\[
 \prod_{i=1}^3(2L-|z_i|)\ge L^3.
\]

Thus \(\Gamma_{2L}^2\ge L^3\chi_L\). Decomposing \(Q_{2L}\) into its eight translates of \(Q_L\), the \(L^2\) triangle inequality gives \(\Gamma_{2L}\le8\Gamma_L\), without any independence. Therefore

\[
 \frac1{64}L^3\chi_L\le\Gamma_L^2\le L^3\chi_L.
 \tag{1.1}
\]

This remains valid at \(L=1\), including all endpoint displacements. It is a comparison inside one fixed infinite-volume state, not between different finite boxes' free measures.

ADC [arXiv:1912.07973v4, Proposition 5.1 and Theorem 5.6](https://arxiv.org/html/1912.07973v4) were reopened. The displayed theorem has the exact scope \(d>2\), \(\beta\le\beta_c\), and all radii \(R\ge\ell\ge1\), with the factor \(C(d)/\beta\). Its proof explicitly passes to criticality. This review uses the theorem itself and the MMS comparison, not the problematic intermediate HTML annulus display.

At the fixed \(\beta_c>0\), put \(r=\|z\|_\infty\ge6L\) and \(n=\lfloor r/3\rfloor\). Then \(n\ge L\), \(n\asymp r\), and native MMS gives \(G(x)\ge G(z)\) for every \(x\in\Lambda_n\). Consequently

\[
 G(z)\le\frac{\chi_n}{(2n+1)^3}
 \le C\frac{\chi_L}{L^2r}.
 \tag{1.2}
\]

Only one application of the all-ratio sliding bound is used. The constant is independent of \(L,r\); no repeated fixed-ratio loss or pure-power replacement is hidden.

## 2. Real translations and Schwartz tails

The coefficient seminorms

\[
 p(h)=\sum_{k\in\mathbb Z^3}\sup_{u\in k+[0,1]^3}|h(u)|,
 \qquad
 q_5(h)=\sup_u(1+\|u\|_\infty)^5|h(u)|
\]

have the claimed bounds. In particular \(p(h)\le Cq_5(h)\). To see the translation factor without multiplying two counting constants, reduce a translation modulo \(\mathbb Z^3\). Each translated unit cube is contained in a union of at most eight original unit cubes; on summing those upper bounds, each original cube appears at most eight times. Hence

\[
 p(\tau_vh)\le8p(h).
 \tag{2.1}
\]

The coordinatewise containment argument also covers the boundaries of closed cubes and the nonsmooth cut-off weights used later.

For the outer part \(h_R=h\mathbf1_{\{\|u\|_\infty>R/4\}}\), only cubes at distance at least \(R/4-1\) contribute. Summing a fifth power over three-dimensional shells yields

\[
 p(h_R)\le CR^{-2}q_5(h),\qquad R\ge8.
 \tag{2.2}
\]

No derivative estimate is needed. The coefficient-mass estimate \(\sum_x|h(x/L)|\le L^3p(h)\) is correct using the disjoint lattice partition \(kL+Q_L\). Positivity and the block \(L^2\) triangle inequality also give

\[
 \Gamma_L^{-2}\sum_{x,y}|h(x/L)||k(y/L)|G(x-y)
 \le p(h)p(k).
 \tag{2.3}
\]

For \(R=\|v\|_\infty\ge24\), the two inner coefficient pieces are at lattice distance at least \(LR/2\). Their contribution to the normalized covariance is bounded by

\[
 \frac{C\chi_L}{L^3R\Gamma_L^2}
        (L^3p(f))(8L^3p(g))
 \le\frac{Cp(f)p(g)}{R},
 \tag{2.4}
\]

where the lower bound in (1.1) is essential. All remaining pairs have at least one outer factor, so (2.1)--(2.3) give an \(O(R^{-2})\) contribution with \(q_5\) control. Bounded \(R\) is covered directly by (2.3). This proves the source note's all-translation bound

\[
 B_L(f,g;v)\le
 \frac{Cq_5(f)q_5(g)}{1+\|v\|_\infty}
 \tag{2.5}
\]

uniformly for every integer \(L\ge1\). The argument does not round \(v\) to a lattice displacement, so there is no unestimated translation error in this bound.

## 3. The two-sign FKG argument

For any real spin function \(F\), the half-oscillation coefficient \(a_i(F)\) makes both \(H_F+F\) and \(H_F-F\) increasing. Indeed, flipping coordinate \(i\) upwards changes \(H_F\) by \(2a_i(F)\), which dominates the absolute change of \(F\).

Let \(A=\operatorname{Cov}(H_F,H_K)\) and \(D=\operatorname{Cov}(F,K)\). Applying FKG to the two equal-sign choices and adding cancels the mixed terms and gives \(2(A+D)\ge0\). The two opposite-sign choices give \(2(A-D)\ge0\). Thus \(|D|\le A\), with precisely the constant in the source note.

Finite ferromagnetic Ising measures satisfy FKG for arbitrary external fields; no nonnegative-field GHS assumption is being inserted here. The primary [Fortuin--Kasteleyn--Ginibre article's publisher record](https://link.springer.com/article/10.1007/BF01651330) was opened to verify that scope. The original full PDF was not needed for the extra two-sign deduction, which is completely exhibited above.

For a character \(e^{i\Psi_L(f)}\), each real and imaginary part has half-oscillation at most \(\Gamma_L^{-1}|f(x/L)|\). Expanding a complex covariance into its four real covariances therefore costs at most four. This proves the characteristic-function estimate from (2.5).

All source truncations can be removed: at fixed \(L\), sampled Schwartz coefficients are absolutely summable, so the field evaluation and its exponential converge uniformly over spin configurations. For fixed finite sources the preceding free-volume limit involves only bounded spin observables. The same order of limits works for the clipped products below. There is no use of FKG in the nonferromagnetic effective law of a corrected replica construction.

## 4. Density of characters and all-\(L^2\) mixing

Along a field-law subsequence, (2.5) passes to the limit by moment convergence; the character comparison passes by bounded continuity. The already proved stationarity of the limit then gives factorization for any pair of Fourier characters at large translation, using a sign change for the conjugated first observable when necessary.

The density step is legitimate on the specified probability space. The countable real Hermite evaluations generate the Borel sigma field of the separable negative Hilbert space carrying the field law. Conditional expectation onto the first finitely many coordinates approximates an arbitrary \(L^2\) observable. For each resulting finite-dimensional probability measure, a function orthogonal to all Fourier characters defines a finite complex measure with zero Fourier transform; uniqueness of that transform makes it zero. Thus finite linear combinations of characters are dense in \(L^2\) of the canonical evaluation sigma field.

If \(F_0,K_0\) approximate \(F,K\) in \(L^2\), stationarity makes \(K\mapsto K\circ T_v\) an isometry. Cauchy--Schwarz then bounds the approximation errors uniformly in \(v\). Sending the translation to infinity before sending these errors to zero proves the asserted mixing for arbitrary square-integrable field observables. This use of the previously constructed Hilbert-valued version avoids a claim that an unspecified cylindrical sigma field automatically equals every possible sigma field on a nonmetrizable space.

The ergodicity consequence is also correct: for an invariant \(F\in L^2\), the covariance with every translate equals its variance, and mixing forces that variance to vanish. It places no restriction on whether two different subsequences have different ergodic laws.

## 5. Clipped polynomial observables and the logarithmic loss

For products of \(m,n\) evaluations, coordinate telescoping with the 1-Lipschitz clipping map gives the exact half-oscillation budget

\[
 a_x(P_L^{(A)})\le
 A^{m-1}\Gamma_L^{-1}\sum_{i=1}^m|f_i(x/L)|,
\]

and its \(n\)-factor counterpart. Thus the finite FKG comparison and (2.5) give

\[
 |\operatorname{Cov}(P_L^{(A)},K_{L,v}^{(A)})|
 \le\frac{CA^{m+n-2}}{1+\|v\|_\infty}.
 \tag{5.1}
\]

The prelimit sub-Gaussian bound has variance proxy \(p(f)^2\); (2.1) makes the proxy for every translated fixed \(g\) uniformly bounded. Hence the event that any factor is clipped has probability at most \(Ce^{-cA^2}\), uniformly in \(L,v\).

A direct verification of the error estimate is available: clipping reduces absolute values, so \(|P_L^{(A)}|\le|P_L|\), and

\[
 |P_L-P_L^{(A)}|\le2|P_L|\mathbf1_{\{\text{some factor exceeds }A\}}.
\]

The uniform fourth moment of \(P_L\), obtained by Hölder from the marginal moments of order \(4m\), now gives

\[
 \|P_L-P_L^{(A)}\|_2\le Ce^{-c'A^2}.
 \tag{5.2}
\]

The same holds for the translated product. This confirms the manuscript's estimate and also shows directly why no power of \(A\) needs to survive the error bound. All untruncated and clipped product \(L^2\) norms are uniformly bounded, so removing clipping changes covariance by at most \(Ce^{-c'A^2}\).

Choose \(A^2=K\log(2+\|v\|_\infty)\), with a fixed large \(K\) also making \(A\ge1\). Equations (5.1)--(5.2) then give exactly

\[
 |\operatorname{Cov}(P_L,K_{L,v})|
 \le\frac{C[\log(2+\|v\|_\infty)]^{(m+n-2)/2}}
            {1+\|v\|_\infty}.
\]

This includes \(m=n=1\). Constants are allowed to depend on the fixed tests and orders; no uniformity in \(m+n\) is inferred. At each fixed translation the estimate passes along the field subsequence by mixed-moment convergence. Its right side then tends to zero as the physical translation diverges. There is no exchange of two unproved limits.

## 6. General tests on several field variables

For a finite tensor sum \(F\in\mathcal S(\mathbb R^{3m})\), let \(A_F=\Psi^{\otimes m}(F)\). Then

\[
 \|A_F\|_2^2=S_{2m}(\overline F\otimes F).
\]

If finite tensor sums \(F_j\) converge to \(F\) in Schwartz space, continuity of the tensor map and of the already proved tempered distribution \(S_{2m}\) makes \(A_{F_j}\) Cauchy in \(L^2\). This supplies the extension to all \(F\), as a continuous linear map into \(L^2\).

For each sample \(u\in\mathcal S'\), the tensor distribution \(u^{\otimes m}\) is continuous on the same test space. It sends the entire Schwartz approximation \(F_j\) to \(u^{\otimes m}(F)\). Comparing with an almost surely convergent subsequence of the \(L^2\) approximation identifies the two evaluations. Thus the extension is an observable of the original field rather than a separately constructed object.

Apply the mixing theorem to these observables, conjugating the first observable if necessary to express an unconjugated Schwinger product. Finite tensor approximation, or the established sample identification, then gives

\[
 S_{m+n}(F\otimes\tau_v^{\otimes n}K)
 \longrightarrow S_m(F)S_n(K).
\]

No smooth pointwise representative of \(S_n\) is used or obtained. The result is the stated distributional clustering assertion on full Schwartz tests.

## 7. The conditional pure-power implication

Suppose the fields prescribed in the original problem actually converge in \(\mathcal S'\). Along integer inverse meshes they equal \(b_L\Psi_L\). For one fixed positive nonzero probe, the previously proved lower variance bound for \(\Psi_L\) and the moment-transfer theorem applied to the convergent prescribed fields imply

\[
 b_L^2c_f\le\mathbb E[(b_L\Psi_L(f))^2]\le C_f
\]

for all sufficiently large \(L\). Therefore \(b_L\) is bounded. This step does not require a lower bound for \(b_L\) or a limit for that deterministic sequence.

For clarity, stationarity of the prescribed limit can be supplied in either of two ways. Multiplying the existing lattice-rounding \(L^2\) estimate by the bounded \(b_L\) still makes its error vanish. Alternatively, extract a subsequence with \(b_L\to b\) and \(\Psi_L\) converging in law to some \(\Psi\). The already assumed prescribed full limit must then have the law of \(b\Psi\); it is stationary and mixing, including the trivial case \(b=0\). This second argument alone proves clustering for the prescribed limit, since a measurable scalar factor of a mixing translation action remains mixing.

The manuscript's direct covariance-and-clipping route is likewise valid with the bounded extra scalar factors. Restriction to integer inverse meshes is sufficient because the hypothetical full limit has already been assumed to exist. None of these conditional implications establishes that hypothesis.

## Review boundary

This review independently checked the actual normalization, all real translations and Schwartz signs, the FKG constants, the nonlinear clipping estimate, the probability-space density argument, and the full-test extension. The acknowledged read-only peer overlap in the source manuscript does not replace any of these derivations.

No numerical checker was run: these are exact inequality and continuity arguments, and no unresolved numerical issue arose. The review is complete and frozen for the current batch.
