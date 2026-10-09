# Finite-source meeting and the window boundaries of IIC comparison

Ising 3.3.3; MI-v1; transport_review; 2026-10-09 UTC. New author manuscript, not yet independently reviewed. Root assigned the interface question and received announcements, without providing a new proof step. Existing frozen packets and all repository and remote objects are unchanged.

Two genuine but different conclusions hold in the original full Gaussian source law. For each bounded root displacement, the two independently augmented finite-source experiments inherit a liminf conditional meeting probability at least \(1/4\) from BI. The conditioning has small mass in the actual unconditioned pair prior. More generally, local IIC comparisons of the already proved small-window type can directly witness meeting only on a source sector whose mass vanishes. At the opposite, macroscopic containment scale, even the local component observations of the actual finite-source and IIC experiments have total variation bounded away from zero. These are precise boundaries of a proposed transfer mechanism, not counterexamples to physical meeting. The extra augmentation cost between four and two currents remains separate.

## 1. Model and five laws that must remain distinct

Use the prescribed zero-field critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with covariance \(G(x,y)=G(y-x)\), and define for every real \(R\ge1\)
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 F_R(z)=\sum_yw_R(y)G(z-y),\quad\lambda_R=F_R(0),
 \quad V_R=\sum_z w_R(z)F_R(z),\quad
 \pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R.                 \tag{MI1}
\]
All physical labels are ordered and retained; \(ab=\{a\}\triangle\{b\}\) denotes only a parity boundary. Each vacuum is independent when independence is specified. Integer currents and their full positive supports, including positive even multiplicities, are used.

| Law | Original marks and actual currents | Quantity relevant here |
|---|---|---|
| \(\mu_R={\cal Q}_{w_R}\) | \((a,b)\sim\pi_R\); currents \(P^{ab,\varnothing}\) | CT complete root component \(C_a\) |
| \(P_{\rm phys,R}\) | \((a,b),(c,d)\sim\pi_R^{\otimes2}\); two currents \(P^{ab,cd}\) | Physical meeting \(\delta_R=-\kappa_4(X_{w_R})/(2V_R^2)\) |
| \({\cal A}_R\) | Same independent pair prior; four independent colors of sources \(ab,\varnothing,cd,\varnothing\) | Independent augmented components meeting probability \(A_R\) |
| NS comparison \(P\) | \(\mu_R\), plus an independent target pair with prior \(\pi_R\) | Target merely indexes a comparison; it is not a second sourced current |
| Proper \(Q\) | Four-mark density \(w_aw_bw_cw_dg(abcd)/(c_RV_R^2)\), \(c_R=EX^4/V_R^2=3-2\delta_R\); two actual sources \(abcd,\varnothing\) | Shifted-source NS probability, not any of the preceding laws |

This is CT's and SC's convention, consistent with OQ1–3 and QVL2. The older NS text calls the physical pair-pair experiment \(Q_w\); this notation is not imported for proper \(Q\). Proper-\(Q\) root occupation and its variance-loss budgets cannot be inserted into \({\cal A}_R\) or \(P_{\rm phys,R}\) without a new change-of-law proof.

Define a separate marked reference \({\cal I}_R\): draw exactly the same \((a,b),(c,d)\sim\pi_R^{\otimes2}\), but replace the two sourced colors by independent currents with IIC sources \(a\infty,c\infty\), retaining separate independent vacua. The marks \(b,d\) remain in the record and do not supply sources to these IIC colors. Conditional on the marks, its root components have precisely BI's independent product law, translated by \(a\). This is a comparison measure; it is not asserted to be a limit of \({\cal A}_R\) on moving windows.

## 2. Original Gaussian root and endpoint costs

The CT4 comparisons hold at all sufficiently large real \(R\):
\[
 0\le F_R(z)\le\lambda_R,\qquad
 cR^3\lambda_R\le V_R\le CR^3\lambda_R,\qquad
 W_R\asymp R^3.                                                \tag{MI2}
\]
The first-mark marginal, equally the second-mark marginal, is
\[
 \rho_R(a)=w_R(a)F_R(a)/V_R,\qquad
 \sup_a\rho_R(a)\le C R^{-3},\qquad
 \rho_R(a)\le C R^{-3}w_R(a).                                  \tag{MI3}
\]
Thus for \(s\ge1\), under the unchanged \(\pi_R^{\otimes2}\),
\[
 \Pr(|a-c|_\infty\le s)\le C(s+1)^3/R^3,\qquad
 \Pr(|a-b|_\infty\ge H)\le C e^{-cH^2/R^2}\quad(H\ge R).         \tag{MI4}
\]
The first inequality conditions on one independent root and counts the sites in its cube. For the second, a leg of length at least \(H\) has at least one endpoint outside the absolute cube of radius \(H/2\). Apply MI3 to each endpoint and split its Gaussian exponent in half; the remaining lattice Gaussian sum is at most \(CR^3\). The same bounds hold for any cross-pair root choice \(a\) or \(b\), and \(c\) or \(d\). No independence of the two endpoints inside one pair is assumed. Bounds may always be capped by one.

Also,
\[
 \pi_R(a=b)=\frac{\sum_a w_R(a)^2}{V_R}\le C/\lambda_R,\qquad
 F_R(a)\ge w_R(a)\lambda_R.                                    \tag{MI5}
\]
The second inequality follows by writing \(w_R(a-z)=w_R(a)w_R(z)e^{a\cdot z/R^2}\) and pairing \(z,-z\); \(G\) is even and \(\cosh\ge1\). This lower bound does not claim finite-box translation invariance. The old susceptibility lower bound recalled in AR13 gives \(\lambda_R\ge cR\), so the first probability vanishes.

## 3. A valid fixed-displacement conditional transfer

Let \(C_1,C_2\) be the complete components under \({\cal A}_R\). For every fixed \(0\le M<\infty\) and integer \(0\le D<\infty\),
\[
 \liminf_{R\to\infty}
 \inf_{\substack{|a|_\infty\le MR\\x\in\mathbb Z^3,\ |x|_\infty\le D}}
 {\cal A}_R(C_1\cap C_2\ne\varnothing\mid a,c=a+x)
 \ \ge\ \frac14.                                               \tag{MI6}
\]
Here only the first physical roots are fixed; each original far mark is still drawn from its actual conditional prior
\[
 \pi_R(b\mid a)=w_R(b)G(a-b)/F_R(a).                            \tag{MI7}
\]
The pairs remain conditionally independent. Gaussian weights make every conditioning event have positive mass. Coincident marks are not discarded.

To prove MI6, first fix \(x\). BI16 gives a global IIC intersection probability at least \(1/4\). An intersection has two finite path witnesses. Consequently the probability that those paths and their common vertex lie in \(\Lambda_L(a)\) increases to the global intersection probability as \(L\to\infty\). For the finitely many \(x\) with \(|x|_\infty\le D\), choose one finite \(L\) making each such local probability at least \(1/4-\varepsilon\).

At this fixed \(L\), the old direction-independent pair-source local IIC theorem gives an \(N\) for which each far-endpoint sourced color on this window is within \(\varepsilon\) in TV of the respective IIC color. One may also use GWI(1), increasing \(N\) until \(L\le N^\gamma\), \(0<\gamma<1/12\), and its bound is below \(\varepsilon\). Adding the independent vacuum does not increase TV; the product error is the sum of the two errors.

For \(|a|_\infty\le MR\), MI5 gives, with \(\chi_K=\sum_{|z|_\infty\le K}G(z)\),
\[
 \pi_R(|b-a|_\infty\le K\mid a)
 \le e^{3M^2/2}\chi_K/\lambda_R\longrightarrow0.                \tag{MI8}
\]
For the second root use \(M+1\) once \(R\ge D\), and replace \(K\) by \(K+D\) if both windows are centered at \(a\). Thus the bad near-endpoint mass tends to zero uniformly in the roots in MI6. The two local current comparisons prove the claimed lower bound after \(R\to\infty\), then \(\varepsilon\downarrow0\). The window and far threshold are fixed before this \(R\) limit. At \(x=0\) the intersection is certain even before using BI.

MI6 is a true conditional statement for original Gaussian endpoints. It does not pay a positive unconditioned amplitude: MI4 bounds the source mass of this bounded-displacement sector by \(C(D+1)^3/R^3\). No division by that small mass is licensed in the original experiment.

## 4. Vanishing source mass of overlapping small-window comparisons

Fix \(0<\gamma<1\), and choose \(N_0(\gamma)\) large enough that \(N^\gamma\le N/2\) for \(N\ge N_0\). Call a four-mark configuration admissible if, after either orientation of each pair, there exist two cubes \(D_i=o_i+\Lambda_{n_i}\) and \(N_i\ge N_0\) such that: its chosen root lies in \(D_i\); the other mark lies outside \(o_i+\Lambda_{N_i}\); \(1\le n_i\le N_i^\gamma\); and \(D_1\cap D_2\ne\varnothing\). Centers and scales can depend on marks. The following bound is on the existence of any such geometry, so it also covers every deterministic pre-observation selection rule:
\[
 \Pr_{\pi_R^{\otimes2}}(\mathrm{admissible})
 \le C(s+1)^3/R^3+
 C\exp[-c_\gamma s^{2/\gamma}/R^2]                              \tag{MI9}
\]
whenever \(s\ge1\) and \(s^{1/\gamma}/(2\,4^{1/\gamma})\ge R\).

Indeed if the chosen roots are more than \(s\) apart, overlapping cubes imply their distance is at most \(2(n_1+n_2)\), hence one radius is greater than \(s/4\). Its source-leg length is at least \(N_i-n_i\ge N_i/2\ge n_i^{1/\gamma}/2>s^{1/\gamma}/(2\,4^{1/\gamma})\). Union bound over four possible cross-pair near-root events and the two possible long legs, then MI4, proves MI9. Floor/ceiling conventions only enlarge the numerical constants. The geometric argument would still hold for choices made after viewing currents, but a TV theorem may not be applied to such data-dependent observations without an additional proof.

For every fixed \(\gamma<\eta<1\), taking \(s=R^\eta\) yields
\[
 \Pr(\mathrm{admissible})
 \le C R^{-3(1-\eta)}
       +C e^{-c_\gamma R^{2(\eta/\gamma-1)}}\longrightarrow0.     \tag{MI10}
\]
In particular this holds in GWI's narrower range \(\gamma<1/12\). To witness intersection by two internal root paths in separately observed cubes, those cubes must overlap. Any lower bound formed solely from such paired local comparisons and their admissible source sector is therefore bounded above by MI10, irrespective of the conditional IIC intersection probability. The argument does not bound the actual meeting probability. It does not exclude a many-window construction with a new joint comparison or a connection outside the compared windows.

## 5. Macroscopic windows do not have small marked TV error

Put \(D_{R,M}=\Lambda_{\lfloor MR\rfloor}\), \(M\ge8\). Compare \({\cal A}_R\) and the precisely specified marked reference \({\cal I}_R\) on all four labels and the four complete integer-count vectors on \(E(D_{R,M})\). Then, for sufficiently large \(R\),
\[
 \operatorname{TV}({\cal A}_R|D_{R,M},{\cal I}_R|D_{R,M})
 \ge 1-Ce^{-cM^2}-C/\lambda_R.                                 \tag{MI11}
\]
On the event that \(b\) is an interior vertex of this cube and \(b\ne a\), its entire incident star is observed. The first sourced color has odd parity at \(b\) under \({\cal A}_R\), and even parity there under \({\cal I}_R\). This last assertion follows from the IIC's local construction: for any fixed vertex star, the far source eventually leaves it. The IIC boundary is therefore exactly the singleton root, almost surely at all vertices simultaneously by countability. The event “\(b\) is interior, \(b\ne a\), and that observed parity is odd” has zero reference probability and actual probability at least the right side of MI11 by MI3–5. The interior strip costs only a change in the Gaussian tail constant, uniformly for \(M\ge8\), \(R\) large.

Discarding color and parity information does not rescue macroscopic root-component TV. Define \(C_a^D\) to be the component of \(a\) in the positive union restricted to \(E(D)\), empty if \(a\notin D\), with the analogous second-root definition. On the record consisting only of the marks and these two local components,
\[
 \operatorname{TV}\bigl({\cal L}_{{\cal A}_R}(a,b,c,d,C_a^D,C_c^D),
                        {\cal L}_{{\cal I}_R}(a,b,c,d,C_a^D,C_c^D)\bigr)
 \ge 1-C/M.                                                    \tag{MI12}
\]
To verify it, the IIC sourced current's root component must be infinite: if finite, summing degree parities over it would give exactly one odd vertex, impossible. Adding its independent vacuum preserves this. Thus on \(a\in D\), the local IIC root component reaches the inner vertex boundary of \(D\). Under the actual law, that event implies the complete first component is not contained in \(\Lambda_{MR/2}\). CT9, applied at parameter \(M/2\), bounds its probability by \(C/M\); the strict inequality of the inner radius and the outer boundary is harmless for \(MR\) large. Meanwhile the reference root lies in \(D\) with probability at least \(1-Ce^{-cM^2}\) by MI3. This measurable boundary-hit test proves MI12 after increasing \(C\).

These statements are about moving windows and a specified reference with unchanged marks. They are compatible with every fixed-window local IIC limit, with MI6, and with possible one-sided comparison of a particular meeting event. In fact the unrestricted complete-component laws are singular: the actual marked component is finite, the IIC marked component infinite. No full-record TV convergence is being proposed at that level.

## 6. The two residual scalar budgets, with their exact quantifiers

Let \(p_R(a,b,c,d)\) be actual four-current augmented meeting, and \(p_{R,M}\) the same meeting witnessed by two paths internal to \(D_{R,M}\), with zero value when a root lies outside. Let \(q_\infty(c-a)\) and \(q_{R,M}(a,c)\) be the corresponding global and internal IIC meeting probabilities. Under the same original four-mark prior define
\[
 \begin{aligned}
 I_R&=E_{\pi_R^{\otimes2}}q_\infty(c-a)\ge1/4,\\
 \Omega_R(M)&=E_{\pi_R^{\otimes2}}[q_\infty(c-a)-q_{R,M}(a,c)],\\
 E_R(M)&=E_{\pi_R^{\otimes2}}[q_{R,M}(a,c)-p_{R,M}(a,b,c,d)]_+ .
 \end{aligned}                                                \tag{MI13}
\]
The uniform numerical lower bound in BI16 holds for every specified lattice displacement, hence may be summed against any probability on those displacements. This does not give a common finite radius. Both errors in MI13 retain the original \(\pi_R^{\otimes2}\), and are probabilities or averaged scalar differences, not a proper-\(Q\) cost, a common-vacuum experiment or a hidden reweighting of source marks. Elementary subtraction gives
\[
 A_R\ge\frac14-\Omega_R(M)-E_R(M),\qquad
 0\le A_R-E_{\pi_R^{\otimes2}}p_{R,M}\le C/M.                   \tag{MI14}
\]
The second inequality is old CT9 applied to the two independent actual complete components. For every fixed \(R\), \(\Omega_R(M)\to0\) as \(M\to\infty\) by finite path witnesses and bounded convergence. A useful new input would instead control \(\Omega_R(M)\) after a limsup over the original \(R\)-family, for example
\[
 \lim_{M\to\infty}\limsup_{\substack{R\to\infty\\R\in{\cal S}}}
       \Omega_R(M)=0,                                        \tag{MI15}
\]
where \({\cal S}\) is the already fixed SQ family, together with a one-sided bound on \(E_R(M)\). Neither BI's fixed-root proof nor AR's \(C/L\) fixed-offset return bound establishes MI15. The latter does not control a moving root displacement of order \(R\), or the accumulated error over a macroscopic set of possible meeting vertices. MI11–12 specifically forbid replacing the missing one-sided estimate by vanishing full marked TV on the CT containment window.

There is then a second and different unpaid comparison. On a finite free graph the exact old SC18 identity is
\[
 \Gamma=A-\delta
  =\sum_{S\cap T=\varnothing}q(S)q(T)
       \left[
       \left(\frac{Z_GZ_{G\setminus(S\cup T)}}{Z_{G\setminus S}Z_{G\setminus T}}\right)^2-1
       \right]\ge0.                                         \tag{MI16}
\]
This is the old independent-four-current versus physical-two-current correction, already credited by SC to earlier units. In the full critical law define simply \(\Gamma_R=A_R-\delta_R\). It is the limit of these finite nonnegative corrections, not an infinite partition quotient. Therefore the exact sufficient interface is
\[
 \delta_R\ge\frac14-\Omega_R(M)-E_R(M)-\Gamma_R.                \tag{MI17}
\]
For example a bound strictly below \(1/4\) on the limsup of the sum of these three terms for one fixed \(M\), along the same \({\cal S}\), would give a positive physical meeting amplitude there. No such bound is proved. MI13–17 are explicit remaining budgets and elementary bookkeeping, not a newly paid non-Gaussian estimate. A hypothetical direct finite-source physical-current comparison could bypass augmentation entirely; nothing here rules it out.

## 7. Limits, ancestry and what this continuation adds

All scale statements above concern the actual infinite critical free law and unchanged full Gaussian source. They hold at all sufficiently large real \(R\), except where an explicitly named family is used only to formulate a still missing estimate. At a fixed \(R\), CT/FE/ID first construct complete finite-source marked components by fixed-source free-box passage, then summable-source truncation. For the probabilities \(A_R\) and \(\delta_R\), finite truncation of physical marks followed by complete-record TV passes the relevant bounded events; the Gaussian tail is summable and the spin normalizers converge. Four-spin moments also pass by domination. Thus MI16 passes as a limit of its nonnegative total correction. No random infinite partition function is introduced, and no uniform simultaneous outer-box/width limit is assumed.

The IIC reference is independently the old local far-endpoint limit in the actual full-space current laws. A finite free graph cannot itself carry exactly one odd source. The parity and infinity arguments in §5 use the existing infinite IIC and its local boundary property; they do not define a spurious finite-box singleton-source current. MI6 takes its finite witness window first, its far-endpoint threshold second, and the actual Gaussian width to infinity last. MI15 explicitly asks for an additional uniformity that this order does not supply.

CT's escape result, SC's augmentation identity, AR's short-source return, GM's kernel and BI's intersection theorem keep their original attribution. GWI(1) is used only with its actual small-window condition and integer-count observation; its old review discloses targeted collaborative participation. OQ/QVL are checked only to prevent a substitution of proper \(Q\). Their newer variance or information results do not change the law in this argument. Relative to these inspected sources, the present deductions are the conditional transfer MI6, the original-prior admissibility estimate MI9–10, and the moving-window TV barriers MI11–12. No literature-wide novelty claim is made.

The author source-preparation manifest records fresh, retained and selected reading separately. The author wrote AR, GM, BI and OQ and reviewed SC; those histories are not independent certification here. BI became formally reviewed during this continuation and its original freeze remains unchanged. Root supplied the research question and received deductions, with no new mathematical contribution to this manuscript. No mathematical program, simulation, symbolic experiment, or received helper was executed. A separate full nonauthor review is required.

The original objective—an actual non-Gaussian conformal scaling limit with the required normalization and quantifiers—remains open. The proven barriers concern the specified IIC transfer mechanisms, not an impossibility of the original model or of another physical experiment.
