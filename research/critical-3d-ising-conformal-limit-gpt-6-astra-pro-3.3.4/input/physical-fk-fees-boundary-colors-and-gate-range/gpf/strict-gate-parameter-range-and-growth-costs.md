# Strict parameter range and growth costs for attachment response gates

Ising 3.3.4. GPF-v1. Sole new author: /root. Author candidate, pending one separate complete nonauthor review. The original non-Gaussian conformal-limit problem remains **OPEN**.

The reviewed DGT theorem already pays an actual attachment response tail on a specified record family. This note determines precisely when its fixed strict moment parameters are compatible and determines the infimum of its displayed sufficient power cost. It also supplies a fully fixed improvement on the same \(E_1\). These are consequences of the stated DGT, OPRM and GRC contracts; they are not new density or root-moment theorems. No positive response input, endpoint moment or all-real conclusion is added.

## 1. The fixed original experiment and the paid interface

Retain the entire DGT1–4 experiment. At each real \(R\ge1\), the covariance is the prescribed critical free zero-field nearest-neighbor \(\mathbb Z^3\) covariance, and
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 \lambda_R=\sum_z w_R(z)G_{0z},\quad
 V_R=\sum_{a,b}w_R(a)w_R(b)G_{ab},\quad
 \pi_R(a,b)=w_R(a)w_R(b)G_{ab}/V_R .
 \tag{GPF1}
\]
The original \(\mathbf P_R\) uses two ordered priors \(\pi_R(a,b)\pi_R(x,y)\) and complete integer currents with conditional boundaries \((a\triangle b,\varnothing)\). The second pair remains target marks. Positive even counts, coincident physical labels, the two actual currents, the original NS rule, proper stop, every already admitted finite cap and its actual post-heavy hit factor are unchanged.

Let \(j_F\) be DGT2's actual completed attachment density, with one allocation factor and \(0\le F_k\le w_R(z_k)^\alpha\). Let \(Z=W_E/\lambda_R\) be its original possible-pool mass, including isolated observations. Let \(D\ge0\) be DGT4's full-graph physical response with denominator \(\lambda_RV_RW_E\), set to zero at a zero pool. Padding is conditioned only in the original unselected parity field. The later physical colors and channel are exactly DGT's; neither the score nor a new selection is inserted into that padding law.

Use precisely DGT5/OPRM28/GRC3's records:
\[
 \Xi(R)=\sum_z e^{-|z|^2/(4R^2)}G_{0z},\quad
 s_j=\log_2\Xi(2^j),\quad
 I_\eta=\{j\ge1:s_j-\eta j>\max_{0\le i<j}(s_i-\eta i)\},\quad
 E_\eta=\bigcup_{j\in I_\eta}[2^j,2^{j+1}) .
\]
Fix \(0<\eta<3/2\). The available strict endpoints and DGT compatibility requirements are
\[
 \begin{gathered}
 S_\eta=\frac3{3-\eta},\qquad
 P_\eta=2+\frac{2\eta}{3-2\eta}
       =\frac{2(3-\eta)}{3-2\eta},\\
 1<s<S_\eta,\qquad 1\le r_d,r_g<P_\eta,\qquad
 1<q<2,\qquad \alpha=1-\frac1q,\qquad
 \frac qs+\frac{q-1}{r_d}\le1,\qquad r_g\alpha>1 .
 \end{gathered}
 \tag{GPF2}
\]
All parameters are chosen before \(R\) varies. The initial \(s\) moment and both original-\(\mathbf P_R\) root moments are supplied on this same \(E_\eta\). In particular \(r_d\) pays the joint density bound and \(r_g\) pays the pool tail; they need not be equal.

For each such choice, the already reviewed DGT8–11 gives finite constants, independent of the selected real \(R\) and every admitted finite cap, with
\[
 \begin{gathered}
 \|j_F\|_q\le C_{\rm den}\lambda_R^\alpha,\qquad
 0\le m_R=Ej_F\le3,\qquad
 \gamma=r_g\alpha-1>0,\\
 {\cal J}_R=E[j_FD]<\infty,\qquad
 0\le{\cal J}_R-{\cal J}_{R,L}
 \le C_{\rm tail}\lambda_R^\alpha\log(eL)L^{-\gamma},
 \qquad {\cal J}_{R,L}=E[j_FD1_{\{Z\le L\}}],\quad L\ge1 .
 \end{gathered}
 \tag{GPF3}
\]
We use this as a paid theorem. In particular no independence of \(j_F,Z\) or the physical variance is added. Zero norm or zero pool gives zero unnormalized response; it does not define a normalized zero-mass law.

## 2. Eliminate the joint-moment parameter exactly

For \(1<s<S_\eta\), \(1\le r_d<P_\eta\), put
\[
 A(s,r_d)=\frac{r_d(s-1)}{s(r_d+1)} .
\]
Since \(q=1/(1-\alpha)\), the joint condition in GPF2 is equivalent to
\[
 \frac{1/s+\alpha/r_d}{1-\alpha}\le1
 \quad\Longleftrightarrow\quad
 \alpha\le A(s,r_d).
 \tag{GPF4}
\]
Every denominator here is positive. The factorization
\(A(s,r_d)=(1-1/s)\,r_d/(r_d+1)\) shows strict increase in each parameter. Thus the supremum over their strict source ranges is
\[
 A_*(\eta)=\frac{P_\eta(S_\eta-1)}{S_\eta(P_\eta+1)}
 =\frac{2\eta(3-\eta)}{3(9-4\eta)},\qquad
 0<A(s,r_d)<A_*(\eta)<\eta/3<1/2 .
 \tag{GPF5}
\]
The supremum is not attained. Conversely, for every one fixed \(0<\alpha<A_*(\eta)\), continuity and monotonicity permit fixed strictly interior \(s,r_d\) with \(\alpha<A(s,r_d)\). One first fixes \(\alpha\), then these parameters. This is not an \(R\)-dependent choice or an endpoint moment assertion. The upper bound by \(1/2\) makes \(q<2\) automatic for these constructed choices.

## 3. Exact feasibility threshold of this DGT interface

There exist parameters satisfying all of GPF2 if and only if
\[
 P_\eta A_*(\eta)>1
 \quad\Longleftrightarrow\quad
 g(\eta):=4\eta^3-48\eta^2+126\eta-81>0 .
 \tag{GPF6}
\]

For necessity, every allowed choice satisfies
\(1<r_g\alpha<P_\eta A_*(\eta)\).
For sufficiency, if \(P_\eta A_*>1\), fix
\(1/P_\eta<\alpha<A_*\), then fix
\(1/\alpha<r_g<P_\eta\), and finally use Section 2 to choose fixed \(s,r_d\) with \(A(s,r_d)>\alpha\). These choices fulfill all strict ranges and the joint inequality. Since
\[
 P_\eta A_*(\eta)-1
 =\frac{g(\eta)}{3(3-2\eta)(9-4\eta)},
\]
and this denominator is positive on the stated interval, the polynomial criterion is exact.

There is exactly one zero \(\eta_*\) of \(g\) in \((0,3/2)\), and
\[
 \frac{39}{40}<\eta_*<\frac{49}{50}<1,\qquad
 g(39/40)=-\frac{1161}{16000}<0,\qquad
 g(49/50)=\frac{4549}{31250}>0 .
 \tag{GPF7}
\]
Indeed \(g'(\eta)=12\eta^2-96\eta+126\) is decreasing on \([0,3/2]\) and has value \(9>0\) at the right endpoint. Hence \(g\) is strictly increasing there. Its values at zero and \(3/2\) are \(-81\) and \(27/2\). The intermediate value theorem proves existence and uniqueness; the displayed rational substitutions locate it without a numerical root finder.

Consequently this strict fixed-parameter interface is available exactly for \(\eta_*<\eta<3/2\). At \(\eta=\eta_*\), the unattained endpoint product is only one, so no allowed strict choice works. For \(\eta<\eta_*\) it likewise does not work. This is a statement about compatibility of these particular paid moment inputs and DGT's tail condition. It is not a lower bound on the actual response tail or a prohibition on other Ising arguments.

## 4. Infimum of the displayed sufficient power cost

For an admissible choice define
\[
 b_{\rm par}=\frac{\alpha}{\gamma}
 =\frac1{r_g-1/\alpha}.
\]
On its positive-denominator domain this decreases strictly when either \(\alpha\) or \(r_g\) increases. Sections 2–3 therefore give
\[
 \inf_{\text{GPF2}} b_{\rm par}
 =b_*(\eta):=\frac{A_*(\eta)}{P_\eta A_*(\eta)-1}
 =\frac{2\eta(3-\eta)(3-2\eta)}{g(\eta)}
 \quad(\eta>\eta_*).
 \tag{GPF8}
\]
Every individual allowed choice has \(b_{\rm par}>b_*\). To justify that this is the infimum, approach \(A_*\) and \(P_\eta\) by strictly interior fixed numbers in the feasible region; the continuous positive denominator approaches \(P_\eta-1/A_*\). For each such pair, choose strictly interior \(s,r_d\) by Section 2. This approximates the displayed infimum over parameter choices, with no limit in \(R\) taken at an endpoint.

Here is its precise response consequence. For any one fixed \(b>b_*(\eta)\), select one admissible tuple with \(b_{\rm par}<b\), and keep it fixed. Set
\[
 B_R=1+R+\lambda_R,\qquad L_R=2B_R^b .
 \tag{GPF9}
\]
Since \(\lambda_R\le B_R\) and \(B_R\ge R\), GPF3 is at most a fixed constant times
\[
 (1+\log B_R)B_R^{\alpha-b\gamma}\longrightarrow0
 \qquad(R\to\infty,\ R\in E_\eta).
\]
The exponent is negative by the actual choice \(b>b_{\rm par}\). Constants may be large and depend on all the fixed choices.

For \(b\le b_*(\eta)\), no tuple in GPF2 satisfies the sufficient cancellation inequality \(b\gamma>\alpha\). That is the entire necessity assertion in the power statement. We do not claim that the true tail fails to vanish at those gates, that this upper bound is sharp for the actual critical model, or that every other use of the same moments has this cost. In particular the phrase “infimum” concerns the displayed sufficient fixed-parameter calculation using \(\lambda_R\le B_R\). It does not optimize the complete observation channel or a different scale normalization.

Two useful exact values are
\[
 b_*(1)=4,\qquad b_*(5/4)=\frac{35}{149}.
\]
Thus every fixed power greater than \(4\) is available on the same \(E_1\), and every fixed power greater than \(35/149\) is available on the same \(E_{5/4}\). Their existing DGT examples \(70/3+\varepsilon\) and \(1/3+\varepsilon\) are not infimal within this interface. None of the displayed infima itself is an attained parameter choice.

## 5. One fully fixed improved choice on the same \(E_1\)

For a concrete improvement requiring no limiting selection of source orders, choose
\[
 \eta=1,\quad s=\frac{299}{200},\quad
 r_d=r_g=\frac{399}{100},\quad
 q=\frac{34}{25},\quad q'=\frac{34}{9},\quad
 \alpha=\frac9{34}.
 \tag{GPF10}
\]
Here \(s<3/2=S_1\) and \(r_d=r_g<4=P_1\). Written rational arithmetic gives
\[
 \begin{gathered}
 \frac qs+\frac{q-1}{r_d}
 =\frac{272}{299}+\frac{12}{133}
 =\frac{39764}{39767}
 =1-\frac3{39767}<1,\\
 \gamma=\frac{399}{100}\frac9{34}-1
        =\frac{191}{3400},\qquad
 \tau=\left(\frac1{q'}-\frac1{r_g}\right)^{-1}
     =\frac{13566}{191},\qquad
 \frac{\alpha}{\gamma}=\frac{900}{191}.
 \end{gathered}
 \tag{GPF11}
\]
The root order \(399/100\) is paid by OPRM with the one fixed odd order \(n=601\). At \(\eta=1\), its integrated-square tail exponent is
\[
 a_n=\frac{2(n-2)}{n+1},\qquad
 a_{601}=\frac{599}{301},\qquad
 a_{601}-(399/100-2)=\frac1{30100}>0 .
 \tag{GPF12}
\]
This is exactly the strict inequality required by OPRM27's Tonelli integration. There is no fourth-moment endpoint, \(n\)-uniform constant or \(R\)-dependent order here.

For every original score \(F_k\le w_R(z_k)^{9/34}\), GPF3 consequently yields
\[
 0\le{\cal J}_R-{\cal J}_{R,L}
 \le C_1\lambda_R^{9/34}\log(eL)L^{-191/3400},
 \qquad R\in E_1,\quad L\ge1 .
 \tag{GPF13}
\]
Taking \(L_R=2(1+R+\lambda_R)^{900/191+\varepsilon}\), with any fixed \(\varepsilon>0\), makes this absolute tail vanish. The exponent \(900/191\) is strictly smaller than DGT14–17's \(70/3\), since \(2700<13370\). Scores bounded by \(\sqrt{w_R(z_k)}\) are included in both bounds because \(0<w_R\le1\) and \(9/34<1/2\). The improvement therefore holds on the common square-root score class. GPF13's full class \(F_k\le w_R(z_k)^{9/34}\) contains that common class and is contained in DGT14's class \(F_k\le w_R(z_k)^{7/27}\); a larger admissible class than the old DGT14 class is not asserted.

The high fixed order can worsen constants. No claim about numerical usefulness, finite-scale accuracy or efficient moment evaluation is intended; all arithmetic above is hand analysis.

## 6. Scale abundance and its tradeoff

The already proved GRC record count gives, for these exact sets,
\[
 \overline d_{\log}(E_\eta)\ge\frac{3/2-\eta}{3-\eta}
 \quad(0<\eta<3/2),\qquad
 \underline d_{\log}(E_\eta)\ge\frac{4/3-\eta}{3-\eta}
 \quad(0<\eta<4/3).
 \tag{GPF14}
\]
In particular the \(E_1\) improvement keeps lower logarithmic density at least \(1/6\) and upper logarithmic density at least \(1/4\); the \(E_{5/4}\) improvement keeps the former lower bound \(1/21\).

For \(\eta_*<\eta<1\), feasibility now applies to \(E_\eta\supseteq E_1\). To see the inclusion, if a fixed j is a strict record at a larger parameter, all inequalities \(s_j-s_i>\eta(j-i)\), \(0\le i<j\), also hold at a smaller parameter. The same half-open interval is then selected. We assert inclusion, not strict inclusion of the actual sets.

As \(\eta\) decreases to \(\eta_*\) from above, the numerator in GPF8 stays positive and \(g(\eta)\) decreases to zero, so \(b_*(\eta)\) tends to infinity. Moreover \(P_\eta=2+2\eta/(3-2\eta)\) increases strictly with \(\eta\), and \(A_*(\eta)=(\eta/3)P_\eta/(P_\eta+1)\) does likewise. Hence \(b_*=1/(P_\eta-1/A_*)\) decreases strictly with \(\eta\) on the feasible interval. The enlarged available record interface therefore carries an increasing sufficient gate cost as \(\eta\) decreases. The record parameter is not the spin scaling dimension. Positive upper or lower logarithmic density does not give intersection with an independently prescribed deficit-collapse family, bounded gaps, scale dilation closure or an all-real theorem.

## 7. Retain the original observation cost and the unpaid response premise

Absolute tail convergence supplies no lower bound on \({\cal J}_R\). If a separate actual positive sequence \(a_R\le{\cal J}_R\) is proved on the same family, one still needs
\(\lambda_R^\alpha\log(eL_R)/(a_RL_R^\gamma)\to0\)
before claiming \({\cal J}_{R,L_R}\ge a_R/2\). A fixed positive lower bound, if separately available, is sufficient with GPF9.

For completeness, let the original channel intensity obey \(0<\alpha_R^{\rm ch}\le\alpha_0\), and put \(H_q=(8q'/e)3^{1/q'}\), \(\overline B_R=C_{\rm den}\lambda_R^\alpha\). DGT18's bounded sine observable is formed from the unchanged original outputs on \(E\). Its already proved response and energy bounds apply with the explicit frequency constraint
\[
 \begin{gathered}
 0<\theta_R^2\le
 \min\left\{1,\frac{3e^{-1}a_R}
 {4H_q\overline B_RL_R^2\alpha_0}\right\},\\
 \mathfrak r_R\ge\frac{e^{-1}}4\theta_R^2\alpha_R^{\rm ch}a_R,\qquad
 \mathscr E_R\ge
 \frac{e^{-2}\theta_R^4(\alpha_R^{\rm ch})^2a_R^2}{16m_R}
 \ge\frac{e^{-2}\theta_R^4(\alpha_R^{\rm ch})^2a_R^2}{48}.
 \end{gathered}
 \tag{GPF15}
\]
Positive response ensures \(m_R>0\) and \(\overline B_R>0\); at zero mass no normalized conditional law is formed, and at zero intensity only zero signal is asserted. The first energy denominator is the actual attachment mass, not a chosen normalization.

Smaller sufficient gates do not remove the factors \(\lambda_R^\alpha L_R^2\) or the potentially shrinking \(\theta_R\). Neither GPF8 nor GPF13 optimizes their combined cost. No nonvanishing coefficient of \((\alpha_R^{\rm ch})^2\), positive native surplus or native-versus-physical comparison is proved.

## 8. Provenance, complete review request and original target

The direct mathematical sources are DGT, OPRM and GRC, each with its exact complete nonauthor review. Root has personally reread all six complete bodies for this candidate and retained its previous complete source/reception records. DGT's author main, complete author source ledger/freeze, complete review ledger/freeze and actual author acceptance remain exact old objects. Their source roles do not give new independent votes here. GRC's canonical publication prefix is distinguished from its reviewed raw body in the ledger.

Root authored DGT and coauthored OPRM earlier; those roles are disclosed. The prospective reviewer has been kept outside this candidate's formation and will receive its actual frozen package only after freeze. AFN, BCO, BCR and FM are not proof inputs. Source preparation on their unrelated contracts supplies no premise here. No new theorem or draft was sent to a prospective GPF reviewer before freeze.

A complete review should check all GPF1–15 and every unnumbered assertion, especially both directions of feasibility, the unattained endpoint, the precise scope of the power infimum, all fixed rational parameters including \(n=601\), the same-law and same-family quantifiers, source attribution, finite-cap scope, zero cases and the full observation cost. It should not approve the formula by endpoint substitution alone.

The critical complete-current construction and all full Gaussian source restorations are already adopted at each fixed \(R\). This note changes only fixed theorem parameters after those constructions. It constructs no infinite-cap process, conditional-history moment, growing-hole estimate or whole infinite-current total variation. It proves no small actual \(\kappa_w\), inverse-normalizer fee restoration, unweighted query-origin escape, fixed-cut positive weighted boundary pair mass or positive selected response.

The original goal remains the fixed critical power \(c>0\), \(\Delta_\sigma\in(1/2,1)\), convergence of the prescribed lattice field along all positive real meshes without subsequences to one real tempered field, every real Schwartz mixed moment, non-Gaussianity of that same field, scalar OS including clustering, smooth separated kernels with normalized two-point function, and covariance under every finite-admissible Möbius map including special conformal transformations. The already paid conditional bridges retain their actual premises. This parameter theorem alone does not pay the remaining model-specific inputs. **Original problem: OPEN.**

All new mathematics is written analysis. Executed operations are restricted to self-authored text/JSON/path/byte/hash/Git-tree metadata, with Python only through uv. No mathematical program, enumeration, simulation, CAS, formal checker or received-helper code body was executed, imported or read. No old frozen file, peer unit, shared instruction or remote ref is changed during formation.
