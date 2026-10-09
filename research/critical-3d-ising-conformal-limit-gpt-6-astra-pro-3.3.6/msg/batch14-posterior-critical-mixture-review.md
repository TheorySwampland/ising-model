# Complete nonparticipant review of the critical-mixture posterior

Unit: Ising 3.3.6. Reviewer: root / Lacia. Author: B14 posterior contributor. Date: 2026-10-09 UTC.

**Verdict: PASS.** The complete frozen [CM manuscript](../work/batch14-posterior-critical-mixture.md), all seven sections, CM1–CM38 and the unnumbered scopes, was read and independently reconstructed. The reviewed file has 21,265 bytes and SHA256 **4a3636007b4f0c018312dc03a5a2190e24eb5555a19c30535ea14e5efd42d698**. No mathematical or scope correction is required.

The author developed the mixture and denominator arguments independently. Root provided the original task, later routing paths for possible prior mean-field work and a request to preserve the exact model and normalization. The author announced the new formulas only after deriving them. Root supplied no CM proof step, repair or constant before its freeze. Root is the prior reviewer of PS and an earlier author of CB/WS, and is separately developing LR in this batch. None of these roles is counted as a new independent review of an ancestor.

## 1. Read scope and the exact finite experiment

The whole CM main was inspected directly. The used Gaussian-allocation input was checked in the complete Sections 1–4 of [GA](../work/gaussian-allocation-observation.md), especially GA1–GA9 and GA15–GA20, and its entire preserved [review](gaussian-allocation-observation-review.md) was read. GA's current main hash is 11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c; its complete review hash is 11faa4c902e7f66397eed9651b0cfca7650bb689497993241faa4b9416dbbaa8. The old exact K64 example appears in that review but was not executed or used here. The historical review's reported computation is not a present replay.

The complete PS main was already freshly read during this B14 root development. Its definitions of the scalar reliability and the spin costs were checked at PS11 and PS21–24. Neither PS10 nor the QNB norm bridge is a premise of the final CM proof. CM gives its own direct density floor. The earlier complete PS review is retained, not counted as a new proof of CM.

For attribution and normalization, the primary author exposition by Friedli and Velenik, [The Curie–Weiss Model, revised August 22, 2017](https://www.unige.ch/~velenik/smbook/Curie-Weiss_Model.pdf), was opened. Definition 2.1 and Theorem 2.2 were checked directly: their Hamiltonian is \(-d\beta X^2/N-hX\), and their critical value is \(2d\beta=1\). Thus their critical zero-field family is exactly CM1. This was a selected primary reading, not a claim to read the complete chapter or import its critical-limit results. The Gaussian square completion and every estimate actually needed are reconstructed below.

For \(N\ge2\),
\[
\frac{X^2}{2N}=\frac12+\frac1N\sum_{i<j}\sigma_i\sigma_j.
\]
Removing the constant proves that CM1 is a connected finite free pair ferromagnet with all couplings \(1/N>0\). At \(N=1\) the spin is an unbiased sign and \(C=1\); the later inequalities explicitly cover it.

The source is the complete all-vertex sum, and C is its actual second moment. The two original replicas define q, m and d before any channel is drawn. At each distinct physical site the local reference \(\mu_i\) dominates both conditional kernels; the Radon–Nikodym decomposition \(K_i(\cdot\mid\pm1)=(1\pm T_i)\mu_i\) is valid with \(|T_i|\le1\) and \(E_{\mu_i}T_i=0\), including mutually singular kernels. A whole countable local copy collection is one standard Borel output of that bit. The product assumption is across distinct physical sites, not across new independent latent spins assigned to copies.

Bayes then gives the actual output density D and centered source numerator \(\mathcal N\) in CM4. The posterior energy is exactly \(\int\mathcal N^2/D\,d\mu\). The proof never substitutes the reference integral \(\int\mathcal N^2\,d\mu\) without first proving the required lower bound on D.

## 2. Exact augmentation and every latent bound

Completing the square in h gives
\[
\sqrt{\frac N{2\pi}}\int e^{-Nh^2/2+hX}\,dh=e^{X^2/(2N)}.
\]
Summing the original spins conditional on h produces \((2\cosh h)^N\), so the latent density is exactly proportional to \(e^{-N(h^2/2-\log\cosh h)}\). The conditional original spins are iid with mean \(\tanh h\). Completing the same square conditional on the original spin vector gives \(H\mid\sigma\sim N(X/N,1/N)\). These are two factorizations of one augmented original probability law. Independent augmentation for the second replica yields conditionally independent q bits with common mean \(R=\tanh H\tanh H'\).

For the potential V, \(V(0)=V'(0)=0\) and \(V''(h)=\tanh^2h\). Double integration proves
\[
h^4/48\le V(h)\le h^4/12\quad(|h|\le1),
\qquad V(h)\le h^4/12\quad(h\in\mathbb R).
\]
The lower local bound uses \(\tanh h\ge h/2\) on \([0,1]\). To justify it directly, \(\tanh h/h\) decreases and its value at one exceeds one half. Alternatively \(\tanh h\ge h-h^3/3\ge2h/3\) follows by integrating \(1-\tanh^2h\ge1-h^2\).

For \(h>0\), set \(F(h)=hV'(h)-2V(h)\). Its derivative is \(\tanh h-h\operatorname{sech}^2h\), whose derivative is \(2h\operatorname{sech}^2h\tanh h\ge0\); both expressions start at zero. Thus \(V(h)/h^2\) is increasing and \(V(h)\ge h^2/48\) for \(h\ge1\). Evenness gives CM12 on the whole line.

The partition bounds in CM13 hold for every \(a\ge1/2\). For the lower bound integrate \(|h|\le a^{-1/4}\), where the global quartic upper gives \(aV(h)\le1/12\). The interval has length \(2a^{-1/4}\). For the upper bound split at one and extend each resulting positive integral to its half-line:
\[
\mathfrak Z_a\le I_4a^{-1/4}+I_2a^{-1/2}
\le (I_4+2^{1/4}I_2)a^{-1/4}.
\]
The last inequality uses \(a^{-1/4}\le2^{1/4}\). All displayed integrals are finite.

The sharper relation to the bounded spin mean is also correct. For \(0\le z<1\),
\[
\frac d{dz}V(\operatorname{arctanh}z)
=\frac{\operatorname{arctanh}z-z}{1-z^2}\ge z^3/3.
\]
Integrating from zero proves \(V(h)\ge\tanh^4h/12\). With \(\alpha=1/24\),
\[
-NV(h)+\alpha N\tanh^4h\le-(N/2)V(h).
\]
The ratio of the two partition bounds gives CM15 with the stated \(K_0\). Maximizing \(x^ke^{-\alpha x^4}\) at \(x^4=k/(4\alpha)\) gives CM16 for every positive real k. The exponential bound is on \(Q=N^{1/4}\tanh H\); extending it to \(N^{1/4}H\) would fail in its remote Gaussian tail and is not done.

For CM17, the integral of \(h^4e^{-NV(h)}\) is bounded by \(J_4N^{-5/4}+J_2N^{-5/2}\). Dividing by \(c_ZN^{-1/4}\) gives a constant times \(N^{-1}+N^{-9/4}\le2N^{-1}\), with the manuscript's more precise combined constant. Hence \(EB^2=NEH^4\le K_H\) and \(\operatorname{Var}B\le K_H\).

For the lower bound on \(g_N\), the two intervals with \(|h|\in[N^{-1/4}/2,N^{-1/4}]\) have total length \(N^{-1/4}\), latent unnormalized density at least \(e^{-1/12}\), and \(\tanh^2h\ge N^{-1/2}/16\). Division by \(C_ZN^{-1/4}\) proves the stated \(c_gN^{-1/2}\). For the upper bound, CM15 implies \(EQ^4\le K_0/\alpha\), so \(EQ^2\le\sqrt{K_0/\alpha}\). This proves CM18.

Distinct-site spin covariance is therefore exactly \(g_N\), while the physical diagonal is one. Summing all ordered source positions gives \(C=N+N(N-1)g_N\), including the source diagonal. For \(N\ge2\), \(N-1\ge N/2\) gives the lower \(c_CN^{3/2}\); \(N=1\) is covered by \(c_C\le1\). The upper \(C_CN^{3/2}\) follows directly. This verifies all constants and all-N qualifications in CM9–CM19 without asymptotic replacement of C.

## 3. The complete true denominator has a uniform floor

Conditioning on the latent variables yields \(D(T)=E_R\prod_i(1+RT_i)\), with symmetric R. For fixed \(|r|<1\), every factor is positive even when \(|T_i|=1\). The paired product identity is
\[
\frac{\prod_i(1+rT_i)+\prod_i(1-rT_i)}2
=\prod_i\sqrt{1-r^2T_i^2}
\,\cosh\!\left(\sum_i\operatorname{arctanh}(rT_i)\right).
\]
It is at least \((1-r^2)^{|I|/2}\), and since \(|I|\le N\), at least \((1-r^2)^{N/2}\). This argument makes no assumption about the signs or symmetry of the observed T values.

The event \(|H|\le a_0N^{-1/4}\), \(a_0=2^{-1/4}\), has probability at least the displayed \(p_0\) by the same partition estimates. On its independent two-replica intersection, \(|\tanh H|\le|H|\) implies \(R^2\le1/(2N)\). For integer N, Bernoulli gives \((1-1/(2N))^N\ge1/2\); taking a square root proves the lower bound used in CM22, including \(N=1\).

Thus D is pointwise at least \(2^{-1/2}p_0^2\), uniformly over all allowed kernels and their strengths. This is an actual density comparison, not a high-probability event under an unrelated observation law. Taking exact q-bit kernels also proves the stated domination of the actual full allocation distribution by the uniform product bit law. For arbitrary kernels the same pointwise proof gives every claimed negative density moment.

A copy collection at one site is one local binary-input kernel, so the number of factors remains at most N even if that local output is infinite. The proof would not remain valid with an unbounded number of distinct latent sites at fixed N, and the manuscript does not make that substitution.

## 4. The centered source coefficient and summation of every degree

CM23 is the key preservation of the original source. Conditional on \((\sigma,\tau,Y)\), the latent H still has the conditional Gaussian law given \(\sigma\), because the later channel depends only on q and independent channel randomness. Therefore
\[
E(H^2\mid\sigma,\tau,Y)=1/N+X^2/N^2.
\]
Averaging and conditioning on Y proves the displayed centered score identity with multiplier \(N^2/C\). The \(1/N\) term accounts for the auxiliary Gaussian variance; it is not omitted or absorbed into a changed source normalization.

For a distinct subset of size k, conditional iid q bits give \(E q_S=(E\tanh^kH)^2\). The same conditional Gaussian identity gives
\[
E[(m-1)q_S]
=\frac{N^2}{C}\operatorname{Cov}(H^2,\tanh^kH)\,E\tanh^kH.
\]
Odd k vanish by symmetry and the empty centered coefficient is zero. These identities include all repeated labels in the original quadratic source X squared; only the observation subset is distinct.

The reference products \(T_S\) are orthogonal for different subsets because an index in the symmetric difference has first power and zero mean. Independence and centering suffice; symmetry of each local reference is unnecessary. Expanding the finite density and numerator therefore gives CM25 exactly.

With \(B=\sqrt N H^2\) and \(Q=N^{1/4}\tanh H\), the powers of N in CM26 are
\[
\frac{N^2}{C}\,N^{-1/2}N^{-k/4}N^{-k/4}
=\frac{N^{3/2}}C\,N^{-k/2}.
\]
Cauchy–Schwarz applied to the centered covariance gives
\[
\operatorname{Cov}(B,Q^k)^2\le K_H E|Q|^{2k}.
\]
Combining one \(2k\)-moment and two k-moments from CM16 yields
\[
K_HK_0^3
\left(\frac{2k}{4\mathrm e\alpha}\right)^{k/2}
\left(\frac{k}{4\mathrm e\alpha}\right)^{k/2}
=K_HK_0^3
\left(\frac{\sqrt2\,k}{4\mathrm e\alpha}\right)^k.
\]
The lower bound on C supplies the remaining \(c_C^{-2}\). This verifies CM27, including the factor \(\sqrt2\).

For nonnegative e, the ordered power \((\sum_i e_i)^k\) contains all distinct ordered tuples, so the elementary symmetric sum is at most that power divided by \(k!\). The inequality \(k!\ge(k/\mathrm e)^k\) then produces the exact geometric parameter \(z=\sqrt2\,\bar e/(4\alpha)\). Extending the finite positive sum to all positive even degrees is legal for \(z<1\). If \(\bar e\le\alpha\), then \(z^2\le1/8\) and
\[
\sum_{k\ge2,\ k\ {\rm even}}z^k
=\frac{z^2}{1-z^2}\le\frac{\bar e^2}{7\alpha^2}.
\]
This is an actual all-degree bound, not a formal Taylor remainder estimate.

The denominator's positive second moment has four k-moment factors instead, giving parameter \(\bar e/(4\alpha)\); the even geometric sum is at most \(1/15\). This proves CM30. It is correctly marked unnecessary for paying the inverse density in this proof: CM22 already gives \(\mathcal N^2/D\le d_*^{-1}\mathcal N^2\) pointwise. Combining it with the preceding sum proves CM5 with the stated finite \(K_{\rm mix}\).

## 5. Fixed positive Gaussian time and the true fourth deficit

The scalar inequality \(b(r)\le r\) is the existing bounded-bit filter calculation, not an Ising external-field comparison. For the all-vertex source, permutation symmetry gives \(EX\sigma_i=C/N\), hence \(s_i=C/N^2\). The coefficient is exactly
\[
A=\frac{C^2}{N^4}\sum_i u_i^2
=\frac{C^2}{N^3}\theta,\qquad
\theta=\frac1N\sum_i u_i^2.
\]
The diagonal of the actual overlap covariance is one. Thus \(\|D_ucD_u\|\le1\) gives every \(u_i^2\le1\), and the distinct-site count at most N gives \(0\le\theta\le1\).

At time t, \(\bar e\le t\theta\le t\). CM5 therefore applies for every \(0\le t\le1/24\), including arbitrary windows and zero strengths, and gives
\[
V_m(t)\le K_{\rm mix}t^2\theta^2
\le(K_{\rm mix}/c_C^2)t^2A.
\]
The stronger version proportional to \(t^2A^2\) uses \(\theta\le A/c_C^2\) and is also correct. Neither bound is differentiated to claim a Hessian estimate.

For the additional physical-deficit conclusion, the raw Gaussian record has covariance \(I+tM\) and source covariance \(\sqrt t\,us\). Thus its exact linear odd projection is \(t(us)^T(I+tM)^{-1}(us)\), at least \(tA/(1+t)\). The actual Gaussian likelihood is a signed coordinate field tilt of the original allocation, because \(q_i^2=1\); the prior GA FKG result gives \(\delta_N\ge E d_t^2-V_m(t)\). This applies to every finite free pair ferromagnet, including the present N-dependent graph.

With \(t_*=\min(1/24,1/(4K_A))\), the odd term is at least \(t_*A/2\) and the even upper is at most \(t_*A/4\). Hence \(\delta_N\ge t_*A/4\). The argument makes no arbitrary-channel FKG claim for CM5 and keeps the original C throughout. Infinite or multiple Gaussian copies at a site may first be represented by their complete local kernel; in the finite total-precision case its sufficient statistic has that summed precision. CM7's displayed norm condition is still imposed on the resulting physical-site profile.

## 6. A genuine connected family beyond the PS spectral window

For the full observation window,
\[
c=(1-g_N^2)I+g_N^2{\bf1}{\bf1}^T
\]
has top eigenvalue \(L_N=1+(N-1)g_N^2\). Thus the exact choice \(u_i=L_N^{-1/2}\) has \(\|M\|=1\). CM18 bounds \(L_N\) between one and \(1+C_g^2\). Combining this with the all-N bounds on C proves the stated positive lower and finite upper bounds for \(A_N=C^2/(N^3L_N)\).

The spin covariance has the same rank-one structure with g rather than \(g^2\), and its top eigenvalue is \(1+(N-1)g_N=C/N\). Its trace square is \(N+N(N-1)g_N^2=NL_N\). Therefore the PS costs are exactly
\[
\rho_N=C/(NL_N),\qquad \Xi_N=N/L_N,
\]
and have orders \(\sqrt N\) and N. This distinction between G and \(G^{\circ2}\) is essential.

The whole fixed positive interval in CM7 and the positive original deficit certificate survive in this same full-window family. In contrast, PS23's stated applicability condition \(36t\rho_N<1\) forces its time to shrink, and the numerical PS24 value has order \(N^{-1/2}\). The original deficit is not bounded above by that disappearing certificate.

All vertices carry nonzero source, every observed source response \(F_i=C/N\) is positive and the graph is connected for \(N\ge2\). Thus the positive result cannot be dismissed as a disconnected spectator cancellation. The special latent representation still makes it a different finite graph family from the original cubic model. No new claim of historical novelty for Curie–Weiss non-Gaussianity is made.

## 7. Audit boundary and final finding

All CM1–CM38 assertions pass. The meaningful new mechanism is the complete actual density floor together with the centered all-degree source sum, giving a positive-time allocation bound outside the PS spin-cost window on a fully specified connected calibration family.

The proof's premises remain narrow: one scalar iid-spin mixture per replica, uniform quartic control of its bounded spin mean, the exact quadratic-source Gaussian augmentation and finitely many distinct physical spin sites. None of these has been established for the critical cubic nearest-neighbor state or its Gaussian source. CM therefore does not close the original positive Binder amplitude, scaling exponent, full-mesh convergence, moments, OS or Möbius requirements.

No mathematical executable, graph search, quadrature, scalar simulation, symbolic check or old certificate was run. This review is analytical. Administrative hash checks and source retrieval were the only computational operations. An initially long aggregate GA display was followed by targeted source reads; the declared source scope is the actual used Sections 1–4 and the complete preserved review, not an unobserved complete-main reread. Only this new review file was written, and the author's complete frozen main remains unchanged.
