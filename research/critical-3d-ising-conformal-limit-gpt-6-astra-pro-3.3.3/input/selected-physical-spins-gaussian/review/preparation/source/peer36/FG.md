# Fourth geometry of the complete FK observation

Unit: Ising 3.3.6. Research date: 2026-10-09. Developer: query-bridge contributor.

## Results and boundary

For the original nonnegative source, the complete colored FK observation has an exact fourth-moment decomposition. Write

\[
\rho=\frac1C\sum_DW_D^2,\qquad
\widehat r=\frac1C\sum_Dq_DW_D^2,\qquad
H=\frac1{C^2}\sum_DW_D^4,
\]

where the sum is over the complete FK components of the base two-replica construction. Then

\[
\boxed{
\delta
=\mathbb E\widehat r^2-\operatorname{Var}\rho
=\mathbb EH-\frac32\operatorname{Var}\rho.
}
\tag{FG1}
\]

The positive fourth cluster mass \(H\) does not by itself pay the variance term. Passing from the allocation to the full FK observation adds exactly the same conditional variance to the odd and even source densities.

There is also an actual observation-order obstruction. For every observation made only of FK edges, the two sign-source posterior densities coincide. Its source-deficit expression is therefore nonpositive. In the opposite order, after revealing the entire allocation, a query of one FK edge changes at most one of the two sign-source posteriors. Its same-query response product is exactly zero. The same conclusion holds for adaptive complete disclosure of finite sets of edge bits.

The critical statements use a further conditional-kernel argument: under the prescribed critical base law, conditioning the full allocation gives the free FK law on its agreement graph for almost every allocation. This is proved below using the frozen boundary-disagreement coupling and actual colored-FK nonpercolation. It is not obtained by interchanging conditioning with a weak limit, and does not assert uniqueness for every deterministic allocation graph.

These are structural identities and a failure of two natural FK observation routes. They do not give a positive macroscopic fourth deficit or a bound of the even variance by a constant times that deficit.

## 1. Original law, source normalization and observed record

Start with a finite free zero-field ferromagnet, nonnegative finite couplings, and a nonzero nonnegative source \(w\). Let \(\sigma,\tau\) be independent original replicas and put

\[
X=\sum_xw_x\sigma_x,\quad Y=\sum_xw_x\tau_x,\quad
C=\mathbb EX^2,\quad
\delta=\frac{3C^2-\mathbb EX^4}{2C^2},
\qquad P=\frac{X+Y}{2},\ Q=\frac{X-Y}{2}.
\tag{FG2}
\]

The base law \(\mathcal B\) is the actual overlap \(q=\sigma\tau\), followed conditionally by free FK with cluster weight two and edge parameter \(1-e^{-4J_e}\) on \(H(q)=\{uv:q_u=q_v\}\). Write \(\Omega\) for its edges and \(\mathscr O=\sigma(q,\Omega)\). The extended base law also retains the two original spins and the independent FK coins. Those latent variables are not included in \(\mathscr O\).

The original current-source experiment has ordered marks
\(\pi(x,y)=w_xw_yG_J(x,y)/C\), one current with boundary \(x\triangle y\), and one independent vacuum current. Zero-mass pairs require no conditional law; positive-weight repeated marks remain marked vertices. The reviewed [current–FK completion](../../../candidate/received/sources/peer336/work/current-fk-completion.md), (F7)–(F10), supplies the exact augmented output

\[
\operatorname{Law}(x,y,q,\Omega)
=\frac{w_xw_y}{C}\mathbf1_{\{x\leftrightarrow y\text{ in }\Omega\}}
\mathcal B(dq,d\Omega).
\tag{FG3}
\]

For a complete FK component \(D\), let \(W_D=\sum_{x\in D}w_x\) and let \(q_D\) be its constant allocation color. Define \(\rho,\widehat r,H\) as above and set

\[
\rho_+=\rho+\widehat r
=\frac2C\sum_{q_D=+}W_D^2,
\qquad
\rho_-=\rho-\widehat r
=\frac2C\sum_{q_D=-}W_D^2.
\tag{FG4}
\]

Hiding the marks gives the unforced density \(\rho\) against \(\mathcal B\). Forcing the marked component's fair sign gives densities \(\rho_+,\rho_-\). Each density has mean one. These are the same original source outputs, with both marks and integer currents hidden.

Let \(\mu\) be the base allocation marginal, and write

\[
m=\mathbb E(\rho\mid q),\qquad
d=\mathbb E(\widehat r\mid q),\qquad
f=m+d=\mathbb E(\rho_+\mid q),\quad
g=m-d=\mathbb E(\rho_-\mid q).
\tag{FG5}
\]

These agree with the original allocation densities. In particular \(\delta=\mathbb E d^2-\operatorname{Var}m\). No new source normalization is introduced.

## 2. Conditional fourth moments

Given \((q,\Omega)\) in finite volume, the first replica has independent fair signs \(\varepsilon_D\) on the FK components. Its second replica has sign \(q_D\varepsilon_D\). Consequently

\[
X=\sum_DW_D\varepsilon_D,
\qquad
Y=\sum_Dq_DW_D\varepsilon_D.
\]

For independent fair signs and two coefficient vectors \(a,b\), the fourth mixed moment is

\[
\mathbb E\Bigl(\sum_i a_i\varepsilon_i\Bigr)^2
              \Bigl(\sum_i b_i\varepsilon_i\Bigr)^2
=\Bigl(\sum_i a_i^2\Bigr)\Bigl(\sum_i b_i^2\Bigr)
 +2\Bigl(\sum_i a_ib_i\Bigr)^2
 -2\sum_i a_i^2b_i^2.
\]

The subtraction corrects the diagonal terms counted three times by the pairings. Applying this elementary identity gives

\[
\begin{aligned}
\mathbb E(X^2\mid\mathscr O)&=\mathbb E(Y^2\mid\mathscr O)=C\rho,\\
\mathbb E(XY\mid\mathscr O)&=C\widehat r,\\
\mathbb E(X^4\mid\mathscr O)&=\mathbb E(Y^4\mid\mathscr O)
 =C^2(3\rho^2-2H),\\
\mathbb E(X^2Y^2\mid\mathscr O)&=C^2(\rho^2+2\widehat r^2-2H),\\
\mathbb E(P^2Q^2\mid\mathscr O)&=\frac{C^2}{4}(\rho^2-\widehat r^2)
 =\frac{C^2}{4}\rho_+\rho_-.
\end{aligned}
\tag{FG6}
\]

The first line and its two-square average were already proved in the information sharpening. The fourth-moment and mixed-moment formulas here retain the cluster diagonal correction explicitly.

The original replicas are independent before conditioning, so \(\mathbb EXY=0\) and \(\mathbb EX^2Y^2=C^2\). Let

\[
V=\operatorname{Var}_{\mathcal B}\rho,\qquad
R=\mathbb E_{\mathcal B}\widehat r^2,\qquad
h=\mathbb E_{\mathcal B}H.
\]

Averaging (FG6) gives

\[
3(1+V)-2h=3-2\delta,
\qquad
1+V+2R-2h=1.
\tag{FG7}
\]

Thus

\[
\boxed{
\delta=R-V=h-\frac32V,
\qquad h=R+\frac12V,
\qquad
1-\mathbb E(\rho_+\rho_-)=\delta.
}
\tag{FG8}
\]

Color reversal makes \(\rho\) even and \(\widehat r\) odd. Their covariance vanishes, yielding additionally

\[
\operatorname{Var}\rho_+
=\operatorname{Var}\rho_-
=\delta+2V.
\tag{FG9}
\]

These formulas do not require the component colors to be independent when only \(\Omega\) is conditioned on. They are not independent in general.

### Meaning of the positive fourth cluster mass

Let \(D_*\) be the complete FK component of the original marked root in (FG3). Summing both marks over a fixed component shows

\[
\boxed{
h=\mathbb E_{\text{original augmented source}}
       \left[\frac{W_{D_*}^2}{C}\right].
}
\tag{FG10}
\]

Indeed the marked-component weight against the base law is \(W_D^2/C\), and the additional statistic supplies its second factor. The component is the containing FK component, not the original current component.

The exact payment required of this positive geometric statistic is

\[
\operatorname{Var}\rho\le K\delta
\quad\Longleftrightarrow\quad
h\le\left(1+\frac32K\right)\delta.
\tag{FG11}
\]

In particular \(h\ge\delta\), but a lower bound on \(h\) alone has the wrong direction for a fourth-deficit lower bound. Nothing in (FG10) reverses current-to-FK containment.

## 3. The added FK variance cancels from the deficit

In finite volume, conditional on the full allocation, the plus and minus FK graphs are independent. The variables \(\rho_+\) and \(\rho_-\) depend only on their respective color graph. Therefore

\[
\operatorname{Cov}(\rho_+,\rho_-\mid q)=0,
\qquad
\boxed{
\operatorname{Var}(\rho\mid q)
=\operatorname{Var}(\widehat r\mid q).
}
\tag{FG12}
\]

Section 4 proves the actual critical conditional product kernel needed to retain this pointwise statement there. It is not passed to that limit merely by citing finite conditional independence.

Put \(v(q)=\operatorname{Var}(\rho\mid q)\) and \(e=\mathbb E v(q)\). Orthogonality of conditional expectation gives

\[
\begin{aligned}
V&=\operatorname{Var}m+e,\\
R&=\mathbb E d^2+e,\\
\delta&=\mathbb E d^2-\operatorname{Var}m
       =R-V.
\end{aligned}
\tag{FG13}
\]

Thus the finer FK observation adds exactly the same nonnegative \(L^2\) fluctuation to the odd and even parts. The full-FK information ceiling does not turn this added information into a deficit gain.

### Sector fourth deficits

Write

\[
S_\pm=\sum_{q_D=\pm}W_D^2,
\qquad T_\pm=\sum_{q_D=\pm}W_D^4,
\qquad P_+=P,\ P_-=Q.
\]

The conditional component signs give
\(\mathbb E(P_\pm^4\mid\mathscr O)=3S_\pm^2-2T_\pm\).
Define the allocation-sector deficits

\[
\Delta_\pm(q)
=3[\mathbb E(P_\pm^2\mid q)]^2
 -\mathbb E(P_\pm^4\mid q).
\]

The free conditional Ising model at couplings \(2J\) gives \(\Delta_\pm\ge0\). Their exact decomposition is

\[
\boxed{
\Delta_\pm(q)
=2\mathbb E(T_\pm\mid q)
 -3\operatorname{Var}(S_\pm\mid q).
}
\tag{FG14}
\]

Hence, with \(D_{\rm sect}=(\Delta_++\Delta_-)/C^2\),

\[
\boxed{
D_{\rm sect}(q)=2\mathbb E(H\mid q)-3v(q)\ge0,
\qquad
\mathbb E D_{\rm sect}=2\delta+3\operatorname{Var}m.
}
\tag{FG15}
\]

This displays both variance costs. The positive cluster fourth mass first pays the conditional FK variance; the remaining nonnegative sector fourth deficit still contains the common allocation variance. The averaged identity agrees with the previously established finite allocation formula (28) in [query-bridge.md](../../../../../allocation-variance/mp/author/sources/query-bridge.md), rather than providing an upper comparison missing from that formula.

## 4. The actual critical conditional FK kernel

Specialize to the prescribed homogeneous nearest-neighbor critical free state on \(\mathbb Z^3\). The source is fixed during all outer-volume limits. The base joint laws \(\mathcal B_\Lambda\) converge locally to \(\mathcal B_c\), and every complete component of \(\Omega\) is finite \(\mathcal B_c\)-almost surely. These are the reviewed colored-FK inputs in the current–FK completion manuscript. They concern the actual two-replica and local-coin law.

For a fixed full allocation \(q\), let \(\phi_L^q\) be free FK at \(2\beta_c\) on the agreement graph induced inside a box \(B_L\). Its free infinite-volume limit \(\phi^q\) exists by FK domain monotonicity. For example, probabilities that a specified finite set of edges is all open increase with the domain; inclusion–exclusion then supplies convergence of every finite edge pattern. This defines a measurable kernel by its countable collection of cylinder probabilities. It is a free-state construction, not a uniqueness claim.

**Conditional-kernel theorem.** For \(\mu_c\)-almost every full allocation,

\[
\boxed{
\operatorname{Law}_{\mathcal B_c}(\Omega\mid q)=\phi^q
=\phi^{q,+}\otimes\phi^{q,-}.
}
\tag{FG16}
\]

The product is between the two sets of eligible color edges; all other edges are deterministically closed.

**Proof.** Let \(F\) be a bounded function of finitely many FK edge bits and let \(T\) contain their endpoints. Take \(B_L\) with \(T\) strictly inside, and an outer box \(\Lambda\supset B_L\). At a fixed allocation in \(\Lambda\), couple its large-domain free FK law with the free inner law. Use the boundary-disagreement construction already proved in [query-bridge.md](../../../../../allocation-variance/mp/author/sources/query-bridge.md), immediately before (36): condition the outer bonds, couple the resulting inner boundary wiring above the free boundary, explore the upper clusters meeting the interface, and use identical draws in the unqueried complement. The cut edges are closed in both copies. Thus every edge with endpoints outside those interface clusters has the same value in both copies.

Let \(E_{T,L}\) be the event that some root in \(T\) reaches the inner vertex boundary of \(B_L\) in \(\Omega\). The coupling yields

\[
\left|\phi_\Lambda^q(F)-\phi_L^q(F)\right|
\le2\|F\|_\infty\,
       \phi_\Lambda^q(E_{T,L}).
\tag{FG17}
\]

This event is local: the prefix up to the first boundary hit stays in \(B_L\). For a bounded allocation-cylinder \(\psi\), integrate (FG17) against \(\mu_\Lambda\):

\[
\left|\mathbb E_{\mathcal B_\Lambda}[\psi F]
 -\mathbb E_{\mu_\Lambda}[\psi\phi_L^q(F)]\right|
\le2\|F\|_\infty\|\psi\|_\infty\,
       \mathcal B_\Lambda(E_{T,L}).
\tag{FG18}
\]

First send \(\Lambda\) to the whole lattice with \(L\) fixed. Every observable in (FG18), including \(\phi_L^q(F)\), is local. Then send \(L\) to infinity. The right side tends to zero by actual base nonpercolation, and bounded convergence applies to \(\phi_L^q(F)\to\phi^q(F)\). Therefore

\[
\mathbb E_{\mathcal B_c}[\psi F]
=\mathbb E_{\mu_c}[\psi\phi^q(F)].
\tag{FG19}
\]

The monotone-class theorem in the allocation variable identifies the conditional expectation. A countable determining family of edge cylinders identifies one common version of the full conditional kernel. Each finite \(\phi_L^q\) is a product of its two color laws, and their local limits retain that product. This proves (FG16). No conditional-independence statement was simply interchanged with the outer-volume limit. \(\square\)

This conclusion is stronger than the two quadratic source-factorization tests in the earlier allocation theorem, but uses their same reviewed finite boundary coupling. It holds for almost every allocation under the specified actual critical law. It says nothing about uniqueness of FK or Ising states on an arbitrary prescribed infinite allocation domain.

### Conditional fourth moments and sector positivity in the critical state

For a fixed finite-support source, every polynomial in \(\rho,\widehat r,H,S_\pm,T_\pm\) used above is a bounded function of the complete typed FK components of finitely many source roots, with a convergent positive normalizer. The frozen nonpercolation argument gives joint total-variation convergence of those complete root records. Products with a bounded local allocation/FK observable also converge: restrict to finitely many possible complete root records, where their events are local, and bound the complementary probability using tightness on the countable record space.

Consequently each finite identity in (FG6) passes against bounded \(\mathscr O\)-cylinder tests. The physical spin expressions on its left are local. The monotone-class theorem identifies the corresponding full conditional moments in the actual critical law. Averaging proves (FG7)–(FG11) there. Equation (FG16) independently justifies (FG12), and hence (FG13), for the full allocation disintegration.

The same argument applies to arbitrary finite lists of spin labels: their finite Edwards–Sokal conditional sign moments depend only on the complete root-component partition. Their critical conditional moments are therefore given by independent fair signs on those finite FK components. By (FG16), and by nonpercolation for \(\mu_c\)-almost every conditional FK law, the relevant source moments are the limits of the free conditional Ising source moments on \(H(q)\cap B_L\). The finite-volume nonnegative-source fourth-deficit inequality passes along this limit. Thus \(\Delta_\pm(q)\ge0\) for \(\mu_c\)-almost every \(q\), and (FG14)–(FG15) retain their stated pointwise meaning.

There is also a narrower consistency check not requiring the full kernel conclusion: the critical version of the last line of (FG6), followed by the already reviewed full-allocation factorization (38)–(39) of [query-bridge.md](../../../../../allocation-variance/mp/author/sources/query-bridge.md), gives \(\mathbb E(\rho_+\rho_-\mid q)=fg\). Together with (FG5), this already yields the particular conditional zero covariance in (FG12). The full kernel proof is needed for the adaptive edge-observation statement below.

## 5. Observing only FK edges gives a negative source deficit

The base law is invariant under \(q\mapsto-q\) with \(\Omega\) unchanged. The density \(\rho\) depends only on \(\Omega\), whereas \(\widehat r\) changes sign. Therefore

\[
\mathbb E(\widehat r\mid\Omega)=0,
\qquad
\mathbb E(\rho_+\mid\Omega)
=\mathbb E(\rho_-\mid\Omega)=\rho.
\tag{FG20}
\]

For any sub-sigma-algebra \(\mathscr A\subseteq\sigma(\Omega)\), define the two source posterior densities
\(a_{\mathscr A}=\mathbb E(\rho_+\mid\mathscr A)\),
\(b_{\mathscr A}=\mathbb E(\rho_-\mid\mathscr A)\).
They satisfy

\[
\boxed{
a_{\mathscr A}=b_{\mathscr A}=\mathbb E(\rho\mid\mathscr A),
\qquad
1-\mathbb E(a_{\mathscr A}b_{\mathscr A})
=-\operatorname{Var}\bigl(\mathbb E(\rho\mid\mathscr A)\bigr)\le0.
}
\tag{FG21}
\]

In particular the complete uncolored FK graph has expression \(-V\), while the complete colored graph has expression \(\delta\). The allocation-only nonnegative source-deficit filtration cannot be extended to arbitrary edge-first observations with its monotonicity unchanged. The edge observation may carry positive source information while providing a negative value of this particular deficit expression.

### Exact one-edge witness

Take two adjacent vertices, equal endpoint weights one, and \(t=\tanh J\in(0,1)\). In the base spin/coin construction, the edge opens only when both original spin edges are satisfied. Hence

\[
\mathcal B(\Omega\text{ open})
=\left(\frac{1+t}{2}\right)^2(1-e^{-4J})=t.
\]

Here \(C=2(1+t)\), and

\[
\rho=
\begin{cases}
1/(1+t),&\Omega\text{ closed},\\
2/(1+t),&\Omega\text{ open}.
\end{cases}
\]

Thus

\[
\boxed{
\operatorname{Var}\rho=\frac{t(1-t)}{(1+t)^2}>0,
\qquad
1-\mathbb E(a_\Omega b_\Omega)
=-\frac{t(1-t)}{(1+t)^2}.
}
\tag{FG22}
\]

The original physical deficit is \(\delta=(1+3t)/(2(1+t))\). At \(t=1/2\), the edge-only expression is \(-1/9\), while \(\delta=5/6\). At this value, directly \(\mathbb EH=1\), checking \(\delta=h-3V/2\) in this example. This is a genuine finite induced cubic edge, with the original nonnegative source; no abstract substitute source is involved. It refutes a nonnegative-deficit claim for all edge-observation prefixes, not a variance bound by \(\delta\).

## 6. After the full allocation, single-edge responses do not overlap

Now take the other observation order. Reveal all of \(q\) first. Thereafter a query policy chooses an FK edge based only on the observed history, the known allocation, and an independent random seed. It reveals the actual edge bit. The marks and integer currents remain hidden.

Let \(\mathscr F_t\) be that history, with \(\mathscr F_0\) containing \(q\) and the independent seed, and put

\[
a_t=\mathbb E(\rho_+\mid\mathscr F_t),
\qquad b_t=\mathbb E(\rho_-\mid\mathscr F_t).
\]

Conditionally on \(q\), the two base FK color graphs are independent in finite volume and, by (FG16), in the actual critical law. At every realized finite adaptive history, the event describing the revealed bits is a product of an event on the plus edges and an event on the minus edges. Adaptivity does not change this: after fixing the realized answers and seed, each chosen edge is fixed. The conditional product structure persists.

An eligible queried edge has one known color. If it is plus, \(\rho_-\) depends only on the untouched minus graph, so the two branch values of \(b_{t+1}\) are equal to \(b_t\). If it is minus, the two branch values of \(a_{t+1}\) are equal to \(a_t\). An edge joining different allocations is deterministically closed. Therefore, on every positive-probability history with both query outcomes of positive conditional probability,

\[
\boxed{
(a_{t+1}^{(1)}-a_{t+1}^{(0)})
(b_{t+1}^{(1)}-b_{t+1}^{(0)})=0.
}
\tag{FG23}
\]

Every same-query product of the two source responses is zero. Deterministic queries contribute zero without assigning a conditional expectation on an impossible branch. Dividing by positive source likelihoods to express the nondegenerate case as a Bayesian source-bias product does not change the conclusion on histories common to both sources.

Equivalently, \(a_tb_t\) is a martingale along these edge disclosures. In fact the preserved conditional product structure gives
\(a_tb_t=\mathbb E(\rho_+\rho_-\mid\mathscr F_t)\).
Thus

\[
\boxed{
1-\mathbb E(a_tb_t)=\delta
\quad\text{for every }t.
}
\tag{FG24}
\]

At a fixed source the densities are bounded, so the same expectation identity holds at bounded stopping times and under limits of infinite such query sequences. Revealing every bit of a finite chosen block also preserves the product structure: each complete block outcome factors between the two colors, or it can be exposed one edge at a time.

This statement is deliberately about actual bit disclosures. A lossy Boolean query mixing edges of both colors may have a nonrectangular history and is not covered by (FG23). Such a query cannot be assigned a nonnegative deficit telescope from the present argument. If one eventually completes the edge record, any apparent gain relative to the full-allocation value must be offset, because the final value is again \(\delta\) by (FG8). No positive macroscopic response follows by restarting that query from an unconditioned history.

The full allocation reveal is an idealized sigma-algebra, not a finite algorithmic stopping rule. The conclusion identifies what a proposed refinement after that information has been supplied can and cannot contribute. It does not exclude an interlaced allocation/edge procedure with a separately proved covariance structure.

## 7. Fixed summable sources and retained failure record

All critical identities above first hold for a fixed finite-support source. For a fixed nonnegative \(w\in\ell^1\), let \(w^A=w\mathbf1_A\), \(W=\sum_xw_x\), and \(W_A=\sum_{x\in A}w_x\). Keep a finite initial support with \(C_A\ge c_0>0\). On every common cluster partition,

\[
0\le\sum_DW_D^2-\sum_D(W_D^A)^2\le W^2-W_A^2,
\]

\[
0\le\sum_DW_D^4-\sum_D(W_D^A)^4\le W^4-W_A^4.
\tag{FG25}
\]

The signed quadratic numerator has absolute truncation error at most \(W^2-W_A^2\). Together with the inherited \(C_A\to C\), these give uniform convergence of \(\rho,\widehat r,H\) and all bounded fixed-degree products used here. The original spin sums converge uniformly as well. Conditional expectation is an \(L^\infty\) contraction, so the conditional identities and the sector deficits pass in the same critical background. Product-kernel independence is a statement of the source-free base law and remains available for the limiting source observables.

The original source records are restored by the reviewed marked-mixture truncation (F22), not by altering their pair law. Thus (FG1)–(FG24) hold for every fixed nonnegative summable source. The outer-volume limit precedes source restoration, and variation of a physical source scale comes afterward. No scale-uniform FK tail rate or reverse containment is inferred.

The attempted bridge and its present boundary are concrete:

1. The positive source-FK mass \(h\) has a precise original-source meaning, but its relation to \(\delta\) includes the even variance with the wrong sign for using a lower bound on \(h\) alone.
2. Sector fourth deficits pay exactly the extra conditional FK variance. They leave the previously identified common allocation variance in (FG15).
3. Edge-first observations give the negative expression (FG21), already on one physical edge.
4. Full-allocation-first edge disclosures give zero same-query overlap, despite the complete-output information budget.
5. Interlaced or lossy mixed-color observations are not ruled out. They require their own sign or compensation theorem; the present full-FK identities do not supply one.

No tree-threshold scan or numerical experiment was used. The one-edge witness and all moment formulas are exact algebraic calculations.

## Provenance and review status

The source/FK normalization and actual critical completion are taken from [current-fk-completion.md](../../../candidate/received/sources/peer336/work/current-fk-completion.md), canonical SHA256 `7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5`. The improved complete-output information bounds are taken from fk-source-information-sharpening.md, canonical SHA256 `1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f`. Neither coupling nor those bounds is claimed anew.

The finite boundary-disagreement construction used in (FG17) is the proof preceding (36) in [query-bridge.md](../../../../../allocation-variance/mp/author/sources/query-bridge.md), canonical SHA256 `a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca`. The conditional-kernel argument here applies that construction to arbitrary finite edge observables and explicitly performs the two limits. Its nonpercolation input is the same actual colored-FK theorem frozen from Defect Ultra at commit `11f4cb071a9f4fc96087f31676fd34b64c152979`, blob `8dfdf81a30e2053922c3c384df079fff39ef6fc7`, as already read and reviewed in the input manuscripts.

During parallel independent work, the energy-bridge contributor obtained the same fourth-moment and equal-variance identities. The query-bridge contributor also independently found the reverse, fixed-\(\Omega\) antiferromagnetic quotient-color structure before learning of that parallel work. The quotient Hamiltonian and its signed covariance development are left to [fk-quotient-color-law.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-quotient-color-law.md), whose submitted mathematical freeze is `6c5d61d71bb0e05eea54994e20a2ea869ef78dc81b712eaf74a8ac64311e9370`. That companion is not an additional premise in the present proofs. Component colors conditional on \(\Omega\) are not assumed independent or fair jointly.

The endpoint-bridge contributor independently developed the actual full-allocation conditional kernel and the two observation-order boundaries in [fk-edge-response.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-edge-response.md), submitted mathematical freeze `2a59d641e30cc65487a13bfcca2d03fd792759f320a5639dac2d59eab4be800e`. Its (ER19)–(ER21) and the present (FG16)–(FG19) are independent proofs of the same completion and count as one result. The overlap of (ER13)–(ER17) with (FG20)–(FG24) is likewise recorded once. The endpoint manuscript separately develops the legal-prefix GKS edge-bias formula and information budget; those formulas were not used to derive the fourth geometry here. The two manuscripts were drafted independently before their full texts were exchanged. The principal contribution retained in this manuscript is the complete fourth cluster-mass decomposition, the sector payment identity and the conditional common variance.

The research coordinator completed the [full nonparticipant mathematical review](../../../candidate/received/sources/peer336/msg/fk-fourth-geometry-review.md), with result **PASS** for (FG1)–(FG25), including the actual critical conditional kernel, sector positivity, observation-order statements and fixed summable-source passage. The reviewer did not develop this route. The independently audited mathematical freeze was `ba51db997a3e01aac685328df4f37085cabd308bfe070385fee7317f9d56178f`. After that freeze, the author only made the requested one-edge wording explicit (“At this value”) and updated this review-status paragraph. No equation or mathematical scope changed.
