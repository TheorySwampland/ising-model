# Review of the mean-field native mass and information gap

2026-10-08 UTC. Ising 3.3.5, batch 18. Reviewer: concurrency_audit. This is a complete nonauthor proof review of [MF](mean-field-native-mass-gap.md), not a blind review: root supplied a preliminary description of the complete-graph mechanism before supplying the frozen manuscript. I did not contribute a step to MF's proof or edit its author manuscript. My separate trajectory-information manuscript concerns a different information identity and an edgeless benchmark.

**Verdict: PASS within the stated finite complete-graph scope; no mandatory mathematical repair.** MF proves its original-current mass laws, Gaussian magnetization limit, uniform entire-time scalar posterior comparison, and unweighted source-direction integral bound. The benchmark excludes a universal mass-to-macroscopic-information implication based only on the listed finite-model properties. It does not exclude an implication using additional critical nearest-neighbour three-dimensional spatial assumptions, and it does not solve the original conformal-limit problem.

## 1. Frozen object, execution boundary, and direct reading

The reviewed author object has 22,162 bytes and 305 LF characters:

- SHA256: 040679c3fbb5cd93313e2ab46d016a845315ffe6cadcbe0b517fe854f07fb88a.
- Git blob: 256e5d1b548e9b562d443330f314ee0646072369.
- Formula range: MF1--MF24, all read and independently reconstructed.

The complete frozen text was read after receipt of that identity. It was reread in the course of review, including its opening SR attribution, and its identity was checked again at 2026-10-08 16:55:18 UTC. I did not claim to have fully read an earlier author draft, and no mathematical amendment of the frozen draft was needed.

I fully read the saved [checker](../check/mean-field-native-mass-gap.py), 9,310 bytes / 258 LF, SHA256 83911e7df6bc9267370cd56f5492f0408deebba3352072cbd0f738dec20750fb, Git blob 0935a003f37cb76d7108c59bd2c17d850f4f4b45; and its complete [saved output](../check/mean-field-native-mass-gap.json), 11,617 bytes / 500 LF, SHA256 1b39f6b9cd162fb4251dcf23f758b64b7dfe0b13ceb5222d5e1cef28c28e1a55, Git blob fb57372ef4001f1e697c6dc548f0d6d8e511bb9b. Root's author execution produced PASS on six fixtures, 140 spin atoms, 33,930 parity candidates and 31,375 five-class candidates. I reviewed that code and output statically and did not rerun the mathematics. File-identity and document checks are not another calibration execution.

The direct mathematical source reading in this review was:

| Source | Actual reading and use |
| --- | --- |
| [DE](deletion-energy-response.md), Git blob 17865c6a8961b1b8f948e45893af0626473bb3e1 | Sections 1--5 completely read, including DE1--DE19 and their finite proofs; the subsequent first part of Section 6 was also displayed, but the present review adopts only the finite identities and positive-profile bounds. The complete infinite-current ancestry was not re-audited. |
| [SL](spectral-component-mass-law.md), Git blob 3a8fa049793897350c4c9f2b9411784ffc50a7d3 | Sections 1--4 directly read through the exact Laplace-gap proof and its fixed-scale scope. MF uses only the finite identity and source spectral normalization. SL's explicit MS attribution remains in force. |
| [FNC](fixed-dose-native-collapse.md), Git blob 96f28d21accfb9f80c24ec058c0ff93ef988c4ec | The finite two-filtration proof FNC11--FNC15 and its stated hypotheses were directly reread. The other process sections were also displayed, but are not needed to justify MF's direct uniform-field coupling. |
| [GN](native-gain-response.md), Git blob ac90a252703381f36e13c6a0771c3b250991ff28 | GN9 and its normalized single-pin DSS application, followed by GN10--GN14, directly reread. The arbitrary-field covariance input is inherited at this explicit scope; it is not attributed to FKG alone. |
| [NPG](native-process-globalization.md) | The complete manuscript had been read earlier in this same batch for the separate information investigation. MF's finite identities are checked directly below, rather than importing its infinite-model conclusion. |

The SR27--SR31 priority statement was read in MF. This reviewer did not freshly read SR in full during this review and does not turn the author's declared source reading into the reviewer's reading. MF explicitly credits the earlier fixed-coupling path obstruction and makes no global literature-priority claim. None of these reading statements certifies every ancestor of the cited manuscripts.

## 2. Source law, spectral normalization, and repeated roots

The finite experiment is unambiguous. On the complete graph all edge couplings are \(K=\operatorname{arctanh}((1-\varepsilon)/n)>0\). The source is the deterministic positive array \(w_i=1\); it is not selected from the current or observation. Permutation symmetry gives \(F_i=\chi\) and \(V=n\chi\), exactly. Thus \(q_i=1/\chi\), not \(1/(n\chi)\).

The joint law of ordered marks and first odd-edge graph simplifies to
\[
 \frac{t^{|\omega|}}{V\Xi_n}\,
 \mathbf1_{\{\partial\omega=a\triangle b\}}.
\]
Indeed the endpoint factor \(G_{ab}/V\) cancels the sourced parity partition function \(G_{ab}\Xi_n\). For \(a=b\), the parity boundary is empty, but the root and its channel weight remain. This formula is the correct starting point for the path count; using an unmarked vacuum graph or dropping diagonal channels would change it.

The source spectral assertion is also exact. \(G\) is positive semidefinite, nonnegative entrywise, and has constant row sum \(\chi\). Hence \(A=G/\chi\) has spectrum in \([0,1]\), and the SL vector is \(v=n^{-1/2}{\bf1}\). It satisfies \(Av=v\), so \(z=A^{1/2}v=v\) and its spectral probability is \(\delta_1\). This proves that the reference mass law is exactly \(\mathrm{Exp}(1)\) at each finite \(n\).

The same eigenvector computation gives \(\Phi_r/V=1\) for each positive integer \(r\). It is this identity, with the original source-plus-vacuum law, that pays the factors 1, 2 and 6 in MF13 and MF17. There is no asymptotic normalization substituted into a finite identity.

The source current and its added independent vacuum current provide one explicit coupling \(S\subseteq C\). That coupling is used for mass comparison. The manuscript expressly distinguishes it from an independently sampled comparison component in an independent-hit argument. Fresh spins and Brownian noises are independent of all geometry metadata; the hard posterior therefore reveals the genuine original spins on the original native set.

## 3. Cycle estimate, exact path sublaw, and geometric approximation

In a finite even graph every edge lies on a cycle; in particular each nonisolated vertex lies on a simple cycle. Fixing a cycle of length \(\ell\) and removing its edges gives precisely an even graph on the graph with those edges excluded. Thus its occurrence probability is
\[
 t^\ell\Xi_{E\setminus\gamma}/\Xi_n\le t^\ell.
\]
There are \((n-1)_{\ell-1}/2\) unoriented simple cycles through a fixed vertex. Summation gives \(b^3/(2n\varepsilon)\). The ratio \(\Xi_{n-|D|}/\Xi_n\) is exactly the probability of having no odd edge incident to \(D\), so the union bound used in MF8 has the correct direction and retains the fixed parameter \(t_n\) on the smaller graph.

For a native path of length \(k\), all \(k+1\) ordered vertices are distinct, the path edges are present, every other edge touching these vertices is absent from the odd graph, and the remainder is an arbitrary even graph on the other vertices. The joint law in Section 2 therefore gives exactly
\[
 p_n(k)=\frac{(n)_{k+1}t^k\Xi_{n-k-1}}{n\chi\Xi_n}.
\]
The two orientations correspond to distinct ordered source channels, so there is no extra factor \(1/2\). For \(k=0\) there are \(n\) choices of the repeated physical mark and an isolated native root. An even component with a cycle is not incorrectly counted as a length-zero path.

The separate path union bound for the susceptibility overcounts a two-source odd graph only by its possible simple source paths. Positivity allows the remainder's even partition function to be bounded by \(\Xi_n\), yielding \(\chi\le1/\varepsilon\). Combining this with the path sublaw and
\[
 1-A_n(k)R_n(k+1)
 \le\frac{k(k+1)}{2n}+(k+1)\frac{b^3}{2n\varepsilon}
\]
gives exactly the displayed \(h_n\). The geometric expectations are
\(\varepsilon\sum b^k(k+1)=1/\varepsilon\) and
\(\varepsilon\sum b^kk(k+1)=2b/\varepsilon^2\).
The tail beyond \(k=n-1\) is \(b^n\). Consequently both \(\varepsilon\chi\ge1-h_n\) and the path probability bound follow with no conditioning on the path event.

For MF12 the actual cardinality probability at \(k+1\) is at least the path subprobability, which is at least \(\varepsilon b^kA_n(k)R_n(k+1)\). The sum of positive deficits from the full geometric law equals total variation because both cardinality laws are probabilities. This justifies the bound \(h_n\), including its infinite geometric tail. Under \(n\varepsilon^2\to\infty\) and \(\varepsilon\to0\), \(b^n\le e^{-n\varepsilon}\to0\) and \(h_n\to0\). The claim is discrete cardinality total variation followed by a rescaled weak exponential limit; no total variation comparison between a lattice variable and a continuous exponential is asserted.

## 4. Adding the vacuum current, moments, and the third-moment issue

Conditional on its parity, an edge of even current parity is positive with probability \(1-\operatorname{sech}K=1-\sqrt{1-t^2}\le t^2\). Conditional multiplicity sampling factors over edges. For the first source current, the native set is determined by its parity graph; conditioning on that graph does not introduce an extra multiplicity bias. The vacuum parity graph is independent of that set.

If the vacuum odd graph has no edge incident to \(S\), and neither current has a positive even edge incident to \(S\), then the positive union cannot leave \(S\). The first odd graph already has no odd edge between its own component and its complement. There are at most \(n|S|\) potentially incident edges in either even-decoration contribution. Thus MF14 follows from the union bound and \(E|S|\le\chi\). Counting internal edges merely enlarges the exceptional event. No assertion of independence between different exceptional events is needed.

DE6 with \(\Phi_1/V=\Phi_2/V=1\) gives the first two equalities in MF13. DE7 gives \(EM_{\rm cmp}^3\le10\). In particular
\[
 E|S|^2\le E|C|^2\le2\chi^2.
\]
The third-moment bound supplies uniform integrability of the squared masses, so weak exponential convergence does imply convergence of their second moments. It does not by itself give convergence of third moments; MF explicitly avoids that invalid inference.

I checked the three ordered coincidence sectors in MF16. Spin squaring gives
\[
 U(i,i,i)=2\chi,\qquad U(i,i,k)=2\chi g\quad(i\ne k).
\]
There are \(n\), \(3n(n-1)\) and \(n(n-1)(n-2)\) terms in the three sectors. The distinct value \(u_{\rm dist}\) is nonnegative by the inherited zero-field fourth-cumulant sign, also present in DE18. Summing \(U\) gives \(2\delta n^2\chi^2\); retaining only its distinct terms gives
\[
 u_{\rm dist}\le
 \frac{2\delta n\chi^2}{(n-1)(n-2)}.
\]
After squaring and dividing by \(6n\chi^4\), this reproduces every coefficient of MF16. The two-repeat sector is at most \(2/(n-1)\). The case \(n=2\) has no distinct triples and need not use the formula with \(n-2\) in its denominator.

For clarity, DE's matrix quantities here are
\(\Gamma_C=\chi^{-2}\operatorname{Tr}B_C^2\) and
\(T_C=\chi^{-3}\operatorname{Tr}(B_C^2G)\).
Their nonnegativity does not require \(B_C\) to be positive semidefinite. DE5 has fourth-square term \(\mathcal U_3/V=6J_{3,n}\), so MF17 is exactly normalized. Once \(J_{3,n}\to0\), the weak exponential limit gives the lower third-moment bound 6 by Portmanteau, while the nonnegative deletion terms give the reverse upper bound. This establishes third moments tending to 6, both deletion costs tending to zero, and third-moment uniform integrability. Domination \(M_{\rm odd}\le M_{\rm cmp}\) supplies the same upper bound for the odd mass. Weak convergence plus third absolute moment convergence then gives the two \(W_3\) conclusions. There is no circular use of \(W_3\) to establish its own moment payment.

## 5. Gaussian magnetization and the exact Laplace costs

The Hubbard integral is applied to \(e^{KX^2/2}\), with the harmless constant \(e^{-Kn/2}\) canceling from the spin law. Given the mixing field \(s\), the spins are independent with mean \(\tanh s\). With \(z=s\sqrt{n\varepsilon}\), the exponent separates into
\[
 -\frac{K^{-1}-n}{2n\varepsilon}z^2
 +n\{\log\cosh(z/\sqrt{n\varepsilon})
          -z^2/(2n\varepsilon)\}.
\]
The first coefficient tends to \(1/2\); the second term tends to zero by \(n\varepsilon^2\to\infty\). The inequality \(\log\cosh s\le s^2/2\) gives an integrable Gaussian upper bound for the entire density and its polynomial moments. Normalizing constants converge, so the moment conclusion is justified, not merely convergence on compact sets.

The conditional centered spin sum has moments bounded by \(C_pn^{p/2}\), uniformly in \(s\). For example, the elementary exponential bound for independent centered variables of range two gives this estimate by tail integration. After normalization by \(\sqrt{n/\varepsilon}\), these moments vanish. The conditional mean tends to \(z\) and is bounded by \(|z|\). This proves convergence of all fixed magnetization moments and hence \(\delta_n\to0\). Together with \(\chi\to\infty\), it establishes the limit used in Section 4 without assuming a Gaussian branch from a small fourth cumulant.

The SL finite identity applies with its genuine zero-signal deletion output. Its reference is \(1/(1+t)\) by Section 2, and both costs on the right of MF18 are nonnegative. On a bounded interval the absolute Laplace difference is at most \(T W_1\); beyond \(T\) the nonnegative gap is at most \(1/(1+T)\). Taking the limit in that order proves uniform vanishing on the whole deterministic time half-axis. This does not remove the exponential damping from the likelihood term and does not establish a cubic-lattice SQ hypothesis.

## 6. Uniform arbitrary-field coupling and the actual time supremum

The one-edge heat-bath influence is the maximum of
\(\tfrac12|\tanh(h+K)-\tanh(h-K)|\), namely \(\tanh K=t\). This is uniform over every real external field. No zero-field estimate is applied to a mixed-sign Gaussian posterior.

For a prescribed \(k\)-site set, use the all-plus and all-minus pin configurations and common monotone heat-bath updates. A stationary joint law exists on the finite state space; its marginals are the unique finite positive-temperature Gibbs laws. Writing \(d_i=1\) on the pins and using the update influence outside gives
\[
 \sum_i d_i\le k+(n-1)t\sum_i d_i,
 \qquad
 \sum_i d_i\le k/[1-(n-1)t]\le k/\varepsilon.
\]
Arbitrary, possibly mutually unordered, pin configurations can be sandwiched between these same extremal chains. Their coordinate disagreements are therefore bounded by those of the extremes. This is enough for the coordinate-oscillation estimate of any deterministic spin observable \(F\) in MF6; monotonicity of \(F\) is not required.

For normalized magnetization, the absolute difference under the coupled spin samples is at most twice their Hamming distance divided by \(\sqrt V\). Pushing the coupling forward gives the full scalar \(W_1\) bound, not only a bound for the difference of means. Averaging the second pin pattern using its actual marginal under \(\mu_h\) gives the unpinned law and preserves the same bound.

The Brownian endpoint likelihood is
\(\exp(\sum_i\sqrt{q_i}Y_i(t)\sigma_i-t\sum_iq_i/2)\), and its final factor is spin independent. Thus the posterior is exactly the Gibbs law in field \(h_i(t)=\sqrt{q_i}Y_i(t)\); the hard posterior is its true conditional spin law on \(S\). The deterministic coupling bound holds for every \(h\), every finite \(S\), and every pin pattern. It therefore holds simultaneously along all finite times of the continuous observation path. There is no exchange of a limit with a random time supremum.

Squaring that deterministic bound and using Section 4 gives
\[
 E\sup_{t\ge0}W_1(\nu^+_{n,t},\nu_{n,t})^2
 \le \frac{4E|S|^2}{\varepsilon^2V}
 \le\frac{8\chi}{n\varepsilon^2}
 \le\frac8{n\varepsilon^3}.
\]
This verifies both the location of the supremum inside expectation and the precise constant in MF5. MF6 follows by the same argument with its stated coordinate-oscillation factor.

## 7. The unweighted covariance integral and entropy

For the normalized positive source, the FNC finite calculation gives
\[
 J'(t)=B(t)-2E[Z(t)\beta(t)],\qquad
 B(t)=E\sum_iq_i(a_i-c_i)^2.
\]
The innovation of the smaller filtration has positive drift \(\sqrt q\,d\) when written in the larger filtration, so subtracting the two posterior means produces the minus sign shown here. Conditional FKG makes the pin-response matrix entrywise nonnegative; the inherited GN9 arbitrary-field covariance bound and \(q_iF_i=1\) then give \(0\le E[Z\beta]\le J\). FKG alone would not establish the covariance upper bound. Rescaling the source by \(\sqrt V\) preserves the rate condition and the same coefficient one.

Integrating to \(T\), dropping the nonpositive initial term \(-J(0)\), and using \(J\le\kappa_n\) gives \( \int_0^T B\le\kappa_n(1+2T)\). Each posterior mean is a martingale in its own filtration. Since every rate is positive and there are finitely many spins, both filtrations eventually recover \(F\). Their separate Itô isometries identify the remaining covariance energies with their respective MMSEs at \(T\).

The linear estimate used in MF23 has noise variance
\(n/(qT V)=1/T\). Hence each MMSE is at most \(1/T\); the hard one is no larger on average. The elementary square bound gives \(\int_T^\infty B\le4/T\), with no exponential weight and no claim that the smaller posterior is a martingale in the larger filtration. Taking \(T=\kappa_n^{-1/2}\) gives \(\kappa_n+6\sqrt{\kappa_n}\), exactly MF7.

Finally
\[
 (n-1)K<(n-1)\operatorname{arctanh}(1/n)
 =\frac{n-1}{2}\log(1+2/(n-1))<1.
\]
Thus every original single-spin entropy conditional on all other spins has the displayed positive lower bound \(c_*\). For each deterministic set \(S\), the entropy chain rule and further conditioning by all other spins give \(H(\sigma_S)\ge c_*|S|\). Averaging over independent metadata proves MF24; source-dependent current generation does not spoil this because the observed spin sample is fresh. \(E|S|/\chi\to1\) is already paid by the mass moment convergence. The diverging entropy concerns microscopic information, while MF7 concerns the specified normalized source-direction covariance discrepancy; no equality between those different quantities is assumed.

## 8. Calibration audit and conclusion

The checker has three genuinely different finite constructions: direct spin weights \(\prod_e(1+t\sigma_i\sigma_j)\), all source-compatible parity graphs with repeated-root channels, and a complete-component recursion from full two-current partition weights. For the small three- and four-vertex fixtures it additionally enumerates actual two-current edge classes. Those classes have weights
\[
 1,\quad \frac{t^2}{1-t^2},\quad
 \frac{t}{1-t^2},\quad \frac{t}{1-t^2},\quad
 \frac{t^2}{1-t^2},
\]
for the empty edge, positive even/even, odd/even, even/odd, and odd/odd classes. The first nonempty class sums all positive even/even possibilities; it is not a Bernoulli truncation of a current. Its source-channel multiplicities match the ordered law from Section 2. The recursion and five-class enumeration therefore test the full positive component as well as the odd one.

The saved exact rational assertions check the path sublaw, susceptibility and cardinality bounds, cumulant sectors, complete-component occupation identities, and the decoration probability estimate on the appropriate fixtures. They do not numerically certify the asymptotic Gaussian mixture, a Brownian supremum, or the infinite-time integral. Those conclusions are established by the analytic arguments reviewed above. The candidate counts in the output are correctly distinguished from admissible current/source records.

The final scope is sharp enough for its intended obstruction. The graphs are connected but have growing degree; \(K_n\to0\), the source is uniform, and \(\varepsilon_n=n^{-1/4}\) is one concrete simultaneous regime. Neither the fixed nearest-neighbour critical cubic graph, its Gaussian spatial source, its same-SQ assumptions, nor a positive critical-native lower estimate is realized here. Within its actual finite-ferromagnetic law, the benchmark rigorously combines positive normalized native mass, the correct source spectral \(W_3\) mass reference, Gaussian magnetization, diverging microscopic native entropy, and vanishing entire-time macroscopic posterior and source-direction integral. The original three-dimensional positive-witness and conformal-limit obligations remain open.
