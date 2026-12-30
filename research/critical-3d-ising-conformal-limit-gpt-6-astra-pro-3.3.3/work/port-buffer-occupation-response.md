# Buffer ports and the remaining source-occupation response

Written 2026-10-06. Read-only peer baseline: `34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3`. This note gives a quantitative reduction of the one-edge occupation covariance to a conditional port response. The exterior term is controlled qualitatively in the actual infinite critical law by the stated current mixing theorem. The port term remains unestimated. An exact finite-current example shows why exterior mixing and parity neutrality alone cannot eliminate it.

## 1. Source audit and the correct ensemble extension

Primary source: [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, equations \(2.8\)–\(2.10\), and the proof in section 5. It applies in the infinite homogeneous law for \(d\ge3\): each sourced current has one endpoint in a fixed inner box and the other outside a sufficiently distant box; remaining currents are sourceless. The proof uses regular-scale averaging, equation \(5.7\), and the annulus-decoupling estimates \(5.13\)–\(5.27\). The three-dimensional argument chooses scales using the vanishing FK annulus-crossing probability, particularly \(5.20\)–\(5.21\); it states no numerical decay rate in the exterior scale. Neither arbitrary source-conditioned inner events nor finite-volume-uniform mixing is supplied.

Only the case of one sourced current is needed below. Write 

\[
\alpha_n(N)=\sup_{\substack{u\in\Lambda_n,\ r\notin\Lambda_N\\
I\in\mathcal F_n,\ F\in\mathcal F_{N}^{\mathrm{out}}}}
|\mathbb P^{ur}(I\cap F)-\mathbb P^{ur}(I)\mathbb P^{ur}(F)|,
\tag{1}
\]

at the actual nearest-neighbor critical point. The inner sigma-field uses edges with both endpoints in \(\Lambda_n\); the exterior one uses edges with both endpoints outside \(\Lambda_N\). The theorem gives \(\alpha_n(N)\to0\) for every fixed \(n\).

There is an important correction to a possible ensemble objection. The full theorem does not directly describe the source arrangement \((ur,st)\) around \(u\), since both \(s,t\) may be outside. Nevertheless, for an inner observable of the **first current alone**, (1) continues to control events depending on both exteriors under

\[
\mu=\mathbb P^{ur}\otimes\mathbb P^{st}.
\]

Indeed, integrate the independent second current from an exterior event. The resulting function of the first exterior is in \([0,1]\). Its layer-cake representation reduces the desired covariance to (1). In fact the second-current variable can contain that entire independent current. This argument does not extend (1) to arbitrary joint inner events of both currents.

## 2. Uniform occupation tails and a native exterior modulus

Let \(e=\{u,v\}\) have coupling \(J>0\), with both endpoints in the fixed inner window. Under a finite source-current law, conditioning on all other counts fixes the parity of \(n_e\). Its conditional law is a Poisson weight \(J^k/k!\), normalized on either the even or the odd nonnegative integers. Thus, in every feasible source sector,

\[
J\tanh J\le m_e:=\mathbb E n_e\le J\coth J,
\tag{2}
\]

and for \(z\ge0\),

\[
\mathbb E e^{z n_e}\le
\max\left\{\frac{\cosh(Je^z)}{\cosh J},
\frac{\sinh(Je^z)}{\sinh J}\right\}.
\tag{3}
\]

The bounds are independent of the graph, sources, and the conditioned parity. They pass to selected infinite free-current laws by finite-edge convergence and uniform exponential integrability. Put

\[
L_e=n_e/m_e,\qquad X_e=L_e-1.
\]

Then \(\mathbb E L_e=1\), and (2)–(3) imply constants \(c_J,C_J>0\) such that

\[
\mathbb E(L_e-K)_+\le C_Je^{-c_JK},\qquad
\mathbb E[|X_e|\mathbf1_{|X_e|>K}]\le C_Je^{-c_JK}.
\tag{4}
\]

For the endpoint move \(u\to v\), the factorial source identity also gives \(m_e=J G_{vr}/G_{ur}\), so \(L_e\) is precisely the normalized one-edge tilt used in the source-path note.

Let \(\mathcal Y\) be the sigma-field of both current exteriors outside \(\Lambda_N\). Define the native centered exterior response

\[
a_e(\mathcal Y):=\sup_{F\in\mathcal Y}|\mathbb E[X_e\mathbf1_F]|
=\frac12\mathbb E|\mathbb E[X_e\mid\mathcal Y]|.
\tag{5}
\]

For \(L_e^K=\min(L_e,K)\), two layer-cake integrations and section 1 give

\[
|\operatorname{Cov}(L_e^K,\mathbf1_F)|\le K\alpha_n(N).
\]

The covariance of the nonnegative tail with an indicator is at most its mean. Hence

\[
a_e(\mathcal Y)\le K\alpha_n(N)+C_Je^{-c_JK}.
\]

Optimizing \(K\), and defining \(\omega(t)=t\log(e/t)\) for \(0<t\le1\), \(\omega(0)=0\), proves

\[
\boxed{a_e(\mathcal Y)\le C'_J\omega(\alpha_n(N)).}
\tag{6}
\]

This is an actual-critical-model qualitative exterior estimate, uniform over the independent opposite source current. It does not estimate a global connection event merely because that event has distant anchors.

## 3. Exact finite port decoding

The next statements hold on any finite graph and, with a finite buffer, on an infinite locally finite graph. Let \(D\) be the buffer vertex set. Assign every edge meeting \(D\) to the buffer and every edge with both endpoints outside \(D\) to the exterior. Let \(P\) be the finite set of outside vertices adjacent to \(D\), together with any queried anchors lying inside \(D\), retained as labeled terminals. The union of the two buffer-current supports induces a partition \(\Pi\) of \(P\) by connectivity through these buffer edges. Isolated ports are singleton blocks.

The global union-current connection of the two anchors \(r,s\) is determined by the exterior support with the blocks of \(\Pi\) wired:

\[
\mathbf1_E=H(\Pi,Y),\qquad E=\{r\leftrightarrow s\},
\qquad H\in\{0,1\}.
\tag{7}
\]

This follows by decomposing a connecting path into maximal buffer and exterior portions; conversely, every partition connection is realized by buffer paths. In the intended source-local application both anchors lie outside the buffer, so no extra marked terminals are necessary. The set of possible partitions is finite. The construction works for current support or FK connectivity; it does not discard multiplicities when the local observable is an occupation count.

The key issue is the location of the partition. If \(D=\Lambda_N\), it involves the entire buffer up to its outer boundary, while \(X_e\) is supported in \(\Lambda_n\). Applying inner/exterior mixing to \(X_e\mathbf1_{\Pi=\pi}\) is unjustified: that product is not supported in the fixed inner window. If the buffer is shrunk to that inner window, the remaining decoder sees adjacent edges and no mixing gap remains. Enumerating ports alone does not resolve this tradeoff.

## 4. The missing conditional quantity, without a port-count loss

Let \(X=X_e\), and define

\[
b_e(\Pi\mid\mathcal Y)
:=\frac12\mathbb E\left|
\mathbb E[X\mid\Pi,\mathcal Y]-\mathbb E[X\mid\mathcal Y]
\right|.
\tag{8}
\]

This is the additional centered occupation response revealed by the port record after the exterior is known. It avoids a sum over all port partitions and division by rare partition probabilities.

**Proposition.** For every decoder \(0\le H\le1\),

\[
\boxed{|\operatorname{Cov}(L_e,H(\Pi,Y))|
\le a_e(\mathcal Y)+b_e(\Pi\mid\mathcal Y).}
\tag{9}
\]

**Proof.** Set \(m(Y)=\mathbb E[X\mid\mathcal Y]\) and 

\[
Z=\mathbb E[X\mid\Pi,\mathcal Y]-m(Y).
\]

Then

\[
\mathbb E[XH]=\mathbb E[m(Y)\mathbb E(H\mid\mathcal Y)]+\mathbb E[ZH].
\]

Both \(m\) and \(Z\) have mean zero. For any centered integrable real variable \(W\) and \(0\le f\le1\), \(|\mathbb E Wf|\le\tfrac12\mathbb E|W|\). Applying this twice proves (9). \(\square\)

Combining with (6) gives

\[
\boxed{|\operatorname{Cov}(L_e,\mathbf1_E)|
\le C'_J\omega(\alpha_n(N))+b_e(\Pi\mid\mathcal Y).}
\tag{10}
\]

No smallness of \(b_e\) is proved. It is a concrete conditional estimate that would complete this particular exterior-reduction step, not a consequence of ordinary mixing.

There is an alternative geometric sufficient condition. If an exterior event \(F\in\mathcal Y\) satisfies \(\mathbb P(E\triangle F)\le\eta\), truncation with (4) gives

\[
\mathbb E[|X|\mathbf1_{E\triangle F}]
\le K\eta+C_Je^{-c_JK}\le C''_J\omega(\eta).
\]

Therefore

\[
\boxed{|\operatorname{Cov}(L_e,\mathbf1_E)|
\le C_J\{\omega(\alpha_n(N))+\omega(\eta)\}.}
\tag{11}
\]

One possible exterior certificate is ambiguity between all ports free and all ports wired. If these two exterior connectivity decisions agree, every intermediate partition gives the same decision. The probability of their disagreement bounds an exterior reconstruction error \(\eta\). No suitable critical bound for this ambiguity event is supplied here. In particular, a first source inside the buffer cannot be made sourceless outside it by simply forgetting its required exit.

The port identities and tail bounds are uniform finite-graph facts. The cited mixing theorem is an infinite-law input. This note does not replace it by a finite-volume-uniform estimate. Use for a spin-ratio definition of \(p_a^{\mathrm{crit}}\) must retain the fixed-mesh current/spin identification through the prescribed exhaustion; no interchange of exterior supremum and box limit is asserted.

## 5. An exact five-vertex current obstruction

Take the path

\[
r-u-v-s-t
\]

with all four couplings \(J>0\), and independent current sources \(\{u,r\}\), \(\{s,t\}\). On a tree, each edge parity is fixed by its cut source parity. The edge counts are consequently independent across edges after source conditioning, with the even or odd Poisson laws used above.

Let \(e=uv\) and \(f=vs\). Both currents have even counts on these two bridge edges. For \(g=e,f\), put \(B_g=\{n_g+m_g>0\}\). Writing \(q=\tanh^2J\),

\[
\mathbb P(B_g)=1-\cosh(J)^{-2}=q,
\qquad \mathbb E n_e=J\tanh J.
\]

The source paths \(r-u\) and \(s-t\) are present. Thus

\[
E=B_e\cap B_f,\qquad \mathbb P(E)=q^2.
\]

For \(L=n_e/(J\tanh J)\), \(\mathbb E[L\mathbf1_{B_e}]=1\), since \(n_e>0\) implies \(B_e\). Independence across edges now gives the exact result

\[
\boxed{\operatorname{Cov}(L,\mathbf1_E)=q(1-q)>0.}
\tag{12}
\]

Nevertheless \(n_e\) is independent of every count off \(e\): exterior mixing is perfect. Take the buffer \(D=\{r,u\}\), whose incident edges include \(e\), and retain the anchor \(r\) as a labeled terminal. Both crossing counts on \(e\) are even, so restricting either current induces no additional exterior source parity; the second exterior keeps precisely its original pair \(s,t\). Thus perfect parity neutrality also holds at the cut. The missing information is whether the buffer support connects the port \(v\) to the first source cluster.

For the elementary port record \(\Pi=\mathbf1_{B_e}\), \(Y=\mathbf1_{B_f}\), one has \(a_e(\mathcal Y)=0\) and

\[
b_e(\Pi\mid\mathcal Y)=1-q.
\]

The example can have an arbitrarily long bridge of \(k\ge2\) edges. Edge independence and zero bridge parities persist, while the covariance becomes \(q^{k-1}(1-q)>0\). It rules out an implication whose only error is an ordinary mixing coefficient or a source-parity error. It does not rule out a bound using a genuine reconstruction/port modulus. This is a finite ferromagnetic graph, not a marginal or a counterexample for the infinite critical three-dimensional lattice.

## 6. Why the peer buffer theorem does not estimate this term

The inspected peer note is [mixed-buffer-exterior-neutrality.md at the pinned commit](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/mixed-buffer-exterior-neutrality.md). Its equations (12)–(15) preserve a restricted component record and compare an induced exterior source mixture to a sourceless law on the **record-dependent deleted graph**. Its large-buffer estimate places both source marks in the inner region and averages them with their positive source weights. Neither a record-independent exterior law nor occupation/port independence is asserted. The finite example above is consistent with this distinction. The reflected localization theorem underlying the peer's quantitative bound is not independently recertified in this note.

A second exact restriction is the price of extracting a distant fixed source pair from positive source averaging. If \(w\) is supported on two distinct sites \(u,r\), the probability of distinct ordered marks is

\[
\pi_{\ne}
=\frac{2w_uw_rG_{ur}}{w_u^2+w_r^2+2w_uw_rG_{ur}}
\le\frac{G_{ur}}{1+G_{ur}},
\tag{13}
\]

by \(w_u^2+w_r^2\ge2w_uw_r\), with equality at equal weights. The diagonal marks are retained in that ensemble. If a nonnegative error variable on the joint marked experiment has mean at most \(\rho\), conditioning on distinct marks gives only the bound \(\rho/\pi_{\ne}\); an appropriate joint-law comparison can be treated similarly with its own conditioning constants. A bound on a signed averaged response or on an unmarked marginal does not imply this estimate, because cancellation or loss of the marks can conceal the conditional error. In the nonnegative-error deduction, the potentially lost factor is at least order \(1/G_{ur}\). This is a limitation of that deduction, not a lower bound on the actual conditional error. Under \(G_{ur}\asymp a^{2\Delta}\), such conditioning can lose \(a^{-2\Delta}\). Changing nonnegative weights on the same two sites cannot remove the cost.

## 7. The rate required by a conformal argument

If a choice \(N=N(a)\to\infty\) fits between the fixed source window and the other macroscopic sources, then (6) gives an exterior occupation response \(o(1)\), without an assumed critical exponent. Equations (10) or (11) would extend this to the global connection event if \(b_e\to0\), or if a reconstruction error \(\eta\to0\), were proved.

The subsequent [annealed domain argument](annealed-domain-mixing.md) obtains the zeroth-order conclusion for this particular four-source connection event by a different route. In the far-source regimes proved there, it controls \(p_{vr;st}-p_{ur;st}\), and the exact one-edge transport identity gives
\[
\operatorname{Cov}(L_e,\mathbf1_E)
=p_{vr;st}-p_{ur;st}+R_e,\qquad
0\le R_e\le \frac{G_{us}G_{ut}}{G_{st}}\longrightarrow0.
\]
Consequently this specific global occupation covariance is \(o(1)\). That result bypasses the unestimated generic port modulus; it does not prove \(b_e\to0\) for every decoder. The remaining rate issue below concerns the first-order signed Ward response.

Neither conclusion is an \(o(a)\) estimate. The existing special-conformal finite-difference Ward expression divides a signed sum of one-edge responses by \(a\). Bounding every summand separately would require, for example,

\[
\omega(\alpha_n(N(a)))+b_e=o(a),
\quad\text{or}\quad
\omega(\alpha_n(N(a)))+\omega(\eta_a)=o(a),
\tag{14}
\]

which the qualitative mixing theorem does not provide. An individual coordinate response of a nonconstant differentiable limiting \(p\) can naturally be order \(a\); requiring all individual responses to be \(o(a)\) would be stronger than conformal covariance. The appropriate goal may instead be cancellation of their signed special-conformal combination. No cancellation of the conditional port terms has been proved here.

The new reusable content is therefore (6), (9)–(11), the finite obstruction (12), and the positive-source conditioning bound (13). They identify exactly which extra information is required before a buffer argument can become a conformal Ward estimate.
