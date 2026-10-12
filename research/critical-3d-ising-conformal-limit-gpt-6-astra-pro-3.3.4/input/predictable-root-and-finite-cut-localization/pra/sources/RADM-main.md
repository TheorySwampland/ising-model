# Original-P root clock and fractional attachment-density moments

Ising 3.3.4. **RADM-v1 author candidate, pending a separate complete independent nonauthor review.** Author of the new proof: /root/explore_occupation. The parent /root assigned a bounded post-OPRM question and received a status message, but supplied no step of this candidate's proof. Its earlier contributions to AGO, AD2 and OPRM remain credited to those sources. No PRT or root-moment-response-synthesis draft was accessed. Original problem **OPEN**.

The new result concerns the actual attachment completion density. A fractional-power reduction, the already proved coarse physical projection, and the pathwise original-P query-origin containment give a joint root-clock bound. Applying the newly reviewed original-P root moments then gives, on the exact record family E_(5/4), an L^(3/2)(P) cost of order lambda_R^(1/3), uniformly over each admitted finite cap. The actual density tail above H lambda_R is paid at order H^(-1/2). These statements retain the physical hit score. They do not bound raw CCL occupation, remove spatial escape, or prove that lambda_R times the original hit probability tends to zero.

## 1. Original probability, complete roots and exact supported density

Use the prescribed critical free zero-field nearest-neighbor Ising state on Z³, with every fixed real R>=1. Put
\[
 w_z=e^{-|z|_2^2/(2R^2)},\qquad
 F_R(u)=\sum_vw_vG_{uv},\qquad
 \lambda=F_R(0),\qquad
 V=\sum_{u,v}w_uw_vG_{uv}>0 .
 \tag{RAD1}
\]
The complete original probability is exactly
\[
 P_R(dU,dn_1,dn_2)
 =\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing}(dn_1,dn_2),
 \qquad \pi_R(a,b)=w_aw_bG_{ab}/V,\quad U=(a,b,x,y).
 \tag{RAD2}
\]
All four physical labels remain ordered, including repetitions; only boundaries use XOR. The second pair is an independent original target pair, not a new current source. Let K=K_a union K_b be the union of the root components of the complete positive support of n_1+n_2, including positive even counts and root singletons. Set
\[
 W_K(f)=\sum_{z\in K}f(z),\qquad
 Z_K=W_K(w)/\lambda .
 \tag{RAD3}
\]
The union counts a shared component once. The new root/clock argument does not use equality of the two root components; the later ordinary hit bound retains AGO's adopted construction scope. At fixed R, W_K(w)<=sum_z w_z<infinity even if an unweighted component is infinite. OPRM uses precisely RAD2 and this Z_K.

Keep the actual NS rule, its pre-target-separation stop T, the original permitted nu<=T, its initial event A, every retained/far mask, and any admitted finite cap Lambda. The separating answer is excluded. In AGO's capped construction,
\[
 \begin{gathered}
 Z_0=1_A\min\{\xi,\Lambda\},\qquad
 \xi=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}G_{xy}},\qquad
 0\le L_{k+1}\le L_k\le1_A\xi,\\
 h_k=1_{\{k<\nu\}}(L_k-L_{k+1}),\qquad
 h_k^+=1_{\mathscr I_+}h_k,\qquad
 \sum_kh_k^+\le\sum_kh_k\le Z_0\le\xi .
 \end{gathered}
 \tag{RAD4}
\]
LC-v2 supplies the nonincreasing alive construction and its corrected stopped-density scope; AGO3 supplies the actual truncated loss budget and supported-loss convention. The proof uses L_k<=xi and sum h^+<=Z_0 separately; it does not identify L_0 with Z_0 or assume L_k<=Z_0 merely from a loss cap. Excluded fee nodes can have a positive h_k. Only their h_k^+ is zero. No comparison with an evolving likelihood after nu is used here.

On each supported actual heavy first answer let
\[
 a_k=m_k\omega_k/\varpi_k,\qquad
 \rho_k=(1-r_k)\omega_k/\varpi_k\in[0,1],\qquad 0\le m_k\le1 .
 \tag{RAD5}
\]
Here m_k is the original scalar mask/factor from CCL/AGO; varpi_k is the original remaining attachment/test normalizer, with its actual post-heavy first source unchanged. The original physical test fraction is t_k=mathfrak t_k(n_1|D_k)=P_(D_k)^(C_k)(B^+ intersect T_L | n_1) in [0,1]. Here C_k is only the existing auxiliary test source; it is not the actual second-current source. All source-null or excluded divisions are assigned zero before division. These are the same coefficients as AGO7, AGO24 and AD2.1–3. For an original pre-color completed score 0<=F_k<=1 define
\[
 j_F=\sum_{k<\nu}h_k^+a_kt_kF_k,\qquad
 E_Pj_F=\mathcal C(F)\le J_{0,R}^{\rm FJA}\le3 .
 \tag{RAD6}
\]
F may depend on unread original currents and future ordinary completion. It may not depend on a later appended physical coloring or noise. It need not be predictable. The factor m occurs once in RAD6, inside a; the heavy probability is already included in the actual P mixture, and the actual second source and all queried magnitudes are retained.

## 2. The two pathwise/projection inputs and their domains

First, AGO8 gives the following pointwise cancellation on the actual completed sample:
\[
 h_k^+a_k
 =1_{\mathscr I_+}1_{\{\eta_{1,k}=\eta_k\}}
    L_kq_{{\rm op},k}m_k\rho_k
 \le L_k\le\xi\qquad(k<\nu).
 \tag{RAD7}
\]
It cancels one factor 1-r and does not assert a<=1 or t a<=1. The zero conventions extend it to every unused branch.

Second, let G_k^(2,q1) be AGO4's actual coarse field: it contains the full actual second current and all queried first-current counts including the current edge, and excludes unread first counts. The conditional unread first law is alpha_k=P_(D_k)^(A_k), with its actual post-heavy first source. For C's physical density,
\[
 d_{C,k}=\omega_kt_k/\varpi_k,\qquad
 \bar d_{C,k}=E_{\alpha_k}d_{C,k}\le1 .
 \tag{RAD8}
\]
AGO5 and monotone truncation therefore give, for every nonnegative coarse measurable score phi_k and a finite index horizon N,
\[
 \mathcal C(1_{\{k<N\}}\phi)
 =E_P\sum_{k<\nu\wedge N}h_k^+m_k\bar d_{C,k}\phi_k
 \le E_P\sum_{k<\nu\wedge N}h_k^+\phi_k .
 \tag{RAD9}
\]
For an unbounded phi first use min(n,phi), then increase n. In particular Z_0, a_k and the original query origin z_k are permitted coefficients. This projection integrates the true t together with the remaining denominator. It does not bound the unaveraged d_C by one. The individual coarse fields need not form a filtration: the identity is disintegrated separately at each actual history and then restored under the same P. Auxiliary test currents do not replace the physical second current.

Finally, the original NS genealogy puts every permitted query origin z_k in K. Each edge is queried once; degree Delta=6 bounds the number of times a site can be an origin. Consequently, for any deterministic nonnegative f and every N,
\[
 Q_{f,N}:=\sum_{k<\nu\wedge N}f(z_k)
 \le\Delta W_K(f),\qquad
 \sum_{k<\nu\wedge N}h_k^+a_kf(z_k)\le \xi Q_{f,N} .
 \tag{RAD10}
\]
The second inequality is RAD7. For the first, the old queried edges odd in either color form components rooted at a or b. A noninitial nominal source is incident to such an old edge; every query origin is in this rooted genealogy, including before a double-zero answer. Restoring all queried positive first counts and the full actual second current embeds the genealogy in the same completed n_1+n_2. Thus each origin belongs to the root union, and incidence gives RAD10. This is the deterministic OQ/NS containment already used and checked in AGO23 and LC12; we are not adopting a proper-Q root moment. Forced no-loss queries can enlarge Q_(f,N) but do not invalidate this upper bound.

## 3. Fractional density theorem with a genuine joint original-P cost

**Theorem.** Fix 1<q<=2 and a deterministic f:Z³->[0,infinity). Suppose the completed score in RAD6 satisfies
\[
 F_k^q\le f(z_k)^{q-1}\quad\text{at every included index}.
 \tag{RAD11}
\]
Then, with extended nonnegative expectations allowed,
\[
 \boxed{\quad
 E_Pj_F^q
 \le\Delta^{q-1}E_P[Z_0\xi^{q-1}W_K(f)^{q-1}]
 \le\Delta^{q-1}E_P[\xi^q W_K(f)^{q-1}].
 \quad}
 \tag{RAD12}
\]
On Z_0=0 the integrand with Z_0 is defined to be zero. A finite right side proves that j_F is finite almost surely and belongs to the stated L^q(P). No independence between the initial marks, root components, stopped histories and hit score is assumed.

Here is the complete argument. Work first with j_(F,N) and the same finite index set k<nu wedge N. Write gamma_k=h_k^+t_k. If sum gamma_k=0, j_(F,N)=0. Otherwise weighted convexity, followed by sum gamma<=Z_0 and RAD11, gives
\[
 \begin{split}
 j_{F,N}^{\,q}
 &\le\left(\sum_k\gamma_k\right)^{q-1}
          \sum_k\gamma_ka_k^qF_k^q\\
 &\le Z_0^{q-1}\sum_{k<\nu\wedge N}
             h_k^+a_k^qt_k f(z_k)^{q-1} .
 \end{split}
 \tag{RAD13}
\]
The hit score has not been dropped. Taking expectation of the last sum is exactly
\[
 \mathcal C\!\left(1_{\{k<N\}}
       Z_0^{q-1}a_k^{q-1}f(z_k)^{q-1}\right).
 \tag{RAD14}
\]
Its score is coarse measurable. Nonnegative truncation and RAD9 bound RAD14 by
\[
 E_P\left[Z_0^{q-1}\sum_{k<\nu\wedge N}
                  h_k^+(a_k f(z_k))^{q-1}\right] .
 \tag{RAD15}
\]
In RAD14 the density contains one m and the score contributes m^(q-1), hence a total m^q before the legitimate projection bound. At q=2 this is exactly the two allocation factors of AD2's squared cost. No extra heavy probability, m or loss factor is inserted.

Put H_N=sum_(k<nu wedge N) h_k^+. For 1<q<2, weighted concavity/Hölder on this finite list gives
\[
 \sum_{k<\nu\wedge N}h_k^+(a_k f(z_k))^{q-1}
 \le H_N^{2-q}
       \left(\sum_{k<\nu\wedge N}h_k^+a_k f(z_k)\right)^{q-1} .
 \tag{RAD16}
\]
The all-zero list is treated separately. At q=2 the same statement is the identity without the H_N factor. Since H_N<=Z_0, RAD15 is at most
\[
 E_P\left[Z_0
       \left(\sum_{k<\nu\wedge N}h_k^+a_kf(z_k)\right)^{q-1}\right]
 \le E_P[Z_0\xi^{q-1}Q_{f,N}^{q-1}]
 \le\Delta^{q-1}E_P[Z_0\xi^{q-1}W_K(f)^{q-1}] .
 \tag{RAD17}
\]
Use RAD10 for the two last steps. Increase N and apply monotone convergence to j_(F,N)^q; the bound is independent of N. This proves RAD12. Every operation took place under the original P. The completed root mass appears only as a pointwise upper bound after the unread-first projection. It was never held fixed through that projection, and no moment conditioned on a rare history was inferred.

## 4. Gaussian envelope and the newly available original-P moments

Let alpha=1-1/q. For f=w, RAD11 permits 0<=F_k<=w_(z_k)^alpha; in particular it permits the previously used envelope F_k<=sqrt(w_(z_k)), because q<=2 and 0<w<=1. Formula RAD12 becomes
\[
 \boxed{\quad
 E_Pj_F^q\le (\Delta\lambda)^{q-1}M_q(R),\qquad
 \|j_F\|_{L^q(P)}\le(\Delta\lambda)^\alpha M_q(R)^{1/q},\quad
 M_q(R):=E_P[\xi^qZ_K^{q-1}] .
 \quad}
 \tag{RAD18}
\]
The joint quantity is explicit. There is no product of its two means and no redefinition of W_K as a uniformly bounded unnormalized mass.

Retain GRC/OPRM's exact strict record family. For one fixed 0<eta<3/2, set
\[
 \Xi(R)=\sum_z e^{-|z|_2^2/(4R^2)}G_{0z},\quad
 s_j=\log_2\Xi(2^j),\quad
 E_\eta=\bigcup_{\substack{j\ge1:\ s_j-\eta j>
                 \max_{0\le i<j}(s_i-\eta i)}}[2^j,2^{j+1}) .
 \tag{RAD19}
\]
OPRM28–32, with its complete review, give original-P root moments and the original-mark moments on this same family. Choose fixed s,r with
\[
 1<s<\frac3{3-\eta},\qquad
 1\le r<2+\frac{2\eta}{3-2\eta},\qquad
 \frac qs+\frac{q-1}{r}\le1 .
 \tag{RAD20}
\]
Then the already proved joint-moment interface OPRM32 gives
\[
 M_q(R)\le
   (E_P\xi^s)^{q/s}(E_PZ_K^r)^{(q-1)/r}
 \le C_{\eta,s,r,q}<\infty\qquad(R\in E_\eta).
 \tag{RAD21}
\]
Any slack is filled by the constant-one factor. It is ordinary Hölder under precisely RAD2, not a new theorem about independent variables. The substantive new transfer is RAD13–17, which connects this joint root moment to the actual completion density. The permitted q condition can equivalently be written q<=s(r+1)/(s+r), together with 1<q<=2. All input endpoints in RAD20 stay strict and all parameters are fixed before R varies. Positive logarithmic density of E_eta does not establish intersection with an independently prescribed deficit-collapse family or an all-real bound.

A concrete useful choice is
\[
 \eta=5/4,\quad s=5/3<12/7,\quad r=6<7,\quad q=3/2,
 \qquad \frac qs+\frac{q-1}{r}=\frac9{10}+\frac1{12}=\frac{59}{60}<1 .
 \tag{RAD22}
\]
OPRM proves the sixth root moment on this family, using its fixed n=27 cycle argument. GRC's same family has lower logarithmic density at least 1/21. Define finite constants
\[
 C_\xi=\sup_{R\in E_{5/4}}E_P\xi^{5/3},\qquad
 C_K=\sup_{R\in E_{5/4}}E_PZ_K^6,\qquad
 M=C_\xi^{9/10}C_K^{1/12} .
 \tag{RAD23}
\]
For every admitted finite-cap construction and every 0<=F_k<=w_(z_k)^(1/3),
\[
 \boxed{\qquad
 E_Pj_F^{3/2}\le\sqrt{\Delta\lambda}\,M,\qquad
 \|j_F\|_{3/2}\le(\Delta\lambda)^{1/3}M^{2/3}
 =\Delta^{1/3}C_\xi^{3/5}C_K^{1/18}\lambda^{1/3} .
 \qquad}
 \tag{RAD24}
\]
The bound is uniform over those constructions because Z_0<=xi; it does not construct an infinite-cap process or exchange a cap limit with nu. Appending an actual probability coloring kernel later preserves these pre-color norms, as already checked in AD2. No q>2 conclusion or uniform unscaled density norm is asserted.

## 5. Paid density tail and the actual hit balance

For any finite M_q(R), elementary truncation of the actual completed density gives
\[
 E_P[j_F1_{\{j_F>B\}}]
 \le B^{1-q}E_Pj_F^q
 \le\Delta^{q-1}M_q(R)(\lambda/B)^{q-1}\qquad(B>0).
 \tag{RAD25}
\]
In particular, on E_(5/4),
\[
 \boxed{\quad
 \sup_{\substack{R\in E_{5/4},\ \Lambda<\infty\ \text{admitted}}}
 E_P[j_F1_{\{j_F>H\lambda_R\}}]
 \le\sqrt{\Delta}\,M H^{-1/2}\qquad(H>0),
 \quad 0\le F_k\le w_R(z_k)^{1/3} .
 \quad}
 \tag{RAD26}
\]
This is a real tail bound for the selected attachment mass, with a threshold growing at its explicit lambda scale. It is not uniform integrability of the unscaled j_F as a fixed cutoff B tends to infinity over all R, and it is not a fixed bounded-density hypothesis for another theorem.

Keep AGO23's actual support, on the same completed sample. Here L>=0 is the original integer target radius, X_R=sum_z w_z sigma_z, and delta_R=(3V²-E X_R⁴)/(2V²):
\[
 t_k\le1_{\mathsf H_L},\qquad
 \mathsf H_L=\{K\cap[Q_L(x)\cup Q_L(y)]\ne\varnothing\},\qquad
 P_R(\mathsf H_L)\le b_R(L)
 :=\min\{1,16(2L+3)^3\delta_R\} .
 \tag{RAD27}
\]
The support uses the actual post-heavy source, its old root genealogy and the restored heavy edge; its finite path is in the physical unread first current. It does not identify an auxiliary root or test union with K. Thus j_F=0 outside H_L. Event Hölder in the final original P integral yields
\[
 \mathcal C(F)\le
 \min\left\{3,\ (\Delta\lambda)^\alpha M_q(R)^{1/q}
                          P_R(\mathsf H_L)^\alpha\right\} .
 \tag{RAD28}
\]
No actual hit event is passed through RAD9 or to proper Q. The joint moment has already been bounded in the same probability before this final inequality is used.

For a local query-origin envelope F_k<=1_(|z_k|_2<=uR), take f=e^(u²/2) w in RAD11; inside that region f>=1. The same argument therefore gives, on E_(5/4),
\[
 \boxed{\quad
 \mathcal C(F)\le
 \min\{3,\ [\Delta e^{u^2/2}\lambda_RP_R(\mathsf H_L)]^{1/3}M^{2/3}\}
 \le\min\{3,\ [\Delta e^{u^2/2}\lambda_Rb_R(L)]^{1/3}M^{2/3}\} .
 \quad}
 \tag{RAD29}
\]
Any original completed restriction may be included in F. A sufficient balance for this spatial sector to vanish is e^(u_R²/2) lambda_R b_R(L_R)->0 along the specified record family. The cap growth has disappeared from this sufficient upper-bound balance, and the power of lambda in the density norm has decreased. **The required balance itself has not been proved.** A mere unspecified delta_R->0 gives no compensating rate for lambda_R or a growing radius. The actual probability P_R(H_L) may be retained instead of its coarser b_R(L) bound.

For the excess fee, the final bounded-score estimate follows from the existing pointwise d_E<=d_C. For the connected fee use the existing ordinary comparison once on the final bounded restriction, retaining its t^(-2) ell_R correction, where t=tanh(beta_c) and ell_R is the original ordinary-loss budget. We assert no norm for a separately defined connected/excess completion density and make no unbounded-score ordinary comparison. Normalizing j_F into a probability, if desired, still requires division by its actual positive mass C(F); zero mass means j_F=0 almost surely and no normalized selection is defined.

## 6. What improves and the precise boundary still left

ICT27–34 already remove the numerical cap from an L^q density estimate using AD2's weighted second moment and an initial s moment. On E_eta their paid range is 1<q<6/(6-eta), with cost of order sqrt(lambda) for the Gaussian envelope. That earlier cap removal and its initial-tail statements are not claimed anew. At eta=5/4 that range ends strictly below 24/19, whereas RAD24 pays q=3/2 with lambda^(1/3) cost. These compare the same original probability and, for example, the same F<=sqrt(w) scores. No R-dependent interpolation exponent is used.

The pathwise/coarse transfer RAD12 itself does not require high root moments; it can also be combined with OPRM8's older second-root bound. If one uses only r=2 and the same initial s contract, RAD20 permits q<=3s/(s+2), hence q<9/(9-2eta). This is strictly below 3/2 for every eta<3/2, and below 18/13 at eta=5/4. Thus the displayed q=3/2 payment really uses a root moment beyond that old input. The general q=2 inequality RAD12 remains valid with its displayed joint cost, but the present strict initial-moment range supplies no uniform bound for that endpoint; AD2's finite-cap L² statement remains separate. This is a comparison of available moment contracts, not a claim that the true density lacks a stronger moment by another method. No exhaustive repository-wide priority assertion is made.

The stronger root input has not made the full joint-hit cost small. JH's exact original denominator interface can be written with epsilon_k=1-r_k and
\[
 \begin{gathered}
 \theta_k=\frac{E_P[t_k\mid\mathcal F_k^T,\eta_{1,k}=\eta_k]}{\varpi_k}
          \in[0,1],\\
 \kappa_w:=\mathcal C(a w)
 =E_P\sum_{k<\nu}L_k\,\Psi_kw_R(z_k),\qquad
 \Psi_k=1_{\mathscr I_+}p_{\eta_k}q_{{\rm op},k}
                 m_k^2\rho_k\omega_k\theta_k .
 \end{gathered}
 \tag{RAD30}
\]
To verify the restored expression, condition on the original pre-answer prefix and its heavy first answer, average the physical t over its actual completion, and use (1-r)a² E[t]=m² rho omega theta. The original first-answer probability p_eta then gives RAD30; the actual second-answer/magnitude mixture sums to one without changing its source. The theta<=1 contract is the original test-normalizer inclusion, retained in AEV15 and JH. Thus two m factors remain because kappa is a squared allocation cost. The posterior theta_k retains the original physical completion and remaining denominator; it is not replaced by the global hit probability. The coarse identity in RAD8 pays a different conditional product, E_alpha(omega t/varpi)<=1. RAD12 uses that identity once and then controls a fractional density power by the original root clock. It does not upgrade an ordinary P root moment into a uniform bound for theta_k conditioned on an arbitrary history, or prove kappa_w=o(lambda).

For an arbitrary completed root-weighted score, moving Z_K through RAD9 would instead require controlling the still-unpaid conditional quantity
\[
 \frac{\omega_k}{\varpi_k}E_{\alpha_k}[t_k Z_K^p]
 \quad(p>0),
 \tag{RAD31}
\]
with the true source A_k and complete second current fixed. The global OPRM moments do not supply that conditional bound. Our proof avoids it by placing the completed root mass only after the conditional density has been averaged. Similarly, deleting t from j_F removes the very physical projection used in RAD14–15; RAD12 does not give its fractional density cost to raw CCL occupation, and supplies no L^q theorem for the original unweighted Omega_R. No new bound for C(log_+ a), full-space C(a^r), or the EL unpaid predictable allocation-entropy term is inferred.

Full-space F=1 would require f>=1 at all possible query origins in RAD11. The corresponding W_K(f) may have infinite expectation or be infinite; a lambda-normalized Gaussian root moment supplies no unweighted clock bound. A Gaussian root mass cutoff is not a radius cutoff, since weights can be arbitrarily small far away. Thus unweighted query-origin escape remains an explicit missing sector. Neither RAD26 nor RAD29 pays the whole original common-loss remainder, establishes a positive native response, or makes a raw component certificate dominate a physical remainder. No certificate/response theorem from the separate PRT work is adopted.

## 7. Attribution, reading and final scope

The adopted direct mathematical contracts are AGO-v2 and its complete review (physical coarse projection, actual allocation cancellation and hit support); LC-v2 and its complete continuing review (alive monotonicity, original stop and rooted-origin mechanism); and OPRM-v1 with its final complete independent review (the exact original-P higher root moments and same-law joint interface). AD2-v1 and ICT-v1 with their complete reviews are personally reread to preserve the existing density results and compare their exact range. AEV-v2 and its complete continuing review were additionally read for the precise distinction between the actual decrement cap and an alive-density ceiling. The full JH and EL author checkpoints delimit the failed joint-hit/entropy shortcuts; they have zero independent theorem votes and are not substituted for a reviewed source theorem. Their underlying AGO/CCL identities remain at their stated accepted interfaces.

Every one of these fourteen source bodies was personally read in full in this separate post-OPRM phase. Their five byte identities, actual reading times, fixed-ref versus local-freeze bindings, previous roles, earlier failed approaches and untouched-object guards are recorded in the companion ledger. The older frozen files retain their original pending/history text even where a later matching review now has PASS. We neither rewrite that history nor transfer an ancestor vote to RADM.

This author alone formed RAD13–17 and their density/hit consequences after completing OPRM author reception. Root only posed the bounded research question and received progress descriptions. The author previously coauthored AGO, AD2 and OPRM and independently reviewed the separate conditional RGT; those roles give no independent vote here. No proof was sent to a prospective RADM reviewer before this author freeze.

All reasoning is analytic. Local operations were only newly written text/JSON/byte-copy/hash administration, through uv for Python, and read-only one-line fixed-ref GitHub bindings for already fully read source bodies. No mathematical program, CAS, enumeration, numerical experiment, received-helper execution/import, Git CLI, peer/old-frozen edit, AGENTS2 body, PRT/synthesis access or remote write occurred.

The result pays a new fractional moment and the stated growing-threshold tail for the actual hit-retaining attachment density. It provides an improved explicit sufficient local hit balance. The original all-real fixed-power normalization, unique non-Gaussian field along every positive mesh, all mixed Schwartz moments, OS/clustering, smooth separated kernels and full Möbius/SCT covariance remain OPEN. This complete candidate, its source ledger and every scope claim still require a separate complete nonauthor review before adoption.
