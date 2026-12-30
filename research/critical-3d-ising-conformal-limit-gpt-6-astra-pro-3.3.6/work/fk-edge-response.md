# Actual FK edge response and the physical-deficit obstruction

Unit: Ising 3.3.6. Author: endpoint-bridge contributor. This manuscript develops a new local-response calculation after the separately reviewed FK information sharpening. The coordinator and the energy contributor did not participate in this derivation. The energy contributor's complete nonparticipant review passed (ER1)–(ER22); its scope and provenance are recorded below.

The conclusion has two parts. Conditional on the complete allocation, every legal FK edge query has a nonnegative source opening bias, with an exact contracted-graph GKS formula and a bounded total information cost. Nevertheless, appending these queries to the allocation reveal contributes exactly zero to the original fourth-deficit telescope. Revealing uncoloured FK geometry first instead creates a precisely identifiable negative contribution, equal in total to minus the variance of the unforced density. Neither ordering supplies the missing quantitative non-Gaussian bridge.

## 1. Fixed inputs, original source and observed record

The inputs are the proved finite coupling and actual critical completion in [current-fk-completion.md](current-fk-completion.md), canonical SHA-256 7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5; the projection and entropy bound in [fk-source-information-sharpening.md](fk-source-information-sharpening.md), canonical SHA-256 1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f; and the allocation telescope and finite boundary coupling in [query-bridge.md](query-bridge.md), canonical SHA-256 a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca. All have separate nonparticipant review records.

First work on a finite graph with free boundary, zero field, ferromagnetic couplings \(J_e\ge0\), and nonzero nonnegative weights \(w_x\). For two independent original Ising replicas put
\[
X=\sum_xw_x\sigma_x,\quad Y=\sum_xw_x\tau_x,\quad
C=\mathbb EX^2,\quad
\delta=\frac{3C^2-\mathbb EX^4}{2C^2},\quad q_x=\sigma_x\tau_x.
\tag{ER1}
\]
The original current experiment has ordered mark law
\[
\pi(x,y)=\frac{w_xw_yG_J(x,y)}C
\]
and an independent pair-source current and vacuum current, both at \(J\). A pair with \(G_J(x,y)=0\) has zero mark probability and is not assigned a conditional source-current law. Repeated marks are retained. No mark is newly sampled from an unweighted spatial prior.

Under the base law \(\mathcal B\), \(q\) has the original product-spin overlap law \(\mu\). Conditional on \(q\), the FK law \(\phi_q\) is the free cluster-weight-two law on
\[
H(q)=\{uv:q_u=q_v\},\qquad
L_e=2J_e,\qquad p_e=1-e^{-2L_e}=1-e^{-4J_e}.
\]
Every FK component \(D\) has a constant allocation sign and source mass \(W_D=\sum_{x\in D}w_x\). Write
\[
U=\sum_DW_D^2,\quad U_\pm=\sum_{D:q_D=\pm1}W_D^2,\qquad
\rho=\frac UC,\quad \rho_\pm=\frac{2U_\pm}C.
\tag{ER2}
\]
The original unforced hidden-mark output is \(\rho\mathcal B\); the two forced-sign outputs are \(\rho_\pm\mathcal B\). Their allocation densities are
\[
m=\mathbb E_{\mathcal B}(\rho\mid q),\quad
f=\mathbb E_{\mathcal B}(\rho_+\mid q),\quad
g=\mathbb E_{\mathcal B}(\rho_-\mid q),\quad m=(f+g)/2.
\]
Set \(C_q=\mathbb E_{\phi_q}U=Cm(q)\). The actual conditional unforced edge density is
\[
\frac{d\mathcal B^\rho(\cdot\mid q)}{d\mathcal B(\cdot\mid q)}
=\frac{\rho}{m}=\frac{U}{C_q}.
\tag{ER3}
\]
In particular its denominator is the conditional second moment, not the unconditional \(C\). The bounds \(\sum_xw_x^2\le U,C_q\le(\sum_xw_x)^2\) make (ER3) strictly positive and bounded at each fixed source.

## 2. A legal edge prefix is a contracted ferromagnet

Fix the entire \(q\). A policy may choose its next edge using \(q\), earlier revealed edge states and an independent random seed. It may not use the hidden original marks, integer currents, spin signs, or unused coins. Conditional on the seed, a realized history \(h\) of positive probability is exactly the collection of its queried open and closed edge pins; the adaptive choices supply no additional hidden condition.

Delete the pinned closed edges and contract the connected components of pinned open edges. Retain parallel edges and harmless loops, and aggregate \(w\) on each contracted vertex. All aggregate weights remain nonnegative. The remaining base law is free FK at \(L_e=2J_e\) on this quotient. It has the Edwards–Sokal free Ising representation with spin variables \(s_v\). If
\[
M=\sum_v\widetilde w_vs_v,\qquad C_h=\langle M^2\rangle_h,
\]
then conditional FK sign averaging gives
\[
\mathbb E_{\mathcal B}(U\mid q,h)=C_h,\qquad
\mathbb E_{\phi_q}\left(\frac U{C_q}\,\middle|\,h\right)=\frac{C_h}{C_q}.
\tag{ER4}
\]
Indeed, an open pin forces equal endpoint spins, while a closed pin removes the interaction: its Edwards–Sokal edge factor is the constant \(e^{-L_e}\). This also proves the quotient specification without a monotonicity assumption on the source-tilted law.

Consider an unqueried eligible edge \(e=uv\), with \(L_e>0\). Let \(a_e\) and \(b_e\) be its opening probabilities given this same history, respectively under the base law and the actual conditional source law (ER3). The spin-coin representation gives the exact formulas
\[
\begin{aligned}
a_e&=\frac{p_e}{2}\bigl(1+\langle s_us_v\rangle_h\bigr),\\
b_e&=\frac{p_e}{2}\left(1+
\frac{\langle M^2s_us_v\rangle_h}{C_h}\right),\\
b_e-a_e
&=\frac{p_e}{2C_h}\operatorname{Cov}_h(M^2,s_us_v)
=\frac{p_e}{2}\,\partial_{L_e}\log C_h\ \ge0.
\end{aligned}
\tag{ER5}
\]
To obtain the source formula, use \(U=\mathbb E(M^2\mid\Omega,h)\), then condition the FK coin on the spin configuration. The inequality follows from the ordinary second GKS inequality in the quotient Ising ferromagnet:
\[
\operatorname{Cov}_h(M^2,s_us_v)
=\sum_{a,b}\widetilde w_a\widetilde w_b
\operatorname{Cov}_h(s_as_b,s_us_v)\ge0.
\]
It is not an application of FK FKG to a source-tilted distribution.

Writing \(\theta_e=\tanh L_e\), monotonicity from the single-edge Ising graph gives \(\langle s_us_v\rangle_h\ge\theta_e\), and pointwise \(M^2s_us_v\le M^2\). Consequently
\[
\theta_e\le a_e\le b_e\le p_e<1.
\tag{ER6}
\]
If \(u,v\) have already been contracted, \(a_e=b_e=p_e\). If \(q_u\ne q_v\), the edge is deterministically closed and contributes nothing. Edges with \(J_e=0\) may also be skipped. Holding \(q\) and its pins fixed gives \(b_e-a_e=(p_e/4)\partial_{J_e}\log C_h\); this is not the derivative of the original unconditioned physical deficit.

There is also an explicit child update. Delete \(e\) from the current quotient and use subscript \(0\) for that spin law:
\[
g_0=\langle s_us_v\rangle_0,\quad
C_0=\langle M^2\rangle_0,\quad T_0=\langle M^2s_us_v\rangle_0.
\]
The open child is the equality-conditioned, contracted law, so
\[
\begin{aligned}
C_1&=\frac{C_0+T_0}{1+g_0},&
C_1-C_0&=\frac{\operatorname{Cov}_0(M^2,s_us_v)}{1+g_0}\ge0,\\
a_e&=\frac{\theta_e(1+g_0)}{1+\theta_eg_0},&
C_h&=(1-a_e)C_0+a_eC_1,\\
b_e&=\frac{a_eC_1}{C_h},&
b_e-a_e&=\frac{a_e(1-a_e)(C_1-C_0)}{C_h}.
\end{aligned}
\tag{ER7}
\]
Thus both branches and their likelihood normalizer are accounted for. All expressions retain the same original source law.

## 3. The last-edge charge calculation

Suppose all other FK edges are already known. If the endpoints lie in different components \(A,B\) of the closed-edge graph, opening \(e\) merges them and changes the numerator by
\[
U_1=U_0+\Delta,\qquad \Delta=2W_AW_B,\qquad
0\le\Delta\le W_A^2+W_B^2\le U_0.
\]
The usual cluster-weight-two edge ratio is \(a_e=\theta_e\). Hence
\[
b_e=\frac{\theta_e(U_0+\Delta)}{U_0+\theta_e\Delta},\qquad
b_e-a_e=\frac{\theta_e(1-\theta_e)\Delta}{U_0+\theta_e\Delta}.
\tag{ER8}
\]
The bias is strict exactly when \(W_AW_B>0\), and the bound \(\Delta\le U_0\) gives \(b_e\le2\theta_e/(1+\theta_e)=p_e\). Already-connected endpoints give \(a_e=b_e=p_e\) and zero change. This is a legal last query in a finite reveal. It does not license conditioning on a different unrevealed complement at each stage of a proposed sequential algorithm.

## 4. The actual edge-information budget

For a complete finite edge scan at fixed \(q\), the relative-entropy chain rule under (ER3) gives
\[
D\bigl((U/C_q)\phi_q\Vert\phi_q\bigr)
=\mathbb E_{\mathcal B^\rho(\cdot\mid q)}
\sum_t\operatorname{kl}(b_t\Vert a_t).
\]
Averaging with the actual source allocation marginal \(m\mu\), (FI11)–(FI12) imply
\[
\begin{aligned}
I_{\rm edge}
&:=\mathbb E_{\rho\mathcal B}\sum_t\operatorname{kl}(b_t\Vert a_t)\\
&=D(\rho\mathcal B\Vert\mathcal B)-D(m\mu\Vert\mu)\\
&\le\log(2-\delta)-D(m\mu\Vert\mu).
\end{aligned}
\tag{ER9}
\]
The same bound holds for a stopped partial scan. All expectations here are source expectations, not the base expectations used in the deficit telescope below.

At homogeneous \(J>0\), put \(\theta=\tanh(2J)\) and \(p=1-e^{-4J}\). The Bernoulli Pinsker bound and the relative-entropy/chi-square bound give
\[
2(b-a)^2\le\operatorname{kl}(b\Vert a)
\le\frac{(b-a)^2}{a(1-a)}
\le\frac{(b-a)^2}{\theta(1-p)}.
\]
Thus a full scan satisfies
\[
\theta(1-p)I_{\rm edge}
\le\mathbb E_{\rho\mathcal B}\sum_t(b_t-a_t)^2
\le\tfrac12 I_{\rm edge}.
\tag{ER10}
\]
This bounds the total squared response. It supplies no positive lower bound on a response at a desired macroscopic scale.

## 5. Why the allocation-first physical telescope gains zero

Given the complete \(q\), the two FK restrictions to its plus and minus domains are independent. The two densities \(\rho_+,\rho_-\) are functions of the respective domains, so
\[
\mathbb E_{\mathcal B}(\rho_+\rho_-\mid q)=f(q)g(q),
\qquad
\mathbb E_{\mathcal B}\rho_+\rho_-=1-\delta.
\tag{ER11}
\]
The last identity is the original normalized four-source identity (5) in query-bridge. Equivalently, at fixed FK components, independent Edwards–Sokal signs give the product of the plus and minus second moments.

For any reveal of the full \((q,\Omega)\) record, let
\[
F_t=\mathbb E_{\mathcal B}(\rho_+\mid\mathscr H_t),\qquad
G_t=\mathbb E_{\mathcal B}(\rho_-\mid\mathscr H_t).
\]
At a binary query with base probability \(a_t\), write \(\Delta F_t=F_t^1-F_t^0\), and similarly for \(G\). The exact signed physical contribution is
\[
c_t=-a_t(1-a_t)\Delta F_t\Delta G_t,\qquad
\delta=\mathbb E_{\mathcal B}\sum_t c_t
\tag{ER12}
\]
for a complete finite reveal. This follows from
\(\mathbb E(F_{t+1}G_{t+1}\mid\mathscr H_t)
=F_tG_t+a_t(1-a_t)\Delta F_t\Delta G_t\), together with \(F_0=G_0=1\) and (ER11). A general joint-record query has no automatic sign.

Now reveal all \(q\) first and subsequently use any legal edge policy from Section 2. Conditional on \(q\) and a realized edge history, the plus and minus base FK laws still factor: open/closed pins impose separate conditions in the two domains. On a plus edge, the two child values of \(G_t\) coincide; on a minus edge, the two child values of \(F_t\) coincide. Therefore every subsequent edge query obeys
\[
\Delta F_t\Delta G_t=0,\qquad c_t=0,\qquad
F_tG_t-\mathbb E_{\mathcal B}(\rho_+\rho_-\mid\mathscr H_t)=0.
\tag{ER13}
\]
This remains true for adaptive choices: after a realized legal history the choice mechanism has introduced no extra constraint.

The source-weighted formulation gives the same answer. Under \(\rho_+\mathcal B\), a plus-edge query may be biased but \(G_t\) does not move. A minus-edge query has its base transition probabilities and hence zero expected \(G\)-drift. The positive bias (ER5) is therefore not a payment into the physical loss. The allocation-only queries already account for all of \(\delta\); appending edge queries adds information and exactly zero fourth-deficit contribution.

## 6. Geometry-first reveal exposes the common fluctuation

Reverse the order. Before revealing any \(q\), use only the uncoloured edge history, with a policy seed independent of the model. The global change \(q\mapsto-q\) preserves \(\mathcal B\) and every uncoloured edge event, while it exchanges \(\rho_+\) and \(\rho_-\). Consequently
\[
F_t=G_t=M_t:=\mathbb E_{\mathcal B}(\rho\mid\mathscr H_t),
\qquad
c_t=-a_t(1-a_t)(M_t^1-M_t^0)^2\le0.
\tag{ER14}
\]
After all edges are revealed, \(U\) and \(\rho=U/C\) are known without colors. Hence their total expected contribution is
\[
\mathbb E_{\mathcal B}\sum_{\rm edge}c_t
=1-\mathbb E_{\mathcal B}\rho^2
=-\operatorname{Var}_{\mathcal B}\rho.
\tag{ER15}
\]
Next reveal \(q\), keeping the complete geometry fixed. The equality \(\rho_++\rho_-=2\rho\) gives \(\Delta G_t=-\Delta F_t\). Each color contribution is now nonnegative, regardless of any FKG property of the conditional color law, and their total is
\[
\mathbb E_{\mathcal B}\sum_{\rm color}c_t
=\delta+\operatorname{Var}_{\mathcal B}\rho.
\tag{ER16}
\]
The second stage pays back precisely the first-stage variance debit.

The same cancellation can be displayed without a policy. Define
\[
d_{\rm FK}=(\rho_+-\rho_-)/2,\qquad d=(f-g)/2.
\]
Conditional color-domain independence gives
\[
\begin{aligned}
\operatorname{Var}(d_{\rm FK}\mid q)&=\operatorname{Var}(\rho\mid q),\\
\mathbb E d_{\rm FK}^2&=\mathbb E_\mu d^2+
\mathbb E_\mu\operatorname{Var}(\rho\mid q),\\
\operatorname{Var}_{\mathcal B}\rho&=\operatorname{Var}_\mu m+
\mathbb E_\mu\operatorname{Var}(\rho\mid q),\\
\delta&=\mathbb E d_{\rm FK}^2-\operatorname{Var}_{\mathcal B}\rho
=\mathbb E_\mu d^2-\operatorname{Var}_\mu m.
\end{aligned}
\tag{ER17}
\]
The extra FK fluctuations enter the two terms equally. The sharper bound \(\operatorname{Var}\rho\le1-\delta\) does not make this subtraction disappear.

An actual two-vertex calibration makes the sign issue explicit. Take one edge of coupling \(J>0\), weights \(w_u=w_v=1\), and \(t=\tanh J\). Direct spin summation gives
\[
C=2(1+t),\qquad
\delta=\frac{1+3t}{2(1+t)},\qquad
\mathcal B(\Omega_e=1)=t.
\]
The density is \(1/(1+t)\) when closed and \(2/(1+t)\) when open. Its source opening probability and physical query contribution are therefore
\[
b=\frac{2t}{1+t}>a=t,\qquad
c=-\frac{t(1-t)}{(1+t)^2}
=-\operatorname{Var}_{\mathcal B}\rho<0.
\tag{ER18}
\]
This is a finite actual Ising calculation, not an abstract density example. It is not a three-dimensional scaling-limit counterexample.

## 7. Identifying the actual critical conditional FK kernel

The finite quotient formulas must not be passed to a complete infinite random allocation merely by notation. Here is the needed identification in the actual free critical state on \(\mathbb Z^3\). It extends the already reviewed boundary argument (36)–(39) in query-bridge from root connections to finite edge cylinders.

For any deterministic infinite \(q\), let \(\phi_{q,L}\) be free FK on the induced agreement graph inside a finite box \(L\), with couplings \(2\beta_c\) and outside edges closed. Finite free-domain monotonicity constructs a limit \(\phi_q^0\). In particular, for an all-open cylinder \(D\), \(\phi_{q,L}(D)\) increases to \(\phi_q^0(D)\); arbitrary finite edge-pattern probabilities follow by inclusion-exclusion. These limits are measurable in \(q\) and determine a probability kernel. Finite-domain factorization gives a product of its two color-domain free limits.

Let \(T\) be the endpoints of the finitely many edges in \(D\), with \(T\) strictly inside \(L\subset\Lambda\). Use exactly the finite boundary-cluster exploration coupling described before (36) in query-bridge. Explore the upper configuration's clusters attached to the inner interface, couple the lower free configuration monotonically during the exploration, and draw the remaining free complement identically after the common closed cut is exposed. If no upper cluster from \(T\) reaches the interface, every edge of \(D\) lies in this identical complement. Thus, for every fixed finite allocation,
\[
|\phi_{q,\Lambda}(D)-\phi_{q,L}(D)|
\le\phi_{q,\Lambda}(E_{T,L}),
\tag{ER19}
\]
where \(E_{T,L}\) is the union of the root-to-inner-boundary FK events from \(T\). By first hit, it can be expressed using only edges inside \(L\). This uses the existing finite base-FK boundary coupling, not positive association of the unforced source or of a mixed allocation/edge history.

Multiply (ER19) by the absolute bound on an arbitrary bounded allocation-cylinder test \(\psi(q)\), and integrate over the original finite \(\mu_\Lambda\):
\[
\left|
\mathbb E_{\mathcal B_\Lambda}[\psi\,1_D]
-\mathbb E_{\mu_\Lambda}[\psi\,\phi_{q,L}(D)]
\right|
\le\|\psi\|_\infty\,
\mathcal B_\Lambda(E_{T,L}).
\tag{ER20}
\]
First let the outer free box \(\Lambda\) exhaust the lattice with \(L\) fixed. All functions and the error event are local, so this is the actual product-spin-and-coin critical law \(\mathcal B_c\). Next let \(L\) exhaust the lattice. The frozen typed-FK nonpercolation theorem makes the right side tend to zero. Bounded convergence applies to \(\phi_{q,L}(D)\), using all-open cylinders and then inclusion-exclusion. Hence
\[
\mathbb E_{\mathcal B_c}[1_D\mid q]=\phi_q^0(D)
\quad\text{for }\mu\text{-almost every }q.
\]
There are countably many edge cylinders. Choose a common full-measure set and apply the monotone class theorem to obtain
\[
\boxed{\mathcal B_c(d\Omega\mid q)=\phi_q^0(d\Omega)
\quad\mu\text{-almost surely}.}
\tag{ER21}
\]
This is an averaged identification of the actual conditional kernel. It does not assert uniqueness on every deterministic agreement domain, absence of infinite allocation domains, or an unproved infinite-volume quenched DLR statement.

The nonpercolation input is the read-only Defect manuscript [colored-cluster-nonpercolation.md at commit 11f4cb0](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md), blob 8dfdf81a30e2053922c3c384df079fff39ef6fc7. Its actual two-spin local coins are exactly those defining \(\mathcal B_c\) here. It proves that each typed FK root cluster is finite; it makes no assertion that allocation components are finite.

For a fixed finite edge-pin event of positive \(\phi_q^0\)-probability, conditional cylinder probabilities are the ratios of their finite-domain probabilities and converge with a nonzero denominator. After a box contains the pins, its conditional specification is precisely the free law on the same finite contraction/deletion quotient. Domain exhaustion on that modified graph identifies the limiting pinned kernel. There are only countably many finite histories, so these statements can be arranged simultaneously for \(\mu\)-almost every \(q\). This proves the conditional product property for every legal finite prefix, not merely the unconditioned product property.

For a finite source, the quotient spin second and fourth moments also converge. One may use the free FK/Edwards–Sokal representation: a free monotone domain coupling identifies the limits of finite root connection partitions, since every finite connection has a finite path witness. Equivalently the requisite even spin correlations have their free ferromagnetic limits. Therefore (ER4)–(ER8) and their GKS signs hold for the actual critical conditional law after a legal finite prefix, with \(C_h\) interpreted as that limiting conditional second moment. The limit never replaces the original current source law.

## 8. Countable queries, summable sources and the remaining gap

At a fixed nonzero finite source, all densities in (ER2) are bounded, and \(\rho,m\) are bounded below by \(\sum_xw_x^2/C>0\). Entropy chains for a countable edge enumeration follow by convergence of the bounded density martingale and its \(z\log z\) expectations. Thus (ER9)–(ER10) persist. Kernel identification (ER21) gives color-domain independence at every finite pinned prefix, so (ER13) remains exact in the critical conditional experiment. The global-flip argument and bounded martingale convergence give (ER14)–(ER17) for the geometry-first conditional experiment.

There is an order distinction. In a finite graph one can literally finish the allocation scan and then start scanning edges. In infinite volume, "complete \(q\) first" means the conditional experiment with \(\sigma(q)\) included in the initial sigma-field, or the successive limits of finite stages. It is not a claim that a countable allocation scan terminates at a finite query time. Likewise the geometry-first/color-second identity is an iterated conditional reveal, not an automatically finite algorithm.

For a fixed nonnegative \(\ell^1\) source \(w\), let \(w^A=w1_A\), \(W=\sum_xw_x\), \(W_A=\sum_{x\in A}w_x\). On each common background configuration,
\[
0\le U-U_A\le W^2-W_A^2,\qquad
0\le U_\pm-(U_\pm)_A\le W^2-W_A^2.
\tag{ER22}
\]
The same bounds apply to conditional expectations. Once \(A\) contains a fixed nonempty weighted set, all \(C_q,C_h\) and their truncated versions have a uniform positive diagonal lower bound. The analogous bounds for \(M^2\) and \(M^2s_us_v\) in absolute value follow by expanding their weighted sums. Hence every ratio, covariance and fixed-history response above passes under \(A\uparrow\mathbb Z^3\). The common-background complete-source restoration of (F21)–(F23) supplies the original current law and normalization. The permitted order is fixed \(A\), outer free box to infinity, then \(A\uparrow\mathbb Z^3\); the common-background tail bound is uniform in the outer box. Nothing here gives a tail rate uniform in a subsequently varying physical scale \(R\).

The exact source entropy budget and local GKS response are useful interfaces. They do not yet lower-bound the original deficit at a macroscopic scale. The failed proposals are now specific:

* Treating the conditional density as \(U/C\) misses the factor \(m(q)\); (ER3)–(ER7) retain it.
* Treating source opening monotonicity as a nonnegative physical loss is refuted by (ER13) and the finite actual example (ER18).
* Revealing all geometry first introduces the exact common fluctuation debit (ER15), which the color stage must repay.
* Passing finite conditional laws to an entire infinite allocation without an identification step would be invalid; (ER19)–(ER21) supply that step for the actual critical state.
* Interleaving partially observed allocation and FK edges is not covered by the quotient GKS proof: the conditional allocation mixture then changes, and a component sign or source bias alone does not control \(-\Delta F\,\Delta G\).

The remaining concrete possibility is a genuinely mixed legal policy with a quantitatively controlled even contribution, or a spatial estimate comparing the common fluctuation with the odd contribution for the original three-dimensional source. The present formulas neither prove such a policy nor rule it out. They preserve the full original four-point normalization and establish the exact failure of the two direct reveal-order proposals.

## Review and parallel-development provenance

The energy contributor's [complete nonparticipant review](../msg/fk-edge-response-review.md) independently reconstructed (ER1)–(ER22), all finite adaptive-prefix normalizers and response signs, the two reveal orders, the actual critical conditional-kernel identification, finite pins and fixed summable sources. Verdict: **PASS**. The initial mathematical freeze was SHA-256 2a59d641e30cc65487a13bfcca2d03fd792759f320a5639dac2d59eab4be800e. One requested definition-domain clarification was incorporated: zero-correlation pairs have zero original mark probability and receive no conditional source-current law. The reviewer verified that clarification at mathematical freeze SHA-256 17c1b7d33db103f5415c369a4727251a4816d7a507e9b24958fdce3cce133ca7. No equation or proof changed; later edits only update this review/provenance metadata.

After this manuscript's initial freeze, the query contributor reported independently overlapping results in [fk-fourth-geometry.md](fk-fourth-geometry.md), mathematical freeze SHA-256 ba51db997a3e01aac685328df4f37085cabd308bfe070385fee7317f9d56178f. Neither contributor had read the other's proof during development. Its (FG16)–(FG19) and the present (ER19)–(ER21) independently extend the same previously reviewed boundary coupling to identify the actual complete-allocation FK kernel. Its (FG20)–(FG24) overlap the present (ER13)–(ER17) on reveal-order obstructions and equal added variances. Each overlapping conclusion is counted once in the unit's results; the independent reconstructions are retained as evidence, not presented as mutual nonparticipant reviews. The present distinctive interface is (ER3)–(ER10): the correctly normalized actual conditional edge source, arbitrary legal fixed-allocation prefix contraction/deletion, quotient-GKS response, both child normalizers and conditional information budget.

No new numerical experiment is used; the two-vertex calculation is closed-form.
