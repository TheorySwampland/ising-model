# Independent review of the finite-field Palm, sixth-order split and native bridges

2026-10-07 UTC, batch 11. Reviewer: observation11, independently of the GG author. **Decision: PASS for the finite statements and the stated ordered-limit consequences, after the explicit Palm/zero-normalizer scope clarifications recorded below.** This review supplies no positive critical fourth-amplitude estimate.

The entire [GG manuscript](ghost-critical-geometry.md), all of its new checker, and the actual helper functions imported by that checker were read. The finite Palm expansion, all sixth-order coefficients, source-mass transfer, factorial counting and native parity/reserved-padding argument were separately reconstructed. The original weighted-clock main and independent review were also read in full at the fixed batch checkpoint. Only their finite mass theorem is needed here; the historical infinite complete-component screen is not re-audited.

## 1. Bound objects and limited external inputs

The main proof reviewed after clarification is identified in the final identity record at the end of this note. The unchanged finite checker has:

| Object | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| check/ghost_critical_geometry.py | 10,205 | a4a3fded29ab9ccda575145febda5bc19a50aa5f2b12e04ce629761bcc06985f | cbb4c9515c13b300c6a851e0c921a88052fa6a24 |
| check/ghost-critical-geometry-result.json | 3,023 | 64cb5e4cea9bd7cf402a02e908507683abfa1ea2a0955a3054b4444e68c8344f | cbc8085d919ff550089e58a798af308f7655dcc1 |

The fixed old source identities, all at main 047b2744f581ba861fe41424c559588792a20d72 / tree bc88bef97e666436be5d298f290f406115721d8a, are:

| Source | Bytes | SHA256 | Read depth and use |
| --- | ---: | --- | --- |
| Own green-interaction-transfer.md | 25,438 | ac691bd59961d8eb22d6727a4a6a4a607073c69eba8d2169f653e42257bd2e86 | §§1–5 read directly; accepted complete-component submeasure, positive activity definition and exact exterior factors reconstructed |
| Peer 3.3.2 weighted-clock-source-mass.md | 19,452 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 | Entire WC1–WC21 read; finite WC4–WC9 independently reconstructed, later scale/history assertions not imported |
| Peer 3.3.2 review-weighted-clock-source-mass.md | 15,743 | 88f8d515c59744ccd6737d59e5e2156a8ba67b79660753c04ab9ec59c952e115 | Entire review read; source, clearing filtration and one-step/deletion-history distinction checked |

Their Git blobs are respectively 8a5a65b50d980cc717788342717e306dc9b0dcea, 00033e30d872de8bd93b3873be65ddfb92379d20 and 47aeaa27973a4957badcea294ac4815744cb0422.

The primary [Aizenman–Duminil-Copin finite current definitions and switching lemma, §3.1–3.2](https://arxiv.org/html/1912.07973v4) were reopened at the actual integer weights and finite switching formula. No four-dimensional scale theorem is used. [Newman–Wu, §1 and Proposition 13](https://arxiv.org/html/1708.08820v3), was reopened for the arbitrary nonnegative weighted Ising-source Lee–Yang statement and its product formula. The bounded finite-source specialization is independently justified below. This is a bounded primary-source intake, not a full-paper review.

## 2. Finite-field Palm law

In the augmented graph, switching the two source pairs \(a\triangle g\) and \(b\triangle g\) gives
\[
G_{H,h}(a,g)G_{H,h}(b,g)
=G_{H,h}(a,b)
 P_{H,h}^{a\triangle b,\varnothing}(a\leftrightarrow g).
\]
Subtracting it from \(G_{H,h}(a,b)\) proves GG7. When \(a=b\), the marked root is retained, even though the parity source is empty; the identity reduces to
\(1-m_a(h)^2=P^{\varnothing,\varnothing}(a\not\leftrightarrow g)\).
If a two-source partition vanishes, only the unnormalized zero identity is used, with no conditional probability assigned to an impossible source.

On the no-ghost-connection event, the complete component of \(a\) has both crossing currents and all its ghost counts zero. Its internal activity is therefore the zero-field sourced-plus-vacuum activity \(c_{a,b}(K)\). The entire exterior has exactly the factor
\[
Z_{H\setminus K}^2\phi_{H\setminus K}(h)^2/
 [Z_H^2\phi_H(h)^2].
\]
After multiplication by the original \(w_aw_b\), GG8 follows without altering the endpoint source. This factorization is valid for complete components, including marked singletons; retaining only one source path would not prove it.

Marking one two-leg component gives \(EC_2=h^2\chi(h)\). For \(h>0\), normalizing this intensity gives exactly GG11. At \(h=0\), the actual count vanishes identically; there is no count-size-biased Palm law. The revised text explicitly uses \(Q_0=Q\) only as a continuous extension of the density.

The pairing bound gives \(\phi_H(h)^2\le e^{Vh^2}\). Positivity and source restriction give \(1\le\phi_{H\setminus K}\le\phi_H\). Thus
\(e^{-t}\le r_h\le1\).
GG8 then gives \(e^{-t}\le\chi(h)/V\le1\), and the two factors yield precisely the density interval \([e^{-t},e^t]\) in GG12. These bounds do not give a density tending to one at fixed \(t\).

Finally \(h\,d\log\phi_H(h)^2/dh=2hm(h)\) counts the total ghost multiplicity. Subtracting the two-leg count gives GG13, which counts half-legs in higher sectors, not an event probability.

## 3. Independent sixth-order coefficient calculation

Put \(D_R=D_{H\setminus K}\), \(V_R=V(1-J)\), and \(\kappa_6=\kappa_6(M_H)\). The finite analytic expansions are
\[
\phi_H(h)^2
=1+Vh^2+(V^2/2-D/12)h^4+O(h^6),
\quad
\chi(h)=V-Dh^2/2+\kappa_6h^4/24+O(h^6).
\]
The \(h^2\) coefficient of GG8 gives \(E_QJ=D/(2V^2)=\delta\). Its \(h^4\) coefficient gives, after cancellation of the \(V^3\) terms,
\[
\kappa_6=12V^3E_QJ^2+2V(D-E_QD_R).
\]
No field derivative of a random component law was introduced.

The exact activity exchange is
\[
E_QD_R
=\frac6{VZ_H^2}
 \sum_{K,L\ {\rm disjoint}}a_1(K)a_2(L)
 Z_{H\setminus(K\cup L)}^2
=D\,E_{Q_4}(V_R/V).
\]
Thus \(D-E_QD_R=DE_{Q_4}J\ge0\); the relevant positivity follows from variance deletion and does not need pointwise fourth-defect monotonicity.

The accepted triple coefficient has no final survival factor:
\[
T_3=E_Q[(V_R/V)^2]-\frac{E_QD_R}{2V^2}.
\]
At order \(h^6\), the complete gas consists of three two-leg components, one four-leg component together with one two-leg component, or one six-leg component. Hence
\[
\frac{V^3}{6}-\frac{VD}{12}+\frac{\kappa_6}{360}
=\frac{V^3T_3}{6}+\frac V6E_QD_R+\mathcal A_3.
\]
The mixed four-plus-two term has no extra \(1/2\): its types distinguish the two marked components. Eliminating \(T_3\) and then using the first sixth-order identity gives
\[
D-E_QD_R=\frac32V^2E_QJ^2+\frac{45}{4V}\mathcal A_3,
\quad
\kappa_6=15V^3E_QJ^2+\frac{45}{2}\mathcal A_3.
\]
These are exactly GG22. On one spin, \(\mathcal A_3=2w^6/45\), so the two terms are \(15w^6\) and \(w^6\), matching the exact sixth cumulant \(16w^6\). This single-site check fixes the otherwise easy-to-miss ghost factorial.

For real nonnegative weights, the finite magnetization is bounded and its MGF has only imaginary zeros. Zero weights follow by approximation and Hurwitz. Writing the even function as \(F(z^2)\), bounded-source exponential type makes \(F\) have entire order at most \(1/2\). Its genus-zero product has no nonconstant exponential factor. The resulting coefficients are
\[
V=2\sum b_j,\qquad D=12\sum b_j^2,\qquad
\kappa_6=240\sum b_j^3
\le240(D/12)^{3/2}.
\]
This also explains why a Gaussian exponential factor in a general Lee–Yang product is absent for this finite bounded variable.

Substitution into the two positive decompositions yields exactly the constants
\[
E_QJ^2\le\frac8{3\sqrt6}\delta^{3/2},\quad
E_{Q_4}J\le\frac{10}{\sqrt6}\sqrt\delta,\quad
\mathcal A_3/V^3\le\frac{16}{9\sqrt6}\delta^{3/2}.
\]
The Markov tails and \(\delta\ge(3/50)(E_{Q_4}J)^2\) follow with the stated laws and exponents. The independent-spin example with one variance weight \(1/n\) and \(n^4\) remaining tiny weights has \(\delta\sim n^{-2}\) and \(E_QJ^2\sim n^{-3}\), verifying the claimed obstruction to a larger universal exponent. It is not an example of the original critical source.

## 4. Source mass and two good two-leg components

The weighted-clock proof is used only in its source-proportional finite specialization. Revealing the arrived clocks and the full cleared records leaves unobserved double-vacuum currents on the induced remainder. The rooted clearing decrement is \(F_A(z)^2\), so
\[
\frac d{du}E V(A_u)=-E\sum_z w_zF_{A_u}(z)^2.
\]
With the original \(W=\sum w_z\), weighted Cauchy gives
\(V_A^2\le W\sum w_zF_A(z)^2\).
After normalizing by \(V\) and applying Jensen,
\(y'\le-(V/W)y^2\).
The exact complete-record avoidance identity identifies \(y(u)=E_Qe^{-us_w(K)}\); therefore
\(y(u)\le(1+uV/W)^{-1}\).
Optimizing the exponential Markov bound yields
\(q_\varepsilon=\varepsilon e^{1-\varepsilon}\), proving the credited GG29. The auxiliary clearing process has not been identified with the sourced deletion chain.

The finite-field density bound immediately gives GG30. For ordered marking of \(m\) distinct two-leg components, the factorial moment is the accepted \(m\)-component submeasure times \(t^m\) and the exact exterior field ratio. In particular \(E(C_2)_m\le t^m\). For \(m=2\), the accepted mass is \(1-\delta\), and exchangeability makes each of its component marginals a submeasure of \(Q\). Subtracting the two bad-mass marginals costs at most \(2q_\varepsilon\), then the exterior ratio costs at most \(e^{-t}\). This proves the lower bound in GG31.

For \(Z=(C_{\rm good})_2\),
\[
EZ\ge e^{-t}t^2(1-\delta-2q_\varepsilon)_+,
\quad
EZ^2\le E(C_2)_2^2\le t^4+4t^3+2t^2.
\]
Cauchy–Schwarz on \(Z1_{\{Z>0\}}\) gives exactly GG32. No independence of the complete components was used. Two large two-leg components are disjoint by construction and do not themselves constitute crowding. The proof supplies no native-first-current source-mass statement.

## 5. Original support law and adaptive reserved bridges

Conditional on each original source parity, an edge with even parity has zero count probability \(1/\cosh k_e\); an odd parity edge is certainly present. The two-current even/even zero probability is therefore \(\operatorname{sech}^2k_e\). This proves that the union support, conditional on both parity vectors, is the odd-parity union plus an independent Bernoulli field of parameter \(\tanh^2k_e\). This remains true under the original pair law, because the Bernoulli probabilities depend only on the fixed couplings.

The split \(p_{0,e}=p_e/2\), \(q_e=p_e/(2-p_e)\) satisfies
\((1-p_{0,e})(1-q_e)=1-p_e\).
Exposing both parities, both marks and the first Bernoulli layer does not reveal the reserve layer. A measurably chosen family of edge-disjoint base-dependent paths therefore has independent reserve-opening events. Even if a chosen path already uses some base edges, demanding all its reserve edges open is a valid sufficient event, with probability at least \(q_*^L\). The union probability is at least \(1-(1-q_*^L)^m\).

Splitting off the event of an existing base connection gives exactly GG36 under the physical two-sourced-current law for \(\delta\). Selecting one shortest underlying path gives GG37. Consequently, for each finite \(L\),
\[
P(d(B)\le L)\le q_*^{-L}\delta.
\]
This is a valid necessary separation statement under a small deficit, with the prescribed outer-limit interpretation. The proof does not change the parity distribution to that of a colder or hotter Ising model. It removes the adaptive witness-selection penalty only after preserving an explicit independent reserve in the original support.

No actual lower bound on the selected-base bridge geometry has been proved. In particular the complete sourced-plus-vacuum mass bound cannot be inserted as a mass estimate for this partially exposed native base.

## 6. Independent checker run and ordered limits

The checker was run independently via the required uv Python command, sending its output to scratch. Its parsed JSON is identical to the author's recorded result. It passes:

- 99 positive-variance induced states on four graphs, including a zero-weight source and a disconnected graph;
- 297 exact field-Palm records, including 198 genuinely nonzero-field records;
- 81 exact original two-source-parity support laws on three graphs;
- 1,162 conditional adaptive shortest-bridge checks, with 186 strict lower bounds.

The enumeration uses rational \(\exp k_e\), exact zero/positive-even/odd current weights, and exact ghost Taylor coefficients through degree six. The direct tilted spin sums are separate from the current activity enumeration. Imported helpers were inspected at all functions actually called: bit/marked-component routines, the sourced mixture construction, current states and ghost polynomial convolution. The unused old checker drivers were neither run nor modified.

These are finite algebra and source-law checks. They do not test or establish a critical-scale probability. No new mirror checker was added.

At each fixed real Gaussian scale \(N\), the source has finite total coefficient mass. Uniform boundedness of the magnetic statistic by that mass passes all fixed moments, MGFs and fixed derivatives through free exhaustion. Thus the finite inequalities directly give the limsup/liminf statements in GG38 and the later field estimates. One first uses \(h_{N,H}=\sqrt{t/V_{N,H}}\) and its fixed-\(N\) convergence. No global component event is passed solely by local weak convergence, no infinite adaptive chain is needed, and no uniform outer-box/spatial-scale ratio is assumed.

## 7. Corrections and conclusion

The author accepted two scope clarifications during review: a genuine count-size-biased Palm law is defined only for \(h>0\), with \(Q_0\) merely a continuous extension; and a vanishing two-source partition is treated only through its zero unnormalized identity, never by an undefined conditional current law. Neither changes a displayed positive-source theorem, coefficient or checker.

All new finite mathematical conclusions pass after these clarifications. Their proper contribution is an exact finite-field Palm law, a positive sixth-order decomposition with sharper loss tails, and a legitimate adaptive bridge certificate in the two original sourced currents. The missing input remains an actual three-dimensional geometric or covariance-loss lower bound. Neither source mass, six-leg positivity, nor a fourth-defect-normalized Palm law supplies it. The prescribed fixed-power non-Gaussian conformal limit remains open.

### Final reviewed main identity

The reviewed [GG main](ghost-critical-geometry.md) has **23,288 bytes**, 405 lines, SHA256 **77db68338157ccaba7ca9d1c090b46b0799e76b59814fa1873ee804209ce0305**, Git blob **9e5ec48820dd6140f3dfc435b22e4e8b6488d24b**. Both requested scope sentences were read back in this exact object; the checker and result remain the unchanged objects identified in §1.

