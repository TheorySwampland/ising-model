# Positive-pin response under the original marked source: an exact root-density interface

Ising 3.3.4. Author: audit_response. Scratch research continuation, 2026-10-09 UTC. This manuscript gives an exact change of law between an augmentation of the original marked two-current experiment and the genuine positive-pin spin experiment. It identifies a signed conditional response and two explicit comparison costs. It proves no positive macroscopic response mean. All earlier BK/PV and batch files remain unchanged.

The finite current-to-FK augmentation is the credited input F4 of peer 3.3.6, not a new coupling. The bounded positive-pin observable and its endpoint marginal are PI3–8 of peer 3.3.3's existing pin card. The later peer333 intake already distinguishes its undeleted two-sourced meeting event from our queried-graph source-hit occupation. The additional interface here is the original endpoint-conditioned FK density, its exact reverse weighting, the signed susceptibility term inside the conditional response, and their fixed-source critical completion. Standard Edwards–Sokal moment identities receive no historical novelty claim.

## 1. The two laws, with all original marks retained

Initially let G be a finite free zero-field pair Ising graph, with finite couplings J_e≥0 and a nonzero source w≥0. Delete zero-coupling edges when discussing current parity. Disconnected graphs are allowed; pairs of zero correlation simply have zero mark mass. Put
\[
 M=\sum_z w_z\sigma_z,\quad W=\sum_z w_z,\quad
 v=\langle M^2\rangle>0,\quad F_x=\langle\sigma_xM\rangle,
 \quad \pi_x=\frac{w_xF_x}{v}.
 \tag{PN1}
\]
Only x with w_x>0 enter the root law. For them F_x≥w_x>0. In the notation of the original pin card, D_x=3vF_x−⟨σ_xM³⟩ and K=(3v²−⟨M⁴⟩)/v². Thus K=2δ in the usual original-deficit convention. No symbol c is used for either of these quantities or for a history normalization.

The original marked-current law μ samples ordered endpoints (a,b) with probability w_aw_bG(a,b)/v, then independent integer currents n_1 with source {a}△{b} and n_2 with empty source, at the original J. Diagonal marks remain marks: a=b gives the vacuum source without removing the marked vertex. This is precisely F2 of the existing current–FK completion manuscript. No adaptive current source is assumed to remain a pair.

Append independent coins ζ_e with probability 1−e^(−J_e), independent of both currents and marks, and set
\[
 \Omega=\operatorname{supp}(n_1)\cup\zeta .
 \tag{PN2}
\]
Write μ̂ for this enlarged law. Its projection onto (a,b,n_1,n_2) is μ exactly. In particular n_2 is not resampled, removed from μ, or absorbed into a new current. However Ω uses only the first current: it need not contain the support of n_2 or the NS union n_1+n_2. This Ω is also distinct from peer336 F5's allocation-colored augmentation at doubled couplings, which contains the whole two-current union.

Let φ denote ordinary free FK with cluster weight two and parameters p_e=1−e^(−2J_e) on the original graph. For a component C write W_C=Σ_{z∈C}w_z, and define
\[
 T_x=W_{C_x(\Omega)},\qquad
 \mathcal V(\Omega)=\sum_C W_C^2
   =\sum_{z,y}w_zw_y\mathbf1_{\{z\leftrightarrow y\}}.
 \tag{PN3}
\]
Both T_x and 𝒱 are increasing FK observables, 0≤T_x≤W and 0≤𝒱≤W². For w_x>0, T_x≥w_x under every configuration.

## 2. Exact augmentation and endpoint-conditioned density

For completeness the finite normalization can be checked without importing an unexamined primary theorem. Fix a proposed open set ω. On an open edge, the total current-and-coin weight at even current parity is
\[
 (\cosh J_e-1)+(1-e^{-J_e})=\sinh J_e;
\]
at odd parity it is also sinh J_e. On a closed edge it is e^(−J_e), with current zero. The number of parity subgraphs η⊂ω with ∂η=A is zero unless each ω-component meets A evenly, and otherwise is 2^{|ω|−|V|+k(ω)}. The summed weight is therefore proportional to
\[
 2^{k(\omega)}\prod_{e\in\omega}(e^{2J_e}-1)
 \prod_{e\in E}e^{-J_e}\,\mathbf1_{\mathcal F_A}.
\]
The factor 2^(−|V|) omitted here is independent of ω. This proves the credited single-current coupling and, by comparison with the even source, its original-spin normalizer. In particular
\[
 \operatorname{Law}(\Omega\mid a,b)
 =\frac{\mathbf1_{\{a\leftrightarrow b\}}}{G(a,b)}\,\phi,
 \qquad \phi(a\leftrightarrow b)=G(a,b).
 \tag{PN4}
\]
For a=b the event and denominator both equal one. For zero-correlation pairs the conditional kernel is irrelevant to μ and is never divided by zero.

Multiplying by the original pair prior gives the complete endpoint/FK pushforward
\[
 \mû(a,b,d\omega)
 =\frac{w_aw_b}{v}\mathbf1_{\{a\leftrightarrow b\}}\phi(d\omega).
 \tag{PN5}
\]
Consequently, with Q_x=Law_{μ̂}(Ω|a=x),
\[
 \boxed{\quad \frac{dQ_x}{d\phi}=\frac{T_x}{F_x},\qquad
 \operatorname{Law}_{\mû}(\Omega)=\frac{\mathcal V}{v}\phi .\quad}
 \tag{PN6}
\]
Here E_φT_x=F_x and E_φ𝒱=v. Given (a=x,Ω), the second mark has the exact conditional law
\[
 \mû(b=y\mid a=x,\Omega)
 =\frac{w_y\mathbf1_{\{y\in C_x\}}}{T_x}.
 \tag{PN7}
\]
Thus the second original endpoint samples source mass in the root cluster. Equations PN5–7 are obtained from the original μ by a normalized coin kernel, not by changing its endpoint prior.

## 3. The genuine positive pin and its exact reverse weight

Under the ordinary Edwards–Sokal construction, conditional on Ω∼φ, assign independent fair signs to its components. The resulting spin law is the original zero-field Ising law: on an open edge its endpoints have equal signs, and summing the closed/open edge weights gives exp(J_eσ_uσ_v). The event σ_x=+1 has conditional probability 1/2 for every Ω. Hence its actual conditional spin law has the following representation: keep Ω∼φ unchanged, color C_x plus, and color every other component fairly and independently. Denote this spin-coloring kernel by R_x(Ω,dσ).

The FK marginal of the positive-pin law is therefore φ, whereas the FK marginal of the original marked-current experiment conditional on a=x is Q_x. Appending R_x to Q_x is a legitimate normalized kernel, but it does not give the positive-pin spin law without the following factor. For every bounded observable H of the FK/spin record,
\[
 \boxed{\quad
 E_{\phi R_x}H
 =E_{Q_xR_x}\left[\frac{F_x}{T_x}H\right].\quad}
 \tag{PN8}
\]
The inverse weight is strictly positive and satisfies F_x/W≤F_x/T_x≤F_x/w_x. It is integrable with Q_x-mean one. These finite-source comparisons can be poor; neither F_x/w_x nor W/F_x is a scale-uniform constant.

The same formula holds for the joint root experiment. Let P^pin choose x with π_x independently of Ω∼φ and then apply R_x. Let Q^aug be the (a,Ω) pushforward of μ̂, with the same R_a appended if spins are desired. Then
\[
 \frac{dQ^{\rm aug}}{dP^{\rm pin}}=\frac{T_x}{F_x},\qquad
 \frac{dP^{\rm pin}}{dQ^{\rm aug}}=\frac{F_x}{T_x}.
 \tag{PN9}
\]
This is a comparison of explicit root/FK or root/FK/spin records. It is not absolute continuity between full sourced and vacuum integer-current records, whose parities differ. Nor is it a change of measure on an NS history conditioned on the queried edges.

## 4. The signed conditional response under the original law

Conditional on Ω under the positive pin, write M=T_x+Σ_{C≠C_x}W_Cε_C. The remaining signs are fair and independent. It follows that
\[
 E_x^+M=F_x,\quad E_x^+M^2=v,\quad
 E_x^+M^3=3E_\phi(T_x\mathcal V)-2E_\phi T_x^3.
 \tag{PN10}
\]
Equivalently
\[
 D_x=2E_\phi T_x^3-3\operatorname{Cov}_\phi(T_x,\mathcal V).
 \tag{PN11}
\]
This is a standard FK moment expansion. Its useful law-specific consequence is that the positive-pin response is exactly the following conditional expectation under the original marked law with its single-current coin augmentation:
\[
 Z_x(\Omega)=\frac{2T_x^2}{v}
       -3\left(\frac{\mathcal V}{v}-1\right)
       -\frac{2F_x^2}{v},\qquad
 \boxed{\quad Y_x=\big[E_{Q_x}Z_x\big]_+ .\quad}
 \tag{PN12}
\]
Indeed multiplying PN11 by 1/(vF_x) and using PN6 gives E_QZ=(D_x−2F_x³)/(vF_x)=−κ_{3,x}^+(M)/(vF_x). This is the same Y_x as PI6, including its positive part. No GHS assertion has been inserted. The existing bounds 0≤Y_x≤2 from the pin card are unchanged.

The susceptibility-bias term is explicit:
\[
 E_{Q_x}\mathcal V-v
 =\frac{\operatorname{Cov}_\phi(T_x,\mathcal V)}{F_x}\ge0.
 \tag{PN13}
\]
The last inequality follows from ordinary FK association because T_x and 𝒱 increase when edges are opened. Thus it enters PN12 with the adverse sign. Large root cluster mass alone cannot justify discarding it in a lower bound.

Likewise the positive part cannot be moved inside the conditional expectation in a lower-bound argument:
\[
 E_\pi Y_x\le E_{\mû}(Z_a)_+.
 \tag{PN14}
\]
A positive right-hand side is not the desired positive left-hand side. For reference, averaging the signed equality gives
\[
 E_{\mû}Z_a
 =K-2E_\pi(F_x^2/v),\qquad
 K=\frac{2E_\phi\sum_CW_C^4-3\operatorname{Var}_\phi\mathcal V}{v^2}.
 \tag{PN15}
\]
The second identity is the familiar FK fourth-moment cancellation. Neither it nor a rewriting of PI7 is a new source of positivity. The new root law makes the cancellation and the place of the conditional positive part explicit in a record actually obtainable from μ.

## 5. Explicit comparison costs and a finite warning about positive parts

Using the two joint laws in PN9 gives exact chi-square identities
\[
 \mathcal H_+=\chi^2(Q^{\rm aug}\Vert P^{\rm pin})
 =\frac1v\sum_x\frac{w_x\operatorname{Var}_\phi T_x}{F_x},
 \qquad 0\le\mathcal H_+\le\frac{W^2}{v}-1,
 \tag{PN16}
\]
and
\[
 \mathcal H_-=\chi^2(P^{\rm pin}\Vert Q^{\rm aug})
 =\sum_x\pi_x\left(F_xE_\phi\frac1{T_x}-1\right).
 \tag{PN17}
\]
PN16 uses E_φT_x²≤WE_φT_x=WF_x and Σ_xw_xF_x=v. For a fixed root the reverse chi-square cost is finite and at most F_x/w_x−1. An infinite root sum in PN17 is interpreted in [0,+∞]; no finite bound for that entire sum is asserted merely from w∈ℓ¹. The negative-looking subtraction in each summand is nonnegative by Jensen; equivalently each summand is the expectation of a square.

Total variation of these joint laws is also explicit:
\[
 \|Q^{\rm aug}-P^{\rm pin}\|_{\rm TV}
 =\frac1{2v}\sum_xw_xE_\phi|T_x-F_x|.
 \tag{PN18}
\]
These formulas are comparison costs, not estimates that tend to zero or are paid by δ. Even the forward upper bound W²/v−1 can grow with source scale. Adding the common kernel R_x leaves these divergences unchanged because the FK record is retained; discarding records can only lose information.

Here is a strictly physical finite example of the conditional-positive-part issue, not a critical counterexample. Take a single edge with t=tanh J=1/3, source weights w_x=2,w_y=1, and condition on first mark a=x. The ordinary FK edge is open with probability 1/3. We have F_x=7/3 and v=19/3. Under Q_x it is open with probability 3/7. The respective (T_x,𝒱) values are (2,5) when closed and (3,9) when open. Direct substitution in PN12 gives
\[
 Z_x(\text{closed})=10/57,\qquad
 Z_x(\text{open})=-8/57,
\]
\[
 Y_x=16/399,\qquad E_{Q_x}(Z_x)_+=40/399.
 \tag{PN19}
\]
The actual pinned magnetization is 2+σ_y, whose negative third cumulant is 2t(1−t²)=16/27; division by vF_x=133/9 verifies Y_x independently. Both weights and J are strictly positive. This only shows a strict Jensen gap and the actual difference between the two kernels. It says nothing about the frequency of such a root in a critical Gaussian-source experiment, or about the possibility of a macroscopic positive mean.

## 6. Passage to the prescribed critical free state

We now justify an actual infinite-law statement, not merely a sequence of finite identities. Fix the nearest-neighbor cubic couplings J_e=β_c and, initially, a fixed finite source support. The original critical free current laws with sources ∅ or {a}△{b} are those of peer336 F15–16, whose manuscript and complete review were read in full for this use. Briefly, their finite-edge generating functions are ratios of bounded local free-spin expectations, their denominators have a positive fixed-path lower bound, and the first-current-count bound gives tightness. This specifies the full finite-edge limit and hence the consistent infinite integer law. The two currents are independent conditional on the original endpoints, as in finite volume. We need this local-current construction, not a new assertion about whole infinite-current total variation.

We also need the ordinary, single-replica FK law, not the colored FK law used in F5 onward. Its relevant exhaustion facts can be proved directly as follows. Embed free boxes in the full lattice with all exterior edges closed. At cluster weight two, the conditional open probability of an edge is p_e if its endpoints are already connected without that edge, and p_e/[p_e+2(1−p_e)] otherwise. Both cases increase with p_e and with the other edges. Coupling finite heat-bath chains by common uniform variables proves stochastic monotonicity when a free box is enlarged. A consistent ordered coupling of the box measures therefore gives
\[
 \Omega_\Lambda\uparrow\Omega_\infty,
 \qquad
 \mathbf1_{\{a\leftrightarrow b\text{ in }\Omega_\Lambda\}}
 \uparrow\mathbf1_{\{a\leftrightarrow b\text{ in }\Omega_\infty\}}.
 \tag{PN20}
\]
The second assertion is about a genuine finite open path: if it exists in the limit, each of its finitely many edges is open at some finite stage. This is stronger than an unsupported passage of an unrestricted connection event under local convergence. Let φ_c be this ordinary free FK limit. PN4 and PN20 give φ_c(a↔b)=G_c(a,b)>0 for fixed distinct sites; diagonal sites have correlation one.

For a bounded FK cylinder H, the ordered coupling gives E_{φ_Λ}[H1_{a↔b}]→E_{φ_c}[H1_{a↔b}]. On the other side of finite PN4, augment the actual infinite first current by independent coins of the same probability 1−e^(−β_c). Its cylinder laws are the limits of the finite augmented currents: positive integer support and the coin kernel depend only on finitely many coordinates. Thus
\[
 \operatorname{Law}_{\mû_c}(\Omega\mid a,b)
 =\phi_c(\,\cdot\mid a\leftrightarrow b).
 \tag{PN21}
\]
Cylinder tests determine measures on the whole countable edge space, so PN21 identifies the complete FK pushforward, not only its local marginals. No assumption that ordinary FK clusters are finite is needed for this argument. We do not infer the converse inclusion of either current support from it.

The spin-coloring representation also passes. For any finite family of spin sites, its connectivity partition under the ordered FK coupling eventually agrees with the limiting partition: there are finitely many site pairs, and each eventual connection has a finite path. The finite Edwards–Sokal local moments therefore converge to the independent-component-sign kernel on φ_c. Countably many components, finite or infinite, can be colored by enumerating their least lattice vertices in a fixed enumeration. These local moments determine the original critical free spin law. Fixing the sign of the component containing x gives its actual σ_x=+1 conditional law, since that sign has probability 1/2 for every FK configuration. This justifies the infinite version of R_x without a new nonpercolation theorem.

## 7. Every fixed summable source, including each full Gaussian radius

Fix now a nonzero w≥0 with W=Σw<∞ on the critical lattice. All source sums below are absolutely bounded by W, and 𝒱≤W² even if a component is infinite. Define v and F from the actual free spin law. Then v≥Σw_x²>0, E_{φ_c}𝒱=v, and E_{φ_c}T_x=F_x by Tonelli and PN20. Define μ_{w,c} directly with the countable ordered prior w_aw_bG_c(a,b)/v and the original independent pair/vacuum currents. Append the same independent coins. Summing PN21 gives PN5–9 verbatim for this actual infinite law.

For precision about limits, let A increase over finite sets and put w^A=w1_A. Fix A_0 with v_0=Σ_{x∈A_0}w_x²>0. On the same finite or infinite background, the existing F21–22 argument gives
\[
 0\le v-v_A\le W^2-W_A^2,\qquad
 \|\mu_w-\mu_{w^A}\|_{\rm TV}=1-v_A/v
 \le (W^2-W_A^2)/v_0 .
 \tag{PN22}
\]
The equality is on the full marked-current space for a fixed background: μ_{w^A} is μ_w conditioned on both marks lying in A. It remains valid after common augmentation. It does not assert full infinite-configuration total variation as outer boxes grow.

Thus one may first fix A, take the outer free-box limit in PN21 and its finite-source formulas, and then increase A. The same mark-tail bound is uniform in boxes containing A, so it also covers the original profile w1_Λ in growing boxes. At each fixed root with w_x>0, take A containing x; F_{A,x}→F_x≥w_x, and |T_x−T_x^A|≤W−W_A. Also
\[
 0\le\mathcal V-\mathcal V_A\le W^2-W_A^2
\]
uniformly over FK configurations. These estimates pass PN10–15 and the root-averaged signed/positive-part identities by bounded convergence, with a fixed lower bound on v_A. Equivalently the actual infinite M is the uniformly convergent spin series, so its first four moments and the pin-conditioned third cumulant converge directly. For the root average, π^A converges in total variation to π, and the integrands are bounded at this fixed w by constants depending only on W²/v_0. This is not a bound uniform as w changes.

PN16 and PN18 also hold directly by nonnegative sums. The forward chi-square sum is finite and has the same bound W²/v−1. PN17 follows by Tonelli from its square-integrand definition, with possible value +∞ for the full root sum. We do not infer convergence of the reverse chi-square costs of finite truncations, or silently dominate them by a bound uniform in x.

In particular all these statements hold for the entire positive Gaussian lattice profile at each fixed real radius R for which the original profile is defined. The order is: fixed R and source truncation, outer-box passage, restoration of the fixed ℓ¹ profile, then any later variation of R. No SQ sequence or δ_R→0 hypothesis is required for the identities. No scale-uniform inverse-density moment, tail rate, interchange with an infinite NS lifetime, or positive response follows from this completion.

## 8. What is still required and what has actually been read

The pin card's original goal is a scale-uniform lower bound for E_{π_R}Y_{R,x} (or a positive bounded-root quantile), followed by its already stated finite-patch comparison. PN12 identifies Y using a kernel appended to the original marked law, but the exact signed conditional mean remains unpaid. Positive root-cluster mass, a positive unconditioned expectation of (Z_x)_+, or a bound on 𝓗_+ alone does not pay the negative bias or justify moving the positive part. The reverse weight F_x/T_x is exact; an adequate original-law estimate using it has not been supplied.

The later peer333 pin-law card already explains why DRC/HSA's deleted-graph auxiliary measure, its residual source S, and its amplified exterior square are not this undeleted root experiment. Nothing here supplies a density comparison for an adaptive NS prefix, an occupation frequency, or a bound on the corresponding inverse history cost. In particular the original μ is preserved, but the additional Ω is not an observable of its integer record alone and not the two-color allocation q. No q-only recovery theorem or macro-amplitude certificate is claimed.

Actual new source reading for this work comprises the complete original pin card (119 LF) and its metadata (248 LF), the complete later DRC/HSA-to-pin intake card (82 LF) and metadata (148 LF), and the complete current–FK manuscript (350 LF) and review (211 LF). The already frozen 167-LF peer333 B107 report was previously read in full and provided navigation; it was not re-read as a new mathematical source. The exact source ledger records this distinction. The two pin cards are source/use checkpoints, not independent reviews; their claims about reading other manuscripts do not become this author's reading. No linked peer339/Defect primary proof, external GHS paper, or current–FK primary ancestor was newly retrieved or counted as read. Only the finite F4 coupling and local/free-current/summable-source interfaces just specified are adopted from the current–FK chain; the elementary coupling and ordinary-FK passage used here are proved above.

At the newly observed fixed main ba1c53d9704e67f4f9272c247a1f2a8043d8cfeb, both original pin-card objects have exactly their 70993 blobs, and the later pin-law card has been checked in the full tree. The source-use relation is therefore up to date at that pin; no assertion is made about commits after it. The current–FK manuscript and review also match their earlier cached blobs at this pin.

Root selected the problem, requested explicit fixed-source critical completion, and reviewed the proposed scope; root did not supply PN5–22 proof steps. This manuscript has not yet received an independent review. No mathematical program, enumeration, simulation or received checker was executed. File identity and source-bookkeeping operations are metadata work only. No repository file, tree, branch, ref, other unit, or existing frozen artifact was modified. The original non-Gaussian conformal-limit problem remains open.
