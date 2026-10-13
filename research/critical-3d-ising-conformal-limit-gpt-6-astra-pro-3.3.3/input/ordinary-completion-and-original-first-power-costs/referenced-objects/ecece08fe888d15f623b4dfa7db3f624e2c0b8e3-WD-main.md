# The actual whole-pool weak-dose coefficient and a bounded quadratic observer

**Complete analytic author candidate. Authors: /root/conformal_os_bridge and /root. The former developed the actual conditional matrix, weak-dose remainders and bounded observer; root supplied routing, author-side scope checks and the scalar-direction decomposition in WD26–28. Neither role is an independent review.** This manuscript has zero inherited review votes. The first proof checkpoint and all earlier author/reviewer packets are preserved unchanged.

For the original precolor selection and original stopped-pool Gaussian observer, the optimal prediction energy has an exact second-order coefficient: the weighted sum of squares of the actual selected conditional mixed-spin matrix. The same matrix defines an actual bounded pool test attaining the first-order optimal bounded response. The errors are uniform over the uncapped class \(0\le j_R\le\xi_R\) on one unchanged fixed IRM corridor. Their proof uses only separately fixed polynomial moments, even though a Gaussian likelihood appears at each individual record.

No positive macroscopic matrix mass is proved. A positive finite-radius entry, an ordinary \(j=1\) calibration, or a bounded positive-query block is not promoted to an original IRM response floor. The original critical non-Gaussian conformal scaling-limit goal remains OPEN.

## 1. Original law, observer and fixed orders

Use the constructed infinite free zero-field critical NN Ising state on \(\mathbb Z^3\), the complete Gaussian at every real \(R\ge1\), and its original units:
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 V_R=\mu_c(M_{w_R}^2),\quad
 \lambda_R=\sum_z w_R(z)G_c(0,z),\quad
 U={M_{w_R}^1M_{w_R}^2\over V_R}.
\tag{WD1}
\]
Write \(w,W,V,\lambda\) when R is fixed. Retain both independent ordered source priors and the original sourced-plus-vacuum currents:
\[
 \pi_R(a,b)={w_R(a)w_R(b)G_c(a,b)\over V_R},\qquad
 P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},\qquad
 \xi_R={g(a\triangle b\triangle x\triangle y)\over
                  G_c(a,b)G_c(x,y)},\quad 1\le\xi_R,\quad E_{P_R}\xi_R\le3 .
\tag{WD2}
\]
All repeated physical labels remain. The second current keeps its actual evolving residual source at a prefix. This is the original \(P_R\) law, not the proper four-source law. Let \(\mathscr D=\sigma(a,b,x,y,n_1,n_2,\beta)\) be the completed precolor data, with the original nominal policy and ordinary integer record \(\beta\). The pool \(E=E_\beta\) includes the root and queried-zero endpoints. A positive even current is never discarded.

Append the original kernel of CMU3–5 and P64: fair colors on complete raw current components, original equal-color augmentation coins, then independent fair first signs on complete augmented components. This law is \(\overline P_R\). Let \(j=j_R\) be any fixed \(\mathscr D\)-measurable density with \(0\le j\le\xi_R\). It may depend on currents and target marks absent from \(\beta\), but not on appended colors, spins or Gaussian noises. Put \(d\mathfrak F_R=j\,d\overline P_R\) and \(m_R=E_{P_R}j\le3\).

For deterministic finite \(\alpha\ge0\), use precisely
\[
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i\quad(z\in E,\ i=1,2),
 \qquad {\cal O}_\alpha=\sigma(\beta,Y_E^1,Y_E^2),\qquad X={W_E\over\lambda}.
\tag{WD3}
\]
The noises are independent standard Gaussians independent of the original experiment. One physical site has one noise in each replica, regardless of repeated marks. All Gaussian/noise extensions below keep the same \(\mathfrak F_R\). For \(m_R>0\), conditional expectations under this finite measure mean those under \(\mathfrak F_R/m_R\). Define
\[
 u_\alpha=E_{\mathfrak F_R/m_R}[U\mid{\cal O}_\alpha],\quad
 {\mathscr E}_{R,j}(\alpha)=\int u_\alpha^2\,d\mathfrak F_R,\quad
 {\mathscr A}_{R,j}(\alpha)=
 \sup_{\substack{F\ {\cal O}_\alpha\text{-measurable}\\0\le F\le1}}
 \left|2\int UF\,d\mathfrak F_R\right|.
\tag{WD4}
\]
At zero mass every unnormalized quantity is zero and no probability is normalized.

Fix exactly one old IRM corridor \({\cal U}_D\), with D and all original model/SQ choices fixed. CMU7 and the already proved same-first-sign transfer UB6 give the following input, with each order fixed before R varies:
\[
 \begin{gathered}
 M_D(a,b,c):=\sup_{R\in{\cal U}_D}
 E_{\overline P_R}[\xi_R^aX_R^b\rho_R^c]<\infty
 \quad(0\le a<2,\ b,c\ge0\text{ finite}),\\
 \rho_R={\sum_C W_C^2\over V_R},\qquad
 E_\epsilon|U|\le\rho_R,\qquad E_\epsilon U^2\le3\rho_R^2 .
 \end{gathered}
\tag{WD5}
\]
The sign expectation holds conditional on the full pre-sign field \(\mathscr D,q,\Omega\). In particular j and X are held fixed. CMU's full colored-field marginal is not reinterpreted as a density on hidden integer currents. There is no order-uniform, growing-D, exponential-in-X or off-corridor moment assertion here. On an empty corridor the uniform statements are vacuous.

## 2. The exact conditional matrix and the conclusions

Let \(d_\beta=E_{P_R}[j\mid\beta]\) and \(d\nu_j=d_\beta\,dP_R^\beta\). On \(d_\beta>0\), denote by \(Q_\beta\) the actual selected conditional physical law given \(\beta\). It integrates the hidden currents and target marks with their original j weight. Regular conditional versions exist on these countable-coordinate standard Borel spaces. Set
\[
 \begin{gathered}
 C_{zt}(\beta)=E_{Q_\beta}[U\sigma_z^1\sigma_t^2]
       ={E_{\overline P_R}[jU\sigma_z^1\sigma_t^2\mid\beta]\over d_\beta},
 \qquad z,t\in E_\beta,\\
 B_\beta(y)=\sum_{z,t\in E_\beta}{\sqrt{w_zw_t}\over\lambda}
                         C_{zt}(\beta)y_z^1y_t^2,\qquad
 H_\beta={1\over\lambda^2}\sum_{z,t\in E_\beta}w_zw_t C_{zt}(\beta)^2,\\
 {\cal H}_{R,j}=\int H_\beta\,d\nu_j,\qquad
 {\cal B}_{R,j}=\int E_\gamma|B_\beta(G^1,G^2)|\,d\nu_j .
 \end{gathered}
\tag{WD6}
\]
Here \(\gamma\) is reference independent standard Gaussian measure on the two pool coordinate sets. The reference variables G are used only to define the deterministic coefficient. They are not fresh physical observations. All null-record versions are zero. The two global physical flips preserve j and \(\beta\), so \(E_{Q_\beta}U=0\). This is the selected conditional matrix, not an unselected matrix followed by multiplication by \(d_\beta\).

**Theorem.** For each actual real R, each such fixed j, and every finite positive \(\alpha\),
\[
 \boxed{\left|{{\mathscr E}_{R,j}(\alpha)\over\alpha^2}-{\cal H}_{R,j}\right|
 \le12e\,\alpha E_{\overline P_R}[jU^2X^3].}
 \qquad
 \sup_{\substack{R\in{\cal U}_D\\0\le j\le\xi_R}}
 \left|{{\mathscr E}_{R,j}(\alpha)\over\alpha^2}-{\cal H}_{R,j}\right|
 \le36e\,M_D(1,3,2)\alpha .
\tag{WD7}
\]
Define the actual bounded test
\[
 F_{\rm quad}(\beta,Y)={1+\operatorname{sgn}B_\beta(Y_E^1,Y_E^2)\over2},
 \quad \operatorname{sgn}(0)=0,\qquad
 {\mathscr R}_{R,j}^{\rm quad}(\alpha)=2\int U F_{\rm quad}\,d\mathfrak F_R .
\tag{WD8}
\]
It is a function of \(\beta\) and just the original pool coordinates. Its matrix is a fixed conditional-law function of the observed record; it does not insert an observed value of a hidden current or of U. This is a mathematical bounded observer, with no claim of efficient computation of its conditional matrix. Then
\[
 \boxed{
 \max\!\left\{
 \left|{{\mathscr A}_{R,j}(\alpha)\over\alpha}-{\cal B}_{R,j}\right|,
 \left|{{\mathscr R}_{R,j}^{\rm quad}(\alpha)\over\alpha}-{\cal B}_{R,j}\right|
 \right\}
 \le2\alpha E_{\overline P_R}[j|U|X^2]
 \le2M_D(1,2,1)\alpha
 \quad(R\in{\cal U}_D).}
\tag{WD9}
\]
The first inequality also holds at every real R outside the corridor with its actual finite expectation. The signed quadratic response need not be declared positive at a strength for which the error exceeds its leading coefficient.

Thus, at a fixed R and fixed j, the limits as \(\alpha\downarrow0\) in WD7 and WD9 are exactly \({\cal H}_{R,j}\) and \({\cal B}_{R,j}\). The uniform versions permit deterministic \(\alpha_R\to0\) along any given same-corridor family of real radii and precolor selections \(j_R\). No relative speed involving R, \(\delta_R\), or the full colored variance is required. They do not assert that either coefficient has a positive macroscopic limit.

## 3. The two original physical phases and a full-target upper bound

The first physical global flip can be realized by reversing every raw q color and every augmented first sign; the second by reversing every raw q color alone. Equal-color augmentation, its coins, complete \(\Omega\), all precolor data and j are preserved. The fair raw-color and first-sign laws are invariant. This is P64's actual-kernel symmetry, not independence of augmented q colors given \(\Omega\). It remains true after conditioning on \(\beta\) under j.

For an upper enlargement only, reveal the two complete relative physical patterns \((\sigma_z^i\sigma_a^i)_{z\in\mathbb Z^3,i=1,2}\), together with \(\beta\). The original marked root a is retained in the record. Conditional on these patterns the phases \(A=\sigma_a^1\) and \(B=\sigma_a^2\) have the uniform law on four possibilities: the two invariant global flip actions act transitively on them while fixing all revealed data. Hence they are independent fair signs, even after the hidden-j mixture.

Writing the known relative patterns as \(v_z^1,v_z^2\), the target is \(U=AB\,U_0\), with
\(U_0=(\sum w_zv_z^1)(\sum w_zv_z^2)/V\).
At \(W_E>0\), orient the actual pool channels by these patterns and project onto their original normalized weight vectors:
\[
 S_1=\sum_{z\in E}\sqrt{w_z/W_E}\,v_z^1Y_z^1
       =\sqrt h\,A+N_1,\qquad
 S_2=\sum_{z\in E}\sqrt{w_z/W_E}\,v_z^2Y_z^2
       =\sqrt h\,B+N_2,\qquad h=\alpha X .
\tag{WD10}
\]
Both noises are independent standard Gaussians. The remaining orthogonal coordinates are pure noise. The two channels see different phases, so neither precision is multiplied by two. For countably many coordinates these statistics use square-summable vectors and the same Gaussian isometry.

The old binary posterior is \(\tanh(\sqrt hS)\); its squared mean is \(Q(h)=E\tanh^2(h+\sqrt hN)\le\min(h,1)\), while its absolute mean is \(v(h)=2\Phi(\sqrt h)-1\) and \(v(h)^2\le\min(h,1)\). These are P64/UB's binary identities. Conditional projection contraction, first in L2 and then in L1, gives, at each record,
\[
 \begin{gathered}
 m_\ell(\beta)=E_{Q_\beta}|U|^\ell,\qquad
 e_\beta(\alpha):=E_{Q_\beta,Y}
       \big(E[U\mid Y_E^1,Y_E^2,\beta]\big)^2
 \le m_2(\beta)Q(h)^2\le m_2(\beta)\min(1,h^2),\\
 a_\beta(\alpha):=E_{Q_\beta,Y}
       \left|E[U\mid Y_E^1,Y_E^2,\beta]\right|
 \le m_1(\beta)v(h)^2\le m_1(\beta)\min(1,h).
 \end{gathered}
\tag{WD11}
\]
For the formal \(W_E=0\) case both upper predictions vanish. The actual Gaussian prior has \(w_a>0\) and \(a\in E\). The extra patterns are never made available to the actual observer or used as additional conditioning in WD6.

## 4. The fixed-record Gaussian expansion and explicit error

First let the observed pool be finite, still keeping the full original target, j and normalization. Under \(Q_\beta\), set \(h_i=(\sqrt{w_z/\lambda}\sigma_z^i)_{z\in E}\). Both squared norms are exactly X. Relative to \(\gamma\), the output likelihood, signed numerator and conditional energy are
\[
 \begin{gathered}
 L_\alpha(y)=E_{Q_\beta}
 e^{\sqrt\alpha(y_1\cdot h_1+y_2\cdot h_2)-\alpha X},\qquad
 N_\alpha(y)=E_{Q_\beta}
 \!\left[Ue^{\sqrt\alpha(y_1\cdot h_1+y_2\cdot h_2)-\alpha X}\right],\\
 E[U\mid Y=y,\beta]=N_\alpha(y)/L_\alpha(y),\quad
 e_\beta(\alpha)=\int {N_\alpha^2\over L_\alpha}\,d\gamma,\quad
 a_\beta(\alpha)=\int|N_\alpha|\,d\gamma,\quad L_\alpha\ge e^{-\alpha X}.
 \end{gathered}
\tag{WD12}
\]
The lower bound is Jensen applied to the exponential, since each \(E_{Q_\beta}h_i=0\). No likelihood ratio on the entire current space is asserted.

For clarity, the Gaussian tensor expansion used here follows directly by expanding
\[
 E_\gamma
 e^{tG\cdot v-t^2\|v\|^2/2}
 e^{sG\cdot w-s^2\|w\|^2/2}=e^{ts\,v\cdot w}.
\]
Coefficients of unequal degrees are orthogonal, and a degree-p symmetric tensor has squared-norm factor \(p!\) in the standard Hermite convention. Applying this separately to the two independent Gaussian vectors, the numerator's bidegree \((p,q)\) tensor is
\[
 T_{pq}=E_{Q_\beta}[U h_1^{\otimes p}\otimes h_2^{\otimes q}],\qquad
 \|T_{pq}\|^2\le m_2 X^{p+q},\qquad
 \|T_{pq}\|\le m_1X^{(p+q)/2}.
\tag{WD13}
\]
Only odd p and odd q occur: flipping the first or second physical replica reverses U and exactly its corresponding h vector. The likelihood instead has only even/even degrees and its constant coefficient is one. The first numerator term is exactly \(\alpha B_\beta\), with no missing factor two. Orthogonality and the analogous likelihood tensor bound give, for \(h=\alpha X\),
\[
 \begin{gathered}
 \|B_\beta\|_2^2=H_\beta\le m_2X^2,\qquad
 \|B_\beta\|_2\le m_1X,\\
 \|N_\alpha\|_2\le\sqrt{m_2}\sinh h,\qquad
 \|N_\alpha-\alpha B_\beta\|_2^2
 \le m_2(\sinh^2h-h^2),\qquad
 \|L_\alpha-1\|_2^2\le\cosh^2h-1=\sinh^2h .
 \end{gathered}
\tag{WD14}
\]
For example, the numerator remainder is the sum of the nonnegative tensor norms with factors \(\alpha^{p+q}/(p!q!)\), over odd p,q other than (1,1). The displayed series therefore sum to precisely the stated upper bounds. They converge for every finite h at this fixed record. This does not integrate an exponential-in-X bound over records.

If \(B_\beta(G)= (G^1)^\top A G^2\), condition on the first Gaussian vector and then take its quadratic-form second moment. This proves the exact fourth-moment identity and its upper bound
\[
 E_\gamma B_\beta^4
 =3\left[(\operatorname{tr}AA^\top)^2+
              2\operatorname{tr}((AA^\top)^2)\right]
 \le9H_\beta^2,\qquad \|B_\beta^2\|_2\le3H_\beta .
\tag{WD15}
\]
No sign condition on A or on the conditional spin matrix is used.

When \(0\le h\le1\), the elementary power series give
\(\sinh h\le2h\) and \(\sinh h-h\le h^3\). Consequently
\(\sqrt{\sinh^2h-h^2}\le2h^2\),
\(\|N_\alpha-\alpha B_\beta\|_2\le2\sqrt{m_2}h^2\), and
\(\|N_\alpha\|_2+\alpha\|B_\beta\|_2\le3\sqrt{m_2}h\).
Using WD12 and splitting the change in numerator from the change in denominator,
\[
 \begin{split}
 |\alpha^{-2}e_\beta-H_\beta|
 &\le {e^h\over\alpha^2}
 \|N_\alpha-\alpha B_\beta\|_2
       (\|N_\alpha\|_2+\alpha\|B_\beta\|_2)
       +e^h\|B_\beta^2\|_2\|L_\alpha-1\|_2\\
 &\le6e\,\alpha m_2X^3+6e\,\alpha m_2X^3 .
 \end{split}
\tag{WD16}
\]
For \(h>1\), use the actual full-target two-phase upper bound WD11, not the exponential denominator estimate:
\[
 |\alpha^{-2}e_\beta-H_\beta|
 \le2m_2X^2\le2\alpha m_2X^3 .
\tag{WD17}
\]
Together these prove the first WD7 bound after integration against \(\nu_j\). The second follows from WD5. The proof never deduces exponential moments from CMU's family of separately fixed polynomial moments.

For the absolute numerator, use the second tensor estimate in WD13. On \(h\le1\),
\(\|N_\alpha-\alpha B_\beta\|_1\le2m_1h^2\).
On \(h>1\), WD11–14 instead give
\(\|N_\alpha-\alpha B_\beta\|_1
\le a_\beta+\alpha\|B_\beta\|_1\le2\alpha m_1X
\le2\alpha^2m_1X^2\).
Thus for every finite positive strength,
\[
 \int|N_\alpha-\alpha B_\beta|\,d\gamma
 \le2\alpha^2m_1X^2 .
\tag{WD18}
\]
The two flips give \(\int U\,d\mathfrak F_R=0\). Hence the supremum in WD4 equals \(\int|u_\alpha|d\mathfrak F_R=\int a_\beta d\nu_j\). The likelihood cancels exactly in this absolute integral. For the quadratic test, its signed response is \(\int N_\alpha\operatorname{sgn}B_\beta\,d\gamma\,d\nu_j\). Apply WD18 to these two integrals to prove WD9, including its sign-test assertion. The final uniform bound uses \(E_\epsilon|U|\le\rho_R\).

## 5. Countable pools, hidden density limits and visible restrictions

These statements concern the already completed critical experiment at fixed R. They do not pass a newly chosen stopping event through finite-volume weak convergence. For countable pool coordinates, take the increasing observed sets \(E_n=E_\beta\cap[-n,n]^3\), with the source, U, j, \(\lambda\) and the full record unchanged. These are observation subfields of the actual pool. They do not define a new current experiment or rescaled channel.

At fixed \(\beta\), \(X_n\uparrow X\le W/\lambda<\infty\). The likelihoods and numerators for \(E_n\) can be embedded in the same countable product Gaussian space. They are consistent Gaussian conditional expectations of the full likelihood and numerator. The fixed-record bounds \(\|L_n\|_2\le\cosh(\alpha X)\) and \(\|N_n\|_2\le\sqrt{m_2}\sinh(\alpha X)\) give their L2 martingale limits. Also \(L_n\ge e^{-\alpha X_n}\ge e^{-\alpha X}\), so the limit is positive and is the actual mixture likelihood. Equivalently the Gaussian shifts have square-summable coefficients at this record.

The true finite-observer conditional projections converge in L2 to the complete-pool projection, and their energies increase. The matrix sums are sums of squares of the same conditional entries, so \(H_{\beta,n}\uparrow H_\beta\le m_2X^2\); their quadratic Gaussian forms converge in L2. Their fourth-moment bounds give the same countable version of WD15. These convergences prove
\[
 e_{\beta,n}\uparrow e_\beta,\qquad
 a_{\beta,n}\longrightarrow a_\beta,\qquad
 H_{\beta,n}\uparrow H_\beta,\qquad
 B_{\beta,n}\longrightarrow B_\beta\ \text{in Gaussian L2}.
\tag{WD19}
\]
Passing the finite-coordinate inequalities proves WD7–18 for a countable pool. The required integration over records then uses WD5's polynomial moments and WD11, not an integrated Gaussian exponential bound. The actual ordinary NS pool is finite almost surely under P64's inherited original construction; this countable argument also makes explicit the allowed observation approximation.

In particular \(B_{\beta,n}\) converges in L2 of the joint measure \(d\nu_j\,d\gamma\), since its squared tail norm is the integrable nonnegative matrix tail. A measurable subsequence limit supplies one joint record/coordinate version of \(B_\beta\). The actual joint observation law has density \(L_\alpha>0\) relative to this reference measure, so the same version defines WD8 almost surely in the actual experiment. No exterior physical Gaussian coordinate is needed to define it.

The selection remains fixed when alpha varies. One may additionally recover an integrable hidden selection from \(j_n=j\wedge n\). For the energy at fixed \(R,\alpha\), with unselected conditional expectations on the same observer,
\[
 a_n=E[j_nU\mid{\cal O}_\alpha],\quad
 d_n=E[j_n\mid{\cal O}_\alpha],\quad
 {\mathscr E}_{R,j_n}=\int {a_n^2\over d_n}\,d\overline P_R^{{\cal O}_\alpha},
 \qquad 0\le {a_n^2\over d_n}\le E[jU^2\mid{\cal O}_\alpha].
\tag{WD20}
\]
The zero quotient is zero. Conditional dominated convergence gives \(d_n\uparrow d\), \(a_n\to a\) and energy convergence. For the matrix use
\(c_{n,zt}=E[j_nU\sigma_z^1\sigma_t^2\mid\beta]\)
and the quotient \(\sum_{z,t}w_zw_t c_{n,zt}^2/(\lambda^2d_{n,\beta})\), dominated by \(X^2E[jU^2\mid\beta]\). At a fixed record the coefficient tensors converge by conditional domination and \(\sum_z w_z<\infty\). Dominated convergence then gives \({\cal H}_{R,j_n}\to{\cal H}_{R,j}\). The analogous leading absolute coefficient is dominated by \(X E[j|U|\mid\beta]\), and converges as well. These are genuine hidden-density quotient limits; energies or squared conditional matrices are not declared monotone under increasing j.

If \(G=G(\beta)\) is a record-measurable event, restricting j to jG cancels G from both conditional Bayes numerator and denominator on its support. Thus the conditional spin matrix and posterior are unchanged there, and
\[
 \begin{gathered}
 {\mathscr E}_{R,j}={\mathscr E}_{R,jG}+{\mathscr E}_{R,j(1-G)},\quad
 {\mathscr A}_{R,j}={\mathscr A}_{R,jG}+{\mathscr A}_{R,j(1-G)},\\
 {\cal H}_{R,j}={\cal H}_{R,jG}+{\cal H}_{R,j(1-G)},\quad
 {\cal B}_{R,j}={\cal B}_{R,jG}+{\cal B}_{R,j(1-G)} .
 \end{gathered}
\tag{WD21}
\]
For \(G=1_{\{X\le L\}}\), \(L>0\), WD11 and WD14 give, at every separately fixed \(n>0\), uniformly on \({\cal U}_D\) and over the stated selections and all positive strengths,
\[
 \begin{gathered}
 \max\!\left\{ {\cal H}_{R,j}-{\cal H}_{R,jG},
       { {\mathscr E}_{R,j}(\alpha)-{\mathscr E}_{R,jG}(\alpha)\over\alpha^2}
       \right\}\le3M_D(1,n+2,2)L^{-n},\\
 \max\!\left\{ {\cal B}_{R,j}-{\cal B}_{R,jG},
       { {\mathscr A}_{R,j}(\alpha)-{\mathscr A}_{R,jG}(\alpha)\over\alpha}
       \right\}\le M_D(1,n+1,1)L^{-n}.
 \end{gathered}
\tag{WD22}
\]
Indeed the respective tails are bounded by \(E[jU^2X^2 1_{\{X>L\}}]\) and \(E[j|U|X1_{\{X>L\}}]\), followed by WD5. The constants depend on the chosen fixed order. This is visible source-mass localization; it neither gives a spatial radius at this cost nor converts a hidden likelihood cap into an observable gate.

## 6. What a positive matrix mass would buy in the same experiment

The two coefficients admit useful quantitative comparisons. The elementary independent-sign moment domination
\(E_\epsilon(\sum_C a_C\epsilon_C)^{2k}
\le(2k-1)!!(\sum_Ca_C^2)^k\)
follows by comparing each even-multiplicity term with independent standard Gaussian variables; terms of odd multiplicity vanish. No mathematical enumeration is used. At \(k=4\), conditional Cauchy between the two replicas gives \(E_\epsilon U^4\le105\rho_R^4\). Since \(H_\beta\le m_2X^2\), conditional Jensen and CMU7 imply
\[
 \int H_\beta^2\,d\nu_j
 \le E_{\overline P_R}[jU^4X^4]
 \le105M_D(1,4,4),\qquad
 K_D:=\max\{1,105M_D(1,4,4)\}<\infty .
\tag{WD23}
\]
This uses eighth moments of the fair conditional first signs, not an assumed independent law for the selected physical replicas.

Gaussian Hölder and WD15 give
\(\|B_\beta\|_1\ge\|B_\beta\|_2^3/\|B_\beta\|_4^2\ge\sqrt{H_\beta}/3\),
with the zero case treated directly. Ordinary Cauchy gives the opposite bound \(\|B_\beta\|_1\le\sqrt{H_\beta}\). A second Hölder inequality,
\(\int H_\beta\le(\int\sqrt{H_\beta})^{2/3}(\int H_\beta^2)^{1/3}\),
therefore proves
\[
 { {\cal H}_{R,j}^{3/2}\over3\sqrt{K_D}}
 \le{\cal B}_{R,j}\le\sqrt{m_R{\cal H}_{R,j}}
 \le\sqrt{3{\cal H}_{R,j}}\qquad(R\in{\cal U}_D).
\tag{WD24}
\]
In particular, a stipulated \({\cal H}_{R,j}\ge h_0>0\) gives the actual bounded-observer response
\[
 {{\mathscr R}_{R,j}^{\rm quad}(\alpha)\over\alpha}
 \ge {h_0^{3/2}\over3\sqrt{K_D}}-2M_D(1,2,1)\alpha .
\tag{WD25}
\]
This is a consequence conditional on the actual matrix mass, not a proof of that premise.

The matrix also retains the exact old homogeneous pool coefficient. Write
\(A_\beta(z,t)=\sqrt{w_zw_t}C_{zt}(\beta)/\lambda\).
For \(W_E>0\), put \(e_\beta(z)=\sqrt{w_z/W_E}\) and
\(P_\beta=e_\beta\otimes e_\beta\), a rank-one Hilbert–Schmidt matrix of norm one. The old scalar direction is
\[
 \begin{gathered}
 k_\beta=\langle A_\beta,P_\beta\rangle_{\rm HS}
 ={E_{Q_\beta}[U M_{w1_E}^1M_{w1_E}^2]\over\lambda W_E}
 ={E_{P_R}[j\,{\cal T}_N/V\mid\beta]\over
                         d_\beta\lambda W_E}\ge0,\\
 {\cal T}_N=E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2],
 \qquad {\cal J}_R(j)=\int k_\beta\,d\nu_j .
 \end{gathered}
\tag{WD26}
\]
This is CMU8's original coefficient with its original normalizer. For the tower identity, j is \(\mathscr D\)-measurable, \(\beta\) is part of \(\mathscr D\), and \(E,W_E\) are \(\beta\)-measurable. The kernel \(E_N\) averages only the appended original physical variables while all of \(\mathscr D\), including the actual pool, is held fixed. The inequality uses CMU8's inherited complete-kernel MPC/PPD positivity \({\cal T}_N\ge0\), after that full average. It does not assert a sign at a fixed colored field or for individual \(C_{zt}\). The hidden j remains inside the conditional numerator.

These formulas also hold for a countable pool. At fixed R, \(|U|\le W^2/V\), \(\sum_{z\in E}w_z=W_E<\infty\), and \(H_\beta\le m_2X^2\); the weighted scalar sums converge absolutely and \(A_\beta\) is Hilbert–Schmidt. Thus orthogonal projection and then completion of the scalar square give
\[
 \begin{gathered}
 H_\beta=k_\beta^2+\|A_\beta-k_\beta P_\beta\|_{\rm HS}^2,\\
 \boxed{\quad
 {\cal H}_{R,j}={{\cal J}_R(j)^2\over m_R}
 +\int\!\left(k_\beta-{{\cal J}_R(j)\over m_R}\right)^2d\nu_j
 +\int\!\|A_\beta-k_\beta P_\beta\|_{\rm HS}^2\,d\nu_j
 \quad(m_R>0).}
 \end{gathered}
\tag{WD27}
\]
All three terms are nonnegative. In particular this gives the old scalar sufficient condition \({\cal H}_{R,j}\ge{\cal J}_R(j)^2/m_R\), without a converse. On null records take \(A_\beta,k_\beta\) zero; for the formal empty-pool case also take \(P_\beta=0\). At \(m_R=0\) all unnormalized terms are zero and no \({\cal J}_R/m_R\) is defined.

Let \({\cal H}_{R,j}^{\perp}\) denote the last integral in WD27. Since \(k_\beta^4\le H_\beta^2\), WD23 pays \(\int k_\beta^4d\nu_j\le K_D\). Nonnegativity of \(k_\beta\) and Hölder with conjugate exponents \(3/2\) and 3 now give the quantitative scalar bound
\[
 0\le{\cal H}_{R,j}-{\cal H}_{R,j}^{\perp}
 =\int k_\beta^2d\nu_j
 \le\left(\int k_\beta d\nu_j\right)^{2/3}
      \left(\int k_\beta^4d\nu_j\right)^{1/3}
 \le{\cal J}_R(j)^{2/3}K_D^{1/3}.
\tag{WD28}
\]
Accordingly, on a supplied same-corridor sequence with \({\cal J}_R(j_R)\to0\), the scalar direction and its record fluctuation together vanish in \({\cal H}\). A separately supplied positive lower limit of \({\cal H}\) would then have to persist in \({\cal H}^{\perp}\). Neither premise nor a positive matrix remainder is proved here. These exact projection identities are root's additional author-side contribution; the first-sign eighth-moment payment remains the argument above.

For consistency with the already proved block observer, let \(\mathcal B_\beta\subset E_\beta\cap K_a(N)\) be an actual record-measurable certified monochromatic block of UB10–13, with mass \(b_\beta\). On that block \(C_{zt}=r_\beta=E_{Q_\beta}[U\sigma_a^1\sigma_a^2]\). Thus
\[
 H_\beta\ge r_\beta^2(b_\beta/\lambda)^2,\qquad
 {\cal H}_{R,j}\ge\int r_\beta^2(b_\beta/\lambda)^2\,d\nu_j .
\tag{WD29}
\]
This is the old block's contribution to the new whole-pool coefficient. It introduces no additional revealed raw component. It does not sum incompatible blocks, count repeated marks as separate coordinates, or reverse UB's block ceiling into a full-pool ceiling. In particular UB's \(b_\beta\le R\) ceiling still prevents that block alone from supplying a macroscopic coefficient on its fixed corridor.

For any given family \(R\to\infty\) in this same corridor with deterministic \(\alpha_R\to0\) and actual fixed-in-alpha \(j_R\le\xi_R\), WD7, WD9 and WD24 imply equivalence of the following strictly positive lower-limit statements:
\[
 \liminf {\cal H}_{R,j_R}>0
 \quad\Longleftrightarrow\quad
 \liminf {{\mathscr E}_{R,j_R}(\alpha_R)\over\alpha_R^2}>0
 \quad\Longleftrightarrow\quad
 \liminf {{\mathscr A}_{R,j_R}(\alpha_R)\over\alpha_R}>0
 \quad\Longleftrightarrow\quad
 \liminf {{\mathscr R}_{R,j_R}^{\rm quad}(\alpha_R)\over\alpha_R}>0 .
\tag{WD30}
\]
The signed response in the last statement is for the explicit test WD8. None of these lower limits is established here. Normalized statements divide the displayed unnormalized quantities by their actual \(m_R\); under \(m_R\ge m_0>0\), all uniform error bounds gain at most \(1/m_0\). No uniform division by vanishing mass is suppressed.

CMU25's original whole-prior answered-decrement rows \(j_{\rm all}^{\min}\le j_{\rm all}^{\chi}\le\xi_R\) lie in the class. Their original guards, masks, heavy answers, integrated auxiliary hit rates and ordinary future are retained. CMU26's positive mass still concerns a given fixed-corridor collapse family; this paper does not manufacture one by replacing it with \(j=1\). The remaining positivity obligation can now be stated exactly as the actual matrix mass in WD30, or a sufficient original coefficient in WD26. It is still an original-law obligation, not a statement about an abstract substitute measure.

## 7. Attribution, exact reading scope and limits

P64 supplies the actual-kernel two-global-phase symmetry and binary observation method, including its countable critical scope. Its QPE11–17 concern upper enlargements of the diagonal and off-diagonal targets; its complete review explicitly states that no small-alpha expansion or remainder is used. Applying the relative physical orbit to the full target in WD10–11 is an elementary use of that method and is not claimed as a new general binary-channel theorem.

CMU owns the fixed original corridor, all separately fixed mixed moments, its original source/current/physical-law contracts, the actual whole-prior rows and homogeneous scalar coefficient. UB owns the first-sign moment transfer and exact uncapped monochromatic-block experiment. The new complete application is the hidden-j actual-record matrix coefficient, its explicit uniform energy and absolute-response remainders, the original-observer quadratic sign witness, their paid gate/limit consequences and the exact scalar-direction/remainder decomposition WD26–28. The Gaussian generating functions, Hölder inequalities and conditional-projection principles are derived or used at their standard scope.

The present source packet contains complete P64 main/review from two fresh GETs, plus exact CMU and UB main/review copies from this author's earlier complete personal reading. New P64 reading was main LF1–145 and 146–274 and review LF1–112 and 113–223, without truncation. CMU main/review were already fully read, with the same identities, in CP and UB; here main LF1–120 and 223–280 were additionally reread. UB main LF1–253 was reread here, after its complete reviewer report, ledger, receipt and supporting identities had actually been received and accepted. This author's old UB proof role and author reception provide zero new independent votes.

Root's 104-LF scalar-projection checkpoint and 48-LF identity were personally read in full during this integration and are retained verbatim as author-formation records. Their four bound identities were checked. They carry zero independent reviews; WD26–28 and the rest of this whole candidate require one new complete nonauthor review. Root directly read CMU main/review at the stated immutable bytes and adopted its contracts at their precise depth. That does not give either author a new whole reading of CMU's deeper MPC/PPD ancestors.

The bounded comparison also uses /root/conformal_os_bridge's earlier complete reading of LQE/P67 main/review at bbe91a15e2cef7d7dc3643922538419f075dacd1, and P70 main/review at 9db468e0d56076985074c8eab732cbdee21574b1. They already supply full nonlinear upper bounds at their precise density costs. Neither those old inequalities nor the separately frozen JP combination is used to replace the present proof, and JP is not a premise. No transitive-ancestor reading, new independent review of a source, whole-paper external reading, or repository-wide priority claim is made. Exact paths, decoded hashes, acquisition history, copy relations and actual read ranges are in the accompanying source-ledger.md and source-manifest.json.

All operations are performed on the established critical law with full summable source at each fixed R. The countable-observer limit and any hidden-density limit are completed there. Only the proved uniform bounds are subsequently used along real-radius and small-alpha families. A changing selector \(j_{R,\alpha}\) would have its own conditional matrix at each alpha; WD7's pointwise inequality would not identify a derivative of one fixed selected experiment.

There is no new lower bound for full colored variance, no positivity assertion for arbitrary entries of C, no efficient conditional-matrix computation, no macroscopic actual IRM response, and no non-Gaussian conformal scaling limit. All proof work is analytic. Scripts were confined to text, JSON and byte identities through uv run --no-project. No mathematical program, enumeration, simulation, received helper, AGENTS2, Actions, repository write, peer edit or external post was used.
