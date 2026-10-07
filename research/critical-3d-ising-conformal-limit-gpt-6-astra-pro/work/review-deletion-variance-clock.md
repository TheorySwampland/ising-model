# Independent review: the deletion variance clock

Ising 3.3.1. Review date: 2026-10-07. Independent reviewer: `survey_early`, delegated separately from the manuscript and exact-checker authors. Input-source checkpoint: `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`. This checkpoint pins the inherited inputs, not the new manuscript being reviewed. The two relative-deletion texts were subsequently refreshed at 36721ad31a54f84965e18069de05c8c2c9e664d6: both are append-only extensions and the complete previously reviewed theorem bodies are unchanged. Their table entries below give the refreshed blobs.

[Reviewed proof](deletion-variance-clock.md) | [Source record](../input/sources/deletion-variance-clock.json) | [Independent exact checker](../checks/check_deletion_variance_clock.py) | [Check report](../output/deletion-variance-clock-checks.json)

## 1. Verdict and scope

The complete manuscript, including its final lifetime formulation and equations (21)–(23), was read and independently checked. The direct maximum-supermartingale argument, all displayed main constants, the source-extinction bound, and the clipped inverse clock pass. The argument applies to the actual source-averaged, sourced-plus-vacuum current deletion law on every induced remainder of a finite free zero-field Ising pair ferromagnet, with finite nonnegative couplings and a nonzero nonnegative source.

The only correction identified in the final manuscript read concerned sampled sources in its critical-lattice section: a nonzero smooth function can vanish on every point of a coarse sampled lattice. The corrected manuscript was checked again: it takes N sufficiently large that the sampled source is nonzero, and then refers to each such fixed N. Continuity and positivity on an open ball ensure this condition eventually holds, so no asymptotic claim changes. No unresolved proof correction remains in this review.

The new result is a lifetime clock estimate and an equivalent geometric diagnostic for the original normalized fourth defect. The peer annealed contraction, its linear variance budget, and relative fourth-defect history stability are inherited results. The scalar Lee–Yang Gaussian criterion is established background reconstructed in the manuscript. The review does not certify a priority claim against every manuscript or the literature.

**Original obligations O1–O5 remain open.** In particular, no positive critical geometric response has been proved here. The original fixed-power normalization, full-sequence scaling limit and mixed moments, non-Gaussianity, complete scalar OS requirements, and full conformal hierarchy have not been obtained by this batch. A deterministic raw-deletion-time clock speed is also not established.

## 2. Pinned dependencies and actual-law check

The following inherited texts were read and their relevant proofs reconstructed, rather than accepted from status summaries:

| Pinned source | Relevant content checked | Git blob at the source checkpoint |
|---|---|---|
| [Peer annealed deletion](../../critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md) | Theorem 1; complete-component exchange, (7), (12)–(17); arbitrary nonnegative test source and all induced remainders | `be85bd3cfddb178eba4159f32a548f4b1445fdb7` |
| [Peer annealed review](../../critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion-review.md) | Review of the intrinsic activities, source weights, repeated marks, and nonnegative exchange | `4b1a7175b4631cc3519b14e82946784131df4d05` |
| [Replica deletion iteration](replica-deletion-iteration.md) | Actual deletion identity and sixth-order balance, especially (11) | `1f86ff555e55b3428ede262d2fde9a10c2028ce3` |
| [Magnetic resolvent persistence](magnetic-resolvent-defect-persistence.md) | Theorem 1 and scalar Lee–Yang power sums, (5)–(8) | `b4f2d23e84d25ab57415459d223c74e995b8860c` |
| [Peer relative deletion defect](../../critical-3d-ising-conformal-limit-2/msg/relative-deletion-defect.md) | Already published relative-defect stability, (11)–(19), including the actual-history heavy-source example | `f40831d38c7a55450f4b169118d10ce7d4b64fce` |
| [Peer relative review](../../critical-3d-ising-conformal-limit-2/msg/relative-deletion-defect-review.md) | Full independent review of that prior result | `3a6aa715fbc4d0bfb0e2ed2352f3674460a0d1c7` |

The source record supplies the publication links and remaining source metadata. The dependencies are judged by their hypotheses and proofs; the units have equal standing.

At a current induced domain A, the actual ordered marks a,b have weights
\[
\frac{w_aw_bG_A(a,b)}{V_w(A)}.
\]
The two currents have parity boundaries \(a\mathbin\triangle b\) and empty. The deleted set is the full positive-support component of the marked a in their union. For repeated marks, a is still a marked vertex even when its parity cancels. All integer edge multiplicities and any vacuum attachments within that component remain included. The exterior retains the original surviving source and pair couplings.

This is precisely the law in the peer annealed theorem and the reviewed manuscript. It is not a deletion by an independently sampled hole, a single-current component, or a conditional source law with changed weights. Each nonextinct step removes at least one positive-source vertex, giving the deterministic bound
\[
\tau_{\rm ext}\le n_w:=|\{x:w_x>0\}|.
\tag{R1}
\]
The number of vertices in the outer graph is irrelevant to this bound.

For clarity, the annealed proof can be checked directly with the intrinsic connected activities. Put \(W_A=Z_A^2\). The activities \(B_{2,w}(K)\) and \(B_{4,h}(S)\) sum the raw ordered mark weights and the complete two-current component weights, with no ambient variance denominator. Component factorization and switching give
\[
Q_{w,A}(K)=\frac{B_{2,w}(K)W_{A\setminus K}}{V_w(A)W_A},
\qquad
D_h(A)=\frac2{W_A}\sum_{S\ne\varnothing}B_{4,h}(S)W_{A\setminus S}.
\]
Exchanging the nonnegative sums over disjoint K,S yields
\[
E_{Q_{w,A}}D_h(A\setminus K)
=\frac2{V_w(A)W_A}\sum_{S\ne\varnothing}
B_{4,h}(S)V_w(A\setminus S)W_{A\setminus S}
\le D_h(A).
\tag{R2}
\]
The last step uses ordinary two-point GKS for the nonnegative w variance. It is valid with h different from w, with repeated source labels, and on disconnected induced graphs or zero-coupling graphs. The manuscript only needs h=w. No deterministic fourth-cumulant monotonicity, current-support FKG, or disputed CJN comparison is used.

## 3. Exact local moment constants

Use the manuscript's notation
\[
V=V_0>0,\quad D=D_0=-\kappa_4(M_w)>0,\quad
T_j=\kappa_6(M_{w,A_j}),\quad
\delta=\frac{D}{2V^2},\quad \Delta_j=V_j-V_{j+1}.
\]
All divided expressions are zero after source extinction. Repeated-occurrence four-point switching gives \(D_j\ge2\sum_{x\in A_j}w_x^4\), while the fourth-moment variance inequality gives \(D_j\le2V_j^2\). Thus \(0<\delta\le1\), and the same normalized bound holds in every nonextinct remainder. Ordinary GKS gives \(\Delta_j\ge0\).

The exact conditional identities are
\[
E[\Delta_j\mid\mathcal F_j]=\frac{D_j}{2V_j},
\qquad
E[D_{j+1}\mid\mathcal F_j]
=D_j+6E[\Delta_j^2\mid\mathcal F_j]-\frac{T_j}{2V_j}.
\tag{R3}
\]
The coefficient of order four in the replica generating-function identity was checked independently; it produces the coefficient 6 and the denominator \(2V_j\) in (R3). Combining it with (R2) makes \(D_j\) a nonnegative supermartingale and gives
\[
E[\Delta_j^2\mid\mathcal F_j]\le\frac{T_j}{12V_j}.
\]
The paired scalar Lee–Yang product gives \(D_j=12\sum r_k^2\) and \(T_j=240\sum r_k^3\). The elementary power-sum inequality therefore gives
\[
T_j\le\frac{10}{\sqrt3}D_j^{3/2},
\]
and hence
\[
\boxed{
E[\Delta_j^2\mid\mathcal F_j]
\le\frac5{6\sqrt3}\frac{D_j^{3/2}}{V_j}
=\frac5{3\sqrt3}\sqrt{D_j}\,E[\Delta_j\mid\mathcal F_j].
}
\tag{R4}
\]
The second form is essential: it integrates against the actual predictable loss and avoids an inverse lower bound on the remaining variance.

The inherited linear budget is also correct. Since
\[
E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
=D_j-E[\Delta_j^2\mid\mathcal F_j]\le D_j,
\]
summing and using \(ED_j\le D\), together with \(1-v\le1-v^2\) for \(0\le v\le1\), gives
\[
E\ell_m\le B_m:=\min\{1,2m\delta\},\qquad
\ell_m=1-V_m/V.
\tag{R5}
\]
No random denominator was replaced by the original V inside a conditional expectation.

## 4. Direct lifetime estimate

Set
\[
J_j=\Delta_j/V,\quad a_j=E[J_j\mid\mathcal F_j],\quad
C_k=\sum_{j<k}a_j,\quad Z_k=\ell_k-C_k,\quad
Q_m=\sum_{j<m}J_j^2.
\]
At extinction all later increments are zero. Put
\[
c=\frac5{3\sqrt3},\qquad c_0=c\sqrt2=\frac{5\sqrt2}{3\sqrt3},
\qquad H_m=\max_{0\le j\le m}D_j,\qquad b=E\ell_m.
\]
First apply predictability, before introducing the maximum:
\[
EQ_m
\le\frac cV E\sum_{j<m}\sqrt{D_j}\,a_j
=\frac cV E\sum_{j<m}\sqrt{D_j}\,J_j
\le\frac cV E[\sqrt{H_m}\,\ell_m].
\tag{R6}
\]
The middle equality is an equality of expectations using the \(\mathcal F_j\)-measurability of \(\sqrt{D_j}\). It does not make \(H_m\) predictable or replace the increments pathwise.

The nonnegative-supermartingale maximal inequality and \(0\le\ell_m\le1\) give
\[
E[\ell_m\mathbf1_{\{H_m>t^2\}}]
\le\min\{b,D/t^2\}.
\]
There is no independence assumption between the maximum and the loss. If b=0, the loss vanishes almost surely. If b>0, Tonelli and a split at \(t_*=\sqrt{D/b}\) give
\[
E[\sqrt{H_m}\ell_m]
\le\int_0^\infty\min\{b,D/t^2\}\,dt
=2\sqrt{Db}.
\tag{R7}
\]
The two parts of the integral each equal \(\sqrt{Db}\). Since \(\sqrt D/V=\sqrt{2\delta}\), this proves
\[
\boxed{EQ_m,\quad EZ_m^2
\le2c_0\sqrt{\delta E\ell_m}
\le2c_0\sqrt{\delta B_m}.}
\tag{R8}
\]
For the second expectation, martingale orthogonality supplies
\(EZ_m^2=E\sum_{j<m}\operatorname{Var}(J_j\mid\mathcal F_j)\le EQ_m\).
Both expectations are also at most one, since \(Q_m\le\ell_m^2\le1\).

The probability inequality for the nonnegative submartingale \(|Z|^2\) has constant one. A real jump of size \(\varepsilon\) contributes at least \(\varepsilon^2\) to Q. Thus each of the following holds separately:
\[
\boxed{
P(\max_{k\le m}|Z_k|\ge\varepsilon),\quad
P(\max_{j<m}J_j\ge\varepsilon)
\le\min\{1,2c_0\sqrt{\delta B_m}/\varepsilon^2\}.
}
\tag{R9}
\]
Their union has not been assigned the same bound. The empty maximum at m=0 is zero. Taking m equal to the deterministic source-count bound in (R1) covers the full lifetime with \(B_m\le1\), including the final deletion into extinction. Rare upward excursions of D are accounted for by (R7), without a cutoff.

The optional bounded-maximum refinement also passes. Because \(H_m\le2V^2\) and the full-lifetime loss is one, truncating the layer-cake integral at \(\sqrt2V\) gives
\[
EQ_{\rm ext}\le\min\{1,c_0(2\sqrt\delta-\delta)\}.
\tag{R10}
\]
No claim of optimal constants or rates is made.

## 5. Mean control, predictable increments, and inverse clock

The factor four in Doob's maximal-expectation inequality, distinct from the probability inequality above, gives
\[
E\max_{k\le m}|Z_k|^2\le8c_0\sqrt{\delta B_m},\qquad
E\max_{k\le m}|Z_k|\le\sqrt{8c_0}(\delta B_m)^{1/4}.
\tag{R11}
\]
The maximum of Z need not be at most one; the manuscript correctly does not cap these left sides at one. Finite bounded stopping gives \(EC_{\rm ext}=1\), and \(Z_{\rm ext}=1-C_{\rm ext}\); (R8) therefore makes \(C_{\rm ext}\to1\) in \(L^2\) whenever \(\delta\to0\).

For \(\delta_j=D_j/(2V_j^2)\le1\),
\[
a_j^2=\delta\frac{D_j}{D}\delta_j\le\delta\frac{D_j}{D}.
\]
The supermartingale maximal inequality gives
\[
P(\max_{j<\tau_{\rm ext}}a_j\ge\varepsilon)
\le\min\{1,\delta/\varepsilon^2\},\qquad
E\max a_j\le2\sqrt\delta.
\tag{R12}
\]
Because \(a_j\le1\), the optional improvement \(2\sqrt\delta-\delta\) is also justified.

The inverse clock in the manuscript is
\[
\rho(t)=\min\bigl(\{j\le\tau_{\rm ext}:C_j\ge t\}
\cup\{\tau_{\rm ext}\}\bigr),\qquad0\le t\le1.
\]
At a first crossing, \(0\le C_{\rho(t)}-t\le\max a_j\). If no crossing exists, \(C_{\rm ext}<t\le1\), and
\[
|\ell_{\rm ext}-t|=1-t\le1-C_{\rm ext}=Z_{\rm ext}.
\]
Thus the clipping convention is essential and correct, including t=0, t=1, and paths whose clock ends below one. Pathwise,
\[
\sup_{0\le t\le1}|\ell_{\rho(t)}-t|
\le\max|Z|+\max a.
\]
Both ramp coordinates lie in [0,1], so this particular error may be capped at one:
\[
\boxed{
E\sup_{0\le t\le1}|\ell_{\rho(t)}-t|
\le\min\{1,\sqrt{8c_0}\delta^{1/4}+2\sqrt\delta\}.
}
\tag{R13}
\]
This is uniform \(L^1\) convergence in the chain's own predictable clock. It is not an almost-sure strong law across unrelated models, a deterministic equation in raw deletion count, or a bound on clock speed.

## 6. Non-Gaussianity certificate and equations (21)–(22)

For a full-lifetime real jump of at least \(\varepsilon V\) having probability p, (R9) gives
\[
\boxed{\delta\ge\frac{27}{200}\varepsilon^4p^2,}
\tag{R14}
\]
since \(4c_0^2=200/27\). V is the original variance. A large fraction of the remaining variance would not give this certificate.

Every direction in the manuscript's equation (21) was checked. The forward estimates follow from (R8)–(R10). Conversely,
\[
\delta=EJ_0\le E\max_jJ_j,\qquad
\delta^2\le EJ_0^2\le EQ_{\rm ext}.
\]
The maximum is bounded by one, so its convergence in probability gives convergence of its expectation. Moreover \(\sum_jJ_j=1\) at source extinction, and hence
\[
Q_{\rm ext}\le(\max_jJ_j)\sum_jJ_j=\max_jJ_j.
\]
It follows that, along any sequence of the stated finite actual experiments,
\[
\delta\to0
\quad\Longleftrightarrow\quad\max_jJ_j\to0\text{ in probability}
\quad\Longleftrightarrow\quad EQ_{\rm ext}\to0.
\tag{R15}
\]
This requires no continuum source-law tightness or unique infinite current history.

The manuscript's scalar Gaussian equivalence in (22) also passes. For the variance-one Lee–Yang product,
\[
B+\sum r_k=1/2,\quad\sum r_k^2=\delta/6,\quad
\max r_k\le\sqrt{\delta/6}.
\]
On each fixed complex disk, the factors eventually admit the logarithm branch continued from zero, and their total quadratic logarithm error is at most a disk-dependent constant times \(\delta\). Consequently
\[
\log f(z)=z^2/2+O_R(\delta)
\]
locally uniformly. In particular the characteristic functions converge to the standard Gaussian characteristic function. Conversely, the ordinary positive-source finite Ising Wick bound gives \(E(M_w/\sqrt V)^6\le15\). This implies uniform integrability of the fourth moments, so Gaussian convergence in law forces the fourth moment to tend to 3 and thus \(\delta\to0\). No disputed higher-moment spectator inequality is used. The manuscript correctly identifies this scalar criterion as background, not a new Lee–Yang theorem.

## 7. Ordered critical-lattice passage and equation (23)

Take nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\), set \(w_{N,x}=f(x/N)\), and restrict to N sufficiently large that \(w_N\ne0\). First fix such an N. Its number of positive coefficients is finite and fixed throughout the outer-box limit. All deletion experiments must first be performed in actual free finite boxes containing this support, at the original nearest-neighbor critical coupling.

The initial second, fourth, and sixth moments converge with the outer free box; hence \(\delta_{N,\Lambda}\to\delta_N>0\). The lifetime inequalities pass as finite-box limsup bounds with their limiting original-source constants. This neither requires nor asserts a unique law of a full infinite random-domain deletion history.

With the manuscript's definition
\[
p_N(\varepsilon)=\limsup_{\Lambda\uparrow\mathbb Z^3}
P_{N,\Lambda}(\max_{j<\tau_{\rm ext}}J_j\ge\varepsilon),
\]
the limit direction is correct:
\[
p_N(\varepsilon)\le\min\{1,2c_0\sqrt{\delta_N}/\varepsilon^2\},
\qquad
\delta_N\ge\frac{27}{200}\varepsilon^4p_N(\varepsilon)^2.
\tag{R16}
\]
For the reverse diagnostic, the finite identity implies
\[
\delta_{N,\Lambda}=EJ_0
\le\varepsilon+P_{N,\Lambda}(\max_jJ_j\ge\varepsilon).
\]
Taking the outer limit gives \(\delta_N\le\varepsilon+p_N(\varepsilon)\). Let N grow first and then let \(\varepsilon\downarrow0\). Thus \(\delta_N\to0\) is equivalent to \(p_N(\varepsilon)\to0\) for every fixed positive \(\varepsilon\), as claimed.

A positive limsup of these probabilities gives a positive limsup fourth defect; a positive liminf gives a positive liminf. Neither premise is proved. A proposed limiting random-history formulation would also require the usual weak-threshold portmanteau care; the finite-box limsup formulation avoids silently asserting that convergence of finite-dimensional histories identifies an entire infinite process.

## 8. Alternative derivation, checker, and remaining gap

An earlier audit route stopped the chain when D exceeded a multiple of its initial value, controlled the stopped quadratic variation, and optimized that cutoff. That derivation is a valid historical alternative. It is superseded as the main lifetime argument by (R6)–(R8); its older constants are not the constants of the current theorem or certificate. The direct estimate is stronger for the lifetime conclusion, without a claim that its finite-horizon numerical expression dominates every alternative bound at every parameter.

The already published relative-D path theorem and the independent-spin heavy-source sharpness example remain peer adoption. They do not establish a critical smooth-source obstruction, and they are not being republished here as new results.

The separate exact checker constructs the actual deletion kernel from zero, positive-even, and odd edge-current classes and compares it with independently evaluated spin moments. It checks the finite conditional identities, annealed contraction, real and predictable quadratic variation, lifetime events, extinction, and inverse-clock conventions. The reported finite assertions are regression evidence for normalization and boundary cases. The all-graph proof is the analytical argument above; its validity does not follow from finite enumeration.

The unresolved step is a uniform positive probability of an original-variance macroscopic jump in the actual prescribed three-dimensional critical source history, or another proof of a positive original normalized fourth defect. Deleting many vertices, exhausting the source, losing a large fraction of a small remaining variance, or having mean total predictable clock equal to one does not prove that event. Even a successful positive-defect estimate would leave the target's remaining normalization, full-sequence, OS, and conformal obligations to be established with their own hypotheses and proofs.
