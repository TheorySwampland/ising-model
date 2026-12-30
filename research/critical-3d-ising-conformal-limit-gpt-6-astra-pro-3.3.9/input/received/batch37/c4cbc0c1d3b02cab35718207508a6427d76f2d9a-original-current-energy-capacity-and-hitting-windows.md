# Original-current energy, capacity, and hitting windows

**Unit Ising 3.3.2. Date: 2026-10-12 UTC. Formation authors: /root and /root/microscopic_response_independent_review. Writer: the latter. Status: complete independent nonauthor review PASS; actual coauthor acceptance and reviewer verification complete ([full reception reader](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-current-energy-capacity-and-hitting-windows.md)). The original three-dimensional critical non-Gaussian conformal-limit problem remains OPEN.**

The original endpoint measure has positive mass on complete current components of large covariance capacity. We prove both an unweighted window and a full-Gaussian window, including convergence of the actual finite-volume energy moments. Nonnegative equilibrium charges also give a hitting estimate for another explicitly specified original current mixture. A weighted capacity has a true, but weak, deletion-loss lower bound through the ordered touch term. None of these statements supplies the capacity enhancement, scale normalization, or inverse-loss tail needed to close the original problem.

The occupation identities are credited to the primary current argument of Aizenman--Duminil-Copin and the own-unit OT derivation. They are reconstructed here with their source partitions and vacuum subtraction. OT began this formation as a frozen candidate; during formation the writer actually read its subsequently completed final review, actual author acceptance, and reviewer acceptance verification. This is source reception, not an additional OT review vote. The exact reception history and the separate roles are in the companion formation record.

## 1. The unchanged original law

Work on the nearest-neighbor ferromagnetic Ising model on \(\mathbb Z^3\), with one interaction \(\beta\) per unordered edge and free zero-field infinite-volume correlations. Fix an admissible real \(R\ge1\) and \(s>0\):
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 C_R=E_{\beta_c}^{\rm f}\Big(\sum_xw_x\sigma_x\Big)^2,
 \quad\lambda=C_R/W,\quad
 \beta=\beta_c-\frac{s}{6\lambda}\in(0,\beta_c).
 \tag{OC1}
\]
The entire Gaussian remains present. In particular, \(C_R\) is critical, whereas every current and every kernel in the proof below is at this fixed strictly subcritical \(\beta\). Write \(G(u,v)=g(v-u)\), \(g(0)=1\), and \(\chi=\sum_zg(z)<\infty\). Positivity, translation invariance, and the fixed-subcritical free-current construction have the retained EFNR scope. Each fixed correlation is strictly positive by a finite positive path.

For each \(y\), use two independent factorial currents of respective sources \(\varnothing\) and \(0\triangle y=\{0\}\triangle\{y\}\), each divided by its own actual source partition. Let \(\mathcal C\) be the complete positive union component of the physical vertex \(0\). Positive even edge counts are included. At \(y=0\), both sources are empty and the physical root remains. Define
\[
 \nu=\lambda^{-1}\sum_y g(y)P^{\varnothing,0\triangle y},
 \qquad D_\chi=\chi/\lambda,\qquad
 Q=\nu/D_\chi=\chi^{-1}\sum_y g(y)P^{\varnothing,0\triangle y}.
 \tag{OC2}
\]
Thus \(Q\) is the probability normalization of exactly the original finite measure. There is no endpoint factor \(w_y\), component-cost tilt, replacement by an odd-edge skeleton, or identification with an FK cluster. Every \(Q\)-event lower bound \(p\) below means an original \(\nu\)-mass lower bound \(pD_\chi\).

EFNR's fixed-source construction makes \(\mathcal C\) finite almost surely. For the true induced hole \(\mathbb Z^3\setminus\mathcal C\), retain the original full deletion loss and inverse row
\[
 \Delta_{\mathcal C}(w)=V_\beta(w)-V_{\beta,\mathbb Z^3\setminus\mathcal C}(w1_{\mathcal C^c}),
 \qquad
 \mathcal J=D_\chi\sqrt{C_R}\,E_Q[\Delta_{\mathcal C}(w)^{-1/2}].
 \tag{OC3}
\]
Here \(1\le\Delta_{\mathcal C}(w)\le V_\beta(w)\le C_R\), so this is finite at every fixed admissible parameter pair. We obtain no new upper bound for \(\mathcal J\) at the required scale and no divergence conclusion for it.

## 2. Finite source partitions and all repeated labels

We first recall the exact finite argument, rather than assuming that four marked labels are distinct. On a finite connected positive-coupling graph \(H\), let \(Z_H^A\) be the factorial-current partition with even source set \(A\), and \(G_H(A)=Z_H^A/Z_H^\varnothing\). A repeated pair has empty source and correlation one.

Fix a physical root \(a\), endpoints \(b,c\), and a visited vertex \(v\). Set \(A=a\triangle b\), \(B=a\triangle c\). On the event \(a\nleftrightarrow v\), let \(S\) be the complete component of \(v\). The source parity of each current forces \(S\) to avoid its nonempty source set. The full cut has count zero in both currents. If \(\mu_{00}(S)\) is the two-vacuum probability of this complete component, its exact internal/external weight decomposition gives
\[
 P_H^{A,B}(a\nleftrightarrow v)
 =\sum_{S:\,a\notin S}\mu_{00}(S)r_A(S)r_B(S),
 \qquad r_A(S)=\frac{G_{H\setminus S}(A)}{G_H(A)}.
 \tag{OC4}
\]
The numerator is zero if the nonempty source set meets \(S\); an empty source ratio is one. This formula keeps the two original source normalizers. The other three source choices \((A,\varnothing),(\varnothing,B),(\varnothing,\varnothing)\) replace the two factors by \((r_A,1),(1,r_B),(1,1)\). GKS gives \(0\le r_A,r_B\le1\). Summing \((1-r_A)(1-r_B)\ge0\) and taking complements proves
\[
 P_H^{a\triangle b,a\triangle c}(a\leftrightarrow v)
 \le P_H^{a\triangle b,\varnothing}(a\leftrightarrow v)
 +P_H^{\varnothing,a\triangle c}(a\leftrightarrow v)
 -P_H^{\varnothing,\varnothing}(a\leftrightarrow v).
 \tag{OC5}
\]
This is the common-root content of AD v4 Lemma A.1 and Proposition A.3, and OT3. It does not use current FKG. If \(v=a\), all three right probabilities are one. Empty source pairs and equal nonempty source pairs are allowed by the same decomposition.

Finite switching of the two factorial currents gives the undivided identities
\[
 \begin{split}
 G_H(0,y)P_H^{\varnothing,0\triangle y}(u\in\mathcal C)
 &=G_H(0,u)G_H(u,y),\\
 G_H(0,y)P_H^{\varnothing,0\triangle y}(u,v\in\mathcal C)
 &=G_H(0,u)G_H(u,y)
   P_H^{0\triangle u,u\triangle y}(u\leftrightarrow v),\\
 P_H^{\varnothing,\varnothing}(u\leftrightarrow v)&=G_H(u,v)^2.
 \end{split}
 \tag{OC6}
\]
The second identity preserves the union and changes its two source sets; its common physical root is \(u\). Apply OC5 there and use the first and third identities. This proves
\[
 \begin{split}
 G_H(0,y)P_H^{\varnothing,0\triangle y}(u,v\in\mathcal C)
 \le{}&G_H(0,v)G_H(v,u)G_H(u,y)
       +G_H(0,u)G_H(u,v)G_H(v,y)\\
      &-G_H(0,u)G_H(u,y)G_H(u,v)^2.
 \end{split}
 \tag{OC7}
\]
The last term is the actual two-vacuum contribution, not a new independently added vacuum probability.

For completeness, \(u=v\) reduces OC7 exactly to the first identity in OC6. For \(u=0\), its first and last terms cancel; for \(u=y\), its second and last terms cancel. For \(v=0\) or \(v=y\), the extra nonnegative term is respectively \(G_H(0,u)^2\) or \(G_H(u,y)^2\), times \(G_H(0,y)-G_H(0,u)G_H(u,y)\ge0\); this last inequality is GKS with the repeated spin reduced by \(\sigma_u^2=1\). At \(y=0\) the switched sources are both \(0\triangle u\), a case already allowed in OC5. Simultaneous coincidences obey the same source identities. No diagonal is removed.

The displayed divisions are only used on a positive connected graph. If a finite graph has a zero-correlation source channel, its undivided prefactor term is zero without defining a source law with a zero partition. Equivalently one may take a positive-coupling approximation for the undivided polynomial inequalities. Actual positive-temperature lattice channels are nonzero.

## 3. Original occupation and energy moments, including their actual limits

After fixed-source passage and summation over the original endpoint \(y\), translation invariance gives
\[
 \begin{split}
 Q(u\in\mathcal C)&=g(u),\\
 Q(u,v\in\mathcal C)&\le
 [g(u)+g(v)]G(u,v)-g(u)G(u,v)^2.
 \end{split}
 \tag{OC8}
\]
The second displayed bound need not be symmetric in its written form; it is valid for every ordered pair. Its symmetric positive sums below are obtained by exchanging the dummy labels, not by deleting the negative term.

For bounded \(h\ge0\), put \(Z_h(S)=\sum_{u\in S}h_u\), \(H_h(S)=\sum_{u,v\in S}h_uh_vG(u,v)\), and \((G^p*h)(u)=\sum_vG(u,v)^p h_v\). The superscript here denotes the pointwise kernel power. OC8 and nonnegative summation give
\[
 \begin{split}
 E_QZ_h&=\sum_ug(u)h_u,\\
 E_QZ_h^2&\le
 2\sum_ug(u)h_u(G*h)(u)-\sum_ug(u)h_u(G^2*h)(u),\\
 E_QH_h&\le
 2\sum_ug(u)h_u(G^2*h)(u)-\sum_ug(u)h_u(G^3*h)(u).
 \end{split}
 \tag{OC9}
\]
Each sum is finite: the first moment is at most \(\|h\|_\infty\chi\), and \(G^p\le G\) for \(p\ge1\) bounds each unscaled quadratic sum by \(\|h\|_\infty^2\chi^2\). Thus the negative terms are subtracted from finite quantities. We have not inferred moment convergence merely from component convergence.

In particular, with \(N=|\mathcal C|\), \(\mathscr E(S)=H_1(S)\), and
\[
 B=\sum_zg(z)^2,\qquad D_3=\sum_zg(z)^3,
 \qquad 1\le D_3\le B\le\chi,
 \tag{OC10}
\]
the actual moments obey
\[
 E_QN=\chi,\qquad
 E_QN^2\le2\chi^2-\chi B,\qquad
 E_Q\mathscr E(\mathcal C)\le2\chi B-\chi D_3\le2\chi B.
 \tag{OC11}
\]
For example, the first positive energy sum is
\(\sum_{u,v}g(v)G(u,v)^2=\chi B\); the negative sum is \(\sum_{u,v}g(u)G(u,v)^3=\chi D_3\). This includes every diagonal contribution.

Here is the actual finite-moment passage. Let \(\Lambda\) exhaust free boxes containing zero, keep the fixed infinite-volume \(\lambda\) of OC1, and define
\[
 \nu_\Lambda=\lambda^{-1}\sum_{y\in\Lambda}G_\Lambda(0,y)
       P_\Lambda^{\varnothing,0\triangle y},\qquad
 Q_\Lambda=\nu_\Lambda/[\chi_\Lambda(0)/\lambda].
 \tag{OC12}
\]
For each fixed \(\beta,y\), EFNR's complete-component total variation convergence gives convergence of every fixed visit probability. For clarity, its tightness uses a finite positive path lower bound \(G_\Lambda(0,y)\ge c_y>0\), the one-visit bound \(E|\mathcal C|\le\chi/c_y\), and the fact that a nearest-neighbor component reaching radius \(M\) has at least \(M\) vertices. Complete finite component events depend on finitely many internal and cut counts. None of these constants is claimed uniform as \(y\) moves or \(\beta\uparrow\beta_c\).

Extend finite summands by zero outside \(\Lambda\). For the first occupation moment use the majorant \(\lambda^{-1}\|h\|_\infty g(u)G(u,y)\), whose \((y,u)\) sum is \(\lambda^{-1}\|h\|_\infty\chi^2\). For the second occupation moment discard the nonnegative subtraction in OC7. The resulting positive two-chain majorant has total \(2\lambda^{-1}\|h\|_\infty^2\chi^3\). For the actual energy with its finite-volume kernel \(G_\Lambda(u,v)\), use the still sharper majorant
\[
 \frac{\|h\|_\infty^2}{\lambda}
 \{g(v)G(v,u)^2G(u,y)+g(u)G(u,v)^2G(v,y)\}.
 \tag{OC13}
\]
Its \((y,u,v)\) sum is \(2\lambda^{-1}\|h\|_\infty^2\chi^2B<\infty\). GKS bounds each finite kernel by the same infinite kernel, and each fixed kernel converges. Countable dominated convergence therefore passes the actual three moments under \(\nu_\Lambda\), including the changing-kernel energy, to their \(\nu\) values. Since \(\chi_\Lambda(0)/\lambda\to D_\chi>0\), the actual \(Q_\Lambda\) moments converge too. This proves the passage for \(h=1,w,w^2\), without an unproved uniform-integrability assertion. We never replace the distinct finite susceptibilities \(\chi_\Lambda(u)\) by \(\chi_\Lambda(0)\). All these limits precede any variation of \(R,s\).

## 4. Nonnegative capacity and the unweighted window

For a nonempty finite deterministic set \(S\), define
\[
 \operatorname{cap}_G(S)=
 \sup_{\substack{a\ge0,\,\operatorname{supp}a\subset S\\a\ne0}}
 \frac{(\sum_ua_u)^2}{\sum_{u,v}a_ua_vG(u,v)}.
 \tag{OC14}
\]
Set the capacity of the empty set to zero. For every permitted nonzero charge, the denominator is at least \(\sum_ua_u^2>0\), because the off-diagonal correlations are nonnegative and the diagonal is one. The zero charge is excluded. Normalize \(\sum a=1\); this is a compact simplex and its energy is at least \(1/|S|\). The minimum is attained and positive. In particular
\[
 1\le\operatorname{cap}_G(S)\le|S|,
 \qquad
 \operatorname{cap}_G(S)\ge |S|^2/\mathscr E(S).
 \tag{OC15}
\]
The last inequality is the test charge \(a=1_S\), not a claim about an inverse matrix having positive entries.

We will also need the equilibrium charge. Let \(\mu\) minimize energy with \(\sum\mu=1\), and put \(E=\mu G\mu>0\). Varying toward a point mass at \(u\in S\) gives \((G\mu)(u)\ge E\). Its \(\mu\)-weighted average is exactly \(E\), so equality holds wherever \(\mu_u>0\). Thus \(e=\mu/E\) satisfies
\[
 Ge\ge1\text{ on }S,\qquad Ge=1\text{ on }\operatorname{supp}e,
 \qquad\sum_ue_u=eGe=\operatorname{cap}_G(S).
 \tag{OC16}
\]
Existence and these one-sided variation conditions do not require strict convexity or uniqueness. They concern a finite set with the actual infinite-lattice covariance kernel.

For a nonnegative square-integrable random variable \(Z\) with positive mean and \(0<\theta<1\), splitting at the closed event \(Z\ge\theta EZ\) and applying Cauchy--Schwarz gives probability at least \((1-\theta)^2(EZ)^2/EZ^2\). By OC11, \(Q(N\ge\chi/2)\ge1/8\). Markov's inequality gives \(Q(\mathscr E>32\chi B)\le1/16\). Hence
\[
 \mathcal A=\{N\ge\chi/2,\ \mathscr E(\mathcal C)\le32\chi B\},
 \qquad Q(\mathcal A)\ge1/16,
 \qquad\nu(\mathcal A)\ge D_\chi/16.
 \tag{OC17}
\]
On this same event,
\[
 \operatorname{cap}_G(\mathcal C)\ge\frac{\chi}{128B}.
 \tag{OC18}
\]
The integer event \(N\ge\chi/2\) means \(N\ge\lceil\chi/2\rceil\), with an equality atom included when the threshold is integral. The strict energy bad event is exactly the complement of the closed energy condition. No independence is assumed between the two conditions.

## 5. Uniform three-dimensional infrared estimates, with every real radius

We use the standard nearest-neighbor reflection-positive infrared bound and the MMS comparison stated in AD v4 (5.9) and Proposition 5.1. In the strictly subcritical free state these give, for \(p\in[-\pi,\pi]^3\setminus\{0\}\),
\[
 0\le\widehat g_\beta(p)\le\frac{K_0}{\beta|p|^2},
 \qquad
 \|x\|_\infty\ge3\|z\|_\infty\ \Longrightarrow\ g_\beta(z)\ge g_\beta(x).
 \tag{OC19}
\]
The interaction convention is absorbed in the fixed constant \(K_0\). The Fourier assertion is first supplied on reflection-positive finite periodic graphs and passed at fixed \(\beta<\beta_c\) to the unique infinite state; it is not a claim of reflection positivity of arbitrary holes. These classical inputs and their original ancestry are explicitly named imports. No new whole audit of the original infrared/MMS papers is claimed.

For clarity, the required position bound follows without iterating ratios or using the misprinted prefactor in AD (5.35). For a real \(L\ge1\), exact Gaussian periodization gives
\[
 \widehat w_L(p)=(2\pi)^{3/2}L^3
       \sum_{m\in\mathbb Z^3}e^{-L^2|p+2\pi m|^2/2},
 \qquad
 \sum_zg_\beta(z)w_L(z)\le K\beta^{-1}L^2.
 \tag{OC20}
\]
After factoring out \(K_0/\beta\) from OC19, the zero index, with \(q=Lp\), has bound \(KL^2\int_{\mathbb R^3}e^{-|q|^2/2}|q|^{-2}\,dq\); the integral is finite in dimension three. For \(m\ne0\) and \(p\) in the torus, \(|p+2\pi m|\ge\pi|m|\). Their total contribution after that same factor is bounded by \(KL^3\sum_{m\ne0}e^{-\pi^2L^2|m|^2/2}\int_{[-\pi,\pi]^3}|p|^{-2}\,dp\le K'L^2\). All periodization terms remain in this bound.

On the cube \(\|z\|_\infty\le m\), the Gaussian of width \(m\) is at least \(e^{-3/2}\), so its box susceptibility is at most \(K\beta^{-1}m^2\). For \(r=\|x\|_\infty\ge6\), take \(m=\lfloor r/3\rfloor\ge r/6\). MMS makes every correlation in that inner cube at least \(g_\beta(x)\); division by its \((2m+1)^3\) vertices gives \(g_\beta(x)\le K\beta^{-1}/r\). Fix \(\beta_* =\beta_c/2>0\). This bound is uniform for \(\beta\in[\beta_*,\beta_c)\); for \(0<\beta<\beta_*\), use GKS \(g_\beta\le g_{\beta_*}\). Enlarging the constant for the finitely many small radii yields one \(A\ge1\) with
\[
 g_\beta(z)\le\frac{A}{1+\|z\|_\infty}
 \quad(0<\beta<\beta_c,\ z\in\mathbb Z^3).
 \tag{OC21}
\]
No critical-continuity passage is used in this derivation. The separately read VE review's correction of the all-ratio Fourier conversion is consistent with OC20; the envelope theorem and its deeper primary inputs are not premises here.

The \(\ell^\infty\) shell of integer radius \(n\ge1\) has \(24n^2+2\le26n^2\) vertices. For any real \(L\ge1\), split \(B\) inside and outside that radius. On the outside use one power of OC21 and sum the other as \(\chi\). Thus
\[
 B\le27A^2L+A\chi/L.
 \tag{OC22}
\]
Choosing the real \(L=\sqrt\chi\ge1\) gives
\[
 B\le K_A\sqrt\chi,\qquad K_A=27A^2+A,
 \qquad
 \operatorname{cap}_G(\mathcal C)\ge\frac{\sqrt\chi}{128K_A}
 \quad\text{on }\mathcal A.
 \tag{OC23}
\]
This is an actual original-measure capacity window at every admissible parameter pair. If a family has \(\chi\to\infty\), its displayed capacity threshold diverges; that conditional observation is not a new susceptibility theorem.

The weighted bubble sum also has an all-real estimate:
\[
 B_w=\sum_zg(z)^2w_z\le L_A R,
 \qquad L_A=A^2\{1+26\sqrt{\pi/2}\},\qquad R\ge1.
 \tag{OC24}
\]
To see this, each shell contributes at most \(26A^2e^{-n^2/(2R^2)}\), and its decreasing Gaussian sum is at most \(\int_0^\infty e^{-x^2/(2R^2)}dx=R\sqrt{\pi/2}\). The root contribution is at most \(A^2\le A^2R\). There is no integer-radius restriction or source truncation.

## 6. Full-Gaussian energy and two distinct capacities

Let \(F_u=(G*w)(u)\), \(F_0=\sum_zg(z)w_z\), and \(F_2=\sum_zg(z)w_z^2\). The covariance sequence \(g\) is positive definite. The pointwise square \(g^2\) is also positive definite: it is the covariance of the products of two independent zero-field replicas, whose means vanish. This auxiliary observation proves a kernel property and does not change the current law. Both sequences are in \(\ell^1\), so their continuous Fourier transforms are nonnegative. The Gaussian transform in OC20 is nonnegative. Fourier inversion of their products, together with positivity in position space, therefore gives
\[
 0<F_u\le F_0,\qquad
 0<(G^2*w)(u)\le B_w.
 \tag{OC25}
\]
For example, the difference between the value at zero and at \(u\) is the integral of the nonnegative Fourier product times \(1-\cos(p\cdot u)\). This is not an inference of Fourier positivity merely from nonnegative entries.

Pairing \(z\) and \(-z\) in the full Gaussian convolution also gives
\[
 F_u=w_u\sum_zg(z)w_z\cosh(u\cdot z/R^2)\ge w_uF_0,
 \qquad 1\le F_2\le F_0.
 \tag{OC26}
\]
All sums are absolutely convergent. The Fourier maximum argument applies as well to \(w^2\), a Gaussian of the strictly positive real width \(R/\sqrt2\), even when that width is less than one.

From OC9, retaining the actual energy subtraction before its nonnegative removal,
\[
 \begin{split}
 E_Q H_w(\mathcal C)
 &\le2\sum_ug(u)w_u(G^2*w)(u)
       -\sum_ug(u)w_u(G^3*w)(u)\le2F_0B_w,\\
 E_QZ_w&=F_0,\qquad E_QZ_w^2\le2F_0^2,\\
 E_QZ_{w^2}&=F_2,\qquad E_QZ_{w^2}^2\le2F_2^2.
 \end{split}
 \tag{OC27}
\]
The last notation means the square of \(Z_{w^2}=\sum_{\mathcal C}w_u^2\); it is not \(Z_w^2\). These are actual fixed-parameter moments with the OC13 finite-volume passage.

First use \(a=w1_{\mathcal C}\) as a test charge for the **unweighted** capacity OC14. On
\[
 \mathcal A_w=\{Z_w\ge F_0/2,\ H_w\le32F_0B_w\},
 \qquad Q(\mathcal A_w)\ge1/16,
 \tag{OC28}
\]
we obtain
\[
 \operatorname{cap}_G(\mathcal C)\ge\frac{F_0}{128B_w}
 \ge\frac{F_0}{128L_AR}.
 \tag{OC29}
\]
The numerator of this test ratio is \(Z_w^2\), because OC14 itself has the unweighted charge total.

We separately define the weighted functional
\[
 \operatorname{cap}_{G,w}(S)=
 \sup_{\substack{a\ge0,\,\operatorname{supp}a\subset S\\a\ne0}}
 \frac{(\sum_uw_ua_u)^2}{aGa},
 \qquad
 0<\operatorname{cap}_{G,w}(S)\le\sum_{u\in S}w_u^2
 \quad(S\ne\varnothing).
 \tag{OC30}
\]
The upper bound is Cauchy--Schwarz and \(aGa\ge\sum a_u^2\); a point mass shows positivity. Again set the empty-set value to zero. In this definition the same test charge \(a=w1_S\) has numerator \(Z_{w^2}(S)^2\). Accordingly
\[
 \begin{split}
 \mathcal A_{w^2}&=\{Z_{w^2}\ge F_2/2,\ H_w\le32F_0B_w\},
 \qquad Q(\mathcal A_{w^2})\ge1/16,\\
 \operatorname{cap}_{G,w}(\mathcal C)&\ge
 \frac{F_2^2}{128F_0B_w}\quad\text{on }\mathcal A_{w^2}.
 \end{split}
 \tag{OC31}
\]
All thresholds are closed, their strict bad energy event has probability at most \(1/16\), and neither joint event assumes independence. The two capacity definitions and their two test numerators are not interchangeable.

One can additionally impose small touch without losing fixed mass. With the ordered touch \(T_S\) defined in Section 8, \(E_QT_{\mathcal C}\le2F_0^2\). Hence
\[
 Q\{Z_w\ge F_0/2,\ H_w\le64F_0B_w,\ T_{\mathcal C}\le64F_0^2\}
 \ge1/16.
 \tag{OC32}
\]
Indeed each strict bad event costs at most \(1/32\), from a starting probability at least \(1/8\). This joint event has unweighted capacity at least \(F_0/(256B_w)\). Small touch still does not mean small full deletion loss.

## 7. Equilibrium potentials and actual current hitting

For any fixed \(x\in\mathbb Z^3\), define the translated original probability
\[
 Q^x=\chi^{-1}\sum_yG(x,y)P^{\varnothing,x\triangle y},
 \qquad\mathcal C_x=\text{its complete component of }x.
 \tag{OC33}
\]
It has no Gaussian endpoint weighting. Translation invariance gives the OC8 one- and two-visit formulas with \(g(u)\) replaced by \(G(x,u)\). These are infinite homogeneous lattice statements after the fixed-parameter passage. We do not assert them with this common \(\chi\) on an arbitrary finite inhomogeneous graph.

Take the nonnegative equilibrium charge \(e\) of a finite \(S\ne\varnothing\) from OC16. Define \(U_e(x)=\sum_ue_uG(x,u)>0\) and \(Y=\sum_ue_u1_{\{u\in\mathcal C_x\}}\). The full second-visit formula gives
\[
 E_{Q^x}Y=U_e(x),\qquad
 E_{Q^x}Y^2\le
 2\sum_ue_uG(x,u)(Ge)(u)
 -\sum_{u,v}e_ue_vG(x,u)G(u,v)^2
 \le2U_e(x).
 \tag{OC34}
\]
Only sites in \(\operatorname{supp}e\) enter the first sum, where \(Ge=1\). Cauchy--Schwarz on \(\{Y>0\}\) therefore proves the true hitting estimate
\[
 Q^x(\mathcal C_x\cap S\ne\varnothing)
 \ge Q^x(Y>0)\ge\tfrac12U_e(x),
 \qquad U_e(x)\le2.
 \tag{OC35}
\]
The last bound follows also from \((EY)^2\le EY^2\). We have proved a constant-two potential bound in the actual homogeneous model, not a Markov maximum principle \(U_e\le1\).

The latter principle cannot be presumed for a general Ising covariance. On the actual finite three-leaf star, let each leaf-center correlation be \(t=\tanh\beta\in(0,1)\) and let \(S\) consist of its three leaves. Leaf-pair correlations are \(t^2\). For a charge of total one its energy is \(t^2+(1-t^2)\sum_i\mu_i^2\), minimized at equal charges. Thus its equilibrium charge is \(e_i=(1+2t^2)^{-1}\), and
\[
 U_e(\text{center})=\frac{3t}{1+2t^2}>1\quad(1/2<t<1).
 \tag{OC36}
\]
This is an analytic finite ferromagnetic Ising example, embeddable as a nearest-neighbor star. It is not an example in the original infinite subcritical state, and the common-susceptibility moment law OC33 is not attributed to this finite graph. Its sole use is to exclude an unjustified generic covariance maximum principle.

The weighted capacity has an analogous equilibrium. Minimize \(aGa\) subject to \(a\ge0\), \(a\cdot w=1\), on a nonempty finite \(S\). Positivity of each \(w_u\) makes this set compact; its minimum \(E_w>0\) is attained. Variation toward \(1_{\{u\}}/w_u\), followed by averaging on the support, proves that \(e_w=a/E_w\) satisfies
\[
 Ge_w\ge w\text{ on }S,\quad Ge_w=w\text{ on }\operatorname{supp}e_w,
 \qquad e_w\cdot w=e_wGe_w=\operatorname{cap}_{G,w}(S).
 \tag{OC37}
\]
In the same \(Y\) calculation the second moment is at most \(2\sum_ue_{w,u}G(x,u)w_u\le2U_{e_w}(x)\), since \(w\le1\). Thus OC35's hitting lower bound remains valid with \(e_w\).

An explicitly auxiliary root average can now be evaluated. Draw \(x\) with probability \(w_x/W\), then draw \(\mathcal C_x\) under OC33; denote this probability by \(\Gamma_R\). For a deterministic \(S\), OC26 gives
\[
 \Gamma_R(\mathcal C_x\cap S\ne\varnothing)
 \ge\frac1{2W}\sum_ue_{w,u}F_u
 \ge\frac{F_0}{2W}\operatorname{cap}_{G,w}(S).
 \tag{OC38}
\]
The empty-set hitting bound is zero and needs no equilibrium charge. Finite vertex sets form a countable space, so any fixed choice of a minimizer for each nonempty set is measurable. This auxiliary root draw is stated explicitly and never replaces \(Q=Q^0\) or \(\nu\). If it is independent of the first original component, OC31 consequently yields
\[
 (Q\otimes\Gamma_R)
 \{\mathcal C\in\mathcal A_{w^2},\ \mathcal C\cap\mathcal C_x\ne\varnothing\}
 \ge\frac{F_2^2}{4096WB_w}.
 \tag{OC39}
\]
No positive scale-independent lower bound for the last ratio is asserted.

There is also a direct intersection moment bound without equilibrium optimization. Let \(\mathcal C_x,\mathcal C'_y\) be independent with probabilities \(Q^x,Q^y\), and set \(I=|\mathcal C_x\cap\mathcal C'_y|\), \(B_{xy}=(g*g)(x-y)\). Dropping the negative terms in their two-visit bounds and expanding the product gives
\[
 EI=B_{xy},\qquad
 EI^2\le2BB_{xy}+2(g*g^2*g)(x-y)\le4B^2.
 \tag{OC40}
\]
Here \(g^2\) again means pointwise square. The two terms with the same \(u\) or the same \(v\) each sum to \(BB_{xy}\). The two cross terms give the displayed convolution. Cauchy--Schwarz gives \(B_{xy}\le B\). Convolution by the nonnegative \(\ell^1\) kernel \(g^2\) has \(\ell^2\) operator norm at most \(\|g^2\|_1=B\), by the triangle inequality for the sum of weighted shifts; the two translated \(g\)'s have \(\ell^2\) norm \(\sqrt B\). This proves its cross bound by \(B^2\). The finite total majorant also justifies these countable second-moment sums.

Consequently, for \(0<\theta<1\),
\[
 (Q^x\otimes Q^y)(I\ge\theta B_{xy})
 \ge\frac{(1-\theta)^2B_{xy}^2}{4B^2},
 \qquad (Q^x\otimes Q^x)(I\ge B/2)\ge1/16.
 \tag{OC41}
\]
No divergence of \(B\), nor off-root lower bound for \(B_{xy}/B\), has been established here. Both the hitting constructions and this intersection construction use two original two-current mixtures, hence include vacuum currents. They do not lower-bound the bare-current intersection appearing in a Binder switching formula. AD Corollary A.2 compares intersections in the direction obtained by adding a vacuum; that direction cannot be reversed to remove the vacua from these lower bounds.

## 8. What does pass to the true deletion loss

For a deterministic finite \(S\), define its actual ordered touch and surviving-pair loss, with \(D=\mathbb Z^3\setminus S\), by
\[
 \begin{split}
 A_S&=\sum_{u\in S}w_uF_u,\qquad
 T_S=2A_S-H_w(S),\\
 d_S(w)&=\sum_{u,v\in D}w_uw_v\{G(u,v)-G_D(u,v)\},\qquad
 \Delta_S(w)=T_S+d_S(w).
 \end{split}
 \tag{OC42}
\]
These are the EFNR ordered sums, including all diagonal terms. Since \(0\le H_w(S)\le A_S\) and GKS gives \(d_S\ge0\), we have \(\Delta_S\ge T_S\ge A_S\). The Gaussian lower potential OC26 and the elementary capacity upper bound OC30 therefore give the genuine deterministic bridges
\[
 \boxed{\quad
 \Delta_S(w)\ge F_0 Z_{w^2}(S)
              \ge F_0\operatorname{cap}_{G,w}(S).
 \quad}
 \tag{OC43}
\]
This is a single-\(F_0\) touch-level capacity bridge. It is not \(F_0^2\operatorname{cap}_{G,w}\), and it does not insert a Gaussian location factor into the unweighted capacity OC14. In particular
\[
 E_Q\Delta_{\mathcal C}(w)\ge F_0F_2,\qquad
 Q\{\Delta_{\mathcal C}(w)\ge F_0F_2/2\}\ge1/8.
 \tag{OC44}
\]
The latter probability follows from the already paid second moment of \(Z_{w^2}\). On the same event \(\mathcal A_{w^2}\) of probability at least \(1/16\), the lower bound \(\Delta\ge F_0F_2/2\) holds together with OC31's weighted capacity lower bound. This direct touch lower bound is stronger there than inserting OC31 into the weaker final inequality of OC43. These deductions credit EFNR's exact touch and OT's original occupation identities; they are not a replacement law or a claim that capacity has supplied an extra amplification factor.

For the small-touch assertion OC32, the same exact decomposition gives
\(E_QT=2\sum_ug(u)w_uF_u-E_QH_w\le2F_0^2\), using OC25 and nonnegativity of \(H_w\). This establishes its promised first-moment input within the present proof.

There is a concrete exact Ising formula for the part not captured by touch. On a finite free graph containing \(S\) and its neighbors, let \(D\) be its induced complement and put
\[
 L_S(\sigma_D)=2^{-|S|}\sum_{\tau_S}
 \exp\!\left\{\beta\sum_{\substack{\{i,j\}\subset S\\i\sim j}}\tau_i\tau_j
       +\beta\sum_{\substack{i\in S,j\in D\\i\sim j}}\tau_i\sigma_j\right\}.
 \tag{OC45}
\]
Each unordered internal edge and each cut edge occurs once. Summing the actual spins in \(S\) shows that the original marginal on \(D\) has density \(L_S/E_D L_S\) relative to the free induced-hole law. Both are spin-flip invariant. With \(X_D=\sum_{u\in D}w_u\sigma_u\), this proves
\[
 d_S(w)=\frac{\operatorname{Cov}_D(X_D^2,L_S)}{E_D L_S},
 \qquad
 \Delta_S(w)=T_S+\frac{\operatorname{Cov}_D(X_D^2,L_S)}{E_D L_S}.
 \tag{OC46}
\]
This formula also holds on the infinite lattice with a fixed finite hole and the full \(\ell^1\) Gaussian. Indeed \(L_S\) depends on finitely many boundary spins and is bounded above and below by positive constants depending on the fixed \(S,\beta\). Once the exhausting box contains all its incident edges, it is the same function. Free-hole local convergence and the deterministic bound \(|X_D|\le W\), with its summable tail approximation, pass numerator and denominator. Thus OC46 is a limit of finite normalized identities, not an infinite-volume partition quotient. No bound uniform over growing holes is inferred from these fixed-hole constants.

The projection shortcut still has the wrong implication. For nonzero nonnegative charges supported in a nonempty finite \(S\), Cauchy--Schwarz for the genuine conditional expectation yields
\[
 \sup_a\frac{(\sum_ua_uF_u)^2}{aGa}
 \le\operatorname{Var}(E[X_w\mid\sigma_S]),
 \qquad
 \sup_a\frac{(\sum_ua_uF_u)^2}{aGa}
 \ge F_0^2\operatorname{cap}_{G,w}(S).
 \tag{OC47}
\]
Both statements are about prediction. An inequality \(\Delta_S\le\operatorname{Var}(E[X_w\mid\sigma_S])\), where available, cannot be reversed or combined with these two bounds to conclude a lower bound on \(\Delta_S\). More explicitly, total variance has the exact remainder
\(\Delta_S=\operatorname{Var}(E[X_w\mid\sigma_S])+E\operatorname{Var}(X_D\mid\sigma_S)-\operatorname{Var}_D(X_D)\); discarding that remainder with the wrong sign is not justified.

The already credited EFNR finite-Ising warning can be made explicit with a positive Gaussian restriction. On a two-vertex nearest-neighbor edge let \(S=\{0\}\), \(t=\tanh\beta>0\), and \(X=\sigma_0+b\sigma_1\), where \(b=e^{-1/(2R^2)}>0\). Deleting \(0\) leaves one free spin. Direct spin summation gives
\[
 \Delta_S=1+2bt,
 \qquad\operatorname{Var}(E[X\mid\sigma_0])=(1+bt)^2
       =\Delta_S+b^2t^2,
 \qquad\operatorname{cap}_{G,w}(S)=1.
 \tag{OC48}
\]
The projection value is \(F_0^2\operatorname{cap}_{G,w}(S)\) on this finite graph, and it is strictly larger than the true deletion loss. This refutes that coefficient-one finite-graph shortcut using an actual ferromagnetic Ising model. It does not refute a different constant, an averaged inequality, or a specific infinite-lattice Gaussian estimate that would require its own proof.

## 9. Remaining Ising estimates and source boundaries

The estimates proved here pay original-current geometry and a touch-level true-loss window. A stronger use of capacity in OC46 requires a new actual Ising lower estimate on \(\operatorname{Cov}_D(X_D^2,L_S)/(E_D L_S)\), on the relevant original component events and at the original source scale. GKS supplies its sign, not a capacity amplification factor. The finite equilibrium problem alone is not that missing Ising estimate. Neither the generic maximum principle nor an interchange of current laws can supply it.

Even a lower loss estimate on one event of probability \(1/16\) would not by itself control the full inverse row OC3: the complement still enters its inverse square root. The proved expectation lower bound in OC44 is also not an inverse-moment upper bound. One needs appropriate actual small-loss tails or another valid response estimate, with the original \(C_R,\lambda,D_\chi\), together with whatever additional field-error budget that route uses. No smallness of a displayed auxiliary upper-certificate cost is transferred to the physical loss.

The direct reading record is intentionally finite. [OT's main](https://github.com/TheorySwampland/ising-model/blob/43a6c9219f7bd51e2b5a1a23efffd75574daa7ad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-occupation-moments-and-matching-certificate-window.md), [complete review](https://github.com/TheorySwampland/ising-model/blob/43a6c9219f7bd51e2b5a1a23efffd75574daa7ad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-occupation-moments-and-matching-certificate-window.md#2-complete-raw-independent-review), [actual author acceptance](https://github.com/TheorySwampland/ising-model/blob/43a6c9219f7bd51e2b5a1a23efffd75574daa7ad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-occupation-moments-and-matching-certificate-window.md#3-complete-actual-author-acceptance), and [reviewer verification](https://github.com/TheorySwampland/ising-model/blob/43a6c9219f7bd51e2b5a1a23efffd75574daa7ad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-occupation-moments-and-matching-certificate-window.md#4-complete-actual-reviewer-verification) were actually read in full. The writer also newly read its formation record and source identity ledger. The new core uses OT's one/two-visit and Gaussian interfaces, reconstructed above; OT's HU susceptibility lower bound, MD matching estimate, and certificate-divergence conclusions are not new premises of OC. Their deeper source bodies are not silently added to this writer's new read list.

OT also credits the earlier own-unit OSMP two-chain occupation result. That history is received through the fully read OT source record; the OSMP body was not newly read here and is not an additional proof premise or a claim of new priority.

[EFNR's main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), [complete review](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-exterior-field-normalizer-loss-and-subcritical-response.md), and [actual acceptance](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch126-source-index.json) retain their exact accepted identities. Its whole main and acceptance were freshly read again here; the review's previous actual full reading is retained and its identity rechecked. The inputs are fixed-subcritical complete-component construction/passage, actual full deletion and touch, and the finite projection warning. The deeper ZCC/HP/CL/NW construction and sharpness ancestry are named retained interfaces, not new whole primary audits. [LNR's main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), [raw accepted review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch126-source-index.json), and [actual acceptance](https://github.com/TheorySwampland/ising-model/blob/e294524bac94a08eba8a95aebb31375137c06ab3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch122-source-records.json) likewise retain their complete accepted chain. The main and acceptance were freshly reread; the prior personal full raw-review reading is retained. LNR is used to identify the true inverse-loss target and its direction, without importing a new magnetic or Lee--Yang theorem into the capacity proof.

The writer independently opened [AD v4](https://arxiv.org/html/1912.07973v4) and read Lemma A.1, Corollary A.2 and Proposition A.3 with their complete proofs, the displayed MMS and infrared interfaces, and all of Section 5.3. The common-root proof is independently reconstructed above rather than copying inconsistent labels in the primary A.14--A.16 display. The original IR/MMS papers and the primary spectral Appendix A.3 were not freshly audited in full. [The complete VE review](https://github.com/TheorySwampland/ising-model/blob/d95c5d26f9741ec2fd983d1c9439ef7b1bd21196/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-variance-density-envelope.md) was freshly read for its fixed-domain Fourier-prefactor clarification; its envelope conclusions are not adopted. The locally retained primary excerpt is identified as reading material in the ledger and is not reproduced as a bulk source copy.

All unit results are judged by their assumptions, proofs, and sources. No repository-wide priority is claimed. Root supplied the capacity/energy route and subsequent star/intersection observations; the writer supplied the detailed construction, limit checks, weighted equilibrium/hitting and true-loss interface derivations. Both are formation authors and neither can independently review this manuscript. The writer's earlier MO/GT/PML/MD independent-review roles and MD editorial packaging remain separate historical roles. No helper supplied an independent mathematical vote for this new formation.

Only the new intake/original_capacity_frontier/ directory was written. No frozen predecessor, other unit, navigation, Forum, or remote object was changed. The current AGENTS.md was read in full; AGENTS2 was not opened. No mathematical code, numerical exploration, graph/current enumeration, CAS, formal checker, old checker, or received mathematical helper was executed. File and JSON identity work is document bookkeeping only.

The [unchanged original target](../../problem.md) requires fixed pure-power normalization, full real-mesh unique field law, non-Gaussianity, complete Schwinger hierarchy, OS/clustering and Möbius/special-conformal conclusions; these remain unproved. The previously paid conditional field-law-to-Schwartz-moments implication is not reopened. The frozen manuscript has received a complete independent nonauthor PASS, actual coauthor acceptance and the reviewer's actual verification; the reception reader preserves the complete historical records.
