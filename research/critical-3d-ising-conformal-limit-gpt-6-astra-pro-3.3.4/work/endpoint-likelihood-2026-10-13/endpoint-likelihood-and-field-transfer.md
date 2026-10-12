# Original likelihood endpoint and true colored-field transfer

Ising 3.3.4. New author draft, 2026-10-13. Proof author: `/root/audit_current_unit_group_b`; root proposed checking the endpoint behind CMU and its OFT application. This is an author-checked candidate for a separate complete nonauthor review, not an independent PASS. The original fixed-power, all-real-mesh non-Gaussian OS/Möbius problem remains **OPEN**.

The direct four-mark calculation below improves the tail obtained merely by optimizing the near-endpoint moments. On one unchanged original CMU/IRM corridor it proves
\[
 P_R(\xi_R>L)\le C_D\frac{\log(eL)}{L^2},\qquad L\ge1.
 \tag{EL1}
\]
Together with the already paid source-biased exponential field budget, this gives, for every original pre-color density \(0\le j_R\le\xi_R\),
\[
 E_{\overline P_R}[j_R\rho_R1_A]
 \le C_D\sqrt p\,[\log(e/p)]^{3/2},\quad
 E_{\overline P_R}[j_RY_R]
 \le C_D\sqrt{\eta_R}\log(64/\eta_R),
 \tag{EL2}
\]
where \(p=\overline P_R(A)\), \(0\le Y_R\le\rho_R\), and \(\eta_R=E_{\overline P_R}Y_R\le2\). Zero arguments have value zero. These bounds are uniform on the fixed corridor, not on arbitrary changing corridors. They are unnormalized statements about the original selected finite measure.

## 1. Exact original law and adopted contract

Work in the prescribed nearest-neighbor, zero-field, critical free Ising state on \(\mathbb Z^3\). At each real \(R\ge1\), retain
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 G(z)=\langle\sigma_0\sigma_z\rangle,\quad
 \lambda_R=\sum_z w_R(z)G(z),\quad
 V_R=\sum_{u,v}w_R(u)w_R(v)G(u-v),\quad A_R=\lambda_R/R^3.
 \tag{EL3}
\]
The mark marginal of the original law is
\[
 d\mu_R(a,b,x,y)=\pi_R(a,b)\pi_R(x,y),\qquad
 \pi_R(u,v)=w_R(u)w_R(v)G(u-v)/V_R.
 \tag{EL4}
\]
The full \(P_R\) then samples the original source-plus-vacuum integer currents conditional on the generating pair, with the original ordinary completion and complete pre-color record \(\mathscr D\). All four physical labels, including coincidences, are retained. The likelihood is the mark-measurable quantity
\[
 \xi_R=\frac{\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle}
                 {G(a-b)G(x-y)}\ge1,\qquad E_{P_R}\xi_R\le3.
 \tag{EL5}
\]
The denominators are strictly positive by the original positive path bound. The actual field extension \(\overline P_R\) leaves the entire pre-color marginal unchanged. It uses the original raw-component colors, equal-color augmentation and physical signs. No independent replacement FK law is used.

Fix one \(D\), and retain exactly the original corridor \(\mathcal U_D\) of CMU/IRM. The following are the previously proved homogeneous contracts, used here with constants and a radius threshold depending only on this fixed corridor:
\[
 V_R\ge v_D A_RR^6,
 \quad
 G(z)\le H_D A_R
 \begin{cases}
 R^{3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 1,&|z|_\infty>R,
 \end{cases}
 \quad
 G(z)\ge c_D A_Re^{-b_D|z|_1/R}.
 \tag{EL6}
\]
They hold for every sufficiently large real \(R\in\mathcal U_D\). Enlarge constants so that \(H_D\ge1\), \(0<c_D\le1\), \(b_D\ge0\). CMU1, CMU6 and CMU14–16 establish exactly these statements in the original homogeneous state. The axial/MMS premise used in CMU16 remains its credited prerequisite, not a newly verified deleted-graph assertion. For the bounded-radius remainder only, use \(0<G\le1\), \(V_R\ge1\), and \(G(z)\ge(\tanh\beta_c)^{|z|_1}\).

The repeated-label four-spin pairing inequality gives
\[
 \xi_R\le1+U_1+U_2,
 \quad U_1=\frac{G(a-x)G(b-y)}{G(a-b)G(x-y)},\quad
 U_2=\frac{G(a-y)G(b-x)}{G(a-b)G(x-y)}.
 \tag{EL7}
\]
This is the same inequality and original two-pair normalization as CMU17. Nothing is conditioned on favorable marks.

For the field application, the already established complete colored-field law \(\mathcal B_R\) and its mass \(\rho_R\ge0\) obey
\[
 (\overline P_R)_{q,\Omega}=\rho_R\mathcal B_R,
 \qquad E_{\mathcal B_R}\rho_R^k\le k!\ (k\ge1),\qquad
 E_{\mathcal B_R}\rho_R=1.
 \tag{EL8}
\]
This is only the unselected field marginal. It is not a density for the whole current space, and it cannot be inserted after retaining an arbitrary \(j_R\). We first use it unselected and subsequently estimate the joint original law without independence assumptions.

## 2. Uniform moment constant and the finite-radius second moment

**Proposition 1.** There is one finite \(C_D\) such that, for all real \(R\in\mathcal U_D\),
\[
 E_{P_R}\xi_R^q\le C_D\min\{(2-q)^{-2},\log^2(eR)\}
 \quad(3/2\le q<2),\qquad
 E_{P_R}\xi_R^2\le C_D\log^2(eR).
 \tag{EL9}
\]
The constant is independent of \(q\) in this interval. In particular this is not a uniform-in-radius \(L^2\) estimate.

**Proof.** From the exact mark marginal,
\[
 E U_1^q=V_R^{-2}\sum_{a,b,x,y}
 w_aw_bw_xw_yG(a-x)^qG(b-y)^q
 [G(a-b)G(x-y)]^{1-q}.
 \tag{EL10}
\]
For \(q\in[3/2,2]\), the lower bound in EL6 bounds its denominator factor by
\(c_D^{-2} A_R^{-2(q-1)}
 e^{b_D(|a-b|_1+|x-y|_1)/R}\). This uses \(q-1\le1\); hence its constant and exponential coefficient are uniform in \(q\). The elementary inequality
\(-u^2/2+bu\le-u^2/4+b^2\), with the fixed Euclidean/one-norm comparison, absorbs this exponential into half of all four original Gaussians, with one fixed constant. Thus
\[
 EU_1^q\le C_D A_R^{-2(q-1)}V_R^{-2}J_{q,R}^2,
 \quad J_{q,R}=\sum_{a,x}e^{-(|a|_2^2+|x|_2^2)/(4R^2)}G(a-x)^q.
 \tag{EL11}
\]
Square completion gives
\[
 \sum_xe^{-(|x+z|_2^2+|x|_2^2)/(4R^2)}
 \le C R^3e^{-|z|_2^2/(8R^2)}.
 \tag{EL12}
\]
The bound on the shifted Gaussian center sum is uniform in its shift and \(R\ge1\): in one coordinate, separate the nearest lattice point and compare the remaining monotone Gaussian tails with their integrals; multiply the three bounds \(C(1+R)\).

Put \(\varepsilon=2-q\) and \(\beta=3\varepsilon/2\in[0,3/4]\). The inner displacement contribution to \(J_{q,R}/(A_R^qR^6)\) is at most a uniform constant times
\[
 R^{-\beta}\sum_{k=0}^{\lfloor R\rfloor}(1+k)^{-1+\beta}
 \le C\min\{\log(eR),\varepsilon^{-1}\}\quad(\varepsilon>0).
 \tag{EL13}
\]
For the logarithmic bound, bound \((1+k)^\beta\) by \((1+R)^\beta\) and sum the harmonic series. For the other bound integrate \(u^{-1+\beta}\) on \([1,R+1]\), retaining its zero-shell constant. The factors \((1+R)^\beta/R^\beta\) are uniformly bounded. At \(\beta=0\) the harmonic bound alone gives \(C\log(eR)\). The factors \(H_D^q\) are uniformly bounded by \(\max(1,H_D^2)\). The outer displacement branch contributes a uniform constant by the Gaussian sum. Thus EL11 and \(V_R\ge v_D A_RR^6\) cancel all powers of \(A_R,R\) and give EL9 for \(U_1\). Relabeling gives \(U_2\), and \((1+u+v)^q\le3^{q-1}(1+u^q+v^q)\) is uniform for \(q\le2\).

For bounded \(R\), the exact \(q=2\) sum EL10, \(G\le1\), \(V_R\ge1\) and the positive path lower bound are dominated by one fixed four-mark Gaussian sum times a fixed linear exponential in the four endpoint norms. This sum is finite. Since \(\xi\ge1\), it also bounds every \(q\le2\). The right-side minimum in EL9 is at least one, so a larger \(C_D\) handles the entire bounded remainder. All sums are nonnegative; no moving cutoff or volume limit has been interchanged. ∎

Optimizing Markov's inequality in EL9 already gives \(P(\xi>L)\le C_D\log^2(eL)/L^2\). The next argument saves one logarithm and is the stronger endpoint used below.

## 3. A weak first-moment tail under the actual crossed source pair

For a sufficiently large corridor radius write \(h_R(z)=G(z)/A_R\). Under one original source-pair probability \(\pi_R(u,v)\), define the auxiliary mark function
\[
 H_R(u,v)=\max\{1,h_R(u-v)e^{b_D(|u|_1+|v|_1)/R}\}.
 \tag{EL14}
\]
It is an analytic comparison variable, not an additional observation or a changed source.

**Lemma 2.** Uniformly on the large-radius corridor,
\[
 \pi_R(H_R>s)\le C_D/s\qquad(s\ge1).
 \tag{EL15}
\]

**Proof.** First, for every \(t>0\), the two-point envelope gives the deterministic sum estimate
\[
 \sum_{u,v}e^{-(|u|_2^2+|v|_2^2)/(4R^2)}
 h_R(u-v)1_{\{h_R(u-v)>t\}}
 \le C_D R^6\min\{1,t^{-1}\}.
 \tag{EL16}
\]
Indeed EL12 reduces it to a displacement sum times \(CR^3\). The full displacement sum is \(O_D(R^3)\): the inner radial sum is
\(H_DR^{3/2}\sum_{k\le R}(1+k)^{1/2}=O_D(R^3)\), including \(k=0\), and the outer part is Gaussian. If \(t>H_D\), the outer branch is empty. On the inner part \(h_R>t\) implies
\(1+|z|_\infty<R(H_D/t)^{2/3}=:r_t\). If \(r_t\le1\), the strict event is empty; otherwise its total weighted mass is at most
\(C H_DR^{3/2}r_t^{3/2}=C H_D^2R^3/t\). For \(0<t\le H_D\), the full-sum bound supplies EL16 after enlarging the fixed constant. No source atom or coincident mark is removed.

Partition the endpoints by \(n\le(|u|_1+|v|_1)/R<n+1\), \(n=0,1,\ldots\). With \(Q=|u|_2^2+|v|_2^2\), Cauchy–Schwarz gives \(Q\ge n^2R^2/6\); therefore the original Gaussian product satisfies
\[
 w_R(u)w_R(v)=e^{-Q/(2R^2)}
 \le e^{-n^2/24}e^{-Q/(4R^2)}.
 \tag{EL17}
\]
For \(s\ge1\), the strict event \(H_R>s\) requires
\(h_R(u-v)>s e^{-b_D(n+1)}\) in this annulus. Use
\(\pi_R(u,v)=A_Rw_R(u)w_R(v)h_R(u-v)/V_R\),
the lower bound on \(V_R\), and EL16 to obtain
\[
 \pi_R(H_R>s)
 \le C_D\sum_{n\ge0}e^{-n^2/24}
       \min\{1,e^{b_D(n+1)}/s\}
 \le\frac{C_D}{s}\sum_{n\ge0}e^{-n^2/24+b_D(n+1)}.
 \tag{EL18}
\]
The last Gaussian series is finite and depends only on the fixed corridor. This proves EL15, including the harmless \(s=1\) endpoint. ∎

## 4. Exact crossing identity and the logarithmic weak second-moment tail

Define the temporary crossed **mark marginal**
\(d\nu_R=\pi_R(a,x)\pi_R(b,y)\). It is a probability measure, and the exact positive identity is
\[
 d\nu_R=U_1\,d\mu_R.
 \tag{EL19}
\]
This does not identify or replace any conditional current or physical-field law. It is used only for an event depending on the four marks; the original normalized current law has already integrated to one.

The lower bound in EL6 and the triangle inequality imply
\[
 U_1\le c_D^{-2}
 h_R(a-x)h_R(b-y)
 e^{b_D(|a|_1+|b|_1+|x|_1+|y|_1)/R}
 \le c_D^{-2}H_R(a,x)H_R(b,y).
 \tag{EL20}
\]
Under \(\nu_R\), the last two factors are independent copies of a variable \(H\ge1\) satisfying EL15. If \(H_1,H_2\) are such independent copies and \(s\ge1\), then
\[
 P(H_1H_2>s)
 \le P(H_1>s)+\frac{C_D}{s}E[H_1 1_{\{H_1\le s\}}]
 \le C_D\frac{\log(es)}s.
 \tag{EL21}
\]
The truncated first moment is at most \(1+C_D\log s\), by integrating the tail on \([0,s]\). This proves EL21 without an unproved independence claim about the original selected experiment; independence belongs only to the explicit product mark marginal \(\nu_R\).

Using EL19 on the mark event \(\{U_1>L\}\) gives
\[
 P_R(U_1>L)=\int_{\{U_1>L\}}U_1^{-1}\,d\nu_R
 \le L^{-1}\nu_R(U_1>L)
 \le C_D\frac{\log(eL)}{L^2}.
 \tag{EL22}
\]
EL20–21 give the last inequality for \(L\ge c_D^{-2}\); a larger constant covers \(1\le L<c_D^{-2}\). The other crossing is identical. For \(L\ge3\), EL7 makes \(\{\xi>L\}\) a subset of the union of the events \(\{U_i>L/3\}\); bounded \(L\) is absorbed into the constant. This proves EL1 for large corridor radii. The bounded-radius \(L^2\) bound from Proposition 1 supplies it for the remaining radii.

As immediate same-law consequences, for every \(L\ge1\),
\[
 E[\xi_R1_{\{\xi_R>L\}}]\le C_D\frac{\log(eL)}L,
 \qquad
 E[\xi_R^2 1_{\{\xi_R\le L\}}]\le C_D\log^2(eL).
 \tag{EL23}
\]
For the first use \(L P(\xi>L)+\int_L^\infty P(\xi>u)du\); for the second bound by \(E\min(\xi^2,L^2)\) and integrate \(2uP(\xi>u)\). The elementary integrals are respectively of \(\log(eu)/u^2\) and \(\log(eu)/u\). In particular every allowed density obeys
\(E[j_R-j_R1_{\{\xi_R\le L\}}]\le C_D\log(eL)/L\).
Neither EL1 nor EL9 is claimed sharp for the actual critical model. A uniform \(L^2\) bound or the stronger tail \(C_D/L^2\) is not established.

## 5. Event cost for the unchanged joint law

Put \(\phi(p)=\sqrt{p\log(e/p)}\) for \(0<p\le1\), and \(\phi(0)=0\). From EL1, every event \(A\) in the extended experiment, of probability \(p\), satisfies
\[
 E_{\overline P_R}[\xi_R1_A]\le C_D\phi(p).
 \tag{EL24}
\]
For \(p>0\), set \(L=p^{-1/2}\sqrt{\log(e/p)}\ge1\) and bound the expectation by
\(pL+\int_L^\infty P(\xi_R>u)du\). Since
\(\log(eL)\le C\log(e/p)\), EL1 yields EL24. At \(p=0\) the expectation vanishes. This argument uses only the unchanged \(\xi_R\) marginal; events may involve currents, physical fields or any original appended observation. The crossing change of measure is not applied to those events.

The function \(\phi\) is increasing and concave on \([0,1]\): \(p\log(e/p)\) is nonnegative, increasing and concave there, and square root is increasing and concave. Consequently, for any \(0\le Z\le T<\infty\), with \(E Z\le\eta\le T\), layer cake and Jensen give
\[
 E[\xi_R Z]\le C_D\int_0^T\phi(P(Z>u))du
 \le C_DT\phi(\eta/T)
 =C_D\sqrt{\eta T}\sqrt{\log(eT/\eta)}.
 \tag{EL25}
\]
Its zero-mean branch is zero. This is a joint-law inequality; neither \(Z\) nor its level events are assumed independent of \(\xi_R\).

## 6. Source-biased exponential field and rare-event cost

First apply EL8 **before selection**. Positive termwise summation gives
\(E_{\mathcal B_R}e^{\rho_R/2}\le2\), and
\(u e^{u/4}\le(4/e)e^{u/2}\) gives
\[
 E_{\overline P_R}e^{\rho_R/4}
 =E_{\mathcal B_R}[\rho_Re^{\rho_R/4}]
 \le K_*:=8/e,
 \qquad E_{\overline P_R}\rho_R\le2.
 \tag{EL26}
\]
This explicitly keeps the extra source bias. The original pre-color \(j_R\) remains inside every subsequent joint expectation.

For any extended event \(A\) of probability \(p>0\), apply EL24 to \(A\cap\{\rho_R>u\}\). Its probability is at most \(\min(p,K_*e^{-u/4})\). Split the nonnegative layer-cake integral at \(u_0=4\log(K_*/p)\). The part below \(u_0\) is at most \(C_Du_0\phi(p)\). For the rest put \(v=u-u_0\), giving the bound
\[
 C_D\sqrt p\int_0^\infty e^{-v/8}
          \sqrt{\log(e/p)+v/4}\,dv
 \le C_D\sqrt p\sqrt{\log(e/p)}.
 \tag{EL27}
\]
The last inequality follows from \(\sqrt{a+b}\le\sqrt a+\sqrt b\), with \(a\ge1\), and finite elementary exponential integrals. Since \(u_0\le C\log(e/p)\),
\[
 E_{\overline P_R}[j_R\rho_R1_A]
 \le E_{\overline P_R}[\xi_R\rho_R1_A]
 \le C_D\sqrt p[\log(e/p)]^{3/2},\qquad 0\le j_R\le\xi_R.
 \tag{EL28}
\]
At \(p=0\) both sides are zero. This proves the first part of EL2. It also proves integrability at \(p=1\); no hidden mixed-moment hypothesis is needed for these particular variables.

For example, if a pre-color gate \(G_R\) has \(p_R=P_R(G_R^c)\) and a pre-color conditional upper budget \(E[Y_R\mid\mathscr D]\le b_R\le\varepsilon_R\) on \(G_R\), with \(0\le Y_R\le\rho_R\), then
\[
 E_{\overline P_R}[j_RY_R]
 \le\varepsilon_R E_{P_R}[j_R1_{G_R}]
      +C_D\sqrt{p_R}[\log(e/p_R)]^{3/2}
 \le3\varepsilon_R+C_D\sqrt{p_R}[\log(e/p_R)]^{3/2}.
 \tag{EL29}
\]
Condition on the full pre-color data only for the good part. For the bad part use EL28 on the actual extension. No new good gate is asserted.

## 7. Transfer from the actual unselected mean

Let \(0\le Y_R\le\rho_R\), with \(\eta_R=EY_R\in[0,2]\). This includes both OFT's actual augmented excess
\(Y_R=(A_\Omega^2-W_K^2)/V_R\) and the augmented root square \(Y_R^0=A_\Omega^2/V_R\); it does not identify these two variables. At \(\eta_R=0\), \(Y_R=0\) almost surely and every selected expectation is zero.

For \(0<\eta_R\le2\), put \(u=\log(64/\eta_R)\) and \(T=8u\). Then \(T\ge\eta_R\). For \(Z=Y_R1_{\{\rho_R\le T\}}\), EL25 gives
\[
 E[\xi_R Z]\le C_D\sqrt{\eta_RT}\sqrt{\log(eT/\eta_R)}
 \le C_D\sqrt{\eta_R}\,u.
 \tag{EL30}
\]
Indeed \(u\ge\log32>1\), and \(\log(eT/\eta_R)\le C u\).

The complementary event has probability at most
\(p_T=K_*(\eta_R/64)^2\le e^{-2}\). The function
\(\sqrt p[\log(e/p)]^{3/2}\) is increasing on \([0,e^{-2}]\), as seen by differentiating its square. EL28 therefore yields
\[
 E[\xi_RY_R1_{\{\rho_R>T\}}]
 \le C_D\sqrt{p_T}[\log(e/p_T)]^{3/2}
 \le C_D\eta_Ru^{3/2}
 \le C_D\sqrt{\eta_R}\,u.
 \tag{EL31}
\]
The final inequality uses the boundedness of \(\eta_R\log(64/\eta_R)\) on \((0,2]\), whose maximum is \(2\log32\). Combining EL30–31 proves
\[
 E_{\overline P_R}[j_RY_R]
 \le C_D\sqrt{\eta_R}\log(64/\eta_R)
 \quad\text{uniformly over every original }0\le j_R\le\xi_R.
 \tag{EL32}
\]
In particular the weaker proposed costs \(C_D\sqrt p\log^2(e/p)\) and
\(C_D\sqrt\eta[\log(64/\eta)]^{3/2}\) follow immediately. The stronger exponents in EL28 and EL32 come from the direct crossed-mark tail, not from assuming an order-two likelihood bound uniform in scale.

## 8. Actual selected mass and remaining obligation

The selected finite measure has mass \(m_R=E_{P_R}j_R\le3\). If it is normalized, every selected bound above is divided by its actual \(m_R\). A specified same-family lower bound \(m_R\ge m_0>0\) permits a uniform normalized conclusion. There is no claim of such a bound for arbitrary selectors. For \(j_R=\xi_R\), \(\xi_R\ge1\) also gives
\[
 \eta_R\le E_{\overline P_R}[\xi_RY_R]
 \le C_D\sqrt{\eta_R}\log(64/\eta_R),
 \tag{EL33}
\]
so their zero limits are equivalent on every given family in the fixed corridor. For a general selector only the upper implication is asserted.

The new work quantifies the original-likelihood endpoint and sharpens the OFT transfer cost. It does not prove \(\eta_R\to0\), construct a useful raw-geometry gate, supply a positive physical-response floor, transfer an unselected resampling lower bound through an arbitrary completed selector, or establish the original non-Gaussian conformal scaling limit. All real radii are retained within the unchanged corridor; source and current constructions are the already established ones at each fixed real radius, before this radius varies.

Direct source, reading, contribution and failed-shortcut boundaries are recorded in [source-and-formation.md](source-and-formation.md). No mathematical program, numerical test, simulation or received helper was used in this derivation.
