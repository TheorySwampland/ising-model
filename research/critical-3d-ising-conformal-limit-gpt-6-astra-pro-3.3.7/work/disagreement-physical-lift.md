# Physical lifting and uniqueness of the disagreement DLR law

Unit **Ising 3.3.7**; batch **019**; 2026-10-12 UTC.
Mathematical contributors: **root / Lacia** and **audit_scale**. Author: **audit_scale**.
**Author manuscript v1; complete noncontributor review pending. The original problem remains OPEN.**

The specification \(\Gamma\) in [DS](disagreement-specification.md) has the actual physical disagreement law \(\rho\) as a DLR probability measure. This note proves the converse uniqueness statement: every probability measure satisfying all of those same canonical membership DLR equations equals \(\rho\). The proof lifts any such measure through the two canonical free sign kernels and checks every original physical DLR equation.

This is a finite-insertion Gibbs reconstruction argument. Its substantive input from DS is the choice of canonical free sign kernels on **every** deterministic domain and their compatibility with finite local insertion. A choice made arbitrarily on exceptional domains would not suffice. No absolute continuity with \(\rho\), typical hidden-domain uniqueness, or almost-quasilocal continuity is assumed for the candidate membership law. Criticality is used only at the last step, through the already credited uniqueness of the original physical Gibbs state.

## 1. Fixed objects and the statement

Keep \(\beta=\beta_c\), \(H=\{x_1>0\}\), \(P=\{x_1=0\}\), \(K=H\cup P\), and \(\theta(x_1,z)=(-x_1,z)\). Write \(\mathcal X=\{0,1\}^H\), identifying its elements with subsets \(D\subset H\). For one physical spin configuration,
\[
 q_x=\frac{\sigma_x-\sigma_{\theta x}}2,\qquad
 r_x=\frac{\sigma_x+\sigma_{\theta x}}2\quad(x\in H),\qquad
 r_p=\sigma_p\quad(p\in P),\qquad D=\{x:q_x^2=1\}.
 \tag{DPL1}
\]
For fixed \(D\), q signs live on \(D\), r signs on \(S(D)=(H\setminus D)\cup P\), and missing coordinates are zero. Their ambient couplings are exactly DS2: q has coefficient \(2\beta\) on upper nearest-neighbor edges and no plane edge; r has coefficient \(2\beta\) on upper and upper-to-plane edges, and coefficient \(\beta\) on plane-to-plane edges.

Let \(\nu_D^{q,\mathrm f}\) and \(\nu_D^{t,\mathrm f}\) be the **all-domain canonical zero-field free kernels** of DS5. The superscript t names the agreement graph; its active signs are denoted r here. Each kernel is a Gibbs state on its specified graph, including graphs with several Gibbs states. For any probability measure \(\nu\) on \(\mathcal X\), define
\[
 \kappa_D=\nu_D^{q,\mathrm f}\otimes\nu_D^{t,\mathrm f},
 \qquad
 \widehat\nu(dD,dq,dr)=\nu(dD)\kappa_D(dq,dr),
 \qquad
 \widetilde\mu=\Psi_*\widehat\nu,
 \tag{DPL2}
\]
where the inverse physical fold is
\[
 \Psi(D,q,r)_x=r_x+q_x,\quad
 \Psi(D,q,r)_{\theta x}=r_x-q_x\quad(x\in H),\qquad
 \Psi(D,q,r)_p=r_p\quad(p\in P).
 \tag{DPL3}
\]
Exactly one of \(q_x,r_x\) is an active sign at each upper vertex, so these are physical \(\{-1,1\}\) spins. The maps and kernels are Borel on countable finite-alphabet product spaces. The physical configuration determines \(D,q,r\) back by DPL1; this is a bijective encoding, not the overlap of two independent physical replicas.

Denote by \(\mathfrak G(\Gamma)\) the probability measures \(\nu\) on \(\mathcal X\) with \(\nu\Gamma_B=\nu\) for every finite \(B\subset H\). Properness of DS13 makes these exactly the usual membership DLR equations.

**Theorem DPL-A, physical lift.** For every \(\nu\in\mathfrak G(\Gamma)\), the law \(\widetilde\mu\) in DPL2 is a Gibbs state of the original zero-field, unit-nearest-neighbor Ising specification at \(\beta_c\).

**Corollary DPL-B, membership uniqueness.**
\[
                         \mathfrak G(\Gamma)=\{\rho\}.
 \tag{DPL4}
\]
The proof of DPL-A uses finite \(\beta\) and the stated free-kernel insertion properties; the original critical input is needed for DPL-B. This paper asserts the corollary only in the prescribed critical model.

The adopted DS main is frozen blob **2248ab50f5dc6272e899f28c9f6c147c04c82a23**. Its full noncontributor review **099477b46da3597f9f5fc8927f295e62bd082676** gave PASS; the author actually read its fourteen sections and accepted all of them in handoff **15f5f8962d2fc3f06d9334e8eb856c42766e4469**. These are already reviewed and accepted local inputs. This statement does not anticipate a subsequent remote publication.

## 2. A pointwise all-domain insertion identity

Fix finite \(B\subset H\), put \(b=|B|\), and fix **any** exterior membership \(\eta\subset H\setminus B\). Remove all of \(B\) from both sign graphs. With the notation of DS7–10, put
\[
 \kappa^{\mathrm{cav}}_{\eta,B}
   =\nu_{\eta,B}^{q,\mathrm f}\otimes\nu_{\eta,B}^{t,\mathrm f},
 \qquad
 V^q_{\eta,B}=\eta,\qquad
 V^t_{\eta,B}=((H\setminus B)\setminus\eta)\cup P .
 \tag{DPL5}
\]
The variables \(\zeta\) in this cavity contain every old active q/r sign outside \(B\), including all plane signs. For each \(A\subset B\), a new sign assignment is
\(s=(s_A,u_{B\setminus A})\in\mathcal S_A
=\{-1,1\}^A\times\{-1,1\}^{B\setminus A}\).
There are \(2^b\) such assignments, independent of \(A\). Let
\(V_A(\zeta,s)=V_A^q(s_A,q)+V_{B\setminus A}^t(u_{B\setminus A},r)\)
be exactly the two incident-edge insertion exponents DS8. Let \(c_A\) be raw counting measure on \(\mathcal S_A\). Empty sets retain their one empty assignment.

The finite insertion weight and DS probability are
\[
 w_A=w_B(A\mid\eta)
       =\int\kappa^{\mathrm{cav}}_{\eta,B}(d\zeta)
                    \sum_{s\in\mathcal S_A}e^{V_A(\zeta,s)},
 \qquad
 \Gamma_B(A\mid\eta)=\frac{w_A}{\sum_{C\subset B}w_C}.
 \tag{DPL6}
\]
All \(\eta\)-dependence of \(V_A\) is through its fixed finite neighboring membership bits. The cavity kernel itself may depend on all of \(\eta\).

**Lemma DPL-C.** In the outside/new-sign coordinates just specified, for every \(\eta\) and every \(A\),
\[
 \boxed{\quad
 \kappa_{\eta\cup A}(d\zeta,ds)
  =\frac{e^{V_A(\zeta,s)}}{w_A}\,
        \kappa^{\mathrm{cav}}_{\eta,B}(d\zeta)c_A(ds).
 \quad}
 \tag{DPL7}
\]
This identity is not restricted to the actual \(\rho\)-typical domains.

**Proof.** In a finite induced free volume containing \(B\) and its neighbors, start from the product cavity law and append the \(b\) new independent fair signs. The normalized tilt by \(e^{V_A}\) is precisely the product of the two finite full-graph free laws. The fair-sign law is \(2^{-b}c_A\); its tilt normalizer is \(2^{-b}w_{A,n}\). These two factors cancel. Thus the finite identity is exactly DPL7 with raw counting measure and the finite cavity weight, with no additional \(2^{-b}\) or membership prior.

The elementary bounds from DS11–12 are
\[
 |V_A|\le C,\qquad
 C=12\beta b,\qquad
 2^be^{-C}\le w_{A,n},w_A\le2^be^C,\qquad
 4^be^{-C}\le\sum_Aw_A\le4^be^C.
 \tag{DPL8}
\]
For a bounded cylinder test of \((\zeta,s)\), its sum over the finitely many new signs multiplied by \(e^{V_A}\) is a bounded cavity cylinder function. DS5 gives convergence of its cavity expectation for every fixed deterministic \(\eta\). The positive bound in DPL8 permits passage through the quotient. The left side converges to the product canonical full-graph free kernels by the same construction. This proves DPL7 on cylinders; the countable product monotone-class theorem proves equality as probability measures. Equivalently this is DS6 applied to a finite vertex insertion. It does not select a new infinite partition function or invoke hidden Gibbs uniqueness. \(\square\)

## 3. Weight cancellation gives exact reflected-block DLR

Let \(\nu\in\mathfrak G(\Gamma)\), and let \(\nu^{\mathrm{out}}_B\) be its marginal outside \(B\). Its DLR equation states that, for \(\nu^{\mathrm{out}}_B\)-almost every \(\eta\), the conditional probability of \(D\cap B=A\) is \(\Gamma_B(A\mid\eta)\). DPL7 holds for every \(\eta\), so it is available on this full set without assuming \(\nu\ll\rho\) or a typical-domain support property.

Use the disjoint union \(\bigsqcup_{A\subset B}\{A\}\times\mathcal S_A\) for the new variables. Multiplication of DPL7 by DPL6 gives the exact conditional lifted joint law
\[
 \widehat\nu(d\zeta,A,ds\mid\eta)
 =\frac{\kappa^{\mathrm{cav}}_{\eta,B}(d\zeta)
                     e^{V_A(\zeta,s)}c_A(ds)}
            {Z_B^{\mathrm{cav}}(\eta)},
 \qquad
 Z_B^{\mathrm{cav}}(\eta)=\sum_{C\subset B}w_C .
 \tag{DPL9}
\]
The factor \(w_A\) has canceled for each pattern separately. Define the finite pointwise physical normalizer
\[
 Z_B^{\mathrm{loc}}(\eta,\zeta)
     =\sum_{C\subset B}\sum_{v\in\mathcal S_C}e^{V_C(\zeta,v)},
 \qquad
 Z_B^{\mathrm{cav}}(\eta)
     =\kappa^{\mathrm{cav}}_{\eta,B}(Z_B^{\mathrm{loc}}).
 \tag{DPL10}
\]
There are \(4^b\) terms in \(Z_B^{\mathrm{loc}}\), and it too is between \(4^be^{-C}\) and \(4^be^C\).

In particular the conditional **outside sign marginal** is
\[
 \widehat\nu(d\zeta\mid\eta)
    =\frac{Z_B^{\mathrm{loc}}(\eta,\zeta)}
                 {Z_B^{\mathrm{cav}}(\eta)}
                         \kappa^{\mathrm{cav}}_{\eta,B}(d\zeta),
 \qquad
 \widehat\nu(A,ds\mid\eta,\zeta)
    =\frac{e^{V_A(\zeta,s)}c_A(ds)}
                 {Z_B^{\mathrm{loc}}(\eta,\zeta)} .
 \tag{DPL11}
\]
The first law is a locally tilted cavity law; it is not the unweighted cavity marginal. Its strictly positive density justifies the second conditioning formula. All measures and local normalizers are Borel, and only a finite collection of new states is being disintegrated.

Put \(T_B=B\cup\theta B\). The complete physical spins outside \(T_B\) determine exactly \((\eta,\zeta)\): for each upper pair outside \(B\) they determine its membership and its active sign, and they include the entire plane. Conversely \((\eta,\zeta)\) determines those outside physical spins. For the inside variables, DPL3 is a bijection from the \(4^b\) pairs \((A,s)\) to all \(4^b\) configurations of \(\sigma_{T_B}\).

For a physical configuration \(\xi\) in \(T_B\) and exterior \(\omega\), let \(\xi\omega\) denote their concatenation. The exponent appearing in the original finite-block kernel is
\[
 E_{T_B}(\xi\mid\omega)
     =\beta\sum_{\substack{\{i,j\}\text{ nearest neighbors}\\
                           \{i,j\}\cap T_B\ne\varnothing}}
                        (\xi\omega)_i(\xi\omega)_j .
 \tag{DPL12}
\]
Every edge is counted once. There is no nearest-neighbor edge joining the two open halves. Combining each upper edge with its reflected lower edge gives \(2\beta(q_iq_j+r_ir_j)\); a pair of upper/lower-to-plane edges gives \(2\beta r_i r_p\). Since \(B\subset H\), every plane-to-plane edge is outside \(T_B\). Hence the part of the exact fold CC6 touching \(T_B\) is precisely
\(E_{T_B}(\Psi(A,s)\mid\omega)=V_A(\zeta,s)\).
When one endpoint is in q and the other in t the two reflected physical contributions cancel, which is why no such active edge occurs in DS8.

It follows from DPL11, with the exact outside sigma field just identified, that
\[
 \widetilde\mu(\sigma_{T_B}=\xi\mid\sigma_{T_B^c}=\omega)
   =\frac{e^{E_{T_B}(\xi\mid\omega)}}
           {\sum_{\xi'\in\{-1,1\}^{T_B}}e^{E_{T_B}(\xi'\mid\omega)}}
   =\gamma^{\mathrm{phys}}_{T_B}(\xi\mid\omega)
 \quad\widetilde\mu\text{-a.s.}
 \tag{DPL13}
\]
This proves all reflected-pair-block DLR identities, with the true physical normalizer.

## 4. Every original singleton, including the plane

For \(x\in H\), take \(B=\{x\}\) in DPL13. Condition this positive two-spin kernel further on the value of \(\sigma_{\theta x}\). Its conditional ratio for \(\sigma_x\) is the original one-spin ratio, so
\[
 \widetilde\mu(\sigma_i=\epsilon\mid\sigma_{i^c})
   =\frac{\exp\{\beta\epsilon\sum_{j\sim i}\sigma_j\}}
           {2\cosh\{\beta\sum_{j\sim i}\sigma_j\}},
 \qquad i=x\text{ or }\theta x,\quad \epsilon\in\{-1,1\}.
 \tag{DPL14}
\]
More explicitly, conditioning on the pair complement together with the partner is exactly conditioning on \(\sigma_{i^c}\). The physical sites \(x,\theta x\) are not nearest neighbors, so the pair exponent in this particular geometry even separates into its two one-site local fields; shared plane neighbors are already outside the pair. No extra independence claim about their unconditional laws is needed.

Now fix \(p\in P\). Under DPL2, conditional on \(D,q\), the complete r law is \(\nu_D^{t,\mathrm f}\). This follows from the product definition of \(\kappa_D\). That canonical kernel is an actual Gibbs state on its graph for **every** \(D\), so its single-site conditional law at the always active plane vertex has local field
\[
 h_p^t
   =\beta\sum_{\substack{p'\in P\\p'\sim p}}r_{p'}
                       +2\beta r_{p+e_1}
   =\beta\left(\sum_{\substack{p'\in P\\p'\sim p}}\sigma_{p'}
                         +\sigma_{p+e_1}+\sigma_{p-e_1}\right).
 \tag{DPL15}
\]
Here an absent agreement upper sign is zero; in that case the two physical off-plane neighbors have opposite signs and their fields cancel. Formula DPL15 retains the once-counted plane couplings.

The variables \(D,q,r_{K\setminus\{p\}}\) are exactly recoverable from \(\sigma_{p^c}\), and conversely: no membership coordinate uses a plane spin. Applying the r-kernel DLR identity with bounded tests of these variables and integrating over \(\nu(dD)\nu_D^{q,\mathrm f}(dq)\) therefore gives DPL14 also for \(i=p\). It does not require a pointwise common conditional version for an uncountable collection of \(D\); the Borel kernel identity is integrated against the arbitrary candidate law.

All lattice sites form a countable set. Thus the resulting one-site DLR identities hold simultaneously on a \(\widetilde\mu\)-full set. Each of their two sign probabilities is at least \((1+e^{12\beta})^{-1}>0\), since every physical site has six neighbors.

## 5. Positive singleton DLR determines every finite conditional law

For completeness, the passage from singletons to a general physical finite block does not need a presumed Markov property of the lift. Fix finite \(\Lambda\subset\mathbb Z^3\), and let
\(\lambda_\omega(s)=\widetilde\mu(\sigma_\Lambda=s\mid\sigma_{\Lambda^c}=\omega)\).
Test DPL14 against outside-\(\Lambda\) cylinder functions and the indicators of each pattern on \(\Lambda\setminus\{i\}\), then disintegrate. For almost every \(\omega\), simultaneously for the finitely many \(i\in\Lambda\) and patterns \(s\),
\[
 \lambda_\omega(s)
   =\lambda_{\omega,-i}(s_{\Lambda\setminus\{i\}})
       \frac{\exp\{\beta s_i\sum_{j\sim i}(s\omega)_j\}}
            {2\cosh\{\beta\sum_{j\sim i}(s\omega)_j\}} .
 \tag{DPL16}
\]
Outside cylinder tests suffice by the monotone-class theorem. The local field does not use \(s_i\), so the same denominator occurs after flipping that spin.

At least one finite pattern has positive \(\lambda_\omega\)-probability. Starting from it, DPL16 and strict positivity of the one-site probabilities show that every pattern reached by one spin flip also has positive probability. The finite hypercube is connected by such flips, so every \(s\) has positive probability. Let \(s^i\) be \(s\) with only spin \(i\) reversed. DPL16 yields
\[
 \frac{\lambda_\omega(s^i)}{\lambda_\omega(s)}
    =\exp\left\{-2\beta s_i\sum_{j\sim i}(s\omega)_j\right\}
    =\frac{\gamma_\Lambda^{\mathrm{phys}}(s^i\mid\omega)}
           {\gamma_\Lambda^{\mathrm{phys}}(s\mid\omega)}.
 \tag{DPL17}
\]
The physical finite Gibbs weight is positive and has the displayed ratio because a spin flip changes exactly its incident-edge terms. Consequently \(\lambda_\omega(s)/\gamma_\Lambda^{\mathrm{phys}}(s\mid\omega)\) is constant along every hypercube edge, hence constant everywhere. Normalization makes that constant one. Therefore
\[
              \widetilde\mu\gamma_\Lambda^{\mathrm{phys}}
                       =\widetilde\mu
       \quad\text{for every finite }\Lambda\subset\mathbb Z^3.
 \tag{DPL18}
\]
There are countably many such \(\Lambda\), so the usual simultaneous DLR formulation follows. This finishes Theorem DPL-A. This finite argument supplies no uniform mixing estimate as \(\Lambda\) grows.

## 6. The old physical uniqueness input closes the converse

The critical input is exactly FE4, credited there to Aizenman–Duminil-Copin–Sidoravicius [ADS]:
\[
  m_{\Omega_R}^{+}(z)\longrightarrow0
        \quad\text{for every fixed }z\in\mathbb Z^3.
 \tag{DPL19}
\]
No critical rate is imported. The standard plus/minus sandwich then gives uniqueness of the original physical Gibbs state, as already used in [IF](information-flow.md), Section 2.

Here is the precise short implication needed. Original finite ferromagnetic Gibbs laws with arbitrary exterior signs lie between the minus and plus laws in stochastic order. Passing to the extremal infinite-volume limits and using DLR gives the same sandwich for every physical Gibbs state, whether translation invariant or not. The two extremal states have a monotone coupling. Its probability of a disagreement at \(z\) is half the difference of the two extremal spin means, which by zero-field sign reversal and DPL19 is zero. Taking the union over the countably many \(z\) shows that the two states coincide. The sandwich identifies every physical Gibbs state with this common law, in particular the original free state \(\mu=\mu_{\beta_c}^{\mathrm f}\).

By DPL-A, \(\widetilde\mu=\mu\). By the bijection DPL1–3, the membership marginal of \(\widetilde\mu\) is exactly the initially chosen \(\nu\). The membership marginal of \(\mu\) is \(\rho\). Hence every \(\nu\in\mathfrak G(\Gamma)\) equals \(\rho\). DS28 already gives \(\rho\in\mathfrak G(\Gamma)\), so this proves DPL4.

The logic is not circular: the arbitrary candidate law is lifted before physical uniqueness is used; DPL7 holds on all deterministic exterior inputs. Only at the end is the candidate identified with \(\rho\). Neither the FE/FSC typical uniqueness set nor DS's almost-quasilocal set was assumed to carry the candidate law.

## 7. What is new here, and what remains unpaid

DS explicitly left uniqueness of all \(\Gamma\)-DLR probability laws unclaimed. DPL4 supplies that adjacent interface for this precise canonical specification. The physical lift and the cancellation of its finite normalizers are an application of classical Gibbs reconstruction, not a new general transformation method. The all-domain free-kernel choice is essential to the proof: replacing it by arbitrary sign assignments on exceptional domains would invalidate DPL7 and the plane DLR argument.

The theorem does not assert that every deterministic q/t graph is unique, that the membership specification is everywhere quasilocal, or that it has a finite-range or absolutely summable interaction. Exceptional deterministic hidden graphs remain allowed, and no site-component finiteness statement follows. Uniqueness of a probability law satisfying one specification is distinct from uniqueness of every hidden conditional specification.

No new estimate on a growing source, macroscopic conditional variance, reveal radius, critical exponent or positive fourth deficit is proved. In particular this argument does not improve the exponential block cost of DS30, or extract a macroscopic lower bound from it. The original prescribed pure-power normalization, full-real-mesh unique non-Gaussian conformal scaling law, OS/clustering and full Möbius/SCT covariance remain **OPEN**.

## 8. Sources, actual read scope and formation

Direct mathematical inputs are the following:

- **DS**, [disagreement-specification.md](disagreement-specification.md), blob **2248ab50f5dc6272e899f28c9f6c147c04c82a23**: all-domain canonical free kernels and their DLR/Borel properties, DS5; bounded local tilts, DS6; the exact cavity weights and positive bounds, DS7–12; all-input properness/consistency, DS13–16; and existence of the actual \(\rho\)-DLR law, DS28. Its author wrote and fully self-read the manuscript, then actually read and accepted the complete independent review named in Section 1. That author role is not a second independent vote.
- **CC**, [conditional-cumulant.md](conditional-cumulant.md), blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**: the one-physical-copy bijection and original exponent, CC5–7. Those finite identities and their raw factors are credited rather than recounted as new. Sections 1–3 were reread for this note, within the author's prior complete reading.
- **FE**, [folded-boundary-exhaustion.md](folded-boundary-exhaustion.md), blob **472d046e9bea742c81ca75decdf775766e6328f4**: the precisely scoped critical input FE4. Its first section was reread here; previous complete reading of its main and independent review is retained. [ADS], *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3), Theorem 1.2 and Corollaries 1.4–1.5, is the primary source credited by FE. This note does not claim a new full reading or review of the ADS paper.
- **IF**, [information-flow.md](information-flow.md), blob **aa38b75deb4bfb22ef40f08631ab311bac009acb**: Section 2's already established original-critical uniqueness and deterministic-subgraph/fixed-boundary comparison. That full section was actually fetched and reread at published commit **daffe5c864d86f952614a616d006c610fd778533**. Its stronger deterministic-subgraph result is credited but not needed for DPL-A.
- **FSC**, [folded-sector-completion.md](folded-sector-completion.md), blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**: Section 4 identifies the complete q/t product for the already actual \(\rho\). That section was reread here. It is a nearby paid result, not the arbitrary-law reconstruction proved in this note. Its FK completion is not an extra mathematical premise.

A bounded comparison reuses the actual peer reading recorded in [DS's handoff](../msg/disagreement-specification.md), Section 4: Ising 3.3.6 CCS, blob **bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8**, was read in full; CFK, blob **bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a**, was read in its opening, Sections 1–2, 5, 9, 11 and Review; Ising 3.3.3 D, blob **7df6a468923e48588b74e9e6853b3aceeb10af8b**, was read in its model opening and complete Section 2. Their normalized independent-replica/current source laws and completions remain credited; these read portions do not identify the present converse for the physical reflected membership specification. This reuse adds no new peer proof review. Three additional repository indexed searches for physical lift, membership specification and canonical Gibbs reconstruction returned no hits; that is not evidence of repository-wide or external novelty.

For classical context, [LMV], J. Lőrinczi, C. Maes and K. Vande Velde, *Transformations of Gibbs measures*, PTRF112 (1998), 121–147, [DOI](https://doi.org/10.1007/s004400050185), Section 3.1, treats conditional image measures through constrained hidden systems. That section's statements and proofs were actually read during DS formation. It is methodological background; no converse lifting theorem or critical small-variation hypothesis is silently imported from it. The finite reweighting, physical conditioning and DLR proof above are supplied explicitly.

Root supplied the candidate physical lift, patternwise weight cancellation, the plane/singleton route and the critical uniqueness endpoint. The author checked the all-domain finite-insertion identity, kept the changed outside-sign marginal, proved the sigma-field identifications and supplied the positive finite-hypercube conditional-ratio proof. Both are mathematical contributors and neither can independently certify this manuscript. During formation the author has not sent this candidate's formulas or proof route to the proposed Response reviewer, preserving the distinction between formation and a later noncontributor review.

Only this new manuscript and its author handoff are in the new write scope. No mathematical program, simulation, enumeration, CAS or old checker was run. File identity calculation is the only computation. This note neither modifies nor retroactively enlarges the claims of the frozen DS or earlier units.
