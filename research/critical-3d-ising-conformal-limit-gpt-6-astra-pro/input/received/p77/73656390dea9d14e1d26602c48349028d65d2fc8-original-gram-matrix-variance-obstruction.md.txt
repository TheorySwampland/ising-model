# Original-Gram matrix variance: a full-root finite obstruction

Unit **Ising 3.3.9**. Date: 2026-10-12 UTC. Sole mathematical author of this new deduction: **/root (Lacia)**. This is an author candidate awaiting one designated complete nonauthor review. Author self-reading is not that review.

The question isolated in the accepted CCS10 is the actual full-root conditional matrix variance, not merely a sufficient source norm. The already accepted finite Curie–Weiss family of GMR answers its zero-time uniform-bound question negatively:
\[
\boxed{\quad
\liminf_{N\to\infty}\mathcal V_{N,\beta}(0)
 \ge \frac{\beta}{1-\beta}\quad(0<\beta<1),\qquad
\sup_{\text{finite canonical adapted models}}\mathcal V(0)=\infty .
\quad}
\tag{JVO1}
\]
Every finite member retains its original rate, complete currents, all active roots, one original Gram factor and the complete ordered tensor denominator. In particular this does not use a fixed-root Jensen gap with a vanishing root weight.

This is an obstruction to uniformly estimating this particular positive variance over the entire finite adapted class. It is not an obstruction to the original signed curl, actual likelihood or first mass, and not a counterexample to the prescribed critical nearest-neighbor three-dimensional model. The original non-Gaussian conformal full-scaling problem remains **OPEN**.

## 1. The original finite objects

Take a finite free zero-field ferromagnetic pair-Ising graph H with finite couplings J_e≥0, nonnegative source w, F=Gw and nonnegative observation rates q. Assume q_iF_i≤w_i and the explicit full observed-space cap
\[
I=\{i:q_i>0\},\qquad
A=\sqrt q\,G\sqrt q,\qquad
0<\rho=\|A\|_{\rm op}\le1.
\]
The full cap includes source-free observed blocks. Only roots with f_k=sqrt(q_k)F_k>0 enter the normalized law. If none exists, do not form a normalized Gram law.

For such a root k, the original Q_k first chooses x with probability w_xG_{kx}/F_k, then two independent factorial integer currents on H with boundaries x triangle k and empty. C is the complete positive-support component of the retained physical vertex k in their sum. Coincident x=k cancels the parity boundary but retains k; all even counts and vacuum branches remain. No changed source, FK law, first-current truncation or infinite component law is used.

Extend the zero-field correlation matrix of H minus C by zero on deleted coordinates, and put
\[
B_C=\sqrt q\,(G-G_{H\setminus C})\sqrt q,\quad
M_C=\sum_{i\in C}q_i,\quad
\tau_C=\|B_C\|_{\rm HS}^2,\quad
b_k=E_{Q_k}B_C.
\]
These matrices are symmetric and entrywise nonnegative; no PSD deletion order is assumed. All Hilbert–Schmidt norms contain every ordered pair, including the diagonal.

The existing original response identity, retained in RP and GMR, is
\[
P_{kij}=2f_k b_k(i,j)
=-\sqrt{q_kq_iq_j}\,\kappa_4(X,\sigma_k,\sigma_i,\sigma_j),
\quad X=\sum_xw_x\sigma_x,\quad
T_0=\sum_{k,i,j}P_{kij}^2.
\tag{JVO2}
\]
Inactive fibers are zero; the sum is the complete original ordered tensor. Each active k has P_kkk=2f_kq_k>0, so T0>0. Set
\[
\omega_k=\frac{4f_k^2}{T_0},\qquad
g(C,D)=\langle B_C,B_D\rangle,\qquad
d\Pi_0(k,C,D)=\omega_k g(C,D)\,dQ_k(C)dQ_k(D).
\]
Since every component contains k, B_C(k,k)=q_k, hence g≥q_k²>0. The original normalization is sum_k omega_k||b_k||²=1; the omega_k alone need not sum to one.

Define the exact initial matrix variance
\[
\mathcal V(0)=\sum_k\omega_k E_{Q_k}\|B_C-b_k\|_{\rm HS}^2.
\]
An elementary finite variance identity, independently repeated here, gives
\[
\boxed{\quad
\mathcal V(0)+1=\frac4{T_0}\sum_k f_k^2 E_{Q_k}\tau_C,\qquad
\mathcal V(0)=\frac12E_{\Pi_0}
 \frac{\|B_C-B_D\|_{\rm HS}^2}{g(C,D)} .
\quad}
\tag{JVO3}
\]
Indeed subtract ||b_k||² from E||B_C||² and sum. Alternatively expand the full squared difference of two independent Q_k components; its half is exactly that variance. Multiplying by omega_k and restoring the single g yields the second equality. There is no second Gram factor or isolated upper bound on 1/g.

## 2. A diagonal lower bound under the unchanged current law

The old finite occupation identity (DG5, and RP7 after the original endpoint mixture) is
\[
Q_k(i\in C)=\frac{G_{ki}F_i}{F_k},\qquad
E_{Q_k}M_C=\frac1{F_k}\sum_iG_{ki}q_iF_i\le1.
\tag{JVO4}
\]
For completeness, on a fixed total integer current, distinguish all edge copies and switch their two colors along a deterministic k-to-i path whenever it exists. The allocation (x triangle k, empty) becomes (x triangle i, k triangle i), with the connection automatic in the latter second current. The weight-preserving involution gives G_kx P^{x triangle k,empty}(k↔i)=G_ki G_ix. Sum with w_x/F_k. Empty paths, coincident marks and zero unnormalized source partitions are retained exactly as in DG. If q_iF_i=w_i everywhere, the last inequality in JVO4 is equality.

Because G_ii=1 and the extended deletion covariance has diagonal 0 or 1 according as i lies in C or its complement,
\[
B_C(i,i)=q_i\,1_{\{i\in C\}},\qquad
\tau_C\ge\sum_iq_i^2\,1_{\{i\in C\}}.
\]
All discarded terms are squares from the numerator, not terms removed from T0. Thus
\[
\boxed{\quad
\mathcal V(0)+1\ge
 \frac4{T_0}\sum_k q_kF_k\sum_i q_i^2G_{ki}F_i .
\quad}
\tag{JVO5}
\]
This general lower bound uses the original root sum and the diagonal occupation already paid by the old switching identity.

## 3. Use the existing GMR canonical finite family

For N≥3 and a fixed 0<beta<1, use the complete graph on N vertices, J_ij=beta/N, and source w_i=1. By permutation symmetry let
\[
r_N=E\sigma_i\sigma_j\ (i\ne j),\qquad
\chi_N=1+(N-1)r_N,\qquad
F_i=\chi_N,\quad q_i=1/\chi_N,\quad f_i^2=\chi_N .
\tag{JVO6}
\]
These are the original canonical rates w_i/max F, not rates adjusted after taking a limit. Every finite model satisfies qF=w exactly. The correlation matrix is (1-r_N)Id+r_N 11^T, has Perron eigenvalue chi_N, and is a covariance PSD matrix. Consequently the full A=G/chi_N has norm exactly one. All N roots are active.

Equation JVO4 gives E_Q M_C=1, exactly. Thus E_Q|C|=chi_N and the diagonal contribution gives E_Q tau_C≥chi_N^-1. Every root has the same value by permutation symmetry. Substitute the complete sum into JVO3:
\[
\boxed{\quad
\mathcal V_{N,\beta}(0)+1
 =\frac{4N\chi_N}{T_0}E_{Q_k}\tau_C
 \ge\frac{4N}{T_0}.
\quad}
\tag{JVO7}
\]
The factor N is the sum over all original active roots. It is not a fixed-root comparison.

We use the already fully reviewed and actually accepted GMR21–30 computation of the complete denominator. To make its scope and nondeleted diagonals explicit, let X_N=sum_i sigma_i, kappa_N=kappa_4(X_N), and
\[
\gamma_N=
\frac{\kappa_N/N+6\chi_N^2-4\chi_N}{(N-1)(N-2)}.
\]
The three ordered observation classes (all equal; exactly two equal; all distinct) have cumulants -2chi_N, -2chi_N r_N, gamma_N and multiplicities N, 3N(N-1), N(N-1)(N-2). They exhaust N³ entries. Therefore exactly
\[
T_0=\chi_N^{-3}
 \left[4N\chi_N^2+
 12N(N-1)\chi_N^2r_N^2+
 N(N-1)(N-2)\gamma_N^2\right].
\tag{JVO8}
\]
In particular the complete triple-diagonal 4N/chi_N remains. No small denominator is manufactured by dropping it.

The actual fixed-beta limits proved in GMR are
\[
\chi_N\longrightarrow(1-\beta)^{-1},\qquad
\kappa_N/N^2\longrightarrow0,\qquad
T_0/(N\chi_N)\longrightarrow4(1-\beta)^2.
\]
They imply, without a new near-critical uniformity assumption,
\[
\boxed{\qquad T_0/N\longrightarrow4(1-\beta)>0. \qquad}
\tag{JVO9}
\]
Here is the actual limiting justification retained from that source. Under N independent fair spins and Z_N=X_N/sqrt N, the Ising density is exactly proportional to exp(beta Z_N²/2). Pairing the even moments gives d_m(N)_m/N^m≤E Z_N^{2m}≤d_m, where d_m=(2m-1)!!. For j=0,1,2 the nonnegative expansion of E[Z_N^{2j}exp(beta Z_N²/2)] is dominated by the summable Gaussian moment series sum_r(beta/2)^r d_{r+j}/r!=d_j(1-beta)^(-j-1/2). Termwise dominated convergence, followed by division by the strictly positive j=0 limit, gives the displayed actual second/fourth moment limits. This is not a formal series or an assumed Ising CLT. Then r_N=O(1/N), N gamma_N→0; JVO8 yields JVO9. No numerical experiment, external random-graph theorem or colored-FK identification is needed.

Combining JVO7 and JVO9 proves the first part of JVO1. For the second, fix beta_m=1-1/m for each integer m≥2. The fixed-parameter liminf allows a finite, successively increasing N_m≥3 with
\[
\mathcal V_{N_m,\beta_m}(0)\ge(m-1)/2.
\tag{JVO10}
\]
No common convergence rate in m is required. Every chosen finite member has exact canonical adaptation, rho=1 and T0>0 before selection. The unboundedness is of the true complete variance JVO3, not a sufficient upper envelope such as the old GMR source ratio.

## 4. What continuity does and does not imply at positive time

For the same fixed finite model, keep the same actual observation O_t=t sqrt(q) sigma+B_t, where sigma has the original zero-field Ising law and B_t is independent standard Brownian noise on I. Write
\[
\zeta_U(z)=E_{H[U]}\exp\!\left(\sum_{i\in U\cap I}z_i\sqrt{q_i}\sigma_i\right),
\quad R_C(z)=\zeta_{C^c}(z)/\zeta_H(z),\quad
a_k(z)=E_{Q_k}R_C(z)^2,\quad
\pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z).
\]
The conditional B_C variance, with the same original root coefficients, is
\[
\mathcal V(t)=\sum_k\omega_k E_{P_t}
 \left[a_k(O_t)^2\,E_{\pi_{k,O_t}}
  \|B_C-E_{\pi_{k,O_t}}B_C\|_{\rm HS}^2\right]
=\frac12 E_{\Pi_0}E_{P_t}
 R_C(O_t)^2R_D(O_t)^2
 \frac{\|B_C-B_D\|_{\rm HS}^2}{g(C,D)}.
\tag{JVO11}
\]
The equality is the same finite pair expansion as JVO3, now with its true factors a_k². It is the object in CCS10; no moving B_C is introduced. At t=0 all zeta and R equal one, and this is JVO3.

For each fixed model this quantity is finite for every finite t and tends to mathcal V(0) as t↓0. Here the needed dominance is explicit. Let L=(sum_i q_i)^(1/2), a finite model-dependent number. Spin-flip symmetry gives 1≤zeta_U(z)≤exp(L||z||) for every real z, including the empty set. Hence R_C²R_D²≤exp(4L||z||). For marginal integration represent O_t=t sqrt(q)sigma+sqrt(t)Z with an independent standard finite-dimensional Gaussian Z; for 0≤t≤T,
\[
R_C(O_t)^2R_D(O_t)^2
 \le\exp\{4L(TL+\sqrt T\,\|Z\|)\}.
\]
The right side is Gaussian integrable for each fixed finite model and T. There are only finitely many possible components and all B_C/g coefficients in the pair expression are finite. Dominated convergence proves the claimed continuity. No volume-uniform envelope or positive time modulus is asserted.

It follows rigorously, but only with a model-dependent vanishing time, that for each fixed T>0,
\[
\boxed{\qquad
\sup_{\text{finite canonical adapted models},\ 0<t\le T}
 \mathcal V(t)=\infty .
\qquad}
\tag{JVO12}
\]
For the models in JVO10 choose epsilon_m>0 by the just-proved continuity, and choose 0<t_m<min(epsilon_m,T,1/m) so that mathcal V_m(t_m)≥mathcal V_m(0)/2. The resulting lower bound (m-1)/4 proves JVO12. This does not prove divergence at a common fixed t>0, divergence of a time integral, or the failure of a bound by a singular function b(t) near zero.

At zero time every component score d_C(0)=0, so the genuine CCS score covariance and its score-matrix cross-covariance vanish even though JVO1 is unbounded. Cauchy–Schwarz can lose that information. The original signed covariance, damping and cross terms remain available for a sharper argument; their cancellation is neither proved nor ruled out here. In particular no lower bound on the original curl, M1, likelihood or moving tensor follows from JVO1/JVO12.

## 5. Provenance, independent formation and exact scope

The new deduction is the diagonal occupation lower bound for the actual complete root-summed matrix variance, combined with the **old** GMR finite canonical family and denominator asymptotics, plus the expressly limited continuity consequence. The family, elementary Curie–Weiss limiting computation and switching lemma are not new claims of priority.

| Direct source / comparison | This author's actual reading before freeze |
|---|---|
| GMR main371 | This phase 1–215,216–371, complete; Git6006694882a25fe14d5e4143d47b60e77251f276. |
| GMR complete review284 / actual acceptance81 | This phase review1–170,171–284 and acceptance one complete output; Git6c9b903ba4eeb867b60e7527fcd7fc85bc71b346 / 3d25d12f4d2badbeaca37f856d0691d195be9882. |
| GMR author freeze339 | This phase metadata/identity only; author's historical complete reading as GMR's designated reviewer is retained, not counted as a new full read. |
| DG main444 | This phase1–119, including its entire DG5 finite switching proof; not a new complete444 read. Git6588e76bc55a0061e3d1ac96c1085ee57b11a698. |
| RP main266 | This phase complete266 in two outputs; original complete current/Gram law, RP7 occupation and RP9 fixed-root comparison. Git016dbf0d0bddadbda6910aa0f24852657732f497. |
| CCS five final cores | Complete167/128/205/58/82, after the respective formal handoffs. Its exact variance question and notation are credited; this author is an adopter, not its complete reviewer. |
| RNI/RSM/GCL and older source chains | Previously actually read and adopted ranges retained; no new whole-paper read or ancestor vote here. |
| BGL intake73/verification68 | Later source navigation read in full; BGL mathematics is not used in JVO. |
| Other-unit new main files / searches | b3cddb66 SPB255 and cubic-shell233 actually read for navigation, not used; bounded local filename/targeted text and one GitHub search for Gram Jensen variance are not exhaustive priority searches. |

[GMR fixed main](https://github.com/TheorySwampland/ising-model/blob/efd3bf9e589c7dc60d7101cefeead29231c4e783/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/original-gram-mass-transfer-and-source-ratio.md), its [complete review](https://github.com/TheorySwampland/ising-model/blob/efd3bf9e589c7dc60d7101cefeead29231c4e783/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/original-gram-mass-transfer-and-source-ratio-review.md) and [actual author acceptance](https://github.com/TheorySwampland/ising-model/blob/efd3bf9e589c7dc60d7101cefeead29231c4e783/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/original-gram-mass-transfer-and-source-ratio-acceptance.md) are exact already-published sources. The new fixed-ref main fetch again returned Git6006694882a25fe14d5e4143d47b60e77251f276; its three returned lines were only an identity check, not a second full reading. The immutable own-unit tree binds the other two exact sources. The DG proof credits its prior switching sources; those external papers are not newly opened here.

RP9 is a fixed-center-star Jensen loss. GMR30 is the unbounded sufficient source norm. JVO1 instead proves unboundedness of the complete root-summed variance with full T0. These distinctions are semantic and law-specific, not a claim of global first discovery. PT's already paid initial Pi0 trace moments retain the Gram factor and do not by themselves bound the inverse-g variance in JVO3.

Root alone formed JVO; no subagent was given its forming formulas, proof steps or draft, and no reviewer was designated before final author freeze. Root had earlier received CCS author's forming progress but supplied no CCS mathematics, and later adopted the frozen closed chain. Root is the old GMR complete reviewer, while GMR's author is /root/source_split_review. Any later reviewer with that source relationship must disclose it; no independence from all ancestors is asserted.

All graphs here have growing degree, varying finite couplings and constant finite source. They do not belong to the original fixed nearest-neighbor critical Z³ Gaussian-source exhaustion. The native positive fourth amplitude, uniform actual signed estimates, all-real unique non-Gaussian scaling limit, full real Schwartz moments, normalized pure-power two-point function, OS/clustering and complete finite-image Möbius/SCT remain OPEN. No exact fixed-beta limit of mathcal V itself, no fixed-positive-time divergence, no uniform time-integral obstruction and no negative answer to the original problem is claimed.

Only this new candidate and its author-freeze are to be written. Old frozen cores, other units and shared files stay untouched. Mathematics is analytic; uv Python is limited to text/JSON/bytes/line counts/hash/time administration, with no mathematical computation, simulation, current enumeration, CAS or checker. AGENTS2's body is not read. Final full self-reading and identity guard must precede formal handoff; pending review is not presigned.

