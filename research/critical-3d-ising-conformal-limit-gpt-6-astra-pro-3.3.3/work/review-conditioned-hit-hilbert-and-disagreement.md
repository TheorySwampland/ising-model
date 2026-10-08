# Independent review of the conditioned-hit Hilbert and disagreement checkpoint

Adopted in Ising 3.3.3, batch 66. Root read the complete author274/review262 and their full ledgers/freezes; root's earlier CL and PD author-side roles remain separate, and this readback is not an additional independent vote. Historical no-publication statements retain their frozen-stage meaning. [Exact frozen objects](../input/conditioned-hit-hilbert-intake/frozen-manuscripts.json).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **review_native_initial_cost**. Mathematical author of the reviewed checkpoint: **retained_profile_continuation**.

**Verdict: PASS for the complete finite-model statements D1–D15, with their stated restrictions. No mandatory mathematical correction was found.** The actual posterior current-hit sum inside a fixed terminal hard record is exactly a finite Hilbert-space conditional variance. Its expected decrement has both the genuine target-prediction term and a positive deletion-likelihood term. The positive disagreement representation, its normalizations, and the source tilt also pass independent reconstruction.

This does not settle the general CL18 sign for a pin outside the hit set, construct an infinite-component Hilbert vector, or establish the original scale-first, high-strength boundary recovery. The original non-Gaussian conformal-limit problem remains open.

## R1. Object, independence, and exact scope

The reviewed v1 is `conditioned-hit-hilbert-and-disagreement.md`, frozen by the author at **2026-10-08 09:39:17 UTC**: **20,343 bytes / 274 LF**, SHA-256 `2556ec3e15cb4d8be9771e1727aec90728f5763685e5ea4c7b5677cad41bdc21`, Git blob `296ad23817ed55ff8744e568ee5472182b99e29e`. The original source ledger is 13,759 bytes / 235 LF, SHA-256 `71952945736210684f367c2410b827aa804ae6c308832b5cab4f5031c5f93faa`; the original freeze is 3,245 bytes / 85 LF, SHA-256 `61a52ef437efa79d5738c340f298508a9495a49928f3dd0399d2ee4d8b701006`. All eight objects listed in that freeze, the receipt itself, and both declared upstream source copies were checked without modification. Exact snapshots and the accompanying reviewer ledger bind all bytes.

I did not participate in the D manuscript's derivation, diagnostic design, or pre-freeze correction. Root requested this review and coordinates adoption; root did not supply a D proof and does not substitute for this review. The retained investigator's antecedent CL authorship, and root's separate CL comb and local-mean contributions, remain author-side roles. My earlier AV authorship and earlier independent reviews are neither D authorship nor a new independent review of AV. No result is accepted merely because it belongs to a particular unit.

I read the entire frozen D manuscript, its ledger and receipt; the full HP source, 474 LF; the full frozen CL manuscript, 262 LF; and the complete independent CL review, 230 LF. I separately reconstructed every D formula below. The 113-LF diagnostic and its 254-LF output were fully read. I copied the script into this new directory and ran that copy once, with exact output equality. No original script, source, peer file, repository file, or earlier frozen review was changed. The author's metadata builder was hashed but not executed or claimed as proof reading.

The precise hypotheses matter throughout: one finite loop-free graph; finite nonnegative pair couplings; arbitrary finite common real fields; a deterministic nonnegative linear source; one deterministic finite terminal set \(I\); and spin-independent rational erasure clocks. All conditional spins have their actual original conditional law. Results for a real target use the stated increasing envelope. There is no conditioning on an independently resampled exterior or replacement of a deleted Ising propagator by a Gaussian expression.

## R2. Current coefficients and the actual two-replica law: D1–D2

Write \(\mathcal Z_U\) for the author's normalized partition function in this review, to distinguish it from the target \(Z=\sum_x b_x\sigma_x\). Thus \(\mathcal Z_\varnothing=1\), with the factor \(2^{-|U|}\) retained. A repeated ordered pair \(x=y\) has empty parity boundary but still has a physical root. Its singleton coefficient is one. The definition of \(W_{xy}(C)\) includes only the connected rooted component on all of \(C\), and all edges of both currents lie inside \(C\). Contributions from other components are accounted for by complementary partition functions.

For \(b_x\geq0\), \(W_Z(C)=\sum_{x,y\in C}b_xb_yW_{xy}(C)\geq0\) follows entrywise. No positive-semidefinite assertion for the full matrix \(W(C)\) is used. The HP identity D1 has the coefficient \((\mathcal Z_{V\setminus C}/\mathcal Z_V)^2\) with no extra volume power. The independent derivation in R3 verifies this signed-field identity again; it does not assign a probability to signed ghost currents.

For two independent actual configurations, the transformation

\[
D=\{x:\sigma_x\ne\tau_x\},\qquad
a=(\sigma+\tau)/2,\qquad d=(\sigma-\tau)/2
\]

is bijective once \(a\) is a spin on \(V\setminus D\) and \(d\) is a spin on \(D\). The doubled energy is

\[
2\sum_{uv}J_{uv}(a_ua_v+d_ud_v)+2\sum_xh_xa_x.
\]

Every edge crossing \(D\) has zero energy. Summation over \(a,d\) gives \(2^{|V|}\mathcal Z_D(2J,0)\mathcal Z_{V\setminus D}(2J,2h)\), whereas the pair law begins with \(2^{-2|V|}/\mathcal Z_V(J,h)^2\). Therefore

\[
\mathbb P_h(D)=2^{-|V|}
\frac{\mathcal Z_D(2J,0)\mathcal Z_{V\setminus D}(2J,2h)}
{\mathcal Z_V(J,h)^2},
\]

exactly D2. Given \(D\), the two spin systems are independent; \(d\) has zero field and couplings \(2J\). Arbitrarily signed common \(h\) remains a real field in an ordinary positive Gibbs law. For a single isolated spin, the formula gives \(\mathbb P(x\in D)=1/(2\cosh^2h_x)\), which also checks the factor later appearing in D4.

## R3. Coloring, extraction, and the marked source tilt: D3–D5

Fix a total current \(n\) with \(m=\sum_en_e\) labelled edge copies and connected rooted support \(C\). The incidence matrix over \(\mathbb F_2\) has rank \(|C|-1\). The required first-color boundary \(A_{xy}\) is feasible because its parity is even in this connected component. There are \(2^{m-|C|+1}\) choices of the first-color edge subset. Since \(\partial n=A_{xy}\), its complement has empty boundary. The binomial allocation of identical copies gives

\[
\sum_{n_1+n_2=n\atop\partial n_1=A_{xy},\,\partial n_2=\varnothing}
w_J(n_1)w_J(n_2)
=2^{m-|C|+1}w_J(n)
=2^{1-|C|}w_{2J}(n).
\]

This proves D3 term by term. The rooted singleton has \(m=0\) and rank zero. A zero coupling simply forces zero occupation on that edge. Disconnected graphs and \(J_e=0\) require no positive-coupling division. There is no truncation of the occupation numbers; all sums are absolutely convergent on the finite graph.

For D4, the vacuum-current normalizer on \(D\) is \(\mathcal Z_D(2J,0)\), so it cancels the corresponding factor in D2. Fixing \(C_n(x)=C\) forces no occupied edge from \(C\) to \(D\setminus C\). The remaining current is any vacuum current on \(D\setminus C\). With \(S=D\setminus C\), the complementary sum is

\[
\sum_{S\subset V\setminus C}
\mathcal Z_S(2J,0)
\mathcal Z_{V\setminus(C\cup S)}(2J,2h)
=2^{|V|-|C|}\mathcal Z_{V\setminus C}(J,h)^2.
\]

This is D2's normalization on the complementary induced graph. The exterior factor \(2\cdot2^{-|V|}\) thus becomes \(2^{1-|C|}\), exactly the D3 coefficient. Restricting the extracted component to hit \(T\) proves D4. The integrand is zero when \(x\notin D\), so a root on an absent vertex is never used.

For a general positive target,

\[
\operatorname{Var}_hZ
=\tfrac12\mathbb E_h[(Z(\sigma)-Z(\tau))^2]
=2\mathbb E_h\left[\left(\sum_{x\in D}b_xd_x\right)^2\right].
\]

Expanding the conditional zero-field \(2J\) correlations yields precisely the D5 atom weight

\[
2^{1-|V|}b_xb_y\,w_{2J,D}(n)
\frac{\mathcal Z_{V\setminus D}(2J,2h)}{\mathcal Z_V(J,h)^2},
\qquad x,y\in D,\quad\partial n=A_{xy}.
\]

The total mass is \(\operatorname{Var}_hZ\). Distinct \(x,y\) must lie in the same current component: a component cannot contain just one odd-degree vertex. When \(x=y\), the retained physical root selects its component despite empty parity. The same complementary sum then identifies each component mass as \(W_Z(C)(\mathcal Z_{V\setminus C}/\mathcal Z_V)^2\). Summing verifies D1, and restricting verifies its hit functional.

D5 is an unnormalized positive measure. Its division by \(\operatorname{Var}_hZ\) is permissible only when that variance is positive. The zero target/zero-variance case requires no such probability. In particular, the general marked measure has a source-tilted \(D\) marginal; replacing it by D2's unweighted \(D\) law would be wrong. The draft expressly retains this distinction. It also distinguishes the \(2J\) total current from either of the two original \(J\) colors.

## R4. Primary attribution and the signed-field obstruction: D6

I freshly opened the [Hansen–Jiang–Klausen v2 primary HTML](https://arxiv.org/html/2506.10765v2) and [arXiv metadata](https://arxiv.org/abs/2506.10765v2). For complete sections that the new tool output elided, I read the exact already-saved primary tool returns, not a peer paraphrase. The explicit scopes are Theorem 1 statement, renderer lines 66–82; its entire proof, 114–128; setup 136–182; complete Proposition 3 and following warning, 188–209; Appendix A.25–A.30 and their proofs, 496–558; and complete B.2 proof, 612–625. The author capture keys and my new retrieval receipt are bound separately in `primary/reading-scope.json`.

The checked source uses a finite zero-field Ising model with positive couplings; its \(\mathbf P^A\) denotes the support pushforward of a current. Proposition 3 changes the XOR marginal when sources are inserted. Its proof obtains the double-current marginal by a component-count weight on a \(2J\) single current. I checked the parity-color counting, the edge-weight reparameterization, and the XOR partition identity in its cited appendices. These provide the relevant antecedent and normalization comparison. R2–R3 independently prove the draft's common-signed-field and nonnegative-coupling formulation. No historical novelty for the zero-field principle is inferred.

This is a complete read of the named statements and their supplied proofs, not the complete paper, PDF, or all prior literature. The source's warning about single-current monotonicity was read, but its earlier counterexample paper was not audited. The author's separate DSS reading and abstract discovery are not my fresh reading and are not mathematical premises of D1–D15. No signed-field theorem or association property is attributed to the zero-field HJK proposition.

For D6, write \(t=1/3\), \(u=1/2\), \(v=-1/2\). Direct two-spin expansion has reduced denominator \(1+tuv=11/12\), so

\[
m_x=\frac{u+tv}{1+tuv}=\frac4{11},\quad
m_y=-\frac4{11},\quad
\mathbb E\sigma_x\sigma_y=\frac{t+uv}{1+tuv}=\frac1{11}.
\]

Independence of the two replicas gives

\[
\operatorname{Cov}(\sigma_x\tau_x,\sigma_y\tau_y)
=\frac1{121}-\frac{256}{14641}
=-\frac{135}{14641}.
\]

The disagreement indicators are \((1-\sigma_x\tau_x)/2\), giving one quarter of this covariance. Thus D2 does not have automatic positive association under common signed fields. This example says nothing by itself against CL18, whose functional and conditioning operation differ.

## R5. One original likelihood for each component: D7

Let \(C\cap I=\varnothing\). The proposed \(L_C\) cancels every interaction incident to \(C\), including edges to actual pinned spins, and every original field on \(C\). Given \(\sigma_A\), \(A\subset I\), the remaining spins have fields

\[
h_j^A=h_j+\sum_{i\in A}J_{ij}\sigma_i.
\]

The edges from \(C\) to \(A\) in \(L_C\) cancel exactly the corresponding induced pin fields on \(C\). All other edges incident to \(C\) and its original site fields are also canceled. Spins in \(C\) then contribute normalized factor one. This gives

\[
\mathbb E_h[L_C\mid\sigma_A]
=\frac{\mathcal Z_{V\setminus(A\cup C)}(J,h^A)}
{\mathcal Z_{V\setminus A}(J,h^A)}.
\]

Fields in the numerator are just restricted to the surviving graph. No additional field from a deleted spin is present. Both numerator and denominator are positive finite partitions; all \(L_C\) are bounded on the original finite sample space. Hence the common-law tower identity

\[
r_C^B=\mathbb E[r_C^I\mid\sigma_B],\qquad B\subset I,
\]

holds without changing the underlying spin sample. This is the essential input for the extra Hilbert coordinates. A ratio independently sampled under a free deleted law would not have this martingale property, and none is substituted.

## R6. The fixed Hilbert vector and the entire remaining hit set: D8–D9

The vector \(\Psi_I\) is finite dimensional: its first coordinate is \(m_I=\mathbb E[Z\mid\sigma_I]\), and its other coordinates are \(\sqrt{W_Z(C)}r_C^I\) for nonempty \(C\cap I=\varnothing\). Each is \(\sigma_I\)-measurable and square integrable. Zero weights are harmless; no matrix square root or componentwise positive-semidefinite claim is needed.

At deterministic \(B\subset I\), conditional variance decomposition for the first coordinate gives

\[
\operatorname{Var}(m_I\mid\sigma_B)
=\operatorname{Var}(Z\mid\sigma_B)
-\mathbb E[\operatorname{Var}(Z\mid\sigma_I)\mid\sigma_B].
\]

D1 after all pins \(I\) expands the last term over exactly \(C\cap I=\varnothing\), with coefficients \(W_Z(C)\mathbb E[(r_C^I)^2\mid\sigma_B]\). The other coordinates of \(\Psi_I\) contribute

\[
\sum_{C\cap I=\varnothing}W_Z(C)
\left(\mathbb E[(r_C^I)^2\mid\sigma_B]-(r_C^B)^2\right).
\]

The conditional second moments cancel. D1 after \(B\) then leaves the components avoiding \(B\) and meeting \(I\setminus B\). This proves D9 pointwise in every actual pin configuration. A pinned target spin contributes a constant, so the surviving internal coefficients are unchanged. No hit-restricted inequality has been assumed in this cancellation.

At \(B=\varnothing\), \(\operatorname{Var}(\Psi_I)=H_h(I)\). At \(B=I\), both sides vanish. The identity is specific to the entire unobserved part of a fixed terminal record. It does not identify an arbitrary moving hit set with a Hilbert residual or construct coordinates for an infinite graph.

## R7. Conditional next-pin decrement and the two established CL18 cases: D10

For \(i\in I\setminus B\), all finite Gibbs configurations have positive probability, so \(v_i(B)>0\). Conditional Hilbert variance reduction states

\[
H_B-\mathbb E[H_{B\cup\{i\}}\mid\sigma_B]
=\mathbb E\bigl[\|\mathbb E[\Psi_I\mid\sigma_{B\cup\{i\}}]
-\mathbb E[\Psi_I\mid\sigma_B]\|^2\mid\sigma_B\bigr].
\]

For a binary \(\sigma_i\), the first-coordinate conditional expectation is affine in \(\sigma_i\); its gain is \(\operatorname{Cov}(m_I,\sigma_i\mid\sigma_B)^2/v_i(B)\). Since \(i\in I\), the covariance equals \(\operatorname{Cov}(Z,\sigma_i\mid\sigma_B)\) by the tower property. The remaining coordinates give the actual conditional second moments of \(r_C^{B\cup\{i\}}-r_C^B\). This proves all terms, constants, and the nonnegative sign in D10.

Taking \(I=T\), \(B=\varnothing\) proves the requested CL18 sign when \(i\in T\); the post-pin hit set is \(T\setminus\{i\}\). It is an expected decrement under the actual pin distribution, not a branchwise monotonicity assertion.

The separate separator case for \(i\notin T\) also passes. If deleting \(T\) separates \(i\) from every positive-source vertex, any connected contributing component avoiding \(T\) necessarily avoids \(i\). Subtract the full \(T\)-avoiding component sum from total variance. After observing \(i\), mean total variance decreases, whereas the average square of every surviving common likelihood is at least its original square. Thus the averaged hit functional cannot increase. This uses the common likelihood for components avoiding \(i\); it does not falsely insert \(\sigma_i\) into D8's terminal record. No analogous argument covers a general exterior pin.

## R8. Actual rational clocks, flags, and filtration: D11–D13

For finite positive \(q_i\), the threshold law gives

\[
\mathbb P(\tau_i>\alpha)=\frac1{1+\alpha q_i},\qquad
\lambda_i(\alpha)=\frac{q_i}{1+\alpha q_i}.
\]

The second expression is the unrevealed site's hazard. It is not the derivative of its marginal reveal probability, which has a second denominator. At \(q_i=0\), \(\tau_i=\infty\) and the drift term is zero. Full revelation at the terminal strength requires restricting to positive-precision sites.

The independent clocks include every successful and failed reveal flag. Their past jump times and order supply no extra spin information given the current mask and observed spins. Consequently the posterior in the complete reveal-history filtration is still \(\mu_h(\cdot\mid\sigma_{B_\alpha})\). Conditioning on the unobserved future clock values is not part of that filtration.

For each strength the hard comparison is \((\sigma_I,B_\alpha)\). It contains \(\mathsf E_\alpha\), and its predictor equals the \(\sigma_I\) predictor because \(B_\alpha\) is spin independent. The proof never asserts that the flags are measurable from \(\sigma_I\). Averaging D9 therefore gives D12 under the actual complete record.

Conditional Hilbert variance is a nonnegative supermartingale under increasing information: conditional Jensen applied to the predictor gives its expected reduction. Thus \(H_{B_\alpha}\) has the claimed supermartingale property. A realized reveal can increase its value; the author does not assert otherwise.

The finite, time-dependent jump generator sums D10 over unrevealed sites with hazards \(\lambda_i(\alpha)\). The next revealed value has the original conditional spin law. This gives exactly D13. In its inner expectation the realized set \(B_\alpha\) is fixed; the expectation integrates the next spin, not a new independently chosen mask. Equivalently, differentiating the finite sum over deterministic masks yields the same formula, with the survival probability supplying the additional marginal denominator. Simultaneous reveals have probability zero. The function is smooth on finite strengths, with the corresponding right derivative at zero, and integrating this finite expected drift is legitimate.

## R9. Two genuine prediction budgets and real envelopes: D14

The coordinate groups of \(\Psi_I\) are orthogonal in the Hilbert norm by construction. Their respective residual squared norms are precisely

\[
\Delta_Z(\alpha)=\mathbb E|m_I-\mathbb E[Z\mid\mathsf E_\alpha]|^2,
\qquad
\mathcal L(\alpha)=\sum_{C\cap I=\varnothing}W_Z(C)
\mathbb E|r_C^I-r_C^{B_\alpha}|^2.
\]

They sum to \(\mathcal H(\alpha)\), and applying the same finite generator to each coordinate group yields the two derivative terms separately. The nonnegative likelihood-coordinate gain is not part of the target's prediction gain; it cannot be discarded from the equality. Nesting after adjoining the mask gives the uncentered prediction-energy difference even at nonzero mean.

For the real-target extension, the stated order-Lipschitz condition says exactly that \(Z+F\) and \(Z-F\) are increasing. Ferromagnetic finite Gibbs measures remain associated under arbitrary fixed signed fields and actual pins. Monotone coupling of the conditional laws as the remaining observed spins increase makes both predictors \(\mathbb E[Z\pm F\mid\sigma_I]\) increasing. Conditional association therefore gives

\[
0\le\operatorname{Cov}\bigl(\mathbb E[Z+F\mid\sigma_I],
\mathbb E[Z-F\mid\sigma_I]\mid\sigma_B\bigr)
=\operatorname{Var}(m_I\mid\sigma_B)
-\operatorname{Var}(\mathbb E[F\mid\sigma_I]\mid\sigma_B).
\]

Averaging actual masks proves \(\Delta_F\le\Delta_Z\le\mathcal H\). This is ordinary conditional spin association, not association of the disagreement set ruled out by D6. \(F\) need not be supported in \(I\). The envelope hypothesis is essential; no arbitrary signed-current coefficient positivity is inserted.

## R10. Finite terminal coupon bound and limits: D15

For a deterministic mask \(B\), the **spin-averaged** Hilbert residual is at most \(\operatorname{Var}\Psi_I=H_h(I)\) by orthogonal projection, and is zero for \(B=I\). Independence of the mask gives

\[
0\le\Delta_Z(\alpha)\le\mathcal H(\alpha)
\le H_h(I)\mathbb P(B_\alpha\ne I)
\le H_h(I)\min\left\{1,\sum_{i\in I}\frac1{1+\alpha q_i}\right\}.
\]

This is D15. It is not a pointwise assertion \(H_B\le H_h(I)\) for every revealed spin branch. If \(I\) is empty all quantities vanish. For nonempty finite \(I\) with positive \(q_i\), the failure probability tends to zero as strength tends to infinity. Sites with \(q_i=0\) prevent that complete-record conclusion unless they are removed from the terminal record.

The finite bound degenerates when the original observation set grows and its precisions vanish. D13 supplies an exact eligible-jump identity but no uniform coercive lower bound for its drift. The finite vector has a graph- and record-dependent number of coordinates and potentially large likelihood coordinates. Its existence does not prove square summability, uniform integrability, or convergence on an infinite graph.

In particular, there is no established interchange of outer-box, complete-record, geometric-scale, and strength limits in this manuscript. A future application must first preserve the original model, normalization, and precision profile at each fixed \(R,\alpha\), justify the relevant outer and record limits, then take \(R\)-limsup before sending strength to infinity. The present finite coupon estimate does not prove that ordered limit is zero, and the expected compensator cannot simply be passed through it.

## R11. Exact finite diagnostic and what it verifies

I fully inspected the checker. Its finite-spin sums use factors \(1+t_e\sigma_u\sigma_v\) and \(1+u_x\sigma_x\), with \(t_e=\tanh J_e\), \(u_x=\tanh h_x\). Dividing the squared normalized high-temperature sum by the products of \(1-t_e^2\) and \(1-u_x^2\) recovers the exact normalized partition square. The connected rooted coefficient recursion is

\[
W_{00}(C)=\mathcal Z_C(J,0)^2
-\sum_{D\subsetneq C:\,0\in D}W_{00}(D)
\mathcal Z_{C\setminus D}(J,0)^2.
\]

It isolates the root component in the full vacuum-pair decomposition, including zero weights on disconnected sets; it does not truncate current occupations. Each signed-field or pinned branch compares its full component sum against \(1-m_0^2\), computed independently by spin enumeration. The pinned fields use the exact addition formula \((u+\eta t)/(1+u\eta t)\), and branch probabilities use the actual pin mean.

I executed only a copied script with `uv run --no-project python -B`, once. The copied output is byte identical to the author's frozen output: **6,658 bytes / 254 LF**, SHA-256 `cfd767cdc081bdebea2e10991b6de07898b48112012640c0e4874886575c635b`, blob `c125b5721c1d372f2dcd8c8ce2cd36e9753ce490`. The execution receipt records the actual interval, command, stdout and exit code.

The scope is exactly the four-cycle \(01,12,23,03\), all \(\tanh J=1/2\), source spin \(0\), hit set \(\{1\}\), pin \(2\), zero field at the pin, and all signs of the other three fields at common magnitude \(1/2\) or \(9/10\). All 16 cases have no positive CL18 defect. This finite artifact check is not a proof of the exterior-pin sign, a graph-family theorem, or an infinite-volume test. D6 was checked analytically and is a different assertion.

## R12. Source boundaries and adoption decision

The full HP source supplies the original connected coefficients and signed-field finite identity. The full CL source supplies the same-spin likelihood, actual erasure setup, and precise general CL18 question. Its independent review was read as a separate argument and source-scope audit, not merely a verdict. R2–R9 explicitly reconstruct the ingredients needed here, including the signed-field extension, so no unresolved CL18 statement is smuggled in as a lemma.

The HJK primary scope is restricted to the exact statements and proofs listed in R4. Their attribution is distinct from new D algebra; no complete paper or predecessor audit is claimed. The large saved author retrieval log contains other text, and its checksum is an identity of that tool record, not a hash of the original HTML or PDF and not evidence that all its contents were read. The reviewer scope receipt distinguishes fresh remote opening, selected cached-primary proof reading, and material not adopted.

The frozen manuscript and this review are suitable for adoption as a finite-model result. Required mathematical changes: **none**. In adopting them, retain the source tilt in D5, the common original-law ratios in D7, the fixed terminal set in D8–D10, actual failure flags and hazards in D11–D13, and the finite-model limit restriction in D15. The general exterior-pin sign, an infinite-record drift budget, and the original \(R\)-first recovery remain unproved. No repository or peer mutation, publication, or forum communication was performed by this reviewer.
