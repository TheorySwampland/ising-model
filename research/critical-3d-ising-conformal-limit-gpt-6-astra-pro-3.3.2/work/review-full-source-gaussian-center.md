# Independent review of the complete-source Gaussian center identity

Date: 2026-10-06. Research batch 13. Reviewer: root branch, independent of the radial author. The complete manuscript reviewed is the frozen scratch file named in the source manifest, SHA256 0e2d2821c9df8bf268aa9b75d2cdd5f5330954262b2e5b002e25e63b6607f6b7. Its adopted repository title is [The complete-source Gaussian center identity](full-source-gaussian-center.md).

**Verdict: pass at the stated scope.** The exact source-order mixture, stochastic domination, conditional common translation, exponentially small normalized center error, and weighted source-order truncation are valid for the specified critical free Ising state. Their new content retains the full positive Taylor list with its surplus normalization. The four-label zero-tilt radius bound was already retained and is correctly credited. No centered macroscopic drift estimate or full spin-field convergence follows.

## 1. The selected probability and its generating function

The selected-index law is essential. If an even ordered list has \(m\) occurrences and \(c_i\) occurrences in the component of its \(i\)-th label, its density is \((c_i-2)/D(z)\) relative to the complete even ensemble, summed over \(i\). Its total mass is one because

\[
D(z)=E\sum_i(c_i-2)=z^2-zM'(z)/M(z).
\]

The positivity comes from even source parity in each total-current component, with occurrences retained before parity reduction. In particular \(m=0,2\) contribute no surplus, and every selected list has even \(m\ge4\). Repeated sites do not violate this: four repeated labels in one component give total surplus eight.

Multiplication of each such unnormalized coefficient by \(s^m\) replaces its scalar argument \(z\) by \(sz\) in the entire function \(W(z)=M(z)D(z)\). Thus SW5 is exactly the probability generating function under the surplus law. It is not the generating function of the unweighted even law \(M(sz)/M(z)\). Nor is it the odd-root Palm generating function. This distinction removes the potentially small \(D\) denominator without bounding a rare event by the corresponding unweighted probability.

The retained canonical product gives, with \(\lambda=z^2/2\),

\[
M(z)=e^{\gamma\lambda}\prod_j(1+p_j\lambda),
\qquad \gamma+\sum_jp_j=1,\qquad B=3\sum_jp_j^2>0.
\]

Direct differentiation cancels the quadratic variance contribution:

\[
W(z)=\frac{z^4}{2}e^{\gamma\lambda}
\sum_jp_j^2\prod_{k\ne j}(1+p_k\lambda).
\tag{RC1}
\]

All terms in the last sum are nonnegative on the positive real axis. Local uniform convergence follows from \(\sum_jp_j\le1\), so differentiation and coefficient comparison retain all canonical indices. Dividing (RC1) at \(sz\) and \(z\) gives precisely the weights \(p_j^2/(1+p_j\lambda)\) in SW8 and the conditional generating functions in SW9.

The factor \(e^{\gamma z^2/2}\) belongs to the scalar canonical closure. Its appearance in this algebra does not identify a physical independent Gaussian summand. The auxiliary index \(J\) and its Bernoulli variables describe only the single integer \(m\). The manuscript correctly makes no identification with actual source positions or component independence.

## 2. The domination is uniform after normalization

For a fixed conditional index \(j\), take \(Q_k\) independently Poisson with mean \(\log(1+p_k\lambda)\). Then

\[
P(Q_k\ge1)=\frac{p_k\lambda}{1+p_k\lambda},
\qquad
\sum_{k\ne j}Q_k+P_0
\sim\operatorname{Pois}\left(\gamma\lambda+
\sum_{k\ne j}\log(1+p_k\lambda)\right).
\]

The countable sum is legitimate because its total mean is at most \(\lambda\). Since each Bernoulli in SW9 can be coupled as \(\mathbf1_{\{Q_k\ge1\}}\le Q_k\), adding the missing Poisson mean gives the uniform stochastic domination

\[
m\le_{\rm st}4+2\operatorname{Pois}(\lambda).
\tag{RC2}
\]

The comparison Poisson law is the same for every conditional \(j\), so averaging over \(J\) preserves it. No assumption about the distribution of \(J\) as the observation scale changes is required.

The inverse-order bound has the correct direction, since \(1/m\) is decreasing. Its comparison expectation is

\[
\frac12\int_0^1u e^{\lambda(u-1)}\,du
=\frac{\lambda-1+e^{-\lambda}}{2\lambda^2}.
\]

At \(\lambda=0\) this extends to \(1/4\); expansion at \(z=0\) gives \(1/4-z^2/24+O(z^4)\). The integral formula SW14 is exact for the native \(M,D\), not merely a bound by (RC2). Exponential and polynomial tails in SW11–SW12 are therefore genuinely uniform in \(N\), bounded \(z>0\), and the possibly small \(B_N\).

## 3. Translation of the entire list

After integrating the currents, the coefficient attached to a list and index is

\[
K_{m,i}(P)=g_{A(P)}E(c_i-2).
\]

The retained switching identity gives the alternative exact expression

\[
K_{m,i}(P)=
\sum_{j\ne i}G(p_i-p_j)
g_{A(P)\triangle\{p_i\}\triangle\{p_j\}}-g_{A(P)}.
\tag{RC3}
\]

The sum is over indices; two indices may have the same site. Indeed \(E(c_i-2)=\sum_{j\ne i}P(p_i\leftrightarrow p_j)-1\), explaining the single subtracted \(g_A\) in (RC3). The nonnegative current expression supplies positivity, while the spin expression verifies translation invariance directly in the fixed infinite-volume state.

For fixed \(m\), relative coordinates \(r_j=p_j-p_1\), and selected index \(i\), the entire remaining translation weight is

\[
\exp\left[-\frac{m|x+\bar r|^2}{2N^2}\right],
\qquad \bar r=\frac1m\sum_jr_j.
\]

Its sum over \(x\in\mathbb Z^3\) is the discrete Gaussian partition function SW18. This conditions a countable, positive marginal; zero-weight conditions can be omitted. No translation invariance of a finite free box is used. No individual component is translated while another is held fixed.

The conditional mean need not vanish at a nonintegral lattice phase. The exact variance identity is consequently

\[
E|p_i|^2=\operatorname{tr}\operatorname{Cov}(C)
+|r_i-\bar r+EC|^2
\]

under that conditioning. SW19 keeps the second term intact and nonnegative. Replacing \(EC\) by zero before controlling its product with an unbounded relative displacement would not be justified; the manuscript avoids that error.

## 4. Uniform lattice remainder, including large source order

Poisson summation gives the full zeroth mode and all nonzero modes of \(\Theta_s(a)\). Differentiating the positive sum first verifies

\[
EC=-s\nabla_a\log\Theta_s(a),\qquad
\operatorname{Cov}(C)=sI+s^2\nabla_a^2\log\Theta_s(a).
\tag{RC4}
\]

For \(s\ge1\), the denominator is bounded below by a fixed multiple of \((2\pi s)^{3/2}\), and each needed derivative of the nonzero modes is \(O(e^{-cs})\) relative to that factor. Thus \(|v_s-3s|\le Cs^2e^{-cs}\), uniformly in the lattice phase.

For \(s\le1\), choose the one-dimensional phase in \([-1/2,1/2]\), divide by the weight at that phase, and use
\(k^2+2ka\ge k^2-|k|\). The terms \(|k|\ge2\) have a uniformly summable Gaussian tail, while \(k=0,\pm1\) have uniformly bounded squared positions. This proves the global \(v_s\le C(1+s)\) without a vanishing theta denominator.

The split at \(m\le N\) is sufficient for real \(N\ge8\): there \(s=N^2/m\ge N\) and the variance error divided by \(N^2\) is exponentially small. On \(m>N\) the deterministic error is at most \(C/N\); (RC2) gives an exponentially small probability for this event. Therefore the expectation of the center variance differs from \(3E(1/m)\) by \(O_Z(e^{-cN})\) under the already normalized surplus measure itself. This step needs no Binder lower bound.

The internal-radius expectation is finite by its nonnegative conditional decomposition and the retained positive weighted-surplus bound. This justifies SW24 without assuming any cancellation between large terms.

## 5. Weighted tails and the heat consequence

SW28–SW31 need more than the marginal domination of \(m\). The reviewer read the complete retained weighted comparison proof. For any fixed radial power, \((1+q_N)^r f_N\) is dominated by \(C_r b_Nw_{\sqrt2N}\). The existing positive fourth-root convolution inequality controls the fourth defect of this enlarged source by a constant times \(B_N\), in the already constructed translation-invariant state.

The two matrix comparisons are correctly ordered. Entrywise nonnegativity of \(G-C_{tf}\) first permits replacing both positive vectors by the same envelope \(u\). Only then is its positive-field quadratic-form comparison with \(G-C_{tu}\) used. Scalar Lee–Yang variance loss is bounded by \(t^2[-\kappa_4(u\cdot\sigma)]/2\). Integration and the lower bound

\[
D_N(z)\ge\frac{z^4B_N}{6(1+z^2/2)}
\]

give uniform moments of every fixed power of \(1+q_N(p_I)\). Cauchy–Schwarz with (RC2), or Hölder for additional powers of \(m\), proves the weighted source-order tail. Marginal count domination alone would not imply this weighted statement.

The sign in SW26 also agrees with the retained native equation:

\[
\partial_{\log N}\log M_N(z)
=D_N(z)[k_N-3\mathfrak a_N(z)-\mathfrak j_N(z)]
-D_N(z)\epsilon_N^{\rm cen}(z).
\]

The center error is bounded by \(C_Zz^4B_Ne^{-cN}\). In the separate heat-energy consequence, division of the earlier heat alias by \(D_N\) introduces \(1/B_N\). The manuscript invokes the retained polynomial Binder lower bound only there, and absorbs it into a smaller exponential. That distinction is necessary and correctly stated.

## 6. Read scope and remaining obligation

The reviewer read SW1–SW32 and every prose section of the new manuscript. The following retained material was read in this batch at the depth stated:

* The complete weighted-surplus comparison, including its common Gaussian envelope, positive covariance-loss argument, and limit order.
* Sections 1–2 of the scalar Lee–Yang coordinate proof, through the complete product and convergence argument; later historical route sections were not newly audited in full.
* The relevant exact even-surplus and radial identities were checked against the retained source formulas and their previously completed independent reviews. Their finite-source passage remains an adopted input; the primary existence theorem was not newly reproved here.
* The exact common-translation and Poisson formulas, the source-order algebra and stochastic coupling, and every normalized error estimate were independently derived above.

No executable or finite-graph enumeration was needed. The accompanying batch manifest fixes the actual input bytes and distinguishes full readings from targeted checks.

The surviving geometric quantity is

\[
\mathfrak j_N(z)=
E_{\mathcal R_{N,z}}
\frac{|r_I-\bar r+c_{N^2/m}(\bar r)|^2}{N^2}.
\]

Its nonnegativity does not compare \(3\mathfrak a_N(z)+\mathfrak j_N(z)\) with \(k_N\). A convergent signed scale primitive for that centered difference remains necessary for the specified scalar determining-family route. The new source-count and common-translation controls remove two possible sources of normalization loss; they do not settle the internal geometry, fixed pure-power amplitude, persistent non-Gaussianity, full joint field law, or OS/Möbius properties.
