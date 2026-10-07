# Independent review: the physical IIC and original-source deficit interface

Written 2026-10-07, unit **Ising 3.3.1**. Review of the complete [physical-iic-deficit-interface.md](physical-iic-deficit-interface.md), Sections 1–7 and (PI1)–(PI27), at its stated research checkpoint `030e67a8e1ca0061371c8052e3cebebd818759fa`.

**Verdict: accepted within the stated finite-source and ordered-limit scope.** The exact response/deletion identities, the conditional fixed-root IIC comparison, and the sufficient growing-source criterion are correct. The manuscript does not prove a positive macroscopic fourth deficit or a probability-one original-IIC connection theorem.

| Reviewed author object | Value |
| --- | --- |
| SHA256 | `d425ff3172e94bb45d92f7eaaccb317e4985c7e0c56860e63061055665b5e62d` |
| Git blob | `4d2714ab3fabe34025249f972edcc2debc9e6768` |

The reviewer independently reconstructed the finite source contraction, component deletion, partner-escape argument, local-event limit, and finite partition criterion before reading the completed author text. Both the first manuscript and the final version were read in full. The first review requested that the ADC locator include its actual four-Ursell identity (3.11). The final text adopts that correction, makes the scaled plateau coordinates explicit, and accurately limits its statement of peer-file inspection to the relevant formulas and scope. No mathematical correction remains outstanding.

The author and reviewer exchanged these clarifications; this is separate analytical review rather than blind external refereeing. The [source record](../input/sources/physical-iic-deficit-interface.json) identifies the reproducible inputs. No new finite enumerator, fit, or simulation is used as evidence.

## 1. Finite source law and denominators

The finite assumptions are sufficient: free boundary, zero field, finite nonnegative pair couplings, and a nonzero nonnegative source. In particular, \(V\ge\sum_xw_x^2>0\). A positive source coefficient implies \(F_x\ge w_x>0\), so all roots that carry positive \(\nu_w\)-mass have the required positive denominator.

The two successive endpoint distributions have exactly the original normalization:

\[
\sum_a\pi_w^x(a)=1,
\qquad \sum_x\nu_w(x)=1,
\qquad
\nu_w(x)\pi_w^x(a)=\frac{w_xw_aG(x,a)}V.
\]

Thus (PI4) samples an ordered pair with the inherited current weight. It does not replace the partner by a uniform source site, or sample the marked component with a new bias. The component contains all positive current edges reachable from its marked root, including attached vacuum components and current multiplicities.

Zero pair normalizers carry zero endpoint weight and are omitted before division. At a root with \(F_x=0\), \(\nu_w(x)=0\) also makes omission legitimate. This covers disconnected finite graphs and zero couplings without imposing artificial positivity on every correlation.

In every deleted graph the surviving coefficients stay equal to the original \(w\). The convention in (PI5) is essential: \(F_y^{\Gamma\setminus K}=0\) if the marked \(y\) is deleted. For surviving equal endpoints, \(G_{\Gamma\setminus K}(y,y)=1\); for deleted equal endpoints the marked contribution is zero. Cancelling a parity boundary does not remove the mark.

## 2. PI6–PI11: exact cumulant contraction and repeated marks

Expanding the indexed fourth cumulant gives

\[
\kappa_4(M,M,\sigma_x,\sigma_y)
=\langle M^2\sigma_x\sigma_y\rangle
 -V G(x,y)-2F_xF_y.
\]

This proves \(\eta=2(1-R)\) with the displayed factor two. The pairing in the physical switching formula is \(xa\mid yb\), so contraction over \(a,b\) produces exactly \(\pi_w^x(a)\pi_w^y(b)\). The partners are independent conditional on the roots. Changing the pairing without its correlation factors would not prove (PI10).

The required primary identity was directly reopened in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3, (3.6), and Section 3.2, especially (3.11). Its event is connection of the two marked roots in the complete sum of two sourced currents. It permits alternating paths through components that are unmarked in either individual current.

Repeated formal marks were checked separately rather than inferred from a distinct-source statement without explanation:

- If a repetition is across the two source pairs, their common mark connects the two roots in the total current. The event has probability one, and the cumulant reduces to minus twice the displayed pair-correlation product.
- If \(a=x\) without a cross-pair repetition, the first current is sourceless but retains root \(x\). Direct spin expansion gives \(-U_4(x,x,y,b)=2G(x,y)G(x,b)\). The sourced-plus-vacuum one-hit formula evaluates the right side of (PI9) to the same quantity. The case \(b=y\) is symmetric, including the case of two repeated pairs.
- When \(x=y\), the marked connection is deterministic. Equivalently, \(\sigma_x^2=1\) gives \(C_w(x,x)=0\), hence \(R_w(x,x)=1\) and \(\eta_w(x,x)=0\).

These cases cover multiple coincidences as well. GKS and the probability representation justify the ranges in (PI11). No positive association of current support is assumed.

## 3. PI12–PI15: complete-component factorization

On nonconnection in \(P^{xa,yb}\), the marked component \(S\) contains \(x,a\) and avoids \(y,b\). The latter two marks belong to the same second-current component when distinct; when equal, avoidance of that retained mark still applies.

For one such record, every edge crossing \(S\) has count zero in both currents. Both interior experiments therefore have the same connected weight \(k_{xa,0}(S)\). Their exterior factors are respectively

\[
Z_0^{\Gamma\setminus S}Z_{y\triangle b}^{\Gamma\setminus S}
\quad\hbox{and}\quad
(Z_0^{\Gamma\setminus S})^2.
\]

Dividing by the appropriate full-graph normalizers gives precisely (PI12). The first equality is used only on the stated avoiding records; it is not asserted for records containing both \(y,b\). This restriction is also what makes a repeated target \(y=b\) harmless.

Cancelling the raw partitions gives

\[
P^{xa,yb}(x\not\leftrightarrow y)
=E^{xa,0}\!\left[
\mathbf1_{\{y,b\notin K\}}
\frac{G_{\Gamma\setminus K}(y,b)}{G_\Gamma(y,b)}
\right].
\]

This agrees with the primary deletion calculation in ADC Lemma A.1 and (A.7), both directly reopened. Multiplication by \(\pi_w^y(b)\) cancels the original \(G_\Gamma(y,b)\), and summation over surviving \(b\) gives the original-source potential divided by \(F_y^\Gamma\). Averaging the other partner gives (PI14). All sampling weights and denominators come from the undeleted graph; there is no missing exterior partition factor.

Ordinary spin domain monotonicity gives the ratio in \([0,1]\). Its zero value on \(\{y\in K\}\) yields \(R_w(x,y)\ge Q_w^x(y\in K)\). ADC Proposition A.3, (A.10), gives after the partner average

\[
Q_w^x(y\in K)=G(x,y)\frac{F_y}{F_x}.
\]

Symmetry in the cumulant exchanges the roots and proves the maximum of the two ratios in (PI15). GKS applied to the two spin products through \(y\) gives \(F_x\ge G(x,y)F_y\), confirming consistency with \(R\le1\). This finite lower bound can decay with the root separation and supplies no uniform growing-scale gain.

## 4. PI16–PI17: the source average and the first clock jump

The root contraction is exact:

\[
\sum_{x,y}\nu_w(x)\nu_w(y)R_w(x,y)
=-\frac1{2V^2}\sum_{x,y}w_xw_y
\kappa_4(M,M,\sigma_x,\sigma_y)
=\delta_w.
\]

Alternatively, averaging the killed-potential expression first over \(y\) gives

\[
\sum_y\nu_w(y)
\frac{F_y^{\Gamma\setminus K}}{F_y^\Gamma}
=\frac{V_w(\Gamma\setminus K)}V.
\]

The remaining \(x\)-mixture is exactly \(Q_w\). Thus (PI17) is the same native deletion identity used by the [source-averaged current transfer](source-averaged-current-transfer.md) and [variance clock](deletion-variance-clock.md), with the original source and original variance normalization.

The example after (PI17) has the correct constant. For \(0<d\le1\), if \(EJ_0=\delta_w\ge d\) and \(0\le J_0\le1\), then, writing \(p=P(J_0\ge d/2)\),

\[
d\le E J_0\le d/2+(1-d/2)p,
\qquad p\ge\frac{d}{2-d}.
\]

Its premise is an unproved uniform lower amplitude in the target scaling problem. The paragraph does not derive that premise from the clock theorem.

## 5. PI18–PI23: actual critical state, escape, and limit order

At fixed \(N\), the source has finite support. All spin moments and positive denominators consequently converge under the specified free outer-box exhaustion. This defines \(R_N^*\) by the displayed spin cumulant even if no global-current event limit has been separately established. Equations (PI19) assert limits of finite-current expectations; their convergence follows from the finite identities. They do not assert a conditional Gibbs law on a random infinite deleted domain.

Finite root sums also converge at fixed \(N\). The inherited source distribution therefore remains the same when (PI15)–(PI17) pass to the critical spin-defined quantities.

For partner escape, (PI20) is a genuine extra condition on a source sequence. The stated smooth plateau source satisfies it. For a fixed root \(x\), choose \(c>0\) so that \((x+z)/N\) lies in the positive plateau for every \(z\in\Lambda_{\lfloor cN\rfloor}\) and all large \(N\). Translation invariance and \(0\le G\le1\) give

\[
F_{N,x}\ge m\sum_{\Lambda_{\lfloor cN\rfloor}}G
\ge m B_{\lfloor cN\rfloor}\longrightarrow\infty.
\]

The bubble divergence is the actual critical-covariance input from Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.8, already directly read and reviewed for this continuation's [augmented-overlap result](review-augmented-iic-infinite-overlap.md). The bounded weight on any fixed finite set then proves the required escape. Neither an assumed critical exponent nor a pure-power asymptotic enters this step.

For fixed \(N,r\), the within-\(\Lambda_r\) connection event is local, and its probability is no greater than the finite physical connection probability. Taking only the outer-volume limit proves (PI21). At fixed \(r\), [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 3.1, (3.1), was directly reopened and indeed permits every manner of sending both partners to infinity, including coincident partners. Its limit is the product of the two original IIC laws.

This joint remote limit gives one finite cutoff for a fixed local event and error. The endpoint mixtures put vanishing mass on the exceptional finite cutoff by (PI20). Hence their local probabilities converge. Finally increase \(r\); every successful root connection has a finite witness path. This gives exactly

\[
q_{\rm IIC}(x,y)\le\liminf_N R_N^*(x,y),
\qquad
\limsup_N\eta_N(x,y)\le2(1-q_{\rm IIC}(x,y)).
\]

The order is outer volume first, then partner mixture at a fixed observation box, then the observation box. There is no reverse inequality or equality hidden in this passage. The possibility \(q_{\rm IIC}=1\) remains a hypothesis.

The high-dimensional scope check is valid. With a deterministic common partner \(a=b=p\), finite sourced currents connect through \(p\) with probability one. Panis Theorems 1.3–1.4, directly reopened, give positive avoidance for two adjacent-root original IICs when \(d>4\), because their formula is \(P(\text{avoid})=(2d\beta_c A)^{-1}>0\). Local convergence therefore does not preserve that global connection event in general. This does not assert avoidance in dimension three, or describe the plateau-source family as having a deterministic common partner.

## 6. PI24: the comparison is a probability statement

ADC Corollary A.2, (A.4), and its proof (A.6)–(A.7) were directly reopened. They have exactly the first direction in (PI24). The proof changes a sourceless current to a sourced current through a deleted-domain correlation ratio. It is not an inclusion of the physical union-connection event into a separately augmented-component intersection event on the same four current samples.

The second inequality is a genuine inclusion after adding the other independent vacuum to the second component. Keeping these two justifications separate is necessary: positive lower probability for four-current augmented intersection cannot be transferred backward through the first comparison. The final manuscript explicitly confines (PI24) to finite experiments and does not use local IIC convergence to infer a nonlocal analogue.

Root connection is not a tail event merely because the roots connect to infinity. Adding two current units along a finite path preserves parity and can change their connection. The discussion of a separate total-end-count tail law therefore does not prove a zero-one law for this root event, nor does it claim that a probability-one result is impossible by other methods.

## 7. Peer formulas, provenance, and the sufficient growing-source criterion

The following relevant passages were read through the GitHub connector at the exact checkpoint `030e67a8e1ca0061371c8052e3cebebd818759fa`:

| Peer file | Blob | Checked role |
| --- | --- | --- |
| [native-pairing.md](../../critical-3d-ising-conformal-limit-2/msg/native-pairing.md) | `9686faa3fef15cace6315cd5a62e7932700eb72d` | Finite fiber injection, formal repeated labels, raw partition factors, and source contraction (7)–(8). The \(2/3\) comparison concerns individual odd components after the full source average. |
| [single-current-occupancy.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-current-occupancy.md) | `a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9` | Section 6: the branch-tree even-current calculation gives ratio \((1+\operatorname{sech}K)^{-m}\). It excludes a graph-uniform positive augmentation comparison, not a theorem using the complete critical lattice. |
| [iic-end-dichotomy.md](../../critical-3d-ising-conformal-limit/work/iic-end-dichotomy.md) | `bb9ca02faf8babc324f5ff417f4cf4e2437d9f71` | Its hypothesis (H), law definition, tail-law passage (4), and avoidance implication (5)–(6). The asserted end-count dichotomy is conditional and does not select its one-end branch. |
| [deletion-transfer.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/deletion-transfer.md) | `b66744db36854cf9c1e79ea23b843d9969c9b0c5` | The response definition (3.1), (5.1)–(5.2), and the sufficient heat-kernel/fractional estimates in Sections 5–6. Its \(\eta_N\) has exactly the normalization in the reviewed manuscript; its uniform response hypothesis remains unproved. |

The finite pairing normalization and tree calculation were reconstructed. The end-structure and fractional-response files are used here to check the author's stated distinctions and hypotheses; this review does not recertify every theorem in those files or import their unrelated results into (PI1)–(PI27).

The new elementary sufficient criterion (PI26)–(PI27) passes independently. The root law is supported precisely on positive source sites. A source cube of size proportional to \(N\) can be partitioned into a bounded number of lattice cubes whose diameters are at most \(\varepsilon N\). If their masses are \(a_i\), Cauchy–Schwarz gives \(\sum_i a_i^2\ge1/m_{R,\varepsilon}\). Dropping cross-box pairs uses only \(R_N^*\ge0\), so

\[
\delta_N\ge c\sum_i a_i^2\ge c/m_{R,\varepsilon}.
\]

The hypothesis includes the diagonal and all relevant nearby pairs; diagonal response one is consistent with it. No limiting density or nonconcentration assumption on \(\nu_N\) is needed. A uniform positive-exponent bound for \(\eta_N\) implies this criterion by choosing a fixed sufficiently small \(\varepsilon\), but the manuscript does not prove such a bound.

## 8. Final assessment

The complete adopted text, including every formula (PI1)–(PI27), is accepted. The substantive result is an exact interface between the original root-biased response, physical two-current nonconnection, the killed source potential, and the original fourth deficit. It also supplies a rigorously ordered conditional IIC comparison and a transparent sufficient criterion for a positive source-averaged loss.

Fixed roots in (PI23) cannot be replaced by roots separated by order \(N\) in (PI26). The changing root distribution cannot be averaged using pointwise convergence alone. The fixed-root augmented infinite-overlap result supplies neither this uniformity nor a lower transfer to the physical two-current law.

No original obligation O1–O5 is closed by the interface note. The positive fourth-deficit amplitude for a prescribed smooth critical source remains unproved, as do the required fixed-power normalization, full field and mixed-moment convergence, the complete target OS/Euclidean/clustering properties, and conformal covariance. The current review preserves those boundaries and the exact original source throughout.
