# Positive-pin excess as an original-law deletion event

Ising 3.3.4. Author: audit_response. Scratch continuation, 2026-10-09 UTC. Author manuscript pending separate complete nonauthor review. All earlier manuscripts and repository files remain unchanged.

This note represents the positive-pin excess by a nonnegative connection-loss event in an explicit augmentation of the original sourced-plus-vacuum experiment. It separates target removal from the response between two surviving targets. The latter is the precise remaining geometric quantity; no lower bound uniform in the source scale is proved.

The source-cluster complement formula and source-star bound belong to ST §3. The single-visit identity and total deletion identity belong to SCC4 and SCC13. Neither those identities, GHS, nor the ordinary conditional pin formulas are new results here. The additional interface is the full-record-preserving event kernel, its surviving-target decomposition, and its completion for the actual critical free law at each fixed summable source. Root requested the excess/original-law direction but supplied no formula or proof step. The author developed the derivations below; no independent review is asserted by the author.

## 1. Original currents, two independent pairs of physical marks

Start with a finite free zero-field pair ferromagnet H, with finite couplings J_e≥0. The graph may be disconnected. Let w≥0 be nonzero and put
\[
 M=\sum_z w_z\sigma_z,\quad W=\sum_z w_z,\quad
 G_{xy}=\langle\sigma_x\sigma_y\rangle_H,\quad
 F_x=\sum_yw_yG_{xy},\quad v=\langle M^2\rangle>0,
\]
\[
 \nu(x,i)=\frac{w_xw_iG_{xi}}v,\quad
 \pi_x=\frac{w_xF_x}v,\quad
 \delta=-\frac{\kappa_4(M)}{2v^2},\quad
 s=\frac{\sum_xw_xF_x^3}{v^2}.
 \tag{PD1}
\]
For roots of positive π mass, F_x≥w_x>0. Zero-correlation pairs have zero ν mass. Every ordered physical mark is retained even when two marks coincide.

The original law μ_sv draws (j,k) with law ν and then independent original integer currents n_1 with sources {j}△{k} and n_2 with empty sources, at J. Let C be the complete component of the marked vertex j in supp(n_1+n_2). A distinct k belongs to C by source parity; for j=k the marked vertex remains present. This is F2/SCC's sourced-plus-vacuum law, not the two-sourced NS stopping law.

For a deterministic vertex set C, let G^C be the free correlation on H\C, extended by zero whenever either marked endpoint is deleted. In particular G^C_{xx}=0 for x∈C, rather than one. Define
\[
 F_x^C=\sum_iw_iG^C_{xi},\qquad
 v^C=\sum_{x,i}w_xw_iG^C_{xi},\qquad
 \ell(C)=1-v^C/v.
 \tag{PD2}
\]
GKS gives 0≤G^C_{xi}≤G_{xi} and 0≤ℓ(C)≤1. All comparisons retain J on the remaining edges. G^C is not a spin-conditioned covariance or the original covariance with only the observable truncated.

The credited identities are
\[
 \mu_{\rm sv}(x\in C)=F_x^2/v,\qquad
 E_{\mu_{\rm sv}}\ell(C)=\delta,\qquad s\le\delta.
 \tag{PD3}
\]
The first two are SCC4/SCC13, with complete marked components and repetitions; the last is ST3.4. The analysis below refines their relation to the existing positive-pin question.

## 2. The pointwise pin excess is an annealed nonnegative deletion response

Write Q(x,i,j,k)=−κ_4(σ_x,σ_i,σ_j,σ_k) and D_x=−κ_4(σ_x,M,M,M). ST3.2–3.3 give, for G_{jk}>0,
\[
 \frac{Q(x,i,j,k)}2
 =G_{xi}G_{jk}
 -G_{jk}E^{jk,0}\!\left[\mathbf1_{\{x,i\notin C\}}G^C_{xi}\right],
\]
\[
 G_{xj}G_{xk}=G_{jk}P^{jk,0}(x\in C).
 \tag{PD4}
\]
Subtract G_{xi} times the second identity from the first and smear (i,j,k), keeping x fixed. The result is
\[
 \boxed{D_x-2F_x^3
 =2vE_{\mu_{\rm sv}}\!\left[
       \mathbf1_{\{x\notin C\}}(F_x-F_x^C)\right].}
 \tag{PD5}
\]
This algebraic consequence is credited to the existing complement identity, rather than presented as a new proof of GHS. Its integrand is nonnegative and at most F_x. Consequently
\[
 Y_x:=\frac{D_x-2F_x^3}{vF_x}
 =2E_{\mu_{\rm sv}}\!\left[
 \mathbf1_{\{x\notin C\}}\left(1-\frac{F_x^C}{F_x}\right)\right]
 \in[0,2],\qquad
 E_\pi Y_x=2(\delta-s).
 \tag{PD6}
\]
Y_x is the existing PI positive-pin observable: spin flip gives D_x−2F_x³=−κ^+_{3,x}(M), and PD5 supplies its nonnegativity in this nonnegative-source setting. No positive part is moved inside a conditional expectation from PN.

There is no omission of repeated labels in PD4. If x=i, the deleted diagonal on {x∉C} is one and the equality reduces to the single-visit identity. If x or i equals j or k, the avoidance event is empty and the usual repeated-mark fourth formula applies. In the remaining repeated case j=k, C is the marked component of two vacuum currents. Cluster factorization at that marked vertex gives
E^{0,0}[1_{x,i∉C}G^C_{xi}]=G_{xi}P^{xi,0}(j∉C_x)=G_{xi}−G_{xj}G_{ij},
again the repeated-mark fourth formula. Further coincidences are covered by these cases. If a denominator vanishes, its source weight is zero; unnormalized identities or restriction to positive-coupling connected components give the same conclusion.

It would be wrong to identify x in PD5 with the original first endpoint j: j∈C always. For the root average, x must be an additional mark with marginal π, independent of the original μ_sv record. The event construction next gives precisely that law, while retaining (j,k,n_1,n_2) intact.

## 3. A normalized connection-loss augmentation preserving every original current

Let φ_H be ordinary free FK with cluster weight two and p_e=1−exp(−2J_e). For each C, let φ_C be ordinary free FK on H\C with the same surviving parameters. Embed its bonds in H by closing edges incident to C. There exists a coupling Π_C of (ω,η) with marginals (φ_H,φ_C) such that
\[
 \eta\subseteq\omega\big|_{H\setminus C}.
 \tag{PD7}
\]
For completeness, the FK conditional opening probability is p_e if the endpoints are already connected off e and p_e/[p_e+2(1−p_e)] otherwise. It increases in the other bonds and in retained edge parameters. Common-uniform monotone single-edge heat-bath updates, with deleted edges forced closed, give a stationary finite coupling with PD7. Zero-coupling edges remain closed. Ordinary Edwards–Sokal coloring gives φ_H(x↔i)=G_{xi} and φ_C(x↔i)=G^C_{xi} for surviving vertices.

Define the admissible deleted connection event
\[
 d_C(x,i;\eta)=\mathbf1_{\{x,i\notin C\}}
               \mathbf1_{\{x\leftrightarrow i\text{ in }\eta\}}.
\]
The vertex condition is necessary even for diagonal marks on a deleted vertex. The full event x↔i in ω is automatic for x=i, as usual.

Append the following kernel to the complete μ_sv sample, whose source component is C:
\[
 \mathcal K_C(x,i,d\omega,d\eta)
   =\frac{w_xw_i}{v}\,
      \mathbf1_{\{x\leftrightarrow i\text{ in }\omega\}}
        \Pi_C(d\omega,d\eta).
 \tag{PD8}
\]
For each C this is normalized, since its total mass is v^{-1}Σ_{x,i}w_xw_iG_{xi}=1. Its pair marginal is ν(x,i), independent of C and of the entire original current record. Equivalently: first draw the independent genuine pair (x,i)∼ν, then condition Π_C on the positive-probability full connection x↔i. Let μ̃ be μ_sv followed by this kernel. Thus
\[
 \operatorname{Law}_{\widetilde\mu}(j,k,n_1,n_2)=\mu_{\rm sv},\qquad
 \operatorname{Law}_{\widetilde\mu}((j,k,n_1,n_2),(x,i))
       =\mu_{\rm sv}\otimes\nu.
 \tag{PD9}
\]
There is no alteration of current multiplicities, couplings, source prior, or second vacuum current. The extra FK pair is sampled given C; it is not identified with the actual exterior of n_2. After conditioning on full connection, its η marginal need not be the unconditioned φ_C. The unconditioned Π_C marginals are used only in verifying PD8 and the expectations below.

Under μ̃ the full connection holds. Let
\[
 \mathcal E=\{x\notin C,\ d_C(x,i;\eta)=0\}.
\]
Since deleted connection implies full connection, PD7–8 yield
\[
 \boxed{
 P_{\widetilde\mu}(\mathcal E\mid x)
    =\frac{Y_x}{2},\qquad
 P_{\widetilde\mu}(\mathcal E)=\delta-s.}
 \tag{PD10}
\]
Indeed, conditional on C and the target pair, the probability of deleted failure is 1−G^C_{xi}/G_{xi}. Multiply by ν(i|x)=w_iG_{xi}/F_x and by 1_{x∉C}; the correlation denominator cancels exactly and gives PD6. The probability is the same for every choice of monotone coupling Π_C, although the finer geometric joint law can depend on that choice.

This is an exact nonnegative event representation of the pin excess in an augmentation with the required unchanged μ_sv marginal. It is not a statement that the event is measurable from the unaugmented integer record, from allocation q, or from an NS prefix.

## 4. The portion with a removed target is controlled by the old seed

For a deterministic C define
\[
 A(C)=\sum_{x\in C}\pi_x,\quad
 B(C)=\sum_{x,i\in C}\nu(x,i),\quad
 h(C)=\sum_{x\notin C,\ i\in C}\nu(x,i)=A(C)-B(C),
\]
\[
 L(C)=\frac1v\sum_{x,i\notin C}w_xw_i
                 \bigl(G_{xi}-G^C_{xi}\bigr).
 \tag{PD11}
\]
All four functions are nonnegative and at most one; B≤A and h≤A. L(C) is the variance response of the surviving source on the original versus the free deleted graph, normalized by the original v. It is not the source variance itself, a signed-matrix claim, or a covariance under a spin pin.

Splitting the ordered source sum according to removed endpoints gives the pointwise identity
\[
 \ell(C)=2A(C)-B(C)+L(C).
 \tag{PD12}
\]
Also E_μsv A(C)=s by the first identity in PD3. Combining with the credited E_μsvℓ(C)=δ gives
\[
 \boxed{\delta=s+E_{\mu_{\rm sv}}h(C)+E_{\mu_{\rm sv}}L(C),}
\qquad
 \boxed{\delta-2s\le E_{\mu_{\rm sv}}L(C)\le\delta-s.}
 \tag{PD13}
\]
The lower bound can of course be replaced by its positive part. These are finite nonnegative scalar comparisons, not a new Loewner assertion for G−G^C.

Precisely, split the event in PD10 into the disjoint events
\[
 \mathcal E_{\rm hit}=\{x\notin C,\ i\in C\},\qquad
 \mathcal E_{\rm out}=\{x,i\notin C,\ x\not\leftrightarrow i\text{ in }\eta\}.
 \tag{PD14}
\]
Then
\[
 P_{\widetilde\mu}(\mathcal E_{\rm hit})=E_{\mu_{\rm sv}}h(C)\le s,
 \qquad
 P_{\widetilde\mu}(\mathcal E_{\rm out})=E_{\mu_{\rm sv}}L(C),
\]
\[
 \delta=P_{\widetilde\mu}(x\in C)
       +P_{\widetilde\mu}(\mathcal E_{\rm hit})
       +P_{\widetilde\mu}(\mathcal E_{\rm out}),
 \qquad P_{\widetilde\mu}(x\in C)=s.
 \tag{PD15}
\]
In particular the tempting lower certificate “C avoids the root but hits its target” is real and costs no change of μ, yet its entire probability is at most the already known seed s. It cannot independently supply a positive scale limit on a branch where s→0.

For any family on which s_R→0, one has
\[
 0\le\delta_R-P_{\widetilde\mu_R}(\mathcal E_{\rm out})\le2s_R\to0.
 \tag{PD16}
\]
No hypothesis δ_R→0 is required for this comparison. It locates a possible positive amplitude in the surviving-target loss; it does not lower-bound that loss. The elementary bound s≤F_*²/v may be used when F_*:=sup_{w_x>0}F_x and an independently established scale estimate makes that quantity small. Such a scale estimate is not silently added here.

## 5. A coupling-independent sufficient separator event

The exact event E_out need not mean that C separates x and i inside ω itself: η can have lost bonds outside C. A stronger event with a direct one-graph meaning is
\[
 \mathcal S=\{x,i\notin C,\ x\leftrightarrow i\text{ in }\omega,
              \ x\not\leftrightarrow i\text{ in }\omega|_{H\setminus C}\}.
 \tag{PD17}
\]
By PD7, S⊂E_out. The (original-current record,x,i,ω) marginal of PD8 is
\[
 \mu_{\rm sv}(d\xi)\,\frac{w_xw_i}{v}
       \mathbf1_{\{x\leftrightarrow i\text{ in }\omega\}}\phi_H(d\omega).
 \tag{PD18}
\]
It does not depend on Π_C. Hence
\[
 P(\mathcal S)\le E_{\mu_{\rm sv}}L(C)\le\delta-s.
 \tag{PD19}
\]
There is an original-current implementation of exactly PD18. Keep μ_sv. Draw the independent target pair with its true prior ν; append one independent sourced current m^{xi} at the unchanged J, followed by the credited F4 coins with probabilities 1−e^{−J_e}. Its augmented support ω has φ_H conditioned on x↔i. Thus this three-current-plus-coins experiment has PD18 and the sufficient separator event. No extra vacuum current is introduced. The third sourced current and all four marks are explicitly additional data, not hidden as part of the original two-current record.

An intersection of C with a target connection or with an independently augmented cluster is weaker than S. It need not block every full-FK connection outside C. No reverse comparison of such intersections is inferred; ST §4 and SCC's physical-versus-augmented warning retain their full force. No positive probability of S at a growing critical source scale has been proved.

## 6. An alternative using the actual exterior vacuum, with its explicit cost

The preceding normalized target-pair kernel must not be retroactively implemented using the actual exterior n_2 without accounting for a changed law. There is a different honest implementation with a visible normalization cost.

Conditional on the complete component C and both original integer records inside it, all boundary counts vanish and the two exterior currents are independent vacuum currents on H\C. This follows by factorizing their original factorial weights and partition functions; all sources are inside C. Augment the actual exterior n_2 by independent F4 coins at J to obtain η∼φ_C under that conditional law. Then use a conditional kernel Π_C(dω|η) from any coupling in PD7. This keeps every original current unchanged and gives the unconditioned pair marginal Π_C conditional on the complete interior record.

Now choose the auxiliary targets independently with ρ_x=w_x/W, rather than pretending their law is ν. Let P^vac be this enlarged probability. The events E^vac and E^vac_out additionally require x↔i in ω, with the same respective avoidance/deleted-failure conditions as PD10 and PD14. Then
\[
 P^{\rm vac}(\mathcal E^{\rm vac})
       =\frac{v}{W^2}(\delta-s),\qquad
 P^{\rm vac}(\mathcal E^{\rm vac}_{\rm out})
       =\frac{v}{W^2}E_{\mu_{\rm sv}}L(C).
 \tag{PD20}
\]
This follows by summing w_xw_i/W² times G_{xi}−G^C_{xi}. The required factor W²/v may diverge with scale. Conditioning this experiment on the full connection would generally reweight the original exterior current record; it is not PD8 with its unchanged μ_sv marginal. PD20 records the available actual-vacuum implementation and its cost, without claiming a constant-cost replacement.

## 7. The prescribed critical free law and complete finite certificates

Set J_e=β_c on every nearest-neighbor edge of Z³ and first fix finite source support. The exact current law and complete source-component convergence are the credited F15–19 statements, now expressly adopted in this note. In particular C is finite almost surely, and its joint complete record with the fixed original marks and internal integer counts converges in total variation. This is a broader completion input than PN's earlier adopted local-current interface; PN's historical ledger is not rewritten.

For each fixed finite C, G^C means the free spin limit on Z³\C, with unchanged surviving β_c. The limit exists by zero-field GKS. Its ordinary free FK law is the increasing free-box limit, as for the undeleted ordinary FK law. Increasing coupling across free boxes gives convergence of true connection probabilities: an eventual connection has a finite witnessing path. Thus both ordinary FK connection marginals equal the respective free G and G^C. Finite ordered FK couplings have subsequential limits on the compact countable bond-pair space, preserving η⊂ω|Z³\C and both specified marginals. Choose one such Π_C for each of the countably many finite C. This supplies a measurable kernel; no infinite-volume partition function is used.

Passing PD4–6 and PD11–15 from finite boxes requires more than bare local-current convergence. Use F19 to truncate to a finite collection of complete C records carrying all but ε of the mass. On that finite collection, every fixed G^C_{xi} converges by the free deleted-graph limit; the fixed finite source sum is finite. All relevant normalized integrands lie in bounded intervals, and v has a fixed positive lower bound. The discarded mass is uniformly harmless. Then let ε decrease. This gives the identities on the actual original infinite μ_sv, not only along an unspecified diagonal finite-volume approximation. The rootwise identity similarly uses 0≤1_{x∉C}(F_x−F_x^C)≤F_x and fixed F_x>0.

PD8–10 can now be defined directly by the infinite ordinary FK couplings just constructed, and the same normalized calculation proves them. Their exact event probabilities do not depend on the choice of Π_C. No convergence of an arbitrarily chosen entire sequence of couplings is asserted or needed. The full-graph single-current construction used for the separator is the existing PN20–21 passage of F4; its proof and complete PN review were read, with own PN authorship retained.

For finite certificates we use only an already established critical input: m^+(β_c)=0, as explicitly adopted from ADS in rooted §1. Ordinary free FK has no infinite root component. Indeed, its probability that a fixed root connects outside a growing box is bounded by the corresponding wired-box connection to the wired boundary, which Edwards–Sokal identifies with the plus-boundary magnetization. First condition exterior bonds in a larger finite free box; the induced boundary wiring is dominated by full wiring. Pass that finite exit-event bound through the outer free limit, so no infinite-volume DLR assertion or assumed nonpercolation is needed to obtain the bound. The magnetization tends to zero by the credited input. A countable union handles all roots. Since φ_C is dominated by φ_H, its components are finite too. This is an elementary ordinary-FK consequence of that existing critical input, not a new critical-continuity theorem or a claim about allocation-domain finiteness.

Under μ̃, conditioning a positive-probability fixed-pair full connection preserves these almost-sure finite-component statements; the countable pair mixture does as well. Therefore the following all have finite records almost surely: C with its original internal currents and closed boundary, the full FK root component of x, and the deleted FK root component of x (for x∉C), together with the four marks.

Let T_m assert that these needed records and all marks lie in the radius-m lattice box, using their complete closed boundaries; use the evident trivial convention when x∈C. Then
\[
 \mathbf1_{\mathcal E_{\rm out}\cap T_m}
       \uparrow\mathbf1_{\mathcal E_{\rm out}},\qquad
 P_{\widetilde\mu}(\mathcal E_{\rm out})
       =\lim_{m\to\infty}P_{\widetilde\mu}(\mathcal E_{\rm out}\cap T_m).
 \tag{PD21}
\]
Each event on the left is determined by the marks and finitely many original-current/FK coordinates: a complete component is certified by internal paths and a closed finite edge boundary. The same holds for E and S; a full FK root component also determines its restriction after deleting C. These are finite certificates in the augmented filtration, not in the old NS query filtration. No radius-tail rate uniform in the source scale, predictable NS occupation estimate, or finite-time NS lower bound is implied.

The exterior-current factorization used in PD20 also passes: for a specified finite complete C/interior record, test finitely many exterior current coordinates and pass the finite-box factorization. F19 handles the conditioning record; local vacuum-current generating functions on each fixed deleted graph give its free limiting law. Cylinder tests determine the conditional product law, and a countable union handles all positive-probability complete records. F4 then passes on the deleted graph by the same ordinary-FK free-box argument. This justifies PD20 on the actual infinite law as well.

## 8. Every fixed full Gaussian source, before varying its radius

Fix nonzero w≥0 in ℓ¹(Z³). Define v,F,ν,π from the actual critical free state and μ_sv as its countable original-pair current mixture. F21–22 show its complete C is finite almost surely and, for w^A=w1_A with finite A containing a fixed nonzero part,
\[
 \|\mu_{w^A}-\mu_w\|_{\rm TV}=1-v_A/v,
 \qquad 0\le v-v_A\le W^2-W_A^2,\quad v_A\ge v_0>0.
 \tag{PD22}
\]
For each background choose the couplings Π_C independently of w. The kernels given the two original marks and the target pair in PD8 are then independent of w. Its full marked augmentation at w^A is exactly the augmentation at w conditioned on all four marks lying in A. Thus on the fixed infinite background
\[
 \boxed{\|\widetilde\mu_{w^A}-\widetilde\mu_w\|_{\rm TV}
       =1-(v_A/v)^2
       \le 2(W^2-W_A^2)/v_0.}
 \tag{PD23}
\]
This is total variation on the same full marked augmented space when changing only source weights. It is not whole-configuration total variation as outer boxes grow. The same identity applies to the separator implementation, whose conditional third-current and coin kernel is also independent of w.

All quadratic source sums defining A(C), B(C), L(C), and v^C converge uniformly in C as A increases: each omitted numerator is bounded by W²−W_A², and the denominators stay above v_0. The star numerator is a nonnegative four-source sum bounded by W⁴, with omitted terms at most W⁴−W_A⁴. Consequently s_A→s. Combining these bounds with PD22–23 passes the global identities, decompositions and event probabilities. The alternative PD20 is defined directly using ρ=w/W and the same conditional exterior factorization; its nonnegative sums follow by Tonelli. It is not assigned the ν-based conditioning probability in PD23.

For a fixed root with w_x>0 take A containing x. Then F_{A,x}→F_x≥w_x, and both F_x−F_{A,x} and F_x^C−F_{A,x}^C are uniformly bounded by W−W_A. This passes the rootwise PD5–6. The actual M is a uniformly convergent spin series, so its pin-conditioned moments give the same limit directly. No inverse-root moment bound uniform in x is used.

For the original outer boxes with w1_Λ, first fix A, take the outer free limit at this fixed support, and then restore w by the uniform mark-tail estimate. Every fixed real Gaussian radius R gives such a fixed positive ℓ¹ profile, so all identities apply to that complete profile. Only after this construction may R vary. There is no SQ, δ_R→0, exponent, or scale-uniform finite-component-tail premise in the identities. The optional approximation PD16 retains its separate explicit condition s_R→0.

## 9. Remaining problem and actual reading

The pin question has therefore become an original-law nonnegative quantity rather than PN's signed conditional FK cancellation: it is exactly a root-avoiding connection-loss event under the explicit kernel PD8. Its surviving-target component has expectation E_μsvL(C), differing from δ by a number in [s,2s]. A quantitative lower bound on this original-law mean, or on the sufficient separator event, is still required. The change to a nonnegative representation alone does not prove such a bound.

Endpoint hits can account for at most the old star scale. The auxiliary FK loss can include changes outside C, so it must not be reduced to ordinary intersection. The current law is sourced-plus-vacuum; no identity with the NS two-sourced stopped histories, their remaining graph, or source set is supplied. The original non-Gaussian conformal scaling-limit problem remains open.

For this continuation the author freshly read ST1–328, its complete140-LF review, SCC1–226, PI1–119, F1–350, its complete211-LF review, and rooted1–188. F's review was reread in bounded LF1–110 and111–211 segments after a combined display was truncated; the missing segment was not counted as read until recovered. These are existing repository inputs, not new independent ancestor reviews. F18–19 and the summable-source completion are newly explicit adoption for this note; their earlier proof priority belongs to the predecessors recorded in F and its review.

PN's complete235-LF original author text was reread, including its opening recovered separately after an earlier combined display truncation; its existing complete154-LF nonauthor review was freshly read as well. PN20–21 is adopted for the separator's full-graph current augmentation, while the conditional signed-cancellation discussion is comparison context. This gives no self-review of own PN or new independent vote on the review. GHS's own frozen scope is retained author context, not a new review or fresh primary read. No external primary was newly retrieved, no FE/ID or colored-nonpercolation ancestor proof was newly read, and old authors'/reviewers' primary reading is not claimed here. Exact source identities and the fixed historical cached-tree checks are in the accompanying ledger; no assertion of latest main is made.

The local duplicate search encountered one absent peer336 repository directory and one guessed SP filename; these were read-only navigation failures, not failed mathematics. Source comparison located and credited SCC's existing total deletion identity before finalizing the scope. No mathematical program, enumeration, simulation or old checker was executed. Only file identity and source bookkeeping use Python. No previous freeze, source ledger, repository path, other unit, branch or remote ref was modified.
