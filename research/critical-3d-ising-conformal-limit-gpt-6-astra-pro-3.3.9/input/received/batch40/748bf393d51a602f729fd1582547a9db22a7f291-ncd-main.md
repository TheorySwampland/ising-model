# Small-magnetization signs after the original linear curl vanishes

Ising 3.3.1. Sole mathematical author: /root/peer_audit_b. Candidate **NCD-v1**, formed independently after the accepted MGT manuscript and the separately frozen ZMC/GCL source intake. At this author stage there are **0 completed independent reviews** of NCD. Root assigned the remaining original joint covariance/curl interface, or a strictly limited new obstruction to simplifying it, without supplying a formula, parameter, proof or repair.

This note proves a finite **obstruction to a pointwise or positive-part simplification**, rather than a new uniform payment. In the precise finite class of GCL, the already paid linear-curl coefficient can vanish identically while the complete remaining joint integrand, with both damping/covariance terms and every root retained, has positive and negative open regions arbitrarily close to zero physical magnetization. Both regions have positive mass under the same original observation at every positive time. The actual signed remainder in this very example is nevertheless negative at sufficiently small time. Thus this is not a counterexample to GCL24's signed cumulative condition or to the original likelihood bound.

The all-root sign example uses fixed adapted rates that are not proportional to its constant source. A separate rootwise conclusion below does use the original proportional-rate prescription. Neither example is asserted to occur on the homogeneous critical cubic lattice with its prescribed Gaussian source.

## 1. Exact original quantity under examination

Use GCL1–6 and GCL18–21, with the meanings in those sources unchanged. A finite free zero-field pair Ising model has full nonnegative source \(X=\sum_xw_x\sigma_x\), \(F=Gw\), fixed rates \(q_iF_i\le w_i\), \(s_i=\sqrt{q_i}\sigma_i\), \(A=E_0ss^{\mathsf T}\), and full observed-space \(0<\rho=\|A\|_{\rm op}\le1\). Put \(f_k=\sqrt{q_k}F_k\). The original complete sourced-plus-vacuum law is
\[
 Q_k(C)=F_k^{-1}\sum_x w_xW_{xk}(C)
      \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2,
 \qquad Z_U(0)=2^{-|U|}\sum_{\sigma_U}e^{\sum_{e\subset U}J_e\sigma_e}.
 \tag{NCD1}
\]
The two currents in \(W_{xk}\) have the original factorial weights and sources \((\{x\}\triangle\{k\},\varnothing)\); their complete positive-edge union on \(C\) is connected and retains both physical endpoints, also when \(x=k\). Positive-even and higher counts are not replaced by parity support.

Write \(B_C=A-\widetilde{\operatorname{Cov}}_{C^c,0}(s)\), \(M_C=\operatorname{tr}B_C\), \(g(C,D)=\langle B_C,B_D\rangle_{\rm HS}\), and
\[
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
 d\Pi_0(k,C,D)=\frac{4f_k^2g(C,D)}{T_0}\,dQ_k(C)dQ_k(D).
 \tag{NCD2}
\]
The component mean remains inside its square. All matrix/curl labels are ordered physical coordinates, including collisions. The two original component sums and the full root sum are retained.

For \(h_i=\sqrt{q_i}z_i\), set \(\zeta_U(z)=E_{\mu_U}e^{\sum_{i\in U}z_is_i}\), \(R_C=\zeta_{C^c}/\zeta_\Lambda\), \(a_k=E_QR_C^2\), and \(\pi_{k,z}=Q_kR_C^2/a_k\). Complements are always the actual induced models, extended by zero on deleted sites. As in GCL18,
\[
 \begin{gathered}
 \widetilde B_k=E_{\pi_{k,z}}B_C-E_{Q_k}B_C,\quad
 d_C=E_hs-\widetilde E_{C^c,h}s,\quad
 \omega_C=M_C-\|d_C\|^2,\\
 \gamma_k=E_\pi\omega_C,\quad
 K_k(z)=\operatorname{Cov}_\pi(B_C,\omega_C),\quad
 K_k^0=\operatorname{Cov}_{Q_k}(B_C,M_C).
 \end{gathered}
\]
Let \(\Gamma_{k,ij;\ell m}=\operatorname{Cov}_{Q_k}((B_C)_{ij},(B_C)_{\ell m})\), \(\Xi_{k,ij\ell m}=\Gamma_{k,ij;\ell m}-\Gamma_{k,i\ell;jm}\), and \(N_k=\mathcal A_k^E-\Xi_kz\), with \(\mathcal A_k^E\) exactly GCL19. For fixed finite \(\varepsilon\ge0\), define the entire root bracket and its all-root integrand by
\[
 \begin{split}
 H_{k,\varepsilon}(z)
 &=(1+\varepsilon)\|N_k(z)\|^2
   -\gamma_k(z)\|\widetilde B_k(z)\|^2
   -\langle\widetilde B_k(z),K_k(z)-K_k^0\rangle,\\
 \mathscr I_\varepsilon(z)
 &=\frac8{T_0}\sum_k f_k^2a_k(z)^2H_{k,\varepsilon}(z).
 \end{split}
 \tag{NCD3}
\]
The actual observation is \(O_t=ts+B_t^{\rm raw}\) from one original zero-field sample, and
\[
 \mathcal R_{N,\varepsilon}(t)=E_{P_t}\mathscr I_\varepsilon(O_t)
 =2E_{\Pi_0}E_{P_t}\!\left[
       R_C(O_t)^2R_D(O_t)^2\,\frac{H_{k,\varepsilon}(O_t)}{g(C,D)}
                         \right].
 \tag{NCD4}
\]
This is an exact restatement of GCL20, not a new identity claimed as a payment. Its one shared output density is
\[
 p_tR_C^2R_D^2
 =\varphi_t e^{-tq_\Sigma/2}\zeta_{C^c}^{\,2}\zeta_{D^c}^{\,2}\zeta_\Lambda^{-3}
 =e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
Every exterior partition, both \(R^2\)'s, \(a_k^2\), one \(g/T_0\), and the original source mixture are present. No normalized pair tilt becomes the outer law.

## 2. Complete two-spin experiment and vanishing linear curl

Take a single edge with \(\tanh J=r\in(0,1)\), \(w_1=w_2=1\), and both rates positive. Then \(F_1=F_2=F=1+r\). Let \(k\) be a root and \(j\) the other site. There are exactly two possible complete root components:
\[
 C_k^0=\{k\},\quad C_k^1=\{1,2\},\qquad
 Q_k(C_k^0)=1-r,\quad Q_k(C_k^1)=r.
 \tag{NCD5}
\]
Indeed \(Z_\Lambda(0)=\cosh J\), \(Z_{\{j\}}(0)=1\), and the singleton contribution in NCD1 is \(F^{-1}\operatorname{sech}^2J=1-r\). For a direct count check, the repeated-source full-edge weight is \(\cosh^2J-1=\sinh^2J\), while the distinct-source weight is \(\sinh J\cosh J\). Dividing their sum by \(F\cosh^2J\) gives \(r\). These are sums of all allowed factorial counts, including the second current. The same probabilities are the earlier RNI25 calibration; they are credited there.

Write \(e_{jj}\) for the one-entry diagonal matrix. The two marks are \(A-q_je_{jj}\) and \(A\), so, with \(v_0=r(1-r)>0\),
\[
 \bar B_k=A-(1-r)q_je_{jj},\qquad
 \Gamma_k=v_0q_j^2(e_{jj}\otimes e_{jj}),\qquad
 \Xi_k=0,\quad
 \chi_\Xi=\frac8{T_0}\sum_kf_k^2\|\Xi_k\|^2=0.
 \tag{NCD6}
\]
The last equality holds for both roots: the only nonzero four-label entry of \(\Gamma_k\) has all four labels equal to \(j\), and survives the interchange defining \(\Xi_k\) unchanged. Neither \(\Gamma_k\) nor \(K_k^0\) vanishes. Thus this result does not exclude bounds using those nonzero initial quantities in addition to \(\chi_\Xi\).

All pairs have \(g(C,D)\ge q_k^2>0\). Directly taking the norm of each \(\bar B_k\) gives
\[
 T_0=4F^2\{q_1^3+q_2^3+3r^2q_1q_2(q_1+q_2)\}>0.
 \tag{NCD7}
\]
In particular this is not a zero-source, zero-root-weight or zero-Gram construction.

## 3. Exact variable mark, nonlinear curl and full bracket

Let \(x=h_1\), \(y=h_2\), \(T_i=\tanh h_i\), and
\[
 \zeta=\cosh x\cosh y+r\sinh x\sinh y,\quad
 \mu_1=\frac{T_1+rT_2}{1+rT_1T_2},\quad
 \mu_2=\frac{T_2+rT_1}{1+rT_1T_2}.
 \tag{NCD8}
\]
Here \(\mu_i\) is the physical mean in the full graph. The true complement \(\{j\}\) has mean \(T_j\); it is not retuned when \(k\) is deleted.

For root \(k\), put \(V_k=r+(1-r)\cosh^2h_j\), and let \(\beta_k\) be the normalized weight of the full component. Exact summation gives
\[
 \begin{gathered}
 R_{C_k^0}=\cosh h_j/\zeta,\quad R_{C_k^1}=1/\zeta,\quad
 a_k=V_k/\zeta^2,\quad \beta_k=r/V_k,\\
 \delta_k=\beta_k-r=-\frac{v_0T_j^2}{1-rT_j^2},\qquad
 v_k=\beta_k(1-\beta_k)
      =\frac{v_0(1-T_j^2)}{(1-rT_j^2)^2},\qquad
 \widetilde B_k=q_j\delta_ke_{jj}.
 \end{gathered}
 \tag{NCD9}
\]
All denominators are positive. One can check \(0<a_k\le1\) here directly: minimization over \(h_k\) gives \(\zeta^2\ge\cosh^2h_j-r^2\sinh^2h_j\), and this lower bound minus \(V_k\) is \(r(1-r)(\cosh^2h_j-1)\ge0\).

Define \(\vartheta_j=1-2\mu_jT_j+T_j^2\). The two deletion scores have the same \(k\)-coordinate \(\sqrt{q_k}\mu_k\); their \(j\)-coordinates are respectively \(\sqrt{q_j}(\mu_j-T_j)\) and \(\sqrt{q_j}\mu_j\). Consequently
\[
 \begin{gathered}
 \gamma_k=q_k(1-\mu_k^2)
       +q_j\{1-\mu_j^2-(1-\beta_k)\vartheta_j\},\\
 K_k=q_j^2v_k\vartheta_je_{jj},\qquad
 K_k^0=q_j^2v_0e_{jj},\\
 (N_k)_{jjk}=q_j\delta_k\sqrt{q_k}\mu_k,\qquad
 (N_k)_{jkj}=-(N_k)_{jjk},\qquad
 \|N_k\|^2=2q_kq_j^2\delta_k^2\mu_k^2 .
 \end{gathered}
 \tag{NCD10}
\]
All other ordered entries of \(N_k\) vanish. To verify the curl statement without dropping a covariance, \(\operatorname{Cov}_\pi(B_C,(d_C)_k)=0\), whereas \(\operatorname{Cov}_\pi(B_C,(d_C)_j)=q_j^{3/2}v_kT_je_{jj}\). The latter cancels in the only curl entries with both derivative labels \(j\). In the entries \(jjk,jkj\), GCL19 therefore gives exactly NCD10. Since \(\Xi_k=0\), this is the full nonlinear \(N_k=\mathcal A_k^E\).

Substitution into the complete NCD3 bracket, including both non-curl terms, gives the exact formula
\[
 H_{k,\varepsilon}
 =q_j^2\delta_k^2\{2(1+\varepsilon)q_k\mu_k^2-\gamma_k\}
       -q_j^3\delta_k(v_k\vartheta_j-v_0).
 \tag{NCD11}
\]
The field-dependent covariance term has not been estimated separately or assigned a sign.

## 4. A positive and a negative small-magnetization region after every root is summed

Fix the following one finite member of the GCL class:
\[
 r=\tfrac12,\qquad q_1=\tfrac1{128},\qquad q_2=\tfrac12,\qquad
 \lambda=q_1/q_2=\tfrac1{64},\qquad w_1=w_2=1.
 \tag{NCD12}
\]
Here \(q_iF_i\le1\) for both coordinates. Also \(\rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le(\max q_i)\|G\|_{\rm op}=3/4\). The full source and both observed coordinates are retained. These are fixed admissible rates, not a change of rate during an estimate. They are **not** the common proportional rates for this constant source. In this instance \(T_0=2387385/2097152\), by NCD7.

All the exact functions in NCD8–11 are analytic near zero and even under simultaneous field reversal, except for the odd means/curls. Their leading terms give, for either root and fixed finite \(\varepsilon\),
\[
 a_k^2H_{k,\varepsilon}
 =-v_0^2q_j^2\{[q_k+(2-r)q_j]h_j^4
                         +2rq_jh_kh_j^3\}+O_{\rm model,\varepsilon}(\|h\|^6).
 \tag{NCD13}
\]
For a complete coefficient check, \(\delta_k=-v_0h_j^2+O(\|h\|^4)\), \(\mu_j=h_j+rh_k+O(\|h\|^3)\), \(\gamma_k(0)=q_k+rq_j\), and
\[
 v_k\vartheta_j-v_0=-2v_0\{(1-r)h_j^2+rh_kh_j\}+O(\|h\|^4).
\]
The curl square first has degree six, and \(a_k^2=1+O(\|h\|^2)\). These facts prove NCD13 with its stated remainder by finite analytic Taylor's theorem. No observation-time or volume-uniform remainder is asserted.

For \(r=1/2\), put \(C_*=(8F^2/T_0)v_0^2q_1q_2^3>0\). Summing **both** roots with their original \(f_k^2\) before taking a sign gives
\[
 \mathscr I_\varepsilon(h)
 =-C_*\{(\lambda+\tfrac32)y^4+xy^3
          +\lambda[(1+\tfrac32\lambda)x^4+\lambda x^3y]\}
          +O_{\rm model,\varepsilon}(\|h\|^6).
 \tag{NCD14}
\]
Here \(\mathscr I_\varepsilon(h)\) abbreviates \(\mathscr I_\varepsilon(z)\) at \(z_i=h_i/\sqrt{q_i}\). In NCD12, \(C_*=256/265265\). Along \(h=(-2u,u)\), the brace divided by \(u^4\) is \(-1/2+17\lambda+16\lambda^2=-59/256\); along \(h=(0,u)\) it is \(\lambda+3/2=97/64\). Thus
\[
 \boxed{\quad
 \lim_{u\to0}\frac{\mathscr I_\varepsilon(-2u,u)}{u^4}
       =\frac{59}{265265}>0,\qquad
 \lim_{u\to0}\frac{\mathscr I_\varepsilon(0,u)}{u^4}
       =-\frac{388}{265265}<0 .
 \quad}
 \tag{NCD15}
\]
This includes \(\varepsilon=0\), when GCL21 gives the exact remainder \(\mathcal R_{\Delta K}=\mathcal R_{N,0}\), because the linear and cross terms are identically zero. The positive sign is not created by Young's extra \(\varepsilon\|N\|^2\).

These limits imply actual signs on open sets, rather than just nonzero formal coefficients: for each fixed \(\varepsilon\) sufficiently small nonzero \(u\) has the displayed strict sign; continuity then supplies a neighborhood. On the positive ray the physical means can also be checked exactly. Writing \(Y=\tanh u\), one obtains \(\mu_1=-3Y/2+Y^3/2\), \(\mu_2=Y^3\), and the singleton means are \(\tanh(-2u)\) and \(Y\). All go to zero. Moreover NCD10 gives a nonzero nonlinear curl there. Define the scalar \(\mathscr C_N(h)=(8/T_0)\sum_kf_k^2a_k(h)^2\|N_k(h)\|^2\), with the same change from observation to physical coordinates as in NCD14. Then
\[
 \lim_{u\to0}\frac{\mathscr C_N(-2u,u)}{u^6}
       =\frac{18}{265265}>0.
 \tag{NCD16}
\]
The second root contributes only order \(u^{10}\) to this curl norm because \(\mu_2=Y^3\). This is a field limit for one finite model, not a scale-uniform time estimate.

## 5. Actual joint positive parts inside the small-magnetization set

For any \(\eta>0\), let \(\mathcal G_\eta\) require that every physical mean in each of the actual induced models \(\Lambda,\{1\},\{2\},\varnothing\) have magnitude less than \(\eta\). This is a measurable subset of the existing output space, with no conditioning or alteration of its law. It is contained in the small-magnetization event for **every** true pair \(C,D\). It contains a neighborhood of zero.

NCD15–16 and continuity provide bounded open sets \(V_+,V_-\subset\mathcal G_\eta\) on which respectively \(\mathscr I_\varepsilon>0\) and \(\mathscr I_\varepsilon<0\), with a nonzero nonlinear curl on a possibly smaller \(V_+\). The original density
\[
 p_t(z)=\varphi_t(z)e^{-t(q_1+q_2)/2}\zeta(z)>0
\]
is strictly positive everywhere for each \(t>0\). All brackets are bounded in this fixed model: the scores/means and \(\beta_k\) are bounded, \(\Xi_k=0\), and \(a_k\le1\). Consequently, with \(b_+=\max(b,0)\) and \(b_-=\max(-b,0)\),
\[
 \begin{gathered}
 0<E_{P_t}[\mathbf1_{\mathcal G_\eta}(\mathscr I_\varepsilon)_+]<\infty,\qquad
 0<E_{P_t}[\mathbf1_{\mathcal G_\eta}(\mathscr I_\varepsilon)_-]<\infty,\\
 0<\frac8{T_0}\sum_k f_k^2
       E_{P_t}[\mathbf1_{\mathcal G_\eta}a_k^2\|N_k\|^2]<\infty
 \quad\text{for every }t>0.
 \end{gathered}
 \tag{NCD17}
\]
For example choose a closed ball inside \(V_+\) on which \(\mathscr I_\varepsilon\ge c_\eta>0\), and let \(L_\eta\) bound its observation-coordinate norm. Since \(\zeta\ge1\), its contribution is at least
\[
 \frac{c_\eta\,|V|}{2\pi t}
       \exp\{-t(q_1+q_2)/2-L_\eta^2/(2t)\}>0.
\]
The ball and constants may depend on the fixed model, \(\eta,\varepsilon\). This is no lower mass estimate uniform in a growing spatial scale. Integrating NCD17 over any \(0<t<T<\infty\) gives strictly positive finite cumulative positive and negative parts. Positivity of an integrand's positive part does not decide the sign of its integral.

The original pair weights are also retained in this diagnostic. Pointwise Jensen for the positive part of the finite sum in NCD4 gives
\[
 E_{P_t}[\mathbf1_{\mathcal G_\eta}(\mathscr I_\varepsilon)_+]
 \le 2E_{\Pi_0}E_{P_t}\!\left[
       \mathbf1_{\mathcal G_\eta}R_C^2R_D^2
                         (H_{k,\varepsilon}/g)_+\right].
\]
Thus it is also impossible to discard the pair/root positive part as zero. This inequality is not an equality replacing the original signed sum, and is not used to pay a fee.

## 6. Two scope checks prevent a false original-fee conclusion

**The actual signed small-time average has the opposite sign.** For the same finite model and every fixed finite \(\varepsilon\), the unchanged physical observation has
\(h_i(t)=q_it\,\sigma_i+\sqrt{q_it}\,Z_i\), with one correlated Ising sample and independent standard Gaussian coordinates. NCD13 therefore yields
\[
 \lim_{t\downarrow0}\frac{\mathcal R_{N,\varepsilon}(t)}{t^2}
 =-\frac{24v_0^2}{T_0}\left[
 f_1^2q_2^4\{q_1+(2-r)q_2\}
 +f_2^2q_1^4\{q_2+(2-r)q_1\}\right]<0.
 \tag{NCD18}
\]
Indeed the scaled fourth moments converge to \(3q_i^2\), and both mixed cubic-linear terms have zero leading expectation under the independent Gaussian coordinates. The original spin drift is of order \(t\); it has not been removed from the experiment. On a fixed field ball, the NCD13 remainder is bounded by a constant times \(\|h\|^6\); outside, bounded brackets and the actual Gaussian-mixture tail give \(o(t^2)\). This justifies the limit. The same limit holds after multiplication by \(\mathbf1_{\mathcal G_\eta}\) for any fixed \(\eta>0\), because its complement stays outside some fixed ball about zero. Hence the signed remainder and its cumulative integral are negative for sufficiently small positive times in this example. No uniform time interval in a model family is deduced.

**A conclusion within the proportional-rate subclass is rootwise, not the all-root claim above.** Retain \(r=1/2,w_1=w_2=1\), but define a separate original experiment with \(q_1=q_2=2/3=w_i/\max F\), exactly RNI25's prescription. NCD5–11 still apply and \(\chi_\Xi=0\). For root \(1\), along \(h=(-3u,u)\), NCD13 gives
\[
 \lim_{u\to0}a_1^2H_{1,\varepsilon}(-3u,u)/u^4=q^3/32>0.
\]
All full and deleted physical means again tend to zero. The positive original weight of this root and of all its pairs, and the positive actual density, imply a strictly positive **rootwise** joint positive-part contribution inside every \(\mathcal G_\eta\), at every positive time. This does not assert that its all-root pointwise sum is positive on the same set: the other root is retained and may offset it. The all-root sign assertion NCD15 uses precisely the different admissible fixed rates NCD12. No source-proportional or Gaussian critical rate conclusion is obtained by moving between these two experiments.

## 7. What has been excluded, and what remains unpaid

NCD6 and NCD15–17 exclude the following shortcuts on the full GCL finite class, even arbitrarily near zero physical magnetization: a pointwise nonpositive sign for the entire GCL20 bracket after the original root sum; a pointwise bound of that positive part solely by a finite multiple of \(\chi_\Xi\); and a corresponding bound for its actual positive-part expectation or positive-part time integral solely by a finite coefficient times \(\chi_\Xi\mathcal L\). They also exclude replacing the nonlinear-curl norm by zero merely because its fixed linear coefficient vanishes. These are the exact limited new claims.

They do **not** exclude an estimate using the nonzero fixed covariance fee, other initial tensor budgets, or a cancellation in the original signed average. In particular GCL24 asks for a common signed cumulative upper bound for every terminal time with \(T\rho<1/4\); it does not ask for any of the false positive-part bounds just tested. NCD18 makes the distinction concrete. The old forest whole-likelihood bound is compatible with every conclusion here. No actual positive-time divergence, failure of the GCL24 condition, or general critical-class obstruction is proved.

MGT's actual estimate pays the large-magnetization part only under its written hypotheses and scale order. It supplies no rule setting the complement's joint bracket to zero or to a favorable sign. This finite note supplies no lower probability uniform as \(\eta\) shrinks with a spatial scale, no same-scale Gaussian critical construction of NCD12, and no all-real critical passage. The remaining task is still the full original signed field-dependent covariance/nonlinear-curl cumulative fee, with its true \(a^2\), \(g/T_0\), both component laws and shared \(p^{-3}\) output. Moving tensors, original positive response/amplitude, and the non-Gaussian conformal full-limit target remain **OPEN**.

## 8. Source and formation boundary

The operative definitions and previous payments are the fixed-ref GCL1–25, ZMC and their complete reviews/actual receptions at public commit ec9fb1b2b71308030761029bf08154f1f190d4fd. I personally read all six ZMC/GCL bodies in the earlier frozen source-only intake; in this task I freshly reread all 285 LF of GCL. Those old reports are not new NCD review votes. I also freshly fetched, byte-verified and fully read RNI main 401 LF, full review 404 LF, actual reception 105 LF, and VMA main 293 LF, full review 402 LF, actual reception 104 LF. The original two-spin law/partition and prior PSD calibration are credited to RNI25–26; the residual decomposition, fixed covariance payment and linear payment remain VMA/ZMC/GCL's.

For bounded overlap I freshly read LME main 183 LF and LSN main 264 LF at the same fixed commit. Their separate reviews/receptions were not read in this task and their theorem proofs are not NCD premises. LME's moving-entry obstruction concerns a deleted leaf and an initial zero matrix entry; LSN separates pointwise norm growth from an actual single-component norm payment. Neither checked main contains NCD6/NCD11–18's centered-curl degeneracy and full-root signed bracket calculation. RNI's two-spin example concerns positive-time PSD and expressly leaves the variable bracket. This is a limited source comparison, not a claim of global priority. A later directory metadata check at cf09d8c9e46da446d1a0f46d942821e50f7dd16e found the same 230 and 409 work entries and blob identities in units 3.3.9 and 3.3.5; that metadata comparison is not a reading of every file.

After the first complete draft was written and self-read, root supplied only the public locator for peer 3.3.9 batch 35 at 757b0787ce5b943835913dc1c9f4800e13d64ad9. I then freshly read the batch report 142 LF, JVO main/full review/actual acceptance 217/265/77 LF, and CCS main/full review/actual acceptance 167/205/82 LF, with exact remote bytes verified. An aggregate display cut part of a JVO review/acceptance return; separate complete returns repaired that gap, and CCS main was also separately reread. No missing display range is counted as read.

JVO concerns the actual full-root positive conditional matrix-variance contraction and its inverse-\(g\) form. Its canonical Curie–Weiss sequence has unbounded initial variance and admits model-dependent positive times; it proves no fixed-time or signed-curl divergence. CCS pays a directional/operator score-covariance bound and a varying-test multiplier, while retaining the conditional matrix variance/energy and signed contractions. These later results neither contain nor require NCD's exact zero-\(\Xi\), two-spin full-bracket sign calculation. They are bounded comparison inputs, not premises of NCD5–18. CCS's further splitting and its already paid subterms retain their credit; this note does not claim those subterms unpaid or contradict their accepted inequalities. Their cited RSM/other ancestors and the batch report's FLE/BCX results were not freshly read as complete proof chains here and are not adopted from titles or summaries.

I formed the NCD algebra analytically. No other agent supplied its formulas, choices of parameters or repair. My earlier MGT authorship and multiple earlier source-author/reviewer roles are not represented as independence from those ancestors. A new noncontributor must review NCD itself after this author's complete self-read and freeze. No mathematical code, CAS, numerical scan, enumeration, simulation or received script ran. Tools served only source reading and new scratch text/JSON/hash administration. All older frozen objects, canonical/peer/shared paths, and remote/Forum objects remain unchanged; AGENTS2 was not read.
