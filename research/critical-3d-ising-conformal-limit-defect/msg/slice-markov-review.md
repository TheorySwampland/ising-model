# Infinite-slice Markov audit

Research date: 2026-10-08. Scope: the actual unique signed critical state in [line-spectral.md](../work/line-spectral.md), with negative transverse bonds \(\{(x,0,z),(x,1,z)\}\), \(x\ge1\), and positive longitudinal bonds. This audit introduces no Markov-chain limit theorem for that state.

## Verdict

The infinite transverse-slice process is stationary and invariant under time reversal. Its canonical one-step conditional operator is a positive self-adjoint Markov operator. The stronger assertion that the process itself is Markov is **not established** by the existing thermodynamic or spectral note, or by this audit. Consequently a reversible-Markov-chain invariance principle must remain conditional; the scalar spectral representation already proved in the unit is unaffected.

The missing step is conditional independence across an entire infinite plane. Neither convergence of finite-width Markov chains nor extremality of the limiting Gibbs state supplies that step.

## Established operator

Write \(E=\{-1,1\}^{\mathbb Z^2}\), \(S_z=(\sigma_{x,y,z})_{x,y\in\mathbb Z}\), and \(\pi=\operatorname{Law}_{\mu_\eta}(S_0)\). The space \(E\) is compact metrizable and standard Borel, so there is a regular conditional transition kernel

\[
K(s,dt)=\operatorname{Law}_{\mu_\eta}(S_1\mid S_0=s).
\]

Stationarity gives \(\pi K=\pi\); conditional expectation gives positivity preservation, \(K1=1\), and \(\|Kf\|_{L^2(\pi)}\le\|f\|_{L^2(\pi)}\). The longitudinal bond reflection exchanges \(S_0,S_1\), so

\[
\pi(ds)K(s,dt)=\pi(dt)K(t,ds).
\]

Thus \(K\) is self-adjoint. Bond reflection positivity, already proved for all half-space \(L^2\) observables in the spectral note, gives

\[
\langle f,Kf\rangle_\pi
=\mu_\eta\bigl(\overline{f(S_0)}f(S_1)\bigr)\ge0.
\]

Therefore \(0\le K\le I\) as an operator. These facts require no process Markov assumption.

For a centered real slice observable \(f\), the identity

\[
C_f(n)=\langle f,K^nf\rangle_\pi
\tag{1}
\]

is automatic only at \(n=0,1\). At \(n=2\), site reflection positivity applied to \(H=f(S_1)-(Kf)(S_0)\) yields the useful check

\[
0\le\mu_\eta[(\Theta_0H)H]
=C_f(2)-\|Kf\|_{L^2(\pi)}^2.
\tag{2}
\]

The two mixed terms in the expansion each equal \(\|Kf\|_2^2\), because site reflection gives \(\mathbb E[f(S_{-1})\mid S_0]=(Kf)(S_0)\). Equation (2) is an inequality, not the equality needed for (1). Even establishing equality for one selected observable would not by itself establish the full process Markov property.

There exists an abstract stationary reversible chain with transition kernel \(K\), but identifying its path law with the actual slice law is precisely the unresolved issue. The positive measure \(\rho_f\) in the spectral note was obtained as a limit of finite-strip moment measures; it has not been identified with the spectral measure of this particular \(K\).

## Exact missing condition

Let \(P=\{z=0\}\), \(H_+=\{z\ge1\}\), and \(H_-=\{z\le-1\}\), with coordinate sigma fields \(\mathcal F_P,\mathcal F_+,\mathcal F_-\). A sufficient and natural missing assertion is

\[
\mathbb E_{\mu_\eta}[G\mid\mathcal F_P\vee\mathcal F_-]
=\mathbb E_{\mu_\eta}[G\mid\mathcal F_P]
\quad\text{for every bounded }\mathcal F_+\text{-measurable }G.
\tag{3}
\]

Translated copies of (3) imply the stationary Markov property with kernel \(K\). It is enough to verify (3) first on the countable cylinder-event class and then use a monotone-class argument.

A sufficient route to (3) is uniqueness of the Gibbs specification on \(H_+\) for \(\pi\)-almost every frozen plane configuration \(s\). Conditioning the finite-volume DLR equations on \(\mathcal F_P\vee\mathcal F_-\) shows that the conditional law on \(H_+\) satisfies that half-space specification. If its Gibbs law is unique for almost every \(s\), it cannot depend on the lower half-space. One can identify its expectations measurably with \(\mathbb E[G\mid\mathcal F_P]\) by conditional averaging, so no separate measurable-selection assumption is needed.

The frozen plane adds dimensionless fields

\[
h_{(x,y,1)}=\beta_c s_{x,y},\qquad h_v=0\quad(z\ge2).
\]

The half-space still has the signed transverse twist couplings. The zero-field uniqueness theorem in [thermodynamic-limit.md](../work/thermodynamic-limit.md) does not cover these fields. Applying its displayed boundary bound to a half-box also leaves the plane as part of the boundary at fixed distance from the observable, so the existing right-hand side does not tend to zero. A bound for changing only the remote part of the boundary, with the plane held fixed, would be new input.

## Rejected shortcut and source scope

* **Finite-width convergence.** At finite \(W\), the spectral note correctly proves a stationary reversible Markov law on \(\{-1,1\}^W\), then proves local convergence as \(W\uparrow\mathbb Z^2\). This passes fixed moments and reflection inequalities. It does not pass conditional expectations given the whole expanding slice, or the conditional-independence identity. A uniform or otherwise justified convergence statement for those conditional kernels is missing.
* **Extremality.** Tail triviality does not generally allow the exchange of an intersection of sigma fields with adjoining \(\mathcal F_P\). Thus it does not identify \(\bigcap_n(\mathcal F_P\vee\mathcal F_{\Lambda_n^c})\) with \(\mathcal F_P\). Kessler gives extremal lattice Gibbs counterexamples to the global Markov property, including finite-valued but nonuniformly bounded interactions. This rules out the generic extremality shortcut; it is not a counterexample to the present bounded pair-interaction model. [Kessler, 1985, §4](https://ems.press/content/serial-article-files/42283).
* **A warning about a purported uniqueness counterexample.** Kessler's §1.3 also discusses a unique-state example from earlier literature, but explicitly explains that its claimed failure uses an incorrect separating boundary and disappears with the interaction boundary. That example must not be cited as proving that uniqueness alone fails for the present kind of separator. This audit has not established a general uniqueness-to-global-Markov theorem or its negation under the present hypotheses. [Kessler, 1985, §1.3](https://ems.press/content/serial-article-files/42283).
* **Signed uniqueness transfer.** Newman's Theorem 2 compares zero-field signed pair interactions with their absolute-coupling ferromagnet; the paper explicitly restricts its model to no external field. It does not directly prove the pinned-plane statement above. [Newman, Theorem 2 and §1](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf).
* **Arbitrary-field comparison.** Ding–Song–Sun prove field and boundary-influence comparison for ferromagnetic couplings \(J_e\ge0\), allowing inhomogeneous fields and pinnings. That hypothesis appears in their model definition. The frustrated transverse couplings here violate it; removing that hypothesis would require a new proof. [Ding–Song–Sun, Theorem 1.1, arXiv v3](https://arxiv.org/pdf/2107.09243).
* **Global specification.** Fernández–Pfister's global-specification and almost-sure continuity results used in this search concern monotonicity-preserving local specifications. The signed twist is not such a specification in its spin order, so these results do not close the gap without an additional reduction. [Fernández–Pfister, abstract and construction](https://webspace.science.uu.nl/~ferna107/papers/amsglobal.pdf).

## Graphical route still open

Free-volume signed Edwards–Sokal bonds are dominated by the corresponding free ferromagnetic FK bonds. Taking the already identified thermodynamic limit and using critical ferromagnetic uniqueness gives an actual signed joint law with no infinite occupied cluster. Conditional on its bonds, the spins on distinct finite signed clusters have independent fair root signs.

These are useful facts, but no completed proof here turns them into (3). After conditioning the entire plane spin configuration, the bond law changes. Its cluster compatibility and weights must be tracked, and conditional independence of finite-cluster root signs before this conditioning is not conditional independence of the two half-space spin laws after it. Wiring the whole pinned plane in an upper FK model also creates boundary connections that the original no-infinite-cluster assertion does not control.

An averaged argument using an appropriate stopping-region coupling under the actual joint law remains a plausible direction. It is not an adopted lemma. No enumeration, numerical scan, or existing spectral verification was rerun for this audit.
