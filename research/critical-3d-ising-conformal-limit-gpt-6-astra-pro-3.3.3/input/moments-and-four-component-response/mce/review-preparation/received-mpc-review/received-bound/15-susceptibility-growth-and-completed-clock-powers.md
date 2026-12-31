> Publication status — Ising 3.3.3 batch 136: GRC adopted unchanged after one complete independent nonauthor TGT review, zero mandatory or unresolved findings, and the sole author's complete review acceptance. The author's historical pending-review text remains verbatim below; original-law and source-role boundaries are retained.

# Susceptibility growth on the original record scales and fixed completed-clock powers

GRC-v1 author candidate. Unit Ising 3.3.3. Sole new-proof author: /root. A complete independent nonauthor review is pending. The original non-Gaussian conformal-limit problem remains OPEN.

The baseline unit already proves an all-scale susceptibility lower power 4/3 and a limsup growth exponent at least 3/2. SD already supplies the exact Gaussian record rule and its bounded increments. SUI proves initial likelihood integration on that rule for its original parameter range, and CET proves a general-envelope proper-current moment theorem and completed-clock transfer. This note combines those existing inputs and explicitly extends the parameter range of the same record formula. The key extra check is its on-site covariance bound, obtained from the record comparison at radius one. No stronger susceptibility exponent or all-real covariance hypothesis is assumed.

For each fixed finite clock power and each rate exponent below 1/3, the result supplies one specified record family of positive upper logarithmic density on which the original completed-loss approximation has that rate. The chosen family can depend on both parameters. A separate, smaller range has positive lower logarithmic density. Neither statement supplies one fixed family carrying all limiting choices.

## 1. Original covariance, sources and record rule

Work throughout with the fixed infinite-volume critical free zero-field nearest-neighbor Ising state on Z³. Set
\[
 G(z)=E[\sigma_0\sigma_z],\quad q(n)=G(ne_1),\quad
 \chi_t=\sum_{|z|_\infty\le t}G(z),\quad
 \Xi(R)=\sum_z e^{-|z|_2^2/(4R^2)}G(z).
 \tag{GRC1}
\]
Here \(\chi_t=\chi_{\lfloor t\rfloor}\) is a spatial sum in that same infinite state. It is not a susceptibility of a changing finite-volume Gibbs measure. At every real \(R\ge1\), keep exactly
\[
 w_R(a)=e^{-|a|_2^2/(2R^2)},\quad X_R=\sum_aw_R(a)\sigma_a,\quad
 F_R(a)=\sum_bw_R(b)G(a-b),\quad
 \lambda_R=F_R(0),\quad V_R=EX_R^2 .
 \tag{GRC2}
\]
All Gaussian tails, physical labels and normalizers remain unchanged.

For a fixed selection parameter \(0<\eta<3/2\), define
\[
 s_j=\log_2\Xi(2^j),\quad h_j=s_j-\eta j,\quad
 M_j=\max_{0\le i\le j}h_i,\quad
 H_\eta=\{j\ge1:h_j>M_{j-1}\},\quad
 E_\eta=\bigcup_{j\in H_\eta}[2^j,2^{j+1}).
 \tag{GRC3}
\]
For \(0<\eta<1\), this is exactly SD17–20's existing selector, with the same strict records and half-open intervals. For \(1\le\eta<3/2\), GRC3 extends the parameter range of that very formula. It does not assert that SD or SUI had already proved this extension. The parameter is not an anomalous dimension. Write
\[
 \underline d_{\log}(E)=\liminf_{T\to\infty}
 \frac1{\log T}\int_1^T1_E(R)\frac{dR}{R},
 \qquad
 \overline d_{\log}(E)=\limsup_{T\to\infty}
 \frac1{\log T}\int_1^T1_E(R)\frac{dR}{R}.
 \tag{GRC4}
\]

The adopted all-real source comparisons are
\[
 \Xi(R)\asymp\chi_{\lfloor R\rfloor}\asymp\lambda_R,\quad
 V_R\asymp R^3\lambda_R,\quad
 \lambda_R w_R(a)\le F_R(a)\le\lambda_R,\quad
 q(n)\le C\chi_n/n^3\ (n\ge1).
 \tag{GRC5}
\]
These are the original MMS/Gaussian comparisons written out in SUI7 and its complete review, not covariance radiality. In particular \(G(z)\le q(|z|_\infty)\) and \(G(z)\ge q(|z|_1)\); all denominators below are positive by the nearest-neighbor path bound.

## 2. Statement and quantifiers

**Record and envelope theorem.** For every fixed \(0<\eta<3/2\), the exact set in GRC3 satisfies
\[
 \overline d_{\log}(E_\eta)\ge
 \frac{3/2-\eta}{3-\eta}>0.
 \tag{GRC6}
\]
For every fixed \(0<\eta<4/3\), it also satisfies
\[
 \underline d_{\log}(E_\eta)\ge
 \frac{4/3-\eta}{3-\eta}>0.
 \tag{GRC7}
\]
At every one of its scales,
\[
 \frac{\Xi(r)}{\Xi(R)}\le4^\eta(r/R)^\eta
 \quad(1\le r\le R,\ R\in E_\eta),\qquad
 \lambda_R\ge c_\eta R^\eta .
 \tag{GRC8}
\]
There is one finite constant \(A_\eta\), fixed before R varies, such that with \(\gamma=3-\eta\in(3/2,3)\),
\[
 G(z)\le
 \begin{cases}
 A_\eta\lambda_RR^{-3}\bigl(R/(1+|z|_\infty)\bigr)^\gamma,
                           & |z|_\infty\le R,\\
 A_\eta\lambda_RR^{-3},& |z|_\infty>R ,
 \end{cases}
 \qquad R\in E_\eta .
 \tag{GRC9}
\]
Thus \(E_\eta\subset\mathcal H_{A_\eta,\gamma}\) in the precise general-envelope notation of CET3. This is a pointwise statement on the specified set, with no intersection of independently selected families.

For the initial four-mark law, let \(U=(a,b,x,y)\) remain ordered, including coincidences, and put
\[
 W_4=w_aw_bw_xw_y,\quad s=G_{ab},\quad u=G_{xy},\quad
 z=g(a\triangle b\triangle x\triangle y),\quad
 p_R(U)=W_4su/V_R^2,\quad
 \xi_R=z/(su),\quad c_R=E_{p_R}\xi_R=EX_R^4/V_R^2\in[1,3].
 \tag{GRC10}
\]
Here \(g(B)=E\prod_{v\in B}\sigma_v\) for each finite parity set B; XOR affects sources only, while all four physical marks remain ordered. The proper law \(Q_R\) has mark prior \(q_R(U)=p_R(U)\xi_R/c_R\) and original conditional integer currents with sources \((a\triangle b\triangle x\triangle y,\varnothing)\). Its complete union root components include positive even counts and singleton components. If \(M_a,M_b\) are their full Gaussian masses, with a shared component counted twice, put \(Z_w=(M_a+M_b)/\lambda_R\), exactly as in CET2.

On the same \(E_\eta\), simultaneously under their respective original laws,
\[
 \sup_{R\in E_\eta}E_{p_R}\xi_R^{p_0}<\infty
       \quad\left(1\le p_0<\frac3{3-\eta}\right),\qquad
 \sup_{R\in E_\eta}E_{Q_R}Z_w^q<\infty
       \quad\left(1\le q<p_*(\eta):=2+\frac{2\eta}{3-2\eta}\right).
 \tag{GRC11}
\]
The first statement is SUI's integration argument with GRC8's new on-site justification and the extended parameter range. The second is a direct application of CET's already proved general-envelope theorem. It is not a new root-color expansion.

Retain NWA's original full-current approximation and its completed-loss measures \(\mathfrak L_R,\widehat{\mathfrak L}_R\), defined precisely in Section6 below, together with the original pre-answer clock \(a_j\). For fixed
\[
 1<p_0<3/(3-\eta),\qquad
 \max\{2,r\}<q<p_*(\eta),\qquad 0\le r<q,
\]
one has
\[
 \int a_j^r\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 \le C_{\eta,p_0,q,r}R^{-\beta_0(1-r/q)},\qquad
 \beta_0=\frac23(1-1/p_0),\qquad R\in E_\eta .
 \tag{GRC12}
\]
For \(r=0\), use \(a_j^0=1\), also at \(a_j=0\). The same rate controls every common measurable score bounded in absolute value by \(1+a_j^r\), with its controlled extension to the Q-supported count space. No equality of the two future laws is assumed.

Two parameter consequences are
\[
 \begin{gathered}
 \text{for each fixed finite }r\ge0\text{ and }0<\kappa<1/3,\quad
 \text{there is one }E_\eta\text{ with }\overline d_{\log}(E_\eta)>0\\
 \text{such that }\int(1+a_j^r)\,
 d|\widehat{\mathfrak L}_R-\mathfrak L_R|=O(R^{-\kappa})
 \quad(R\to\infty,\ R\in E_\eta);
 \end{gathered}
 \tag{GRC13}
\]
\[
 \begin{gathered}
 \text{for each fixed }0\le r<10
 \text{ and }0<\kappa<4(10-r)/135,\quad
 \text{there is one }E_\eta\text{ with }\underline d_{\log}(E_\eta)>0\\
 \text{for the same }O(R^{-\kappa})\text{ conclusion.}
 \end{gathered}
 \tag{GRC14}
\]
Every parameter is fixed before R varies. GRC13 has positive **upper** logarithmic density, and gives an unbounded family. It supplies no positive lower density in its entire range, no bounded gaps and no all-real result. GRC14 has positive **lower** logarithmic density in its stated smaller range. No limiting endpoint or uniformity over r, q or eta is claimed.

## 3. Use the old growth, then count the exact records

The baseline susceptibility note [SG] proves \(\chi_N\ge cN^{4/3}\) for every integer \(N\ge1\). It also records the already known consequence
\(\limsup_{N\to\infty}\log\chi_N/\log N\ge3/2\) of critical bubble divergence. To make the latter implication explicit, if that limsup were less than3/2, some \(p<3/2\) would give \(\chi_N\le N^p\) for all sufficiently large N. GRC5 and upper MMS would imply \(G(z)\le C(1+|z|_\infty)^{p-3}\). Its square is summable in dimension3, contradicting [DCP, Theorem1.8]. This is SG's existing argument, reproduced to retain its limsup quantifier. It is not an all-scale lower power3/2.

SD10 is the exact Gaussian spectral estimate \(1\le\Xi(2R)/\Xi(R)\le8\). The all-scale lower bound and the limsup consequence above therefore give
\[
 0\le s_j-s_{j-1}\le3,\qquad
 s_j\ge\tfrac43j-C,\qquad
 \limsup_{j\to\infty}s_j/j\ge\tfrac32.
 \tag{GRC15}
\]
For the last implication choose \(j=\lceil\log_2N\rceil\), use
\(\Xi(2^j)\ge e^{-3/4}\chi_N\), and \(j=\log_2N+O(1)\).
The all-real 4/3 bound likewise absorbs \(\lfloor R\rfloor\ge R/2\).
The stronger published \(\chi_N/N^{4/3}\to\infty\) refinement is preserved as prior work, but its additional sliding-infrared input is not needed for this note.

At a strict record, \(0<M_j-M_{j-1}\le h_j-h_{j-1}\le3-\eta\); away from records the maximum does not increase. For every integer \(J\ge1\),
\[
 (3-\eta)\#(H_\eta\cap[1,J])
 \ge M_J-M_0\ge s_J-\eta J-s_0 .
 \tag{GRC16}
\]
Use the all-J bound in GRC15 for the lower density, and its limsup subsequence for the upper density. Each complete dyadic interval contributes \(\log2\). For a general cutoff \(2^J\le T<2^{J+1}\), the complete intervals through J-1 prove GRC7. Along \(T=2^{J+1}\) chosen from the limsup subsequence, intervals through J prove GRC6. A single omitted endpoint or interval changes neither limit. No new Pliss theorem or probabilistic scale selection is used; this is SD's counting proof with the two stronger, differently quantified inputs.

At a record j, \(h_i\le h_j\) for every \(0\le i\le j\). For \(R\in[2^j,2^{j+1})\) and \(1\le r\le2^j\), take \(i=\lceil\log_2r\rceil\); then
\(\Xi(r)/\Xi(R)\le2^{-\eta(j-i)}\le(4r/R)^\eta\).
For \(2^j<r\le R\), monotonicity bounds the ratio by one and \(r/R>1/2\). This proves the first GRC8 for every positive eta in the present range.

Crucially, take \(r=1\) there. Since \(\lambda_R=\Xi(R/\sqrt2)\) and SD10 gives
\(\Xi(R/\sqrt2)\ge\Xi(R/2)\ge\Xi(R)/8\), one gets
\[
 \lambda_R\ge\frac{\Xi(1)}{8\,4^\eta}R^\eta
 \quad(R\in E_\eta).
 \tag{GRC17}
\]
This pays \(G(0)=1\) in the envelope. It does not infer an all-real \(R^\eta\) lower bound from the coarse4/3 theorem when eta is larger. Reusing SUI's former all-real \(\lambda_R\ge cR\) argument without this replacement would not justify the extended eta range.

For \(1\le d=|z|_\infty\le R\), upper MMS, GRC5, \(\chi_d\le e^{3/4}\Xi(d)\), and GRC8 give \(G(z)\le C_\eta\lambda_RR^{-\eta}d^{\eta-3}\). Replacing d by1+d changes only a fixed constant. GRC17 supplies the case d=0. If d>R, monotonicity and \(q(\lfloor R\rfloor)\le C\lambda_R/R^3\) supply the outer branch. This proves GRC9, enlarging one fixed constant for bounded real R if necessary. In particular \(\gamma>3/2\) is strict throughout; no limit of envelope constants at eta3/2 is taken.

## 4. The lower covariance bound on the same selected scales

Here we spell out why SUI's annular and axial steps need only eta>0 once the on-site term has been paid. Choose \(c_\chi>0\) in \(\chi_R\ge c_\chi\Xi(R)\), then fix \(0<\varepsilon\le1/4\) with
\(e^{3/4}4^\eta\varepsilon^\eta\le c_\chi/2\).
For all sufficiently large \(R\in E_\eta\), \(n=\lfloor\varepsilon R\rfloor\ge1\) satisfies
\[
 \chi_R-\chi_n\ge(c_\chi/2)\Xi(R).
 \tag{GRC18}
\]
Indeed the inner sum is bounded by \(e^{3/4}\Xi(n)\), then by GRC8. Each point of the annulus has covariance at most q(n), and its number is at most27R³. Hence \(q(n)\ge c_\eta\lambda_R/R^3\).

Set \(m=2\lfloor\varepsilon R/4\rfloor\). For \(R\ge8/\varepsilon\), this is positive and even, \(\varepsilon R/4\le m\le\varepsilon R/2\le n\), and \(m/2\ge\varepsilon R/8\). GRC5 and monotonicity give
\[
 q(m)\ge c_\eta\lambda_R/R^3,\qquad q(m/2)/q(m)\le K_\eta
 \tag{GRC19}
\]
with a fixed \(K_\eta\ge1\). The radii m and n need not themselves belong to the record set.

The positive axial moment representation in [ADC, PropositionA.6], already used and directly checked in SUI, makes \(\log q\) convex for positive arguments. Its secant from m/2 to m therefore gives
\(q(k)\ge q(m)K_\eta^{-2(k-m)/m}\) for integers \(k\ge m\); for smaller k use monotonicity. Lower MMS yields
\[
 G(z)\ge c_\eta(\lambda_R/R^3)
       e^{-C_\eta|z|_1/R}\quad
 (z\in\mathbb Z^3,\ R\in E_\eta,\ R\ge R_\eta).
 \tag{GRC20}
\]
This is the existing IM/SIE/SUI axial propagation on the original homogeneous lattice. It is not asserted after adaptive deletion or conditioning on an actual current history. No assumption eta<1 entered GRC18–20. The constants and \(R_\eta\) are fixed once eta is fixed.

## 5. Original initial likelihood and proper-root moments

Let \(p=p_0>1\) with \(\gamma p<3\). The usual four-point upper pairing bound, valid with all label repetitions, gives
\(\xi_R\le1+U_1+U_2\), where
\(U_1=G_{ax}G_{by}/(G_{ab}G_{xy})\) and
\(U_2=G_{ay}G_{bx}/(G_{ab}G_{xy})\).
Exact cancellation under the original two-pair prior gives
\[
 E_{p_R}U_1^p=V_R^{-2}
 \sum_{a,b,x,y}W_4G_{ax}^pG_{by}^p(G_{ab}G_{xy})^{1-p}.
 \tag{GRC21}
\]
This is an extended nonnegative-sum identity before integrability has been established. Put \(A_R=\lambda_R/R^3\). GRC20 bounds the negative powers of the two denominators by
\(C_{\eta,p}A_R^{-2(p-1)}
e^{C_{\eta,p}(|a-b|_1+|x-y|_1)/R}\).
Each endpoint appears once in that linear exponent. Absorb it into half of each original Gaussian exponent. The remaining deterministic positive sum factors into the crossed pairs, so
\[
 E_{p_R}U_1^p\le
 C_{\eta,p}A_R^{-2(p-1)}V_R^{-2}J_{p,R}^2,\quad
 J_{p,R}=\sum_{a,x}e^{-(|a|_2^2+|x|_2^2)/(4R^2)}
                      G(a-x)^p .
 \tag{GRC22}
\]
This factorization is not an assertion of four-source probabilistic independence.

Square completion, the uniform shifted lattice Gaussian sum, and GRC9 imply
\[
 J_{p,R}\le C_{\eta,p}A_R^pR^3
 \sum_d e^{-|d|_2^2/(8R^2)}
 \left[1+\left(\frac R{1+|d|_\infty}\right)^{\gamma p}\right]
 \le C_{\eta,p}A_R^pR^6 .
 \tag{GRC23}
\]
For the last bound, the outer Gaussian sum is \(O(R^3)\); the inner singular sum is bounded by
\(CR^{\gamma p}\sum_{j=0}^{\lfloor R\rfloor}(1+j)^{2-\gamma p}=O(R^3)\) since \(\gamma p<3\).
The \(j=0\) contribution is included. Using \(V_R\asymp A_RR^6\) cancels every remaining power in GRC22. The same argument treats \(U_2\), and the convex sum inequality proves the first GRC11 for large selected R. For p=1, use \(E_{p_R}\xi_R=c_R\le3\).

On the bounded remainder \(1\le R\le R_\eta\), the path bound
\(G(v)\ge(\tanh\beta_c)^{|v|_1}\) bounds xi by a fixed exponential in the four endpoint norms. The actual prior is bounded by a constant times the product of \(w_{R_\eta}\) because \(V_R\ge1\) and \(G\le1\). Gaussian summation pays every fixed finite moment uniformly there. Thus the first GRC11 holds at every selected real scale, without a floor or small-scale gap. The constants may depend on p and eta, and no uniform endpoint is asserted.

Now apply the **general** CET3–6 theorem, whose hypotheses are \(3/2<\gamma<3\) and the fixed constant envelope \(\mathcal H_{A_\eta,\gamma}\). GRC9 verifies them on every R in our set. It yields exactly the second GRC11, with
\(p_*(\gamma)=2+2(3-\gamma)/(2\gamma-3)
=2+2\eta/(3-2\eta)\).
This application does not extend CET's old special E_eta statement by quotation; it verifies CET's separately proved general hypothesis at the newly extended selector.

All of CET's original integer-current construction, proper mark normalizer \(c_RV_R^2\), observer collisions, positive even edges, complete components and critical-limit order are retained. No covariance hypothesis is imposed on a hole. No independent-sign model for physical spin domains, or unmarked/randomly reweighted substitute for Q, is used.

## 6. Original completed losses and the inherited transfer

We retain the actual NWA kernel and CET23–31 definitions to specify the object controlled. For fixed U, let \(P^U\) be the original complete sourced-plus-vacuum currents and \(Q^U\) the complete four-source-plus-vacuum currents. Both use the unchanged nominal initial rule, the proper stop T excluding the separating answer, and the same permitted observation \(\nu\le T\). The initial probabilities are p_R and q_R in GRC10; P_R mixes \(P^U\) with p_R, and Q_R mixes \(Q^U\) with q_R.

Under NWA's actual two-spin/eligible-coin input, let \(h_U\) be the mass of the intersection of its two original source-even events. Define
\[
 f_R(U)=1_{\{x\ne y\}}h_U/s,\quad
 \nu_P=p_R f_R P^U,\quad \nu_Q=p_R f_R Q^U,\quad
 \epsilon_R=E_{p_R}f_R,\quad m_R=E_{p_R}(f_R\xi_R).
 \tag{GRC24}
\]
The old bounds give \(0\le f_R\le1\), \(\epsilon_R\le CR^{-2/3}\),
\(\widehat P_R-P_R=\nu_Q-\nu_P\),
\(|\widehat P_R-P_R|=\nu_Q+\nu_P\), and
\(\xi_R\nu_Q=c_Rf_RQ_R\le c_RQ_R\).
These are NWA/GN's already proved full-law identities, including the exact-Q output. They are not a new source-mixing approximation.

For the original initial sector A and permitted common stopped alive density L, retain \(L_0=1_A\xi_R\) and \(L_k\le1_A\min\{\xi_R,\mathcal R_{k\wedge\nu}\}\), where \(\mathcal R\) is the original proper pre-answer likelihood process. Retain the actual answered decreases and clock
\[
 d_j=1_{\{j<\nu\}}(L_j-L_{j+1})\ge0,\quad
 \sum_jd_j\le1_A\xi_R,\quad
 a_j=\lambda_R^{-1}\sum_{i<j,\ i<T}w_R(z_i),\quad
 \mathfrak L_R=P_Rd_j,\quad
 \widehat{\mathfrak L}_R=\widehat P_Rd_j .
 \tag{GRC25}
\]
L has the original proper density bound, is padded constantly after nu, and uses the fixed zero extension off the supported common record. The finite kernel is the same in the two displayed measures. No answer, numerical cap, policy, source, clock unit or continuation law is changed. CET27 gives
\[
 |\widehat{\mathfrak L}_R-\mathfrak L_R|
 =e_P+e_Q,\qquad e_P=\nu_Pd_j\le\mathfrak L_R,\quad
 e_Q=\nu_Qd_j,\qquad e_P(1),e_Q(1)\le m_R .
 \tag{GRC26}
\]

By the first GRC11 and Holder under the **original p_R**,
\[
 m_R\le(E_{p_R}\xi_R^{p_0})^{1/p_0}
             \epsilon_R^{\,1-1/p_0}
 \le C_{\eta,p_0}R^{-\beta_0},\qquad
 \beta_0=\tfrac23(1-1/p_0).
 \tag{GRC27}
\]
If an already specified CD numerical cap improves this mass bound, it remains available, but it is not needed here.

Choose a fixed \(q\in(\max\{2,r\},p_*(\eta))\) and \(K\ge1\) with \(E_{Q_R}Z_w^q\le K\) on E_eta. Set \(D=3\,6^qK\). CET28–31, on the just verified general envelope, give
\[
 e_P\{a_j>L\}\le\min\{m_R,DL^{-q}\},\qquad
 \int a_j^q\,de_Q\le D ,
 \tag{GRC28}
\]
\[
 \int a_j^r\,d(e_P+e_Q)
 \le\left(1+\frac q{q-r}\right)D^{r/q}
                   m_R^{1-r/q}\quad(0\le r<q).
 \tag{GRC29}
\]
For clarity, the original P tail in GRC28 is obtained by transferring only the first observed pre-answer clock-hit cylinder through LC's integrable proper stopped density, then applying OQ's Q pathwise clock bound \(6Z_w\). No original P future score is changed to a Q future score. The Q error uses \(\xi_R\nu_Q\le c_RQ_R\). Layer integration gives the first term of GRC29 and Holder gives its second, exactly as in CET. At m_R=0 both error measures vanish, so no division by zero occurs. At r=0 their masses give \(2m_R\). A q-tail is not called a finite original completed q-moment.

Combining GRC27 and GRC29 proves GRC12. Adding the total variation bound \(2m_R\) proves the assertion with weight \(1+a_j^r\) and all dominated scores. A future functional originally defined only on P-supported records must have a specified measurable extension bounded by that weight on Q-supported records; the theorem does not identify the future laws. In particular it preserves the original P-completed target term displayed in NWA21.

## 7. Parameter choices, a concrete lower-density case, and limits

As eta increases to3/2 from below, the allowed initial endpoint \(3/(3-\eta)\) increases to2, \(p_*(\eta)\) tends to infinity, and the supremum of the initial rate \(\beta_0\) increases to1/3. For any one fixed finite r and any \(\kappa<1/3\), choose eta sufficiently close to3/2 and then fixed strictly interior \(p_0,q\) so that \(\beta_0(1-r/q)>\kappa\). GRC6 is strictly positive for that fixed eta. This proves GRC13 without choosing any parameter as a function of R.

For positive lower logarithmic density restrict eta<4/3. As eta increases to4/3, the initial endpoint tends to9/5, \(p_*(\eta)\) tends to10, and the limiting supremum of \(\beta_0(1-r/q)\) is
\[
 \frac8{27}(1-r/10)=\frac{4(10-r)}{135}.
 \tag{GRC30}
\]
For \(r<10\) and kappa strictly below this value, choose fixed interior parameters. GRC7 then proves GRC14. No assertion at the limiting rate, or at r=10 with positive lower density, follows from this argument.

For a fully fixed example choose
\[
 \eta=5/4,\quad\gamma=7/4,\quad
 p_0=3/2<12/7,\quad q=6<7=p_*(5/4),\quad r=2.
\]
GRC7 gives \(\underline d_{\log}(E_{5/4})\ge1/21\).
CET4's odd choice n=27 has
\(\alpha_{27}=125/31>4=q-2\), so this q is supplied by a single finite cycle order. Here \(\beta_0=2/9\) and \(\beta_0(1-2/6)=4/27\). Consequently
\[
 \int(1+a_j^2)\,
 d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 \le C R^{-4/27},\qquad R\in E_{5/4}.
 \tag{GRC31}
\]
The arithmetic is ordinary written algebra. No optimized constant or practical complexity estimate is asserted.

The results are unconditional statements on deterministic subsets of the actual critical scale axis. They do not say that a prescribed deficit-collapse sequence intersects those subsets, that fixed-factor images of them retain the same bounds under a changed full law, or that the original marked physical response is small. The source comparisons concern the full homogeneous covariance, not actual adaptive deleted-domain denominators. The explicit NWA kernel still samples original target-current laws as a statistical kernel; it is not a native selected-spin construction.

Thus arbitrary one fixed polynomial growth of the **specified completed approximation error** can be paid on a suitably chosen unbounded record family. This does not pay every weighted current functional, the bounded-clock original P response, a positive native capture, a Binder floor, pure-power normalization, uniqueness of a full-mesh S' field, its non-Gaussian hierarchy, or full conformal/OS covariance. The original target remains OPEN.

## 8. Sources, credit and independent formation

All source units have equal standing. The proof uses their actual hypotheses and statements, not their review counts or names. No general novelty claim beyond the bounded inspected sources is made.

Earlier applications of the same susceptibility input remain credited. The published regular-annuli-susceptibility-upgrade already strengthens complete critical regular-annulus abundance and pair-current IIC windows; susceptibility-tangent-budget already strengthens scalar-normalization and Ward discretization budgets. Their exact source identities and this root's selected/full comparison reading are in the metadata. Neither those older applications nor their underlying growth are new GRC results, and neither is used to replace the exact current measures or record rule here.

- [SG] The original baseline unit's susceptibility-bound.md, Git blob4e52753101323f8d104c95965d2e9829aebdff97, and its strict-refinement context291f4e8547cb2201c2b0be9a8de993ea032d4d8b. The all-scale4/3 bound and the bubble limsup consequence predate this note. The peer332 adoption review22771a99697143861cf82558d14db4f56ecc305f is preserved at its own actual scope. URLs: https://github.com/TheorySwampland/ising-model/blob/ab5962fcdcaba804297943c9c706d5b383e589cb/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md and https://github.com/TheorySwampland/ising-model/blob/ab5962fcdcaba804297943c9c706d5b383e589cb/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md .
- [SD] Unit3.3.7, scale-density.md, blobb0354a4e162e9373efef280f10a35c5fbd24708a, with complete review95a45b2d19e1e59ba26402b8b6fd2397b54253e8. It owns the Gaussian bounded-increment estimate, exact strict-record formula, classical running-maximum count and original0<eta<1 application. Its heat-bath joint law is never substituted for p_R or proper Q_R. URL: https://github.com/TheorySwampland/ising-model/blob/ab5962fcdcaba804297943c9c706d5b383e589cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md .
- [SUI] Initial Gaussian likelihood moments, canonical blobb64e3371ef83896c6851a32e173510df3d264090, unchanged raw4799efb01bfae7358963d76dbc23d8c866fe4149, complete reviewc63a98630ed87d276df251c6701fa2b5856da75b. IM/SIE's annular and axial mechanisms, PR's Gaussian integration and SL's original mark normalization retain their existing credit. Only their stated homogeneous-lattice inputs are reused. URL: https://github.com/TheorySwampland/ising-model/blob/ab5962fcdcaba804297943c9c706d5b383e589cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/initial-gaussian-likelihood-moments-on-positive-density-scales.md .
- [CET] Separated-cycle moments and completed-clock transfer, canonical blob97cee89bcb97c1668cca465a5c94ca2bf2885645, complete reviewb6e2aa33d51c11755f2e0edc9944b5eb047bd890. The general-gamma theorem, including its complete critical integer-record law and original completed transfer, is already paid. Its RM/CRB/RUI/QOM/CMT root and cycle inputs, FE/CQT construction, LC observed-cylinder change of law and OQ incidence estimate retain their own credits and scopes. URL: https://github.com/TheorySwampland/ising-model/blob/ab5962fcdcaba804297943c9c706d5b383e589cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/separated-cycle-moments-and-completed-clock-transfer.md .
- [NWA] Natural-input approximation and original completed loss, canonical blobe49476f6fe04576be84a97f0b298def2f5f0441d, complete review57c570a167594e0176d4d0a2d1d4ae31bb32dd43. It owns the particular kernel, exact error measures and original completed-law scope. GN's all-real unweighted error rate is adopted through that same argument, with complete GN main/reviewdc3a98708ea7f1369a3f2319fa6f1cc19c704a67/5e35b07a530413422b14bbb6539f8995dcb2110a also retained. URL: https://github.com/TheorySwampland/ising-model/blob/ab5962fcdcaba804297943c9c706d5b383e589cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-input-approximation-and-original-completed-loss.md .
- [DCP] Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem1.8 with its full short proof; selected model and Theorem1.3 statement/proof also actually read. No whole-paper or new audit of Theorem1.2's full upstream proof is claimed. URL: https://arxiv.org/html/2404.05700v2 .
- [ADC] Aizenman–Duminil-Copin, arXiv:1912.07973v4, AppendixA.3 PropositionA.6. Root's actual complete selected statement/finite-tube proof reading1487–1560 from SUI is retained, only for the axial delta test. No off-axis scalar spectral positivity or entire-paper audit is imported. URL: https://arxiv.org/html/1912.07973v4#A1.SS3 .

Root previously authored SUI and CET and completely reviewed NWA; those old roles are not reviews of GRC. The current record/envelope extension and its parameter consequences were formed independently by root after personally reading the specified published sources. Other agents were assigned only already published source preparation or independent unrelated tasks. No new GRC formula or proof step was sent to a prospective reviewer before the required immutable author-pair freeze and complete remote semantic readback. Their source summaries do not become root's own reading.

The companion complete metadata records exact source identities, full versus selected reading, actual clocks, bounded comparison scope and role history. Only own text/UTF8/hash/tree administration, GitHub plugin retrieval and authorized orphan creation, primary web reading and real clocks are used. No mathematical program, symbolic checker, simulation, enumeration, received helper, shell or filesystem call is used. Creating this author pair changes no existing repository path, tree, branch ref or peer unit. A review and a later actual publication remain separate future events.
