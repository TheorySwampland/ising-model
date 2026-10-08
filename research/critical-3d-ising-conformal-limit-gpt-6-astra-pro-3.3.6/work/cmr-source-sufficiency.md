# The CMR refinement and sufficient geometry for the original source

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Author: root. This note connects the already proved original current source to the classical Chayes–Machta–Redner representation. The red/blue construction and its finite graph counting law are inherited. The contribution here is the unchanged source law, its exact sufficient observation, the fixed-sign geometric projection, and the actual critical/summable extension. The complete scaling-limit problem remains open.

## 1. Fixed source and retained experiment

Use a finite free zero-field Ising graph with finite ferromagnetic couplings \(J_e\ge0\). These couplings include inverse temperature. Write
\[
Z_J=\sum_\sigma\exp\!\left(\sum_eJ_e\sigma_u\sigma_v\right),
\quad
X=\sum_xw_x\sigma_x,\quad C=EX^2,\quad
\delta=\frac{3C^2-EX^4}{2C^2},
\tag{CMR1}
\]
for nonzero \(w\ge0\). The ordered physical source marks have weights \(w_xw_yG_J(x,y)/C\), including \(x=y\). There is one original pair-sourced current and one independent original vacuum current, each at \(J\). Their positive union is \(N\), its marked component is \(K\), and all its components, including isolates, receive independent fair overlap signs \(q\). Let \(S=q_K\).

The [current-color theorem](current-color-source.md) and [FK completion](current-fk-completion.md) identify this exact source after the stated Bernoulli augmentation. Its allocation/FK output against the actual two-replica base law \(\mathcal B\) has densities
\[
\rho(\Omega)=\frac1C\sum_D W_D^2,\qquad
\rho_\pm(q,\Omega)=\frac2C\sum_{D:q_D=\pm1}W_D^2,
\qquad W_D=\sum_{x\in D}w_x.
\tag{CMR2}
\]
Here \(D\) ranges over complete \(\Omega\)-components, and \(K\subseteq D\) for the blue component containing either physical source mark. The sign \(S\) is fair before observing the output. The unforced source has density \(\rho\), and its conditioning on \(S=\pm1\) has density \(\rho_\pm\).

These are inputs at their separately reviewed scope. No new integer current is introduced below.

## 2. Classical red/blue augmentation, with its actual normalization

The base law retains independent original spin replicas \(\sigma,\tau\), with \(q=\sigma\tau\). Conditional on them, a blue edge can be present precisely when both replicas satisfy that edge, with probability \(1-e^{-4J_e}\). This blue graph is the very same \(\Omega\) already used above: given \(q\), it is the Edwards–Sokal graph at coupling \(2J\) on agreement edges.

Append independent coins that create a red graph \(R\) on disagreement edges:
\[
\mathbb P(e\in R\mid q,\Omega)
=(1-e^{-2J_e})\,\mathbf1_{\{q_uq_v=-1\}}.
\tag{CMR3}
\]
Edges are conditionally independent; blue and red edges are disjoint by eligibility. Call the resulting base law \(\mathcal B^\sharp\). The same normalized kernel is appended to the original source experiment. Neither its currents nor its original mark distribution changes.

For explicit comparison with the classical formula, put \(b_e=e^{4J_e}-1\), \(r_e=e^{2J_e}-1\). The elementary edge identity is
\[
e^{J_e(\sigma_u\sigma_v+\tau_u\tau_v)}
=e^{-2J_e}\left[
1+b_e\mathbf1_{\{\sigma_u\sigma_v=\tau_u\tau_v=1\}}
+r_e\mathbf1_{\{q_uq_v=-1\}}\right].
\tag{CMR4}
\]
The three cases have weights \(e^{2J_e},1,e^{-2J_e}\), respectively. This proves the normalized coin rules, including the closed-edge weights.

Let \(\mathcal G=(\Omega,R)\), let \(k_b(\mathcal G)\) count blue components and \(k_g(\mathcal G)\) count components connected by blue or red edges. A graph pair is compatible exactly when every occupied cycle contains an even number of red edges. Denote this indicator by \(\mathbf1_{\rm comp}\). Its exact finite free-graph marginal is
\[
\mathcal B^\sharp_{\mathcal G}(\Omega,R)
=\frac{e^{-2\sum_eJ_e}}{Z_J^2}
\left(\prod_{e\in\Omega}b_e\right)
\left(\prod_{e\in R}r_e\right)
\mathbf1_{\rm comp}\,2^{k_b(\mathcal G)+k_g(\mathcal G)}.
\tag{CMR5}
\]
To count the spins, choose one overlap orientation on every grey component. Blue edges preserve \(q\), red edges reverse it, and the cycle condition is precisely consistency of those constraints. This gives \(2^{k_g}\) choices. Then choose the first spin independently on each blue component, giving \(2^{k_b}\) choices; the second spin is fixed by \(q\sigma\). Summing (CMR4) over all edge states proves that the total normalizer is exactly \(Z_J^2\), with the displayed common edge factor.

Equation (CMR5) and this representation are the established CMR formula, not a new coupling. The primary source's zero-field equations (5)–(11), especially (9), and its explicit coin rules were read in full. The proof is repeated here only to fix the marginal and normalization used by the original source.

## 3. The unforced source has a sufficient blue observation

Appending the same normalized kernel to two measures preserves their Radon–Nikodym density. Thus, on the complete \((q,\Omega,R)\) observation,
\[
\frac{d\mathcal Q^\sharp_{\rm obs}}{d\mathcal B^\sharp}
=\rho(\Omega).
\tag{CMR6}
\]
In particular the blue graph alone is a sufficient observation for discriminating the unforced observed source from the base law: all further conditional kernels given \(\Omega\) are unchanged. With actual disintegrations,
\[
\mathcal Q^\sharp_{\rm obs}(dq,dR\mid\Omega)
=\mathcal B^\sharp(dq,dR\mid\Omega)
\quad\text{for }\rho\,\mathcal B_\Omega\text{-almost every }\Omega.
\tag{CMR7}
\]
This statement remains true after projecting to the uncolored pair \(\mathcal G\), or retaining all \(q\) as well. In particular
\[
\begin{aligned}
D(\mathcal Q^\sharp_{\rm obs}\Vert\mathcal B^\sharp)
&=D(\rho\,\mathcal B^\sharp_{\mathcal G}
          \Vert\mathcal B^\sharp_{\mathcal G})\\
&=D(\rho\,\mathcal B_\Omega\Vert\mathcal B_\Omega)
\le\log(2-\delta)\le\log2.
\end{aligned}
\tag{CMR8}
\]
The last inequality is the [separately reviewed two-replica projection](fk-source-information-sharpening.md). Its \(2-\delta\) second-moment bound, \(k!\) moment bounds, and \((1-\lambda)^{-1}\) exponential bound apply to the same density under all these displayed base measures, since its distribution is unchanged.

This sufficiency concerns the unforced source comparison after hiding the integer currents and the source marks. It does not make the currents or marks free to reveal. It also does not say that the conditional edge information after first observing only \(q\) is zero: that is a different order of observation, and the earlier entropy chain retains precisely that nonnegative term.

For clarity, the original marks themselves have the following exact posterior once \(\mathcal G\) is known:
\[
\mathcal Q^\sharp(x,y\mid\mathcal G)
=\frac{w_xw_y\mathbf1_{\{x\leftrightarrow y\text{ in }\Omega\}}}
       {\sum_DW_D^2}.
\tag{CMR9}
\]
This follows directly from the retained source-output identity
\(w_xw_yC^{-1}\mathbf1_{\{x\leftrightarrow y\}}\mathcal B(dq,d\Omega)\)
and the common red kernel. Hence one chooses a blue component with probability proportional to \(W_D^2\), followed by two independent ordered source weights within it. Diagonal labels remain present. This posterior description is not an entropy estimate for the enlarged marked record.

## 4. Fixing the marked sign leaves uncolored geometry unchanged

Define
\[
\eta(q,\Omega)=\frac1C\sum_Dq_DW_D^2,\qquad
\rho_\pm=\rho\pm\eta,\qquad |\eta|\le\rho.
\tag{CMR10}
\]
The base joint law is invariant under \(q\mapsto-q\) with \(\Omega,R\) fixed. In finite volume this follows from \(\tau\mapsto-\tau\) in the two-replica experiment, or from reversing all grey overlap orientations in (CMR5). The red eligibility rule and both geometric graphs are unchanged, while \(\eta\) changes sign. Therefore
\[
E_{\mathcal B^\sharp}(\eta\mid\mathcal G)=0.
\tag{CMR11}
\]
The fixed-sign output densities \(\rho_\pm\) retain the same form after red augmentation. Their projection onto \(\mathcal G\) is consequently \(\rho\). Thus
\[
\mathcal L_{\mathcal Q^\sharp}(\mathcal G\mid S=+1)
=\mathcal L_{\mathcal Q^\sharp}(\mathcal G\mid S=-1)
=\rho\,\mathcal B^\sharp_{\mathcal G}.
\tag{CMR12}
\]
The sign \(S\) and the complete uncolored red/blue geometry are independent under the unforced source. The \(\log2\) information bound in (CMR8) therefore also applies to this geometric projection of either fixed-sign source. It is not assigned to its full colored output.

The sign is informative once allocation labels are observed. Its exact posterior under the unforced source is
\[
E_{\mathcal Q^\sharp}(S\mid q,\mathcal G)
=\frac{\eta(q,\Omega)}{\rho(\Omega)}.
\tag{CMR13}
\]
It does not depend on the red graph once \(q,\Omega\) are given. In particular
\[
I_{\mathcal Q^\sharp}(S;\mathcal G)=0,\qquad
I_{\mathcal Q^\sharp}(S;q,\mathcal G)
=I_{\mathcal Q^\sharp}(S;q,\Omega)\le\log2.
\tag{CMR14}
\]
The second equality is conditional independence of the appended red kernel from \(S\) given \(q,\Omega\). Neither equation licenses independent fair \(q\)-signs on separate blue components after only \(\Omega\) is fixed. The finite fair choices are on grey components after both colored edge sets are fixed.

## 5. Actual critical state and fixed summable sources

Now use the prescribed critical free state on \(\mathbb Z^3\). The [FK completion](current-fk-completion.md) has already identified the actual original current experiment and its allocation/FK output, including complete blue root components and fixed nonnegative summable sources. Append to each actual law the countable product kernel (CMR3). This kernel depends only on local allocation values and independent coins, so it is a well-defined normalized kernel on the full countable edge space.

Equation (CMR6) follows by integrating a bounded measurable test function against this common kernel. It therefore holds on the full infinite observation without any claim that grey components are finite. The conditional statements (CMR7) and entropy equalities (CMR8) are ordinary disintegrations of these actual standard Borel probability spaces.

The global flip symmetry also holds directly in the actual source/base construction and preserves every red and blue edge. Testing against bounded geometry functions proves (CMR11); hence (CMR12)–(CMR14) pass without assigning independent orientations to infinite grey components. No uniqueness, free-boundary identification, or nonpercolation theorem for the infinite grey graph is being assumed.

For a finite source first, local spin/coin convergence is enough for every new red cylinder. Its conditional expectation is a bounded function of the original allocation/FK cylinder, so the already established finite-volume source-output identification passes it. Monotone class then identifies the complete augmented law. Global blue connectivity and its source numerator are justified by the input's complete blue root-component convergence; they are not inferred from red cylinder convergence.

For a fixed nonnegative \(\ell^1\) source, the same-background source truncation has omitted mark probability \(1-C_A/C\). The appended normalized red kernel contracts total variation, so it cannot increase that error. Equivalently, retaining both marks in \(A\) still gives precisely the truncated source experiment; when marks are retained in the observed record this gives the same exact total-variation error. The uniform source-numerator bound and the fixed positive denominator supplied in the input pass (CMR2), (CMR6), and (CMR9). The moment and entropy statements use the same bounded density at this fixed source.

Thus the full Gaussian smearing is included at each fixed real scale. Taking that scale to infinity remains a separate step. Finite free-volume counting (CMR5) is not asserted as an infinite product of partition factors, and no global grey-component total-variation convergence is claimed.

## 6. Consequence for the research direction

The current augmentation in this unit has a precise classical blue marginal. Its red refinement exposes the parity constraint that correlates allocation signs. It preserves the source's complete geometric likelihood and consumes no additional source information once the blue graph is observed.

At the same time, a query using only the uncolored geometry cannot predict the marked sign \(S\): its information is exactly zero. This distinguishes geometric source detection, whose likelihood is \(\rho\), from the sign discrimination appearing in the physical fourth-deficit identity. Adding red connections does not provide a nonnegative loss contribution or reverse the original-current/FK containment. A quantitative control of the original common even mode or an original spatial response is still required.

## 7. Primary source and review status

L. Chayes, J. Machta and O. Redner, *Graphical Representations for Ising Systems in External Fields*, Journal of Statistical Physics 93 (1998), 17–32, [arXiv:cond-mat/9806312v1](https://arxiv.org/pdf/cond-mat/9806312v1). The zero-field section, equations (5)–(11), their spin/bond summation and the coin rules on printed pages 4–6 were inspected. Equation (9) is the finite free-graph formula used in (CMR5). The paper also distinguishes blue and grey connections; its discussion of possible grey percolation is one reason no grey finiteness is inferred here.

A targeted cross-check also read the representation section of J. Machta, C. M. Newman and D. L. Stein, *The Percolation Signature of the Spin Glass Transition*, [arXiv:0707.0073v1](https://arxiv.org/html/0707.0073v1). It distinguishes CMR blue occupation from the intersection of two independent FK bond sets. No spin-glass phase statement or percolation estimate from that work is an input here.

The CMR literature was located after the new quotient-color and fourth-geometry developments began. Its identification is recorded as subsequent provenance rather than retroactively claimed as their initial inspiration. The source-current mixture, moment ceiling and critical component completion are inherited from this unit's separately reviewed proofs. The endpoint-bridge contributor completed a full nonparticipant review of mathematical freeze SHA-256 8882be6ef6d28c37598dcaed0b82d87fde98129c40b1a64ec75274d3700d41cf, independently reconstructing (CMR1)–(CMR14), the primary representation, exact observation and normalization, and the actual critical and fixed summable-source scope. The verdict is **PASS**, with no mathematical revision. The [complete review](../msg/cmr-source-sufficiency-review.md) records the proof and limitations checked. This final paragraph only updates review provenance.
