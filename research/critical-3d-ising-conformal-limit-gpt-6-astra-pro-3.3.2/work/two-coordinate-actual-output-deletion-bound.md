# A two-coordinate actual-output deletion bound

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's occupied-proof investigator. The author derived the exact two-coordinate output calculation after reading the already published PG obstruction. The coordinating investigator supplied the PG source and requested a separate complete statement covering all deletion patterns, zero rates and the finite-observer boundary. These are author-side roles, not an independent review. This note does not alter the frozen PN or GE manuscripts. The canonical links the [complete nonauthor review](review-two-coordinate-actual-output-deletion-bound.md), which found no required mathematical or scope correction. That reviewer's earlier PG/EH authorship is disclosed separately from this new TO review.

For at most two observed spins, every zero-field marginal is determined by its pair correlation. That fact gives a dimension-specific but actual Ising-output estimate:
Xi_C(t)-1 <= (t^2/2) exp(3t(q_1+q_2)/2) Gamma_C(0).
It includes zero, one and two erased observation coordinates. Under the usual covariance operator normalization Lambda<=1, the coefficient is at most (t^2/2)e^{3t}. In particular the true output average in PG tends to zero with its zero-field covariance loss, despite PG's failure of a pointwise field comparison. This is not a many-coordinate theorem or a new positive-time critical budget.

## 1. Original and deleted observations

Let H be a finite free zero-field ferromagnetic Ising graph with finite couplings, C any deterministic deleted vertex set, and A=H\C its actual induced free graph. Observe a set I of at most two distinct vertices, using finite rates q_i>=0. For |I|=2 label the vertices 1,2 and set Q=q_1+q_2. The original output is
\[
 Y_i=\sqrt{tq_i}\,\sigma_i+Z_i,\qquad i\in I,\quad t\ge0,
 \qquad Z_i\ \hbox{independent standard Gaussian}.
 \tag{TO1}
\]
The alternative output uses the actual A spin law with the same surviving rates and independent pure standard noise at coordinates in C. Deleted signals are ZERO, not new fair-spin signals. Denote the actual original and alternative densities by p_H and p_A^0, and put
\[
 \Xi_C(t)=\int\frac{(p_A^0)^2}{p_H},\qquad
 \Xi_C(t)-1=\int\frac{(p_A^0-p_H)^2}{p_H}.
 \tag{TO2}
\]
The second equality follows from normalization of the two densities. All finite mixtures are strictly positive, so these integrals are well defined; the estimates below in particular prove finiteness. Integrals on an empty coordinate set equal one.

At zero field define
\[
 S_{ij}=\sqrt{q_iq_j}\,G_H(i,j),\qquad
 T_{ij}=\sqrt{q_iq_j}\,G_A(i,j),\qquad
 \Gamma_C(0)=\operatorname{Tr}(S-T)^2,\qquad
 \Lambda=\|S\|_{\rm op}.
 \tag{TO3}
\]
Every covariance entry with a deleted coordinate is zero in T. No positive-semidefinite assumption about S-T is made. When both coordinates survive, write g=G_H(1,2) and g_A=G_A(1,2); if one is deleted, only g is needed. The original global spin-flip symmetry gives each one-spin marginal probability 1/2, and for two observed spins
P(++ )=P(-- )=(1+g)/4 and P(+-)=P(-+)=(1-g)/4. The remaining spins, loops and deleted vertices enter this marginal only through g.

## 2. A paid denominator and an exact reference integral

For one coordinate with x=tq define two functions
\[
 P_q(y)=\varphi(y)e^{-x/2}\cosh(\sqrt x\,y),\qquad
 O_q(y)=\varphi(y)e^{-x/2}\sinh(\sqrt x\,y),
 \tag{TO4}
\]
where phi is standard Gaussian density. P_q is the normalized fair-spin channel density; O_q is an odd signed function with integral zero. At q=0 they are respectively phi and zero. Under the reference inner product <f,g>_phi=int fg/phi, Gaussian integration gives exactly
\[
 \begin{gathered}
 \langle P_q,P_q\rangle_\varphi=\cosh x,\qquad
 \langle O_q,O_q\rangle_\varphi=\sinh x,\qquad
 \langle P_q,O_q\rangle_\varphi=0,\\
 \langle\varphi,P_q\rangle_\varphi=1,\qquad
 \langle\varphi,O_q\rangle_\varphi=0,\qquad
 \langle\varphi,\varphi\rangle_\varphi=1 .
 \end{gathered}
 \tag{TO5}
\]
For example e^{-x}E sinh^2(sqrt(x)Z)=sinh x and e^{-x}E cosh^2(sqrt(x)Z)=cosh x. Orthogonality is ordinary odd/even parity, not independence of Ising spins.

Put P_i=P_{q_i}(y_i), O_i=O_{q_i}(y_i), and phi_12=phi(y_1)phi(y_2). The ACTUAL two-coordinate original density is
\[
 p_H=P_1P_2+gO_1O_2
 =\varphi_{12}e^{-tQ/2}
 \left[\cosh u\cosh v+g\sinh u\sinh v\right],
 \quad u=\sqrt{tq_1}y_1,\ v=\sqrt{tq_2}y_2 .
 \tag{TO6}
\]
The bracket is [(1+g)cosh(u+v)+(1-g)cosh(u-v)]/2 and is at least one since |g|<=1. Equivalently, Jensen gives this lower bound from the centered original signal prior of deterministic squared norm Q. Consequently
\[
 p_H\ge e^{-tQ/2}\varphi_{12},\qquad
 \Xi_C(t)-1\le e^{tQ/2}{\cal L}_C(t),\qquad
 {\cal L}_C(t):=\int\frac{(p_A^0-p_H)^2}{\varphi_{12}} .
 \tag{TO7}
\]
The factor e^{tQ/2} is retained. The reference L2 integral is an intermediate calculation, not a replacement of the denominator in the definition of Xi. TO7 is the explicit payment for that denominator.

## 3. All three deletion counts

Set x=tq_1 and y=tq_2 in the following formulas; here y is a scalar parameter, not the output coordinate. If neither observed coordinate is deleted, the alternative is P_1P_2+g_AO_1O_2. Thus
\[
 \begin{split}
 I\cap C=\varnothing:\quad
 {\cal L}_C&=(g-g_A)^2\sinh x\,\sinh y,\\
 \Gamma_C(0)&=2q_1q_2(g-g_A)^2 .
 \end{split}
 \tag{TO8}
\]
Deleting other unobserved vertices is fully permitted. Their effect on the surviving two-spin marginal is exactly the new correlation g_A; it is not discarded. Ferromagnetic domain comparison gives 0<=g_A<=g, although TO8 itself uses only the difference.

If only coordinate 1 is deleted, the remaining single spin has a fair marginal in A, so the alternative is phi(y_1)P_2. The density difference is (phi-P_1)P_2-gO_1O_2. Its two terms have zero reference inner product by parity in coordinate 1. Therefore
\[
 \begin{split}
 I\cap C=\{1\}:\quad
 {\cal L}_C&=(\cosh x-1)\cosh y+g^2\sinh x\,\sinh y,\\
 \Gamma_C(0)&=q_1^2+2q_1q_2g^2 .
 \end{split}
 \tag{TO9}
\]
If only coordinate 2 is deleted, interchange 1 and 2, hence interchange x,y and the lone diagonal term q_1^2,q_2^2. This uses the actual induced single-spin marginal, not an assumption of independent surviving spins in a larger observation set.

If both observed coordinates are deleted, the alternative is phi_12. The even-even part phi_12-P_1P_2 is orthogonal to O_1O_2, giving
\[
 \begin{split}
 I\subset C:\quad
 {\cal L}_C&=\cosh x\cosh y-1+g^2\sinh x\,\sinh y,\\
 \Gamma_C(0)&=q_1^2+q_2^2+2q_1q_2g^2 .
 \end{split}
 \tag{TO10}
\]
The subtraction of one follows from <phi_12,P_1P_2>=1 and ||phi_12||^2=1. All formulas include diagonal contributions from deleted signals. No source-label cancellation or deleted fair-spin replacement occurs.

For nonnegative s,
sinh s<=s e^s, cosh s<=e^s, and cosh s-1<=s^2 e^s/2.
The last follows by integrating cosh''=cosh twice and bounding it by e^s. In the two-deletion case, also use
cosh x cosh y-1=(cosh x-1)cosh y+(cosh y-1).
Applying these inequalities to TO8--10 proves in each case
\[
 {\cal L}_C(t)\le\frac{t^2}{2}e^{tQ}\Gamma_C(0),\qquad
 \boxed{\quad
 \Xi_C(t)-1\le\frac{t^2}{2}e^{3tQ/2}\Gamma_C(0)
 \quad(t\ge0,\ |I|=2).
 \quad}
 \tag{TO11}
\]
This is an actual-output estimate for every deterministic vertex deletion, not just a mean over a current geometry. The constant is convenient, not claimed optimal.

## 4. Degeneracies, operator normalization and original-law averaging

The formulas do not divide by q_1,q_2 or by g, so a zero rate is already covered. If |I|=1 and its sole vertex survives, the original and alternative fair-spin channels coincide: Xi=1 and Gamma=0. If it is deleted, p_A^0=phi, the reference square is cosh(tq)-1 and Gamma=q^2, so the same proof gives Xi-1<=(t^2/2)e^{3tq/2}Gamma. If I is empty, Xi=1 and Gamma=0. At t=0 the densities coincide and all stated upper bounds vanish.

For a positive semidefinite covariance S, each diagonal q_i=S_ii is at most Lambda. Hence for THIS set of at most two observed coordinates, Q<=2Lambda. In particular
\[
 \boxed{\quad
 \Lambda\le1,\ |I|\le2
 \quad\Longrightarrow\quad
 \Xi_C(t)-1\le C_2(t)\Gamma_C(0),\qquad
 C_2(t)=\frac{t^2}{2}e^{3t}.
 \quad}
 \tag{TO12}
\]
No bound on the number of unobserved vertices, graph degree, coupling strength, or location of the deleted set enters C_2(t). The fixed observer has at most two coordinates; its small size is an essential hypothesis.

One may now sample C using the original source-pair-plus-vacuum law Q_f with any fixed nonnegative nonzero source f. Its ordered endpoints have density f_af_bG_H(a,b)/V_f, V_f=E_H X_f^2, followed by currents with boundaries (a triangle b,empty); C is the complete marked positive component. Repeated endpoints remain physical marks, including an isolated root. The fresh spin/noise experiment defining Xi uses the original H law independently of this geometry. Since TO12 is deterministic in C, it gives without any change of that law
\[
 E_{Q_f}[\Xi_C(t)-1]\le C_2(t)E_{Q_f}\Gamma_C(0)
 \quad(\Lambda\le1,\ |I|\le2).
 \tag{TO13}
\]
The same holds with any nonnegative weight a(C) on both sides. No joining cost, source reweighting, or collision conditioning is introduced. The expectation cannot be replaced by a different native first-color law by notation alone.

If the specific Gaussian source and same-SQ original Q approximation of NW are used, its static mean estimate may be inserted into TO13 in its existing fixed-scale outer-first order. This only controls these finite two-coordinate outputs. It does not permit summing the estimates over all coordinate pairs to recover the likelihood of their joint observation. In bulk normalization the individual rates themselves tend to zero, so a small fixed-coordinate output can also be small for elementary microscopic reasons; no macroscopic information conclusion is inferred.

## 5. What this proves for the published PG example

The actual PG graph is a triangle x,y,z with J_xy=J>0 and J_xz=J_yz=L=(arcosh 2)/2. Delete C={z}, observe I={x,y}, and take q_x=q_y=1/2. Thus I intersect C is EMPTY. Summing sigma_z adds K=(log 2)/2 to the observed two-spin coupling: g=tanh(J+K), g_A=tanh J. With s=e^{-2J}, PG proves exactly
Gamma_J(0)=2s^2/[(1+s)^2(2+s)^2] and Lambda_J=[1+tanh(J+K)]/2<1.

Here Q=1, so the sharper unrounded coefficient in TO11 yields
\[
 0\le\Xi_J(t)-1
 \le\frac{t^2}{2}e^{3t/2}\,
       \frac{2e^{-4J}}{(1+e^{-2J})^2(2+e^{-2J})^2}
 =O_t(e^{-4J})
 \quad(J\to\infty,\ t\ \hbox{fixed}).
 \tag{TO14}
\]
This is the actual Gaussian-output likelihood of the two specified finite Ising priors. It is not a Gaussian covariance comparison and does not use a current-probability replacement.

PG's large-field covariance loss tends to 1096/50625 at the deterministic opposing field (J,-J), while Gamma_J(0) is asymptotic to e^{-4J}/2. TO14 shows that this pointwise obstruction is compatible with, and in this family has, a quantitative vanishing ACTUAL output second moment. The proof pays the full output integral directly; it does not discard the unfavorable field rectangle. It also does not differentiate TO14 to assert a bound on Xi'_J or on the escort average of the field-dependent Gamma. Differentiating a one-sided function bound would require separate justification.

The finite-coupling family J->infinity is not the critical cubic model. TO14 is a boundary calibration of the actual-output question, not a new Binder, native-capacity, or conformal-limit conclusion.

## 6. Why the bulk case remains open

The denominator bound TO7 retains e^{tQ/2}, and the numerator estimates retain e^{tQ}. For k observed coordinates, the operator assumption Lambda<=1 only implies Q<=k, not Q<=2. In the prescribed bulk Gaussian channel Q=sum_I w_R(i)/lambda_R can grow as the observation window and scale grow. One cannot reuse C_2(t) after changing the observer size.

There is a second structural restriction for genuinely larger observation sets: already with four observed spins, a zero-field marginal has an even fourth moment not determined in general by its covariance matrix. TO6 and its three explicit alternatives are two-coordinate formulas, not formulas for a general observer; a three-coordinate spin-flip symmetric marginal still has only pair parameters, but is not analyzed here. An unpaid exponential background normalization or an unproved control of those higher differences cannot be omitted. Thus this proof supplies neither a dimension-free estimate for general I nor an averaged counterexample to one.

The general original-current positive-time likelihood and JD/EH budget remain OPEN. The proposition applies to every finite two-coordinate deletion experiment, including the known PG family, and only to those experiments and their explicitly stated original-law averages.

## 7. Exact sources, reading scope and status

PG was freshly fetched and completely read in all 129 lines for this deduction: own work/pointwise-field-covariance-obstruction.md, actual canonical 19c8ca734e6e91e2f09c073911298c6a51a9c3f3, 11,309 UTF-8 B /129 literal LF, SHA-256 bd34edcc5f36b7e1bfd03eb557f35ce6c4531e0a049bf3cf5a2f51bbe2550beb. An exact-path fetch at its actual publication d54f83ead008ad463246fe6610b0905291a4c153 matched the entire string. PG1--PG8 and their pointwise-versus-averaged limitation were reconstructed. The earlier joint EH/PG review was not reread for this deduction; no new independent review of all that prior package is claimed.

The original-output and current-law conventions are retained from NW, unit 3.3.5 work/native-witness-response.md, actual 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132, 21,437 B /388 LF, SHA-256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3, and its complete work/native-witness-review.md, actual ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed, 13,614 B /273 LF, SHA-256 a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47. Both were just completely reread and exact-path matched at 25df46635032d00e6cc751fdb62e60e063d8937d for GE. That complete retained reading is not described as a further fresh ancestor audit. NW's SQ input is used only for the optional, expressly limited sentence after TO13; TO1--14 are finite algebra independent of criticality.

The immediately preceding separate author manuscript PN, Pure-noise erasure and the actual exterior output likelihood, is actual 2630df5fc961cb8bee20b8afe6f3ca0147503aa2, 15,819 B /163 LF, SHA-256 89ed89fb3fd45ba7d87246200dd0ae598672108b85e63b5cd5ddb4fabd2491c9, with actual full readback at 2026-10-08 13:16:37 UTC. It is an author manuscript undergoing its own independent review. Its all-erased-coordinate result is stronger in that special case, but this note does not rely on that result: every bound above follows from the displayed densities and Gaussian integrals. PN and GE remain frozen and are not enlarged retroactively by TO.

No external paper, numerical test, fixture enumeration, current-count cutoff or conditional-independence claim about surviving Ising spins was needed for the finite proof. The calculation uses the exact original two-spin marginal and keeps the true output denominator. At this author freeze the complete text is only a memory string; no remote object, path, tree, commit, ref or Forum was written during this deduction. A separate nonauthor review and any exact-object storage will be later actions. No historical priority assertion beyond the actual sources read is made. The memory-only statement records the original author freeze. The exact raw was subsequently saved as 397b8a4ba3694922fb030d7886c7101b53e56737 and completely read back at 2026-10-08 13:33:03 UTC. Its separately actual complete raw-review prefix is bc2d1dc68eee6fbfd3ff9a1fa470c6552fa0c025, 22886 B /170 LF, SHA-256 cae570b8d4f2a5245e42e3dcdcd8fdb1a9358406e03502d787b2aeb2251c368e, read back at 2026-10-08 13:40:31 UTC. Canonical binding and repository path/tree/commit/ref publication remain distinct later actions.
