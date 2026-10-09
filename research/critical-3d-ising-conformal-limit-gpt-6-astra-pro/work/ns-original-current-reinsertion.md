# P41: reinsert the original remaining current into the source-payment calculation

Ising 3.3.1. Bounded author attempt by p39_vacuum_window at root's request, 2026-10-09 UTC. Scratch only. The frozen P40 SG author manuscript is used with its independent review still pending at task assignment; this is not a review verdict on SG. No original source-information payment, positive same-source capture or O1–O5 closure is claimed.

This attempt constructs an exact normalized augmentation of the original experiment. Reintroducing its actual first remaining current turns the source-hit remainder into a bridge probability for a source-current pair. A single fixed extra current then turns the entire common-alive remainder into an expectation at at most one original-query event. The weight of that event is essential: it is the exact correction from independent matching to FD's common kernel. Its attempted telescope pays the known net common loss, while leaving a nonnegative growth term uncontrolled. Thus this calculation does not produce a vanishing upper bound beyond SG18.

## 1. An actual joint experiment, with all three current normalizers

Keep the original four Gaussian marks U=(a,b,x,y), their probability P_U=pi(a,b)pi(x,y), the original two currents, the nominal NS rule and its original observation nu<=T. Nothing is resampled in the physical experiment. Write

\[
 A_0=\{a\}\triangle\{b\},\quad X=\{x\}\triangle\{y\},\quad
 g_0=G_G(a,b),\quad G_0=G_G(x,y),\quad
 g_4=g_G(A_0\triangle X),\quad
 \xi=\frac{g_4}{g_0G_0},\quad
 W_U=\frac{w_aw_bw_xw_y}{V^2}.
\]

Given these marks and the original currents n_1,n_2 with sources A_0,empty, draw one independent extra integer current n^sharp with source A_0 triangle X. Denote this probability law by P^star. Its marginal on the marks and original currents is exactly P. In a finite free graph let omega_G(n) be the factorial current weight and Z_empty(G) the factorial vacuum partition. The complete joint mass, on precisely the displayed three source constraints, is

\[
 \boxed{
 P^\star(U,n_1,n_2,n^\sharp)
  =W_U\frac{G_0}{g_4}\,
    \frac{\omega_G(n_1)\omega_G(n_2)\omega_G(n^\sharp)}
         {Z_\varnothing(G)^3}.}
 \tag{RI1}
\]

Summing the currents multiplies this by g_0 g_4, giving W_U g_0 G_0=P_U(U). Thus RI1 is normalized. The g_0 cancellation against the original generating prior is exact; the extra-current normalizer g_4 and original target factor G_0 remain. Coincident labels are canceled only in source sets. Zero original-prior terms are omitted, and g_4>=g_0 G_0>0 on the supported marks. If a=b the ordinary trace is empty. If x=y all bridge events below are empty.

At a legal original prefix beta_k let F=F_k, H=G minus F, o_i=|O_{i,k}|, S=S_{1,k}, S_2=S_{2,k}, and

\[
 s=g_H(S),\qquad s'=g_H(S\triangle X),\qquad
 s_2=g_H(S_2),\qquad r=s'/s,\qquad R_k=r/G_0.
\]

Let M_k be the event that the extra current and original first current have equal parities on every earlier queried edge. Conditional on (U,beta_k,M_k), their remaining currents, together with the original second remaining current, are independent with the normalized joint kernel

\[
 \boxed{
 J_k(dm_1,dm_2,dm^\sharp)=
 \frac{\omega_H(m_1)\omega_H(m_2)\omega_H(m^\sharp)}
      {Z_\varnothing(H)^3\,s\,s_2\,s'},\qquad
 (\partial m_1,\partial m_2,\partial m^\sharp)
       =(S,S_2,S\triangle X).}
 \tag{RI2}
\]

Each condition is a fixed parity cylinder once the original legal prefix is specified. Adaptive query selection adds no likelihood. We work with the parity record, as in SG; queried integer magnitudes may be integrated out because their conditional laws are source independent. The original second current is shared in selecting the original query; no second extra current is introduced. In particular, the first and third remaining currents have this product law only after the matching condition. It would be false to assign it to the extra current given the original prefix alone.

## 2. The integer-copy allocation leaves a signed bridge expectation

At an answered nonbridge e=uv consider the first and third currents in RI2, with product law J_k^{1,sharp}=P_H^S tensor P_H^{S triangle X}. Their total current N has boundary X. Let B_k be the event that deleting e from its positive support disconnects the physical targets x and y. On B_k, e is a support bridge, its total multiplicity is odd, and the first and third edge parities are opposite. Let eta and eta^sharp be those parities.

Here is a direct finite allocation proof preserving the sign. At fixed total integer current N, distribute its distinguishable edge copies between the two colors with first boundary S. All legal allocations have the same factorial weight. If N_e is even, eta^sharp-eta=0. If N_e is odd and u,v are connected in the support after deleting e, choose a fixed surviving u-v path and one fixed copy of each path edge and of e. Flipping the colors of these copies is an involution preserving the first boundary, because their edges form a cycle. It reverses eta^sharp-eta. Thus this whole part cancels before any absolute value is taken. If u,v are disconnected, the cut parity of N puts x,y on opposite sides exactly when N_e is odd. Only B_k remains. Consequently

\[
 \boxed{
 q_k-p_k=E_{J_k^{1,\sharp}}
       [(\eta^\sharp-\eta)\mathbf1_{B_k}]
       =b_k^+-b_k^-,
 \qquad v_k=|b_k^+-b_k^-|,}
 \tag{RI3}
\]

where b_k^+=J_k^{1,sharp}(B_k,eta=0,eta^sharp=1) and b_k^-=J_k^{1,sharp}(B_k,eta=1,eta^sharp=0). This is the expectation under the normalized actual remaining-source pair. The absolute value stays inside the original prefix-and-target average. It is not the expectation of the absolute sign.

The same complete allocation also identifies exactly what a color rearrangement can and cannot remove. If F_S(N) denotes feasibility of S in every total-support component, then, as laws of the total integer current,

\[
 \boxed{
 dJ_k^{1,\sharp}(N)
 =\frac{g_H(X)}{s\,s'}\,
       \mathbf1_{F_S(N)}\,dP_H^{X,\varnothing}(N),\qquad
 P_H^{X,\varnothing}(F_S)=\frac{s\,s'}{g_H(X)}.}
 \tag{RI4}
\]

Indeed the copy-allocation count at total boundary X is a source-independent count times the feasibility indicator, and the two partition products are Z_empty(H)^2 s s' and Z_empty(H)^2 g_H(X). The reference pair in RI4 is conditioned on F_S. Dropping this condition or its displayed normalization would change the law. This is not an unconditioned terminal SP target current.

On B_k let U_e be the union of the two components at u and v after deleting e from the pair's total support. Put H_k^hit={|S intersect U_e|>=2} and b_k^0=J_k^{1,sharp}(B_k,|S intersect U_e|=0). First-color feasibility makes the root S-parities both even when eta=0 and both odd when eta=1. Thus b_k^- always belongs to H_k^hit, and

\[
 b_k^{hit}:=J_k^{1,\sharp}(B_k,H_k^{hit})
       =b_k^++b_k^--b_k^0.
\]

To identify this with the exact SG remainder, retain SG5's D=H minus e, a,b,a',b',N_0=a+tb,N_1=a'+tb', and h=g_D(partial e triangle X). Conditioning the pair in RI2 on opposite parities supplies respectively the weights t a b'/(N_0 N_1) and t b a'/(N_0 N_1). Reallocating their remaining distinguishable copies is exactly the even-root/odd-root split of SG11. The exterior two-source weight is the same g_out^2. Hence, with SG's auxiliary expectation only on the middle line,

\[
 \begin{split}
 b_k^{hit}
 &=\frac{t h}{N_0N_1}
 E_{\mathrm{SG\,aux}}
 [\mathbf1_{\{u\not\leftrightarrow v\}}\mathbf1_{H_k^{hit}}g_{\rm out}^2],
 \\
 \boxed{\Xi_k=r_k b_k^{hit},\qquad
 \mathcal X_R(z)=E_P\sum_{k<\nu} z_kR_k b_k^{hit}.}
 \end{split}
 \tag{RI5}
\]

Both source normalizers N_0,N_1 are retained in the first line; multiplication by r=N_1/N_0 gives SG's N_0^{-2}, not a cancellation of both denominators. In particular RI3–5 yield the stronger bookkeeping identity

\[
 \boxed{
 \mathcal X_R(z)+E_P\sum z_kR_k b_k^0
 =E_P\sum z_kR_k v_k
       +2E_P\sum z_kR_k\min(b_k^+,b_k^-).}
 \tag{RI6}
\]

All sums are over the same original k<nu and full target marks. This is an equality of nonnegative extended quantities, so no infinity is subtracted. SG13 pays the b_k^0 mean by l_R. RI6 exhibits the cancellation mass that is lost if the signed bridge expectation is replaced by its positive mass; it supplies no new vanishing estimate for either side.

## 3. The exact common-survival correction in the global joint experiment

Write p_{j,eta},q_{j,eta} for the original and first-shift probabilities of the first bit eta at a shared prefix. The second-color factor is common and cancels from FD's kernel ratio. Before nu the supported answers agree, so all probabilities used below are positive. Let zeta_F be SG's vacuum parity ratio, defined at criticality as a finite cylinder probability. The conditional matching probability of the fixed extra current in RI1 is

\[
 \boxed{
 Q_k:=P^\star(M_k\mid U,\beta_k)
   =\prod_{j<k}q_{j,\eta_{1,j}}
   =t^{o_1}\zeta_F\,\frac{s'}{g_4}.}
 \tag{RI7}
\]

The original four-mark prefix mass from SG3 is W_U G_0 t^{o_1+o_2} zeta_F^2 s s_2. Thus the full matched prefix mass in this normalized joint experiment is exactly

\[
 \boxed{
 P^\star(U,\beta_k,M_k)
 =W_U\frac{G_0}{g_4}\,
     t^{2o_1+o_2}\zeta_F^3\,s\,s_2\,s'.}
 \tag{RI8}
\]

To derive RI8 directly from RI1, sum the unnormalized remaining currents after fixing the three past parity strings. Their odd counts are o_1,o_2,o_1, and each contributes one vacuum parity ratio. The remaining partition factors are Z_empty(H)^3 s s_2 s'; normalizing them gives RI2. In particular reinserting the original remaining current has not turned the original prefix weight into a vacuum-prefix weight.

Keep FD's actual L_k, including its initial event A. The independent matching probability Q_k is not the FD common kernel. Their exact relation is

\[
 \boxed{
 W_k^{match}:=\prod_{j<k}
      \frac1{\max(p_{j,\eta_{1,j}},q_{j,\eta_{1,j}})},\qquad
 L_k=\mathbf1_A\xi Q_k W_k^{match}.}
 \tag{RI9}
\]

This follows from min(1,q/p)=q/max(p,q) at each supported first answer. In particular W_k^{match}>=1. The common second current does not contribute an additional factor to W_k^{match}.

Let f_k be any of the original predictable [0,1] masks, supported on the same queried region, and set z_k=(L_k/R_k)f_k. For the requested late residual mean use precisely the mask and zero-query convention in SG22; it is not enlarged or replaced. Define kappa as the first k<nu at which the extra and original first parities disagree, with infinity if they always match before nu.

For the fixed global currents n_1,n^sharp, the indicator that x,y remain connected in their support after the original deletions can decrease at most once. On M_k a bridge event B_k makes their next parities opposite, so k=kappa. Its source-hit condition is evaluated in that same remaining pair. Conditional expectation using RI2, RI5 and RI9 therefore gives the exact one-event representation

\[
 \boxed{
 \mathcal X_R((L/R)f)
 =E_{P^\star}\!\left[
   \mathbf1_A\xi W_\kappa^{match} f_\kappa
   \mathbf1_{\{\kappa<\nu\}}
   \mathbf1_{B_\kappa}\mathbf1_{H_\kappa^{hit}}
                     \right].}
 \tag{RI10}
\]

The integrand is zero when kappa is infinite. B_kappa and its hit condition are marks of the auxiliary full-current realization; they are not new original stopping tests or initial information. All original Gaussian marks, L_k and the exact mask f remain. Although at most one event contributes on each realization, the expectation can be infinite because its pre-event weight is not bounded.

## 4. The attempted telescope, and the exact term it does not pay

Let mathcal G_k contain the original marks and only the queried original and extra parities through time k, with the original stop flags; it does not reveal the unqueried currents. On this joint revealed-prefix filtration define, with absorption at nu,

\[
 Y_k=\mathbf1_A\xi\,\mathbf1_{M_{k\wedge\nu}}
                   W_{k\wedge\nu}^{match}.
\]

The extra current is independent of the complete original record given U. Consequently

\[
 E_{P^\star}[Y_k\mid\hbox{complete original record}]
       =L_{k\wedge\nu}.
 \tag{RI11}
\]

While the currents still match, their next first bits have the independent p and q laws from RI2. A common answer eta multiplies Y by 1/max(p_eta,q_eta); a mismatch kills it. It follows exactly that

\[
 \boxed{
 E_{P^\star}[Y_{k+1}\mid\mathcal G_k]
   =Y_k(1-\mathbf1_{\{k<\nu\}}v_k).}
 \tag{RI12}
\]

Thus Y is a nonnegative supermartingale. It is also uniformly integrable at this stopped observation: nu is finite under the original marginal, Y_{n wedge nu} stabilizes pointwise, RI11 identifies its mean with E_P L_{n wedge nu}, and L_{n wedge nu}<=1_A xi gives convergence of those means to E_P L_nu. Nonnegative convergence with convergence of means gives L1 convergence. This argument supplies no bound on an expected query count.

The telescope is nevertheless only the already known common-loss payment. To see the obstruction without dropping f, put

\[
 a_k^{ind}=p_{k,0}q_{k,1}+p_{k,1}q_{k,0},\qquad
 a_k^{ind}-v_k
       =2\min(p_{k,0}q_{k,1},p_{k,1}q_{k,0})\ge0.
\]

At a bounded horizon, compute the expected killing weight and the expected increases on matched answers. On removing the horizon by nonnegative convergence one obtains, for the same predictable f,

\[
 \boxed{
 \begin{split}
 K_f&:=E_{P^\star}
  [\mathbf1_A\xi W_\kappa^{match}f_\kappa
                        \mathbf1_{\{\kappa<\nu\}}]
       =E_P\sum_{k<\nu}L_k f_k a_k^{ind}\\
 &=\mathfrak D_A(f)+T_f,\qquad
 T_f:=E_P\sum_{k<\nu}L_k f_k(a_k^{ind}-v_k)\ge0,\\
 \mathcal X_R((L/R)f)&\le K_f.
 \end{split}}
 \tag{RI13}
\]

For f=1, T_f is precisely the expected total upward variation of Y before its first mismatch: a matched answer contributes Y_k[max(p_eta,q_eta)^{-1}-1], whose conditional mean is Y_k(a_k^{ind}-v_k). Finite-horizon telescoping gives expected killing weight = expected net loss + expected upward variation; RI13 is its additive extended-limit form. For varying f the displayed identities retain f at each query and do not assert a new weighted telescope.

FD bounds the net term mathfrak D_A(f)<=3. It gives no upper bound on T_f or on the bridge-restricted weighted expectation in RI10. Uniform integrability of Y does not provide one: W_kappa is its value before the observed killing jump, and matched steps can increase Y. The observed mismatch occurs at time kappa+1 in the query filtration, so optional stopping at that observed time gives the post-killing value zero, not a bound on the selected pre-killing weight.

The original source denominator can be recognized explicitly in that remaining weight. On A, RI7 and RI9 imply

\[
 \boxed{
 W_k^{match}
   =\frac{g_0G_0 L_k}
          {t^{o_1}\zeta_F\,g_H(S\triangle X)}.}
 \tag{RI14}
\]

Thus the procedure has moved SG25's actual shifted inverse-source factor into an exact likelihood correction. It has not paid it. RI4 likewise retains both local source normalizers if the total-current law is expressed using a target-plus-vacuum pair. Neither a color rearrangement nor the fact that a support-connection indicator drops at most once permits deleting these factors.

## 5. Critical scope and outcome

The partition-weight displays RI1–2 initially concern finite graphs. At criticality P^star is defined directly by independently sampling the extra fixed finite-source current conditional on each original mark tuple, and RI2 means the corresponding product of normalized critical current laws, not a ratio of infinite partition sums. The original marginal is P, so the original nu remains almost surely finite. No finiteness claim is made for the union of all three currents. For the two-current allocation statements at a fixed prefix, reuse the fixed finite-deletion/current construction in KS and SG section 3: every two-current support component with fixed finite sources is finite almost surely; complete finite root data are a countable cylinder space with total limiting mass one; their free-box probabilities converge in TV. This passes the support-bridge and finite-source-feasibility identities RI3–5. A fixed cylinder test of the total current may be included in those data, proving RI4 first on cylinder tests and then as an equality of measures. The normalizing correlations converge at the same fixed prefix. No uniform denominator, root-size or lifetime estimate is inserted.

The conditional-cylinder identities RI2 and RI7–9 then hold directly at each actual critical prefix. RI10–13 are proved in that already normalized global augmentation and use conditional expectation and nonnegative sums at fixed real R. They do not pass discontinuous original stopping masks through weak convergence. All four Gaussian weights are preserved in RI1 and RI8, and all target-dependent masks in RI10 and RI13. No new large-R or collapse estimate is asserted.

The outcome is an exact normalized original augmentation, a signed bridge identity and the explicit one-event representation RI10. The attempted potential yields the known finite net loss and leaves T_f, or the sharper bridge-restricted pre-event weight in RI10, uncontrolled. This is not a better paid original mean than SG18. In particular it proves neither an o(1) upper bound on the retained SG remainder nor an o(log(1/delta_R)) source-information ceiling. It never identifies the source-conditioned pair in RI4 with SP's original terminal target law.

Reading is registered in the companion ledger. Own frozen SG was authored and read completely in the preceding task; its equations are author inputs, not a newly passed theorem. Own SD's complete earlier allocation reading is reused. IH LF1–145 and FD LF45–115 were freshly reopened here; the earlier personally read IH LF1–207, complete FD, complete KS and SP LF1–150 remain the declared supporting scope. No new peer proof or primary-paper dependency is imported. The first file-name check noticed another p41 draft but did not read or modify it. This author's only writes are this unique manuscript and its ledger. Earlier frozen files, canonical files, all peer units and the remote remain read-only.
