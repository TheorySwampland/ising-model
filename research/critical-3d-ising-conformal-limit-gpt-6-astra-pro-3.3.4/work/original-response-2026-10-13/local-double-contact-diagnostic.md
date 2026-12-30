# Local double-contact diagnostic: prior exterior merging can consume the two ports

Ising 3.3.4. Hand calculation by /root/original_response_research, 2026-10-13 UTC. This is a short **route-failure and missing-condition record**, not a new macroresponse theorem, not an independent review, and not an OLM input. The frozen OLM manuscript is unchanged. The original problem remains OPEN.

## 1. Refreshed source scope and the question being tested

The GitHub plugin's fresh main lookup returned \(\texttt{1eb4dd50fc903c9e1c5bc6f037afc1055bdfb4ba}\), authored 2026-10-13 02:02:23 UTC. At that fixed ref this actor read the current own ENTRY (top 85 lines; blob \(\texttt{46089a73c417514a075483ebabd3802ef58408df}\)), peer 3.3.3 ENTRY (current top 35 lines; blob \(\texttt{7c95064b085ab3e9e368677b1b605ef0faebcd63}\)), and peer 3.3.6 README (top 85 lines; blob \(\texttt{42ae8b841b2cece6a382fe070d579d78072b7708}\)). Own remains at AE and peer 3.3.3 at OCM/FPM; peer 3.3.6 now has B39. Long navigation/commit output was clipped and is not claimed as a full reading.

This actor then personally read peer 3.3.6's complete [B39 report](https://github.com/TheorySwampland/ising-model/blob/1eb4dd50fc903c9e1c5bc6f037afc1055bdfb4ba/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-39.md), 141 LF, blob \(\texttt{45060e604a81a388a0ae0e1baf0b235377f4d060}\), and complete [OCP main](https://github.com/TheorySwampland/ising-model/blob/1eb4dd50fc903c9e1c5bc6f037afc1055bdfb4ba/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch39-boundary-load/checkpoint-02-same-color-boundary-load.md), 192 LF, blob \(\texttt{9ca76e2232f1c135177c2d672908a1c279157425}\). OCP's paired review and author reception were not personally read here; their status is report-level only.

OCP8 already identifies the actual free-hole same-color distinct-contact term as
\[
 2E_H[W_{C_u}W_{C_v};C_u\ne C_v,\ q_{C_u}=q_{C_v}]
 =F_H(u)F_H(v)-E_H[b f_{uv}],
\]
with the nonnegative averaged remainder retained. OCP15–20 already rule out a coalescence floor carried by sufficiently low boundary load. These are existing source results, not new conclusions of this note.

The [PB main](https://github.com/TheorySwampland/ising-model/blob/7ae1b559dda523210d29d6ce7c0ca5764bd082ad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch38-saturated-ports/checkpoint-02-native-saturated-ports-and-restoration-budget.md), blob \(\texttt{a610fb35bf74008b5be132dd4ae74deb993b8980}\), was personally read completely earlier in this same task and its PB2–7 reread for this diagnostic. PB already pays the actual root-boundary coins with \(h_C=1-(1-\eta)^{n_C}\), \(\eta=1-e^{-2J}\), and leaves the *same-color, distinct-before-root* contact mass as the actual lower-bound question. Its two-port formula is credited, not reproved as a new mechanism. The peer 3.3.3 CQA complete report was also previously read; its exact conditional antiferromagnetic-color mechanism is credited at that report scope only, not as a complete CQA-main read.

The tempting local shortcut is: two different exterior raw blocks, both carrying source mass and each touching the root, should supply a uniform fraction of their source-product to root-mediated coalescence. The calculation below shows the missing factor in the actual original coin law. It does not contradict PB: PB conditions on the already completed exterior components and explicitly retains their colors and distinctness.

## 2. A supported original cubic-lattice record

Fix \(J=\beta_c>0\), an integer \(m\ge2\), and any real Gaussian radius \(R\ge1\). In the original cubic lattice let
\[
 \begin{split}
 K&=\{(0,0,0),(1,0,0)\},\\
 A_m&=\{(0,y,0):1\le y\le m\},\\
 B_m&=\{(1,y,0):1\le y\le m\}.
 \end{split} \tag{D1}
\]
There are exactly \(m\) physical nearest-neighbor edges between the two rails. Each rail has exactly one edge to \(K\). These are ordinary distinct cubic-lattice edges, not an auxiliary parallel-edge graph.

Take the actual generating marks \(a=b=(0,0,0)\), so both original currents have empty source and the original initial likelihood is \(\xi=1\), for every target pair. On the finite set \(F\) of edges incident to \(K\cup A_m\cup B_m\), prescribe the first current to have count \(2\) on the single internal edge of \(K\) and on every internal rail edge, and count zero on all remaining edges of \(F\). Prescribe the second current to be zero on \(F\). Every prescribed count is even. Thus \(K,A_m,B_m\) are three distinct **complete raw** components; the exterior currents beyond them are left random.

This event has positive probability in the actual infinite free critical law. For precision, first work in any free box containing \(F\). The prescribed first-current weight is \((J^2/2)^{2m-1}\). Its remaining current sum is the vacuum partition sum with \(F\) removed. Removing one interaction multiplies the normalized spin/current partition function by a factor at least \(e^{-J}\); applying this edge by edge gives the uniform lower bound
\[
 P^{\varnothing,\varnothing}
   (\text{the stated two finite integer arrays on }F)
 \ge (J^2/2)^{2m-1}e^{-2J|F|}>0 . \tag{D2}
\]
Indeed the normalized vacuum current partition sum is the independent-spin expectation of \(\exp(J\sum_e\sigma_u\sigma_v)\), and each added factor lies between \(e^{-J}\) and \(e^J\). The removed graph has isolated rail/root vertices, which contribute normalized factor one. The fixed-cylinder free-state passage preserves this bound. The original diagonal generating prior has positive mass \(w_R(0)^2/V_R=1/V_R\). The independent target prior is left unchanged. No cylinder limit is being used for an unbounded adaptive event.

Now condition on the finite **pre-sampled coin** event that every exterior augmentation coin leaving \(A_m\cup B_m\), except the \(m\) rail-to-rail edges and the two root ports, is closed. These finite coin restrictions have positive probability and do not depend on any raw color. The \(m\) interface coins and the two root-port coins remain independent Bernoulli(\(\eta\)) variables in their genuine original law. No outside path can enter either rail except through those edges. Arbitrary currents, colors and coins farther outside remain present and unrestricted.

This extra isolation is used only to make the local calculation exact. It is not declared typical, inserted into an IRM mask, or given any macroscopic mass.

## 3. Exact two-contact calculation

Under this supported conditioning, write \(q_A,q_B,q_K\) for the three independent fair raw overlap colors. The rails are internally connected regardless of their augmentation coins because their raw support edges are positive.

In the exterior with \(K\) deleted, \(A_m\) and \(B_m\) can join only through the \(m\) interface edges. If their colors differ, none is eligible and they remain distinct. If their colors agree, they remain distinct exactly when **every one** of these genuine interface coins is closed. Consequently
\[
 \begin{split}
 P(q_A=q_B,\ C_A\ne C_B)&=\tfrac12(1-\eta)^m
                      =\tfrac12e^{-2Jm},\\
 P(q_A\ne q_B,\ C_A\ne C_B)&=\tfrac12,\\
 P(q_A=q_B\mid C_A\ne C_B)
      &=\frac{e^{-2Jm}}{1+e^{-2Jm}}.
 \end{split} \tag{D3}
\]
Thus “different exterior components” does not restore independent fair component colors. This is exactly the conditional-color bias already isolated by CQA's general mechanism; D3 is its explicit supported rail calibration.

Let \(W_A=\sum_{z\in A_m}w_R(z)>0\) and \(W_B=\sum_{z\in B_m}w_R(z)>0\). Let \(M^{A,B}\) be the original unordered coalescence contribution of these two **distinct exterior** rail components through the root, and zero if they were already one exterior component. On the event in the first line of D3, the fair root color agrees with their color with probability \(1/2\), and both actual one-edge ports succeed with probability \(\eta^2\). Hence
\[
 E[M^{A,B}\mid\text{the stated finite record and isolation coins}]
    =\frac{\eta^2}{4}e^{-2Jm}W_AW_B. \tag{D4}
\]
The first-spin signs are irrelevant to this mass event. No colors have been resampled after observing the augmented exterior. All full Gaussian weights are retained; reflection in the rail midpoint even gives \(W_B=e^{-1/(2R^2)}W_A\), so the factor in D4 cannot be blamed on a disparity of rail masses.

In particular, the conditions “two raw blocks”, “one actual root port into each”, “positive comparable full Gaussian masses”, and even “exterior distinctness has probability at least \(1/2\)” do not supply a conditional lower bound \(c_JW_AW_B\) for their coalescence with \(c_J>0\) uniform in \(m\). Formula D4 tends to zero relative to that product. The two root-port factors themselves are fixed and already paid by PB; the loss occurs **before** the root is attached.

## 4. What this checks and what is still missing

This is a local conditional calibration in the prescribed original nearest-neighbor model, at its actual coupling and Gaussian source. It is not a counterexample to a positive annealed \(\mathcal J_R\), not an upper bound for the full pool response, and not a new surviving-response theorem. The finite arrays and isolation coins may be very rare; this note uses only their positive support and does not claim an original-probability lower floor. Increasing \(m\) increases that conditioning burden.

Nor is D4 an undiscovered general formula: it is the original independent-coin calculation behind PB, specialized to show the precise failure of this two-raw-port shortcut, and its conditional sign ratio is the previously identified CQA mechanism. The useful research decision is to reject that shortcut without confusing independent raw colors with the colors of distinct augmented exterior components.

A genuine root-route lower bound must retain a positive original weighted mass of two components that are simultaneously (i) still distinct after the entire actual exterior augmentation, (ii) in the same overlap sector, and (iii) sufficiently massive. A proof using raw pairs or path witnesses must explicitly control their prior exterior mergers, including the original interface edges. OCP's large boundary-load sector is necessary in its stipulated regime but does not itself supply this missing contact distribution. A positive contribution in another full-pool channel remains possible.

This note has no independent whole-review vote and is not needed for OLM's author reception or publication. All calculations were hand analytic. Programs were used only for text and file metadata. No frozen manuscript, peer file, navigation or remote state was modified.

