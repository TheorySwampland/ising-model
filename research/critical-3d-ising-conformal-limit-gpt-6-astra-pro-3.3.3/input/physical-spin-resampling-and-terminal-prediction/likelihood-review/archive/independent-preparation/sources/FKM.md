# Whole-record approximation for the fixed-mark natural input

Ising 3.3.3. FKM-v1. Sole author: foundation_audit. Author candidate, requiring complete nonauthor review. Root posed the question and arranged source preparation; it supplied no formula, optimizer or proof step. The result is an exact application to NFK's actual fixed-mark experiment, not a new general Blackwell or total-variation theorem. The original non-Gaussian conformal-limit problem remains OPEN.

The full colored-FK input has a directly observable connection event. This permits a complete characterization of the achievable output pair and of its optimal total-variation errors. After only the original spins are retained, the same characterization cannot be asserted: a finite incident-edge coin estimate actually gives a strictly larger minimax error for NFK's obstructed tuples. On the original full Gaussian mixture, all repeated-pair marks, including macroscopically separated ones and their entire proper-T records, admit a common-kernel approximation with total restricted error at most the original fourth deficit. This last statement concerns that mark sector only, with arbitrary probability kernels, not a physical selected-spin reconstruction or a completed native response.

## 1. Actual fixed-mark probabilities, complete records and natural inputs

Use the prescribed infinite zero-field nearest-neighbor free Ising state at beta_c on Z³. Fix two distinct vertices a,b, set A=a triangle b and g=G(a,b). A finite path and finite-energy conditioning give 0<g<1. The four ordered physical marks are U=(a,b,a,b); they are not erased when their parity cancels.

Write P=P^U and Q=Q^U for NFK's actual original and proper changed record probabilities conditional on these marks. The first current is sourced at A under P and vacuum under Q; the second current is vacuum under both. Both initialize the nominal sources at (A,empty) and update them by the actual answers. Both use the original fixed first-charged/first-unread policy and its two actual parity answers. T is ordinary nominal completion or the instant before the next graph deletion would separate a,b. The last ordinary-completion answer is retained; the target-separating answer is excluded.

PCC3 is the proper terminal-density contract, including uniform integrability and almost-sure finite actual fixed-source lifetimes. It is not replaced by a finite-time local-martingale inference. Together with NFK NF3 it gives, on the entire stopped record,
\[
 \ell=\frac{dQ}{dP}=g r_T,\qquad
 r_T=\frac{g_{H_T}(S_{1,T}\triangle A)}{g_{H_T}(S_{1,T})},
 \qquad E_P\ell=1.
 \tag{FKM1}
\]
The source denominator is evaluated on supported nominal histories. The factor g is 1/r_0. It is neither the global density R_T/c nor an altered mark prior. The observation may retain the queried integer magnitudes as well: their source-independent conditional decoration does not change FKM1. We do not observe unread current counts or change the original record sigma-field.

The fixed natural colored-FK input pair is exactly NFK's
\[
 \alpha=\mathcal B_A=\frac{\mathbf1_E}{g}\mathcal B,
 \qquad \beta=\mathcal B,\qquad
 E=\{a\leftrightarrow b\text{ in }\Omega\},\quad \beta(E)=g.
 \tag{FKM2}
\]
Here the full input (q,Omega) is retained. E is a measurable complete-connection event, not a queried-prefix event or an independent coin. It is genuinely observable in this declared input space. No integer current is chosen as a latent input. NFK already proves FKM2 in the actual infinite critical law.

Let K be any Markov probability kernel from that full input to the original record space, common to the two hypotheses. It may depend on the fixed marks and model. Put P_hat=alpha K, Q_hat=beta K, e_P=TV(P,P_hat), e_Q=TV(Q,Q_hat), with TV=sup over measurable events. This class places no physical locality, causal-access or selected-spin constraint on K. Such constraints would define a smaller problem.

## 2. Exact attainable pairs and the sharp error region

Because E is observed, beta=g alpha+(1-g)beta_(E^c), where the two conditional input probabilities live on disjoint measurable sets. Consequently
\[
 (P_*,Q_*)\text{ is obtainable by a common }K
 \quad\Longleftrightarrow\quad Q_*\ge gP_*.
 \tag{FKM3}
\]
Necessity is the old preservation-of-domination argument used by MPK and NFK. For sufficiency let R_*=(Q_*-gP_*)/(1-g), a probability. Set K(z,.)=P_* on E and R_* on E^c. This is a measurable probability kernel and has precisely the desired two marginals. The construction is elementary and explicitly uses the observable E; it is not a claim of general sufficiency for every dominated input experiment.

Define the whole-record defect
\[
 d_g=(gP-Q)_+(\mathsf{Records})
     =E_P(g-\ell)_+
     =g E_P(1-r_T)_+,\qquad 0\le d_g\le g.
 \tag{FKM4}
\]
The notation denotes positive mass of the signed measure, or equivalently its supremum over record events. All terminal histories contribute, not only the earlier plaquette witness. For each fixed finite n the same expression with E_P[ell|F_(n wedge T)] is no larger, increases in n by conditional Jensen, and converges to FKM4 by the proper terminal L1 contract and the 1-Lipschitz positive-part map. Thus the full-record value is the limit of finite stopped-observation values with the actual stopping rule, without an unproved infinite-event passage.

The old MPK stability decomposition gives g e_P+e_Q>=d_g. Here it can be saturated. Let nu=Q-gP, nu_+,nu_- its mutually singular positive and negative parts, and h=nu_+(Records)=1-g+d_g>0. In particular nu_-(Records)=d_g and nu_-<=gP. Define
\[
 Q^+=Q+\nu_- -\frac{d_g}{h}\nu_+
     =gP+\frac{1-g}{h}\nu_+,
 \qquad
 P^-=P-\frac{\nu_-}{g}+\frac{d_g}{gh}\nu_+.
 \tag{FKM5}
\]
Both are positive probabilities: for P^- the first two terms form min(P,Q/g), and the last term is positive. Moreover Q^+>=gP and Q>=gP^-; the differences in both cases equal (1-g)nu_+/h. The signed corrections have disjoint supports and equal positive/negative masses. Therefore
\[
 TV(P,P^-)=d_g/g,\qquad TV(Q,Q^+)=d_g.
 \tag{FKM6}
\]
There is no factor two because TV is defined as a supremum over events, not the full variation norm.

For 0<=theta<=1, choose the kernel which outputs P_theta=(1-theta)P+theta P^- on E and the fixed probability nu_+/h on E^c. Its beta output is Q_theta=(1-theta)Q^++theta Q. It attains exactly
\[
 (e_P,e_Q)=\left(\frac{\theta d_g}{g},(1-\theta)d_g\right).
 \tag{FKM7}
\]
When d_g=0 the original desired pair itself is attainable by FKM3, and the same formulas are well defined since h=1-g>0. Thus nonnegative error budgets epsilon_P,epsilon_Q are feasible if and only if
\[
 g\epsilon_P+\epsilon_Q\ge d_g.
 \tag{FKM8}
\]
Here feasible means some common kernel has errors no greater than the two budgets, not that arbitrary larger error coordinates are exactly attainable. In particular, for nonnegative deterministic cost weights A_0,B_0,
\[
 \inf_K\{A_0e_P+B_0e_Q\}
   =\min\{A_0/g,B_0\}\,d_g,
 \qquad
 \inf_K\max(e_P,e_Q)=\frac{d_g}{1+g}.
 \tag{FKM9}
\]
For the first formula choose the appropriate endpoint of FKM7. For the second choose theta=g/(1+g). The lower bounds follow from g e_P+e_Q>=d_g. These are explicit attained optimizations for this input, not merely lower bounds or an assertion that an optimizer ought to exist.

NFK's legal plaquette event has ell=g gamma<g and strictly positive P mass for its specified neighboring tuples. Hence d_g>0 for those tuples. We do not use that particular event to compute the full d_g, and do not assert a new positive uniform d_g for arbitrary distant pairs. If a=b, both nominal and actual sources are empty, the original record completes immediately, the input pair coincides and the optimum is zero; this case is handled separately rather than dividing by 1-g.

## 3. Common preprocessing: necessary bounds survive, attainability may not

After any common preprocessing C, every further output still satisfies Q_hat>=gP_hat, so FKM4, the necessary half of FKM8 and all corresponding lower bounds remain valid. FKM3's converse and the attaining construction apply if the processed input still retains E measurably (in particular when full (q,Omega) is retained and common component signs are appended). They are not asserted after an arbitrary forgetting, even one preserving the original spins.

There is a strict, actual-model way to see the distinction. Under NFK's original physical two-spin input eta=mu tensor mu, the sourced input is h_A eta, where h_A=Pr(E|sigma,tau)/g. The base physical coin law opens eligible edges independently with probability p=1-exp(-4 beta_c). Conditional on both complete spins, all six edges incident to a are closed with probability at least exp(-24 beta_c). For a!=b this excludes E, independently of everything farther away. Hence, putting zeta=1-exp(-24 beta_c),
\[
 0\le h_A\le\zeta/g,\qquad
 g\le\zeta<1,\qquad
 \eta\ge s\,h_A\eta,\quad s=g/\zeta>g.
 \tag{FKM10}
\]
The inequality g<=zeta follows also by averaging the conditional connection probability. This is a statement about the genuine physical spin/coin construction, not a current finite-energy estimate or a support monotonicity claim. It holds for all distinct a,b; no assumed current FKG is used.

Every common kernel from the original spin pair therefore obeys
\[
 e_Q+s e_P\ge d_s:=E_P(s-\ell)_+,
 \qquad \max(e_P,e_Q)\ge d_s/(1+s).
 \tag{FKM11}
\]
This is only a lower bound for spin-input optimization. If d_g>0 let a_g=P(ell<g)>0. Then d_g<=g a_g and d_s>=d_g+(s-g)a_g, which prove
\[
 \frac{d_s}{1+s}-\frac{d_g}{1+g}
 \ge\frac{(s-g)[(1+g)a_g-d_g]}{(1+s)(1+g)}
 \ge\frac{(s-g)a_g}{(1+s)(1+g)}>0.
 \tag{FKM12}
\]
Thus for NFK's obstructed tuples, retaining only the original complete spins really has a strictly larger minimax error than the optimal full colored-FK kernel value. This precludes silently assigning the full-FK optimizer to the spin projection. The argument does not determine the exact spin optimum or a scale-uniform separation. Common randomization of the spin pair cannot remove FKM11. A physical channel with a selected-spin or completed-response requirement remains a further distinct problem.

## 4. Exact integration on all repeated-pair marks, with the original priors

Fix the complete Gaussian source w_R(z)=exp(-|z|²/(2R²)), real R>=1, original V_R=E X_R², c_R=E X_R⁴/V_R² and delta_R=(3-c_R)/2. Let D={U=(a,b,a,b):a,b in Z³}, without any restriction on |a-b| or on their absolute location. Its exact original mark masses are
\[
 p_{ab}=w_a^2w_b^2g_{ab}^2/V_R^2,
 \qquad q_{ab}=w_a^2w_b^2/(c_RV_R^2).
 \tag{FKM13}
\]
For each a!=b let d_ab be FKM4 for its actual full proper-T conditional records and original ordering. It is not assumed to be translation invariant. Keep U in every candidate kernel. Restricted joint-TV errors are e_P^D=sum p_ab e_P^ab and e_Q^D=sum q_ab e_Q^ab, with zero optimal error on a=b. Countable disintegration is exact because the original and approximate output marks have the same marginals in each experiment.

For full colored-FK conditional inputs, the countable family of the endpoint kernels in FKM7 attains
\[
 \boxed{\quad
 \inf_K(e_P^D+e_Q^D)
  =\sum_{a\ne b}\min\{p_{ab}/g_{ab},q_{ab}\}\,d_{ab}
  =\frac1{V_R^2}\sum_{a\ne b}w_a^2w_b^2
       \min\{g_{ab}^2,g_{ab}/c_R\}\,\frac{d_{ab}}{g_{ab}}.
 \quad}
 \tag{FKM14}
\]
The lower bound is FKM9 applied to each tuple and Tonelli; choose the cheaper endpoint separately at each countable mark to attain it. Kernels on other mark tuples can be fixed arbitrarily and do not affect this restricted assertion. The full experiments may use any fixed extension of the natural conditional inputs off D; no change to their actual mark priors is made. In particular the positive source-feasibility extension already recorded in NA is available, but no successful simulation there is presumed.

All g_ab factors remain inside the sum. There is no replacement of varying pair correlations by a common positive coefficient. The two endpoint choices switch at g_ab=1/c_R. This is not the nearest-neighbor constant used in NA, and not a normalized conditioning onto D.

There is a useful upper payment even after arbitrary common preprocessing of the conditional input while retaining U as declared, including retention of only the original spins together with U. On each repeated tuple ignore the input and output a fresh sample of the desired Q^U record, using the same rule under both hypotheses. This gives e_Q^D=0 and
\[
 e_P^D\le P_R(D)
 =\frac1{V_R^2}\sum_{a,b}w_a^2w_b^2G(a-b)^2
 =:D_R^{\rm rep}\le\delta_R.
 \tag{FKM15}
\]
The last inequality is the old all-label fourth sign and its repeated-pair consequence NA13: -U4(a,b,a,b)=2G(a-b)², and (a,b) maps injectively into the original ordered four-label sum. It retains a=b, which costs no approximation error but may harmlessly remain in the upper bound. This use of old repeated-label positivity is not a new Binder inequality.

For orientation, let lambda_R=sum_z w_R(z)G(z) and b_R=sum_z w_R(z)G(z)². The exact square completion and shifted-Gaussian comparison already written in NA14–15 give, with the original all-real WS variance comparison,
\[
 D_R^{\rm rep}\asymp\frac{R^3b_R}{V_R^2}
 \asymp\frac{b_R}{R^3\lambda_R^2}
 \le\frac{C}{R^3\lambda_R}\le\frac{C}{R^3}.
 \tag{FKM16}
\]
Only G(z)²<=G(z), hence b_R<=lambda_R, and lambda_R>=1 are needed for the last two inequalities. No logarithmic bubble theorem or H/SQ envelope is used in this bound. Thus the whole repeated-pair sector, even with all separations and entire records, admits a vanishing restricted approximation error at every real scale; on any given delta-collapse family its error is at most delta_R as well.

This is not a global approximation of the full four-mark experiment: nothing controls the errors on D^c. Nor does it prove o(delta_R) for the whole D sector. NA already pays the stronger o(delta_R) scale on bounded-diameter mark sectors; the present upper bound deliberately allows arbitrary separation and only claims O(delta_R). A possible fixed positive multiple of delta_R from genuinely nonlocal repeated pairs is not ruled out. No uniform positive native amplitude can be inferred or excluded by these unweighted restricted TV statements.

## 5. Limits, observation class and attribution

The probability spaces and proper terminal laws are those of the actual infinite critical model at fixed physical marks. Their existence, finite lifetime and UI terminal density are adopted at PCC/NFK's stated scope, not derived from a bare optional-stopping limit. FKM3–12 are then operations on these actual probabilities. Their Hahn parts are finite measures, so all constructed output kernels are well-defined on the entire record sigma-field. FKM4's finite-horizon convergence is justified after the terminal contract, in that direction.

The Gaussian step restores the original complete summable mark law at each fixed R. Countably many conditional kernels are measurable without a uniform algorithm or uniform expected sampling time; all error sums are bounded by probabilities and Tonelli applies. R varies only afterwards. No source cutoff, change of c_R or V_R, reselected SQ family, terminal overshoot deletion, or future success conditioning is introduced. A smaller common observation has its own pushed-forward P,Q and can be analyzed by the same elementary measure algebra, but its defect can be smaller; the proper-T numerical values are not asserted unchanged.

The attaining kernels are arbitrary probability kernels using the complete FK connection bit and externally sampled target record distributions. They are not a causal physical reconstruction, not the Bayes reverse of a given coupling, and not a realization of a selected original spin. Conversely the input-ignoring Q kernel in FKM15 is valid even when that bit is unavailable, precisely because it claims only a restricted statistical approximation. A completed density may amplify the small mark sector; none of these bounds can be moved to a completed/native response without its own original weighted comparison.

MPK and NFK own the general domination/stability mechanism and the original natural-input obstruction respectively. The clipping/Hahn construction is elementary probability algebra, presented self-contained rather than advertised as a new general statistical theorem. Its exact saturation for the actual NFK input and proper record, the strict domain distinction for the spin projection, and the unchanged-prior whole repeated-sector accounting are the present application. NA owns the earlier local-sector scale and the repeated-defect/Gaussian comparison, now independently reviewed; WS/GW retain their upstream roles. Neither this author nor a later reviewer gains an extra ancestor vote.

All new mathematics is analytic. There is no mathematical program, graph scan, numerical experiment, symbolic computation or received-helper execution. Root gave only the research problem and coordination, and no new proof content was given to the independent reviewer before its old-source preparation freeze. The original non-Gaussian fixed-power conformal-limit goal, a selected-spin channel, the complementary four-mark sector and the completed native positive-response interface remain OPEN.
