# Independent review of exact singleton-product transport

Written 2026-10-06 by the peer-capacity/literature-review agent in this research unit. This is an independent mathematical cross-review of the new current argument, not the author's self-review. The final proof, complete checker, and complete report have been read. The source artifacts have been independently hashed. This review is frozen after receipt of the root investigator's successful single replay and byte comparison.

## 1. Verdict and reviewed scope

The finite-graph transport proof is valid. The argument changes the added source pair and the connection target together, so the previously unresolved remote-source comparison is unnecessary. The first current may share a source with the added pair. Keeping its complete inside and outside source partitions makes the required component identity exact.

For an odd list of port occurrences \(P\), define

\[
D(x;P)=\sum_{i\in P}G_{xp_i}\,g(P\setminus i)-g(xP).
\tag{R1}
\]

The proved pure-spin conclusion is

\[
\boxed{D(u;P)\geq G_{uw}D(w;P)\geq0.}
\tag{R2}
\]

Here the second inequality uses the ordinary pairing-defect sign, which the same multiplicity proof and the finite clone extension retain. All couplings are finite and nonnegative. Repeated port labels, a port at either root, and coincident roots are allowed in the pure-spin conclusion. The explicitly stated current remainder first requires distinct ports avoiding distinct roots and positive source partition functions.

The ghost construction then proves, for every finite list \(P\), including either parity, repetitions, and the empty list, in every finite ferromagnetic Ising model with finite site fields \(h_x\geq0\),

\[
\boxed{
0\leq \operatorname{Cov}_h(\sigma_u,\sigma_P)
\leq \sum_{i\in P}
\operatorname{Cov}_h(\sigma_u,\sigma_{p_i})
\langle \sigma_{P\setminus i}\rangle_h .
}
\tag{R3}
\]

I find no mathematical gap in these conclusions, their single-bridge application, or the stated distinction between transport positivity and a quantitative multipoint spatial modulus. No claim of priority over the literature is established by this review.

The final source-file pins and the distinction between static inspection and the root investigator's executable replay are recorded in Section 9.

## 2. The component comparison really allows shared sources

Use a finite connected graph with \(0<J_e<\infty\), current weights \(w(n)=\prod_e J_e^{n_e}/n_e!\), and \(Q^{T,B}=\mu_T\otimes\mu_B\). Let \(T\) be any even set and \(B=\{u,w\}\). To compare the event \(p\leftrightarrow B\), explore the component \(C_p\) from \(p\), and restrict to a record \(C_p=S\) that avoids both vertices of \(B\).

All crossing edges have count zero in both colors. Put \(H=G\setminus S\). The first inside current has sources \(T\cap S\), which can be nonempty, and the second inside current has no sources under either law. If \(I_{T\cap S}(S;p)\) denotes their common inside weight with the full inside vertex set connected to \(p\), the two records are

\[
\begin{aligned}
Q^{T,B}(C_p=S)
&=\frac{I_{T\cap S}(S;p)\,Z_{T\setminus S}(H)\,Z_B(H)}
{Z_T(G)Z_B(G)},\\
Q^{T,0}(C_p=S)
&=\frac{I_{T\cap S}(S;p)\,Z_{T\setminus S}(H)\,Z_0(H)}
{Z_T(G)Z_0(G)}.
\end{aligned}
\tag{R4}
\]

Thus the valid multiplicative identity is

\[
Q^{T,B}(C_p=S)
=Q^{T,0}(C_p=S)\,
\frac{G_{uw}(H)}{G_{uw}(G)}
\leq Q^{T,0}(C_p=S).
\tag{R5}
\]

GKS domain monotonicity supplies the inequality. If the common inside factor or first-current outside factor vanishes, both records vanish. If the added pair cannot be connected in \(H\), its record alone vanishes. There is no division by a zero record probability. The full-graph denominator \(G_{uw}(G)\) is positive under the current proof's assumptions.

Summing (R5) over records avoiding \(B\), and then taking complements, gives

\[
Q^{T,B}(p\leftrightarrow B)\geq Q^{T,0}(p\leftrightarrow B).
\tag{R6}
\]

The special case needed by the theorem has \(T=A_w=\{w\}\cup P\). Its shared source \(w\) stays outside every explored record. Nothing requires \(T\cap S=\varnothing\), and no cancellation of the first current is performed before its complete source partition is retained. This is precisely where the new argument differs from the invalid remote-source shortcut.

I reopened the [Duminil-Copin–Lis–Qian primary PDF](https://www.unige.ch/~duminil/publi/2021XORII.pdf), dated 23 November 2021, and read Section 3.2 through Lemma 3.3 and its proof, on printed pages 15–17. Its newly added source set is contained in one connection target, while the other current's sources are arbitrary. The present application obeys that hypothesis. The explicit factorization (R4) independently checks the graph and source geometry used here.

## 3. Every multiplicity and normalization matches

For distinct \(u,w\) outside an odd set \(P\), let \(A_x=\{x\}\cup P\), \(f_x=g(A_x)\), \(Q_x=Q^{0,A_x}\), and

\[
K_x=|P\cap C_x|,\qquad \Omega_x=E_{Q_x}K_x.
\]

Every component of a current with total boundary \(A_x\) contains an even number of \(A_x\)-vertices. The component containing \(x\) therefore contains an odd, positive number of ports. Hence \(K_x-1\geq0\) pointwise. Switching \(x,p\) gives

\[
G_{xp}g(P\setminus p)=f_x Q_x(x\leftrightarrow p),\qquad
D(x;P)=f_x E_{Q_x}(K_x-1).
\tag{R7}
\]

There is no factor two in this identity. The sum counts every marked port once.

Under the augmented law \(\widetilde Q_w=Q^{A_w,\{u,w\}}\), the pair current itself connects \(u,w\). Therefore its number of ports reaching \(\{u,w\}\) is \(K_w\). Under \(Q_w\), that number is exactly

\[
K_w+M_u^{w,P},\qquad
M_u^{w,P}=|P\cap C_u|\mathbf1_{\{w\notin C_u\}}.
\]

When the two roots are connected, the second term is zero; otherwise the two port sets are disjoint. Summing (R6) over the ports proves

\[
\widetilde\Omega_w\geq \Omega_w+E_{Q_w}M_u^{w,P}.
\tag{R8}
\]

This is an expectation comparison under the stated unconditioned two-current laws. It is not support domination, a statement with the first current frozen, or the unresolved comparison with a remote extra source set.

Next switch \(u,w\) between \((0,A_u)\) and \((\{u,w\},A_w)\). The total source boundary is preserved because \(\{u,w\}\mathbin\triangle A_w=A_u\). For any integrable function \(F\) of the total current,

\[
f_u E_{Q_u}[F\mathbf1_{\{u\leftrightarrow w\}}]
=G_{uw}f_w E_{\widetilde Q_w}F.
\tag{R9}
\]

The left weight is \(Z_{A_u}/Z_0\) divided by \(Z_0Z_{A_u}\); the right weight is \(Z_{\{u,w\}}Z_{A_w}/Z_0^2\) divided by \(Z_{\{u,w\}}Z_{A_w}\). Both reduce to the same denominator \(Z_0^2\). The connection condition is automatic on the augmented side. This is the ordinary switching identity, as stated in [Aizenman–Duminil-Copin, Section 3.1, Lemma 3.3, equation (3.6)](https://arxiv.org/html/1912.07973v4#S3.SS1), which I reopened and checked.

Taking \(F=K_u-1\), noting \(K_u=K_w\) under the augmented law, and retaining the complementary event gives

\[
\begin{aligned}
D(u;P)-G_{uw}D(w;P)
={}&f_u E_{Q_u}[(K_u-1)\mathbf1_{\{u\not\leftrightarrow w\}}]\\
&+G_{uw}f_w(\widetilde\Omega_w-\Omega_w)\\
\geq{}&
f_u E_{Q_u}[(K_u-1)\mathbf1_{\{u\not\leftrightarrow w\}}]
+G_{uw}f_w E_{Q_w}M_u^{w,P}\geq0.
\end{aligned}
\tag{R10}
\]

The sign is supplied separately for both displayed terms. No unproved comparison is substituted into the switch.

A useful exact check is to define the nonnegative gains

\[
\Gamma_p=\widetilde Q_w(p\leftrightarrow\{u,w\})
-Q_w(p\leftrightarrow\{u,w\}).
\]

Then the second term of (R10) is exactly

\[
G_{uw}f_w\left(E_{Q_w}M_u^{w,P}+\sum_{p\in P}\Gamma_p\right),
\quad
\Gamma_p=
\sum_{\substack{S\ni p\\S\cap\{u,w\}=\varnothing}}
Q_w(C_p=S)\left[1-\frac{G_{uw}(G\setminus S)}{G_{uw}(G)}\right].
\tag{R11}
\]

This supplies a fully positive finite decomposition of the slack. It uses two currents, and does not require an allocation argument in a three-current ensemble.

## 4. Repeated occurrences need the finite clone argument

The native parity argument must not be applied directly to a port list containing a root or repeated labels. The note correctly proves a separate pure-spin extension.

For each occurrence \(p_i\), attach a distinct pendant spin \(p_i'\) with a common finite coupling \(L>0\). Summing this spin contributes \(2\cosh L\), independent of the original configuration, so all original normalized correlations are unchanged. Conditional independence of the pendants gives

\[
E(\sigma_{p_i'}\mid\sigma)=t\sigma_{p_i},\qquad t=\tanh L>0.
\]

For either original root \(x\), the \(k\)-point term is multiplied by \(t^k\), the root-pendant two-point term by \(t\), and its \((k-1)\)-pendant spectator moment by \(t^{k-1}\). Thus

\[
D_{\rm clone}(x;P')=t^k D(x;P),\qquad
G_{uw}^{\rm clone}=G_{uw}.
\tag{R12}
\]

Every port in \(P'\) is distinct and avoids the original roots. Applying (R10) on the enlarged graph and dividing by \(t^k\) proves the pure-spin transport and \(D(x;P)\geq0\) for the original list. Repetitions cancel inside original spin products only after the occurrence factors have been accounted for. No infinite coupling or coincident-vertex limit is involved.

Finite spin moments are continuous in the couplings. Adding positive \(\epsilon\)-couplings on the complete finite graph and then letting \(\epsilon\downarrow0\) covers zero edges, disconnected graphs, and vanishing current source partitions. This continuation is made for the denominator-free spin inequality. It does not create a normalized current law with a zero source partition. If \(u=w\), the transport assertion is the identity using \(G_{uu}=1\).

## 5. The ghost proof covers both parities

Add one zero-field ghost \(w\) with ferromagnetic couplings \(J_{wx}=h_x\). Conditional on \(\sigma_w=+1\), the original graph has exactly the desired finite nonnegative field. Global spin-flip symmetry of the enlarged model gives, for a physical occurrence list \(L\),

\[
\langle\sigma_L\rangle_h=
\begin{cases}
g(L),&|L|\text{ even},\\
g(wL),&|L|\text{ odd}.
\end{cases}
\tag{R13}
\]

For an odd physical list \(P\), the upper-bound slack in (R3) is exactly \(D(u;P)-G_{uw}D(w;P)\): \(m_x=G_{wx}\), the two-point conditional covariance is \(G_{up}-G_{uw}G_{wp}\), and each spectator moment has even length. This verifies all three terms of the covariance subtraction, rather than replacing an uncentered pair kernel by a covariance without proof.

For an even physical list, use the odd occurrence list \(P^\sharp=(P,w)\). The ghost port is legitimate only because Section 4 has already extended the spin theorem to occurrences at a root. Its coefficient is exactly

\[
G_{uw}-G_{uw}G_{ww}=0,
\]

while every original port's spectator moment is \(g(w(P\setminus i))=\langle\sigma_{P\setminus i}\rangle_h\). The product itself becomes \(\sigma_P\) after conditioning the ghost. Hence the same transport slack gives (R3), including \(P=\varnothing\). This parity extension is valid for every finite field \(h_x\geq0\), without requiring strictly positive fields.

For two ports the slack is \(-\kappa_{3,h}(u,a,b)\). For three ports it is

\[
-\kappa_{4,h}(u,a,b,c)
-\sum_{p\in\{a,b,c\}}m_p\kappa_{3,h}(u,P\setminus p),
\tag{R14}
\]

so the coefficient-one inequality follows exactly. The previous degree-six Ellis–Monroe separation is not contradicted: it excluded one restricted linear cone of certificates, whereas (R4)–(R10) use a different comparison. I do not represent my earlier literature audit as an independent second proof of the new theorem.

## 6. Single bridge and infinite-volume scope

For two zero-field halves joined by a sole edge \(ww'\) of strength \(K\), integrating either half leaves the normalized law on the other unchanged. Put \(t=\tanh K\). In the mirrored case, the signed pairing-defect slack reduces to

\[
D(u;P)-tG_{uw}D(w;P)
=(1-t)D(u;P)+t[D(u;P)-G_{uw}D(w;P)]\geq0.
\tag{R15}
\]

The same argument includes the \(t=1\) limit at the level of finite spin correlations. It proves the earlier single-bridge sign. It does not remove a collection of other cross-bonds or justify conditioning on fields of arbitrary signs, so a general matching-reflection inequality remains outside the present result.

The pure-spin inequality passes to the prescribed critical free state with all marks fixed before free-box exhaustion. Only finite sums and products of bounded spin observables are involved. Neither current-component convergence nor a three-current infinite-volume law is needed for this passage.

For the distinct-source remainder, divide (R9) by its value at \(F=1\). The augmented total-current law is exactly the total law of \(Q_u\) conditioned on \(u\leftrightarrow w\). At fixed critical marks this event has positive probability \(q_u=G_{uw}f_w/f_u\). The previously audited finite-component passage under \(Q_u\) therefore suffices to pass total-current observables through this conditional law. There is no independent claim of finiteness for a new arbitrary augmented ensemble, and no extension to arbitrary unions of three currents. No infinite-field assertion is needed for the finite-field theorem.

## 7. The spatial-rate limitation is mathematically substantive

The note's final rate discussion is consistent with the new exact theorem. With \(a_x=D(x;P)/S_x\), \(\lambda=S_w/S_u\), and \(g=G_{uw}\), transport in both directions is precisely

\[
g\,a_u\leq \lambda a_w\leq g^{-1}a_u.
\tag{R16}
\]

A common relative modulus for the two-point terms transfers to the positive sum \(S_x\), because the spectator weights agree at the two roots. Nevertheless, for fixed distinct neighboring roots, \(g<1\) stays a fixed number as the ports recede. Even \(\lambda=1\) leaves a nonshrinking interval for positive \(a_u\).

I checked the stated scalar example \(a_u=1/2\), \(a_w=1/2+\eta\). Its bounds on \(\eta\) ensure (R16), \(1\leq\Omega_x\leq k\), and the elementary source-ratio bounds, while \(f_w/f_u=1-2\eta\) and \(\Omega_w-\Omega_u=4\eta/(1-2\eta)\). Arbitrarily slow \(\eta\downarrow0\) therefore defeats the proposed inference from those scalar inputs alone. The note correctly does not call this an Ising correlation assignment.

Under \(Q_u\), let \(I=\mathbf1_{\{u\leftrightarrow w\}}\), \(q_u=G_{uw}f_w/f_u\), \(\delta_u=\operatorname{Cov}(K_u-1,I)\), and \(\alpha_u=\widetilde\Omega_w-\Omega_w\). Equation (R9) gives

\[
\delta_u/q_u=\widetilde\Omega_w-\Omega_u,\qquad
\Omega_w-\Omega_u=\delta_u/q_u-\alpha_u.
\tag{R17}
\]

Thus the new positive augmentation term does not estimate the remaining covariance. In particular, neighboring roots do not make the event \(u\leftrightarrow w\) a function of their single connecting edge.

I also checked the use of the previously proved exterior observable \(\widehat K_W=K_u+M_W^{u,P}\). Since \(0\leq I\leq1\),

\[
\left|\operatorname{Cov}(\widehat K_W,I)-\delta_u\right|
=|\operatorname{Cov}(M_W^{u,P},I)|
\leq E M_W^{u,P}.
\tag{R18}
\]

The old nonroot estimate controls this error. It does not bound the remaining exterior/connection covariance. Therefore no quantitative odd-source spatial modulus, conformal Ward identity, pure-power normalization, or non-Gaussian critical scaling limit is established by the present transport theorem.

## 8. Independence, attribution, and literature boundaries

The source agent supplied the pair-in-target mechanism and finite-clone extension. The root investigator identified the even-list ghost addition and independently checked the transport chain. This review reconstructs the component factorization, every source switch and prefactor, the occurrence extension, the two ghost parities, and the rate discussion.

The previously frozen rooted-source review and reflected-multipoint review remain separate records of their respective earlier claims. Their finite conditional counterexamples still refute the particular shortcuts stated there. The present proof establishes a spin inequality without deciding the old singleton connection comparison with a remote added source set.

The primary-source check here consists of DLQ's pair-target source-monotonicity scope and its component argument, and the ordinary current switching identity in Aizenman–Duminil-Copin. These citations document the inputs. This review does not claim that a comprehensive search for earlier statements of (R2) or (R3) has established global novelty.

## 9. Frozen artifacts and executable verification

The complete final proof, all code in the checker, and the full JSON report were read. I independently calculated the following hashes from the local frozen bytes. The Git blob value uses the standard blob header followed by those bytes; no Git commit was created.

| Artifact | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| [Proof](../../../../../../../work/exact-singleton-product-transport.md) | 23870 | 68d7a5360dfd3ad085ca25357e84b8ae8053f08420800307e96eb1b4ecdc1482 | d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 |
| [Checker](../../../../../../../code/check_exact_singleton_product_transport.py) | 14115 | c67e3508ffa984e3737c45752acd6900dc8aaa62c9f9770f2350d5df523375d4 | 54ccbd73ea2e5ba2f43d226fdb681df16e841cec |
| [Report](../../../../../../../output/exact-singleton-product-transport-checks.json) | 16819 | d9eb78231edd8d4baf6c3084e0801dffc08dd0748027da8ee28d4654ff22e36d | 29ec8aa44366de17edbee0aae3d7cd80f758ad1c |

For the dependency used in (R18), I read the explicit exterior-observable proof in source-multiplicity-response.md, Section 4, including (17a)–(17c), and the neighboring localization statements. Its frozen blob is ed714c80d02efcaac1d3136261465a64e5869dd6, previously independently checked in the rooted-source review. The earlier multiplicity identity was reconstructed directly in (R7). The single-bridge reduction was already fully audited in review-reflected-multipoint-response.md and has also been checked directly above. Neither that earlier review nor my own literature audit is counted as an additional independent validation of this new theorem.

### Exact compression and source normalization

Let \(e^{J_e}=n/d\). The single-edge classes zero, positive even, and odd have weights

\[
z=2nd,\qquad e=(n-d)^2,\qquad o=n^2-d^2
\]

after multiplication by a common factor \(2nd\). These are exactly \(1,\cosh J_e-1,\sinh J_e\), with no upper cutoff on the integer current. For two colors the five classes are

\[
z^2,\qquad e(2z+e),\qquad o(z+e),\qquad o(z+e),\qquad o^2.
\]

The first class has empty union support, the second has even-even parity and nonempty support, the middle two have the two possible single-odd parities, and the last has odd-odd parity. All observables in the current check depend only on these parities and union components. The compression therefore retains exactly the information they require.

The checker enumerates 243 single-current and 3125 double-current compressed configurations on one nonuniform five-cycle. It checks all \(32^2=1024\) source-partition products, including the zero odd-source sectors. Its retained laws are precisely \((0,A_u)\), \((A_w,0)\), and \((A_w,\{u,w\})\), with \(u=0,w=4,P=(1,2,3)\). Thus the native current part tests three ports; the theorem for every odd number of ports rests on the proof.

The component routine correctly merges complete connected components. Removing a recorded vertex set deletes all its incident edges; retaining the deleted vertices as isolated vertices does not affect the outside two-point ratio. The four port/component records consist of the two vertex sets \(\{1,2\}\) and \(\{2,3\}\), counted for the ports they contain. Both records have nonempty first-current inside sources and the first and second source sectors share \(w=4\). These are exactly the two source details that require attention in (R4).

Every pair-target comparison, both multiplicity identities, the connection normalizer \(q_u\), the weighted switch, and the three-term decomposition are checked with their own source-partition denominators. The code does not substitute a vacuum normalizer for the augmented law.

### Independent hand check of the retained current example

The five edge parameters are

\[
(t_{01},t_{12},t_{23},t_{34},t_{40})
=\left(\frac35,\frac5{13},\frac9{41},\frac{12}{37},\frac7{25}\right).
\]

The two paths from \(0\) to \(4\) have high-temperature weights \(7/25\) and \(324/19721\). Summing the cycle expansion gives

\[
G_{04}
=\frac{7/25+324/19721}{1+(7/25)(324/19721)}
=\frac{146147}{495293}.
\]

Deleting either recorded component leaves \(G_{04}=7/25\), so the exact record ratio is

\[
\frac{G_{04}(G\setminus S)}{G_{04}(G)}
=\frac{3467051}{3653675},
\]

as in the report. Independently putting the three reported positive remainder terms over their common denominator gives

\[
\frac{7810992000}{245315155849}
+\frac{2798731231395840}{121502879485918757}
+\frac{377801894338560}{121502879485918757}
=\frac{7045262786390400}{121502879485918757},
\]

the reported transport slack. This is a hand check of the retained example, not an additional graph enumeration.

### Direct spin and ghost checks

In the independent spin sum, multiplying each edge Boltzmann factor by \(nd\) gives \(n^2\) for aligned spins and \(d^2\) for opposite spins. The analogous field weights are \(n^2\) and \(d^2\) for positive and negative spins. These common factors cancel after normalization. All arithmetic is integral or rational.

The code matches every zero-field spin moment with the current partition ratio. It then checks two field choices on the same five-cycle: zero field and a fixed nonuniform nonnegative field, the latter including a zero field at one site. There are 32 physical spin configurations and 64 configurations on each six-vertex ghost graph.

For every physical root, all 32 subsets and three additional repeated lists are tested. This makes 350 comparisons: 170 for even lists and 180 for odd lists. The code uses XOR for the parity source mask but removes individual occurrences in each spectator sum, so it treats repetitions correctly. Its even-list ghost transport explicitly includes the ghost as a port and therefore exercises the cancellation \(G_{uw}-G_{uw}G_{ww}=0\).

Every physical/ghost moment identity is checked independently of the covariance inequality, and each covariance slack is checked for exact equality with the appropriate ghost transport polynomial. Empty and singleton lists are required to give equality. The selected repeated lists exercise root-port coincidence and repeated cancellations. The arbitrary-list clone argument itself is an analytic proof, not a claim of exhaustive testing over all lists.

### Execution provenance and conclusion

This reviewer did not run the checker, alter any frozen source artifact, or add a graph search. The author supplied the displayed report after its targeted execution. The root investigator then reported one independent replay via uv, exit status zero, with the report byte-for-byte identical and all three source-file SHA-256 values matching the table above. The replay covered 3125 compressed double-current configurations, all 1024 source normalizations, four inside-source component records, and all 350 covariance comparisons. Its reported transport value was \(7045262786390400/121502879485918757\).

The mathematical review accepts the final source pair comparison, its three positive transport terms, the occurrence extension, and the all-parity nonnegative-field theorem. The executable has the stated limited purpose of checking normalizations and parity conversions on the retained example. Its finite scope does not stand in for the proof for arbitrary graphs.
