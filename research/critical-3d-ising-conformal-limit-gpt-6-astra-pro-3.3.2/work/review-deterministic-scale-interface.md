# Independent review of the deterministic scale interface

Reviewer: flow branch, Ising unit 3.3.2 batch 17, 2026-10-07 UTC. The complete draft /workspace/scratch/721cd34a7607/batch17-sequence-deterministic-interface.md was read through DI1–DI22, followed by the complete final diff adding DI23–DI25 and its exact source scope. Final reviewed SHA256: 0658b996c85f9d4e77556d9b09dd8cdf9a100d6fa692a2bcc47c5c3820695886; 18137 bytes. The initial a655b39c46b95eee73bcff2f682305e5f083af67b53c13d4773bc5824f7be289 author draft and its earlier review are preserved separately. All companion and repository files remained read-only.

**Pass.** DI1–DI22 form a consequence and limitation record; DI23–DI25 add a uniform bound for an actual polarized response. No new tail-Cauchy estimate is proved or advertised. The note keeps the actual Gaussian normalizer, full real scale variable, original pair-Palm law, and separate variance amplitude.

## 1. Gaussian derivatives and local deterministic control

Direct differentiation gives \(f'=af\), \(\langle Y,Z\rangle=0\), and the exact pair density score \(a(x)+a(y)\). The marginal is \(\nu=f(Gf)\), and

\[
\nu'/\nu=a+Ka,\qquad
0\le\mathfrak v=\mathbb EZ^2
=\mathbb E_\pi[a(U)a(V)]
\le\mathfrak m=\mathbb E_\nu a^2.
\]

Differentiating \(k=\mathbb E_\nu q\), where \(q'= -2q\), gives

\[
k'=\mathfrak m+\mathfrak v-2k,\qquad
a'=-2a-(\mathfrak m+\mathfrak v).
\]

The constants and signs in DI4–DI5 are correct. The positive Gaussian broadening \(q^2w_N\le Cw_{\sqrt2N}\), followed by covariance Cauchy–Schwarz and the retained variance ratio, proves the uniform second radial moment in DI3. No derivative limit or power-law asymptotic enters.

DI6 has both correct contributions to a general Schwartz tangent: the normalizer term \(-k\varphi\), and the argument derivative \(-u\cdot\nabla\varphi\). The all-Schwartz positive envelope controls both uniformly. Fixed compact time intervals give absolute source summability for differentiation, and the resulting uniform \(L^2\) tangent bound yields the local Lipschitz modulus of unmixed expectations.

The bounded \(C^1\) derivative formula and the complex characteristic-functional formula have the correct factor \(i\). The final text explicitly treats the field tightness and uniform-integrability criteria as additional retained requirements; it does not claim that this short note freshly proves their topology or source ancestry. Convergence on a determining family of actual signed primitives would still need to be established.

## 2. Compression factors

The notation in this manuscript is \(B=-\kappa_4(Y,Y,Y,Y)=2\delta\), whereas the endpoint supplement uses \(\delta=\langle1,P1\rangle\). With this conversion, every factor is consistent:

\[
\|h\|_\pi^2\le B/4,\qquad
\|(I-Q)^{-1}h\|_\pi\le\sqrt B,
\]

\[
B'=4\langle Ja,P1\rangle_\pi
=4\langle Ja,h\rangle_\pi
=4\langle(I-Q)Ja,(I-Q)^{-1}h\rangle_\pi.
\]

The first estimate is fixed-slice Cauchy–Schwarz on the additive span of constants and centered endpoints, combined with the half-contraction on the centered part. The inverse has norm at most two. The last equality uses self-adjointness in the actual pair-space metric and retains the projection. It does not require invariance of the subspace before projection.

The stated local Binder bound follows from a different use of the same fixed-slice form:

\[
|B'|^2\le16B\,D(Y,Y,Z,Z)
\le16B\,\mathfrak v,
\]

because \(D(Y,Y,Z,Z)=\mathfrak v-\mathbb E[Y^2Z^2]\) when \(\mathbb E YZ=0\). The corresponding local Lipschitz estimate for \(\sqrt B\) extends through zeros by the differential inequality. None of these bounds gives a convergent signed primitive at infinity.

## 3. MGF primitive and amplitude

The original unwired pair-Palm identity has

\[
\partial_t\log M_t(z)=-z^2\mathfrak C_t(z).
\]

All even spectator orders, all occurrences, and the original \(M_t(z)\) denominator remain in that probability law. Since the positive Gaussian source has variance one and the retained Ising exponential bound gives \(1\le M_t(z)\le e^{z^2/2}\),

\[
\left|\int_u^v\mathfrak C_t(z)\,dt\right|
=\frac{|\log M_v(z)-\log M_u(z)|}{z^2}\le\frac12.
\]

Both the factor \(1/2\) and its uniformity in positive \(z\) are correct. Division by a long window gives \(1/(2T)\), while a remote-tail Cauchy estimate requires a different quantifier. The manuscript explicitly preserves that distinction.

The deterministic average shift bound uses only endpoint intervals, and the final text includes the required domain \(a\ge0\), \(a+s\ge0\), \(T>0\). The length-change denominator \(\max(S,T)\) is correct after separating the common and extra parts of the interval.

Finally,

\[
\tfrac12\log V_{e^v}-\tfrac12\log V_{e^u}-\kappa(v-u)
=\int_u^v(k_t-\kappa)\,dt
\]

is exactly the pure-power amplitude primitive. The range \(\kappa\in(2,5/2)\) matches \(\kappa=3-\Delta\) for the stated target. A finite limiting amplitude matches the reference Gaussian normalization by \(c=e^{-A_\infty}\), as the text carefully says. This does not yet identify the separate final unit-Riesz two-point normalization before its covariance limit is known.

The all-ratio upper bound gives exponent \(5/2-\kappa\) in DI22 with the additive \(\frac12\log C\); it contains no factor vanishing on a remote tail.

## 4. The added polarized bound

The added estimate is valid with the sharper variance factor in DI23. Write \(S=M_{qf}\), so \(qf\ge0\), and \(X'=S-kX\). The actual pair law gives
\[
\operatorname{Var}(S)\le\mathbb E_\nu q^2,\qquad
k^2\le\mathbb E_\nu q^2\le C.
\]
DSS with fixed sources \(qf,qf\), followed by covariance Cauchy–Schwarz, gives
\[
\mathbb E[S^2Y_r^2]\le3\operatorname{Var}(S)\operatorname{Var}(Y_r).
\]
The same argument with \(f,f\) gives \(\mathbb E[X^2Y_r^2]\le3\operatorname{Var}(Y_r)\), and hence
\[
\mathbb E[(X')^2Y_r^2]
\le6[\operatorname{Var}(S)+k^2]\operatorname{Var}(Y_r).
\]
This does not treat the signed source \(af\) as nonnegative. The finite-graph and source-cutoff passage retains the unnormalized variance factors before using \(\mathbb EX^2=1\) in the actual state. At fixed scale, the three source sums \(f,qf,af\) are in \(\ell^1\), so the extension from finite probes to all \(L^2(\nu)\) probes is justified by bounded multiplication on spin \(L^2\).

For \(\langle r,Cs\rangle_\nu=\mathbb E[XX'Y_rY_s]\), Cauchy–Schwarz using \(XY_r\) and \(X'Y_s\) proves
\[
|\langle r,Cs\rangle_\nu|^2
\le C\langle r,Wr\rangle_\nu\langle s,Ks\rangle_\nu.
\]
Symmetry of \(C\) and \(K\le I\) give \(\|Cr\|_\nu^2\le C\langle r,Wr\rangle_\nu\). With \(W\le3I\), its operator norm is uniformly bounded. The original endpoint corrector energy ER20–ER21 then gives the claimed \(C\delta(1-\delta)\) bound at that corrector.

The dependency is not circular: only the static energy ER20–ER21 from the archived pre-polarized endpoint supplement is used. The derivative calculation and the later endpoint restatement of this bound are not premises. The result supplies uniform magnitude, while its integral over all logarithmic scales remains uncontrolled. It does not justify operator-norm differentiation of the whole moving-metric resolvent.

## 5. Evidence and scope

This review uses the complete independently reviewed scale-germ proof and its exact small-Fourier-domain source repair, the previously fully read pair-Palm proof, and the directly reconstructed centered-endpoint contraction. It also independently reconstructed all score and Binder differentiation above. Primary DSS and current-switching reading scopes remain those recorded in the flow source ledger; no new full ancestry review is inferred from this short note.

Only the explicit shift-domain clarification was requested in the first version. The entire first amended text, including its qualified determining-family statement, was read, and the full DI23–DI25 addition and final source changes were then read and reconstructed. No mathematical executable, simulation, finite enumeration, or numerical continuation was run. The conclusion is an analytical pass for these exact interfaces and the added uniform polarized estimate, with every original scaling-limit obligation still open.
