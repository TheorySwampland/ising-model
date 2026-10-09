# Canonical original completion of finite NS disagreement and its active-energy audit

Ising 3.3.1, P37 bounded author attempt, 2026-10-09 UTC. Author: native. Scratch only; no independent review or canonical adoption is asserted. P36/FD is frozen and unchanged. This note follows one original NS route and constructs no new current experiment or graph example.

**Outcome.** The finite FD first-disagreement measure has a canonical lift to the complete **original** NS terminal record. Its prefix marginal is precisely FD's measure, and its complete-record density is bounded by the original initial mark density xi. Thus its actual terminal positive-cone capture and deletion loss have a genuine upper budget from SP18. On the same hypothetical IP-H collapse family, the positive mass retained by FD completes, under this canonical lift, overwhelmingly at records with small terminal active capture. No positive capture lower bound follows merely from the mismatch or weak-source hitting. A legal positive-probe bridge is stated with its exact, still unpaid source-overlap input.

## 1. Original law and terminal quantity

Fix the same finite free zero-field graph and source as SP/IH, and then their adopted actual critical cubic model at a fixed full-Gaussian real scale R. Put t=tanh(beta), p_pad=t^2, V=V_G(w), and delta=-kappa_4(M_w)/(2V^2).

Under the **single** generating-pair law mu, draw (a,b) with probability pi(a,b)=w_a w_b G_0(a,b)/V, sample a current with boundary a triangle b and an independent vacuum current, and run the unchanged fixed-order synchronous two-colour NS rule until both nominal source vectors vanish at tau. Let beta denote the entire resulting terminal parity record. Its actual residual graph and active pool are SP12:
\[
H_\beta=G\setminus F_\beta,\qquad
D_\beta=\{z:\deg_{H_\beta}(z)>0\}
          \cap[A_\beta\cup V(F_\beta)].
\tag{OC1}
\]
All original source coefficients and the original V are retained.

Independently draw the target pair (x,y) with the same pi. Write
\[
P(d\beta,dx\,dy)=\mu(d\beta)\pi(dx\,dy).
\tag{OC2}
\]
This is IH's original four-mark experiment, not the earlier two-sourced-current RC experiment. The full record beta permits reconstruction of every earlier query and answer because the query order is fixed before sampling. In particular the original pre-separation T, CR observation nu<=T<=tau, FD prefix tests, and FD first hitting time sigma are measurable functions of (beta,x,y). The continuation from nu to tau is the original NS continuation; none of the currents is reinitialized.

For H=H_beta define
\[
\ell_\beta=1-\frac{V_H(w)}V,\qquad
q_\beta=\sup_{\substack{a\ge0,\ a\ne0\\
                 \operatorname{supp}a\subset D_\beta}}
 \frac{C_H(w,a)^2}{V\,V_H(a)} ,
\tag{OC3}
\]
with the empty supremum zero. The complete, already proved SP18 budget is
\[
E_\mu\ell_\beta+p_{\rm pad}E_\mu q_\beta\le\delta.
\tag{OC4}
\]
The positive-cone energy is at most V_H(w), so
\[
0\le \ell_\beta+q_\beta\le1,\qquad
E_\mu(\ell_\beta+q_\beta)\le\delta/p_{\rm pad}.
\tag{OC5}
\]
This uses the actual final H and D. It does not evaluate a trial in a prefix graph or in the original lattice.

## 2. A finite disagreement record does not specify an arbitrary continuation

Retain FD's initial event A, density xi=R_0, dGamma=xi dP_U, and total Gamma mass c. At each live common prefix k<nu, write p_k(z),q_k(z) for the original and shifted joint two-colour answer kernels. Set
\[
v_k=\operatorname{TV}(p_k,q_k),\qquad
L_0=\mathbf1_A\xi,\qquad
L_{k+1}=L_k\min\{1,q_k(z_k)/p_k(z_k)\}.
\tag{OC6}
\]
Freeze L after nu. All ratios are evaluated on supported original answers. FD proves
\[
0\le L_k\le\mathbf1_A\min(\xi,R_k),\qquad
\mathfrak D_A(F)=E_P\sum_{k<\nu}L_kv_k\mathbf1_F.
\tag{OC7}
\]
The indicator F in FD is a predictable function of the initial marks and the current prefix.

To lift this measure to terminal data, the answer at the mismatch cannot simply be sampled from p_k. Its correct **original-coordinate residual kernel** is
\[
b_k(z)=\frac{(p_k(z)-q_k(z))_+}{v_k}
\quad\text{when }v_k>0.
\tag{OC8}
\]
Its sum is one. Following this residual answer, all later answers are sampled by the unchanged original NS rule through tau. When v_k=0 there is no mismatch mass and no conditional residual law is required. In the Bernoulli first-colour comparison the residual first answer is the original-heavy answer; the second-colour kernel remains common.

This construction is also realized by auxiliary independent uniforms along an original record drawn from initial measure Gamma restricted to A. After an original answer z, keep the common prefix with probability min(1,q_k(z)/p_k(z)). Otherwise declare the first mismatch, retain the original answer already sampled, and stop comparing while continuing the original record. Conditional on that first mismatch, its original answer is exactly OC8. The auxiliary coins neither alter the original current law nor become measured residual spins.

## 3. Exact original-completion measure and domination

For any nonnegative function f of the complete original terminal record, the retained marks and the first-mismatch location, define
\[
\mathfrak F_A(f)
 =E_P\sum_{k<\nu}(L_k-L_{k+1})
      f(k,\beta,x,y).
\tag{OC9}
\]
This is a positive measure: L is pathwise nonincreasing. Its density includes the actual answer to query k and then the actual original continuation. It is exactly the construction in OC8 because
\[
L_k-L_{k+1}
 =L_k\frac{(p_k(z_k)-q_k(z_k))_+}{p_k(z_k)}.
\tag{OC10}
\]
For any nonnegative predictable h_k, condition on the prefix and sum over its original answer:
\[
E_P[(L_k-L_{k+1})h_k\mid\mathcal F_k]
 =\mathbf1_{\{k<\nu\}}L_kv_kh_k.
\tag{OC11}
\]
Consequently the first-prefix marginal of F_A is **exactly** D_A. In particular any low-G/both-weak-source restriction of FD retains its same finite mass after this original completion.

Pathwise telescoping gives the stronger complete-record identity
\[
\sum_{k<\nu}(L_k-L_{k+1})
 =\mathbf1_A\xi-L_\nu.
\]
Thus the complete-record pushforward, denoted F_A^term, satisfies
\[
\boxed{\quad
d\mathfrak F_A^{\rm term}
  =(\mathbf1_A\xi-L_\nu)dP,\qquad
0\le\mathfrak F_A^{\rm term}\le\mathbf1_A\xi P.
\quad}                                                        \tag{OC12}
\]
Here L_nu is evaluated on the original completed record by reconstructing its stopped prefix. The common-survival measure at nu, extended by the original continuation, has density L_nu against P. Together these two positive measures partition the reference finite measure 1_A xi P; their sum is **not** N1.

For a predictable subset E of mismatch records, restrict the nonnegative sum in OC9:
\[
d\mathfrak F_{A,E}^{\rm term}
 =J_{A,E}(\beta,x,y)dP,\qquad
J_{A,E}:=\sum_{k<\nu}\mathbf1_{E_k}(L_k-L_{k+1}),
\quad 0\le J_{A,E}\le\mathbf1_A\xi.
\tag{OC13}
\]
Its total mass equals D_A(E). This restriction need not have density 1_E(xi-L_nu), because E is tested at the mismatch location. Nor is its complete-record density the predictable compensator sum L_k v_k. Replacing the actual loss by that compensator inside an arbitrary terminal observable would be incorrect.

No expected lifetime or entropy integrability is used. The original tau is almost surely finite, L<=1_A xi is integrable, and the pathwise loss sum is bounded by the same xi. All identities follow at bounded horizons and then by monotone/dominated convergence.

## 4. A paid terminal capture mean, with its exact direction

On exactly the same IP-H family as FD, choose fixed 1<p<2 and write
\[
\|\xi\|_{L^p(P_U)}\le B_p,\qquad r=1-1/p.
\]
For every actual terminal score 0<=f(beta)<=1, OC13 and Hölder imply
\[
\boxed{\quad
\int f\,d\mathfrak F_{A,E}^{\rm term}
 \le E_P[\xi f]
 \le B_p(E_\mu f)^{r}.
\quad}                                                        \tag{OC14}
\]
The last inequality uses f^{p/(p-1)}<=f and OC2. It is an initial-mark Lp bound, not a late source-density moment.

Apply this to f=ell+q and use OC5:
\[
\boxed{\quad
\int(\ell_\beta+q_\beta)\,d\mathfrak F_{A,E}^{\rm term}
 \le B_p(\delta/p_{\rm pad})^r .
\quad}                                                        \tag{OC15}
\]
For any epsilon>0, there is also the threshold estimate
\[
\mathfrak F_{A,E}^{\rm term}\{\ell_\beta+q_\beta\ge\epsilon\}
 \le B_p\min\{1,\delta/(p_{\rm pad}\epsilon)\}^{r}.
\tag{OC16}
\]
This is a genuine actual-graph mean and probability bound, but its direction is **upper**, conditional on the original deficit. No lower energy is obtained by the positive prefix mass.

For the low-original-G and Z<epsilon_R region from FD, denote its retained mass by M_R=D_A(E_R). FD proves, with its same H/IP-H family and explicitly delta_R->0, M_R>=n_A-o(1) for epsilon_R=delta_R^s, 0<s<1/2, or its stated growing K_R sqrt(delta_R) choice. Hence, for every fixed epsilon>0,
\[
\mathfrak F_{A,E_R}^{\rm term}
     \{\ell_\beta+q_\beta<\epsilon\}
 \ge n_A-o(1)
\tag{OC17}
\]
along that same hypothetical collapse family. Fixed K has the same C_t/K^2 loss as FD; this note does not erase it. OC17 is not a constructed counterexample to critical non-Gaussianity and does not assert that such a collapse family exists. It identifies what the already assumed branch forces for the canonical completion of its proved finite mismatch mass.

## 5. The actual positive-cone error is almost the full source variance

Let K_beta^+ be the closed cone of nonnegative spin blocks on D_beta in the free spin Hilbert space L2(mu_Hbeta), and put
\[
d_\beta
 =\frac1V\inf_{a\ge0,\ \operatorname{supp}a\subset D_\beta}
       E_{H_\beta}(M_w-M_a)^2 .
\tag{OC18}
\]
The projection identity in SP14 gives, including the empty cone,
\[
\boxed{\quad d_\beta=V_{H_\beta}(w)/V-q_\beta
                    =1-\ell_\beta-q_\beta.\quad}              \tag{OC19}
\]
It follows by minimizing first along each nonnegative ray; the optimal squared projection norm is exactly the supremum in OC3. No inverse-Gram positivity or Gaussian conditional-expectation assumption is inserted.

Integrating on the completed mismatch restriction and using OC15 yields
\[
\boxed{\quad
\int d_\beta\,d\mathfrak F_{A,E}^{\rm term}
 \ge \mathfrak D_A(E)-B_p(\delta/p_{\rm pad})^r .
\quad}                                                        \tag{OC20}
\]
If the finite mass stays above n0>0, its normalized mean missed energy is at least 1-(B_p/n0)(delta/p_pad)^r. Thus the positive finite disagreement mass does not, by itself, transport a bulk target direction into the actual terminal positive cone.

For FD's original-P first-hitting event B={A,sigma<nu}, h=P(B), one also has directly
\[
E_P[\mathbf1_Bd_\beta]\ge h-\delta/p_{\rm pad}.
\tag{OC21}
\]
The conditional mean missed fraction is therefore at least 1-delta/(p_pad h) when h>0. The FD positive hitting bound does not change this inequality. It may concern a hit at time zero.

## 6. Measurability does not turn parity response into an odd spin observation

For each fixed terminal beta, the free residual spin state is zero-field and invariant under global spin flip. All finite current boundaries and all their symmetric differences have even cardinality. Accordingly any residual spin source-parity observable sigma_S is even. If a sigma-field is generated by such even spin observables, then
\[
E_{H_\beta}(M_w\mid\mathcal E_{\rm even})=0.
\tag{OC22}
\]
Indeed for every bounded even test function F, global flip gives E(M_w F)=-E(M_w F)=0. The assertion passes to the generated sigma-field by the defining property of conditional expectation.

More fundamentally, the revealed parity prefix, target labels and auxiliary mismatch coins are external record information in the SP experiment; they are not themselves observed values of residual spins. After a terminal record is selected with OC13, the legal residual spin kernel used to evaluate capture remains the free kernel on that record's H_beta. Its mean M_w is zero. No RN source ratio is a positive spin likelihood merely by being positive as a current partition ratio.

OC22 only rules out that specific parity-only observation mechanism. An even response may still contain useful information about a quadratic target or about geometry. The statement does not rule out an eventual construction of odd positive blocks on D_beta. Such a construction would need its own actual cross covariance and energy.

## 7. One precise legal probe bridge, and the unpaid step

Here is a finite, applicable bridge for any proposed probe on the canonical completed records. Suppose a(beta,x,y,k)>=0 is supported on the actual D_beta, with finite actual energy, and define its zero-safe ratio
\[
Y_a=\frac{C_{H_\beta}(w,a)^2}{V\,V_{H_\beta}(a)}
\quad(a\ne0),\qquad Y_0=0.
\]
Then Y_a<=q_beta pointwise, even if a reads the mismatch mark or targets, because OC3 optimizes over all legal rays at that beta. Thus if
\[
b:=\int Y_a\,d\mathfrak F_{A,E}>0,
\]
OC14 with f=q gives the exact conversion
\[
\boxed{\quad
E_\mu q_\beta\ge(b/B_p)^{1/r},
\qquad
\delta\ge p_{\rm pad}(b/B_p)^{1/r}.
\quad}                                                        \tag{OC23}
\]
A scale-uniform positive b would therefore rule out the same Gaussianizing branch. The normalization of the finite measure remains in b; dividing it by its mass without restoring that factor would change the claim.

The auxiliary mark in a is harmless only as a **choice of trial**, not as a spin measurement. If a terminal-record-only trial is desired, it can be obtained without assuming Gaussianity: at fixed beta normalize each nonzero candidate to V_H(a)=1 and average its coefficients under the conditional completed mark law. The average is nonnegative and supported on D_beta; triangle inequality bounds its spin norm by one. Its source overlap equals the conditional average of the normalized overlaps, which are nonnegative. This is a legitimate cone trial. The finite marked measure's marginal density remains in any averaged lower bound; this operation does not remove it.

FD controls the mass of E and the prospective source scalar Z. It proves no positive lower bound on b in OC23. OC22 shows why directly using source parity or an auxiliary discrepancy bit supplies no such odd overlap, and OC20 quantifies the projection error which any valid candidate must overcome on the assumed collapse branch. This closes the present bounded attempt at the exact missing step. No new unproved menu of scores or alternate route is introduced.

## 8. Limits, source scope and status

The finite construction uses actual original answer kernels. At criticality it is defined directly on the same countable finite original records of IH/KS/SP. All stopping flags and threshold tests are evaluated in that law. One never passes a discontinuous threshold through weak convergence. Given the complete record, the active set is finite; its actual free covariance is the fixed-deletion critical covariance. The complete original continuation is almost surely finite, and the entire loss density is bounded by the initial xi, so no mean tau is used.

Full Gaussian marks use the established order: fixed physical sources/cutoff, genuine outer free-volume limit, then cutoff removal at fixed real R, before R changes. SP's fixed-R source restoration supplies OC4. OC12–13 can be proved directly in the final law, avoiding any uniform growing-scale record localization. OC14–17 and the small-deficit comparison use exactly the existing IP-H bound; no H assertion is made for a random deleted graph.

Fresh reading for this bounded attempt: SP was read completely (SP1–19 and all its proofs/source discussion); RC and RG were read completely to distinguish their two-source port setting and existing cone/transport bounds; AB was freshly read through raw LF120 (AB1–8 and the start of its trial section), with no new full-AB claim; IH raw LF1–115 and SE raw LF1–110 were reread for the exact single-pair/four-mark law and stopping filtration. ENTRY's current-route and obligation/status passages were read, including raw LF100–158. An earlier combined output was truncated and is not counted as an extra full reading. Prior complete own IH/KS/FD scopes remain as recorded; no new primary-paper or peer-proof adoption occurred.

The initial bounded file search also found older colored-current capture manuscripts, but their proofs were not read or used. In particular no colored-FK observation law is substituted for the actual NS law. Source identities and precise scopes are in the companion ledger.

This is an author-scoped bounded main-route audit. Its new bookkeeping is the residual-answer canonical lift OC9–13 and the explicit original-law terminal energy consequences OC15–21. It proves no positive active capture and closes no O1–O5 obligation. No literature-priority assertion, numerical enumeration, simulation, mathematical checker or remote/canonical mutation is made.
