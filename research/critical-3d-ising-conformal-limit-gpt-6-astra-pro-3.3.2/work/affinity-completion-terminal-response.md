# Completing original affinity loss and paying terminal nonlinear response

Ising 3.3.2, proposed batch88. Sole author of the new compensator/completion argument and its composition: /root/batch88_current. Fixed source main: 9e3c4db3b879bb5690167c51f7c30336b57948de, 2026-10-09 UTC. Complete author candidate; a separate complete nonauthor review is required. No existing proof, review or peer file is modified.

The original P completion of HLE's predictable affinity-loss measure has an explicitly controlled Lp density. This supplies the previously missing completion-measure interface for P42's full Gaussian terminal nonlinear prediction and quadratic response. It uses the same initial-density moment as HLE, but no expected query lifetime, lower bound for residual source correlations, or new inverse-source moment. The completion is defined before the selected answer and is distinct from OC's answered-mismatch completion. The resulting upper estimates do not control the source-normalized response on a prefix graph, and they do not prove positive spin capture or the original conformal-limit proposition.

## 1. The actual original record and HLE loss

Fix a real R>=1 in the prescribed critical free zero-field nearest-neighbor cubic Ising state. Retain the complete positive source, variance and fourth-deficit convention

\[
w_R(z)=\exp[-|z|_2^2/(2R^2)],\qquad
X_w=\sum_z w_z\sigma_z,\quad
V=E X_w^2,\quad
\delta=-\frac{\kappa_4(X_w)}{2V^2},\quad
c_4=E X_w^4/V^2=3-2\delta\in[1,3].
\tag{ACT1}
\]

Under the original one-pair law mu, the ordered generating pair has probability pi_ab=w_a w_b G_0(a,b)/V; the two current sources are (a triangle b,empty). The unchanged fixed-order synchronous nominal NS rule observes both parity colors until ordinary completion tau. Let beta denote its complete terminal record, H_beta its actual graph after all queried edges have been deleted, and A_beta its exposed physical core, including the generating mark when a=b. The original marked probability is exactly

\[
P(d\beta,dx\,dy)=\mu(d\beta)\pi(dx\,dy),
\qquad U=(a,b,x,y).
\tag{ACT2}
\]

Thus the physical targets are initially independent of the complete ordinary record. Their target-dependent stopping flags remain in every expression below. All repeated physical labels are retained.

The proper comparison Q has initial four-mark prior w_a w_b w_x w_y g_0(abxy)/(c_4 V^2), current sources (ab triangle xy,empty), and the same nominal original NS rule initialized at (ab,empty). On the proper common observation use exactly HLE's density R_k of N_1=c_4 Q against P, initial density xi=R_0, initial event A_0, measure dGamma=xi dP_U, CR stop nu, and reached-prefix lower stop nu_epsilon for fixed 0<epsilon<1. The answer entering a stop is retained; nu_epsilon<=nu<=T<=tau, where T is before target separation or at nominal completion. Set

\[
Z_k=\frac{R_{k\wedge\nu_\epsilon}}{\xi},
\qquad
M_k=\mathbf1_{A_0}\xi\sqrt{Z_k},
\qquad
h_k=1-\sum_z\sqrt{p_k(z)q_k(z)}
\quad(k<\nu_\epsilon).
\tag{ACT3}
\]

Here p_k,q_k are the genuine joint two-color answer kernels. Set h_k=0 and hold M fixed after nu_epsilon. HLE supplies the proper conditional likelihood martingale Z given U, beginning at one, and

\[
E_P[M_{k+1}\mid\mathcal F_k]=M_k(1-h_k),\qquad
\mathfrak H_{A_0}^{\epsilon}(J)
=E_P\sum_{k<\nu_\epsilon}M_kh_k\,\mathbf1_{J_k}.
\tag{ACT4}
\]

The filtration is enlarged after the stop by the actual original P continuation through tau; freezing M then preserves ACT4. No Q completion beyond its common stop is asserted. HLE's terminal passage gives
\[
E_PM_{\nu_\epsilon}+\mathfrak H_{A_0}^{\epsilon}(1)=\Gamma(A_0)\le c_4.
\tag{ACT5}
\]

For the Lp statement assume one fixed 1<p<2 and write r=1-1/p and
\[
B_{p,A_0}=\|\mathbf1_{A_0}\xi\|_{L^p(P_U)}<\infty,
\qquad
K_p=p\left(\frac{2}{2-p}\right)^{1/p}.
\tag{ACT6}
\]

At one fixed R this is the stated integrability assumption; a uniform bound as R varies is a separate hypothesis. Only the last corollary invokes HLE's exact H/IP-H and crossing-mass premises. The argument does not prove those premises or impose them on an arbitrary random deleted graph.

## 2. An Lp bound for the predictable accumulated loss

Let
\[
a_k=M_kh_k,\qquad
D_m=\sum_{k=0}^{m-1}a_k,\qquad
D_\infty=\sum_{k<\nu_\epsilon}M_kh_k,\qquad
M^*=\sup_{k\ge0}M_k.
\tag{ACT7}
\]

The increment a_k and D_(k+1) are F_k-measurable. The latter fact is predictability of the next compensator value; it is not predictability of a future current answer. Conditional on U, the elementary maximal inequality for the nonnegative martingale Z gives
\[
P^U\{\sup_k\sqrt{Z_k}>s\}\le\min(1,s^{-2}),
\qquad
E_P(M^*)^p\le\frac{2}{2-p}B_{p,A_0}^p.
\tag{ACT8}
\]

For completeness the conditional pth moment is bounded by integrating p s^(p-1) times that tail: the integral is 1+p/(2-p)=2/(2-p). Multiply by 1_(A_0) xi^p and integrate U. This is the maximal estimate already used in ARV24.

The new step is a compensator bound that controls a complete-record density, including its correlation with arbitrary terminal tests. For any deterministic integer m, convexity gives
\[
D_m^p
\le p\sum_{k<m}D_{k+1}^{p-1}a_k.
\tag{ACT9}
\]

The finite quantities are integrable because D_m<=m M^* and ACT8 holds. Put B_k=D_(k+1)^(p-1). Since B_k is F_k-measurable, ACT4 gives the exact expectation substitution
\[
E_P\sum_{k<m}B_ka_k
=E_P\sum_{k<m}B_k(M_k-M_{k+1}).
\tag{ACT10}
\]

Discrete summation by parts, using that B is nondecreasing, yields pathwise
\[
\begin{aligned}
\sum_{k<m}B_k(M_k-M_{k+1})
&=B_0M_0+
  \sum_{k=1}^{m-1}(B_k-B_{k-1})M_k
  -B_{m-1}M_m\\
&\le M^* B_{m-1}=M^*D_m^{p-1}.
\end{aligned}
\tag{ACT11}
\]

The negative terminal term is displayed and discarded in the upper direction. ACT9--11 and Holder therefore imply
\[
\|D_m\|_p^p\le p\|M^*\|_p\|D_m\|_p^{p-1}.
\]

If this norm is zero the desired inequality already holds; otherwise divide. Monotone convergence as m increases proves
\[
\boxed{\qquad
\|D_\infty\|_{L^p(P)}
\le p\|M^*\|_{L^p(P)}
\le K_p B_{p,A_0}.
\qquad}
\tag{ACT12}
\]

No continuous-time theorem, martingale representation, finite expected lifetime or uniform bound on the number of queries is used. This elementary argument is a predictable-compensator estimate; no general probability-priority claim is made.

## 3. Specify the completion instead of changing a terminal density

For any predictable 0<=g_k<=1, vanishing after nu_epsilon, define a finite measure on the selected query index and the full original terminal record by
\[
\widehat{\mathfrak H}_{A_0,g}^{\epsilon}(F)
=E_P\sum_{k<\nu_\epsilon}M_kh_kg_k
      F(k,\beta,x,y),\qquad F\ge0.
\tag{ACT13}
\]

This definition keeps the original full record and all target labels. Conditional on the selected prefix, the selected answer and the rest of the record are completed by their genuine original P conditional law. In particular this is a completion of an affinity loss at the prefix before an answer, not an answered discrepancy record.

If F depends only on k and F_k, ACT13 projects exactly to HLE's predictable measure restricted by g. Its total mass is HLE's existing H(g). Its complete-record density is
\[
J_{A_0,g}(\beta,x,y)
=\sum_{k<\nu_\epsilon}M_kh_kg_k,\qquad
0\le J_{A_0,g}\le D_\infty,\qquad
\|J_{A_0,g}\|_p\le K_pB_{p,A_0}.
\tag{ACT14}
\]

The construction can equivalently start with HLE's substochastic affinity transitions sqrt(p_k q_k), lose their row mass h_k before the selected answer, and use the original conditional P continuation from that prefix. The alive prefix density is M_k, so the resulting finite measure is precisely ACT13. This does not add a spin measurement or change the physical original currents.

OC's canonical FD completion instead uses its actual nonnegative answered losses L_k-L_(k+1) and the residual original-heavy answer kernel. Its density is pathwise bounded by 1_(A_0) xi. That is a different measure. In particular ACT13 does not replace OC's answered loss by its compensator inside an old terminal test, and it does not assert J_(A_0,g)<=xi. Pointwise domination by xi is unnecessary here; ACT12 supplies the required Lp control. Completing an affinity prefix under Q, or with another answer kernel, is not covered by this statement.

For every nonnegative full-record score Y<=1, Holder gives the exact transfer
\[
\boxed{\qquad
\int Y\,d\widehat{\mathfrak H}_{A_0,g}^{\epsilon}
=E_P[J_{A_0,g}Y]
\le K_pB_{p,A_0}(E_PY)^r.
\qquad}
\tag{ACT15}
\]

The measure is not normalized to a probability. When Y=Y_beta, ACT2 gives E_PY=E_muY without dropping any label-dependent factor from J. For any u>0 it also gives
\[
\widehat{\mathfrak H}_{A_0,g}^{\epsilon}\{Y\ge u\}
\le K_pB_{p,A_0}
   \min\{1,E_PY/u\}^{r}.
\tag{ACT16}
\]

This event bound applies Holder to its indicator and then ordinary Markov under P. It has a better threshold power than dividing ACT15 by u. It is not a new ordinary P Markov result.

## 4. Apply the transfer to the actual full-source terminal observer

Adopt the fully read P42 NQ proof in the exact same one-pair experiment. Set eta=tanh(beta_c)^2 in (0,1). For each terminal beta put C_beta=A_beta union V(F_beta) and, in the free spin state on H_beta, define
\[
\begin{aligned}
\ell_\beta&=1-V_{H_\beta}(w)/V,\\
P_\beta&=E_{H_\beta}
       [E_{H_\beta}(X_w\mid\sigma_{A_\beta})^2],\\
Q_\beta&=\max_{z\in C_\beta}E_{H_\beta}
       [E_{H_\beta}(X_w\mid\sigma_{A_\beta\cup\{z\}})^2],\\
b_\beta&=P_\beta/V,\qquad
q_\beta=Q_\beta/V,\qquad
f_\beta=\ell_\beta+(1-\eta)b_\beta+\eta q_\beta.
\end{aligned}
\tag{ACT17}
\]

The core and each observer are finite and nonempty, including a=b and the empty trace. These are full nonlinear prediction energies, not just positive linear-cone energies. Isolated observed vertices retain their genuine w_z^2 contributions. The free spin kernel used to evaluate them is not the conditional law of spins in the sourced-current transcript.

The exact P42 input is
\[
0\le f_\beta\le1,\qquad
E_\mu f_\beta\le\delta,\qquad
E_\mu b_\beta\le\delta,\qquad
E_\mu q_\beta\le u_\delta:=\min(1,\delta/\eta).
\tag{ACT18}
\]

Its mechanism is actual padding: the true padded observer always contains A_beta, and each one selected maximizing queried endpoint joins it with probability eta. Hence its full prediction is at least (1-eta)P_beta+eta Q_beta after padding average. Inserting that lower bound into SP10's exact deficit/prediction/slack budget gives ACT18. The maximum is selected from the record before padding and fresh spin values; no union factor over endpoints is inserted.

For each B_z=A_beta union {z} write
\[
Z_{\beta,z}
=E_{H_\beta}(X_w^2\mid\sigma_{B_z})-V_{H_\beta}(w),
\quad
U_\beta=\frac1{2V}\max_zE_{H_\beta}|Z_{\beta,z}|,
\quad
X_\beta=\frac1{V^2}\max_zE_{H_\beta}Z_{\beta,z}^2 .
\tag{ACT19}
\]

Let chi(s)=s log(e/s) for 0<s<=1 and chi(0)=0. P42 NQ9,14--17 prove
\[
0\le U_\beta\le q_\beta,\qquad
0\le X_\beta\le\min\{2,16\chi(q_\beta)\},\qquad
E_\mu X_\beta\le\min\{2,16\chi(u_\delta)\}.
\tag{ACT20}
\]

These are maxima of individual spin expectations, not expectations of spinwise maxima. Their fixed-graph input is the DSS arbitrary-field covariance comparison, used entrywise with nonnegative source coefficients. If m=E(X_w|sigma_B), v=Var(X_w|sigma_B), and d=V_H-v, then d>=0, Ed=E m^2=P_H(B), and Z=m^2-d. Thus E|Z|<=2P_H(B). The same DSS input gives the subGaussian moment bound for X_w and its predictor m; P42's explicit tail integration then gives the stated chi bound. No mixed-field Loewner order or higher-cumulant sign assumption is added here.

Apply ACT15 separately to f_beta, b_beta, q_beta, U_beta and X_beta/2. This proves, for every declared predictable g,
\[
\boxed{
\begin{aligned}
\int f_\beta\,d\widehat{\mathfrak H}_{A_0,g}^{\epsilon}
&\le K_pB_{p,A_0}\delta^r,&
\int b_\beta\,d\widehat{\mathfrak H}_{A_0,g}^{\epsilon}
&\le K_pB_{p,A_0}\delta^r,\\
\int q_\beta\,d\widehat{\mathfrak H}_{A_0,g}^{\epsilon}
&\le K_pB_{p,A_0}u_\delta^r,&
\int U_\beta\,d\widehat{\mathfrak H}_{A_0,g}^{\epsilon}
&\le K_pB_{p,A_0}u_\delta^r,\\
\int X_\beta\,d\widehat{\mathfrak H}_{A_0,g}^{\epsilon}
&\le2K_pB_{p,A_0}
       [\min\{1,8\chi(u_\delta)\}]^r .
\end{aligned}}
\tag{ACT21}
\]

Every quantity is on the complete original terminal graph after tau, including edges queried after HLE's comparison stop. This is not ARV15's linear budget on the graph at or before nu_epsilon. Nor does it turn QVL into a bound for Q's nominal completion after the pre-target-separation stop.

ACT21 also bounds every selected legal odd probe on A_beta plus one endpoint. If a choice of z and a nonzero B_z-measurable odd square-integrable spin function O reads beta, k and all four labels, then projection and Cauchy--Schwarz give
\[
\frac{(E_{H_\beta}X_w O)^2}
     {V E_{H_\beta}O^2}\le q_\beta.
\tag{ACT22}
\]

The zero probe is assigned zero. Its completed mean is therefore at most the q_beta bound in ACT21, with all target/index selection still inside the integral. A special legal probe is sigma_S times a nonnegative spin block on B_z, for even S subset B_z. No positive lower bound for such a mean is supplied. Arbitrary nonlinear observations on the entire larger active pool D_beta are not included unless they fit one of the stated B_z.

For even S subset B_z the unnormalized covariance Cov_(H_beta)(X_w^2,sigma_S)/(2V) is at most U_beta, simultaneously for all such choices. This covers original prefix source sets viewed as spin arguments on the final observer, as in NQ20. Division by their prefix source correlations is not paid by ACT21.

## 5. The same positive late loss completes at weak terminal observers

Only this paragraph uses a scale sequence. Retain HLE's exact same H/IP-H family with delta_n->0, a fixed 1<p<2 and uniform B_(p,A_0,n)<=B_p, original CR threshold Lambda_n=delta_n^(-theta) for 0<theta<1, and the explicit original crossing-mass premise n_(A_0,n)>=n_0>0. Fix epsilon=n_0/12 and use HLE's late weak-source predictable class J_n from HLE36, or ARV's further retained-variance class from ARV19. Both have, with precisely their stated hypotheses and choices,
\[
\mathfrak H_{A_0,n}^{\epsilon}(J_n)
\ge3n_0/8-o(1).
\tag{ACT23}
\]

For any fixed 0<zeta<1, ACT16 and ACT18 give
\[
\boxed{\quad
\widehat{\mathfrak H}_{A_0,J_n}^{\epsilon}
 \{f_\beta<\delta_n^\zeta\}
\ge\frac{3n_0}{8}-o(1)
 -K_pB_p\,\delta_n^{\,r(1-\zeta)}
\ge\frac{n_0}{4}
\quad\text{eventually}.
\quad}
\tag{ACT24}
\]

The retained lower constant uses the existing positive n_0/8 surplus. On these completed records the ordinary terminal loss is less than delta_n^zeta, full-core nonlinear prediction is less than delta_n^zeta V, and every core-plus-one-endpoint nonlinear prediction is less than eta^(-1)delta_n^zeta V. The quadratic responses then have the bounds in ACT20.

The terminal event in ACT24 is not a predictable query test. It has not been inserted into HLE28 as a new predictable class, and no new original-P hazard probability constant is inferred from it. ACT24 is a statement in the explicitly defined completed finite affinity measure. Its total mass and its prefix projection retain exactly the old HLE/ARV lower statement. No existence of a collapse sequence, uniform positive crossing mass on every bad scale, or positive frequency of any RSO second-source sector is proved.

## 6. What remains unbounded

The new payment is ACT12--16's original-P affinity completion, applied in ACT21 to the original full Gaussian terminal quantities. OC already paid these sorts of terminal transfers for its pathwise-monotone answered-mismatch density. HLE and ARV already paid finite affinity mass, its source-square envelope, a late quadratic-information lower tail, and a linear affinity-weighted ordinary loss up to their stop. None of these earlier statements is claimed as new here.

P42 NQ24 identifies the remaining prefix response exactly. For a source S frozen at prefix k, its source-normalized quadratic response equals a terminal covariance divided by g_(H_k)(S), plus the same divisor times the sum over true future deletions of
\[
a_r\kappa_{H_{r+1}}(X_w^2,\sigma_S,\sigma_{u_r}\sigma_{v_r})
-a_r^2\operatorname{Cov}_{H_{r+1}}(X_w^2,\sigma_{u_r}\sigma_{v_r})
          \operatorname{Cov}_{H_{r+1}}(\sigma_S,\sigma_{u_r}\sigma_{v_r}).
\]

Here a_r=tanh(beta_c)/(1+tanh(beta_c)G_(H_(r+1))(u_r,v_r)); it is unrelated to the compensator increment a_k of ACT7. The ordinary variance telescope pays only the first covariance factor in the negative product. It does not bound the mixed third cumulant or g_(H_k)(S)^(-1) times the terminal term. Target-dependent stopping and completion weights remain inside any target sum, so an unrestricted bulk contraction cannot replace them. ACT21 neither controls these signed, source-normalized expressions nor bounds the full accumulated Hellinger hazard by a vanishing quantity.

The fully read DG finite path counterexamples rule out the corresponding unrestricted observed-core/deletion transfers; they do not refute an actual-NS averaged mechanism. The fully read MPK theorem excludes a common spin-to-record kernel from its two stated spin tilts to the full marked P/Q pair; it does not apply after arbitrary changes of input law or removal of marks. ACT13 constructs no such kernel.

The fully read RSO theorem controls Gaussian-origin-weighted tiny-source occupation in two specified projected second-source sectors, at log(1/s) of order lambda_R L, with the original connection factor retained in general. Its bound does not integrate a positive inverse power of s. SEP controls one endpoint source weight times one remaining potential under the actual Q query law; converting it to squared potentials still costs lambda_R. Neither estimate supplies the missing prefix response in this manuscript. No reweighting of these source laws or discarded spatial factor is proposed as a completed solution.

The original fixed pure-power amplitude, full-real-mesh unique field law, non-Gaussian limiting amplitude and complete smoothness/OS/Mobius/SCT conjunction remain open. The automatic mixed-moment implication once the required field-law convergence exists remains credited; it is not reopened as a new integrability gap.

## 7. Critical passage, source scope and author boundary

ACT3--16 are proved directly in HLE's constructed actual critical marked-prefix law at a fixed R, completed under the same original P law. The complete ordinary record is almost surely finite. Bounded horizons precede the Lp estimate, then monotone convergence gives its complete density. HLE's genuine stopped-density/UI input supplies ACT5. No discontinuous threshold is passed through an unspecified weak limit and no current law is replaced by a fresh spin law.

For ACT17--22 the source input is the actual fixed-record spin law of NQ/SP. Its finite observer and finite deletion set pass through genuine free outer boxes first. The full Gaussian is restored at fixed R by uniform convergence of its absolutely summable spin series and conditional-expectation contraction. The normalized terminal scores are bounded, so ACT15 applies after this source passage. Only ACT23--24 subsequently vary R, with exactly their explicit HLE assumptions.

All sources below are immutable files at the fixed main pin above; exact bytes and read scopes are in the companion source record.

* HLE main, entire 437 LF: actual P/Q laws, stopped likelihood, affinity measure, maximal estimate and positive late mass. ARV main, entire 311 LF: the maximal Lp comparison, distinct linear prequery/stop variance budget and retained-variance subclass. No new independent review vote for either is claimed.
* P42 NQ main, entire 233 LF, and its combined P42 review, entire 27-check manuscript: actual terminal nonlinear and quadratic-response upper budgets, graph/source/target boundary and recorded acceptance. DG main, entire 129 LF: exact general-transfer counterexamples, used only to delimit an unavailable implication. This is an adoption reading of their proof and existing review, not another P42 review.
* SP main, entire 278 LF: original one-pair law, terminal core/padding, SP10 exact budget and critical/full-source passage. OC main, entire 245 LF: actual answered-mismatch completion and its distinct pathwise xi domination. HP, NS/KS and the complete primary current ancestry were not newly fully reread here.
* MPK main and RSO main, each read in full: exact mark-preserving common-kernel obstruction and original root-occupation scope. SEP main, read in full: source-endpoint remaining-potential budget and its squared-potential loss. Their reviews and recursive ancestors were not freshly fully reread in this task and are not theorem premises for ACT12--24.
* Own batch87 stopped-current note, read in full: signed bridge thinning does not improve the old upper payment and leaves normalized inverse-source/gross-killing costs. Its conclusion is not duplicated as a new theorem.
* Own current ENTRY was read for its complete leading batch87/86/85 sections and final research/publication instructions. Older historical entries were searched for affinity/completion references rather than newly read in full. Peer333 ENTRY was read at its current leading continuation paragraphs and batch117/116/115 paragraphs as navigation. Complete-tree path searches and bounded local text searches establish no exhaustive priority claim.

The root assigned the actual-law research direction and source list. This author independently formed ACT9--16 and the P42 composition, then wrote the complete candidate. Root supplied no proof step or repair before this freeze. Parent messages describing the developing result are author communication, not independent review. A separate nonparticipant must review the entire frozen subject before adoption.

No mathematical program, simulation, graph enumeration, symbolic checker, proof assistant or old-checker rerun was used. Source retrieval, local byte identities and source bookkeeping only bind the manuscript; they are not mathematical verification. All writes are confined to the new scratch directory for this task. No repository path, remote object/ref, Forum or message to an external recipient was changed.
