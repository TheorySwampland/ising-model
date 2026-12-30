# Original coarse-data reliability and overlap-energy activation budget

Ising 3.3.4; MWA v1 candidate, 2026-10-12 UTC. Mathematical author: /root/explore_activation. **Unreviewed candidate for root integration; no independent nonauthor verdict is claimed.** The original all-real-mesh non-Gaussian conformal scaling-limit problem remains OPEN.

**Result.** Keep AEV's original physical measure, supported actual-loss restriction, and precise coarse information. The elementary finite-edge magnitude comparison gives a lower bound by the complete Bernoulli reliability of all still available root-to-target witnesses. This reliability dominates the earlier shortest-witness factor. Its threshold can replace the depth threshold in the already established paid region without increasing that region's numerical budget. A Gram energy of overlapping witnesses supplies an explicit lower bound, and disjoint witness families give a depth-unrestricted conditional paid sector. Neither the existence nor the physical mass of sufficiently rich witness families is proved.

## 1. Exact retained physical contract

Use [AEV]'s original critical free zero-field nearest-neighbour model, its ordered physical generating marks, independent ordered target pair, original nominal query policy, ordinary completion, stopping conventions, cap and Far rule. The two coordinates in the target pair are not separately independent. Repeated physical marks remain in the physical law. Put
\[
 p=a_\beta=1-\operatorname{sech}\beta_c\in(0,1),\qquad
 B_L=Q_L(x)\cup Q_L(y),\qquad
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
 \tag{MWA1}
\]
The parameter \(p\) is the single-current even-count positivity constant; it is not AEV's \(t=\tanh\beta_c\), its actual heavy-answer probability, or a new physical coupling.

At a fixed supported live heavy-fee history \(\lambda\in\mathscr I_+\), AEV2–5 has
\[
 \Pi_\lambda^{\rm orig}
   =\alpha_\lambda\otimes\Upsilon_\lambda,\qquad
 \alpha_\lambda=P_{D_\lambda}^{A_\lambda},\qquad
 \mathcal G_\lambda=\mathcal G_\lambda^{2,q1}
   =\sigma\!\left(N_2,(N_f^{(1)})_{f\in F_k\cup\{e_k\}}\right).
 \tag{MWA2}
\]
Here \(D_\lambda\) is the remaining unread first-current graph after the current answer. The complete actual second current and every queried first-current integer count belong to \(\Upsilon_\lambda\), and the first unread factor is independent of them at this fixed history. The actual second-source mixture is unchanged; the auxiliary test source is never substituted for it.

For \(X=C,K,E\), the exact fee is
\[
 \begin{gathered}
 \mathcal X(bF)
 =\sum_{\lambda\in\mathscr I_+}\mathcal W_\lambda|\mathfrak d_\lambda|
      b_\lambda E_{\Pi_\lambda^{\rm orig}}[d_{X,\lambda}F_\lambda],\\
 \mathcal W_\lambda
 =\frac{w_aw_bw_xw_y}{V^2}t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
       \frac{s_2}{s'}G_0(x,y)L_km_\lambda,\qquad
 \mathcal W_\lambda|\mathfrak d_\lambda|
 =\mu_k(\beta_k)\pi(x,y)p_\eta m_\lambda h_\lambda,\\
 d_C=\omega\mathfrak t/\varpi,\quad
 d_K=c\mathfrak t/\varpi,\quad
 d_E=\mathbf1_{\{c>1/2\}}(\omega d_K-1)_+,\qquad
 \bar d_X=E_{\alpha_\lambda}d_X\le1,\quad d_E\le d_C.
 \end{gathered}
 \tag{MWA3}
\]
All symbols and all zero-before-division conventions are those of AEV2–5. In particular \(\mathfrak d_\lambda\) is the determinant, distinct from the activation depth \(\mathsf d_k\). The multiplier \(b_\lambda\in[0,1]\) is original-history predictable. A completion restriction \(F_\lambda\in[0,1]\) may depend on the actual full completion.

Retain exactly the repaired supported loss
\[
 h_k^+=\mathbf1_{\{\lambda_k\in\mathscr I_+\}}h_k,\qquad
 0\le h_k^+\le h_k,\qquad \sum_kh_k^+\le\sum_kh_k\le\Lambda.
 \tag{MWA4}
\]
Excluded fee nodes need not have zero original loss \(h_k\). AEV6 says that for coarse-measurable \(F_\lambda\),
\[
 \mathcal X(bF)=E_{P^{\rm full}}\sum_k
 h_k^+m_{\lambda_k}b_{\lambda_k}\bar d_{X,\lambda_k}F_{\lambda_k}.
 \tag{MWA5}
\]
This projection is adopted only on \(\mathcal G_\lambda\). Unaveraged densities need not be at most one, and this identity is not extended to restrictions using hidden first-current data.

The same original full-sample event
\(\mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\}\)
is used at every index, where \(K\) is the original generating rooted union component. The retained input is
\(P^{\rm full}(\mathsf{Bad}_L)\le b_R(L)\).
The original source-component facts remain the AEV/P57 contract; they do not follow merely from local current convergence.

## 2. The finite increasing-event comparison

Fix a retained graph \(D\), finite feasible source \(A\) with \(g_D(A)>0\), finite edge set \(F\subset E(D)\), and an increasing function
\(\varphi:\{0,1\}^{F}\to[0,\infty)\).
Let \(\mathbb P_p^F\) be independent Bernoulli edge variables with parameter \(p\). Then
\[
 E_{P_D^A}\varphi((\mathbf1_{\{n_f>0\}})_{f\in F})
 \ \ge\
 E_{\mathbb P_p^F}\varphi((\omega_f)_{f\in F}).
 \tag{MWA6}
\]

**Proof.** On a finite free graph, condition on the entire first-current parity configuration. The magnitude laws are independent between edges. A positive odd count has probability one, while a positive even count has probability \(p\). Conditional on that parity vector, use independent uniform variables \(U_f\), set \(\omega_f=\mathbf1_{\{U_f\le p\}}\), and set the positivity indicator to \(\mathbf1_{\{U_f\le p_f\}}\) with \(p_f\in\{p,1\}\). This is a coordinatewise domination of the conditional positivity vector. Increasing \(\varphi\) and averaging the parity law proves the finite-graph inequality. The source constraint affects the parity law, but not the conditional magnitude factors.

For the critical free kernel, keep \(A,F,D\) fixed and exhaust \(D\) by finite free boxes. [CK4–9] gives total variation convergence of the entire count vector on \(F\), with its actual positive source denominator and eventual finite-box feasibility. The test in MWA6 is bounded because its argument takes values in a finite set; it therefore passes through that TV limit. No conditioning on an infinite full parity field, full-record TV convergence, or uniform growing-\(F\) estimate is used.

This is the multivariate form of the elementary magnitude argument used in AEV7. The now published [P58], PEF12–14, proves the stronger finite-set magnitude kernel conditional on all outside counts and the finite parity vector; MWA6 is also an immediate increasing-event corollary after averaging that kernel. The proof above is included to make the exact comparison and its fixed-edge critical passage explicit. Lower bounds for separate intersections alone would not justify arbitrary unions; the conditional product comparison supplies the required extra step. Neither the finite positive-edge domination nor a new general finite-energy principle is claimed as a new result here.

## 3. A measurable complete reliability on the original coarse data

On \(\mathcal G_\lambda\), let
\[
 J_\lambda=\operatorname{supp}_+(N_2)
       \cup\operatorname{supp}_+(N_1|_{F_k\cup\{e_k\}}).
\]
Treat \(J_\lambda\) as its known positive edge set. No finiteness assumption on its components is used. Only edges in \(E(D_\lambda)\setminus J_\lambda\) can be added. A queried first-zero edge absent from the second support remains unavailable.

Fix one deterministic enumeration \(e_1,e_2,\ldots\) of all lattice edges and put
\[
 F_{\lambda,N}=(E(D_\lambda)\setminus J_\lambda)
                       \cap\{e_1,\ldots,e_N\}.
\]
For each \(H\subset F_{\lambda,N}\), write \(I_\lambda(H)=1\) if a finite path from \(a\) or \(b\) to \(B_L\) exists in \(J_\lambda\cup H\), and zero otherwise. Define
\[
 \begin{split}
 \rho_{\lambda,N}
  &=\sum_{H\subset F_{\lambda,N}}
        p^{|H|}(1-p)^{|F_{\lambda,N}|-|H|}\,I_\lambda(H),\\
 \rho_\lambda&=\lim_{N\to\infty}\rho_{\lambda,N}
              =\sup_N\rho_{\lambda,N}.
 \end{split}
 \tag{MWA7}
\]
These are analytic comparison observables of the existing coarse data; no current is actually resampled and no query policy is changed.

For a fixed finite \(H\), the condition \(I_\lambda(H)=1\) is a countable union of finite-path conditions in \(J_\lambda\), hence is coarse-measurable. There are finitely many possible values of \(F_{\lambda,N}\), so the finite sum in MWA7 is measurable. Adding available Bernoulli edges cannot destroy a path; coupling the finite products gives
\(0\le\rho_{\lambda,N}\le\rho_{\lambda,N+1}\le1\).
Thus \(\rho_\lambda\) is coarse-measurable. Equivalently, it is the Bernoulli root-to-target connection probability after contracting the known graph, but MWA7 defines it without a quotient graph or an infinite coupling theorem.

For each fixed coarse datum, MWA6 applied to the finite increasing event \(I_\lambda\) gives
\[
 E_{\Pi_\lambda^{\rm orig}}
 [\mathbf1_{\{K\cap B_L\ne\varnothing\}}\mid\mathcal G_\lambda]
 \ \ge\ \rho_{\lambda,N}.
\]
The known data are held fixed only in this comparison; the full \(K\) is recompleted under the original unread first-current kernel. Supremizing the inequalities in \(N\) gives
\[
 q_\lambda:=
 E_{\Pi_\lambda^{\rm orig}}
 [\mathbf1_{\mathsf{Bad}_L}\mid\mathcal G_\lambda]
 \ \ge\ \rho_\lambda\ \ge\ p^{\mathsf d_\lambda}.
 \tag{MWA8}
\]
The last inequality follows by putting the finite minimum-depth witness of AEV8–10 into a sufficiently large \(F_{\lambda,N}\). The conventions are \(p^\infty=0\), \(\rho_\lambda=1\) if a known path already exists, and \(\rho_\lambda=0\) if no finite path can exist even after all available unread edges are added.

The limiting operation here takes suprema of exact inequalities for an already constructed critical kernel. It does not pass a nonlocal connection event through finite-volume cylinder convergence. A datum-dependent finite witness or finite witness family takes values in a countable collection, so all such comparisons use the same fixed-history kernel without a growing-source or growing-box assertion.

## 4. All-index physical fee payment

For any original predictable \(0\le b\le1\), each of the three original fees satisfies
\[
 \boxed{\quad
 \mathcal X(b\rho)\le\min\{J_{0,R}^{\rm FJA},\Lambda b_R(L)\},
 \qquad X=C,K,E.
 \quad}
 \tag{MWA9}
\]
Here \(J_{0,R}^{\rm FJA}=\sum_{\lambda\in\mathscr I_+}
\mathcal W_\lambda|\mathfrak d_\lambda|\le3\) is exactly the AEV/P57 common mass.

**Proof.** Project the density first using MWA5; then drop only the bounded factors \(m,b,\bar d_X\). MWA8 gives
\[
 \begin{aligned}
 \mathcal X(b\rho)
 &\le E_{P^{\rm full}}\sum_k h_k^+\rho_{\lambda_k}
 \le E_{P^{\rm full}}\sum_k h_k^+q_{\lambda_k}\\
 &=E_{P^{\rm full}}\!\left[
       \left(\sum_kh_k^+\right)\mathbf1_{\mathsf{Bad}_L}\right]
 \le \Lambda b_R(L).
 \end{aligned}
 \tag{MWA10}
\]
For the equality, fix an index, supported legal history and its actual heavy answer. Its value \(h_\lambda\) is fixed; integrate the \(\Upsilon_\lambda\) datum and then its independent \(\alpha_\lambda\) completion. Sum those disjoint pieces with their unchanged original masses. Nonnegative Tonelli gives precisely the same equality as repaired AEV11, with \(h^+\) retained throughout. The final completed-sample event is the same for every index. No global filtration for these different conditional fields, finite mean query count, or vanishing original loss at excluded nodes is asserted.

For each deterministic \(0<u\le1\), positivity gives
\[
 \boxed{\quad
 \mathcal X(b\,\mathbf1_{\{\rho\ge u\}})
 \le\min\{J_{0,R}^{\rm FJA},u^{-1}\Lambda b_R(L)\},
 \qquad X=C,K,E.
 \quad}
 \tag{MWA11}
\]
These are separate fee bounds, not a bound on their sum with the same constant. Their direct connected-fee line uses no ordinary-loss comparison. For any coarse \(0\le\psi\le\rho\), the same statements hold with \(\psi\) replacing \(\rho\).

The conditional activation probability in MWA8 is under the original completion. It is inserted only after the possibly unbounded fee density has been averaged on \(\mathcal G_\lambda\). Holding a hidden-first-current event fixed would invalidate this step.

## 5. An explicit overlap energy for arbitrary finite witness families

For a coarse datum, a witness is a finite set
\(B\subset E(D_\lambda)\setminus J_\lambda\)
such that \(I_\lambda(B)=1\). Let \(\mathcal B=(B_1,\ldots,B_m)\) be a nonempty finite family of witnesses, selected using only that coarse datum. Put
\[
 K^{\mathcal B}_{ij}=p^{-|B_i\cap B_j|},\qquad
 \operatorname{Cap}_p(\mathcal B)
 =\left[
    \min_{\substack{\theta_i\ge0\\\sum_i\theta_i=1}}
          \sum_{i,j}\theta_i\theta_jK^{\mathcal B}_{ij}
   \right]^{-1}.
 \tag{MWA12}
\]
The empty family has capacity zero. An empty witness gives capacity one. Repeated witnesses are harmless and can be removed. This energy is a quantity on missing-edge witnesses; it is not a native Ising two-point Green capacity or CCL's capacity.

The matrix is positive semidefinite without any matrix-inversion assumption. Indeed, under the independent Bernoulli variables on the finite union of the witnesses, let
\(Y_i=\mathbf1_{\{B_i\ {\rm all\ open}\}}/p^{|B_i|}\).
Then
\[
 E Y_i=1,\qquad E[Y_iY_j]=p^{-|B_i\cap B_j|}=K^{\mathcal B}_{ij}.
\]
For \(Y=\sum_i\theta_iY_i\), Cauchy–Schwarz on the event \(Y>0\) gives
\[
 1=(EY)^2
 \le P(Y>0)\,EY^2.
\]
Since \(Y>0\) implies at least one witness succeeds,
\[
 \boxed{\qquad
 \rho_\lambda\ge
 \mathbb P_p(\text{at least one }B_i\text{ is all open})
 \ge\operatorname{Cap}_p(\mathcal B).
 \qquad}
 \tag{MWA13}
\]
All matrix entries are at least one, so the minimizing energy is at least one; the compact probability simplex gives an attained finite minimum. Consequently the capacity lies in \((0,1]\). The formula for an empty witness follows by putting all weight on its sure indicator and using that lower bound on energy.

Let \(\mathfrak c_\lambda\) be the supremum of MWA12 over all nonempty finite witness families, with supremum zero if none exists. The collection of finite edge families is countable, witness admissibility is coarse-measurable, and each finite kernel depends only on that family and \(p\). Hence \(\mathfrak c_\lambda\) is measurable and
\[
 0\le p^{\mathsf d_\lambda}\le\mathfrak c_\lambda\le\rho_\lambda\le1.
\]
There is no measurable choice of an optimizer over all families needed. MWA9–11 apply to \(\mathfrak c\) and to the capacity of any coarse-measurably selected finite family.

This gives a correlation-sensitive lower bound: families with many heavily overlapping certificates are not counted as independent successes. It is only a lower bound on reliability; equality between the optimized energy capacity and reliability is not claimed.

## 6. Disjoint witnesses and a depth-unrestricted conditional paid sector

If the nonempty witnesses \(B_i\) are pairwise edge-disjoint, then the Bernoulli success events are independent. Only their missing-edge sets must be disjoint; the known positive portions of their paths may overlap. Writing \(r_i=p^{|B_i|}\),
\[
 \rho_\lambda\ge1-\prod_i(1-r_i)
              \ge1-\exp\!\left(-\sum_i r_i\right).
 \tag{MWA14}
\]
For comparison the same family has the exact overlap-energy value
\[
 \operatorname{Cap}_p(\mathcal B)=\frac{S}{1+S},
 \qquad S=\sum_i\frac{r_i}{1-r_i}.
\]
Indeed its energy is \(1+\sum_i\theta_i^2(r_i^{-1}-1)\), minimized by
\(\theta_i\) proportional to \((r_i^{-1}-1)^{-1}\).
This computation is an analytic minimization, not a numerical test.

Define the coarse packing score
\[
 \mathfrak s_\lambda
 =\sup_{\substack{\mathcal B\ {\rm finite}\\
            B_i\ {\rm nonempty,\ pairwise\ disjoint\ witnesses}}}
       \sum_i p^{|B_i|},
\]
with the empty supremum zero; set \(\mathfrak s_\lambda=\infty\) when a known path already exists. Countability makes this score measurable, even if it is infinite. Taking suprema of the continuous bounds in MWA14 yields
\(\rho_\lambda\ge1-e^{-\mathfrak s_\lambda}\).
Thus, for every fixed \(s>0\),
\[
 \boxed{\quad
 \mathcal X(b\,\mathbf1_{\{\mathfrak s\ge s\}})
 \le\min\left\{J_{0,R}^{\rm FJA},
          \frac{\Lambda b_R(L)}{1-e^{-s}}\right\},
 \qquad X=C,K,E.
 \quad}
 \tag{MWA15}
\]
No upper bound on the individual witness lengths occurs here. For example, the existence of \(n\) disjoint witnesses of length at most \(r\) implies
\(\mathfrak s\ge np^r\), so \(np^r\ge s\) is sufficient. The witnesses may all have lengths greater than any prescribed depth cutoff. Their needed multiplicity grows exponentially with length when \(p\) is fixed.

Consequently, on a stipulated positive-deficit collapse family with
\(\Lambda=\delta_R^{-\theta}\), \(0<\theta<1\), and
\(L=O(\log(1/\delta_R))\), every fixed-\(s\) sector in MWA15 has fee
\(O(\delta_R^{1-\theta}\log^3(1/\delta_R))\to0\), regardless of its minimum depth. This is a conditional geometric sector theorem: no such packing, its positive probability, its coverage of the actual deep remainder, or an independent scale family is constructed.

## 7. Replacement of the depth threshold in the established remainder

Use the unchanged pre-entrance window \(\mathsf M_k\) and three split events
\(\mathsf T_2,\mathsf T_{\rm gen},\mathsf T_\Sigma\) from AEV13. Their complements can involve unread first data. Define
\[
 \mathsf R_k^\rho(u)
 =\mathsf M_k\cap\{\rho_{\lambda_k}<u\}
       \cap\mathsf T_{2,k}^c\cap\mathsf T_{{\rm gen},k}^c
       \cap\mathsf T_{\Sigma,k}^c,\qquad
 \mathcal X_{\rm rem}^\rho(u)=\mathcal X(\mathbf1_{\mathsf R^\rho(u)}).
 \tag{MWA16}
\]
The exact combination proof in AEV §5 uses its inherited early/late/first-low and split bounds, then adds its depth bound, with a single ordinary comparison on the full paid complement. Repeat that same union domination with MWA11 in place of AEV12. This gives
\[
 \begin{gathered}
 \mathfrak B_R^\rho(u)=
 (J+u^{-1})\Lambda b_R(L)
 +(2p^{-1}+t^{-2})\Lambda h_Lq_*
 +2160/B_{\rm clk}^2+c_R\eta_0+\ell_R,\\
 0\le\mathcal C-\mathcal C_{\rm rem}^\rho(u)\le\mathfrak B_R^\rho(u),
 \qquad
 0\le\mathcal E-\mathcal E_{\rm rem}^\rho(u)\le\mathfrak B_R^\rho(u),\\
 0\le\mathcal K-\mathcal K_{\rm rem}^\rho(u)
       \le\mathfrak B_R^\rho(u)+t^{-2}\ell_R.
 \end{gathered}
 \tag{MWA17}
\]
Here all constants retain AEV13–14's definitions:
\(h_L=48L^2+4\) for integer \(L\ge1\), \(h_0=2\),
\(q_*=\lambda_R^2/V\le8\delta_R\), \(c_R=3-2\delta_R\), and
\(0\le\ell_R\le\delta_R\).
This uses AEV §5's proved component bounds, not an addition of its already combined AEV14 budget to a second activation budget. Future split restrictions are dropped before applying the coarse threshold estimate. The ordinary comparison is applied once on the entire new paid complement; neither a visible sector nor a first-current split is charged twice.

For \(u=p^M\), MWA8 gives
\[
 \mathsf R^\rho(p^M)\subseteq\mathsf R_M,\qquad
 \mathfrak B_R^\rho(p^M)=\mathfrak B_R(M,J,B_{\rm clk},\eta_0).
\]
Thus the remaining event is smaller or equal at the same numerical error bound. A strict inclusion under the actual physical law is not asserted. More generally, any deterministic \(u_R\in(0,1]\) satisfying
\(u_R^{-1}\Lambda b_R(L)\to0\)
is allowed. One may take \(u_R=\delta_R^\gamma\) with
\(0<\gamma<1-\theta\) on the stipulated family above.

All remaining fees are still the exact full joint integrals in MWA3. In particular the four Gaussian weights, \(s_2/s'\), actual second-source mixture, every queried magnitude, \(\varpi^{-1}\), and the excess positive part remain in their original places. No new estimate for \(\mathcal X_{\rm rem}^\rho(u_R)\) is proved.

## 8. Fixed-R exhaustion and the boundary supplied by P58

The new coarse score also has a fixed-R exhaustion, using the root-access and hit-support facts explicitly proved in [P58], PEF15–18. Let \(d_{{\rm geo},\lambda}\) be the distance in the deterministic remaining graph \(D_\lambda\) from \(A_\lambda\) to \(B_L\), with infinity if no such path exists. On the actual supported heavy branch every vertex of \(A_\lambda\) is linked to \(a\) or \(b\) using queried odd edges, including the current first edge when needed. Those edges belong to \(J_\lambda\). Therefore
\(\rho_\lambda\ge p^{d_{{\rm geo},\lambda}}\).

If \(d_{{\rm geo},\lambda}=\infty\), no first-current support on \(D_\lambda\) can have an \(A_\lambda\)-to-\(B_L\) path. The auxiliary hit event defining \(\mathfrak t_\lambda\) is then empty. Thus all three densities vanish there, including the excess with its positive part and the explicit zero-normalizer convention. It follows that
\[
 \rho>0\quad\text{almost everywhere for each of the three fee measures},
 \qquad
 \lim_{u\downarrow0}\mathcal X(\mathbf1_{\{\rho<u\}})=0
 \quad(X=C,K,E,\ R\text{ fixed}).
 \tag{MWA18}
\]
Indeed the sets on the left decrease to \(\{\rho=0\}\), which has zero fee measure, and each fee has finite total mass. The same statement holds after multiplying any fixed original completion restriction in \([0,1]\). This proof does not require P58's stronger auxiliary-component/path-family exhaustion or a new finiteness theorem for a multi-current union. Root access and the definition of the hit event suffice.

This is a corollary of P58's already established fixed-R path-support exhaustion and the present score definition, not a newly obtained uniform tail. It does not supply a lower bound on \(\rho\) simultaneously over histories or as \(R\) grows. In particular it does not justify
\(\mathcal X_{\rm rem}^{\rho}(u_R)\to0\) for a threshold satisfying the vanishing-budget requirement in Section 7.

P58's finite first-current certificates are a different interface: its fractional \(g\) keeps an eligible part of the original auxiliary hit integral and is compared, on full-exterior/finite-parity fibres, to the first-current split fee. Its cost is \(M p^{-r_{\rm f}}\epsilon_{\rm split}\), and its arbitrary original completed restriction remains on the unfilled side. The present \(\rho\) uses only the original \(\mathcal G^{2,q1}\) data and compares to the original generating-component event after the bounded projection. The two quantities and their conditional fields are not interchangeable.

The graph-distance sector alone is also not advertised as a new gain: P58's ambient near-source collar already pays it more strongly than the exponential path estimate. The present additional geometry is the known complete second support and the reliability of all available missing-edge witnesses, with overlap-sensitive lower bounds. No global inclusion ordering between every published paid region is claimed.

## 9. Explicit rejected shortcuts and residual limits

A large number of certificates does not by itself give large reliability. If every certificate in a chosen family contains a common missing-edge set \(C\), its Bernoulli success union is contained in the event that all edges of \(C\) are open, so that family's reliability is at most \(p^{|C|}\). Its overlap kernel has every entry at least \(p^{-|C|}\), hence its energy capacity is also at most \(p^{|C|}\). This is a statement about the chosen family; it bounds the complete \(\rho\) only if \(C\) is contained in every admissible root-to-target witness.

For an explicit finite comparison, take certificates
\(B_i=C\cup\{f_i\}\), with distinct \(f_i\notin C\).
Their success probability is exactly
\(p^{|C|}[1-(1-p)^m]\), bounded by \(p^{|C|}\) however large \(m\) is.
A corridor with one necessary witness of length \(r\) has reliability \(p^r\).
These are algebraic Bernoulli-network calibrations, not assertions that a supported critical cubic history has these configurations or positive fee. They explain why multiplicity without overlap control and mere finite accessibility do not close the deep sector.

A second rejected shortcut is to treat MWA6 as a conditional lower bound after tilting by \(d_X\), conditioning on a hidden first-current component, or revealing a finer cell exterior. The bounded mean in MWA5 is tied to its exact coarse field. The overlap capacity is therefore not automatically comparable to CCL's physical capacity or its source-weighted occupation. Those comparisons would require new estimates and exact conditional-law arguments.

For each fixed \(R\), increasing finite reliability approximations and MWA18's fee exhaustion are valid. They do not supply a rate uniform in \(R\), a uniform positive lower bound on \(\rho\) over the full supported fee space, or an interchange between a reliability threshold tending to zero and the physical scale limit. The candidate does not pay nonattachment carriers, inverse source cost, native capacity occupation, or the remaining low-reliability integral.

The present route supplies a concrete larger paid region and a quantitative condition on deep configurations. It proves no positive Binder amplitude, no required scale-family intersection, and no fixed-power all-real-mesh continuum field. Non-Gaussianity, all Schwartz mixed moments, OS with clustering, smooth normalized separated kernels, and full finite-admissible Möbius/SCT covariance remain open.

## 10. Direct sources and execution

[AEV] is the complete corrected author main and its complete independent review at immutable commit e7ac6a699f3cf6bf3d5c5ded392327cae8baad10, within the existing Ising 3.3.4 directory. Both complete local bodies were personally read and all five identities recomputed; the exact identities match their published counterparts. The initial aggregate displays were truncated; separate whole-body displays subsequently recovered every main and review line. AEV's old review history, including its one supported-loss repair, remains attached; reading that review supplies no new ancestor vote.

[CK4–9] is the fixed-source local-TV portion of the complete CK main at 8cf43680076945bcad620cf42f4b7826650024b9, in Ising 3.3.3. The complete main and complete review were personally read, with all five local identities checked against the immutable published identities. CK1's upstream critical spin input is an explicit adopted assumption. Its deeper FE/UC and other ancestors were not independently read in this exploration. CK's IIC exterior theorem and arbitrary-subgraph component finiteness are not used.

[P58] is the exact complete embedded main (593 LF) and final v2 review (347 LF) at commit daa9de820bce9fc90b2a2e055a5bd7ec77c19199. After parent root supplied their locator, this author personally read both entire bodies in bounded untruncated ranges and recomputed all five identities. A self-written JSON/hash check also bound both bodies to their exact raw-text pointers in the complete 7203-LF carrier. The carrier was parsed and identified, not semantically read in full; its remote binding was supplied by root's readback. P58's author and reviewer source ledgers, its superseded v1 review, and deeper SG/P57 ancestors were not personally read in this exploration. Their other actors' reading claims are not inherited.

P58's v2 review corrects inaccurate v1 reviewer descriptions of the auxiliary union, allocation and conditioning; the frozen author pair was unchanged. That corrected review remains one old review with its disclosed history, not a new vote from this author. MWA18 explicitly adopts P58's root-access/hit-support contract; the magnitude comparison is credited to its existing finite-set kernel as well as AEV's earlier argument. P58's separate first-current filling payment, fixed-R path-family exhaustion and near-source collar retain their original attribution. The Cauchy–Schwarz overlap-energy proof and the original coarse reliability transfer above are the new candidate steps. No complete-repository equivalence or priority search is claimed.

No mathematical program, finite-model enumeration, simulation or formal checker was executed. The only programs used were self-written text/JSON/hash metadata operations, with Python run through uv. No received helper, Git CLI, repository mutation, ref update or external communication was performed by this author. Only new local candidate files were created for root integration. No independent review of this candidate has yet been issued.

[AEV]: https://github.com/TheorySwampland/ising-model/blob/e7ac6a699f3cf6bf3d5c5ded392327cae8baad10/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-unread-edge-activation-budget.md
[CK4–9]: https://github.com/TheorySwampland/ising-model/blob/8cf43680076945bcad620cf42f4b7826650024b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-current-kernels-and-iic-exterior-disintegration.md
[P58]: https://github.com/TheorySwampland/ising-model/blob/daa9de820bce9fc90b2a2e055a5bd7ec77c19199/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-path-retention-and-projected-attachment-2026-10-09.json
