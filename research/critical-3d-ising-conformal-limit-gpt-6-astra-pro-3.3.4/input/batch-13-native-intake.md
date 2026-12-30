# Bounded late intake: self-source total-odd occupation

Date: 2026-10-08 UTC. Author: native13, Ising 3.3.4 batch 13. Requested scope: completely read the one late author/review pair, reconstruct the source and conditioning interfaces, and decide whether it supplies an original-probability input for the frozen native-gate theorem or strengthens its PC1. This is a bounded intake, not a new exploration batch or a new all-input proof certification. No frozen manuscript is edited.

**Conclusion:** the late result is useful conditional local structure and conditional total-odd occupation. It does not presently give the original pre-reserve positive event needed by the native-gate criterion and does not strengthen PC1. Its odd set is the total parity inside the marked complete collision component, with all its odd pieces; it is neither the first current's marked odd component nor the union of all odd supports throughout the lattice.

## 1. Exact new source pair and actual reading

The only new remote mathematical files opened for this intake were the following pair at commit **26ebc3e8e93ce3faa28c11520a2e28e4aba868c7**, complete tree **6ec83cf6e6d01aa934d2c44a650fbce18c035067**, from the supplied late metadata. Both were fetched using the GitHub plugin, saved in new scratch caches, and checked against that exact tree.

| Source | Bytes / LF | Git blob | SHA-256 |
| --- | --- | --- | --- |
| [self-source-total-odd-occupation.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/self-source-total-odd-occupation.md) | 24,186 / 294 | fe5f9d83bfc8a0b9c00ec1a26f246e1ae544a701 | 34c099a14521cb9250e3de4ddf7e611354c96a01b5b11b690a316c31a300ed3a |
| [review-self-source-total-odd-occupation.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-self-source-total-odd-occupation.md) | 26,673 / 157 | 1f2297b7141cc00c62cf14e2529075b89bf0fc63 | 3bf72571c3657a8a432d8f4cd7b31a5cc92d54ba27fc3dd6c4500a4f3771aae4 |

**Complete reading:** all author sections 1–8, all SO1–SO22 displays, every limitation and source/provenance paragraph; all review sections 1–9, including its upstream reading scopes and canonical binding statement. The first combined tool display was truncated; the author ending was reread and the entire review was displayed again without truncation. No omitted text is counted as read.

The reviewer is branch_energy_audit, distinct from author frontier_intake; the main also discloses the coordinating investigator's development contribution. The review's canonical identity agrees exactly with the actual main fetched here. Its reported raw-to-canonical two-paragraph transformation was read, but the raw object and binding object were not separately fetched in this intake, so that transformation is not independently certified here.

The nine upstream sources in SO section 8, their primary-paper chains, and the other new late-tree manuscripts were not freshly opened. The reconstruction below retains, rather than reaudits, the stated OC core-occupation input, the SV/CPB fixed-source localization, the FSS coupling threshold, and the susceptibility/infrared inputs. The earlier native13 reading of EC does not turn this intake into a new full primary-source audit.

## 2. Which law and which odd set are actually controlled

SO fixes one compact nonnegative smooth profile \(f\) and \(f_R(x)=f(x/R)\), on every sufficiently large real \(R\). It uses the original two-current endpoint density
\[
 Q_R^f(a,b,c,d)
 =\frac{f_R(a)f_R(b)f_R(c)f_R(d)G(a,b)G(c,d)}
 {V_f^2}.
\]
Conditional on those marks, the two currents are independent with boundaries \(a\mathbin\triangle b\) and \(c\mathbin\triangle d\). The collision event \(E_4\) requires the four physical marked locations to lie in one complete positive-union component \(K\). Physical occurrences survive parity cancellation and coincidence. The occupation theorem is under
\[
 \widehat Q_R^f=Q_R^f(\,\cdot\mid E_4),\qquad
 Q_R^f(E_4)=\delta_R^f=\frac{D_f}{2V_f^2}.
 \tag{LI1}
\]

Let \(\eta_i=\{e:n_{i,e}\ {\rm odd}\}\). The total odd edges in the whole graph are \(\eta_1\triangle\eta_2\); SO restricts them to \(K\) and counts their incident vertices:
\[
 B_\oplus=(\eta_1\triangle\eta_2)\cap E(K),\qquad
 Z_R=|\mathcal B_K\cap U_R|.
 \tag{LI2}
\]
An odd cycle in either current can contribute even if it carries no physical source. If attached to \(K\) through occupied even edges, it contributes to LI2. Odd supports in other complete union components are not counted.

This differs from the native first-current observer
\[
 S_1=\operatorname{Comp}_{\eta_1}(a),
\]
and from the forced odd union \(O_\cup=\eta_1\cup\eta_2\) used in the native reserve construction. There is the edge inclusion \(B_\oplus\subset O_\cup\cap E(K)\), but no lower assignment of its mass to \(S_1\).

A finite legal configuration already separates the sets: take a sourced odd path from \(a\) to \(b\), a separate sourceless odd cycle in that same current, and attach the cycle by a positive even edge. Connect the second sourced path to the full union by positive even edges. The closed cycle enlarges \(B_\oplus\) in the joined \(K\) while remaining outside the first current's marked odd component. The even connectors can each have bounded size. This is a deterministic distinction between observables, not an assertion about a typical critical configuration or a counterexample to SO.

The SO positive-core window contains source support; it is not a source-excluding annulus. Representatives are chosen one per local even component, not by tracing the marked odd path or selecting the macroscopic endpoint event used in native PC23–PC26. The repeated-mark empty-odd case is retained explicitly by SO16's additive indicator.

## 3. Internal reconstruction and the two distinct parity conditionings

The following calculations were independently reconstructed from the complete texts.

**Original/auxiliary normalizers.** The auxiliary tuple density is \(\prod_i f_R(x_i)g_S/M_{4,H}\), with \(S=\triangle_i\{x_i\}\), followed by sources \((S,\varnothing)\). For a fixed total multigraph \(k\), feasible first-color assignments number
\[
 2^{|k|-|V(H)|+c(k)}.
\]
On \(E_4\), each original source pair is feasible in every support component, including every repeated/cancelled-mark case. The endpoint factors cancel the current normalizers. Hence the total-current laws conditioned on \(E_4\) agree, while their joining probabilities retain the different denominators
\[
 Q_H^f(E_4)=\frac{D_H}{2V_H^2},\qquad
 P_{{\rm aux},H}(E_4)=\frac{D_H}{2M_{4,H}}.
 \tag{LI3}
\]
The all-equal diagonal gives \(D_H\ge2\sum f_R^4\ge cR^3\), and \(M_{4,H}\le W_R^4\le CR^{12}\). Thus \(2M_{4,H}/D_H\le CR^9\), exactly the cost used in SO10/SO14. It is a polynomial conditioning cost, not a positive Binder amplitude.

**Conditional even support.** In the auxiliary experiment SO conditions on the single total parity \(b=k\bmod2\). After summing color allocations and integer counts, the extra positive-even support has weight
\[
 2^{c(B\cup\omega)}\prod_{e\in\omega}
     [\cosh(2\beta_c)-1].
 \tag{LI4}
\]
Its full edge conditionals are \(v/(1+v)\) and \(v/(2+v)\). Given the retained analytic input \(\beta_c\le95/288<1/3\), the elementary series estimate \(\cosh(2/3)\le16/13\) gives \(p_{\rm ev}\le3/16\). The later branching mean is \(5(3/16)<1\). With \(s=16/15\), \(1-p+ps=81/80\), the exact exponential bound gives the displayed \(2e^{-n/500}\) tail. This reconstruction assumes the stated FSS threshold; the primary FSS theorem was not reopened.

The native reserve construction conditions instead on **both original parities** \((\eta_1,\eta_2)\). Their union is forced. Only double-even edges are resampled independently with \(p=\tanh^2\beta_c\), then split into \(p_0=p/2\) and \(q=p/(2-p)\). A positive-even total edge in SO can include a double-odd edge, which is already forced in the native base. Therefore LI4's even graph is neither the native base graph nor its reserve graph. These conditional support laws cannot be substituted for one another.

**Local assignment and mean.** Dividing the unconditioned auxiliary tail by LI3's joining probability gives \(CR^9e^{-n/500}\). The local window has \(O(R^3)\) roots. With \(L_R=\lceil10000\log R\rceil\), the failure probability is \(CR^{-8}\); multiplying by the deterministic local volume gives the entire discarded expectation \(CR^{-5}\). On the good event, each even component meeting the window has at most \(L_R\) vertices and has an odd-edge endpoint unless the entire joined odd graph is empty. Distinct even components give distinct representatives within \(U_R\). Consequently
\[
 Z_R\ge
 \frac{|K\cap\Omega_R|\mathbf1_{\mathcal G}}{L_R}
 -\mathbf1_{\{B_\oplus=\varnothing\}}
\]
after the representative comparison. Using the retained OC conditional core mean and absorbing the subtractive one with \(\chi_R\ge cR^{4/3}\) gives
\[
 c\frac{\chi_R}{\log R}\le E_{\widehat Q_R^f}Z_R\le C\chi_R.
 \tag{LI5}
\]
The upper side follows from SO20, \(q_R\ge0\), \(\sum f_Rq_R=D_f\), and the infinite-state potential bound \(F_R\le C\chi_R\) on source support. No second moment is supplied. The bubble ratio in SO21 divides this conditional mean by a deterministic bubble; it does not become a capacity, meeting probability or original native mass.

**Limit order.** SO uses the retained bounded local source tilts and two-vacuum localization at fixed source sets. It refines the complete finite marked-component record to total categories \(0,\ {\rm positive\ even},\ {\rm odd}\), whose countable atom laws converge in total variation. At fixed \(R\), compact support leaves finitely many endpoint tuples. Conditioning is then at the fixed positive \(\delta_R^f\), before varying \(R\). That is sufficient for the local bounded observers and full even-component event used there. No source-uniform escape rate or simultaneous volume/scale limit is asserted. The localization input remains an adopted upstream theorem in this intake.

## 4. Why the native positive-event certificate is still missing

The frozen gate criterion needs an event \(A\) measurable in the original pre-reserve base, with an original probability bounded below and an integrable gate log cost:
\[
 Q_{\rm base}(A)\ge\eta>0,\qquad
 E_{\rm base}[\Lambda\mid A]\le K<\infty.
 \tag{LI6}
\]
SO supplies neither part.

The global XOR parity in LI2 is known when both native parities are known. However, its restriction to the complete joined component \(K\), the joining event itself, and the positive-even component sizes depend on the completed support, including reserve edges. Their good-event or occupation assertion under \(\widehat Q_R^f\) is not a pre-reserve assertion about LI6.

Returning exactly to the original law gives only
\[
 E_{Q_R^f}[\mathbf1_{E_4} Z_R]
 =\delta_R^f E_{\widehat Q_R^f}Z_R
 \ge c\,\delta_R^f\frac{\chi_R}{\log R},
 \tag{LI7}
\]
and
\[
 Q_R^f(E_4\cap\mathcal G)
 \ge\delta_R^f(1-CR^{-8}).
 \tag{LI8}
\]
These retain the unknown collision probability. They are not an original-probability lower input independent of \(\delta_R^f\). Restricting attention to successful reserve realizations would presuppose the connection event that LI6 is meant to establish.

There is also a precise mean-to-probability gap. Here \(0\le Z_R\le|U_R|\le CR^3\). From LI5 alone, a generic threshold argument gives only
\[
 \widehat Q_R^f\!\left\{
 Z_R\ge c'\frac{\chi_R}{\log R}\right\}
 \ge c''\frac{\chi_R}{R^3\log R},
 \tag{LI9}
\]
with suitably fixed positive constants. Multiplying by \(\delta_R^f\) gives the corresponding original-law joint event. The certified lower bound in LI9 tends to zero under \(\chi_R\le CR^2\); this does not assert that the actual probability tends to zero. An abstract variable equal to \(M\asymp R^3\) with probability \(a/M\), and zero otherwise, with \(a\asymp\chi_R/\log R\), satisfies the mean and deterministic-volume bounds while having exactly such a vanishing positive tail. This is a sharp logical obstruction to deriving a constant quantile from those moments alone, not an Ising counterexample.

Finally, a large total-odd count alone does not bound the number of necessary connections between its pieces or their aggregate reserve failure cost. Closed odd cycles can contribute to occupation without controlling a separating gate. SO's bounded even components still permit many separate connections in series, and its conditional joining law already knows those connections succeeded.

## 5. Consequence for PC1 and a finite stopping point

The frozen PC1 is for the full Gaussian profile \(w_R(x)=e^{-|x|^2/(2R^2)}\) on one retained SQ sequence. SO's stated theorem uses a fixed compact smooth \(f\), on all large real scales. No Gaussian-source adaptation, comparison between their standardized fourth defects, or replacement of their endpoint mixture has been adopted in this intake. Even if such a source extension were established, LI7–LI9 and the marked-component distinction would remain.

In particular, the conditional total-odd mean cannot be inserted as the original first-current mean in the native mean/bubble bridge, or as a mass on the native marked path in PC22. That substitution would change both the observer and the probability law. No term in SO1–SO22 presently improves the original \(\delta_R\ge cR^{-1/2}\) conclusion of native PC1.

The finite continuation value is the following: the result controls positive-even attachments near a positive source core, in the actual self-source collision law and with repeated marks retained. It could assist a later proof that separately establishes source-carrying odd occupation and the required original-law positive base event or gate-cost estimate. Those additional inputs are absent here. This intake stops at that interface; it does not open a new line of speculative estimates.

The companion JSON records both source identities, exact reading/reconstruction scopes and the unchanged frozen manuscripts. No simulation, extra upstream fetch, commit, Forum action or modification of an existing manuscript was performed.

