# Terminal full-pool contact and nonlinear prediction in the original completed law

NPF-v1, 2026-10-09 UTC. Ising 3.3.3. Author: `new_unit_intake`. Author-frozen candidate only after the accompanying freeze is produced; complete nonauthor review required. The original non-Gaussian conformal-limit problem remains **OPEN**.

This is a direct coverage corollary of peer 3.3.1 SP's genuine padding and exact deficit budget, together with the earlier HP prediction bound, followed by a new application to the completed measures used by CD/SNC/LH. It does not introduce a new current switching theorem. The useful enlargement is from SP's nonnegative linear cone to the entire possible exposed pool and its full nonlinear prediction on the actual terminal graph. An exact target-normalizer calculation also pays terminal-current contact with the original target marks. It therefore identifies a specific failure of replacing a positive LH auxiliary hit by a newly sampled terminal hit. It does **not** bound the original late chi by zero or identify a selected physical spin with a fresh terminal spin.

## 1. Original law, full target and genuine padding

Use the finite-graph convention and original single-stop law of SP1–4 without changing its query rule. The finite loopless connected graph has zero field, free boundary and common finite positive coupling J. Write t=tanh J, p=t² in (0,1), 0≠w≥0, M_w=Σ_z w_z σ_z, V=E_G M_w² and delta=−kappa_4(M_w)/(2V²). The ordered initial pair has probability pi(a,b)=w_a w_b G_G(a,b)/V; it drives a sourced current and an independent vacuum, with the actual two-color NS rule stopped at ordinary completion. The stopped parity record beta has its physical exposed core A_beta, queried edges F_beta and actual terminal graph H_beta=G minus F_beta. All vertices and the full original w are retained. Physical repetitions remain marked vertices.

Define the full possible pool, including isolated vertices,
\[
 E_\beta=A_\beta\cup V(F_\beta),\qquad
 \ell_\beta=1-V_{H_\beta}(w)/V.
 \tag{NPF1}
\]
This E is not the active-only pool D of SP12. Every queried edge meets A_beta. A queried edge from A_beta to its exterior is double-even; otherwise its exterior endpoint already belongs to A_beta. Conditional on beta, the genuine independent union-padding bits on all such edges are Bernoulli(p). Their positive queried support has marked vertex set T_(beta,xi), exactly as in SP. In particular T contains A and is contained in E. This assertion concerns the real integer-current padding, not an independently recolored support model.

For any possible labelled component C of an independent sourced-pair-plus-vacuum test on H_beta, put
\[
 b_\beta(C)=\#\{e\in F_\beta:e\text{ joins }A_\beta\text{ to }C\setminus A_\beta\},\qquad
 a_\beta(C)=\mathbf1_{C\cap A_\beta\ne\varnothing}
  +\mathbf1_{C\cap A_\beta=\varnothing}[1-(1-p)^{b_\beta(C)}].
 \tag{NPF2}
\]
If C meets A it certainly meets T. Otherwise its only possible meeting with T comes from one of precisely these b queried edges being positively padded. Those edges are distinct and their padding bits are independent, also independent of the test current. Therefore
\[
 E_\xi\mathbf1_{C\cap T_{\beta,\xi}\ne\varnothing}
   =a_\beta(C),\qquad
 p\mathbf1_{C\cap E_\beta\ne\varnothing}
   \le a_\beta(C)\le\mathbf1_{C\cap E_\beta\ne\varnothing}.
 \tag{NPF3}
\]
The lower inequality only uses b≥1 when C meets E but avoids A; edges entirely within A are irrelevant. No stochastic ordering of two current supports, current FKG, or independence between beta and its original currents is asserted. The test law is a separate way of evaluating the deterministic HP hitting form after beta has been fixed.

## 2. Exact coverage budget and the whole observed pool

Use HP/SP's unnormalized hitting form on H,
\[
 \mathscr H_{H,w}(B)=\sum_{x,y}w_xw_yG_H(x,y)
       P_H^{xy,0}\{C_x\cap B\ne\varnothing\}.
 \tag{NPF4}
\]
A term with G_H(x,y)=0 is zero, without defining a conditional current law there. The physical root x is retained for x=y. SP9, followed by the exact first equality of NPF3, gives the positive identity
\[
 \delta=E_\mu\ell_\beta+
 E_\mu\frac1V\sum_{x,y}w_xw_yG_{H_\beta}(x,y)
       E_{H_\beta}^{xy,0}a_\beta(C_x).
 \tag{NPF5}
\]
Consequently, with h_beta=mathscr H_(H_beta,w)(E_beta)/V,
\[
 E_\mu\ell_\beta+pE_\mu h_\beta\le\delta,\qquad
 E_\mu(\ell_\beta+h_\beta)\le\delta/p,\qquad
 0\le\ell_\beta+h_\beta\le1.
 \tag{NPF6}
\]
The second inequality keeps the first loss: p ell≤ell. The pointwise upper bound follows from 0≤mathscr H_(H,w)(E)≤V_H(w). This is a direct corollary of already paid SP9, not a newly claimed exact equality for the full unpadded pool.

Let a free zero-field spin sigma on the actual H_beta be sampled **after** the record is fixed. Define its normalized full prediction
\[
 q_\beta^{\rm full}=
 \frac1V E_{H_\beta}\left[E_{H_\beta}(M_w\mid\sigma_{E_\beta})^2\right].
 \tag{NPF7}
\]
HP14, including target/observer overlap, gives q_beta^full≤h_beta. Thus
\[
 E_\mu\ell_\beta+pE_\mu q_\beta^{\rm full}\le\delta.
 \tag{NPF8}
\]
This is not the unsupported comparison E_xi P(T)≥p P(E); the proof passes through the larger hitting form and retains HP's nonnegative slack. It is consistent with SP's explicit refusal to assert general nonlinear thinning. Isolated vertices of E are observed fair spins on H and their contributions w_z²/V are included rather than discarded. The empty repeated-pair trace has E={a}, so the formulas include that case without an artificial nonempty query.

More generally let a fixed measurable rule, after beta is known, specify a real spin observable f_beta with the coordinatewise envelope
\[
 |f_\beta(\tau)-f_\beta(\sigma)|
 \le V^{-1/2}\sum_z w_z(\tau_z-\sigma_z)\quad(\sigma\le\tau).
 \tag{NPF9}
\]
HP15a gives Var_(H_beta)(E_(H_beta)[f_beta|sigma_E])≤h_beta. This includes any 1-Lipschitz function of M_w/√V, centered for its actual H_beta law, and scaled dominated finite collections of linear tests. The elementary proof uses that both conditional means of M_w/√V ± f_beta are increasing in the observed boundary signs; association of the actual boundary marginal then bounds the conditional-mean variance. A function need not be increasing or odd. This is a variance estimate, not an assertion about every unbounded observable, total mutual information, or a supremum inside the expectation over all Lipschitz functions.

## 3. Original target marks and terminal current resampling

Retain CD's original experiment P(d beta,dx dy)=mu(d beta) pi(dx dy), where pi uses the **initial** kernel G_G and original V. It is not replaced by the pair prior of H_beta. For positive original mark weight set
\[
 r_\beta(x,y)=G_{H_\beta}(x,y)/G_G(x,y)\in[0,1],\qquad
 z_\beta(x,y)=1-r_\beta(x,y)+r_\beta(x,y)u_\beta(x,y),
 \tag{NPF10}
\]
where u_beta=P_(H_beta)^(xy,0){C_x meets E_beta} on r>0. If r=0, put u_beta=1 and z_beta=1 as a cemetery failure flag; no zero-normalizer current is sampled. Initial connectedness and finite positive couplings give G_G(x,y)>0 on the original finite support. GKS after edge deletion gives r≤1, including the diagonal r(x,x)=1. Then, pointwise in beta,
\[
 0\le u_\beta\le z_\beta\le1,\qquad
 E_\pi z_\beta=\ell_\beta+h_\beta.
 \tag{NPF11}
\]
Indeed the first target sum is Σpi(1−r)=ell; cancellation of the initial pair correlation in Σpi r u leaves precisely NPF4/V. Thus
\[
 E_Pu_\beta\le E_Pz_\beta\le\delta/p.
 \tag{NPF12}
\]
The probabilistic test associated with u samples a genuine complete pair-plus-vacuum on the actual terminal graph conditional on the original x,y when feasible, and otherwise reports the cemetery flag. The auxiliary z test first kills with probability 1−r and otherwise uses this same terminal current. NPF11 does not reweight the original marks or assert that the auxiliary kill is an original physical query. The upper bound for u is about the former, unretuned target-mark experiment.

Now let F be any actual completed positive measure, possibly carrying an auxiliary mismatch index and other data, whose projection on the entire original (beta,x,y) record has density j with 0≤j≤B. Sample the terminal current test only after this selection, with the kernel just specified. Equivalently u,z are deterministic scores of the original completed record. From NPF11–12 and NPF7–9,
\[
 \int u_\beta\,d\mathfrak F\le\int z_\beta\,d\mathfrak F
       \le\min\{\mathfrak F(1),B\delta/p\},\qquad
 \int(\ell_\beta+q_\beta^{\rm full})\,d\mathfrak F
       \le\min\{\mathfrak F(1),B\delta/p\}.
 \tag{NPF13}
\]
The last bound also holds with q^full replaced by the centered conditional-mean variance of any rule in NPF9. Although j may depend on both physical target marks and a future-selected event, j≤B permits domination by the original P before integrating its independent target prior. No proper-Q change of measure is performed after T. A restriction selected using the newly sampled spin or terminal test is not covered by silently treating its conditional law as still free; such a selection would require its own density bound on the enlarged space.

CD9 permits B=Lambda, and a bounded SNC initial sector xi≤K permits B=K (or min(K,Lambda) when both apply). LH's hit-restricted minimum lift has such a projected density: its normalized appended kernel has total one, restriction to its hit event only decreases mass, and its original completed density is a sum of actual nonnegative decrements multiplied by factors at most one. This step keeps the original future ordinary completion and every retained overshoot. It does not replace the decrements by their predictable compensator.

## 4. A paid limitation of a literal terminal replacement

Let m=X_R^min(gamma)>0 be the actual LH hit mass in a bounded sector, and normalize that measure only for this statement. The original auxiliary source-hit flag is identically one under it. If one discards that auxiliary current and samples the terminal original-target pair-plus-vacuum test above, NPF13 gives
\[
 P_{\mathfrak F/m}^{\rm terminal}\{\text{contact or infeasibility}\}
       \le\min\{1,K\delta_R/(pm)\}.
 \tag{NPF14}
\]
Accordingly the total-variation distance between the two **binary flag laws** is at least (1−K delta_R/(p m))_+. This is just the exact distance between a point mass at one and a Bernoulli law with the displayed success upper bound; no common current coupling is claimed or needed. It rigorously blocks a hit-preserving literal resampling at the terminal graph in the regime m≥m_*>0, delta_R→0 and fixed K. It does not show that two originally claimed physical experiments have nonvanishing error.

On exactly SNC's specified selected-scale/collapse intersection, its paid lower m≥b_*/2 for sufficiently large scales makes the right side in NPF14 at most 2K delta_R/(p b_*). Nothing here establishes that intersection for an arbitrary scale family. On any original all-real, H or SQ family where the same fixed-J original-law assumptions and stated collapse actually hold, NPF12–13 hold on those same scales; no new subsequence or independent defect normalization is chosen.

The remaining native conversion is therefore not supplied by a positive LH flag. LH's earlier graph D, switched source E triangle xy, factor g_(D minus U)(S minus U)^2, actual second source factor s2, original target weights and completed score all remain in LH16–18. NPF does not cancel or bound them by a terminal kernel. A different transport might couple their effects to a legal nonnegative native probe, but it would have to pay that source/graph/history change. Likewise the zero-field spin in NPF7 is precisely the spin law defining SP's actual-H prediction criterion; it is not automatically the original physical spin conditional on selected currents, double-spin overlap or positive input likelihoods. The latter conditional-law payment remains OPEN. A fresh-field posterior upper bound cannot be promoted to it.

## 5. Critical limit and source attribution

First keep a finite source support and physical tuple fixed and exhaust by genuine free outer boxes, using SP's adopted complete marked-record localization and finite-edge-deletion passage. A fixed realized beta has finite F,A,E; the queried padding and finite b in NPF2 stabilize. The complete sourced test components on the finite-edge-deleted graph use the same inherited fixed-source passage invoked by SP for its hitting form. NPF3 and NPF5 are finite algebra before this limit. Alternatively, the full spin-prediction inequalities use finite observed-set spin convergence and the HP lower-limit bound before adopting an infinite-current interpretation. Local convergence alone is never used to assert convergence of an unbounded hitting event.

For a fixed real Gaussian scale R, next remove the source cutoff with the original w_R and original V_R. The original pair priors have total-variation error 1−V_cut/V and the independently marked product has the corresponding product error. The bounded scores u,z and (ell+q^full) permit this passage, with the fixed physical mark/current kernels kept unchanged. Infinite-sum hitting forms can first be handled unnormalized with nonnegative source terms and then normalized by V; spin-prediction target tails are uniform over the observed set by L² contraction and the fixed-scale summability of w_R. Arbitrary fixed record rules are interpreted on the limiting countable record space; no continuity of an arbitrarily changing finite-volume rule is presumed. The Gaussian target is complete before taking R large. Empty and repeated physical marks and isolated vertices survive every limit.

The actual completed CD/LH measures use the inherited finite-prefix then full original completion construction, and density domination is against that unchanged law. Their original masks, proper T, predictable gamma, SSW horizon and initial-sector restrictions remain exactly those of the sources. Nonnegative truncation of the loss sum followed by bounded projection permits NPF13; no unbounded optional-stopping assertion or expected-lifetime estimate is added. The result therefore supplies no new uniform current localization rate or scaling-limit uniqueness statement.

Credit: SP supplies the original mu, genuine padding, exposed-edge geometry and exact SP9 deficit budget. HP supplies P≤H and the nonlinear envelope estimate; CD supplies completed-density domination; SNC and LH supply the selected-sector and minimum-lift contracts. NPF2–6 are the explicit whole-pool coverage application, NPF10–14 the original-target terminal-test application. The bounded source search found no statement of these applications in the eight directly read source bodies plus HP; this is not a repository-wide priority claim. The author is LH's original author and SNC's reviewer, and has other archived ancestor roles; none is a new vote here. All proofs here are analytic, with zero mathematical programs. SRP was not read or used. The complete nonlinear terminal bound and the binary resampling obstruction leave the physical conditional-spin interface, positive original native amplitude and original non-Gaussian conformal limit unresolved.
