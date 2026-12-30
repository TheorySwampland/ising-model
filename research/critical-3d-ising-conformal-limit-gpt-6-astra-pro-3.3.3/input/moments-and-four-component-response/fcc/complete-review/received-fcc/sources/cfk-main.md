# FK completion of the original current source

Unit: Ising 3.3.6. Date: 2026-10-09. This manuscript develops the [current-color interface](../../../../mce/review-preparation/received-mpc/prior-selected/sources/peer336/work/current-color-source.md) one step further. It couples the same original sourced-plus-vacuum currents to the actual two-replica colored FK model, bounds the information in that complete FK output after the source marks are hidden, and proves total-variation convergence of complete current components at fixed source in the prescribed critical cubic free state.

The finite graphical couplings and the predecessor's colored-FK nonpercolation theorem are credited inputs. The new argument joins them with the original hidden-mark normalization and makes the current-component limit explicit. Qualitative current-component completion and summable-source mixtures already have published predecessors, identified below; this manuscript supplies an independent route for the new source-color interface and does not claim priority for those completion conclusions. It does not give a macroscopic fourth-deficit lower bound.

## 1. Finite physical measures and notation

Let \(G=(V,E)\) be a finite free zero-field ferromagnet at positive edge couplings \(J_e\). Take a nonzero nonnegative source \(w\), and write
\[
X=\sum_xw_x\sigma_x,\quad
C=\langle X^2\rangle_J,\quad
\delta=\frac{3C^2-\langle X^4\rangle_J}{2C^2}.
\tag{F1}
\]
All repeated ordered source labels are retained. The original marked current law \(\mathcal Q_w\) samples
\[
\pi(x,y)=\frac{w_xw_yG_J(x,y)}C,\qquad
n_1\sim\mathbf P_J^{\{x\}\triangle\{y\}},\qquad
n_2\sim\mathbf P_J^\varnothing,
\tag{F2}
\]
independently conditional on the ordered pair. Put \(N=n_1+n_2\), and let \(K\) be its complete support component containing the marked vertex \(x\).

The [reviewed current-color theorem](../../../../mce/review-preparation/received-mpc/prior-selected/sources/peer336/work/current-color-source.md) gives each complete \(N\)-component an independent fair color \(q=\pm1\). Its marked component has sign \(S\). For a fixed pair, conditional on \(q\), the total integer current \(N\) is exactly
\[
\mathbf P_{H(q),2J}^{\{x\}\triangle\{y\}},
\qquad H(q)=\{uv\in E:q_u=q_v\}.
\tag{F3}
\]
This follows directly from (CC7), not from a monotonicity statement.

Define the base joint allocation-FK law \(\mathcal B\) as follows. First sample the actual overlap \(q=\sigma\tau\) of two independent original Ising replicas. Conditional on \(q\), sample free FK with cluster weight two and edge parameters \(1-e^{-4J_e}\) on \(H(q)\). Retain all vertices, allocations and FK edges; denote the FK graph by \(\Omega\). Its components have constant \(q\)-color.

This is the usual joint colored FK model of the two rotated spin fields. Equivalently, sample the two original spins and independent edge coins; an edge opens with probability \(1-e^{-4J_e}\) if \(q_u=q_v\) and \(\sigma_u=\sigma_v\), and otherwise stays closed. This equivalent local construction will be used in the critical passage.

## 2. The credited single-current augmentation

For a finite graph at couplings \(L_e>0\), let \(n\sim\mathbf P_L^A\). Add independent Bernoulli edges with probabilities \(1-e^{-L_e}\), independent of the full current. The standard source coupling is
\[
\operatorname{supp}n\cup\zeta
\ \stackrel{\rm law}{=}\
\phi_{1-e^{-2L},\,2}^{\rm free}(\,\cdot\mid\mathcal F_A),
\qquad
\phi_{1-e^{-2L},\,2}^{\rm free}(\mathcal F_A)
=\frac{\mathcal Z_A(L)}{\mathcal Z_\varnothing(L)}.
\tag{F4}
\]
Here every FK component must meet \(A\) evenly. For a two-point source this is its connection event; for a repeated mark it is automatic.

The direct primary input is Aizenman, Duminil-Copin, Tassion and Warzel, [Emergent Planarity in two-dimensional Ising Models with finite-range Interactions, author PDF dated 5 March 2018](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf), Section 3.2, Theorem 3.2 and its proof, together with Proposition 3.1, equation (3.6). The graphical statement is for arbitrary finite graphs despite the planar applications elsewhere in the paper. Hansen–Jiang–Klausen [arXiv:2506.10765v2](https://arxiv.org/html/2506.10765v2), equation (4), Proposition B.32 and Appendix B.3 give the same input. The [source audit](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/source-variance-literature-note.md) records the parameter and partition conventions.

For clarity, its elementary parameter check is short. Current parity has the source high-temperature law with weights \(t_e=\tanh L_e\). Given parity, an even edge is positive with probability \(1-\operatorname{sech}L_e\), independently on the even edges; an odd edge is already positive. The extra coins combine to
\[
1-e^{-L_e}\operatorname{sech}L_e=\tanh L_e.
\]
For a fixed resulting graph, the number of its subgraphs with boundary \(A\) is the number of its even subgraphs whenever \(\mathcal F_A\) holds. This count produces the FK factor \(2^{k(\Omega)}\). The source-event normalization in (F4) is one original spin correlation, with no square.

Apply (F4) to (F3), at couplings \(L=2J\) on \(H(q)\). Thus, conditional on the original current-color sample, add coins
\[
\zeta_e\sim\operatorname{Bernoulli}(1-e^{-2J_e})
\quad(e\in H(q)),\qquad
\Omega=\operatorname{supp}N\cup\zeta.
\tag{F5}
\]
There are no new integer vacuum currents. Every original current component is contained in an FK component with the same allocation color. In particular,
\[
K\subseteq C_x(\Omega).
\tag{F6}
\]

## 3. Exact marked FK output

Let \(\phi_q\) denote the conditional base FK law under \(\mathcal B\). For the fixed pair \(x,y\), the current-color theorem gives the coloring density
\[
\frac{G_{H(q),2J}(x,y)}{G_J(x,y)}
\]
against the physical overlap law. Conditional on that output, (F4) gives the FK density
\[
\frac{\mathbf1_{\{x\leftrightarrow y\text{ in }\Omega\}}}
{G_{H(q),2J}(x,y)}
\]
against \(\phi_q\). Zero conditional correlations have zero joint pair-color mass and need not be divided by. For repeated marks both correlations in the conditional source event are one.

Multiplying these factors by the original pair weight in (F2) cancels every intermediate correlation. The exact joint output is
\[
\boxed{
\operatorname{Law}(x,y,q,\Omega)
=\frac{w_xw_y}{C}
\mathbf1_{\{x\leftrightarrow y\text{ in }\Omega\}}\,
\mathcal B(dq,d\Omega).
}
\tag{F7}
\]
No replacement of the original current or mark law occurs.

For an FK component \(D\), write \(W_D=\sum_{x\in D}w_x\), and define
\[
\rho=\frac1C\sum_{D\in\mathcal C(\Omega)}W_D^2,\qquad
\rho_\pm=\frac2C
\sum_{\substack{D\in\mathcal C(\Omega)\\q(D)=\pm}}W_D^2.
\tag{F8}
\]
The sums include isolated vertices and all diagonal mark contributions. Hiding the original marks in (F7) gives
\[
\boxed{
\operatorname{Law}(q,\Omega)=\rho\,\mathcal B,\qquad
\operatorname{Law}(q,\Omega\mid S=\pm)=\rho_\pm\,\mathcal B.
}
\tag{F9}
\]
Indeed fixing the marked sign inserts \(2\mathbf1_{\{q_x=\pm\}}\), because \(S\) was fair independently of the uncolored current-and-mark record. The densities have mean one and satisfy \(\rho=(\rho_++\rho_-)/2\).

Projecting away the FK edges recovers
\[
\mathbb E_{\mathcal B}(\rho\mid q)=m,\qquad
\mathbb E_{\mathcal B}(\rho_+\mid q)=f,\qquad
\mathbb E_{\mathcal B}(\rho_-\mid q)=g.
\tag{F10}
\]
Thus the FK output contains more information than the coloring; the two are not assigned the same variance or entropy by notation.

## 4. Information in the entire FK output

Under the base Edwards–Sokal construction, conditional on \(q,\Omega\), the first-replica signs are independent fair signs on the complete FK components. Therefore
\[
\rho=\mathbb E_{\mathcal B}\left[\frac{X^2}{C}\,\middle|\,q,\Omega\right],
\qquad
\rho_\pm=\mathbb E_{\mathcal B}\left[\frac{2P_\pm^2}{C}\,\middle|\,q,\Omega\right],
\tag{F11}
\]
where \(P_+=(X+Y)/2\), \(P_-=(X-Y)/2\).

Conditional Jensen and the original fourth moment give
\[
\boxed{
\mathbb E_{\mathcal B}\rho^2\le3-2\delta,\qquad
D(\rho\mathcal B\Vert\mathcal B)\le\log(3-2\delta)\le\log3.
}
\tag{F12}
\]
For the fixed-sign outputs the corresponding estimates are
\[
\boxed{
\mathbb E_{\mathcal B}\rho_\pm^2\le3-\delta,\qquad
D(\rho_\pm\mathcal B\Vert\mathcal B)\le\log(3-\delta).
}
\tag{F13}
\]
Here
\(\mathbb EP_+^4=(\mathbb EX^4+3C^2)/8\), with the same identity for \(P_-\).

Nonnegative-source Wick domination also gives, for every integer \(k\ge1\),
\[
\mathbb E_{\mathcal B}\rho^k,\ 
\mathbb E_{\mathcal B}\rho_+^k,\ 
\mathbb E_{\mathcal B}\rho_-^k
\le(2k-1)!!.
\tag{F14}
\]
For the unforced density use \(X^2/C\) in (F11). For \(\rho_+\), apply the same domination to \(P_+\) as a nonnegative linear source on the disjoint union of the two original replicas, with variance \(C/2\). The \(\rho_-\) statement follows by flipping the second replica. The common exponential ceiling is \((1-2\lambda)^{-1/2}\), \(0\le\lambda<1/2\).

These are bounds for the complete allocation-and-FK-edge output after both marks and the integer-current record have been hidden. They do not bound the entropy of the integer currents. For example, the parity of the total integer current reveals its distinct endpoints and lies outside the vacuum parity sector. Hiding the integers after the Bernoulli augmentation is essential for the absolute-continuity statement.

The sharper unforced coloring estimate \(\mathbb Em^2\le2-\delta\) remains the separate result of (CC14). The FK estimate (F12) must not be replaced by that smaller constant without another argument.

## 5. The frozen critical FK input

Specialize now to the prescribed homogeneous nearest-neighbor critical free state on \(\mathbb Z^3\), with \(J_e=\beta_c\). The source \(w\) remains finitely supported and fixed throughout this section and the following limit arguments.

The credited predecessor result is Defect Ultra,
[colored-cluster-nonpercolation.md at the frozen commit](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md),
whose Git blob is \(8dfdf81a30e2053922c3c384df079fff39ef6fc7\). Its exact path is also recorded in this unit's intake and the physical-source proof. The proof was read again for the present use; its status label alone is not an input.

The needed conclusions concern exactly the base \(\mathcal B\) just defined:

1. The free finite-box joint colored-FK laws converge locally to the law \(\mathcal B_c\) constructed from two critical free spin replicas and independent local FK coins.
2. Every plus and every minus FK component is finite \(\mathcal B_c\)-almost surely.
3. Complete FK components of any fixed finite collection of typed roots converge jointly in total variation.

The relevant proof chain is concrete. Finite modifications of the integrated plus-bond marginal give uniform two-sided finite energy. Stationarity and the primary Burton–Keane uniqueness theorem then give at most one infinite plus cluster. Before assuming convergence of a global connection event, local path events give its upper bound \(G_c(x,y)/2\). Critical two-point decay, a spatial second-moment average, and uniqueness exclude that infinite cluster. Color interchange gives the minus conclusion. Finally every specified finite complete cluster is a local event, and the finite-state masses sum to one after nonpercolation, giving total variation on the countable cluster space.

The union \(\Omega\) of the two FK colors is also nonpercolating: no open edge joins different allocations, so each union component is a component of one type. This does not invoke Burton–Keane for that union. It also does not claim that the allocation domains themselves are finite.

## 6. Local convergence of the original integer currents

This elementary step fixes the actual current law before identifying global components. Let \(A=\varnothing\) or a fixed two-point source. For a finite edge set \(F\), \(z_e\in[0,1]\), and every outer free box containing the source and \(F\),
\[
\begin{aligned}
\mathbb E_{\mathbf P_{J,\Lambda}^{A}}
\prod_{e\in F}z_e^{n_e}
&=\frac{\mathcal Z_{A,\Lambda}(J^{(z)})}
{\mathcal Z_{A,\Lambda}(J)}\\
&=
\frac{\left\langle\sigma_A
\exp\left\{\sum_{e=uv\in F}J_e(z_e-1)\sigma_u\sigma_v\right\}
\right\rangle_{J,\Lambda}}
{\langle\sigma_A\rangle_{J,\Lambda}},
\end{aligned}
\tag{F15}
\]
where only the indicated couplings are multiplied by \(z_e\).

Both spin observables are bounded local observables. The denominator converges to a strictly positive critical correlation; for distinct fixed endpoints, any fixed joining path and ferromagnetic monotonicity give a positive lower bound. For the empty source it equals one.

The finite-edge current laws are tight, since
\[
\mathbb E_{\mathbf P_{J,\Lambda}^{A}}n_{uv}
=J_{uv}
\frac{\langle\sigma_{A\triangle\{u,v\}}\rangle_{J,\Lambda}}
{\langle\sigma_A\rangle_{J,\Lambda}}
\le\frac{J_{uv}}{\langle\sigma_A\rangle_{J,\Lambda}}.
\tag{F16}
\]
The limiting generating functions in (F15) determine the probability law on each \(\mathbb N^F\) uniquely. Tightness and uniqueness therefore give the full finite-edge convergence, with consistent marginals. This defines the original infinite free current law \(\mathbf P^A_{J,c}\), without an extraction ambiguity. The local source constraints pass because every lattice vertex has finite degree.

Two independent finite currents converge to the product of those infinite current laws. The finite source-pair set and its probabilities in (F2) also converge. Hence the original \(\mathcal Q_{w,\Lambda}\) converges locally to the specific marked mixture \(\mathcal Q_{w,c}\) of these original independent critical currents. This step uses no conclusion about infinite components or their colors.

## 7. A source-uniform tail transfer at fixed source scale

Let \(T\) be any fixed finite set of vertices. For a cube \(B_L\) containing \(T\), let \(E_{T,L}\) be the event that an FK component from \(T\) leaves \(B_L\). This event is local: its first exit is witnessed by a path in \(B_L\) followed by one boundary edge. The current version is defined using \(\operatorname{supp}N\).

The finite coupling, inclusion (F6), and density (F9) give
\[
\begin{aligned}
\mathcal Q_{w,\Lambda}
\big(\exists v\in T:C_v(N)\not\subseteq B_L\big)
&\le
\mathbb E_{\mathcal B_\Lambda}
[\rho_\Lambda\mathbf1_{E_{T,L}}]\\
&\le
\sqrt{3-2\delta_\Lambda}\,
\mathcal B_\Lambda(E_{T,L})^{1/2}.
\end{aligned}
\tag{F17}
\]
This uses the same original current probability on the left; the augmentation only supplies a containing graph. The bound has no factor \(G(x,y)^{-1}\) from revealing a particular source pair.

For a fixed \(L\), pass the outer box to infinity using the already established local convergence on both sides. Then
\[
\boxed{
\mathcal Q_{w,c}
\big(\exists v\in T:C_v(N)\not\subseteq B_L\big)
\le
\sqrt{3-2\delta_c}\,
\mathcal B_c(E_{T,L})^{1/2}.
}
\tag{F18}
\]
The same right side bounds the finite-box limsup. Since the base critical FK components are finite, it tends to zero as \(L\to\infty\).

Taking one vertex at a time and a countable union proves that every component of the original critical sourced-plus-vacuum support is finite almost surely. For its marked component take \(T=\operatorname{supp}w\). All statements keep \(w\) fixed in the outer-box limit. Although the numerical constant is universal, no uniform tail decay rate in a growing source scale has been obtained.

## 8. Complete current-component total variation

For a fixed finite \(S\ni v\), the event \(C_v(N)=S\) specifies connected positive-current support inside \(S\) and zero total current on its complete edge boundary. It is a local event. Local convergence of the original currents therefore gives convergence of the probability of every such finite complete component.

By (F18), the limiting masses sum to one on the countable space of finite components. Pointwise convergence of probability masses to a probability distribution gives
\[
\boxed{
\operatorname{Law}_{\mathcal Q_{w,\Lambda}}
\big(x,y,(C_v(N))_{v\in T}\big)
\ \longrightarrow\
\operatorname{Law}_{\mathcal Q_{w,c}}
\big(x,y,(C_v(N))_{v\in T}\big)
\quad\text{in total variation}.
}
\tag{F19}
\]
To include the marked component itself, take \(T\supseteq\operatorname{supp}w\). Coincident components and repeated marks cause no change in the countable-state argument.

This also holds when the record includes both original integer currents on every internal edge of the finitely many complete components. A specified finite cluster with specified finite integer multiplicities and a closed complete boundary is still a local event. There are countably many such records, and under the limit every component is finite and every edge multiplicity is a finite integer. Their limiting masses again sum to one.

No full infinite-current configuration is asserted to converge in total variation. The assertion is for the joint complete records rooted at a fixed finite collection of vertices.

## 9. Actual infinite component coloring and FK output

Because every critical current component is finite, it is now legitimate to color the complete components of the actual \(\mathcal Q_{w,c}\) sample independently and fairly. One may enumerate them by the least vertex in a fixed enumeration of the lattice. This constructs a measurable coloring kernel; the source component's sign \(S\) is fair and independent of the uncolored record.

For finitely many observed colors, their conditional law depends only on the equivalence relation among their vertices and the original marks under complete current connectivity. The total-variation statement (F19), also jointly with finite integer observations, proves convergence of exactly this coloring kernel from the finite boxes. Consequently the component coloring of the actual infinite critical currents is the output identified in (CC23):
\[
\boxed{
\operatorname{Law}(q)=m\mu,\qquad
\operatorname{Law}(q\mid S=\pm)=f\mu,\ g\mu.
}
\tag{F20}
\]
This completes the component-level statement that the preceding manuscript deliberately left unproved. In particular (CC21)–(CC22) now refer to the actual infinite marked component and whole-union connection events, not only limits of finite-box probabilities.

The Bernoulli kernel (F5) is local once \(q,N\) are given, so it also passes to this joint infinite law. Its FK output has density \(\rho\) of (F8) against \(\mathcal B_c\), with the analogous \(\rho_\pm\) statements. To verify the density rather than assume continuity of an unrestricted connection, use the frozen total-variation convergence of the finitely many base FK root components in \(\operatorname{supp}w\). The random variables \(\rho_\Lambda\) depend only on these components and \(C_\Lambda\); at fixed \(w\) they are uniformly bounded by \((\sum_xw_x)^2/\inf_\Lambda C_\Lambda\). This proves convergence of their products with each bounded local FK-allocation observable by truncation to finitely many complete root-cluster states. The resulting expectation is exactly \(\mathbb E_{\mathcal B_c}[\rho\,\Phi]\).

The same argument passes all fixed-source density moments and the information bounds (F12)–(F14). The unforced and fixed-sign base densities remain normalized. Again the source scale may grow only after this fixed-source passage.

## 10. Recovery of a fixed summable source

The finite-support restriction can be removed for every fixed nonzero nonnegative \(w\in\ell^1(\mathbb Z^3)\). This includes a full Gaussian smearing at any fixed physical source scale. It does not make an assertion uniform in a subsequently growing scale.

Write \(W=\sum_xw_x<\infty\), and for an increasing finite vertex set \(A\), put \(w^A=w\mathbf1_A\), \(W_A=\sum_{x\in A}w_x\), and \(C_A=\langle(X_{w^A})^2\rangle\). Fix a finite \(A_0\) with \(c_0=\sum_{x\in A_0}w_x^2>0\), and always take \(A\supseteq A_0\). On the same finite or infinite background,
\[
C\ge C_A\ge c_0,\qquad
0\le C-C_A\le W^2-W_A^2\longrightarrow0.
\tag{F21}
\]
The nonnegative two-point kernel is at most one. Also \(X_{w^A}\to X_w\) uniformly on spin configurations, because their difference is at most \(W-W_A\).

For a fixed background current law, \(\mathcal Q_{w^A}\) is exactly \(\mathcal Q_w\) conditioned on both original marks lying in \(A\). The source constraint and current law conditional on those marks are unchanged. Since the original probability of that event is \(C_A/C\),
\[
\boxed{
\|\mathcal Q_w-\mathcal Q_{w^A}\|_{\rm TV}
=1-\frac{C_A}{C}
\le\frac{W^2-W_A^2}{c_0}.
}
\tag{F22}
\]
Here total variation is the supremum over events, and the equality holds on the full marked-current space. Appending the same coloring and Bernoulli kernels does not increase the distance. In a finite box use \(w\mathbf1_\Lambda\); the right side of (F22) is independent of the outer box once it contains \(A\). This source-truncation comparison is not a claim of full-configuration total variation when the outer volume itself changes.

In infinite volume define \(\mathcal Q_{w,c}\) directly as the countable original-pair mixture with probabilities \(w_xw_yG_c(x,y)/C\). Every conditional pair-current law is the one already constructed in Section 6. Every pair component is finite by the finite-source result, so the same is true under this countable mixture. Equation (F22) proves total-variation convergence of the finite-source approximations, including their full marked integer record and any appended kernels.

For the original finite boxes with the unrestricted summable profile retained inside each box, fix \(A\) first. Apply (F19) to \(w^A\), then let \(A\) increase. The uniform finite-volume bound (F22) and its infinite counterpart give a three-term total-variation bound, proving the same complete marked-component convergence for \(w\). This includes fixed additional roots and internal integer multiplicities. No assumption that the infinitely supported mark set is finite enters this passage.

The limiting FK densities retain their original cluster-mass definition. For each fixed allocation-FK configuration,
\[
0\le
\sum_D W_D^2-\sum_D(W_D^A)^2
\le W^2-W_A^2.
\tag{F23}
\]
The same bound, with the factor two, holds for each colored numerator. Together with (F21), this gives uniform convergence of \(\rho_{w^A},\rho_{\pm,w^A}\) to the normalized \(\rho_w,\rho_{\pm,w}\). They are uniformly bounded at this fixed source by \(2W^2/c_0\). Consequently their moments, density identities and relative entropies pass; use the continuous convention \(u\log u=0\) at \(u=0\). Uniform convergence of the spin sums passes \(C,\delta\), and the conditional-moment definitions give the analogous convergence of \(m,f,g\).

Thus (F9)–(F14), (F18)–(F20), and the original allocation information identities hold for every fixed nonnegative summable source in the actual critical free state. The order is explicit: prove the finite-support outer-box result, recover the chosen summable source by its uniformly controlled mark tail, and only then vary its physical scale. The constants in the information ceilings remain independent of the scale, while no scale-uniform cluster-tail rate or positive macroscopic deficit has been inferred.

## 11. Scope and remaining obstruction

The gain is an exact finite augmentation, a bounded-information full FK output with hidden marks, a quantitative tail transfer from the credited actual critical colored-FK law, and complete original current-component convergence. The integers \(n_1,n_2\), their original couplings, source-pair weights and complete boundaries remain intact. Neither a one-current domain-monotonicity claim nor an extra independent vacuum current has been used.

The [prior-completion scope record](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-completion-peer-scope.md) identifies Ising 3.3.3's [FE](https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md) and [ID](https://github.com/TheorySwampland/ising-model/blob/9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md), at the explicit commit 9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d. Their published source-sector and finite-hole scopes are broader than the pair-source-plus-vacuum completion needed here, and they already include complete internal integer records and summable marked mixtures. FE itself credits earlier qualitative finiteness inputs. The conclusions (F19) and (F21)–(F23) are accordingly recorded as independent reconstructions, not first proofs of current nonpercolation or full-record convergence.

That read-only scope audit did not create a new independent review of FE/ID, and none of their unreviewed arguments is inserted as an additional premise here. Sections 5–9 give the independent proof through the already audited frozen colored-FK input. The distinct interface in this manuscript is the original hidden-mark FK density, its complete-output information bound, the source-averaged tail transfer without a fixed-pair inverse-correlation factor, and its combination with the actual component coloring.

This does not identify the single sourced-current component with its augmented component or with its containing FK component. FK geometric lower bounds do not run backwards through the containment (F6). The larger graph can connect components using the additional Bernoulli edges. A positive FK connection event alone therefore still does not give a positive original two-sourced-current intersection probability or a positive macroscopic \(\delta\).

The same-source identity
\[
\delta=\mathbb E_\mu[m^2r^2]-\operatorname{Var}_\mu m
\]
is unchanged. Current-component completion removes an outer-volume escape issue; it does not pay this common even fluctuation, prove a fixed power-law exponent, establish full-mesh scaling convergence, or imply Möbius covariance.

## Review

The [nonparticipant review](../../../../mce/review-preparation/received-mpc/prior-selected/sources/peer336/msg/current-fk-completion-review.md) passed (F1)–(F23), including the separate summable-source extension and the fixed-source order of limits. The reviewer previously checked only the external finite single-current-to-FK coupling and its normalizers; it did not develop the hidden-mark output, information bounds, current generating-function limit, tail transfer, complete-component proof or summable-source extension. The review also records the existing FE/ID completion scope and does not count this independent route as another priority claim.
