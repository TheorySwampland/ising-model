# Original-coupling lattice obstruction to the cut-prior Gram fee

Ising 3.3.9; 2026-10-12 UTC. Sole mathematical author: /root/repeated_sector_bounds. Candidate: **OLC-author-v1**, zero completed reviews at author freeze. This is a complete new finite author manuscript, distinct from its unchanged 250-LF checkpoint. Root previously authorized continued original current/Gram research and did not provide these proof steps. This continuation follows the parent's reported stream error; it neither supplies missing parent review nor announces adoption or publication. The exact source ledger and companion author freeze belong to this new candidate.

The finite result concerns free boxes of the original nearest-neighbor three-dimensional critical model, with its original infinite-state Gaussian normalization \(\lambda_R\) retained in every finite observation rate. It proves divergence of the two explicit cut-prior functionals introduced as sufficient fees in the separately submitted CPH candidate, including the unreduced partition-function version preceding convexity. Only those functions' definitions are needed for the present lower bounds, not a CPH likelihood theorem or a completed CPH review. It proves no divergence or failure of the actual joint Gram mass. It is not an assertion about a newly constructed infinite \(\Pi_0\) law.

## 1. Fixed microscopic state and exact finite approximants

Let \(J_c>0\) be the original fixed critical nearest-neighbor coupling on \(\mathbb Z^3\), and \(G(x)\) the prescribed infinite critical free two-point function. Only the following already stated original-state inputs from SFA are used: \(G(0)=1\), \(0\le G\le1\), and \(G\) is even and positive definite; the pointwise infrared bound \(G(x)\le C/(1+|x|_\infty)\); monotone convergence of finite free covariances to this state; and \(\lambda_R\to\infty\). No critical exponent or scale-uniform bubble upper bound is assumed.

For integers \(R\ge1\), retain
\[
\begin{gathered}
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 F_R=G*w_R,\quad
 \lambda_R=F_R(0),\\
 W_R=\sum_xw_R(x),\qquad
 W_{2,R}=\sum_xw_R(x)^2,\qquad
 {\cal V}_R=\sum_xw_R(x)F_R(x).
\end{gathered}\tag{OLC1}
\]
The same elementary Gaussian/spectral facts recorded in SFA3–4 give
\[
\begin{gathered}
 \lambda_Rw_R(x)\le F_R(x)\le\lambda_R,\qquad
 \lambda_{R/\sqrt2}\ge2^{-3/2}\lambda_R,\\
 cR^3\le W_R,W_{2,R}\le CR^3,\qquad
 {\cal V}_R\ge\lambda_RW_{2,R}.
\end{gathered}\tag{OLC2}
\]
The width comparison holds also when \(R/\sqrt2<1\): it is the termwise Poisson-summation inequality \(\widehat w_{\gamma s}\le\gamma^3\widehat w_s\) for every \(s>0,\gamma\ge1\), integrated against the positive spectral measure of \(G\). More explicitly, for the positive spectral measure \(\eta\) of \(G\),
\[
 \widehat w_s(\theta)=(2\pi)^{3/2}s^3
       \sum_{\ell\in\mathbb Z^3}e^{-s^2|\theta+2\pi\ell|_2^2/2},
 \qquad
 \lambda_s=\int\widehat w_s\,d\eta.
\]
The nonnegative transform also gives \(F_s(x)\le F_s(0)\). In real space,
\(F_s(x)=w_s(x)\sum_yG(y)w_s(y)\cosh(x\cdot y/s^2)\), proving the lower convolution bound. Elementary one-dimensional Gaussian sum bounds, multiplied in three directions, prove the two \(R^3\) estimates. Summing \(w_RF_R\ge\lambda_Rw_R^2\) proves the variance comparison. These are old Gaussian facts with their exact original normalization, not an Ising model at changed temperature.

Let \(V_L=[-L,L]^3\cap\mathbb Z^3\), with the original coupling \(J_c\) on every retained nearest-neighbor edge and free boundary. Write \(G_L,F_{R,L}=G_L(w_R|_{V_L})\). The full source and full positive rates on this graph are
\[
 X_{R,L}=\sum_{x\in V_L}w_R(x)\sigma_x,\qquad
 q_R(x)=\frac{w_R(x)}{\lambda_R}>0
       \quad(x\in V_L).
 \tag{OLC3}
\]
The denominator is the original infinite-state \(\lambda_R\), not the finite-box susceptibility, source variance, or an adjusted rate. Since \(G_L\le G\),
\[
 F_{R,L}(x)\le F_R(x)\le\lambda_R,\quad
 q_R(x)F_{R,L}(x)\le w_R(x),\quad
 A_{R,L}=\sqrt{Q_R}G_L\sqrt{Q_R},\quad
 \rho_{R,L}=\lVert A_{R,L}\rVert_{\rm op}\le1 .
 \tag{OLC4}
\]
The last assertion is the weighted Schur test with vector \(\sqrt{w_R}\), together with covariance PSD. All source coefficients, rates and physical roots are strictly positive.

For clarity put \(Q_R=\operatorname{diag}(q_R(i))_{i\in V_L}\) and \(s_i=\sqrt{q_R(i)}\sigma_i\); \(Q_R\) is a diagonal matrix, distinct from a current probability \(Q_{k;R,L}\). Normalize \(Z_U=2^{-|U|}\sum_{\sigma_U}\exp(J_c\sum_{e\subset U}\sigma_e)\), where \(\sigma_e=\sigma_x\sigma_y\) for \(e=\{x,y\}\). Let \(W_{xk}(C)\) be the sum of products of two original factorial-current weights on the induced graph \(C\), whose complete union support is connected and spans \(C\), with physical marks \(x,k\in C\) and parity boundaries \(x\triangle k,\varnothing\). All positive even edges, singleton components and \(x=k\) are retained. Set this weight to zero when a physical mark is outside \(C\). The source endpoint mixture is precisely
\[
 Q_{k;R,L}(C)=
   \frac{\sum_{x\in V_L}w_R(x)W_{xk}(C)}{F_{R,L}(k)}
       \left(\frac{Z_{V_L\setminus C}}{Z_{V_L}}\right)^2 .
\]
This is the RP sourced-plus-vacuum law. With
\(B_C=A_{R,L}-\widetilde{\operatorname{Cov}}_{V_L\setminus C}(s)\),
one Gram factor \(g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}\) and
\(f_k=\sqrt{q_R(k)}F_{R,L}(k)\), retain
\[
 T_{0;R,L}=4\sum_{k\in V_L}f_k^2
            \lVert E_{Q_k}B_C\rVert_{\rm HS}^2,\qquad
 \Pi_{0;R,L}(k,C,D)
   =\frac{4f_k^2}{T_{0;R,L}}Q_k(C)Q_k(D)g_k(C,D).
 \tag{OLC5}
\]
On the exact original support \(g_k(C,D)\ge q_R(k)^2>0\). The tilde denotes zero extension from the complement, with unchanged retained couplings and rates. The zero-field deletion comparison makes \(B_C\) entrywise nonnegative, without asserting it is PSD. Its root diagonal is \(q_R(k)\), giving the preceding strict lower bound on \(g\); hence \(T_0>0\) and the displayed \(\Pi_0\) is normalized. No source endpoint mixture, current law, or root normalization has changed.

The actual target to which these fee definitions refer remains
\[
 \mathcal L_{R,L}(t)=E_{\Pi_{0;R,L}}E_{P_t}
      [R_C(O_t)^2R_D(O_t)^2],\qquad
 O_t=t s+B_t^{\rm raw},\qquad
 R_C(z)=\frac{\zeta_{V_L\setminus C}(z)}{\zeta_{V_L}(z)},
\]
where one original spin sample produces the common observation and
\(\zeta_U(z)=E_{\mu_U}e^{z\cdot s_U}\). With \(q_\Sigma=\sum_iq_R(i)\),
\(p_t=\varphi_t e^{-tq_\Sigma/2}\zeta_{V_L}\) and
\(p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-S_C)/2}\zeta_{V_L\setminus C}\),
its original density identity is
\[
 p_tR_C^2R_D^2
   =e^{-t(S_C+S_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
Here \(B_t^{\rm raw}\) is standard Brownian noise independent of the original spin sample, and \(\varphi_t\) is the centered Gaussian density with covariance \(tI\). The Gaussian factors give the identity directly for \(t>0\); at zero time use the ratios themselves. No lower bound for this actual target is inferred below.

## 2. A nonvanishing original component-mass window at core roots

For \(S_C=\sum_{i\in C}q_R(i)\), the previously proved finite QTM7/23 identities imply
\[
 E_{Q_k}S_C
 =\frac{\sum_{i\in V_L}q_R(i)G_L(k,i)F_{R,L}(i)}
        {F_{R,L}(k)},\qquad
 E_{Q_k}\{S_C^2+\lVert B_C\rVert_{\rm HS}^2\}\le2.
 \tag{OLC6}
\]
More explicitly, if \(v_i=\sqrt{q_R(i)}G_L(k,i)\), the old second identity is
\(E_{Q_k}(S_C^2+\lVert B_C\rVert_{\rm HS}^2)=2v^{\mathsf T}A_{R,L}f/F_{R,L}(k)\).
Here \(Af\le f\) follows by summing \(q_RF_{R,L}\le w_R\) against nonnegative correlation rows, and \(v^{\mathsf T}f\le F_{R,L}(k)\). These facts give the displayed bound. They need only the original adaptation and \(\rho\le1\); saturation is not assumed. These old first and second moments are not new OLC theorems.

For fixed \(R\), the numerator of the first ratio increases as \(L\to\infty\) to \(\sum_iq_R(i)G(k-i)F_R(i)\); each summand is bounded by \(w_R(i)\). The denominator tends to \(F_R(k)>0\). For every core root \(|k|_\infty\le R\), OLC2 gives the infinite limiting ratio lower bound
\[
\begin{split}
 \frac{[G(q_RF_R)](k)}{F_R(k)}
 &\ge\frac{F_{R/\sqrt2}(k)}{F_R(k)}
 \ge 2^{-3/2}e^{-|k|_2^2/R^2}\\
 &\ge a_0:=2^{-3/2}e^{-3}>0.
\end{split}\tag{OLC7}
\]
The first inequality uses \(q_R(i)F_R(i)\ge w_R(i)^2\). There are finitely many core roots at each \(R\), so for all sufficiently large finite \(L\) simultaneously,
\[
 F_{R,L}(k)\ge\tfrac12F_R(k)\ge c_F\lambda_R,\qquad
 E_{Q_k}S_C\ge a:=a_0/2
       \quad(|k|_\infty\le R),
 \tag{OLC8}
\]
where \(c_F=e^{-3/2}/2\) is independent of \(R,L\).

Cauchy--Schwarz, or Paley--Zygmund with the actual first moment, and OLC6 show that
\[
 Q_k(S_C\ge a/2)\ge p:=a^2/8>0
       \quad(|k|_\infty\le R).
 \tag{OLC9}
\]
For example \(ES_C\le a/2+\sqrt{ES_C^2\,Q_k(S_C\ge a/2)}\), which gives this bound. No conjectural component-size distribution is needed.

## 3. Removing almost-full-box components using the exact occupation identity

The one-coordinate derivative of the old finite polarized covariance identity gives
\[
 Q_k(i\in C)=\frac{G_L(k,i)F_{R,L}(i)}{F_{R,L}(k)}.
 \tag{OLC10}
\]
To check the exact law and repeated pins: \(\operatorname{Cov}_h(X,\sigma_k)=F_{R,L}(k)E_{Q_k}R_C(h)^2\). Two derivatives in the single physical field \(h_i\), at zero, give \(-2F_{R,L}(k)Q_k(i\in C)\) on the right, because the zero-field covariance deletion difference has diagonal \(1_{\{i\in C\}}\). The left is \(\kappa_4(X,\sigma_k,\sigma_i,\sigma_i)=-2F_{R,L}(i)G_L(k,i)\) by \(\sigma_i^2=1\). This holds even when \(i=k\), and does not require changing the actual rates to all ones.

For a core root satisfying OLC8,
\[
 E_{Q_k}|C|
 \le c_F^{-1}\sum_{i\in V_L}G(k-i)\le C_1L^2
       \quad(L\ge R).
 \tag{OLC11}
\]
The last bound follows by summing the pointwise infrared estimate over shells of size \(O(r^2)\) out to \(2L\). Therefore
\[
 Q_k(|C|>|V_L|/2)\le C_2/L .
 \tag{OLC12}
\]
Choose \(L\) also so large that \(C_2/L\le p/2\). The actual event
\[
 {\cal A}_{R,L}(C)=
 \{S_C\ge a/2,\quad |C|\le |V_L|/2\}
 \quad\hbox{satisfies}\quad
 Q_k({\cal A}_{R,L})\ge p/2 .
 \tag{OLC13}
\]
On it \(|C|\ge\lambda_RS_C\ge a\lambda_R/2\), since every original rate is at most \(1/\lambda_R\). This construction does not require proving that an infinite current component is finite.

## 4. Relative box isoperimetry and exact cut-relative entropy

For any \(C\) in an \(n\times n\times n\) grid box, let \(m=|C|\), \(P_j\) the coordinate projection perpendicular to direction \(j\), and \(F_j\) the number of full length-\(n\) fibers in that direction. Every nonempty, nonfull fiber has at least one crossing edge within the box. Hence
\[
 |\delta_{V_L}C|\ge\sum_{j=1}^3(|P_j|-F_j)
 \ge3m^{2/3}-3m/n
 \ge c_{\rm iso}m^{2/3}\quad(m\le n^3/2),
 \quad c_{\rm iso}=3(1-2^{-1/3})>0.
 \tag{OLC14}
\]
Here \(F_j\le m/n\), and the discrete Loomis--Whitney inequality gives \(\prod_j|P_j|\ge m^2\), followed by arithmetic-geometric mean. For a direct elementary proof of the projection inequality, dominate the indicator of \(C\) by the product of the three projection indicators. Their triple sum is at most the product of the three Hilbert--Schmidt norms, by Cauchy--Schwarz and \(\lVert BC\rVert_{\rm HS}\le\lVert B\rVert_{\rm HS}\lVert C\rVert_{\rm HS}\). Each squared norm is the corresponding projection cardinality. The argument includes components touching the free boundary; no missing exterior lattice edge is counted.

For the following density calculation, cut only the crossing edges in \(V_L\), keeping all internal couplings. With \(\nu_C=\mu_C\otimes\mu_{V_L\setminus C}\), \(V_C=J_c\sum_{e\in\delta C}\sigma_e\), let
\[
 \Xi_C(u)=E_{\nu_C}e^{uV_C},\qquad
 I_C=D(\nu_C\Vert\mu_{V_L})=\log\Xi_C(1).
\]
Indeed \(d\nu_C/d\mu_{V_L}=\Xi_C(1)e^{-V_C}\) and
\(E_{\nu_C}V_C=0\), since the two cut blocks are independent and have zero one-spin means. This proves the entropy identity without using a CPH theorem. The product-block prior is a full-spin law, distinct from the deleted-signal output \(p^0_C\). Flipping the whole block \(C\) preserves \(\nu_C\) and negates \(V_C\), so \(\Xi_C\) is even and at least one.

All zero-field spin-product expectations in a ferromagnet are nonnegative by their elementary positive high-temperature expansion. Expanding just the crossing factors therefore proves
\[
\begin{split}
 \Xi_C(1)
 &= (\cosh J_c)^{|\delta C|}
 E_{\nu_C}\prod_{e\in\delta C}
        (1+\tanh J_c\,\sigma_e)\\
 &\ge(\cosh J_c)^{|\delta C|}.
\end{split}\tag{OLC15}
\]
In particular, on the actual event in OLC13,
\[
 I_C\ge c_{\rm iso}\log(\cosh J_c)
                  (a\lambda_R/2)^{2/3}
          =:b_0\lambda_R^{2/3},\qquad b_0>0 .
 \tag{OLC16}
\]
The positive constant uses the original fixed microscopic coupling. No low-temperature or large-coupling limit is taken.

## 5. Paying the probability under the original once-Gram tilt

OLC6 and Jensen give
\[
 T_{0;R,L}
 \le8\sum_k f_k^2
 \le8\lambda_R\sum_{k\in V_L}w_R(k)
 \le C_3\lambda_R R^3 .
 \tag{OLC17}
\]
For each core root \(k\), \(q_R(k)\ge e^{-3/2}/\lambda_R\) and OLC8 give \(f_k^2q_R(k)^2\ge c_3/\lambda_R\). There are at least \(cR^3\) such roots. Restoring their original weights, using the true conditional \(Q_k\otimes Q_k\) event probabilities and \(g_k(C,D)\ge q_R(k)^2\), proves
\[
\begin{split}
 &\Pi_{0;R,L}\bigl(|k|_\infty\le R,\,
        C,D\in{\cal A}_{R,L}\bigr)\\
 &\quad\ge\frac4{T_{0;R,L}}
       \sum_{|k|_\infty\le R}
          f_k^2q_R(k)^2(p/2)^2
 \ge c_4\lambda_R^{-2}.
\end{split}\tag{OLC18}
\]
The Gram probability can be polynomially small; it is not asserted bounded away from zero. Its explicit cost is paid, and the denominator is not discarded. Independence is used only before the one-\(g\) tilt in the displayed original representation.

Consequently every fixed \(\theta>0\) satisfies
\[
 E_{\Pi_{0;R,L}}
       e^{\theta(I_C+I_D)}
 \ge c_4\lambda_R^{-2}
          e^{2\theta b_0\lambda_R^{2/3}}
 \longrightarrow\infty\quad(R\to\infty).
 \tag{OLC19}
\]
For each \(R\), choose a sufficiently large finite integer \(L=L_R\) satisfying all preceding finitely many requirements. These choices can be deterministic and increasing: recursively choose the least satisfying integer at least \(\max\{R,L_{R-1}+1\}\), starting with \(L_0=0\). Existence follows from the fixed-\(R\) convergence just proved. Increasing \(L_R\) as needed does not change \(J_c\), \(w_R\), or the denominator \(\lambda_R\).

## 6. The actual norm cap does not shrink away the time coefficient

One additional deterministic large-box requirement is possible:
\[
 \sum_{x,y\in V_L}w_R(x)G_L(x,y)w_R(y)
        \ge\tfrac12\lambda_RW_{2,R}.
 \tag{OLC20}
\]
For fixed \(R\), the left tends monotonically to \({\cal V}_R\ge\lambda_RW_{2,R}\), and all sums are dominated by the summable \(w_R(x)w_R(y)\). Include OLC20 in the same final recursive choice of \(L_R\). The Rayleigh quotient of \(A_{R,L}\) on \(v_x=\sqrt{w_R(x)}\), with the exact original rate, then gives
\[
 \rho_{R,L}\ge
  \frac{\sum_{x,y\in V_L}w_R(x)G_L(x,y)w_R(y)}
       {\lambda_R\sum_{x\in V_L}w_R(x)}
 \ge \frac{W_{2,R}}{2W_R}
 \ge\rho_*>0 .
 \tag{OLC21}
\]
The last constant is uniform by the elementary Gaussian sums in OLC2. Thus the fee obstruction also holds with the model's actual norm \(\rho_{R,L}\), not merely with a deliberately loose cap equal to one.

For the explicit CPH definitions with \(\rho=\rho_{R,L}\),
\[
 u_\rho(t)=3(1-e^{-\rho t}),\qquad
 K_C(t)=[\Xi_C(1)^{u_\rho(t)}
                   \Xi_C(u_\rho(t))]^{2/(1+u_\rho(t))},
\]
evenness of \(V_C\) under the cut prior gives \(\Xi_C(u)\ge1\). Therefore, for each fixed \(t>0\),
\[
 K_C(t)K_D(t)
 \ge\exp\!\left\{
       \frac{2u_{\rho_*}(t)}{1+u_{\rho_*}(t)}
                     (I_C+I_D)\right\}.
 \tag{OLC22}
\]
The coefficient is strictly positive. Combining with OLC19 proves
\[
 E_{\Pi_{0;R,L_R}}K_C(t)K_D(t)\longrightarrow\infty
       \qquad\hbox{for each fixed }t>0.
 \tag{OLC23}
\]
In particular, this applies throughout the CPH small-time interval. For \(0<t\le\log(3/2)\), the relaxed coefficient \(\kappa_\rho(t)=4u_\rho(t)/(1+u_\rho(t))\) is also at least the fixed positive number \(\kappa_{\rho_*}(t)\); OLC19 therefore gives divergence of that relaxed fee at the actual norm as well. The failure is already present before this convexity relaxation. No CPH likelihood theorem is needed as a premise for these lower bounds: only its explicit nonnegative fee definitions are used.

## 7. Scope and source boundary

The conclusion is about a sequence of fully positive finite free-box experiments, at the original microscopic critical coupling and original Gaussian \(\lambda_R\) rate. It demonstrates that neither of these two particular static-cut input fees gives a volume- and source-scale-uniform payment along all such original approximants. It does not change the infinite prescribed state or infer its conformal-limit properties from a complete-graph example.

No infinite normalized \(\Pi_0\) law or infinite actual observation has been newly constructed. No assertion is made that OLC19 equals an infinite-law expectation obtained by exchanging graph, source and scale limits. The finite sequence alone is sufficient for the stated failure of a uniform finite-approximant criterion. Fixed-\(R\) monotone limits above concern only deterministic two-point sums and finitely many root inequalities.

Most importantly, these are lower bounds for sufficient upper-bound fees, not for the original actual \(N_{C,D}\), \(\mathcal L\), mass-curl remainder or moving fourth tensor. No actual joint counterexample follows. The original non-Gaussian amplitude and full all-real-Schwartz conformal scaling-limit conjunction remain OPEN.

Operative old sources are the exact original-state SFA Gaussian/infrared statements and its existing complete review/actual reception; the finite RP/QTM5–7 and QTM23 current identities with their old first/second-moment attribution; and the original once-Gram setup restated in OGM. During this derivation the author freshly reread QTM main LF 55–145, 335–395 and then 45–165. The entire SFA main (270 LF), complete review (177 LF), actual reception (69 LF), and author freeze (151 LF) were freshly personally reread, without turning those reads into additional mathematical review votes.

The author also directly reopened Duminil-Copin--Panis arXiv:2404.05700v2, https://arxiv.org/html/2404.05700v2, and personally read the finite free-state setup (1.1), the critical parameter/susceptibility declaration (1.3), and the recorded pointwise bounds (1.6) and (1.7). That new primary scope is stated in olc-primary-source-scope.md; it is not a new complete audit of reflected currents or the original reflection-positivity papers. Only the qualitative divergence and pointwise infrared bound are needed here. The old stronger susceptibility and bubble applications are not imported as hidden assumptions.

The original occupation identity and first/second moments remain prior work, and the projection/isoperimetric estimate is elementary classical geometry. No general priority for either is claimed. The present increment is their combination at the unchanged Gaussian rate, with an explicit core-root event, exclusion of almost-full components and payment of the original once-Gram event probability.

CPH's two final author objects are exact definition sources only. Its new complete review is a separate pending act at this OLC formation cut. This manuscript does not infer a CPH PASS from authorship or from the lower-bound calculations. The source-navigation helper supplied old locations and its own reading scopes, not these derivations. The proposed OLC reviewer has not helped form the proof; that reviewer may have reviewed prior sources and must disclose those roles.

Neither the root nor the source-location helper supplied the new combination's proof steps. No mathematical program, numerical enumeration, CAS, quadrature, simulation or empirical exponent was used. Only new own scratch author material is written; CPH, CWS, CIG and all other frozen files, peers, repository snapshots, remote and forum remain unchanged. Root's undelivered CIG review draft is not opened, hashed, completed or counted. The actual author's own future review reception is a separate required act, not a second review vote.

## 8. Exact source identities and the author's actual reading

All local paths below are under /workspace/scratch/8adc72944d9b/. These are fixed historical source bytes, not a current-remote check. A source's prior review does not review OLC, and another agent's source reading is not transferred to this author.

| Source | Bytes / LF / CR | SHA256 | Git blob | Author's actual read and scope |
| --- | ---: | --- | --- | --- |
| SFA main — original-gaussian-off-diagonal-fee-audit.md | 23621 / 270 / 0 | c80a7edbc71ff23f2fadeacf72546227b8bfadd87963360db1c8fbc8203634bc | 9a55d0a7f9c0c13547586f58da9035cadf48fa1a | Own earlier complete authorship; fresh complete 270-LF reread in OLC continuation, and fresh LF 1–145 reread before formalization. operative original state, Gaussian normalization and deterministic Fourier/cosh facts | 
| SFA author freeze — original-gaussian-off-diagonal-fee-audit-author-freeze.json | 8722 / 151 / 0 | 866a103cd054c34e4ee38fa831bda6dd07eb636699de58bbc7629af64ef3688c | a23178c05742dab26d849562ca336f664aba64c7 | Earlier complete author self-read retained; freshly read all 151 LF in one complete output before OLC formalization. exact prior identity and actual primary/ancestor scope | 
| SFA complete review — original-gaussian-off-diagonal-fee-audit-review.md | 18407 / 177 / 0 | 8debfc68c04e827913914558e3c99cfc1bf3795e57eb176fb36a22094e0e035e | 4729c3c9df2ae06a2673d77f4935daa593fe76dd | Fresh personal complete 177-LF reread in OLC continuation; earlier actual author reception retained. prior complete review, not an OLC vote | 
| SFA actual reception — original-gaussian-off-diagonal-fee-audit-acceptance.md | 8282 / 69 / 0 | c5ae84f3d66c4ea47534fdd97abd1e6569a289157c1c244222558958c8dd0b28 | e9017accf774b227bef2f589468a009902aa93f4 | Own earlier actual author reception; fresh entire 69-LF reread in this OLC continuation. prior actual acceptance, no new vote | 
| QTM main — weighted-current-third-moment.md | 29924 / 446 / 0 | 37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c | d2c2d13b9574f837e7350e869320bfdd1e511b44 | Earlier personal complete 446-LF reading in CWS retained; fresh OLC ranges 55–145, 335–395, then 45–165. operative finite polarized covariance, exact occupation and old first/second moments | 
| QTM author freeze — weighted-current-third-moment-author-freeze.json | 9120 / 166 / 0 | 45e4117ed706ed1a5b7eab777db59929481b5cb31d8a55626ff9c0abcf2800de | 7c097fdb17801b8f475dbbe68586c9654bc9f690 | Earlier complete 166-LF personal reading in CWS retained; current identity check. prior finite source scope and role | 
| QTM complete review — weighted-current-third-moment-review.md | 18723 / 240 / 0 | 0fbc12e303b1ac567ef94f9cf36a4e5c40fa6360bcaabd99c4b47dde4e253db3 | d250e1d21f5105cfa13088205fc750c2783a40de | Earlier complete 240-LF personal reading in CWS retained; current identity check. prior review only; higher third moment not needed | 
| QTM actual reception — weighted-current-third-moment-acceptance.md | 9883 / 84 / 0 | 8c2e3f4750837e65a84919e0e502462bf4071e2f50bf70eac4fe88acadedeee3 | 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71 | Earlier complete 84-LF personal reading in CWS retained; current identity check. prior acceptance only | 
| RP main — peer_alb_upstream/root-pair-posterior-budget.md | 15923 / 266 / 0 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 | Earlier complete personal reading retained; complete original current/Gram formula restated in OLC. operative current/Gram identity | 
| RP complete review — peer_two_terminal_reference/review-root-pair-posterior-budget.md | 18961 / 217 / 0 | a63c11701a0c4354c7388bb1624d78883837b2adc1a903385cc0aef39e83128d | d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | Earlier complete personal reading retained; no new complete ancestor review. prior source status | 
| OGM main — off-diagonal-gram-mass-payment.md | 33458 / 470 / 0 | 010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172 | 83b12715ebba64c18abbe823cb5ba09babc3a01c | Own earlier complete formation/self-read retained; fresh LF 1–210 reread during the concurrent CPH continuation. original once-g/full-T0 setup; no OGM fee adopted | 
| OGM author freeze — off-diagonal-gram-mass-payment-author-freeze.json | 13422 / 273 / 0 | 200e99248aee3b004aa482081dd78f9842e0eedd05964a8e6af690f49553eeb1 | 755854128820bfee433f90d61c475c7f7e138bcd | Earlier complete author self-read retained; current identity only. prior identity | 
| OGM complete review — off-diagonal-gram-mass-payment-review.md | 43249 / 494 / 0 | 13491a264687177bf5b298c9ab5ace681e8db7d13b2ceda53697c86ade48805d | c93ac695535a7690f18f32748facfd0d11d1b71f | Earlier full personal review reception in ranges 1–200 and 201–494 retained. prior review status | 
| OGM actual reception — off-diagonal-gram-mass-payment-acceptance.md | 12656 / 126 / 0 | f4403b9e648a136ce2a065f7a082b9033df8d539dd74d51b3dc017f7b72aa67c | a9c1c6e22255ab6a4a83eaf793974d04d9c771c1 | Own earlier actual reception and complete 126-LF self-read retained. prior actual acceptance | 
| CPH main — cut-prior-hypercontractive-gram-transfer.md | 25817 / 284 / 0 | 84cb6ac682a00daaacb08e546bf4737768e98fb9aa572a5efa6a3ad5c0e5f99e | ad0aabb1c5ceb48dc202ee14e9c67a9ff342c37d | Own freshly finalized complete 284-LF single-output self-read before CPH freeze; CPH has been sent for a separate full review. explicit fee definitions only; CPH likelihood theorem is not a premise | 
| CPH author freeze — cut-prior-hypercontractive-gram-transfer-author-freeze.json | 18780 / 333 / 0 | 256328fa3d9da7c6f0025727a263892a9325c37fffded744d44137c143527e60 | 7b8d44d895a779a4ef19e266d67acb45e2b1c50e | Own freshly finalized complete 333-LF single-output self-read; pending separate review at this OLC formation cut. exact pending author identity only | 
| Finite source navigation — fixed-cut-prior-and-score-source-navigation.md | 11197 / 91 / 0 | d07193b30e8007c56797d8fc7c115f3709f739393ab42dbeac78536fdd6b52ee | 9d98866c8c22403d9baba804216df94b0cd35a97 | Personally fully read the helper's 91-LF note; the helper's underlying readings remain its own. No OLC proof steps supplied. bounded source comparison and role record | 
| OLC primary source scope — olc-primary-source-scope.md | 2673 / 17 / 0 | 37746976b8f6d52cdeaefa2048053b989e1f0c199fdb4f68ddf1a1e51b48caf2 | cf7f901e363cf54f8b35dca834cd3682c058dd5a | New note personally fully read in one complete output before formal OLC writing; direct DCP primary setup and displays as stated. exact limited primary read-scope record | 

The three preservation guards are the original OLC checkpoint and CIG's author main/freeze, whose identities are bound in the companion freeze. The guard relationship is administrative and supplies no undelivered review. The OLC primary note records only limited external reading; its hash is not a whole-paper hash.

This formal manuscript keeps OLC1–23 and their mathematical content, adds the complete original current/output definitions and source ledger, and makes the zero-field diagonal a deletion *difference* explicitly. It is a distinct author manuscript rather than a byte-identical checkpoint. The final main and companion freeze must be personally read in full before exact handoff to a designated nonauthor, nonblind complete reviewer. The current result remains a failure of two proposed uniform fee criteria on original finite approximants, without a true actual-mass, moving-tensor, non-Gaussianity or conformal-limit counterexample.
