# Fourth-tensor deletion order and the original fifth occupation moment

Ising 3.3.1; sole author of this new application: `/root/peer_audit_c`. Version F5-v1. The finite FTD-v1 manuscript and its completed review/reception remain unchanged. This note adds an explicit old fourth-tensor comparison as a separately identified premise and uses it to pay the one remainder retained there. The comparison itself belongs to the Defect unit; no novelty or new review vote is claimed for it. This new application has zero independent review votes at author freeze.

The conclusion is a uniform fifth occupation moment under the original complete two-current root law. For the original critical Gaussian source, the same bound passes to the actual infinite root and ordered-pair laws. It gives fourth occupation uniform integrability and fourth mixed moments of already convergent component measures. Combining it with the existing deletion-square bound also gives uniform integrability of the raw mixed cost \(M^2\tau\). None of these statements pays an observation-dependent relative Gram denominator or proves the original non-Gaussian conformal field limit.

## 1. Exact finite model and original law

Let \(\Lambda\) be a finite loopless graph, with free boundary, zero external field, and finite pair couplings \(J_e\ge0\). Use the original nonnegative source and finite rates
\[
 X=\sum_xw_x\sigma_x,\qquad G_{ij}=E_0\sigma_i\sigma_j,
 \qquad F=Gw,\qquad q_i\ge0,\qquad Q=\operatorname{diag}(q_i),
 \qquad q_iF_i\le w_i,
 \qquad A=\sqrt QG\sqrt Q,\quad \|A\|_{\rm op}\le1.
 \tag{F51}
\]
The spectral condition is explicitly retained. For a general source with zeros, adaptation alone is not substituted for that condition. There is no bound on \(\sum_iq_i\).

Fix a physical root \(k\) with \(F_k>0\); \(q_k=0\) is allowed. The probability \(Q_k\) first samples \(x\) with weight \(w_xG_{xk}/F_k\), then samples two independent original integer currents with boundaries \((\{x\}\triangle\{k\},\varnothing)\). Let \(C\) be the complete component of the physical root in their positive-support union, and set
\[
 S_C=\sum_{i\in C}q_i.
 \tag{F52}
\]
For clarity, if \(a_J(n)=\prod_eJ_e^{n_e}/n_e!\) and \(Z_J^A=\sum_{\partial n=A}a_J(n)\), the same law can be written without a conditional division in a zero source sector:
\[
 E_{Q_k}f(C)=\frac{1}{F_k(Z_J^\varnothing)^2}
 \sum_xw_x
 \sum_{\substack{\partial n_1=\{x\}\triangle\{k\}\\\partial n_2=\varnothing}}
 a_J(n_1)a_J(n_2)f\bigl(C_k(n_1+n_2)\bigr).
 \tag{F53}
\]
Here \(G_{xk}=Z_J^{\{x\}\triangle\{k\}}/Z_J^\varnothing\). The formula keeps both original current normalizers, all integer counts and branches, positive even edges, both colors, and the vacuum channel \(x=k\). The physical root remains when its parity source cancels. No selection, tilted current probability, extra cluster, or observation is introduced.

Put \(s_i=\sqrt{q_i}\sigma_i\). For any deterministic subset \(C\subseteq\Lambda\), let barred expectations be those of the actual free induced model on \(\Lambda\setminus C\), with every deleted observable extended by zero. Define
\[
 \bar A_{ij}=\widetilde E_0s_is_j,\qquad
 P_{abcd}=-\kappa_{4,J}(s_a,s_b,s_c,s_d),\qquad
 \bar P_{abcd}=-\widetilde\kappa_4(s_a,s_b,s_c,s_d).
 \tag{F54}
\]
Every sum below is over ordered physical labels, including repetitions. If any argument is deleted, the corresponding barred cumulant is zero by multilinearity. These are the same \(A,P,\bar A,\bar P\) as in FTD3, with the same rates.

## 2. The specific old comparison and zero extension

The Defect unit's [signed-energy-product proof][Defect], equation (16), proves the following finite theorem: for zero-field free Ising models on the same vertex set, finite real couplings \(\kappa\), and finite \(J\ge|\kappa|\),
\[
 |\kappa_{4,\kappa}(\sigma_a,\sigma_b,\sigma_c,\sigma_d)|
 \le-\kappa_{4,J}(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
 \quad\text{for every four labelled vertices, including repetitions.}
 \tag{F55}
\]
This is a comparison of individually labelled fourth cumulants. Its proof keeps the two actual clock partition functions. The clock character
\(F_{+,L}=\langle\cos(\theta_a+\theta_b+\theta_c+\theta_d)\rangle_L^{\rm clk}\)
equals \(-\kappa_{4,L}/2\) under the exact two-Ising-replica representation. The finite matched-parity character positivity and the coefficients \(J_e\pm\kappa_e\ge0\) give the normalized character comparison. This is the precise proved input being used, rather than a general higher-order Ursell monotonicity statement or a consequence of the new CP scalar logarithmic comparison. The complete proof and both complete old reviews were personally read; exact pins and the limited historical reception evidence are recorded in the source ledger.

In particular, F55 with \(\kappa=J\) gives \(P\ge0\) entrywise after multiplication by the nonnegative factors \(\sqrt{q_aq_bq_cq_d}\). To compare a hole, put
\[
 J^C_{uv}=J_{uv}\mathbf1_{\{u,v\notin C\}},\qquad 0\le J^C\le J.
 \tag{F56}
\]
All interactions incident to \(C\), including those internal to \(C\), are zero in this comparison model. Its law factors into the genuine induced complement law and independent zero-field spins at the deleted vertices.

If all four labels lie outside \(C\), their moments and cumulants in this cut-coupling model are exactly those of the complement. Apply F55 with \(\kappa=J^C\), and also its nonnegativity conclusion for the ferromagnetic model \(J^C\). If at least one label is in \(C\), the actual barred observable in F54 is zero, whereas the full \(P\) is nonnegative. Thus, in both cases,
\[
 \boxed{\qquad 0\le\bar P_{abcd}\le P_{abcd}\quad\text{for every ordered quadruple.}\qquad}
 \tag{F57}
\]
The second case is necessary: retaining an independent spin at a removed vertex does not equal zero extension when that vertex is repeated. For example its fourth self-cumulant would be \(-2\), not zero. We do not identify those two observables. Repetitions among surviving labels are covered directly by F55; zero rates cause only zero factors. Ordinary two-point GKS, with the same separate handling of deleted labels, gives
\[
 0\le\bar A_{ij}\le A_{ij}\quad\text{entrywise}.
 \tag{F58}
\]
There is no positive-semidefinite deletion order asserted for \(A-\bar A\).

## 3. Payment of the exact FTD remainder and the finite fifth moment

Use the precise nonnegative polynomial retained in FTD24–26:
\[
 \mathcal P(A,P)=\sum_{i,j,\ell,m}A_{ij}A_{\ell m}P_{ij\ell m},
 \qquad \Psi(A,P)=6\mathcal P(A,P)+\sum_{i,j,\ell,m}P_{ij\ell m}^2.
 \tag{F59}
\]
All sums are finite. Each product and square is monotone on the nonnegative orthant, so F57–58 give, for every deterministic subset \(C\),
\[
 0\le\Psi(\bar A_C,\bar P_C)\le\Psi(A,P).
 \tag{F510}
\]
This is an entrywise polynomial argument, with no matrix functional-calculus monotonicity. It yields the exact payment, under the unchanged probability F53,
\[
 \boxed{\quad
 \mathcal W_k
 :=E_{Q_k}\!\left[S_C\{\Psi(\bar A_C,\bar P_C)-\Psi(A,P)\}_+\right]=0.
 \quad}
 \tag{F511}
\]
The comparison holds for every subset before averaging; no favorable component event or density is chosen.

The already completed [FTD-v1][FTD] identity expresses its fully traced eighth deletion cumulant as
\[
 T_8(C)=144\operatorname{tr}(A^4-\bar A_C^4)
       +8\{\Psi(A,P)-\Psi(\bar A_C,\bar P_C)\}.
 \tag{F512}
\]
The first term is also nonnegative: expand each finite trace as its sum of four-edge products and use F58. Hence \(T_8(C)\ge0\). This conclusion concerns this particular complete trace. It is not an entrywise comparison of the eighth cumulant tensor, nor an assertion of all higher cumulant signs.

FTD27, whose complete finite derivation and noncontributor review/reception have been personally read, states under exactly F51–53 that
\[
 E_{Q_k}S_C^5\le\frac{73368\theta_4+K E_{Q_k}\mathfrak C_C}{16}+\mathcal W_k,
 \qquad K=10^{12},\qquad
 E_{Q_k}\mathfrak C_C\le517/2<259,
 \tag{F513}
\]
where \(\theta_4=v^{\mathsf T}A^4f/F_k\le1\), \(f_i=\sqrt{q_i}F_i\), and \(v_i=\sqrt{q_i}G_{ki}\). The nonnegative cost \(\mathfrak C_C\) and all its original-law payments are exactly FTD10. The finite right budget 73368 is the completed FEC input already carried by FTD. Neither that right budget nor the fourteen-monomial deletion-jet analysis is reauthored here.

Combining F511 with F513 proves
\[
 \boxed{\quad
 E_{Q_k}S_C^5\le C_5,
 \qquad C_5:=\frac{73368+259\cdot10^{12}}{16},
 \quad}
 \tag{F514}
\]
uniformly over the entire finite class F51 and every physical root with \(F_k>0\). No factor \(q_k^{-1}\), \(\sum_iq_i\), graph volume, or lower bound for \(F_k\) enters the constant. In particular the allowed \(q_k=0\) roots are included. The large constant is explicit and is not claimed optimal. FTD-v1's historical conditional statement is preserved; F514 is this separate application of the old labelled fourth comparison.

For any family in this finite class, F514 immediately gives
\[
 E[S_C^p\mathbf1_{\{S_C>T\}}]\le C_5T^{p-5}
 \quad(0<p<5, T>0).
 \tag{F515}
\]
Thus fourth occupation is genuinely uniformly integrable. The fifth moment itself is bounded; its uniform integrability or convergence does not follow from this estimate.

## 4. The actual critical Gaussian source: fixed source before outer volume

We now use the original critical nearest-neighbor zero-field free state on \(\mathbb Z^3\) and the exact existing [CTP][CTP] contract. For every real \(R\ge1\), fix
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_cw_R,
 \quad\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,
 \quad q_R(x)=w_R(x)/\lambda_R,
 \quad Q_1(R)=\sum_xq_R(x)<\infty.
 \tag{F516}
\]
These are the complete source and original normalizations, without a source cap or an additional multiplicative scale. The fixed Gaussian is a research probe, not a replacement for all Schwartz tests in the original question.

For a fixed \(R,k\), let finite free outer boxes \(H\) increase to \(\mathbb Z^3\). Use \(w_{R,H}=w_R\mathbf1_H\) and \(q_{R,H}=q_R\mathbf1_H\). In particular the rate denominator remains the infinite-source \(\lambda_R\), whereas the finite root probability uses its own actual \(F_{R,H}(k)\). For \(i\in H\), CTP9–10 prove
\[
 0<F_{R,H}(i)\le F_R(i)\le\lambda_R,
 \qquad q_R(i)F_{R,H}(i)\le w_R(i),
 \qquad\|\sqrt{Q_{R,H}}G_H\sqrt{Q_{R,H}}\|_{\rm op}\le1.
 \tag{F517}
\]
For completeness, the positive vector \(f_H(i)=\sqrt{q_R(i)}F_{R,H}(i)\) satisfies \(A_Hf_H\le f_H\). Applying
\(2|u_i u_j|\le u_i^2f_H(j)/f_H(i)+u_j^2f_H(i)/f_H(j)\)
and symmetry gives \(|u^{\mathsf T}A_Hu|\le\|u\|_2^2\). This uses the strictly positive Gaussian restriction here; it does not remove the explicit spectral assumption in the general finite statement.

Let \(\mathcal Q_{R,k}^H\) and \(\mathcal Q_{R,k}\) denote the exact finite and infinite root laws of CTP2/8/13, retaining both complete original integer currents. The proved complete-component record convergence is
\[
 \mathcal Q_{R,k}^H\xrightarrow[H\uparrow\mathbb Z^3]{\rm TV}\mathcal Q_{R,k}
 \quad\text{on }(a,k,C,n_1|_C,n_2|_C).
 \tag{F518}
\]
This is CTP13's existing finite-source FE and summable-source ID application. Its proof fixes \(R,k\), truncates the endpoint list, bounds the remaining unnormalized tail by \(\sum_{a\notin I}w_R(a)\), and only then divides by the positive limit \(F_R(k)\). It is not total variation of two entire infinite current configurations. It retains the vacuum channel, physical marks, colors, positive even counts and complete internal branches. It does not identify a finite law with an infinite law conditioned to remain in the box.

For the same record function \(M_R(C)=\sum_{x\in C}q_R(x)\), one has \(0\le M_R(C)\le Q_1(R)\). Consequently, under the sup-event convention for TV,
\[
 \left|E_{\mathcal Q_{R,k}^H}M_R(C)^5
       -E_{\mathcal Q_{R,k}}M_R(C)^5\right|
 \le2Q_1(R)^5\,d_{\rm TV}(\mathcal Q_{R,k}^H,\mathcal Q_{R,k})
 \longrightarrow0.
 \tag{F519}
\]
The observable is the same on the common record space; on a finite supported component it equals the finite rate sum. Its bound may grow with \(R\), because this passage is at fixed \(R,k\). Applying F514 in each box and then F519 gives the original infinite root bound.

The original ordered-pair law has, without changing its source normalizer,
\[
 \pi_R(k,a)=\frac{w_R(k)w_R(a)G_c(k,a)}{V_R},
 \qquad\rho_R(k)=\frac{w_R(k)F_R(k)}{V_R},
 \qquad\mathcal Q_R=\sum_k\rho_R(k)\mathcal Q_{R,k},
 \qquad\sum_k\rho_R(k)=1.
 \tag{F520}
\]
The root factor \(F_R(k)\) cancels against that in its conditional endpoint prior, and the conditional current kernels are identical. Tonelli and the root bound therefore give
\[
 \boxed{\quad
 \sup_{R\ge1,\ k\in\mathbb Z^3}E_{\mathcal Q_{R,k}}M_R(C)^5\le C_5,
 \qquad
 \sup_{R\ge1}E_{\mathcal Q_R}M_R(C)^5\le C_5.
 \quad}
 \tag{F521}
\]
The order is: fix the real source scale and physical root, pass the outer volume in the actual critical law, then mix the roots, and only then take suprema over real scales or discuss a growing-scale subsequence. The constants come from the finite theorem, not from a uniform TV speed. No infinite deletion jet, infinite partition quotient, field derivative, or simultaneous critical/volume limit is invoked. All lattice interactions here are already at \(\beta_c\).

## 5. Fourth occupation, spatial truncation and component-measure moments

Within the same original complete two-current record, let \(C_o\) be the first current's marked odd-edge component and \(C_+\) its complete positive component. These are CTP's sets \(S,T\), renamed here to avoid confusing the set with the finite mass \(S_C\). The established deterministic inclusion is \(C_o\subseteq C_+\subseteq C\), with a physical marked singleton retained when parity cancels. No marginal law is exchanged.

For \(E\in\{C_o,C_+,C\}\), the two original laws in F521 satisfy
\[
 E[M_R(E)^p\mathbf1_{\{M_R(C)>T\}}]\le C_5T^{p-5}
 \quad(0<p<5),\qquad
 E M_R(E)^5\le C_5.
 \tag{F522}
\]
In particular the common-cut fourth tail is at most \(C_5/T\), under the original root as well as the original pair law. This improves the order of uniform integrability from the existing C4D third-order conclusion; C4D's old fourth moment bound 224 remains credited to that source and QFM.

Write \(Q_s=\{x\in\mathbb Z^3:|x|_\infty\le s\}\). Only for the original pair law, the existing CT9/CTP22 spatial estimate is
\(\mathcal Q_R(C\not\subset Q_{LR})\le C_{\rm CT}/L\) for \(R\ge R_0,L\ge4\).
It was obtained after a fixed \(R,L\) outer-volume passage of the finite unnormalized expression with factor \(V_{R,H}/V_R\). We do not assert the same normalized bound for every finite outer graph or every far fixed root. Hölder now gives the additional estimate
\[
 E_{\mathcal Q_R}[M_R(E)^p\mathbf1_{\{C\not\subset Q_{LR}\}}]
 \le C_5^{p/5}(C_{\rm CT}/L)^{1-p/5}
 \quad(0<p<5).
 \tag{F523}
\]
For \(p=4\), this is a uniform \(O(L^{-1/5})\) fourth spatial error. No independence between mass and escape is used.

Define the actual positive component measures
\[
 \mu_R^E=\sum_{x\in E}q_R(x)\delta_{x/R},\qquad E\in\{C_o,C_+,C\}.
 \tag{F524}
\]
They are not the signed spin distribution field in the original problem. For any \(1\le m\le4\), bounded real Borel tests \(f_1,\ldots,f_m\), and choices \(E_\ell\), put \(f_{\ell,L}=f_\ell\mathbf1_{[-L,L]^3}\). A telescoping product on the same sample and F523 give
\[
 \left|E\prod_{\ell=1}^m\mu_R^{E_\ell}(f_\ell)
       -E\prod_{\ell=1}^m\mu_R^{E_\ell}(f_{\ell,L})\right|
 \le m\!\left(\prod_{\ell=1}^m\|f_\ell\|_\infty\right)
 C_5^{m/5}(C_{\rm CT}/L)^{1-m/5}.
 \tag{F525}
\]
Each difference is zero without escape, and otherwise is bounded by the product of the test norms times \(M_R(C)^m\). A continuous compactly supported cutoff \(0\le\chi_L\le1\), equal to one on the inner cube, has the same bound. The hard cutoff is used only for this deterministic error, not as an unqualified weak-convergence test.

If a real-scale sequence \(R_j\to\infty\) already has a joint narrow distribution limit of the three measures, then its mixed bounded-continuous-test moments of every total degree \(m\le4\) converge. Indeed continuous mapping gives convergence in distribution of each product, while
\[
 E\left|\prod_{\ell=1}^m\mu_R^{E_\ell}(f_\ell)\right|^{5/m}
 \le C_5\prod_{\ell=1}^m\|f_\ell\|_\infty^{5/m},
 \qquad 5/m>1,
 \tag{F526}
\]
gives uniform integrability. Truncate the continuous real product at a finite level, pass the limit, then remove that level using this bound. Fatou gives a fifth total-mass bound in the limit; fifth-moment convergence is not claimed. If only a joint vague limit is supplied, use the existing CTP spatial containment and first mass bound for narrow tightness, or continuous spatial cutoffs together with F525. Measures supported in one fixed compact cube with bounded mass form a narrow compact set; this identifies any vague limit as a finite-measure narrow subsequential limit. All further narrow limit laws agree, since compactly supported continuous tests determine the finite-measure law and their vague limit was fixed. Thus the same mixed-moment conclusion holds along that given sequence. None of these arguments constructs a unique all-scale limit or establishes any property of the original spin field.

## 6. A direct raw mixed-cost consequence, with its exact boundary

For the same critical source and the same original root or pair law, [C4D][C4D] defines the actual free-complement kernel
\[
 B_{R,C}(i,j)=\sqrt{q_R(i)q_R(j)}
   [G_c(i,j)-\widetilde G_{\mathbb Z^3\setminus C}(i,j)],
 \qquad\tau_R(C)=\|B_{R,C}\|_{\rm HS}^2,
 \qquad E\tau_R(C)^2\le C_\tau:=124/3.
 \tag{F527}
\]
The complete C4D-v2 proof, its full review and actual author reception have been personally read. Its separate moving-deleted-kernel passage is retained; F519 is not used to claim convergence of an \(H\)-dependent kernel. The kernel is entrywise nonnegative, without a positive-semidefinite deletion assertion.

Writing \(M=M_R(C)\), the two already established marginal moment bounds under this very same probability imply
\[
 E[M^a\tau^b]\le C_5^{a/5}C_\tau^{b/2}
 \quad\left(a,b\ge0,\ \frac a5+\frac b2\le1\right).
 \tag{F528}
\]
Apply Hölder to \((M^5)^{a/5}\), \((\tau^2)^{b/2}\), and the remaining constant factor. Zero exponents are interpreted as one. If \(a/5+b/2<1\), the same bound at a slightly larger common exponent gives a uniform \(L^r\) bound for some \(r>1\), hence uniform integrability. At the boundary only the stated first-moment bound follows.

One formerly boundary cost in C4D26 is now strictly inside this region:
\[
 E[(M^2\tau)^{10/9}]\le C_5^{4/9}C_\tau^{5/9},
 \qquad
 E[M^2\tau\,\mathbf1_{\{M>T\}}]
 \le(C_5C_\tau)^{1/2}T^{-1/2}.
 \tag{F529}
\]
The first estimate uses \((2\cdot10/9)/5=4/9\) and \((10/9)/2=5/9\). For the second, Cauchy–Schwarz gives \((E\tau^2)^{1/2}(EM^4\mathbf1_{\{M>T\}})^{1/2}\), and F522 pays the latter factor. This is genuine raw-law mixed-cost uniform integrability; the sharper old first-moment bound \(E M^2\tau\le124/\sqrt6\) remains C4D25's result. No independence of \(M\) and \(\tau\) is asserted.

These estimates contain neither the original Gram weight \(4f_k^2\langle B_C,B_D\rangle_{\rm HS}/T_0\) against the root sum and \(Q_k\otimes Q_k\), nor a common-output factor \(P^{-3}\), nor an inverse-loss or inverse-native-mass denominator. When such normalizers can shrink, these absolute raw-law bounds do not pay relative truncation or a positive response. No positive lower bound for joint boundary hit, attachment, original Gaussian-pool response, or critical spin fourth deficit is inferred. The fifth moment does not imply a positive exponential moment or control all higher occupations.

## 7. Source, authorship and review boundary

The primary old tensor input is Defect equation (16), fixed ref `070dcdf05c3784093e896738009e50a0c6670f56`, main blob `4b31d0e121b4678328a042b8ca4518afc62bb4b0`. Its complete proof and both complete old reviews were personally read during the immediately preceding frozen CP/Defect intake; its main has also been fully reread for this application. The raw main has 11241 bytes, 303 LF, one internal CR and a final LF. No newline normalization was performed. The historical reviews and lead-reconstruction record are present; a separate hash/time author-reception artifact was not located in the intake's bounded filename search. That provenance boundary is preserved rather than inventing an acceptance record. The actual finite normalized character proof, not a review label, supplies F55.

CP's full-hole scalar logarithmic theorem was also fully read and audited in that intake, but is not a mathematical premise of F57, F510 or F514. In particular no coefficientwise sign is inferred by differentiating or polarizing a same-direction scalar inequality. The separately old fourth comparison is exactly what closes the specified FTD remainder here.

FTD-v1 is this author's earlier, separately frozen finite proof, main blob `c2ea6d3b414cf09df20f5cf4c323aeb1ce8c476d`. Root's complete noncontributor review, blob `c96a1109ff2959aabc7d304b22027ccd18fc7bc2`, and this author's actual reception, blob `ee1f6dcd0714a1e6de5920992a0ffc6d1377e8ee`, were personally fully read before this application. Root disclosed its earlier FEC authorship; that does not make it an FTD coauthor. This note adds no FTD or FEC vote. FTD's original three author objects, its review, reception and historical unpaid \(\mathcal W_k\) description remain byte-for-byte unchanged.

CTP and C4D-v2 main/review/reception bodies were personally read in full at fixed ref `70b71b85b207307ffb5df0e468de5aba52c4839e`. The main bodies were previously read for source scope and now freshly reread; each main's complete review and actual author reception are newly retrieved/read for this application. Their FE/ID/CT ancestry is adopted through the specified completed application theorems, not represented as a new full recursive ancestry audit. The exact byte identities, reading intervals, current verifications and retained dependencies are in the author source ledger.

The parent assigned the source-intake and subsequent original-root goal, and named the scope checks, without supplying this application's equations, parameters or proof. It independently read the old Defect source; that source reading is not authorship of F51–29. All new combinations, zero-extension case handling, probability passages and consequences in this note were formed by `/root/peer_audit_c`. No other agent supplied a prefreeze repair. Old c authorship/review roles confer no independent vote on this new manuscript. Its first new review must cover the whole frozen note and disclose any dependency-author relationship.

The original conjunction remains OPEN: a fixed pure-power normalization, all-real-mesh convergence without selecting subsequences, a non-Gaussian critical field with the required mixed Schwartz moments, full OS/clustering and separated smooth kernels, and the prescribed conformal covariance. Component measures, upper occupation moments and their relative-cost limitations have been kept distinct throughout.

Only new scratch objects are written. No mathematical program, simulation, finite-model search, CAS, received script or old checker is executed; administrative Python uses only `uv run --offline python` for exact text, source identities and real-clock records. AGENTS2 is not read. Existing frozen objects, canonical research, other units and remote/Forum objects are unchanged. The complete manuscript and source ledger will be actually read back before the separately recorded author freeze, and that freeze will be read before handoff.

[Defect]: https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[FTD]: ../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-deletion-trace-and-fourth-tensor-deficit.md
[CTP]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-current-third-moment-passage.md
[C4D]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-current-fourth-moment-and-deletion-square-v2.md
