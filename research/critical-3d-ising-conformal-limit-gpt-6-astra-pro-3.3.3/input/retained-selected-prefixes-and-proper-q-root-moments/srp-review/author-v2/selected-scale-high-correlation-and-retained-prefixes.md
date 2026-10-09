# High-correlation marks and retained original prefixes on the existing selected scales

Ising 3.3.3. SRP-v2, 2026-10-09 UTC. Sole new proof author: foundation_audit. Author manuscript for a separate complete nonauthor review. Root supplied the question, coordination and old-source navigation, but no new proof step. The original non-Gaussian conformal-limit problem remains OPEN.

## 1. Scope and original law

The new input below is a high-original-covariance mark estimate on the **already selected** set \(\mathscr E=\mathcal E_{1/2}\), followed by payment of the exact FD mask charge left explicit in SNC14. The mechanism of the mark estimate belongs to HC14–18; the weaker envelope used here belongs to SUI8, and the all-real amplitude-to-deficit comparison is already in HC13 and, by a different old observation argument, TH11. We do not claim a new selection, new magnetic-saturation inequality or new common-prefix construction.

Use the actual critical zero-field free nearest-neighbor Ising state on \(\mathbb Z^3\). At each real \(R\ge1\), keep the complete Gaussian and its original normalization:
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,\quad
 \lambda_R=\sum_z w_R(z)G(z),\quad V_R=EX_R^2,\quad
 a_R=\lambda_R/R^3,\quad
 \delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2},\quad c_R=3-2\delta_R.
 \tag{SRP1}
\]
The ordered pair law is \(\pi_R(x,y)=w_R(x)w_R(y)G(x-y)/V_R\), with endpoint marginal \(\varrho_R(x)=w_R(x)F_R(x)/V_R\), where \(F_R=G*w_R\). The initial original mark law is \(P_U=\pi_R\otimes\pi_R\), on \((a,b,x,y)\). Its unnormalized proper first-shift mark measure is
\[
 \Gamma_R(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_0(abxy)}{V_R^2},
 \quad \xi=\frac{g_0(abxy)}{G_0(a,b)G_0(x,y)},\quad
 d\Gamma_R=\xi\,dP_U,\quad \Gamma_R(1)=c_R\in[1,3].
 \tag{SRP2}
\]
All four physical labels remain ordered, including repetitions. Only source boundaries are reduced by symmetric difference. The actual original law \(P\) draws generating currents with sources \((ab,\varnothing)\), draws the independent target pair, and uses the unchanged nominal two-color NS policy and original ordinary completion \(\tau\). The proper first-shift law \(N=c_RQ\) has sources \((abxy,\varnothing)\) and that same nominal policy on the common record up to \(T\). It is not a two-pair/two-vacuum product. The target-separating answer is excluded at \(T\); a permitted answer causing a later likelihood crossing is retained.

We use precisely the already constructed SD set \(\mathscr E\); its lower logarithmic density is at least \(1/5\). SUI7–8 and HC8,13 give constants independent of real \(R\in\mathscr E\) such that
\[
 \begin{gathered}
 V_R\asymp R^3\lambda_R,\quad W_R:=\sum_z w_R(z)\asymp R^3,\quad
 \varrho_R(z)\le C R^{-3}w_R(z),\quad a_R\le C_0\delta_R,\quad \delta_R>0,\\
 G(z)\le
 \begin{cases}
 A a_R\bigl(R/(1+|z|_\infty)\bigr)^{5/2},&|z|_\infty\le R,\\
 A a_R,&|z|_\infty>R .
 \end{cases}
 \end{gathered}
 \tag{SRP3}
\]
The first line's scale comparisons and deficit bound hold at every real scale. Only the pointwise envelope is restricted to \(\mathscr E\). Increase \(A\) once to cover both branches. In particular \(1=G(0)\le A a_RR^{5/2}\). The susceptibility in SIE is \(\Xi(R)=\lambda_{\sqrt2R}\), comparable to \(\lambda_R\); we do not silently equate them. No H envelope on a deleted graph is used.

## 2. Payment of high-original-covariance marks on this set

Let \(B_R(u)=\{G_0(x,y)\ge u\}\). For all \(R\in\mathscr E\) and \(A a_R<u\le1\),
\[
 \boxed{\quad
 \Gamma_R(B_R(u))
 \le C\left[(a_R/u)^{1/5}+(a_R/u)^{6/5}\right].
 \quad}
 \tag{SRP4}
\]
**Proof.** HC14's exact four-point upper bound, with coincident labels included, gives \(\Gamma_{R,xy}\le\pi_R+2\varrho_R\otimes\varrho_R\). SRP3's outer branch excludes \(|x-y|_\infty>R\). Its inner branch implies on the closed event \(B_R(u)\)
\[
 1+|x-y|_\infty\le h_R(u):=R(Aa_R/u)^{2/5}<R,\qquad h_R(u)\ge1.
 \tag{SRP5}
\]
The last inequality follows from the envelope at zero and \(u\le1\). Thus lattice ball and shell bounds at radius \(h=h_R(u)\) include the onsite atom, even when only a repeated target qualifies. By Cauchy–Schwarz, \(\sum_xw_R(x)w_R(x-z)\le\sum_xw_R(x)^2\le CR^3\). Consequently
\[
 \begin{split}
 \pi_R(B_R(u))
 &\le \frac C{\lambda_R}\sum_{|z|_\infty\le h}G(z)\\
 &\le C R^{-1/2}\sum_{0\le j\le h}(1+j)^{-1/2}
 \le C(h/R)^{1/2}
 \le C(a_R/u)^{1/5},\\
 (\varrho_R\otimes\varrho_R)(B_R(u))
 &\le \sup_x\sum_{|y-x|_\infty\le h}\varrho_R(y)
 \le C(h/R)^3\le C(a_R/u)^{6/5}.
 \end{split}
 \tag{SRP6}
\]
These sums retain the complete Gaussian. Floor and ceiling choices in the shell sum change only fixed constants because \(h\ge1\); no real scale is discarded. Combine the two estimates with HC14. This is the HC shell argument with SUI's \(5/2\) exponent in place of HC-H's \(3/2\), not a stronger estimate on an H family. \(\square\)

Fix once and for all the original FD parameters
\[
 0<\vartheta<1,\quad 0\le\alpha<1-\vartheta/2,\quad
 \zeta=\alpha+\vartheta/2\in(0,1),\quad 0<s<1/2,\quad
 \Lambda_R=\delta_R^{-\vartheta},\quad
 B_R^{\rm mark}=B_R(\delta_R^\zeta).
 \tag{SRP7}
\]
For sufficiently small positive \(\delta_R\), SRP3 guarantees \(A a_R<\delta_R^\zeta\), and SRP4 yields
\[
 \boxed{\quad \Gamma_R(B_R^{\rm mark})\le C_\zeta
       \delta_R^{(1-\zeta)/5}.\quad}
 \tag{SRP8}
\]
The smallness threshold and constants may depend on the fixed displayed parameters. This estimate holds at all sufficiently small-deficit real scales already in \(\mathscr E\); existence of a collapse sequence in that set is not asserted.

There is a stronger exact observation on SIE's already paid initial event \(A_R=\Omega_R\cap\{\xi-1\ge d/2\}\). Its target separation exceeds the fixed \(\theta_{\rm sep}R\), and its marks lie in the fixed SIE core. SIE34 and \(\Xi(R)\asymp\lambda_R\), or directly SRP3 with that separation, give \(G_0(x,y)\le C_{\rm sep}a_R\) on \(A_R\), for sufficiently large selected \(R\). Therefore
\[
 \boxed{\quad A_R\cap B_R^{\rm mark}=\varnothing
       \quad\hbox{if \(R\) is sufficiently large and
       \(0<\delta_R<\delta_{\rm sep}\).}\quad}
 \tag{SRP9}
\]
Indeed \(C_{\rm sep}a_R\le C_{\rm sep}C_0\delta_R<\delta_R^\zeta\) for a fixed sufficiently small \(\delta_{\rm sep}\). This additional comparison is the point not supplied by separation or bounded \(\xi\) alone. It uses the old amplitude-to-deficit bound. No marks are deleted from the full prior; SRP9 concerns a previously specified initial-event submeasure.

## 3. The actual FD mask and its cost

Take exactly the original CR observation \(\nu_{\Lambda_R,\rho}\le T\), with fixed \(0<\rho<1\), its original priority of likelihood crossing, termination and prospective covariance guard, and its actual last permitted answer. At supported live prefixes let
\[
 R_k=\frac{g_{H_k}(S_{1,k}\triangle xy)}
              {G_0(x,y)g_{H_k}(S_{1,k})},\quad
 \kappa_k=\frac{G_{H_k}(x,y)}{G_0(x,y)},\quad
 f_k=\frac{R_k-\kappa_k}{1+R_k-\kappa_k}\in[0,1].
 \tag{SRP10}
\]
For an initial event \(A\), FD's decreasing alive density starts at \(L_0=1_A\xi\), uses \(L_{k+1}=L_k\min\{1,q_k(\eta_k)/p_k(\eta_k)\}\) on the actual supported joint answer while \(k<\nu\), and is frozen afterward. Here \(p_k,q_k\) are the original and first-shift answer kernels; their common second-color kernel cancels. It satisfies \(L_k\le1_A\min(\xi,R_{k\wedge\nu})\). Write \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\), \(v_k=\operatorname{TV}(p_k,q_k)\), and \(\mathfrak D_A(b)=E_P\sum_{k<\nu}L_kv_k b_k\) for predictable tests. Actual losses and their compensator are not identified pathwise. The event \(A\) here is distinct from the fixed envelope constant denoted by \(A\) in SRP3–6.

Use the exact FD13 source observable and original retained test, without changing thresholds:
\[
 Z_k^{\rm src}=\max_{\eta\ {\rm feasible}}
     g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k),\qquad
 \mathcal E_{R,k}=(B_R^{\rm mark})^c\cap
                  \{Z_k^{\rm src}<\delta_R^s\}.
 \tag{SRP11}
\]
The prospective source correlation \(Z^{\rm src}\) is neither \(R_k\) nor the shifted pre-source correlation. The original graph, edge and two feasible branches are known before the answer. FD14b and FD16 give, without a new policy or any time factor,
\[
 \begin{split}
 \mathfrak D_{\rm all}(\mathcal E_R^c)
 &\le C_t\delta_R^{1-2s}+C_\zeta\delta_R^{(1-\zeta)/5},\\
 \mathfrak D_{A_R}(\mathcal E_R^c)
 &\le C_t\delta_R^{1-2s},\qquad C_t=(1+t)^2/t^2,\quad t=\tanh\beta_c .
 \end{split}
 \tag{SRP12}
\]
Here and below use the scale range in SRP8–9. Proof: the \(Z^{\rm src}\)-part is bounded by \(\delta_R^{-2s}\int (Z^{\rm src})^2d\mathfrak D_A\le C_t\delta_R^{1-2s}\); the initial part is at most \(\Gamma_R(A\cap B_R^{\rm mark})\). SRP8 pays it for the whole prior, and SRP9 makes it exactly zero on \(A_R\). All overlaps are handled by an upper union bound. The second line does not remove the factor \(K\) in other bounded-sector estimates or compare the two different completion measures.

For completeness the same new initial estimate also extends HC19 to this selected set. For an actual common observation \(\sigma\le T\) satisfying precisely HC5's terminal covariance guard, its original first-color whole-history KL on \(B_R^{\rm mark}\) obeys
\[
 E_P1_{B_R^{\rm mark}}\sum_{k<\sigma}
 R_k\,d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k})
 \le C_\zeta\delta_R^{(1-\zeta)/5}
            \log\frac1{\rho\delta_R^{2\zeta}}.
 \tag{SRP13}
\]
This is HC7 followed by SRP8, not a KL-to-TV conversion. It retains the proper \(N=cQ\) normalization and the final overshooting answer; \(\rho\) is fixed. It does not cover an observation violating that terminal guard. Its right side vanishes on any stated selected collapse family. We do not repackage HC's source-annihilation corollaries as additional new theorems here.

## 4. Positive response on the unchanged retained late sector

Let \(m_R\to\infty\) and \(e_R=\mathfrak D_{\rm all}\{k<m_R\}\to0\) be SSW's already constructed all-real horizon and bound as adopted in SNC. For a predictable test \(\gamma\), put \(\mathcal H_A^\gamma(f)=E_P\sum_kd_k\gamma_k f_k\). The omitted cost is at most the appropriate \(\mathfrak D_A\)-mass because \(0\le f\le1\). SNC10 and SNC17, followed by SRP12, therefore give
\[
 \begin{split}
 \mathcal H_{A_R}^{\{k\ge m_R\}\cap\mathcal E_R}(f)
 &\ge b_*-K(3\delta_R^\vartheta+C_\rho\delta_R)
       -e_R-C_t\delta_R^{1-2s},\\
 \mathcal H_{\rm all}^{\{k\ge m_R\}\cap\mathcal E_R}(f)
 &\ge \psi(c_R-1)
       -B_p[3\delta_R^\vartheta+C_\rho\delta_R]^{1-1/p}
       -e_R-C_t\delta_R^{1-2s}
       -C_\zeta\delta_R^{(1-\zeta)/5}.
 \end{split}
 \tag{SRP14}
\]
The constants \(b_*>0,K,d,\Omega_R\) are exactly SIE/SNC's; \(C_\rho=1+(1-\rho)^{-1}\), \(\psi(u)=u-\log(1+u)\), and one fixed \(1<p<6/5\) uses SUI's old full-prior \(L^p\) bound \(B_p\). Thus the liminf is at least \(b_*\), respectively \(2-\log3\), along any family **already inside \(\mathscr E\)** with \(R\to\infty,\delta_R\to0\). This pays the specific additional test left open in SNC14; it does not strengthen the already paid all-late lower bound by renaming it.

On the bounded sector use precisely CE's auxiliary target-disconnection score \(\chi_k\) and LH's normalized minimal source-hit lift from SNC11–13. They are not the actual residual second current. For \(\gamma=\{k\ge m_R\}\cap\mathcal E_R\), write \(I_{A_R}(\gamma)=E_P\sum d_k\gamma_k\chi_k=N_{A_R}(\gamma)+X_{A_R}^{\min}(\gamma)\), with \(0\le N_{A_R}(\gamma)\le\ell\le\delta_R\). The old inequalities yield
\[
 X_{A_R}^{\min}(\gamma)
 \ge b_*-3K\delta_R^\vartheta-(KC_\rho+1)\delta_R
          -e_R-C_t\delta_R^{1-2s}.
 \tag{SRP15}
\]
The original marked record marginal of the hit-restricted measure remains a submeasure of the same actual \(\chi\)-weighted completion. No source normalization is canceled or new source ordering presumed.

## 5. An actual finite-clock localization, and the remaining native gap

The all-real b43 result LC14 applies directly to these actual losses and any score in \([0,1]\): for the pre-answer clock \(\mathcal A_k=\sum_{j<k,j<T}w_R(z_j)\), the mass with \(\mathcal A_k>L\lambda_R\) is at most \(2160/L^2\). Its Early §3 companion pays all loss at or after the first live origin outside \(Q_{MR}\) by \(6C_{\rm CT}/M+2\delta_R\), for fixed \(M\ge4\). These are existing original-prefix/proper-Q results, not a transfer of a future \(P\)-completion into \(Q\).

Let \(\sigma_M=\inf\{k<\nu:|z_k|_\infty>MR\}\), and keep the predictable test
\[
 \gamma_{R,L,M}(k)=1_{\{k\ge m_R,\ k<\sigma_M,\
                  \mathcal A_k\le L\lambda_R,\ \mathcal E_{R,k}\}} .
 \tag{SRP16}
\]
Subtract the two old tails from the first line of SRP14:
\[
 \mathcal H_{A_R}^{\gamma_{R,L,M}}(f)
 \ge b_*-K(3\delta_R^\vartheta+C_\rho\delta_R)-e_R
 -C_t\delta_R^{1-2s}-2160/L^2-6C_{\rm CT}/M-2\delta_R .
 \tag{SRP17}
\]
Equality at the clock threshold is retained. The first spatial-exit prefix is excluded by \(k<\sigma_M\), and its whole later mass was explicitly paid. Before that exit, each earlier origin has weight at least \(e^{-3M^2/2}\). Thus each retained \(k\) also satisfies the already established growing-window bound \(k<\lfloor e^{3M^2/2}L\lambda_R\rfloor+1\). This is an upper localization, not an early-window vanishing estimate or a lower bound on \(k/\lambda_R\).

Choose fixed \(L,M\) so that \(2160/L^2+6C_{\rm CT}/M<b_*/4\). On a stated selected collapse family, sufficiently large scales give \(\mathcal H_{A_R}^{\gamma_{R,L,M}}(f)\ge b_*/2\). Since \(\sum d_k\le1_{A_R}\xi\le K\), the original \(P\)-probability of an alive query satisfying SRP16 and \(A_R\) is at least \(b_*/(2K)\). This is an original-record event, not a probability under the normalized loss law. The same localization and the old \(N\le\ell\) give a positive minimal-hit mass, with one additional \(\delta_R\) in its lower bound.

At such positive-loss prefixes the original source restrictions of FD21–22 remain:
\[
 G_0(x,y)<\delta_R^\zeta,\quad
 g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k)<\delta_R^s
 \ \text{for both feasible answers},\quad
 g_{H_k}(S_{1,k})\le(1+t)\delta_R^s,\quad
 g_{H_k}(S_{1,k}\triangle xy)\le(1+t)\delta_R^{s+\alpha-\vartheta/2}.
 \tag{SRP18}
\]
A zero TV/forced query carries no disagreement mass. The final exponent is not claimed positive for every permitted \(s,\alpha,\vartheta\), and no bound on the reciprocal of either source correlation follows. Small source correlations, substantial response and finite-clock localization do not supply a lower bound on native active energy or on the geometry of a source-conditioned current. In particular SRP16 does not silently include P46's additional two-unqueried-target-ball test: any use of that narrower event must retain its own unpaid charge and all original source/exterior partition factors.

Indeed, on the very same bounded-sector completed measure \(\mathfrak F\), or its normalized auxiliary minimal-hit submeasure, SNC15 still gives
\[
 \int(\ell_\tau+t^2q_\tau)\,d\mathfrak F
       \le\min\{\mathfrak F(1),K\delta_R\}.
 \tag{SRP19}
\]
Every nonnegative legal residual-spin trial remains bounded above by the old \(q_\tau\). A positive lower comparison would obstruct the specified collapse family, but it is not proved here. Fresh spins on the terminal graph do not turn into spins already selected by the current record. Completion weights, the active pool and the actual ordinary graph \(H_\tau\) have not been altered.

## 6. Limits, source status and attribution

All static mark estimates are for the actual infinite critical spin state and full summable Gaussian. They may be justified with finite support and the old free-volume limits at fixed \(R\), then full coefficient tails at that fixed scale; only afterward does \(R\) vary. The dynamic statements use the already established proper infinite-volume NS/CR experiment, not a new passage of discontinuous stopping indicators through an unspecified weak limit. At finite horizons the actual loss/compensator identity is used only for predictable scores. Nonnegative sums pass to full \(\nu\), while \(\sum d_k\le1_A\xi\) is integrable; under \(A_R\) it is bounded by \(K\). Future terminal quantities always remain under actual completed losses. LC's future-score tail bound is pathwise before its prefix-only density change.

The range \(R\in\mathscr E\), large \(R\), small positive \(\delta_R\), and fixed \(\vartheta,\alpha,s,\rho,p\) is essential. The lower bound \(\delta_R\ge c a_R>0\) avoids negative powers of zero at a fixed scale; no uniform positive deficit bound results. A null initial event or zero completed mass requires no division. Repeated marks are retained in SRP2,4,6,8 and the whole-prior row of SRP14; the pre-existing SIE submeasure excludes them by its declared separation test. If a run has no queries it contributes zero. The limits for SRP17 are first on the stated collapse family with fixed \(L,M\), with those constants chosen before that limit; neither H nor an arbitrary SQ intersection is added.

The additional payment is SRP4,8–9,12 and their specified composition with previously reviewed mechanisms. HC owns the four-mark marginal, high-covariance shell argument, magnetic-saturation calibration and whole-history guard implication; SUI owns the weaker envelope on the original SD set; SD owns the existing selector; SIE owns the bounded excess sector established on that same set. TH11 records an earlier distinct route to the old amplitude floor. FD owns the mask, pointwise source-square budget and initial-event charge. SNC-v2, including its one resolved stopping-index scope correction and complete review, owns the old response/lift/completion interface. SSW/CE/LH/CD remain credited through those exact interfaces, and b43 LC/Early own the clock and spatial-tail arguments. No ancestor receives another review vote. We make no exhaustive priority claim.

The author independently formed the selected-envelope shell application and the separated-sector comparison after a bounded b43 intake. Root provided no new proof or repair and receives the new manuscript only after its own independent old-source preparation. Neither the new rates nor b43 are backdated into SNC-v1. All older packets remain byte-preserved. This is a selected-scale retained-prefix payment; the native positive amplitude, an arbitrary prescribed collapse family's intersection with the selector, and the original conformal-limit target remain unproved.
